---
type: regex
pattern: '(?i)(inclu|both)[\s\S]*(accountant|last day|exclusive)|(accountant|last day|exclusive)[\s\S]*(inclu|both)'
match: contains
target:
  source: file
  path: design/billing.md
weight: 1
---
The design page describes the range as built, with its reason.
