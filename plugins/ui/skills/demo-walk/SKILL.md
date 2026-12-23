---
name: demo-walk
description: Use when something user-facing is built and needs to be shown working, or when asked to demo, walk through, smoke-test by hand or record a walk of a change. Prepares the demo script and starting data, walks it in the running app (Chrome, Playwright or a terminal) and records what was seen.
---

# Demo walk

A walk verifies the work: the change is shown working in the running app, step by step, against
expected results written before the walk.

The user's own rules come first, then the repository's, then the
prompt, then this plugin.

- The user signs in. Never type a password or guess an account.
- No personal data in a saved screenshot: use seed or demo data, or crop it out.
- Mockups, prototypes, screenshots and design-system pages stay private until the user says who sees them. A recording too.

## The demo script

`demo.md` in the plan's gitignored `work/` folder (`work/demo/<iteration>/`), or the project's own
planning folder; with neither, in `design/work/<slug>/`, kept out of git:

```markdown
# Demo: <title>

## Starting state

- What must exist, independent of anyone's own data: records, roles, flags.
- How it gets created: the seed script beside this file, or a step the user does.

## Steps

1. <action, as whom> → <expected result>
2. ...

## Walk

| Step | Seen | Matches | Note |
| :- | :- | :- | :- |

Recording: <path>
```

- Cover the change's main path and the case that must not happen (the user without permission,
  the invalid input).
- Expected results are what a user sees, not what the code does.

## Starting state

- Build it with a **throwaway seed script** that goes through the app's own commands, API or
  admin tools, so permissions and side effects come out as the UI makes them. Keep it beside
  `demo.md`; never commit it, and never add a seed command to the repo for it.
- Ask which account the user signs in with and its roles; never guess. Reuse what an earlier
  walk built.

## Walk

1. Start the app with the repo's own run skill if it has one, else the built-in `run` skill,
   else ask the user how.
2. Ask the user to sign in.
3. Walk each step in the browser tool (Claude in Chrome, else Playwright MCP); record a GIF when
   the tool can. Fill the Walk table as you go.
4. A step that doesn't match is a finding for the work, reported with what was seen; don't fix
   code mid-walk.
5. Record it at once where the work's proofs are kept, normally as a comment on its GitHub issue:
   the commit, the starting state, the steps and the Walk table, without the recording.
6. Hand over: the Walk table, the findings, and the recording's path.

**No browser tool, or not a web app:** a CLI or TUI app gets the same walk in a terminal. With no
way to drive the app, give the user the steps as a checklist with their expected results to run
themselves, and say plainly that nothing was walked.
