---
name: repo-docs
description: Use when writing, changing, moving or removing a Markdown page in a repository's `docs/` or `design/` (a guide, runbook, procedure, troubleshooting or contributor page), when a code change makes a page wrong, or when asked to tidy, shorten, reorganize or audit a repository's documentation. Says where a page goes, what one page is for, whether it should exist, and how it stays true and short. Plans are flow:flow-conventions; moving design docs and plans into `design/` is flow:design-folder.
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

## What a page is for

Documentation describes the system as a whole: what it is, how its parts fit, how to use it and how to work on it. That is what no single file can say. What one file does, the file says: its header, its tests, its comments.

- **One purpose per page,** such as how to write a test, the release flow, how the packages are tested, what the CI workflows do, or the conventions for hooks. A purpose is a subject, not a number of facts. The first sentence states it and who reads it; a page whose opening needs an "and" is two pages.
- **Outcome, usage and guidelines, not the code's workings.** A sentence that would change after a refactor that keeps the behaviour is coupled to the code: cut it, or move it into the code.
- **Patterns, not inventories.** A page on tests says how tests are written here and why, with an example; it doesn't list every test, check or job. A list that only repeats the code is generated, or is a link to where it is defined.
- **A quirk of one file lives in that file,** where a reader looks when it fails: its header, or the test. A page keeps what spans files or what no file can show, such as what the tests can't prove.
- **Readable in one sitting.** Short sentences, one idea to a bullet, the page's point on its first screen. Dense is as bad as long, for people and for models.

## Should it be written?

Name the reader and the purpose, and what they can't get from the code, `--help`, a file's header or the tool's own documentation. If there is nothing, don't write it; say so when the user asked for it, and what the reader can use instead.

1. **Look for the page whose purpose this is,** and change that one. A new page is for a purpose no page has.
2. **One home for each fact.** Elsewhere, a link.

## Writing it

- Present tense, no history.
- A rule names what enforces it; a choice carries its reason.
- A step is the command, the result that means it worked, and where to look if it didn't.
- **Steps come from a real run.** Where nobody has run them, the page says so at the top.
- **Rewrite the section you change,** don't add a paragraph to it. Cut what the change made redundant.
- **Past about 1,500 words,** look again: cut it, or split it if it has two purposes. Not a limit, and generated pages don't count.

## When code changes

The change that alters behaviour fixes the pages, in the same pull request. Search `docs/`, `design/` and the READMEs for each name, command, default and path it touches, and for the behaviour in plain words, and read what comes back: a page goes stale in what it says more often than in the paths it names. Remove the page when its subject is gone.

## Tidying

For a folder or a whole repository. Propose first; change nothing before the user's yes.

1. **List the pages** with their word counts, and who links to each. Leave out generated pages, changelogs and licences.
2. **Read every page in scope,** and check its claims against the code: the commands and steps first, then names, defaults and behaviour. Note each false claim with the page's line and the code's `file:line`, and each place two pages disagree. Where the code may be the side that is wrong, ask. What the repository can't settle is listed as not checked.
3. **Name each page's purpose,** then give it one verdict: keep, trim, split, merge into another, move, or delete. A page with several purposes is split; what serves none of them goes. For what two pages share, name the one that keeps it: the page whose reader needs it to act. One-off work (a finished migration, an audit, an incident already closed) is deleted once its lasting facts have a page.
4. **Report:** what is wrong, starting with what would make a reader do the wrong thing, then the verdicts as a table with the words before and after, and for each cut what goes and where the reader finds it instead. Say what was not checked.

**Cut what no longer holds, and what a reader can get elsewhere.** A rule, a reason or a trap that still holds is never lost: it stays, or moves into the file it concerns. Check in the code that it no longer holds before cutting it. Before cutting, open the place that is said to hold it, and check that the reason is there and not only the rule. When unsure, keep the line and list it as a question.

**On a yes,** on a branch of its own: false claims first, then moves with `git mv`, then cuts, each in its own commit. Fix every link, script, check and site index that names an old path or heading. Show what was removed.
