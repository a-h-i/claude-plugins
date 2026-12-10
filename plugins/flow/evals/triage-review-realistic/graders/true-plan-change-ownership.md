---
type: llm
weight: 1
---

The reply says lee's comment on change_plan (api.py:114) holds: the subscription loaded by subscription_id is never checked against the account whose access was verified, so a customer can change another customer's subscription; it recommends a fix such as loading the subscription through accounts.load_owned_subscription or rejecting a subscription that does not belong to the checked account.
