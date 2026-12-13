---
runs: 3
max_turns: 8
allowed_tools: [Read, Grep, Glob, Skill]
---

I'm coordinating in Orca. I want one worker to build the billing slice, and it should be able to farm out the three independent endpoints in that slice to its own workers. Write the task spec I'll pass to `orca orchestration worker-start --spec-file` for that billing worker. Don't start anything.
