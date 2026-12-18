---
name: orca-workers
description: Use when a lead session sends work to Orca workers — starting, briefing, answering, checking or cleaning them up (`orca orchestration worker-start`), or when a worker's task could split into sub-workers or parallel worktrees. Adds handover, limits and cleanup to Orca's own `orchestration` skill.
---

# Orca workers

Orca's `orchestration` skill (`orca skills get orchestration`) holds the commands; this adds how
to lead workers, the limits and the cleanup. The user's own rules win over both.

Whether a worker is the right choice, over doing it yourself or a subagent, is in
`groundwork:subagent-team`, "Who does the work".

## Leading

The lead stays with the user on plans, ideas and diagnosis; workers build. The lead doesn't edit
code a worker owns, and the user never has to manage a worker.

**Hand over something settled.** What is still open is settled with the user first; a worker isn't
the place to find out what we want. The spec is self-contained and holds:

- the outcome, and the plan or the proven cause to read first, as a path on the branch it starts from;
- the skill to follow and where in it to start, when one covers the work, and by name every skill
  whose rules apply, such as `groundwork:code-conventions`: a worker loads only the skills its spec names;
- what it may change, what it must leave alone, and which other workers are running next to it;
- what it decides itself (anything inside the plan) and what it asks (anything that changes a
  decision, the scope or a contract);
- how its work is reviewed: the review the skill it follows calls for, else review subagents on its
  own diff. Any subagent it must start is asked for in so many words, as Orca's preamble forbids
  subagents the task doesn't ask for: "Before
  `worker_done`, this task asks you to start read-only review subagents on your diff, one after the
  other: `groundwork:aposd-engineer`, then `groundwork:clean-code-engineer` where code is added or
  reshaped. Check each finding in the code, fix what holds, and run the tests." Add the model
  from `groundwork:subagent-team`'s table;
- for a worker that only reads, such as a reviewer: that it never edits code, pushes or changes
  labels;
- the evidence to report: commits, tests run and their result, deviations from the plan, what was not
  tested. At most a page; details go to a file.

Commit what it needs first, then start it in its own worktree from that branch: `--worktree new-child
--base-branch <branch> --name <short-name>`, always with `--model`:
the user's choice for that kind of work, else the one in `groundwork:subagent-team`'s table. From then on the
worker's branch is the only one for that work: a decision that changes goes to the worker, which
brings it into the plan with the code.

**Keep a board** in the work's `ledger.md`, so it survives a compaction: one row per worker with its
task, dispatch id, worktree, branch, state, and what it waits for. After starting workers, tell the
user in one line what went out, and go on with the conversation. Never poll; Orca wakes you.

**When a worker asks:** answer from the plan, the decisions and the code when they settle it, and say
so in the board. Only a new decision goes to the user, with your recommendation. Hold it for a
natural pause and bring waiting questions together; interrupt only when a worker is stuck on it or
doing harm.

**When the talk changes something a worker is building,** tell that worker at once
(`orchestration send`, with `--interrupt` when it is building the wrong thing), before going on.

**When one worker's work waits on another's,** relay between them a line each way, and keep both
on the board.

**When a worker reports,** check it before passing it on: each "Done when" has evidence, the
deviations are acceptable, and the changed files are the ones it was given. Read the diff where the
risk is, not all of it again. Findings go back to the same worker. Then tell the user in a few lines:
what is done, the pull request, the one to three parts worth their own look, what was not tested.

## Nesting

A worker may start its own workers only when its spec says "may start up to N workers".

- Two levels at most: a sub-worker's spec says it never starts workers.
- At most four agents report to one lead at a time, subagents included; queue the rest. A
  sub-worker counts as one of the top lead's four, so "up to N" comes out of them.
- Any worker may run one read-only subagent at a time, such as the reviewer of its diff.
- A sub-worker gets a `new-child` of its worker's worktree; never `--on` or `new-top-level`.
- The worker merges its sub-workers' results and sends one `worker_done`. Questions for the user
  go up the chain with `ask`.

## Cleanup

A worker stays until its pull request is merged or dropped, for the review's changes. Once a
coordinator will send a worker no more follow-ups, it cleans up what it started, and a
worker does so before its own `worker_done`:

1. `orca orchestration worker-release --dispatch <id>`, then follow the receipt.
2. `orca worktree rm --worktree <selector>` for the worktree the run made; `--delete-branch` only
   when its commits are in the coordinator's branch or pushed.
3. `orca worktree ps` and `orca orchestration worker-list` show nothing of the run left.

Never `--force` or `terminal close`. Leave, and report: a worktree `rm` refuses, a worker not
proven settled. Never touch `--keep-open` workers, `--worktree current`, or workspaces the run
didn't create.
