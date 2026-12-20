---
runs: 1
max_turns: 15
allowed_tools: [Read, Grep, Glob, Bash, Write, Edit, Skill]
---

We're starting work on letting customers export their invoices as CSV. This is my own repository and it has no ticket tracker; call the work invoice-csv. Set up its plan folder and record that we decided to stream the file rather than build it in memory, because accounts can have 100k invoices; we rejected a background job with an email link as too slow to build for now.
