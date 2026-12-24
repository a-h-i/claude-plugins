---
name: improve
description: Use when something that went wrong should not go wrong again, or the way the work is done should change — the human corrected the same thing twice, a finding came back in review, a line was stopped, a worker reported what hindered it, an iteration ended, a waste was named, or someone asks for a retrospective, a new rule, guard, check or hook, or to cut a rule or a step that no longer earns its place. Finds the cause in the system and places one small change at the highest place that can hold it.
argument-hint: "[what happened, or the rule or step in question]"
---

# Improve

The user's own rules come first, then the repository's, then the prompt, then this plugin.

| | |
|---|---|
| Pulled by | something that cost attention twice, or once when it could not be undone |
| Takes in | what happened, with its occurrences |
| Hands on | one small change to the system, placed and verified; or a recorded "not worth it" |
| Done when | the change is in, its enforcer is named, and the next run shows it holds |
| Stops the line | the only fix weakens a guard or a check; the cause is a recorded decision; the change is costly to reverse |

Every problem asks two questions: what is wrong in the product, and why the system let it through. The first is fixed where it was found. This station answers the second. An agent does not get better with experience; the skills, rules, guards and checks do.

Load `groundwork:plan-folder` for the plan folder, and `groundwork:agent-team` before sending anyone to look.

## What pulls it

- **A repeated correction:** the human said the same thing a second time.
- **A finding that came back,** in a later round or a later iteration (`flow:review`, "Feed back").
- **A stopped line,** once the stop itself is answered.
- **What a worker said hindered it,** in its report's "Hindered" place: an unclear brief, a rule that misled it, a missing check, a step that no longer makes sense.
- **The end of an iteration:** ask what cost attention. The answer is short, and often "nothing".
- **A waste someone named:** output nobody asked for, the human waiting, a full review for a typo, context rediscovered every session, an agent doing what a script could.
- **A rule or a step under doubt,** proposed for cutting.

**Once is not enough,** unless the failure could not be undone. A rule for every incident is overproduction. A first occurrence is noted in the plan's `findings.md`, with enough to recognise the second.

## 1. What happened

From what was seen, not from memory: the occurrences, each with its source (a thread, a commit, a report, the human's words). Say what it cost: whose attention, how much rework.

## 2. Why the system let it through

Ask of the system, not of the worker. "The agent forgot" and "the human was careless" are never causes: an agent has no memory, and a rule that depends on willpower fails. Look, in this order:

- **The design:** could the mistake be expressed at all?
- **The brief or the scenario:** was it thin, or silent on this?
- **A guard or a check:** is one missing, or did one exist and pass?
- **The guidance:** is the rule absent, buried, contradicted by another, or too large for the context it lands in?
- **A page:** is it wrong, or missing the reason?
- **The worker:** was this a script's job given to an agent, or the human's decision left to one?

Fix the cause, not the symptom. When the cause is not clear, say so, and send a question to `flow:discover`.

## 3. Place it

One lesson, one small change, at the highest place that can hold it:

| Place | The mistake | Example |
|---|---|---|
| 1. The design | can't be expressed | a type, an interface with no wrong way to call it, a generator |
| 2. A guard | is blocked | a hook, a permission, a schema |
| 3. A check | shows at once | a test, a linter, a CI job |
| 4. Guidance | is warned against, when the work is relevant | a skill, a rule, a line in the agent instructions |
| 5. A page | is argued against, with its reason | `design/`, `docs/` |

- **Go down a place only with a reason:** what makes the higher one impossible or out of proportion here.
- **A mechanism is cheap, specific and at the source.** Its message says what to do instead, so the knowledge arrives when it is needed.
- **A hard rule names what enforces it.** One that says never, always or must, and that nothing holds, says so. Check that a named enforcer exists.
- **A hard rule a guard now holds can leave the guidance.** The page keeps the reason.
- **Deterministic first.** A step that must come out the same every time becomes a script, and can join CI.
- **Never weaken a guard or a check to get past it.**

## 4. Or remove

Improving also removes. Propose cutting:

- a rule, a check or a step that has not caught anything and costs attention each time;
- a check that raises false alarms, when it can't be fixed;
- a rule written for an older model's weakness: test it again when the model changes;
- guidance a mechanism now holds;
- a practice that costs more here than it gives, Katachi's own included, with the evidence.

## 5. Who decides

| The change | Decided by |
|---|---|
| A brief, a scenario template, a line of guidance inside this work's own plan | the line lead |
| A check or a guard in the repository, a rule in its agent instructions, a page | the human, shown as a small change with its reason |
| The design of the product | the human, as work of its own through `flow:plan-iterations` |
| The user's own rules, or a skill of a plugin | the human; write the proposed text, never edit them yourself |

Show the human, in a few lines: what happened and how often, the cause, the change and where it is placed, what it costs each time it runs, and what was considered and not done. They decide how the work is done.

## 6. Make it, and see that it holds

- **It is ordinary work:** small ones are made on the way, in a change of their own; larger ones enter the queue as an item, through the stations. It never rides inside an unrelated pull request.
- **Verify it.** A guard or a check is shown failing on the mistake and passing without it. Guidance is judged over several runs, never by one.
- **Record it** where the repository keeps its decisions: the lesson, where it was placed and why there.
- **Look again** the next time the situation comes up. An improvement that did not reduce the attention spent is removed.

## In proportion

Improvement has to pay for itself. It is judged by the thesis: less of the human's attention for the same validated outcome. A retrospective is a few lines, not a meeting, and a rewrite of the process is the rare case.
