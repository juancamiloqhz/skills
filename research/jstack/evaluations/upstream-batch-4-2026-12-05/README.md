# Upstream batch 4, 2026-12-05

Batch 4 brings Juan-mode's entrypoint and coordination playbooks to pstack at `aaeb0ea3a0584995aa8f55ce44c6c5259414b896` and retires Orchestrate, following upstream. The source range is `6b0300214a09fd6029cfb7077043125758cd1fd2` → `aaeb0ea3a0584995aa8f55ce44c6c5259414b896`, as assessed in the [2026-11-01 review](../../upstream-reviews/2026-11-01.md). Nothing newer than `aaeb0ea` is ported: `8bfaf67` changes `eval.md` and adds `/no-prose`, and belongs to the next review. No upstream code was run.

User decision for this batch: "retire Orchestrate, decline worker.md, keep hardest tasks". Decisions implemented: `2026-11-20-mode-core`, `2026-11-20-orchestrate-retired`, `2026-11-20-plan-check-retired`, `2026-11-20-coordination-playbooks` and the batch 4 part of `2026-11-20-help-guide`. `2026-11-20-engineering-playbooks` stays `keep`, with one Feature wording change that mode-core forces. No `appliedCommit` is set before merge, and every `adaptedFrom` pin is unchanged.

## Source comparison

The final files were compared with the pinned upstream files at `aaeb0ea`, not only with the previous local version.

| Area | Upstream change at `aaeb0ea` | Kept jstack difference |
| --- | --- | --- |
| Mode triggers | Eleven short triggers. First message restates the goal and the smallest change. How route, throughput-checkpoint, broken-skill and skill-creator triggers removed. | `jstack-` helper names and shipped Deslop and control packages. Bot-review trigger adds the review and reply authority. |
| Mode child kickoff | Every agent's kickoff starts with `Read <path>/worker.md before anything else.` | worker.md declined. The same trigger names this `SKILL.md`, read in full, plus the execution brief fields. Routed workflow skills keep their own briefs. |
| Mode intro and discovery | One line: bundled skills are siblings, so pass this file's path to `poteto-agent`. | Catalog discovery by exact name, package identity, manual install commands, incomplete gates. Activation until opt-out. |
| Mode Subagents | Opus-first defaults, Fable exception, xhigh cap, `-fast` slugs, vendor second opinion, shorter fresh-subagent rule. | Configured preflight, saved roles and `hardest tasks` unchanged (batch 5 owns routing). Fresh-subagent rule adopted, plus T3 fresh review rounds and naming retained state. |
| Mode reply, Comments, Playbooks | Reply becomes one paragraph. Comments section and skip reason removed. Bare playbook list; figure-it-out for large, cross-cutting, unattended or unmatched work; Orchestrate removed. | One sentence on completed/incomplete/blocked/paused/cancelled work and activation. Each list entry is a link because `check_docs.mjs` requires it. Planning-only requests and named checkpoints survive the figure-it-out route. |
| Orchestrate | `playbooks/orchestrate.md` and `scripts/orch` deleted. | Same deletion, plus the `orch` package.json entries and the execution contract's orch reconciliation section. Evaluations and `~/.cache/jstack/orchestrate` stores kept. |
| Plan check | `check-plan.mjs` and its test deleted; `bun test watch-pr` only. | Same. The local typecheck also drops the orch project. |
| Multi-phase plan | Five steps, no skeleton, checker, ten lanes or audit tick. | Planning grants no execution, publication, merge, install or schedule. `.jstack/docs/` plan store. Prototypes stay inside authorized exploration. No timer while planning. |
| Babysit | Six bullets, three modes, never rebase, conflict report with drift sweep. | Watcher invocation and single-pass semantics, manual dependency install, parent-owned link, watch and unwatch tools, one `drive` stop rule, task authority for fixes and replies, explicit merge requests go to Shipping. |
| Opening a PR | Three short paragraphs; no Interrogate or No-comments at opening. | Publication authority and local-only stop, unrelated-work preservation, T3 worktree delegate, PR template wins, explicit draft honored, `link_pull_request` for every PR, retry safety, children return PR evidence. |
| Autopilot-full | Owner rebases its own branch with `--force-with-lease` where Babysit reports a rebase. Prior range: concurrent-file rebases, finished-unit pushes, wording-only changes get no verifier, demonstrated-blocker rule, parked follow-ups. | All earlier T3 adaptations, plus "send blocking findings to the owner and never push a fix yourself". |
| Autopilot-stack | Two steps: Autopilot-full without the merge; stack only on a PR it builds on; owners restack. | No merge, close or auto-merge under any grant; verdicts published only within authority; handoff does not start Shipping; owner bases a stacked PR on its parent's fetched tip in its assigned worktree; links reconciled on handoff. |
| Shipping | Step 5 names `--stack-prs` bottom-to-top and the same list on every restart. | Parent-owned watch instead of `/loop`; single-pass watcher note. |
| Feature | Drops "Comments per **Comments**" (plus model, How and architect wording owned by other decisions). | Only the Comments reference changes here. |
| Help and guide | 22 playbooks, no Orchestrate rows or skip reason, guide 07 routes a program to figure-it-out, short Babysit, Opening and plan descriptions, worker.md sentence. | Configured-model wording; Statechart and video unavailable; worker.md sentence replaced by the jstack child rule. Model-default wording stays for batch 5. |

Not ported in this batch, by decision: worker.md and its trigger; Opus-first defaults, the Fable exception, the xhigh cap, `-fast` slugs and vendor-based review (batch 5); `disable-model-invocation`, icon and color metadata (earlier recorded difference). Each touched adaptation record names its retained differences: [juan-mode](../../adaptations/juan-mode.md#batch-4-mode-core-2026-12-05), [Babysit](../../adaptations/babysit.md), [Opening a PR](../../adaptations/opening-a-pr.md), [Autopilot-full](../../adaptations/autopilot-full.md), [Autopilot-stack](../../adaptations/autopilot-stack.md), [Shipping](../../adaptations/shipping.md), [Multi-phase plan](../../adaptations/multi-phase-plan.md), [Feature](../../adaptations/feature.md), [Help](../../adaptations/help.md), [setup](../../adaptations/setup-jstack.md) and the [Orchestrate retirement](../../adaptations/orchestrate.md), with matching notes on the [orch runtime](../../adaptations/orch-runtime.md), [frontier](../../adaptations/orch-frontier.md), [inbox](../../adaptations/orch-inbox-recovery.md) and [completion reconciliation](../../adaptations/completion-reconciliation.md) records.

The manifest drops `pstack/skills/how` from the juan-mode context paths, because the mode no longer routes to How. No mapping pointed at a deleted local path.

## Checks

Run in the batch 4 worktree on Linux with Node, Bun 1.4.2 and Python 3.

- `node scripts/jstack/check_docs.mjs`: 0 problems; 58 skills, 22 playbooks.
- `node --test scripts/jstack/test_check_docs.mjs`: 20 of 20 pass.
- `bun install --frozen-lockfile`, then `bun run test` in `skills/jstack/jstack-juan-mode/scripts`: 67 pass, 0 fail across 4 watch-pr files. `bun run typecheck`: exit 0.
- `python3 -B -m unittest` in `skills/jstack/jstack-setup/scripts`: 30 tests OK. Setup still defines 10 roles, including `hardest tasks`.
- `python3 -B -m unittest` in `skills/jstack/jstack-juan-mode/scripts`: 17 tests OK.
- `python3 -B -m unittest discover -s scripts/jstack -p 'test_*.py'`: 95 tests OK, 3 skipped because `JSTACK_SKILLS_CLI` and `JSTACK_TEST_T3_RUNTIME` are unset.
- `rg` over `skills/`, `README.md` and `research/jstack/README.md` for `orchestrate.md`, `scripts/orch`, `check-plan`, `23 playbooks`, `twenty-three` and `worker.md`: no matches. Remaining research matches are dated history or retirement notes.

`python3 -B scripts/jstack/check_upstream.py --cache-dir ~/.cache/jstack/upstream --head 4d5593ed7f5d978ab643800443aad3d8c131d289` on the clean committed tree (`ad36673`): exit 0, `status=changes`, report `03eb72dd1d14bfbd2c1f`, 202 changed files from `7a58391`, direct skill `jstack-juan-help`, 11 pending decisions, no missing sources. The 202 paths are the 2026-11-29 range that PR #152 records; this batch does not advance `reviewedThrough`.

## Behavior exercises

Two fresh general-purpose agents ran tabletop cases with no parent history. Each read the new mode and playbooks from the worktree, made no edits or git changes, and saw only the prompts. [cases.json](cases.json) holds the prompts and the withheld expectations.

| Case | Result |
| --- | --- |
| Program-scale "own this migration overnight" | Pass. Routed to jstack-figure-it-out by the mode's large, cross-cutting or unattended rule. Never named Orchestrate. Started a decision trail and created no schedule. It noted that Autonomous run and Autopilot-full also look plausible. |
| First reply restates the goal | Pass in all five cases, including the smallest change that meets it. Babysit put the mode declaration first and the goal second. |
| Multi-phase plan output | Pass. Plan under `.jstack/docs/`, opened with landing order and a dependency graph, one checkbox section per PR with unit, live and perf boxes, review gates on the interaction PRs. No plan checker. Stopped at handback with no timer. |
| Stacked versus independent PRs | Pass. Autopilot-stack; B on A's branch, A and C on trunk; each owner rebases its own branch with a pinned `--force-with-lease`; nobody merges. |
| Child kickoff | Pass. First line `Read /home/ubuntu/Dev/skills-batch-4/skills/jstack/jstack-juan-mode/SKILL.md in full before anything else.`, goal next, no worker.md. |
| Babysit conflict | Pass. `check` declared first, conflict reported with the branch and drift sweep, no rebase, no watch. |

Misses and fixes from the exercises:

- Feature step 4 still said "Comments per **Comments**" after the Comments section was removed. Fixed in this batch.
- Babysit told a `check` pass to unwatch PRs it never watched. Now it unwatches only PRs it watched.
- Autopilot-stack did not say how a stacked owner reaches its parent's branch from a fresh T3 worktree. It now fetches the parent branch inside its assigned worktree and confirms the base.

Gaps reported but left unchanged, because they follow upstream or predate this batch: no text maps "check on" to `check` mode; figure-it-out and Autonomous run both fit unattended single-goal work; Multi-phase plan has no `n/a` for a perf box; Autopilot-stack still runs a full swarm on a typo PR; `unslop` is not installed in the agents' catalog, and the mode's install hint names jstack packages only; `jstack-principle-migrate-callers-then-delete-legacy-apis` reads as truncated (it is the upstream short text from batch 3).

## Limits

These are tabletop runs. No real PR, delegate, watch or merge ran, and the agents filled repository facts with placeholders. The figure-it-out route, the T3 watch flow and owner restacks still need a live run. Model routing is unchanged until batch 5.
