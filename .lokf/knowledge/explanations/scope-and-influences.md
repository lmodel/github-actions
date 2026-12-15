---
type: Explanation
id: https://w3id.org/lmodel/github-actions/knowledge/explanations/scope-and-influences
genre: explanation
title: Scope, influences and mappings
description: "What the github-actions schema renders and leaves out, and why: GitHub's documentation as its source, the designs that shaped it (SLSA, the OpenSSF Baseline and Scorecard, otterdog, LOKF and KTL, lmodel/slsa), its own mappings to CycloneDX 1.7 and schema.org, its related terms in SPDX 3.0.1, in-toto and lmodel/slsa, and the runs, steps and evidence it does not model."
resource: README.md
about:
  - https://w3id.org/lmodel/github-actions/knowledge/datasets/github-actions-linkml-schema
sources:
  - id: readme-rest-api-pages
    resource: README.md
    title: the Rulesets and required checks item of What it models
    excerpt: "**Rulesets and required checks** (`GhaRepositoryRuleset` and `GhaRequiredStatusCheck`, from the REST API's ... at version 2026-03-10)."
  - id: readme-header-pins
    resource: README.md
    title: the paragraph below the list in What it models
    excerpt: The schema header pins the REST API version and the SchemaStore commit of the two JSON Schemas copied into ... and a weekly workflow opens an issue when either changes.
  - id: readme-slsa-influence
    resource: README.md
    title: the SLSA item of Influences
    excerpt: "**SLSA**: a workflow's identity comes from GitHub's build type for SLSA provenance, and ... holds the evidence that a required check held."
  - resource: README.md
    title: the Influences section
  - id: readme-mappings
    resource: README.md
    title: the Mappings section's first line and its CycloneDX item
    excerpt: Every mapping is the project's own. ... a workflow, a job and an action are close to `workflow` and `task`.
  - id: readme-schema-org-mappings
    resource: README.md
    title: the schema.org item of Mappings
    excerpt: "`SoftwareSourceCode` is broader than a workflow or an action, and `PropertyValueSpecification` is close to an input."
  - id: readme-not-modelled
    resource: README.md
    title: the Not modelled here section
    excerpt: Runs and events, such as CDEvents and GitHub's run logs, are records, not facts of a file. GUAC, a graph of SBOMs, provenance and scores, consumes models like this one. SCITT and RATS, which define how evidence is carried and what it means, need no class here.
  - id: about-left-out
    resource: docs/about.md
    title: the What is left out section
    excerpt: Runs and their logs are records, not facts of a file, so the model holds no run, job run or check run, and no workflow `ref`. It models no step of a job, and no parameter of a ruleset's rules other than its required status checks. It names secrets and never holds their values.
  - id: github_actions_workflow-builder-id
    resource: src/github_actions/schema/github_actions_workflow.yaml
    title: the first sentence of the comment on GhaReusableWorkflow
    excerpt: "When it generates provenance it is the builder: GitHub's build type sets builder.id to the server's address followed by the job's workflow reference, which names this file and its ref."
  - id: github_actions_workflow-builder
    resource: src/github_actions/schema/github_actions_workflow.yaml
    title: the comment on GhaReusableWorkflow
    excerpt: "So lmodel/slsa's SlsaBuildPlatform, the builder that provenance names, is a related term: this project's mapping, and not a close one, because a reusable workflow that generates no provenance is no builder."
  - id: github_actions_workflow-spdx-build
    resource: src/github_actions/schema/github_actions_workflow.yaml
    title: the first GhaWorkflow comment
    excerpt: SPDX 3.0.1's Build records one run of a build, such as a run of this workflow, so it is a related term and not a close one.
  - id: github_actions_workflow-triggers
    resource: src/github_actions/schema/github_actions_workflow.yaml
    title: the related mapping of triggers
    excerpt: "related_mappings: - cdx:trigger"
  - id: github_actions_workflow-prefixes
    resource: src/github_actions/schema/github_actions_workflow.yaml
    title: the prefixes
    excerpt: 'cdx: "http://cyclonedx.org/schema/bom-1.7.schema.json#/definitions/" spdx_build: https://spdx.org/rdf/3.0.1/terms/Build/ schema: http://schema.org/ slsa: https://w3id.org/lmodel/slsa/'
  - resource: src/github_actions/schema/github_actions_action.yaml
    title: the mappings of GhaAction and their comment
  - id: github_actions_rules-source-track
    resource: src/github_actions/schema/github_actions_rules.yaml
    title: the first GhaRepositoryRuleset comment
    excerpt: SLSA's Source track calls such rules technical controls on protected named references, and asks that their meaning be documented and their enforcement recorded in attestations; the slsa schema models that evidence.
  - id: github_actions_rules-in-toto
    resource: src/github_actions/schema/github_actions_rules.yaml
    title: the last GhaRequiredStatusCheck comment
    excerpt: in-toto's Test Result predicate is the shape of an attestation of what the check found, so it is a related term and not a close one.
  - id: github_actions_rules-in-toto-prefix
    resource: src/github_actions/schema/github_actions_rules.yaml
    title: the in_toto prefix and the related mapping of GhaRequiredStatusCheck
    excerpt: "in_toto: https://in-toto.io/attestation/ ... - in_toto:test-result/v0.1"
generated:
  by: process:ktl-librarian
  at: "2026-12-15T13:06:06Z"
status: draft
verified:
  - by: process:ktl-librarian
    at: "2026-12-15T14:28:28Z"
---

# Scope, influences and mappings

## What the schema renders

The README says that the schema models what GitHub's documentation says about workflows, reusable workflows, actions, rulesets and required checks, and about a workflow's identity in provenance. It names the source of each class: GitHub's workflow syntax, reusable workflows and metadata syntax pages, and the REST API's rules and check runs pages at version 2026-03-10.[^readme-rest-api-pages] It adds that `workflow_path`, `workflow_repository` and `runner_environment` are written as GitHub's build type writes them.

The schema header pins the REST API version and the SchemaStore commit of the two JSON Schemas copied into `src/github_actions/schema/schemastore/`. A weekly workflow opens an issue when either changes.[^readme-header-pins] [SchemaStore copy](../datasets/schemastore-copy.md) describes the two files.

## Influences

The README names what shaped the design:

- **SLSA.** A workflow's identity comes from GitHub's build type for SLSA provenance, and lmodel/slsa holds the evidence that a required check held.[^readme-slsa-influence]
- **The OpenSSF Baseline and Scorecard.** Their controls read a workflow's inputs, its permissions, a branch's required status checks and dependency pinning, so those facts are fields.
- **otterdog.** It gave the rule that a called job's check is named `caller job / called job`, with a space on each side of the slash.
- **LOKF and the Knowledge Trust Ladder (KTL).** They gave the naming rule, the classes rooted on `Concept`, and the inlined value classes, which let `lokf adapt` run without `--fold`.
- **lmodel/slsa.** It gave the module layout, the release asset and the governance files.

The schema's comments add two points about SLSA. A reusable workflow that generates provenance is the builder: GitHub's build type sets `builder.id` to the server's address followed by the job's workflow reference.[^github_actions_workflow-builder-id] SLSA's Source track calls a ruleset's rules technical controls on protected named references, and asks that their meaning be documented and their enforcement recorded in attestations. The slsa schema models that evidence.[^github_actions_rules-source-track]

## Mappings

The README says that every mapping is the project's own.[^readme-mappings]

- **CycloneDX 1.7.** A workflow, a job and an action are close to its `workflow` and `task`.[^readme-mappings] The workflow module also relates `triggers` to its `trigger`.[^github_actions_workflow-triggers]
- **schema.org.** `SoftwareSourceCode` is broader than a workflow or an action, and `PropertyValueSpecification` is close to an input.[^readme-schema-org-mappings]
- **Related terms.** SPDX 3.0.1's `Build` records one run of a build, such as a run of a workflow, so it is related to `GhaWorkflow` and not close to it.[^github_actions_workflow-spdx-build] in-toto's Test Result predicate is the shape of an attestation of what a required check found, so it is related to `GhaRequiredStatusCheck` and not close to it.[^github_actions_rules-in-toto] lmodel/slsa's `SlsaBuildPlatform`, the builder that provenance names, is related to `GhaReusableWorkflow` and not close to it, because a reusable workflow that generates no provenance is no builder.[^github_actions_workflow-builder]

The workflow module declares the prefixes `cdx:`, `spdx_build:`, `schema:` and `slsa:` for its mappings.[^github_actions_workflow-prefixes] The rules module declares `in_toto:` as `https://in-toto.io/attestation/` and names the predicate `in_toto:test-result/v0.1`.[^github_actions_rules-in-toto-prefix]

## Not modelled

The README says what is not modelled here:[^readme-not-modelled]

- Runs and events, such as CDEvents and GitHub's run logs, are records, not facts of a file.
- GUAC, a graph of SBOMs, provenance and scores, consumes models like this one.
- SCITT and RATS define how evidence is carried and what it means, and need no class here.

`docs/about.md` adds that the model holds no run, job run or check run, and no workflow `ref`. It models no step of a job, and no parameter of a ruleset's rules other than its required status checks. It names secrets and never holds their values.[^about-left-out]

[^readme-rest-api-pages]: README.md, the Rulesets and required checks item of What it models
[^readme-header-pins]: README.md, the paragraph below the list in What it models
[^readme-slsa-influence]: README.md, the SLSA item of Influences
[^readme-mappings]: README.md, the Mappings section's first line and its CycloneDX item
[^readme-schema-org-mappings]: README.md, the schema.org item of Mappings
[^readme-not-modelled]: README.md, the Not modelled here section
[^about-left-out]: docs/about.md, the What is left out section
[^github_actions_workflow-builder-id]: src/github_actions/schema/github_actions_workflow.yaml, the first sentence of the comment on GhaReusableWorkflow
[^github_actions_workflow-builder]: src/github_actions/schema/github_actions_workflow.yaml, the comment on GhaReusableWorkflow
[^github_actions_workflow-spdx-build]: src/github_actions/schema/github_actions_workflow.yaml, the first GhaWorkflow comment
[^github_actions_workflow-triggers]: src/github_actions/schema/github_actions_workflow.yaml, the related mapping of triggers
[^github_actions_workflow-prefixes]: src/github_actions/schema/github_actions_workflow.yaml, the prefixes
[^github_actions_rules-source-track]: src/github_actions/schema/github_actions_rules.yaml, the first GhaRepositoryRuleset comment
[^github_actions_rules-in-toto]: src/github_actions/schema/github_actions_rules.yaml, the last GhaRequiredStatusCheck comment
[^github_actions_rules-in-toto-prefix]: src/github_actions/schema/github_actions_rules.yaml, the in_toto prefix and the related mapping of GhaRequiredStatusCheck
