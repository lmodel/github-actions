---
type: Dataset
id: https://w3id.org/lmodel/github-actions/knowledge/datasets/test-data
genre: reference
title: Test data and schema tests
description: "Example instances of the github-actions schema in tests/data/: 11 valid files and 37 counter-examples, each named after the class it instantiates (GhaWorkflow-pull-request.yaml and the like), which tests/test_data.py holds to the validator; beside them, tests/test_schema_rules.py compares the schema with the SchemaStore copy, the adapt copy's names with LOKF's and slsa's, and the copy's mappings with its prefixes, tests/test_derive.py runs scripts/derive.py against the fixture repository in tests/derive/repo/, and tests/test_github_export.py runs scripts/github_export.py against fixed answers."
resource: tests/data
about:
  - https://w3id.org/lmodel/github-actions/knowledge/datasets/github-actions-linkml-schema
references:
  - https://w3id.org/lmodel/github-actions/knowledge/datasets/schemastore-copy
sources:
  - id: data-readme.md
    resource: tests/data/README.md
    title: the folders and the naming rule
  - id: test_data.py
    resource: tests/test_data.py
    title: the three tests
  - id: test_schema_rules.py
    resource: tests/test_schema_rules.py
    title: the eleven tests and the neighbour comment
  - id: test_schema_rules-entry-classes
    resource: tests/test_schema_rules.py
    title: test_entry_classes_hold_schemastores_keys
    excerpt: An input, output or secret class has a field for every key SchemaStore gives the entry, by name or alias, and requires the keys SchemaStore requires. GhaActionOutput serves every kind of action, so GhaAction's rule requires `value` of a composite action's outputs, as SchemaStore does.
  - id: test_derive.py
    resource: tests/test_derive.py
    title: the twenty-nine tests and the fixture path
  - id: test_derive-branch-filters
    resource: tests/test_derive.py
    title: the tests of branch filters
    excerpt: Only a branch the script can name counts, and only under an active ruleset.
  - id: test_github_export.py
    resource: tests/test_github_export.py
    title: the docstring
  - id: justfile
    resource: justfile
    title: the test recipe and its three parts
  - resource: tests/derive
    title: the fixture repository and the two export files
  - resource: tests/neighbours/slsa.yaml
    title: the header lokf adapt wrote
  - resource: CONTRIBUTING.md
    title: the rule on example data
  - resource: examples/README.md
    title: the examples output folder
generated:
  by: process:ktl-librarian
  at: "2026-12-15T14:28:28Z"
status: draft
verified:
  - by: process:ktl-librarian
    at: "2026-10-28T21:21:37Z"
---

# Test data and schema tests

`tests/data/README.md` sorts the example data into `valid/`, for data that conforms to the schema, `invalid/`, for data that must fail validation, and `problem/`, for data the current schema does not yet handle correctly.[^data-readme.md] A file name has the form `ClassName-###.yaml`: the part before the first hyphen is the name of a class as the schema writes it, and `###` is a number or other characters a file name allows. CONTRIBUTING.md asks for an invalid example for each constraint.

## The examples

`tests/data/valid/` holds 11 files: 2 for `GhaWorkflow`, 1 for `GhaReusableWorkflow`, 2 for `GhaAction`, 2 for `GhaRepositoryRuleset`, 3 for `GhaRequiredStatusCheck` and 1 for `GhaDocument`. `GhaDocument-service.yaml` holds one repository's workflows, its reusable workflow, an action, its ruleset and the check the ruleset requires, which names the workflow that reports it. `tests/data/invalid/` holds 37 counter-examples: 13 for `GhaWorkflow`, 5 for `GhaReusableWorkflow`, 6 for `GhaAction`, 7 for `GhaRepositoryRuleset` and 6 for `GhaRequiredStatusCheck`. The two `problem/` folders hold no example yet. Every example names `example-org` or an `example.org` address.

## tests/test_data.py

The first test loads each valid file into the generated dataclass of the class its name gives. The other two validate every file with `linkml.validator` against `src/github_actions/schema/github_actions.yaml`: a valid example must pass, and a counter-example must fail on the one constraint it breaks and on nothing else.[^test_data.py] A comment says that the JSON Schema the validator generates is the one check that applies every constraint.

## tests/test_schema_rules.py

Seven tests compare the schema with the [SchemaStore copy](schemastore-copy.md) and with the upstream watch, two check the adapt copy, and two check the schema's inverses and its mappings to slsa:[^test_schema_rules.py]

- the schema header's pins equal those in `scripts/check_upstream_release.py`, and the reading date equals the header's `version`;
- the permission pattern admits every scope and level SchemaStore lists;
- the runtime enum differs from SchemaStore's only by the retired `node12` and `node16`;
- the input types are SchemaStore's;
- the trigger pattern admits every event SchemaStore names;
- the key and `uses` patterns are SchemaStore's;
- each input, output and secret class has a field for every key that SchemaStore gives the entry and requires the keys that SchemaStore requires, and `GhaAction`'s rule requires `value` of a composite action's outputs, as SchemaStore does;[^test_schema_rules-entry-classes]
- no class, enum, type or subset name in `.lokf/schema/github-actions.yaml` appears in `.lokf/schema/lokf.yaml` or `tests/neighbours/slsa.yaml`, and a slot or attribute name they share carries the same IRI;
- every mapping in `.lokf/schema/github-actions.yaml` is a CURIE whose prefix the copy binds, because a full address that no prefix covers makes every `lokf convert --schema` over the copy warn that it has no namespace;
- each slot that names an inverse ranges over the inverse's domain, and the inverse over the slot's;
- a mapping into lmodel/slsa's namespace names a class that slsa's copy declares.

`tests/neighbours/slsa.yaml` is lmodel/slsa's `lokf adapt` copy. The test file's comment says that it is the `schema-v0.9.0-slsa.yaml` asset of slsa's v0.9.0 release, checked against its `.sha256` and attestation.

## tests/test_derive.py

`tests/test_derive.py` holds the twenty-nine tests of `scripts/derive.py`. They run the script against the fixture repository in `tests/derive/repo/`: six workflow files and two action files that show each of its rules.[^test_derive.py] They also read `tests/derive/rulesets.md` and `tests/derive/check-runs.md`, which hold what `scripts/github_export.py` prints. The last five tests cover branch filters: how a filter's patterns match a branch name, which rulesets apply to a repository, and when a branch filter leaves a required check pending. The test of a pending check says that only a branch the script can name counts, and only under an active ruleset.[^test_derive-branch-filters] `tests/test_github_export.py` runs that script against fixed answers in place of the REST API.[^test_github_export.py] [Derive and check concepts from workflow files](../playbooks/derive-and-check.md) describes the script and its tests.

## How they run

`just test` runs three recipes.[^justfile] `_test-schema` generates the project into `tmp/`. `_test-python` regenerates the Python models and runs pytest. `_test-examples` runs `linkml-run-examples` over `tests/data/valid/` and `tests/data/invalid/` and writes what it converts into `examples/output/`, which git ignores. [Build and test](../workflows/main.md) runs `just test` on every pull request.

[^data-readme.md]: tests/data/README.md, the whole page
[^test_data.py]: tests/test_data.py, the three test functions
[^test_schema_rules.py]: tests/test_schema_rules.py, the eleven test functions and the comment above COPY
[^justfile]: justfile, the `test`, `_test-schema`, `_test-python` and `_test-examples` recipes
[^test_derive.py]: tests/test_derive.py, the docstring and the fixture path
[^test_derive-branch-filters]: tests/test_derive.py, the docstring of test_a_branch_filter_leaves_a_required_check_pending
[^test_schema_rules-entry-classes]: tests/test_schema_rules.py, the docstring of test_entry_classes_hold_schemastores_keys
[^test_github_export.py]: tests/test_github_export.py, the docstring
