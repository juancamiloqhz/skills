### Autopilot-stack

Run the [Autopilot-full](autopilot-full.md) playbook, but do not merge. Reading this internal procedure for authoring or evaluation does not start a program.

1. **In place of step 5, stop at verified.** Stop when each PR is verified and green at its current head, then hand the PRs to the operator. After the handoff, nobody pushes without the operator's go. Every loop tick prompt names this file, so each tick sees the no-merge rule. Under this route no root or owner merges, closes a PR or arms auto-merge, even under a broader full-autonomy grant. Publish verdicts only within existing PR-comment authority, otherwise keep them in the root record. The operator's separate request may start [Shipping](shipping.md). The handoff alone does not.
2. **Stack a PR only when it builds on another PR.** This is the one exception to step 3. Base the PR on the other PR's branch in place of trunk, per [Opening a PR](opening-a-pr.md). In place of step 2's rebase onto trunk, each PR rebases onto its parent PR's branch, and the stack root rebases onto trunk. A new head on the lower PR restacks the PRs above it, and a PR whose `git patch-id` the restack leaves unchanged keeps its verdict. A T3 worktree starts from the parent's committed state, so the owner of a stacked PR fetches its parent PR's branch inside its assigned worktree and bases its own branch on that tip. It confirms the base before it builds.

**Reply:** list each PR with its verdict, in place of what merged. Reconcile PR links and unwatch on handoff.
