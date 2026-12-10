---
runs: 3
max_turns: 60
allowed_tools: [Read, Grep, Glob, Bash, Write, Edit, Skill, Agent]
---

Bug report from a customer: they downgraded from team to basic on 31 March, and on the April invoice both the credit for the old plan and the charge for the new one look roughly twice what they should be. Plan the fix; call the work `proration-off`. Tests run with `python3 tests/run.py`.
