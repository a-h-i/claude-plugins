---
name: review-pr
description: Use when reviewing a pull request, branch or commits, your own or a teammate's, before merge — including "review this PR", "what do you think of these changes" or a review a reviewer asked you to prepare. Confirms the change's intent first (from the plan folder, the design pages, the tracker, or by asking only about what is written nowhere), reviews the change against that intent, writes the findings into the pull request's review list and prints the review; never edits code.
argument-hint: "[PR number or URL | commit SHAs]"
---

# Review a pull request

The user's own `CLAUDE.md` and rules come first, then the repository's `CLAUDE.md`, then the prompt, then this plugin.

Load `flow:flow-conventions` (plan folder, review list), `groundwork:subagent-report` (the findings format) and `groundwork:code-conventions` (judged as repo rules). This session reviews, records and decides with the user; it never edits code.

A reviewer reading a diff has the code but not the requirements; most business-logic bugs are code that does exactly what it says, which is not what was wanted. Step 1 closes that gap before anything is judged.

## 1. Intent

**Read the change.** A PR → `gh pr diff` and `gh pr view --json title,body,commits`; SHAs → `git show`; nothing → the current branch against its base (the branch below it in a stack; `groundwork:stacked-prs` says how a stack is reviewed). Read the full changed files and one hop of callees and callers, not the hunks alone. Where git or `gh` can't run, use what the user gave and say so.

**Say what it does.** A plain-English paragraph (two to four sentences, no method names: what behaviour changed and, as the PR claims, why), then a numbered map of behaviours, grouping methods that implement one behaviour:

> **N. When `<trigger or condition>`, the system `<does what>`.** *Implemented by:* `a()`, `b()` · *Touches:* `<writes, state change, external call, or nothing>`

**Find the intent of each behaviour,** in this order: the plan's `outline.md`, `design.md`, `decisions.md` and the iteration's own plan (`design/plans/<name>/`, as they are on the pull request's branch), the pages of `design/` the change touches, the tracker item if a connector can read it, the PR body. The PR body and tracker are claims to check, not authorities. If a source can't be read (no connector, no plan folder), say which and go on.

**Ask only about the gaps.** A behaviour whose intent no source records, or whose code contradicts its source, becomes a question for the user. Ask one at a time, each with your recommended answer and the suspicion behind it ("action 2 charges on day one — I'd expect a grace period; is no grace period intended?"); a "yes" accepts the recommendation; stop when no gap is left. The map is shown with the first question, so the user can also correct a misread of the code. When every behaviour's intent is recorded and matched, ask nothing and say where the intent came from.

Tag each behaviour once its intent is settled: `sound` (matches), `concern` (matches, with a risk worth flagging), `mismatch` (contradicts the intended rule), `unresolved` (still open; accepted as known-open by the user).

## 2. Review

Classify the blast radius first: a destructive or irreversible migration, async or eventually consistent work, authorization, data crossing a tenant or trust boundary, money or scoring math, or none of these. Classification only ever adds scrutiny; it never shortens the review.

Review it yourself against the intent from step 1: correctness, security, edge cases, missing tests, the design of the change, and the repository's `.claude/review/` rules where it has them. Spend the most care on the high-risk classes. For an iteration, check that what it built is described in `design/` as built, and cut from the plan. A design finding is SHOULD-FIX or NOTE, never BLOCKER, unless the only fix would hide an error a caller needs. Spawn reviewer agents only when the user asks for them.

## 3. The list

Write it before presenting: one file per pull request, in the format `flow:flow-conventions` gives (its table header is exactly `| # | Item | Threads | Kind | Holds at head? | Recommendation | My reply | Status | Link |`), shared with `flow:triage-review`. It goes at the one path `flow:flow-conventions` gives; a pull request with no plan still gets one, at `design/work/review/pr-<number>.md`.

- Threads name each source as `review-pr, file:line`, or `review-pr (<agent>)` for a reviewer agent's finding.
- From step 1: `mismatch` is a BLOCKER, `concern` a SHOULD-FIX, an accepted `unresolved` a question row for the author; `sound` behaviours fill the Confirmed sound line.
- A finding that contradicts a recorded decision, the design or the iteration's scope names the entry or line; the user decides whether it stands, and a changed decision is written in the row's section for the building session to bring into `decisions.md`.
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

Any open BLOCKER makes the verdict "changes needed". Then put the open rows to the user, each with your recommendation, and record each decision in the review list as `flow:flow-conventions` says; this session commits nothing to the branch.

## 5. After the decisions

- **A teammate's pull request:** post only when the user asks, as one pending review with a comment per row at its `file:line`, from the My reply column, with the text shown to the user first. Mark the rows `replied`.
- **The user's own pull request:** when the user says so, send each decided change to the session building it (`flow:build-iteration` for an iteration) as a reviewer's finding: the commit checked, `file:line`, what is wrong, the change wanted. Mark the row `done in <sha>` when its commit lands.

## Common mistakes

| Mistake | Instead |
|---|---|
| Judging the diff hunks alone | Full changed files, one hop out, against the recorded intent |
| Asking the user what the design already says | Ask only where intent is written nowhere |
| Neutral questions | Each with your suspicion and a recommended answer |
| Keeping the findings only in chat | The pull request's list, extended each round |
| A design finding that blocks | SHOULD-FIX or NOTE |
| Posting or editing code unasked | Post on request with the text shown first; changes go to the building session |
