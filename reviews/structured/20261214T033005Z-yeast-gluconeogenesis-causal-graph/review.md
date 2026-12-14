# Yeast gluconeogenesis causal graph

- Review: 20261214T033005Z-yeast-gluconeogenesis-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T02:37:01Z
- Finished UTC: 2026-12-14T03:30:05Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The165-edge gluconeogenesis graph adds the missing TPI1 GAP-to-DHAP reaction and four material connections, corrects PGI chemical identity and specifies70 material coefficients. MAE1 NAD specificity, localization and unmodeled transport remain explicitly scoped.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 138d3e628cc5e6184bebfd46bf18f3c9f293bd09.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_GLUCONEO-PWY-1 | data/pathways/gluconeogenesis-i.yaml | maintained | gluconeogenesis I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_GLUCONEO-PWY-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_GLUCONEO-PWY-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_GLUCONEO-PWY-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_GLUCONEO-PWY-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_GLUCONEO-PWY-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_GLUCONEO-PWY-1 | ========== 8294 passed, 3 skipped, 12 warnings in 3115.10s (0:51:55) =========== |
| just lint | passed | True | gomodel:YeastPathways_GLUCONEO-PWY-1 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_GLUCONEO-PWY-1 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_GLUCONEO-PWY-1 | One TPI1 exact protein mapping added;28 existing mapping pairs preserved with refreshed original-source locators. All other parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch110/kgx | passed | True | gomodel:YeastPathways_GLUCONEO-PWY-1 | All 165 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_GLUCONEO-PWY-1 | No whitespace errors. |

## Scientific And Domain Assessments

### Reaction identity, chemistry and connected pathway

graph: supported. Targets: gomodel:YeastPathways_GLUCONEO-PWY-1.

This record contains 16 local reactions and 165 edges, with 70 explicit material coefficients and 0 preparation-specific assembly coefficients. Directed source roles and the recorded chemical-form or carrier limits are preserved; formal balance does not establish measured physiological flux.

### Regulation, preparations and source strength

evidence: supported. Targets: gomodel:YeastPathways_GLUCONEO-PWY-1.

The FBP1 endpoint qualifier preserves the heterologous preparation and abstract-only source scope. MAE1 NAD specificity remains similarity-based; the inspected primary measured NADP activity. Matrix localization and the unmodeled transport interface remain explicit.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_GLUCONEO-PWY-1.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Exact historical Noctua archive; current complete UniProt entries; Rhea142; ChEBI255; gocam-source-reading-receipt.json; protein-reading-receipt.json; rhea-reading-receipt.json; draft-identifier-check.json | supports | Target-specific imported facts were replayed against the retained Noctua archive. The PGI chemical endpoints are explicitly corrected and the missing TPI1 reaction is added. The 16 reaction representations balance and 70 material coefficients match selected Rhea chemistry; SGD joins and source pointers were checked. |
| primary | https://doi.org/10.1128/jb.180.11.2875-2882.1998; https://doi.org/10.1016/0022-2836(85)90107-x; Target-specific PMID reading receipts and edge-specific assay qualifiers | supports | MAE1 main text was read and FBP1 evidence remains abstract-only. The CEN.PK study measured NADP activity; NAD specificity remains similarity-based, with matrix localization and the unmodeled transport interface retained. |
| projection | data/pathways/gluconeogenesis-i.yaml; pages/records/gomodel_YeastPathways_GLUCONEO-PWY-1.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 165 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/yeast-gluconeogenesis-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- TPI1 connection is explicit curated pathway/catalytic evidence, without a newly inspected purified gluconeogenic assay or independent cellular location.
- MAE1 NAD specificity is similarity-based; the inspected CEN.PK primary study assayed NADP activity.
- The mitochondrial MAE1-to-cytosolic PYC interface requires transport not represented in this graph.
- FBP1 evidence was inspected at abstract level.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Preserve306 baseline edge identities, correcting two neutral PGI chemical endpoints. Add seven TPI1 connections and one preparation-qualified Cdc19 activation edge. Encode126 material coefficients and two four-copy PFK membership coefficients. Rebind all28 existing protein mappings to inspected current originals and add one TPI1 mapping; retain primary, annotation and transport limits.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T033005Z-yeast-gluconeogenesis-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Yeast gluconeogenesis causal graph
started_at: '2026-12-14T02:37:01Z'
finished_at: '2026-12-14T03:30:05Z'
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
summary: The165-edge gluconeogenesis graph adds the missing TPI1 GAP-to-DHAP reaction
  and four material connections, corrects PGI chemical identity and specifies70 material
  coefficients. MAE1 NAD specificity, localization and unmodeled transport remain
  explicitly scoped.
source:
  git_revision: 138d3e628cc5e6184bebfd46bf18f3c9f293bd09
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 1770d8e79533c12a76ec91dde25c39d4c0f99f5026a096e5e0d7d1e4c93504ba
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 002627dbcd699eb32e8fd4b0ac227f503173d48d824ab880a2353af6d95e6d48
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: c45701a0915b598520699f180426a808e1ae96ba402e5ba09188c72df131e44f
    role: context
  - path: data/pathways/gluconeogenesis-i.yaml
    sha256: 604c4578b5ac7cfb7cf7924b097b7ec121e54a4acd9547695304818fe93fa14a
    role: target
  - path: research/causal_graphs/2026-12-10/hundred-and-tenth-batch-authority-additions.json
    sha256: 1b93d7778e431c86618a85186e427d0d70ca9bd03694e42402d543a8e856708d
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-gluconeogenesis-sources.json
    sha256: b0a2faa129666c4362930da858c5a758f2f6adda7cc5c30c0d3bbfbdf326ce42
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_GLUCONEO-PWY-1
  path: data/pathways/gluconeogenesis-i.yaml
  label: gluconeogenesis I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/gluconeogenesis-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_GLUCONEO-PWY-1
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_GLUCONEO-PWY-1
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_GLUCONEO-PWY-1
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_GLUCONEO-PWY-1
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_GLUCONEO-PWY-1
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_GLUCONEO-PWY-1
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8294 passed, 3 skipped, 12 warnings in 3115.10s (0:51:55) ===========
  target_ids:
  - gomodel:YeastPathways_GLUCONEO-PWY-1
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_GLUCONEO-PWY-1
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_GLUCONEO-PWY-1
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: One TPI1 exact protein mapping added;28 existing mapping pairs preserved
    with refreshed original-source locators. All other parsed export rows preserved.
  target_ids:
  - gomodel:YeastPathways_GLUCONEO-PWY-1
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch110/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch110/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 165 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_GLUCONEO-PWY-1
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_GLUCONEO-PWY-1
evidence:
- evidence_id: native
  kind: database
  reference: Exact historical Noctua archive; current complete UniProt entries; Rhea142;
    ChEBI255
  locator: gocam-source-reading-receipt.json; protein-reading-receipt.json; rhea-reading-receipt.json;
    draft-identifier-check.json
  summary: Target-specific imported facts were replayed against the retained Noctua
    archive. The PGI chemical endpoints are explicitly corrected and the missing TPI1
    reaction is added. The 16 reaction representations balance and 70 material coefficients
    match selected Rhea chemistry; SGD joins and source pointers were checked.
  accessed_at: '2026-12-14T03:30:05Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: https://doi.org/10.1128/jb.180.11.2875-2882.1998; https://doi.org/10.1016/0022-2836(85)90107-x
  locator: Target-specific PMID reading receipts and edge-specific assay qualifiers
  summary: MAE1 main text was read and FBP1 evidence remains abstract-only. The CEN.PK
    study measured NADP activity; NAD specificity remains similarity-based, with matrix
    localization and the unmodeled transport interface retained.
  accessed_at: '2026-12-14T03:30:05Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/gluconeogenesis-i.yaml; pages/records/gomodel_YeastPathways_GLUCONEO-PWY-1.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T03:30:05Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 165 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/yeast-gluconeogenesis-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T03:30:05Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: chemistry
  area: graph
  topic: Reaction identity, chemistry and connected pathway
  outcome: supported
  summary: This record contains 16 local reactions and 165 edges, with 70 explicit
    material coefficients and 0 preparation-specific assembly coefficients. Directed
    source roles and the recorded chemical-form or carrier limits are preserved; formal
    balance does not establish measured physiological flux.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_GLUCONEO-PWY-1
- assessment_id: assay-scope
  area: evidence
  topic: Regulation, preparations and source strength
  outcome: supported
  summary: The FBP1 endpoint qualifier preserves the heterologous preparation and
    abstract-only source scope. MAE1 NAD specificity remains similarity-based; the
    inspected primary measured NADP activity. Matrix localization and the unmodeled
    transport interface remain explicit.
  evidence_ids:
  - native
  - primary
  target_ids:
  - gomodel:YeastPathways_GLUCONEO-PWY-1
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_GLUCONEO-PWY-1
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- TPI1 connection is explicit curated pathway/catalytic evidence, without a newly
  inspected purified gluconeogenic assay or independent cellular location.
- MAE1 NAD specificity is similarity-based; the inspected CEN.PK primary study assayed
  NADP activity.
- The mitochondrial MAE1-to-cytosolic PYC interface requires transport not represented
  in this graph.
- FBP1 evidence was inspected at abstract level.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Preserve306 baseline edge
  identities, correcting two neutral PGI chemical endpoints. Add seven TPI1 connections
  and one preparation-qualified Cdc19 activation edge. Encode126 material coefficients
  and two four-copy PFK membership coefficients. Rebind all28 existing protein mappings
  to inspected current originals and add one TPI1 mapping; retain primary, annotation
  and transport limits.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
