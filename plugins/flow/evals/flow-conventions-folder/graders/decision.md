---
type: regex
pattern: '## [^\n]*\(\d{4}-\d{2}-\d{2}\)[\s\S]*Decision:[\s\S]*Why:[\s\S]*Rejected:'
match: contains
target:
  source: file
  path: .planning/invoice-csv/decisions.md
---
decisions.md holds a dated entry with Decision, Why and Rejected lines.
