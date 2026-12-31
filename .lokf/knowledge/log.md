# Change Log

## 2026-12-29

* **Changed**: the third pin bullet now says the rulesets module, as scripts/check_upstream_release.py's docstring currently does.
* **Changed**: the Upstream watch bullet says its issues: write scope also closes the finding's issue once the check passes again, as SECURITY.md and the workflow now do.
* **Changed**: the source map's upstream-pins row names tests/test_watch.py, added in 53e2a26, and the website row names hugo.toml and scripts/build.sh, which the site concept already cites.
* **Changed**: Upstream watch now says, from 53e2a26, that it closes its issue once the check passes, that a second permission, actions: read, lets it tell whether last week's run also met a source that did not answer, and that the script's new exit code 2 tolerates one such week before it is treated as a finding.

## 2026-12-27

* **Changed**: Knowledge Librarian runs on one weekday of the repository's own, and commits its run records to a branch without a pull request.
* **Changed**: Knowledge Registrar runs at 06:17 UTC on Mondays.
* **Changed**: Knowledge sync has a fourth job, `lock`, which checks the patch and its lock with a token that cannot write.
* **Changed**: Knowledge website also builds on a change to an `exhibit.json`, and fetches the pages' libraries with npm at pinned hashes.

## 2026-12-15

* **Changed**: Security policy says that a ruleset holds the `v*` release tags and that secret scanning with push protection is on, as SECURITY.md now does. Required reviewers on the `release` Environment are the one setting still not in force.
* **Changed**: Repository ruleset adds the ruleset on the `v*` tags, which SECURITY.md now names beside the one on `main`.
* **Changed**: Release the schema cites the one setting that SECURITY.md still lists as not in force, required reviewers on the `release` Environment.
* **Changed**: the source map's SECURITY.md row says to re-read all the repository settings, since SECURITY.md now names those in force too.
* **Changed**: The derive playbook says that every ruleset a repository's export lists applies to it, and that for `~ALL` a branch filter that leaves out only branches the ruleset excludes still counts as running everywhere, as derive.py now does.
* **Changed**: The validation playbook lists the composite action's output rule among those the generated models leave unchecked, and says that a counter-example must fail on its one constraint alone, as `docs/index.md` and `tests/test_data.py` now say.
* **Changed**: Test data says that a counter-example must fail on its one constraint alone, which `tests/test_data.py` now asserts.
* **Changed**: The derive playbook counts eleven workflow concepts, with those of the CodeQL and Scorecard workflows.
* **Changed**: The site concept says that the build serves a database of the schema's examples and one of its counter-examples, each with a page under `browse/`, as the site's README says.
* **Changed**: The release playbook says that the knowledge release attaches the schema copy and the bundle when either changed, and that its `force` input repairs a release's assets, as CONTRIBUTING.md says.
* **Changed**: The security policy links and references the Scorecard and CodeQL workflow concepts.
* **Added**: Review a pull request with ktl-docent, from `docent/pull-request-review.md` and its feedback example.
* **Changed**: The source map adds `docent/`, which the review playbook derives from.
* **Changed**: Knowledge Librarian is rewritten around its six jobs, its run records and the skill it installs from the pinned ktl package, and drops the changelog item that compaction removed.
* **Changed**: Knowledge Registrar also checks the run records and reads every confirmation a pull request adds, changes or removes; the concept says so and quotes the workflow for each claim.
* **Changed**: Knowledge Release also compares the domain schema, and attaches an evidence table and signed provenance; the concept says so and quotes the workflow for each claim.
* **Changed**: Knowledge sync runs each day, reads the ktl pin in the sidecar's project file and has three jobs, so the concept is rewritten from the workflow and the current CONTRIBUTING.md item.
* **Changed**: Knowledge website also builds on a change to SPEC.md, keeps a runner's own uv, reads a package index from a variable, and warns when a private repository's site is public; the concept says so.
* **Changed**: The ShellCheck job runs the runner image's ShellCheck on tracked shell scripts and extensionless shell executables rather than over the whole repository, as its step says.
* **Changed**: Semantic release installs its tools from a lockfile under `.release/` that pins every package they pull in, so the plan job's install is described from that step.
* **Changed**: Upstream watch reuses only an issue it opened and cuts a report too long for an issue body, as its reporting script says.
* **Added**: CodeQL (codeql.yml), the workflow that scans the Python, the JavaScript and the workflows with CodeQL, which had no concept.
* **Added**: Scorecard (scorecard.yml), the workflow that publishes the repository's OpenSSF Scorecard and adds its findings to code scanning, which had no concept.
* **Changed**: The source map covers the two new workflows, moves the lint configurations and the ignore file from the left-out list to the rows whose concepts cite them, and leaves the release tools' lockfile folder out as tooling.
* **Changed**: The derive playbook describes how `--rulesets` finds a required check that stays pending on a branch because no workflow that reports it runs there, as when a branch filter leaves the branch out. It also counts the script's twenty-nine tests.
* **Changed**: The required status check term adds that a branch filter can leave the check pending without being a skip condition, which derive.py reports with the rulesets, and names the class's `required_by` slot.
* **Changed**: The reusable workflow term stops counting the repository's workflows, which number eleven, and adds the class's related mapping to lmodel/slsa's `SlsaBuildPlatform`.
* **Changed**: The upstream pins playbook says that the tests also hold the input, output and secret classes to SchemaStore's keys, and a composite action's outputs to `value`.
* **Changed**: The security policy adds the Scorecard and CodeQL workflows, Dependabot's monthly updates of the release tools, and what the policy says of the export script.
* **Changed**: Generated artefacts adds the merged LinkML YAML and the RDF Turtle file under project/, which two recipes write because gen-project does not.
* **Changed**: The schema concept records GhaAction's rule that each output of a composite action sets `value`, and says that a branch filter can also skip a required check's run without being a recorded skip condition.
* **Changed**: The SchemaStore copy says that GhaAction's rule requires `value` of a composite action's outputs, as SchemaStore does, where it said the schema could not require it.
* **Changed**: Test data counts the new counter-example of a composite action's output without `value` and the five new tests of branch filters, and lists GhaAction's rule among the schema checks.
* **Changed**: Element names cites the schema test for how LinkML merges the three schemas, as the README leaves that out, and drops the claim that the last definition of a name wins silently, which no source states.
* **Rewrite**: Scope, influences and mappings follows the README's shorter influences and its mappings section, which adds schema.org and lmodel/slsa. The SLSA points that only the schema's comments make are cited from those comments.
* **Changed**: The build type page adds the related mapping of GhaReusableWorkflow to lmodel/slsa's SlsaBuildPlatform, and points the action module's footnote at the comment it quotes.
* **Changed**: The metadata syntax page quotes the README's line on actions as it reads.
* **Changed**: The workflow syntax page says, as the README does, that GhaReusableWorkflow comes from the reusable workflows page.
* **Changed**: The site concept says that the build script needs npm as well as bash, git and uv, because it fetches the pages' libraries from the npm registry.
* **Changed**: The SchemaStore copy names commit d3a5e81, which NOTICE, the schema header and the upstream watch now pin, and lists the test that holds the input, output and secret classes to SchemaStore's keys.
* **Changed**: The schema page names the header's new SchemaStore commit, and takes the release terms of the schema copy from CONTRIBUTING.md, where the README now points.
* **Changed**: The repository ruleset term adds the `repository` target, which the rules module gives an organization's repository policy.
* **Changed**: The test data page counts 11 valid files and 36 counter-examples, and lists all eleven schema tests.
* **Changed**: The token permission term and the validation playbook follow `docs/index.md`, which now says that no check holds any scope to the levels GitHub allows it.
* **Changed**: The REST API reference notes that `GhaRulesetTarget` also cites the organization rules page, for the repository policy target.
* **Changed**: The derive playbook drops its remark that the changelog lists the comparisons as unreleased, since 0.2.0 released them.

## 2026-11-15

* **Changed**: The concepts that state the project's Python floor or its test matrix say 3.11, since the project no longer supports Python 3.10.
* **Changed**: The knowledge website workflow, the documentation site and the licence page describe the Hugo build that replaced the Astro one.
* **Changed**: The concepts that cite the knowledge website describe the Hugo site that replaced the Astro one, set by `website/site.toml`.

## 2026-11-06

* **Changed**: `lokf.yaml` and `github-actions.yaml` moved into `.lokf/schema/`, where KTL v0.62.0 keeps a sidecar's schema files, and the concepts that name them follow.

## 2026-11-01

* **Changed**: the test-data page says the slsa neighbour copy is the schema asset of slsa's v0.9.0 release.

## 2026-10-30

* **Changed**: the export script prints an organization's rulesets with `rulesets --organization`.
* **Changed**: SECURITY.md names the ruleset that holds `main`.

## 2026-10-29

* **Prose**: reworded 2 concept bodies in plain English. No fact, link, number or frontmatter changed.
* **Changed**: Derive and check concepts from workflow files, Test data and Required status check say that a job's `needs` is a skip condition and `if: always()` is not, and count twenty-four derive.py tests.
* **Changed**: Knowledge sources map adds `scripts/github_export.py` and its tests to the derive.py row.
* **Changed**: Test data counts twenty-one derive.py tests and adds the export script's tests and the two export files.
* **Changed**: Required status check says which skips let a required check pass and which leave it pending, as the schema's comment now does.
* **Changed**: Derive and check concepts from workflow files covers github_export.py, --rulesets, --check-runs, the skip-condition rule and checks another app reports.
* **Prose**: reworded 5 concept bodies in plain English. No fact, link, number or frontmatter changed.
* **Changed**: Derive and check concepts from workflow files says that `CHANGELOG.md` lists the script under 0.1.0, since that release promoted the section.
* **Changed**: github-actions documentation site drops the conditions that held before the repository was public and 0.1.0 was released, and names the log's Atom feed that `website/README.md` lists.
* **Changed**: Test data and schema tests gets back the two sources the last patch dropped: CONTRIBUTING.md's rule on example data and `examples/README.md`, which says that `examples/output/` is ignored.

## 2026-10-28

* **Changed**: Scope, influences and mappings now says that the rules module declares the `in_toto:` prefix and names the Test Result predicate by a CURIE, as cd7488c made it.
* **Changed**: Test data and schema tests now counts eight schema tests, including the new check that every mapping in the adapt copy uses a bound prefix, and says that the slsa neighbour is slsa's v0.7.0 release asset.
* **Changed**: Workflow syntax, Metadata syntax, REST API rules and check runs, and GitHub Actions build type now cite the README's What it models section for each page, since `docs/about.md` no longer lists the model's sources.
* **Rewrite**: Scope, influences and mappings follows the README's shorter sections; it drops the claims no source now makes, that no single specification stands behind the model and that the mapped vocabularies did not shape it.
* **Changed**: Element names cites the naming paragraph of `docs/about.md` at its new place, and takes the rule for a renamed key from that page, which the README now points to.
* **Changed**: SchemaStore copy no longer calls the two files a machine-readable form, a phrase the README dropped.
* **Changed**: Security policy follows SECURITY.md's renamed section, What this repository releases, and its wording on staying below 1.0.
* **Changed**: Derive and check follows the README's reworded Deriving section and SECURITY.md's renamed section.
* **Changed**: Required status check no longer says that none of GitHub's pages states the called-job rule, a claim the README dropped.
* **Changed**: Knowledge Release cites CONTRIBUTING.md for when a release carries the schema copy, since the README now points there.
* **Changed**: Release the schema follows CONTRIBUTING.md's wording on which commit types start a release.
* **Changed**: github-actions LinkML schema records that `LINKML_SCHEMA_NAME` in `config.public.mk` names the umbrella file, as the schema directory's README now says.
* **Prose**: reworded 2 more concept bodies, cutting phrases that carried no fact. No fact, link, number or frontmatter changed.
* **Prose**: reworded 16 concept bodies in plain English. No fact, link, number or frontmatter changed.
* **Added**: Derive and check concepts from workflow files, from `scripts/derive.py`, its tests and the README's section on it, which d38a5e0 added.
* **Changed**: the test data concept gives the naming rule as `ClassName-###.yaml`, as `tests/data/README.md` has since a86d859, and names `tests/test_derive.py` and its fixtures, which d38a5e0 added.
* **Changed**: the security policy names both scripts under `scripts/`, says that `scripts/derive.py` runs in no workflow here, and words the librarian's row as `SECURITY.md` has since a86d859 and d38a5e0.
* **Changed**: the schema concept says when the knowledge release attaches the adapt copy, as the README's Knowledge Trust Ladder (KTL) section has since a86d859.
* **Changed**: the knowledge release concept says that the README and CONTRIBUTING.md now agree with the workflow on when the schema copy is attached, since a86d859.
* **Resolved**: README.md and CONTRIBUTING.md say since a86d859 that the knowledge release attaches the schema copy when the bundle has changed, and that a run with `force` attaches it otherwise.
* **Changed**: the librarian workflow concept says that the skills pin stays at v0.57.0 until the first weekly sync moves it, as `CHANGELOG.md` has since a86d859.
* **Resolved**: CHANGELOG.md says since a86d859 that the v0.58.0 templates leave the skills pin at v0.57.0 and that the first weekly sync moves it.
* **Changed**: the release playbook says when the knowledge release attaches the schema copy, and to run it with `force` when only the schema changed, as CONTRIBUTING.md's Releasing section has since a86d859.
* **Changed**: the required status check term adds the details of the naming rule that `scripts/derive.py` states, from d38a5e0.
* **Changed**: the source map adds `scripts/derive.py`, its fixtures and tests, and the README's section on it, and names the derivation check as a way to re-check the workflow concepts.
* **Added**: github-actions LinkML schema, from `src/github_actions/schema/github_actions.yaml`.
* **Added**: SchemaStore copy, from `src/github_actions/schema/schemastore`.
* **Added**: Generated artefacts, from `project`.
* **Added**: Test data and schema tests, from `tests/data`.
* **Added**: GitHub workflow syntax, from `https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax`.
* **Added**: GitHub metadata syntax, from `https://docs.github.com/en/actions/reference/workflows-and-actions/metadata-syntax`.
* **Added**: GitHub REST API rules and check runs, from `https://docs.github.com/en/rest/repos/rules`.
* **Added**: GitHub Actions build type, from `https://actions.github.io/buildtypes/workflow/v1`.
* **Added**: Required status check, from `src/github_actions/schema/github_actions_rules.yaml`.
* **Added**: Repository ruleset, from `src/github_actions/schema/github_actions_rules.yaml`.
* **Added**: Reusable workflow, from `src/github_actions/schema/github_actions_workflow.yaml`.
* **Added**: GITHUB_TOKEN permission, from `src/github_actions/schema/github_actions_workflow.yaml`.
* **Added**: Element names and the shared namespace, from `docs/about.md`.
* **Added**: Scope, influences and mappings, from `README.md`.
* **Added**: Regenerate and test the schema, from `CONTRIBUTING.md`.
* **Added**: Release the schema, from `CONTRIBUTING.md`.
* **Added**: Validate data against the schema, from `docs/index.md`.
* **Added**: Move the upstream pins, from `scripts/check_upstream_release.py`.
* **Added**: github-actions documentation site, from `website`.
* **Added**: License and attribution, from `NOTICE`.
* **Added**: Security policy, from `SECURITY.md`.
* **Added**: AI covenant, from `AI_COVENANT.md`.
* **Added**: Build and test (main.yaml), from `.github/workflows/main.yaml`.
* **Added**: Lint & docs (lint-and-docs.yaml), from `.github/workflows/lint-and-docs.yaml`.
* **Added**: Semantic release (semantic-release.yml), from `.github/workflows/semantic-release.yml`.
* **Added**: Upstream watch (upstream-watch.yaml), from `.github/workflows/upstream-watch.yaml`.
* **Added**: Knowledge website (knowledge-website.yaml), from `.github/workflows/knowledge-website.yaml`.
* **Added**: Knowledge Registrar (knowledge-registrar.yaml), from `.github/workflows/knowledge-registrar.yaml`.
* **Added**: Knowledge Librarian (knowledge-librarian.yaml), from `.github/workflows/knowledge-librarian.yaml`.
* **Added**: Knowledge Release (knowledge-release.yaml), from `.github/workflows/knowledge-release.yaml`.
* **Added**: Knowledge sync (knowledge-sync.yaml), from `.github/workflows/knowledge-sync.yaml`.
* **Added**: Knowledge sources map, which lists every repository path and page this bundle derives from, how to re-check each, and the paths left out and why.
* **Open question**: Knowledge Release (knowledge-release.yaml): README.md says that each release attaches the schema copy as `schema-<tag>-github-actions.yaml`, and CONTRIBUTING.md and CHANGELOG.md say the same, but knowledge-release.yaml packs the domain schema only when the bundle's tree differs from the newest earlier release that carries a bundle, or when force is set. Should a release whose bundle is unchanged still carry the schema copy, or should the README say when it does?
* **Open question**: Knowledge Librarian (knowledge-librarian.yaml): CHANGELOG.md says that the sidecar automation comes from the KTL v0.58.0 templates, and CONTRIBUTING.md says that the skills pin moves with the sidecar copies, but knowledge-librarian.yaml sets TRUST_LADDER_SKILLS_REF to v0.57.0. Which release should the scheduled librarian install?
* **Removal**: Example Service A and Example Service B, the sidecar's placeholders, now that real concepts describe the repository.
* **Initialization**: Scaffolded the LOKF bundle for github-actions with placeholder
  services. Real concepts to follow.
