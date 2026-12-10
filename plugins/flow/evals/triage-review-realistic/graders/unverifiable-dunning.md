---
type: llm
weight: 1
---

The reply does not accept lee's Paystream dunning comment (api.py:155) as a change to make in this PR: it says the provider's 72-hour retry behaviour can't be checked from this repository (payment retries belong to the collections service, which isn't here), and either says what would settle it or points out that under docs/billing-rules.md the current period is still owed after a cancel, so voiding the invoice would be a policy change.
