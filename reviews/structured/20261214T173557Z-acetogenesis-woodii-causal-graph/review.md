# Scientific self-review of Acetogenesis

- Review: 20261214T173557Z-acetogenesis-woodii-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T16:25:01Z
- Finished UTC: 2026-12-14T17:35:57Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 97-edge A. woodii graph now contains complete formal carbon chemistry, a coupled hydrogenase reaction, eight carbon handoffs and source-qualified MTHFR/HDCR evidence. Exact FolD and alternative-complex assignments remain unresolved.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d2df9bf535f5853fdc6835265f0e3ba23c949af2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| WikiPathways:WP5019 | data/pathways/acetogenesis.yaml | maintained | Acetogenesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | WikiPathways:WP5019 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | WikiPathways:WP5019 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | WikiPathways:WP5019 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | WikiPathways:WP5019 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | WikiPathways:WP5019 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | WikiPathways:WP5019 | ========== 8341 passed, 3 skipped, 22 warnings in 3272.53s (0:54:32) =========== |
| just lint | passed | True | WikiPathways:WP5019 | All checks passed. |
| just render-pages | passed | True | WikiPathways:WP5019 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | WikiPathways:WP5019 | One YNK1 source pointer refreshed; its mapping identity and all unrelated export rows remain unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch120/kgx | passed | True | WikiPathways:WP5019 | All 97 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | WikiPathways:WP5019 | No whitespace errors. |

## Scientific And Domain Assessments

### Complete versus partial reaction chemistry

graph: supported. Targets: WikiPathways:WP5019.

Ten complete chemical activities have exact material roles with independent elemental and charge balance, including the five-term corrinoid/ACS aggregate and coupled hydrogenase. Three source-issued partial redox projections remain explicitly partial.

### Exact source identities and preparation scope

identity: supported. Targets: WikiPathways:WP5019.

The recovered WP5019 GPML exactly matches the original hash. Twenty-two exact strain protein entries distinguish identity from automated annotations; four new protein authorities are independently verified.

### Pathway and protein-assignment coverage

completeness: unknown. Targets: WikiPathways:WP5019.

Eight carbon handoffs connect the represented carbon-fixation route to acetate. The exact FolD assignment conflicts with automated NADP/cyclohydrolase annotation and is not resolved by sequence-level evidence in the inspected historical abstract. Other diagram catalyst assignments and the FdhF1/HycB1 alternative remain limited; a complete organism-specific mechanism is not established.

### Native and generated agreement

representation: supported. Targets: WikiPathways:WP5019.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### woodii-protein-assignments: Exact NAD-specific FolD and alternative HDCR assignments remain unresolved

major / open / confirmed; issue key: woodii-20261213-folate-hdcr-assignments.

Eight carbon handoffs connect the represented carbon-fixation route to acetate. The exact FolD assignment conflicts with automated NADP/cyclohydrolase annotation and is not resolved by sequence-level evidence in the inspected historical abstract. Other diagram catalyst assignments and the FdhF1/HycB1 alternative remain limited; a complete organism-specific mechanism is not established.

## Recommended Actions And Acceptance Checks

### resolve-woodii-protein-assignments

Recover and inspect exact A. woodii NAD-dependent folate-enzyme sequence or gene evidence and the original FdhF1/HycB1 alternative-assembly evidence. Resolve or narrow these native assignments while retaining the verified coupled chemistry.

- Distinguish native strain, purified enzyme, recombinant construct and inferred homology evidence.
- Do not substitute NADP/cyclohydrolase or membrane-Rnf automatic annotations for organism-specific experiments.
- Preserve original source assertions, save corrections through native history and persist a successor scientific assessment after all gates and generated review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Pinned WikiPathways WP5019 GPML; exact UniProtKB originals; ChEBI255 and Rhea142; .temp/causal-graphs-2026-12-10/acetogenesis-woodii/selected-source-files.json; .temp/causal-graphs-2026-12-10/acetogenesis-woodii/draft-report.json; .temp/causal-graphs-2026-12-10/acetogenesis-woodii/quote-checks.json; .temp/causal-graphs-2026-12-10/batch120/draft-identifier-check.json; .temp/causal-graphs-2026-12-10/batch120/native-and-protein-reading-receipt.json | supports | The recovered WP5019 GPML exactly matches the original hash. Twenty-two exact strain protein entries distinguish identity from automated annotations; four new protein authorities are independently verified. |
| chemistry | WikiPathways:WP5019; .temp/causal-graphs-2026-12-10/batch120/formal-chemistry-proof.json; .temp/causal-graphs-2026-12-10/batch120/biology-source-checks.json; .temp/causal-graphs-2026-12-10/acetogenesis-woodii/chemical-authority.json | supports | Ten complete chemical activities have exact material roles with independent elemental and charge balance, including the five-term corrinoid/ACS aggregate and coupled hydrogenase. Three source-issued partial redox projections remain explicitly partial. |
| primary | PMID:25733614,26833643,36811855,38926344,22810230,6608524; .temp/causal-graphs-2026-12-10/batch120/late-primary-reading.json; .temp/causal-graphs-2026-12-10/batch120/primary-reading-index.json; .temp/causal-graphs-2026-12-10/acetogenesis-woodii/draft-report.json | supports | Inspected MTHFR, HDCR and hydrogenase primary evidence distinguishes intact preparations, inferred FMN-site allocation, the 2012 HydD copurification and the unresolved HydC construct length. Adapted deletion-mutant CO phenotypes remain separate from wild type. FolD evidence remains abstract-only and the exact historical protein identity is provisional. |
| projection | data/pathways/acetogenesis.yaml; pages/records/WikiPathways_WP5019.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 97 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/acetogenesis-woodii-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- FolD exact gene-to-historical-preparation identity remains provisional; the inspected 1984 evidence is abstract-only. Automatic NADP/cyclohydrolase annotations are not adopted.
- Several original diagram catalyst assignments remain source-scoped rather than independently established with purified enzymes.
- The original FdhF1/HycB1 HDCR alternative is not established by the inspected FdhF2/HycB2 purification; alternatives are not merged into one complex.
- The formal ferredoxin carrier is Rhea one-electron 2Fe2S; the assay carrier is two-electron C. pasteurianum ferredoxin. No exact structural equivalence is asserted.
- The 2012 HydD copurification does not establish a required catalytic role. Native HydC and PDB construct lengths differ; no residue mapping is made.
- FMN is measured for the whole MTHFR complex; allocation to MetF and RnfC2 is inferred from binding sites.
- The 2012 hydrogenase original HTML/XML download was unsuccessful; saved original-page web rendering is retained as a derived evidence artifact, not original publisher bytes.
- Adapted CO-only-growth deletion mutants and theoretical membrane-Rnf connections do not establish the represented wild-type mechanism.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Complete thirteen chemical activities, add coupled hydrogenase and ten material handoffs, refresh exact protein and complex evidence, and retain partial diagram projections, inferred assemblies, provisional FolD identity and experimental-access limitations.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T173557Z-acetogenesis-woodii-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Acetogenesis
started_at: '2026-12-14T16:25:01Z'
finished_at: '2026-12-14T17:35:57Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and reassessed this record; no independent
    or human approval is claimed.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: The 97-edge A. woodii graph now contains complete formal carbon chemistry,
  a coupled hydrogenase reaction, eight carbon handoffs and source-qualified MTHFR/HDCR
  evidence. Exact FolD and alternative-complex assignments remain unresolved.
source:
  git_revision: d2df9bf535f5853fdc6835265f0e3ba23c949af2
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 49621e6342ab2be09c45166e21287ecf8878b9b51d3d7844be96643e47c9fde4
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: aa90b69c0967e1f414910de940147bf324bcbb65cd03d685810b395824ed9858
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 2c1b4ebb3acd3f662de93b9a25fe5553cea05808049f279dcdcf6cdd14180064
    role: context
  - path: data/pathways/acetogenesis.yaml
    sha256: 3b6f4aeecf386c5be83694d3bc1771b64093c4efa1aa3750c3690eda7958eb05
    role: target
  - path: research/causal_graphs/2026-12-10/acetogenesis-woodii-sources.json
    sha256: a9ac0500cf50f8a736ea12c776d19e03ba656a24bddfd6b78259f7f187e3ec08
    role: context
  - path: research/causal_graphs/2026-12-10/hundred-and-twentieth-batch-authority-additions.json
    sha256: f51b8ad616718d6c3955e1d3a587edfdf3286074e7001d7424b35e285738b8ea
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
    role: context
targets:
- target_id: WikiPathways:WP5019
  path: data/pathways/acetogenesis.yaml
  label: Acetogenesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/acetogenesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - WikiPathways:WP5019
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP5019
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP5019
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP5019
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP5019
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP5019
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8341 passed, 3 skipped, 22 warnings in 3272.53s (0:54:32) ===========
  target_ids:
  - WikiPathways:WP5019
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - WikiPathways:WP5019
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - WikiPathways:WP5019
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: One YNK1 source pointer refreshed; its mapping identity and all unrelated
    export rows remain unchanged.
  target_ids:
  - WikiPathways:WP5019
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch120/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch120/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 97 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - WikiPathways:WP5019
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - WikiPathways:WP5019
evidence:
- evidence_id: native
  kind: database
  reference: Pinned WikiPathways WP5019 GPML; exact UniProtKB originals; ChEBI255
    and Rhea142
  locator: .temp/causal-graphs-2026-12-10/acetogenesis-woodii/selected-source-files.json;
    .temp/causal-graphs-2026-12-10/acetogenesis-woodii/draft-report.json; .temp/causal-graphs-2026-12-10/acetogenesis-woodii/quote-checks.json;
    .temp/causal-graphs-2026-12-10/batch120/draft-identifier-check.json; .temp/causal-graphs-2026-12-10/batch120/native-and-protein-reading-receipt.json
  summary: The recovered WP5019 GPML exactly matches the original hash. Twenty-two
    exact strain protein entries distinguish identity from automated annotations;
    four new protein authorities are independently verified.
  accessed_at: '2026-12-14T17:35:57Z'
  support: supports
- evidence_id: chemistry
  kind: record_content
  reference: WikiPathways:WP5019
  locator: .temp/causal-graphs-2026-12-10/batch120/formal-chemistry-proof.json; .temp/causal-graphs-2026-12-10/batch120/biology-source-checks.json;
    .temp/causal-graphs-2026-12-10/acetogenesis-woodii/chemical-authority.json
  summary: Ten complete chemical activities have exact material roles with independent
    elemental and charge balance, including the five-term corrinoid/ACS aggregate
    and coupled hydrogenase. Three source-issued partial redox projections remain
    explicitly partial.
  accessed_at: '2026-12-14T17:35:57Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:25733614,26833643,36811855,38926344,22810230,6608524
  locator: .temp/causal-graphs-2026-12-10/batch120/late-primary-reading.json; .temp/causal-graphs-2026-12-10/batch120/primary-reading-index.json;
    .temp/causal-graphs-2026-12-10/acetogenesis-woodii/draft-report.json
  summary: Inspected MTHFR, HDCR and hydrogenase primary evidence distinguishes intact
    preparations, inferred FMN-site allocation, the 2012 HydD copurification and the
    unresolved HydC construct length. Adapted deletion-mutant CO phenotypes remain
    separate from wild type. FolD evidence remains abstract-only and the exact historical
    protein identity is provisional.
  accessed_at: '2026-12-14T17:35:57Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/acetogenesis.yaml; pages/records/WikiPathways_WP5019.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T17:35:57Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 97 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/acetogenesis-woodii-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T17:35:57Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: chemistry
  area: graph
  topic: Complete versus partial reaction chemistry
  outcome: supported
  summary: Ten complete chemical activities have exact material roles with independent
    elemental and charge balance, including the five-term corrinoid/ACS aggregate
    and coupled hydrogenase. Three source-issued partial redox projections remain
    explicitly partial.
  evidence_ids:
  - chemistry
  target_ids:
  - WikiPathways:WP5019
- assessment_id: identity
  area: identity
  topic: Exact source identities and preparation scope
  outcome: supported
  summary: The recovered WP5019 GPML exactly matches the original hash. Twenty-two
    exact strain protein entries distinguish identity from automated annotations;
    four new protein authorities are independently verified.
  evidence_ids:
  - native
  - primary
  target_ids:
  - WikiPathways:WP5019
- assessment_id: coverage
  area: completeness
  topic: Pathway and protein-assignment coverage
  outcome: unknown
  summary: Eight carbon handoffs connect the represented carbon-fixation route to
    acetate. The exact FolD assignment conflicts with automated NADP/cyclohydrolase
    annotation and is not resolved by sequence-level evidence in the inspected historical
    abstract. Other diagram catalyst assignments and the FdhF1/HycB1 alternative remain
    limited; a complete organism-specific mechanism is not established.
  evidence_ids:
  - native
  - chemistry
  - primary
  target_ids:
  - WikiPathways:WP5019
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - WikiPathways:WP5019
  evidence_ids:
  - projection
findings:
- finding_id: woodii-protein-assignments
  issue_key: woodii-20261213-folate-hdcr-assignments
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: Exact NAD-specific FolD and alternative HDCR assignments remain unresolved
  description: Eight carbon handoffs connect the represented carbon-fixation route
    to acetate. The exact FolD assignment conflicts with automated NADP/cyclohydrolase
    annotation and is not resolved by sequence-level evidence in the inspected historical
    abstract. Other diagram catalyst assignments and the FdhF1/HycB1 alternative remain
    limited; a complete organism-specific mechanism is not established.
  target_ids:
  - WikiPathways:WP5019
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/acetogenesis.yaml
    role: maintained pathway record
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - chemistry
  - primary
  normalization_reason: A balanced pathway and diagram-based gene assignments do not
    resolve an organism-specific annotation conflict or verify the alternative assembly.
actions:
- action_id: resolve-woodii-protein-assignments
  description: Recover and inspect exact A. woodii NAD-dependent folate-enzyme sequence
    or gene evidence and the original FdhF1/HycB1 alternative-assembly evidence. Resolve
    or narrow these native assignments while retaining the verified coupled chemistry.
  finding_ids:
  - woodii-protein-assignments
  target_ids:
  - WikiPathways:WP5019
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/acetogenesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Distinguish native strain, purified enzyme, recombinant construct and inferred
    homology evidence.
  - Do not substitute NADP/cyclohydrolase or membrane-Rnf automatic annotations for
    organism-specific experiments.
  - Preserve original source assertions, save corrections through native history and
    persist a successor scientific assessment after all gates and generated review.
limitations:
- Agent self-review, not independent or human approval.
- FolD exact gene-to-historical-preparation identity remains provisional; the inspected
  1984 evidence is abstract-only. Automatic NADP/cyclohydrolase annotations are not
  adopted.
- Several original diagram catalyst assignments remain source-scoped rather than independently
  established with purified enzymes.
- The original FdhF1/HycB1 HDCR alternative is not established by the inspected FdhF2/HycB2
  purification; alternatives are not merged into one complex.
- The formal ferredoxin carrier is Rhea one-electron 2Fe2S; the assay carrier is two-electron
  C. pasteurianum ferredoxin. No exact structural equivalence is asserted.
- The 2012 HydD copurification does not establish a required catalytic role. Native
  HydC and PDB construct lengths differ; no residue mapping is made.
- FMN is measured for the whole MTHFR complex; allocation to MetF and RnfC2 is inferred
  from binding sites.
- The 2012 hydrogenase original HTML/XML download was unsuccessful; saved original-page
  web rendering is retained as a derived evidence artifact, not original publisher
  bytes.
- Adapted CO-only-growth deletion mutants and theoretical membrane-Rnf connections
  do not establish the represented wild-type mechanism.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Complete thirteen chemical
  activities, add coupled hydrogenase and ten material handoffs, refresh exact protein
  and complex evidence, and retain partial diagram projections, inferred assemblies,
  provisional FolD identity and experimental-access limitations.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
native_verdict: evidence_limited
```
