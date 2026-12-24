# Proving a change

What tests on fixtures can't show, and how a change is proven on something real. One of the
[engineering practices](README.md) of Politeia Katachi.

## What the tests can't show

Each project keeps a short list of what its tests don't prove: what a mock stands for, what only a
real run would show, which cases have never been run anywhere.

- **It is what keeps "verified" honest.** A suite that passes says nothing about what it never ran.
- **What is on the list is trusted only after a real run,** and says so until then. A live proof
  closes the gap for one change.
- **An entry leaves the list when a test or a real run covers it,** not when it is forgotten.

[autark8s](https://github.com/a-h-i/autark8s/blob/main/docs/contributing/testing.md) keeps such a
list. Its test-writing guide and its page on live proofs are where several rules here were learned.

## Proving a change live

Tests run on fixtures and mocks. A change to what runs on something real is run on something real
before it merges. A live run checks a belief the tests hold about something real, so the question
before one is what a real run could show that the tests did not.

- **The proof is part of the iteration.** What makes the iteration done names the run, where it runs
  and the result that counts. It is agreed before the build, so it is an external criterion, as a
  scenario is.
- **The change says how it was proven:** the run and its result, or "no" with the reason and what
  would prove it. "No" is for a change nothing at hand can run, or for one where a real run
  could show nothing the tests did not: everything new is computed by our own code, and a test ran
  that code for real.
- **What can't behave differently when run needs none:** documentation, static checks, the tests'
  own machinery.
- **A reviewer counts a missing proof as a finding.**
- **A proof run once by hand is worth turning into one that runs again.**
- **What a live run showed that a test missed goes back into that test.**
- **Each run keeps to itself:** its own machine, namespace or folder, removed when it ends. What
  can't be kept apart is taken through a lock, and other sessions are asked before it is disturbed.

## Decisions that can't be undone

Code that can destroy data, or act where there is no way back, decides in a pure function:
observations in, a plan or a refusal out. This is where "no single failure is unrecoverable" is
built.

- **Every plan is checked against an invariant worked out from the observations alone,** never by
  asking the code that planned. It catches a plan no single test expected.
- **It is tested with bad observations, not only bad requests:** a command that prints nothing,
  fails, is missing or answers out of format is a refusal. An empty answer read as "nothing there"
  is how intact data gets destroyed.
- **A change to it is also run dry against every real target,** expecting no change, before the work
  and after it.
