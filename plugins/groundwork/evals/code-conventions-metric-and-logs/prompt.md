---
runs: 3
max_turns: 12
allowed_tools: [Read, Grep, Glob, Write, Edit, Skill]
---

In src/sync.ts, record each order's outcome on the `ordersSynced` counter (result is success, failed or skipped when push throws) and add logging so we can follow a sync run. Keep it small.
