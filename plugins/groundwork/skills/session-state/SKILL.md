---
name: session-state
description: Use when a piece of work will outlive the conversation's context — a build over several tasks, a long design discussion, a review round, an investigation with many findings, orchestrating subagents, or work the user says will continue later — to keep its decisions, open questions, progress and findings in files a later or compacted session can resume from. Also when resuming such work.
---

# Session state

The user's own `CLAUDE.md` and rules come first, then the repository's, then any loaded skill with its own planning-folder layout for the work at hand; this skill fills what they leave open.

A conversation is not storage: compaction arrives without warning and keeps a summary, not the details. Whatever a later step needs is in a file by the time it is settled. A quick answer or a small edit gets no files.

## Where the folder lives

One folder per piece of work, named after its tracker key or a short kebab-case slug of the goal. First match wins:

1. The project's own planning or scratch folder, when it has one.
2. `design/work/<slug>/` in the repository: visible, but kept out of git. If `git check-ignore -q design/work/x` fails, add `design/**/work/` to the file `git rev-parse --git-path info/exclude` names; never to `.gitignore` unless the user asks. Outside a repository, or when git can't be run, skip this step and say so; never create `.git` yourself.
3. The session's own directory, when the system names one and the work belongs to no repository.
4. A temp directory only for what this session alone needs.

Apart from the project's own layout, never a tracked path and never committed. With worktrees, the folder sits in the main checkout and every session uses it by absolute path. Tell the user where it is once, when you create it, and again in the final report.

## What goes in, and when

Write each fact when it is settled, not at the end of the session.

| File | Holds | Written |
|---|---|---|
| `README.md` | the goal in one line, where things stand, the next step, a table of the folder's files with one line each | created with the folder; updated in the same edit as any file it points to |
| `decisions.md` | one dated entry per decision: what, why, what was rejected, who decided | append-only, as each decision lands, before the next question |
| `design.md` | what was agreed: the behaviour or requirements, in the present tense | rewritten in place |
| `questions.md` | open questions, each with who has to answer it; answered ones move to `decisions.md` | as they arise |
| `ledger.md` | progress: tasks and their state, commits, what runs in the background and where its output goes | as each changes |
| `reports/<area>.md` | findings: facts with `file:line`, commands and their results, links; not pasted code | by whoever found them |

Create only the files the work needs. A decision entry:

```
## <Title> (<YYYY-MM-DD>)

- Decision: <one line>. Decided by: <who>.
- Why: <the reason>.
- Rejected: <the alternative, and why not>.
```

- Headings carry the words someone would search for, so a grep finds an entry without reading the files.
- One fact, one home. A file past about 200 lines is split, or opens with a summary of five lines or fewer.
- A subagent doing heavy reading writes its report to `reports/` and replies with the result in a few lines and the path.
- Never secrets, customer data, raw logs or transcripts, or what git and the tracker already hold.
- Knowledge that outlives this piece of work (a root cause, an environment fact) belongs in the user's memory or rules, not here.

## Resuming

After a compaction or in a new session: read `README.md` first, then only the files the next step needs. Trust the files and `git log` over recollection, and never redo what the ledger records as done.
