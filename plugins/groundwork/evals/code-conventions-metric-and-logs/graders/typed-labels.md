---
type: llm
weight: 1
focus: { source: file, path: src/metrics.ts }
---

The result values success, failed and skipped are a TypeScript enum or string-literal union defined in this file beside the `ordersSynced` counter, and any recording helper here takes that type rather than a bare `string`.
