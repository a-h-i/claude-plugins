---
name: orca-workers
description: Use when a lead session sends work to Orca workers — starting, briefing, answering, checking or cleaning them up (`orca orchestration worker-start`), or when a worker leads a team of its own in parallel worktrees. Adds the board, teams and cleanup to Orca's own `orchestration` skill.
---

# Orca workers

Orca's `orchestration` skill (`orca skills get orchestration`) holds the commands; this adds how
to lead workers, teams and the cleanup. The user's own rules win over both.

Whether a worker is the right choice, how many run and which model each gets are in
`groundwork:agent-team`. What a spec carries and how a worker reports are in `groundwork:handoff`.
Load both.

## Leading

The lead stays with the user on plans, ideas and diagnosis; workers build. The lead doesn't edit
code a worker owns, and the user never has to manage a worker.

**Hand over something settled.** What is still open is settled with the user first; a worker isn't
the place to find out what we want. The spec is a brief as `groundwork:handoff` describes, with
two things Orca needs:

- the plan or the proven cause as a path on the branch the worker starts from, and the number of the
  issue its progress and proofs go to;
- any subagent it must start, asked for in so many words, as Orca's preamble forbids subagents the
  task doesn't ask for: "Before `worker_done`, this task asks you to start a read-only review
  subagent on your diff, which loads `groundwork:principles` and `groundwork:handoff`. Post its
  report unchanged on the pull request, also when it found nothing. Then check each finding in the
  code, fix what holds, and run the tests." Add its model, from another family
  than the worker's where one is installed (`--agent codex`, for one).

Commit what it needs first, then start it in its own worktree from that branch: `--worktree new-child
--base-branch <branch> --name <short-name>`, always with `--model`:
the user's choice for that kind of work, else the one in `groundwork:agent-team`'s table. From then on the
worker's branch is the only one for that work: a decision that changes goes to the worker, which
brings it into the plan with the code.

**Keep the board** in the plan's GitHub issue (`groundwork:plan-folder`), so it survives a compaction
or a lost workspace: one row per worker with its task, dispatch id, worktree, branch, state, and what
it waits for. After starting workers, tell the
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

## Teams

A worker leads a team only when its spec says "may lead a team of up to N workers", N at most four.

- Three levels at most: a team member's spec says it never starts workers.
- A team's members count against their team lead, not against the lead above it.
- Any worker may run one read-only subagent at a time, such as the reviewer of its diff.
- A member gets a `new-child` of its team lead's worktree; never `--on` or `new-top-level`.
- The team lead merges its members' results and sends one `worker_done`. Questions for the user
  go up the chain with `ask`.

## Cleanup

A worker stays until its pull request is merged or dropped, for the review's changes. Once a
coordinator will send a worker no more follow-ups, it cleans up what it started, and a
worker does so before its own `worker_done`. First check each worktree to be removed: its commits are
pushed, its progress and proofs are in the issue, and `git status --short --ignored` shows nothing
still needed, since git deletes ignored files without a warning. Then:

1. `orca orchestration worker-release --dispatch <id>`, then follow the receipt.
2. `orca worktree rm --worktree <selector>` for the worktree the run made; `--delete-branch` only
   when its commits are in the coordinator's branch or pushed.
3. `orca worktree ps` and `orca orchestration worker-list` show nothing of the run left.

Never `--force` or `terminal close`. Leave, and report: a worktree `rm` refuses, a worker not
proven settled. Never touch `--keep-open` workers, `--worktree current`, or workspaces the run
didn't create.
