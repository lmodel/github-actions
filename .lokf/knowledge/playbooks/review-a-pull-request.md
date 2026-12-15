---
type: Playbook
id: https://w3id.org/lmodel/github-actions/knowledge/playbooks/review-a-pull-request
genre: how-to
title: Review a pull request with ktl-docent
description: "How to have an agent with ktl-docent review a pull request's workflow and action changes against what the bundle records on the default branch, with the prompt in docent/pull-request-review.md: breaking changes to inputs, outputs, secrets and required check names, contradictions with the policies the changed concepts cite, and gaps recorded only for the default branch. docent/feedback-example.md shows the feedback one such review recorded."
resource: docent/pull-request-review.md
references:
  - https://w3id.org/lmodel/github-actions/knowledge/datasets/github-actions-linkml-schema
  - https://w3id.org/lmodel/github-actions/knowledge/playbooks/derive-and-check
sources:
  - id: pull-request-review.md
    resource: docent/pull-request-review.md
    title: the paragraph above the prompt
    excerpt: Check out the pull or merge request's branch in a host whose bundle uses this schema, then give an agent that has ktl-docent installed the prompt below. It reviews the branch's workflow and action changes against what the bundle records on the default branch. Where the default branch is not `main`, put its name in place of `origin/main`.
  - id: pull-request-review-baseline
    resource: docent/pull-request-review.md
    title: the first paragraph of the prompt
    excerpt: "The baseline is origin/main, never this branch: read each concept as `git show origin/main:.lokf/knowledge/<path>` prints it"
  - id: pull-request-review-drift
    resource: docent/pull-request-review.md
    title: step 2 of the prompt
    excerpt: For each changed reusable workflow or action, compare the concept's inputs, outputs and secrets (`input_id`, `output_id`, `secret_id`, `required`, `default`, `input_type`) with the branch's YAML. Report each renamed or removed entry, each new required input and each changed default as a change that breaks callers, and cite the concept as the baseline. For each renamed job, name the required check (`check_context`) whose name it changes.
  - id: pull-request-review-gaps
    resource: docent/pull-request-review.md
    title: step 5 of the prompt and the paragraph after it
    excerpt: "Record a Miss or a Disagreement only for what origin/main holds. A file or change that only this branch has is a review finding, not missing knowledge: the librarian picks it up once the branch merges. ... The docent records each gap with its feedback script and never opens `.lokf/feedback.md`."
  - id: pull-request-review-derive
    resource: docent/pull-request-review.md
    title: the last paragraph
    excerpt: "A host that copies `scripts/derive.py` from a release can run the step 2 comparison by machine: `derive.py --check` on the branch exits 1 where a workflow or action file has drifted from its concept."
  - id: feedback-example.md
    resource: docent/feedback-example.md
    title: the note above the example
    excerpt: The host's bundle adapts lmodel/slsa's schema. Every file, step, concept, registry, label, login and date is invented; only the public actions and the SLSA predicate keep their own names.
  - id: readme-docent
    resource: README.md
    title: the docent/ line of Repository Structure
    excerpt: a prompt for reviewing a pull request with ktl-docent, and the feedback one such review recorded
generated:
  by: process:ktl-librarian
  at: "2026-12-15T13:06:44Z"
status: draft
verified:
  - by: process:ktl-librarian
    at: "2026-12-15T14:28:28Z"
---

# Review a pull request with ktl-docent

`docent/pull-request-review.md` holds a prompt for an agent that has the ktl-docent skill installed. In a host whose bundle uses the [github-actions LinkML schema](../datasets/github-actions-linkml-schema.md), the agent reviews a branch's workflow and action changes against what the bundle records on the default branch.[^pull-request-review.md] The README describes the `docent/` folder as a prompt for reviewing a pull request with ktl-docent, and the feedback one such review recorded.[^readme-docent]

## Run it

1. Check out the pull or merge request's branch in the host.
2. Where the default branch is not `main`, put its name in place of `origin/main` in the prompt.
3. Give the prompt to the agent.

## What the prompt asks

The baseline is the default branch, never the branch under review. The agent reads each concept as `git show origin/main:.lokf/knowledge/<path>` prints it, and takes the changes from the diff between the two branches.[^pull-request-review-baseline] It then works through these steps:

1. **Bundle first.** It reads `index.md` as the default branch holds it, and opens the concepts whose `resource` is a changed file.
2. **Contract drift.** For each changed reusable workflow or action, it compares the concept's inputs, outputs and secrets with the branch's YAML, by `input_id`, `output_id`, `secret_id`, `required`, `default` and `input_type`. It reports each renamed or removed entry, each new required input and each changed default as a change that breaks callers. For each renamed job, it names the required check (`check_context`) whose name the rename changes.[^pull-request-review-drift]
3. **Policy check.** It reads the policies and playbooks that the changed concepts reference or are about, reports anything the diff contradicts, and quotes any open question in them that the diff touches.
4. **Source fallback.** It reads the source for anything the bundle does not cover, and says that it did.
5. **Footer.** It ends with the concepts it used and their trust labels, what it checked at the source, and the gaps it recorded.

The agent records a Miss or a Disagreement only for what the default branch holds. A file or change that only the branch has is a review finding, not missing knowledge, and the librarian picks it up once the branch is merged. The docent records each gap with its feedback script and never opens `.lokf/feedback.md`.[^pull-request-review-gaps]

A host that copies `scripts/derive.py` from a release can run the contract-drift step by machine: `derive.py --check` on the branch exits 1 where a workflow or action file has drifted from its concept.[^pull-request-review-derive] [Derive and check concepts from workflow files](derive-and-check.md) says how to run it.

## The example

`docent/feedback-example.md` shows the entries that ktl-docent recorded in a host's `.lokf/feedback.md` while it reviewed a change to that host's container image build with this prompt. The host's bundle adapts lmodel/slsa's schema, and every file, step, concept, registry, label, login and date in the example is invented.[^feedback-example.md]

[^pull-request-review.md]: docent/pull-request-review.md, the paragraph above the prompt
[^readme-docent]: README.md, the docent/ line of Repository Structure
[^pull-request-review-baseline]: docent/pull-request-review.md, the first paragraph of the prompt
[^pull-request-review-drift]: docent/pull-request-review.md, step 2 of the prompt
[^pull-request-review-gaps]: docent/pull-request-review.md, step 5 of the prompt and the paragraph after it
[^pull-request-review-derive]: docent/pull-request-review.md, the last paragraph
[^feedback-example.md]: docent/feedback-example.md, the note above the example
