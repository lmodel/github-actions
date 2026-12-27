---
type: GhaWorkflow
id: https://w3id.org/lmodel/github-actions/knowledge/workflows/knowledge-sync
genre: reference
title: Knowledge sync (knowledge-sync.yaml)
description: "The Knowledge sync workflow, .github/workflows/knowledge-sync.yaml: each day at 04:10 UTC and by hand, it moves the ktl pin in .lokf/pyproject.toml and the sidecar's copies to the newest Knowledge Trust Ladder release through one pull request from the knowledge-sync branch, opened with the KNOWLEDGE_SYNC_TOKEN secret, and holds the workflow changes for a person to apply."
resource: .github/workflows/knowledge-sync.yaml
workflow_path: .github/workflows/knowledge-sync.yaml
triggers:
  - schedule
  - workflow_dispatch
permissions:
  - "{}"
jobs:
  - job_id: earlier
    job_name: Read the pin, the newest release and the last pull request (read-only)
    runs_on:
      - ${{ (startsWith(vars.KNOWLEDGE_RUNNER, '{') || startsWith(vars.KNOWLEDGE_RUNNER, '[')) && fromJSON(vars.KNOWLEDGE_RUNNER) || vars.KNOWLEDGE_RUNNER || 'ubuntu-latest' }}
    job_permissions:
      - "contents: read"
      - "pull-requests: read"
  - job_id: sync
    job_name: Sync the copies and the pin (read-only)
    runs_on:
      - ${{ (startsWith(vars.KNOWLEDGE_RUNNER, '{') || startsWith(vars.KNOWLEDGE_RUNNER, '[')) && fromJSON(vars.KNOWLEDGE_RUNNER) || vars.KNOWLEDGE_RUNNER || 'ubuntu-latest' }}
    job_permissions:
      - "contents: read"
  - job_id: lock
    job_name: Check the patch and its lock against the index (read-only)
    runs_on:
      - ${{ (startsWith(vars.KNOWLEDGE_RUNNER, '{') || startsWith(vars.KNOWLEDGE_RUNNER, '[')) && fromJSON(vars.KNOWLEDGE_RUNNER) || vars.KNOWLEDGE_RUNNER || 'ubuntu-latest' }}
    job_permissions:
      - "contents: read"
  - job_id: publish
    job_name: Open or refresh the review pull request (privileged)
    runs_on:
      - ${{ (startsWith(vars.KNOWLEDGE_RUNNER, '{') || startsWith(vars.KNOWLEDGE_RUNNER, '[')) && fromJSON(vars.KNOWLEDGE_RUNNER) || vars.KNOWLEDGE_RUNNER || 'ubuntu-latest' }}
    job_permissions:
      - "contents: read"
relatedTo:
  - https://w3id.org/lmodel/github-actions/knowledge/workflows/knowledge-librarian
sources:
  - id: knowledge-sync.yaml
    resource: .github/workflows/knowledge-sync.yaml
    title: the header comment
    excerpt: "Keeps this host's sidecar copies and skills pin at the newest release of # Knowledge Trust Ladder."
  - id: knowledge-sync-on
    resource: .github/workflows/knowledge-sync.yaml
    title: the on key
    excerpt: '- cron: "10 4 * * *" # each day at 04:10 UTC, so a release reaches this host within a day'
  - id: knowledge-sync-pin
    resource: .github/workflows/knowledge-sync.yaml
    title: the header comment on the pin
    excerpt: "Each day it reads the ktl pin in # .lokf/pyproject.toml and asks this host's package index for the newest ktl. # When the pin is behind, the host's own .lokf/scripts/knowledge-sync.sh # moves the pin, relocks, reads the release's manifest and templates from the # locked package as data, copies them and writes the changelog entry."
  - id: knowledge-sync-one-pr
    resource: .github/workflows/knowledge-sync.yaml
    title: the header comment on one pull request at a time
    excerpt: "A pull request # a person added a commit to is left alone, and so is the branch when it # holds a commit of a person's and no pull request. A tag whose pull request # a person closed without merging is not proposed again by the schedule."
  - id: knowledge-sync-runner
    resource: .github/workflows/knowledge-sync.yaml
    title: the runs-on line of each job
    excerpt: "runs-on: ${{ (startsWith(vars.KNOWLEDGE_RUNNER, '{') || startsWith(vars.KNOWLEDGE_RUNNER, '[')) && fromJSON(vars.KNOWLEDGE_RUNNER) || vars.KNOWLEDGE_RUNNER || 'ubuntu-latest' }}"
  - id: knowledge-sync-token
    resource: .github/workflows/knowledge-sync.yaml
    title: the header comment on the sync token
    excerpt: "`publish` pushes and opens the pull request with the KNOWLEDGE_SYNC_TOKEN # secret, since a pull request opened with GITHUB_TOKEN starts no checks."
  - id: knowledge-sync-environment
    resource: .github/workflows/knowledge-sync.yaml
    title: the header comment on the four jobs
    excerpt: "The three run in the knowledge-sync Environment # for one thing: the credential of a private index, the secrets # UV_INDEX_KNOWLEDGE_USERNAME and UV_INDEX_KNOWLEDGE_PASSWORD."
  - id: knowledge-sync-lock
    resource: .github/workflows/knowledge-sync.yaml
    title: the header comment on uv and the tokens
    excerpt: "uv may build a package of the index to read what it needs, which runs that # package's code. So the token of `sync` and of `lock` cannot write"
  - id: knowledge-sync-held
    resource: .github/workflows/knowledge-sync.yaml
    title: the header comment on the held workflow changes
    excerpt: "The workflow changes a release brings are held, not pushed. A workflow on # a branch pushed with a token runs on that push, can read every repository # secret, and can raise its own token with a permissions: key. So the pushed # branch carries no workflow the release wrote. The held changes are attached # to the run as `knowledge-sync-workflows` and shown in the pull request, and # a person who has read them applies them."
  - id: notice-ktl-sidecar-templates
    resource: NOTICE
    title: the sentence on the ktl-sidecar templates
    excerpt: The scripts under .lokf/scripts/ and .lokf/m365/ and the knowledge-librarian, knowledge-registrar, knowledge-release and knowledge-sync workflows under .github/workflows/ are copies of the ktl-sidecar templates in knowledge-trust-ladder
  - id: contributing-ktl-pin
    resource: CONTRIBUTING.md
    title: the item on the ktl pin
    excerpt: "**The ktl pin and the sidecar copies move together.** ... to move sooner, run `.lokf/scripts/knowledge-sync.sh --pr <tag>`. Never move `ktl==` in `.lokf/pyproject.toml` alone."
generated:
  by: process:ktl-librarian
  at: "2026-12-27T18:53:01Z"
status: draft
verified:
  - by: process:ktl-librarian
    at: "2026-12-15T14:28:28Z"
---

# Knowledge sync (knowledge-sync.yaml)

`.github/workflows/knowledge-sync.yaml` is the workflow named "Knowledge sync". A header comment says that it keeps the host's sidecar copies and skills pin at the newest release of Knowledge Trust Ladder (KTL).[^knowledge-sync.yaml] NOTICE says that it is a copy of a ktl-sidecar template from that repository.[^notice-ktl-sidecar-templates] It runs each day at 04:10 UTC, so that a release reaches the host within a day, and by hand, with an optional release tag to sync to.[^knowledge-sync-on] It does not run an LLM, an agent or release code, and it changes the default branch only through its pull request.

Each day it reads the ktl pin in `.lokf/pyproject.toml` and asks the host's package index for the newest ktl. When the pin is behind, the host's own `.lokf/scripts/knowledge-sync.sh` moves the pin, relocks, reads the release's manifest and templates from the locked package as data, copies them and writes the changelog entry.[^knowledge-sync-pin] The workflow file holds only the triggers, each job's permissions, Environment and secrets, and the actions. The steps' logic is in that script.

## One pull request at a time

The pull request comes from the workflow's own branch, `knowledge-sync`, and is refreshed until it is merged. While it is open, a later run that finds a newer release replaces the branch's commits with a sync to that release. The workflow leaves alone a pull request that a person added a commit to. The schedule does not propose again a tag whose pull request a person closed without merging.[^knowledge-sync-one-pr] A run a person starts goes ahead in every case but one: a pull request that proposes that tag is still open.

## Its four jobs

Each job runs on the runner that the variable `KNOWLEDGE_RUNNER` names, read as JSON when its value starts with `{` or `[` and as a label otherwise, or on `ubuntu-latest` when the variable is not set.[^knowledge-sync-runner] Each runs in the `knowledge-sync` Environment, which does not record a deployment.

- **`earlier`** reads the pin, the newest release and the state of the workflow's branch and last pull request, with `contents: read` and `pull-requests: read`. It is skipped in the repository that publishes the skills, `noelmcloughlin/knowledge-trust-ladder`.
- **`sync`** runs when `earlier` found a tag to sync to, with `contents: read` and no git credentials on disk, and hands the change on as a patch artifact, with its SHA-256.
- **`lock`** runs when `sync` changed something, with `contents: read`. It checks the patch with the default branch's copy of the script, and has uv resolve the lock again from the index. uv may build a package of the index to do so, which runs that package's code. So the tokens of `sync` and `lock` cannot write, and `publish` does not run uv or read an index.[^knowledge-sync-lock]
- **`publish`** keeps `contents: read` for the job's own token. It takes the patch `sync` wrote, by its SHA-256, and puts it on with the default branch's copy of the script, which checks its paths and pin again and keeps every workflow as it is. It then opens or refreshes the pull request, and pushes with the `KNOWLEDGE_SYNC_TOKEN` secret, because a pull request opened with `GITHUB_TOKEN` does not start any checks.[^knowledge-sync-token] Without the secret, it attaches the patch to the run, writes the summary and opens nothing.

`earlier`, `sync` and `lock` use the Environment for one thing: the credential of a private package index, in the secrets `UV_INDEX_KNOWLEDGE_USERNAME` and `UV_INDEX_KNOWLEDGE_PASSWORD`.[^knowledge-sync-environment] `KNOWLEDGE_SYNC_TOKEN` belongs in the same Environment, limited to the default branch, so that a workflow on any other branch cannot read it.

The workflow changes a release brings are held, not pushed. A workflow on a branch pushed with a token runs on that push, can read every repository secret, and can raise its own token with a `permissions:` key. So the run attaches the held changes as `knowledge-sync-workflows`, the pull request shows them, and a person who has read them applies them.[^knowledge-sync-held]

CONTRIBUTING.md says that the ktl pin and the sidecar copies move together, and never to move `ktl==` in `.lokf/pyproject.toml` alone. To move them sooner, a person runs `.lokf/scripts/knowledge-sync.sh --pr <tag>`.[^contributing-ktl-pin] [Knowledge Librarian](knowledge-librarian.md) installs its skill from the ktl package that this pin names.

[^knowledge-sync.yaml]: .github/workflows/knowledge-sync.yaml, the header comment
[^notice-ktl-sidecar-templates]: NOTICE, the sentence on the ktl-sidecar templates
[^knowledge-sync-on]: .github/workflows/knowledge-sync.yaml, the on key
[^knowledge-sync-pin]: .github/workflows/knowledge-sync.yaml, the header comment on the pin
[^knowledge-sync-one-pr]: .github/workflows/knowledge-sync.yaml, the header comment on one pull request at a time
[^knowledge-sync-runner]: .github/workflows/knowledge-sync.yaml, the runs-on line of each job
[^knowledge-sync-token]: .github/workflows/knowledge-sync.yaml, the header comment on the sync token
[^knowledge-sync-environment]: .github/workflows/knowledge-sync.yaml, the header comment on the four jobs
[^knowledge-sync-lock]: .github/workflows/knowledge-sync.yaml, the header comment on uv and the tokens
[^knowledge-sync-held]: .github/workflows/knowledge-sync.yaml, the header comment on the held workflow changes
[^contributing-ktl-pin]: CONTRIBUTING.md, the item on the ktl pin
