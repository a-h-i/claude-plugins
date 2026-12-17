---
name: groundwork-router
description: Use when deciding which groundwork skill or agent covers a kind of design, review, subagent or pull request work, whether to apply the A Philosophy of Software Design or the Clean Code lens, whether the two reviewers agree on a topic (function length, names, comments), or which agent preloads which skill.
---

# Groundwork router

Route from the kind of work to the skill and the agent type that cover it. A skill's own
description says what it holds; this file holds the routing the descriptions can't. One kind of
work can need several rows.

| Kind of work | Skill | Agent type |
| :- | :- | :- |
| judge or shape a design, a split or merge, an abstraction or layer, for complexity | `groundwork:principles` | `groundwork:aposd-engineer` |
| judge or write code by Clean Code rules: names, function shape, SOLID, YAGNI, DRY vs WET | `groundwork:principles` | `groundwork:clean-code-engineer` |
| decide between yourself, a subagent and an Orca worker, and how many at once; brief, name or resume subagents; set their models; ask for an independent or adversarial read | `groundwork:subagent-team` | none |
| work as a subagent: arguing, what to raise outside the brief, the report and findings format | `groundwork:subagent-report` | both agents preload it |
| start, nest or clean up Orca workers | `groundwork:orca-workers` | none |
| write, plan or review a feature's code: complexity limits, shared helpers, validation, metric labels, log levels | `groundwork:code-conventions` | none |
| a pull request description from commits or a PR | `groundwork:describe-pr` | none |
| split a large pull request; plan, create, restack or merge stacked ones | `groundwork:stacked-prs` | none |
| keep a long piece of work's decisions, questions, progress and findings in files; resume it | `groundwork:session-state` | none |
| turn a problem found along the way into a follow-up ticket | `groundwork:follow-up-ticket` | none |
| explain a flow, pipeline, layered architecture or interacting components as a picture | `groundwork:visualize` | none |

Both agents preload `groundwork:principles` and `groundwork:subagent-report`, so a spawn prompt never repeats them. A skill with no
agent is loaded by name in the spawn prompt.

## A Philosophy of Software Design and Clean Code

- **Where logic lives, module boundaries, interface depth, error handling, what to hide:** the
  APoSD lens (`groundwork:aposd-engineer`).
- **Duplication, speculative code:** the Clean Code lens (`groundwork:clean-code-engineer`).
- **Names, function length and shape, comments (and small classes against depth), test-first,
  how to report an error callers must handle:** the two lenses give opposite answers. Set them
  against each other: run both independently, then give each the other's reading for one
  rebuttal (concede or hold each point, with the evidence). Present what is still contested as
  both readings with the cost of each, with no verdict between them; the user picks.
- **Any other topic where they disagree:** the same.
