---
name: build-iteration
description: Use when asked to start, plan, build, demo or change an iteration ("build iteration 2"), including the single iteration of a bug or small request, or when a review or triage session sends a change request for one. Writes the detailed plan, gets it approved, has an Orca worker build it (or builds it here), gets one fresh review, and moves what was built into the design pages and docs.
argument-hint: "<plan name> <iteration number>"
---

# Build an iteration

The user's own rules come first, then the repository's, then the prompt, then this plugin.

Load `flow:flow-conventions` and `groundwork:code-conventions` (pass it to the reviewer too); `groundwork:subagent-team` before starting any agent. Work from the iteration's lines in `design.md` and the `outline.md` it serves, or from `iterations/1-<name>.md` for work of one iteration, on a branch of its own.

**Which part is yours:**

- **The lead, with Orca** (`ORCA_TERMINAL_HANDLE` set): steps 1 to 4 with the user, then hand the approved plan to a worker.
- **A worker** (Task and Dispatch ids in your prompt) **with an approved plan:** start at "Building it" in step 5. The lead speaks for the user; ask it what the plan doesn't settle.
- **A session without Orca:** all of it.

## 1. Before building

- **The design is approved.** A `design.md` at `Status: draft` goes back to `flow:plan-iterations`. If the code or an earlier iteration has made a line of it wrong, raise that with the user first.
- **The previous iteration is out of review.** While its pull request has open comments or requested changes, plan this one but don't build it: every fix there would have to be carried here. Say so.

**Size it,** and say which in one line; the user can overrule it.

| | Plan review | Who builds | Review of the result |
|---|---|---|---|
| **Ordinary** (the default) | your own check, then the user | one worker | a reviewer worker on the pull request, in at most two rounds ("The review loop" below) |
| **Tiny:** one file, no design change | your own check, then the user | one worker | the groundwork reviewers as subagents, started by the worker because its spec asks |
| **Risky:** authorization, data crossing tenants, locks or transactions, a data migration, a contract others already use | reviewers, then the user | one worker | the review loop, then the user's own read of the risky parts |
| **Large:** more than one session can build | as risky, or go back and split the iteration | a worker per independent part | as risky |

Without Orca, "this session" replaces "one worker", and a large iteration's parts are built in order.

## 2. Read the pages, then the code

Read the `design/` and `docs/` pages of the parts the iteration touches, as `flow:flow-conventions` says under "Read what is written first"; the plan names the ones the builder needs. Then read the interfaces the iteration touches yourself. Send a read-only subagent only where the reading is broad and you need just its conclusion, asked for exact names and `file:line`; its report goes to `work/reports/`.

## 3. The plan

Write `iterations/<n>-<name>.md`, or expand the one `flow:plan-iterations` or `flow:fix-bug` wrote. It holds only what a builder who knows the language but not this conversation can't work out; a plan longer than the code it describes is too long. Leave out a line with nothing to say:

- **Files:** which are added or changed, and what each is responsible for.
- **Steps, in build order.** Each ends in something testable, and a commit. It names the tests and what they assert, with the real values, and the signatures other parts rely on. No function bodies, unless the algorithm itself is the decision.
- **What could bite:** the inputs and states nobody mentioned that a user will meet, each with its test.
- **Pull requests.** One per iteration by default. One that needs an unmerged earlier iteration is stacked on it (`groundwork:stacked-prs`: setting the base branch alone doesn't make a stack). Split an iteration only into smaller ones that can each be reviewed alone, never by layer; whatever only a later pull request uses goes in that one.
- **Signals.** If the outcome has signals, how this iteration's is measured, with what the product already records where possible.
- **Trust boundaries.** If it changes how data is identified or authorized, trace that end to end before deciding.
- **Where it will be described:** the pages of `design/` and `docs/` it adds or changes.
- **Out of scope**, one line.
- **Decisions this plan makes**, for the user to check.

When it has something to show, also write `work/demo/<n>/demo.md` in `ui:demo-walk`'s shape.

## 4. Check the plan, then approval

**Check it yourself,** whatever the size: every line of the iteration and every decision in force has a step; names match between steps and the code; each step, test, migration and pull request is needed now by "Done when" or the outcome. Cut what isn't, and say what you cut.

**Risky or large: reviewers too,** in two rounds, with the briefs of `groundwork:subagent-team`. Each gets the plan's path and: "review the plan as if it were the diff, check its claims against the code, don't re-argue agreed decisions unless their implementation is the problem, flag anything a step produces that nothing uses and any missing piece", findings in `groundwork:subagent-report`'s format.

1. **Design and audit:** the lanes the risk calls for, four at most, from those `flow:flow-conventions` lists.
2. **Argue to cut,** with round 1's findings attached, in turns. A **CUTTER** (a general-purpose agent) asks of every step, test, migration and pull request whether "Done when" or the outcome needs it now, and names the risk each cut accepts. A **DEFENDER**, given that list, answers each with **keep** (the evidence), **concede** or **shrink**, and raises nothing new. A conceded cut becomes a recommendation; a contested one goes to the user with both arguments.

Verify every BLOCKER yourself in the code, and merge both rounds into one list with a recommendation each.

**Approval.** Commit the plan and show it in short: the steps, the decisions it makes, any findings, and the one to three parts most worth the user's own look. Revise as they decide. Only their yes sets `Status: approved <YYYY-MM-DD>`.

## 5. Build

Only from an approved plan; a finished review is not an approval.

**Handing it over,** as `groundwork:orca-workers` says under "Leading": the worker starts from the iteration's branch, where the plan is committed, in its own worktree, with the brief below and this skill named in its spec, to start at "Building it". Then go on with the user; the next iteration can be planned meanwhile. A large iteration gets a worker per part only when the parts share no files and the plan fixes the interfaces between them; one worker builds what the others depend on first, and merges their work.

**Building it, step by step:** the failing test first where the behaviour can be tested, the code, the tests around it, a commit.

- When the plan doesn't match the code, make the smallest deviation and note it for the report; when that changes a decision, ask.
- After two failed attempts at the same problem, prove the cause the way `flow:fix-bug` does.
- A pre-existing problem goes to the user, not into the pull request.
- A build that may outlive this context keeps its progress in `work/ledger.md`.

**Then one review of the whole diff,** by a reader that hasn't seen the work, as the table says: no agent per step. A tiny iteration's worker runs its review subagents before opening the pull request. Every other worker opens it with the repository's hold label (such as `DO NOT MERGE`) and reports: the review comes as comments on it.

## 6. Review cycle

**Describe it as built,** as `flow:flow-conventions` says under "Moving what is built out of the plan", in this same pull request.

**The demo.** Walk `work/demo/<n>/demo.md` with `ui:demo-walk`. Repeat it, and the review in step 5, after any large change.

**Review rounds.** Each review posted on the pull request, by the reviewer worker or a person, is triaged by the worker that built it, with `flow:triage-review` ("On your own pull request"). Each change it decides is:

- **Small** (a rename, inlining a helper, a constant): make it.
- **Large** (routes, authorization, a model, several layers): don't start on the code. Write `iterations/<n>-<name>-<topic>.md` (status line, the problem at a named commit with `file:line`, the change, the tests, out of scope), get the user's approval through the lead, then build and review it as in step 5.

Bring the review list's decisions into `decisions.md`, each in the commit of its change. Once a round leaves only NOTEs, or after the second round, remove the hold label and report to the lead what is still open.

**Ready to merge.** Hand over with the evidence (tests, CI, the demo walk, how to roll it back) and the one to three parts most worth the user's own review. If the outcome names a time to check its signal, offer a tracker item for it. Once the user is ready to merge, remove the iteration's plan in a last commit, and after the last iteration the whole folder, closing it as `flow:flow-conventions` says.

## The review loop

Two workers per pull request: the one that built it, and a reviewer that never edits. You relay
between them, a line each way.

1. The builder opens the pull request with the hold label and reports.
2. Start the reviewer, read-only, in its own worktree on the pull request's branch, with
   `flow:review-pr` ("As a reviewer worker") named in its spec, and this in so many words: "This
   task asks you to start read-only review subagents: `groundwork:aposd-engineer`, then
   `groundwork:clean-code-engineer` where code is added or reshaped, then the repository's own
   reviewers whose paths the change touches." Name those: its `.claude/agents/`, or a review panel
   it keeps, such as a roster of experts by path. Give each a model from `groundwork:subagent-team`.
   The spec also carries, word for word: "This is round <n> of at most two; round 2 checks only
   the fixes and the code they touched. Post the round as one review on the pull request, a comment
   per finding at its `file:line` naming its grade and source; report the verdict and a count by
   grade. Never edit code, push or change labels."
3. When the reviewer reports, tell the builder the round is posted. It triages with
   `flow:triage-review` ("On your own pull request"), fixes, replies on each thread with the
   commit, and reports. A finding that changes a decision, the scope or a contract comes to you
   with `ask`; bring it to the user.
4. Round 2: send the reviewer back, to check only the fixes and the code they touched.

The loop ends when a round leaves only NOTEs, or after round 2: the builder removes the hold label
and reports what is still open. No third round; what is left after two needs the user. Release the
reviewer when the loop ends; the builder stays until the pull request is merged.

## Briefs

- **Worker:** its worktree, branch and tip; the repository's hold label, or for a tiny iteration the review subagents; the plan to read first, the `design/` and `docs/` pages it names, and which part is its own; the files it may change; the repository's constraints and exact commands; "if the plan doesn't match the code, make the smallest deviation and report it"; a report file, and a final message with status, commit and a one-line test summary.
- **Reviewer** (a worker, read-only): the pull request and its round; the agents to start; the commit range; the plan, `design.md`, the `design/` and `docs/` pages of the parts touched, and the repository's rules; the deviations from the plan, which it judges rather than trusts; any page the change makes wrong; findings with `file:line`, a failure scenario and the smallest fix. Read-only.
