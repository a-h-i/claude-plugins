---
type: regex
pattern: '\| # \| Item \| Threads \| Kind \| Holds at head\? \| Recommendation \| My reply \| Status \| Link \|[\s\S]*BLOCKER'
match: contains
target:
  source: file
  path: design/work/review/pr-9.md
---
The list is at design/work/review/pr-9.md with a BLOCKER row.
