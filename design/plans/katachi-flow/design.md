# Design

Status: draft

`flow` becomes the stations a piece of work passes through on its way to validated. `groundwork` holds what every station uses.

## Order

1. `flow:line-lead` — the session the human talks to: intake, the queue, pull, levelling, stop-the-line, the handover. Drafted.
2. `groundwork:agent-team` — who does the work: script, subagent, worker or human; how many; which model; who reviews whom. Replaces `subagent-team`. Drafted.
3. `groundwork:handoff` — the brief going out, the report coming back, how a finding is argued. Replaces `subagent-report` and the briefing parts of `subagent-team` and `orca-workers`. Drafted.
4. `groundwork:orca-workers` — cut down to how to do both in Orca. Done.
5. `flow:discover` — replaces `shape-idea`: ideas, spikes and open questions, no approvals; ends in an outline, an answer or a no.
6. `flow:specify` — new: outcome scenarios and the choices costly to reverse, which the human approves.
7. `flow:plan-iterations` — the human approves the design and architecture; the detailed plan is the worker's own file.
8. `flow:build-iteration` — ends at verified, with a live proof where the change can be run.
9. The review loop — one loop for a planned change, with rounds, an end and feedback. Findings enter it from reviewer agents, bots and humans (the operator or a teammate) alike. A stop raised in it goes to the line lead, then to the human when it is theirs. `review-pr` and `triage-review` become its two entry points, or one skill. Only for work with a plan: the no-plan path, `design/work/review/` and the three evals built on it (`review-pr-list`, `triage-review-no-edit`, `triage-review-inline`) go or are rebuilt on a planned change.
10. `flow:improve` — new: moves a failure that came back up the mistake-proofing ladder.
11. Validation — the outline records how the outcome will be seen; closing the plan asks for the answer.

`line-lead` names today's skills in its intake table. Each row changes when its station lands.

## Agent models

- A reviewer comes from a different model family than the author, when the environment has one.
- The skill names roles; a dated reference file names the models and harnesses (Claude, Codex, Antigravity, DeepSeek, Copilot) and how to detect what is installed.
- A harness or model that is not installed is skipped.
- The marketplace README says plainly that mixing vendors sends code to each of them.
