---
type: GhaWorkflow
id: https://w3id.org/lmodel/github-actions/knowledge/workflows/knowledge-registrar
genre: reference
title: Knowledge Registrar (knowledge-registrar.yaml)
description: "The Knowledge Registrar workflow, .github/workflows/knowledge-registrar.yaml: the gate on the knowledge bundle, run on pull requests that touch .lokf/ or knowledge_bundle/, every Monday at 06:17 UTC and by hand. It validates the bundle and its relation targets, runs the conventions script, checks the run records, and checks that each confirmation by a person that a pull request adds, changes or removes is backed by that person's approval or signed commit."
resource: .github/workflows/knowledge-registrar.yaml
workflow_path: .github/workflows/knowledge-registrar.yaml
triggers:
  - pull_request
  - schedule
  - workflow_dispatch
permissions:
  - "{}"
jobs:
  - job_id: validate
    job_name: Validate the LOKF bundle
    runs_on:
      - ${{ (startsWith(vars.KNOWLEDGE_RUNNER, '{') || startsWith(vars.KNOWLEDGE_RUNNER, '[')) && fromJSON(vars.KNOWLEDGE_RUNNER) || vars.KNOWLEDGE_RUNNER || 'ubuntu-latest' }}
    job_permissions:
      - "contents: read"
  - job_id: provenance
    job_name: Check new human confirmations
    runs_on:
      - ${{ (startsWith(vars.KNOWLEDGE_RUNNER, '{') || startsWith(vars.KNOWLEDGE_RUNNER, '[')) && fromJSON(vars.KNOWLEDGE_RUNNER) || vars.KNOWLEDGE_RUNNER || 'ubuntu-latest' }}
    job_permissions:
      - "contents: read"
      - "pull-requests: read"
  - job_id: attestation
    job_name: Attest to an unbacked confirmation
    runs_on:
      - ${{ (startsWith(vars.KNOWLEDGE_RUNNER, '{') || startsWith(vars.KNOWLEDGE_RUNNER, '[')) && fromJSON(vars.KNOWLEDGE_RUNNER) || vars.KNOWLEDGE_RUNNER || 'ubuntu-latest' }}
    job_permissions:
      - "{}"
sources:
  - id: knowledge-registrar.yaml
    resource: .github/workflows/knowledge-registrar.yaml
    title: the header comment
    excerpt: "The registrar's job: keep the LOKF knowledge bundle's records well-formed and # provenanced. It never judges whether their content is true; that is the # curator's job."
  - id: knowledge-registrar-on
    resource: .github/workflows/knowledge-registrar.yaml
    title: the on key
    excerpt: '- cron: "17 6 * * 1" # Mondays at 06:17 UTC'
  - id: knowledge-registrar-jobs
    resource: .github/workflows/knowledge-registrar.yaml
    title: the header comment on the three jobs
    excerpt: "Three jobs, and none of them can write to the # repository: each runs with a read-only token, keeps no credential on disk, # and runs no LLM or agent."
  - id: knowledge-registrar-runner
    resource: .github/workflows/knowledge-registrar.yaml
    title: the runs-on line of each job
    excerpt: "runs-on: ${{ (startsWith(vars.KNOWLEDGE_RUNNER, '{') || startsWith(vars.KNOWLEDGE_RUNNER, '[')) && fromJSON(vars.KNOWLEDGE_RUNNER) || vars.KNOWLEDGE_RUNNER || 'ubuntu-latest' }}"
  - id: knowledge-registrar-validate
    resource: .github/workflows/knowledge-registrar.yaml
    title: the header comment on validate
    excerpt: "`lokf validate --check-refs`, which checks # the schema, every relation target and, # with lokf's shacl extra, LOKF's shapes"
  - id: knowledge-registrar-run-records
    resource: .github/workflows/knowledge-registrar.yaml
    title: the comment above the run-record check
    excerpt: "This checks the # records on the branch again, so one edited by hand is refused."
  - id: knowledge-registrar-provenance
    resource: .github/workflows/knowledge-registrar.yaml
    title: the header comment on provenance
    excerpt: "event the diff adds, # changes or removes, that person: # approved the concept as it stands -> ok # signed the commit, per GitHub -> ok # neither -> unbacked"
  - id: knowledge-registrar-attestation
    resource: .github/workflows/knowledge-registrar.yaml
    title: the header comment on attestation
    excerpt: "pauses until a reviewer of the configured # environment clicks Approve; the click is # logged with the run."
  - id: knowledge-registrar-evidence
    resource: .github/workflows/knowledge-registrar.yaml
    title: the header comment on the evidence
    excerpt: "The evidence is GitHub's own record of approvals and signature checks, # never the pull request's text. What this file does not prove is that the # named person read the source."
  - id: notice-ktl-sidecar-templates
    resource: NOTICE
    title: the sentence on the ktl-sidecar templates
    excerpt: The scripts under .lokf/scripts/ and .lokf/m365/ and the knowledge-librarian, knowledge-registrar, knowledge-release and knowledge-sync workflows under .github/workflows/ are copies of the ktl-sidecar templates in knowledge-trust-ladder
  - id: contributing-bundle-changes
    resource: CONTRIBUTING.md
    title: the item on knowledge-bundle changes
    excerpt: "**Knowledge-bundle changes**: `cd .lokf && just lokf-validate` must pass, and `knowledge-registrar.yaml` runs on any `.lokf/**` change."
generated:
  by: process:ktl-librarian
  at: "2026-12-27T18:53:01Z"
status: draft
verified:
  - by: process:ktl-librarian
    at: "2026-12-15T14:28:28Z"
---

# Knowledge Registrar (knowledge-registrar.yaml)

`.github/workflows/knowledge-registrar.yaml` is the workflow named "Knowledge Registrar". A header comment says that it keeps the knowledge bundle's records well formed, with their provenance recorded, and never judges whether their content is true, which is the curator's job.[^knowledge-registrar.yaml] NOTICE says that it is a copy of a ktl-sidecar template from the Knowledge Trust Ladder (KTL) repository.[^notice-ktl-sidecar-templates]

It runs on a pull request that touches `.lokf/`, `knowledge_bundle/` or the workflow itself, every Monday at 06:17 UTC, and by hand.[^knowledge-registrar-on] CONTRIBUTING.md says that it runs on any `.lokf/**` change, and that `cd .lokf && just lokf-validate` must pass for a change to the knowledge bundle.[^contributing-bundle-changes]

## Its three jobs

None of its three jobs can write to the repository: each runs with a read-only token, does not keep a credential on disk, and does not run an LLM or agent.[^knowledge-registrar-jobs] Each runs on the runner that the variable `KNOWLEDGE_RUNNER` names, read as JSON when its value starts with `{` or `[` and as a label otherwise, or on `ubuntu-latest` when the variable is not set.[^knowledge-registrar-runner]

- **`validate`**, named "Validate the LOKF bundle", runs every time, with `contents: read`. It runs `just lokf-check-refs` in `.lokf/`, which is `lokf validate --check-refs`: it checks the schema, every relation target and, with lokf's shacl extra, LOKF's shapes.[^knowledge-registrar-validate] The recipe passes the domain vocabulary that the `schema :=` line of `.lokf/justfile` names. The job then runs the conventions script, `.lokf/scripts/knowledge-conventions.sh`, which on a pull request also reads each of its commits. Last, it checks the run records on the branch, so that a record edited by hand is refused.[^knowledge-registrar-run-records]
- **`provenance`**, named "Check new human confirmations", runs on pull requests, with `contents: read` and `pull-requests: read`. For each event by a person that the diff adds, changes or removes, it passes when that person approved the concept as it stands or signed the commit, as GitHub reports it. Otherwise it calls the event unbacked.[^knowledge-registrar-provenance] When `.lokf/curators/` holds curators' keys, a second check verifies the same signatures with plain git.
- **`attestation`**, named "Attest to an unbacked confirmation", runs only for an unbacked confirmation, with no token scope. It pauses until a reviewer of the Environment that the variable `KNOWLEDGE_CURATION_ENVIRONMENT` names clicks Approve, and the click is logged with the run.[^knowledge-registrar-attestation]

The header comment adds that the evidence is GitHub's own record of approvals and signature checks, never the pull request's text, and that the workflow does not prove that the named person read the source.[^knowledge-registrar-evidence]

[^knowledge-registrar.yaml]: .github/workflows/knowledge-registrar.yaml, the header comment
[^notice-ktl-sidecar-templates]: NOTICE, the sentence on the ktl-sidecar templates
[^knowledge-registrar-on]: .github/workflows/knowledge-registrar.yaml, the on key
[^contributing-bundle-changes]: CONTRIBUTING.md, the item on knowledge-bundle changes
[^knowledge-registrar-jobs]: .github/workflows/knowledge-registrar.yaml, the header comment on the three jobs
[^knowledge-registrar-runner]: .github/workflows/knowledge-registrar.yaml, the runs-on line of each job
[^knowledge-registrar-validate]: .github/workflows/knowledge-registrar.yaml, the header comment on validate
[^knowledge-registrar-run-records]: .github/workflows/knowledge-registrar.yaml, the comment above the run-record check
[^knowledge-registrar-provenance]: .github/workflows/knowledge-registrar.yaml, the header comment on provenance
[^knowledge-registrar-attestation]: .github/workflows/knowledge-registrar.yaml, the header comment on attestation
[^knowledge-registrar-evidence]: .github/workflows/knowledge-registrar.yaml, the header comment on the evidence
