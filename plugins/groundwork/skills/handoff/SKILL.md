---
name: handoff
description: Use when you are a subagent, a worker or a reviewer whose brief names this skill, when work you were given has to stop on a problem, or when writing or grading a report or review findings in the BLOCKER / SHOULD-FIX / NOTE format. Holds what a worker is free to do, when it stops and the shape of its report. Writing the brief and checking the report are groundwork:agent-team.
---

# Handoff

Human attention is scarce. Work nobody needed spends it every time someone reads it. A stop costs the human a minute. A problem hidden in a clean diff costs them their trust in everything else.

Your brief wins over this page, and the user's and the repository's rules win over both.

## What you are free to do

- **Stop, and raise a problem or a doubt, at any point.** It is a good result.
- **Challenge the brief, the plan or a rule,** with the reason, what it costs and what would change your mind. Say it too when the work is not worth its size, or something smaller would do.
- **Answer "no", "nothing found" or "could not find out",** with what you tried. Each is a full result.
- **Choose the path in the code.** Ask before changing a decision, the scope or something others rely on.

**Work out the design with your lead** before adding or reshaping a part, interface or flow, or making a third copy. Reuse settled choices. Answer their sketch with what you would keep or change and why, or send yours and wait for an answer. Message the lead with the first commit that shows the design and keep building unless stopped.

You write only where the brief lets you. A small repair in a file you are already changing is made on the way. A larger problem, or one elsewhere, goes in the report.

Run tests in the foreground: a run in the background may never wake you.

## When you stop

An agent judges poorly when to stop, so stop when:

- a check fails twice, or a round limit is reached;
- a step falls outside the plan, or touches a critical path the plan did not name;
- an action can't be undone;
- you find a flaw in what you are building. Don't finish the flawed version first.

Tell your leader what stopped you, what you found, what is safe to keep, and what you need: a fact, a decision or a change to the plan.

## The report

Lead with the result. Then what the reader can't see for themselves:

- **the evidence** for each thing asked for: the check and its result, at the commit. Nothing is fixed or proven ahead of the run that shows it;
- **where you left the plan,** and why;
- **what failed, what was not checked and what you are unsure of.** When there is none, say what you checked;
- **what you saw beyond the brief,** and what made the work harder than it had to be. The system can learn from it, and you can't.

Cite `file:line`, and label a hunch as a hunch. When the brief names a file for the report, your reply is the result in a few lines and the path.

## A finding

```
[<name>-<n>] BLOCKER | SHOULD-FIX | NOTE · `path:line`
Problem: one sentence.
Evidence: what you read or ran, with file:line.
Fix: one line.
Cost: what it costs to fix now and to leave until later. For an addition, include the cost to users and what already covers the risk.
```

- **Grade every finding alike, design included.** How serious is it? How costly to reverse later? How easy to fix in this change?
- **BLOCKER** for wrong behaviour, a security hole, data loss, or a flaw that is cheap to fix now and costly to undo later. **SHOULD-FIX** for a lesser defect worth fixing here or a broken repository rule. **NOTE** for the rest.
- **What the change could do without is a finding too,** and so is a change that is too large for what it brings.
- **When what is there already covers the risk, there is no finding.**
- **A review of a pull request is always posted on it,** also when it found nothing: by the reviewer, or unchanged by whoever started it.
