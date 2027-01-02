# Model families and harnesses

Written 2026-12-20. The commands were seen installed on one workstation; which families each harness runs is from memory and not checked. Names change often: trust what the harness lists over this page.

A family is a vendor's line of models. A harness is the tool that runs an agent; some run one family, some several.

| Harness | Command | Families it runs |
|---|---|---|
| Claude Code | `claude` | Claude |
| Codex | `codex` | OpenAI |
| Antigravity | `antigravity` | Gemini, and others it offers |
| GitHub Copilot | `copilot` | several: it lists its own |
| DeepSeek | `dsh` | DeepSeek |

- **See what is installed:** `command -v claude codex antigravity copilot dsh`.
- **See which models a harness offers:** its own listing (`--help`, or its model command). Inside Orca: `orca agent models --agent <name>`.
- **In a harness that offers several vendors' models, use its provider's own.** The other vendors' models it offers tend to have very low limits there.
- **Tiers within a family** are the vendor's own: pick its smallest, middle and strongest current model for the roles in the skill.
- **When rotating,** see what each provider has left under `rateLimits` in `orca account list --json`, where available. At a usage limit, switch to another permitted provider in the same tier until the limit resets.
