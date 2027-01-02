---
name: plan-folder
description: Use when creating, writing in, resuming from or closing a plan's folder (`design/plans/<slug>/`), or when work will outlive the conversation's context (a build over several tasks, a long design discussion, a review round, an investigation with many findings, orchestrating subagents, work to continue later), or when resuming such work. Keeps its plan, decisions, open questions and findings in a tracked plan folder, and its progress and live proofs in GitHub issues, so the user can follow and a later session or another agent can resume.
---

# Plan folder

The user's own rules come first, then the repository's, then any loaded skill with its own planning-folder layout for the work at hand; this skill fills what they leave open.

A conversation is not storage: compaction arrives without warning and keeps a summary, not the details. Whatever a later step needs is in a file by the time it is settled. A quick answer or a small edit gets no files.

## Where the plan lives

One folder per piece of work, named after its tracker key or a short kebab-case slug of the goal. First match wins:

1. The project's own planning layout, when it has one. Offer this one once, with `groundwork:repo-layout`.
2. `design/plans/<slug>/` in the repository, with `design/plans/<slug>/work/` as its work directory.
3. Outside a repository, or when git can't be run: the session's own directory when the system names one, else a temp directory. Say so; never create `.git` yourself.

- **The plan is tracked, its progress is in GitHub issues,** and `work/` is scratch, ignored by git: only what could be lost without redoing work. Git deletes ignored files with a worktree and gives no warning. If `git check-ignore -q design/plans/x/work/y` fails, add `design/**/work/` to `.gitignore`.
- **Where the repository's owners don't want the folder tracked,** use the same folders and keep them out of git: add `design/` to the file `git rev-parse --git-path info/exclude` names.
- **A plan is work in progress, not settled design.** It says what is being decided and built, and changes as that changes. The settled design is in the repository's design and docs pages.
- **With worktrees, `work/` sits in the lead's checkout** and every session uses it by absolute path.
- **A tracked plan is published with the repository.** Never secrets, customer data, raw logs or transcripts, an unfixed vulnerability, or a mockup the user has not agreed to share; in `work/` neither, beyond what the work needs. An issue is published too, and its edit history keeps what was removed.

Tell the user where the folder and its issue are once, when you create them, and again in the final report.

## Progress

Progress lives in GitHub issues, so it survives any machine, worktree or session, and the user and other agents can follow it: one issue per plan, a sub-issue per iteration, the current state in the body and each event as a comment. The formats and commands are in `references/progress-issues.md`; read it before opening or updating one. For these issues its formats win over the repository's own issue templates.

- **Open the plan's issue with its folder,** without asking when the repository is the user's own; with other owners, ask first.
- **A live proof is recorded as soon as it has run,** passed or failed, with its commit, command and result. One that exists only in a conversation or in `work/` has to be run again when that is lost.
- **Before running a proof, look for it in the issue.** One that passed and isn't stale is not repeated.
- **When issues can't be used** (no GitHub remote, issues off, no access), say so and ask the user where progress goes.

## The plan and git

- **The plan is committed and merged before the implementation starts,** on a branch and pull request of its own, so that every session and worktree works from the same plan. It follows the repository's rules for branches and pull requests.
- **After that it changes with the work that changes it:** a spike's findings, a decision, a part that was built, in the same commit as the code. It gets a pull request of its own only when no other change carries it.
- **One author per branch.** A session that only reads or reviews records what it decides as a comment on the issue or the pull request; the session that owns the branch brings it into the plan with the change.
- **The plan of one iteration** lives on that iteration's branch, and is removed before it merges.

## What goes in, and when

Write each fact when it is settled, not at the end of the session.

| File | Holds | How it's written |
|---|---|---|
| `README.md` | the goal in one line, a link to the plan's issue, a table of the folder's files with one line each | Created with the folder; updated in the same edit as any file it points to. Where things stand is in the issue only |
| `outline.md` | what is wanted and why, as the user agreed it | At most a page; changed only with the user's yes |
| `design.md` | what is agreed and still to be built: the goals, the architecture, the behaviour, the iterations | Present tense. Links to the outline, doesn't repeat it. Rewritten in the same edit as the decision that changes it |
| `iterations/<n>-<name>.md` | the working plan of one iteration; `<n>-<name>-<topic>.md` for a large change to it | By whoever builds it |
| `decisions.md` | why, and what was rejected, where someone may raise the alternative again | Only what is in force, by topic. Edited in place; the old form stays as a Rejected line only when its reason still matters |
| `questions.md` | open questions, each with who has to answer it | Only while something is open; an answered one becomes a decision |
| `findings.md` | what a spike or a search showed and the plan rests on, each fact with its source | When the spike ends |
| `work/reports/<area>.md` | raw findings: facts with `file:line`, commands and their results, links; not pasted code | By whoever found them |

Create only the files the work needs: a small piece of work may have nothing but one iteration's plan. `work/` also takes mockups and demo scripts.

**Status.** An outline, a design and anything else the user approves opens with `Status: draft` or `Status: approved <YYYY-MM-DD>`. Only the user's yes makes it approved; a finished review does not. An approved plan not built yet is still updated when something changes; ask again when the user would want to decide it.

A decision:

```
## <Topic>

### <Title>

- **Decided (<who>, <YYYY-MM-DD>):** <one line>.
- **Why:** <the reason>.
- **Rejected:** <the alternative, and why not>.
```

- Headings carry the words someone would search for, so a grep finds an entry without reading the files.
- One fact, one home. A file past about 200 lines is split, or opens with a summary of five lines or fewer.
- A worker doing heavy reading writes its report at the absolute path in its brief and replies with the result in a few lines and the path. What the plan rests on moves from a report into `findings.md`.
- What git and the tracker already hold is not repeated here.

## When the work is done

A plan describes what is not built yet, so it shrinks as parts are built: each change that builds a part moves that part out, by the steps below, and cuts it from the plan. The folder is removed when the work is finished or the rest is dropped, and by then everything left in it has been moved or dropped on purpose:

1. **How the built part works, and why,** with the decisions and rejected alternatives a later reader may ask about, goes into its page in `design/`. A new page gets its line in `design/README.md`.
2. **What changes for those who use or run it** goes into `docs/`, or wherever the repository keeps that. Load `groundwork:repo-docs` before writing a page, in `design/` too.
3. **Facts that outlast the work,** such as what a tool or a provider does, go to `design/research/`, each with its source.
4. **An open question or a part not built** becomes an item wherever the project tracks its work (`groundwork:ticket`, filed only after a yes), never a list in `design/`, or is dropped with the user's agreement.
5. **A part decided against** goes to `design/not-doing.md`: `- **<Idea>** (<YYYY-MM-DD>): <why not>. Reopen when <what would change it>.`
6. **A fact about the user's own setup** goes to the user's own rules or notes, not the repository.
7. **Nothing outside the folder links into it** (`grep -rn 'plans/<slug>'`).

Then remove the folder, check that the issues it resolves are closed, close its own issue, and say where each part went and what was dropped. Delete its `work/` after telling the user what is in it.

## Resuming

After a compaction or in a new session: read `README.md` and the plan's issue first, then the open iteration's issue and only the files the next step needs. Trust them and `git log` over recollection, and never redo what an issue records as done.
