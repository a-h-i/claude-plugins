---
name: principles
description: Use when judging or shaping a design, a refactor, a split or merge of code, a new abstraction, layer or extension point, an abstraction that has grown flags, whether to extract duplicated code or build options "we will need", a public interface or a change that could break its users, a review for complexity, or reading code through A Philosophy of Software Design or Clean Code — including when someone proposes splitting code "to keep it simple" or adding a seam "for later". Not for routine edits such as renames or formatting.
---

# Principles

The user's own rules come first, then the repository's, then the
prompt, then this plugin.

These are grounding, not a lesson: you know what each principle says. What follows is which ones
matter here, and how they bear on each other. Most come from two schools, *A Philosophy of Software
Design* (Ousterhout) and *Clean Code* (Robert C. Martin's school). Paraphrase them; never quote them
at length.

**Requirements, technologies and business contexts keep shifting.** The best principles lower the
cost and the risk of future change; they don't try to predict it. Code that is cheap to change is
worth more than code that tried to foresee everything.

## Isolating change

A change should land in one place, and stop there.

- **Information hiding, deep modules**: hide a decision that is likely to change behind a small,
  stable interface. A part earns its place by what it hides; many parts that each expose their
  insides add complexity, however short each is.
- **Single responsibility**: a module has one reason to change. Group what changes for the same
  reason, so a change to one feature doesn't reach into another.
- **Open/closed**: new behaviour is added without rewriting code that is tested and working.
- **Dependency inversion**: high-level logic depends on an abstraction it owns, not on an
  implementation.
- **Loose coupling**: the fewer direct dependencies, the more freely a part evolves, scales or is
  replaced.
- **Pull complexity down**: when a case can be handled inside a module or pushed onto every caller,
  handle it inside. A knob or option is a cost paid by every caller.
- **A simple interface beats a simple implementation**: the author pays once; every caller pays for
  a hard interface. Shape it around the concept, not the first caller, with no options in the common
  case.
- **Design it twice** when many callers will depend on it: two interfaces that differ in structure,
  and the one that is simpler for callers.
- **Write the interface comment first**: if it comes out long or full of exceptions, the design is
  wrong, not the comment.
- **DRY vs WET**: one home for each piece of knowledge. Code that only looks alike, but serves
  different purposes and will change for different reasons, stays apart.
- **The signs that change is not isolated**: a shallow module, information leakage, temporal
  decomposition, a pass-through method, overexposure, a special-general mixture, conjoined methods.

## Deferring decisions

Predicting every change early makes code rigid and bloated. Decide later, with more known.

- **YAGNI**: no feature, seam, option, factory or strategy for a need that is only imagined.
- **The last responsible moment**: an irreversible or costly decision waits until the most is known,
  and no longer. Waiting past the window to act is also a decision.
- **Duplication over the wrong abstraction**: see "Abstractions over time".
- **Build to be replaced**: small parts that are easy to throw away and rewrite when requirements
  outgrow them, not a monolith meant to last for ever.

## Simplicity and clarity

- **KISS**: the simplest design that does the job well wins, judged where it is used.
- **Plain over clever**: code that is easy to read beats a fancy one-liner or an esoteric language
  feature. It is read far more often than it is written.
- **Names carry intent**: a function does one thing, at one level of abstraction.
- **The four rules of simple design, in order**: it passes its tests, shows its intent, holds each
  piece of knowledge once, and has the fewest parts.
- **Define errors out of existence**: the best error is one the interface makes impossible.
- **Least power**: the least expressive tool that does the job (data over code, a declarative
  config over a script, a query over a loop).
- **Native before custom**: a tool's own feature, such as a framework setting, a CLI flag or a
  library option, beats a wrapper that reimplements it.
- **Least privilege**: each part, credential and agent gets only the access its job needs.

## Systems

- **Never break user space**: an API or interface others depend on is versioned, and never breaks
  silently.
- **Continuing change, increasing complexity** (Lehman's laws): a system in use keeps changing, and
  grows more complex unless work is done against it. So the design is improved all the time, by
  refactoring that changes no behaviour. Tests are what make that safe. We are all keepers of the
  codebase:
  - Invest a little in the design on every change, a tenth or two beyond the minimum, within what
    the task touches. Working code is not enough.
  - Raise what you see, also in a part you are not changing.
  - Make a small improvement on your way, when it neither bloats the change nor takes a long detour.
  - Never copy or extend a bad habit you find; fix it as you pass.
  - What is too large to do inline is raised and filed as a follow-up (`groundwork:follow-up-ticket`).
    The user's instructions set the scope: a larger redesign is proposed, never carried out unasked.

## Abstractions over time

In a young project most of all, today's guess about what varies is usually wrong.

- **Avoid hasty abstractions.** Duplication is far cheaper than the wrong abstraction. Two copies
  stay copies; the third is the cue to look, not a licence to extract. Extract only when the
  copies hold the same knowledge and change for the same reason, and the shape is clear from the
  real uses, not guessed.
- **Watch for a wrong abstraction's signs:** a flag or parameter added per new caller, branches on
  who is calling, callers working around it, a change that has to touch every user anyway.
- **Sunk cost is no reason to keep one.** What it took to build, or how many callers it has,
  doesn't justify it; what it costs the next change does.
- **Undo it by inlining.** Copy the abstraction back into each caller, delete what that caller
  doesn't use, run the tests, and let a new abstraction emerge from what is left, if one does.

## How they fit together

- **Design never outranks correctness.** Correctness, data loss and security come first. A deep
  module that is wrong is still wrong, and a clean bug is still a bug.
- **Isolate what you have seen change; defer what you are guessing.** An interface that hides a real
  decision stays even with one implementation. A factory or strategy with one strategy goes.
  Open/closed and dependency inversion are earned by evidence: a second switch on the same type, a
  subtype that breaks its callers, a client tied to methods it never uses.
- **Deferring is not avoiding.** For a name, a format or an interface others will depend on, the
  last responsible moment is before they do.
- **A small interface is what makes a part replaceable.** Build to be replaced and deep modules are
  one idea: callers that know nothing of the inside don't notice it being rewritten.
- **Simplicity is judged per part and per interface, not by counting lines or files.** A large
  system made of focused parts with small interfaces is simple: Unix tools joined by text
  streams, or a PC built from a CPU, a bus and drives, each replaceable without the others
  knowing. A small system whose parts know each other's internals is not.
- **KISS never means shallow.** Splitting a function into a chain of tiny helpers that each call
  the next adds interfaces without hiding anything: the reader must hold the whole chain to
  understand any link. Pass-through layers (a service that only calls a manager that only calls a
  repository) are the same failure. Split where the new part hides a decision.
- **DRY serves information hiding.** Merge duplicated knowledge so one module owns it; merging
  code that only looks alike couples parts that should change apart.
- **Continuous improvement keeps the rest true.** Every isolation erodes as the system changes;
  small repairs on the way are what stop it.
- **Structure and duplication come before naming and formatting,** when ranking what is wrong.
- **Name the principle behind a recommendation,** then show the change.
- **When two principles pull apart in a case,** name both readings and what each costs. The user
  decides. The two schools part on names, function length and shape, comments, small classes against
  deep modules, and test-first; for a design that matters, get the two readings independently
  (`groundwork:subagent-team`).
