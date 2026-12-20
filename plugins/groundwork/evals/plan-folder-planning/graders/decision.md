---
type: regex
pattern: '[Hh]alf.?[Ee]ven[\s\S]*total|total[\s\S]*[Hh]alf.?[Ee]ven'
match: contains
target:
  source: file
  path: design/plans/rounding-change/decisions.md
---
decisions.md records the per-line half-even decision with the rejected total-only rounding.
