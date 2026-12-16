---
name: shape-fix
description: Use when a bug report, incident, failing behaviour or "this is wrong" needs a fix planned before anyone builds it — from a ticket, a thread, a customer report or a one-line symptom. Reproduces it, finds the root cause with evidence, settles the fix's decisions with the user one at a time, and writes a one-iteration plan for flow:build-iteration. Never edits the code under fix.
argument-hint: "[tracker key, link, or the symptom in your words]"
---

# Shape a fix

The user's own `CLAUDE.md` and rules come first, then the repository's `CLAUDE.md`, then the prompt, then this plugin.

Load `flow:flow-conventions` and write everything into the work's plan folder as it says. You find the cause and plan the fix; `flow:build-iteration` builds it. Don't change the code under fix, even when the fix looks like one line: say so and keep planning. A failing test you write to prove the cause is evidence, kept in `work/` or handed to the plan, not committed.

## 1. Read every source

Fetch everything linked, one hop further inside what you fetch, with whatever the session can read; when a source can't be read, say which and ask for it. Summarise in a few lines: the symptom as reported, who hit it, since when, how often, the impact. Create the plan folder, on the fix's branch. A vulnerability, or a report with customer data in it, stays in `work/` until it is fixed or cleaned.

## 2. Reproduce

Turn the symptom into the smallest thing that shows it: a failing test, a request, a script against seed data. Record the command and what it printed in `work/reports/reproduction.md`. If it won't reproduce, say what you tried and ask for what's missing (data, environment, version) before going further. A cause you couldn't reproduce is a hypothesis, and the plan says so.

## 3. Root cause

Follow the failure from the symptom back to the first place the code does something wrong, which is often not where the symptom shows. Use `superpowers:systematic-debugging` when it is available. Then answer, each with `file:line`:

- **The cause:** the line or decision that is wrong, against what the code, the docs or the tests say it should do.
- **The chain:** how the cause reaches the symptom.
- **Why nothing caught it:** the test that misses it, and why.
- **Blast radius:** other callers or paths that share the cause, and other symptoms it produces.
- **Existing data:** records the bug has already written wrongly, and whether the fix must repair them.
- **Since when:** the commit or release that introduced it, when `git log` or `git blame` can tell.

Write it to `work/reports/root-cause.md` and play it back to the user as numbered findings they can confirm or correct. A finding you couldn't verify is marked as such.

## 4. Decide, one at a time

Put each decision to the user with the options, what each costs, and your recommendation; record it in `decisions.md` as it lands. Small things get a stated default ("unless you object, I'll …"). Typical decisions: fix at the cause or guard at the symptom too; repair existing data or leave it, and how; whether the fix changes behaviour anyone relies on; what to tell affected users; what goes in a follow-up instead (`groundwork:follow-up-ticket`, filed only after asking).

## 5. The plan

Write `iterations/1-<name>.md` with these lines, for `flow:build-iteration` to expand:

- **Outcome:** the correct behaviour, as the report or the docs state it.
- **Cause:** one line, with `file:line`; with the chain in a line or two; the full trace stays in `work/reports/root-cause.md`.
- **Change:** where the fix goes, by `file:line`, and what it must make true; not the code.
- **Regression test:** the test that fails today and passes after the fix (the reproduction, as a test), plus one for each other path in the blast radius.
- **Data repair:** what runs, on which records, how it is checked; or "none, because …".
- **Decisions:** the numbered decisions, as settled.
- **Watch:** what a builder could get wrong.
- **Out of scope:** what is left, with its follow-up.

Hand over with the calls you made without the user, numbered, and the next step: `flow:build-iteration` for iteration 1.

## Common mistakes

| Mistake | Instead |
|---|---|
| Fixing the line while diagnosing | Plan it; build-iteration builds it |
| Stopping where the symptom shows | Trace back to the first wrong step |
| A cause from reading alone | Reproduce it, or label it a hypothesis |
| A fix for new data only | Check the records the bug already wrote |
| One path fixed, its siblings missed | List the blast radius, a test for each |
