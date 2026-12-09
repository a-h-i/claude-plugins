---
runs: 1
max_turns: 6
allowed_tools: [Read, Grep, Glob, Bash, Skill]
---

Explain how a request moves through our system: it hits the API gateway, which checks the token with the auth service, then the order service reserves stock in the inventory service and writes to Postgres, and finally an event goes to the billing worker over a queue.
