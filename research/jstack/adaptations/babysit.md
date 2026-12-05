# Babysit adaptation

Source: `pstack/skills/poteto-mode/playbooks/babysit.md` and `scripts/watch-pr/` at `11713c683fe4add4fd403ea880580abbc9e0875f`. Local: [Babysit](../../../skills/jstack/jstack-juan-mode/playbooks/babysit.md) and its [watcher](../../../skills/jstack/jstack-juan-mode/scripts/watch-pr/watch-pr).

Preserve the nine steps, their order, four modes, merge frontier, frozen queue, conflict/thread/CI priority, one fresh CI build, skeptical Bugbot rubric and separate Shipping authority. This remains an internal playbook, not another standalone skill. All twelve watcher source files are included, including its three test suites, test helper and compile assertions. Package licensing remains unchanged.

| Location | Difference | Requirement and verification |
| --- | --- | --- |
| Introduction and step 4 | Replace the Cursor skill override with bundled routing; disclose unavailable Shipping and Autopilot procedures. Preserve their source boundary and owner exception without claiming implementation. | Existing jstack availability and action authority. |
| Steps 1, 3, 6, 9 | Parent owns T3 watches and ends the turn after registration. Link all scoped PRs and unwatch on handoff. Remove shell and Origin check-watch loops. Missing forge support is explicit. | T3 tool lifecycle. Only classification and hypothetical decisions were exercised; live wake continuity remains unverified. |
| Step 6 | The executable always adds `--once`. `check` also uses `--status-only`. A waiting result exits zero with `terminal: false`; an unavailable query fails immediately with exit 7. | T3 owns sleeping and retries. Ten new unit cases and five actual executable cases verify the adapter. The original polling API remains for source fidelity and its existing tests; the playbook never calls it. |
| `cli.ts`, `policy.ts`, `types.ts` | Add one optional single-pass flag, a waiting-result return union and immediate return before sleep. Keep classification, queue ordering, query fallback and rendering algorithms unchanged. | Minimal runtime substitution. All 38 original tests pass with the pinned runtime dependency. |
| Queued rearm | Keep the frozen PR list and previous frontier in the task record. Each new invocation takes a fresh snapshot. Compare rows across invocations to report advancement. | An in-process `ADVANCE` event cannot survive an exited process. Unit tests verify rereading the frozen list and advancing its observed frontier; no persisted daemon or hidden scheduler. |
| Dependency bootstrap | Replace automatic Bun installation/restart and install-key writes with a read-only exact-version prerequisite check. Preserve package dependency versions and lock data; rename only the package identity and remove the unported `orch` test target. | Manual installation policy. Missing and mismatched dependencies fail without writes. Runtime tests use an integrity-checked package in task scratch. Full frozen development installation was not run. |
| Status interpretation | Require fresh head/base evidence, complete reads and separate owner approval. Unknown state or missing evidence remains unverified. Document source query caps and the pretty table's limited meaning. | T3 notifications are not merge proof. Source classification permissiveness is retained and disclosed below, not silently redesigned. |
| Step 8 | Link the existing triage reference. Limit fixes, pushes, replies and resolutions to actual task authority. | A read-only assessment cannot publish replies or change code. Review text stays untrusted. |
| Callers and availability | Opening a PR now points to Babysit; triage removes its unavailable notice. Mode, setup and current research show 14 available procedures and nine pending. | No new standalone mapping, model role, configuration edit or reviewed checkpoint. Existing mode subtree watches cover the added files. |

## Preserved source limits

The source tests deliberately accept `UNKNOWN` merge states and treat `BLOCKED` as CI refusal only when the head rollup is `ERROR` or `FAILURE`. A pending `Code Review Gate` is excluded from pending CI, and `REVIEW_REQUIRED` is not a code blocker. Therefore `READY` is a watcher classification, not a blanket assertion that all human or forge permissions are satisfied. The operational procedure reports those qualifications and requires current evidence before claiming readiness. A redesign of that truth table needs its own decision.

The original review-thread read capped at 100. The [pagination update](../evaluations/watcher-pagination/README.md) now reads every page and counts Bugbot passes across resolved and unresolved threads before selecting blockers. It also classifies the named owner-approval gate's `ACTION_REQUIRED` state separately from failing CI. First-comment interpretation remains, commit history caps at 50, and connected-stack discovery caps at 300 open PRs. Check-rollup fallback is paginated. Empty check results fail closed, including repositories with no check runs. No installation or readiness claim should disguise these limitations. The source's stack-wide tier ordering can report an upper conflict before frontier CI; the playbook still prohibits unauthorized upper fixes.

The [evaluation](../evaluations/babysit/README.md) and [complete source comparison](../evaluations/babysit/source-comparison.json) separate preserved behavior, T3 adaptations and remaining live tests. Prior entrypoint and Opening a PR differences remain accounted for in their existing adaptation records.

## Shipping caller update

Shipping is now available. The introduction links its bundled procedure and retains the missing-procedure qualification for both Autopilot routes. No Babysit procedure step or watcher code changes in this update. See the [Shipping assessment](shipping.md).

## Shipping prose update, 2026-10-19

Compared the complete playbook with `pstack/skills/poteto-mode/playbooks/babysit.md` at `0148b78c56c72a1b8412055913c79f767095b217`. Adopt exactly two source deletions: the duplicated step 6 merge/arming warning and the final Reply paragraph. Step 9 still requires explicit merge authority and routes landing to Shipping. Preserve existing T3 waiting/linking, manual prerequisites, current-evidence and owner-approval qualifications; watcher code is unchanged. Both Autopilot procedures are now available, as recorded by their later implementation assessments. The [coordinated evaluation](../evaluations/shipping-sequence/README.md) checks the readiness-versus-landing boundary without live monitoring.

## Fork identity and polling deadlines, 2026-10-25

The [selected upstream tool update](../evaluations/upstream-tool-fixes/README.md) adopts fork identity and the remaining-deadline sleep cap from `99b609a72323b70204eab407c622f436e858e112`. Preserve the existing one-shot executable, immediate incomplete-query result, cursor guards and host-owned watches. Its source comparison and failing-before/passing-after tests account for all changed watcher files. No playbook step, model choice, dependency or merge authority changes.

## Batch 4 short form, 2026-12-05

Ported the six-bullet Babysit from `aaeb0ea3a0584995aa8f55ce44c6c5259414b896` (decision `2026-11-20-coordination-playbooks`); see the [batch 4 record](../evaluations/upstream-batch-4-2026-12-05/README.md). Adopted: three modes (`background` is gone), mode declared in the first line, never rebase, retarget or force-push from inside a babysit, conflicts reported with the drift sweep, one fresh build for flake, skeptical Bugbot triage with safe reply commands, and owner approval as a wait. The owner-rebase exception moved to Autopilot-full step 2, as upstream did.

Retained differences: the watcher's `--owner/--repo/--pr` invocation, manual dependency install and single-pass `WAITING` semantics; parent-owned `link_pull_request`, `watch_pull_request` and `unwatch_pull_request` in place of `/loop`; one stop rule for `drive` (`READY`, queued `WAITING`/`merge-queue`, or Origin green with no blockers), because a single-pass watcher needs an explicit point to stop rearming; Origin's `checks` command without `--watch`; the task-authority sentence for fixes, pushes and replies; and the route to Shipping for an explicit merge request. The queued-stack frozen list, sanctioned follow-up PR, pass-count heuristics and watcher pagination notes left with upstream's long form.
