---
name: build-iteration
description: Use when planning, building, demoing or changing one iteration of planned work (from a high-level plan, or the single iteration of a bug or small request), when a change request for it arrives from a review or triage session, or when asked to start, plan or build "iteration N". Writes the detailed plan, gets it approved, hands it to an Orca worker to build (or builds it here when there are none), has the result reviewed once by a fresh reader, walks the demo, handles review changes, and moves what was built out of the plan into the design pages and docs.
argument-hint: "<plan name> <iteration number>"
---

# Build an iteration

The user's own `CLAUDE.md` and rules come first, then the repository's `CLAUDE.md`, then the prompt, then this plugin. A repository rule about branches, pull requests or stacking wins over anything below.

Load `flow:flow-conventions` and `groundwork:code-conventions` (pass it to the reviewer too); `groundwork:subagent-team` before starting any agent. Work from the iteration's lines in `design.md` (Outcome, Holds, Done when, Watch) and the `outline.md` it serves, or from `iterations/1-<name>.md` for work of one iteration. Build on a branch of its own, with one session committing to it at a time.

**Which part is yours:**

- **The lead session, with Orca** (`ORCA_TERMINAL_HANDLE` set): steps 1 to 4 with the user, then step 5 hands the approved plan to a worker.
- **A worker** (Task and Dispatch ids in your prompt) **given an approved plan:** start at "Building it" in step 5. The lead speaks for the user; ask it what the plan doesn't settle.
- **A session without Orca:** all of it.

## 1. Before building

**Plan from an approved design.** A `design.md` still at `Status: draft` goes back to `flow:plan-iterations` first. When the code or an earlier iteration has made a line of it wrong, raise that with the user before planning on it.

**Hold while the previous iteration is in review.** If its pull request is open with review comments or changes requested, plan this iteration but don't build it: every review fix would have to be carried into this branch, and this iteration would have to follow whatever the review changes. Say so, and offer the plan or other work meanwhile. Build once that review has settled.

**Size it,** and say which it is in one line. The user can overrule it.

| | Plan review | Who builds | Review of the result |
|---|---|---|---|
| **Ordinary** (the default) | your own check, then the user | one worker | one fresh reviewer, started by the worker |
| **Risky:** authorization, data crossing tenants, locks or transactions, a data migration, a contract others already use | reviewers, then the user | one worker | `flow:review-pr` in a separate session or worker |
| **Large:** more than one session can build | as risky, or go back and split the iteration | a worker per independent part | as risky |

Without Orca, read "this session" for "one worker", and build a large iteration's parts in order.

## 2. Read the code

Read the interfaces the iteration touches yourself. Send a read-only subagent only where the reading is broad and you need just its conclusion: the repository's own agent for that area when there is one, with the iteration's lines, asked for exact names and `file:line`. Its report goes to `work/reports/`.

## 3. The plan

Write `iterations/<n>-<name>.md` (for work of one iteration, expand the file `flow:plan-iterations` or `flow:fix-bug` wrote, keeping its lines). It holds what a builder who knows the language but not this conversation can't work out, and no more:

- **Files:** which are added or changed, and what each is responsible for.
- **Steps, in build order.** Each ends in something that can be tested, and a commit. It names the tests and what they assert, with the real values, and the signatures other parts rely on. No function bodies, unless the algorithm itself is the decision.
- **What could bite:** the inputs and states nobody mentioned that a user will meet, each with its test.
- **Pull request boundaries and order.** One pull request per iteration by default. When this iteration needs an unmerged earlier one, stack it on that one (`groundwork:stacked-prs`: setting the base branch alone doesn't make a stack), unless the repository or the user says otherwise. Split an iteration only into smaller ones that each make sense and can be reviewed alone, never by layer (backend, then frontend); whatever only a later pull request uses goes in that one.
- **Signals.** If the outcome has signals, how this iteration's is measured: what the product already records first, new instrumentation only where nothing answers.
- **Trust boundaries.** If the iteration changes how data is identified or authorized, trace it end to end before deciding.
- **Where it will be described:** the pages of `design/` and `docs/` this iteration adds or changes.
- **Out of scope**, one line: other iterations' work stays out.
- **Decisions this plan makes**, for the user to check.

Leave out a line that has nothing to say. A plan longer than the code it describes is too long.

When it has something to show, also write `work/demo/<n>/demo.md` in `ui:demo-walk`'s shape: the starting state, and numbered steps, each `<action, as whom> → <expected result>`.

## 4. Check the plan, then approval

**Check it yourself,** whatever the size: every line of the iteration and every decision in force has a step; names match from step to step and in the code; and each step, test, migration and pull request is needed now by "Done when" or the outcome. Cut what isn't, and say what you cut.

**Risky or large: reviewers too,** in two rounds, with the limit and the briefs of `groundwork:subagent-team`. Each gets the plan's path and: "review the plan as if it were the diff, check its claims against the code, don't re-argue agreed decisions unless their implementation is the problem, flag anything a step produces that nothing uses and any missing piece", findings in `groundwork:subagent-report`'s format.

1. **Design and audit:** the lanes the risk calls for, four at most: `groundwork:aposd-engineer`, `groundwork:clean-code-engineer` where code is reshaped, and the repository's agents or `.claude/review/` rules that match.
2. **Argue to cut,** on the plan with round 1's findings attached, in turns. A **CUTTER** (a general-purpose agent) asks of every step, test, migration and pull request whether "Done when" or the outcome needs it now, and names the risk each cut accepts. A **DEFENDER**, given that list, answers each with **keep** (the evidence), **concede** or **shrink**, and raises nothing new. A conceded cut becomes a recommendation; a contested one goes to the user with both arguments.

Verify every BLOCKER yourself in the code, and merge both rounds into one list with a recommendation each.

**Approval.** Commit the plan to the branch and show it in short: the steps, the decisions it makes, any findings, and the one to three parts most worth the user's own look. Record what they decide and revise. On their yes, set the plan's `Status: approved <YYYY-MM-DD>`.

## 5. Build

Only from an approved plan; a finished review is not an approval.

**Handing it over,** as `groundwork:orca-workers` says under "Leading": the plan is committed on the iteration's branch, and the worker starts from that branch in a worktree of its own, with the brief below and this skill named in its spec, to start at "Building it". Then go on with the user; the next iteration can be planned meanwhile. A large iteration gets a worker per part only when the parts share no files and the plan already fixes the interfaces between them. One worker builds what the others depend on first, and merges their work.

**Building it, step by step.** For each step: the failing test first where the behaviour can be tested, the code, the tests around it, a commit. When the plan doesn't match the code, make the smallest deviation and note it for the report; when that changes a decision, ask. After two failed attempts at the same problem, go to `flow:fix-bug`'s way of proving a cause. A pre-existing problem found on the way goes to the user, not into the pull request. A build that may outlive this context keeps its progress in `work/ledger.md`.

**Then one review of the whole diff,** by a reader that hasn't seen the work, as the table says. For ordinary work that is one subagent with the brief below, started by whoever built it. Check each finding in the code, fix what holds, and run the tests; don't send small fixes back for another round.

## 6. Review cycle

**Describe it as built,** as `flow:flow-conventions` says under "Moving what is built out of the plan": the area pages in `design/`, then `docs/`, then cut it from the plan. Its review is part of this pull request's.

**The demo.** Walk `work/demo/<n>/demo.md` with `ui:demo-walk`. Repeat it, and the review in step 5, after any large change.

**Team review.** A separate session triages it with `flow:triage-review` and sends change requests here as reviewer's findings; with a worker on the branch, they go to that worker. For each:

- **Small** (a rename, inlining a helper, a constant): make it.
- **Large** (routes, authorization, a model, several layers): don't start on the code. Write `iterations/<n>-<name>-<topic>.md` (status line, the problem at a named commit with `file:line`, the change, the tests, out of scope), get the user's approval, then build and review it as in step 5.

Bring the decisions the review list holds into `decisions.md`, in the commit of the change each is about. Report each change's commit back to the triage session.

**Ready to merge.** Hand over with the evidence (tests, CI, the demo walk, how to roll it back) and the one to three parts most worth the user's own review. If the outcome names a time to check its signal, offer a tracker item for it. Once the user is ready to merge, remove the iteration's plan in a last commit, and the whole folder when this was the last iteration, closing it as `flow:flow-conventions` says.

## Briefs

- **Worker:** its worktree, branch and tip; the plan to read first and which part is its own; the files it may change; the repository's constraints and exact commands; "if the plan doesn't match the code, make the smallest deviation and report it"; a report file, and a final message with status, commit and a one-line test summary.
- **Reviewer:** the commit range; that plan, `design.md` and the repository's rules; the deviations from the plan, which it judges rather than trusts; findings with `file:line`, a failure scenario and the smallest fix. Read-only.

## Common mistakes

| Mistake | Instead |
|---|---|
| Building the next iteration while the previous one is in review | Plan it; build once that review settles |
| A contract, column or helper in one pull request and the code that uses it in another | Keep them in one pull request |
| Reviewers on an ordinary plan, or an agent per step | Check it yourself, one builder, one review at the end |
| Keeping a step nobody asked for | Cut it in your own check, and say so |
| Coding a large change request straight away | Write it up, get approval, then build it |
| Leaving the design pages for the end of the plan | Each iteration describes what it built, in its own pull request |
| Guessing the demo account or committing seed data | `ui:demo-walk`: the user signs in; a throwaway seed script |
