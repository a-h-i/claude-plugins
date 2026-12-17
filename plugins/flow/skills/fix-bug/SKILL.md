---
name: fix-bug
description: Use when something is broken and the user wants to know why or wants it fixed — a bug report, an error, a failing or flaky test, an incident, a slowdown, wrong data, "this is wrong" — or when a fix already tried didn't hold. Proves the root cause before changing code, then fixes it with a regression test, or plans the fix when it is large or only a plan was asked for.
argument-hint: "[tracker key, link, or the symptom in your words]"
---

# Fix a bug

The user's own `CLAUDE.md` and rules come first, then the repository's `CLAUDE.md`, then the prompt, then this plugin.

**The code under fix stays as it is until the cause is proven.** Until then, change it only to learn something (a log line, a shortened timeout), and take that out again.

How far to go is what the user asked for: "why does this happen?" ends at the cause (step 3), "plan the fix" ends at a plan, "fix it" goes to the end.

**In a lead session with Orca** (`ORCA_TERMINAL_HANDLE` set, and no Task and Dispatch ids in your prompt: those make you a worker, who does all of this itself), diagnose what is large or unclear here, with the user, and send the fix to a worker with the proven cause and the reproduction (`groundwork:orca-workers`, "Leading"). A small, clear report can go to a worker whole, with this skill named in its spec. A fix of a few lines you make yourself.

## 1. Read the report

Read everything linked, and the whole error: message, stack trace, the log around it. Settle what was seen, what should have happened, since when and how often. When a source can't be read, say which and ask for it.

Then read what the repository says about that part: its pages in `design/` and `docs/`, or wherever it keeps them. They say what should happen, and whether the behaviour is deliberate. If it is, it isn't a bug: tell the user which page says so and why, and let them decide before anything changes.

## 2. Reproduce

Find the smallest thing that shows the same symptom, with the same error: a failing test, a request, a script against seed data. Keep the command and what it printed.

- **It comes and goes:** find what makes it certain (the timing, the order, the size, the data) rather than running it until it fails.
- **It won't reproduce:** say what you tried, and ask for what is missing (data, version, environment) or add logging that would catch it next time. Don't change behaviour on a guess.

## 3. Prove the cause

Work back from the symptom to the first place something goes wrong; that is often not where the error shows.

- **Narrow it down by looking.** With several parts involved, print what goes in and out of each, and find the first wrong value. When it used to work, look at what changed (`git log`, `git bisect`, dependencies, config). When something similar works, compare the two.
- **One explanation at a time.** Say what you would see if it were true and what would rule it out, then check that. One that fails is dropped, not patched.
- **Proven** means you can turn the symptom on and off by changing only the cause, and it explains everything in the report, "sometimes" and the numbers included. What doesn't fit is a lead, not noise. A shortened timeout or a forced state shows that something can fail this way, not that it did here: check it once at the real settings. Short of all that, call it likely and say what is missing.

Then look around it:

- **The same cause elsewhere:** search for other callers and paths that share it. Say what you found, also when it is nothing.
- **Data already written wrongly:** which records, and whether they need repair.
- **Why no test caught it.**

## 4. Fix it, or ask first

**Go ahead** when the user asked for a fix and it is small and only restores what the code was meant to do.

**Ask first**, with the options, their cost and your recommendation, when it goes against a design or docs page, changes behaviour someone may rely on, repairs or migrates data, touches authorization or data crossing tenants, or has more than one sensible answer.

**Plan it** when it is large, or the user asked for a plan: load `flow:flow-conventions` and write `iterations/1-<name>.md` in the work's plan folder for `flow:build-iteration`, with Outcome, Cause (`file:line`, and how it reaches the symptom), Change (where, and what it must make true), Regression tests, Data repair, Decisions, Watch and Out of scope. Anything else needs no plan folder: the commit message carries the cause.

## 5. Fix

1. Turn the reproduction into a test and see it fail for the right reason. It exercises the behaviour that broke, not that an option was passed.
2. Fix the cause, in one change, with nothing else in it. Fix the other places that share it too, each with a test, or say why not.
3. Run that test, the original reproduction and the tests around the change. Remove what you added to diagnose.

**If it doesn't work,** undo it and go back to step 3 with what it taught you. After two failed fixes, stop: tell the user what each one ruled out, and question the design rather than trying a third.

## 6. Report

Wait for checks still running before you report; if one takes too long to wait for, the first line says the cause is likely, not found. Then, in one message that makes sense to someone who saw none of the work: the cause in plain words, what changed and where, how it was proven, where else the cause was looked for and what was found, data that needs repair, and what was not tested. A page the fix makes wrong is corrected with it. Something unrelated found on the way goes to the user, or `groundwork:follow-up-ticket`, not into the fix.
