# Yeast glycolysis causal graph

- Review: 20261214T033005Z-yeast-glycolysis-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T02:36:58Z
- Finished UTC: 2026-12-14T03:30:05Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The149-edge glycolysis graph corrects the PFK1/PFK2 assembly and PGI chemical identity, specifies56 material coefficients and two four-copy membership coefficients, and adds primary-supported construct-qualified Cdc19 activation without extending it to Pyk2.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 138d3e628cc5e6184bebfd46bf18f3c9f293bd09.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_GLYCOLYSIS | data/pathways/glycolysis-i-from-glucose-6-phosphate.yaml | maintained | glycolysis I (from glucose 6-phosphate) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_GLYCOLYSIS | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_GLYCOLYSIS | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_GLYCOLYSIS | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_GLYCOLYSIS | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_GLYCOLYSIS | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_GLYCOLYSIS | ========== 8294 passed, 3 skipped, 12 warnings in 3115.10s (0:51:55) =========== |
| just lint | passed | True | gomodel:YeastPathways_GLYCOLYSIS | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_GLYCOLYSIS | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_GLYCOLYSIS | One TPI1 exact protein mapping added;28 existing mapping pairs preserved with refreshed original-source locators. All other parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch110/kgx | passed | True | gomodel:YeastPathways_GLYCOLYSIS | All 149 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_GLYCOLYSIS | No whitespace errors. |

## Scientific And Domain Assessments

### Reaction identity, chemistry and connected pathway

graph: supported. Targets: gomodel:YeastPathways_GLYCOLYSIS.

This record contains 14 local reactions and 149 edges, with 56 explicit material coefficients and 2 preparation-specific assembly coefficients. Directed source roles and the recorded chemical-form or carrier limits are preserved; formal balance does not establish measured physiological flux.

### Regulation, preparations and source strength

evidence: supported. Targets: gomodel:YeastPathways_GLYCOLYSIS.

The three endpoint qualifiers preserve recombinant or heterologous preparations and abstract-only limits. Cdc19 activation uses the general FBP chemical class; the corresponding activation is not assigned to Pyk2.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_GLYCOLYSIS.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Exact historical Noctua archive; current complete UniProt entries; CPX-554; Rhea142; ChEBI255; gocam-source-reading-receipt.json; protein-reading-receipt.json; complex-reading-receipt.json; rhea-reading-receipt.json; draft-identifier-check.json | supports | Target-specific imported facts were replayed against the retained Noctua archive. The PGI chemical endpoints are explicitly corrected. The 14 reaction representations balance and 56 material coefficients match selected Rhea chemistry; SGD joins and source pointers were checked. |
| primary | https://doi.org/10.1016/j.molcel.2012.07.013; https://doi.org/10.1128/jb.179.9.2987-2993.1997; https://doi.org/10.1016/0022-2836(85)90107-x; Target-specific PMID reading receipts and edge-specific assay qualifiers | supports | Cdc19 main text was read; Pyk2 and FBP1 evidence remains abstract-only. His-tagged Cdc19, multicopy PYK2 and heterologous FBP1 preparations retain their assay and construct scope. |
| projection | data/pathways/glycolysis-i-from-glucose-6-phosphate.yaml; pages/records/gomodel_YeastPathways_GLYCOLYSIS.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 149 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/yeast-glycolysis-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Cdc19 supplementary methods and Pyk2 full scanned article were unavailable; activity-vector strain, tag terminus and supplemental assay conditions are unresolved.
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
review_id: 20261214T033005Z-yeast-glycolysis-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Yeast glycolysis causal graph
started_at: '2026-12-14T02:36:58Z'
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
summary: The149-edge glycolysis graph corrects the PFK1/PFK2 assembly and PGI chemical
  identity, specifies56 material coefficients and two four-copy membership coefficients,
  and adds primary-supported construct-qualified Cdc19 activation without extending
  it to Pyk2.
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
  - path: data/pathways/glycolysis-i-from-glucose-6-phosphate.yaml
    sha256: c06a720fc73d811919dd1cdcbf2a06f83e93ef0326c023e9d28ad243c0b9f2c5
    role: target
  - path: research/causal_graphs/2026-12-10/hundred-and-tenth-batch-authority-additions.json
    sha256: 1b93d7778e431c86618a85186e427d0d70ca9bd03694e42402d543a8e856708d
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-glycolysis-sources.json
    sha256: 0a95786645ee8ec193460f583155fbd3a1cca998cadf89c570efc3dd6ddfe977
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_GLYCOLYSIS
  path: data/pathways/glycolysis-i-from-glucose-6-phosphate.yaml
  label: glycolysis I (from glucose 6-phosphate)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glycolysis-i-from-glucose-6-phosphate.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_GLYCOLYSIS
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_GLYCOLYSIS
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_GLYCOLYSIS
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_GLYCOLYSIS
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_GLYCOLYSIS
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_GLYCOLYSIS
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8294 passed, 3 skipped, 12 warnings in 3115.10s (0:51:55) ===========
  target_ids:
  - gomodel:YeastPathways_GLYCOLYSIS
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_GLYCOLYSIS
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_GLYCOLYSIS
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: One TPI1 exact protein mapping added;28 existing mapping pairs preserved
    with refreshed original-source locators. All other parsed export rows preserved.
  target_ids:
  - gomodel:YeastPathways_GLYCOLYSIS
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch110/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch110/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 149 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_GLYCOLYSIS
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_GLYCOLYSIS
evidence:
- evidence_id: native
  kind: database
  reference: Exact historical Noctua archive; current complete UniProt entries; CPX-554;
    Rhea142; ChEBI255
  locator: gocam-source-reading-receipt.json; protein-reading-receipt.json; complex-reading-receipt.json;
    rhea-reading-receipt.json; draft-identifier-check.json
  summary: Target-specific imported facts were replayed against the retained Noctua
    archive. The PGI chemical endpoints are explicitly corrected. The 14 reaction
    representations balance and 56 material coefficients match selected Rhea chemistry;
    SGD joins and source pointers were checked.
  accessed_at: '2026-12-14T03:30:05Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: https://doi.org/10.1016/j.molcel.2012.07.013; https://doi.org/10.1128/jb.179.9.2987-2993.1997;
    https://doi.org/10.1016/0022-2836(85)90107-x
  locator: Target-specific PMID reading receipts and edge-specific assay qualifiers
  summary: Cdc19 main text was read; Pyk2 and FBP1 evidence remains abstract-only.
    His-tagged Cdc19, multicopy PYK2 and heterologous FBP1 preparations retain their
    assay and construct scope.
  accessed_at: '2026-12-14T03:30:05Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/glycolysis-i-from-glucose-6-phosphate.yaml; pages/records/gomodel_YeastPathways_GLYCOLYSIS.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T03:30:05Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 149 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/yeast-glycolysis-sources.json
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
  summary: This record contains 14 local reactions and 149 edges, with 56 explicit
    material coefficients and 2 preparation-specific assembly coefficients. Directed
    source roles and the recorded chemical-form or carrier limits are preserved; formal
    balance does not establish measured physiological flux.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_GLYCOLYSIS
- assessment_id: assay-scope
  area: evidence
  topic: Regulation, preparations and source strength
  outcome: supported
  summary: The three endpoint qualifiers preserve recombinant or heterologous preparations
    and abstract-only limits. Cdc19 activation uses the general FBP chemical class;
    the corresponding activation is not assigned to Pyk2.
  evidence_ids:
  - native
  - primary
  target_ids:
  - gomodel:YeastPathways_GLYCOLYSIS
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_GLYCOLYSIS
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Cdc19 supplementary methods and Pyk2 full scanned article were unavailable; activity-vector
  strain, tag terminus and supplemental assay conditions are unresolved.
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
