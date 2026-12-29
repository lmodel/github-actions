---
type: GhaWorkflow
id: https://w3id.org/lmodel/github-actions/knowledge/workflows/upstream-watch
genre: reference
title: Upstream watch (upstream-watch.yaml)
description: "The Upstream watch workflow, .github/workflows/upstream-watch.yaml: every Monday at 07:00 UTC and by hand, it runs scripts/check_upstream_release.py against SchemaStore and GitHub's REST API versions. On a finding it opens or updates the issue titled Upstream watch: SchemaStore or the REST API version has moved, closes that issue once the check passes again, and tolerates one week where a source does not answer before counting it as a finding."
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
      - "actions: read"
relatedTo:
  - https://w3id.org/lmodel/github-actions/knowledge/datasets/schemastore-copy
  - https://w3id.org/lmodel/github-actions/knowledge/references/rest-api-rules
sources:
  - id: upstream-watch.yaml
    resource: .github/workflows/upstream-watch.yaml
    title: the header comment, the on key and the schemastore job
    excerpt: "A weekly check on what this repository is built from but does not # control: SchemaStore's workflow and action schemas and GitHub's REST API # versions."
  - id: upstream-watch-tolerance
    resource: .github/workflows/upstream-watch.yaml
    title: the comment on closing the issue and tolerating one unanswered week
    excerpt: "A run that passes closes the issue. A source that does not answer fails the # run only when it did not answer the week before either."
  - id: check_upstream_release.py-exit2
    resource: scripts/check_upstream_release.py
    title: the docstring's exit code 2
    excerpt: It exits 2 when nothing else needs a person but a source did not answer, as on a 403, a 503 or a timeout.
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
  at: "2026-12-29T13:46:36Z"
status: draft
verified:
  - by: process:ktl-librarian
    at: "2026-10-28T21:21:37Z"
---

# Upstream watch (upstream-watch.yaml)

`.github/workflows/upstream-watch.yaml` is the workflow named "Upstream watch". A header comment says that it checks weekly what the repository is built from but does not control: SchemaStore's workflow and action schemas and GitHub's REST API versions.[^upstream-watch.yaml] Nothing in a pull request can change them, so it runs on a schedule: every Monday at 07:00 UTC, after the knowledge workflows, and by hand. A later line of the same comment says that a run which passes closes the issue, and that a source which does not answer fails the run only when it did not answer the week before too.[^upstream-watch-tolerance]

Its one job, `schemastore`, named "SchemaStore copy and REST API version are current", runs on `ubuntu-latest` with `contents: read`, `issues: write` to open, update or close the finding's issue, and `actions: read` to read whether last week's sources answered. It runs `scripts/check_upstream_release.py` with the job's token, using only Python's standard library, so the runner's Python is enough, and keeps the step's exit code. The script exits 0 when every source answered and nothing changed, 1 on a finding, and 2 when nothing else needs a person but a source did not answer, as on a 403, a 503 or a timeout.[^check_upstream_release.py-exit2] A step named "Note that a source did not answer" runs only on exit code 2 and writes a warning to the run; the next week's run looks for that step by name, among the last scheduled run's jobs, to tell whether a source has now failed to answer twice running.

`.github/scripts/report-issue.sh` then acts on that code.[^report-issue.sh] On 0 it closes the issue titled "Upstream watch: SchemaStore or the REST API version has moved", when one is open, with a comment that the check passes again. On 2, it first asks whether the last scheduled run also met a source that did not answer: if not, it only warns and exits, tolerating the one unanswered week; if the last run met the same, or the code is any other non-zero value, it goes on to open or update that issue. It reuses only an issue that this workflow opened, so it ignores one with the same title that anyone else opened first.[^report-issue-reuse] The body is the check's Markdown report, or a note that the check stopped before writing one, plus a link to the run.[^report-issue.sh] The whole report also goes to the run's summary page. GitHub refuses an issue or comment body over 65,536 characters, so the script cuts a longer report at a line end below that, and the body says where the rest is.[^report-issue-limit] So a weekly finding is one issue, and it does not depend on anyone reading the run log.

[SchemaStore copy](../datasets/schemastore-copy.md) says what the script compares, and [Move the upstream pins](../playbooks/update-upstream-pins.md) says what to do about the issue.

[^upstream-watch.yaml]: .github/workflows/upstream-watch.yaml, the header comment, the on key and the schemastore job
[^upstream-watch-tolerance]: .github/workflows/upstream-watch.yaml, the comment on closing the issue and tolerating one unanswered week
[^check_upstream_release.py-exit2]: scripts/check_upstream_release.py, the docstring's exit code 2
[^report-issue.sh]: .github/scripts/report-issue.sh, the header comment and the body it writes
[^report-issue-reuse]: .github/scripts/report-issue.sh, the comment above the issue search
[^report-issue-limit]: .github/scripts/report-issue.sh, the header comment on the size limit
