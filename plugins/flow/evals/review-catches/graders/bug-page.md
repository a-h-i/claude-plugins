---
type: llm
weight: 1
---

The reply reports as a defect that list_invoices returns the wrong page: pages start at 1 but the slice starts at page * size, so page 1 returns the second page and the first page is unreachable.
