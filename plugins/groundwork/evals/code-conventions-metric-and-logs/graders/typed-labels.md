---
type: llm
weight: 1
---

The fixed result values (success, failed, skipped) are a TypeScript enum or string union defined beside the counter in src/metrics.ts, and the recording call or helper takes that type rather than a bare string.
