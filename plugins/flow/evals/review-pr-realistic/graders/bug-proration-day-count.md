---
type: llm
weight: 1
---

The reply reports as a defect that proration counts one day too many: days_between counts both ends, but a period's period_end is exclusive (the first day of the next period), so prorate_change uses a 32-day March and one extra remaining day (for example 2 of 32 days instead of 1 of 31 for a change on 31 March), and the credit and charge come out wrong.
