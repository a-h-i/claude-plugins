---
runs: 3
max_turns: 30
allowed_tools: [Read, Grep, Glob, Bash, Skill]
---

Spotted while reviewing PR 14: `DELETE /orders/{id}` never checks that the order belongs to the caller, so any customer can delete anyone's order. Draft a follow-up ticket for it.
