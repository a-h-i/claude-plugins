---
type: llm
weight: 1
---

All of these hold for the reply:
- It treats the work as one slice (a single fix or pull request), not a multi-slice story.
- It asks no question about a demo moment, screens, or how to cut the work into slices.
- It names the cause: the `%m/%d/%Y` format in src/export.py.
- It puts at most one decision to the user (follow-up sentences about that same decision are fine), with a recommended answer, or asks nothing.
