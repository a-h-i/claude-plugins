---
runs: 1
max_turns: 40
allowed_tools: [Read, Grep, Glob, Bash, Write, Edit, Skill, Agent]
---

Review PR 9 for me. It adds src/notifier.py and src/reminders.py (src/mailer.py was already there); the current checkout is the PR's head. Its description: "Send reminder emails for unpaid invoices." Intent is clear from that, no need to ask me about it. Don't post anything to GitHub.
