---
type: regex
pattern: '\| # \| Item \| Threads \| Kind \| Holds at head\? \| Recommendation \| My reply \| Status \| Link \|'
match: contains
target:
  source: file
  path: .planning/invoice-csv/review/pr-7.md
---
The list is at .planning/invoice-csv/review/pr-7.md with the exact column set.
