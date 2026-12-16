---
name: flow-conventions
description: Use when starting, resuming or recording a piece of work in its planning folder (`.planning/<key>/`): setting up the folder, recording a decision, writing or updating a design, plan, spec or ledger, or starting or extending a pull request's review list. The other flow skills follow it whenever they read or write the planning folder.
---

# Flow conventions

The user's own `CLAUDE.md` and rules come first, then the repository's `CLAUDE.md`, then the prompt, then this plugin, then superpowers' defaults. A repository with its own planning layout keeps it; these conventions fill what it leaves open.

This is `groundwork:session-state`'s layout for flow work. Every fact about a piece of work has one home, so a later session or a compacted one finds it without re-deriving it. Once `design.md` exists, a decision costs two edits, its entry in `decisions.md` and the matching line in `design.md`.

## How the flow skills fit

`flow:shape-idea` → `flow:build-slice` per slice → `flow:review-pr` on the draft, in a separate session → the team's review triaged by `flow:triage-review` in another session → change requests back to `flow:build-slice`. Shaping ends in an outline the user agrees to or a recorded no; the design follows a yes to build. A small request is shaped as one slice; a bug is shaped by `flow:shape-fix`, also as one slice. `flow:review-pr` and `flow:triage-review` share one review list per pull request, and neither edits code.

Review lanes are discovered per repository: always `groundwork:aposd-engineer` (and `groundwork:clean-code-engineer` where code is added or reshaped), then the repository's own agents in `.claude/agents/` that match the change, its `.claude/review/` rules (a reviewer's own, from `flow:reviewer-rules`), and the router of any installed plugin that covers the stack.

## The planning folder

`.planning/<key>/`, one per piece of work. `<key>` is the tracker's item key when there is one, otherwise a short kebab-case slug of the goal. The folder is not committed: if `git check-ignore -q .planning` fails, add `.planning/` to the file `git rev-parse --git-path info/exclude` names (it works in a worktree too), never to `.gitignore` unless the user asks. With worktrees, the folder lives in the main checkout and every worktree's session uses it by absolute path, so all sessions see one copy.

```
.planning/<key>/
  README.md       index: the goal in one line, where things stand, the next step, a table of the files
  outline.md      what is wanted and why, as the user agreed it
  design.md       what the system does now
  decisions.md    why, and what was rejected
  ledger.md       progress of a plan being built: tasks, state, commits
  mockups/        mock pages from ui:mockups
  reports/        recon and review reports, one file per area, with file:line
  slice-N/        created when slice N's planning starts
    plan.md
    demo.md       the demo script for ui:demo-walk; its seed script sits beside it, never committed
    specs/        changes after the plan, numbered in order: 1-<topic>.md, 2-<topic>.md
    review/       the review list of each of this slice's pull requests: pr-<number>.md
  review/         review lists of the work's pull requests that are not a slice's: pr-<number>.md
```

Create `README.md` with the folder and update it in the same edit as any file it points to.

A pull request's review list has one home: `slice-N/review/pr-<number>.md` for a slice's pull request, else `.planning/<key>/review/pr-<number>.md`, else (no planning folder) `.planning/review/pr-<number>.md`. Look there before starting one.

## Where each fact lives

| File | Holds | How it's written |
|---|---|---|
| `outline.md` | what is wanted and why: the outcome, the demo moment, the first version, what is left out, the choices costly to reverse | At most a page; changed only with the user's yes. `design.md` links to it and doesn't repeat it. |
| `design.md` | what the system does now: behaviour, architecture, contracts across slices, each slice's demo and scope | Present tense; no dates or history. The line a decision changes is rewritten in the same edit that records the decision. Where a reader may ask "why not X?", end the line with `(why: decisions.md, "<entry title>")`. |
| `decisions.md` | why, and what was rejected | One dated entry per decision, append-only. |
| `README.md` | where things stand | Reading order, the slice table (tracker item, PR, branch, status), follow-ups with their status. |
| neither | details nobody chose between alternatives for | The plan or spec, or only the code. |

A fact belongs in `decisions.md` when there was a real alternative someone may raise again. An entry:

```
## <Title> (<YYYY-MM-DD>)

Source: <the user | <reviewer>'s review of #<PR>>.

- Decision: <one line>.
- Why: <the reason>.
- Rejected: <the alternative, and why not>.
- Links: <the spec or commit, when known>.
```

When a decision replaces an earlier one, add one line to the old entry and change nothing else in it: `**Replaced by** "<new entry title>" (<YYYY-MM-DD>).`

## Review lists

One working list per pull request, extended each round: open the existing file and add to it; never start a new one and never renumber.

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
<the finding, the options, a recommendation; once decided, only the link>
```

- **One row per root cause.** When several reviewers or lanes raise the same thing, it is one row listing every thread.
- **Item** opens with the severity (BLOCKER, SHOULD-FIX or NOTE) when the row comes from a review of the code; its section holds the finding in `groundwork:subagent-report`'s format.
- **Kind:** a *question* gets an answer, not a change, unless the user decides otherwise; a *change* wants different code; *out of scope* gets a reply saying where it is handled, and a separable problem becomes a follow-up in the README, written with `groundwork:follow-up-ticket` and filed in the tracker only after asking.
- **Holds at head?** is checked against the pull request's head commit: CONFIRMED, REFUTED, or UNCERTAIN with the premise nobody could check.
- A reply that pushes back on a done or answered row reopens it; its earlier status and reply stay visible.
- A post to the pull request (a reply, a review) is shown to the user first and sent only after a yes, citing the commit when it answers a change.

## Records and status lines

- Every plan and spec starts with a status line under its title, updated when the code lands: `Status: draft | approved <YYYY-MM-DD> | implemented in <sha>[, <sha>] | partly replaced by <file>`.
- A plan or spec that has been built is a record: its body is not rewritten. A later change adds one line under the status line: `Changed since: <what>, decisions.md "<entry title>".` One not built yet is still the instruction: update it.
- Links are made once, to the decision entry current at writing; readers follow the **Replaced by** lines.
- A review-list row keeps a short status and links to its decision or spec; the reasoning lives there.
