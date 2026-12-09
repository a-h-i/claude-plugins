# claude-plugins

A Claude Code plugin marketplace (`ahi`) for a disciplined way of working with agents: principles
used as grounding rather than taught, reviewer agents, rules for running subagent teams, and a
flow from a problem to merged, reviewed slices. The plugins defer to your own `CLAUDE.md` and
rules, and to the repository's.

## Install

```
/plugin marketplace add a-h-i/claude-plugins
/plugin install groundwork@ahi
```

On recent Claude Code versions, one step also works:
`/plugin install groundwork --marketplace a-h-i/claude-plugins`.

## Plugins

| Plugin | What it gives you |
| :- | :- |
| `groundwork` | `principles`, the `aposd-engineer` and `clean-code-engineer` agents, `subagent-team`, `describe-pr`, `visualize`, `groundwork-router` |
| `ui` | design systems, mockups and demo walks for work with a UI (coming) |
| `flow` | from a problem or story to planned, built and reviewed slices (coming) |

## Develop

`scripts/validate.sh` checks manifests, names, cross-references and routers;
`scripts/test-validate.sh` checks the validator. Each plugin's `evals/` holds
`claude plugin eval` cases: `claude plugin eval plugins/<name> --trust-plugin --no-publish`.

## License

GPL-3.0-only. See `LICENSE` and `THIRD_PARTY.md`.
