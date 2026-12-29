# Microbial nonoxidative pentose-phosphate pathway: I

- Review: 20261214T032947Z-pentose-nonoxidative-i-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T02:36:53Z
- Finished UTC: 2026-12-14T03:29:47Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The50-edge E.coli graph has16 explicit material coefficients, five material handoffs and15 preparation/state qualifiers. A direct TktA Xu5P/E4P link is added; an unsupported native ordering is corrected and rule/similarity evidence is kept distinct.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 138d3e628cc5e6184bebfd46bf18f3c9f293bd09.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:NONOXIPENT-PWY | data/pathways/pentose-phosphate-pathway-non-oxidative-branch-i.yaml | maintained | pentose phosphate pathway (non-oxidative branch) I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:NONOXIPENT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:NONOXIPENT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:NONOXIPENT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:NONOXIPENT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:NONOXIPENT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:NONOXIPENT-PWY | ========== 8294 passed, 3 skipped, 12 warnings in 3115.10s (0:51:55) =========== |
| just lint | passed | True | MetaCyc:NONOXIPENT-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:NONOXIPENT-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:NONOXIPENT-PWY | No exact protein mappings added; all existing parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch109/kgx | passed | True | MetaCyc:NONOXIPENT-PWY | All 50 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:NONOXIPENT-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Directed chemistry and pathway connections

graph: supported. Targets: MetaCyc:NONOXIPENT-PWY.

This record contains 5 local reactions and 50 edges, with 16 explicit material coefficients and 0 preparation-specific assembly coefficients. Directed source roles and the recorded chemical-form or carrier limits are preserved; formal balance does not establish measured physiological flux.

### Assay and protein scope

evidence: supported. Targets: MetaCyc:NONOXIPENT-PWY.

The 15 endpoint qualifiers distinguish purified/recombinant E. coli preparations and condition-dependent metal use. TalA and alternative TktB cofactor assignments remain at rule/similarity strength; a material handoff does not establish cellular flux.

### Native and generated agreement

representation: supported. Targets: MetaCyc:NONOXIPENT-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Selected Rhea142, MetaCyc22.5, ENZYME2026-11-04, UniProt and NCBI source objects for the E. coli branch; baseline-record-reading-receipt.json; native-i-pathway-reading-receipt.json; i-production-checks.json | supports | All baseline records/projections and selected native scientific fields inspected. Directed chemical roles and representative balances checked; historical source gaps and generic compound classes remain explicit. |
| primary | https://doi.org/10.1111/j.1432-1033.1995.0525h.x; Target-specific PMID reading receipts and edge-level assay locators | supports | The selected E. coli primary evidence distinguishes purified or recombinant TktA, TalB, TktB, RpiA and condition-dependent Rpe preparations. TalB/TktB provider extraction and incomplete RpiB/Rpe source access remain explicit; TalA and alternative TktB cofactors retain rule/similarity evidence. |
| projection | data/pathways/pentose-phosphate-pathway-non-oxidative-branch-i.yaml; pages/records/MetaCyc_NONOXIPENT-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 50 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pentose-nonoxidative-i-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Final assessment requires maintained application, generated projection reading, required gates and a passing full suite.
- TalB and TktB methods were inspected through web-provider PDF extraction; original PDFs were unavailable.
- RpiB original full body and2011 Rpe supplementary methods were unavailable.
- TalA activity and TktB alternative cofactors retain rule/similarity evidence; Rpe Fe/Mn use is condition dependent.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Preserve100 baseline edge identities/endpoints and add the primary-supported TktA second-reaction link. Encode36 material coefficients, re-ground ten material handoffs, narrow three PPi-PFK protein predicates and add30 endpoint qualifiers. Correct two source-order/side attributions and retain the unrecovered PWY-8178 body plus historical gene-context limits; exact RXN-21730 original recovered.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T032947Z-pentose-nonoxidative-i-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'Microbial nonoxidative pentose-phosphate pathway: I'
started_at: '2026-12-14T02:36:53Z'
finished_at: '2026-12-14T03:29:47Z'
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
summary: The50-edge E.coli graph has16 explicit material coefficients, five material
  handoffs and15 preparation/state qualifiers. A direct TktA Xu5P/E4P link is added;
  an unsupported native ordering is corrected and rule/similarity evidence is kept
  distinct.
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
  - path: data/pathways/pentose-phosphate-pathway-non-oxidative-branch-i.yaml
    sha256: 191e1f767d01b95172e6452625f3e9bdab46391b9142855f1162134d91aa50bd
    role: target
  - path: research/causal_graphs/2026-12-10/hundred-and-ninth-batch-authority-additions.json
    sha256: dc047923e905a46bb51a53b21e8f695a329806cbcfe0bb8fd81600d497415fc2
    role: context
  - path: research/causal_graphs/2026-12-10/pentose-nonoxidative-i-sources.json
    sha256: 3a06bffbca7c10e701dc6769153757cf38d4a465e207e60394d551954b36caec
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:NONOXIPENT-PWY
  path: data/pathways/pentose-phosphate-pathway-non-oxidative-branch-i.yaml
  label: pentose phosphate pathway (non-oxidative branch) I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pentose-phosphate-pathway-non-oxidative-branch-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:NONOXIPENT-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:NONOXIPENT-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:NONOXIPENT-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:NONOXIPENT-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:NONOXIPENT-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:NONOXIPENT-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8294 passed, 3 skipped, 12 warnings in 3115.10s (0:51:55) ===========
  target_ids:
  - MetaCyc:NONOXIPENT-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:NONOXIPENT-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:NONOXIPENT-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: No exact protein mappings added; all existing parsed export rows preserved.
  target_ids:
  - MetaCyc:NONOXIPENT-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch109/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch109/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 50 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:NONOXIPENT-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:NONOXIPENT-PWY
evidence:
- evidence_id: native
  kind: database
  reference: Selected Rhea142, MetaCyc22.5, ENZYME2026-11-04, UniProt and NCBI source
    objects for the E. coli branch
  locator: baseline-record-reading-receipt.json; native-i-pathway-reading-receipt.json;
    i-production-checks.json
  summary: All baseline records/projections and selected native scientific fields
    inspected. Directed chemical roles and representative balances checked; historical
    source gaps and generic compound classes remain explicit.
  accessed_at: '2026-12-14T03:29:47Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: https://doi.org/10.1111/j.1432-1033.1995.0525h.x
  locator: Target-specific PMID reading receipts and edge-level assay locators
  summary: The selected E. coli primary evidence distinguishes purified or recombinant
    TktA, TalB, TktB, RpiA and condition-dependent Rpe preparations. TalB/TktB provider
    extraction and incomplete RpiB/Rpe source access remain explicit; TalA and alternative
    TktB cofactors retain rule/similarity evidence.
  accessed_at: '2026-12-14T03:29:47Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/pentose-phosphate-pathway-non-oxidative-branch-i.yaml;
    pages/records/MetaCyc_NONOXIPENT-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T03:29:47Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 50 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pentose-nonoxidative-i-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T03:29:47Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: reaction-roles
  area: graph
  topic: Directed chemistry and pathway connections
  outcome: supported
  summary: This record contains 5 local reactions and 50 edges, with 16 explicit material
    coefficients and 0 preparation-specific assembly coefficients. Directed source
    roles and the recorded chemical-form or carrier limits are preserved; formal balance
    does not establish measured physiological flux.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:NONOXIPENT-PWY
- assessment_id: preparation-scope
  area: evidence
  topic: Assay and protein scope
  outcome: supported
  summary: The 15 endpoint qualifiers distinguish purified/recombinant E. coli preparations
    and condition-dependent metal use. TalA and alternative TktB cofactor assignments
    remain at rule/similarity strength; a material handoff does not establish cellular
    flux.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:NONOXIPENT-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:NONOXIPENT-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Final assessment requires maintained application, generated projection reading,
  required gates and a passing full suite.
- TalB and TktB methods were inspected through web-provider PDF extraction; original
  PDFs were unavailable.
- RpiB original full body and2011 Rpe supplementary methods were unavailable.
- TalA activity and TktB alternative cofactors retain rule/similarity evidence; Rpe
  Fe/Mn use is condition dependent.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Preserve100 baseline edge
  identities/endpoints and add the primary-supported TktA second-reaction link. Encode36
  material coefficients, re-ground ten material handoffs, narrow three PPi-PFK protein
  predicates and add30 endpoint qualifiers. Correct two source-order/side attributions
  and retain the unrecovered PWY-8178 body plus historical gene-context limits; exact
  RXN-21730 original recovered.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
