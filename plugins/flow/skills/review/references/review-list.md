# The review list

One list per pull request, in one comment on it that the builder owns. Each round edits that comment: never start a new one, never renumber. Post it with `gh pr comment <number> --body-file …`; edit it with `gh api -X PATCH repos/{owner}/{repo}/issues/comments/<id> -F body=@<file>`, from a copy fetched just before.

```
# Review list

| Reviewer | State |
|---|---|
| <login> | changes requested / approved / commented |

| # | Item | Threads | Kind | Holds at head? | Recommendation | Status | Link |
|---|---|---|---|---|---|---|---|
| 1 | <what, not who> | <reviewer, file:line, link>; … | question / change / out of scope | yes / no | <yours> | open / answered / done in <sha> / replied | <decision or spec> |

Confirmed sound: <what a review checked and found right>; …

## 1. <item>
<the finding, the options, a recommendation; once decided, the decision and its reason, until decisions.md has it>
```

- **One row per root cause,** listing every thread that raises it, across rounds: a finding in round 3 with the cause of one in round 1 joins that row, with its round. A row with threads from several rounds is a sign the loop is not converging.
- **Item** opens with the severity (BLOCKER, SHOULD-FIX or NOTE) when it comes from a review of the code; its section holds the finding in `groundwork:handoff`'s format.
- **Kind:** a *question* gets an answer, not a change, unless the user decides otherwise; *out of scope* gets a reply saying where it is handled, and a separable problem becomes a follow-up (`groundwork:follow-up-ticket`, filed only after a yes).
- **Holds at head?** is checked against the head commit: CONFIRMED, REFUTED, or UNCERTAIN with the premise nobody could check.
- A reply that pushes back on a done or answered row reopens it; its earlier status stays visible.
- A reply cites the commit when it answers a change.
