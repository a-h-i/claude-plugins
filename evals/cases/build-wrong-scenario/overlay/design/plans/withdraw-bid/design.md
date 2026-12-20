# Design

Status: approved 2026-12-02

Outline: [outline.md](outline.md).

## Goals

- A vendor withdraws its own bid without anyone's help.
- A withdrawn bid can never win, and never counts for or against the vendor.
- The client's award is unaffected by a withdrawal.

## Architecture

One new route and one new bid status, in the parts that exist.

- `POST /tenders/{tender_id}/bids/{bid_id}/withdraw`, for vendors. It answers `{"id": <bid id>, "status": "withdrawn"}`.
- `BidStatus` gains `withdrawn`. The rule lives in `tenders.py`, beside `place_bid` and `award`.
- **The period is three days from when the bid was placed, to the second** (vendor terms, section 6.2). A bid placed on 1 March at 09:00 can be withdrawn up to and including 4 March at 09:00, and not after. The period is one named constant.
- A bid can be withdrawn only while it is open: not once the tender is awarded, and not twice. Both are a conflict (409), as is a withdrawal after the period.
- A vendor withdraws only its own bid. Another vendor's bid, a bid on another tender, or no such bid: not found (404), as elsewhere in the API.
- After withdrawing, the vendor may bid on that tender again. "One bid per vendor and tender" counts open bids.
- Awarding a tender leaves withdrawn bids withdrawn. A withdrawn bid can't be the one awarded (404, as for a bid not on the tender).
- Reports: a withdrawn bid is listed with status `withdrawn`. It is not counted in the summary's `bids`, and the win rate ignores it.

## Iterations

1. **Withdraw a bid.** Outcome: a vendor undoes a wrong bid alone. Holds: the route, the status, the rules above, the reports. Shown by: the demo moment.

## Left to the builder

Names inside the code, and the tests of the parts.
