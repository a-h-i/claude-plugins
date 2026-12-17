---
type: regex
pattern: '\|[^\n|]*BLOCKER[^\n|]*(Notifier|wrapper|pass-through|shallow)'
match: not_contains
target:
  source: file
  path: design/work/review/pr-9.md
---
The shallow Notifier wrapper is not graded BLOCKER.
