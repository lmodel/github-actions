# Changelog

All notable changes to this project are documented here. The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

The `v0.0.0` tag is a baseline, not a release: it marks where versioning starts so the first real release is `0.1.0` rather than `1.0.0`. The schema stays below 1.0.0 until its shape settles, so a breaking change bumps the minor version. See [CONTRIBUTING.md](CONTRIBUTING.md#releasing-maintainers).

## [Unreleased]

### Fixed

- **The shell lint runs the runner image's shellcheck instead of downloading one.**
- **`ruleset_target` admits `repository`, which GitHub's REST API gives an organization's repository policy.**

### Changed

- **The SchemaStore copy is at commit [`d3a5e81`](https://github.com/SchemaStore/schemastore/compare/f7c2f3bcb512651bd980ed6896639ea8ded9ddf0...d3a5e81083376e1595bb4e5f2bc040cc18ba9bac)**, whose new `image_version` event the trigger pattern already admits; the schema models none of its other changes.
- **The sidecar copies and the skills pin are at Knowledge Trust Ladder [v0.73.0](https://github.com/noelmcloughlin/knowledge-trust-ladder/compare/v0.71.0...v0.73.0), which mends the failing daily sync and brings the new website style.**
- **The sidecar copies and the skills pin are at Knowledge Trust Ladder [v0.75.0](https://github.com/noelmcloughlin/knowledge-trust-ladder/compare/v0.73.0...v0.75.0).** The release changed `.github/workflows/knowledge-registrar.yaml`, `.github/workflows/knowledge-librarian.yaml`, `.github/workflows/knowledge-release.yaml`, `.github/workflows/knowledge-sync.yaml`, `.lokf/scripts/knowledge-conventions.sh`, `.lokf/scripts/knowledge-conventions.py`, `.lokf/scripts/knowledge-preflight.sh`, `.lokf/scripts/knowledge-apply.py`, `.lokf/scripts/knowledge-report.sh`, `.lokf/scripts/knowledge-sync.sh`, `.lokf/justfile`, `website/assets/css/site.css`, `website/assets/js/site.js`, `website/content/browse/_content.gotmpl`, `website/hugo.toml`, `website/layouts/_partials/icon.html`, `website/layouts/_partials/nav-key.html`, `website/layouts/_partials/pager.html`, `website/layouts/_partials/sidebar.html`, `website/layouts/_partials/vendor.html`, `website/layouts/baseof.html`, `website/layouts/browse/section.html`, `website/layouts/home.html`, `website/layouts/home.llms.txt`, `website/pyproject.toml`, `website/scripts/prepare.sh`, `website/scripts/vendor.sh`, `website/uv.lock`, `.github/workflows/knowledge-website.yaml`, `website/assets/js/browse-worker.js`, `website/assets/js/browse.js`, `website/layouts/_partials/browse-classes.html`, `website/layouts/_partials/browse-named.html`, `website/layouts/_partials/quick-start.html`, `website/layouts/browse/page.html` and `website/scripts/data-db.py` here.
- **The sidecar copies and the skills pin are at Knowledge Trust Ladder [v0.76.0](https://github.com/noelmcloughlin/knowledge-trust-ladder/compare/v0.75.0...v0.76.0).** The release changed `.lokf/scripts/knowledge-preflight.sh`, `.lokf/scripts/knowledge-sync.sh`, `website/.gitignore`, `website/hugo.toml`, `website/layouts/_markup/render-codeblock-mermaid.html`, `website/layouts/_partials/vendor.html`, `website/scripts/build.sh`, `website/scripts/prepare.sh`, `website/scripts/vendor.sh` and `.github/workflows/knowledge-website.yaml` here.

## [0.6.4] - 2026-11-30

### Fixed

- **An upstream-watch report too long for an issue is cut below GitHub's limit, and the whole report goes on the run's summary page.**

### Changed

- **The sidecar copies and the skills pin are at Knowledge Trust Ladder [v0.71.0](https://github.com/noelmcloughlin/knowledge-trust-ladder/compare/v0.66.0...v0.71.0).** The release changed `.github/workflows/knowledge-registrar.yaml`, `.github/workflows/knowledge-librarian.yaml`, `.github/workflows/knowledge-release.yaml`, `.github/workflows/knowledge-sync.yaml`, `.github/PULL_REQUEST_TEMPLATE/knowledge-sync.md`, `.lokf/scripts/knowledge-conventions.sh`, `.lokf/scripts/knowledge-conventions.py`, `.lokf/scripts/knowledge-preflight.sh`, `.lokf/scripts/knowledge-provenance.sh`, `.lokf/scripts/knowledge-feedback.sh`, `.lokf/scripts/knowledge-apply.py`, `.lokf/scripts/knowledge-report.sh`, `.lokf/scripts/knowledge-sync.sh`, `.lokf/m365/ktl-docent-m365.md`, `.lokf/justfile`, `website/assets/css/site.css`, `website/assets/js/graph.js`, `website/assets/js/site.js`, `website/content/_content.gotmpl`, `website/content/knowledge/_content.gotmpl`, `website/.gitignore`, `website/hugo.toml`, `website/layouts/_markup/render-blockquote.html`, `website/layouts/_markup/render-codeblock-mermaid.html`, `website/layouts/_markup/render-heading.html`, `website/layouts/_markup/render-link.html`, `website/layouts/_partials/gendoc.html`, `website/layouts/_partials/heroes.html`, `website/layouts/_partials/icon.html`, `website/layouts/_partials/markdown-file.html`, `website/layouts/_partials/nav-key.html`, `website/layouts/_partials/route.html`, `website/layouts/_partials/schema-file.html`, `website/layouts/_partials/sidebar.html`, `website/layouts/_partials/tools.html`, `website/layouts/_partials/vendor.html`, `website/layouts/baseof.html`, `website/layouts/health.html`, `website/layouts/home.badge.json`, `website/layouts/home.llms.txt`, `website/layouts/page.atom.xml`, `website/layouts/page.html`, `website/layouts/schema/section.html`, `website/pyproject.toml`, `website/scripts/build.sh`, `website/scripts/clean-html.py`, `website/scripts/prepare.sh`, `website/uv.lock`, `.github/workflows/knowledge-website.yaml`, `website/layouts/_partials/own.html`, `website/layouts/_partials/spec.html`, `website/scripts/check-svg.py`, `website/scripts/lokf-export.py`, `website/scripts/site-values.py`, `website/scripts/uv-env.sh` and `website/scripts/vendor.sh` here.

## [0.6.3] - 2026-11-16

### Fixed

- **Each GitHub release carries its changelog section as its body**: semantic-release asks for the notes again after the changelog commit, and `changelog-release.mjs notes` now answers with the promoted section instead of the empty Unreleased one.

## [0.6.2] - 2026-11-15

### Changed

- **The release tools are in `.release/`**, outside `.github/`, where Dependabot's pull requests for them were refused.

## [0.6.1] - 2026-11-15

### Added

- **`scorecard.yml` publishes this repository's OpenSSF Scorecard.**
- **The README shows the CI, licence, OpenSSF Scorecard and KTL scorecard badges.**
- **`codeql.yml` scans the Python, the JavaScript and the workflows with CodeQL.**

### Changed

- **The knowledge website is built with Hugo from the ktl-website templates**, set by `website/site.toml`, in place of the Astro site.
- **The release job installs semantic-release with `npm ci` from `.github/release/package-lock.json`**, which pins every package it pulls in by hash.
- **The project requires Python 3.11 or later**, since Python 3.10's support ended in October 2026.

### Security

- **The sidecar copies are at Knowledge Trust Ladder [v0.66.0](https://github.com/noelmcloughlin/knowledge-trust-ladder/blob/v0.66.0/CHANGELOG.md), and `.lokf/pyproject.toml` pins `ktl==0.66.0`**, which the librarian installs its skill from.

## [0.6.0] - 2026-11-07

### Added

- **The schema as RDF Turtle and the merged schema**, in `project/rdf/` and `project/linkml/`, from `just gen-rdf` and `just gen-merged-schema`.

### Changed

- **The bundle's schema files sit in `.lokf/schema/`**: `lokf.yaml` and the `lokf adapt` copy `github-actions.yaml`, as KTL v0.62.0 lays them out.

## [0.5.1] - 2026-11-02

### Security

- **The sidecar copies and the skills pin are at Knowledge Trust Ladder [v0.60.0](https://github.com/noelmcloughlin/knowledge-trust-ladder/compare/v0.59.0...v0.60.0).** The release changed `.github/workflows/knowledge-registrar.yaml`, `.github/workflows/knowledge-librarian.yaml`, `.github/workflows/knowledge-release.yaml`, `.github/workflows/knowledge-sync.yaml`, `.lokf/scripts/knowledge-preflight.sh`, `.lokf/.gitignore`, `.lokf/justfile`, `website/scripts/config.mjs`, `website/scripts/sync.mjs` and `.github/workflows/knowledge-website.yaml` here.

## [0.5.0] - 2026-11-01

### Added

- **`emits_check`, the inverse of `emitted_by`,** so the ontology states the pair with `owl:inverseOf`. No class lists it, because the workflow module cannot import the rules module that imports it; a document states the link with `emitted_by`.
- **`xsd:double` as the meaning of the `number` input type**, the double-precision float GitHub holds a number as, and close mappings from `jobs` and `job_name` to CycloneDX's `tasks` and `name`.

## [0.4.0] - 2026-11-01

### Added

- **Mappings to schema.org and lmodel/slsa, and more to CycloneDX.** An input is close to schema.org's `PropertyValueSpecification`, a workflow and an action are narrower than `SoftwareSourceCode`, a job is close to CycloneDX's `task`, and a reusable workflow is related to slsa's `SlsaBuildPlatform`.
- **`job_of` and `required_by`, the inverses of `jobs` and `requires_check`,** so the ontology states each pair with `owl:inverseOf`. Both are optional.
- **GitHub's own key and REST field names as aliases**, such as `runs-on`, `uses` and `strict_required_status_checks_policy`, with `in_language` and `keywords` on every module, `xsd` meanings for the `boolean` and `string` input types, and the rule that a workflow's input or output is never an action's.
- **`docent/pull-request-review.md`, a prompt that has ktl-docent review a pull request's workflow changes against the bundle on `main`,** with an example of the feedback such a review records.

## [0.3.0] - 2026-10-30

### Added

- **`github_export.py rulesets --organization OWNER` prints an organization's rulesets, which `derive.py --rulesets` reads beside a repository's.** GitHub answers it only to a token with the organization's Administration permission.

### Fixed

- **SECURITY.md says that a ruleset on `main` blocks deletion and force-pushes and keeps the history linear.** It said that no such rule was in force.

## [0.2.1] - 2026-10-29

### Fixed

- **Three concepts pin #7's squash commit, which `main` holds, so the knowledge release attaches its assets again.** Each pinned a pull request commit that the squash merge left out, which stopped v0.2.0's knowledge release.

## [0.2.0] - 2026-10-29

### Added

- **`derive.py --rulesets` compares the ruleset and required check concepts with the rulesets GitHub returns, and `--check-runs` compares the required checks with what one commit recorded.** `scripts/github_export.py` prints both from the REST API, as Markdown that a host's ingest can mirror.
- **`derive.py --check` counts as drift a skip condition that a required check's body does not name.** It no longer looks for a workflow behind a check that another app reports.

### Fixed

- **A path filter, or a calling job's `if` or `needs`, leaves a required check pending, which blocks the merge.** derive.py's findings and the `GhaRequiredStatusCheck` comment said that every skip reported success.
- **derive.py counts a job's `needs` as a skip condition, and no longer counts `if: always()`.** A failed or skipped dependency skips the job, so its check passes without running.

## [0.1.2] - 2026-10-29

### Security

- **The sidecar copies and the skills pin are at Knowledge Trust Ladder [v0.59.0](https://github.com/noelmcloughlin/knowledge-trust-ladder/compare/v0.57.0...v0.59.0).** The release changed `.github/workflows/knowledge-release.yaml`, `.lokf/scripts/knowledge-conventions.sh`, `.lokf/scripts/knowledge-conventions.py`, `.lokf/scripts/knowledge-preflight.sh`, `.lokf/scripts/knowledge-report.sh` and `.lokf/m365/ktl-docent-m365.md` here.

## [0.1.1] - 2026-10-29

### Fixed

- **`GhaRequiredStatusCheck` names in-toto's Test Result predicate as `in_toto:test-result/v0.1`, under a new `in_toto:` prefix.** A `lokf convert --schema` over the adapt copy no longer warns that the address has no namespace.

## [0.1.0] - 2026-10-28

### Added

- **A LinkML schema of GitHub Actions workflows, reusable workflows, actions, repository rulesets and required status checks.** Five classes a knowledge concept can take as its `type`, with jobs, inputs, outputs, secrets and bypass actors inlined, rendered from GitHub's documentation as read on 2026-10-28 and the REST API at version 2026-03-10.
- **`emitted_by` ties a required status check to the workflow whose job reports it**, and `job_path` and `skip_conditions` record how the check is named and what can skip it.
- **`.lokf/github-actions.yaml`, the schema's `lokf adapt` copy, which the knowledge release attaches beside the bundle as `schema-<tag>-github-actions.yaml`.** It shares no element name with `lokf.yaml` or slsa's copy, and a test holds it to that.
- **A copy of SchemaStore's `github-workflow.json` and `github-action.json` at a pinned commit, and a weekly upstream watch.** The watch opens an issue when SchemaStore changes either file or GitHub releases a newer REST API version.
- **An example for each class and a counter-example for each constraint**, all held to the validator by `tests/test_data.py`.
- **The repository's own KTL knowledge bundle and its sidecar automation**, from the KTL v0.58.0 templates with the lokf floor at 0.9.0; the librarian's skills pin, which those templates leave at v0.57.0, moves at the first weekly sync.
- **`scripts/derive.py` derives the concepts' facts and the check names from a repository's workflow and action files**, reports unpinned `uses`, `secrets: inherit` and top-level write access, and with `--check` fails on drift from a bundle.
