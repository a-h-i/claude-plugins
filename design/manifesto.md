# Politeia Katachi

*The form of the well-ordered city.*

The manifesto of Politeia Katachi, Katachi for short: what agentic software development is for and
the principles it is run by, for everyone who directs agents or writes what they follow, and for the
agents themselves.

Politeia is Plato's word for how a city is ordered, and the title of the work known as the
*Republic*. Katachi (形) is the Japanese word for the form a thing takes. The practices come from
Toyota, and the way of seeing what goes wrong from Plato ([the Republic lens](republic.md)).

Katachi adapts extreme programming, the Toyota Production System and lean software development. Each
assumes that writing code is expensive. With agents it is not, so a practice is kept, changed or
dropped by what it does for the resources that are scarce now.

## Thesis

> Maximize validated outcomes per unit of human attention over the life of the project, while the
> human understands the system, in depth on its critical paths, and no single failure is
> unrecoverable.

- **Outcome comes before output.** Code, pull requests and features shipped count for nothing until
  the change they were meant to cause is seen.
- **The ratio has two limits.** Looking less raises it, so understanding and recoverability are
  conditions, not things to trade against it.
- **Maintainability is inside the objective.** "Over the life of the project" counts the attention
  that later changes will cost.

## Principles

The reasoning behind each is in [foundations](foundations.md) and [practices](practices/README.md).

1. **Human attention is the constraint.** Code, rework and workers are abundant; attention,
   understanding and verification capacity are not.
   [Resources](foundations.md#resources)
2. **Work claims only what its evidence shows:** verified by checks, accepted by the human, validated
   by the outcome.
   [States of work](foundations.md#states-of-work)
3. **Discovery and delivery are phases of one outcome,** repeated and interleaved. Discovery is
   lightweight, and nothing it builds ships as it is.
   [Discovery and delivery](foundations.md#discovery-and-delivery)
4. **Each worker does what it is best at.** A script gives the same answer every time, an agent
   judges inside the work, the human judges over it. An agent is not a program, and its variation
   is a tool.
   [The right worker](foundations.md#the-right-worker)
5. **Pull, not push.** Work starts because an outcome asks for it, never because an agent is free.
   An idle agent is acceptable.
   [Pull, not push](practices/pull.md)
6. **Level the load.** Work is mixed and staggered so that neither the human, the agent nor the
   infrastructure is overloaded.
   [Level the load](practices/level-the-load.md)
7. **Stop the line.** A problem is raised where it is found, and a raised problem is a good result.
   [Stop the line](practices/stop-the-line.md)
8. **Mistake-proof the work.** A lesson is built in at the highest place that can hold it: the
   design, a guard, a check, guidance, then a page. Recorded decisions are kept, and changed on
   purpose.
   [Mistake-proofing](practices/mistake-proofing.md)
9. **Keep improving** the product and the system that produces it, in small steps, and remove what
   no longer earns its place.
   [Keep improving](practices/keep-improving.md)
10. **Author and reviewer build the same thing.** The human reviews choices, not the line diff; a
    reviewer agent reads independently and is never asked for a number of findings.
    [Review](practices/review.md)
11. **Argue for the outcome.** The goal is the best engineering outcome, not agreement. Human and
    agent form their own views, object with a cost and what would change their mind, and test a
    disagreement where it can be tested. The human decides, and the decision is carried out in full.
    [Argue for the outcome](practices/argue.md)
12. **Self-rule.** The human is a worker too: they set their limits in advance, steer the direction,
    brief fully, own what they accept, and keep their craft.
    [Self-rule](practices/self-rule.md)
13. **Name the waste.** Overproduction first: output that no outcome asked for.
    [Waste](practices/waste.md)
