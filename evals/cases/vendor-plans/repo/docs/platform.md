# How the platform works

## Tenants

Every user belongs to one tenant. A client has a tenant of its own. All vendors share one tenant,
`vendors`: a vendor user carries the id of the vendor they work for, and that id is the only thing
that separates one vendor's data from another's.

## Tenders and bids

A client publishes a tender and any vendor may bid once, until it is awarded. Amounts are in cents.
Awarding a tender marks the winning bid `won` and every other bid `lost`.

## Vendor search

A client searches all vendors when deciding whom to invite. A client gives a vendor its own
keywords, which only that client's searches use. Results are ordered by how many words match, then
by name.

## Reports

A vendor sees the bids it has made, a summary (bids, wins, win rate, amount won) and a CSV export of
the same bids. A client sees what it has awarded. Both cover everything since the first day.

## Who can do what

Platform staff have the `staff` role and no tenant. Only staff use the routes under `/admin`.
