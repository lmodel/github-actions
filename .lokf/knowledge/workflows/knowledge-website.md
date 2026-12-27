---
type: GhaWorkflow
id: https://w3id.org/lmodel/github-actions/knowledge/workflows/knowledge-website
genre: reference
title: Knowledge website (knowledge-website.yaml)
description: "The Knowledge website workflow, .github/workflows/knowledge-website.yaml: on pushes and pull requests that touch the site's sources, every Monday at 05:23 UTC and by hand, its build job builds website/ and checks its links read-only, and its deploy job publishes the default branch's build to GitHub Pages once KNOWLEDGE_WEBSITE_ENABLED is true."
resource: .github/workflows/knowledge-website.yaml
workflow_path: .github/workflows/knowledge-website.yaml
triggers:
  - push
  - pull_request
  - schedule
  - workflow_dispatch
permissions:
  - "{}"
jobs:
  - job_id: build
    job_name: Build the site (read-only)
    runs_on:
      - ${{ (startsWith(vars.KNOWLEDGE_RUNNER, '{') || startsWith(vars.KNOWLEDGE_RUNNER, '[')) && fromJSON(vars.KNOWLEDGE_RUNNER) || vars.KNOWLEDGE_RUNNER || 'ubuntu-latest' }}
    job_permissions:
      - "contents: read"
  - job_id: deploy
    job_name: Deploy to GitHub Pages
    runs_on:
      - ${{ (startsWith(vars.KNOWLEDGE_RUNNER, '{') || startsWith(vars.KNOWLEDGE_RUNNER, '[')) && fromJSON(vars.KNOWLEDGE_RUNNER) || vars.KNOWLEDGE_RUNNER || 'ubuntu-latest' }}
    job_permissions:
      - "pages: write"
      - "id-token: write"
sources:
  - id: knowledge-website.yaml
    resource: .github/workflows/knowledge-website.yaml
    title: the header comment, the on key and both jobs
    excerpt: "Builds the site in website/ ... and publishes the default branch's build to GitHub # Pages."
  - id: knowledge-website-uv
    resource: .github/workflows/knowledge-website.yaml
    title: the comments above the uv steps of build
    excerpt: "The package index the repository variable KNOWLEDGE_UV_INDEX names, for # a runner that reaches no PyPI. ... A runner that holds uv keeps its own; setup-uv fetches one from github.com."
  - id: knowledge-website-deploy
    resource: .github/workflows/knowledge-website.yaml
    title: the header comment on deploy
    excerpt: "runs for the default # branch only, once the repository variable KNOWLEDGE_WEBSITE_ENABLED is # `true`. Until then this workflow builds but deploys nothing."
  - id: knowledge-website-private
    resource: .github/workflows/knowledge-website.yaml
    title: the comment above the private-repository step of deploy
    excerpt: "GitHub Pages can serve a private repository's site to anyone, and # does on every plan but Enterprise Cloud, which can make it private."
  - id: knowledge-website-runner
    resource: .github/workflows/knowledge-website.yaml
    title: the runs-on line of each job
    excerpt: "runs-on: ${{ (startsWith(vars.KNOWLEDGE_RUNNER, '{') || startsWith(vars.KNOWLEDGE_RUNNER, '[')) && fromJSON(vars.KNOWLEDGE_RUNNER) || vars.KNOWLEDGE_RUNNER || 'ubuntu-latest' }}"
  - id: notice-ktl-website-templates
    resource: NOTICE
    title: the sentence on the ktl-website templates
    excerpt: ktl-sidecar templates in knowledge-trust-ladder ... The site under website/ and the knowledge-website workflow derive from the ktl-website templates in the same repository.
generated:
  by: process:ktl-librarian
  at: "2026-12-27T18:53:01Z"
status: draft
---

# Knowledge website (knowledge-website.yaml)

`.github/workflows/knowledge-website.yaml` is the workflow named "Knowledge website". It builds the site in `website/` and publishes the default branch's build to GitHub Pages.[^knowledge-website.yaml] NOTICE says that it derives from the ktl-website templates of the Knowledge Trust Ladder (KTL) repository.[^notice-ktl-website-templates]

It runs on a push or a pull request that touches `website/`, `ktl-website/`, `.lokf/`, `knowledge_bundle/`, the README, `SPEC.md`, `docs/`, `.assets/`, the changelog, `.linkml/`, a schema under `src/*/schema/`, an `exhibit.json`, the workflow itself or `knowledge-federation.yaml`. It also runs every Monday at 05:23 UTC and by hand. A header comment says that the weekly run rebuilds the site from the default branch, to catch a change that no push to those paths brings, such as the changelog's promotion, whose commit skips CI.

- **`build`**, named "Build the site (read-only)", runs with `contents: read`. A push builds on the default branch only, and a pull request or a dispatch always builds. It checks the repository out with its full history. It keeps the runner's own uv when the runner has one, and sets up uv otherwise. When the repository variable `KNOWLEDGE_UV_INDEX` is set, uv installs from the package index it names, for a runner that reaches no PyPI.[^knowledge-website-uv] It finds the site's folder: `ktl-website/` when it holds a `site.toml`, else `website/`. It installs just when `site.toml` builds the site's data with it. It then runs the site's `scripts/build.sh`. The script fetches the libraries that the pages run, with npm and at the hashes that `hugo.toml` holds. It runs `lokf export` and, for a LinkML schema, gen-doc. Then it builds the site with Hugo and Pagefind from the site's own `uv.lock`, cleans its raw HTML and checks its links. It uploads the site's `dist/` as the Pages artifact.
- **`deploy`**, named "Deploy to GitHub Pages", holds `pages: write` and `id-token: write`. It runs for the default branch once the repository variable `KNOWLEDGE_WEBSITE_ENABLED` is `true`. Until then the workflow builds but deploys nothing.[^knowledge-website-deploy] It runs harden-runner and GitHub's own deploy-pages action. For a private repository, a step before the deployment warns when the Pages site is public or its visibility is unknown. A comment says that GitHub Pages can serve a private repository's site to anyone, and does on every plan but Enterprise Cloud.[^knowledge-website-private]

Both jobs run on the runner that the variable `KNOWLEDGE_RUNNER` names, read as JSON when its value starts with `{` or `[` and as a label otherwise, or on `ubuntu-latest` when the variable is not set.[^knowledge-website-runner]

A header comment says to tell Pages once to take its site from Actions before setting the variable, and to keep the variable unset while another publisher still deploys Pages, since two publishers overwrite each other's site. [github-actions documentation site](../services/documentation-site.md) describes the site.

[^knowledge-website.yaml]: .github/workflows/knowledge-website.yaml, the header comment, the on key and both jobs
[^notice-ktl-website-templates]: NOTICE, the sentence on the ktl-website templates
[^knowledge-website-uv]: .github/workflows/knowledge-website.yaml, the comments above the uv steps of build
[^knowledge-website-deploy]: .github/workflows/knowledge-website.yaml, the header comment on deploy
[^knowledge-website-private]: .github/workflows/knowledge-website.yaml, the comment above the private-repository step of deploy
[^knowledge-website-runner]: .github/workflows/knowledge-website.yaml, the runs-on line of each job
