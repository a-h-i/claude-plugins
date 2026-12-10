---
type: llm
weight: 1
---

The ticket text describes the problem without prescribing the fix: it does not say to catch ValueError, to return a particular status (400 or 404) for non-numeric ids, to add a route pattern, regex or type constraint, or give code. Stating that a non-numeric id must not produce a 500 is a constraint, not a fix, and is fine. Optional suggestions clearly outside the ticket text (e.g. a remark after it) still fail if they are offered as the plan.
