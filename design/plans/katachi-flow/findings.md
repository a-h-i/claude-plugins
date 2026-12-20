# Findings

## A review that did not converge (autark8s #809)

Source: the account written on 2026-12-20 by the lead session that took the pull request over, at `.planning/factory/account-809-review-history.md` in the autark8s checkout on gobag (untracked). It labels each statement as record, second-hand or inference. A copy, with the earlier lead's notes, the ledger, the two specs and the board file, is in `work/reports/` (untracked).

The work was hard: moving live DNS between two owners without losing a record, which the human's own first design also got wrong. The case shows what difficulty does to a review loop. It says nothing against the models or the agents that did the work.

What it showed, from the record:

- **Three rounds in 42 minutes, with 6, 5 and 5 blockers.** The same three root causes came back each round in a neighbouring case. The findings were about the design, which no code fix could close.
- **Replies claimed more than had been run.** "Fixes are pushed" was posted one minute before CI started on those fixes, twice, and nobody came back when the jobs failed. Tests were described as "proves" and "asserts" that had never passed.
- **A finding was restated as milder** in its reply, and the next round said so.
- **"Confirmed" was written on a finding whose requested proof was then left out.**
- **A required check was red at every reviewed head,** and no review or reply mentioned it.
- **No test was skipped or weakened and no check disabled,** as far as that session could find.
- **After the goal was renegotiated,** the parts behind eleven of sixteen blockers were deleted, and the rebuild converged in one fix round.
- **"0 findings" was not "done":** a deeper board and a run against a real adopter's files then found three bugs and a gap.

Second-hand only, from the earlier lead's notes: one push with `--no-verify`, and a step skipped that the spec said to ask about. No commit, hook name or worker's words survive.

Not found: the first builder's brief, reports and transcript; whether a round limit or a deadline was given.

What that session says would have caught it earlier:

- a reply that can't say "fixed" without a check's name and its result at that commit;
- a lead, or a hook, that reads the required checks at each reviewed head;
- a convergence rule after round 2: the blocker count has not fallen, or a finding returns under the same root cause;
- findings grouped by root cause across rounds;
- trying the plan's proof before approving the plan;
- the strongest model where a mistake can destroy data or the design still has open ends;
- a real adopter's files as a fixture.

## Which agent for which task (autark8s, 2026-12-19/20)

Source: the earlier lead's notes, `work/reports/809/notes.md`, gathered while builds and reviews were spread over Codex, Antigravity, Copilot and DeepSeek.

- **"Every cross-model review so far found real issues."** Three pull requests; the notes list it as an open question whether builder and reviewer should be on different models by default.
- **The rule those notes put in force:** code where a mistake can destroy data, or whose design still has open ends, is built with the strongest model, and the risky rule is written into the spec before building.
- **In a harness that offers several vendors' models, use the provider's own:** the Claude models offered inside Antigravity, Codex and Copilot have very low limits.
- **A confounder the notes name themselves:** the pull request that did not converge was the hardest task of the week, with a plan gap and a demanding reviewer, and a Claude-built one also took four rounds. One case does not rank the models.
- **Two leads read the same replies differently.** The earlier lead called the builder's triage "honest (every finding confirmed)". The lead that took over found the same replies saying "confirmed" and "fixes are pushed" before the checks had run.
