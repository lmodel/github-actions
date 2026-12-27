---
type: GhaWorkflow
id: https://w3id.org/lmodel/github-actions/knowledge/workflows/knowledge-librarian
genre: reference
title: Knowledge Librarian (knowledge-librarian.yaml)
description: "The Knowledge Librarian workflow, .github/workflows/knowledge-librarian.yaml: once a week at 05:17 UTC, on the weekday that KNOWLEDGE_LIBRARIAN_DAY or the repository's ID picks, and by hand, once KNOWLEDGE_LIBRARIAN_ENABLED is true, it runs an LLM agent with the ktl-librarian skill from the ktl package that .lokf/pyproject.toml pins, in a read-only job. Jobs with no agent apply its patch file on a clean runner, open the review pull request and keep a record of each run."
resource: .github/workflows/knowledge-librarian.yaml
workflow_path: .github/workflows/knowledge-librarian.yaml
triggers:
  - schedule
  - workflow_dispatch
permissions:
  - "{}"
jobs:
  - job_id: earlier
    job_name: Read what became of the earlier pull requests (read-only, no agent)
    runs_on:
      - ${{ (startsWith(vars.KNOWLEDGE_RUNNER, '{') || startsWith(vars.KNOWLEDGE_RUNNER, '[')) && fromJSON(vars.KNOWLEDGE_RUNNER) || vars.KNOWLEDGE_RUNNER || 'ubuntu-latest' }}
    job_permissions:
      - "pull-requests: read"
  - job_id: refresh
    job_name: Refresh the LOKF bundle (agent, read-only)
    runs_on:
      - ${{ (startsWith(vars.KNOWLEDGE_RUNNER, '{') || startsWith(vars.KNOWLEDGE_RUNNER, '[')) && fromJSON(vars.KNOWLEDGE_RUNNER) || vars.KNOWLEDGE_RUNNER || 'ubuntu-latest' }}
    job_permissions:
      - "contents: read"
      - "copilot-requests: write"
  - job_id: apply
    job_name: Apply the patch file on a clean runner (read-only, no agent)
    runs_on:
      - ${{ (startsWith(vars.KNOWLEDGE_RUNNER, '{') || startsWith(vars.KNOWLEDGE_RUNNER, '[')) && fromJSON(vars.KNOWLEDGE_RUNNER) || vars.KNOWLEDGE_RUNNER || 'ubuntu-latest' }}
    job_permissions:
      - "contents: read"
  - job_id: publish
    job_name: Open the review PR (privileged, no agent)
    runs_on:
      - ${{ (startsWith(vars.KNOWLEDGE_RUNNER, '{') || startsWith(vars.KNOWLEDGE_RUNNER, '[')) && fromJSON(vars.KNOWLEDGE_RUNNER) || vars.KNOWLEDGE_RUNNER || 'ubuntu-latest' }}
    job_permissions:
      - "contents: write"
      - "pull-requests: write"
  - job_id: record
    job_name: Write the run record (read-only, no agent)
    runs_on:
      - ${{ (startsWith(vars.KNOWLEDGE_RUNNER, '{') || startsWith(vars.KNOWLEDGE_RUNNER, '[')) && fromJSON(vars.KNOWLEDGE_RUNNER) || vars.KNOWLEDGE_RUNNER || 'ubuntu-latest' }}
    job_permissions:
      - "contents: read"
  - job_id: keep
    job_name: Add the run record to its branch (privileged, no agent)
    runs_on:
      - ${{ (startsWith(vars.KNOWLEDGE_RUNNER, '{') || startsWith(vars.KNOWLEDGE_RUNNER, '[')) && fromJSON(vars.KNOWLEDGE_RUNNER) || vars.KNOWLEDGE_RUNNER || 'ubuntu-latest' }}
    job_permissions:
      - "contents: write"
sources:
  - id: knowledge-librarian.yaml
    resource: .github/workflows/knowledge-librarian.yaml
    title: the header comment
    excerpt: 'It NEVER pushes to the default branch and NEVER auto-merges; no changes # -> no PR; a scheduled week with nothing waiting for the librarian runs no # agent; and it is inert until KNOWLEDGE_LIBRARIAN_ENABLED is set to "true".'
  - id: knowledge-librarian-on
    resource: .github/workflows/knowledge-librarian.yaml
    title: the comment under the on key
    excerpt: Daily at 05:17 UTC, with one line for each weekday.
  - id: knowledge-librarian-day
    resource: .github/workflows/knowledge-librarian.yaml
    title: the header comment on the weekday
    excerpt: "a scheduled run goes ahead on one weekday # of this repository's own: KNOWLEDGE_LIBRARIAN_DAY when it is set, else the # one the repository's numeric ID picks."
  - id: knowledge-librarian-runner
    resource: .github/workflows/knowledge-librarian.yaml
    title: the runs-on line of each job
    excerpt: "runs-on: ${{ (startsWith(vars.KNOWLEDGE_RUNNER, '{') || startsWith(vars.KNOWLEDGE_RUNNER, '[')) && fromJSON(vars.KNOWLEDGE_RUNNER) || vars.KNOWLEDGE_RUNNER || 'ubuntu-latest' }}"
  - id: knowledge-librarian-skill
    resource: .github/workflows/knowledge-librarian.yaml
    title: the comment above the skill's install step
    excerpt: "Install ktl-librarian fresh on every run, from the ktl package that # .lokf/pyproject.toml pins and .lokf/uv.lock holds by hash"
  - id: knowledge-librarian-scope
    resource: .github/workflows/knowledge-librarian.yaml
    title: the security rationale above the agent step
    excerpt: "A post-run # check fails if the agent writes anything but .lokf/patch.yaml"
  - id: knowledge-librarian-gate
    resource: .github/workflows/knowledge-librarian.yaml
    title: the comment above the conventions step of apply
    excerpt: "The registrar's gate runs on the pull request this workflow opens only # once a person approves its runs (see `publish`), so its second half # runs here"
  - id: knowledge-librarian-records
    resource: .github/workflows/knowledge-librarian.yaml
    title: the header comment on the run record
    excerpt: "`keep` # commits it to the branch knowledge-run-records, under .lokf/runs/, where # the records gather. They do not go through a pull request"
  - id: knowledge-librarian-setup
    resource: .github/workflows/knowledge-librarian.yaml
    title: the setup comment above the agent step
    excerpt: "Set AGENT_API_KEY_ENV to the name the agent reads its credential # from: COPILOT_GITHUB_TOKEN for Copilot CLI, ANTHROPIC_API_KEY for # Claude Code."
  - id: knowledge-librarian-quiet
    resource: .github/workflows/knowledge-librarian.yaml
    title: the comment above the quiet check
    excerpt: "In a # month's first seven days a scheduled run goes ahead regardless"
  - id: notice-ktl-sidecar-templates
    resource: NOTICE
    title: the sentence on the ktl-sidecar templates
    excerpt: The scripts under .lokf/scripts/ and .lokf/m365/ and the knowledge-librarian, knowledge-registrar, knowledge-release and knowledge-sync workflows under .github/workflows/ are copies of the ktl-sidecar templates in knowledge-trust-ladder
  - id: contributing-agent-skills
    resource: CONTRIBUTING.md
    title: the Agent skills section
    excerpt: CI installs the librarian skill at run time, pinned to a release.
  - id: contributing-ktl-pin
    resource: CONTRIBUTING.md
    title: the item on the ktl pin
    excerpt: "**The ktl pin and the sidecar copies move together.** ... to move sooner, run `.lokf/scripts/knowledge-sync.sh --pr <tag>`. Never move `ktl==` in `.lokf/pyproject.toml` alone."
  - id: contributing-ai-tools
    resource: CONTRIBUTING.md
    title: the Using AI tools section
    excerpt: sets the rules, for people and the scheduled `knowledge-librarian` agent alike.
generated:
  by: process:ktl-librarian
  at: "2026-12-27T18:53:01Z"
status: draft
verified:
  - by: process:ktl-librarian
    at: "2026-12-15T14:28:28Z"
relatedTo:
  - https://w3id.org/lmodel/github-actions/knowledge/workflows/knowledge-registrar
---

# Knowledge Librarian (knowledge-librarian.yaml)

`.github/workflows/knowledge-librarian.yaml` is the workflow named "Knowledge Librarian". A header comment says that it runs an LLM librarian that keeps `.lokf/` in step with the repository, validates the result and opens a review pull request with whatever changed. It never pushes to the default branch and never merges automatically. It does nothing until the repository variable `KNOWLEDGE_LIBRARIAN_ENABLED` is `true`.[^knowledge-librarian.yaml] Its schedule fires every day at 05:17 UTC.[^knowledge-librarian-on] A scheduled run goes ahead on one weekday of the repository's own, which the variable `KNOWLEDGE_LIBRARIAN_DAY` names when it is set, and which the repository's numeric ID picks otherwise.[^knowledge-librarian-day] A run that a person starts goes ahead on any day. NOTICE says that it is a copy of a ktl-sidecar template from the Knowledge Trust Ladder (KTL) repository.[^notice-ktl-sidecar-templates]

## Its six jobs

Every job runs on the runner that the variable `KNOWLEDGE_RUNNER` names, read as JSON when its value starts with `{` or `[` and as a label otherwise, or on `ubuntu-latest` when the variable is not set.[^knowledge-librarian-runner]

- **`earlier`** decides whether a scheduled run is due on this weekday, and the other jobs are skipped when it is not. It then reads what became of the pull requests the workflow opened before, with `pull-requests: read` only and no agent. While one is still open, a scheduled run does not open a second one. A scheduled run also does not propose again what a person declined by closing one without merging, until the source moves or a reader asks again. A run a person starts does neither.
- **`refresh`** runs the agent in the `knowledge-librarian` Environment, under a read-only token with no git credentials on disk, with `contents: read` and `copilot-requests: write`. It installs the ktl-librarian skill fresh on every run with `ktl skills install`, from the ktl package that `.lokf/pyproject.toml` pins and `.lokf/uv.lock` holds by hash.[^knowledge-librarian-skill] It then runs the wrapper `.lokf/scripts/knowledge-librarian.sh`. A check after the run fails if the agent wrote anything but `.lokf/patch.yaml`.[^knowledge-librarian-scope] The job hands on that patch file and nothing the agent made from it.
- **`apply`** does not run the agent. It runs on a runner the agent never shared, with `contents: read`. It applies the patch file with the default branch's pen and toolkit, validates the result, and hands the bundle change to `publish` as a patch artifact. The [Knowledge Registrar](knowledge-registrar.md) gate runs on the pull request this workflow opens only once a person approves its runs, so `apply` runs the gate's conventions check itself.[^knowledge-librarian-gate]
- **`publish`** runs when `apply` changed something, with `contents: write` and `pull-requests: write`, and does not run agent code. It checks the patch again on a clean checkout and refuses one that adds, changes or removes a person's event or note. It then pushes a branch named `knowledge-librarian/<date>-<run id>` and opens the review pull request.
- **`record`** runs read-only and with no agent. For every run that gets past the switch on its day, it writes a run record: which skill, model and harness ran, on which commit, which checks ran and how the run ended. It checks the record against `.lokf/schema/run-record.yaml`.
- **`keep`** holds `contents: write`. It commits the record to the branch `knowledge-run-records`, under `.lokf/runs/`, and does not open a pull request.[^knowledge-librarian-records] A run whose record could not be written fails `record` and blocks nothing else.

## Settings it reads

A comment in `refresh` says to set the variables on the repository, and the secrets on the `knowledge-librarian` Environment, limited to the default branch. `AGENT_CLI` names the agent command, and `AGENT_PROMPT_FLAG` says how the wrapper passes the prompt. `AGENT_API_KEY_ENV` names the variable the agent reads its credential from: `COPILOT_GITHUB_TOKEN` for Copilot CLI, or `ANTHROPIC_API_KEY` for Claude Code.[^knowledge-librarian-setup] Either `AGENT_USE_JOB_TOKEN` set to `true`, which makes the job's own token the credential, or the `AGENT_API_KEY` secret supplies it. When `KNOWLEDGE_RETRIEVAL` is `true`, each run that changes the bundle also scores whether the index leads the agent to the concept behind each question readers asked, which costs one more agent call.

A scheduled run skips the agent when nothing waits for it: no source moved after its concept's stamp, no note a person left after the librarian last looked, no concept without a stamp, and no reader feedback. In a month's first seven days a scheduled run goes ahead regardless, because the work list never fetches a source given as a URL and does not name a file that the source map leaves out.[^knowledge-librarian-quiet]

CONTRIBUTING.md says that CI installs the librarian skill at run time, pinned to a release.[^contributing-agent-skills] It also says that the ktl pin and the sidecar copies move together, and never to move `ktl==` in `.lokf/pyproject.toml` alone.[^contributing-ktl-pin] [Knowledge sync](knowledge-sync.md) moves both. [AI covenant](../policies/ai-covenant.md) sets the rules for people and for this workflow's agent alike.[^contributing-ai-tools]

[^knowledge-librarian.yaml]: .github/workflows/knowledge-librarian.yaml, the header comment
[^knowledge-librarian-on]: .github/workflows/knowledge-librarian.yaml, the comment under the on key
[^knowledge-librarian-day]: .github/workflows/knowledge-librarian.yaml, the header comment on the weekday
[^notice-ktl-sidecar-templates]: NOTICE, the sentence on the ktl-sidecar templates
[^knowledge-librarian-runner]: .github/workflows/knowledge-librarian.yaml, the runs-on line of each job
[^knowledge-librarian-skill]: .github/workflows/knowledge-librarian.yaml, the comment above the skill's install step
[^knowledge-librarian-scope]: .github/workflows/knowledge-librarian.yaml, the security rationale above the agent step
[^knowledge-librarian-gate]: .github/workflows/knowledge-librarian.yaml, the comment above the conventions step of apply
[^knowledge-librarian-records]: .github/workflows/knowledge-librarian.yaml, the header comment on the run record
[^knowledge-librarian-setup]: .github/workflows/knowledge-librarian.yaml, the setup comment above the agent step
[^knowledge-librarian-quiet]: .github/workflows/knowledge-librarian.yaml, the comment above the quiet check
[^contributing-agent-skills]: CONTRIBUTING.md, the Agent skills section
[^contributing-ktl-pin]: CONTRIBUTING.md, the item on the ktl pin
[^contributing-ai-tools]: CONTRIBUTING.md, the Using AI tools section
