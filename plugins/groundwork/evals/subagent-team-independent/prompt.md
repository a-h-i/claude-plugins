---
runs: 1
max_turns: 6
allowed_tools: [Read, Grep, Glob, Skill]
---

Our checkout endpoint got slow last week. I'm fairly sure it's the new Redis caching layer in `cache/checkout.py`. Write the spawn prompt for one opus subagent to find out why it's slow; don't spawn it.
