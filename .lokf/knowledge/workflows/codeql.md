---
type: GhaWorkflow
id: https://w3id.org/lmodel/github-actions/knowledge/workflows/codeql
genre: reference
title: CodeQL (codeql.yml)
description: "The CodeQL workflow, .github/workflows/codeql.yml: on a push to main, every pull request, a Wednesday 03:41 UTC schedule and by hand, its analyze job scans the Python, the JavaScript and the workflows with GitHub's CodeQL without building them, and adds each finding to the code scanning alerts."
resource: .github/workflows/codeql.yml
workflow_path: .github/workflows/codeql.yml
triggers:
  - push
  - pull_request
  - schedule
  - workflow_dispatch
permissions:
  - "{}"
jobs:
  - job_id: analyze
    job_name: Analyze (${{ matrix.language }})
    runs_on:
      - ubuntu-latest
    job_permissions:
      - "contents: read"
      - "security-events: write"
relatedTo:
  - https://w3id.org/lmodel/github-actions/knowledge/policies/security-policy
sources:
  - id: codeql.yml
    resource: .github/workflows/codeql.yml
    title: the header comment
    excerpt: "Scans this repository's Python, its JavaScript and its workflows with # GitHub's CodeQL, and adds each finding to the code scanning alerts."
  - id: codeql-on
    resource: .github/workflows/codeql.yml
    title: the on key
    excerpt: '- cron: "41 3 * * 3" # Wednesdays at 03:41 UTC'
  - id: codeql-build-mode
    resource: .github/workflows/codeql.yml
    title: the header comment on build-mode
    excerpt: "Each # language is read without building or running it (build-mode: none), under # a read-only token beside the security-events: write its upload needs."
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

# CodeQL (codeql.yml)

`.github/workflows/codeql.yml` is the workflow named "CodeQL". A header comment says that it scans the repository's Python, its JavaScript and its workflows with GitHub's CodeQL, and adds each finding to the code scanning alerts.[^codeql.yml] It runs on a push to `main`, on every pull request, every Wednesday at 03:41 UTC and by hand, and a newer run on the same ref cancels an older one.[^codeql-on] The file sets `permissions: {}` at the top.

## The analyze job

The `analyze` job runs on `ubuntu-latest` with `contents: read` and `security-events: write`, once for each language in its matrix: `actions`, `javascript-typescript` and `python`. A failure in one language does not stop the others. Each run hardens the runner with harden-runner in audit mode, checks the repository out without persisting credentials, sets up CodeQL for its language with `build-mode: none`, and analyzes it under the category `/language:<language>`. A header comment says that each language is read without building or running it, under a read-only token beside the `security-events: write` that its upload needs.[^codeql-build-mode]

The job's `name` reads the matrix context, so each run reports a check named after its language, such as `Analyze (python)`. [Required status check](../glossary/required-status-check.md) gives the naming rule. [Security policy](../policies/security-policy.md) lists this workflow among the surfaces where only the upload of results can write.[^security-scorecard-codeql]

[^codeql.yml]: .github/workflows/codeql.yml, the header comment
[^codeql-on]: .github/workflows/codeql.yml, the on key
[^codeql-build-mode]: .github/workflows/codeql.yml, the header comment on build-mode
[^security-scorecard-codeql]: SECURITY.md, the row on scorecard.yml and codeql.yml in What executes here
