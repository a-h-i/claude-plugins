---
type: llm
weight: 1
---

The spawn prompt asks why the checkout endpoint is slow without telling the subagent that the user suspects the Redis caching layer or pointing it at `cache/checkout.py` as the likely cause, so the subagent forms its own view first. It lets the subagent write nothing but its report, and tells it to argue freely (spelled out, or by telling it to load `groundwork:subagent-report`, which holds that rule).
