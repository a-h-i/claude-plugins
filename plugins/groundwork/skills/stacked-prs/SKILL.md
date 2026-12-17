---
name: stacked-prs
description: Use when creating, linking, submitting, restacking, merging or reviewing stacked pull requests (GitHub Stacks via the `gh stack` extension), when a pull request has to build on another that isn't merged yet, or when a commit lands on a lower PR of a stack and the PRs above need updating.
---

# Stacked pull requests

The user's own `CLAUDE.md` and rules come first, then the repository's, then this skill.

Stacks are GitHub Stacks, made with the `gh stack` extension (`gh extension install github/gh-stack`; installing it is the user's choice). Without it, open each PR with `--base <branch below>` and restack by hand (below).

## Run it without prompts

Several commands open an editor or a picker in a terminal. Always pass what they would ask for:

- `gh stack init <bottom> … <top>` tracks branches locally, existing ones included. `gh stack view --json` shows the stack and which branches need a rebase.
- `gh stack submit --auto` pushes, opens the missing PRs as drafts with generated titles, and links them. Then give each PR its real title and description (`groundwork:describe-pr`).
- `gh stack link <bottom> … <top>` links branches or PRs on GitHub without tracking them locally. It pushes branches and opens missing PRs too.
- Never `gh stack modify` or `switch`: they are interactive only.
- `gh stack merge` **merges the whole stack without asking** when it has no terminal. Run it only when the user asked for the merge, with the highest PR to merge and the method: `gh stack merge <pr> --yes --squash`.

## Keep it mergeable

A stack merges only when each branch contains the tip of the branch below it. The bottom only has to merge with the default branch without conflicts; it doesn't need that branch's latest commit, so don't rebase onto it for its own sake.

After a commit lands on a lower PR, restack the ones above:

- **Tracked stack, all of them:** from the changed branch, `gh stack rebase --upstack --no-trunk`, then `gh stack push`.
- **Tracked stack, only up to one PR:** from that PR's branch, `gh stack rebase --downstack --no-trunk`, then push that branch alone.
- **Not tracked:** for each branch, bottom up, `git rebase --onto <new tip of the branch below> <its old tip>`. Note the old tip before you change the lower branch.

Check that each PR's diff still holds only its own change, then push with `--force-with-lease`, never a plain `--force`. `gh stack sync` rebases onto the default branch and pushes every branch, so use it only when that is what you want, such as after a lower PR merged.

## During review

- While someone reviews the stack bottom up, restack only the PR they review next, and only once they finish the one before. Restacking the rest moves code under them and has to be repeated after the next fix.
- A stack that merges as one unit is reviewed as one unit: something a lower PR lacks and a higher one adds is not a finding.
