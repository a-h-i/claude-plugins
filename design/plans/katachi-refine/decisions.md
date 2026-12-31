# Decisions

## Evidence

### The method is not proved by small A/B evals

- **Decided (Ahmed, 2026-12-20):** the evals are parked. They stay as guards for specific behaviours, not as the test of the thesis.
- **Why:** the cases are one small task with a fixed requirement and nothing going wrong, where a method's cost shows and its value can't. Measured this way in 2001, waterfall would have looked fine against the agile manifesto.
- **Rejected:** building the other nine cases of the same shape. Dismissing the result: the doubled attention on small work is real and goes into iteration 2.

### The evals are removed and rebuilt from scratch

- **Decided (Ahmed, 2026-12-31):** `evals/` is removed, the runner and every case. New evals are designed from scratch later.
- **Replaces:** keeping the parked cases as guards for specific behaviours.

### Ship, then learn from use

- **Decided (Ahmed, 2026-12-20):** the rebuilt plugins ship now, before any further evaluation, and Ahmed uses them.
- **Why:** real work is the evidence this method can get; a new session is the only thing a merge affects.
- **Rejected:** shipping only after the short path and the thinning. Claude's objection, recorded: the retired skill names in Ahmed's own rules have to be corrected in the same step, or every new session is pointed at skills that no longer exist.

## Where the method lives

### Skills stay thin

- **Decided (Ahmed, 2026-12-20):** a skill carries the method, never the craft, and never forces a step-by-step paradigm on the model.
- **Why:** the model already has the craft; guidance is a low rung of the mistake-proofing ladder, and the environment and the human's practice hold more.
- **Rejected:** keeping the line as the main carrier of the method.

## Where the state lives

### Progress and live proofs are in GitHub issues

- **Decided (Ahmed, 2026-12-23):** one issue per plan and a sub-issue per iteration: the state in the body, events and proofs as comments. Their format wins over a repository's issue templates, as they are not typical issues. GitHub only for the first version.
- **Why:** the ledger was in the gitignored `work/`. The human and other agents couldn't follow it, and when a coordinator's workspace was deleted, live proofs had to be run again. Git removes a worktree holding ignored files without a warning.
- **Rejected:** tracking the ledger in the repository (a commit for every update, on a branch that never merges, and lost when not pushed); other trackers, for now.
