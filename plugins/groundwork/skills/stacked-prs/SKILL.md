---
name: stacked-prs
description: Use when planning, creating, restacking, merging or reviewing stacked pull requests (GitHub Stacks, `gh stack`), when splitting a large pull request or branch into smaller ones, or when a pull request builds on one that isn't merged yet.
---

# Stacked pull requests

The user's and the repository's own rules come first.

## What goes in each PR

Split by feature, one iteration per PR: each does something a reviewer can understand, try and judge without opening the next one.

- **Never split by area** (backend then frontend, models then API then UI). Each PR goes through every layer its piece needs.
- **Everything in a PR is used in that PR.** A column, helper, endpoint, flag or component needed only by a later PR goes in that later PR.
- A refactor may come first as its own PR when it makes sense by itself and changes no behaviour; name the PR that needs it.
- If a piece can't stand alone, merge it into its neighbour. One larger PR beats two that only make sense together.

Example, for saved searches: *save a search and open it again* → *rename and delete* → *share with a teammate*. Not *table and API* → *UI*.

**Splitting a large PR:**

1. List what it lets someone do that they couldn't before, ordered so each works without the next. Agree that split with the user, one line per PR, before moving code.
2. From the large branch's merge base, build each branch on the one below: `git restore --source=<large branch> -- <paths>`, then cut from shared files what belongs higher up.
3. Each branch passes the tests by itself, and `git diff <large branch> <top branch>` is empty. The original PR stays open until the user says to close it.

## Create it

**PRs whose bases point at each other are not a stack.** On GitHub a stack is its own object, and only `gh stack` creates it:

- from branches: `gh stack init <bottom> … <top>`, then `gh stack submit --auto` (opens drafts; then write each title and description with `groundwork:describe-pr`);
- from open PRs: `gh stack link <bottom PR> … <top PR>`; to add one: `gh stack link <stack number> <PR>`.

Report a stack only once GitHub shows it, with every PR in order:

```bash
gh api graphql -F owner='{owner}' -F repo='{repo}' -F pr=<number> -f query='
  query($owner:String!,$repo:String!,$pr:Int!){repository(owner:$owner,name:$repo){pullRequest(number:$pr){
    stack{number entries(first:50){nodes{position pullRequest{number}}}}}}}' \
  --jq '.data.repository.pullRequest.stack // "NOT IN A STACK"'
```

If `gh stack` isn't installed, ask the user to run `gh extension install github/gh-stack`; don't chain bases instead.

## Restack

Each branch must contain the tip of the one below. The bottom needs no rebase onto the default branch unless it conflicts, or CI fails because of a change there.

- After a change lower down, from the changed branch: `gh stack rebase --upstack --no-trunk`, then `gh stack push`.
- During a bottom-up review, restack only the PR reviewed next, once the one before is done: from its branch, `gh stack rebase --downstack --no-trunk`, then push that branch alone with `--force-with-lease`.
- A stack made with `link` isn't tracked locally: for each branch, `git rebase --onto <new tip below> <old tip below>`, then push with `--force-with-lease`.

Each PR's diff must still hold only its own change. A push can clear approvals: tell the user before restacking an approved stack.

## Merge

Only when the user asks, and always with the highest PR to merge: `gh stack merge <pr> --yes --squash`. Without a number it merges the whole stack, with no prompt. A stack that merges as one unit is reviewed as one unit.
