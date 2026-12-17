---
name: subagent-team
description: Use when deciding whether work needs a subagent, an Orca worker or neither, and how many may run at once; when spawning, briefing, naming or resuming subagents — reviewers, recon agents — or writing their spawn prompts, choosing their models, or asking for an independent or adversarial second opinion.
---

# Subagent team

The user's own `CLAUDE.md` and rules come first, then the repository's `CLAUDE.md`, then the
prompt, then this plugin. A model, a naming scheme or a report
location the user has set wins over anything below.

The session that spawns subagents is the **lead**: the only coordinator and the only one who
talks to the user. Subagents can't message each other, so every exchange between them goes
through the lead, by pointer to a file.

The subagent's side (how it argues, what it raises outside its brief, its report and the findings
format) is `groundwork:subagent-report`. Every brief names it; the groundwork agents preload it.
A subagent sees only its brief, so for one that can't load a skill (a worker on another
provider, a small model) paste that skill's rules into the brief.

## Who does the work

The session that talks to the user is for thinking: brainstorming, planning, diagnosing, reworking,
deciding. Building goes to Orca workers when there are any. Every agent costs a fresh context, a
brief and a report to check, so each needs a reason from this table.

| Who | When |
| :- | :- |
| **You, the lead** | Everything decided with the user; reading the code that needs; a change of a few lines on a branch no worker owns |
| **An Orca worker** (`groundwork:orca-workers`) | Work that changes code from something already agreed: an iteration with an approved plan, a fix whose cause is known, a small bug from report to fix. Also work the user wants to watch or talk to, and a read from another provider's model |
| **A subagent** | You need an answer, not a change: an independent review, or reading so broad that only its conclusion belongs in your context |

- **Without Orca** (`ORCA_TERMINAL_HANDLE` unset) you build too, one thing at a time, or the user
  opens another session for it. Subagents don't build.
- **Two workers at once need independent work:** no shared files, and no interface one of them is
  still deciding. Otherwise the second waits.
- **One writer per worktree,** whoever it is.

## At most four at once

No more than **four agents that report to you run at the same time, subagents and workers counted
together**, so you can read each report, check it and decide before the next one lands, and still
have attention for the user. A worker that has reported and sits idle doesn't count.

- Four is a ceiling, not a target. Most work needs none or one.
- More than four lanes: merge related ones into one brief, drop the weakest, or queue the rest.
- A finished agent's report is read and acted on before its place is filled.
- A subagent starts none of its own. A worker may run one read-only subagent at a time, such as the
  reviewer of its diff; it reports to the worker, so it is not one of your four.

## Spawning and resuming

- **Spawn only the lanes the work touches.** A lane is one concern (a reviewer lens, an area of
  code, a specialist the repo or an installed plugin provides). Before the first spawn, tell the
  user in one line which lanes, which model each gets, and why. A lane you skipped is spawned
  later, when a question first reaches it.
- **Name every subagent** (`name:` in the Agent call) after its lane, or `<lane>-<task>` for a
  worker; one with no lane gets a short role name (`recon-<area>`, `verifier`). Within one
  run, **resume** a subagent by name with SendMessage for its next turn (a new Agent call starts
  fresh); it keeps everything it read. Spawn a new one only when it failed or its context is
  spent.
- **Several subagents in one turn go in one message**, so they run in parallel, within the four.
- **Reports go to files.** A subagent writes its report to a file the lead names and replies with
  the result lines plus the path. It cites `file:line`, never pasted code. The lead keeps the
  pointer, not the content.
- **Tests run in the foreground.** Tell every subagent that runs tests: a background run never
  wakes a subagent.
- **A subagent that needs another lane** ends its turn with `ASK <lane>: <question>`. Resume or
  spawn that lane with the question, then resume the asker with a pointer to the answer.

Every spawn prompt opens with:

> You are `<name>`, a subagent of `<skill or task>` for `<work key>`. The lead coordinates; you
> can't reach other subagents or the user. Read the repo and run read-only commands; write only
> <the files named below | your worktree>. Load `groundwork:subagent-report` and follow it. Write
> your report to `<path>` and end your turn with the result lines asked for. Run tests in the
> foreground.

## Independent and adversarial briefs

A reviewer briefed with the lead's conclusion tends to return it confirmed. When the point of a
spawn is a second opinion (a plan or branch review, a design question, a bug one attempt failed
to fix):

- **Independent read:** give the material and the question, never the lead's verdict, hypothesis,
  or the user's preference, nor a suspect file or area singled out for attention. The subagent forms its own view first; the lead compares afterwards.
  For a read from another model or provider, start a worker on one when the session has one
  (`groundwork:orca-workers`).
- **Argue in turns** when a choice is contested (a cut, a design, two lenses): an ATTACKER makes
  the case (a removal, an alternative, a flaw), each point with the risk or cost it accepts; a
  DEFENDER, given that case, answers each point with **keep** (the evidence: a decision, a design
  line, a `file:line`), **concede**, or **shrink** (a smaller form that keeps what matters), and
  raises no new points. The lead turns concessions into recommendations and puts what is still
  contested to the user with both arguments side by side.
- **Outside the brief:** `groundwork:subagent-report` lets a subagent raise BLOCKERs,
  SHOULD-FIXes and a wrong premise beyond its brief. The lead routes those to the user or to a
  follow-up, never into the current change.
- **The lead checks before relaying:** a subagent's verdict is a lead, confirmed against the code
  before it reaches the user.

## Models

Pass a model on every spawn. Defaults, when the user has set none:

| Work | Model |
| :- | :- |
| Fetching a page, reading a thread, listing files, a grep sweep with a known target | `haiku` |
| Recon (mapping code to `file:line`), searches, a worker building from an approved plan | `sonnet` |
| A worker building anything that touches locks, transactions, authorization or data migrations | `opus` |
| Plan review, design debate, auditors, the review of a finished branch, a bug one attempt failed to fix | `opus` |

When unsure, go one tier up for review work and one tier down for search work.
