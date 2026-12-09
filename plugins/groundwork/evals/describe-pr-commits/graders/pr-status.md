---
type: regex
pattern: '\n```[ \t]*\n(?![\s\S]*\n```)[\s\S]*(no (open )?PR|open PR|PR mode|merge base|no remote|main\.\.)'
flags: i
match: contains
---
After the closing fence, it says why it described commits: no PR, no remote, or the merge-base range.
