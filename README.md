# Politeia Katachi

*The form of the well-ordered city.*

Politeia Katachi, Katachi for short, is a way of developing software with agents, and this
repository is its Claude Code plugin marketplace (`ahi`).

It adapts extreme programming, the Toyota Production System and lean software development to work
where writing code is abundant and human attention is the constraint:

> Maximize validated outcomes per unit of human attention over the life of the project, while the
> human understands the system, in depth on its critical paths, and no single failure is
> unrecoverable.

| Read | For |
| :- | :- |
| [The manifesto](design/manifesto.md) | The thesis and its thirteen principles, on one screen |
| [Foundations](design/foundations.md) | The terms, the states and phases of work, what is abundant and what is scarce, what each kind of worker is for |
| [Practices](design/practices/README.md) | How the work runs: pull, level the load, stop the line, mistake-proofing, keep improving, review, argue for the outcome, self-rule, waste |
| [The Republic lens](design/republic.md) | Why a worker or a team goes wrong, read through Plato's three-part soul |

The plugins are the tools for working this way: principles used as grounding rather than taught,
rules for running subagent teams, and a flow from an idea to merged, reviewed
iterations, with its plans and design pages kept in the repository. They defer to your own
`CLAUDE.md` and rules, and to the repository's.

The manifesto is newer than some of the skills. Where the two disagree, the manifesto says where the
skills are heading.

## Install

```
/plugin marketplace add a-h-i/claude-plugins
/plugin install groundwork@ahi
/plugin install ui@ahi
/plugin install flow@ahi
```

`flow` depends on `groundwork` and `ui`, which install with it.

On recent Claude Code versions, one step also works:
`/plugin install groundwork --marketplace a-h-i/claude-plugins`.

## Plugins

| Plugin | What it gives you |
| :- | :- |
| `groundwork` | `principles` (design principles, with A Philosophy of Software Design and Clean Code as two schools), `agent-team` (the leader's side: whether the work is worth doing, who does it, the brief, checking what comes back), `handoff` (the worker's side: what it is free to do, when it stops, the report and the findings format), `orca-workers` (what leading workers inside Orca adds), `code-conventions` (language-neutral code rules), `plan-folder` (work that outlives the context: the plan in files, progress and live proofs in GitHub issues), `follow-up-ticket` (problem-only tickets), `describe-pr`, `stacked-prs` (splitting work into stacked pull requests by feature, and running them with `gh stack`), `visualize`, `repo-layout` (sets up `design/` in a new project, or moves existing design docs and plans into it), `repo-docs` (where a documentation page goes, whether it should exist, and tidying a repository's docs), `testing` (what a test is evidence for, what to test and what not to, mocks, integration tests and live runs), `groundwork-router` |
| `ui` | `design-system` (a project's design system as a repo folder, or a small start with a brand kit for a new product), `mockups`, `implement-prototype` (code from a prototype on the product's theme), `demo-walk` |
| `flow` | `line-lead` (the session you talk to: intake, the queue, pull, levelling, stop-the-line and the handover), `discover` (an idea or a question to an agreed outline, an answer, or a no), `plan-iterations` (the outline to architecture and iterations), `specify` (an iteration's scenarios, approved by you before it is built), `fix-bug` (a bug from report to proven cause to fix, or to a plan when the fix is large), `build-iteration`, `review` (one loop for a built change: intent first, rounds, every finding verified whoever raised it, what keeps coming up fed back), `validate` (whether the outcome of accepted work occurred, with its evidence), `improve` (one small change to the system, at the highest place that can hold it, when something cost attention twice) |

## Other vendors' models

`groundwork:agent-team` recommends that a reviewer come from another model family than the author, and names Codex, Antigravity, GitHub Copilot and DeepSeek beside Claude Code. It uses only what is installed on your workstation, and does nothing where none is.

A model from another vendor receives the code it is asked to review. If your code may not leave for a vendor, say so in your own rules or the repository's: they win over the skill.

## Where plans and design live

`flow` keeps design in the repository, tracked and visible, as this repository does in
[`design/`](design/README.md):

```
design/
  README.md, <area>.md   how the built parts work, and why
  research/              facts about tools and providers, with their sources
  not-doing.md           ideas decided against, and what would reopen them
  plans/<name>/          what is not built yet: outline, design, decisions, iteration plans
    work/                gitignored scratch: raw reports, mockups, demo scripts
docs/                    how to use, run and work on what is built
```

Progress is in GitHub issues: one per plan with the current state, a sub-issue per iteration with its
steps and live proofs. Review lists are a comment on the pull request.

Each iteration's pull request moves what it built from the plan into `design/` and `docs/`; the last
one removes the plan. A repository that documents its own layout keeps it.

## Develop

`scripts/validate.sh` checks manifests, names, cross-references and routers;
`scripts/test-validate.sh` checks the validator; `python3 -m unittest discover -s tests` tests the plugins' scripts.

Evals run on your own account. `evals/` runs whole pieces of work: a simulated user talks to Claude in
a sandboxed repository until it is done, and the result is scored on quality, conventions, tokens and
attention, against plain Claude or any version of the plugins. They evaluate the line lead and the
stations by what they do, never one skill by what it prints. See `evals/README.md`.

## License

GPL-3.0-only. See `LICENSE` and `THIRD_PARTY.md`.
