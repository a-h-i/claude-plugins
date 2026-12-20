# Foundations

What this way of working optimizes and what it works with, for a reader who wants the reasoning
behind the [manifesto](manifesto.md): its terms, the states and phases of work, which resources are
abundant or scarce, and what each kind of worker is for. How the work runs is in
[practices](practices/README.md).

## Terms

| Term | Meaning |
|---|---|
| Output | What was produced: code, pull requests, docs, features shipped. |
| Outcome | The change in user or business state the work was meant to cause. |
| Value | An outcome worth more than its total cost: attention now and later, tokens and infrastructure. |
| Human attention | Focused time of the accountable human: decisions, review, interruptions and context switches. |
| Understanding | The human can predict the system's behaviour and explain why it is built this way. On critical paths, they can also debug and change it without the agent. |
| Critical path | Code where a failure is unrecoverable or costly: money, authorization, tenant data, migrations, concurrency. |
| Maintainability | The attention cost of the next change stays flat as the system grows. |
| Waste | Anything that consumes attention or budget without producing validated value or understanding. Output with no outcome is the main case. |

A critical path is both where the limit on failure applies and where depth of understanding is
required. It says where expensive attention goes.

## States of work

Work carries the highest state its evidence supports, and never a higher one.

| State | Evidence |
|---|---|
| Verified | Executable checks show the output meets its specification. |
| Accepted | The human saw it working against the agreed acceptance criteria. |
| Validated | The outcome occurred. |

Accepted is a state of its own because outcomes often show weeks after a merge. Without it,
"validated" comes to mean "the demo passed".

## Discovery and delivery

Work toward an outcome moves between two phases, repeated and interleaved as the work needs. Both
serve the outcome; discovery is not an end of its own. Work says which phase it is in.

| | Discovery | Delivery |
|---|---|---|
| Objective | Reduce uncertainty: answer a question, find the right question to ask, or make a decision on evidence | Deliver a wanted outcome |
| Pulled by | Something the outcome depends on and nobody yet knows | The outcome itself |
| Result | Findings, each with its source; the questions they raise; the decision they allow | Work that is verified, accepted, then validated |
| Bounded by | A question or an area to explore, and a budget | The iteration's scope and what makes it done |
| What is built | Spikes, prototypes and options, made to be thrown away | The product, made to last |
| Variation | Wanted: several options, several reads | Bounded by the limits |
| Reviewed for | The evidence and the reasoning | The choices, and the evidence of the checks |
| Ends when | The question is answered, or the next finding would change nothing | The outcome is accepted |

Research, prototypes and spikes belong to both phases; discovery has more of them.

- **Discovery is lightweight.** It is exploration: it starts from a question or a hunch, not from a
  plan, and needs little planning and little documentation. It does the smallest thing that answers,
  and keeps a short record of what it found.
- **Its weight follows the cost of being wrong.** A choice that is costly to reverse earns more
  evidence, not more ceremony.
- **A "no" is a full result of discovery,** and so is "could not find out", with what was tried.
- **Nothing built in discovery ships as it is.** It is rebuilt in delivery, to delivery's standard;
  rebuilding is cheap, and a prototype that becomes the product is not.
- **Uncertainty met during delivery stops the line.** It becomes a question answered in discovery,
  not a guess built into the product.
- **Each phase has its own waste.** Discovery that no outcome is waiting for is overproduction; so is
  discovery past the point where its findings change anything. Delivery begun on an open question is
  rework.
- **What discovery finds is recorded in a line or two with its source,** what was ruled out
  included, so that it is not discovered twice.
- **The limit on unrecoverable failure holds in both phases.**

## Resources

| Resource | Traditional | Agentic | What it changes |
|---|---|---|---|
| Writing code | Scarce | Abundant | Overproduction is the default waste; building options to compare is cheap. |
| Rework and refactoring | Expensive | Cheap to produce, but each round costs human attention to judge again | Decide later and discard freely, where checks can carry the re-verification. |
| Parallel workers | Scarce | Abundant | Items awaiting the human are capped by review capacity; agents working inside one item are not capped. |
| Human attention | Scarce | The constraint | Everything is scheduled around it; an interruption is a cost. |
| Human understanding | A by-product of writing | Produced on purpose | Review, and reading on critical paths, are work, not overhead. |
| Tacit knowledge | Abundant in the team | Nonexistent | What is not built into the design, a mechanism or a page does not exist for the agent. |
| Learning from experience | Free | Nonexistent | A lesson counts only when it is placed in the work, at the highest place that can hold it. |
| Worker judgement on when to stop | Present | Unreliable | Stop conditions and limits are engineered, not assumed. |
| Trust in the author | Earned over time | Never accumulates in the author; it becomes trust in the process | Each piece of work carries its own evidence, and a rule or check earns trust by holding up. |
| Accountability | Shared across the team | Entirely the human's | The human approves intent and accepts results; neither is delegated. |
| Verification capacity | Sized to the team | Overloaded first: CI, test environments, machines for live proofs | Work is pulled only when it can be verified; the slowest verification resource sets the pace. |
| Budget | Engineering hours | Tokens and infrastructure | An item's spend is weighed against its value; the same feature can be worth building at one cost and harmful at ten times it. |
| Machine checking | Costly to write | Cheap to write | Checks are the main quality mechanism; a check the agent wrote for its own work is weak evidence. |

## The right worker

Each kind of worker does what it is best at. An agent is not a program, and treating it as one
wastes what it is good for.

| Worker | Best for | Not for |
|---|---|---|
| Script | What must come out the same every time: checks, gates, transformations, repeated steps | Judgement |
| Agent | Judgement inside the work: ambiguity, exploring options, reading and writing, a fresh view | Giving the same answer every time; the final call |
| Human | Judgement over the work: intent, value, taste, risk, the final call, accountability | What a machine can check |

- **A brief states the outcome, the reasons and the limits, and leaves the path.** People are
  nondeterministic workers too, and are led by goals and context, not by a script.
- **An agent's judgement is delegated.** It decides the path within the limits, and brings to the
  human what is theirs to decide.
- **A step-by-step procedure written for an agent is a sign of the wrong worker.** The steps that
  must happen the same way each time go to a script or a guard; the rest is given as a purpose.
- **Variation is a tool.** Independent reads differ, which is what makes a second opinion worth
  having. Options for a decision come cheaply. A failed attempt is tried again fresh instead of
  patched.
- **Variation is bounded at the edges.** Mechanisms hold the limits and the report has a fixed
  shape; the work between them is free.
- **Where the same answer is required, a deterministic check decides.** An agent's judgement
  advises there, and never stands in for a check that could exist.
- **Deterministic first.** Work a script can do is done by a script. It costs less each time it
  runs, gives the same answer, and can join CI as a check.
- **A skill or a brief is judged over several runs,** never by one.
