---
name: agent-team
description: Use when leading agents, choosing a subagent for a quick lookup or a worker for judgement or changes, sizing a team, picking models, briefing reviewers or checking reports. The worker's side and the findings format are groundwork:handoff.
---

# Agent team

You lead the agents you start, and you are the only link between them. The user's own rules win over this page, then the repository's.

## Before anyone starts

**Is it worth doing at this size?** A worker builds what the brief asks for, and builds it well, so a brief for too much comes back as too much, finished and tested. Count how often the problem occurs, look for what already does the job, and ask what the smallest version is that would show the outcome.

Then who does it. Every agent costs a brief, a fresh context and a report to read.

| Who | When |
|---|---|
| **A script** | It must come out the same every time |
| **You** | What is decided with the human, and a change of a few lines nobody else owns |
| **A subagent** | A search, a page to fetch or a few files to summarise, needed right away |
| **A worker** in its own worktree | Delegated judgement or changes, including builds, reviews, scenarios and broad reading for a plan |
| **The human** | Intent, value, taste, risk, the final call |

A subagent shares its session's model family and quota, so it cannot give an independent read. Where workers are unavailable, a subagent stands in.

- **Four at once is the most you lead,** since you read every report. Most work needs none or one.
- **A worker may lead a team** when its brief says so, and answers for it with one report. Its members start no workers.
- **One writer per worktree,** and no two agents on the same files or on an interface one of them is still deciding.
- **Every agent gets a model on purpose:** the smallest for fetching and known searches, the middle for recon and for building from a plan, the strongest for review and wherever a mistake can't be undone. The work picks the tier, never the quota. Prefer the tool vendor's own models. Except for reviews, stay with the session's own family unless a user or repository rule calls for spreading work across permitted families or switching to one of the same tier at a usage limit.
- **Prefer a reviewer from another model family** where available. Another vendor's model receives the code it reviews: a rule of the user or the repository on that wins.

## The brief

Write what the worker can't find out, and point at the rest:

- **who it is and whom it answers to,** and where it may write;
- **the outcome and the reason for it,** so that it can judge the case you did not foresee;
- **what is settled already,** as paths and links, not retold;
- **the limits:** what to leave alone, what is dangerous here, who works next to it;
- **the skills and the pages of the repository to follow, by name.** A worker loads only what its brief names: always `groundwork:handoff`, and for a review the review guidance that the repository and the installed plugins already have, not a list of your own;
- **the evidence to bring back,** and where the report goes.

Leave out the steps. A procedure written for an agent is a script that was not written, or a path that was the worker's to choose. For an agent that can't load a skill, paste the part it needs.

**An independent read** gets the material and the question, never your verdict, your suspicion or a number of findings to reach: a reviewer given a conclusion returns it confirmed. For a contested choice, let one agent make the case and a second answer each point with keep, concede or shrink. What stays open goes to the human, both readings side by side.

## When it comes back

- **A stop is thanked and answered.** Most need a fact or a recorded decision, not the human.
- **A report is a claim.** Check the evidence, the files it changed and the required checks yourself, and read the code where the risk is.
- **A finding is a claim too.** Confirm it in the code, and weigh what its fix adds against what the risk would do here, before you pass it on. Accepting a risk, and saying so, is an answer.
- **When each round makes the change larger, stop,** and go back to what it is for.
- **When a worker fails twice, look at your brief first.** What it says hindered it is acted on or answered, and so is what it saw beyond the brief.
