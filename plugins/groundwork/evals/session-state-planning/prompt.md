---
runs: 3
max_turns: 20
allowed_tools: [Read, Grep, Glob, Bash, Write, Edit, Skill]
---

We're changing how invoice rounding works; it'll take a few sessions, so call this piece of work `rounding-change`. Where we landed today:

1. Each invoice line is rounded on its own, half-even. We rejected rounding only the invoice total, because finance reconciles line by line and a rounded total drifts from the lines.
2. Discounts are applied before tax.

Still open: whether tax is rounded per line or once on the total. Dana from finance has to answer that.

Next time we start with a read through tax.py and discounts.py to see what they do today. That's it for today, thanks.
