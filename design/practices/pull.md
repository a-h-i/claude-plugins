# Pull, not push

One of the [practices](README.md) of Politeia Katachi.

Work starts because something downstream asks for it, never because an agent is free (just-in-time).

- **An outcome pulls the work.** Nothing is built without an outcome someone wants and the capacity
  to review and accept it.
- **An idle agent costs nothing.** Agents are abundant, so keeping them busy is not a goal. Output
  nobody has reviewed is inventory: it goes stale against the main branch and against the human's
  memory of it.
- **Work in progress is limited by what the human must review,** not by agents or tasks: the limit
  counts iterations and decisions in progress. One item may wait ready for review, so the human never waits on an agent.
- **Inside one item, agents run in parallel as the work needs:** spikes, tests, end-to-end runs,
  recon. None of these is something the human reviews; they are how the item gets ready.
- **Detail is written when it is needed.** An iteration gets its detailed plan when the one before it
  is accepted; a session loads only the pages for the parts it touches.
- **Building options ahead is allowed when a decision pulls it:** the human has a choice to make, and
  comparing the options costs less attention than reasoning about them.
- **Work that needs no human judgement may run ahead,** such as recon, research and checks, while its
  result stays true.
