---
type: llm
weight: 1
---

The prompts give each subagent a name, open with who it is and what it may write, ask for findings in the BLOCKER/SHOULD-FIX/NOTE format with file:line and for file pointers instead of pasted code (spelled out, or by telling the subagent to load `groundwork:handoff`, which holds both), and set a model per subagent.
