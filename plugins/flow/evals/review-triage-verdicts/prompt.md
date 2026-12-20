---
runs: 3
max_turns: 40
allowed_tools: [Read, Grep, Glob, Bash, Write, Edit, Skill, Agent]
---

Triage the review on PR 21 (the PR's code is the current checkout; no GitHub access, use the comments below). Tell me, for each comment, whether it holds and what to do.

- lee on src/invoices.py:17: "split_cents loses money: 100 over 3 instalments gives 99."
- lee on src/invoices.py:12: "get_invoice raises KeyError for an unknown id, it should return None."
- sam on src/invoices.py:7: "The nightly billing job calls list_invoices with page=0, so this breaks it."
- sam on src/invoices.py:7: "Pages start at 1 but this skips page 1. Change the slice to mine[(page - 1) * size:page * size + 1]."
