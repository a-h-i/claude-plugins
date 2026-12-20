# The review list

One list per pull request, at `design/plans/<name>/work/review/pr-<number>.md`. Each round extends the existing file: never start a new one, never renumber.

```
# PR #<number> review

| Reviewer | State |
|---|---|
| <login> | changes requested / approved / commented |

| # | Item | Threads | Kind | Holds at head? | Recommendation | My reply | Status | Link |
|---|---|---|---|---|---|---|---|---|
| 1 | <what, not who> | <reviewer, file:line, link>; … | question / change / out of scope | yes / no | <yours> | <the text to post> | open / answered / done in <sha> / replied | <decision or spec> |

Confirmed sound: <what a review checked and found right>; …

## 1. <item>
<the finding, the options, a recommendation; once decided, the decision and its reason, until decisions.md has it>
```

- **One row per root cause,** listing every thread that raises it, across rounds: a finding in round 3 with the cause of one in round 1 joins that row, with its round. A row with threads from several rounds is a sign the loop is not converging.
- **Item** opens with the severity (BLOCKER, SHOULD-FIX or NOTE) when it comes from a review of the code; its section holds the finding in `groundwork:handoff`'s format.
- **Kind:** a *question* gets an answer, not a change, unless the user decides otherwise; *out of scope* gets a reply saying where it is handled, and a separable problem becomes a follow-up (`groundwork:follow-up-ticket`, filed only after a yes).
- **Holds at head?** is checked against the head commit: CONFIRMED, REFUTED, or UNCERTAIN with the premise nobody could check.
- A reply that pushes back on a done or answered row reopens it; its earlier status and reply stay visible.
- A reply cites the commit when it answers a change.
