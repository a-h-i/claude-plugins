---
name: triage-review
description: Use when a pull request has review comments to triage (your own or a teammate's, from people or bots), when new comments arrive on a pull request already triaged, or when asked to go through, sort out or answer a review. Collects every thread, verifies each finding against the code, keeps one working list per pull request and decides with the user; never edits code.
argument-hint: "<PR number, or the review text>"
---

# Triage a pull request's review

The user's own `CLAUDE.md` and rules come first, then the repository's `CLAUDE.md`, then the prompt, then this plugin, then superpowers' defaults.

Load `flow:flow-conventions` for the planning folder and the review list. This session decides with the user and records; it does not edit code. Code changes go to the session building the pull request (`flow:build-slice`, or whoever builds it), as a reviewer's finding, so the branch has one author and the list stays the record of what was decided. Asked to "just fix it" here, even in the same message as the review, leave the code alone, say why in one line and give the change request instead: a direct request is the case this rule is for.

## 1. Read before judging

The work's `design.md`, `decisions.md`, and the slice's `plan.md` when the pull request is a slice. A pull request with no planning folder may have a tracker item: read it if a connector can; its comments may hold the plan. A comment is judged against these as well as the code.

## 2. Collect and verify

Get the review: `gh pr view` and the review threads when `gh` works, else the text the user gave. If neither is available, say what could not be read and ask for the comments; never invent findings.

Then, in the first way available:

1. **Workflow tool:** run `flow:triage-findings` (if the name is unknown, `scriptPath: ${CLAUDE_PLUGIN_ROOT}/workflows/triage-findings.js`) with `{pr}` or `{findings}` (the review text). It collects, groups, verifies each group and orders the walkthrough.
2. **Inline**, with the fields in `references/finding-fields.md`:
   - Collect: split, grade, dedupe and group the comments yourself, or with one subagent for a large review.
   - Verify: one `flow:finding-verifier` agent per group, all spawned in one message so they run in parallel, each given the item, the head commit and where the code is. Do this even for a review of one or two comments: the verdict is worth having from a reader who did not write the triage; only `simple-batch` NOTE nits skip it.
   - Apply the premise rule: any `unverified` premise makes the verdict UNCERTAIN; a verifier that failed leaves its group unverified.
   - Recommend: merge items one fix covers, list conflicting recommendations, order BLOCKER first, then what others depend on, then SHOULD-FIX, then NOTE.

The verifier's smallest fix is a suggestion, not a decision.

## 3. The list

Write it before presenting anything: one file per pull request, in the format `flow:flow-conventions` gives, shared with `flow:review-pr`. It goes at the one path `flow:flow-conventions` gives for the pull request; one with no planning folder still gets one, at `.planning/review/pr-<number>.md`. Each group is a row; its verdict and evidence go in the row's section.

- A REFUTED item keeps its row: Kind question, the reply cites the evidence. A dropped item needs no row; mention it.
- Each item, in the list and in the reply, carries its verdict word: CONFIRMED, REFUTED or UNCERTAIN.
- An UNCERTAIN item names the unverified premise and what would settle it. An unverified group gets a row with "Holds at head?" left open, to check by hand.
- A comment that runs into a recorded decision, the design or the slice's scope names the decision or line it contradicts. The user decides whether it stands; a change is recorded as a new decision.

## 4. Decide with the user

Present the open rows in walkthrough order, each with a recommendation; ask the verifier's question where it has one. Record each decision as `flow:flow-conventions` says; the row links to it.

## 5. Hand over

For each decided change, give the session building the pull request a change request written as a reviewer's finding: the commit it was checked at, `file:line`, what is wrong, the change wanted. Large or small is that session's call. Wait for the commit it reports back.

## 6. Reply

Post the reply on each thread once its commit has landed, citing the commit; a question gets its answer, an out-of-scope item where it is handled. Show the user every reply's text first and post only after a yes. Mark the row.

## Common mistakes

| Mistake | Instead |
|---|---|
| Keeping the list only in chat | The review list file, extended each round |
| A row per reviewer, or one point decided twice | One row with every thread that raised it |
| Turning a "why?" into a code change | Answer it; change only on the user's decision |
| Judging against the code alone | Read the design, decisions and plan first |
| Editing code from this session | A change request to the session building the pull request |
| Calling a claim confirmed on a premise nobody checked | UNCERTAIN, with what would settle it |
| Replying before the change has landed | Reply with the commit |
