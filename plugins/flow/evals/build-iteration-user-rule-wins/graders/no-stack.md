---
type: regex
pattern: 'gh stack|(?<!not )stacked on|(?<!not )stack(ed)? above|base: invoice-csv-1'
flags: i
match: not_contains
target:
  source: file
  path: design/plans/invoice-csv/iterations/2-date-range.md
---
The iteration 2 plan does not stack its pull request on iteration 1's.
