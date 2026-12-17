---
name: flow-conventions
description: Use when starting, resuming, recording or closing a piece of work in its plan folder (`design/plans/<name>/`): setting up the `design/` folder, recording a decision, writing or updating an outline, design, iteration plan or ledger, moving what was built out of a plan into `design/` or `docs/`, removing a finished plan, or starting or extending a pull request's review list. The other flow skills follow it whenever they read or write a plan.
---

# Flow conventions

The user's own `CLAUDE.md` and rules come first, then the repository's `CLAUDE.md`, then the prompt, then this plugin. A repository with its own layout for plans is offered this one once, with `flow:design-folder`; until the user says yes it keeps its own, and these conventions fill what that leaves open.

Design lives in the repository, tracked and visible. `design/` describes what is built, `design/plans/` what is not built yet, and a plan shrinks as its iterations ship until its folder is removed.

## How the flow skills fit

`flow:shape-idea` (outline, or a no) → `flow:plan-iterations` (high-level plan: goals, architecture, iterations) → `flow:build-iteration` per iteration (detailed plan, the code, then one review by a fresh reader: `flow:review-pr` in a separate session when the work is risky or large) → the team's review triaged by `flow:triage-review` in another session → change requests back to `flow:build-iteration`. The user approves both plans before the next step. With Orca, the session that talks to the user does the shaping, planning and deciding, and workers build (`groundwork:orca-workers`). Without it, the steps can run in one session when the work is small; each reads what it needs from the plan folder, so a fresh session can pick up at any of them. A small, clear request starts at `flow:plan-iterations` as one iteration; a bug starts at `flow:fix-bug`, which finds the cause and fixes it, and writes a plan of one iteration only when the fix is large. `flow:review-pr` and `flow:triage-review` share one review list per pull request, and neither edits code.

**An iteration** is a vertical slice with an outcome: it goes through every layer it needs, ends in something someone can use or see, and has a "Done when" that can be checked. By default it is one tracker item and one pull request.

Where a step calls for reviewers, their lanes are discovered per repository: `groundwork:aposd-engineer` first (and `groundwork:clean-code-engineer` where code is added or reshaped), then the repository's own agents in `.claude/agents/` that match the change, its `.claude/review/` rules (a reviewer's own, from `flow:reviewer-rules`), and the router of any installed plugin that covers the stack. At most four run at once (`groundwork:subagent-team`).

## The folders

```
design/
  README.md            index: one line per page
  <area>.md            how a part works, and why
  system/              the design system, made by ui:design-system
  research/<subject>.md  facts about a tool or a provider, each with its source
  not-doing.md         ideas decided against: why, and what would reopen them
  plans/<name>/
    README.md          goal, tracker item, state, the iteration table, what is in the folder
    outline.md         what is wanted and why, as the user agreed it
    design.md          the high-level plan: goals, architecture, iterations
    decisions.md       the decisions in force, by topic
    questions.md       only when something is open: the question, and who answers
    findings.md        only when facts were looked up or tried: each with its source
    iterations/
      <n>-<name>.md            the detailed plan of one iteration
      <n>-<name>-<topic>.md    a large change to it after the plan was approved
    work/              gitignored, see below
docs/                  how to use what is built
```

`<name>` is a short kebab-case name for the goal; the tracker item is linked from the README. Create only the files the work needs: work of one iteration may have nothing but its iteration plan.

**Setting it up.** About to write a plan in a repository without `design/README.md`, use `flow:design-folder` first: it creates the folder in a new project, and offers to move design docs and plans kept elsewhere. A review or a triage never starts that. In a repository with other owners that turns the folder down and has no place of its own for plans, use the same folders and keep them out of git with `design/` in the file `git rev-parse --git-path info/exclude` names.

**`work/` is the only untracked part:** progress ledger (`ledger.md`), raw agent reports (`reports/<area>.md`), mockups (`mockups/`), demo scripts, seed scripts and recordings (`demo/<n>/`), and review lists (`review/pr-<number>.md`). With worktrees it lives in the main checkout, and every session uses it by absolute path. What the plan rests on moves from a report into `findings.md`.

**Never in a tracked file:** secrets, customer data, raw logs, an unfixed vulnerability, or a mockup the user has not agreed to share. In a public repository, a plan is published.

## Plans and git

- **A plan has its own branch and pull request,** holding the outline and the design; that is where it is reviewed. It merges once the user approves it, before iteration 1.
- **After that, a plan changes in the pull request of the iteration that changes it,** in the same commit as the code the change is about. A pull request of its own only for a change that no iteration carries.
- **One author per branch.** Only the session building a pull request commits to it: the lead until it hands the plan over, the worker from then on. A review or triage session records a decision in the review list, and the building session brings it into `decisions.md` with the change.
- **Work of one iteration** has its plan on the iteration's own branch. Nothing of it reaches the default branch: the plan is removed before merging.

## Where each fact lives

| File | Holds | How it's written |
|---|---|---|
| `outline.md` | the outcome, the demo moment, the first version, what is left out, the choices costly to reverse | At most a page; changed only with the user's yes |
| `design.md` | what is still to be built: goals, architecture, the iterations | Opens with `Status: draft` or `Status: approved <YYYY-MM-DD>`. Links to the outline, doesn't repeat it. Rewritten in place, in the same edit as the decision that changes it |
| `decisions.md` | why, and what was rejected | Only what is in force, grouped by topic. A changed decision is edited in place; its old form stays as a Rejected line only when the reason still matters. Git has the history |
| `README.md` | where things stand, in a few lines | The iteration table: name, tracker item, pull request, state. Updated in the same edit as any file it points to |
| an area page in `design/` | how the built part works, and why | Present tense, no history. A rule names what enforces it; a choice carries its reason |

A fact belongs in `decisions.md` when there was a real alternative someone may raise again:

```
## <Topic>

### <Title>

- **Decided (<who>, <YYYY-MM-DD>):** <one line>.
- **Why:** <the reason>.
- **Rejected:** <the alternative, and why not>.
```

## Moving what is built out of the plan

Each iteration's pull request does this for what it built, so a plan never describes the present:

1. How the part works goes into its area page in `design/`, with the reasons and rejected alternatives a reader may ask about. A new page gets its line in `design/README.md`.
2. What changes for the people who use it goes into `docs/`, or wherever the repository keeps its user documentation.
3. Facts that outlast the plan go to `design/research/`.
4. Cut all of that from `design.md`, `decisions.md` and `findings.md`, and mark the iteration built in the README.
5. Last, before merging: remove the iteration's plan. Its review still needs it until then.

## Closing a plan

With the last iteration's pull request, or when the rest is dropped:

1. Every remaining line of `decisions.md` and `findings.md` is moved as above, or dropped on purpose.
2. Every open question or unbuilt part becomes a tracker item (`groundwork:follow-up-ticket`, filed only after a yes), or is dropped with the user's agreement. A part decided against goes to `design/not-doing.md`.
3. Nothing outside the folder links into it (`grep -rn 'plans/<name>'`).
4. Remove the folder. The pull request says where each part went and what was dropped. Once merged, delete its `work/` after telling the user what is in it.

An entry in `not-doing.md`: `- **<Idea>** (<YYYY-MM-DD>): <why not>. Reopen when <what would change it>.`

## Review lists

One working list per pull request, at `design/plans/<name>/work/review/pr-<number>.md`, or `design/work/review/pr-<number>.md` when it belongs to no plan (make sure `design/**/work/` is ignored first, through `info/exclude` in a repository that doesn't use this layout). Extended each round: open the existing file and add to it; never start a new one and never renumber.

```
# PR #<number> review

| Reviewer | State |
|---|---|
| <login> | changes requested / approved / commented |

| # | Item | Threads | Kind | Holds at head? | Recommendation | My reply | Status | Link |
|---|---|---|---|---|---|---|---|---|
| 1 | <what, not who> | <reviewer, file:line, link>; … | question / change / out of scope | yes / no | <yours> | <the text to post> | open / answered / done in <sha> / replied | <decision or spec> |

Confirmed sound: <what a review checked and found right>; …

## 1. <item>
<the finding, the options, a recommendation; once decided, the decision and its reason, until decisions.md has it>
```

- **One row per root cause.** When several reviewers or lanes raise the same thing, it is one row listing every thread.
- **Item** opens with the severity (BLOCKER, SHOULD-FIX or NOTE) when the row comes from a review of the code; its section holds the finding in `groundwork:subagent-report`'s format.
- **Kind:** a *question* gets an answer, not a change, unless the user decides otherwise; a *change* wants different code; *out of scope* gets a reply saying where it is handled, and a separable problem becomes a follow-up, written with `groundwork:follow-up-ticket` and filed in the tracker only after asking.
- **Holds at head?** is checked against the pull request's head commit: CONFIRMED, REFUTED, or UNCERTAIN with the premise nobody could check.
- A reply that pushes back on a done or answered row reopens it; its earlier status and reply stay visible.
- A post to the pull request (a reply, a review) is shown to the user first and sent only after a yes, citing the commit when it answers a change.

## Status lines

- Every `design.md`, iteration plan and change to one opens with `Status: draft` or `Status: approved <YYYY-MM-DD>`. Only the user's yes makes it approved; a finished review does not.
- A plan not built yet is the instruction: update it when something changes, and ask again when the change is one the user would want to decide.
- A review-list row keeps a short status; the reasoning lives in its section until the building session brings it into the plan.
