# Kinds of test

What unit, integration and end-to-end tests each prove, when an integration test is written, and
what makes a mock good or bad. One of the [engineering practices](README.md) of Politeia Katachi.

## Kinds of test

| Kind | Proves | Runs against | When |
|---|---|---|---|
| Unit | A part behaves as its interface says | The part, with what we own used for real where that is cheap, and mocks only at the edges | On every change |
| Integration | An assumption of ours about a dependency holds | The real thing: our database, our queue, a provider's actual service | When our side of that boundary changes |
| End-to-end | An outcome works for its user through the whole system | The running system, through its outer interface | Few, on the outcomes that matter |

- **An integration test checks our assumption, not the dependency.** We integrate to find where we
  assumed wrongly or used it wrongly, and to settle what is ambiguous.
- **What decides whether one is written is how far the dependency can be trusted:**

  | The dependency's behaviour | Integration test |
  |---|---|
  | Documented, in a mature product | None for the behaviour itself. We don't test that a database honours a cascade or that a cache expires a key. |
  | Undocumented or ambiguous | A real run that settles what it does. What it showed is then pinned in the cheap test. |
  | Unreliable, or changing without notice | One for each assumption we depend on, also run on a schedule. |

- **A mock goes only so far.** It holds what we believe about a dependency. Where that belief is
  not backed by documentation, only a run against the real thing checks it.
- **A fact that only a real run showed goes back into the test that pins it,** with its reason, so
  that the next change can't lose it and the real run need not be repeated.
- **Real output becomes the fixture, before the code is written.** A design taken from the
  documentation alone misses what real systems do.
- **A test that can't run here skips and says why.** Every test runs somewhere, and what was skipped
  is listed.
- **A scenario runs at the lowest level that still shows its outcome.** Not every external scenario
  needs the whole system.
- **Heavy runs wait for capacity.** End-to-end and integration runs load CI and cost money, so they
  are levelled like any other work.

## Mocks

A mock serves the system under test, never the test.

| A good mock | A bad mock |
|---|---|
| Stands in for what we don't own or can't run the same way twice: a provider, the clock, randomness, email, payment | Replaces our own code |
| Sits at the edge of the system | Sits between our own parts |
| Prints what the real thing prints and fails the way it fails | Is more forgiving than the real thing, or returns whatever makes the test pass |
| Is one shared fake, used by many tests | Is rebuilt in each test to fit it |
| Follows documented behaviour, or behaviour an integration test has settled | Encodes a guess about the dependency that nothing checks |

- **What we own and can run is used for real:** our database, our queue, our other modules.
- **A test asserts on outcomes, not on calls between our own parts.** For code whose work is to
  drive other tools, the calls across the edge, and their order, are the outcome.
- **Adding a mock to make a test pass is weakening a check,** and a reason to stop the line.
