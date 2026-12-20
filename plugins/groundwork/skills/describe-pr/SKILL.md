---
name: describe-pr
description: Use when about to open a pull request and it needs a description, or when asked to describe an existing one. Takes commits or a PR number/URL and returns a concise description with a visual change outline; never creates, edits or comments on a PR.
---

# Describe a pull request

Write a description that helps a reviewer understand why the change exists and the shape of the implementation. Return it to the caller. What happens to it next (opening the PR, editing an existing one) is the caller's decision, not this skill's.

**Never** run `gh pr create`, `gh pr edit`, `gh pr comment`, `gh api` writes, `git push` or `git commit` from this skill, and never suggest doing so in the output.

## Inputs

The skill runs in one of two modes, picked from what it was given:

- **Commits** (no PR yet, typically before opening one): one or more commit SHAs, or a range such as `main..HEAD`. Describe exactly those commits.
- **PR**: a PR number or URL. Describe the PR's diff against its base.

If given neither, use the current branch: its open PR when `gh pr view --json number` finds one, otherwise its commits since the merge base with the default branch. Say which you used and why (no open PR found, or no `gh` or remote, which makes PR mode unavailable).

## Workflow

1. Gather the change:
   - **Commits:** `git log --format='%H %s%n%n%b' <shas or range>` for intent, and the combined diff. For a range use `git diff <range>`; for a list of SHAs, diff from the first one's parent to the last one (`git diff <first>^ <last>`) when they are consecutive, otherwise `git show` each.
   - **PR:** `gh pr view <pr> --json number,title,url,baseRefName,headRefName,body,files,commits` and `gh pr diff <pr>`. The diff is against the PR's base branch, which for a stacked PR is the PR below it, not the default branch.
   - Read enough surrounding code to understand behaviour and ownership, and the work item when the commits, branch or PR name one.
   - Note whether the change is part of a stack (a PR whose base is another PR's head, or open PRs based on this branch) so the header can show its position.

2. Load `groundwork:visualize` and read "Outlining a change" in its `references/views.md`. A PR body renders only markdown, so never an HTML page: when a concept is too dense for a text block, use Mermaid, which GitHub renders.

3. Write the description in this shape:

   ```markdown
   [<work item>](<link>) | <stack position> | [<related plan or document>](<link>)

   ## Why the change

   <Exactly one sentence: the problem this solves, and what becomes possible once it ships.>

   ## Special things to note

   - <1-3 bullets: reviewer warnings, migrations, compatibility constraints, deliberate omissions, surprising decisions. `- None.` when there are none.>

   ## Change outline

   <The views that explain the change, each under a short line saying what it shows.>
   ```

   - The header line is optional: omit it when there is nothing to link.
   - **Change outline** is a compact structural view, never prose or a file-by-file changelog.
   - The repository's own PR conventions win over this shape where they exist (title format, required sections such as Testing).

4. Return the result:
   - Print the full description as one markdown block, ready to paste or pass to `--body-file`.
   - If the caller gave an output path, also write it there; otherwise write it to a scratch file outside the repository (your scratchpad directory when you have one) and give the path.
   - Below the description, add 2-3 lines: the mode and why it was chosen, the commits or PR it covers, and anything you could not verify.

Write as one human talking to another: avoid jargon and slang, and use simple, coherent, concise language. Do not expand the body beyond this shape.
