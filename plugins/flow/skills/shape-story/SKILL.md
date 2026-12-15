---
name: shape-story
description: Use when a story, feature request or problem needs shaping before anyone builds it — from a ticket, a thread, a one-line report or an idea — or when asked to plan, scope or break down work. Reads every linked source, sizes the work, agrees the outcome, shows the screens, then writes the design and the slices (several for a story, one for a small request). A bug report goes to flow:shape-fix.
argument-hint: "[tracker key, link, or the problem in your words]"
---

# Shape a story

The user's own `CLAUDE.md` and rules come first, then the repository's `CLAUDE.md`, then the prompt, then this plugin, then superpowers' defaults.

Load `flow:flow-conventions` and write everything into the work's planning folder as it says; `groundwork:subagent-team` for any agent you spawn. Every phase ends in a reply from the user, not in a document. Play each part back as numbered guesses the user can confirm or correct in one line. Put one decision to the user at a time, with your recommendation, and record it in `decisions.md` as it lands. Technical depth stops at where data lives and how it moves, plus the gotchas a builder must not miss.

## 1. Read every source

Fetch everything linked, without being asked: in the request, and one hop further inside what you fetch (a thread that names a ticket, a ticket that links a pull request). Use whatever the session can read (a tracker connector, `gh`, a pasted thread); when a connector is missing or a source can't be read, say which and ask the user to paste it. Never invent a source's content.

Summarise: what was asked, by whom, the impact, and anything already settled (business rules, roles, scope) so you never ask it again. **Name the gap** when the sources want different things (a ticket scoped as a validation while the thread asks to remove the cause). Create the planning folder with its `README.md`.

## 2. Size it, and say which path

- **One slice:** a request one pull request can deliver and demo. A bug goes to `flow:shape-fix` instead, which finds the cause first. Phases 3, 5 if a screen changes, 6 and 9. Instead of `design.md`, write `slice-1/plan.md` with the slice's lines (outcome, cause or change, decisions, Watch); `flow:build-slice` expands it into the full plan. No demo-moment or slicing questions; `design.md` only if a decision outlives the slice.
- **Several slices:** a story. All phases below.

State the path in one line. If the work grows past one slice mid-way, switch paths and say so.

## 3. Outcome before output

"Ship an export button" is an output; the outcome is what changes for users and how we'd know. Ask for it first, before data, code or screens, with your guess for the user to correct: what should change, and the signal that shows it. Prefer simple signals; a qualitative one is fine; an unknown baseline ("how long does this take today?") is a question, not a number to invent. If the work belongs to a larger goal that already states an outcome, name what this work moves instead of a new one. On the one-slice path the outcome is usually the expected behaviour the report already states: say it in one line as your reading and go straight on to the code in the same turn; ask only when it is unclear.

With the outcome agreed, argue the cut before any screens (several slices): make the strongest case for not building it, or for a smaller thing that tests the outcome first (a manual step, a flag for a few users, an existing feature stretched, a fake door), with what each risks. The user decides; record it in `decisions.md`. Skip it only when the user has already ruled it out.

## 4. The demo moment (several slices)

"Picture someone clicking through it for the first time: what do they do, and what would make you wince if it were missing?" The answer is the demo path.

## 5. Show each screen (several slices; one slice when it changes a screen)

Make every mockup with `ui:mockups`: it builds from the design system and keeps each surface's existing pattern. One mockup per surface, with options side by side where the user's words and the sources diverge; show them in `superpowers:brainstorming`'s visual companion when it is available. Behaviour that can't be shown is named "tests only". Mockups and prototypes stay private until the user says who sees them.

## 6. Code recon, after the behaviour is agreed

Only now read the code: read-only agents in parallel, one per area, briefed with the agreed behaviour and asked for facts with `file:line`, prior art and gotchas; reports to `reports/<area>.md`. Check yourself any claim that would change the plan. A finding that changes what users see goes back to the user as a numbered guess; a technical one becomes a slice's Watch line; a separable problem becomes a README follow-up, filed in the tracker only after asking.

## 7. Slices, as a playback (several slices)

Propose the cut as a short numbered list. Each slice is vertical and demoable end to end, with one line each of **Demo** (what someone clicks through), **Signal** (what it moves or lets us measure: data the product already records where that answers), **Brings** and **Watch**. Order so the outcome shows as early as possible, then by dependency. Challenge a slice that serves no signal: cut it, merge it, or say why it stays. A slice that only grows an outcome the first slice has not yet shown waits on that signal: say so, and let the user decide whether to build it now.

## 8. `design.md` (several slices)

Once, in this order: Why; Outcome; Goals, Non-goals, Anti-goals (a failure even if it "works"); Architecture (where data lives and how it moves, guards as allow-lists, surfaces); Slices (Demo / Brings / Watch / Mock / Signal); Calls made without the user; Left to the builder. Fold in every decision so far, and place or drop every recon gotcha on purpose. It is the only business spec.

## 9. Builder check and hand-over

A fresh-context agent reads `design.md` (or `slice-1/plan.md` on the one-slice path) as the builder of slice 1 and lists its questions. Sort them: answered, your call (say so), or the user's; ask the user's in one round. Hand over with:

- every call made without the user, numbered;
- **worth your own review:** the one to three parts or interfaces most worth the user's attention, each with the reason;
- an offer to create one tracker item per slice, if there is a tracker, with the text shown first;
- the next step: `flow:build-slice` for slice 1.

## Common mistakes

| Mistake | Instead |
|---|---|
| Starting from the data model or the code | The outcome, then the demo moment, then the screens; recon after |
| Taking the requested output as the goal | Ask what changes for users and how we'd know |
| Building the full feature before the outcome is shown | Argue the cut: not building it, or a smaller test of the outcome first |
| Re-asking what a source settles | Build on it; ask only what's open |
| Running every phase for a one-line bug | Size it first; the one-slice path |
| Slices by layer (backend, then frontend) | Vertical slices, each with a Demo line and a signal |
| Detailed plans for every slice | Each slice is planned by `flow:build-slice` when it's picked up |
| A deny-list of refused states | An allow-list of accepted ones |
