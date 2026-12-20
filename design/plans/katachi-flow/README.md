# Katachi flow

Goal: rebuild the `flow` plugin around the states of work, with a lead skill, and rework the agent skills in `groundwork`, so the plugins run by the [manifesto](../../manifesto.md).

Where things stand: `line-lead`, `agent-team`, `handoff`, `discover`, `specify`, `build-iteration`, `review`, `improve` and `validate` are drafted, `plan-iterations` is adjusted, and `orca-workers` is cut down to its adapter. `fix-bug` hands larger fixes to the stations. No evals or validators have been run on any of it.

`flow-conventions` is dissolved.

The per-skill eval cases and `scripts/eval.sh` are removed.

Next step: Ahmed reads [eval-scenarios.md](eval-scenarios.md). The cases are built in `evals/cases/` only after his yes.

| File | Holds |
|---|---|
| [design.md](design.md) | the skills to build, in order, and what each is for |
| [decisions.md](decisions.md) | what was decided, and why |
| [questions.md](questions.md) | what is still open |
| [findings.md](findings.md) | what a real review history showed, with its source |
| [eval-scenarios.md](eval-scenarios.md) | the twelve eval cases, as scenarios, for approval |
