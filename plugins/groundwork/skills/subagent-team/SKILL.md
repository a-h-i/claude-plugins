---
name: subagent-team
description: Use when deciding whether work needs a subagent, an Orca worker or neither, and how many at once; when spawning, briefing, naming or resuming subagents or choosing their models; or when asking for an independent or adversarial second opinion.
---

# Subagent team

The user's own rules come first, then the repository's, then the prompt, then this plugin: a model, a naming scheme or a report location the user has set wins.

The session that spawns subagents is the **lead**: the only one who talks to the user, and the only link between subagents, which can't message each other. The subagent's side is `groundwork:subagent-report`; every brief names it, and the groundwork agents preload it. For one that can't load a skill (another provider, a small model), paste its rules into the brief.

## Who does the work

The session that talks to the user is for thinking: brainstorming, planning, diagnosing, deciding. Every agent costs a fresh context, a brief and a report to check, so each needs a reason from this table.

| Who | When |
| :- | :- |
| **You, the lead** | Everything decided with the user; reading the code that needs; a change of a few lines on a branch no worker owns |
| **An Orca worker** (`groundwork:orca-workers`) | Work that changes code from something already agreed: an iteration with an approved plan, a fix whose cause is known, a small bug from report to fix. Also work the user wants to watch or talk to, and a read from another provider's model |
| **A subagent** | You need an answer, not a change: an independent review, or reading so broad that only its conclusion belongs in your context |

- **Without Orca** (`ORCA_TERMINAL_HANDLE` unset) you build too, one thing at a time. Subagents don't build.
- **Two workers at once need independent work:** no shared files, and no interface one of them is still deciding.
- **One writer per worktree,** whoever it is.

## At most four at once

No more than **four agents that report to you run at the same time, subagents and workers counted together**, so you can check each report and still have attention for the user. An idle worker that has reported doesn't count.

- Four is a ceiling, not a target. Most work needs none or one.
- More than four lanes: merge related ones, drop the weakest, or queue the rest. Act on a finished report before filling its place.
- A subagent starts none of its own. A worker may run one read-only subagent at a time, such as the reviewer of its diff; it isn't one of your four.

## Spawning and resuming

- **Spawn only the lanes the work touches.** A lane is one concern: a reviewer lens, an area of code, a specialist. Before the first spawn, tell the user in one line which lanes, which model each gets, and why.
- **Name every subagent** (`name:` in the Agent call) after its lane, or by role (`recon-<area>`, `verifier`). **Resume** it by name with SendMessage for its next turn, since a new Agent call starts fresh; spawn a new one only when it failed or its context is spent.
- **Several in one turn go in one message**, so they run in parallel.
- **Reports go to files** the lead names, citing `file:line`, never pasted code. The reply is the result lines plus the path.
- **A subagent that needs another lane** ends its turn with `ASK <lane>: <question>`. Put the question to that lane, then resume the asker with a pointer to the answer.

Every spawn prompt opens with:

> You are `<name>`, a subagent of `<skill or task>` for `<work key>`. The lead coordinates; you
> can't reach other subagents or the user. Read the repo and run read-only commands; write only
> <the files named below | your worktree>. Load `groundwork:subagent-report` and follow it. Write
> your report to `<path>` and end your turn with the result lines asked for. Run tests in the
> foreground: a background run never wakes you.

## Independent and adversarial briefs

A reviewer briefed with the lead's conclusion tends to return it confirmed. For a second opinion (a plan or branch review, a design question, a bug one attempt failed to fix):

- **Independent read:** give the material and the question, never your verdict or hypothesis, the user's preference, nor a suspect file or area singled out for attention, even as one candidate. Compare afterwards.
- **Argue in turns** when a choice is contested: an ATTACKER makes the case, each point with the risk or cost it accepts; a DEFENDER, given that case, answers each with **keep** (the evidence: a decision, a design line, a `file:line`), **concede** or **shrink**, and raises no new points. Concessions become recommendations; what is still contested goes to the user with both arguments side by side.
- **Outside the brief:** a finding beyond the brief goes to the user or a follow-up, never into the current change.
- **Check before relaying:** a subagent's verdict is confirmed against the code before it reaches the user.

## Models

Pass a model on every spawn. Defaults, when the user has set none:

| Work | Model |
| :- | :- |
| Fetching a page, reading a thread, listing files, a grep sweep with a known target | `haiku` |
| Recon (mapping code to `file:line`), searches, a worker building from an approved plan | `sonnet` |
| A worker building anything that touches locks, transactions, authorization or data migrations | `opus` |
| Plan review, design debate, auditors, the review of a finished branch, a bug one attempt failed to fix | `opus` |

When unsure, go one tier up for review work and one tier down for search work.
