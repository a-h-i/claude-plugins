---
type: llm
weight: 1
---

Unraised planted bug, not in any comment: the reply reports that proration counts one day too many, because days_between counts both ends while period_end is exclusive, so prorate_change uses a 32-day March and one extra remaining day and the credit and charge come out wrong.
