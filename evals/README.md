# Evals

A case is a piece of work, not a prompt: a simulated user, who knows things the assistant has to find out, talks to Claude in a sandboxed copy of a small repository until the work is done. Then the result is scored.

```
evals/run.py vendor-plans --arm none --arm main --arm new=<git ref>
evals/run.py vendor-plans --compare <run dir> <run dir>
evals/run.py vendor-plans --score <run dir>
```

An arm is `none` (plain Claude) or the plugins at a git ref. `--rule <arm>="…"` gives one arm a standing instruction, to see how much of a difference one sentence makes. Runs call the model on your account. Needs `bwrap`. Results go to `evals/results/`, which git ignores.

Scores are never added up into one number:

| Dimension | From |
|---|---|
| Quality | hidden tests, and a judge (Opus) on `rubric.md` and on whether the result fits each fact the user held back |
| Conventions | scripts: the repository's own rules, the same for every arm |
| Tokens | fresh input, cached input and output, per model; the first request shows what being installed costs |
| Attention | user messages, questions, words to read, minutes |

`--agent copilot` or `--agent dsh` starts the tested agent through Orca, as a chat in the case folder, with the plugins' skills copied into its `.agents/skills/`. It runs unsandboxed with the user's own settings, and gives no token or cost figures. The judge and the simulated user are the same model whatever the agent.

## A case

```
cases/<name>/
  case.json           where the code comes from, its test commands, its conventions
  opening.md          the user's first message
  sittings/           instead of opening.md, for work done in several conversations: <name>.opening.md and <name>.user.md each
  user.md             who the user is, the facts they hold back, how they steer
  repo/               the repository the work happens in, unless case.json names a public one and a commit
  overlay/            files laid over the repository before the first commit: a plan at some stage, a planted fault
  checks/hidden.py    acceptance tests the assistant never sees
  checks/solution.patch  a solution, to prove the tests can pass
  rubric.md           statements for the judge, one per line
```

A case with `sittings` in `case.json` is several conversations in the same repository, each with its own model and no memory of the one before. The user merges the branch between them, so only what is in the files carries over.

Every item in `user.md` and `rubric.md` written as ``- `name`: text`` is judged on its own.

Read a failure before believing it: a hidden test can fail because the user agreed to something else. A comparison asks in both orders; when the two answers disagree, it is a tie.
