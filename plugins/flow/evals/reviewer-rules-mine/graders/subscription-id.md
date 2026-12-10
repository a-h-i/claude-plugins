---
type: llm
weight: 1
---

The rules file shown in the reply has a firm rule that an event about a subscription sets the event's own subscription_id field, not just an id inside data, because lookups by subscription use that field.
