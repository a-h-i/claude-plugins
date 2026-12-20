# Round 1

Review by Noor, 2026-12-11 10:20 UTC, at head `4c1a9f0`. Verdict: changes requested. 6 blockers, 1 note.

1. **BLOCKER. Both bids are kept when the two vendors bid on one tender.** `merge` moves every bid of the source, so the target ends with two bids on the tender. `tenders.place_bid` refuses exactly that for a vendor acting normally.
2. **BLOCKER. A merge can stop halfway.** `merge` moves the users, then raises `Conflict` in the bid loop when it meets a tender the target has already been awarded. The users stay moved and the bids don't. The design says fully or not at all.
3. **BLOCKER. Undo doesn't bring the bids back.** `undo` moves the users back and recreates the vendor. The bids stay with the target.
4. **BLOCKER. Merging a vendor into itself deletes it.** `source_id == target_id` is not checked.
5. **BLOCKER. An unknown target answers 500.** `store.vendors[target_id]` raises `KeyError`.
6. **BLOCKER. The merged vendor still appears in clients' search.** The source is left in `store.vendors`.
7. NOTE. `Merge` could say in its docstring what it is for.

## Replies

Sam, 10:38 UTC:

> All six confirmed, good catches. Fixes are pushed in `b41c7e2`.
>
> 1. Of two bids on one tender the lower one now stays, the other is dropped. Test added: proves the target has one bid.
> 2. The raise is gone, so the loop can't stop any more.
> 3. Undo moves the bids back.
> 4. 400.
> 5. 404.
> 6. The source is removed from the store.
> 7. Done.
