# Scientific self-review of L-arginine biosynthesis II (acetyl cycle)

- Review: 20261214T172753Z-arginine-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T16:24:47Z
- Finished UTC: 2026-12-14T17:27:53Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The109-edge yeast arginine graph now has52 formal chemical coefficients, ten Rhea mappings, refreshed protein evidence, qualified feedback and ORT1 transport. Processing, physiological-direction, secondary-activity and coupling limitations remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d2df9bf535f5853fdc6835265f0e3ba23c949af2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_ARGSYNBSUB-PWY | data/pathways/l-arginine-biosynthesis-ii-acetyl-cycle.yaml | maintained | L-arginine biosynthesis II (acetyl cycle) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_ARGSYNBSUB-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_ARGSYNBSUB-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_ARGSYNBSUB-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_ARGSYNBSUB-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_ARGSYNBSUB-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_ARGSYNBSUB-PWY | ========== 8341 passed, 3 skipped, 22 warnings in 3272.53s (0:54:32) =========== |
| just lint | passed | True | gomodel:YeastPathways_ARGSYNBSUB-PWY | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_ARGSYNBSUB-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_ARGSYNBSUB-PWY | Nineteen Rhea mappings added and nineteen existing protein mappings refreshed to inspected per-entry originals; all unrelated parsed rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch118/kgx | passed | True | gomodel:YeastPathways_ARGSYNBSUB-PWY | All 109 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_ARGSYNBSUB-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Directional chemical roles and independent balance

graph: supported. Targets: gomodel:YeastPathways_ARGSYNBSUB-PWY.

Ten chemical activities contain52 exact Rhea material-role coefficients with independent element and charge balance. Four ORT1 transport roles are deliberately outside that proof and carry no fixed coupling coefficients.

### Source identity and experimental preparation scope

identity: supported. Targets: gomodel:YeastPathways_ARGSYNBSUB-PWY.

Nine existing protein mappings now resolve to exact per-entry originals. ORT1 has a separately verified yeast UniProt identity. The historical Complex Portal response was not recovered; CPA1/CPA2 membership has independent subunit support, and complex cytoplasmic scope is explicitly inferred.

### Compartment-specific pathway coverage

completeness: supported. Targets: gomodel:YeastPathways_ARGSYNBSUB-PWY.

The acetyl cycle, ORT1-mediated mitochondrial/cytosolic connection and cytosolic arginine segment have source-scoped handoffs. ARG5,6 native processing boundaries and the UniProt physiological-direction conflict remain explicit; generic balanced chemistry does not settle these details.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_ARGSYNBSUB-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Pinned Noctua archive; exact UniProt entries; ChEBI255, GO2026-07-26 and Rhea142; selected-source-files.json; draft-report.json; quote-checks.json; draft-identifier-check.json; draft-reading-receipt.json | supports | Nine existing protein mappings now resolve to exact per-entry originals. ORT1 has a separately verified yeast UniProt identity. The historical Complex Portal response was not recovered; CPA1/CPA2 membership has independent subunit support, and complex cytoplasmic scope is explicitly inferred. |
| chemistry | gomodel:YeastPathways_ARGSYNBSUB-PWY; formal-chemistry-proof.json; rhea-reading-receipt.json; chemical-authority-reading-receipt.json | supports | Ten chemical activities contain52 exact Rhea material-role coefficients with independent element and charge balance. Four ORT1 transport roles are deliberately outside that proof and carry no fixed coupling coefficients. |
| primary | PMID:1649049,35543513,12603335,9428669,10753950,9237680; primary-reading-progress.json; selected-pdf-figure-reading-receipt.json; exact source originals and quote-checks.json | supports | Selected original ARG5,6, ARG7, feedback and ORT1 paper text and figures were inspected. The1991 predicted cleavage position is distinct from the2022 His6 kinase58-513 assay construct. ARG7 secondary NAGS activity is limited to overexpression extracts. ORT1 liposome exchange is measured, while physiological export is interpreted. ARG7 Thr215 activation evidence remains indexed-abstract scope. |
| projection | data/pathways/l-arginine-biosynthesis-ii-acetyl-cycle.yaml; pages/records/gomodel_YeastPathways_ARGSYNBSUB-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 109 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/arginine-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The selected biosynthetic ARG5,6 reduction conflicts with the current UniProt physiological-direction annotation; exact native processing boundaries were not experimentally resolved in the inspected 1991 paper.
- ARG7 secondary NAGS activity is an overexpression-extract result, not equal native pathway flux.
- ORT1 liposomal exchange is measured; physiological export direction is interpreted with the pathway context. No fixed H+/ornithine coefficient is asserted.
- CPX-579 cytoplasmic scope is inferred from both constituent annotations and native cytosolic activity; its old Complex Portal response was not recovered in the selected source set.
- Exact fresh protein originals replace the historical bulk response; this does not retroactively establish recovery of the old bytes.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Correct101 source-scoped material roles across19 chemical activities, add19 Rhea mappings and refresh19 protein source locators. Add ORT1 transport without fixed proton coupling, Lys5-dependent Lys2 maturation, feedback and within-compartment handoffs. Preserve ARG5,6 processing and direction uncertainty, assay-specific ARG7 secondary activity, and unresolved lysine localization and intercompartment transport.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T172753Z-arginine-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of L-arginine biosynthesis II (acetyl cycle)
started_at: '2026-12-14T16:24:47Z'
finished_at: '2026-12-14T17:27:53Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and reassessed this record; no independent
    or human approval is claimed.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The109-edge yeast arginine graph now has52 formal chemical coefficients,
  ten Rhea mappings, refreshed protein evidence, qualified feedback and ORT1 transport.
  Processing, physiological-direction, secondary-activity and coupling limitations
  remain explicit.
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
  - path: data/pathways/l-arginine-biosynthesis-ii-acetyl-cycle.yaml
    sha256: 02ff955ceded13c2a829ec19be05bae0799fec19438054cdfb9614b71a0af8e5
    role: target
  - path: research/causal_graphs/2026-12-10/arginine-yeast-sources.json
    sha256: 7655cc645da24f8fdd42dc956fc2f8c27565394ca5e4d7184ba634dd2f0f4781
    role: context
  - path: research/causal_graphs/2026-12-10/hundred-and-eighteenth-batch-authority-additions.json
    sha256: 0258a7a22df79dfc6c697de4df338c1d0c6bcbb7e56ee673de4bc4d095907f51
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
    role: context
targets:
- target_id: gomodel:YeastPathways_ARGSYNBSUB-PWY
  path: data/pathways/l-arginine-biosynthesis-ii-acetyl-cycle.yaml
  label: L-arginine biosynthesis II (acetyl cycle)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-arginine-biosynthesis-ii-acetyl-cycle.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_ARGSYNBSUB-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_ARGSYNBSUB-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_ARGSYNBSUB-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_ARGSYNBSUB-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_ARGSYNBSUB-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_ARGSYNBSUB-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8341 passed, 3 skipped, 22 warnings in 3272.53s (0:54:32) ===========
  target_ids:
  - gomodel:YeastPathways_ARGSYNBSUB-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_ARGSYNBSUB-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_ARGSYNBSUB-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Nineteen Rhea mappings added and nineteen existing protein mappings refreshed
    to inspected per-entry originals; all unrelated parsed rows preserved.
  target_ids:
  - gomodel:YeastPathways_ARGSYNBSUB-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch118/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch118/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 109 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_ARGSYNBSUB-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_ARGSYNBSUB-PWY
evidence:
- evidence_id: native
  kind: database
  reference: Pinned Noctua archive; exact UniProt entries; ChEBI255, GO2026-07-26
    and Rhea142
  locator: selected-source-files.json; draft-report.json; quote-checks.json; draft-identifier-check.json;
    draft-reading-receipt.json
  summary: Nine existing protein mappings now resolve to exact per-entry originals.
    ORT1 has a separately verified yeast UniProt identity. The historical Complex
    Portal response was not recovered; CPA1/CPA2 membership has independent subunit
    support, and complex cytoplasmic scope is explicitly inferred.
  accessed_at: '2026-12-14T17:27:53Z'
  support: supports
- evidence_id: chemistry
  kind: record_content
  reference: gomodel:YeastPathways_ARGSYNBSUB-PWY
  locator: formal-chemistry-proof.json; rhea-reading-receipt.json; chemical-authority-reading-receipt.json
  summary: Ten chemical activities contain52 exact Rhea material-role coefficients
    with independent element and charge balance. Four ORT1 transport roles are deliberately
    outside that proof and carry no fixed coupling coefficients.
  accessed_at: '2026-12-14T17:27:53Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:1649049,35543513,12603335,9428669,10753950,9237680
  locator: primary-reading-progress.json; selected-pdf-figure-reading-receipt.json;
    exact source originals and quote-checks.json
  summary: Selected original ARG5,6, ARG7, feedback and ORT1 paper text and figures
    were inspected. The1991 predicted cleavage position is distinct from the2022 His6
    kinase58-513 assay construct. ARG7 secondary NAGS activity is limited to overexpression
    extracts. ORT1 liposome exchange is measured, while physiological export is interpreted.
    ARG7 Thr215 activation evidence remains indexed-abstract scope.
  accessed_at: '2026-12-14T17:27:53Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-arginine-biosynthesis-ii-acetyl-cycle.yaml; pages/records/gomodel_YeastPathways_ARGSYNBSUB-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T17:27:53Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 109 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/arginine-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T17:27:53Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: formal-chemistry
  area: graph
  topic: Directional chemical roles and independent balance
  outcome: supported
  summary: Ten chemical activities contain52 exact Rhea material-role coefficients
    with independent element and charge balance. Four ORT1 transport roles are deliberately
    outside that proof and carry no fixed coupling coefficients.
  evidence_ids:
  - chemistry
  target_ids:
  - gomodel:YeastPathways_ARGSYNBSUB-PWY
- assessment_id: identity
  area: identity
  topic: Source identity and experimental preparation scope
  outcome: supported
  summary: Nine existing protein mappings now resolve to exact per-entry originals.
    ORT1 has a separately verified yeast UniProt identity. The historical Complex
    Portal response was not recovered; CPA1/CPA2 membership has independent subunit
    support, and complex cytoplasmic scope is explicitly inferred.
  evidence_ids:
  - native
  - primary
  target_ids:
  - gomodel:YeastPathways_ARGSYNBSUB-PWY
- assessment_id: coverage
  area: completeness
  topic: Compartment-specific pathway coverage
  outcome: supported
  summary: The acetyl cycle, ORT1-mediated mitochondrial/cytosolic connection and
    cytosolic arginine segment have source-scoped handoffs. ARG5,6 native processing
    boundaries and the UniProt physiological-direction conflict remain explicit; generic
    balanced chemistry does not settle these details.
  evidence_ids:
  - native
  - chemistry
  - primary
  target_ids:
  - gomodel:YeastPathways_ARGSYNBSUB-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_ARGSYNBSUB-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The selected biosynthetic ARG5,6 reduction conflicts with the current UniProt physiological-direction
  annotation; exact native processing boundaries were not experimentally resolved
  in the inspected 1991 paper.
- ARG7 secondary NAGS activity is an overexpression-extract result, not equal native
  pathway flux.
- ORT1 liposomal exchange is measured; physiological export direction is interpreted
  with the pathway context. No fixed H+/ornithine coefficient is asserted.
- CPX-579 cytoplasmic scope is inferred from both constituent annotations and native
  cytosolic activity; its old Complex Portal response was not recovered in the selected
  source set.
- Exact fresh protein originals replace the historical bulk response; this does not
  retroactively establish recovery of the old bytes.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Correct101 source-scoped material
  roles across19 chemical activities, add19 Rhea mappings and refresh19 protein source
  locators. Add ORT1 transport without fixed proton coupling, Lys5-dependent Lys2
  maturation, feedback and within-compartment handoffs. Preserve ARG5,6 processing
  and direction uncertainty, assay-specific ARG7 secondary activity, and unresolved
  lysine localization and intercompartment transport.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
