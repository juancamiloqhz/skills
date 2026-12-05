### Opening a PR

Invoked at the end of every other playbook when publication is requested or already authorized. A local-only request stops at its local deliverable. Opening a PR does not authorize merging, installation or monitoring.

Work from a git worktree off trunk, and keep unrelated work out of it. Preserve unrelated staged, unstaged and untracked files, and never blanket-reset, clean or stash a shared checkout. A T3 child that needs its own checkout uses `delegate_task` with `isolation: "worktree"`, which starts from the parent's committed state. Rebase into small, landable commits. Run `/jstack-deslop` over the diff before commit.

Title: `type(scope): subject`, naming a real symbol when one carries the change. Body: a one-minute briefing under 40 lines with these `##` headings in order, dropping empty ones: `## Why`, `## What changed`, `## Scope`, `## Tradeoffs` (only rejected alternatives a reviewer would otherwise ask about), `## Blast Radius`, `## Verification`. A required repository or host PR template wins, but keep this content.

Stack follow-ups by base branch. Open PRs ready, through the run's PR tool with `draft: false`. Without one, use `gh pr create` without `--draft`, or `origin pr create --status open` when Origin's CLI resolves the repository. Honor an explicit draft request, and never mark an incomplete change ready. Opening a PR does not start a babysit.

In T3 Code, register every created or worked-on PR with `link_pull_request` at once, every stack layer included. A failed link is a tracking gap to report, never a reason to open another PR. If a create call errors or loses its response, look for an existing PR before you retry. A child returns its PR URL and evidence to the parent, which owns watches.
