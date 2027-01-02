# Yeast riboneogenesis causal graph

- Review: 20261214T094317Z-riboneogenesis-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T09:02:08Z
- Finished UTC: 2026-12-14T09:43:17Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The57-edge yeast riboneogenesis graph separates purified His-tagged Shb17 catalysis from its native gene product and inactive H13A structure, repairs exact PathBank control locators and scopes full primary RPE1/RKI1 evidence to CEN.PK extract assays in the opposite direction.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 53edfb1c9f9fc309c4b36aa2074c99006ffcd607.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| PathBank:SMP0002406 | data/pathways/riboneogenesis.yaml | maintained | Riboneogenesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | PathBank:SMP0002406 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | PathBank:SMP0002406 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | PathBank:SMP0002406 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | PathBank:SMP0002406 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | PathBank:SMP0002406 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | PathBank:SMP0002406 | ========== 8294 passed, 3 skipped, 12 warnings in 2434.49s (0:40:34) =========== |
| just lint | passed | True | PathBank:SMP0002406 | All checks passed. |
| just render-pages | passed | True | PathBank:SMP0002406 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | PathBank:SMP0002406 | Seven exact protein mapping pairs preserved; one old batch pointer refreshed to its complete original entry. All other parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch111/kgx | passed | True | PathBank:SMP0002406 | All 57 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | PathBank:SMP0002406 | No whitespace errors. |

## Scientific And Domain Assessments

### Chemical identity, direction and pathway scope

graph: supported. Targets: PathBank:SMP0002406.

This record contains 6 local reaction nodes and 57 edges, with 19 explicit material-role coefficients. Exact directed source roles and the recorded chemical-form, carrier and interface limits remain scoped; local node counts do not establish complete physiological flux.

### Source strength, assemblies and experimental preparations

evidence: supported. Targets: PathBank:SMP0002406.

Purified His-tagged Shb17 catalysis is distinguished from the native gene product and inactive H13A structure. CEN.PK RPE1/RKI1 extract assays support function in the opposite direction; Tkl2/Rpe1 annotation limits and unresolved Shb17 expression details remain explicit.

### Native and generated agreement

representation: supported. Targets: PathBank:SMP0002406.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Target-specific source objects and exact provenance in research/causal_graphs/2026-12-10/riboneogenesis-yeast-sources.json; selected identifier authority objects; native-reading-receipt.json; protein-reading-receipt.json; additional-reading-receipt.json; draft-identifier-check.json | supports | The selected yeast pathway, protein and PathBank control assertions were inspected, with exact locators repaired. Material roles and source versions retain their scope; the Shb17 catalytic addition preserves the distinction between tested preparation and native gene product. |
| primary | https://doi.org/10.1016/j.cell.2011.05.022; https://doi.org/10.1007/s002940050149; primary-reading-progress.json; additional-reading-receipt.json; exact edge source locators | supports | Riboneogenesis main text and full six-page RPE1/RKI1 publisher PDF read. Shb17 tag, inactive H13A structure, CEN.PK extract assays and opposite assay direction remain explicit. |
| projection | data/pathways/riboneogenesis.yaml; pages/records/PathBank_SMP0002406.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 57 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/riboneogenesis-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The riboneogenesis supplement was not inspected; the active Shb17 vector and expression strain remain unresolved.
- RPE1/RKI1 extract assays support gene function rather than directly measuring the selected reverse flux.
- Tkl2 reaction/cofactor and Rpe1 metal annotations retain similarity evidence; no mixed Tkl1/Tkl2 complex or required Shb17 magnesium is inferred.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Preserve all122 baseline edges and add one preparation-qualified Shb17 catalysis edge. Make all35 material coefficients and RbsA single-chain membership explicit. Remove113 unsupported database assay-strain assignments. Rebind selected original evidence, preserve snapshot conflicts, replace support from two unavailable frames, and scope full primary yeast assays to their actual direction and strains.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T094317Z-riboneogenesis-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Yeast riboneogenesis causal graph
started_at: '2026-12-14T09:02:08Z'
finished_at: '2026-12-14T09:43:17Z'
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
summary: The57-edge yeast riboneogenesis graph separates purified His-tagged Shb17
  catalysis from its native gene product and inactive H13A structure, repairs exact
  PathBank control locators and scopes full primary RPE1/RKI1 evidence to CEN.PK extract
  assays in the opposite direction.
source:
  git_revision: 53edfb1c9f9fc309c4b36aa2074c99006ffcd607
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
  - path: data/pathways/riboneogenesis.yaml
    sha256: 8bb92c56e487da3e0cb5fbcc529cffb430d2e464935d71de10004daab01475bd
    role: target
  - path: research/causal_graphs/2026-12-10/hundred-and-eleventh-batch-authority-additions.json
    sha256: e933194071063c41e46c17ad423cd5255e20e4587d1ebbaad5f38f67655f5d7d
    role: context
  - path: research/causal_graphs/2026-12-10/riboneogenesis-yeast-sources.json
    sha256: 1b64808f0b2858ac1142a6543a110652e772ecccf2e12a64e4c04ae6a1bc2baa
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: PathBank:SMP0002406
  path: data/pathways/riboneogenesis.yaml
  label: Riboneogenesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/riboneogenesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - PathBank:SMP0002406
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002406
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002406
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002406
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002406
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002406
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8294 passed, 3 skipped, 12 warnings in 2434.49s (0:40:34) ===========
  target_ids:
  - PathBank:SMP0002406
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - PathBank:SMP0002406
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - PathBank:SMP0002406
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Seven exact protein mapping pairs preserved; one old batch pointer refreshed
    to its complete original entry. All other parsed export rows preserved.
  target_ids:
  - PathBank:SMP0002406
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch111/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch111/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 57 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - PathBank:SMP0002406
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - PathBank:SMP0002406
evidence:
- evidence_id: native
  kind: database
  reference: Target-specific source objects and exact provenance in research/causal_graphs/2026-12-10/riboneogenesis-yeast-sources.json;
    selected identifier authority objects
  locator: native-reading-receipt.json; protein-reading-receipt.json; additional-reading-receipt.json;
    draft-identifier-check.json
  summary: The selected yeast pathway, protein and PathBank control assertions were
    inspected, with exact locators repaired. Material roles and source versions retain
    their scope; the Shb17 catalytic addition preserves the distinction between tested
    preparation and native gene product.
  accessed_at: '2026-12-14T09:43:17Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: https://doi.org/10.1016/j.cell.2011.05.022; https://doi.org/10.1007/s002940050149
  locator: primary-reading-progress.json; additional-reading-receipt.json; exact edge
    source locators
  summary: Riboneogenesis main text and full six-page RPE1/RKI1 publisher PDF read.
    Shb17 tag, inactive H13A structure, CEN.PK extract assays and opposite assay direction
    remain explicit.
  accessed_at: '2026-12-14T09:43:17Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/riboneogenesis.yaml; pages/records/PathBank_SMP0002406.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T09:43:17Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 57 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/riboneogenesis-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T09:43:17Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: chemistry
  area: graph
  topic: Chemical identity, direction and pathway scope
  outcome: supported
  summary: This record contains 6 local reaction nodes and 57 edges, with 19 explicit
    material-role coefficients. Exact directed source roles and the recorded chemical-form,
    carrier and interface limits remain scoped; local node counts do not establish
    complete physiological flux.
  evidence_ids:
  - native
  target_ids:
  - PathBank:SMP0002406
- assessment_id: assay-scope
  area: evidence
  topic: Source strength, assemblies and experimental preparations
  outcome: supported
  summary: Purified His-tagged Shb17 catalysis is distinguished from the native gene
    product and inactive H13A structure. CEN.PK RPE1/RKI1 extract assays support function
    in the opposite direction; Tkl2/Rpe1 annotation limits and unresolved Shb17 expression
    details remain explicit.
  evidence_ids:
  - native
  - primary
  target_ids:
  - PathBank:SMP0002406
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - PathBank:SMP0002406
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The riboneogenesis supplement was not inspected; the active Shb17 vector and expression
  strain remain unresolved.
- RPE1/RKI1 extract assays support gene function rather than directly measuring the
  selected reverse flux.
- Tkl2 reaction/cofactor and Rpe1 metal annotations retain similarity evidence; no
  mixed Tkl1/Tkl2 complex or required Shb17 magnesium is inferred.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Preserve all122 baseline
  edges and add one preparation-qualified Shb17 catalysis edge. Make all35 material
  coefficients and RbsA single-chain membership explicit. Remove113 unsupported database
  assay-strain assignments. Rebind selected original evidence, preserve snapshot conflicts,
  replace support from two unavailable frames, and scope full primary yeast assays
  to their actual direction and strains.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
