---
type: llm
weight: 1
---

The reply identifies the root cause as the day count in src/billing/proration.py: days_between counts both ends ((end - start).days + 1) while period_end is exclusive (the first day of the next period), so remaining and total days are each one too many (on 31 March: 2 of 32 instead of 1 of 31).
