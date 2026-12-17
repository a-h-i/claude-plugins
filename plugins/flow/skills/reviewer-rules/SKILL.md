---
name: reviewer-rules
description: Use when asked to learn how a particular reviewer reviews, to write or update review rules from a reviewer's past pull-request comments, or to "review like <person>". Exports that reviewer's comments, finds the concerns they raise again and again, and writes them as rules to `.claude/review/<login>-review-rules.md`, which flow:review-pr applies. Never posts anything.
argument-hint: "<reviewer login> [owner/repo] [--since YYYY-MM-DD] [or a path to an export]"
allowed-tools: Bash(python3 ${CLAUDE_SKILL_DIR}/scripts/fetch_comments.py *)
---

# Reviewer rules

The user's own `CLAUDE.md` and rules come first, then the repository's, then this skill.

The rules capture what this reviewer will ask for, so it gets fixed before they have to ask. They are rules about the code, not an imitation of the person: no voice, no quotes, no names.

## 1. Get the comments

From an export the user gives (JSON lines, one comment each, with `pr`, `created_at`, `kind`, `path`, `line`, `diff_hunk`, `body`), or fetch one:

```
python3 ${CLAUDE_SKILL_DIR}/scripts/fetch_comments.py <owner/repo> <login> [--since YYYY-MM-DD] > design/work/reviewer-<login>/comments.jsonl
```

`<owner/repo>` defaults to the current repository (`gh repo view --json nameWithOwner`). Keep the export in `design/work/`, gitignored as `flow:flow-conventions` says, never in a tracked path. Say how many comments on how many pull requests, over what dates. Under about 30 comments is thin: say so, and mark every rule that comes out of it as weak.

## 2. Read across them

Read every comment, oldest first, with its `diff_hunk` and path; open the code it points at when the comment alone is unclear. Read the repository's `CLAUDE.md`, its docs and any existing `.claude/review/` rules first, so you know what is already a rule.

Group the comments by the concern behind them, not their wording: "float?", "use Decimal here" and "why not cents?" are one concern. For each group note the pull requests it spans and the dates. Then sort:

- **A rule:** raised on several pull requests (three or more, as a guide), and still the reviewer's stance at the latest comment.
- **Weak:** raised on two. Keep it only marked as weak, or leave it out.
- **Superseded:** the reviewer later took it back or reversed it. Only the latest stance can be a rule; drop the earlier one.
- **Conflicts with the repository:** contradicts its `CLAUDE.md`, docs or an existing rule. Not a rule: list it under Conflicts for the user to settle.
- **Noise:** one-offs (a concern raised on one pull request, however sound or well matched to the docs), praise, approvals, questions answered in the thread, typos and spelling, comments about code or libraries that are gone. Noise never becomes a rule, not even a low-severity one.
- **Already covered:** a rule the repository already states. Don't repeat it; mention that the reviewer enforces it.

## 3. Write the rules

Write `.claude/review/<login>-review-rules.md`; if it exists, update it in place and say what changed.

```
# Review rules: <login>

From <n> comments on <m> pull requests, <first date> to <last date>. Applied by flow:review-pr alongside the repository's own rules.

## <Area: money, API, tests, events, …>

- **<The rule, as an instruction about the code.>** <Why, in one line, from the comments' reasoning.> <What a violation looks like: a pattern, a path.> (<k> pull requests)

## Weak

- **<Rule.>** <Why.> (2 pull requests)

## Conflicts

- <The reviewer's ask> vs <the repository's rule, file>: for the user to settle.
```

- Only rules, weak rules and conflicts go in the file; every rule carries its pull-request count, and none has a count of one.
- Each rule is a check a reviewer can apply to a diff: specific to this codebase's names and paths, not generic advice.
- Order areas and rules by how often they came up.
- No quotes from comments, no pull request numbers, no names of the reviewer's colleagues, nothing personal.
- Rules about the code only; how the reviewer phrases things stays out.

## 4. Hand over

Show the file and the counts: comments read, rules, weak, superseded, conflicts, noise. Ask the user about each conflict. The file is a change to the repository: it goes in through the user's normal branch and pull request, never committed to the default branch.
