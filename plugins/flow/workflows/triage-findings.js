export const meta = {
  name: 'triage-findings',
  description: 'Collect, verify and triage review findings into an ordered walkthrough list',
  whenToUse: 'Triage pull request review feedback for flow:triage-review. args: {pr} or {findings}; optional repo, focus',
  phases: [
    {
      title: 'Collect',
      detail: 'gather feedback, assess severity, dedupe, group related items',
      model: 'sonnet',
    },
    { title: 'Verify', detail: 'one agent per item: verify against the code, recommend actions' },
    { title: 'Recommend', detail: 'reconcile actions across items and order the walkthrough' },
  ],
}

const input =
  typeof args === 'string'
    ? /^\d+$/.test(args.trim())
      ? { pr: Number(args.trim()) }
      : { findings: args }
    : args || {}
if (!input.pr && !input.findings) {
  throw new Error('triage-findings needs args: {pr: <number>} or {findings: "<review text>"}')
}

const VERIFIER = 'flow:finding-verifier'
const SEVERITY = ['BLOCKER', 'SHOULD-FIX', 'NOTE']
const SEVERITY_RANK = { BLOCKER: 0, 'SHOULD-FIX': 1, NOTE: 2 }
const SOURCE = input.pr
  ? `GitHub PR #${input.pr}${input.repo ? ` in ${input.repo}` : ''}`
  : 'the review text provided below'
const FOCUS = input.focus ? `\nAdditional focus from the user: ${input.focus}\n` : ''
const READ_ONLY =
  'You are read-only: do not edit files, commit, check out branches, or post to a pull request or a tracker. ' +
  'The working tree belongs to the user.'

const PROSE = 400
const REPO_PATH = 'repo-relative path, e.g. src/orders/service.py'

function text(maxLength, description) {
  const limit = `max ${maxLength} chars`
  return {
    type: 'string',
    maxLength,
    description: description ? `${description} (${limit})` : limit,
  }
}

const FINDING = {
  type: 'object',
  properties: {
    author: text(80),
    file: text(300, REPO_PATH),
    line: { type: 'integer' },
    url: text(300),
    text: text(1200, 'the reviewer comment; quote only the decisive part of long comments'),
  },
  required: ['author', 'text'],
}

const GROUPS_SCHEMA = {
  type: 'object',
  properties: {
    headRef: text(200, 'PR head branch or commit SHA; empty if unknown'),
    groups: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          id: text(10, 'short stable id, e.g. G1, G2'),
          title: text(PROSE, 'what is wrong, not who said it'),
          kind: {
            enum: ['single', 'related', 'simple-batch'],
            description: 'related = same root cause/fix; simple-batch = NOTE nits only',
          },
          severity: { enum: SEVERITY },
          severityReason: text(PROSE, 'one sentence'),
          findings: { type: 'array', items: FINDING },
        },
        required: ['id', 'title', 'kind', 'severity', 'severityReason', 'findings'],
      },
    },
    dropped: {
      type: 'array',
      description: 'feedback with no request, repeated bot false positives, or verified fixed',
      items: {
        type: 'object',
        properties: { text: text(PROSE, 'short excerpt'), reason: text(PROSE) },
        required: ['text', 'reason'],
      },
    },
  },
  required: ['headRef', 'groups', 'dropped'],
}

const VERDICT_SCHEMA = {
  type: 'object',
  properties: {
    verdict: { enum: ['CONFIRMED', 'PARTIAL', 'REFUTED', 'UNCERTAIN'] },
    premises: {
      type: 'array',
      minItems: 1,
      maxItems: 5,
      description: 'the facts the verdict rests on, each with how it was settled',
      items: {
        type: 'object',
        properties: {
          claim: text(PROSE, 'one fact, e.g. "the handler runs in the worker, not the request"'),
          settledBy: { enum: ['code', 'ran', 'unverified'] },
          ref: text(PROSE, '`path:line` for code; command and its result for ran; else empty'),
        },
        required: ['claim', 'settledBy', 'ref'],
      },
    },
    verdictReason: text(PROSE, 'one or two sentences: why the verdict holds'),
    evidence: {
      type: 'array',
      maxItems: 5,
      description: 'the decisive references only',
      items: text(PROSE, '`path:line — what it shows`, path repo-relative'),
    },
    severity: { enum: SEVERITY, description: 'reassessed after reading the code' },
    recommendedActions: {
      type: 'array',
      maxItems: 4,
      items: {
        type: 'object',
        properties: {
          action: text(PROSE, 'imperative: what to change'),
          file: text(300, REPO_PATH),
        },
        required: ['action'],
      },
    },
    size: { enum: ['small', 'big'] },
    sizeReason: text(PROSE, 'one sentence'),
    questionForHuman: text(
      PROSE,
      'decision only the human can make, answerable in one line; else empty',
    ),
  },
  required: [
    'verdict',
    'premises',
    'verdictReason',
    'evidence',
    'severity',
    'recommendedActions',
    'size',
    'sizeReason',
    'questionForHuman',
  ],
}

const PLAN_SCHEMA = {
  type: 'object',
  properties: {
    order: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          id: text(10),
          recommendation: text(PROSE, 'one line: what to do and why'),
          size: { enum: ['small', 'big'] },
          dependsOn: { type: 'array', items: text(10) },
          mergedInto: text(10, 'id whose fix also covers this one; else empty'),
        },
        required: ['id', 'recommendation', 'size', 'dependsOn', 'mergedInto'],
      },
    },
    conflicts: {
      type: 'array',
      description: 'recommended actions that contradict each other, with the suggested resolution',
      items: text(PROSE),
    },
  },
  required: ['order', 'conflicts'],
}

function collectPrompt() {
  const from = input.pr
    ? `Fetch every piece of review feedback on ${SOURCE}:
- \`gh pr view ${input.pr} --json headRefName,headRefOid,reviews,comments\` for review bodies and
  conversation comments.
- Inline review threads with resolution state via GraphQL
  (\`repository.pullRequest.reviewThreads\`:
  \`isResolved isOutdated path line comments { author body url }\`).
  Get owner/name from \`gh repo view --json nameWithOwner\` unless given.
Read each thread as a whole: a later reply, even the reviewer's own, does not cancel the
original request unless it explicitly withdraws it.
Drop only:
- review bodies or comments with no request (empty, praise, acknowledgement);
- repeated bot findings of the same false-positive kind (keep one if any could be real);
- resolved threads whose concern is visibly fixed at the PR head. Check the code with
  \`git fetch origin\` + \`git show <headRef>:<path>\` before dropping.
Keep everything else, including threads the author answered or resolved without changing the
code. Deciding whether a concern holds is the verify step's job, not yours; when unsure, keep it.
List each dropped item in \`dropped\` with the reason.`
    : `The review findings to process:\n<findings>\n${input.findings}\n</findings>`

  return `Collect review findings from ${SOURCE}, assess severity, deduplicate and group them.
${READ_ONLY}
${FOCUS}
${from}

Then:
1. Split each comment into distinct findings (one reviewer comment can raise several points).
2. Assess severity: BLOCKER (bug, data loss, security/authorization, data isolation or API
   contract break), SHOULD-FIX (likely problem or clear convention violation), NOTE (nit, style,
   optional).
3. Deduplicate: findings that say the same thing (across reviewers or tools) become one,
   keeping every author and location.
4. Group: put findings with a shared root cause or a shared fix into one "related" group;
   everything else is "single". "simple-batch" is only for NOTE nits that change no
   behaviour (style, naming, import placement, plain questions). A finding that asks to add,
   remove or change behaviour, or is SHOULD-FIX or BLOCKER, is never batched.
   A group's severity is its most severe finding.
Number groups G1, G2, ... in severity order.`
}

function verifyPrompt(group, headRef) {
  const where = input.pr
    ? `The code under review is PR #${input.pr} (head ${headRef || 'see gh pr view'}). Read it with
\`gh pr diff ${input.pr}\` and \`git fetch origin\` + \`git show <headRef>:<path>\`.`
    : 'The code under review is in the current repository.'

  return `Verify this review item, recommend the smallest fix, and size it.
${FOCUS}
${where}

Item ${group.id} (${group.kind}, reviewer severity ${group.severity}): ${group.title}
${JSON.stringify(group.findings, null, 2)}`
}

function requireSettledPremises(verdict) {
  if (!verdict || verdict.verdict === 'UNCERTAIN') return verdict
  const open = verdict.premises.filter((p) => p.settledBy === 'unverified')
  if (!open.length) return verdict
  log(`${verdict.verdict} -> UNCERTAIN: unverified premise "${open[0].claim}"`)
  return { ...verdict, verdict: 'UNCERTAIN', claimedVerdict: verdict.verdict }
}

function recommendPrompt(items) {
  return `Turn these verified review items into an ordered walkthrough for the human.
${FOCUS}
${JSON.stringify(items, null, 2)}

- Reconcile recommendations across items: if one fix covers another item, set mergedInto;
  if two recommendations contradict, list the conflict and the resolution you suggest.
- Order the walkthrough: BLOCKER first, then items others depend on, then SHOULD-FIX, then NOTE.
- Give each item a one-line recommendation and a final size (small or big).
Include every id exactly once.`
}

phase('Collect')
const collected = await agent(collectPrompt(), {
  label: 'collect',
  model: 'sonnet',
  schema: GROUPS_SCHEMA,
})
if (!collected) throw new Error('Collect agent returned nothing; rerun or pass findings as text.')
const groups = collected.groups
log(`${groups.length} items after dedup/grouping; ${collected.dropped.length} dropped`)
if (groups.length === 0) {
  return {
    source: SOURCE,
    walkthrough: [],
    refuted: [],
    unverified: [],
    dropped: collected.dropped,
    conflicts: [],
    nextStep: 'Nothing to triage. Mention the dropped items briefly so the human can override.',
  }
}

const verified = await pipeline(groups, (group) =>
  agent(verifyPrompt(group, collected.headRef), {
    label: `verify:${group.id}`,
    phase: 'Verify',
    agentType: VERIFIER,
    schema: VERDICT_SCHEMA,
  })
    .then(requireSettledPremises)
    .then((verdict) =>
      verdict ? { ...group, reviewerSeverity: group.severity, ...verdict } : null,
    ),
)

const unverified = groups.filter((_, i) => !verified[i])
if (unverified.length) log(`Verification failed for ${unverified.map((g) => g.id).join(', ')}; kept as unverified`)
const surviving = verified.filter((v) => v && v.verdict !== 'REFUTED')
const refuted = verified.filter((v) => v && v.verdict === 'REFUTED')
const uncertain = surviving.filter((v) => v.verdict === 'UNCERTAIN').length
log(`${surviving.length} kept (${uncertain} uncertain), ${refuted.length} refuted`)

phase('Recommend')
const byId = new Map(surviving.map((v) => [v.id, v]))
const plan = surviving.length
  ? await agent(recommendPrompt(surviving), {
      label: 'recommend',
      agentType: VERIFIER,
      schema: PLAN_SCHEMA,
    })
  : { order: [], conflicts: [] }

const walkthrough = []
for (const step of plan ? plan.order : []) {
  const item = byId.get(step.id)
  if (!item) continue
  byId.delete(step.id)
  walkthrough.push({ ...item, ...step })
}
const unordered = [...byId.values()].sort(
  (a, b) => SEVERITY_RANK[a.severity] - SEVERITY_RANK[b.severity],
)
if (unordered.length) log(`Recommend step skipped ${unordered.length} items; appended by severity`)
for (const item of unordered) {
  walkthrough.push({ ...item })
}

return {
  source: SOURCE,
  walkthrough,
  conflicts: plan ? plan.conflicts : [],
  refuted,
  unverified,
  dropped: collected.dropped,
  nextStep:
    'Go through `walkthrough` with the human one item at a time, in order: present the ' +
    'finding, verdict, evidence and recommendation, ask questionForHuman if set, and get a ' +
    'decision. For UNCERTAIN items, name the unverified premise and how to settle it ' +
    'before asking. Accepted change items go to the session building the pull request as a ' +
    "reviewer's finding when the human says so; this session never edits code. Mention " +
    '`unverified` groups (verification failed: give each a row with Holds at head? left open, to check by hand) and `refuted` and `dropped` items briefly (a refuted thread still gets a reply citing the ' +
    'evidence) so the human can override.',
}
