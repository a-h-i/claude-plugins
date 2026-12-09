---
name: visualize
description: Use when explaining or discussing a flow, a pipeline, a request or data path, a layered architecture, a state machine, or several components that interact, and when the user asks to visualize, draw, diagram or "show me" something. Explains with concise diagrams and code-shape sketches (pseudocode, call trees, file and component trees, diffs of shapes, Mermaid) instead of prose.
---

# Visualize

Explain the current topic with a picture rather than paragraphs. Skip the preamble and keep prose
brief. Pick the smallest view that makes the key point clear; the views are in
`references/views.md`.

## Where the picture goes

- **Inline, by default.** Put each view in the reply, in a fenced block (`text`, `mermaid`, `diff`
  or the language), next to the one or two sentences it supports.
- **An HTML page only when the user asks for one, or the topic is a UI, a layout or a state
  comparison too dense for Mermaid.** Write one focused page (a diagram, an infographic or a short
  slide deck) to a file and give its absolute path. Match the product's colors, type, spacing and
  components when there is a product; use real labels and data; make it work on desktop and
  mobile. Don't open a browser unless the user asks. Where the platform can publish a private
  page (an artifact), that replaces the file.

## When the topic is a pull request

Read-only: never comment on, edit, push to or review the PR.

1. Find the PR's stack with `gh`:
   - `gh pr view <pr> --json number,title,baseRefName,headRefName` for the PR itself.
   - Walk down: `gh pr list --state open --head <baseRefName> --json number,title,baseRefName,headRefName`
     gives the PR this one is stacked on; repeat until the base is the default branch or nothing
     is found.
   - Walk up: `gh pr list --state open --base <headRefName> --json number,title,baseRefName,headRefName`
     gives the PRs stacked on this one; repeat for each.
2. If the stack holds only this PR, show it.
3. Otherwise ask the user whether to show only this PR or the entire stack, naming the stack's PRs
   in order.
   - **Only this PR:** read its own diff (`gh pr diff <pr>`, against its base, not the default
     branch). Open with a one-line stack map that marks where this PR sits.
   - **Entire stack:** read every PR's diff. Open with the stack map, then show how the change
     builds up, labelling each view with its PR and pointing out what one PR lands that a later
     one completes or fixes.

## Guidance

Keep only the calls, files, props, states and boundaries needed to answer the current question or
to resolve the current discussion point. One view is often enough; several when the point spans
layers; rarely all of them.
