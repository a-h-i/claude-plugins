---
name: orca-workers
description: Use when starting, briefing or cleaning up Orca workers (`orca orchestration worker-start`), when a worker's task could split into sub-workers, or when choosing between an Orca worker and a subagent. Adds limits on nesting and concurrency and a cleanup routine to Orca's own `orchestration` skill.
---

# Orca workers

Orca's `orchestration` skill (`orca skills get orchestration`) holds the commands; this adds the
limits and the cleanup. The user's own rules win over both.

## Nesting

A worker may start its own workers only when its spec says "may start up to N workers".

- Two levels at most: a sub-worker's spec says it never starts workers.
- About 4 workers running at once per coordinator, about 6 across the tree; the top coordinator's
  specs share them out. Queue the rest.
- A sub-worker gets a `new-child` of its worker's worktree; never `--on` or `new-top-level`.
- The worker merges its sub-workers' results and sends one `worker_done`. Questions for the user
  go up the chain with `ask`.

## Cleanup

Once a coordinator will send a worker no more follow-ups, it cleans up what it started, and a
worker does so before its own `worker_done`:

1. `orca orchestration worker-release --dispatch <id>`, then follow the receipt.
2. `orca worktree rm --worktree <selector>` for the worktree the run made; `--delete-branch` only
   when its commits are in the coordinator's branch or pushed.
3. `orca worktree ps` and `orca orchestration worker-list` show nothing of the run left.

Never `--force` or `terminal close`. Leave, and report: a worktree `rm` refuses, a worker not
proven settled. Never touch `--keep-open` workers, `--worktree current`, or workspaces the run
didn't create.
