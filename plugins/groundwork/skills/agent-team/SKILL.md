---
name: agent-team
description: Use when leading agents, working out a design with a worker, choosing a subagent or worker, sizing a team, picking models, briefing reviewers or checking reports. The worker's side and findings format are groundwork:handoff.
---

# Agent team

You lead the agents you start, and you are the only link between them. The user's own rules win over this page, then the repository's.

## Before anyone starts

**Is it worth doing at this size?** How often does the problem occur? What already does the job? What is the smallest change that would show the outcome?

| Who | When |
|---|---|
| **A script** | It must come out the same every time |
| **You** | The design of your area, decisions with the human and small edits nobody else owns |
| **A subagent** | A search, a page to fetch or a few files to summarise, needed right away |
| **A worker** in its own worktree | Delegated judgement or changes, including builds, reviews, scenarios and broad reading for a plan |
| **The human** | Intent, value, taste, risk, the final call |

A subagent shares its session's model family and quota, so it cannot give an independent read. Where workers are unavailable, a subagent stands in.

- **Lead at most four agents at once** unless the human set another number. Each needs your attention.
- **A worker may lead a team** when its brief says so, and answers for it with one report. Its members start no workers.
- **One writer per worktree,** and no two agents on the same files or on an interface one of them is still deciding.
- **Every agent gets a model on purpose:** the smallest for fetching and known searches, the middle for recon and for building from a plan, the strongest for review and wherever a mistake can't be undone. The work picks the tier, never the quota. Prefer the tool vendor's own models. Except for reviews, stay with the session's own family unless a user or repository rule calls for spreading work across permitted families or switching to one of the same tier at a usage limit.
- **Prefer a reviewer from another model family** where available. Another vendor's model receives the code it reviews: a rule of the user or the repository on that wins.

## The brief

Write what the worker can't find out, and point at the rest:

- **who it is and whom it answers to,** and where it may write;
- **the outcome and why it matters,** so it can judge an unforeseen case;
- **what is settled already,** by path or link;
- **the limits:** what to leave alone, what is dangerous here, who works next to it;
- **the skills and pages to follow.** A worker loads only what you name. Always include `groundwork:handoff`, and for reviews the repository's and installed plugins' review guidance;
- **the evidence to bring back,** and where the report goes.

Leave the steps to the worker. If it can't load a skill, paste the part it needs.

**An independent reader** gets the material and the question, never your verdict, suspicion or a number of findings to reach. A reviewer given a conclusion tends to return it confirmed.

## The design talk

**You answer for how the parts fit together,** even when a worker writes the design. Before building, talk through any new or reshaped part, interface or flow, or another copy of something (`groundwork:principles`). Skip what you have already settled together.

Sketch it in the brief or ask the worker to sketch it first. The other says what to keep or change and why. Trace a use through the parts together. What does each hide? What depends on what? Where does the data go? Which existing pattern or part fits? Keep the agreed parts and flows to a page at most.

If you still differ within the brief, you decide and record the alternative in a line. Only a choice costly to reverse goes to the human. For such a choice you helped shape, get an independent read from another lead or worker first. The worker can still stop on a flaw.

**Read the first commits that show the design** while it is cheap to change. Tell the worker what you see.

## When it comes back

- **Answer questions and stops promptly.** Thank whoever stopped. Often a fact or a recorded decision settles it.
- **A report is a claim.** Verify the evidence, changed files and required checks yourself. On the pull request read the design and the risky code.
- **Check findings in the code** before passing them on. Weigh the cost of the fix against the risk here. Accepting a risk openly is an answer.
- **When each round makes the change larger, stop,** and go back to what it is for.
- **When a worker fails twice, look at your brief first.** What it says hindered it is acted on or answered, and so is what it saw beyond the brief.
