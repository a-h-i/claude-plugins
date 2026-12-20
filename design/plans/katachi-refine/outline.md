# Outline

Status: approved 2026-12-20

Why: on three small cases plain Claude did as well as the rebuilt plugins, for less of the user's attention ([findings](../katachi-flow/findings.md)). That says something true about small work, and little about what a method is for.

What we now think:

- **A capable model needs no teaching in its craft.** Skills don't teach web design or SQL, and don't dictate steps.
- **The method is not mainly instructions to an agent.** It lives in three places:
  - the environment: tests the builder can't edit, required checks, hooks, the plan folder as state;
  - the human's practice: what they approve, when they stop the line, what they look at after release;
  - the moments one agent can't cover: handing work on, an independent read, a loop that is not converging.
- **Skills are guidance,** a low rung of the [mistake-proofing](../../practices/mistake-proofing.md) ladder. They stay thin and carry the method, not the craft.
- **Small A/B evals can't prove a method.** One small task, a requirement that never changes, a user who knows every answer, and nothing going wrong: under those conditions waterfall looked fine too.
- **The evals still showed one true thing:** three approvals doubled the attention spent on work that needed two messages. Ceremony scales with risk.

How we'll know: Ahmed uses it on real work. A ledger of a few numbers per iteration, failure cases drawn from real histories, and the improve loop say where it helps and where it costs.

First version: ship what is built, and use it.

Not doing: more small A/B cases. A long simulated project of twenty or more sittings, until it is cheap enough; it is the only direct test of the thesis, so it stays on this list.

Costly choices: none. Each iteration is small and can be undone.
