# Yeast pyruvate dehydrogenase carrier cycle and assembly scope

- Review: 20261213T202638Z-pyruvate-acetylcoa-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T19:40:51Z
- Finished UTC: 2026-12-13T20:26:38Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 45-edge graph verifies 19 material roles across three balanced reaction forms. Whole protein-bound lipoyl states, five carrier-cycle dependencies and four matrix activity contexts replace disconnected or imprecise representation. E1 alpha/beta subunit claims are qualified as one heterotetrameric component, with primary-abstract and exact database evidence kept distinct.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 6bee2af582cd6802190b2cedf2f973328d2f9063.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PYRUVDEHYD-PWY | data/pathways/pyruvate-decarboxylation-to-acetyl-coa.yaml | maintained | pyruvate decarboxylation to acetyl CoA |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PYRUVDEHYD-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PYRUVDEHYD-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PYRUVDEHYD-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PYRUVDEHYD-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PYRUVDEHYD-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PYRUVDEHYD-PWY | ========== 8291 passed, 3 skipped, 12 warnings in 2313.59s (0:38:33) =========== |
| just lint | passed | True | gomodel:YeastPathways_PYRUVDEHYD-PWY | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PYRUVDEHYD-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PYRUVDEHYD-PWY | Seven mapping source locators are refreshed; mapping pairs and all unrelated parsed export rows are preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch100/kgx | passed | True | gomodel:YeastPathways_PYRUVDEHYD-PWY | All 45 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PYRUVDEHYD-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reaction chemistry and causal connections

graph: supported. Targets: gomodel:YeastPathways_PYRUVDEHYD-PWY.

All retained material roles have exact directions, coefficients and independently checked chemical balances. Carrier or shared-pool dependencies preserve their stated scope.

### Protein and experimental scope

evidence: supported. Targets: gomodel:YeastPathways_PYRUVDEHYD-PWY.

Native sequence identifiers, source annotations and tested preparations are distinguished. E1 assembly or PDC expression qualifiers prevent isolated-monomer or native-strain overclaims.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PYRUVDEHYD-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PYRUVDEHYD-PWY; UniProtKB:P12695; UniProtKB:P09624; UniProtKB:P32473; UniProtKB:P16387; RHEA:15045; RHEA:17017; RHEA:19189; protein-reading-receipt.json; native-chemistry-reading-receipt.json; rhea-replay.json; gomodel-replay.json | supports | Exact native model scientific payloads, selected complete UniProt annotations and Rhea equations were inspected. Material roles independently balance in elements and charge; whole carrier classes are not equated with reactive fragments. Historical original-byte recovery limits are recorded. |
| primary | https://pubmed.ncbi.nlm.nih.gov/7030741/; https://pubmed.ncbi.nlm.nih.gov/8433986/; https://pubmed.ncbi.nlm.nih.gov/3050999/; https://pubmed.ncbi.nlm.nih.gov/2821168/; https://pubmed.ncbi.nlm.nih.gov/12756305/; primary-reading-progress.json; original core JSON abstracts | supports | Complete primary abstracts support component identity, gene complementation, the lipoyl domain and variable E1 occupancy. Exact historical assay strain, construct boundaries and detailed kinetics are not inferred from reference-sequence metadata. |
| projection | data/pathways/pyruvate-decarboxylation-to-acetyl-coa.yaml; pages/records/gomodel_YeastPathways_PYRUVDEHYD-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 45 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pyruvate-acetylcoa-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Most historical primary papers were inspected at abstract level; exact assay strains, constructs and detailed kinetics remain unassigned.
- The source retains two E1 activity nodes for one alpha/beta component; they do not denote independent additive turnovers.
- PDX1 assembly contacts, variable complex occupancy and phosphorylation regulation are not exhaustively represented.
- Whole carrier identifiers are chemical protein classes, not exact Lat1 sequence identifiers.
- Selected E1 cofactor annotations are homology based.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Verify 52 material roles, refine whole lipoyl-carrier identities, add 18 causal or compartment edges, qualify E1 assembly and PDC assay constructs, and retain unresolved acetoin isozyme assignments.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T202638Z-pyruvate-acetylcoa-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Yeast pyruvate dehydrogenase carrier cycle and assembly scope
started_at: '2026-12-13T19:40:51Z'
finished_at: '2026-12-13T20:26:38Z'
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
summary: The 45-edge graph verifies 19 material roles across three balanced reaction
  forms. Whole protein-bound lipoyl states, five carrier-cycle dependencies and four
  matrix activity contexts replace disconnected or imprecise representation. E1 alpha/beta
  subunit claims are qualified as one heterotetrameric component, with primary-abstract
  and exact database evidence kept distinct.
source:
  git_revision: 6bee2af582cd6802190b2cedf2f973328d2f9063
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 496a7f9ef88e99a8a5eac8f1604faaae9849b75210e8b45974537d26ff16a694
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: aeb1b1afa69d64ffcbcf10f0ac953d09f1f9501261ccd5ad7cc464d7af5c71a5
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 10ad69a05cb4345e38845aca1f22b771b3eb5405a2df76b3cb55a1acb9269889
    role: context
  - path: data/pathways/pyruvate-decarboxylation-to-acetyl-coa.yaml
    sha256: b364790c2317924d59102bf7ce3f5c9f28d1e3a753e98cd2c0bf9754ad75159c
    role: target
  - path: research/causal_graphs/2026-12-10/hundredth-batch-authority-additions.json
    sha256: 0d3708cd90032826e09500ca3e185e262ed6723c2c19be94f5d2e6435d38ab70
    role: context
  - path: research/causal_graphs/2026-12-10/pyruvate-acetylcoa-yeast-sources.json
    sha256: 1e1be8dd64845361c9edae84805d40bc94db26fde0c69838267c37abe0e2e9c5
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PYRUVDEHYD-PWY
  path: data/pathways/pyruvate-decarboxylation-to-acetyl-coa.yaml
  label: pyruvate decarboxylation to acetyl CoA
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pyruvate-decarboxylation-to-acetyl-coa.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PYRUVDEHYD-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PYRUVDEHYD-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PYRUVDEHYD-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PYRUVDEHYD-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PYRUVDEHYD-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PYRUVDEHYD-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8291 passed, 3 skipped, 12 warnings in 2313.59s (0:38:33) ===========
  target_ids:
  - gomodel:YeastPathways_PYRUVDEHYD-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PYRUVDEHYD-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PYRUVDEHYD-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Seven mapping source locators are refreshed; mapping pairs and all unrelated
    parsed export rows are preserved.
  target_ids:
  - gomodel:YeastPathways_PYRUVDEHYD-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch100/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch100/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 45 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PYRUVDEHYD-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PYRUVDEHYD-PWY
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PYRUVDEHYD-PWY; UniProtKB:P12695; UniProtKB:P09624;
    UniProtKB:P32473; UniProtKB:P16387; RHEA:15045; RHEA:17017; RHEA:19189
  locator: protein-reading-receipt.json; native-chemistry-reading-receipt.json; rhea-replay.json;
    gomodel-replay.json
  summary: Exact native model scientific payloads, selected complete UniProt annotations
    and Rhea equations were inspected. Material roles independently balance in elements
    and charge; whole carrier classes are not equated with reactive fragments. Historical
    original-byte recovery limits are recorded.
  accessed_at: '2026-12-13T20:26:38Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/7030741/; https://pubmed.ncbi.nlm.nih.gov/8433986/;
    https://pubmed.ncbi.nlm.nih.gov/3050999/; https://pubmed.ncbi.nlm.nih.gov/2821168/;
    https://pubmed.ncbi.nlm.nih.gov/12756305/
  locator: primary-reading-progress.json; original core JSON abstracts
  summary: Complete primary abstracts support component identity, gene complementation,
    the lipoyl domain and variable E1 occupancy. Exact historical assay strain, construct
    boundaries and detailed kinetics are not inferred from reference-sequence metadata.
  accessed_at: '2026-12-13T20:26:38Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/pyruvate-decarboxylation-to-acetyl-coa.yaml; pages/records/gomodel_YeastPathways_PYRUVDEHYD-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T20:26:38Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 45 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pyruvate-acetylcoa-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T20:26:38Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: chemistry
  area: graph
  topic: Reaction chemistry and causal connections
  outcome: supported
  summary: All retained material roles have exact directions, coefficients and independently
    checked chemical balances. Carrier or shared-pool dependencies preserve their
    stated scope.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PYRUVDEHYD-PWY
- assessment_id: scope
  area: evidence
  topic: Protein and experimental scope
  outcome: supported
  summary: Native sequence identifiers, source annotations and tested preparations
    are distinguished. E1 assembly or PDC expression qualifiers prevent isolated-monomer
    or native-strain overclaims.
  evidence_ids:
  - native
  - primary
  target_ids:
  - gomodel:YeastPathways_PYRUVDEHYD-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PYRUVDEHYD-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Most historical primary papers were inspected at abstract level; exact assay strains,
  constructs and detailed kinetics remain unassigned.
- The source retains two E1 activity nodes for one alpha/beta component; they do not
  denote independent additive turnovers.
- PDX1 assembly contacts, variable complex occupancy and phosphorylation regulation
  are not exhaustively represented.
- Whole carrier identifiers are chemical protein classes, not exact Lat1 sequence
  identifiers.
- Selected E1 cofactor annotations are homology based.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Verify 52 material roles,
  refine whole lipoyl-carrier identities, add 18 causal or compartment edges, qualify
  E1 assembly and PDC assay constructs, and retain unresolved acetoin isozyme assignments.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
