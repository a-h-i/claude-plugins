---
name: plan-iterations
description: Use when an agreed outline, or a small request that is already clear, needs its high-level plan (goals, architecture, iterations), or when asked to design the system, break work into iterations, or change such a plan. One iteration's scenarios are flow:specify and its build is flow:build-iteration; an idea whose why or outcome is still open is flow:discover; a bug is flow:fix-bug.
argument-hint: "<plan name, or the request in your words>"
---

# Plan the iterations

The user's own rules come first, then the repository's, then the prompt, then this plugin.

| | |
|---|---|
| Pulled by | an outline the human agreed |
| Takes in | the outline and its decisions |
| Hands on | `design.md`: the goals, the architecture, the costly choices, the iterations in order |
| Done when | the human says yes to the design |
| Stops the line | the code contradicts the outline; a choice costly to reverse has no clear answer |

The result is a **high-level plan**, `design.md`: what we are aiming for, how the system fits together, and the order we build it in. It stops there: no task lists, function names, scenarios or test cases. An iteration's scenarios are written when it is next to be built (`flow:specify`), against the code as it is then, and its build plan is the builder's own.

Load `groundwork:plan-folder` and `groundwork:agent-team`. Its team limit applies to recon and review. Record decisions in `decisions.md` as they land.

## 1. Start from the outline

Read `outline.md` and `decisions.md`, and the `design/` and `docs/` pages of the parts it touches. The outline and its decisions are agreed: build on them and don't ask again. This works in a fresh session or straight after shaping; what the outline leaves unclear in a fresh session is a gap in the outline, so ask, and fix it there.

No outline:

- **A small, clear request** fits one pull request and demo. Say so and read the pages and code. Use the design talk in `groundwork:agent-team` only for a new or reshaped part, interface or flow, or another copy. Put the outcome, change, decisions and Watch lines in `iterations/1-<name>.md`. Skip `design.md`. Once `flow:specify` settles the scenarios, go straight to the builder (`flow:build-iteration`). Switch paths if the work grows.
- **Why or the outcome is still open:** say what is missing and go to `flow:discover`.

## 2. Recon

Read the code yourself. For several unfamiliar areas, give a worker per area the outline and ask for facts with `file:line`, prior art and gotchas. Give each the absolute path to `work/reports/<area>.md` in the plan folder in the lead's checkout, the only file it may write. Check any claim the plan rests on yourself and move it to `findings.md` with its source.

**When the code contradicts the outline,** stop and take it back to the user: what you found, what it changes, your recommendation. Never plan around it silently. A separable problem becomes a follow-up (`groundwork:ticket`).

## 3. The plan

The lead and worker shape the architecture together (`groundwork:agent-team`, “The design talk”). Either may write `design.md`. Start with `Status: draft`.

- **Outline:** a link to `outline.md`; don't repeat it.
- **Goals:** what the system has to achieve for the outcome to happen, three to five lines.
- **Architecture.** Keep the agreed sketch, including where data lives and what crosses a trust boundary. Draw interacting parts (`groundwork:visualize`). For costly choices give the alternative and why it lost.
- **Iterations,** numbered in the order they are built, the first being the outline's first version. Each is a **vertical slice with an outcome**: through every layer it needs, ending in something someone can use or see. One or two lines each for:
  - **Outcome:** what is different once it ships, and the signal that shows it when there is one.
  - **Holds:** what it brings, and what it replaces or removes.
  - **Shown by:** what someone will be able to do or see, in a line. Its scenarios come later.
  - **Watch:** what a builder could get wrong, and the mockup when it has a screen (`ui:mockups`).

  An iteration is a vertical slice through every layer it needs; by default one issue and one pull request. Cut or merge an iteration with no outcome of its own. One that grows an outcome not yet shown waits for that signal, unless the user decides otherwise; it gets one line and "designed when it is reached". An open question only a trial can settle is a spike, first: its outcome is the answer, within a time limit.
- **Calls made without the user,** numbered.
- **Left to the builder.**

## 4. Review

The lead reads the design against the code. Choose independent reviewers from another model family where installed. Give them the paths of `outline.md` and `design.md`. Ask for findings in `groundwork:handoff`'s format.

- **Design:** a worker that loads `groundwork:principles`, and the repository agent that best matches the riskiest area: does the architecture hold against the code, and is there a simpler one?
- **Cut:** a worker: which part or iteration does the outcome not need yet? Is each iteration vertical, with an outcome of its own? Does the first really show the outline's?
- **Builder:** a worker reading as the builder of iteration 1: what would it have to ask?

Verify every BLOCKER yourself, answer what you can, and merge the rest into one list with a recommendation each.

## 5. Approval

Before asking: a design that rests on a risky step has had that step tried in a scratch folder, and says how each iteration will be proven, with something that can actually be run.

Commit the plan to its branch and open its pull request as a draft (`groundwork:describe-pr`), so the user can review it there or here. Show it in short, on about a page: the architecture, the choices that are costly to reverse with the alternative turned down, the iterations in a line each, the review's open points with your recommendation, and the calls you made. That is what the human approves, not a plan document read line by line. They decide; revise, and on a yes set `Status: approved <YYYY-MM-DD>` and mark the pull request ready. The user merges it.

Then put the iterations in the plan's issue (`groundwork:plan-folder`); each gets its own sub-issue when it is next to be specified. The next step is `flow:specify` for iteration 1, and only for iteration 1.
