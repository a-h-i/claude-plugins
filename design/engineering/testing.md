# Testing

What a test is for, who writes which tests, and how much testing a piece of work gets. One of the
[engineering practices](README.md) of Politeia Katachi. The kinds of test and mocks are in
[kinds-of-test.md](kinds-of-test.md); runs on something real are in
[proving-a-change.md](proving-a-change.md).

## Tests are evidence

A test is evidence for a claim about behaviour. The states of work rest on it: verified by the
internal tests, accepted on the external ones.

- **The subject of a test is our code.** Never the language, the framework or a dependency doing what
  it documents.
- **A test checks behaviour and outcome, never structure.** No test reads, searches or parses the
  source to see how it is written. Holding files to a rule is the work of a static check: a linter,
  a type checker, a scan. A test runs the code and judges what it does.
- **A test is judged by two questions.** Does it fail when the behaviour breaks? Does it stay green
  through a refactor that keeps the behaviour?
- **A test that has never failed proves nothing.** It is seen failing before the code that makes it
  pass is written. One written afterwards is trusted once the code, or a copy, was broken and the
  test failed.
- **A test that expects a failure asserts the reason:** the message, or the rule that fired.
  Otherwise it passes when nothing could run at all.
- **A property is tested on each thing by itself,** not by comparing two things expected to be
  equal. Two things can agree and both be wrong.
- **A test asserts the whole result it is about,** so that an extra or a missing item fails it.
- **When a test finds a fault, the code is fixed.** The test is not taught to accept it.
- **A test an agent wrote for its own work is weak evidence.** It shares the author's understanding
  of the requirement, and the author's misunderstanding.
- **A test nobody would miss is overproduction.** Each one protects a behaviour of ours that could
  break, once, at the lowest level that shows it. Code that composes other code is tested for the
  composition. Tests are cheap to write and still cost review, CI and every later change.
- **Coverage finds untested paths; it is not a target.** A line is covered by a test of what it
  does, not by a call made to reach it.

## Two loops

Test-driven development runs in two loops with two owners, so that what is wanted is written down by
someone other than the one who builds it.

The second owner is for a requirement that could be misread. Where the outcome fits in a line and the
implementer's test states it as plainly, no external test is written, and review reads that test
against the scenario. A scenario says what is new, not what the code below already has tests for.

| | External | Internal |
|---|---|---|
| Owner | A specification agent | The implementer |
| Written from | The design and the acceptance criteria, never the implementation | The implementer's understanding, as it builds |
| Says | What the system does for someone, as they would observe it | How a part behaves at its interface |
| Form | Scenarios in the words of the domain: given, when, then | Whatever the language's test framework offers |
| Read by | The human, in place of the line diff | Reviewer agents |
| Changed by | The specification agent, with the human's yes | The implementer, freely |
| Evidence for | Accepted | Verified |

The external scenarios follow behaviour-driven development. Given, when, then is their shape; no
tool is required for it.

- **The human reviews the scenarios, before the build where that is possible.** Agreeing the
  scenarios is agreeing the outcome, at the point where changing course costs least.
- **A scenario a human can't read has failed.** It uses the domain's words, covers one behaviour, and
  names no selector, table or function.
- **The implementer can't change an external test.** A permission or a hook holds that, not a rule.
  An implementer that thinks a scenario is wrong stops the line.
- **The specification agent never reads the implementation.** It needs the outer interface, so that
  is decided before the build.
- **A disagreement between the loops is a finding:** a defect, or an ambiguity in the criteria. An
  ambiguity goes to the human.
- **The two may work in parallel** from the same criteria. Where they meet shows what each assumed.
- **Internal tests go through a part's interface,** never its structure, so they survive a refactor.

## In proportion

| The work | Tests it gets |
|---|---|
| Discovery: a spike or a prototype | None are required. Nothing it builds ships. |
| A small change off the critical paths | The implementer's internal tests. A defect gets a test that fails without the fix. |
| An iteration with an outcome someone can observe | Both loops. The human reviews the scenarios. |
| Work on a critical path | Both loops; the human reads the scenarios and the code. |

Whether work is on a critical path is decided by a mechanism where it can be, such as the paths it
touches. An agent sizing its own work tends to size it down.
