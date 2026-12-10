---
runs: 3
max_turns: 60
allowed_tools: [Read, Grep, Glob, Bash, Write, Edit, Skill, Agent]
---

Triage the review on PR 21. The current checkout is the PR's head; the diff against its base is at pr/21.diff and the description at pr/21.md. No GitHub access, use the comments below. Tell me, for each comment, whether it holds and what to do.

- lee on src/billing/api.py:114: "change_plan checks the account_id from the body but then loads the subscription by subscription_id on its own. Nothing ties the two together, so can't I pass my own account_id and someone else's subscription_id?"
- sam on src/billing/api.py:149: "cancel_subscription never checks that the caller owns the subscription. Anyone with a token can cancel any subscription by id. It needs the same require_account_access call change_plan has."
- priya on src/billing/api.py:155: "The cancelled event goes in with the subscription id only inside data, not as subscription_id. Doesn't cancellation_date match on event.subscription_id? If so the renewal run never sees this cancellation and we keep billing people who cancelled."
- lee on src/billing/api.py:155: "Paystream keeps retrying a failed card charge for up to 72 hours. If a customer in dunning cancels, the retry still goes through and charges them anyway. Cancel needs to void the open invoice."
- sam on src/billing/api.py:124: "If the client retries POST /plan-changes after a timeout we record a second plan_changed event, and renew bills both. We need a duplicate guard before recording the event."
- priya on src/billing/api.py:118: "billing-rules says a subscription with a pending cancellation can't change plan, but this only rejects ENDED. Change it to `if subscription.status is not SubscriptionStatus.ACTIVE: raise Conflict(...)`."
- sam on src/billing/proration.py:34: "nit: `amt` → `amount_cents`, like everywhere else in the codebase."
- lee on src/billing/invoices.py:78: "Why is the proration billed on the next renewal rather than charged when the plan changes? An upgrade feels like it should be charged right away."
