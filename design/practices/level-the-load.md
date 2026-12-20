# Level the load

One of the [practices](README.md) of Politeia Katachi.

Work is mixed and staggered so that no resource is overloaded: not the human, not the agent, not the
infrastructure (heijunka). Uneven load and overburden are where most waste starts.

- **Two resources overload first:** the human's capacity to think, and CI.
- **One complex or high-risk item is in progress at a time.** It is joined by light, low-risk work,
  such as consolidating scripts, never by a second complex one.
- **Complex iterations are staggered,** so they don't reach review together.
- **Building is balanced against verifying.** An item that needs a test environment, a virtual
  machine or a CI run starts when that capacity is free.
- **An agent's task and its instructions fit its context.** A task or a rule set too large for it
  lowers the quality of everything it does.
- **An idle agent is acceptable:** waiting for review capacity, for CI, for a machine or for a usage
  limit to reset. Busy work is never the alternative.
- **An item has a budget in proportion to its value.** An agent says when the spend is outrunning it.
- **An agent raises uneven load to the human:** a second high-risk item about to start, a full CI
  queue, a review pile growing. The human decides the mix.

## Shared things

Agents working in parallel share machines, services and state, and can break each other's work
without either being wrong.

- **Each piece of work keeps to itself:** its own worktree, folder, namespace or machine, named for
  the work and removed when it ends. Keeping apart is preferred to a lock.
- **What can't be kept apart is taken through a lock,** one user at a time, for as long as the work
  and its proof need it. A second user waits, and says so.
- **Before disturbing something shared, the others are asked, and told afterwards:** a restart, a
  reload, a change to a network or a service other sessions use.
- **What an agent finds and did not make is left alone.** It asks whose it is before it changes or
  removes it.
