---
name: describe-pr
description: Write a concise pull request description with a visual change outline (tables, contracts, pseudocode, file and call trees). Use when about to open a PR and you need its description from a set of commits, or when asked to describe an existing PR. Takes commit SHAs or a PR number/URL and returns the description; it never creates, edits or comments on a PR.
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

1. Read the description template: `references/pr_description_template.md`.

2. Gather the change:
   - **Commits:** `git log --format='%H %s%n%n%b' <shas or range>` for intent, and the combined diff. For a range use `git diff <range>`; for a list of SHAs, diff from the first one's parent to the last one (`git diff <first>^ <last>`) when they are consecutive, otherwise `git show` each.
   - **PR:** `gh pr view <pr> --json number,title,url,baseRefName,headRefName,body,files,commits` and `gh pr diff <pr>`. The diff is against the PR's base branch, which for a stacked PR is the PR below it, not the default branch.
   - Read enough surrounding code to understand behaviour and ownership, and the work item when the commits, branch or PR name one.
   - Note whether the change is part of a stack (a PR whose base is another PR's head, or open PRs based on this branch) so the header can show its position.

3. Load `groundwork:visualize` for the views. A PR body renders only markdown, so never an HTML page: when a concept is too dense for a text block, use Mermaid, which GitHub renders.

4. Write the description using the template:
   - Keep **Why the change** to exactly one sentence.
   - Keep **Special things to note** to 1-3 bullets. Prioritize reviewer warnings, migrations, compatibility constraints, deliberate omissions, or surprising decisions. Write `- None.` when there are none.
   - Make **Change outline** a compact structural view rather than prose or a file-by-file changelog. Include only the views that help explain this change:
     - SQL table and endpoint contract changes, plus pseudocode for business logic.
     - Key data structure or type changes.
     - A shallow file tree showing changed responsibilities.
     - React component tree changes, including important hooks, state, and package boundaries.
     - Call-tree, call-stack, control-flow, or data-flow changes.
   - Prefer `diff` blocks when showing changes to an existing shape. Show the complete target shape when most of it is new or diff notation would obscure ownership or order.
   - Optional header: work item link, stack position, related plans or documents. Omit it when there are none.
   - Follow the repository's own PR conventions where they exist (title format, required sections such as Testing): they win over the template.

5. Return the result:
   - Print the full description as one markdown block, ready to paste or pass to `--body-file`.
   - If the caller gave an output path, also write it there; otherwise write it to a scratch file outside the repository (your scratchpad directory when you have one) and give the path.
   - Below the description, add 2-3 lines: the mode and why it was chosen, the commits or PR it covers, and anything you could not verify.

Write as one human talking to another: avoid jargon and slang, and use simple, coherent, concise language. Do not expand the body beyond the template.
