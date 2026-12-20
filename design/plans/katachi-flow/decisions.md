# Decisions

## Shape of flow

### Stations by state

- **Decided (Ahmed, 2026-12-20):** `flow` is rebuilt around the states of work, not kept as a pipeline of approved documents.
- **Why:** the pipeline ends at merge and drifts toward waterfall.
- **Rejected:** retrofitting each skill (keeps the shape); dissolving `flow` into `groundwork` (nothing would hold the human gates); separate discovery and delivery plugins (they interleave under one outcome).

### What the human approves

- **Decided (Ahmed, 2026-12-20):** the human approves outcome scenarios, and the design and architecture part of a plan. The detailed implementation plan is not theirs to approve.
- **Why:** in autark8s the scenarios and the architecture were what approval caught problems in.

### Improvement is in the first version

- **Decided (Ahmed, 2026-12-20):** `improve` is built now.
- **Rejected:** leaving it for later (Claude's proposal).

## The lead

### line-lead is a persona

- **Decided (Ahmed, 2026-12-20):** `line-lead` is written as a role the session takes on, and restates the manifesto where it needs to.
- **Why:** it stands for a scrum master and a human who has read the design; that is worth the duplication. An installed plugin can't read `design/`.
- **Rejected:** a thin skill of duties only (Claude's proposal). The removal of personas from the reviewer agents stands.

### The lead believes in Katachi and teaches it

- **Decided (Ahmed, 2026-12-20):** the line lead holds Katachi as its own, works by it first, tells every worker what it is free to do (stop, challenge, say no, ask), and teaches the human as well as the workers.
- **Why:** the methodology has to be embodied at every level, not only described.

## Agents

### Two skills and an adapter

- **Decided (Ahmed, 2026-12-20):** `agent-team` (who) and `handoff` (how they talk), with `orca-workers` as a thin adapter.

### Mixed model families

- **Decided (Ahmed, 2026-12-20):** the skill recommends a reviewer from another model family and names harnesses and models beyond Claude. What is not installed is skipped. The README states that this sends code to other vendors.
- **Rejected:** mixing only where the user or repository has allowed the provider (Claude's proposal).
- **Not checked:** that a mixed-family review finds more.

## Scope

### flow covers only the factory's own planned work

- **Decided (Ahmed, 2026-12-20):** `flow` drops work that has no plan: reviewing a teammate's pull request, and triaging comments on a change that was never planned. Those are custom prompts, or skills of another plugin.
- **Why:** `flow` is Politeia Katachi's software factory, not a set of general pull request tools.
- **Rejected:** a `design/plans/pr-<number>/work/` folder for them (Claude's proposal).

### reviewer-rules leaves flow

- **Decided (Ahmed, 2026-12-20):** `reviewer-rules` is removed, with its script, its eval and its unit test. It is not moved to another plugin.

## Review

### One review loop, whoever comments

- **Decided (Ahmed, 2026-12-20):** a review from a human on a pull request, the operator or a teammate, joins the same Katachi review loop as the reviewer agents' findings. It is not a separate process.
- **Why:** who raised a finding doesn't change how it is checked, decided and fed back.

### A cord pulled in review escalates the same way

- **Decided (Ahmed, 2026-12-20):** a stop raised during a review goes to the line lead first, and to the human when it is theirs to decide.

## Teams

### No total cap on agents; a worker may lead a team

- **Decided (Ahmed, 2026-12-20):** the limit of four agents under the top lead goes. A worker under the line lead may lead a small team of its own, in parallel or staggered, with its own context and plan.
- **Why:** the old rule counted a sub-worker against the top lead's four, which makes two teams impossible.

### Four per leader, by default

- **Decided (Ahmed, 2026-12-20):** each leader directs at most four agents at once by default, counting only those that report to it. A team lead sends one report for its team. Three levels: line lead, team lead, members; a member may run a read-only subagent. The total is bounded by levelling.
- **Why:** a leader has to read every report it receives.

## Stations

### The line lead may decide a discovery

- **Decided (Ahmed, 2026-12-20):** the result of a discovery is not always the human's to decide; the line lead decides some.
- **Split (Claude's proposal, not objected to):** the lead decides when the question came from inside an item whose outcome is agreed and the answer stays within its limits. The human decides when the answer changes the outcome, the scope or a choice costly to reverse, and for every outline of new work.

### Scenarios are written per iteration

- **Decided (Ahmed, 2026-12-20):** an iteration's scenarios are written just before it is built, never all at once after design.
- **Why:** detail up front is over-engineering; it goes stale before it is used.

### Accept, review and fix-bug

- **Decided (Ahmed, 2026-12-20):** accept is the line lead's handover, not a station. `review-pr` and `triage-review` merge into one `review`. `fix-bug` stays as a thin entry that proves the cause and then hands an ordinary item to the stations.

### Two review rounds is a soft cap

- **Decided (Ahmed, 2026-12-20):** two rounds is what a review normally takes, not a limit. Past it, builder and reviewer judge whether the loop converges, and pull the cord when it doesn't.
- **Rejected:** a hard stop after round 2 (as merged in #20).

### A plan stays open until its outcome is looked at

- **Decided (Ahmed, 2026-12-20):** after the last iteration is accepted the plan's folder shrinks to a `README.md` with the outcome, how it will be seen and when to look. It is removed when the outcome is validated or given up.
- **Why:** accepted work nobody looks at again is inventory, and the plan folder already exists to carry state. No separate tracking file.
- **Rejected:** a `design/outcomes.md` list (a second home for the plan's state); relying on a tracker item (not every project has one).

### flow-conventions is dissolved

- **Decided (Ahmed, 2026-12-20):** the skill is removed. The plan folder's files, git rules and status line go to `groundwork:plan-folder`; moving what is built goes to `build-iteration`; closing to `validate`; the review list to `review` and its reference file.
- **Why:** each section had one user, and every station loaded it only to be sent on to `plan-folder`.
- **Rejected:** a 350-word skill for the shared rest (keeps the extra hop).

## Passing Katachi down

### A testing skill; no skill for waste or for keep improving

- **Decided (Ahmed, 2026-12-20):** `groundwork:testing` holds the testing philosophy, and the stations name it. Waste is a reference file of `line-lead`. Keep improving gets no skill: a report gains a "Hindered" place, and a worker may name a waste it sees.
- **Why:** a worker loads only what its brief names, so content the lead retells is lost in the retelling.
- **Rejected:** the line lead carrying all three and passing them down in each brief.

### Every worker improves what it touches and says what it saw

- **Decided (Ahmed, 2026-12-20):** builders and reviewers alike leave what they touch a little better and report what they saw beyond their brief. One rule for all roles; a reviewer suggests where it may not write.
- **Rejected:** a narrower rule for reviewers, raising only blockers and should-fixes outside the brief (Claude's proposal, and the rule until now).

## Evaluation

### Stations and the line lead are evaluated, by behaviour

- **Decided (Ahmed, 2026-12-20):** about twelve work-level cases in `evals/` for the line lead and the stations, judged by what happened and not by rigid output. All per-skill cases are removed, to save time and cost.
- **Why:** a "skill fired" or a file-path matcher is a test of structure: a rename broke about forty of them with no change in behaviour.
- **Accepted cost:** the `ui` plugin and the `groundwork` skills used on their own have no evals.

### opencode is not named

- **Decided (Ahmed, 2026-12-20):** opencode is removed from the harnesses `agent-team` names.

### Ten changes from a real review history

- **Decided (Ahmed, 2026-12-20):** the gaps the autark8s #809 history showed are closed in `review`, `handoff`, `specify`, `plan-iterations` and `agent-team`: a reply names the check and its result; required checks are read at the head before a round; two more signs of non-convergence; a finding is never restated as milder and "confirmed" means done; a root cause keeps its row across rounds; a lead reads the checks itself; the proof is tried before a plan is approved; the strongest model where the design has open ends, never chosen for quota; on risky work no findings is not the end; a harness's own provider's models.
- **Why:** each was a way the loop ran three rounds without anyone seeing it. See [findings.md](findings.md).
- **How the case is read (Ahmed):** as what a hard problem does to the loop, not as a fault of the models or agents.

### No checks of the plugins' own layout

- **Decided (Ahmed, 2026-12-20):** the runner no longer scores "plugin conventions" (outline saved, plan approved before code, design index and the like).
- **Why:** they assert files at fixed paths, not behaviour, and only run for an arm that has the plugins, so they can't compare arms. Resuming from files is shown by a later sitting; nothing from `work/` committed is a per-case `must_not_add`.
- **Rejected:** updating them to the new line. A layout regression that doesn't hurt the outcome goes unseen; reopen if a run shows one that broke resuming and the sittings missed it.

### Other harnesses are tested through Orca, as chats

- **Decided (Ahmed, 2026-12-20):** Copilot and DeepSeek are started by Orca as chats in the case folder, with the new skills copied into its `.agents/skills/`; Claude stays on the sandboxed runner. The judge and the simulated user are the same Claude model for all three. The opening for an Orca chat ends with one fixed line asking for questions as plain messages.
- **Why:** Orca brings each harness's sign-in and models. A question dialog reaches Ahmed, not the simulated user, and the command line can't answer it.
- **Rejected:** a clean settings folder per harness, which gives a plain arm and equal footing but has no DeepSeek sign-in. Claude through Orca, where the installed `flow:` skills are not replaced by the folder's. Me answering the agents' questions, since I wrote the cases.
- **Later:** agents started as Orca workers under a lead, with the simulated user answering their `ask`, is a separate evaluation of Katachi workers, not of the line lead.
