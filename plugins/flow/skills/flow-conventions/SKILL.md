---
name: flow-conventions
description: Use when working through the flow in a plan folder (`design/plans/<name>/`) — writing or updating an outline, a design or an iteration plan, moving what an iteration built into `design/` or `docs/`, closing a plan — or when starting or extending a pull request's review list. The plan folder itself is groundwork:plan-folder. The other flow skills follow it.
---

# Flow conventions

The user's own rules come first, then the repository's, then the prompt, then this plugin. A repository with its own layout for plans keeps it; offer this one once, with `groundwork:repo-layout`.

`design/` describes what is built, `design/plans/` what is not built yet. A plan shrinks as its iterations ship, until its folder is removed.

## How the flow skills fit

`flow:shape-idea` (outline, or a no) → `flow:plan-iterations` (goals, architecture, iterations) → `flow:build-iteration` for each iteration (detailed plan, code, one review) → `flow:triage-review` for the team's review, in another session → change requests back to `flow:build-iteration`.

- The user approves both plans before the next step.
- A small, clear request starts at `flow:plan-iterations` as one iteration; a bug starts at `flow:fix-bug`.
- With Orca, the session that talks to the user shapes, plans and decides, and workers build (`groundwork:orca-workers`).
- `flow:review-pr` and `flow:triage-review` share one review list per pull request, and neither edits code.

**An iteration** is a vertical slice with an outcome: through every layer it needs, ending in something someone can use or see, with a "Done when" that can be checked. By default it is one tracker item and one pull request.

**Reviewers,** where a step calls for them: a subagent that reads the design through `groundwork:principles`, then the repository's matching agents in `.claude/agents/`, its `.claude/review/` rules, and the router of any installed plugin for its stack. At most four at once (`groundwork:subagent-team`).

## Read what is written first

Before planning, changing or judging a part of the code, read its pages: find them through `design/README.md`, and in `docs/` (or wherever the repository keeps its documentation). Only the pages for the parts you touch.

- **They say why it is built this way.** A choice that looks odd in the code may be deliberate. Going against a page is the user's decision: name the page and what it says, before writing the code.
- **When a page and the code disagree,** say so and find out which is stale; don't quietly follow either. A stale page is corrected in the change that touches that part.

## What the flow adds to a plan

The plan folder is as `groundwork:plan-folder` lays it out: where it lives, what is tracked, its `README.md`, `design.md`, `decisions.md`, `questions.md` and `findings.md`, the form of a decision, and how it is closed. Load it with this skill. The flow adds:

```
design/plans/<name>/
  README.md            adds the tracker item and the iteration table
  outline.md           what is wanted and why, as the user agreed it
  design.md            the high-level plan: goals, architecture, iterations
  iterations/
    <n>-<name>.md            the detailed plan of one iteration
    <n>-<name>-<topic>.md    a large change to it after the plan was approved
  work/                adds mockups/, demo/<n>/, review/pr-<number>.md
design/system/         the design system, made by ui:design-system
```

One iteration may have nothing but its plan.

**Setting it up.** Before writing a plan in a repository without `design/README.md`, use `groundwork:repo-layout`; a review or a triage never starts that.

**Never in a tracked file,** beyond what `groundwork:plan-folder` lists: a mockup the user has not agreed to share.

## Plans and git

- **A plan has its own branch and pull request,** holding the outline and the design. It merges once the user approves it, before iteration 1.
- **After that it changes in the pull request of the iteration that changes it,** in the same commit as the code. It gets a pull request of its own only when no iteration carries the change.
- **One author per branch:** the lead until it hands the plan over, the worker from then on. A review or triage session records a decision in the review list; the building session brings it into `decisions.md` with the change.
- **Work of one iteration** has its plan on the iteration's branch, removed before merging.

## Where each fact lives

| File | Holds | How it's written |
|---|---|---|
| `outline.md` | the outcome, the demo moment, the first version, what is left out, the choices costly to reverse | At most a page; changed only with the user's yes |
| `design.md` | what is still to be built | Links to the outline, doesn't repeat it. Rewritten in the same edit as the decision that changes it |
| `README.md` | where things stand | The iteration table: name, tracker item, pull request, state. Updated in the same edit as any file it points to |
| an area page in `design/` | how the built part works, and why | Present tense, no history. Each statement is a rule, a choice or a sample, as `groundwork:repo-docs` says |

**Status.** Every `design.md`, iteration plan and change to one opens with `Status: draft` or `Status: approved <YYYY-MM-DD>`. Only the user's yes makes it approved; a finished review does not. An approved plan not built yet is still updated when something changes; ask again when the user would want to decide it.

## Moving what is built out of the plan

Each iteration's pull request does this for what it built, so a plan never describes the present:

1. Move it to its pages, as `groundwork:plan-folder` says for finished work: how the part works and why to `design/`, what changes for users or operators to `docs/`, lasting facts to `design/research/`.
2. Cut all of that from `design.md`, `decisions.md` and `findings.md`, and mark the iteration built in the README.
3. Last, before merging: remove the iteration's plan. Its review needs it until then.

## Closing a plan

With the last iteration's pull request, or when the rest is dropped, close the plan as `groundwork:plan-folder` says. The pull request says where each part went and what was dropped.

## Review lists

One list per pull request, at `design/plans/<name>/work/review/pr-<number>.md`, or `design/work/review/pr-<number>.md` when it belongs to no plan (check first that `design/**/work/` is ignored; use `info/exclude` where the repository doesn't use this layout). Each round extends the existing file: never start a new one, never renumber.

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

- **One row per root cause,** listing every thread that raises it.
- **Item** opens with the severity (BLOCKER, SHOULD-FIX or NOTE) when it comes from a review of the code; its section holds the finding in `groundwork:subagent-report`'s format.
- **Kind:** a *question* gets an answer, not a change, unless the user decides otherwise; *out of scope* gets a reply saying where it is handled, and a separable problem becomes a follow-up (`groundwork:follow-up-ticket`, filed only after a yes).
- **Holds at head?** is checked against the head commit: CONFIRMED, REFUTED, or UNCERTAIN with the premise nobody could check.
- A reply that pushes back on a done or answered row reopens it; its earlier status and reply stay visible.
- A post to the pull request is shown to the user first and sent only after a yes, citing the commit when it answers a change.
