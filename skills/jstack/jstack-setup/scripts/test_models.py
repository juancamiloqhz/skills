"""Behavioral checks for catalog drift, inheritance and saved selections."""

import copy
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from models import RETIRED_ROLES, ROLES, atomic_write, merge_catalogs, read_json, resolve, template, validate


CATALOG = {"providers": [
    {"providerInstanceId": "codex", "canRunChildTask": True, "models": [
        {"id": "code-model", "options": [
            {"id": "reasoningEffort", "values": ["medium", "high"], "default": "medium"},
            {"id": "fastMode", "values": [False, True]},
        ]},
        {"id": "review-model", "options": []},
        {"id": "router", "options": [
            {"id": "variant", "values": ["t3:default", "low", "high"], "default": "t3:default"},
        ]},
    ], "omittedModels": 2},
    {"providerInstanceId": "disabled", "canRunChildTask": False, "models": [
        {"id": "code-model", "options": []},
    ]},
]}
SEAT = {"providerInstanceId": "codex", "model": "code-model",
        "options": {"reasoningEffort": "high", "fastMode": True}}


def legacy_config(preset="medium"):
    """A saved 17-role file from before the retirement, with a stale retired seat."""
    config = template(preset)
    for role in RETIRED_ROLES:
        config["roles"][role] = {"alias": "inherit-parent"}
    config["roles"]["architect runners"] = [{"alias": "inherit-parent"}] * 2
    config["roles"]["how explorer"] = dict(SEAT, model="removed-model")
    return config


class ModelsTest(unittest.TestCase):
    def test_inheritance_and_panel_count(self):
        config = template("medium")
        validate(config, CATALOG)
        for role in ("arena runners", "interrogate reviewers"):
            self.assertEqual(resolve(config, role), [None, None])
        self.assertEqual(resolve(config, "arena cross-judge pool"), [None])
        self.assertEqual(resolve(config, "judgment and prose"), [None])

    def test_panel_seats_can_be_configured_independently(self):
        config = template("medium")
        config["roles"]["arena runners"][0].clear()
        config["roles"]["arena runners"][0].update(SEAT)
        validate(config, CATALOG)
        self.assertEqual(resolve(config, "arena runners"), [SEAT, None])
        self.assertEqual(resolve(config, "interrogate reviewers"), [None, None])

    def test_concrete_target_and_atomic_roundtrip(self):
        config = template("large")
        config["roles"]["bug-fix"] = copy.deepcopy(SEAT)
        validate(config, CATALOG)
        self.assertEqual(resolve(config, "bug-fix"), [SEAT])
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "nested" / "models.json"
            atomic_write(path, config)
            self.assertEqual(read_json(path), config)
            atomic_write(path, template("small"))
            self.assertEqual(read_json(path), template("small"))
            self.assertEqual(list(path.parent.iterdir()), [path])

    def test_invalid_selection_and_catalog_drift(self):
        changes = [
            {"providerInstanceId": "disabled", "options": {}},
            {"providerInstanceId": "missing"},
            {"model": "code-model-high"},
            {"options": {"reasoningEffort": "max"}},
            {"options": {"fastMode": "true"}},
            {"options": {"invented": True}},
        ]
        for change in changes:
            with self.subTest(change=change):
                config = template("medium")
                config["roles"]["bug-fix"] = dict(SEAT, **change)
                with self.assertRaises(ValueError):
                    validate(config, CATALOG)
        config = template("medium")
        config["roles"]["bug-fix"] = copy.deepcopy(SEAT)
        with self.assertRaises(ValueError):
            validate(config, {"providers": []})

    def test_live_catalog_option_values(self):
        """T3 Code sends {id, values, default?}; values may be strings or booleans."""
        accepted = [
            ("code-model", {"reasoningEffort": "high"}),
            ("code-model", {"fastMode": False}),
            ("code-model", {"fastMode": True, "reasoningEffort": "medium"}),
            ("router", {"variant": "t3:default"}),
            ("router", {"variant": "low"}),
            ("review-model", {}),
        ]
        for model, options in accepted:
            with self.subTest(model=model, options=options):
                config = template("medium")
                config["roles"]["bug-fix"] = {"providerInstanceId": "codex", "model": model,
                                              "options": options}
                validate(config, CATALOG)
        rejected = [
            ({"reasoningEffort": "max"}, "unsupported reasoningEffort value 'max'"),
            ({"fastMode": "true"}, "unsupported fastMode value 'true'"),
            ({"fastMode": 1}, "unsupported fastMode value 1"),
            ({"reasoningEffort": True}, "unsupported reasoningEffort value True"),
        ]
        for options, message in rejected:
            with self.subTest(options=options):
                config = template("medium")
                config["roles"]["bug-fix"] = dict(SEAT, options=options)
                with self.assertRaisesRegex(ValueError, message):
                    validate(config, CATALOG)

    def test_unknown_option_shape_fails_clearly(self):
        legacy = {"id": "reasoningEffort", "type": "select", "options": [{"id": "high"}]}
        for shape in (legacy, {"id": "reasoningEffort", "values": []},
                      {"id": "reasoningEffort", "values": [{"id": "high"}]},
                      {"id": "reasoningEffort", "values": "high"}):
            with self.subTest(shape=shape):
                catalog = copy.deepcopy(CATALOG)
                catalog["providers"][0]["models"][0]["options"] = [shape]
                config = template("medium")
                config["roles"]["bug-fix"] = dict(SEAT, options={"reasoningEffort": "high"})
                with self.assertRaisesRegex(ValueError, "unsupported catalog shape for option 'reasoningEffort'"):
                    validate(config, catalog)

    def test_malformed_catalog_entries_fail_as_value_errors(self):
        catalog = copy.deepcopy(CATALOG)
        catalog["providers"][0]["models"].insert(0, "not-a-model")
        config = template("medium")
        config["roles"]["bug-fix"] = copy.deepcopy(SEAT)
        validate(config, catalog)
        for bad in ({"providers": ["codex"]}, {"providers": [{"models": []}]}):
            with self.subTest(bad=bad):
                with self.assertRaisesRegex(ValueError, "providerInstanceId"):
                    validate(config, bad)

    def test_unavailable_model_mentions_hidden_models(self):
        config = template("medium")
        config["roles"]["bug-fix"] = dict(SEAT, model="hidden-model", options={})
        with self.assertRaisesRegex(ValueError, "omits 2 models.*search.*catalog-merge"):
            validate(config, CATALOG)
        catalog = copy.deepcopy(CATALOG)
        del catalog["providers"][0]["omittedModels"]
        with self.assertRaises(ValueError) as caught:
            validate(config, catalog)
        self.assertNotIn("omits", str(caught.exception))

    def test_merge_adds_searched_models_without_changing_entries(self):
        hidden = {"id": "hidden-model", "options": [{"id": "reasoning", "values": ["low", "high"]}]}
        search = {"providers": [
            {"providerInstanceId": "codex", "canRunChildTask": True, "models": [
                copy.deepcopy(CATALOG["providers"][0]["models"][0]), hidden]},
            {"providerInstanceId": "disabled", "canRunChildTask": False, "models": []},
        ]}
        before = copy.deepcopy(CATALOG)
        merged = merge_catalogs(CATALOG, [search, search])
        self.assertEqual(CATALOG, before)
        models = merged["providers"][0]["models"]
        self.assertEqual([m["id"] for m in models], ["code-model", "review-model", "router", "hidden-model"])
        self.assertEqual(models[-1], hidden)
        self.assertEqual(merged["providers"][0]["omittedModels"], 2)
        config = template("medium")
        config["roles"]["bug-fix"] = {"providerInstanceId": "codex", "model": "hidden-model",
                                      "options": {"reasoning": "high"}}
        validate(config, merged)

    def test_merge_rejects_conflicts_and_unknown_providers(self):
        conflicting = copy.deepcopy(CATALOG["providers"][0]["models"][0])
        conflicting["options"] = []
        for search, message in (
            ({"providers": [{"providerInstanceId": "codex", "models": [conflicting]}]},
             "conflicting entries for 'code-model'"),
            ({"providers": [{"providerInstanceId": "elsewhere", "models": []}]},
             "provider 'elsewhere' is not in the base catalog"),
            ({"models": []}, "unwrapped capabilities payload"),
        ):
            with self.subTest(message=message):
                with self.assertRaisesRegex(ValueError, message):
                    merge_catalogs(CATALOG, [search])

    def test_contract_errors_preserve_input(self):
        config = template("medium")
        config["roles"]["arena runners"] = []
        before = copy.deepcopy(config)
        with self.assertRaises(ValueError):
            validate(config, CATALOG)
        self.assertEqual(config, before)
        for mutate in (
            lambda c: c.update(schemaVersion=2),
            lambda c: c["roles"].update(retired={"alias": "inherit-parent"}),
            lambda c: c["roles"].update({"bug-fix": {"alias": "auto"}}),
        ):
            config = template("medium")
            mutate(config)
            with self.assertRaises(ValueError):
                validate(config, CATALOG)

    def test_legacy_retired_roles_validate_but_never_resolve(self):
        config = legacy_config()
        self.assertEqual(len(config["roles"]), 17)
        before = copy.deepcopy(config)
        self.assertEqual(validate(config, CATALOG), before)
        self.assertEqual(resolve(config, "judgment and prose"), [None])
        for role in RETIRED_ROLES:
            with self.subTest(role=role):
                with self.assertRaisesRegex(ValueError, "retired.*inherited parent model"):
                    resolve(config, role)

    def test_non_retired_role_mismatch_still_fails(self):
        for mutate in (
            lambda c: c["roles"].update({"how explorers": {"alias": "inherit-parent"}}),
            lambda c: c["roles"].pop("hardest tasks"),
            lambda c: c["roles"].pop("interrogate reviewers"),
        ):
            for config in (template("medium"), legacy_config()):
                mutate(config)
                with self.assertRaisesRegex(ValueError, "role mismatch"):
                    validate(config, CATALOG)

    def test_duplicate_json_keys_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.json"
            path.write_text('{"preset":"small","preset":"large"}')
            with self.assertRaises(ValueError):
                read_json(path)

    def test_invalid_cli_write_preserves_saved_configuration(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            catalog = root / "catalog.json"
            draft = root / "draft.json"
            output = root / "models.json"
            catalog.write_text(json.dumps(CATALOG))
            original = template("small")
            output.write_text(json.dumps(original))
            invalid = template("medium")
            invalid["roles"]["bug-fix"] = dict(SEAT, model="removed-model")
            draft.write_text(json.dumps(invalid))
            result = subprocess.run([
                sys.executable, str(Path(__file__).with_name("models.py")),
                "write", str(draft), "--catalog", str(catalog),
                "--output", str(output),
            ], capture_output=True, text=True)
            self.assertEqual(result.returncode, 1)
            self.assertIn("unavailable model", result.stderr)
            self.assertEqual(read_json(output), original)

    def test_cli_catalog_merge_then_validate_hidden_seat(self):
        script = str(Path(__file__).with_name("models.py"))
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            base, search, merged, draft = (root / n for n in ("base.json", "search.json",
                                                              "merged.json", "draft.json"))
            base.write_text(json.dumps(CATALOG))
            search.write_text(json.dumps({"providers": [{"providerInstanceId": "codex", "models": [
                {"id": "hidden-model", "options": [{"id": "fastMode", "values": [False, True]}]}]}]}))
            config = template("medium")
            config["roles"]["bug-fix"] = {"providerInstanceId": "codex", "model": "hidden-model",
                                          "options": {"fastMode": True}}
            draft.write_text(json.dumps(config))
            run = lambda *a: subprocess.run([sys.executable, script, *map(str, a)],
                                            capture_output=True, text=True)
            before = run("validate", draft, "--catalog", base)
            self.assertEqual(before.returncode, 1)
            self.assertIn("omits 2 models", before.stderr)
            result = run("catalog-merge", base, search, "--output", merged)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(json.loads(result.stdout)["addedModels"], 1)
            self.assertEqual(read_json(base), CATALOG)
            after = run("validate", draft, "--catalog", merged)
            self.assertEqual(after.returncode, 0, after.stderr)


class ConfigLookupTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.repo = self.root / "project with spaces"
        self.repo.mkdir()
        subprocess.run(["git", "init", "-q", "-b", "main", str(self.repo)], check=True)
        self.nested = self.repo / "src" / "nested"
        self.nested.mkdir(parents=True)
        self.global_config = self.root / "xdg" / "jstack" / "models.json"
        self.project_config = self.repo / ".jstack" / "models.json"
        self.env = dict(os.environ, JSTACK_CONFIG="", XDG_CONFIG_HOME=str(self.root / "xdg"))
        self.catalog = self.root / "catalog.json"
        self.catalog.write_text(json.dumps(CATALOG))
        self.script = Path(__file__).with_name("models.py").resolve()
        atomic_write(self.global_config, template("small"))

    def cli(self, *args, cwd=None, env=None):
        return subprocess.run([sys.executable, str(self.script), *map(str, args)],
                              cwd=cwd or self.nested, env=env or self.env,
                              capture_output=True, text=True)

    def output(self, *args, **kwargs):
        result = self.cli(*args, **kwargs)
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_complete_precedence_and_absolute_paths(self):
        self.assertEqual(self.output("locate"), {
            "path": str(self.global_config), "source": "global", "exists": True})
        atomic_write(self.project_config, template("medium"))
        self.assertEqual(self.output("locate")["path"], str(self.project_config))
        custom = self.root / "environment.json"
        env = dict(self.env, JSTACK_CONFIG=str(custom))
        self.assertEqual(self.output("locate", env=env), {
            "path": str(custom), "source": "environment", "exists": False})
        self.assertEqual(self.output("locate", "--config", "chosen.json", env=env), {
            "path": str(self.nested / "chosen.json"), "source": "explicit", "exists": False})

    def test_symlink_parent_paths_preserve_filesystem_meaning(self):
        actual = self.root / "actual"
        (actual / "subdir").mkdir(parents=True)
        links = self.root / "links"
        links.mkdir()
        (links / "current").symlink_to(actual / "subdir", target_is_directory=True)
        intended = template("large")
        intended["roles"]["judgment and prose"] = copy.deepcopy(SEAT)
        atomic_write(actual / "models.json", intended)
        atomic_write(links / "models.json", template("small"))
        requested = links / "current" / ".." / "models.json"
        args = ("--catalog", self.catalog, "--role", "judgment and prose", "--with-source")
        self.assertEqual(self.output("resolve", requested, *args)["targets"], [SEAT])
        self.assertEqual(self.output("resolve", *args,
                                     env=dict(self.env, JSTACK_CONFIG=str(requested)))["targets"], [SEAT])
        atomic_write(actual / ".jstack/models.json", intended)
        atomic_write(links / ".jstack/models.json", template("small"))
        result = self.output("resolve", "--project-root", links / "current" / "..", *args)
        self.assertEqual(result["targets"], [SEAT])
        self.assertTrue(Path(result["config"]).is_absolute())

    def test_scope_is_read_only_and_ignores_other_scope_overrides(self):
        env = dict(self.env, JSTACK_CONFIG=str(self.root / "environment.json"))
        target = self.output("locate", "--scope", "project", env=env)
        self.assertEqual(target, {"path": str(self.project_config), "source": "project", "exists": False})
        self.assertFalse(self.project_config.parent.exists())
        atomic_write(self.project_config, template("medium"))
        self.assertEqual(self.output("locate", "--scope", "global", env=env)["path"], str(self.global_config))
        self.assertNotEqual(self.cli("locate", "--scope", "global", "--config", "x").returncode, 0)

    def test_explicit_project_and_no_git_fallback(self):
        plain = self.root / "plain-project"
        plain.mkdir()
        self.assertEqual(self.output("locate", cwd=plain)["path"], str(self.global_config))
        self.assertNotEqual(self.cli("locate", "--scope", "project", cwd=plain).returncode, 0)
        target = self.output("locate", "--scope", "project", "--project-root", plain)
        self.assertEqual(target["path"], str(plain / ".jstack/models.json"))
        self.assertNotEqual(self.cli("locate", "--project-root", plain / "missing").returncode, 0)

    def test_selected_file_is_complete_and_invalid_project_never_falls_back(self):
        project = template("large")
        project["roles"]["judgment and prose"] = copy.deepcopy(SEAT)
        atomic_write(self.project_config, project)
        args = ("resolve", "--catalog", self.catalog, "--role", "judgment and prose", "--with-source")
        self.assertEqual(self.output(*args), {
            "config": str(self.project_config), "configSource": "project", "targets": [SEAT]})
        self.assertEqual(self.output("resolve", self.global_config, "--catalog", self.catalog,
                                     "--role", "judgment and prose"), [None])
        for invalid in ('{"roles": {}}', '{"schemaVersion":1,"schemaVersion":2}', 'invalid JSON'):
            self.project_config.write_text(invalid)
            result = self.cli(*args)
            self.assertEqual(result.returncode, 1)
            self.assertEqual(result.stdout, "")
            self.assertIn(str(self.project_config), result.stderr)
            self.assertEqual(read_json(self.global_config), template("small"))

    def test_directory_and_dangling_symlink_are_selected_errors(self):
        self.project_config.mkdir(parents=True)
        self.assertEqual(self.output("locate")["source"], "project")
        args = ("resolve", "--catalog", self.catalog, "--role", "judgment and prose")
        self.assertEqual(self.cli(*args).returncode, 1)
        self.project_config.rmdir()
        self.project_config.symlink_to(self.root / "missing-target.json")
        self.assertEqual(self.output("locate")["source"], "project")
        self.assertEqual(self.cli(*args).returncode, 1)

    def test_project_seed_save_and_global_save_preserve_other_scope(self):
        existing = template("small")
        for role in ("arena runners", "interrogate reviewers"):
            existing["roles"][role] = [{"alias": "inherit-parent"}]
        atomic_write(self.global_config, existing)
        target = self.output("locate", "--scope", "project")
        source = self.output("locate", "--scope", "global")
        draft = read_json(source["path"])
        draft["roles"]["bug-fix"] = copy.deepcopy(SEAT)
        draft_path = self.root / "draft.json"
        draft_path.write_text(json.dumps(draft))
        original_global = self.global_config.read_bytes()
        self.output("write", draft_path, "--catalog", self.catalog, "--output", target["path"])
        self.assertEqual(read_json(self.project_config), draft)
        self.assertEqual(self.global_config.read_bytes(), original_global)
        self.assertEqual(len(draft["roles"]), 10)
        for role in ("arena runners", "interrogate reviewers"):
            self.assertEqual(resolve(read_json(self.project_config), role), [None])
        original_project = self.project_config.read_bytes()
        draft_path.write_text(json.dumps(template("unlimited")))
        self.output("write", draft_path, "--catalog", self.catalog, "--output", source["path"])
        self.assertEqual(self.project_config.read_bytes(), original_project)

    def test_cli_reports_and_write_drops_retired_roles(self):
        draft = self.root / "legacy.json"
        draft.write_text(json.dumps(legacy_config("large")))
        original_draft = draft.read_bytes()
        self.assertEqual(self.output("validate", draft, "--catalog", self.catalog),
                         {"valid": True, "roles": len(ROLES), "retiredRoles": sorted(RETIRED_ROLES)})
        self.assertEqual(self.output("validate", self.global_config, "--catalog", self.catalog),
                         {"valid": True, "roles": len(ROLES), "retiredRoles": []})
        output = self.root / "saved.json"
        result = self.output("write", draft, "--catalog", self.catalog, "--output", output)
        self.assertEqual(result, {"written": str(output), "droppedRetiredRoles": sorted(RETIRED_ROLES)})
        self.assertEqual(read_json(output), template("large"))
        self.assertEqual(list(read_json(output)["roles"]), list(ROLES))
        self.assertEqual(draft.read_bytes(), original_draft)
        self.assertEqual(self.output("write", output, "--catalog", self.catalog, "--output", output),
                         {"written": str(output), "droppedRetiredRoles": []})

    def test_legacy_file_resolves_current_roles_and_rejects_retired(self):
        atomic_write(self.project_config, legacy_config())
        before = self.project_config.read_bytes()
        self.assertEqual(self.output("resolve", "--catalog", self.catalog, "--role", "bug-fix"), [None])
        result = self.cli("resolve", "--catalog", self.catalog, "--role", "how explorer")
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertIn("retired", result.stderr)
        self.assertIn("inherited parent model", result.stderr)
        self.assertEqual(self.project_config.read_bytes(), before)

    def test_unused_stale_role_blocks_resolution_without_writing(self):
        config = template("medium")
        config["roles"]["bug-fix"] = dict(SEAT, model="retired-model")
        atomic_write(self.project_config, config)
        before = self.project_config.read_bytes()
        result = self.cli("resolve", "--catalog", self.catalog, "--role", "judgment and prose")
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertIn("bug-fix: unavailable model", result.stderr)
        self.assertEqual(self.project_config.read_bytes(), before)

    def test_task_worker_override_preserves_saved_default_and_source(self):
        override = self.root / "arm.json"
        saved = template("small")
        saved_seat = {"providerInstanceId": "codex", "model": "review-model", "options": {}}
        saved["roles"]["swarm workers"] = saved_seat
        atomic_write(self.global_config, saved)
        original = self.global_config.read_bytes()
        for seat, target in ((SEAT, SEAT), (saved_seat, saved_seat),
                             ({"alias": "inherit-parent"}, None)):
            override.write_text(json.dumps(seat))
            result = self.output("resolve", "--catalog", self.catalog, "--role", "swarm workers",
                                 "--worker-override", override, "--with-source")
            self.assertEqual(result, {"config": str(self.global_config),
                                     "configSource": "global", "targets": [target]})
            self.assertEqual(self.global_config.read_bytes(), original)
        self.assertEqual(self.output("resolve", "--catalog", self.catalog,
                                     "--role", "swarm workers"), [saved_seat])

    def test_invalid_worker_override_never_falls_back_or_changes_settings(self):
        override = self.root / "arm.json"
        original = self.global_config.read_bytes()
        for seat in (dict(SEAT, model="unavailable"),
                     dict(SEAT, options={"reasoningEffort": "max"}),
                     {"alias": "auto"}, [SEAT]):
            override.write_text(json.dumps(seat))
            result = self.cli("resolve", "--catalog", self.catalog, "--role", "swarm workers",
                              "--worker-override", override)
            self.assertEqual(result.returncode, 1)
            self.assertEqual(result.stdout, "")
            self.assertEqual(self.global_config.read_bytes(), original)
        override.write_text(json.dumps(SEAT))
        result = self.cli("resolve", "--catalog", self.catalog, "--role", "judgment and prose",
                          "--worker-override", override)
        self.assertEqual(result.returncode, 1)
        self.assertIn("requires the swarm workers role", result.stderr)

    def test_worker_override_does_not_bypass_whole_map_validation(self):
        config = template("medium")
        config["roles"]["bug-fix"] = dict(SEAT, model="retired-model")
        atomic_write(self.project_config, config)
        original = self.project_config.read_bytes()
        override = self.root / "arm.json"
        override.write_text(json.dumps({"alias": "inherit-parent"}))
        result = self.cli("resolve", "--catalog", self.catalog, "--role", "swarm workers",
                          "--worker-override", override)
        self.assertEqual(result.returncode, 1)
        self.assertIn("bug-fix: unavailable model", result.stderr)
        self.assertEqual(result.stdout, "")
        self.assertEqual(self.project_config.read_bytes(), original)

    def test_worktree_root_and_pinned_parent_selection(self):
        (self.repo / "file.txt").write_text("fixture\n")
        subprocess.run(["git", "-C", str(self.repo), "add", "file.txt"], check=True)
        subprocess.run(["git", "-C", str(self.repo), "-c", "user.name=Test",
                        "-c", "user.email=test@example.invalid", "commit", "-qm", "Fixture"], check=True)
        project = template("medium")
        project["roles"]["judgment and prose"] = copy.deepcopy(SEAT)
        atomic_write(self.project_config, project)
        selected = self.output("locate")["path"]
        worktree = self.root / "child-worktree"
        subprocess.run(["git", "-C", str(self.repo), "worktree", "add", "-q", "-b", "child", str(worktree)], check=True)
        self.assertEqual(self.output("locate", cwd=worktree)["path"], str(self.global_config))
        args = ("resolve", selected, "--catalog", self.catalog, "--role", "judgment and prose", "--with-source")
        pinned = self.output(*args, cwd=worktree)
        self.assertEqual(pinned["config"], selected)
        self.assertEqual(pinned["targets"], [SEAT])
        atomic_write(worktree / ".jstack/models.json", template("large"))
        self.assertEqual(self.output("locate", cwd=worktree)["path"], str(worktree / ".jstack/models.json"))
        self.assertEqual(self.output(*args, cwd=worktree)["targets"], [SEAT])


if __name__ == "__main__":
    unittest.main()
