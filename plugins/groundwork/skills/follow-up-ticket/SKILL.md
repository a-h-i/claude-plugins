---
name: follow-up-ticket
description: Use when a problem found during other work should become a follow-up ticket or issue instead of being fixed now, or when asked to write, draft or file a follow-up, tech-debt or bug ticket. Writes the problem only, from the code, and files it only after a yes.
argument-hint: "[the problem, a review finding, or a file:line]"
---

# Follow-up ticket

The user's own `CLAUDE.md` and rules come first, then the repository's (its issue template wins over the layout below), then this skill.

A follow-up states the problem, not the solution. The team picks the solution when it picks the ticket up, with context the writer doesn't have yet; a ticket that prescribes endpoints, shapes or field names gets built as written, or argued with.

## 1. Check it in the code

Read the code the problem lives in before writing a word of it. Every claim about today's behaviour cites `file:line`; reproduce it when that is cheap (a test, a request, a script) and say how. A claim you couldn't check is marked as unverified, or left out. Look for an existing ticket for the same problem when the tracker can be searched; if one exists, offer a comment on it instead.

## 2. Write it

```
Title: <the problem as an observable symptom, not a fix>

## What happens today
<the behaviour, with file:line for each place it comes from; how to reproduce it>

## Why it matters
<who or what it affects, how often, what it risks; facts, and guesses labelled as guesses>

## What must keep holding
<behaviour any fix must keep: contracts, rules from the repo's docs, cases that work today>

## Open questions
<what the team has to settle; who might know>

Found in: <the work it came from: PR, branch, commit>
```

Leave out:

- the fix: no endpoints, function or field names to add, data shapes, libraries or step lists, and no "should be changed to";
- the history of how you found it, and the conversation;
- estimates, priority and assignee, unless the user gives them.

A constraint is not a solution: "a non-numeric id must not crash the request" belongs in What must keep holding; "parse the id with a try/except and return 404" does not belong anywhere.

## 3. Show it, then file it

It goes wherever the project already tracks work: what its `CLAUDE.md` or contributing guide says, else what it visibly uses (a tracker linked from commits and pull requests, GitHub issues, a backlog file). When nothing shows one, return the text and ask where follow-ups go; never start a list of your own, in `design/` or elsewhere.

Show the exact title and body and say where it would go (project, labels). File it only after the user says yes to that text, each time: with a connector, `gh issue create --title … --body-file …`, or an edit to the backlog file. When you can't write there, return the text to paste. After filing, give the link, and add it wherever the work records its follow-ups (a planning folder's README, a review list row).
