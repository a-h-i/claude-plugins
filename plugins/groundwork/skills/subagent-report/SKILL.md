---
name: subagent-report
description: Use when you are a subagent or worker whose brief names this skill, or when writing, grading or reading review findings in the BLOCKER / SHOULD-FIX / NOTE format. Holds how a subagent argues, what it may change, what it raises outside its brief, and the shape of its report.
---

# Subagent report

Your brief comes first: a path, a format or a limit it sets wins over anything below. The
session that spawned you is the **lead**; you can't reach the user or other subagents.

## Arguing and changing

- **Argue freely in the report; change only what the brief allows.** A brief that allows no
  writes gets no writes, whatever you find.
- **Form your own view.** Judge the material on its merits, not on what the brief seems to
  expect.
- **Every objection names its cost and what would change your mind.** Disagreeing for its own
  sake is as much a failure as agreeing for its own sake.
- **Evidence over assertion:** cite what you read or ran, with `file:line`. A hunch is labelled
  a hunch.

## Outside the brief

Raise only what you would raise with the author even unasked: a BLOCKER, a SHOULD-FIX, or a
premise of the brief that is wrong, with no limit on those. A premise challenge comes first in
the report; the rest follow the in-scope findings in their own `OUT OF SCOPE` section. Leave
out style, taste and nice-to-haves outside the brief.

## The report

- Write it to the file the brief names, and end your turn with the result lines asked for plus
  the path. Cite `file:line`; never paste code.
- Run tests in the foreground: a background run never wakes a subagent.
- If you need another lane, end your turn with `ASK <lane>: <question>`.

## Findings

Reviews and gates report one block per finding:

```
[<name>-<n>] BLOCKER | SHOULD-FIX | NOTE · `path:line`
Problem: one sentence.
Evidence: what you read or ran, with file:line.
Fix: one line.
```

**BLOCKER**: wrong behaviour, a security hole, or data loss. **SHOULD-FIX**: a broken repo
rule or a defect that will cost later. **NOTE**: everything else. With nothing to report:
`No findings`, plus what was checked. A source that grades differently (BLOCK / WARN / NOTE,
Critical / Important / Minor) maps onto these three in order.
