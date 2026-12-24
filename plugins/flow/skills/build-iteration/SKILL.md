---
name: build-iteration
description: Use when asked to start, build, demo or change an iteration ("build iteration 2"), including the single iteration of a bug or small request, or when a review sends a change request for one. Builds from the approved design and scenarios to a change that is verified — its checks pass and it was run live — then hands it to review, and moves what was built into the design pages and docs.
argument-hint: "<plan name> <iteration number>"
---

# Build an iteration

The user's own rules come first, then the repository's, then the prompt, then this plugin.

| | |
|---|---|
| Pulled by | an iteration whose scenarios the human approved |
| Takes in | the design, the approved scenarios and their acceptance tests |
| Hands on | a verified change on a pull request, with its evidence |
| Done when | every acceptance test passes unchanged, the builder's own tests pass, and it was run live where it can be |
| Stops the line | a scenario looks wrong; the design doesn't match the code; a check fails twice; a critical path the plan did not name; an action that can't be undone |

Load `groundwork:plan-folder`, `groundwork:principles`, `groundwork:code-conventions` and `groundwork:testing`; `groundwork:agent-team` and `groundwork:handoff` before starting any agent.

**Which part is yours:**

- **The line lead:** "Before building" and "Sending it out", then the handover at the end.
- **The builder** (a worker with a brief, or this session where there is no worker harness): from "The builder's plan" on. Your leader speaks for the human; ask it what the design and the scenarios don't settle.

## Before building

- **The design is approved,** and still true. If the code or an earlier iteration has made a line of it wrong, that goes to the human first.
- **The scenarios are approved** (`flow:specify`), and their acceptance tests, where `flow:specify` wrote any, exist and fail for the right reason.
- **The previous iteration is accepted.** While its review is open, this one may be specified but not built: every fix there would have to be carried here.

**Size it,** and say which in one line; the human can overrule it.

| | Who builds | Before the build | Review |
|---|---|---|---|
| **Ordinary** (the default) | one worker | nothing more | `flow:review` |
| **Tiny:** one file, no design change | one worker, or you | nothing more | one read-only review subagent, started by the builder, who posts its report on the pull request |
| **Risky:** authorization, data crossing tenants, locks or transactions, a data migration, a contract others already use | one worker, on the strongest model | a reviewer reads the builder's plan against the code | `flow:review`, then the human's own read of the risky parts |
| **Large:** more than one context can build | a team lead with a worker per independent part | as risky, or go back and split the iteration | as risky |

Only one risky or large iteration is in progress at a time.

## Sending it out

The brief is as `groundwork:agent-team` says, and names: the iteration's lines in `design.md`, the scenarios and their tests, the `design/` and `docs/` pages of the parts it touches, the files it may change, the repository's exact commands, the skills to load (`groundwork:principles`, `groundwork:code-conventions`, `groundwork:testing`), and this skill, to start at "The builder's plan". It says in so many words that the acceptance tests are not the builder's to change.

A large iteration gets a worker per part only when the parts share no files and the design fixes the interfaces between them. The team lead builds what the others depend on first, merges their work and sends one report.

## The builder's plan

The builder's own working file, `iterations/<n>-<name>.md` on the iteration's branch. The human does not approve it. It holds only what the builder needs to keep straight, and a plan longer than the code it describes is too long:

- **Files:** which are added or changed, and what each is responsible for.
- **Steps, in build order,** each ending in something testable and a commit.
- **What could bite:** the inputs and states nobody mentioned that a user will meet, each with its test.
- **Trust boundaries:** if the change alters how data is identified or authorized, traced end to end.
- **Where it will be described:** the pages of `design/` and `docs/` it adds or changes.
- **Choices this plan makes** that the design left open. One that is costly to reverse is not the builder's: it stops the line.

Read the pages first, then the interfaces the iteration touches. Before the first step, check the plan against itself: every scenario has a step, names match between steps and the code, and each step is needed now by a scenario or the outcome. Cut what isn't.

## Building

Step by step: the failing test first where the behaviour can be tested, the code, the tests around it, a commit.

- **The builder's tests are as `groundwork:testing` says:** behaviour through a part's interface, seen failing first.
- **An acceptance test that looks wrong stops the line.** It is never edited, skipped or worked around.
- **When the plan doesn't match the code,** make the smallest deviation and note it for the report. When that changes a decision, ask.
- **After two failed attempts at one problem,** stop and prove the cause the way `flow:fix-bug` does.
- **A flaw found in what you are building stops that work.** Don't finish the flawed version first.
- **Leave what you touch a little better,** as `groundwork:handoff` says: the small repair is made on the way, a bad habit is never copied, and a larger problem or one in another part goes to your leader, not into the pull request.
- **Progress goes in the iteration's issue as it happens** (`groundwork:plan-folder`): each step with its commit, pushed first. The pull request is opened as a draft at the first commit, so the work can be followed.

## Verified

A change is verified when its evidence says so, not when it looks done:

1. **Every acceptance test passes,** unchanged from what was approved. Where there is none, the builder's test is what review reads against the scenario.
2. **The builder's own tests and the repository's checks pass.**
3. **It was run live,** where it can be and a real run could show what the tests did not: the command run, the request sent, the screen walked (`ui:demo-walk`, from `work/demo/<n>/demo.md`), against the real thing and not a stub. Each run is recorded in the iteration's issue as soon as it ends, with what was run and what was seen.
4. **What no check could show is named,** with how it will be looked at.

Then describe it as built, in the same pull request, so the plan never describes the present: move what was built to its pages as `groundwork:plan-folder` says under "When the work is done", cut it from `design.md`, `decisions.md` and `findings.md`, and update the iteration's issue. Complete the pull request's description (`groundwork:describe-pr`), with the live proofs, `Closes #<iteration's issue>` and a `Closes` for each issue it resolves, mark it ready with the repository's hold label where it has one, and report with the evidence, the deviations, and what was not checked.

## Review, and changes

The change goes to `flow:review`. The builder stays until the pull request is merged, and is the branch's only author: each change the review decides comes back here.

- **Small:** make it.
- **Large:** write `iterations/<n>-<name>-<topic>.md` (the problem at a named commit with `file:line`, the change, the tests), have the line lead agree it, then build and verify it as above.

A large change repeats the live run.

## Accepted

The line lead hands the change to the human with the pack `flow:review` describes. They accept it against the scenarios, seen working.

- **On a yes,** the work is accepted, not yet validated. Record when and how its outcome will be looked at, as `flow:validate` says, from the outline's "How we'll know".
- **Before merging,** remove the iteration's plan in a last commit, and after the last iteration cut the plan down to what `flow:validate` keeps. The folder is removed when the outcome is validated or given up.
- **The next iteration** is specified now, not before.
