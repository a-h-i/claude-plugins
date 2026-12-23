---
name: validate
description: Use when accepted work is due to be looked at for its outcome — the date or the signal the outline named has come, the human asks whether something worked, what happened after a release, or what is still waiting to be validated — or when a plan is about to be closed. Gathers the evidence, says whether the outcome occurred, did not, or can't be told, and turns the answer into what is pulled next.
argument-hint: "[the plan, or nothing to list what is waiting]"
---

# Validate

The user's own rules come first, then the repository's, then the prompt, then this plugin.

| | |
|---|---|
| Pulled by | the time or the signal the outline named, or the human asking |
| Takes in | accepted work, and its "How we'll know" |
| Hands on | occurred, did not occur, or can't be told, each with its evidence, and what follows from it |
| Done when | the evidence says which, and the human has seen it |
| Stops the line | the evidence was never collected; the outcome that was agreed can't be observed at all |

A merge is not an outcome. Code, pull requests and features shipped count for nothing until the change they were meant to cause is seen. Accepted work that nobody looks at again is inventory.

Load `groundwork:plan-folder` for the plan folder.

## What waits

A plan is closed when its outcome is validated or given up, not when its last iteration is accepted. Its folder shrinks to its `README.md`, which carries:

```
State: accepted <YYYY-MM-DD>, waiting to be validated
Outcome: <what was meant to change, for whom>
How we'll know: <what will be looked at>
Look on: <a date, or the event that makes it visible>
```

- **Each line comes from the outline,** written when the idea was shaped. An outline without "How we'll know" goes back to `flow:discover` before anything is built.
- **An iteration with a signal of its own** gets the same four lines under its row.
- **The line lead reads these at each handover** and names what is due. Nothing here runs on its own.

## Looking

1. **Gather the evidence the outline named,** and only then anything else that bears on it: what the product records, what the people it was for say or do, the chore that stopped, the error that no longer appears. A query or a script where one can answer, so it can be run again.
2. **Say what was looked at, over what period, and what it showed.** A number comes with what it was before. Never invent one, and never round a guess into a figure.
3. **Check it is this change's doing** as far as that can be told: what else changed in the period, and whether those it was for used it at all.
4. **Name what the evidence can't show.**

These are not evidence of the outcome: the tests pass, the demo went well, it was merged, it was deployed, nobody complained.

## The answer

| Answer | Means | What follows |
|---|---|---|
| **Occurred** | the change that was wanted is seen | the plan is closed; what was learned about why it worked is kept where it will be used |
| **Did not occur** | it was looked for properly and is not there | a finding, reported as plainly as a success: to `flow:discover`, with what was seen, to decide whether to change it, try something smaller, or remove what was built |
| **Partly** | some of it, or for some of those it was for | say which part, and treat the rest as "did not occur" |
| **Can't be told** | the evidence doesn't exist or doesn't separate this change from the rest | say what is missing; collecting it is work for the queue, or the human gives it up on purpose |
| **Too early** | the period hasn't run | a new "Look on" date, once; a second postponement is "can't be told" |

- **The human reads the evidence and agrees the answer.** It is their outcome.
- **An outcome that did not occur is not a failure of the report.** Softening it is.
- **What was built for an outcome that did not occur is a cost** each later change pays. Removing it is a full result.
- **"Can't be told" twice for the same reason** goes to `flow:improve`: the way outcomes are stated or measured here needs to change.

## Closing

Once the answer is agreed:

1. Record it in the area page where it explains a choice ("kept because …", "removed because …"), or in `design/not-doing.md` for something given up.
2. Close the plan as `groundwork:plan-folder` says under "When the work is done", and remove its folder and close its issue, which stays open until then. The pull request says where each part went and what was dropped.
3. Tell the human what it cost in their attention, where that was tracked, next to what it gave.

**Given up on purpose** is also a close: the human decides an outcome is no longer worth looking for, and the plan's last commit says so.

## In proportion

A small change with an obvious result is validated in a line at acceptance: "the command now exits 0 on an empty file; seen". The four lines and a later look are for outcomes that show only with time or use.
