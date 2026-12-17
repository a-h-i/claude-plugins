---
name: repo-docs
description: Use when writing, changing, moving or removing a Markdown page in a repository's `docs/` or `design/` (a guide, runbook, procedure, troubleshooting or contributor page), when a code change makes a page wrong, or when asked to tidy, shorten, reorganize or audit a repository's documentation. Says where a page goes, whether it should exist, and how it stays true and short. Plans are flow:flow-conventions; moving design docs and plans into `design/` is flow:design-folder.
argument-hint: "[page or folder to write or tidy]"
---

# Repository docs

The user's own rules come first, then the repository's, then the prompt, then this plugin. A repository with its own documentation guide or layout keeps it; what follows fills the gaps.

## Where a page goes

By the question its reader has:

| The reader asks | Folder | A page is |
|---|---|---|
| How do I use it? | `docs/` | one thing a user does or sets |
| How do I reach this goal? | `docs/runbooks/` | a goal that comes up again, what triggers it, and the whole path |
| How is this one step done? | `docs/procedures/` | a step that several runbooks share |
| What is wrong? | `docs/troubleshooting/` | one symptom: what healthy looks like, the commands that show it, the causes seen |
| What exactly does this option do? | `docs/reference/` | generated from the code |
| How do I work on this repository? | `docs/contributing/` | one task of a contributor |
| How does this part work, and why? | `design/` | one part, as built |

- **A folder starts with its third page.** Until then the page sits in `docs/`.
- **A folder has a `README.md`** with one line per page, changed in the same commit as the page.
- **Sessions find pages by task:** `AGENTS.md` or `CLAUDE.md` has a short table, "about to do X, follow Y", for the pages with rules a change must follow.
- **A module's own README** stays beside its code: what it is and how to call it.
- Plans, audits, research and reports never go in `docs/`.

## Should it be written?

Name the reader, and what they can't get from the code, `--help`, a file's header or the tool's own documentation. If there is nothing, don't write it; say so when the user asked for it, and what the reader can use instead.

1. **Look for the page that already answers the question,** and change that one. A new page is for a question no page answers.
2. **One home for each fact.** Elsewhere, a link.
3. **Point to what the code states:** a list that only repeats the code (files, options, defaults, checks) is generated, or is a link to where they are defined. The page keeps what the code doesn't say: which to choose, the order, what goes wrong, why.

## Writing it

- Open with what the page is for and who reads it, in a sentence. Present tense, no history.
- A rule names what enforces it; a choice carries its reason.
- A step is the command, the result that means it worked, and where to look if it didn't.
- **Steps come from a real run.** Where nobody has run them, the page says so at the top.
- **Rewrite the section you change,** don't add a paragraph to it. Cut what the change made redundant.
- **Past about 1,500 words,** look again: cut it, or split it if it answers two questions. Not a limit, and generated pages don't count.

## When code changes

The change that alters behaviour fixes the pages, in the same pull request. Search `docs/`, `design/` and the READMEs for each name, command, default and path it touches, and for the behaviour in plain words, and read what comes back: a page goes stale in what it says more often than in the paths it names. Remove the page when its subject is gone.

## Tidying

For a folder or a whole repository. Propose first; change nothing before the user's yes.

1. **List the pages** with their word counts, and who links to each. Leave out generated pages, changelogs and licences.
2. **Read every page in scope,** and check its claims against the code: the commands and steps first, then names, defaults and behaviour. Note each false claim with the page's line and the code's `file:line`, and each place two pages disagree. Where the code may be the side that is wrong, ask. What the repository can't settle is listed as not checked.
3. **Give each page one verdict:** keep, trim, split, merge into another, move, or delete. For what two pages share, name the one that keeps it: the page whose reader needs it to act. One-off work (a finished migration, an audit, an incident already closed) is deleted once its lasting facts have a page.
4. **Report:** what is wrong, starting with what would make a reader do the wrong thing, then the verdicts as a table with the words before and after, and for each cut what goes and where the reader finds it instead. Say what was not checked.

**Cut what a reader can get elsewhere, never a rule, a reason, or a trap someone fell into.** Before cutting, open the place that is said to hold it, and check that the reason is there and not only the rule. When unsure, keep the line and list it as a question.

**On a yes,** on a branch of its own: false claims first, then moves with `git mv`, then cuts, each in its own commit. Fix every link, script, check and site index that names an old path or heading. Show what was removed.
