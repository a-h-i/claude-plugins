---
name: review-pr
description: Use when reviewing a pull request, branch or commits, your own or a teammate's, before merge — including "review this PR", "what do you think of these changes" or a review a reviewer asked you to prepare. Confirms the change's intent first (from the planning folder, the tracker, or by asking only about what is written nowhere), runs the repo's review lanes, writes the findings into the pull request's review list and prints the review; never edits code.
argument-hint: "[PR number or URL | commit SHAs]"
---

# Review a pull request

The user's own `CLAUDE.md` and rules come first, then the repository's `CLAUDE.md`, then the prompt, then this plugin, then superpowers' defaults.

Load `flow:flow-conventions` (planning folder, review list) and `groundwork:subagent-team` (spawning reviewers, the findings format). This session reviews, records and decides with the user; it never edits code.

A reviewer reading a diff has the code but not the requirements; most business-logic bugs are code that does exactly what it says, which is not what was wanted. Step 1 closes that gap before anything is judged.

## 1. Intent

**Read the change.** A PR → `gh pr diff` and `gh pr view --json title,body,commits`; SHAs → `git show`; nothing → the current branch against its base (the branch below it in a stack). Read the full changed files and one hop of callees and callers, not the hunks alone. Where git or `gh` can't run, use what the user gave and say so.

**Say what it does.** A plain-English paragraph (two to four sentences, no method names: what behaviour changed and, as the PR claims, why), then a numbered map of behaviours, grouping methods that implement one behaviour:

> **N. When `<trigger or condition>`, the system `<does what>`.** *Implemented by:* `a()`, `b()` · *Touches:* `<writes, state change, external call, or nothing>`

**Find the intent of each behaviour,** in this order: the work's `design.md` and `decisions.md` (`.planning/<key>/`, key from the branch, PR or commits), the slice's `plan.md`, the tracker item if a connector can read it, the PR body. The PR body and tracker are claims to check, not authorities. If a source can't be read (no connector, no planning folder), say which and go on.

**Ask only about the gaps.** A behaviour whose intent no source records, or whose code contradicts its source, becomes a question for the user. Ask one at a time, each with your recommended answer and the suspicion behind it ("action 2 charges on day one — I'd expect a grace period; is no grace period intended?"); a "yes" accepts the recommendation; stop when no gap is left. The map is shown with the first question, so the user can also correct a misread of the code. When every behaviour's intent is recorded and matched, ask nothing and say where the intent came from.

Tag each behaviour once its intent is settled: `sound` (matches), `concern` (matches, with a risk worth flagging), `mismatch` (contradicts the intended rule), `unresolved` (still open; accepted as known-open by the user).

## 2. Lanes

Classify the blast radius first: a destructive or irreversible migration, async or eventually consistent work, authorization, data crossing a tenant or trust boundary, money or scoring math, or none of these. Classification only ever adds scrutiny; it never shortens the review.

Spawn reviewers in one message, as `groundwork:subagent-team` says, whatever the size of the change:

- always `groundwork:aposd-engineer` for the design of the change;
- `groundwork:clean-code-engineer` when the change adds or reshapes code worth a readability pass;
- the repository's own agents (`.claude/agents/`) whose description matches the changed areas or a high-risk class, and its `.claude/review/` rules, given to the lanes they concern;
- the router of any installed plugin that covers the stack, for its lanes.

Brief each with the PR, the commit checked, the changed files and the intent from step 1. A design finding is SHOULD-FIX or NOTE, never BLOCKER, unless the only fix would hide an error a caller needs. While the lanes run, make the lead's own pass: correctness, security, edge cases, missing tests, and the high-risk work no lane owns.

## 3. The list

Write it before presenting: one file per pull request, in the format `flow:flow-conventions` gives (its table header is exactly `| # | Item | Threads | Kind | Holds at head? | Recommendation | My reply | Status | Link |`), shared with `flow:triage-review`. It goes in the work's folder (`.planning/<key>/review/pr-<number>.md`, or under `slice-N/` for a slice); a pull request with no planning folder still gets one, at `.planning/review/pr-<number>.md`.

- Threads name each source as `review-pr (<lane>), file:line`.
- From step 1: `mismatch` is a BLOCKER, `concern` a SHOULD-FIX, an accepted `unresolved` a question row for the author; `sound` behaviours fill the Confirmed sound line.
- A finding that contradicts a recorded decision, the design or the slice's scope names the entry or line; the user decides whether it stands, and a change is recorded as a new decision.
- **Recommendation** is yours; **My reply** is the text that would go on the pull request.

## 4. Present and decide

```
# Review: <PR title or commit range> (checked at <sha>)

In plain English: <one or two sentences on what the change does>
Intent: <from design.md / decisions.md / the tracker | confirmed with the user | not confirmed: <which sources were missing>>

<open rows, BLOCKERs first: #, severity, item, file:line, recommendation>

Worth your own look: <one to three parts or interfaces, each with the reason>
Confirmed sound: <behaviour>; <behaviour>; …
Verdict: changes needed | approve with comments | approve
```

Any open BLOCKER makes the verdict "changes needed". Then put the open rows to the user, each with your recommendation, and record each decision as `flow:flow-conventions` says.

## 5. After the decisions

- **A teammate's pull request:** post only when the user asks, as one pending review with a comment per row at its `file:line`, from the My reply column, with the text shown to the user first. Mark the rows `replied`.
- **The user's own pull request:** when the user says so, send each decided change to the session building it (the `build-slice` skill for a slice) as a reviewer's finding: the commit checked, `file:line`, what is wrong, the change wanted. Mark the row `done in <sha>` when its commit lands.

## Common mistakes

| Mistake | Instead |
|---|---|
| Judging the diff hunks alone | Full changed files, one hop out, against the recorded intent |
| Asking the user what the design already says | Ask only where intent is written nowhere |
| Neutral questions | Each with your suspicion and a recommended answer |
| Keeping the findings only in chat | The pull request's list, extended each round |
| A design finding that blocks | SHOULD-FIX or NOTE |
| Posting or editing code unasked | Post on request with the text shown first; changes go to the building session |
