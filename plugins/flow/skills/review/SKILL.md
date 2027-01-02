---
name: review
description: Use when a built iteration's change needs its review, when review comments arrive on its pull request from a reviewer agent, a bot or a person (the operator or a teammate), or when asked to review, triage or answer the review of planned work. In one loop it settles the intent, reviews in rounds, verifies every finding in the code, decides, fixes, and feeds back what keeps coming up. The reviewer never edits code.
argument-hint: "[PR number or URL, or the plan and iteration]"
---

# Review

The user's own rules come first, then the repository's, then the prompt, then this plugin.

| | |
|---|---|
| Pulled by | a verified change, or a comment on its pull request |
| Takes in | the change, its approved scenarios, the plan, and every finding raised, whoever raised it |
| Hands on | a change whose findings are settled, with what is still open, ready for the human to accept |
| Done when | the required readings leave only NOTEs |
| Stops the line | a finding changes a decision, the scope, a contract or a scenario; the rounds are not converging |

Author and reviewer are building the same thing. A review looks for what would make the outcome fail, never for a number of findings: "no findings", with what was checked, is a full result.

Load `groundwork:plan-folder` (the plan folder), `groundwork:handoff` (findings and reports), `groundwork:testing` (how the tests are judged) and `groundwork:code-conventions` (judged as the repository's rules).

## Who is in it

- **The builder** is the branch's only author. It triages, fixes and replies.
- **The review worker** independently checks correctness. It comes fresh to the work, from another model family than the builder where installed (`groundwork:agent-team`). It never edits code, pushes or changes labels.
- **A person or a bot** who comments on the pull request is in the same loop: their comment is a finding like any other.
- **The lead** reads the design personally, relays between builder and reviewer and answers stops first. The human decides what is theirs.

## 1. Intent, before judging

Most logic bugs are code that does exactly what it says, which is not what was wanted.

**The reviewer reads** the full changed files and one hop of callers and callees.

**Say what it does,** in two to four plain sentences, then as a map of behaviours:

> **N. When `<trigger or condition>`, the system `<does what>`.** *Implemented by:* `a()`, `b()` · *Touches:* `<writes, state change, external call, or nothing>`

**Find the intent of each behaviour,** in this order: the iteration's approved scenarios, `outline.md`, `design.md`, `decisions.md`, the builder's plan, the `design/` and `docs/` pages of the parts touched. The pull request's body and the tracker item are claims to check, not authorities.

Tag each behaviour `sound`, `concern` (matches, with a risk), `mismatch` (contradicts what was wanted) or `gap` (no source records its intent). A gap is a finding, "intent not recorded", for whoever can answer it.

## 2. A round

**Read the required checks at the head first,** yourself, not from a report. A red one is settled before the round: reviewing a head whose required check fails is wasted review, and a red check nobody mentions is itself a finding.

**Classify the blast radius first:** a migration that can't be undone, async work, authorization, data crossing a tenant or trust boundary, money or scoring math. That only ever adds scrutiny.

**A tiny change or small bug fix without a design change needs only the correctness read.** Otherwise the two reads run side by side. The lead posts only after the reviewer has posted, so the reviewer forms an independent view.

**The lead traces the changed flow** against the agreed design and neighbouring code (`groundwork:principles`). Read the interfaces and risky parts. What now depends on what? Where else is the same decision made? What would have to change together? A design finding can block a green change on the evidence `groundwork:handoff` requires.

**The reviewer checks the implementation against the intent** and may raise design findings too.

- **The scenarios are the approved ones,** unchanged, and pass for the right reason.
- **Correctness, security, edge cases.**
- **The tests,** by `groundwork:testing`: would each fail if the behaviour broke, is anything tested that isn't ours, was a check weakened, and is the live run there. A missing proof is a finding.
- **The repository's own rules and reviewers** for the paths the change touches, and the router of any installed plugin for its stack.
- **What was built is described** in `design/` and `docs/` as built, and cut from the plan.
- **The builder's deviations,** judged, not trusted.
- **What could be left a little better:** a small improvement to what the change touches is suggested as a NOTE, and what the reviewer saw beyond the change is said, for the queue and not for this pull request.
- **What the change could do without:** a guard another already gives, an option nobody asked for, a rule or a test that holds nothing. A removal is a finding like any other.

Every finding is checked in the code before it is kept.

**A finding whose fix adds something says what it costs.** A reviewer does not pay for a guard it asks for, so left alone review only ever adds. For a new check, confirmation, flag, rule, test or page, the finding names:

- the risk by what it would do here, not by its kind: "an operator could erase the wrong host by mistake", not "this erases data";
- what already covers it, read in the code and in `decisions.md`. When that is enough, there is no finding;
- what the addition costs whoever uses the thing or changes it next.

**Every round is posted on the pull request, always,** as the record, also when it is reported to the builder, the line lead or anyone else, and also when it found nothing. It is one review (`COMMENT`, as GitHub refuses an approval or a change request from the author's own account): a comment per finding at its `file:line`, opening with its grade and source, then what is wrong, a failure scenario and the smallest fix. The review's body holds the verdict, a count by grade, the commit reviewed and what was checked. A finding with no line in the diff goes in the body.

- **It is posted before anyone triages it,** in the reviewer's own words. Where the reviewer can't post, whoever started it posts its report unchanged.
- **This holds for every review of the change:** the single reviewer of a tiny one, a second read, a reading of the design.
- **One exception:** in a public repository, a vulnerability in code already released goes to the line lead privately, and the review says only that a finding was withheld.

## 3. Every finding, whoever raised it

The builder does this for the lead's and reviewer's findings and every comment from a person or bot.

- **Collect:** split comments into findings and grade each (BLOCKER, SHOULD-FIX, NOTE). Findings with one root cause or one fix are one item. Drop only feedback with no request, or a concern visibly fixed at the head, and say which.
- **Verify at the head:** name the premises the claim rests on and settle each from the code or by running it. **CONFIRMED**, **REFUTED**, or **UNCERTAIN** with the premise nobody could check and what would settle it.
- **Judge it against the scenarios, the design and the decisions,** not the code alone. A finding that contradicts one names the line.
- **Weigh what it adds against what it costs.** A guard on a risk that is already covered is answered with what covers it, not built. A finding that reopens a recorded decision is answered with the decision's line, and goes to the human only with a fact the decision did not have.
- **Write it in the review list** before acting: one row per root cause, with every thread that raised it. A cause that returns in a later round goes on its existing row, never a new one, so a cause back for the third time is seen. One list per pull request, kept in one comment on it and edited each round; its format is in `references/review-list.md`.

## 4. Decide

- **The lead judges design findings** whoever raised them. Settle differences as in `groundwork:agent-team`. The builder decides other fixes within the plan and gives evidence for any refusal.
- **A "why?" gets an answer,** not a change.
- **A finding that changes a decision, the scope, a contract or a scenario stops the line:** it goes to the line lead, and to the human when it is theirs. Its thread stays open until the answer.
- **A separable problem** becomes a follow-up (`groundwork:ticket`), never part of this change.

## 5. Fix and reply

- **Build and verify fixes** as `flow:build-iteration` says under “Review, and changes”.
- **Reply on each thread once its commit is pushed and the check that shows the fix has run,** with: the commit, the test or job, and its result at that commit. "Fixed", "proves" and "passes" are never written ahead of the run. When a check fails after a reply, say so on the thread.
- **A reply never makes a finding milder than it was.** Answer the finding as raised; where you think it is smaller, say so as a disagreement, with the evidence.
- **"Confirmed" means what the finding asked for was done.** Where part was left out, the reply says which part and why, and the thread stays open.
- A refused request cites the evidence. A reply to a person that refuses what they asked goes through the line lead first.
- Bring each decision into `decisions.md` in the commit of its change.

## 6. Rounds, and the end

1. Round 1: the whole change.
2. Each later round: only the fixes and the code they touched; earlier threads are resolved or answered.

**The loop ends when the readings required in step 2 leave only NOTEs.** The builder reports what is still open and the reviewer is released.

**On risky work, one reviewer finding nothing is not the end.** It says how far that reviewer could see, not that the change is right. A second read follows, from another model family where one is installed, and a run against real data or a real user's files where there are any.

**Two rounds is what a change normally needs; it is not a limit.** After the second, the builder and the reviewer each judge whether the loop is converging:

- **Converging:** fewer and smaller findings each round, each fix closing its thread. Go on.
- **Not converging:** the count of blockers has not fallen, the same root cause is back in a neighbouring case, the same finding is back in other words, a fix opens as many findings as it closes, each round asks for one more guard on a risk the last round already guarded, fixes arrive faster than the findings could have been understood, the two readings are no closer than a round ago, or the findings have moved from the change to the design. Pull the cord: no fix to the code closes a finding about the design.

Either may pull it, at any round, and says which sign it saw. The line lead answers first: a contested finding gets both readings side by side, a design problem goes back to the design, a change too large to converge is split. What is the human's goes to them.

A person's review that arrives later opens a round for their findings; they are never left unanswered because earlier rounds are over.

## 7. Feed back

- **A kind of finding seen before,** in an earlier round or an earlier iteration, is no longer only a comment: raise it to the line lead for `flow:improve`, with both occurrences.
- **A finding that came from a thin brief, a missing scenario or an unclear page** says so, so the cause is fixed and not only the code.
- **What the review confirmed sound** is written in the list, so it isn't reviewed twice.

## 8. Ready for the human

The line lead hands over, for acceptance:

```
What it does: <one or two plain sentences>
Scenarios: <each, passing | not, and what was run live>
Choices made: <each, with the alternative turned down>
Worth your own look: <one to three parts, each with the reason; the critical paths to read in the code>
Still open: <findings not settled, with both readings>
Not checked: <what nothing verified>
```
