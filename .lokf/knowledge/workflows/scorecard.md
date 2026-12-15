---
type: GhaWorkflow
id: https://w3id.org/lmodel/github-actions/knowledge/workflows/scorecard
genre: reference
title: Scorecard (scorecard.yml)
description: "The Scorecard workflow, .github/workflows/scorecard.yml: on a push to main, a Tuesday 05:17 UTC schedule and by hand, its analysis job runs the OpenSSF Scorecard on the repository, publishes the result that the README's badge shows, and adds each finding to the code scanning alerts."
resource: .github/workflows/scorecard.yml
workflow_path: .github/workflows/scorecard.yml
triggers:
  - push
  - schedule
  - workflow_dispatch
permissions:
  - "{}"
jobs:
  - job_id: analysis
    job_name: Scorecard analysis
    runs_on:
      - ubuntu-latest
    job_permissions:
      - "security-events: write"
      - "id-token: write"
relatedTo:
  - https://w3id.org/lmodel/github-actions/knowledge/policies/security-policy
sources:
  - id: scorecard.yml
    resource: .github/workflows/scorecard.yml
    title: the header comment
    excerpt: "Runs the OpenSSF Scorecard on this repository and publishes the result, # which the README's badge shows. Each finding also becomes a code scanning # alert."
  - id: scorecard-on
    resource: .github/workflows/scorecard.yml
    title: the on key
    excerpt: '- cron: "17 5 * * 2" # Tuesdays at 05:17 UTC'
  - id: scorecard-default-branch
    resource: .github/workflows/scorecard.yml
    title: the comment above the job's if
    excerpt: Scorecard refuses any branch but the default one.
  - id: scorecard-api
    resource: .github/workflows/scorecard.yml
    title: the header comment on Scorecard's API
    excerpt: "Scorecard's API accepts a published result only from a job on a # GitHub-hosted runner that runs no step but its own action, checkout, # harden-runner and the upload actions, with no write permission at the top."
  - id: security-scorecard-codeql
    resource: SECURITY.md
    title: the row on scorecard.yml and codeql.yml in What executes here
    excerpt: "`scorecard.yml` and `codeql.yml`, which publish the OpenSSF Scorecard and scan the code | Read-only checkout; only the upload of results can write: `security-events: write`, and for Scorecard `id-token: write`."
generated:
  by: process:ktl-librarian
  at: "2026-12-15T13:06:28Z"
status: draft
verified:
  - by: process:ktl-librarian
    at: "2026-12-15T16:29:35Z"
---

# Scorecard (scorecard.yml)

`.github/workflows/scorecard.yml` is the workflow named "Scorecard". A header comment says that it runs the OpenSSF Scorecard on the repository and publishes the result, which the README's badge shows, and that each finding also becomes a code scanning alert.[^scorecard.yml] It runs on a push to `main`, every Tuesday at 05:17 UTC and by hand, and a newer run cancels one still in progress.[^scorecard-on] The file sets `permissions: {}` at the top.

## The analysis job

The `analysis` job, named "Scorecard analysis", runs on `ubuntu-latest` with `security-events: write` and `id-token: write`. A run started by hand goes ahead only on the default branch, because Scorecard refuses any other branch.[^scorecard-default-branch] The job hardens the runner with harden-runner in audit mode and checks the repository out without persisting credentials. It then runs `ossf/scorecard-action` with `publish_results: true`, which writes its result as SARIF to `results.sarif`. A last step uploads that file to code scanning in every case (`if: always()`).

A header comment says that Scorecard's API accepts a published result only from a job that meets three conditions:

- it runs on a GitHub-hosted runner;
- it runs only Scorecard's own action, checkout, harden-runner and the upload actions;
- its workflow does not grant a write permission at the top.[^scorecard-api]

[Security policy](../policies/security-policy.md) lists this workflow among the surfaces where only the upload of results can write.[^security-scorecard-codeql]

[^scorecard.yml]: .github/workflows/scorecard.yml, the header comment
[^scorecard-on]: .github/workflows/scorecard.yml, the on key
[^scorecard-default-branch]: .github/workflows/scorecard.yml, the comment above the job's if
[^scorecard-api]: .github/workflows/scorecard.yml, the header comment on Scorecard's API
[^security-scorecard-codeql]: SECURITY.md, the row on scorecard.yml and codeql.yml in What executes here
