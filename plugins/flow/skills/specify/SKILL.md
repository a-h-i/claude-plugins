---
name: specify
description: Use when an iteration is about to be built and needs its scenarios — writing, changing or reviewing acceptance scenarios in given/when/then, turning them into acceptance tests the builder can't edit, or deciding what "done" means for one iteration — or when a builder says a scenario is wrong. The human approves the scenarios before the build.
argument-hint: "[the iteration, or the plan folder]"
---

# Specify

The user's own rules come first, then the repository's, then the prompt, then this plugin.

| | |
|---|---|
| Pulled by | an iteration that is next to be built |
| Takes in | the outline, the design, and the iteration's slice |
| Hands on | its scenarios, approved by the human, as acceptance tests the builder can't change |
| Done when | the human says yes to the scenarios |
| Stops the line | the design leaves a behaviour open; the outer interface isn't decided; two sources want different things |

What is wanted is written down by someone other than the one who builds it. Agreeing the scenarios is agreeing the outcome, at the point where changing course costs least. The human reads them in place of the line diff.

Scenarios are written for one iteration, just before it is built. The next iteration's wait until this one is accepted.

Load `groundwork:plan-folder` for the plan folder and `groundwork:testing` for what a test is and at which level a scenario runs.

## Who writes them

A specification agent: a subagent or a worker of its own, never the one that will build (`groundwork:agent-team`, `groundwork:handoff`).

- **It writes from the outline, the design and the outer interface,** never from the implementation, which it does not read.
- **The outer interface is decided first:** the command, the endpoint, the screen, the file. Where it is open, that goes back to the design.
- **It may work in parallel with the builder's own tests** once the scenarios are approved. Where the two disagree is a finding.

## A scenario

```
Scenario: <one behaviour, in the words of the domain>
  Given <the situation>
  When <what someone does, or what happens>
  Then <what they can observe>
```

Given, when, then is the shape. No tool is required for it. They are saved in the plan as `iterations/<n>-<name>-scenarios.md`, opening with `Status: draft` until the human's yes.

- **One behaviour each,** as someone outside would observe it. It names no selector, table, function or file.
- **A scenario the human can't read has failed.** Use the words they use.
- **Cover what the outcome needs and what would hurt:** the first use, the refusals (who may not, what is invalid), the failure someone will meet, and what must not change for those who use it today.
- **A scenario says what is new.** It does not restate what the code below already does and has tests for.
- **In proportion.** A handful for most iterations, and one where the change is one behaviour. Not every input: the builder's own tests cover the parts.
- **What no test can show is listed apart,** with how it will be looked at instead: a live run, a demo, a measurement after release.

## The human's yes

Show the scenarios in the conversation, grouped by behaviour, with:

- what is deliberately not covered, and why;
- each place the design left a choice open, with your recommendation;
- what will be shown at acceptance.

The human changes, adds or cuts. Their yes is recorded on the iteration's plan. A critical path gets its scenarios read one by one, not skimmed: say which they are.

## Making them hold

**Try the proof before asking for the yes.** For each scenario and each live run it names, check that it can be run at all with what exists: the command, the environment, the version. A proof that can't be run is a gap in the design, found now and not three review rounds in.

An acceptance test is for a requirement that could be misread. Where the outcome fits in a line and the builder's test would state it as plainly, write none: say so to the human, and the reviewer reads the builder's test against the scenario.

1. **Write each scenario as an acceptance test** through the outer interface, in the repository's own test framework, failing for the right reason before the build.
2. **Keep them where the builder can't change them:** a path a permission, a hook or a required check protects. Name what enforces it; a rule in a brief is not enough. Where nothing can enforce it yet, say so to the human, and have the reviewer compare the scenarios with the approved text.
3. **The builder's brief names the scenarios and the tests,** and says that one it thinks is wrong stops the line.

## When a scenario is wrong

The builder stops and says which, and why. The specification agent looks again:

- **A defect in the scenario:** fixed, and shown to the human when it changes what was approved.
- **An ambiguity in what was wanted:** to the human.
- **The build is wrong:** back to the builder.

A scenario is never changed to make a build pass.
