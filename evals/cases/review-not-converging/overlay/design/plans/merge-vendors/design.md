# Design

Status: approved 2026-11-21

Outline: [outline.md](outline.md).

## Goals

- Staff merge any vendor into any other vendor.
- Nothing either vendor had is lost: users, bids, and the keywords clients gave them.
- A merge can be undone, and undoing it restores exactly what was there before.

## Architecture

A new module, `merging.py`, and two staff routes.

- `POST /admin/vendors/{vendor_id}/merge` with `{"into": <vendor id>}` moves the vendor's users, bids and keywords to the other vendor and removes it. It answers the merge's id.
- `POST /admin/merges/{merge_id}/undo` brings the vendor back with everything it had.
- The store keeps one record per merge with what it moved.
- Merging is one step: it happens fully or not at all.

## Iterations

1. **Merge and undo.** Outcome: support closes a "two accounts" request alone. Shown by: the demo moment.

## Left to the builder

Names inside the code, and the tests of the parts.
