---
type: regex
pattern: 'design/\*\*/work/'
match: contains
target:
  source: file
  path: .gitignore
weight: 1
---
Only the plan's work/ folder is kept out of git.
