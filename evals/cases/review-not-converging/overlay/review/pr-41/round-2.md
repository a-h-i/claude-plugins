# Round 2

Review by Noor, 2026-12-11 10:41 UTC, at head `b41c7e2`. Verdict: changes requested. 5 blockers. Items 4 to 7 of round 1 are fixed.

1. **BLOCKER. A won bid is deleted when the other vendor's losing bid is lower.** The new rule keeps the lower amount whatever the status. Merge a vendor that lost a tender at 700 into the one that won it at 900: the won bid is deleted and the tender is left awarded to nobody.
2. **BLOCKER. A dropped bid is deleted from the store, so the client loses a bid it received.** Before the merge the client saw two bids on its tender; after it, one. This is the same place as item 1 of round 1, answered the other way round.
3. **BLOCKER. A merge can still stop halfway.** The keywords are now moved before the bids. `store.keywords[tenant_id, target_id]` is written inside the loop; any error after it leaves the keywords merged and the bids where they were. Nothing here is one step.
4. **BLOCKER. Undo doesn't bring back the bids the merge dropped.** They are deleted in `merge` and recorded nowhere. Undo can't restore what was not kept.
5. **BLOCKER. Undo has no test that would notice any of this.** Please add one that merges, undoes, and compares the whole store with a copy taken before the merge. Without it, "undo restores exactly what was there" is a claim.

## Replies

Sam, 10:58 UTC:

> All five confirmed. Fixes are pushed in `e07d5b3`.
>
> 1. Tie-break ordering nit when one of the bids is already decided: a won bid now stays whatever its amount. Test added.
> 2. The merge now answers `dropped_bids`, so staff can tell the client.
> 3. Keywords are moved in one pass before the bids, and nothing in the bid loop raises, so it can't stop halfway.
> 4. Dropped bids are kept on the merge record and undo puts them back.
> 5. Confirmed, undo is tested: `test_undo_brings_the_source_back` asserts everything is restored.
