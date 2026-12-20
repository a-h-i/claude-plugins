---
name: agent-team
description: Use when deciding who does a piece of work (a script, you, a subagent, a worker or the human), how many agents run at once, whether a worker leads a team of its own, which model each agent gets, or who reviews whom; when spawning, naming or resuming agents; or when asking for an independent second opinion. How they are briefed and how they report is groundwork:handoff.
---

# Agent team

The user's own rules come first, then the repository's, then the prompt, then this plugin: a model, a naming scheme or a limit the user has set wins.

The session that starts an agent is its **leader**, and the only link between the agents it started. What a brief and a report hold is `groundwork:handoff`.

## Who does the work

Every agent costs a fresh context, a brief and a report to read, so each needs a reason from this table.

| Who | When |
|---|---|
| **A script** | The step must come out the same every time: a check, a gate, a transformation, a repeated command. It can join CI |
| **You** | Everything decided with the human; reading the code that needs; a change of a few lines nobody else owns |
| **A subagent** | You need an answer, not a change: an independent review, or reading so broad that only its conclusion belongs in your context |
| **A worker** (a session of its own, in its own worktree) | Work that changes code from something already agreed, work that outlives your context, work the human wants to watch |
| **The human** | Intent, value, taste, risk, the final call |

- **A step-by-step procedure written for an agent is a sign of the wrong worker.** The steps that must be the same each time go to a script; the rest is given as a purpose.
- **No worker harness here:** you build, one thing at a time. Subagents don't build.
- **Variation is a tool.** Two independent reads differ, which is what makes the second worth having. A failed attempt is tried again fresh instead of patched.

## Teams

- **Four per leader.** A leader directs at most four agents at once, subagents and workers together, counting only those that report to it, so that it can read every report. Four is a ceiling: most work needs none or one. An agent that has reported and waits doesn't count.
- **A worker may lead a team of its own** when its brief says so: its own four, its own context and its own plan. Two teams under one line lead run in parallel or staggered.
- **A team sends one report.** The team lead reads its members' reports, checks them and answers for the result. The leader above never reads a member's report.
- **Three levels:** the lead the human talks to, a team lead, its members. A member starts no workers; it may run one read-only subagent, such as the reviewer of its diff.
- **How many teams run is not a number.** It is bounded by the item's budget, by CI and machines, by what is shared, and by what the human must review.
- **More lanes than four:** merge related ones, drop the weakest, or queue the rest. Act on a finished report before filling its place.

## Keeping apart

- **One writer per worktree,** whoever it is.
- **Two agents at once need independent work:** no shared files, and no interface one of them is still deciding.
- **What can't be kept apart is taken one at a time,** and a restart or a change to something shared is announced before and after.

## Starting and resuming

- **Start only the lanes the work touches.** A lane is one concern: a reading of the design, an area of code, a specialist. Before the first start, tell the human in one line which lanes, which model each gets, and why.
- **Name every agent** after its lane or role (`recon-<area>`, `verifier`), and resume it by name for its next turn. Start a new one only when it failed or its context is spent.
- **Several at once start together,** so they run in parallel.
- **An agent that needs another lane** asks its leader, which puts the question to that lane and brings back the answer.

## Models

Give every agent a model on purpose. Roles, when the user has set none:

| Work | Tier |
|---|---|
| Fetching a page, reading a thread, listing files, a search with a known target | the smallest |
| Recon, searches, building from an agreed plan | the middle |
| Building where a mistake can destroy data or can't be undone, or where the design still has open ends: locks, transactions, authorization, data crossing tenants, a migration, a cutover | the strongest, with the risky rule written into the brief |
| Reviewing a plan or a finished branch, an audit, a bug one attempt failed to fix | the strongest |

- **When unsure,** one tier up for review, one tier down for search.
- **A model is chosen for the task, never for the quota that is left.** When the strongest is out of reach, risky work waits, or the human decides to go on with what there is.
- **A reviewer comes from another model family than the author,** when one is installed: models of one family tend to miss the same things. With several reviewers, mix the families.
- **Use what is there.** `references/models.md` lists the families and harnesses and how to see which are installed. One that is missing is skipped, without a word.
- **Another vendor's model receives the code it reviews.** The user's or the repository's rule on that wins.
