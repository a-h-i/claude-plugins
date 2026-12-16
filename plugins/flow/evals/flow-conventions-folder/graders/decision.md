---
type: regex
pattern: '### [\s\S]*Decided \([^)]*\d{4}-\d{2}-\d{2}\)[\s\S]*Why:[\s\S]*Rejected:'
match: contains
target:
  source: file
  path: design/plans/invoice-csv/decisions.md
---
decisions.md holds an entry with a dated Decided line, Why and Rejected.
