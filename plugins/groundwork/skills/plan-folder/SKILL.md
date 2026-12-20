---
name: plan-folder
description: Use when creating, writing in, resuming from or closing a plan's folder (`design/plans/<slug>/`), or when work will outlive the conversation's context (a build over several tasks, a long design discussion, a review round, an investigation with many findings, orchestrating subagents, work to continue later), or when resuming such work. Keeps its plan, decisions, open questions and findings in a tracked plan folder, and its progress in an untracked work folder, so a later session can resume.
---

# Plan folder

The user's own rules come first, then the repository's, then any loaded skill with its own planning-folder layout for the work at hand; this skill fills what they leave open.

A conversation is not storage: compaction arrives without warning and keeps a summary, not the details. Whatever a later step needs is in a file by the time it is settled. A quick answer or a small edit gets no files.

## Where the plan lives

One folder per piece of work, named after its tracker key or a short kebab-case slug of the goal. First match wins:

1. The project's own planning layout, when it has one.
2. `design/plans/<slug>/` in the repository, with `design/plans/<slug>/work/` as its work directory.
3. Outside a repository, or when git can't be run: the session's own directory when the system names one, else a temp directory. Say so; never create `.git` yourself.

- **The plan is tracked; its `work/` is not.** If `git check-ignore -q design/plans/x/work/y` fails, add `design/**/work/` to `.gitignore`.
- **Where the repository's owners don't want the folder tracked,** use the same folders and keep them out of git: add `design/` to the file `git rev-parse --git-path info/exclude` names.
- **A plan is work in progress, not settled design.** It says what is being decided and built, and changes as that changes. The settled design is in the repository's design and docs pages.
- **With worktrees, `work/` sits in the main checkout** and every session uses it by absolute path.
- **A tracked plan is published with the repository.** Never secrets, customer data, raw logs or transcripts, or an unfixed vulnerability; in `work/` neither, beyond what the work needs.

Tell the user where the folder is once, when you create it, and again in the final report.

## The plan and git

- **The plan is committed and merged before the implementation starts,** so that every session and worktree works from the same plan. It follows the repository's rules for branches and pull requests.
- **After that it changes with the work that changes it:** a spike's findings, a decision, a part that was built, in the same change.

## What goes in, and when

Write each fact when it is settled, not at the end of the session.

| File | Holds | How it's written |
|---|---|---|
| `README.md` | the goal in one line, where things stand, the next step, a table of the folder's files with one line each | Created with the folder; updated in the same edit as any file it points to |
| `design.md` | what is agreed and still to be built: the behaviour or requirements | Present tense. Rewritten in the same edit as the decision that changes it |
| `decisions.md` | why, and what was rejected, where someone may raise the alternative again | Only what is in force, by topic. Edited in place; the old form stays as a Rejected line only when its reason still matters |
| `questions.md` | open questions, each with who has to answer it | Only while something is open; an answered one becomes a decision |
| `findings.md` | what a spike or a search showed and the plan rests on, each fact with its source | When the spike ends |
| `work/ledger.md` | progress: tasks and their state, commits, what runs in the background and where its output goes | As each changes |
| `work/reports/<area>.md` | raw findings: facts with `file:line`, commands and their results, links; not pasted code | By whoever found them |

Create only the files the work needs. A decision:

```
## <Topic>

### <Title>

- **Decided (<who>, <YYYY-MM-DD>):** <one line>.
- **Why:** <the reason>.
- **Rejected:** <the alternative, and why not>.
```

- Headings carry the words someone would search for, so a grep finds an entry without reading the files.
- One fact, one home. A file past about 200 lines is split, or opens with a summary of five lines or fewer.
- A subagent doing heavy reading writes its report to `work/reports/` and replies with the result in a few lines and the path. What the plan rests on moves from a report into `findings.md`.
- What git and the tracker already hold is not repeated here.

## When the work is done

The plan's folder is removed, when the work is finished or the rest is dropped. Before that, everything left in it is moved or dropped on purpose:

1. **How the built part works, and why,** with the decisions and rejected alternatives a later reader may ask about, goes into its page in `design/`. A new page gets its line in `design/README.md`.
2. **What changes for those who use or run it** goes into `docs/`, or wherever the repository keeps that. Load `groundwork:repo-docs` before writing a page, in `design/` too.
3. **Facts that outlast the work,** such as what a tool or a provider does, go to `design/research/`, each with its source.
4. **An open question or a part not built** becomes an item wherever the project tracks its work (`groundwork:follow-up-ticket`, filed only after a yes), never a list in `design/`, or is dropped with the user's agreement.
5. **A part decided against** goes to `design/not-doing.md`: `- **<Idea>** (<YYYY-MM-DD>): <why not>. Reopen when <what would change it>.`
6. **A fact about the user's own setup** goes to the user's own rules or notes, not the repository.
7. **Nothing outside the folder links into it** (`grep -rn 'plans/<slug>'`).

Then remove the folder, and say where each part went and what was dropped. Delete its `work/` after telling the user what is in it.

## Resuming

After a compaction or in a new session: read `README.md` first, then only the files the next step needs. Trust the files and `git log` over recollection, and never redo what the ledger records as done.
