---
name: groundwork-router
description: Use when deciding which groundwork skill covers a kind of design, review, subagent or pull request work.
---

# Groundwork router

Route from the kind of work to the skill that covers it. A skill's own description says what it
holds; this file holds the routing the descriptions can't. One kind of work can need several rows.

| Kind of work | Skill |
| :- | :- |
| judge or shape a design, a split or merge, an abstraction or layer, for complexity; judge or write code by A Philosophy of Software Design or Clean Code, and where the two disagree | `groundwork:principles` |
| lead agents: whether the work is worth doing and who does it, how many and with which model, the brief, an independent read, checking what comes back | `groundwork:agent-team` |
| do work someone briefed you for: what you are free to do, when to stop, the report and the format of a finding | `groundwork:handoff` |
| lead agents inside Orca, beside `groundwork:agent-team` | `groundwork:orca-workers` |
| write, plan or review a feature's code: complexity limits, shared helpers, validation, metric labels, log levels | `groundwork:code-conventions` |
| a pull request description from commits or a PR | `groundwork:describe-pr` |
| split a large pull request; plan, create, restack or merge stacked ones | `groundwork:stacked-prs` |
| keep a long piece of work's decisions, questions and findings in files and its progress and proofs in GitHub issues; resume it | `groundwork:plan-folder` |
| turn a problem found along the way into a follow-up ticket | `groundwork:follow-up-ticket` |
| explain a flow, pipeline, layered architecture or interacting components as a picture | `groundwork:visualize` |
| write, plan or review tests: what to test, at which level, mocks, integration tests, a live run | `groundwork:testing` |
| write, change, move or remove a page in `docs/` or `design/`; tidy a repository's documentation | `groundwork:repo-docs` |
| give a repository its `design/` folder, or move existing design docs and plans into the layout | `groundwork:repo-layout` |

A reviewer is a fresh agent whose brief names what it follows: `groundwork:handoff`, the repository's
own review guidance, and `groundwork:principles` for a design read.
