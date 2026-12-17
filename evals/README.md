# Evals

A case is a piece of work, not a prompt: a simulated user, who knows things the assistant has to find out, talks to Claude in a sandboxed copy of a small repository until the work is done. Then the result is scored.

```
evals/run.py vendor-plans --arm none --arm main --arm new=<git ref>
evals/run.py vendor-plans --compare <run dir> <run dir>
evals/run.py vendor-plans --score <run dir>
```

An arm is `none` (plain Claude) or the plugins at a git ref. Runs call the model on your account. Needs `bwrap`. Results go to `evals/results/`, which git ignores.

Scores are never added up into one number:

| Dimension | From |
|---|---|
| Quality | hidden tests, the facts the user was led to tell, and a judge (Opus) on `rubric.md` |
| Conventions | scripts: the repository's own rules for every arm, the plugins' rules where the arm has them |
| Tokens | fresh input, cached input and output, per model; the first request shows what being installed costs |
| Attention | user messages, questions, words to read, minutes |

## A case

```
cases/<name>/
  opening.md          the user's first message
  user.md             who the user is, the facts they hold back, how they steer
  repo/               the repository the work happens in
  checks/hidden.py    acceptance tests the assistant never sees
  checks/solution.patch  a solution, to prove the tests can pass
  rubric.md           statements for the judge, one per line
```
