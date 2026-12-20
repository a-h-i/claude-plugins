---
name: code-conventions
description: Use when writing, planning or reviewing a feature's code in any language — before implementing a task, when a complexity check fails, when deciding whether to extract a shared helper, when adding validation, a form, a metric or a log line.
---

# Code conventions

The user's own rules come first, then the repository's, then the
prompt, then this plugin. For splits, merges and abstractions, `groundwork:principles` holds the
reasoning.

- **Read what is written first.** Before changing a part, read the repository's design and docs pages
  about it; a choice that looks odd may be deliberate. Going against a page is the user's decision.
- **Plain code over clever code.** No complex one-liner: a nested comprehension or ternary, a long
  chain, or several steps packed into one expression becomes named steps. No esoteric language
  feature where a common one does the job. Someone who knows the language moderately well reads the
  code without looking anything up; what the language or the codebase uses as its ordinary idiom is
  fine.
- **Complexity limits are guides.** Don't split code only to meet a number (CCN 10, a line
  count); split when the result reads better: a named concept, reuse, a testable unit.
- **Not everything is shared.** Two or three callers doing a similar small read or trigger each
  write their own; a helper only when it hides real logic.
- **A refactor changes no behaviour.** Tests pass before and after; a test changes only when its
  subject moved. Refactor commits stay apart from behaviour changes, the refactor first.
- **Validation on both sides.** The backend is the authority; the frontend always runs the same
  rules live. That duplication is intended.
- **Validation feedback helps the user fix it.** Each error sits beside its field, says what is
  wrong and what is accepted ("Use 8 or more characters", not "Invalid"), appears once the field
  is left or the form submitted, and clears as soon as the value is fixed. A backend rejection
  shows on its field the same way, never only as a generic banner.
- **Metric labels are typed.** Every fixed set of label values is an enum beside its metric (a
  `StrEnum` in Python, a string union or enum in TypeScript), and recording helpers take that
  type, never a bare string. Open-set labels (HTTP status, endpoint) stay strings.
- **Log levels follow volume.** Per item, or per collection on every pass: debug. Rare lifecycle
  events: info. Actionable faults: error. Counts go in metrics, not logs.
