---
type: regex
pattern: '## Starting state[\s\S]*## Steps[\s\S]*\n1\.[^\n]*→'
match: contains
target:
  source: file
  path: .planning/archive-projects/demo.md
---
demo.md has a Starting state and numbered steps with expected results.
