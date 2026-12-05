# Upstream attribution

The [2026-10-15 naming decision](../skill-names.md) additionally changes this package's local identity and callers. Its upstream identity, procedure and revision pin remain as recorded below.

The original seven-step restoration below is historical. The [formal-verification offer update](#formal-verification-offer-2026-10-25) adds upstream's eighth step without changing model setup.

Updated on 2026-10-15 after comparing the complete setup entrypoint with its exact source pin. The [fidelity audit](../fidelity-audits/2026-10-13/foundation.md) identified the seven-step and inline-map drift corrected here. [Restoration evidence](../evaluations/setup-restoration/README.md) separates source comparison, executable checks and bounded agent exercises. This correction does not close Arena, Swarm or the broader fidelity backlog.

jstack is a portable adaptation of pstack's model setup concept and 17-role registry for T3 Code, independently implemented here. It is not an official Cursor, pstack or T3 Code release.

- Repository: [cursor/plugins](https://github.com/cursor/plugins).
- Inspected revision: `ccb5507cec1546dc88135c1139c811e6c59115ba`, October 10, 2026.
- Primary source: [setup-pstack](https://github.com/cursor/plugins/blob/ccb5507cec1546dc88135c1139c811e6c59115ba/pstack/skills/setup-pstack/SKILL.md).
- Consumer context: [poteto-mode](https://github.com/cursor/plugins/blob/ccb5507cec1546dc88135c1139c811e6c59115ba/pstack/skills/poteto-mode/SKILL.md).
- License: MIT, Copyright 2026 Lauren Tan. The upstream notice is retained in [package LICENSE](../../../skills/jstack/jstack-setup/LICENSE).

Adaptations replace Cursor's always-applied rule, Task model slugs and Auto alias with a JSON contract for global defaults and optional project configuration, T3 Code live model/option discovery, explicit provider identity and parent inheritance. Project files replace the full global role map, and explicit file selections remain highest priority. No upstream playbooks or autonomous shipping rules are enabled. The repository's earlier pstack research and review evaluations retain their own separate source pins.

## Complete entrypoint comparison

The source directory contains only `SKILL.md`. The local entrypoint restores `Steps`, all seven numbered steps in order, the three lettered budget/map substeps, the exact four budget labels and all 17 role labels inline. Step 5 is named "Write the configuration" because the saved JSON is not a Cursor rule. Remaining differences are accounted for below.

| Source location | Local difference and reason | Verification or limit |
| --- | --- | --- |
| Frontmatter and introduction | Rename pstack to jstack and describe T3 configuration, scopes and optional verification. Clarify that saving does not switch models or implement Juan-mode's missing procedures. No upstream invocation-policy flag is removed; setup has none. | Source comparison and skill validation. |
| Step 1: detection | Replace Task slugs/entitlement lookup with current T3 provider/model/option discovery, one direct attempt and the documented ACP fallback. Stop if unavailable instead of accepting pasted slugs, which lack the provider identity and option schema required for validation. | Live catalog used in isolated setup; unavailable-catalog transport was not exercised here. |
| Step 2: state | Replace the single Cursor path with the approved explicit/environment/project/global lookup. Offer scope and seed a new project from the complete global map. Report unknown roles instead of dropping them. | Existing scope decision and complete-map contract; CLI lookup and seed tests. |
| Step 3(a): budget | Keep all four labels. The inherited draft has `medium`, rather than source concrete defaults at `large`; setup still asks for the budget before saving unless supplied. No draft label changes inherited effort. | Both exercises supply a budget or explicitly preserve it; unanswered-budget interaction is untested here. |
| Step 3(b): assignment | Preserve saved identities, options and lists. Use inherited assignments until the user selects concrete models rather than automatically choosing source Grok/Opus defaults. Materialize requested effort in advertised provider options, with disclosed downgrade or a new choice when none qualifies. Retain explicitly requested exceptions. | Saved-choice requirement; concrete-option and drift tests. Live bulk concrete budget editing remains untested by this correction. |
| Step 3(b): aliases | `inherit-parent` omits a target. Provider Auto is an advertised concrete model, not an always-valid portable alias. | Existing T3 adapter contract and resolver tests. |
| Step 3(c), step 5: panels | New unseeded Arena, Architect and Interrogate panels now have two inherited entries by the user's 2026-10-15 decision, matching source candidate counts. Existing files and global seeds keep their counts. Two inherited agents do not establish model-family diversity. | New-template, independent-seat and unchanged one-seat seed checks; no migration. |
| Step 3(c), step 5: judge pool | Preserve one inherited judge alternative rather than duplicating the alias into the source's two different concrete families. A pool selects one judge; duplicate inherited entries add no family alternative. Retain the source different-family preference and Swarm per-arm override semantics in the role explanation. | Pool resolves one inherited target. Arena/Swarm implementation fidelity remains the next correction; this explanation alone does not prove either consumer behavior. |
| Step 4: validation | Validate every provider, model and option in the complete exact role map before save or resolution. The user explicitly retained whole-configuration blocking on 2026-10-15; no silent repair, missing-role fallback or extra-role deletion. | CLI test requests a valid How role while an unused bug-fix model is stale: it fails without output or file mutation. |
| Step 5: persistence | Replace `.mdc`, `alwaysApply` and comment-based overrides with complete schema-version-1 JSON and atomic writes. The inline example matches the generated template. Preserve `preset` for compatibility; effective options govern delegation. | CLI roundtrip, invalid-write preservation and source-example comparison. |
| Step 6: confirmation | Read back and show effective lookup, including shadowing overrides. Consumers reload at invocation; do not claim T3 automatically loads a rule in new sessions. Clean temporary drafts/catalogs and preserve the other scope. | Isolated setup and existing lookup/preflight tests. No provider restart/persistence claim. |
| Step 7: optional verification | Retain one post-save offer, acceptance handoff and no repeated prompting. Skip non-products or existing real-path coverage; discovery comes from the installed catalog or an explicit path. Missing generator gives manual installation instructions, never automatic installation. Existing authorization can satisfy acceptance. Generator failure does not undo settings. | Both new exercises cover the docs-only skip. Earlier offer/generator evaluations remain separate evidence; decline, missing generator and failure were not rerun here. |
| Closing scope statement | Clarify that configuration itself neither launches workflow agents nor grants permissions; the optional accepted generator owns its task. | Fixtures only save settings; no consumer delegation or installation. |

The [decision record](../decisions.md#setup-defaults-and-validation-2026-10-15) preserves the new-panel and whole-map choices for future upstream updates. All-inherit routing and saved-choice preservation predate this correction. The one-entry pool is a consequence of retaining inheritance without inventing a concrete judge family, not a claim that the source pool has one entry.

## Local support files

The source has no corresponding helper files. `scripts/models.py` implements the JSON schema, lookup, current-catalog validation, atomic save and target resolution required by the T3 adaptation. This correction changes only fresh-template panel cardinality and separates the three panel roles from the judge pool; lookup, validation and save logic are unchanged. `scripts/test_models.py` checks executable behavior, including preserving older one-seat files. `references/configuration.md` owns the shared consumer contract; its new-default paragraph is updated. `references/t3-code.md` retains actual transport/catalog/delegation mechanics. `agents/openai.yaml` retains Codex UI metadata without changing invocation policy. `references/investigation.md` remains the separately attributed contract below. `LICENSE` remains byte-identical to the pinned package license. The comparison records each support-file hash; hashes are an inventory, not proof of semantic equivalence.

The manifest now watches `pstack/skills/create-verification-skill` as setup's step-7 dependency, alongside its existing mode/how/why context. No source pin or reviewed checkpoint advances.

## Reasoning-budget rationale

[Pstack PR #366](https://github.com/cursor/plugins/pull/366), introduced in [commit 5bf2b1544db739998121a306340631963c2ff3de](https://github.com/cursor/plugins/commit/5bf2b1544db739998121a306340631963c2ff3de), explains that reducing reasoning spend previously required changing each role by hand. The budget choice applies an effort target across the working assignments before per-role confirmation.

Jstack keeps the four labels and target levels for conceptual compatibility. It adapts model slugs to provider-specific options and explicitly resolves the scope of rerun changes and retained overrides. This does not reproduce Cursor's rule-loading mechanism or make the budget a runtime spending limit. The source pin for the shipped setup adaptation above is unchanged.

## Investigation consumer contract

The shared [investigation contract](../../../skills/jstack/jstack-setup/references/investigation.md) supports the standalone how/why consumers without activating a workflow during setup. Its evidence categories and confidence guidance derive from [pstack why](https://github.com/cursor/plugins/tree/11713c683fe4add4fd403ea880580abbc9e0875f/pstack/skills/why) at revision `11713c683fe4add4fd403ea880580abbc9e0875f`. The existing MIT notice covers this attribution. T3 Code capability checks, explicit configuration handoff and artifact ownership adapt that guidance to jstack. This additional source pin does not change the setup implementation's pin above.

## Swarm task-local resolution, 2026-10-15

The subsequent [Swarm restoration](../evaluations/swarm-restoration/README.md) adds `resolve --worker-override ARM_JSON`, limited to the `swarm workers` role. This restores the source setup step 3(c) distinction between a saved scalar default and explicitly assigned race/comparison arms. The helper validates the entire saved map first, validates the override with the existing seat/catalog rules, then returns its effective target without writing either file. The original selected config path stays in `--with-source`; the task retains the override separately. No schema, default budget, saved-model or other-role behavior changes. The accompanying configuration-contract paragraph and executable tests document the new flag. Source pins remain unchanged; the earlier setup snapshot remains historical evidence of its prior support-file hashes.

## Investigation availability, 2026-10-16

The setup entrypoint and configuration reference now identify Juan-mode's read-only Investigation playbook as available. The remaining 22 procedures are still pending. This corrects two jstack-owned availability statements; no setup procedure, model behavior or source pin changes. See the [Investigation assessment](investigation.md) and its complete source comparison.

## Prototype availability, 2026-10-16

The same two availability statements now include the throwaway Prototype procedure and identify 21 remaining routes. See the [Prototype assessment](prototype.md). Setup steps, model behavior and source pin remain unchanged.

## Trace forensics availability, 2026-10-16

The entrypoint and consumer contract now include Trace forensics and identify 20 remaining procedures. See the [Trace assessment](trace-forensics.md). Setup behavior, configuration schema and source pin remain unchanged.

## Skill-authoring availability, 2026-10-16

The entrypoint and configuration consumer note now include Authoring or modifying a skill and report 19 pending procedures. [Source comparison and evaluation](../evaluations/authoring-a-skill/README.md) cover these availability-only changes. Setup behavior, model roles, existing configuration, source pin and installation remain unchanged.

## Runtime-forensics availability, 2026-10-16

The entrypoint and configuration consumer note now include Runtime forensics and report 18 pending procedures. [Source comparison and evaluation](../evaluations/runtime-forensics/README.md) cover these availability-only changes. Setup behavior, roles, existing configuration, source pin and installation remain unchanged.

## Bug fix availability, 2026-10-16

The entrypoint and configuration reference now include Bug fix as the sixth available Juan-mode procedure, leaving 17 pending. [Bug fix comparison and evaluation](../evaluations/bug-fix/README.md) cover these availability-only edits against setup's own pin. Configuration lookup, roles and scripts remain unchanged.

## Feature availability

The Feature procedure and its shared four-part throughput checkpoint are now available. Feature brought coverage to seven playbooks with 16 pending. Configured Architect and Arena panels retain their required counts; existing settings are not expanded. The [Feature adaptation](feature.md) and [evaluation](../evaluations/feature/README.md) record source comparison, isolated two-seat execution, the one-seat limitation and remaining publication dependency.

## Refactoring availability

Setup and its configuration reference now list Refactoring as an available consumer, with eight procedures and 15 pending. This changes no setup step, role, default, resolver behavior or user configuration. See the [Refactoring adaptation](refactoring.md).

## Perf issue availability

The opening availability paragraph and configuration consumer list now include Perf issue. Nine mode procedures are available and 14 pending. Setup behavior, role assignments, existing configuration and defaults are unchanged. The [complete pinned comparison](../evaluations/perf-issue/source-comparison.json) includes the final entrypoint and exact configuration-reference diff.

## Hillclimb availability

The opening paragraph and configuration consumer list now include Hillclimb. Ten mode procedures are available and 13 pending. No setup behavior, role assignment, saved configuration or default changes. The [comparison](../evaluations/hillclimb/source-comparison.json) records both availability updates.

## Eval availability

Setup and its configuration reference now list Eval as an available consumer. Eleven procedures are bundled and 12 remain pending. Existing saved configurations, templates and resolver behavior are unchanged. Eval checks distinct candidate models and a different-family judge after configuration resolution; repeated inheritance cannot satisfy those requirements. See the [source comparison](../evaluations/eval/source-comparison.json).

## Visual parity coverage

The [Visual parity adaptation](visual-parity.md) adds the twelfth procedure, leaving eleven pending. Availability paragraphs now list it; route triggers, existing procedures, setup defaults and model resolution remain unchanged. The [evaluation](../evaluations/visual-parity/README.md) records exact screenshot comparisons and explicit missing-baseline behavior.

## Opening a PR coverage

[Opening a PR](opening-a-pr.md) adds the thirteenth procedure, leaving ten pending. Availability paragraphs and seven existing callers now reach it; original caller algorithms, roles and setup behavior remain unchanged. Publication authority remains separate from local preparation, monitoring and merging. See the [evaluation](../evaluations/opening-a-pr/README.md).

## Babysit availability

The mode now bundles Babysit and its single-pass watcher, bringing the current count to 14 available procedures and nine pending. See the [Babysit adaptation](babysit.md) and [evaluation](../evaluations/babysit/README.md). Model roles, configuration selection and source pins are unchanged.

## Shipping availability

Shipping is now the fifteenth bundled procedure; eight remain pending. See the [Shipping adaptation](shipping.md) and [evaluation](../evaluations/shipping/README.md). This changes availability and caller links only; configuration roles, selection, pins and existing adaptations are unchanged.

## Multi-phase plan availability

Multi-phase plan and its structural checker are now bundled, bringing coverage to 16 procedures with seven pending. See the [adaptation](multi-phase-plan.md) and [evaluation](../evaluations/multi-phase-plan/README.md). Configuration roles, selection, source pins and the reviewed checkpoint are unchanged. Execution through either Autopilot or Orchestrate remains unavailable.

## Session pickup availability

Session pickup is now the seventeenth procedure, with six pending. See its [adaptation](session-pickup.md) and [evaluation](../evaluations/session-pickup/README.md). Model roles, configuration lookup, pins and reviewed checkpoint are unchanged.

## Pause safely availability, 2026-10-17

Availability now includes Pause safely, bringing the bundle to 18 procedures with five pending. The [adaptation record](pause-safely.md) and [evaluation](../evaluations/pause-safely/README.md) cover the new procedure. This does not activate juan-mode, change model roles or advance upstream pins.

## Worktree cleanup availability, 2026-10-17

Availability now includes Worktree cleanup, bringing the bundle to 19 procedures with four pending. The [adaptation record](worktree-cleanup.md) and [evaluation](../evaluations/worktree-cleanup/README.md) cover the procedure and auditor. Model roles, source pins and reviewed checkpoint are unchanged.

## Autonomous run availability, 2026-10-17

Availability now includes Autonomous run, bringing the bundle to 20 procedures with three pending. The [adaptation record](autonomous-run.md) and [evaluation](../evaluations/autonomous-run/README.md) distinguish finite execution from unattended continuation and required review. Model roles, source pins and reviewed checkpoint are unchanged.

## Autopilot-full availability, 2026-10-17

Availability now includes Autopilot-full, bringing the bundle to 21 procedures with two pending. The [adaptation](autopilot-full.md) and [evaluation](../evaluations/autopilot-full/README.md) preserve owner-run merges, root verdicts and named operator holds while recording T3 watch, scheduling and cancellation constraints. Model roles, source pins and reviewed checkpoint remain unchanged.

## Autopilot-stack availability, 2026-10-17

Availability now includes Autopilot-stack, bringing the bundle to 22 procedures with Orchestrate pending. The [adaptation](autopilot-stack.md) and [evaluation](../evaluations/autopilot-stack/README.md) preserve root-owned topology and operator-owned landing, with explicit T3 task, watch and scheduling constraints. Model roles, source pins and reviewed checkpoint remain unchanged.

## Orchestrate availability, 2026-10-18

The introductory coverage sentence now includes Orchestrate. Setup steps, configuration resolution, roles, saved settings and model options are unchanged. See the [release assessment](../evaluations/orchestrate-release/README.md) and [pinned-source comparison](../evaluations/orchestrate-release/source-comparison.json).

## Investigation write boundary, 2026-10-20

The shared `references/investigation.md` contract now handles a caller forbidding all file writes, including temporary catalogs. Use the canonical resolver through a verified write-free transport when available; otherwise report incomplete preflight and an unrun delegated phase, preserving preliminary findings. This clarifies the existing authority and failure boundary after an observed Claude run replaced the required explainer with coordinator analysis. It adds no resolver API or guaranteed write-free transport. The normal catalog-file route, whole-configuration validation, model choices and child counts are unchanged. See the [cross-provider trial and boundary assessment](../evaluations/investigation-write-boundary/README.md).

## Runtime-provided capability files, 2026-10-20

The local `references/t3-code.md` now covers a runtime supplying the complete current capability response as a file. Parse that exact response, copy its unwrapped payload into owned scratch and verify equality before validation. Preserve the runtime-owned file. A Cursor trial exposed a 120,271-byte response whose exact byte copy supported canonical preflight and the saved explainer; repeated attempts to transfer it through model-visible text were unnecessary. See the [read-recording and integration assessment](../evaluations/provider-discovery/README.md#read-recording-and-presentation-check).

At setup's pin `ccb5507cec1546dc88135c1139c811e6c59115ba`, `pstack/skills/setup-pstack` contains only `SKILL.md`, with no corresponding T3 transport reference. This is a narrow runtime adaptation in an existing local support file. The final entrypoint, seven setup steps, roles, resolver, model choices and checkpoint remain unchanged. The byte-copy mechanism was verified before adding this guidance; improved agent compliance with the new paragraph has not been measured.

## Exact capture and durable recovery, 2026-10-21

A fresh authoring-path trial read the merged reference but added an unsupported `none` reasoning option while copying an inline catalog. Structural checks and canonical preflight passed; independent comparison rejected the capture. The T3 reference now makes exact source comparison the acceptance criterion and reports an unverifiable transfer as incomplete. It also documents the demonstrated supported-history route for recovering the same complete capability call, retaining source identity/time and rejecting truncated or unavailable evidence. The [trial and recovery assessment](../evaluations/provider-discovery/README.md#merged-guidance-trial-and-exact-recovery) preserves the original failure separately from successful recovery.

This changes only the existing T3 support reference, which has no counterpart at setup's unchanged source pin above. Setup's entrypoint, seven steps, roles, resolver and saved models remain unchanged. The first recovery tested an explicitly identified prior observation. A [fresh self-capture follow-up](../evaluations/provider-discovery/README.md#fresh-self-capture-follow-up) then verified the child's own current observation without a parent-supplied source identity, followed by correct preflight. That run exceeded its read scope, so overall protocol completion and improved reliability remain unproven. This follow-up adds research evidence only. No new script, model role or provider fallback is added.

The later [scoped repeat](../evaluations/provider-discovery/README.md#scoped-capture-and-integrated-repeat) passes exact capture, canonical preflight and read-scope review. An integrated run separately verifies current capture, canonical configuration resolution and the actual saved Codex/high explainer dispatch. Its mode-read/task-list evidence and directory listings leave the full protocol qualified. These assessments add no operational changes and do not establish a reliability improvement caused by the guidance.

The [mode/task-list follow-up](../evaluations/provider-discovery/README.md#complete-mode-and-host-task-list-follow-up) verifies complete mode retrieval and actual four-step completion with another correctly configured explainer. Its capture remains exact, while old-cache access, an extra temporary output and partial setup-entrypoint reading leave the full test incomplete. No setup procedure, model setting or transport rule changes follow from this evidence.

## Formal verification offer, 2026-10-25

Compared the full final entrypoint with [setup-pstack at `99b609a72323b70204eab407c622f436e858e112`](https://github.com/cursor/plugins/blob/99b609a72323b70204eab407c622f436e858e112/pstack/skills/setup-pstack/SKILL.md). Step 8 now follows the unchanged app-verification offer. It retains upstream's existing-formal-skill check, once-only question, acceptance handoff and decline behavior. The introduction and closing scope sentence now describe both optional tasks. The four budget labels, 17-role map, JSON resolver, scope precedence and steps 1-6 are unchanged.

The jstack substitutions follow the existing step-7 runtime contract. Discover the actual generator from the current catalog or an explicit source path, respect host invocation restrictions and preserve the target project and requested proof scope. Missing tools or generators never authorize installation, another model or a substitute generator. A missing generator yields a manual installation command and an optional-task gap while model setup remains complete. The check is read-only and independent of the app offer, and an already requested task needs no repeated approval. Report the generator's actual result or draft separately. Existing formal support is not silently maintained or replaced.

The [setup guide](../../../skills/jstack/jstack-juan-help/docs/guide/01-setup.md#accept-the-verification-offers-or-dont) includes the matching user choice. The manifest watches `pstack/skills/create-formal-verification-skill` as the new dependency. Original adoption pins and the reviewed checkpoint remain unchanged. See the [bounded offer evaluation](../evaluations/setup-formal-offer/README.md); it tests post-save routing with a generator double, not a live proof or a full setup run.

## Role retirement, 2026-11-20

Compared with [setup-pstack at `aaeb0ea3a0584995aa8f55ce44c6c5259414b896`](https://github.com/cursor/plugins/blob/aaeb0ea3a0584995aa8f55ce44c6c5259414b896/pstack/skills/setup-pstack/SKILL.md), approved in the [upstream update review](../upstream-reviews/2026-11-01.md#upstream-update-through-aaeb0ea-2026-11-20). Upstream step 2 treats a line for a retired role as stale and drops it, and step 3(c) lists each dropped line. Jstack now retires seven of upstream's eight roles: `how explorer`, `how explainer`, `why investigators`, `why synthesizer`, `reflect tooling`, `reflect judgment, divergent, synthesizer` and `architect runners`. Their skills now run on the parent model, which jstack expresses as an inherited target. `hardest tasks` stays until the mode-core batch decides it. The registry, template, inline step-5 example and both configuration references now list 10 roles, and `architect runners` is no longer a panel in `models.py` or the juan-mode preflight.

Compatibility rule: a saved file whose roles are exactly the 10 current roles plus any subset of the retired ones stays valid. `validate` ignores the retired values, including stale seats, and reports the keys as `retiredRoles`. `resolve` refuses a retired role with a message naming the inherited parent model; the CLI's `--role` choices list only current roles. `write` saves without the retired keys and reports `droppedRetiredRoles`, so setup shows what it dropped as upstream does. Nothing rewrites a saved file automatically. Any other missing or extra role still fails, because jstack keeps whole-map validation and reports unknown roles instead of dropping them.

Retained jstack differences: `inherit-parent` defaults, the four budget labels including `unlimited`, and no model substitution. Upstream's xhigh cap, default slugs and old-default rewrites are not part of this change. Executable checks cover a legacy 17-role file with a stale retired seat, validation and write reports, retired-role resolution, unknown-extra and missing-current failures, and preflight resolution of a current role from a legacy file.

## Live catalog option shape and hidden models, 2026-12-04

A user setup on omarchy-mac found that `validate` crashed with `KeyError: 'type'` on the first concrete seat with an option. The helper still expected the old catalog shape, `{"id", "type": "select"|"boolean", "options": [{"id"}]}`. T3 Code now advertises `{"id", "values": [...], "default"?}`, where values are strings or booleans and `default` may be missing. `resolve` validates the whole file first, so every consumer (Arena, Interrogate, Swarm and Juan-mode delegation) failed at startup against a current catalog.

`validate_seat` now checks each option against `values`. The value must be one of them with the same type, so `"true"` does not match `true` and `1` does not match `true`. Sentinels such as `t3:default` and `default` are ordinary values. The old shape is dropped rather than normalized, because only test fixtures used it. An option without a nonempty `values` list of strings or booleans now fails with an `unsupported catalog shape` error instead of a `KeyError`.

The default `orchestrator_capabilities` call returns a short list, and each provider reports `omittedModels`. A saved seat on a hidden model therefore failed as unavailable. The new `catalog-merge BASE SEARCH... --output FILE` command adds models from `search` responses. It copies entries unchanged and deduplicates by provider and model ID. It fails on a provider absent from the base or on a model whose entries differ, which would mean the payloads came from different catalogs. When the provider reports hidden models, the unavailable-model error now says the model may only be hidden and names the search and merge steps. Setup step 4 and the T3 and configuration references describe the procedure. Setup-pstack has no helper, so this is jstack-only behavior; no upstream text changed.

Checks:

- 30 setup tests pass. The new ones cover a string select, a boolean, a missing default, the `t3:default` sentinel, an invalid value, a boolean sent as a string or as `1`, a string option sent as a boolean, four unsupported shapes including the old one, the hidden-model hint, the merge rules, malformed catalog entries and the command-line merge-then-validate path.
- 17 Juan-mode preflight tests pass with the live-shape fixture.
- Against a real catalog captured on Orbit, plus `search` responses for `gpt-6-astra`, `gpt-6.1-sol` and `claude-sonnet-5-5`, main reproduces `configuration ...: 'type'`. The fix validates, writes and resolves a configuration using the seat shapes from the report: claudeAgent `effort`, cursor `reasoning` and `reasoning_effort`, grok `fastMode` and `contextWindow`, a Mythos `default` effort and an OpenCode `t3:default` variant.
- Orbit's own saved file still fails, correctly. Its Codex `gpt-6.1-sol` and `gpt-6-astra` seats are not returned by a Codex search, because those models are now offered under `cursor`. The saved file was read, not changed. The omarchy-mac configuration was not available here.

## Orchestrate retirement, 2026-12-05

The introductory coverage sentence drops Orchestrate after batch 4 retired it; see the [batch 4 record](../evaluations/upstream-batch-4-2026-12-05/README.md). Setup steps, the ten roles including `hardest tasks`, configuration resolution and saved settings are unchanged.
