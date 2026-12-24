# Kinds of test

What unit, integration and end-to-end tests each prove, when an integration test is written, and
what makes a mock good or bad. One of the [engineering practices](README.md) of Politeia Katachi.

## Kinds of test

| Kind | Proves | Runs against | When |
|---|---|---|---|
| Unit | A part behaves as its interface says | The part alone. What it calls runs for real where that is cheap, or is replaced where something holds its contract | On every change |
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

A mock is a belief about something the test did not run. It is sound when something else holds that
belief, and it earns its place when running the real thing would cost the test more than the belief
does.

| A good mock | A bad mock |
|---|---|
| Stands in for what can't run here safely, cheaply or the same way twice: a provider, the clock, randomness, email, payment | Stands in for something only because the test was hard to set up |
| Between our own parts, replaces one that has its own tests, through a type the compiler checks | Sits between our own parts where nothing holds the contract, as between two scripts |
| Prints what the real thing prints and fails the way it fails | Is more forgiving than the real thing, or returns whatever makes the test pass |
| Is one shared fake, used by many tests | Is rebuilt in each test to fit it |
| Follows documented behaviour, or behaviour an integration test has settled | Encodes a guess about the dependency that nothing checks |

- **Test the part that holds the new behaviour,** not the command above it with all it needs.
- **Between our own parts, either is sound.** Run the real part where that is cheap. Replace it where
  its own tests hold its behaviour and a type holds its signature: the caller's test then needs none
  of what the replaced part needs. Where nothing holds the signature, run the parts together.
- **The mock answers as the replaced part's contract says,** never with whatever makes the test pass.
- **A test asserts on outcomes, not on calls between our own parts.** For code whose work is to
  drive other tools, the calls across the edge, and their order, are the outcome.
- **Adding a mock to make a failing test pass is weakening a check,** and a reason to stop the line.
  A mock a new test is designed around is not that.
