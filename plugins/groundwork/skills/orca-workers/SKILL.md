---
name: orca-workers
description: Use when a session starts, briefs, follows or cleans up Orca workers (`orca orchestration worker-start`). Adds to Orca's own `orchestration` skill only what it does not say. Who does the work and what a brief holds are groundwork:agent-team.
---

# Orca workers

Orca's `orchestration` skill (`orca skills get orchestration`) has the commands, and `groundwork:agent-team` has the leading. This is what neither says:

- **Commit what the worker needs first.** It starts from a branch, in a worktree of its own: `--worktree new-child --base-branch <branch> --name <short-name>`, always with `--model`.
- **Orca forbids a worker subagents its task doesn't ask for.** If it is to start one, such as a reviewer of its diff, the brief says so in so many words.
- **Don't poll.** Orca wakes you.
- **A decision that changes goes to the worker at once,** with `--interrupt` when it is building the wrong thing. From the start on, its branch is the only one for that work.
- **Keep a board in the plan's GitHub issue:** for each worker its task, dispatch id, branch, state and what it waits for. It is what survives a compaction.
- **A worker stays until its pull request is merged or dropped,** for the changes that come out of review.

## Cleaning up

Git deletes ignored files with a worktree and gives no warning. So first look at `git status --short --ignored`, and see that the commits are pushed. Then `orca orchestration worker-release --dispatch <id>`, and `orca worktree rm --worktree <selector>`.

Never `--force`, and never a worktree or a worker this run did not start. What Orca refuses to remove is left, and reported.
