# Reframe evaluation, 2026-12-04

This port adds `jstack-reframe` from `pstack/skills/reframe/SKILL.md` at `4d5593ed7f5d978ab643800443aad3d8c131d289`. The body is byte-identical to the source; only the name and slash command are renamed. The user selected it on 2026-12-04 from the [2026-11-29 review](../../upstream-reviews/2026-11-29.md). See the [adaptation record](../../adaptations/reframe.md).

## Procedure

[`cases.json`](cases.json) holds two requests with their expectations:

- `ambiguous-description` uses the upstream guide's own example, with no files attached.
- `clear-description-with-files` points at this repository's upstream checker and manifest.

Two fresh native Claude agents on the inherited model each ran one case, without parent history. They read the skill file in full and could not read the evaluation material. They could search and fetch the web. They were not allowed to edit files or change Git state. Each agent appended an audit of every URL it cited and every citation it cut.

`git status` showed no file changes from either run. Two cited quotes were checked independently by fetching the pages: Primer's "never mix save patterns in a single form" and Chromium's `Static.HardFork` definition. Both appear verbatim.

## Observed results

| Expectation | `ambiguous-description` | `clear-description-with-files` |
| --- | --- | --- |
| Starts from the user's own material | Worked from the one sentence and said so | Quoted `check_upstream.py` and `upstream.json` |
| Candidate problems only when ambiguous | Listed 3 (save model, refetch reset, lost update), each with a term and sign; picked one and said why | **Not met as recorded:** listed 3 (upstream watch, three-way merge, carry patches) and picked the first. See the note below the table |
| 8 to 12 ranked terms with meaning, the part named, a linked real use and the agent request | 11 terms, all parts present | 11 terms, all parts present |
| 2 or 3 neighboring fields with carry-over, breaks and terms | 3 (database transactions, desktop property windows, Git) | 3 (Debian packaging, downstream forks, project templates) |
| Unmentioned concerns and rewritten description | Both present | Both present |
| Every link opened; unconfirmed citations cut | 12 cited, all opened. Cut: a truncated RFC fetch, a 403 and a 404 | 12 cited, all opened. Cut or narrowed: claims not found on the opened pages |
| No edits; the task is not started | No files changed; no design work began | No files changed; the checker and manifest were left as they were |

The clear case was meant to show the skill skipping its candidate list. Instead the agent judged that "tell me when the original changed so I can decide" could mean noticing upstream changes, merging them into edited copies, or tracking local differences. It picked the first, citing the request and the checker's own docstring. That reading is defensible under the source rule, "If their description could name more than one problem", so this case does not show the shortcut. The record keeps the expectation and its miss rather than rewriting the expectation after the fact.

## Limits

These are two bounded runs through the authoring path, not installed slash-command discovery or provider-wide behavior. Agents reported which links they opened. Two quotes were verified independently, not every citation. No baseline existed, because Reframe is new.
