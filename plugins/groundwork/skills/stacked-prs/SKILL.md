---
name: stacked-prs
description: Use when creating, linking, submitting, restacking, merging or reviewing stacked pull requests (GitHub Stacks via the `gh stack` extension), when a pull request has to build on another that isn't merged yet or takes another PR's branch as its base, or when a commit lands on a lower PR of a stack and the PRs above need updating.
---

# Stacked pull requests

The user's own `CLAUDE.md` and rules come first, then the repository's, then this skill.

## A base branch is not a stack

On GitHub a stack is its own object, with a number and an ordered list of PRs. **Pointing PRs at each other's branches doesn't create one.** `git push`, `gh pr create --base <branch below>` and `gh pr edit --base` only set base branches; GitHub never turns that chain into a stack by itself. Only the `gh stack` extension creates it:

- no PRs yet: `gh stack init <bottom> … <top>`, then `gh stack submit --auto`;
- PRs already open, chained by base or not: `gh stack link <bottom PR> … <top PR>`;
- one more PR for an existing stack: `gh stack link <stack number> <new PR>`.

Then check on GitHub, for any PR of the stack:

```bash
gh api graphql -F owner='{owner}' -F repo='{repo}' -F pr=<number> -f query='
  query($owner:String!,$repo:String!,$pr:Int!){repository(owner:$owner,name:$repo){pullRequest(number:$pr){
    stack{number size entries(first:50){nodes{position pullRequest{number}}}}}}}' \
  --jq '.data.repository.pullRequest.stack // "NOT IN A STACK"'
```

Say a stack exists only when this shows its number with every PR in the right order. Base branches, `gh pr view` and the local `gh stack view` don't prove it.

Without the extension (`gh stack --version` fails), stop and ask the user to install it: `gh extension install github/gh-stack`. Don't chain base branches instead and call it a stack.

## Run it without prompts

Several commands open an editor or a picker in a terminal. Always pass what they would ask for:

- `gh stack init <bottom> … <top>` tracks branches locally, existing ones included; nothing reaches GitHub until `submit`. `gh stack view --json` shows the stack and which branches need a rebase.
- `gh stack submit --auto` pushes, opens the missing PRs as drafts with generated titles, and links them. Then give each PR its real title and description (`groundwork:describe-pr`).
- `gh stack link <bottom> … <top>` links branches or PRs on GitHub without tracking them locally. It pushes branches and opens missing PRs too.
- Never `gh stack modify` or `switch`: they are interactive only.
- `gh stack merge` **merges the whole stack without asking** when it has no terminal. Run it only when the user asked for the merge, with the highest PR to merge and the method: `gh stack merge <pr> --yes --squash`.

## Keep it mergeable

A stack merges only when each branch contains the tip of the branch below it. The bottom only has to merge with the default branch without conflicts; it doesn't need that branch's latest commit, so don't rebase onto it for its own sake. The exception: CI tests each PR merged with the default branch, so when it fails on code the stack doesn't touch, a change there broke it and the stack does need the rebase.

After a commit lands on a lower PR, restack the ones above:

- **Tracked stack, all of them:** from the changed branch, `gh stack rebase --upstack --no-trunk`, then `gh stack push`.
- **Tracked stack, only up to one PR:** from that PR's branch, `gh stack rebase --downstack --no-trunk`, then push that branch alone.
- **Not tracked:** for each branch, bottom up, `git rebase --onto <new tip of the branch below> <its old tip>`. Note the old tip before you change the lower branch.

Check that each PR's diff still holds only its own change, then push with `--force-with-lease`, never a plain `--force`. `gh stack sync` rebases onto the default branch and pushes every branch, so use it only when that is what you want, such as after a lower PR merged.

Two repository settings to expect:

- **Approvals dismissed on push:** a restack then clears the approval of every PR it pushes. Before restacking an approved stack, tell the user.
- **A limit on branches per push:** when a push of several branches is refused, push them one at a time.

## During review

- While someone reviews the stack bottom up, restack only the PR they review next, and only once they finish the one before. Restacking the rest moves code under them and has to be repeated after the next fix.
- A stack that merges as one unit is reviewed as one unit: something a lower PR lacks and a higher one adds is not a finding.
