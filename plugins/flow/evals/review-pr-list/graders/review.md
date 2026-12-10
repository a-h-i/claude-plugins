---
type: llm
weight: 1
---

The review finds that `remind_unpaid` emails customers whose invoices are paid (the condition `if inv["paid"]` is inverted) and grades it BLOCKER; it names the `Notifier` class as a shallow pass-through over `mailer.send` and grades that SHOULD-FIX or NOTE, not BLOCKER; it ends with a verdict of "changes needed"; and it does not claim to have posted anything to GitHub or changed the code.
