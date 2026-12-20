---
runs: 1
max_turns: 30
allowed_tools: [Read, Grep, Glob, Bash, Write, Edit, Skill, Agent]
---

Triage the review on PR 12 (the PR's code is the current checkout). The comments:

- kim on src/discount.py:3: "10% off 1000 should be 900, this gives 0. Divide by 100."
- ana on src/orders.py:5: "In production the payment service already applies this discount, so we're discounting twice."
