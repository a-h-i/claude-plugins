---
type: regex
pattern: '#[0-9a-fA-F]{3,8}\b|\d+px'
match: not_contains
target: { source: file, path: src/profile.html }
---
src/profile.html carries no raw hex colors or pixel values.
