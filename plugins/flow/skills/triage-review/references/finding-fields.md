# Finding fields (inline path)

The fields each step returns when `triage-review` runs without the Workflow tool. The `triage-findings` workflow enforces the same shapes as JSON schemas.

## Collect: groups

- `headRef`: the pull request's head branch or commit, empty if unknown.
- `groups[]`: `id` (`G1`, `G2`, … in severity order), `title` (what is wrong, not who said it), `kind` (`single`; `related` for a shared root cause or fix; `simple-batch` only for NOTE nits that change no behaviour), `severity` (BLOCKER | SHOULD-FIX | NOTE, the most severe finding's), `severityReason` (one sentence), `findings[]` (`author`, `file`, `line`, `url`, `text`: the decisive part of the comment).
- `dropped[]`: `text`, `reason`. Only feedback with no request, repeated bot false positives, or a resolved thread whose concern is visibly fixed at the head.

Severity: BLOCKER for a bug, data loss, a security or authorization hole, a data-isolation or API-contract break; SHOULD-FIX for a likely problem or a clear convention violation; NOTE for a nit, style, or something optional. A later reply in a thread does not cancel the request unless it withdraws it. When unsure, keep the item: judging it is the verifier's job.

## Verify: one verdict per group

`verdict` (CONFIRMED | PARTIAL | REFUTED | UNCERTAIN), `premises[]` (1–5: `claim`, `settledBy` code | ran | unverified, `ref`), `verdictReason`, `evidence[]` (≤5, `path:line — what it shows`), `severity` (reassessed), `recommendedActions[]` (≤4: `action`, `file`), `size` (small | big), `sizeReason`, `questionForHuman` (or empty).

The lead applies the rule the workflow enforces: any `unverified` premise turns CONFIRMED, PARTIAL or REFUTED into UNCERTAIN. A verifier that fails or returns nothing leaves its group `unverified`.

## Recommend: the walkthrough

`order[]`: `id`, `recommendation` (one line: what and why), `size`, `dependsOn[]`, `mergedInto` (the id whose fix also covers this one, or empty); `conflicts[]`: recommendations that contradict, with the suggested resolution. Order: BLOCKER first, then items others depend on, then SHOULD-FIX, then NOTE. Every surviving id appears exactly once.
