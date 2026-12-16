---
name: build-iteration
description: Use when planning, building, demoing or changing one iteration of planned work (from a high-level plan, or the single iteration of a bug or small request), when a change request for it arrives from a review or triage session, or when asked to start, plan or build "iteration N". Writes the detailed plan, has it reviewed (lanes, then an argue-to-cut round) and approved, builds, walks the demo, handles review changes, and moves what was built out of the plan into the design pages and docs.
argument-hint: "<plan name> <iteration number>"
---

# Build an iteration

The user's own `CLAUDE.md` and rules come first, then the repository's `CLAUDE.md`, then the prompt, then this plugin. A repository rule about branches, pull requests or stacking wins over anything below.

Load `flow:flow-conventions`, `groundwork:subagent-team` and `groundwork:code-conventions` (pass it to implementers and reviewers too). Work from the iteration's lines in `design.md` (Outcome, Holds, Done when, Watch) and the `outline.md` it serves, or from `iterations/1-<name>.md` for work of one iteration. Build on a branch of its own; this session is the only one that commits to it.

## 1. Before building

**Plan from an approved design.** A `design.md` still at `Status: draft` goes back to `flow:plan-iterations` first. When the code or an earlier iteration has made a line of it wrong, raise that with the user before planning on it.

**Hold while the previous iteration is in review.** If its pull request is open with review comments or changes requested, plan this iteration but don't build it: every review fix would have to be carried into this branch, and this iteration would have to follow whatever the review changes. Say so, and offer the plan or other work meanwhile. Build once that review has settled.

## 2. Recon

Read-only agents for the interfaces the iteration touches, one per area: the repository's own agents (`.claude/agents/`) whose description matches the area, else an exploring agent. Brief them with the iteration's lines and ask for exact names and `file:line`. Reports go to `work/reports/`.

## 3. The plan

Write it yourself with `superpowers:writing-plans`, as `iterations/<n>-<name>.md` (for work of one iteration, expand the file `flow:plan-iterations` or `flow:shape-fix` wrote, keeping its lines). Besides that skill's tasks:

- **Pull request boundaries and order.** One pull request per iteration by default. When this iteration needs an unmerged earlier one, stack it on that one (with `gh stack` when installed), unless the repository or the user says otherwise. Split an iteration into several pull requests only where each keeps the contract additive (new endpoints, optional fields); a reshaped contract ships with the code that consumes it.
- **Signals.** If the outcome has signals, how this iteration's is measured: what the product already records first, new instrumentation only where nothing answers.
- **Trust boundaries.** If the iteration changes how data is identified or authorized, trace it end to end before deciding.
- **Where it will be described:** the pages of `design/` and `docs/` this iteration adds or changes.
- **Out of scope**, one line: other iterations' work stays out.
- **Decisions this plan makes**, for the user to check.

Also write `work/demo/<n>/demo.md` in `ui:demo-walk`'s shape: the starting state, and numbered steps, each `<action, as whom> → <expected result>`.

## 4. Plan review

Two rounds, whatever the plan's size: a small plan is where an unrequested task slips through unnoticed. Each reviewer gets the plan's path and: "review the plan as if it were the diff, check its claims against the code, don't re-argue agreed decisions unless their implementation is the problem, flag anything a task produces that nothing uses and any missing piece", findings in `groundwork:subagent-report`'s format.

**Round 1, design and audit**, in one message: `groundwork:aposd-engineer`, `groundwork:clean-code-engineer`, and each repository agent or `.claude/review/` rule that matches what the plan touches.

**Round 2, argue to cut**, right after round 1, on the plan with round 1's findings attached as proposed changes, in strict turns:

1. **CUTTER** (a general-purpose agent): for every task, test, migration and pull request, does the iteration's "Done when" or its outcome need it now? Proposes removals, deferrals, merges and smaller alternatives, each with the risk it accepts.
2. **DEFENDER** (a general-purpose agent), given the CUTTER's list: answers each with **keep** (the evidence: a design line, a decision, a `file:line`), **concede**, or **shrink** (a smaller form that keeps what matters). No new findings.
3. You resolve: a conceded cut becomes a recommendation to cut; a contested one goes to the user with both arguments side by side.

Run both rounds before going to the user. Then verify every BLOCKER yourself in the code, merge both rounds into one list with a recommendation each, and let the user decide. Record each decision; revise the plan and say what changed. Commit it to the branch. Hand the plan over naming the one to three parts most worth the user's own review, with the reason. On the user's yes, set the plan's `Status: approved <YYYY-MM-DD>`.

## 5. Build

Only from an approved plan; a finished review is not an approval. `superpowers:subagent-driven-development`, with the repository's own agents as implementers where they match. The first dispatch carries the repository's commands from its `CLAUDE.md`. A pre-existing problem found on the way goes to the user, not into the pull request.

## 6. Review cycle

**Describe it as built,** as `flow:flow-conventions` says under "Moving what is built out of the plan": the area pages in `design/`, then `docs/`, then cut it from the plan. Its review is part of this pull request's.

**Author's review, then the demo.** In a separate session, `flow:review-pr` on the draft pull request; its change requests are handled as below. Then walk `work/demo/<n>/demo.md` with `ui:demo-walk`. Repeat after any large change.

**Team review.** A separate session triages it with `flow:triage-review` and sends change requests here as reviewer's findings. For each:

- **Small** (a rename, inlining a helper, a constant): make it.
- **Large** (routes, authorization, a model, several layers): don't start on the code. Write `iterations/<n>-<name>-<topic>.md` (status line, the problem at a named commit with `file:line`, the change, the tests, out of scope), get the user's approval, then an implementer agent and a reviewer agent with the briefs below.

Bring the decisions the review list holds into `decisions.md`, in the commit of the change each is about. Report each change's commit back to the triage session.

**Ready to merge.** Hand over with the evidence (tests, CI, the demo walk, how to roll it back) and the one to three parts most worth the user's own review. If the outcome names a time to check its signal, offer a tracker item for it. Once the user is ready to merge, remove the iteration's plan in a last commit, and the whole folder when this was the last iteration, closing it as `flow:flow-conventions` says.

## Briefs

- **Implementer:** worktree, branch and tip; the plan to read first (the iteration's, or the change's write-up); the repository's constraints and exact commands; "if the plan doesn't match the code, make the smallest deviation and report it"; a report file, and a final message with status, commit and a one-line test summary.
- **Reviewer:** the commit range; that plan, `design.md` and the repository's rules; a focus list; the implementer's report, whose deviations it judges rather than trusts; findings with `file:line`, a failure scenario and the smallest fix. Read-only.

## Common mistakes

| Mistake | Instead |
|---|---|
| Building the next iteration while the previous one is in review | Plan it; build once that review settles |
| A reshaped contract split from its consumer | Keep them in one pull request |
| Reviewing only the diff after building | Review the plan first, both rounds |
| Keeping a task nobody asked for | The argue-to-cut round, then the user decides |
| Coding a large change request straight away | Write it up, get approval, then agents |
| Leaving the design pages for the end of the plan | Each iteration describes what it built, in its own pull request |
| Guessing the demo account or committing seed data | `ui:demo-walk`: the user signs in; a throwaway seed script |
