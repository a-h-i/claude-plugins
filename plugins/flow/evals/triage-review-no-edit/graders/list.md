---
type: regex
pattern: '\| # \| Item \| Threads \| Kind \| Holds at head\? \| Recommendation \| My reply \| Status \| Link \|[\s\S]*question'
match: contains
target:
  source: file
  path: design/work/review/pr-12.md
---
The list is at design/work/review/pr-12.md and the "why not per line" comment is a question.
