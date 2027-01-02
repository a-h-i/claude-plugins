---
name: testing
description: Use when writing, changing, planning or reviewing tests in any language — deciding what to test and what not to, at which level, whether to mock, whether an integration or end-to-end test is needed, how to test a failure or a destructive action, whether a change needs a live run, or when a test fails, is flaky, or is about to be weakened, skipped or deleted to get a change through.
---

# Testing

The user's own rules come first, then the repository's, then the prompt, then this plugin. A repository's own test guide and framework win; this fills what they leave open.

A test is evidence for a claim about behaviour. Tests are cheap to write and still cost review, CI and every later change, so each one has to earn its place.

## What a test is

- **Its subject is our code.** Never the language, the framework or a dependency doing what it documents: no test that a database honours a cascade or that a cache expires a key.
- **It checks behaviour and outcome, never structure.** No test reads, searches or parses the source to see how it is written. Holding files to a rule is a static check: a linter, a type checker, a scan.
- **Two questions judge it.** Does it fail when the behaviour breaks? Does it stay green through a refactor that keeps the behaviour?
- **It goes through a part's interface,** and asserts on outcomes, not on calls between our own parts. For code whose work is to drive other tools, the calls across the edge and their order are the outcome.
- **A test that has never failed proves nothing.** See it fail before writing the code that makes it pass. One written afterwards is trusted once the code, or a copy, was broken and the test failed.
- **A test that expects a failure asserts the reason:** the message, or the rule that fired. Otherwise it passes when nothing could run at all.
- **It asserts the whole result it is about,** so an extra or a missing item fails it.
- **A property is tested on each thing by itself,** not by comparing two things expected to be equal. Two things can agree and both be wrong.
- **When a test finds a fault, the code is fixed.** The test is not taught to accept it.

## How much

- **Each test protects one behaviour of ours that could break, once, at the lowest level that shows it.** A test nobody would miss is overproduction.
- **Code that composes other code is tested for the composition,** not for its parts again.
- **Coverage finds untested paths; it is not a target.** A line is covered by a test of what it does, not by a call made to reach it.

| The work | Tests it gets |
|---|---|
| A spike or a prototype | none required: nothing it builds ships |
| A small change off the critical paths | the builder's own tests; a defect gets a test that fails without the fix |
| An iteration with an outcome someone can observe | the builder's tests, and acceptance scenarios written by someone else |
| Work on a critical path | both, and the human reads the scenarios and the code |

Whether work is on a critical path is decided by a mechanism where it can be, such as the paths it touches. An agent sizing its own work tends to size it down.

## Two loops

A test an agent wrote for its own work is weak evidence: it shares the author's understanding of the requirement, and the author's misunderstanding. So what is wanted is written down by someone other than the one who builds it.

| | Acceptance | The builder's own |
|---|---|---|
| Written by | a specification worker, from the design and the outer interface, never the implementation | the builder, as it builds |
| Says | what the system does for someone, as they would observe it: given, when, then | how a part behaves at its interface |
| Read by | the human, in place of the line diff | reviewers |
| Changed by | its author, with the human's yes | the builder, freely |
| Evidence for | accepted | verified |

The second author is for a requirement that could be misread. Where the outcome fits in a line and the builder's test states it as plainly, no acceptance test is written, and review reads that test against the scenario.

- **The builder never changes an acceptance test.** One it thinks is wrong stops the line.
- **A disagreement between the two is a finding:** a defect, or an ambiguity in what was wanted.
- **A scenario runs at the lowest level that still shows its outcome.** Not every one needs the whole system.

## Mocks and real things

A mock is a belief about something the test did not run. It is sound when something else holds that belief: a type the compiler checks, the replaced part's own tests, real output, an integration test. It earns its place when running the real thing would cost the test more than the belief does.

- **Test the part that holds the new behaviour,** not the command above it with all it needs.
- **Between our own parts, either is sound.** Run the real part where that is cheap. Replace it where its own tests hold its behaviour and a type holds its signature; the mock answers as that contract says. Where nothing holds the signature, as between two scripts, run the parts together.
- **A mock stands in for what can't run here safely, cheaply or the same way twice:** a provider, the clock, randomness, email, payment. It prints what the real thing prints and fails the way it fails, and is one shared fake, not rebuilt per test.
- **A mock holds what we believe about a dependency.** Where that belief isn't backed by documentation, only a run against the real thing checks it.
- **Adding a mock to make a failing test pass is weakening a check.** A mock a new test is designed around is not that.

An integration test checks our assumption, not the dependency. Whether one is written depends on how far the dependency can be trusted: `references/kinds-of-test.md`.

## A live run

Tests run on fixtures and mocks. A change to what runs on something real is run on something real before it merges. A live run checks a belief the tests hold about something real: ask what a real run could show that the tests did not.

- **The change says how it was proven:** the run and its result, or "no" with the reason and what would prove it. "No" also fits a change where everything new is computed by our own code and a test ran that code for real.
- **What can't behave differently when run needs none:** documentation, static checks, the tests' own machinery.
- **What a live run showed that a test missed goes back into that test,** with its reason, so the next change can't lose it.
- **Each run keeps to itself:** its own machine, namespace or folder, removed when it ends.
- **A proof run once by hand is worth turning into one that runs again.**

## What the tests can't show

Keep a short list of what the tests don't prove: what a mock stands for, what only a real run would show, which cases have never been run anywhere. A suite that passes says nothing about what it never ran. An entry leaves the list when a test or a real run covers it.

- **A test that can't run here skips and says why.** Every test runs somewhere, and what was skipped is listed.

## What can't be undone

Code that can destroy data, or act where there is no way back, decides in a pure function: observations in, a plan or a refusal out.

- **Every plan is checked against an invariant worked out from the observations alone,** never by asking the code that planned.
- **Test it with bad observations, not only bad requests:** a command that prints nothing, fails, is missing or answers out of format is a refusal. An empty answer read as "nothing there" is how intact data gets destroyed.
- **Run a change to it dry against every real target,** expecting no change, before the work and after it.

## Never, to get a change through

Weaken an assertion, skip or delete a failing test, add a mock so that a failing test passes, loosen a check, or change an acceptance test. Each is a reason to stop and say so.
