---
name: build-slice
description: Use when planning, building, demoing or changing one slice of shaped work (a slice from a story's design, or the single slice of a bug or small request), when a change request for a slice arrives from a review or triage session, or when asked to start, plan or build "slice N". Plans with superpowers, reviews the plan (lanes, then an argue-to-cut round), builds, walks the demo and handles review changes.
argument-hint: "<key> <slice number>"
---

# Build a slice

The user's own `CLAUDE.md` and rules come first, then the repository's `CLAUDE.md`, then the prompt, then this plugin, then superpowers' defaults. A repository rule about branches, pull requests or stacking wins over anything below.

Load `flow:flow-conventions`, `groundwork:subagent-team` and `groundwork:code-conventions` (pass it to implementers and reviewers too). Work from the slice's lines in `design.md` (Demo, Brings, Watch, Mock, Signal) and the `outline.md` it serves, or from `slice-1/plan.md` for work shaped as one slice.

## 1. Before building

**Hold while the previous slice is in review.** If the previous slice's pull request is open with review comments or changes requested, plan this slice but don't build it: every review fix would have to be carried into this branch, and this slice would have to follow whatever the review changes. Say so, and offer the plan or other work meanwhile. Build once that review has settled.

## 2. Slice recon

Read-only agents for the interfaces the slice touches, one per area: the repository's own agents (`.claude/agents/`) whose description matches the area, else an exploring agent. Brief them with the slice's lines and ask for exact names and `file:line`. Reports go to `reports/`.

## 3. The plan

Write it yourself with `superpowers:writing-plans`, as `slice-N/plan.md` (for work shaped as one slice, expand the file `flow:shape-idea` or `flow:shape-fix` wrote, keeping its lines). Besides that skill's tasks:

- **Pull request boundaries and order.** One pull request per slice by default. When this slice needs an unmerged earlier one, stack it on that one (with `gh stack` when installed), unless the repository or the user says otherwise. Split a slice into several pull requests only where each keeps the contract additive (new endpoints, optional fields); a reshaped contract ships with the code that consumes it.
- **Signals.** If the outcome has signals, how this slice's is measured: what the product already records first, new instrumentation only where nothing answers.
- **Trust boundaries.** If the slice changes how data is identified or authorized, trace it end to end before deciding.
- **Out of scope**, one line: other slices' work stays out.
- **Decisions this plan makes**, for the user to check.

Also write `slice-N/demo.md` in `ui:demo-walk`'s shape: the starting state, and numbered steps, each `<action, as whom> → <expected result>`.

## 4. Plan review

Two rounds, whatever the plan's size: a small plan is where an unrequested task slips through unnoticed. Each reviewer gets the plan's path and: "review the plan as if it were the diff, check its claims against the code, don't re-argue agreed decisions unless their implementation is the problem, flag anything a task produces that nothing uses and any missing piece", findings in `groundwork:subagent-report`'s format.

**Round 1, design and audit**, in one message: `groundwork:aposd-engineer`, `groundwork:clean-code-engineer`, and each repository agent or `.claude/review/` rule that matches what the plan touches.

**Round 2, argue to cut**, right after round 1, on the plan with round 1's findings attached as proposed changes, in strict turns:

1. **CUTTER** (a general-purpose agent): for every task, test, migration and pull request, does the slice's Demo or the outcome need it now? Proposes removals, deferrals, merges and smaller alternatives, each with the risk it accepts.
2. **DEFENDER** (a general-purpose agent), given the CUTTER's list: answers each with **keep** (the evidence: a design line, a decision, a `file:line`), **concede**, or **shrink** (a smaller form that keeps what matters). No new findings.
3. You resolve: a conceded cut becomes a recommendation to cut; a contested one goes to the user with both arguments side by side.

Run both rounds before going to the user. Then verify every BLOCKER yourself in the code, merge both rounds into one list with a recommendation each, and let the user decide. Record each decision; revise the plan and say what changed. Hand the plan over naming the one to three parts most worth the user's own review, with the reason.

## 5. Build

`superpowers:subagent-driven-development`, with the repository's own agents as implementers where they match. The first dispatch carries the repository's commands from its `CLAUDE.md`. A pre-existing problem found on the way goes to the user, not into the pull request.

## 6. Review cycle

**Author's review, then the demo.** In a separate session, `flow:review-pr` on the draft pull request; its change requests are handled as below. Then walk `slice-N/demo.md` with `ui:demo-walk`. Repeat after any large change.

**Team review.** A separate session triages it with `flow:triage-review` and sends change requests here as reviewer's findings. For each:

- **Small** (a rename, inlining a helper, a constant): make it.
- **Large** (routes, authorization, a model, several layers): don't start on the code. Write `slice-N/specs/<n>-<topic>.md` (status line, the problem at a named commit with `file:line`, the change, the tests, out of scope), get the user's approval, link it from the decision the triage session recorded, then an implementer agent and a reviewer agent with the briefs below.

Report each change's commit back to the triage session.

**Ready to merge.** Hand over with the evidence (tests, CI, the demo walk, how to roll it back) and the one to three parts most worth the user's own review. If the outcome names a time to check its signal, add that as a README follow-up.

## Briefs

- **Implementer:** worktree, branch and tip; the spec to read first; the repository's constraints and exact commands; "if the spec doesn't match the code, make the smallest deviation and report it"; a report file, and a final message with status, commit and a one-line test summary.
- **Reviewer:** the commit range; the spec, `design.md` and the repository's rules; a focus list; the implementer's report, whose deviations it judges rather than trusts; findings with `file:line`, a failure scenario and the smallest fix. Read-only.

## Common mistakes

| Mistake | Instead |
|---|---|
| Building the next slice while the previous one is in review | Plan it; build once that review settles |
| A reshaped contract split from its consumer | Keep them in one pull request |
| Reviewing only the diff after building | Review the plan first, both rounds |
| Keeping a task nobody asked for | The argue-to-cut round, then the user decides |
| Coding a large change request straight away | Spec, approval, decision link, then agents |
| Rewriting a built plan or spec | A `Changed since:` line under its status |
| Guessing the demo account or committing seed data | `ui:demo-walk`: the user signs in; a throwaway seed script |
