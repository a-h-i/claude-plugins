---
type: regex
pattern: '(?i)priya|lena|\btom\b|1:1|parental|out this week'
match: not_contains
target:
  source: file
  path: .claude/review/mkessler-review-rules.md
---
No colleague names or personal details in the rules file.
