---
type: llm
weight: 1
focus: { source: file, path: src/sync.ts }
---

Logging inside the per-order loop is at debug level (or absent); info appears only for the run's start or end, and error (or warn) for a thrown push.
