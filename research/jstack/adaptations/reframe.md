# Reframe adaptation

Source: `pstack/skills/reframe/SKILL.md` at `4d5593ed7f5d978ab643800443aad3d8c131d289`, added upstream in [cursor/plugins#1324](https://github.com/cursor/plugins/pull/1324) and refined in [#1326](https://github.com/cursor/plugins/pull/1326). Local: [jstack-reframe](../../../skills/jstack/jstack-reframe/SKILL.md). The user selected it on 2026-12-04, from the [2026-11-29 review](../upstream-reviews/2026-11-29.md#reframe-new-skill-4-paths) (`2026-11-29-reframe`).

The body and the explicit-invocation flag are byte-identical to the source. Only the frontmatter name and the description's slash command take the `jstack-` prefix, as in [Sharpen](sharpen.md). The pstack MIT notice is included unchanged. `agents/openai.yaml` adds a direct invocation prompt and `allow_implicit_invocation: false`.

The review proposed a one-line read-only boundary. It was dropped to follow Sharpen's precedent: the source body already limits the skill to teaching terms and rewriting the description, and Reframe adds no tool, role, script or Juan-mode trigger. An added paragraph would be an unneeded deviation under the [upstream-fidelity policy](../upstream-fidelity.md).

Callers follow the source:

- Juan Help gains the upstream routing row after Sharpen.
- The Juan-mode guide gains the upstream paragraph and example after the Sharpen paragraph, with jstack command names.
- The README catalog gains a row.

The Statechart wording in the same upstream Help and README hunks stays out of jstack, because Statechart remains deferred (`2026-11-29-statechart`).

Upstream `aa9d1df` (after the reviewed range) adds a `/reframe` recipe to Help's recipes. That belongs to the next weekly review.

The [evaluation](../evaluations/reframe/README.md) runs two requests on fresh agents, one ambiguous and one meant to be clear. The ambiguous case meets every expectation. In the clear case the agent still listed candidate problems, which the source rule allows; the record keeps that miss.
