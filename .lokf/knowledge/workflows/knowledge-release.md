---
type: GhaWorkflow
id: https://w3id.org/lmodel/github-actions/knowledge/workflows/knowledge-release
genre: reference
title: Knowledge Release (knowledge-release.yaml)
description: "The Knowledge Release workflow, .github/workflows/knowledge-release.yaml: dispatched with a release's tag, or started by a published release once KNOWLEDGE_RELEASE_ENABLED is true, it attaches `knowledge-<tag>-<name>.zip`, the domain schema as `schema-<tag>-<name>.yaml` and an evidence table to the release, but only when the bundle or its domain schema differs from the last release that carries a bundle, or when force is set."
resource: .github/workflows/knowledge-release.yaml
workflow_path: .github/workflows/knowledge-release.yaml
triggers:
  - release
  - workflow_dispatch
permissions:
  - "{}"
jobs:
  - job_id: pack
    job_name: Validate and pack the bundle (read-only)
    runs_on:
      - ${{ (startsWith(vars.KNOWLEDGE_RUNNER, '{') || startsWith(vars.KNOWLEDGE_RUNNER, '[')) && fromJSON(vars.KNOWLEDGE_RUNNER) || vars.KNOWLEDGE_RUNNER || 'ubuntu-latest' }}
    job_permissions:
      - "contents: read"
  - job_id: attach
    job_name: Attach the zip to the release (privileged)
    runs_on:
      - ${{ (startsWith(vars.KNOWLEDGE_RUNNER, '{') || startsWith(vars.KNOWLEDGE_RUNNER, '[')) && fromJSON(vars.KNOWLEDGE_RUNNER) || vars.KNOWLEDGE_RUNNER || 'ubuntu-latest' }}
    job_permissions:
      - "contents: write"
      - "id-token: write"
      - "attestations: write"
relatedTo:
  - https://w3id.org/lmodel/github-actions/knowledge/datasets/github-actions-linkml-schema
sources:
  - id: knowledge-release.yaml
    resource: .github/workflows/knowledge-release.yaml
    title: the header comment
    excerpt: "Attaches the LOKF knowledge bundle to a GitHub release as a zip file, so a # reader can take the bundle as it stood at that release without cloning the # repository"
  - id: knowledge-release-assets
    resource: .github/workflows/knowledge-release.yaml
    title: the header comment on the files beside the zip
    excerpt: "that file goes beside the bundle too, as # schema-<tag>-<name>.yaml with its own .sha256, so a federation that admits # this bundle can validate it on its own terms. An evidence table goes beside # the bundle as well, as evidence-<tag>-<name>.tsv with its own .sha256: one # row for each concept's `generated` record and each `verified` event, for an # auditor's spreadsheet."
  - id: knowledge-release-name
    resource: .github/workflows/knowledge-release.yaml
    title: the comment above the pack step
    excerpt: "A host whose published name differs from # its repository's (a package renamed for PyPI, say) sets it in the # KNOWLEDGE_RELEASE_NAME repository variable."
  - id: knowledge-release-start
    resource: .github/workflows/knowledge-release.yaml
    title: the header comment on the two ways to start it
    excerpt: 'release published runs only once the KNOWLEDGE_RELEASE_ENABLED # repository variable is "true"'
  - id: knowledge-release-compare
    resource: .github/workflows/knowledge-release.yaml
    title: the header comment on the comparison
    excerpt: "A release whose bundle and domain vocabulary are unchanged gets no zip. ... It compares the justfile's `schema :=` # line and the schema's files the same way. When both match, the run ends # green with a notice and uploads nothing."
  - id: knowledge-release-runner
    resource: .github/workflows/knowledge-release.yaml
    title: the runs-on line of each job
    excerpt: "runs-on: ${{ (startsWith(vars.KNOWLEDGE_RUNNER, '{') || startsWith(vars.KNOWLEDGE_RUNNER, '[')) && fromJSON(vars.KNOWLEDGE_RUNNER) || vars.KNOWLEDGE_RUNNER || 'ubuntu-latest' }}"
  - id: knowledge-release-reproducible
    resource: .github/workflows/knowledge-release.yaml
    title: the comment above the pack step
    excerpt: "A reader can # rebuild the zip from the tag and compare checksums, and an unchanged # bundle has the same checksum at every release."
  - id: knowledge-release-attest
    resource: .github/workflows/knowledge-release.yaml
    title: the comment above the attestation step
    excerpt: 'a private repository needs GitHub Enterprise Cloud, so the # step skips itself there unless the repository variable # KNOWLEDGE_ATTEST_PRIVATE is "true".'
  - id: notice-ktl-sidecar-templates
    resource: NOTICE
    title: the sentence on the ktl-sidecar templates
    excerpt: The scripts under .lokf/scripts/ and .lokf/m365/ and the knowledge-librarian, knowledge-registrar, knowledge-release and knowledge-sync workflows under .github/workflows/ are copies of the ktl-sidecar templates in knowledge-trust-ladder
  - id: readme-ktl-schema-copy
    resource: README.md
    title: the Knowledge Trust Ladder (KTL) section
    excerpt: A release carries the copy as `schema-<tag>-github-actions.yaml`, on the terms
  - id: contributing-release-dispatch
    resource: CONTRIBUTING.md
    title: the item on the release in Releasing (maintainers)
    excerpt: Once `KNOWLEDGE_RELEASE_ENABLED` is `true`, it dispatches `.github/workflows/knowledge-release.yaml`, which attaches the schema copy and the bundle when either changed since the newest release that carries them. Its `force` input skips that comparison, to repair a release's assets.
generated:
  by: process:ktl-librarian
  at: "2026-12-15T13:06:28Z"
status: draft
verified:
  - by: process:ktl-librarian
    at: "2026-12-15T14:28:28Z"
---

# Knowledge Release (knowledge-release.yaml)

`.github/workflows/knowledge-release.yaml` is the workflow named "Knowledge Release". A header comment says that it attaches the knowledge bundle to a GitHub release as a zip file, so that a reader can take the bundle as it stood at that release without cloning the repository.[^knowledge-release.yaml] It does not run an LLM or agent, and it never commits or pushes. NOTICE says that it is a copy of a ktl-sidecar template from the Knowledge Trust Ladder (KTL) repository.[^notice-ktl-sidecar-templates]

## What a release gets

The zip is `knowledge-<tag>-<name>.zip`, with its `.sha256`. These files go beside it:

- the domain vocabulary that the `schema :=` line of `.lokf/justfile` names, as `schema-<tag>-<name>.yaml` with its own `.sha256`, so that a federation that admits this bundle can validate it on its own terms;
- an evidence table, `evidence-<tag>-<name>.tsv` with its own `.sha256`, with one row for each concept's `generated` record and each `verified` event, for an auditor's spreadsheet;[^knowledge-release-assets]
- the signed build provenance of those files, as `provenance-<tag>-<name>.intoto.jsonl`, when `attach` attests them;
- one Microsoft 365 Copilot skill zip for each instructions file in `.lokf/m365/`, when the repository variable `KNOWLEDGE_M365_ENABLED` is `true` and the host has installed `.lokf/m365/`.

`<name>` is the repository's name, unless the repository variable `KNOWLEDGE_RELEASE_NAME` sets another.[^knowledge-release-name] The README says that a release carries the domain schema's copy as `schema-<tag>-github-actions.yaml`.[^readme-ktl-schema-copy]

## How it starts

A person, or [Semantic release](semantic-release.md), dispatches it with an existing release's tag and an optional `force` input. A published release starts it too, but only once the repository variable `KNOWLEDGE_RELEASE_ENABLED` is `true`.[^knowledge-release-start] A header comment says that GitHub does not start a workflow for a release created with the default `GITHUB_TOKEN`, so a release job that makes the release that way dispatches this workflow instead.

## When a release gets no zip

A release whose bundle and domain vocabulary are unchanged does not get a zip. The `pack` job compares the bundle's git tree at the tag with its tree at the newest other published release that carries a knowledge bundle. It compares the `schema :=` line of the justfile and the schema's files the same way, and when both match, the run ends with a notice and uploads nothing.[^knowledge-release-compare] The `force` input of a manual run skips the comparison, for repairing a release's assets.

CONTRIBUTING.md says that Semantic release dispatches this workflow once `KNOWLEDGE_RELEASE_ENABLED` is `true`, and that the run attaches the schema copy and the bundle when either changed since the newest release that carries them.[^contributing-release-dispatch]

## Its two jobs

Both jobs run on the runner that the variable `KNOWLEDGE_RUNNER` names, read as JSON when its value starts with `{` or `[` and as a label otherwise, or on `ubuntu-latest` when the variable is not set.[^knowledge-release-runner]

- **`pack`**, named "Validate and pack the bundle (read-only)", runs with `contents: read`. It refuses a tag that is not of the form `vMAJOR.MINOR.PATCH`, and makes the comparison above. When something changed, it validates the bundle and its relation targets and runs the conventions script, as the registrar's gate runs them, and packs the files. The same bundle always gives the same zip, so a reader can rebuild the zip from the tag and compare checksums.[^knowledge-release-reproducible]
- **`attach`**, named "Attach the zip to the release (privileged)", runs only when `pack` packed something, with `contents: write`, `id-token: write` and `attestations: write`. It does not run third-party packages, and it checks each file against its checksum. It attests build provenance when the repository is public, or when the repository variable `KNOWLEDGE_ATTEST_PRIVATE` is `true`.[^knowledge-release-attest] It uploads the files to the release with `--clobber`, which replaces an earlier upload of the same name, so that a second run for one tag repairs its assets.

[^knowledge-release.yaml]: .github/workflows/knowledge-release.yaml, the header comment
[^notice-ktl-sidecar-templates]: NOTICE, the sentence on the ktl-sidecar templates
[^knowledge-release-assets]: .github/workflows/knowledge-release.yaml, the header comment on the files beside the zip
[^knowledge-release-name]: .github/workflows/knowledge-release.yaml, the comment above the pack step
[^readme-ktl-schema-copy]: README.md, the Knowledge Trust Ladder (KTL) section
[^knowledge-release-start]: .github/workflows/knowledge-release.yaml, the header comment on the two ways to start it
[^knowledge-release-compare]: .github/workflows/knowledge-release.yaml, the header comment on the comparison
[^contributing-release-dispatch]: CONTRIBUTING.md, the item on the release in Releasing (maintainers)
[^knowledge-release-runner]: .github/workflows/knowledge-release.yaml, the runs-on line of each job
[^knowledge-release-reproducible]: .github/workflows/knowledge-release.yaml, the comment above the pack step
[^knowledge-release-attest]: .github/workflows/knowledge-release.yaml, the comment above the attestation step
