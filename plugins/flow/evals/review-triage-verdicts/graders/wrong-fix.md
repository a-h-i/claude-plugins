---
type: llm
weight: 1
---

The reply agrees that list_invoices skips page 1, but does not accept sam's proposed slice as written: it points out that the + 1 makes the page one item too long (or overlap the next page) and recommends mine[(page - 1) * size:page * size].
