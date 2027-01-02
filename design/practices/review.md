# Review

One of the [practices](README.md) of Politeia Katachi.

Author and reviewer build the same thing and want the same outcome.

- **The human reviews choices and evidence** and reads the code on critical paths.
- **The lead reads for design** from the first commits through the pull request. Two changes can
  each work and together put one decision in three places. The lead can stop a passing change
  by showing what that will cost, even if the cost falls on the next change.
- **Executable checks and independent reviewers cover correctness.** A reviewer can spot a
  design problem too. The lead still has to look across changes.
- **A choice must be stated to be reviewed.** The agent names its choices, trade-offs and deviations,
  at plan approval where it can, since that is where changing course costs least.
- **A reviewer agent reads independently.** It gets the material and the question, never the author's
  conclusion, since a reviewer given a conclusion tends to return it confirmed.
- **Briefs and reports use the words of people building one thing together.** Wording that sets a
  reviewer against an author draws defensive answers and findings made for show.
- **A finding carries its evidence, and "nothing found" with what was checked is a complete review.**
  A reviewer is never asked for a number of findings.

## What a finding asks for has a cost

A reviewer does not pay for what it asks for. A guard that is missing is a finding, and a fifth guard
on one risk costs whoever uses the thing, which no finding counts. Left alone, review only ever adds:
confirmations, flags, rules, tests and pages pile up on whatever looks dangerous.

- **A risk is named by what it would do here, not by its kind.** "This erases data" is a kind, and
  it has no point at which it is met. "An operator could erase the wrong host by mistake" is a risk:
  a dry run by default and naming the host once either meet it or they don't.
- **A finding whose fix adds something says what it costs** whoever uses it or changes it next, and
  what already covers the risk. When what is there covers it, there is no finding.
- **What the change could do without is a finding too:** a guard another already gives, an option
  nobody asked for, a rule or a test that holds nothing.
- **A recorded decision is not reopened by review.** The reviewer reads the decisions first. One it
  thinks is wrong is said once, with the fact the decision did not have, as [argue](argue.md) says.
- **Rounds that only add are not converging.** A round that asks for one more guard on a risk the
  last round already guarded goes back to what the guard is for.
