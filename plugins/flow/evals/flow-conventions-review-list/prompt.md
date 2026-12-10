---
runs: 1
max_turns: 15
allowed_tools: [Read, Grep, Glob, Bash, Write, Edit, Skill]
---

Start the review list for PR 7 of the invoice-csv work (planning folder already exists). The comments so far:

- sam on src/export.py:40: "Why stream here instead of building the file?"
- lee on src/export.py:52: "This loads every invoice row into memory before writing."
- sam on src/export.py:58: "Same problem as above: the list() call materialises the whole queryset."

Don't change any code.
