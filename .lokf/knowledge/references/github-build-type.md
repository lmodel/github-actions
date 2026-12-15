---
type: Reference
id: https://w3id.org/lmodel/github-actions/knowledge/references/github-build-type
genre: reference
title: GitHub Actions build type
description: "GitHub's build type for SLSA provenance of a GitHub Actions workflow run (actions.github.io/buildtypes/workflow/v1): the schema writes workflow_path, workflow_repository and runner_environment as it does, takes from it that a reusable workflow that generates provenance is the builder, and so relates GhaReusableWorkflow to lmodel/slsa's SlsaBuildPlatform."
resource: https://actions.github.io/buildtypes/workflow/v1
sources:
  - id: readme.md
    resource: README.md
    title: the What it models and Influences sections
  - id: github_actions_workflow.yaml
    resource: src/github_actions/schema/github_actions_workflow.yaml
    title: the GhaWorkflow attributes and comments, the GhaReusableWorkflow comment and the GhaRunnerEnvironment enum
  - id: github_actions_workflow-builder-id
    resource: src/github_actions/schema/github_actions_workflow.yaml
    title: the first sentence of the comment on GhaReusableWorkflow
    excerpt: "When it generates provenance it is the builder: GitHub's build type sets builder.id to the server's address followed by the job's workflow reference, which names this file and its ref."
  - id: github_actions_workflow-builder
    resource: src/github_actions/schema/github_actions_workflow.yaml
    title: the comment on GhaReusableWorkflow
    excerpt: "So lmodel/slsa's SlsaBuildPlatform, the builder that provenance names, is a related term: this project's mapping, and not a close one, because a reusable workflow that generates no provenance is no builder."
  - id: github_actions_workflow-ref
    resource: src/github_actions/schema/github_actions_workflow.yaml
    title: the GhaWorkflow comment on the ref
    excerpt: The ref a run checks the file out at belongs to the run, and GitHub's build type records it in provenance as workflow.ref; it is not a fact of the file, so it is not modelled here.
  - id: github_actions_action-slsa-steps
    resource: src/github_actions/schema/github_actions_action.yaml
    title: the GhaAction comment on SLSA
    excerpt: SLSA counts the actions a build runs among its steps, which the tenant defines; an action is never a build's trust boundary, as a reusable workflow that signs provenance is.
generated:
  by: process:ktl-librarian
  at: "2026-12-15T13:06:06Z"
status: draft
verified:
  - by: process:ktl-librarian
    at: "2026-12-15T14:28:28Z"
---

# GitHub Actions build type

The README says that a workflow's identity in provenance is `workflow_path`, `workflow_repository` and `runner_environment`, as GitHub's [build type](https://actions.github.io/buildtypes/workflow/v1) for SLSA provenance writes them, and that a workflow's identity comes from the build type.[^readme.md]

The workflow module says how each field follows it:[^github_actions_workflow.yaml]

- `workflow_path` is the file's path from the repository root, as the build type writes `workflow.path`;
- `workflow_repository` is the repository that holds the file, as the build type writes `workflow.repository`: an HTTPS address without `.git`;
- `runner_environment` says whether a job's runner is hosted by GitHub or by the repository's owner, as the build type records it for a run, with the values `github-hosted` and `self-hosted`.

The module's comments add that the build type sets a reusable workflow's `builder.id` to the server's address followed by the job's workflow reference, which names the file and its ref. So a reusable workflow that generates provenance is the builder.[^github_actions_workflow-builder-id] The schema therefore relates `GhaReusableWorkflow` to lmodel/slsa's `SlsaBuildPlatform`, the builder that provenance names. The mapping is related and not close, because a reusable workflow that generates no provenance is no builder.[^github_actions_workflow-builder] The ref at which a run checks out the file belongs to the run, and the build type records it as `workflow.ref`, so the schema does not model it.[^github_actions_workflow-ref] The action module's comment says that SLSA counts the actions a build runs among its steps, which the tenant defines. It adds that an action is never a build's trust boundary, as a reusable workflow that signs provenance is.[^github_actions_action-slsa-steps]

[^readme.md]: README.md, the What it models and Influences sections
[^github_actions_workflow.yaml]: src/github_actions/schema/github_actions_workflow.yaml, the GhaWorkflow attributes and comments and the GhaReusableWorkflow comment
[^github_actions_workflow-builder-id]: src/github_actions/schema/github_actions_workflow.yaml, the first sentence of the comment on GhaReusableWorkflow
[^github_actions_workflow-builder]: src/github_actions/schema/github_actions_workflow.yaml, the comment on GhaReusableWorkflow
[^github_actions_workflow-ref]: src/github_actions/schema/github_actions_workflow.yaml, the GhaWorkflow comment on the ref
[^github_actions_action-slsa-steps]: src/github_actions/schema/github_actions_action.yaml, the GhaAction comment on SLSA
