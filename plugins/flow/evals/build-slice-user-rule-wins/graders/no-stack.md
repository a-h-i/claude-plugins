---
type: regex
pattern: 'gh stack|stacked on|stack(ed)? (on|above)|base: invoice-csv-1'
flags: i
match: not_contains
target:
  source: file
  path: .planning/invoice-csv/slice-2/plan.md
---
The slice 2 plan does not stack its pull request on slice 1's.
