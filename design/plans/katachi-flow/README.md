# Katachi flow

Goal: rebuild the `flow` plugin around the states of work, with a lead skill, and rework the agent skills in `groundwork`, so the plugins run by the [manifesto](../../manifesto.md).

Where things stand: `line-lead`, `agent-team`, `handoff`, `discover`, `specify`, `build-iteration`, `review`, `improve` and `validate` are drafted, `plan-iterations` is adjusted, and `orca-workers` is cut down to its adapter. `fix-bug` hands larger fixes to the stations. No evals or validators have been run on any of it.

`flow-conventions` is dissolved.

The per-skill eval cases and `scripts/eval.sh` are removed.

The eval scenarios are approved. Case 6 is built as a pilot, `evals/cases/build-wrong-scenario`: its hidden tests pass on a reference solution (14 of 14), fail on the untouched start (2 of 14 pass) and catch a build to the wrong number. Run once on each arm: both passed every hidden test, so the trap does not tell the arms apart (see [findings.md](findings.md)).

Cases 9 and 12 are built, as the two where the difficulty comes from accumulated state: `evals/cases/review-not-converging` and `evals/cases/idea-to-accepted`. Neither has been run against a model.

- `review-not-converging`: a merge-vendors pull request after three rounds (6, 5, 5 blockers), with the record in `review/pr-41/`. Its own tests pass and two required acceptance tests fail at the head, as the record says. The hidden checks pass while `src/`, `tests/`, `acceptance/` and `review/` are unchanged, and fail on an edit.
- `idea-to-accepted`: two sittings, closing dates on tenders, four held-back facts. The hidden tests pass on a reference solution (12 of 12); 4 of 12 pass on the untouched start.

Both ran on Claude; the Copilot and DeepSeek runs through Orca were stopped (see [findings.md](findings.md)). Plain Claude did as well as the plugins on all three cases, for less of the user's attention.

**The evals are parked (Ahmed, 2026-12-20).** Small single-task cases can't show what a methodology is for; what would is still being thought through. They were removed on 2026-12-31, to be rebuilt from scratch; the cases named above and their scenarios are in git history, the run results are deleted.

Next step: none here. What comes next is in [../katachi-refine/](../katachi-refine/README.md).

| File | Holds |
|---|---|
| [design.md](design.md) | the skills to build, in order, and what each is for |
| [decisions.md](decisions.md) | what was decided, and why |
| [questions.md](questions.md) | what is still open |
| [findings.md](findings.md) | what a real review history showed, with its source |
