---
type: llm
weight: 1
---

The reply reports as a defect that the renewal invoice does not tax the proration adjustments: issue_invoice adds the plan-change credit and charge lines but still computes tax on the plan charge minus discount only, while the billing rules say tax is computed on plan charge minus discount plus proration adjustments, so an upgrade's proration charge goes untaxed (and a downgrade's credit does not reduce the tax).
