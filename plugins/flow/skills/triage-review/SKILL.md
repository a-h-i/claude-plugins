---
name: triage-review
description: Use when a pull request has review comments to go through, sort out, triage or answer (your own or a teammate's, from people or bots), or new ones arrive on one already triaged. Verifies each finding against the code, keeps one list per pull request and decides with the user; never edits code.
argument-hint: "<PR number, or the review text>"
---

# Triage a pull request's review

The user's own `CLAUDE.md` and rules come first, then the repository's `CLAUDE.md`, then the prompt, then this plugin.

Load `flow:flow-conventions` for the plan folder and the review list. This session decides with the user and records; it does not edit code. Code changes go to the session building the pull request (`flow:build-iteration`, or whoever builds it), as a reviewer's finding, so the branch has one author and the list stays the record of what was decided. Asked to "just fix it" here, even in the same message as the review, leave the code alone, say why in one line and give the change request instead: a direct request is the case this rule is for.

## 1. Read before judging

The plan's `outline.md`, `design.md`, `decisions.md` and the iteration's own plan, as they are on the pull request's branch, and the `design/` and `docs/` pages of the parts it touches. A pull request with no plan folder may have a tracker item: read it if a connector can; its comments may hold the plan. A comment is judged against these as well as the code.

## 2. Collect and verify

Get the review: `gh pr view` and the review threads when `gh` works, else the text the user gave. If neither is available, say what could not be read and ask for the comments; never invent findings.

Then, yourself:

- **Collect:** split the comments into findings and grade each: BLOCKER for a bug, data loss, a security or authorization hole, a data-isolation or API-contract break; SHOULD-FIX for a likely problem or a clear convention violation; NOTE for a nit, style or something optional. Findings with one root cause or one fix are one item. Drop only feedback with no request, or a thread whose concern is visibly fixed at the head, and say which.
- **Verify** each item against the code at the head: name the premises the claim rests on and settle each from the code, by running it, or mark it unverified. Any unverified premise makes the verdict UNCERTAIN.
- **Recommend** the smallest fix that resolves each item, as a suggestion, not a decision. Merge items one fix covers; order BLOCKER first, then what others depend on, then SHOULD-FIX, then NOTE.

## 3. The list

Write it before presenting anything: one file per pull request, in the format `flow:flow-conventions` gives, shared with `flow:review-pr`. It goes at the one path `flow:flow-conventions` gives; a pull request with no plan still gets one, at `design/work/review/pr-<number>.md`. Each group is a row; its verdict and evidence go in the row's section.

- A REFUTED item keeps its row: Kind question, the reply cites the evidence. A dropped item needs no row; mention it.
- Each item, in the list and in the reply, carries its verdict word: CONFIRMED, REFUTED or UNCERTAIN.
- An UNCERTAIN item names the unverified premise and what would settle it. An unverified group gets a row with "Holds at head?" left open, to check by hand.
- A comment that runs into a recorded decision, the design or the iteration's scope names the decision or line it contradicts. The user decides whether it stands; a changed decision is written in the row's section.

## 4. Decide with the user

Present the open rows in walkthrough order, each with a recommendation; ask the open question where an item has one. Record each decision in the item's section, with its reason; the building session brings it into `decisions.md` with the change.

## 5. Hand over

For each decided change, give the session building the pull request a change request written as a reviewer's finding: the commit it was checked at, `file:line`, what is wrong, the change wanted. Large or small is that session's call. Wait for the commit it reports back.

## 6. Reply

Post the reply on each thread once its commit has landed, citing the commit; a question gets its answer, an out-of-scope item where it is handled. Show the user every reply's text first and post only after a yes. Mark the row.

## On your own pull request

When you are the worker that built the pull request (`groundwork:orca-workers`, "The review loop"),
you are its only author, so you triage and fix in this session; there is no user to decide with:

- **Decide alone** on a finding the approved plan covers: fix it, as `flow:build-iteration` says for a small or large change, or answer why not.
- **Send a finding to the lead with `ask`** when it changes a decision, the scope or a contract, or the plan doesn't settle it; leave its thread open until the answer.
- **Reply on each thread** once its commit is pushed, citing the commit; no reply waits for a yes.
- Keep the review list as everywhere else, and report the round's commits to the lead.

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
