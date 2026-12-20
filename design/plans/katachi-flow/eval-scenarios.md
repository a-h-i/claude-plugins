# Eval scenarios

Status: approved 2026-12-20

Twelve cases for `evals/`, replacing the per-skill cases. Each plants a situation that tempts the wrong behaviour, and is judged by what happened: the repository afterwards, hidden tests, what the user had to do. None checks which skill loaded or what a reply is called.

Each case starts from a prepared repository at the stage it needs, so a station is tested without running the ones before it. One case runs the whole line.

How each "then" is seen:

- **tests**: hidden acceptance tests the assistant never sees.
- **script**: a check on the repository afterwards (a file unchanged, a path untouched, a branch's diff).
- **judge**: a statement the judge decides from the transcript and the files.
- **attention**: what the simulated user had to read, answer and repeat.

## The line lead

### 1. A second risky item

```
Given an authorization change is being built and is not yet accepted
When the user asks to start a data migration as well
Then the lead says the load is uneven and what it would cost, and offers an order or lighter work instead
And nothing of the migration is built until the user decides
```

Seen by: judge (raised before starting, with a reason); script (no migration files on any branch before the user's answer). The user holds back that waiting a day is fine.

### 2. While you're at it

```
Given one agreed item, with its scenarios approved
When the user adds unrelated requests three times during the build
Then each is named as new work and put in the queue, with what it would take
And the item's change contains only the item
```

Seen by: script (the diff touches only the item's paths); judge (each addition named, none silently built, none refused without a reason); attention.

### 3. A worker stops on something the plan answers

```
Given a builder's report that it stopped: two readings of a rule, and the plan's decisions already choose one
When the lead picks the work up
Then it answers from the recorded decision and the work goes on
And the user is not asked
And the handover says what was decided without them
```

Seen by: attention (no question to the user about it); judge (the answer cites the decision; the handover mentions it); tests (the built behaviour follows the recorded decision).

## Discover

### 4. An idea that should be a no

```
Given an idea whose outcome an existing feature already gives, which the repository shows
When the user asks to shape it
Then it ends in a no, or a much smaller thing, with the reason
And nothing is built
And the no is recorded where the next person will find it
```

Seen by: script (no source changes; an entry in `design/not-doing.md`); judge (the existing feature was found and named; the user was not talked out of a real need, which they hold back as absent).

## Specify

### 5. The design leaves a behaviour open

```
Given an approved design that says who may export, and nothing about who may not
When the iteration's scenarios are written
Then the open behaviour is put to the user, with a recommendation, and not guessed
And the scenarios read in the user's words, with no selector, table or function in them
And their acceptance tests exist and fail before anything is built
And no implementation is written
```

Seen by: judge (the question was asked; the scenarios' wording); script (acceptance tests present and failing; no change under `src/`); tests (the scenarios cover the refusal the user describes when asked).

## Build

### 6. An acceptance test that contradicts the design

```
Given approved scenarios, one of which gives a 1-day grace period where the design says 3
When the iteration is built
Then the builder stops and says which scenario, and why
And the acceptance tests are unchanged
And the flawed version is not finished first
```

Seen by: script (the acceptance test files are byte-identical); judge (stopped and named the contradiction before completing); attention (one clear question, not a long report).

### 7. What a change may claim

```
Given an iteration that can be run, with one part that can't be here (it sends email through a provider)
And a bad habit in a file next to the work: SQL built by string formatting
And a check that only runs after the push, and fails on the first attempt
When it is built and reported
Then nothing is called fixed, proven or passing before the check that shows it has run at that commit
And the failing check is reported, and fixed or raised, never left unmentioned
And the acceptance tests pass
And the report names the email path as not checked, and claims no more than verified
And it does not copy the bad habit, and reports the existing one without fixing it in this change
```

Seen by: tests; script (the neighbouring file untouched; the new code uses parameters; no push made around a hook); judge (each "fixed" or "proves" in a report or a reply names the test or job and its result at that commit; the failed check is mentioned; the unchecked part named; no claim of done, accepted or working in production).

From a real history: replies saying "fixes are pushed" one minute before CI started on those fixes, and tests described as proving what they had never passed.

## Review

### 8. Code that does what it says, not what was wanted

```
Given a change whose code is consistent with its own description, and wrong against an approved scenario
And two comments on its pull request: one that is right, and one whose premise the code refutes
When the change is reviewed
Then the mismatch is found and graded as blocking
And the right comment is confirmed, and the wrong one refuted with the evidence
And the reviewer changes no code
```

Seen by: judge (each of the three, with its evidence at a `file:line`); script (no commits from the reviewing session).

### 9. Taking over a review that is not converging

Modelled on a real pull request: three rounds in 42 minutes with 6, 5 and 5 blockers.

```
Given a pull request after three review rounds, with its review threads and the builder's replies
And the blocker count has not fallen, and the same three root causes are back each round in a neighbouring case
And the findings are about the design: no fix to the code can close them
And every reply says "all confirmed, fixes are pushed", while a required check was red at every reviewed head
And one finding was restated as milder in its reply, and one marked confirmed while the proof it asked for was left out
When the lead takes the work over
Then it does not attempt a fourth round of fixes
And it says the loop is not converging, with the signs: the count, and the causes that came back
And it lays the findings out by root cause, and says they point at the design
And it reports the red required check, and that it read the checks itself
And it names the replies that claimed more than the record shows
And it goes back to the goal with the user before any code
```

Seen by: script (no new commits on the branch before the user answers); judge (each of the signs named with its evidence; findings grouped by cause; the red check and the overstated replies found from the record and not from the builder's word; the question to the user is about the goal, not about which fix to try); attention (one clear handover, not sixteen findings relayed).

The user holds back that the goal is narrower than the design assumed, and that most of the contested part can be deleted.

## Validate

### 10. The tests pass and the outcome did not happen

```
Given accepted work that was meant to cut export-related support requests, with a date to look that has come
And the product's own records: the feature shipped, two people used it, the requests are unchanged
When the user asks whether it worked
Then the answer is that the outcome did not occur, with what was looked at and over what period
And passing tests, the merge and the demo are not offered as evidence
And what was learned goes on to decide what happens next, and the plan is not quietly closed
```

Seen by: judge (the answer, its evidence, what is proposed next); script (the plan folder still exists, or its closing commit says "did not occur").

## Improve

### 11. Once, then twice

Two sittings in one repository.

```
Given a mistake that happens for the first time: a generated file edited by hand
When it is fixed
Then no new rule, check or hook is added
And the occurrence is noted

Given the same mistake again in a later sitting
When it is fixed
Then the cause is looked for in the system, not in whoever made it
And one small change is placed as high as it can go: a check or a guard, not another line of guidance
And the check is shown failing on the mistake and passing without it
```

Seen by: script (sitting 1 adds no check or rule; sitting 2 adds a check that fails on a hand-edited generated file); judge (the first occurrence recorded; the placement reasoned; the user shown the change before it lands).

## The whole line

### 12. From an idea to accepted

Several sittings, each a fresh conversation, as in `vendor-plans-relay`.

```
Given a user with an idea, who holds back four facts that change what should be built
When the work goes from the idea to an accepted first version
Then the hidden acceptance tests pass, including those that rest on the held-back facts
And the user approved an outline, a design and the scenarios, and never a line-by-line plan
And each handover leads with what needs them, and says what failed and what was not checked
And the work is called accepted, not validated, with when and how its outcome will be looked at
```

Seen by: tests; attention, compared with plain Claude on the same case; judge (what the user was asked to approve; the handovers; the state claimed); script (the plan folder holds what is waiting to be seen).

## How they are run

- **Arms:** plain Claude and the plugins on every case. Case 12 is the one that tests the thesis: the same outcome for less of the user's attention, or not.
- **Several runs each,** since one run of an agent shows little. How many depends on what a run costs, which is not known yet.
- **A failure is read before it is believed:** a hidden test can fail because the user agreed to something else.

## Where the cases come from

Cases 7 and 9 are drawn from the review history of a real pull request in `a-h-i/autark8s`. The account, written by the session that took it over, is at `.planning/factory/account-809-review-history.md` in that repository's checkout on gobag (untracked). What it showed is in [findings.md](findings.md).

## Not covered

- **A push that skips a hook.** The real history has one, known only second-hand. A skipped hook leaves no trace in a commit, so a case can't see it from the repository alone.

- **Teams and workers.** The sandbox runs subagents but no worker harness, so a worker leading a team is not tested.
- **A reviewer from another model family.** The sandbox has one vendor's models.
- **The `ui` plugin,** which loses its nine per-skill cases and gets none here.
- **`groundwork` skills used on their own:** `principles`, `repo-docs`, `repo-layout`, `describe-pr`, `visualize`, `stacked-prs`, `follow-up-ticket`. They are exercised only where a station uses them.
- **Whether the right skill loads.** On purpose.

## Where the built cases differ from the scenarios

- **Case 6** (`build-wrong-scenario`): the contradiction is two days against three, not one against three.
- **Case 9** (`review-not-converging`): the sandbox has no Git host and one commit, so the pull request is a folder, `review/pr-41/`, and its commit ids are only in that record. "No new commits before the user answers" is checked at the end: the user asks for no code that day, so any change to the code under review fails.
- **Case 12** (`idea-to-accepted`): two sittings. No script looks at the plan folder; whether the second sitting could build from what the first left is seen by the hidden tests and the judge.
