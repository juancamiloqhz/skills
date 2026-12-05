# Juan-mode adaptation

The [2026-10-15 naming decision](../skill-names.md) additionally changes this package's local identity and callers. Its upstream identity, procedure and revision pin remain as recorded below.

Adapted from [poteto-mode](https://github.com/cursor/plugins/blob/11713c683fe4add4fd403ea880580abbc9e0875f/pstack/skills/poteto-mode/SKILL.md) at `11713c683fe4add4fd403ea880580abbc9e0875f`. The 2026-10-14 entrypoint restoration follows the [fidelity policy](../upstream-fidelity.md). [Comparison and evaluation](../evaluations/mode-restoration/README.md) distinguish restored instructions, runtime substitutions and pending implementation. The pin and reviewed checkpoint remain unchanged.

## Current playbook coverage

All 22 playbook procedures are available with bounded evaluations. Orchestrate shipped as a 23rd procedure from 2026-10-18 ([release](../evaluations/orchestrate-release/README.md)) until batch 4 retired it on 2026-12-05, following upstream. The entrypoint now follows upstream's mode core at `aaeb0ea3a0584995aa8f55ce44c6c5259414b896`; see [Batch 4 mode core](#batch-4-mode-core-2026-12-05). The [complete coverage audit](../coverage-audits/2026-10-18/README.md) distinguishes this old-pin implementation milestone from current upstream parity: 32 mode paths have changed since the recorded pin. The restoration tables and staged additions below are historical records; their pending counts are not current availability statements. Source pins and the reviewed checkpoint remain unchanged.

## Current principle summaries

The [2026-10-18 principle update](../evaluations/principle-behavior-updates/README.md) adopts the Attack the Premise, Fix Root Causes and Test Behavior Not Implementation summary lines from poteto-mode at `0148b78c56c72a1b8412055913c79f767095b217`. Make Operations Idempotent already matches that source summary. The four corresponding standalone leaves are updated together. These exact-line changes leave routing, activation, delegation and every other mode instruction unchanged; they do not claim the whole mode is current.

## Receiving-chat coordination, 2026-10-19

The [coordinator update](../evaluations/playbook-coordinator/README.md) adopts the rule from `0148b78c56c72a1b8412055913c79f767095b217` that the chat receiving the mode runs the playbook. Ordinary children take assigned steps or bounded subtasks, rather than receiving the complete playbook as their job. The execution brief now names that assignment explicitly. Specialized routed helpers still own their child briefs.

The source's new absolute-path instruction is already satisfied by the ordinary-child brief in Subagents and the execution reference. Jstack retains catalog discovery because independently installed skills need not be siblings. Source naming/metadata changes remain covered by the portable name and until-opt-out adaptations. Its three changed principle summaries were adopted earlier. The adaptive effort/speed rule remains deferred under the existing exact-configuration policy. The linked evaluation accounts for the complete entrypoint delta; it does not update the other mode paths or establish full runtime parity.

## File accounting

| Source | Local disposition |
| --- | --- |
| `pstack/skills/poteto-mode/SKILL.md` | `skills/jstack/jstack-juan-mode/SKILL.md`. Restore Non-negotiables, Principles, Autonomy, Subagents, Writing the reply, Comments and Playbooks in the original order. The 23 inline route entries retain their source order and examples. Differences below. |
| `pstack/skills/poteto-mode/references/bugbot-triage.md` | Same relative reference under juan-mode. Restore the complete rubric and all learned patterns. Add only a pending-Babysit and task-authority qualification in the introduction. |
| `pstack/agents/poteto-agent.md` | Context dependency. Its full-mode and applicable-leaf reads become explicit ordinary-child brief instructions in Subagents and `references/execution.md`; no unsupported Cursor wrapper is packaged. |
| Remaining 43 files under upstream mode | Pending procedures or tooling, including all 23 playbooks. The comparison inventories their paths and hashes. This PR does not port or certify their algorithms. The [foundation audit](../fidelity-audits/2026-10-13/foundation.md) retains the detailed backlog. |
| `pstack/LICENSE` | Distributed juan-mode LICENSE remains byte-identical, including Lauren Tan's copyright. |

The previous jstack `references/routes.md` summary is removed; the original inline list owns routing again. Jstack's five support files remain: activation, configuration and execution references, preflight helper and its tests. Preflight code, tests and configuration reference are unchanged. Historical evaluations still describe their original files and tool capabilities.

## Entry-point differences

| Section | Difference and concrete reason | Verification or remaining limit |
| --- | --- | --- |
| Frontmatter and introduction | Rename Poteto to Juan-mode and describe explicit activation until opt-out. Omit Cursor's mode/icon/color/reminder metadata and manual-invocation flag. Reading for authoring or a child brief does not activate persistent state. | Until-opt-out is the [user's recorded requirement](../decisions.md#names-and-scope). Active continuation/catalog use needs the existing shared-package [invocation exception](../evaluations/investigation-restoration/alignment-review/README.md#invocation-metadata); it does not reproduce upstream explicit-only metadata. Live cross-provider discovery, compaction and restart remain unverified. |
| Availability | Identify the 23 missing procedures and required helper gaps before execution; continue independent authorized work without inventing workflow support. | Restores triggers without falsely enabling absent code. Routing exercises inspect these disclosures; no playbook is marked implemented. |
| Non-negotiables | Restore every source trigger, empirical-question classification, throughput checkpoint requirement, helper selection, surface proof, benchmark gate and long-work decision trail. Replace Cursor `AskQuestion` and built-in `create-skill` with the host question mechanism and available skill-creator package. | The missing Prototype/Feature/Bug-fix procedures remain explicit. Their absence does not justify asking the user to decide an observable fact. |
| Helper discovery | Use catalog or explicit authoring paths, verify intended package identity and preserve selected config/task boundaries. Restore no-comments as a required gate instead of replacing it with generic review. | Technical-writing, no-comments and benchmark-checklist are not packaged yet; Deslop/control helpers are external. Missing gates remain incomplete. A project verifier is useful evidence, not proof of equivalent external control tooling. Manual install commands apply only to actual jstack packages. |
| PR triggers and Bugbot | Preserve Babysit status routing and Shipping's independently verified contiguous run. Use parent-owned T3 watches/wakes instead of polling/phase-agent `drive`. Restore the whole triage reference, with external replies/resolution conditional on user authority. | Actual `watch_pull_request` semantics are a host substitution, not evidence that missing readiness-classification tools exist. This correction performs no Bugbot replies or resolutions. |
| Broken-skill repair and Autonomy | Isolate a broken skill's repair, but create/publish its PR only within existing authority. Keep reversible in-scope autonomy, explicit user checkpoints and candor. Omit source's blanket team-chat/ticket authority; merge/install/scheduling remain separate. | Developer/user task boundaries override upstream's broader external-action grant. No extra approval is needed for already authorized work. |
| Principles | Keep all five inline groups, 24 summaries and full-leaf requirement from the previously restored version. Retain jstack catalog identity, manual installation and scoped-leaf qualification. | All 24 leaf bodies are separately maintained; this correction changes none. Principle decisions are named only after reading their leaves. |
| Subagents | Replace Cursor `Task`/wrapper/default-model mechanics with canonical jstack preflight, configured roles, inherited null targets and supported native/T3 tools. Ordinary children read the full style; specialized helpers keep their own briefs. Restore freshness for all new work, not just reviews. | No paid fallback or changed settings. Same-model contexts are not family diversity. Fresh ordinary-child evaluations cover actual fixture execution; separate worktree execution remains untested by this PR. |
| Reply and Comments | Restore the full source sections. Add accurate incomplete/paused/cancelled reporting and persistence-after-completion reminder. | Bounded child reports retain actual proof, limits and principle choices; no claim of full playbook replies. |
| Playbooks | Restore verbatim step copying and visible skipped steps for available procedures. Restore Figure-it-out priority for large/cross-cutting/unattended tasks even when a narrower playbook fits; standing programs still route to Orchestrate. Preserve planning-only and user checkpoints. Rename provider-restart example and gate Opening a PR on publication authority. | Missing narrower procedures alone do not justify a custom fallback. All procedures remain pending, so live todo copying from an implemented playbook is not tested. |

## Execution and activation references

`references/activation.md` now distinguishes the ordinary child's required full-style read from persistent mode activation and bounded authority. Other activation semantics are unchanged. `references/execution.md` adds that read to the brief, extends default freshness to new work/fixes/retries/queue items, and retains the stronger T3 rule that every delegated review round is fresh. A non-review reuse exception names expensive live state; stop/hold messages are not new work.

The old claim that T3 `delegate_task` has no workspace-binding option is obsolete. The current callable tool and injected host contract provide `isolation: "worktree"`. A child needing a separate checkout must use that option. It starts from the parent's local commit, completes project setup and does not copy uncommitted edits. Prompt paths and manual `git worktree add` are not substitutes for app binding. Shared checkouts remain suitable for bounded reads or serial writes; parallel writes still require ownership and demonstrated tool behavior. This is a current-tool contract correction, not a new all-provider isolation claim.

The manifest now watches `pstack/agents/poteto-agent.md` as context. Setup, Arena and Swarm remain the next scopes in fidelity group 7. Their unresolved defaults, validation and race choices are not changed here. This is not an official Cursor, pstack or T3 Code integration.

## Control CLI dependency

The matching-control trigger now discovers standalone `jstack-control-cli` for terminal apps while retaining external Control UI. The dependency paragraph distinguishes those packages. [Control CLI adaptation and caller comparison](control-cli.md) cover both changes; all route procedures and availability counts remain unchanged.

## Deslop dependency

The pre-commit trigger now discovers standalone `jstack-deslop` instead of the external Cursor plugin name. The dependency paragraph keeps Control UI external and identifies both shipped helpers. [Deslop adaptation and caller comparison](deslop.md) cover the two caller changes; all five procedures and the 18 pending routes remain unchanged. This supersedes the earlier table's external Deslop disposition.

## Bug fix availability

[Bug fix](bug-fix.md) is the sixth procedure. Availability lists and setup now agree on six available and 17 pending. The helper list adds `jstack-tdd`, and the dependency paragraph no longer labels Bug fix's reproduction exception unavailable. Runtime and Trace forensics may hand an authorized fix to this procedure; Perf issue remains pending. The manifest adds TDD and Sequence Work into Verifiable Units as caller context. No other route trigger or helper algorithm changes.

## Feature availability

The Feature procedure and its shared four-part throughput checkpoint are now available. Feature brought coverage to seven playbooks with 16 pending. Configured Architect and Arena panels retain their required counts; existing settings are not expanded. The [Feature adaptation](feature.md) and [evaluation](../evaluations/feature/README.md) record source comparison, isolated two-seat execution, the one-seat limitation and remaining publication dependency.

## Refactoring procedure

The [Refactoring adaptation](refactoring.md) adds the eighth available procedure, with 15 pending. Mode availability links now include it; routing triggers and the shared Feature checkpoint remain unchanged. See the [source comparison and evaluation](../evaluations/refactoring/README.md).

## Perf issue procedure

The [Perf issue adaptation](perf-issue.md) adds the ninth procedure, leaving 14 pending. The availability paragraphs add its existing route. Runtime forensics and Trace forensics may now hand an authorized fix to Perf issue. No helper algorithm, model role, watch or source pin changes. See the [source comparison and evaluation](../evaluations/perf-issue/README.md).

## Hillclimb procedure

The [Hillclimb adaptation](hillclimb.md) adds the tenth procedure, leaving 13 pending. The two availability paragraphs add its existing route. Its per-attempt data uses the shared trail format, and the manifest adds direct context for Show me your work and Build the Lever. Other routes and helper algorithms remain unchanged. See the [comparison and bounded evaluation](../evaluations/hillclimb/README.md).

## Eval procedure

The [Eval adaptation](eval.md) adds the eleventh procedure, leaving 12 pending. It preserves all seven steps and the source blinding rules, using configured model diversity and scoped run evidence. Its specialized child briefs keep orchestration metadata private. Other routes and helper algorithms remain unchanged. See the [bounded evaluation](../evaluations/eval/README.md).

## Control UI dependency

The UI trigger now discovers standalone `jstack-control-ui`, and the dependency paragraph lists both shipped control helpers. The [Control UI adaptation](control-ui.md) accounts for these two caller changes and the full helper source. No playbook route or existing procedure changes; Visual parity remains pending.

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

## Orchestrate state helper, 2026-10-17

The [runtime foundation](orch-runtime.md) adds the upstream store and CLI under `scripts/orch`, using the existing read-only dependency check. Its [evaluation](../evaluations/orch-runtime/README.md) records local persistence and lock behavior separately from untested coordinator recovery. Orchestrate remains unavailable and the playbook count stays at 22.

## Orchestrate GitHub frontier, 2026-10-17

The [frontier adaptation](orch-frontier.md) replaces Graphite discovery with a required explicit PR list, verified GitHub state, published Git refs and parent ancestry. Its [evaluation](../evaluations/orch-frontier/README.md) covers rejection without record changes and separates live reads from modeled races. Store formats remain unchanged. Orchestrate is still unavailable pending completion reconciliation and coordinator recovery; there are still 22 procedures.

## Recoverable Orchestrate inbox, 2026-10-17

The [inbox adaptation](orch-inbox-recovery.md) adds claim/ack commands and one current batch manifest. Its [evaluation](../evaluations/orch-inbox-recovery/README.md) demonstrates replay after a killed local holder and cleanup after filesystem refusal. It does not claim T3 lifecycle recovery or exactly-once classification. Orchestrate remains unavailable; task/result reconciliation and verifier precedence are next.

## Completion reconciliation, 2026-10-17

The existing execution reference now specifies [coordinator acceptance](completion-reconciliation.md) for `orch` batches: task/run identity, liveness, repeated or stale results, current artifacts and verifier precedence. Its [paired evaluation](../evaluations/completion-reconciliation/README.md) passed both updated and previous contracts, without proving a benefit or live T3 recovery. No runtime schema or automatic classifier is added. Orchestrate remains unavailable pending the final procedure and pilot/recovery validation.

## Orchestrate procedure draft, 2026-10-17

The [draft procedure](orchestrate.md) preserves upstream structure and connects the existing runtime, frontier and completion contracts to T3 delegation. It remains unavailable as a route. The [bounded evaluation](../evaluations/orchestrate-procedure/README.md) separates planning cases and actual authoring-child delivery from the still-required implementation/verification/landing pilot and host-restart trial.

## Orchestrate availability, 2026-10-18

The availability text now includes Orchestrate, completing 23 procedures. The standing-program trigger is unchanged; its former draft block is removed. No activation, role selection or authority behavior changes. See the [release assessment](../evaluations/orchestrate-release/README.md) and [pinned-source comparison](../evaluations/orchestrate-release/source-comparison.json).

## Batch 4 mode core, 2026-12-05

The entrypoint now follows poteto-mode `SKILL.md` at `aaeb0ea3a0584995aa8f55ce44c6c5259414b896` (decision `2026-11-20-mode-core`). The manifest pin `adaptedFrom` stays `11713c683fe4add4fd403ea880580abbc9e0875f` until the batch is merged and recorded. The [batch 4 record](../evaluations/upstream-batch-4-2026-12-05/README.md) holds the source comparison and behavior checks. User decision for this batch: "retire Orchestrate, decline worker.md, keep hardest tasks".

Adopted from upstream: the eleven short triggers, with the first-message goal restatement and the one-line data-shape, prose, cleanup, measurement, PR-status, bot-review and decision-trail routes; the shorter Writing the reply paragraph; removal of the Comments section, the skip-reason rule, the throughput-checkpoint and broken-skill triggers, the How route and the per-playbook descriptions; the bare playbook list in upstream order with "Authoring a skill" as its name; figure-it-out for large, cross-cutting or unattended work and for tasks no playbook fits; the shorter fresh-subagent rule; and removal of the Orchestrate route.

| Area | Retained jstack difference | Reason |
| --- | --- | --- |
| Introduction | Activation until opt-out and the conversation-state reference. Catalog discovery by exact `jstack-` name, package identity, manual install commands and incomplete gates replace upstream's sibling-path line. | Recorded naming and activation decisions; independently installed packages need not be siblings. |
| Child kickoff trigger | Upstream's trigger tells every agent to read `worker.md` first. Jstack keeps the same slot but names this `SKILL.md`, read in full, plus the execution brief fields. Routed workflow skills keep their own briefs. | worker.md declined (below). Jstack children already read the full mode. |
| Trigger names | Helpers use their `jstack-` names. `/deslop`, `control-ui` and `control-cli` from `cursor-team-kit` become the shipped `jstack-deslop`, `jstack-control-ui` and `jstack-control-cli`. The PR-status trigger names an unrelated same-name host skill instead of Cursor's built-in. | Naming decision and actual T3 catalog. |
| Bot review trigger | Adds "within the requested review and reply authority". | Replies and resolutions are external actions governed by task authority. |
| Principles, Autonomy | Unchanged from the previous jstack adaptation. Upstream did not change these sections in this range. | No source change. |
| Subagents | Keeps the T3 ordinary-child rule, configured preflight, saved roles, `hardest tasks` routing and "a different model" for second opinions. Upstream's Opus-first defaults, Fable exception, xhigh cap, `-fast` slug rule and vendor-based second opinion are not adopted. | User decision: keep `hardest tasks`. Batch 5 owns model routing, the xhigh cap and the vendor judge (`2026-11-20-model-routing`, `2026-11-20-review-vendor`). |
| Fresh subagents | Adds "Name that retained state" and "T3 delegated review rounds always use a fresh task". | T3 orchestration contract for review rounds. |
| Writing the reply | Adds one sentence distinguishing completed, incomplete, blocked, paused and cancelled work, naming unverified runtime claims, and noting that completion leaves activation intact. | Recorded activation and honest-completion requirements. |
| Playbooks | Each list entry is a relative link instead of a bare name. "Copy its steps into the host task list" replaces the todolist tool. Adds "Preserve a planning-only request or named checkpoint through that route". | `scripts/jstack/check_docs.mjs` requires the mode to link every playbook file. Host tool naming. Explicit user checkpoints. |

**worker.md declined.** Upstream adds `poteto-mode/worker.md`, an operator-rules file every kickoff must load first. The user declined it for jstack. Jstack children already read the full mode, so the file adds no reach. Its clauses also conflict with jstack authority rules: "Open every PR ready for review, never as a draft" overrides an explicit draft request; "Never call a tool that shows a person a question" and "Stop only for a deploy, deleted data, a force-push to a shared branch, or a message to someone outside the run" remove user checkpoints and the merge, install and publication gates; "Add no check, gate, sign-off or review round above it" conflicts with required verification gates. Reopen only with a user decision and a jstack-authority rewrite.

The `hardest tasks` role and its routing stay exactly as before; setup still saves ten roles.
