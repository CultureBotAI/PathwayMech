# Microbial carbon assimilation: ethylmalonyl-coa

- Review: 20261214T032917Z-ethylmalonyl-coa-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T02:36:44Z
- Finished UTC: 2026-12-14T03:29:17Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The105-edge ethylmalonyl-CoA pathway now encodes50 material and4 assembly coefficients,22 preparation qualifiers and five narrower gene-product activity predicates. Primary papers support separate Mcl1/Mcl2 reactions, the Mcd ETF experiment and indirect PccR regulation; FAD site annotation is separated from measured occupancy.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 138d3e628cc5e6184bebfd46bf18f3c9f293bd09.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| KEGG:M00373 | data/pathways/ethylmalonyl-coa-pathway.yaml | maintained | Ethylmalonyl pathway |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | KEGG:M00373 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | KEGG:M00373 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | KEGG:M00373 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | KEGG:M00373 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | KEGG:M00373 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | KEGG:M00373 | ========== 8294 passed, 3 skipped, 12 warnings in 3115.10s (0:51:55) =========== |
| just lint | passed | True | KEGG:M00373 | All checks passed. |
| just render-pages | passed | True | KEGG:M00373 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | KEGG:M00373 | No exact protein mappings added; all existing parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch107/kgx | passed | True | KEGG:M00373 | All 105 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | KEGG:M00373 | No whitespace errors. |

## Scientific And Domain Assessments

### Complete pathway roles and coefficients

graph: supported. Targets: KEGG:M00373.

This record contains 14 local reactions and 105 edges, with 50 explicit material coefficients and 4 preparation-specific assembly coefficients. Directed source roles and the recorded chemical-form or carrier limits are preserved; formal balance does not establish measured physiological flux.

### Exact preparation and source scope

evidence: supported. Targets: KEGG:M00373.

The 22 endpoint qualifiers preserve exact assay preparations. Five gene-product activity predicates are narrowed; ETF stoichiometry, Mcl2 assembly, inferred PCC/MCM assemblies and indirect PccR regulation retain their limits.

### Native and generated agreement

representation: supported. Targets: KEGG:M00373.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | KEGG:M00373; exact retained Rhea, MetaCyc and UniProt objects; baseline-record-reading-receipt.json; native-scientific-reading-receipt.json; rhea-directed-material-roles.json; sequence-identity-check.json | supports | Complete selected baselines and generated projections read; native source scientific fields, exact protein identities and directed reaction coefficients inspected. |
| primary | https://doi.org/10.1111/j.1365-2958.2009.06837.x; Target-specific PMID reading receipts and exact edge locators; shared twenty-paper audit distinguishes originals, provider transforms and metadata | supports | The selected ethylmalonyl-CoA evidence distinguishes Mcl1/Mcl2 activities, the Mcd ETF experiment, indirect PccR regulation and annotation-based cofactor assignments. Provider-transformed and metadata-only papers retain their recorded access limits; species-specific assignments remain scoped. |
| projection | data/pathways/ethylmalonyl-coa-pathway.yaml; pages/records/KEGG_M00373.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 105 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ethylmalonyl-coa-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Final scientific assessment requires maintained application, generated projection inspection, required gates and full suite.
- Exact PhaB/crotonase proteins, native ETF stoichiometry and Mcl2 dimer-versus-trimer count remain unresolved.
- PCC/MCM assembly annotations are inferred; PccR direct DNA binding and ligand identity were not established.
- The2008 Ecm and2010 Mcl articles were read through provider transforms; three background papers remain metadata/abstract-only.
- AM1 R/S assay wording disagrees with its figure; no inferred transfer of AM1 protein assignments to R.sphaeroides.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Recheck115 material coefficients and9 assembly counts, encoding54 previously untyped ethylmalonyl roles. Preserve226 edge identities and endpoints; narrow five protein-only catalysis predicates. Add40 experimental construct/state qualifiers and distinguish primary originals, provider transforms and metadata-only references.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T032917Z-ethylmalonyl-coa-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'Microbial carbon assimilation: ethylmalonyl-coa'
started_at: '2026-12-14T02:36:44Z'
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
summary: The105-edge ethylmalonyl-CoA pathway now encodes50 material and4 assembly
  coefficients,22 preparation qualifiers and five narrower gene-product activity predicates.
  Primary papers support separate Mcl1/Mcl2 reactions, the Mcd ETF experiment and
  indirect PccR regulation; FAD site annotation is separated from measured occupancy.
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
  - path: data/pathways/ethylmalonyl-coa-pathway.yaml
    sha256: f7d2b0a682f008a8b47456d5223f97c26b32faecc2328d178b5e74e9e4daf6f4
    role: target
  - path: research/causal_graphs/2026-12-10/ethylmalonyl-coa-sources.json
    sha256: 00a8dd1b17dd7c21ef8862cf7d2740634b4f790eb947188844b749847707ef42
    role: context
  - path: research/causal_graphs/2026-12-10/hundred-and-seventh-batch-authority-additions.json
    sha256: 52739a1c694fdf3e7ae4f1c59c633c48f282988682a9b38f894461c869cfb224
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: KEGG:M00373
  path: data/pathways/ethylmalonyl-coa-pathway.yaml
  label: Ethylmalonyl pathway
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ethylmalonyl-coa-pathway.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - KEGG:M00373
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - KEGG:M00373
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - KEGG:M00373
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - KEGG:M00373
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - KEGG:M00373
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - KEGG:M00373
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8294 passed, 3 skipped, 12 warnings in 3115.10s (0:51:55) ===========
  target_ids:
  - KEGG:M00373
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - KEGG:M00373
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - KEGG:M00373
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: No exact protein mappings added; all existing parsed export rows preserved.
  target_ids:
  - KEGG:M00373
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch107/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch107/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 105 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - KEGG:M00373
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - KEGG:M00373
evidence:
- evidence_id: native
  kind: database
  reference: KEGG:M00373; exact retained Rhea, MetaCyc and UniProt objects
  locator: baseline-record-reading-receipt.json; native-scientific-reading-receipt.json;
    rhea-directed-material-roles.json; sequence-identity-check.json
  summary: Complete selected baselines and generated projections read; native source
    scientific fields, exact protein identities and directed reaction coefficients
    inspected.
  accessed_at: '2026-12-14T03:29:17Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: https://doi.org/10.1111/j.1365-2958.2009.06837.x
  locator: Target-specific PMID reading receipts and exact edge locators; shared twenty-paper
    audit distinguishes originals, provider transforms and metadata
  summary: The selected ethylmalonyl-CoA evidence distinguishes Mcl1/Mcl2 activities,
    the Mcd ETF experiment, indirect PccR regulation and annotation-based cofactor
    assignments. Provider-transformed and metadata-only papers retain their recorded
    access limits; species-specific assignments remain scoped.
  accessed_at: '2026-12-14T03:29:17Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/ethylmalonyl-coa-pathway.yaml; pages/records/KEGG_M00373.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T03:29:17Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 105 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ethylmalonyl-coa-sources.json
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
  summary: This record contains 14 local reactions and 105 edges, with 50 explicit
    material coefficients and 4 preparation-specific assembly coefficients. Directed
    source roles and the recorded chemical-form or carrier limits are preserved; formal
    balance does not establish measured physiological flux.
  evidence_ids:
  - native
  - primary
  target_ids:
  - KEGG:M00373
- assessment_id: preparation-scope
  area: evidence
  topic: Exact preparation and source scope
  outcome: supported
  summary: The 22 endpoint qualifiers preserve exact assay preparations. Five gene-product
    activity predicates are narrowed; ETF stoichiometry, Mcl2 assembly, inferred PCC/MCM
    assemblies and indirect PccR regulation retain their limits.
  evidence_ids:
  - native
  - primary
  target_ids:
  - KEGG:M00373
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - KEGG:M00373
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Final scientific assessment requires maintained application, generated projection
  inspection, required gates and full suite.
- Exact PhaB/crotonase proteins, native ETF stoichiometry and Mcl2 dimer-versus-trimer
  count remain unresolved.
- PCC/MCM assembly annotations are inferred; PccR direct DNA binding and ligand identity
  were not established.
- The2008 Ecm and2010 Mcl articles were read through provider transforms; three background
  papers remain metadata/abstract-only.
- AM1 R/S assay wording disagrees with its figure; no inferred transfer of AM1 protein
  assignments to R.sphaeroides.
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
