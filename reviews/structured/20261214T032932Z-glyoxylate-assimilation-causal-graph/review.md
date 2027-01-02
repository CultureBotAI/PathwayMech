# Microbial carbon assimilation: glyoxylate-assimilation

- Review: 20261214T032932Z-glyoxylate-assimilation-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T02:36:47Z
- Finished UTC: 2026-12-14T03:29:32Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The107-edge glyoxylate cycle has54 material and5 assembly coefficients with23 endpoint qualifiers. Native OK-70-fl preparations, J-10-fl annotations, carrier chemistry and assay-specific inhibition are distinguished; R-isomer non-detection is no longer absolute.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 138d3e628cc5e6184bebfd46bf18f3c9f293bd09.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-5744 | data/pathways/glyoxylate-assimilation.yaml | maintained | glyoxylate assimilation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-5744 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-5744 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-5744 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-5744 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-5744 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-5744 | ========== 8294 passed, 3 skipped, 12 warnings in 3115.10s (0:51:55) =========== |
| just lint | passed | True | MetaCyc:PWY-5744 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-5744 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-5744 | No exact protein mappings added; all existing parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch108/kgx | passed | True | MetaCyc:PWY-5744 | All 107 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-5744 | No whitespace errors. |

## Scientific And Domain Assessments

### Directed chemistry and assembly scope

graph: supported. Targets: MetaCyc:PWY-5744.

This record contains 13 local reactions and 107 edges, with 54 explicit material coefficients and 5 preparation-specific assembly coefficients. Directed source roles and the recorded chemical-form or carrier limits are preserved; formal balance does not establish measured physiological flux.

### Experimental preparations and source scope

evidence: supported. Targets: MetaCyc:PWY-5744.

The 23 endpoint qualifiers preserve native and recombinant preparations, strain boundaries, assay ions and assembly estimates. PCS subunit count, physiological MCR metal, whole-ACC assembly and CT construct identity remain unresolved.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-5744.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Selected Rhea142, MetaCyc22.5 and current UniProt sources; historical MetaCyc27 gaps distinguished; baseline-record-reading-receipt.json; native-scientific-reading-receipt.json; rhea-directed-material-roles.json; sequence-bridge-checks.json; chemical-balance-checks.json | supports | The selected glyoxylate-assimilation baseline and projection were read, with directed material roles, protein identities and carrier chemistry inspected. Exact Chloroflexus strain and construct limitations remain explicit. |
| primary | https://pubmed.ncbi.nlm.nih.gov/36535006/; https://pubmed.ncbi.nlm.nih.gov/19955419/; Target-specific PMID reading receipts, exact edge locators and selected structure/sequence checks | supports | Selected Chloroflexus primary evidence supports the glyoxylate-assimilation chemistry within its recorded source boundaries. Native OK-70-fl preparations, J-10-fl annotations, transformed PCS text, assay-specific inhibition and the unresolved CT construct bridge remain distinguished. |
| projection | data/pathways/glyoxylate-assimilation.yaml; pages/records/MetaCyc_PWY-5744.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 107 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/glyoxylate-assimilation-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Final assessment requires maintained application, generated projection reading, required gates and full suite.
- PCS three-versus-four subunits, physiological MCR metal and whole-ACC assembly remain unresolved.
- The2024 CT locus/chain naming conflict prevents an exact bridge to the individually tested CT constructs.
- PCS primary text is a provider transform; Mch/Meh OK-70-fl preparations are not equated with J-10-fl genome entries.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Recheck102 material coefficients and12 assembly counts, making59 previously untyped glyoxylate roles explicit. Preserve225 edge identities and endpoints; narrow two native transketolase predicates. Add39 construct/state qualifiers, correct absolute R-isomer exclusion and retain four unrecovered Calvin source bodies as explicit provenance gaps.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T032932Z-glyoxylate-assimilation-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'Microbial carbon assimilation: glyoxylate-assimilation'
started_at: '2026-12-14T02:36:47Z'
finished_at: '2026-12-14T03:29:32Z'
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
summary: The107-edge glyoxylate cycle has54 material and5 assembly coefficients with23
  endpoint qualifiers. Native OK-70-fl preparations, J-10-fl annotations, carrier
  chemistry and assay-specific inhibition are distinguished; R-isomer non-detection
  is no longer absolute.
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
  - path: data/pathways/glyoxylate-assimilation.yaml
    sha256: 043fb325e0f5b8b9ed58d99dfca70ff320fb328afb74c98c697343082f0ffe8c
    role: target
  - path: research/causal_graphs/2026-12-10/glyoxylate-assimilation-sources.json
    sha256: 0caab51ebb769c86d84033594db8413b1c8af29cf7c03f185dce2bd10a18a673
    role: context
  - path: research/causal_graphs/2026-12-10/hundred-and-eighth-batch-authority-additions.json
    sha256: e5fc595ffd08ac6ad435b7b541895e328a3c68d37a80909bb3546ac834633a68
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-5744
  path: data/pathways/glyoxylate-assimilation.yaml
  label: glyoxylate assimilation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glyoxylate-assimilation.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-5744
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5744
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5744
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5744
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5744
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5744
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8294 passed, 3 skipped, 12 warnings in 3115.10s (0:51:55) ===========
  target_ids:
  - MetaCyc:PWY-5744
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-5744
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-5744
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: No exact protein mappings added; all existing parsed export rows preserved.
  target_ids:
  - MetaCyc:PWY-5744
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch108/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch108/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 107 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-5744
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-5744
evidence:
- evidence_id: native
  kind: database
  reference: Selected Rhea142, MetaCyc22.5 and current UniProt sources; historical
    MetaCyc27 gaps distinguished
  locator: baseline-record-reading-receipt.json; native-scientific-reading-receipt.json;
    rhea-directed-material-roles.json; sequence-bridge-checks.json; chemical-balance-checks.json
  summary: The selected glyoxylate-assimilation baseline and projection were read,
    with directed material roles, protein identities and carrier chemistry inspected.
    Exact Chloroflexus strain and construct limitations remain explicit.
  accessed_at: '2026-12-14T03:29:32Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/36535006/; https://pubmed.ncbi.nlm.nih.gov/19955419/
  locator: Target-specific PMID reading receipts, exact edge locators and selected
    structure/sequence checks
  summary: Selected Chloroflexus primary evidence supports the glyoxylate-assimilation
    chemistry within its recorded source boundaries. Native OK-70-fl preparations,
    J-10-fl annotations, transformed PCS text, assay-specific inhibition and the unresolved
    CT construct bridge remain distinguished.
  accessed_at: '2026-12-14T03:29:32Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/glyoxylate-assimilation.yaml; pages/records/MetaCyc_PWY-5744.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T03:29:32Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 107 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/glyoxylate-assimilation-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T03:29:32Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: reaction-roles
  area: graph
  topic: Directed chemistry and assembly scope
  outcome: supported
  summary: This record contains 13 local reactions and 107 edges, with 54 explicit
    material coefficients and 5 preparation-specific assembly coefficients. Directed
    source roles and the recorded chemical-form or carrier limits are preserved; formal
    balance does not establish measured physiological flux.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:PWY-5744
- assessment_id: preparation-scope
  area: evidence
  topic: Experimental preparations and source scope
  outcome: supported
  summary: The 23 endpoint qualifiers preserve native and recombinant preparations,
    strain boundaries, assay ions and assembly estimates. PCS subunit count, physiological
    MCR metal, whole-ACC assembly and CT construct identity remain unresolved.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:PWY-5744
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-5744
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Final assessment requires maintained application, generated projection reading,
  required gates and full suite.
- PCS three-versus-four subunits, physiological MCR metal and whole-ACC assembly remain
  unresolved.
- The2024 CT locus/chain naming conflict prevents an exact bridge to the individually
  tested CT constructs.
- PCS primary text is a provider transform; Mch/Meh OK-70-fl preparations are not
  equated with J-10-fl genome entries.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Recheck102 material coefficients
  and12 assembly counts, making59 previously untyped glyoxylate roles explicit. Preserve225
  edge identities and endpoints; narrow two native transketolase predicates. Add39
  construct/state qualifiers, correct absolute R-isomer exclusion and retain four
  unrecovered Calvin source bodies as explicit provenance gaps.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
