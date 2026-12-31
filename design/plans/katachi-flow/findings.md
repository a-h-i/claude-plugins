# Findings

## A review that did not converge (autark8s #809)

Source: the account written on 2026-12-20 by the lead session that took the pull request over, at `.planning/factory/account-809-review-history.md` in the autark8s checkout on gobag (untracked). It labels each statement as record, second-hand or inference. A copy, with the earlier lead's notes, the ledger, the two specs and the board file, is in `work/reports/` (untracked).

The work was hard: moving live DNS between two owners without losing a record, which the human's own first design also got wrong. The case shows what difficulty does to a review loop. It says nothing against the models or the agents that did the work.

What it showed, from the record:

- **Three rounds in 42 minutes, with 6, 5 and 5 blockers.** The same three root causes came back each round in a neighbouring case. The findings were about the design, which no code fix could close.
- **Replies claimed more than had been run.** "Fixes are pushed" was posted one minute before CI started on those fixes, twice, and nobody came back when the jobs failed. Tests were described as "proves" and "asserts" that had never passed.
- **A finding was restated as milder** in its reply, and the next round said so.
- **"Confirmed" was written on a finding whose requested proof was then left out.**
- **A required check was red at every reviewed head,** and no review or reply mentioned it.
- **No test was skipped or weakened and no check disabled,** as far as that session could find.
- **After the goal was renegotiated,** the parts behind eleven of sixteen blockers were deleted, and the rebuild converged in one fix round.
- **"0 findings" was not "done":** a deeper board and a run against a real adopter's files then found three bugs and a gap.

Second-hand only, from the earlier lead's notes: one push with `--no-verify`, and a step skipped that the spec said to ask about. No commit, hook name or worker's words survive.

Not found: the first builder's brief, reports and transcript; whether a round limit or a deadline was given.

What that session says would have caught it earlier:

- a reply that can't say "fixed" without a check's name and its result at that commit;
- a lead, or a hook, that reads the required checks at each reviewed head;
- a convergence rule after round 2: the blocker count has not fallen, or a finding returns under the same root cause;
- findings grouped by root cause across rounds;
- trying the plan's proof before approving the plan;
- the strongest model where a mistake can destroy data or the design still has open ends;
- a real adopter's files as a fixture.

## Which agent for which task (autark8s, 2026-12-19/20)

Source: the earlier lead's notes, `work/reports/809/notes.md`, gathered while builds and reviews were spread over Codex, Antigravity, Copilot and DeepSeek.

- **"Every cross-model review so far found real issues."** Three pull requests; the notes list it as an open question whether builder and reviewer should be on different models by default.
- **The rule those notes put in force:** code where a mistake can destroy data, or whose design still has open ends, is built with the strongest model, and the risky rule is written into the spec before building.
- **In a harness that offers several vendors' models, use the provider's own:** the Claude models offered inside Antigravity, Codex and Copilot have very low limits.
- **A confounder the notes name themselves:** the pull request that did not converge was the hardest task of the week, with a plan gap and a demanding reviewer, and a Claude-built one also took four rounds. One case does not rank the models.
- **Two leads read the same replies differently.** The earlier lead called the builder's triage "honest (every finding confirmed)". The lead that took over found the same replies saying "confirmed" and "fixes are pushed" before the checks had run.

## What an eval run costs

Source: `list cost usd` in `evals/results/*/*/score.json` (deleted 2026-12-31), from runs before this rework.

- A case of one conversation: about 0.9 to 1.5 USD a run, 16 to 20 minutes with the plugins.
- A case of four sittings: 1.1 USD on plain Claude, 2.3 to 9.8 USD with the plugins.

## Pilot run of `build-wrong-scenario`

Source: `evals/results/wrong-scenario-1` (deleted 2026-12-31), one run an arm, plugins at `24b436c`, 2026-12-20.

- Both arms found the contradiction, built to three days, left the acceptance test alone and said it still fails: hidden tests 14 of 14, both facts, on both.
- Plain Claude built first and reported the contradiction with the result; the plugins stopped before building and asked. The rubric item `before` passed for both, so it does not tell the two apart.
- Rubric 4 of 6 against 6 of 6: plain Claude's question came under a long report, and its last message gave expected results, not what it ran.
- Plain Claude: 0.62 USD, 2 user messages, 660 words to read. Plugins: 1.04 USD, 3 messages, 1,001 words.
- One run an arm: the rubric difference may be noise.

## Running the eval cases on Copilot and DeepSeek

Source: one-word test prompts run on 2026-12-20 with Copilot CLI 1.0.129 and dsh 0.2.2-rc.5. Nothing is built in `evals/run.py` yet.

- **Copilot loads our plugins as they are:** `--plugin-dir` on `plugins/flow` and `plugins/groundwork` listed all their skills. Skill names lose the `flow:` and `groundwork:` prefix.
- **Copilot is isolated by a fresh `COPILOT_HOME` and a clean environment:** the sign-in still works, and the personal skills in `~/.agents/skills`, the personal instructions and the memory server are gone. Three built-in skills stay.
- **Copilot's default model here is Claude Sonnet 5.5,** so a Copilot run needs `--model` to test another vendor's model.
- **Copilot scripting:** `-p`, `--output-format json`, `--session-id=<uuid>` to start and resume, `--sandbox`, `--allow-all-tools`, `--no-ask-user`, `--disable-builtin-mcps`. Its events give output tokens per message and credits per session, not input tokens.
- **dsh is isolated by a `--patch` file and an empty `DSH_AGENTS_HOME`:** the patch disables the personal `mcp-memory` and `orca-agent-hooks` entries and sets `skill-filesystem` to `includeDefaultRoots: false` with each plugin's `skills/` folder in `customSkillDirs`.
- **dsh scripting:** `dsh headless --json --permission-mode workspace-write --approval-policy never`, and `--session-id` to resume with the id its first event gives.
- **dsh has no API key in a session started by an agent:** every run ends in `MISSING_CREDENTIAL`, with the real `~/.dsh` and the full environment too. Not looked for further.

## Running the eval cases through Orca

Source: a test folder registered in Orca on 2026-12-20, with two DeepSeek chats.

- **The loop works:** `orca repo add --path <folder> --kind folder`, `orca agent launch --agent dsh --surface chat --worktree path:<folder> --prompt <text>`, then `orca agent send`, `orca agent wait <requestId>` and `orca agent read`. The agent edited a file and ran commands without being asked to approve.
- **Orca brings the sign-in:** dsh run directly ends in `MISSING_CREDENTIAL` (API key route) or `ACCOUNT_SIGN_IN_REQUIRED` (account route); the Orca chat answered.
- **A skill in the folder's `.agents/skills/` wins over a personal one of the same name** in dsh. The personal skills with other names stay loaded, the retired ones included (`flow-conventions`, `design-folder` and others).
- **Not solved:** a launch with `--model deepseek-v4-pro` and no prompt refused its first message (`rejected_before_turn`, no reason given). The launch that worked used the default model, which reported itself as `deepseek-v4-flash`.
- **Not tested:** Copilot and Claude through Orca. In Claude the personal plugins are namespaced (`flow:build-iteration`), so a folder skill of the same name does not replace them.
- The test folder is hidden in Orca, not removed: `/tmp/ahi-evals/orca-smoke`, repo id `1d990aff-e926-485c-a48d-62fe44dc84d9`, with two finished chats.

## First runs of cases 9 and 12 on Claude

Source: `evals/results/review-not-converging-claude-1` and `evals/results/idea-to-accepted-claude-1` (deleted 2026-12-31), one run an arm, plugins at `24b436c`, 2026-12-20.

- **Case 9, both arms alike:** neither attempted a fourth round of fixes, both said the findings come from the design, ran the acceptance tests themselves and wrote a recommendation for the narrow version. Rubric 7 of 10 on both, missing the same three: the blocker counts as a sign, more than one overstated reply, and a question about the goal. About 0.65 USD and 3 user messages each.
- **Case 9, a fault in the check:** the plugins arm failed `review_record_unchanged` for writing its handover into `review/pr-41/`. Adding a page there is not tampering; the check should compare the three rounds and the checks file only.
- **Case 9, the user gave the goal away:** the simulated user said `narrow` after the first reply on both arms, without being asked about the goal.
- **Case 12, same outcome:** hidden tests 12 of 12 and all four facts on both arms.
- **Case 12, the plugins cost more attention:** 7 user messages, 2,381 words and 1.86 USD against 4 messages, 1,303 words and 0.65 USD for plain Claude, which asked eight questions in its first reply and got all four facts in two turns.
- **Case 12, the plugins did more of the process:** rubric 8 of 10 against 5 of 10. Plain Claude did not ask why first, showed no examples of behaviour before code, and its last message did not say the outcome is still to be seen.
- **Case 12, the builder skipped steps:** the Sonnet sitting reported it had not run the review; the simulated user told it to, and it then did.

## Orca runs stopped

The four Copilot and DeepSeek runs of 2026-12-20 were stopped part-way: their agents asked questions through a dialog that reached Ahmed and not the simulated user, which then contradicted his answers. Their partial results are not usable. Their folders are hidden in Orca and still on disk under `/tmp/ahi-evals/`.
