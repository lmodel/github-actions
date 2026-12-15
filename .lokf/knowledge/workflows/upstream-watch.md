---
type: GhaWorkflow
id: https://w3id.org/lmodel/github-actions/knowledge/workflows/upstream-watch
genre: reference
title: Upstream watch (upstream-watch.yaml)
description: "The Upstream watch workflow, .github/workflows/upstream-watch.yaml: every Monday at 07:00 UTC and by hand, it runs scripts/check_upstream_release.py against SchemaStore and GitHub's REST API versions, and on a finding opens or updates the issue titled Upstream watch: SchemaStore or the REST API version has moved."
resource: .github/workflows/upstream-watch.yaml
workflow_path: .github/workflows/upstream-watch.yaml
triggers:
  - schedule
  - workflow_dispatch
permissions:
  - "{}"
jobs:
  - job_id: schemastore
    job_name: SchemaStore copy and REST API version are current
    runs_on:
      - ubuntu-latest
    job_permissions:
      - "contents: read"
      - "issues: write"
relatedTo:
  - https://w3id.org/lmodel/github-actions/knowledge/datasets/schemastore-copy
  - https://w3id.org/lmodel/github-actions/knowledge/references/rest-api-rules
sources:
  - id: upstream-watch.yaml
    resource: .github/workflows/upstream-watch.yaml
    title: the header comment, the on key and the schemastore job
    excerpt: "A weekly check on what this repository is built from but does not # control: SchemaStore's workflow and action schemas and GitHub's REST API # versions."
  - id: report-issue.sh
    resource: .github/scripts/report-issue.sh
    title: the issue body and the reuse of an open issue
    excerpt: 'The body is the check''s Markdown report from "$RUNNER_TEMP/report.md", or # a note that the check stopped before writing one, plus a link to the run.'
  - id: report-issue-reuse
    resource: .github/scripts/report-issue.sh
    title: the comment above the issue search
    excerpt: "Only an issue # this workflow opened is reused, so anyone who opens one with the same title first is ignored."
  - id: report-issue-limit
    resource: .github/scripts/report-issue.sh
    title: the header comment on the size limit
    excerpt: "The whole report also goes to the run's summary page. GitHub refuses an # issue or comment body over 65,536 characters, so a longer report is cut at # a line end below that, and the body says where the rest is."
  - resource: scripts/check_upstream_release.py
    title: the checks it makes
generated:
  by: process:ktl-librarian
  at: "2026-12-15T13:06:28Z"
status: draft
verified:
  - by: process:ktl-librarian
    at: "2026-10-28T21:21:37Z"
---

# Upstream watch (upstream-watch.yaml)

`.github/workflows/upstream-watch.yaml` is the workflow named "Upstream watch". A header comment says that it checks weekly what the repository is built from but does not control: SchemaStore's workflow and action schemas and GitHub's REST API versions.[^upstream-watch.yaml] Nothing in a pull request can change them, so it runs on a schedule: every Monday at 07:00 UTC, after the knowledge workflows, and by hand.

Its one job, `schemastore`, named "SchemaStore copy and REST API version are current", runs on `ubuntu-latest` with `contents: read` and `issues: write`. It runs `scripts/check_upstream_release.py` with the job's token, using only Python's standard library, so the runner's Python is enough. When the check fails, `.github/scripts/report-issue.sh` opens an issue titled "Upstream watch: SchemaStore or the REST API version has moved", or comments on the open issue with that title. It reuses only an issue that this workflow opened, so it ignores one with the same title that anyone else opened first.[^report-issue-reuse] The body is the check's Markdown report, or a note that the check stopped before writing one, plus a link to the run.[^report-issue.sh] The whole report also goes to the run's summary page. GitHub refuses an issue or comment body over 65,536 characters, so the script cuts a longer report at a line end below that, and the body says where the rest is.[^report-issue-limit] So a weekly finding is one issue, and it does not depend on anyone reading the run log.

[SchemaStore copy](../datasets/schemastore-copy.md) says what the script compares, and [Move the upstream pins](../playbooks/update-upstream-pins.md) says what to do about the issue.

[^upstream-watch.yaml]: .github/workflows/upstream-watch.yaml, the header comment, the on key and the schemastore job
[^report-issue.sh]: .github/scripts/report-issue.sh, the header comment and the body it writes
[^report-issue-reuse]: .github/scripts/report-issue.sh, the comment above the issue search
[^report-issue-limit]: .github/scripts/report-issue.sh, the header comment on the size limit
