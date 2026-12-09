---
name: subagent-team
description: Use when spawning, briefing, naming or resuming subagents for a piece of work — parallel reviewers, recon agents, implementers — or when writing their spawn prompts, choosing their models, or setting the format their findings come back in.
---

# Subagent team

The user's own `CLAUDE.md` and rules come first, then the repository's `CLAUDE.md`, then the
prompt, then this plugin, then superpowers' defaults. A model, a naming scheme or a report
location the user has set wins over anything below.

The session that spawns subagents is the **lead**: the only coordinator and the only one who
talks to the user. Subagents can't message each other, so every exchange between them goes
through the lead, by pointer to a file.

## Spawning and resuming

- **Spawn only the lanes the work touches.** A lane is one concern (a reviewer lens, an area of
  code, a specialist the repo or an installed plugin provides). Before the first spawn, tell the
  user in one line which lanes, which model each gets, and why. A lane you skipped is spawned
  later, when a question first reaches it.
- **Name every subagent** (`name:` in the Agent call) after its lane, or `<lane>-<task>` for an
  implementer; one with no lane gets a short role name (`recon-<area>`, `verifier`). Within one
  run, **resume** a subagent by name with SendMessage for its next turn (a new Agent call starts
  fresh); it keeps everything it read. Spawn a new one only when it failed or its context is
  spent.
- **Several subagents in one turn go in one message**, so they run in parallel.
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
> <the files named below | your worktree>. Write your report to `<path>` and end your turn with
> the result lines asked for. Run tests in the foreground. If you need another lane, end with
> `ASK <lane>: <question>`.

## Models

Pass a model on every spawn. Defaults, when the user has set none:

| Work | Model |
| :- | :- |
| Fetching a page, reading a thread, listing files, a grep sweep with a known target | `haiku` |
| Recon (mapping code to `file:line`), searches, implementing a task from an approved plan | `sonnet` |
| Implementing anything touching locks, transactions, authorization or data migrations | `opus` |
| Plan review, design debate, auditors, the per-task reviewer, a whole-branch review, a bug one attempt failed to fix | `opus` |

When unsure, go one tier up for review work and one tier down for search work.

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
