#!/usr/bin/env python3
"""Validate, save and resolve jstack selections using a live T3 Code catalog."""

import argparse
import copy
import json
import os
from pathlib import Path
import subprocess
import tempfile


ROLES = (
    "feature, refactoring", "bug-fix", "perf-issue", "hillclimb",
    "judgment and prose", "hardest tasks", "arena runners",
    "arena cross-judge pool", "swarm workers", "interrogate reviewers",
)
# Saved files may still hold these keys. Validation accepts and ignores them; write drops them.
RETIRED_ROLES = (
    "how explorer", "how explainer", "why investigators", "why synthesizer",
    "reflect tooling", "reflect judgment, divergent, synthesizer", "architect runners",
)
PANEL_ROLES = frozenset(("arena runners", "interrogate reviewers"))
LIST_ROLES = PANEL_ROLES | {"arena cross-judge pool"}
PRESETS = {"small": "medium", "medium": "high", "large": "xhigh", "unlimited": "max"}


def absolute_path(path):
    # Keep symlink/.. traversal in the order the filesystem will interpret it.
    return Path(path).expanduser().absolute()


def path_present(path):
    try:
        path.lstat()
        return True
    except FileNotFoundError:
        return False


def project_directory(explicit=None):
    if explicit is not None:
        root = absolute_path(explicit)
        require(root.is_dir(), f"project root is not a directory: {root}")
        return root
    try:
        result = subprocess.run(["git", "rev-parse", "--show-toplevel"],
                                capture_output=True, text=True, check=False,
                                env=dict(os.environ, LC_ALL="C"))
    except FileNotFoundError:
        return None
    if result.returncode == 0:
        return absolute_path(result.stdout.rstrip("\n"))
    if "not a git repository" in result.stderr:
        return None
    raise ValueError(f"cannot discover project root: {result.stderr.strip()}")


def locate_config(explicit=None, project_root=None, scope=None):
    require(scope in (None, "global", "project"), "unknown configuration scope")
    require(not (scope and explicit is not None), "scope and explicit config are mutually exclusive")
    global_path = absolute_path(Path(os.environ.get("XDG_CONFIG_HOME")
                                     or Path.home() / ".config") / "jstack" / "models.json")
    if scope == "global":
        path, source = global_path, "global"
    elif explicit is not None:
        path, source = absolute_path(explicit), "explicit"
    elif scope is None and os.environ.get("JSTACK_CONFIG"):
        path, source = absolute_path(os.environ["JSTACK_CONFIG"]), "environment"
    else:
        root = project_directory(project_root)
        require(scope != "project" or root is not None,
                "project scope requires --project-root or a Git checkout")
        project_path = root / ".jstack" / "models.json" if root else None
        if project_path is not None and (scope == "project" or path_present(project_path)):
            path, source = project_path, "project"
        else:
            path, source = global_path, "global"
    return {"path": str(path), "source": source, "exists": path_present(path)}


def template(preset):
    return {
        "schemaVersion": 1,
        "preset": preset,
        "roles": {
            role: [{"alias": "inherit-parent"} for _ in range(2 if role in PANEL_ROLES else 1)]
            if role in LIST_ROLES
            else {"alias": "inherit-parent"}
            for role in ROLES
        },
    }


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_option(label, key, spec, value):
    # Live T3 catalogs advertise {"id", "values", "default"?}; values are strings or booleans.
    values = spec.get("values")
    require(isinstance(values, list) and values
            and all(type(v) in (str, bool) for v in values),
            f"{label}: unsupported catalog shape for option {key!r}; expected a nonempty "
            "'values' list of strings or booleans (refresh the catalog from orchestrator_capabilities)")
    # Compare by type too, so "true" never matches True and 1 never matches True.
    require(any(type(v) is type(value) and v == value for v in values),
            f"{label}: unsupported {key} value {value!r}; allowed: {values!r}")


def validate_seat(seat, providers, label):
    require(isinstance(seat, dict), f"{label}: expected a seat object")
    if "alias" in seat:
        require(seat == {"alias": "inherit-parent"}, f"{label}: invalid inheritance alias")
        return
    require(set(seat) == {"providerInstanceId", "model", "options"},
            f"{label}: concrete seat needs providerInstanceId, model and options only")
    pid, mid, options = seat["providerInstanceId"], seat["model"], seat["options"]
    require(isinstance(pid, str) and isinstance(mid, str), f"{label}: IDs must be strings")
    provider = providers.get(pid)
    require(provider is not None and provider.get("canRunChildTask") is True,
            f"{label}: unavailable provider {pid!r}")
    model = next((m for m in provider.get("models") or [] if isinstance(m, dict) and m.get("id") == mid), None)
    hidden = provider.get("omittedModels")
    require(model is not None, f"{label}: unavailable model {mid!r} on {pid!r}" + (
        f"; it may only be hidden: the catalog's short list omits {hidden} "
        f"model{'s' if hidden != 1 else ''} from this provider, so search orchestrator_capabilities "
        f"for {mid!r} and, if it is found, add that result with catalog-merge"
        if type(hidden) is int and hidden > 0 else ""))
    require(isinstance(options, dict), f"{label}: options must be an object")
    advertised = {opt.get("id"): opt for opt in model.get("options") or [] if isinstance(opt, dict)}
    for key, value in options.items():
        spec = advertised.get(key)
        require(spec is not None, f"{label}: unadvertised option {key!r}")
        check_option(label, key, spec, value)


def provider_index(catalog, name):
    require(isinstance(catalog, dict) and isinstance(catalog.get("providers"), list),
            f"{name} must be the unwrapped capabilities payload")
    index = {}
    for provider in catalog["providers"]:
        pid = provider.get("providerInstanceId") if isinstance(provider, dict) else None
        require(isinstance(pid, str), f"{name}: provider without a providerInstanceId")
        require(pid not in index, f"{name}: duplicate provider {pid!r}")
        index[pid] = provider
    return index


def merge_catalogs(base, searches):
    """Add models found by orchestrator_capabilities(search=...) to the short-list catalog.

    Entries are copied unchanged and deduplicated by (providerInstanceId, model id). A model that
    appears with different contents means the payloads came from different catalogs, so it fails.
    """
    merged = copy.deepcopy(base)
    providers = provider_index(merged, "base catalog")
    for number, search in enumerate(searches, 1):
        name = f"search catalog {number}"
        for pid, found in provider_index(search, name).items():
            require(pid in providers, f"{name}: provider {pid!r} is not in the base catalog")
            target = providers[pid]
            target_models = target.setdefault("models", [])
            known = {m.get("id"): m for m in target_models if isinstance(m, dict)}
            for model in found.get("models") or []:
                mid = model.get("id") if isinstance(model, dict) else None
                require(isinstance(mid, str), f"{name}: model without an id on {pid!r}")
                if mid in known:
                    require(known[mid] == model, f"{name}: conflicting entries for {mid!r} on {pid!r}")
                    continue
                entry = copy.deepcopy(model)
                target_models.append(entry)
                known[mid] = entry
    return merged


def validate(config, catalog):
    require(isinstance(config, dict), "configuration must be an object")
    require(set(config) == {"schemaVersion", "preset", "roles"}, "unexpected configuration fields")
    require(type(config["schemaVersion"]) is int and config["schemaVersion"] == 1,
            "unsupported schemaVersion")
    require(isinstance(config["preset"], str) and config["preset"] in PRESETS,
            "unknown reasoning preset")
    providers = provider_index(catalog, "catalog")
    roles = config["roles"]
    require(isinstance(roles, dict), "roles must be an object")
    missing = sorted(set(ROLES) - set(roles))
    extra = sorted(set(roles) - set(ROLES) - set(RETIRED_ROLES))
    require(not missing and not extra, f"role mismatch: missing={missing}, extra={extra}")
    for role, value in roles.items():
        if role in RETIRED_ROLES:
            continue
        if role in LIST_ROLES:
            require(isinstance(value, list) and bool(value), f"{role}: expected a nonempty seat list")
            for index, seat in enumerate(value):
                validate_seat(seat, providers, f"{role}[{index}]")
        else:
            validate_seat(value, providers, role)
    return config


def retired_roles(config):
    return sorted(set(config["roles"]) & set(RETIRED_ROLES))


def without_retired_roles(config):
    return dict(config, roles={role: value for role, value in config["roles"].items()
                               if role not in RETIRED_ROLES})


def resolve(config, role):
    require(role not in RETIRED_ROLES,
            f"role {role!r} is retired: its skills now run on the inherited parent model "
            "(omit the target); rerun jstack-setup to drop it from the saved file")
    require(role in ROLES, f"unknown role {role!r}")
    seats = config["roles"][role]
    if role not in LIST_ROLES:
        seats = [seats]
    return [None if "alias" in seat else dict(seat) for seat in seats]


def atomic_write(path, config):
    path = Path(path).expanduser()
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False,
                                         encoding="utf-8") as handle:
            temporary = handle.name
            json.dump(config, handle, indent=2)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, path)
    finally:
        if temporary and os.path.exists(temporary):
            os.unlink(temporary)


def read_json(path):
    def unique_pairs(pairs):
        result = {}
        for key, value in pairs:
            require(key not in result, f"duplicate JSON key {key!r}")
            result[key] = value
        return result
    return json.loads(Path(path).expanduser().read_text(encoding="utf-8"),
                      object_pairs_hook=unique_pairs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    draft = commands.add_parser("template")
    draft.add_argument("--preset", choices=PRESETS, default="medium")
    locator = commands.add_parser("locate")
    selection = locator.add_mutually_exclusive_group()
    selection.add_argument("--config")
    selection.add_argument("--scope", choices=("global", "project"))
    locator.add_argument("--project-root")
    merger = commands.add_parser("catalog-merge")
    merger.add_argument("base")
    merger.add_argument("search", nargs="+")
    merger.add_argument("--output", required=True)
    for name in ("validate", "write", "resolve"):
        sub = commands.add_parser(name)
        sub.add_argument("config", nargs="?" if name == "resolve" else None)
        sub.add_argument("--catalog", required=True)
        if name == "write":
            sub.add_argument("--output", required=True)
        if name == "resolve":
            sub.add_argument("--role", required=True, choices=ROLES + RETIRED_ROLES)
            sub.add_argument("--project-root")
            sub.add_argument("--with-source", action="store_true")
            sub.add_argument("--worker-override", help="task-local Swarm seat JSON; never saved")
    args = parser.parse_args()
    try:
        if args.command == "template":
            result = template(args.preset)
        elif args.command == "locate":
            result = locate_config(args.config, args.project_root, args.scope)
        elif args.command == "catalog-merge":
            base = read_json(args.base)
            merged = merge_catalogs(base, [read_json(path) for path in args.search])
            atomic_write(args.output, merged)
            count = lambda c: sum(len(p.get("models") or []) for p in c["providers"])
            result = {"written": str(Path(args.output).expanduser()),
                      "addedModels": count(merged) - count(base)}
        else:
            location = (locate_config(args.config, args.project_root)
                        if args.command == "resolve" else {"path": args.config})
            try:
                catalog = read_json(args.catalog)
                config = validate(read_json(location["path"]), catalog)
            except (ValueError, OSError, KeyError, TypeError) as error:
                raise ValueError(f"configuration {location['path']}: {error}") from error
            if args.command == "write":
                atomic_write(args.output, without_retired_roles(config))
                result = {"written": str(Path(args.output).expanduser()),
                          "droppedRetiredRoles": retired_roles(config)}
            elif args.command == "resolve":
                result = resolve(config, args.role)
                if args.worker_override is not None:
                    require(args.role == "swarm workers", "worker override requires the swarm workers role")
                    seat = read_json(args.worker_override)
                    validate_seat(seat, provider_index(catalog, "catalog"), "worker override")
                    result = [None if "alias" in seat else dict(seat)]
                if args.with_source:
                    result = {"config": location["path"], "configSource": location["source"],
                              "targets": result}
            else:
                result = {"valid": True, "roles": len(ROLES), "retiredRoles": retired_roles(config)}
        print(json.dumps(result, indent=2))
    except (ValueError, OSError, KeyError, TypeError) as error:
        parser.exit(1, f"jstack: {error}\n")


if __name__ == "__main__":
    main()
