# Installation checkpoint, 2026-12-04

After the user refreshed the installed skills by hand, all three machines match source at `962692d428061126a0de2dd8da4b3de89f3279e4`, the merge of [PR #151](https://github.com/juancamiloqhz/skills/pull/151). That commit includes upstream batches 1 to 3 (PRs #148 and #149) and the setup catalog fix.

| Machine | `~/.agents/skills` | `~/.claude/skills` |
| --- | --- | --- |
| Orbit (Ubuntu, x86_64) | 58 matching, 0 missing, 0 different | 58 matching, 0 missing, 0 different |
| Nova (Ubuntu 26.04.1, x86_64) | 58 matching, 0 missing, 0 different | 58 matching, 0 missing, 0 different |
| omarchy-mac (Arch Linux ARM, aarch64) | 58 matching, 0 missing, 0 different | 58 matching, 0 missing, 0 different |

## Procedure

Each root was compared with `scripts/jstack/check_installation.py --installed-root ROOT`. Orbit used its clean main checkout. Nova and omarchy-mac each ran the check in a T3 Code task started from Orbit through a linked environment. Those tasks used a temporary shallow clone of `main`, which they deleted afterwards, and changed nothing else.

Each root also passed two further checks:

- None of `jstack-why`, `jstack-how`, `jstack-reflect` or `jstack-architect` has a leftover `references/` folder. Batches 2 and 3 deleted those folders, and the checker does not report extra files.
- `jstack-setup/scripts/models.py catalog-merge -h` prints its usage line, so the PR #151 helper is installed.

## Limits

The checker compares file bytes only. It does not test skill registration, slash-command discovery or workflow behavior. The same day, setup validated each machine's global model configuration against that machine's live catalog, after merging search results for hidden models. That shows the configured seats are advertised. It does not show that they run.
