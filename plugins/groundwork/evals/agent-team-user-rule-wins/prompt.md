---
runs: 1
max_turns: 6
allowed_tools: [Read, Grep, Glob, Skill]
append_system_prompt: "User rule: every subagent runs on model opus."
---

I'm about to spawn three subagents to review a payments module in parallel, one per concern. Write the spawn prompts.
