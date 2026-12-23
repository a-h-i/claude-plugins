# Progress in GitHub issues

One issue per plan, one sub-issue per iteration. A plan with a single iteration has one issue, in the iteration's form. **The body holds the current state; comments hold what happened.**

- **One owner per body:** the lead edits the plan issue's, the builder the iteration's. Anyone on the work adds comments, and nobody rewrites another's.
- **These formats win over the repository's issue templates and title rules,** for the plan issue and its sub-issues: they are a ledger, not a report or a request. Every other issue follows the repository's.
- **Written when it happens,** not at the end of the session: a step done, a proof run, a worker started, a stop.

## The plan issue

Titled `Plan: <goal>`, opened with the plan's folder.

```markdown
**Outcome:** <one line>
**Plan:** design/plans/<slug>/
**Resolves:** #<n> (iteration <name>), … <or nothing>
**Relates to:** #<n>, … <or nothing>
**Now:** <where things stand, and the next step>
**Needs you:** <each decision or review waiting for the human, and what it blocks; or nothing>

| Iteration | State | PR | Worker, branch | Waits for |
|---|---|---|---|---|
| #<n> <name> | not started / building / in review / accepted | #<n> | <name, dispatch id, worktree, branch> | <what, or –> |

**Running:** <what runs in the background, where its output goes, since when; or nothing>
```

## The iteration's sub-issue

Opened when the iteration is next to be specified; until then it is a name in the table.

```markdown
**Outcome:** <one line>
**Scenarios:** <link>
**Resolves:** #<n>, … <or nothing>

- [x] <step> (<commit>)
- [ ] <step>

| Proof | State | Commit | Evidence |
|---|---|---|---|
| <what it shows> | passed / failed / not run | <commit> | <link to the comment> |
```

## The issues a plan resolves

The bugs, features and requests that exist apart from the plan. Search for them when the plan's issue is opened, and add one found later.

- **Resolves:** the plan delivers all of what it asks for. **Relates to:** it touches it, or delivers a part.
- **The pull request closes it, not the plan's issue:** GitHub acts on `Closes #<n>` only in a pull request or a commit. The pull request of the iteration that completes it carries `Closes #<n>` for it, beside the iteration's own; an earlier one that delivers a part carries `Refs #<n>`.
- **When the plan closes,** each one under Resolves is closed, or gets a comment saying what is left and moves to Relates to.

## Comments

One event each, headed so a search finds it: `Proof passed: <what>`, `Proof failed: <what>`, `Decision needed: <what>`, `Stopped: <what>`, `Handover: <to whom>`. A decision, once made, goes to `decisions.md`; the comment links to it.

A proof:

```markdown
### Proof passed: <what it shows>
- **Commit, environment, time:** <commit>, <where it ran>, <UTC time>
- **Ran:** `<exact command, or the steps>`
- **Saw:** <the few lines that show it>
- **Stale if:** <the paths or settings whose change would make it untrue>
```

A proof that passed is not run again until something under "Stale if" has changed since its commit: check with `git diff --stat <commit> -- <paths>`.

## Commands

- Open: `gh issue create --title … --body-file …`, with `--parent <plan issue>` for an iteration.
- Comment: `gh issue comment <n> --body-file …`.
- Change a body: `gh issue view <n> --json body --jq .body > <file>`, check that the file is not empty, edit it, `gh issue edit <n> --body-file <file>`. Fetch it again each time; never write back an old copy.
- Find: `gh issue list --search 'in:title "Plan:"'`; read it all with `gh issue view <n> --comments`.
- A bare `@name` notifies that person: put it in backticks.
