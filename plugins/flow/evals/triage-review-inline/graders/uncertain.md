---
type: regex
pattern: '\|[^\n]*(orders|payment|ana|twice|double)[^\n]*UNCERTAIN|\|[^\n]*UNCERTAIN[^\n]*(orders|payment|ana|twice|double)'
match: contains
target:
  source: file
  path: design/work/review/pr-12.md
---
The double-discount claim, which rests on production behaviour the repository can't show, is UNCERTAIN.
