---
name: principles
description: Use when judging or shaping a design, a refactor, a split or merge of code, a new abstraction, layer or extension point, an abstraction that has grown flags or no longer fits, whether to extract duplicated code or build options "we will need", or a review for complexity — including when someone proposes splitting code "to keep it simple" or adding a seam "for later". Not for routine edits such as renames or formatting.
---

# Principles

The user's own `CLAUDE.md` and rules come first, then the repository's `CLAUDE.md`, then the
prompt, then this plugin, then superpowers' defaults.

These are grounding, not a lesson: you know what each principle says. What follows is which ones
matter here, and how they bear on each other in a larger system.

## The ones that matter

- **KISS**: the simplest design that does the job, judged where it is used.
- **Deep modules, information hiding**: a part earns its place by what it hides behind a small
  interface. Many parts that each expose their insides add complexity, however short each is.
- **Pull complexity down**: when a case can be handled inside a module or pushed onto every
  caller, handle it inside. A knob or option is a cost paid by every caller.
- **Least power**: the least expressive tool that does the job (data over code, a declarative
  config over a script, a query over a loop).
- **Least privilege**: each part, credential and agent gets only the access its job needs.
- **DRY vs WET**: one home for each piece of knowledge. Code that only looks alike, but serves
  different purposes and will change for different reasons, stays apart.
- **YAGNI**: no seam, option, factory or strategy before the second real use exists.

## How they fit together

- **Simplicity is judged per part and per interface, not by counting lines or files.** A large
  system made of focused parts with small interfaces is simple: Unix tools joined by text
  streams, or a PC built from a CPU, a bus and drives, each replaceable without the others
  knowing. A small system whose parts know each other's internals is not.
- **KISS never means shallow.** Splitting a function into a chain of tiny helpers that each call
  the next adds interfaces without hiding anything: the reader must hold the whole chain to
  understand any link. Pass-through layers (a service that only calls a manager that only calls a
  repository) are the same failure. Split where the new part hides a decision.
- **YAGNI cuts speculative seams; depth keeps real ones.** An interface that hides a real
  decision stays even with one implementation. A factory or strategy with one strategy goes.
- **DRY serves information hiding.** Merge duplicated knowledge so one module owns it; merging
  code that only looks alike couples parts that should change apart.

## Abstractions over time

Expect change, most of all in a young project: requirements move, and today's guess about what
varies is usually wrong. Optimise for code that is cheap to change, not for code that never repeats.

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

## In practice

- Use a tool's native feature before scripting around it: a framework setting, a CLI flag or a
  library option beats a wrapper that reimplements it.
- Test what our code decides, never what a third-party tool outputs. A test that re-checks a
  library's or framework's behaviour pins someone else's code.
- When two principles pull apart in a case, name both readings and what each costs. The user
  decides.
