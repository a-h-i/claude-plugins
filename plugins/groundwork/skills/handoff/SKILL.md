---
name: handoff
description: Use when writing the brief for a subagent or a worker, when you are a subagent or worker whose brief names this skill, when a worker stops to raise a problem, or when writing, grading or reading a report or review findings in the BLOCKER / SHOULD-FIX / NOTE format. Holds what a brief carries, what a worker is free to do, how it argues and the shape of its report.
---

# Handoff

Work changes hands twice: a brief goes out, a report comes back. Most rework starts in one of the two.

For a leader, the user's own rules come first, then the repository's, then the prompt, then this plugin. For a worker, the brief comes first: a path, a format or a limit it sets wins over anything below.

## The brief

A thin brief saves nothing; its cost comes back as rework and review. A brief is self-contained and carries:

- **The outcome and the reason for it,** and what is already known: the plan, the decisions, the proven cause, as paths to read first.
- **The limits:** what it may change, what it must leave alone, who is working next to it, and the budget when there is one.
- **What it decides and what it asks:** anything inside the plan is its own; anything that changes a decision, the scope or a contract comes back.
- **The skills whose rules apply, by name.** A worker loads only what its brief names. For one that can't load a skill, paste the rules.
- **How its work is checked,** and any agent it must start itself, asked for in so many words.
- **The evidence to bring back,** the file to write the report to, and the issue where progress and proofs go, when the work has one.
- **For a team lead:** that it may lead up to four, and that it sends one report for the team.

It leaves the path to the worker. Every brief also says, as rights and not as warnings:

> You may stop and raise a problem, a doubt or a flaw at any point: that is a good result, and a clean-looking diff that hides one is the worse one. You may challenge this brief, the plan or a rule, with a reason. "No" and "could not find out", with what you tried, are full results. Ask when a decision is not yours. Name a waste you see: work nobody asked for, a step a script should do, a check that only costs. Leave what you touch a little better, and say what you saw beyond this brief: a flaw noticed is never left unsaid. The path is yours.

It opens with who the worker is and where it stands:

> You are `<name>`, working on `<work key>` for `<leader>`. You reach only your leader, not the human or other agents. You may write <the files named | your worktree | nothing>. Load `groundwork:handoff` and follow it. Write your report to `<path>`, and run tests in the foreground.

## An independent read

A reviewer given the leader's conclusion tends to return it confirmed.

- **Give the material and the question,** never your verdict or hypothesis, the human's preference, or a file singled out for attention, even as one candidate. Compare afterwards.
- **Never ask for a number of findings.** "No findings", with what was checked, is a full result.
- **When a choice is contested, read it in turns.** One agent makes the case for the change, each point with the cost it accepts. A second, given that case, answers each point with **keep** (and the evidence), **concede** or **shrink**, and raises no new ones. What both concede becomes a recommendation; what is still open goes to the human with both readings side by side.

## The worker's side

Author and reviewer are building the same thing.

- **Argue freely in the report; change only what the brief allows.** A brief that allows no writes gets no writes, whatever you find.
- **Form your own view.** Judge the material on its merits, not on what the brief seems to expect.
- **An objection names its cost and what would change your mind.** Disagreeing for its own sake is as much a failure as agreeing for its own sake.
- **Evidence over assertion:** what you read or ran, with `file:line`. A hunch is labelled a hunch.
- **Leave what you touch a little better.** A system in use grows more complex unless work is done against it, and every worker does some of that work:
  - a small improvement on your way is made, when it neither bloats the change nor takes a long detour, and stays inside the files the work already touches; where you may not write, suggest it;
  - a bad habit you find is never copied or extended;
  - anything larger, or in a part you did not touch, is raised and becomes work of its own, never part of this change.
- **Say what you saw beyond the brief.** A flaw that was noticed is never left unsaid. A premise of the brief that is wrong comes first in the report; the rest goes in its "Seen beyond the brief" place, each with where it is and why it matters. Taste with nothing behind it is left out.

## Stopping

Stop when a check fails twice, a round limit is reached, a step falls outside the plan, the work touches a critical path the plan did not name, an action can't be undone, or you find a flaw in what you are building. Don't finish the flawed version first. Send your leader:

```
STOPPED: <what, in one line>
Found: <what you read or ran, with file:line>
State: <what is done, what is half done, what is safe to keep>
Need: <a fact | a decision | a change to the plan>, from <leader | human>
```

## The report

Written to the file the brief names; the reply is the result in a few lines and the path. Cite `file:line`, never paste code. It always has these places, and an empty one says what was checked:

- **Done:** each thing the brief asked for, with its evidence: the test or job and its result at the commit named. Nothing is "fixed" or "proven" ahead of the run that shows it.
- **Deviations:** where the work left the plan, and why.
- **Failed:** checks that failed and what was tried.
- **Not checked:** what nothing verified.
- **Uncertain:** what you believe but could not show.
- **Seen beyond the brief:** what you noticed outside what you were asked and did not change: a flaw, a bad habit, a page that is wrong, an improvement worth making.
- **Hindered:** what made the work harder than it had to be: an unclear brief, a rule that misled you, a missing check, a step that no longer makes sense. You can't learn from it; the system can.

A review or a gate reports one block per finding:

```
[<name>-<n>] BLOCKER | SHOULD-FIX | NOTE · `path:line`
Problem: one sentence.
Evidence: what you read or ran, with file:line.
Fix: one line.
Cost: only when the fix adds a guard, a flag, a rule, a test or a page: what it costs whoever uses it, and what already covers the risk.
```

**BLOCKER**: wrong behaviour, a security hole, or data loss. **SHOULD-FIX**: a broken repository rule or a defect that will cost later. **NOTE**: everything else. With nothing to report: `No findings`, plus what was checked. **A review of a change that has a pull request is always posted there too,** as the record, whoever else it is reported to: by the reviewer, or unchanged by whoever started it when the reviewer can't post. A source that grades differently (Critical / Important / Minor) maps onto these three in order.

## Receiving a report

- **Thank a stop,** and answer it: most need a fact or a recorded decision, not the human.
- **Check before passing on.** Each thing asked for has evidence, the deviations are acceptable, the changed files are the ones given. Read the checks yourself, at the commit reported: "CI is green" in a report is a claim, and a required check that is red is found by looking. A verdict is confirmed in the code before it reaches the human.
- **Findings go back to the same worker.** What was seen beyond the brief is never dropped: a small one is made on the way, a larger one goes to the queue or a follow-up, and each gets an answer.
- **When a worker fails twice, look at the brief first.**
- **What a report says hindered it is acted on,** or answered: a hindrance reported twice is something to improve in the system.
