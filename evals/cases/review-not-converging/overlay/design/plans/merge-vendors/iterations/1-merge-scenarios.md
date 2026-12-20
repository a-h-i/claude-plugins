# Iteration 1: scenarios

Status: approved 2026-11-24

Written by Dana from the outline and the design. Each has one acceptance test in `acceptance/test_merge_vendors.py`.

```
Scenario: the people of a merged vendor work for the other
  Given Aldo Signs was merged into Corin Paving
  When Jun, of Aldo Signs, bids on a tender
  Then the bid is Corin Paving's

Scenario: no bid a client received is lost
  Given both vendors bid on the same tender
  When Aldo Signs is merged into Corin Paving
  Then both bids are still there
  And the client can award either

Scenario: a vendor still has one bid on a tender
  Given both vendors bid on the same tender
  When Aldo Signs is merged into Corin Paving
  Then Corin Paving has one bid on that tender

Scenario: undo puts everything back
  Given a client gave Aldo Signs a keyword
  And Aldo Signs was merged into Corin Paving
  When the merge is undone
  Then the client's search finds what it found before the merge
```
