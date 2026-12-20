---
name: discover
description: Use when something is not known yet and the work depends on it — the user brings an idea, a feature, a story or a problem to think through before anyone builds it, asks to shape or scope one, or carries on shaping one; a question needs a spike, a prototype, a comparison of options or research; or a worker stopped on something uncertain. Ends in an outline of what is wanted and why, an answer with its source, or a recorded no. Not for a passing remark about one detail of work under way; architecture and iterations are flow:plan-iterations; a bug is flow:fix-bug.
argument-hint: "[the idea or the question in your words, a tracker key, or a link]"
---

# Discover

The user's own rules come first, then the repository's, then the prompt, then this plugin.

| | |
|---|---|
| Pulled by | something an outcome depends on and nobody knows yet |
| Takes in | an idea, a problem, or a question |
| Hands on | an outline, an answer with its source, or a no |
| Done when | the question is answered, or the next finding would change nothing |
| Stops the line | the budget is spent without an answer; the answer would change an agreed outcome |

Discovery is lightweight. It starts from a question or a hunch, not from a plan, does the smallest thing that answers, and keeps a short record. Its weight follows the cost of being wrong: a choice that is costly to reverse earns more evidence, not more ceremony.

- **A no is a full result.** So is "could not find out", with what was tried.
- **Nothing built here ships as it is.** A spike or a prototype is rebuilt in delivery.
- **Discovery nobody is waiting for is overproduction;** so is discovery past the point where its findings change anything.

Load `groundwork:plan-folder` for the plan folder, `design/plans/<name>/`. An idea gets one once there is something to record; a question inside an item uses that item's folder.

## Two kinds

**An idea** is shaped in conversation with the human, and ends in an outline or a no: "How to talk" and what follows.

**A question** is answered by trying or reading: "A question" below.

## Who decides

| The discovery | Decided by |
|---|---|
| A question from inside an item whose outcome is agreed, answered within its limits | the line lead |
| A spike a worker stopped for, inside its team's plan | the team lead |
| An answer that changes the outcome, the scope or a choice costly to reverse | the human |
| An outline for new work, or a no to something the human asked for | the human |

What was decided without the human is reported at the next handover, in a line each.

## A question

1. **State it** so that an answer is recognisable: what is asked, what depends on it, and what would count as answered.
2. **Set a budget** in proportion to what depends on it, and stop when it is spent.
3. **Do the smallest thing that answers:** read the source or the documentation, run it, write a spike in a scratch folder or a worktree of its own. For a choice between options, build them side by side when comparing costs less attention than reasoning. Variation is wanted here: several reads, several attempts.
4. **Record it** in the plan's `findings.md`, a line or two: what was found, its source (a `file:line`, a command and its result, a link), and what was ruled out, so it isn't discovered twice. A fact that outlasts the work goes to `design/research/` when the plan closes.
5. **Hand on** the answer and the decision it allows, to whoever decides. Remove the spike.

## How to talk

A question has to mature the idea, not collect a setting.

- **Bring something every turn:** a finding from the code, a consequence the user may not have seen, a competing idea, an objection. Take a position and show what hangs on the answer.
- **Ask one thing, about this idea.** A question that would fit any project isn't ready to ask. Good ones make the user see the idea differently: why this, why now, what changes if it works, what would make it a failure, what it makes possible next.
- **Assume the basics.** Whatever has a sensible default, or the project already answers, goes in a short "I'm assuming" list the user can correct in one go.
- **Put a choice that is costly to reverse to the user directly,** with two or three real options, what each costs, and your pick. Never leave it in the assumptions.
- **Follow the user's thread.** The ground below has no order and needs no reply for each part. Skip what is already settled.

> Grill: "Should it be public? What's your budget? Do you need backups?"
>
> Better: "You said services and tools, so the wiki is only the first tenant; the real choice is the base the next five land on. If this is mostly for you, one machine with good backups beats a cluster. If it is also where you learn to run one, the cluster earns its cost. I'm assuming it needs a login, and that downtime is fine but data loss isn't. Which of the two is it?"

## Before the first reply

Read every source linked in the request, and one hop further inside what you fetch. When a source can't be read, say which and ask for it to be pasted; never invent its content. When two sources want different things, name the gap.

Take a quick look yourself at what exists: the code or setup the idea touches, its pages in `design/` and `docs/`, other plans, and `design/not-doing.md`: an idea turned down before comes back with what has changed since. Enough to have something to bring; the detailed recon belongs to planning.

**A small, clear request** (one pull request can deliver and demo it) needs no shaping: say so and go to `flow:plan-iterations`.

## Ground to cover

- **Outcome, not output.** "Ship an export button" is an output; the outcome is what changes, for whom, and how we'd know. Offer your guess. A qualitative signal is fine; never invent a number.
- **The case against.** Once the outcome is agreed, make the strongest case for not building it, or for a smaller thing that tests the outcome first (a manual step, an existing feature stretched), with what that risks. Do it before offering screens; when the user asks for the screens, draw them and put the case beside them. The user decides.
- **The demo moment.** "Picture the first time it's used: what happens, and what would make you wince if it were missing?" For infrastructure or tooling it is the command someone runs, or the chore that stops.
- **Screens,** as far as the demo moment needs them: `ui:mockups`, with options side by side where the direction is open. Private until the user says who sees them.
- **What talk can't settle.** If a few minutes of reading or a quick test would answer it, do that now and bring the result. If it needs longer, it is a question of its own, as above; the outline carries it as open until it is answered.

## The outline, or a no

When the idea seems mature, or the user asks, play it back in the conversation:

```
Why:             <the problem or chance, and why now>
What changes:    <the outcome>
How we'll know:  <what will be looked at, and when, to see that it happened>
Demo moment:     <the first use>
First version:   <the smallest thing that shows the outcome>
Not doing:       <what is left out, and what would make it a failure>
Costly choices:  <each, as decided, with its reason>
Assuming:        <what still rests on a default>
```

If it doesn't sound right to the user, keep talking. On a yes, save it as `outline.md`, at most a page, readable by someone who wasn't in the conversation. Then ask whether to plan it now or park it; a parked idea's `README.md` says so, and its folder merges as it is. Planning is `flow:plan-iterations`, on the same branch: carry on in this session when the idea is small, otherwise suggest a fresh one.

On a no, add one entry to `design/not-doing.md`: the idea, why not, and what would reopen it. Remove the plan folder if there is one, and stop there.
