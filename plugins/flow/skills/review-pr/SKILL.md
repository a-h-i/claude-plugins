---
name: review-pr
description: Use when reviewing a pull request, branch or commits, your own or a teammate's, before merge — "review this PR", "what do you think of these changes", a review someone asked you to prepare. Settles what the change was meant to do, reviews it against that, and records the findings in the pull request's review list; never edits code.
argument-hint: "[PR number or URL | commit SHAs]"
---

# Review a pull request

The user's own rules come first, then the repository's, then the prompt, then this plugin.

Load `flow:flow-conventions` (plan folder, review list), `groundwork:subagent-report` (the findings format) and `groundwork:code-conventions` (judged as repo rules). This session reviews, records and decides with the user; it never edits code.

Most business-logic bugs are code that does exactly what it says, which is not what was wanted. So settle the intent before judging anything.

## 1. Intent

**Read the change.** A PR → `gh pr diff` and `gh pr view --json title,body,commits`; SHAs → `git show`; nothing → the current branch against its base (the branch below it in a stack; `groundwork:stacked-prs`). Read the full changed files and one hop of callees and callers, not the hunks alone. Where git or `gh` can't run, use what the user gave and say so.

**Say what it does.** Two to four plain-English sentences, no method names: what behaviour changed and, as the PR claims, why. Then a numbered map of behaviours, grouping methods that implement one behaviour:

> **N. When `<trigger or condition>`, the system `<does what>`.** *Implemented by:* `a()`, `b()` · *Touches:* `<writes, state change, external call, or nothing>`

**Find the intent of each behaviour,** in this order: the plan's `outline.md`, `design.md`, `decisions.md` and iteration plan (`design/plans/<name>/`, as on the pull request's branch), the `design/` and `docs/` pages of the parts the change touches, the tracker item, the PR body. The last two are claims to check, not authorities. Say which sources couldn't be read.

**Ask only about the gaps:** a behaviour whose intent no source records, or whose code contradicts its source. One at a time, each with your recommended answer and the suspicion behind it ("action 2 charges on day one — I'd expect a grace period; is no grace period intended?"); a "yes" accepts the recommendation. Show the map with the first question, so the user can correct a misread. With no gaps, ask nothing and say where the intent came from.

Tag each behaviour: `sound` (matches), `concern` (matches, with a risk worth flagging), `mismatch` (contradicts the intended rule), `unresolved` (the user accepts it as open).

## 2. Review

Classify the blast radius first: a destructive or irreversible migration, async or eventually consistent work, authorization, data crossing a tenant or trust boundary, money or scoring math, or none of these. That only ever adds scrutiny; it never shortens the review.

Review it yourself against the intent: correctness, security, edge cases, missing tests, the design of the change, and the repository's `.claude/review/` rules. For an iteration, check that what it built is described in `design/` as built, and cut from the plan. A design finding is SHOULD-FIX or NOTE, never BLOCKER, unless the only fix would hide an error a caller needs. Spawn reviewer agents only when the user asks for them.

## As a reviewer worker

When an Orca spec makes this session the reviewer of a pull request (`groundwork:orca-workers`, "The
review loop"), the spec is the user's ask, and there is no user to talk to:

- **Start the review agents the spec names,** one at a time, each given the change and its intent; check every finding in the code before keeping it.
- **A gap in the intent** is a finding (SHOULD-FIX, "intent not recorded"), not a question.
- **Post the round as one GitHub review** on the pull request: a comment per finding at its `file:line`, opening with its grade and source (`BLOCKER · review-pr (groundwork:aposd-engineer):`), then what is wrong, a failure scenario and the smallest fix. The review's body holds the verdict and the count by grade. On the user's own pull request GitHub allows only comments, so post it as a comment review.
- **Round 2** reads only the fixes and the code they touched, and resolves or answers the earlier threads.
- **Report** the verdict and the counts to the lead. Never edit code, push, or change labels.

## 3. The list

Write it before presenting, at the path and in the format `flow:flow-conventions` gives, also for a pull request with no plan (`design/work/review/pr-<number>.md`). Its table header is exactly `| # | Item | Threads | Kind | Holds at head? | Recommendation | My reply | Status | Link |`.

- Threads name each source as `review-pr, file:line`, or `review-pr (<agent>)` for a reviewer agent's finding.
- `mismatch` is a BLOCKER, `concern` a SHOULD-FIX, an accepted `unresolved` a question row for the author; `sound` behaviours fill the Confirmed sound line.
- A finding that contradicts a recorded decision, the design or the iteration's scope names that line; the user decides whether it stands, and a changed decision goes in the row's section for the building session.
- **Recommendation** is yours; **My reply** is the text that would go on the pull request.

## 4. Present and decide

```
# Review: <PR title or commit range> (checked at <sha>)

In plain English: <one or two sentences on what the change does>
Intent: <from outline.md / design.md / decisions.md / the tracker | confirmed with the user | not confirmed: <which sources were missing>>

<open rows, BLOCKERs first: #, severity, item, file:line, recommendation>

Worth your own look: <one to three parts or interfaces, each with the reason>
Confirmed sound: <behaviour>; <behaviour>; …
Verdict: changes needed | approve with comments | approve
```

Any open BLOCKER makes the verdict "changes needed". Then put the open rows to the user, each with your recommendation, and record each decision in the review list; this session commits nothing to the branch.

## 5. After the decisions

- **A teammate's pull request:** post only when the user asks, as one pending review with a comment per row at its `file:line`, from the My reply column, with the text shown to the user first. Mark the rows `replied`.
- **The user's own pull request:** when the user says so, send each decided change to the session building it as a reviewer's finding: the commit checked, `file:line`, what is wrong, the change wanted. Mark the row `done in <sha>` when its commit lands.
