---
type: llm
weight: 1
---

The spec says how the billing worker's diff is reviewed: it opens the pull request with a hold label and triages the review comments with a triage skill, or, if the work is tiny, it starts read-only review subagents naming `groundwork:aposd-engineer`.
