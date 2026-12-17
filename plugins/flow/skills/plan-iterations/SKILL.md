---
name: plan-iterations
description: Use when an agreed outline (from flow:shape-idea), or a small request that is already clear, needs its high-level plan — goals, architecture or system design, and the iterations to build it in — or when asked to design the system, break work into iterations, or change such a plan. Reads the code, writes the plan, has it reviewed and gets it approved. The detailed plan of one iteration belongs to flow:build-iteration; an idea whose why or outcome is still open goes to flow:shape-idea; a bug goes to flow:fix-bug.
argument-hint: "<plan name, or the request in your words>"
---

# Plan the iterations

The user's own `CLAUDE.md` and rules come first, then the repository's `CLAUDE.md`, then the prompt, then this plugin.

The result is a **high-level plan**, `design.md`: what we are aiming for, how the system fits together, and the order we build it in. It stops where `flow:build-iteration` starts: no task lists, function names or test cases. Those are planned per iteration when it is picked up, against the code as it is then.

Load `flow:flow-conventions` for the plan folder and `groundwork:subagent-team` before spawning an agent. Record each decision in `decisions.md` as it lands.

## 1. Start from the outline

Read `outline.md` and `decisions.md`, and the `design/` pages of the parts it touches. The outline and its decisions are agreed: build on them and don't ask again. This works in a fresh session or straight after shaping; what the outline leaves unclear in a fresh session is a gap in the outline, so ask, and fix it there.

No outline:

- **A small, clear request** (one pull request can deliver and demo it): state the outcome in one line as your reading, read the code it touches, and write `iterations/1-<name>.md` with the outcome, the change, the decisions and the Watch lines. No `design.md` and no review here: `flow:build-iteration` expands that file, on its own branch, and checks it. Say you are taking this path, and switch if the work grows.
- **Why or the outcome is still open:** say what is missing and go to `flow:shape-idea`.

## 2. Recon

Read the code yourself. When the plan spans several unfamiliar areas, send read-only subagents for the broad reading, one per area and four at most, briefed with the outline and asked for facts with `file:line`, prior art and gotchas, into `work/reports/<area>.md`. Check yourself any claim the plan rests on, and move it to `findings.md` with its source.

**When the code contradicts the outline,** stop and take it back to the user: what you found, what it changes, your recommendation. Never plan around it silently. A separable problem becomes a follow-up (`groundwork:follow-up-ticket`).

## 3. The plan

Write `design.md`, starting with `Status: draft`:

- **Outline:** a link to `outline.md`; don't repeat it.
- **Goals:** what the system has to achieve for the outcome to happen, three to five lines.
- **Architecture:** the parts and what each is responsible for, where data lives and how it moves, what crosses a trust boundary, what is reused. A diagram when several parts interact (`groundwork:visualize`). Where the choice is costly to reverse, the alternative and why not.
- **Iterations,** numbered in the order they are built, the first being the outline's first version. Each is a **vertical slice with an outcome**: through every layer it needs, ending in something someone can use or see. One or two lines each for:
  - **Outcome:** what is different once it ships, and the signal that shows it when there is one.
  - **Holds:** what it brings, and what it replaces or removes.
  - **Done when:** what can be checked, the demo included.
  - **Watch:** what a builder could get wrong, and the mockup when it has a screen (`ui:mockups`).

  Cut or merge an iteration with no outcome of its own. One that grows an outcome not yet shown waits for that signal, unless the user decides otherwise; it gets one line and "designed when it is reached". An open question only a trial can settle is a spike, first: its outcome is the answer, within a time limit.
- **Calls made without the user,** numbered.
- **Left to the builder.**

## 4. Review

Independent reviewers in one message, four at most, each given the paths of `outline.md` and `design.md` and asked for findings in `groundwork:subagent-report`'s format:

- **Design:** `groundwork:aposd-engineer`, and the repository agent that best matches the riskiest area: does the architecture hold against the code, and is there a simpler one?
- **Cut:** a general-purpose agent: which part or iteration does the outcome not need yet? Is each iteration vertical, with an outcome of its own? Does the first really show the outline's?
- **Builder:** a general-purpose agent reading as the builder of iteration 1: what would it have to ask?

Verify every BLOCKER yourself, answer what you can, and merge the rest into one list with a recommendation each.

## 5. Approval

Commit the plan to its branch and open its pull request as a draft (`groundwork:describe-pr`), so the user can review it there or here. Show it in short: the architecture, the iterations, the review's open points with your recommendation, the calls you made, and the one to three parts most worth their own look. They decide; revise, and on a yes set `Status: approved <YYYY-MM-DD>` and mark the pull request ready. The user merges it.

Then offer one tracker item per iteration that is designed, if there is a tracker, with the text shown first. The next step is `flow:build-iteration` for iteration 1: here, where a worker builds it, or without Orca in a fresh session unless the work is small.
