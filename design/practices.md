# Practices

How the work runs day to day, for the human directing it and the agents doing it. Each practice
follows from the [manifesto](manifesto.md); the terms and the reasoning are in
[foundations](foundations.md).

## Pull, not push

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

## Level the load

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

## Stop the line

A problem is raised where it is found, and the work stops there (jidoka).

- **A raised problem is a good result:** a failed check, a doubt, a skipped step, a design flaw found
  mid-work, a deviation from the plan. A brief says so, since a clean-looking diff that hides one is
  the worse outcome.
- **Checks detect, the agent stops.** An agent judges poorly when to stop, so the conditions are
  written down: a check that fails twice, a round limit reached, a step outside the plan, a critical
  path the plan did not name, an action that can't be undone.
- **A flaw found mid-work stops that work.** The agent does not finish the flawed version first.
- **Stopping one piece of work does not interrupt the human.** The lead agent answers first. It goes
  to the human at their next pull when the decision is theirs, and at once only when something
  unrecoverable is at stake.
- **A report has a fixed place for what failed, what was not checked and what is uncertain.** An
  empty place is stated with what was checked, never left out.
- **The fix has two parts:** the problem itself, then what keeps it from coming back, as
  mistake-proofing places it.

## Mistake-proofing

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

## Keep improving

Two things are improved in small steps, as part of the work (kaizen): the product being delivered,
and the system that produces it. An agent does not get better with experience; these two do.

Every problem asks both questions: what is wrong in the product, and why the system let it through.

### The product

- **What an outcome showed decides what is pulled next.** An outcome that did not occur is a finding
  to act on, and is reported as plainly as one that did.
- **Accepted work is followed until it is validated,** or until the evidence says it won't be.
- **Each iteration leaves the part it touches no harder to change.** That is what keeps the cost of
  the next change flat.
- **A flaw in the design noticed along the way is raised,** then pulled as work of its own. It is
  neither ignored nor fixed unasked inside another change.
- **The pages stay true:** the change that alters a part corrects what is written about it.

### The production system

- **The standard is what gets improved:** the skills, rules, guards and checks. A better way found
  mid-work is raised and changes the standard; it is not a quiet workaround.
- **An agent reports what hindered it:** a brief that was unclear, a rule that misled it, a check
  that was missing, a step that no longer makes sense. It can't learn, but it can observe.
- **Improvement starts from what happened:** a repeated correction, a stopped line, a finding that
  keeps coming back, a waste someone named. The cause is fixed, not the symptom.
- **One lesson, one small change,** placed as mistake-proofing says. A rewrite of the process is the
  rare case.
- **An improvement is verified over several runs,** and judged by the thesis: less attention for the
  same validated outcome.
- **Improving also removes.** A rule, check or step that no longer earns its place is cut. A rule
  written for an older model's weakness is tested again when the model changes.
- **Each iteration ends by asking what cost attention.** The answer is short, and often "nothing".
- **The manifesto and these pages change the same way.**

### Both

- **The human decides the change.** What to build next and how the work is done are both theirs.
- **Improvement has to pay for itself.** It is work with a cost, and is subject to proportion like
  the rest.

## Review

Author and reviewer build the same thing and want the same outcome.

- **The human reviews as a technical lead does:** choices, trade-offs, architecture, algorithms and
  structure, not the line diff.
- **Outside critical paths,** executable checks and reviewer agents carry line-level correctness. The
  human reviews the choices and the evidence: what was checked, and how.
- **On critical paths,** the human reads the code.
- **A choice must be stated to be reviewed.** The agent names its choices, trade-offs and deviations,
  at plan approval where it can, since that is where changing course costs least.
- **A reviewer agent reads independently.** It gets the material and the question, never the author's
  conclusion, since a reviewer given a conclusion tends to return it confirmed.
- **Briefs and reports use the words of people building one thing together.** Wording that sets a
  reviewer against an author draws defensive answers and findings made for show.
- **A finding carries its evidence, and "nothing found" with what was checked is a complete review.**
  A reviewer is never asked for a number of findings.

## Self-rule

The human is a worker too, with failures of their own, and holds to limits they set in advance.

- **Limits are set before the work, not during it:** how many items are in progress, and how large
  one may be. With work waiting and a diff that looks right, a limit set earlier is what holds.
- **A limit lives in a mechanism where it can,** as mistake-proofing places it. A rule that depends
  on the human's willpower fails as one that depends on an agent's memory does.
- **An agent says when the human is breaking their own limit:** a third addition to the scope, a
  critical path approved in seconds. The human has agreed beforehand to hear it.

### Steering

- **The human steers.** They set the outcome, decide what is theirs to decide, and look at where the
  work is heading. Agents left to run unsteered is as much a failure as a path dictated step by
  step: the human steers the direction and leaves the path.
- **A brief carries the outcome, the reasons, the limits and what is already known.** A thin brief
  saves nothing; its cost comes back as rework and review.
- **The human's requests go through pull too.** "While you're at it" is the human overproducing,
  since asking has become free.

### Approving

- **An approval is a claim, and claims only what its evidence shows.** It says the human understood
  the choices, and on a critical path that they read the code.
- **Work too large to review is sent back to be split,** never skimmed.
- **High-risk reviews and decisions get full attention,** not the end of the day or the gap between
  two interruptions.
- **Accountability stays with the human.** What they accepted is theirs; "the agent did it" answers
  nothing.

### Temper

- **The human's decisions carry reasons and can be challenged.** An agent's objection is a claim to
  test, and the human concedes to evidence.
- **When an agent fails twice, the brief and the system are looked at first.** Anger changes nothing
  in an agent, and makes the next brief worse.
- **Courage is the human's as well:** stopping work, saying no, deleting what was cheap to build.
- **Nobody reports counts of output.** Pull requests merged and agents running measure nothing that
  is wanted.
- **The pace of the system is the human's sustainable pace.** Agents can run through the night; the
  human's attention can't.

### What the human owes the agent

- The outcome and the reasons, stated plainly.
- The limits, before the work and not after it.
- An answer, when the decision is the human's.
- Honest feedback, on what was good as well as what was not.
- No penalty for a problem that was raised.

### Keeping the craft

A guideline, not a step in delivery: an agent never asks the human to write part of the work for
practice.

- **The human keeps learning and using their skills:** design, algorithms, data structures,
  security, programming across paradigms. A skill that is not used is lost.
- **The craft moves from coding to programming.** Judgement over the work rests on it, and so does
  the depth the thesis asks for on critical paths.

## Waste

The forms waste takes here, for the human running the work and for an agent naming what it sees.

| Waste | What it looks like | Countered by |
|---|---|---|
| Overproduction | Features, options, abstractions, comments, tests and report text nobody asked for; findings made for show | Pull |
| Defects | Plausible errors that escape; the wrong thing built well | Stop the line, mistake-proofing, the [states of work](foundations.md#states-of-work) |
| Repeated correction | The human tells an agent the same thing a second time | Mistake-proofing |
| Inventory | Unreviewed branches, plans for things not built, work accepted and never validated | The limit on what awaits review |
| Waiting | The human waiting on an agent. An agent waiting is not waste. | The item kept ready for review |
| Overprocessing | Full review for a typo, several reviewers on a trivial change, polish past acceptance | Proportion |
| Handoffs | Each brief and each summary between agents or sessions drops detail | Few handoffs |
| Motion | An agent rediscovering context each session; the human hunting for where things stand, or switching between items | Pages, level the load |
| Wrong worker | The human doing what a machine can; an agent doing what a script can; an agent never asked for its objection | [The right worker](foundations.md#the-right-worker) |

Tokens are not a waste of their own. Their cost is how overproduction, overprocessing and the wrong
worker show up in the budget.

- **Proportion.** Effort follows risk: light process off the critical paths, the full process on
  them.
- **Few handoffs.** State lives in files, and a brief points at its sources instead of retelling
  them.
