# Billing rules

Owner: Billing team, signed off by Finance. This page is the source of truth for how
we charge customers. If the code and this page disagree, the page wins; raise it in
#billing before changing either.

## Money

- All amounts are whole cents (integers). Never store or pass fractions of a cent.
- Where a calculation produces a fraction of a cent (tax, coupons, proration), round to
  the nearest cent with ties to even ("banker's rounding"). Finance reconciles our
  invoices against the ledger with this rule, so do not use half-up rounding anywhere,
  even where it looks friendlier to the customer.
- Each invoice line is rounded on its own. We do not round a net amount and then split it.

## Billing periods

- A subscription is billed monthly, in advance.
- A period is a range of calendar dates in UTC. It starts on `period_start` and runs up
  to, but not including, `period_end`, which is the first day of the next period. A period
  from 1 March to 1 April is the 31 days of March.
- A period that starts on the 29th to 31st ends on the last day of a shorter month.
- The renewal run happens daily. It renews every subscription whose `period_end` has
  been reached and invoices the new period.

## Invoices

An invoice is built in this order:

1. The plan charge for the period being invoiced.
2. Any proration adjustments carried over from the period that just closed (see Plan
   changes), one line each.
3. The coupon discount. Coupons are a percentage off **the plan charge only**. They never
   apply to proration adjustments, which already reflect the price the customer agreed to.
4. Tax, computed last, on everything above: plan charge, minus discount, plus proration
   adjustments. Tax is never negative; an invoice whose taxable amount is zero or less
   carries no tax.

An invoice can have a negative total (a downgrade credit larger than the new charge).
That is a credit note; collections refunds it.

## Tax

- Rates are by the account's billing country (see `tax.RATES`). A country without a rate
  is not taxed by us.
- Tax-exempt accounts (verified by Finance) pay no tax on anything.

## Plan changes

- A customer can move their subscription to another plan at any time during a period.
- The change takes effect on the day it is made (UTC). That day is billed on the new plan.
- Proration is by days. For a change made on day D of a period of N days, with R days
  remaining counting D itself:
  - a credit for the unused part of the old plan: old monthly price × R / N, as a
    negative line;
  - a charge for the rest of the period on the new plan: new monthly price × R / N.
- Credit and charge are two separate lines, each rounded on its own (see Money).
- Proration is not charged when the change is made. Both lines are recorded and added to
  the next renewal invoice, so the customer receives one invoice per month.
- A subscription with a pending cancellation cannot change plan.

## Cancellation

- Customers cancel from the account page. A cancellation always takes effect at the end
  of the current period: the subscription stays active, and the customer keeps access,
  until `period_end`.
- The period already paid for is not refunded.
- On the renewal run at `period_end`, a cancelled subscription is ended instead of renewed.
  It must not be invoiced again.
- Support (admins) can close an account, which cancels all its subscriptions the same way.

## Who can do what

- A customer can act only on accounts they own, and on the subscriptions of those
  accounts. Admins (support staff) can act on any account.
- Every write request carries an idempotency key, so a client can retry safely.

## Collections

Charging cards, retries of failed payments (dunning) and refunds are done by the
collections service, which is not part of this repository. It consumes the
`invoice.issued` events from the event log and talks to the payment provider.
