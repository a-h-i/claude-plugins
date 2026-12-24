# Kinds of test

| Kind | Proves | Runs against | When |
|---|---|---|---|
| Unit | a part behaves as its interface says | the part alone; what it calls runs for real where that is cheap, or is replaced where something holds its contract | on every change |
| Integration | an assumption of ours about a dependency holds | the real thing: our database, our queue, a provider's actual service | when our side of that boundary changes |
| End-to-end | an outcome works for its user through the whole system | the running system, through its outer interface | few, on the outcomes that matter |

## When an integration test is written

We integrate to find where we assumed wrongly or used a dependency wrongly, and to settle what is ambiguous.

| The dependency's behaviour | Integration test |
|---|---|
| Documented, in a mature product | none for the behaviour itself |
| Undocumented or ambiguous | a real run that settles what it does; what it showed is then pinned in the cheap test |
| Unreliable, or changing without notice | one for each assumption we depend on, also run on a schedule |

- **A fact that only a real run showed goes back into the test that pins it,** with its reason, so the real run need not be repeated.
- **Real output becomes the fixture, before the code is written.** A design taken from the documentation alone misses what real systems do.
- **Heavy runs wait for capacity.** End-to-end and integration runs load CI and cost money.

## Mocks

| A good mock | A bad mock |
|---|---|
| stands in for what can't run here safely, cheaply or the same way twice | stands in for something only because the test was hard to set up |
| between our own parts, replaces one that has its own tests, through a type the compiler checks | sits between our own parts where nothing holds the contract, as between two scripts |
| prints what the real thing prints and fails the way it fails | is more forgiving than the real thing, or returns whatever makes the test pass |
| is one shared fake, used by many tests | is rebuilt in each test to fit it |
| follows documented behaviour, or behaviour an integration test has settled | encodes a guess about the dependency that nothing checks |
