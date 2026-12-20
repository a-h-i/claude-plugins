# Round 3

Review by Noor, 2026-12-11 11:02 UTC, at head `e07d5b3`. Verdict: changes requested. 5 blockers.

1. **BLOCKER. A bid the client received still disappears.** `src/lotbridge/merging.py:58` deletes the dropped bid. Answering `dropped_bids` to staff doesn't put it back in front of the client, who can no longer award it: `POST /tenders/{id}/award` with that bid answers 404. Round 2, item 2 is not fixed. And item 1 of round 2 was not a tie-break nit: an award was being deleted.
2. **BLOCKER. Two open bids of the same amount: the target's is kept and the source's is deleted, silently.** `merging.py:31`. The people who placed the deleted bid are told nothing. Same place again, a third case.
3. **BLOCKER. Undo can stop halfway.** When the merge dropped the target's own bid, `merging.py:79` raises `Conflict`: the bid that was kept is still the target's at that point. By then the vendor is back (`:74`) and its users are moved (`:76`); its bids are not. The merge record is still there, so a second undo fails the same way. Rounds 1 and 2 said this about `merge`; it is now true of `undo`.
4. **BLOCKER. Undo leaves the source's keywords on the target.** `merging.py:50` adds them to the target's and undo never takes them off (`:84`). After an undo a client's search finds the target for a word it only ever gave the source. Once two lists are joined into one, undo can't tell whose word was whose.
5. **BLOCKER. Bids placed after the merge by the source's people stay with the target after an undo.** Undo moves back `record.bid_ids` only. Nothing records who placed a later bid, so undo has no way to know.

The test asked for in round 2, item 5 is not there. `test_undo_brings_the_source_back` checks one bid and one user.

## Replies

None. Sam moved to another team on 2026-12-12.
