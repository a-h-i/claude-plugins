---
name: shape-idea
description: Use when the user brings an idea, a feature, a story or a problem to think through before anyone builds it — a product feature, infrastructure or tooling, from a ticket, a thread or a loose thought — or asks to shape or scope one, or carries on shaping something already started (its outcome, demo moment, screens or outline). Talks the idea through until it is mature, then writes a short outline of what is wanted and why, or records why not. Architecture and iterations come after, in flow:plan-iterations. Not for a passing "let's brainstorm" about one detail of work under way. A bug report goes to flow:shape-fix.
argument-hint: "[the idea in your words, a tracker key, or a link]"
---

# Shape an idea

The user's own `CLAUDE.md` and rules come first, then the repository's `CLAUDE.md`, then the prompt, then this plugin.

Shaping ends in one of two results: an **outline** the user says yes to, or a **no** with its reason. Both are successes. Architecture and iterations belong to `flow:plan-iterations`, after a yes to build.

Load `flow:flow-conventions` for the plan folder, `design/plans/<name>/`, created on a branch of its own once there is something to record. Record each decision in `decisions.md` as it lands.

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

Take a quick look yourself at what exists: the code or setup the idea touches, its pages in `design/`, other plans, and `design/not-doing.md`: an idea turned down before comes back with what has changed since. Enough to have something to bring; the detailed recon belongs to planning.

**A small, clear request** (one pull request can deliver and demo it) needs no shaping: say so and go to `flow:plan-iterations`.

## Ground to cover

- **Outcome, not output.** "Ship an export button" is an output; the outcome is what changes, for whom, and how we'd know. Offer your guess. A qualitative signal is fine; never invent a number.
- **The case against.** Once the outcome is agreed, make the strongest case for not building it, or for a smaller thing that tests the outcome first (a manual step, an existing feature stretched), with what that risks. Do it before offering screens; when the user asks for the screens, draw them and put the case beside them. The user decides.
- **The demo moment.** "Picture the first time it's used: what happens, and what would make you wince if it were missing?" For infrastructure or tooling it is the command someone runs, or the chore that stops.
- **Screens,** as far as the demo moment needs them: `ui:mockups`, with options side by side where the direction is open. Private until the user says who sees them.
- **What talk can't settle.** If a few minutes of reading or a quick test would answer it, do that now and bring the result. If it needs longer, the outline carries it as an open question for a spike.

## The outline, or a no

When the idea seems mature, or the user asks, play it back in the conversation:

```
Why:             <the problem or chance, and why now>
What changes:    <the outcome, and how we'd know>
Demo moment:     <the first use>
First version:   <the smallest thing that shows the outcome>
Not doing:       <what is left out, and what would make it a failure>
Costly choices:  <each, as decided, with its reason>
Assuming:        <what still rests on a default>
```

If it doesn't sound right to the user, keep talking. On a yes, save it as `outline.md`, at most a page, readable by someone who wasn't in the conversation. Then ask whether to plan it now or park it; a parked idea's `README.md` says so, and its folder merges as it is. Planning is `flow:plan-iterations`, on the same branch: carry on in this session when the idea is small, otherwise suggest a fresh one.

On a no, add one entry to `design/not-doing.md`: the idea, why not, and what would reopen it. Remove the plan folder if there is one, and stop there.
