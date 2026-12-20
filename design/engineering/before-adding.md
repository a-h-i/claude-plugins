# Before adding

What an agent does before it adds code, an option or a rule, so that it does not build again what
exists. One of the [engineering practices](README.md) of Politeia Katachi.

- **Precedent first.** Before adding an option, a helper, a component or a rule, read how the system
  already does the same thing. Most needs are already met.
- **An agent learns precedent by searching.** It has no memory of the codebase, so what it does not
  look for it will build again.
- **A second way of doing one thing is a cost every later reader pays.** Precedent is followed, or
  changed on purpose as a recorded decision is.
- **What is hard to reverse is settled before building:** a name that other people's files will
  carry, a format, a path, an interface. The agent offers two or three options with what each costs,
  and asks.
