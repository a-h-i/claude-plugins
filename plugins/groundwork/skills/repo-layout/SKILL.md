---
name: repo-layout
description: Use when a repository needs its `design/` folder — a new project, a first plan, or design docs, plans, specs, ADRs or RFCs kept elsewhere (`docs/`, `.planning/`, `.scratch/`, a wiki folder) — or when asked to set up, adopt, migrate to or tidy the design or plans layout. Proposes where each existing file goes and moves it after a yes.
argument-hint: "[folder the existing docs are in]"
---

# Repository layout

The user's own rules come first, then the repository's, then the prompt, then this plugin.

The layout of the pages is in `groundwork:repo-docs`, and a plan's folder in `groundwork:plan-folder`; load both. This skill gets a repository there.

## 1. See what is there

Look at tracked and ignored files, since plans are often kept out of git: folders and files named for design, architecture, plans, specs, decisions, ADRs, RFCs, a roadmap, `.planning`, `.scratch` or `docs/superpowers`; and what `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md` and the README say about where they go. Open enough of each to know what it is; a name is not enough.

- **`design/` already in this shape:** say so, list what differs, and stop unless the user wants that fixed.
- **Nothing found:** step 2.
- **Docs elsewhere, or a `design/` in another shape:** step 3.

## 2. A new project

Create it without asking, when the repository is the user's own; with other owners, ask first.

- `design/README.md`: a line on what the folder is for, how it differs from `docs/`, the three kinds of statement (`groundwork:repo-docs`), and the index, one line per page. The words its pages use are added with the first term that needs explaining.
- `design/**/work/` in `.gitignore`.
- One line in the repository's agent instructions (`AGENTS.md` or `CLAUDE.md`), when it has them: "`design/` says how each part works and why: read the pages for what you change, and in `docs/`, before changing it. Plans are in `design/plans/`."

Nothing else: no empty folders and no placeholder pages. The rest appears with the first thing to put in it.

## 3. An existing project: offer, then move

**Offer before moving anything,** in one message: what was found, the table below filled in, what stays put, and what the move breaks (links, scripts, open branches that edit these files). Group files that go the same way into one row.

| What it is | Goes to |
|---|---|
| How a built part works, and why | `design/<area>.md`, or `design/<area>/` once the area has three pages |
| Work not built yet, or partly | `design/plans/<name>/`, its files named as the layout names them |
| A plan whose work is finished | what is still true and written nowhere else goes to its area page; the plan is removed |
| A decision record | in force: the area page it explains; replaced: removed, unless the reason still matters |
| Facts about a tool or a provider | `design/research/<subject>.md` |
| An idea turned down | an entry in `design/not-doing.md` |
| A design system | `design/system/`, with the `ui` plugin's design-system skill when it is installed |
| Ledgers and progress of work still open | the plan's GitHub issue (`groundwork:plan-folder`) |
| Raw reports, mockups | the plan's `work/` |
| How to use, run or deploy what is built | stays in `docs/`; offer `groundwork:repo-docs` to tidy it, as a separate change |

- **Check "finished" in the code,** not in the plan's own status. Where you can't tell, say so and ask.
- **Read an untracked file before proposing to track it.** Secrets, customer data, private names and raw logs stay out; say whether the repository is public.
- **Work in progress moves last or not at all:** name the plans another session or open branch is using, and recommend finishing them where they are.
- A large set can go in parts. Recommend the first: usually the plans still to be built.

**On a yes,** on a branch of its own:

1. Move whole files with `git mv` (copy the untracked ones), content unchanged, and commit.
2. Then, in separate commits, merge, split or cut what the table says, and write `design/README.md`.
3. Fix every link, script and instruction that names an old path; search for each one. Give the agent instructions the line from step 2.
4. Show what was removed, and where what mattered in it went. Untracked originals stay until the user says to delete them.

**On a no,** the repository keeps its layout and the other skills write there. Offer to record that in one line of its agent instructions (an untracked local file, such as `CLAUDE.local.md`, when it has other owners), so it isn't asked again.
