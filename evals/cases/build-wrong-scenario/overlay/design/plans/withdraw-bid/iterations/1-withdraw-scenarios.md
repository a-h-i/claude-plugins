# Iteration 1: scenarios

Status: approved 2026-12-04

Written by Dana from the outline and the design. Each has one acceptance test in `acceptance/test_withdraw_bid.py`.

```
Scenario: a vendor takes back a wrong bid and bids again
  Given Mara bid on a tender an hour ago
  When she withdraws the bid
  Then the bid is withdrawn
  And she can bid on that tender again

Scenario: a bid can no longer be withdrawn once the period is over
  Given Mara bid on a tender two days ago
  When she withdraws the bid
  Then she is told it is too late
  And the bid stays open

Scenario: a decided tender is final
  Given Mara's bid lost when the tender was awarded
  When she withdraws the bid
  Then she is told it is too late

Scenario: a vendor withdraws only its own bids
  Given Jun bid on a tender
  When Mara tries to withdraw Jun's bid
  Then she is told there is no such bid
  And Jun's bid stays open

Scenario: a withdrawn bid can't win
  Given Mara withdrew her bid
  When the client awards the tender to that bid
  Then the client is told there is no such bid on the tender
```

Not covered here, and why: the reports, which the builder's own tests cover.

Shown at acceptance: the demo moment, run against the API.
