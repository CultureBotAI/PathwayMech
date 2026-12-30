# Microbial carbon assimilation: hydroxypropionate-bicycle

- Review: 20261214T032917Z-hydroxypropionate-bicycle-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T02:36:41Z
- Finished UTC: 2026-12-14T03:29:17Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The121-edge first 3-hydroxypropionate cycle preserves65 material and5 assembly coefficients and adds18 preparation qualifiers. Native OK-70-fl, recombinant and J-10-fl inferred proteins remain distinct; first-cycle chemistry is complete with explicit exact-protein gaps.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 138d3e628cc5e6184bebfd46bf18f3c9f293bd09.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| GO:0043427 | data/pathways/carbon-fixation-by-3-hydroxypropionate-cycle.yaml | maintained | carbon fixation by 3-hydroxypropionate cycle |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | GO:0043427 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | GO:0043427 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | GO:0043427 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | GO:0043427 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | GO:0043427 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | GO:0043427 | ========== 8294 passed, 3 skipped, 12 warnings in 3115.10s (0:51:55) =========== |
| just lint | passed | True | GO:0043427 | All checks passed. |
| just render-pages | passed | True | GO:0043427 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | GO:0043427 | No exact protein mappings added; all existing parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch107/kgx | passed | True | GO:0043427 | All 121 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | GO:0043427 | No whitespace errors. |

## Scientific And Domain Assessments

### Complete pathway roles and coefficients

graph: supported. Targets: GO:0043427.

This record contains 15 local reactions and 121 edges, with 65 explicit material coefficients and 5 preparation-specific assembly coefficients. Directed source roles and the recorded chemical-form or carrier limits are preserved; formal balance does not establish measured physiological flux.

### Exact preparation and source scope

evidence: supported. Targets: GO:0043427.

The 18 endpoint qualifiers preserve native OK-70-fl, recombinant and inferred J-10-fl evidence. PCS assembly, exact CT construct identity, physiological SDH quinone and unassigned protein steps retain their stated limits.

### Native and generated agreement

representation: supported. Targets: GO:0043427.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | GO:0043427; exact retained Rhea, MetaCyc and UniProt objects; baseline-record-reading-receipt.json; native-scientific-reading-receipt.json; rhea-directed-material-roles.json; sequence-identity-check.json | supports | Complete selected baselines and generated projections read; native source scientific fields, exact protein identities and directed reaction coefficients inspected. |
| primary | https://pubmed.ncbi.nlm.nih.gov/24206647/; https://pubmed.ncbi.nlm.nih.gov/11821399/; Target-specific PMID reading receipts and exact edge locators; shared twenty-paper audit distinguishes originals, provider transforms and metadata | supports | The selected Chloroflexus primary evidence distinguishes native OK-70-fl preparations, recombinant constructs, assay ions and measured assembly from J-10-fl annotation. PCS and the 2002 Mcl source were inspected as provider transforms, with original and image limits retained. |
| projection | data/pathways/carbon-fixation-by-3-hydroxypropionate-cycle.yaml; pages/records/GO_0043427.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 121 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/hydroxypropionate-bicycle-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Final scientific assessment requires maintained application, generated projection inspection, required gates and full suite.
- Exact fumarase, propionyl-CoA carboxylase, methylmalonyl epimerase/mutase and physiological SDH quinone assignments remain unresolved.
- The2024 CT locus/chain naming conflict needs an exact construct-sequence bridge. PCS oligomer count remains three or four.
- PCS and2002 Mcl sources are provider-transformed text; originals and figure pixels were not recovered.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Recheck115 material coefficients and9 assembly counts, encoding54 previously untyped ethylmalonyl roles. Preserve226 edge identities and endpoints; narrow five protein-only catalysis predicates. Add40 experimental construct/state qualifiers and distinguish primary originals, provider transforms and metadata-only references.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T032917Z-hydroxypropionate-bicycle-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'Microbial carbon assimilation: hydroxypropionate-bicycle'
started_at: '2026-12-14T02:36:41Z'
finished_at: '2026-12-14T03:29:17Z'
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
summary: The121-edge first 3-hydroxypropionate cycle preserves65 material and5 assembly
  coefficients and adds18 preparation qualifiers. Native OK-70-fl, recombinant and
  J-10-fl inferred proteins remain distinct; first-cycle chemistry is complete with
  explicit exact-protein gaps.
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
  - path: data/pathways/carbon-fixation-by-3-hydroxypropionate-cycle.yaml
    sha256: 1868d26115c4fac8d9ca7f93db46546ab77f7574f72030ffd18978fb29604e7d
    role: target
  - path: research/causal_graphs/2026-12-10/hundred-and-seventh-batch-authority-additions.json
    sha256: 52739a1c694fdf3e7ae4f1c59c633c48f282988682a9b38f894461c869cfb224
    role: context
  - path: research/causal_graphs/2026-12-10/hydroxypropionate-bicycle-sources.json
    sha256: aacf1c716a491c5ca9af457af21207d06056286c2debde7025ea4716b8091c97
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: GO:0043427
  path: data/pathways/carbon-fixation-by-3-hydroxypropionate-cycle.yaml
  label: carbon fixation by 3-hydroxypropionate cycle
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carbon-fixation-by-3-hydroxypropionate-cycle.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - GO:0043427
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0043427
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0043427
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0043427
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0043427
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0043427
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8294 passed, 3 skipped, 12 warnings in 3115.10s (0:51:55) ===========
  target_ids:
  - GO:0043427
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - GO:0043427
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - GO:0043427
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: No exact protein mappings added; all existing parsed export rows preserved.
  target_ids:
  - GO:0043427
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch107/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch107/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 121 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - GO:0043427
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - GO:0043427
evidence:
- evidence_id: native
  kind: database
  reference: GO:0043427; exact retained Rhea, MetaCyc and UniProt objects
  locator: baseline-record-reading-receipt.json; native-scientific-reading-receipt.json;
    rhea-directed-material-roles.json; sequence-identity-check.json
  summary: Complete selected baselines and generated projections read; native source
    scientific fields, exact protein identities and directed reaction coefficients
    inspected.
  accessed_at: '2026-12-14T03:29:17Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/24206647/; https://pubmed.ncbi.nlm.nih.gov/11821399/
  locator: Target-specific PMID reading receipts and exact edge locators; shared twenty-paper
    audit distinguishes originals, provider transforms and metadata
  summary: The selected Chloroflexus primary evidence distinguishes native OK-70-fl
    preparations, recombinant constructs, assay ions and measured assembly from J-10-fl
    annotation. PCS and the 2002 Mcl source were inspected as provider transforms,
    with original and image limits retained.
  accessed_at: '2026-12-14T03:29:17Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/carbon-fixation-by-3-hydroxypropionate-cycle.yaml; pages/records/GO_0043427.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T03:29:17Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 121 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/hydroxypropionate-bicycle-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T03:29:17Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: reaction-roles
  area: graph
  topic: Complete pathway roles and coefficients
  outcome: supported
  summary: This record contains 15 local reactions and 121 edges, with 65 explicit
    material coefficients and 5 preparation-specific assembly coefficients. Directed
    source roles and the recorded chemical-form or carrier limits are preserved; formal
    balance does not establish measured physiological flux.
  evidence_ids:
  - native
  - primary
  target_ids:
  - GO:0043427
- assessment_id: preparation-scope
  area: evidence
  topic: Exact preparation and source scope
  outcome: supported
  summary: The 18 endpoint qualifiers preserve native OK-70-fl, recombinant and inferred
    J-10-fl evidence. PCS assembly, exact CT construct identity, physiological SDH
    quinone and unassigned protein steps retain their stated limits.
  evidence_ids:
  - native
  - primary
  target_ids:
  - GO:0043427
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - GO:0043427
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Final scientific assessment requires maintained application, generated projection
  inspection, required gates and full suite.
- Exact fumarase, propionyl-CoA carboxylase, methylmalonyl epimerase/mutase and physiological
  SDH quinone assignments remain unresolved.
- The2024 CT locus/chain naming conflict needs an exact construct-sequence bridge.
  PCS oligomer count remains three or four.
- PCS and2002 Mcl sources are provider-transformed text; originals and figure pixels
  were not recovered.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Recheck115 material coefficients
  and9 assembly counts, encoding54 previously untyped ethylmalonyl roles. Preserve226
  edge identities and endpoints; narrow five protein-only catalysis predicates. Add40
  experimental construct/state qualifiers and distinguish primary originals, provider
  transforms and metadata-only references.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
