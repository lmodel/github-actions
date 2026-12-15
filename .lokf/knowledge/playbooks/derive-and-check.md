---
type: Playbook
id: https://w3id.org/lmodel/github-actions/knowledge/playbooks/derive-and-check
genre: how-to
title: Derive and check concepts from workflow files
description: How to run scripts/derive.py, which derives concept frontmatter and check names from a repository's workflow and action files and reports drift from a knowledge bundle, and scripts/github_export.py, which fetches the rulesets and check runs that derive.py also compares; here derive.py runs with --exclude tests/. With the rulesets, derive.py also finds a required check that stays pending on a branch because no workflow that reports it runs there, as when a branch filter leaves the branch out.
resource: scripts/derive.py
about:
  - https://w3id.org/lmodel/github-actions/knowledge/datasets/github-actions-linkml-schema
references:
  - https://w3id.org/lmodel/github-actions/knowledge/glossary/required-status-check
  - https://w3id.org/lmodel/github-actions/knowledge/datasets/test-data
sources:
  - id: derive.py
    resource: scripts/derive.py
    title: the PEP 723 header, the docstring, the options and the comparisons
  - id: derive-branch-filter
    resource: scripts/derive.py
    title: the docstring's paragraph on a branch filter
    excerpt: A branch filter skips the run for a pull request into a branch it leaves out. Only the rulesets say which branches need the check, so with ``--rulesets``, a check that an active ruleset requires on a branch that no event of its workflow runs for is also a finding.
  - id: derive-applies
    resource: scripts/derive.py
    title: the docstring of _applies
    excerpt: A repository's own ruleset does, and so does one whose id is in `listed`, since a repository's export lists only the rulesets that apply to it. An organization's applies when its `repository_name` condition admits the repository's name. One that selects repositories in any other way, or by name when the evidence names no repository, is left out.
  - id: derive-admits
    resource: scripts/derive.py
    title: the docstrings of _excluded_refs and _admits
    excerpt: "`~ALL` matches every ref, and `~DEFAULT_BRANCH` the default branch's when the evidence names it. ... With no branch, it says whether the event runs for a pull request into every branch but those the ruleset patterns in `excluded` leave out."
  - id: derive-actions-app
    resource: scripts/derive.py
    title: ACTIONS_APP_ID and the test that branch_findings makes of it
    excerpt: 'ACTIONS_APP_ID = 15368 ... if entry.get("integration_id") not in (None, ACTIONS_APP_ID):'
  - id: derive-ruleset-branches
    resource: scripts/derive.py
    title: the docstring of _ruleset_branches
    excerpt: The branches a ruleset targets that this script can name, None standing for every branch. A pattern with a wildcard names no branch this script can test, nor does `~DEFAULT_BRANCH` when the evidence does not name the default branch. A branch the ruleset also excludes is left out.
  - id: derive-push-event
    resource: scripts/derive.py
    title: the docstring of _runs_for
    excerpt: A pull request event runs when its branch filter admits the branch. A push event runs for the pull request's own branch, which this script cannot know, so it counts unless it names the branches it runs for or filters tags alone.
  - id: github_export.py
    resource: scripts/github_export.py
    title: the docstring, the two commands and the --organization option
  - id: readme.md
    resource: README.md
    title: the Deriving the facts from a repository section
  - id: security.md
    resource: SECURITY.md
    title: the What this repository releases section
  - id: test_derive-fixture
    resource: tests/test_derive.py
    title: the module docstring and the twenty-nine tests
    excerpt: Tests of scripts/derive.py against the fixture repository in tests/derive/repo.
  - id: test_github_export.py
    resource: tests/test_github_export.py
    title: the tests of the export script
  - resource: tests/derive
    title: the fixture repository and the two export files
generated:
  by: process:ktl-librarian
  at: "2026-12-15T14:28:28Z"
status: draft
verified:
  - by: process:ktl-librarian
    at: "2026-12-15T16:29:35Z"
---

# Derive and check concepts from workflow files

`scripts/derive.py` derives the facts that the github-actions schema describes from a repository's files.[^derive.py] It reads the workflow files under `.github/workflows/` and every `action.yml` or `action.yaml` in the repository, with `yaml.safe_load`. It never runs what the files contain, calls no network and writes nothing, so it is safe on files that a pull request changed.

`scripts/github_export.py` asks GitHub's REST API for what the files cannot say: a repository's rulesets, and the checks that one commit recorded.[^github_export.py]

## Run it

derive.py's only dependency is PyYAML, declared in its PEP 723 header, so `uv run` needs no project. github_export.py needs Python 3.11 alone. The README gives the commands:[^readme.md]

```bash
uv run scripts/derive.py --root ../host-repository
uv run scripts/derive.py --root ../host-repository --check ../host-repository/.lokf/knowledge
python3 scripts/github_export.py rulesets --repository OWNER/REPO > rulesets.md
python3 scripts/github_export.py rulesets --organization OWNER > organization-rulesets.md
python3 scripts/github_export.py check-runs SHA --repository OWNER/REPO > check-runs.md
uv run scripts/derive.py --root ../host-repository --check ../host-repository/.lokf/knowledge \
  --rulesets rulesets.md --rulesets organization-rulesets.md --check-runs check-runs.md
```

derive.py takes these options:

- `--root` names the repository to read, and defaults to the current directory.
- `--exclude PATH`, which may be repeated, leaves out the files under a path relative to the root.
- `--rulesets FILE`, which may be repeated, reads what `github_export.py rulesets` printed, the ingest's mirror of it, or a ruleset saved as the REST API returns it.
- `--check BUNDLE` compares the facts with a knowledge bundle.
- `--check-runs FILE`, with `--check`, reads what `github_export.py check-runs` printed for one commit, such as the head of a recent pull request.
- `--strict` makes the check fail on findings as well as on drift.

On a private repository, `GH_TOKEN` holds a token with Metadata read, and Checks and Commit statuses read for `check-runs`. `rulesets --organization OWNER` prints an organization's rulesets, which a repository's own list holds only when their conditions select it. The README says that GitHub answers it only to a token with the organization's Administration permission, which can also change those rulesets, so a person runs it and commits what it prints rather than giving the ingest that token. The README says that a host copies both scripts from a pinned release and records the version beside them. Its ingest can run `github_export.py rulesets` as an entry of `kind: command`, and the mirror file becomes the rulesets' source.

In this repository, pass `--exclude tests/`. The script looks for action files in the whole tree, and would otherwise also read the two fixture actions under `tests/derive/repo/`, which no concept describes. So the check of this bundle, run from the repository root, is:

```bash
uv run --quiet scripts/derive.py --exclude tests/ --check .lokf/knowledge
```

## What it prints

Without `--check`, derive.py prints one YAML mapping:

- **`workflows`** gives, for each workflow file, the frontmatter of the concept that describes it. A file whose triggers include `workflow_call` is a `GhaReusableWorkflow`, with its inputs, outputs and secrets, and any other file is a `GhaWorkflow`. Each records `workflow_path`, `triggers`, `permissions` and `jobs`, and sets a key only when the file states it. The script reads the `on` key even where YAML 1.1 reads a bare `on` as `true`.
- **`actions`** gives, for each action file, the frontmatter of a `GhaAction`: `action_path`, `using`, and its inputs and outputs.
- **`checks`** gives, for each top-level workflow, the name of each check run its jobs report, which is the `check_context` a ruleset would require. It adds the `job_path` and `skip_conditions` of the `GhaRequiredStatusCheck` that would name it, and `leaves_pending`, the skip conditions that leave the check pending rather than passed.
- **`findings`** lists what the OpenSSF Baseline and Scorecard call out. It names a `write` permission at a workflow's top level, a caller that passes `secrets: inherit`, and a `uses` that is not pinned to a commit, or, for a `docker://` image, to a digest. With `--rulesets`, it also names each required check that stays pending on a pull request into a branch an active ruleset targets, as described below.
- With `--rulesets`, **`rulesets`** gives the frontmatter of each ruleset's `GhaRepositoryRuleset` concept. **`required_checks`** gives each context the rulesets require, with its `integration_id`, `strict_policy` and `do_not_enforce_on_create`, the rulesets that require it, and whether a rule in effect on the default branch requires it.

## How it names a check

The script names a check by the rule in [Required status check](../glossary/required-status-check.md):

- a check run is named after its job's `name`, or the job's id when it has none;
- a job of a called workflow is named after the calling job and the called job, joined by a slash with a space on each side;
- a matrix job's name adds its matrix values in parentheses, joined by a comma and a space, and a `name` that reads the matrix context takes the values in its own place instead.

A path filter under an event (`paths` or `paths-ignore`), a job's `if` and a job's `needs` are recorded as skip conditions, and a called job's check carries its caller's `if` and `needs` too. An `if` that is `always()` alone is not one, and a job whose `if` calls `always()`, `failure()` or `cancelled()` does not wait on its `needs`. A job skipped by its own `if`, or because a job it needs failed or was skipped, reports success, so the check passes without running. A path filter skips the whole run, and a calling job's `if` or `needs` skips the call, which GitHub records under the caller's name alone. No check run then carries the check's name, so the check stays pending and blocks the merge. A branch filter skips the run too, for a pull request into a branch it leaves out. Only the rulesets say which branches need the check, so the script reports such a check only with `--rulesets`.[^derive-branch-filter]

A job whose matrix an expression sets, and a job that calls a workflow in another repository, are reported as unresolved, because the script reads only the repository it is given. It stops following calls at ten levels, which a comment calls GitHub's limit on how deep workflows can call one another.

## What the check compares

With `--check BUNDLE`, the script compares the facts with the concepts in the bundle, and exits 1 on drift:

- a file with no concept;
- a concept whose file is gone;
- a fact that the file and the concept disagree on;
- a required check that no job of the workflow its `emitted_by` names reports;
- a skip condition that a required check's body does not name.

A concept takes part when its `type` starts with `Gha` and it has a `workflow_path` or an `action_path`. The script compares only the keys it derives, compares lists in any order except `job_path`, and matches the items of `jobs`, `inputs`, `outputs` and `secrets` by their ids. So a key that the files cannot give, such as `workflow_repository` or `runner_environment`, is not compared.

A required check whose `integration_id` names an app other than GitHub Actions is not matched to a job, and that is a finding. Each skip condition of a required check is a finding, worded by what it does to the check, and so is a check of a job in another repository's workflow. Findings fail the check only with `--strict`. The last line counts drift and findings, as in `0 drift, 0 finding(s)`.

With `--rulesets`, these are drift too:

- a ruleset with no `GhaRepositoryRuleset` concept, or a concept whose ruleset is not among those given;
- a fact that a ruleset and its concept disagree on, or a `requires_check` that names other checks than the ruleset requires;
- a required context with no `GhaRequiredStatusCheck` concept, or a check concept that no ruleset requires.

Bypass actors are compared only when the export holds them, because GitHub returns them only to a token that can edit the ruleset. A check that a ruleset requires, but that no rule in effect on the default branch requires, is a finding.

With `--rulesets`, the script also finds a required check that stays pending because no workflow that reports it runs for a pull request into a branch that an active ruleset targets. A branch filter that leaves the branch out is one cause.[^derive-branch-filter] The script tests a check that meets three conditions:

- an active ruleset that targets branches and applies to the repository requires it;
- GitHub Actions can report it, because its `integration_id` is 15368 or not given;[^derive-actions-app]
- a top-level workflow reports it.

A repository's own ruleset applies to the repository, and so does any ruleset that the repository's export lists, because that list holds only the rulesets that apply to it. An organization's ruleset that only the organization's export holds applies when its `repository_name` condition admits the name of the repository that an export names. One that selects repositories in any other way, or by name when no export names the repository, is left out.[^derive-applies]

The script tests each branch that the ruleset targets and that it can name:[^derive-ruleset-branches]

- `refs/heads/<name>`, with no wildcard, names that branch;
- `~DEFAULT_BRANCH` names the default branch, when an export names it;
- `~ALL` stands for every branch.

It leaves out a branch that the ruleset also excludes, and it does not test a pattern with a wildcard. For `~ALL`, a branch filter that leaves out only branches that the ruleset excludes, by name or as `~DEFAULT_BRANCH`, still counts as running for every branch the ruleset targets.[^derive-admits] The check is a finding when no event of the workflows that report it runs for a pull request into the branch, because the check then stays pending and blocks the merge. A `pull_request` or `pull_request_target` event runs when its `branches` or `branches-ignore` filter admits the branch. A `push` event runs for the pull request's own branch, which the script cannot know, so it counts unless it names the branches it runs for or filters tags alone.[^derive-push-event]

With `--check-runs`, a required check that no check run or status on the commit matched is drift, and so is a run of that name from an app other than its `integration_id`. When a skip condition can leave the check pending, a missing run is a finding instead, and it names the caller's run that GitHub recorded as skipped. A matched run that was skipped is a finding too, since GitHub counts a skipped check as passed.

In this bundle, the eleven concepts under `workflows/` are the `GhaWorkflow` concepts that the check compares with `.github/workflows/`. The bundle holds no `GhaRequiredStatusCheck`, so the check compares no check name.

## Where it runs

SECURITY.md says that neither script runs in a workflow of this repository.[^security.md] A host runs derive.py over its own files, on a pull request too. github_export.py makes read-only calls to the REST API over https, and sends its token to that address and never on to a redirect.

## Its tests

`tests/test_derive.py` runs derive.py against a fixture repository in `tests/derive/repo/`, and against `tests/derive/rulesets.md` and `tests/derive/check-runs.md`, which hold what github_export.py prints.[^test_derive-fixture] The fixture repository holds six workflow files, `gate.yml`, `labels.yml`, `lint.yaml`, `pull-request.yml`, `release.yml` and `tests.yml`, and two action files, `.github/actions/setup/action.yml` and `actions/labels/action.yaml`. `tests/test_derive.py` holds twenty-nine tests, which cover:

- a reusable workflow's inputs, outputs and secrets, each form of `runs-on`, and an action's deprecated input;
- the check names at every depth, the unresolved checks, the skip conditions, those that leave a check pending, and what `needs` and `if: always()` do;
- the findings;
- that every record the script prints validates against the schema for the class it names, rulesets and required checks included;
- that `--check` passes a matching bundle and reports each kind of drift, including an unexplained skip condition;
- that a check another app reports, and a check of a job in another repository's workflow, are findings and not drift;
- each form that `--rulesets` reads, a file it cannot read, and what `--rulesets` and `--check-runs` find;
- how a branch filter's patterns admit a branch, how a ruleset's exclusions count, which rulesets apply to a repository, and when a branch filter leaves a required check pending, a `push` event included.

`tests/test_github_export.py` replaces the REST API with fixed answers.[^test_github_export.py] Its tests cover the pinned API version, paging, both commands, the Markdown that derive.py reads back, where the token goes, and the arguments the script refuses. The README says that the fixtures show each rule but the branch filters, whose cases the tests write themselves. `just test` runs these tests with the other pytest tests.

[^derive.py]: scripts/derive.py, the docstring, the options and the comparisons
[^derive-branch-filter]: scripts/derive.py, the docstring's paragraph on a branch filter
[^derive-applies]: scripts/derive.py, the docstring of `_applies`
[^derive-admits]: scripts/derive.py, the docstrings of `_excluded_refs` and `_admits`
[^derive-actions-app]: scripts/derive.py, `ACTIONS_APP_ID` and the test that `branch_findings` makes of it
[^derive-ruleset-branches]: scripts/derive.py, the docstring of `_ruleset_branches`
[^derive-push-event]: scripts/derive.py, the docstring of `_runs_for`
[^github_export.py]: scripts/github_export.py, the docstring and the two commands
[^readme.md]: README.md, the Deriving the facts from a repository section
[^security.md]: SECURITY.md, the What this repository releases section
[^test_derive-fixture]: tests/test_derive.py, the module docstring
[^test_github_export.py]: tests/test_github_export.py, the test functions
