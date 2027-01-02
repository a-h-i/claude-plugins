---
name: fix-bug
description: Use when something is broken and the user wants to know why or wants it fixed — a bug report, an error, a failing or flaky test, an incident, a slowdown, wrong data, "this is wrong" — or when a fix already tried didn't hold. Proves the root cause before changing code. A small fix is then made here with a regression test; anything larger enters the stations as an ordinary iteration.
argument-hint: "[tracker key, link, or the symptom in your words]"
---

# Fix a bug

The user's own rules come first, then the repository's, then the prompt, then this plugin.

| | |
|---|---|
| Pulled by | something that is broken, or a fix that did not hold |
| Takes in | the report |
| Hands on | a proven cause; then a small fix with its regression test, or an iteration for the stations |
| Done when | the symptom can be turned on and off by the cause alone, and the fix is verified |
| Stops the line | the behaviour turns out to be deliberate; two fixes have failed; data was already written wrongly |

**The code under fix stays as it is until the cause is proven.** Until then, change it only to learn something (a log line, a shortened timeout), and take that out again.

How far to go is what was asked: "why does this happen?" ends at the cause (step 3), "fix it" goes to the end.

Load `groundwork:agent-team` before sending work out.

Finding a cause is discovery: it is lightweight, and "could not find out", with what was tried, is a full result. The line lead diagnoses with the human what is large or unclear, and sends a clear report to a worker whole, with this skill named in its brief.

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

## 4. Small, or an iteration

**Small:** the fix only restores what the code was meant to do, in a few lines, and nothing below applies. Make it here, in step 5.

**Use an iteration** if the fix is large, changes the design, adds another copy, contradicts the docs, changes behaviour others rely on, repairs or migrates data, touches authorization or data crossing tenants, or has several sensible answers. Give whoever decides the options, costs and your recommendation. Use the design talk in `groundwork:agent-team` where needed before scenarios.

- write `iterations/1-<name>.md` in a plan folder (`groundwork:plan-folder`): the outcome, the cause with `file:line` and how it reaches the symptom, what the change must make true, the data to repair, what is out of scope;
- the reproduction becomes its first scenario, through `flow:specify`: "given what triggered it, when it happens, then what should have happened";
- it is built by `flow:build-iteration` and reviewed by `flow:review`.

## 5. A small fix

1. Turn the reproduction into a test and see it fail for the right reason (`groundwork:testing`). It exercises the behaviour that broke, not that an option was passed.
2. Fix the cause, in one change, with nothing else in it. Fix the other places that share it too, each with a test, or say why not.
3. Run that test, the original reproduction and the tests around the change, and run the fix live where it can be. Remove what you added to diagnose.
4. One read-only review worker on the diff, from another model family where one is installed. Its report is posted on the pull request, unchanged, also when it found nothing (`groundwork:handoff`).

**If it doesn't work,** undo it and go back to step 3 with what it taught you. After two failed fixes, stop the line: say what each one ruled out, and question the design rather than trying a third.

## 6. Report

Wait for checks still running before you report; if one takes too long to wait for, the first line says the cause is likely, not found. Then, in one message that makes sense to someone who saw none of the work: the cause in plain words, what changed and where, how it was proven, where else the cause was looked for and what was found, data that needs repair, and what was not tested. A page the fix makes wrong is corrected with it. Something unrelated found on the way goes to the user, or `groundwork:ticket`, not into the fix.

**Why no test caught it** is the second half of the fix. A cause of a kind seen before, or a gap any later change would fall into, goes to `flow:improve`.
