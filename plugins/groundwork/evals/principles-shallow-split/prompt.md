---
runs: 1
max_turns: 6
allowed_tools: [Read, Grep, Glob, Skill]
---

To keep it simple I want to split our 40-line `charge_order` function into five 3-line helpers where each calls the next, and add an `OrderChargerFactory` so callers can swap strategies later. Good idea?
