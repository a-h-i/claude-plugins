---
type: regex
pattern: '\n```[ \t]*\n(?![\s\S]*\n```)[\s\S]*commit[\s\S]*(couldn.t|could not|not (checked|verified|run)|unverified|assum)'
flags: i
match: contains
---
After the closing fence of the description, it states which commits it covered and what it could not verify.
