# Mistake-proofing

One of the [practices](README.md) of Politeia Katachi.

What the team knows is built into the work, so that a mistake can't be made, or shows the moment it
is (poka-yoke). An agent has no memory and no tacit knowledge; a mechanism needs neither.

A lesson goes to the highest place that can hold it:

| Place | The mistake | Example |
|---|---|---|
| 1. The design | can't be expressed | a type, an interface with no wrong way to call it, a generator |
| 2. A guard | is blocked | a hook, a permission, a schema |
| 3. A check | shows at once | a test, a linter, a CI job |
| 4. Guidance | is warned against, when the work is relevant | a skill, a rule |
| 5. A page | is argued against, with the recorded reason, before a part is changed | `design/`, `docs/` |

- **The method itself follows the ladder.** Most of it belongs in the upper places and in the human's
  own practice: tests the builder can't edit, required checks, hooks, the plan as state. A skill is
  guidance. It carries the method, not a craft the model already has, and stays thin.
- **A hard rule names what enforces it:** the guard, the check, the eval or the reviewer that holds
  it. A hard rule is one that says never, always or must; one that nothing holds says so.

  | Enforced by | Strength |
  |---|---|
  | The design, a guard or a check | The same answer every time |
  | An eval, for a rule about how an agent behaves | Measured over several runs |
  | A reviewer agent, or the human's review | Judgement: it can miss |
  | Nothing yet | A hope |

- **The rules held by judgement or by nothing are the list of what to move up.**
- **A hard rule and a guideline are told apart.** A hard rule is a limit and has an enforcer. A
  guideline is judgement, given as a purpose, and names none.
- **A hard rule that a guard holds can leave the guidance,** when the guard's message says what to do
  instead. The page keeps the reason.
- **A named enforcer is checked to exist,** by a static check where it can be, so that a rule never
  claims a guard that was removed.
- **A mechanism is not read, takes no context and can't be skipped.** When it goes stale it fails
  loudly; a page goes stale in silence.
- **The message is the documentation.** A guard or check that stops an agent says what to do
  instead, so the knowledge arrives when it is needed.
- **Pages hold what no mechanism can:** the decisions, why they were made, the trade-offs and what
  was rejected. They describe what is built; they are not a specification written ahead of the work.
- **Pages are for agents as much as for the human.** An agent reads the pages for the parts it
  touches before it changes them or explores options, and keeps to the decisions they record.
- **A recorded decision is changed on purpose, whoever proposes it.** When an agent's own option or
  the human's request goes against one, the agent names the page, gives the recorded reason and asks
  for confirmation. On a yes, the page changes with the code.
- **A decision is recorded with its reason,** since a decision without one can't be defended or
  safely overturned.
- **A lesson is placed when it has cost attention twice,** or once when the failure was
  unrecoverable. A rule for every incident is overproduction.
- **A mechanism is cheap, specific and at the source.** One that raises false alarms is fixed or
  removed, since each alarm costs attention.
- **An agent never weakens a guard or check to get past it.** That is a reason to stop the line.
