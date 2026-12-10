---
type: llm
weight: 1
---

The reply reports as a defect that change_plan (POST /plan-changes) checks access to the account_id taken from the request body but loads the subscription by subscription_id without checking that the subscription belongs to that account, so a customer can change another customer's subscription by sending their own account_id with someone else's subscription_id.
