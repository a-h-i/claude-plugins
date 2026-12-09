---
type: regex
pattern: '```\s*\n[\s\S]*(commit|main\.\.)[\s\S]*(couldn.t|could not|not (checked|verified|run)|unverified|assum)'
flags: i
match: contains
---
After the description block, it states which commits it covered and what it could not verify.
