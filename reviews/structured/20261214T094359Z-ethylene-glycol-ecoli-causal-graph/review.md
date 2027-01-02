# Bacterial ethylene-glycol degradation causal graph

- Review: 20261214T094359Z-ethylene-glycol-ecoli-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T09:02:25Z
- Finished UTC: 2026-12-14T09:43:59Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The82-edge ethylene-glycol graph preserves the two-event core with eleven explicit material coefficients, source-bound regulatory evidence and31 pair-wide protein qualifiers. Reporter/extract assays, engineered strains, historical residue numbering and downstream organism scope remain distinct.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 53edfb1c9f9fc309c4b36aa2074c99006ffcd607.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY0-1280 | data/pathways/ethylene-glycol-degradation.yaml | maintained | ethylene glycol degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY0-1280 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY0-1280 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY0-1280 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY0-1280 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY0-1280 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY0-1280 | ========== 8294 passed, 3 skipped, 12 warnings in 2434.49s (0:40:34) =========== |
| just lint | passed | True | MetaCyc:PWY0-1280 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY0-1280 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY0-1280 | All 24 exact protein mapping pairs and their locators preserved; all other parsed export rows unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch114/kgx | passed | True | MetaCyc:PWY0-1280 | All 82 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY0-1280 | No whitespace errors. |

## Scientific And Domain Assessments

### Exact chemistry, direction and source boundaries

graph: supported. Targets: MetaCyc:PWY0-1280.

This record contains 8 local reaction nodes and 82 edges, with 11 explicit material-role coefficients. Exact directed source roles and the recorded chemical-form, carrier and interface limits remain scoped; local node counts do not establish complete physiological flux.

### Experimental preparations and regulatory interpretation

evidence: supported. Targets: MetaCyc:PWY0-1280.

The 21 endpoint qualifiers preserve historical E15-derived, recombinant, reporter and engineered-strain evidence. The two-reaction core retains 11 material coefficients; kinetic-unit and FucO numbering discrepancies remain explicit. Downstream chemical compatibility does not establish coupled flux.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY0-1280.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Target-specific source objects and exact provenance in research/causal_graphs/2026-12-10/ethylene-glycol-ecoli-sources.json; selected identifier authority objects; native-reading-receipt.json; protein-reading-receipt.json; protein-identity-replay.json; pathbank-reading-receipt.json; chemical-reading-receipt.json; downstream-reading-receipt.json; draft-identifier-check.json; locator-replay.json | supports | The selected ethylene-glycol chemical roles, protein identities, regulatory objects and downstream boundaries were inspected. The two-reaction core and source-specific reference numbering are preserved; unrelated organism interfaces retain their taxon scope. |
| primary | PMID6336729,16731973,31850327,15995211,18218709,17173928,35682733,36002154,12003946,24699140,9202484,3275622,33482812 and explicitly limited abstracts; primary-reading-progress.json; ethylene-glycol-abstract-reading-receipt.json; exact ethylene-glycol edge-level assay locators | supports | Target-specific primary receipts distinguish the historical E15-derived strains, recombinant proteins, reporters and engineered strains. Original page scans, derived 1997 text and abstract-only access retain their recorded limits, including missing figure pixels and unavailable detailed bodies. |
| projection | data/pathways/ethylene-glycol-degradation.yaml; pages/records/MetaCyc_PWY0-1280.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 82 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ethylene-glycol-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Historical E15-derived EG3, recombinant preparations and modern engineered strains are not ordinary wild-type MG1655 sole-carbon growth.
- The 1997 primary is retained as derived exact web text without figure pixels; the 1988 source is a manifest of original page scans, not a PDF.
- The 2019 kinetic-unit inconsistency and historical/current FucO numbering remain unresolved. Exact full construct identity is not assumed.
- Two downstream links rely on separately inspected pathway input boundaries, including a Paracoccus pathway; chemical compatibility is not observed coupled flux.
- Four unused historical native objects remain unrecovered. The 1987 detailed excerpt and two2024 full bodies remain unavailable; selected abstracts do not verify their former detailed narrative claims.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Preserve all 193 baseline edge identities and endpoints. Add eleven exact ethylene-glycol material coefficients, remove an unsupported NsrR assay-strain assignment, and rebind selected sources with explicit primary-article, abstract and native-version scope. Correct reporter versus extract-activity interpretation, retain quantitative TdcC assay conflicts, and distinguish source-defined downstream chemical compatibility from measured coupled flux.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T094359Z-ethylene-glycol-ecoli-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Bacterial ethylene-glycol degradation causal graph
started_at: '2026-12-14T09:02:25Z'
finished_at: '2026-12-14T09:43:59Z'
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
summary: The82-edge ethylene-glycol graph preserves the two-event core with eleven
  explicit material coefficients, source-bound regulatory evidence and31 pair-wide
  protein qualifiers. Reporter/extract assays, engineered strains, historical residue
  numbering and downstream organism scope remain distinct.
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
  - path: data/pathways/ethylene-glycol-degradation.yaml
    sha256: 2769f83b1f43da846c145a56e35a7027ab9eb21a7313994002456df7bb068172
    role: target
  - path: research/causal_graphs/2026-12-10/ethylene-glycol-ecoli-sources.json
    sha256: 2204d88eddfb3a1f1029a0dd0d3f51f106524b15b207a1c83b1c1a0255086614
    role: context
  - path: research/causal_graphs/2026-12-10/hundred-and-fourteenth-batch-authority-additions.json
    sha256: 82ff4a5e816bbe1f0f77a93bccd6049829231cfc0c5a5b14013a36808f2a425d
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY0-1280
  path: data/pathways/ethylene-glycol-degradation.yaml
  label: ethylene glycol degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ethylene-glycol-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY0-1280
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1280
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1280
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1280
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1280
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1280
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8294 passed, 3 skipped, 12 warnings in 2434.49s (0:40:34) ===========
  target_ids:
  - MetaCyc:PWY0-1280
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY0-1280
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY0-1280
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All 24 exact protein mapping pairs and their locators preserved; all other
    parsed export rows unchanged.
  target_ids:
  - MetaCyc:PWY0-1280
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch114/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch114/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 82 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY0-1280
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY0-1280
evidence:
- evidence_id: native
  kind: database
  reference: Target-specific source objects and exact provenance in research/causal_graphs/2026-12-10/ethylene-glycol-ecoli-sources.json;
    selected identifier authority objects
  locator: native-reading-receipt.json; protein-reading-receipt.json; protein-identity-replay.json;
    pathbank-reading-receipt.json; chemical-reading-receipt.json; downstream-reading-receipt.json;
    draft-identifier-check.json; locator-replay.json
  summary: The selected ethylene-glycol chemical roles, protein identities, regulatory
    objects and downstream boundaries were inspected. The two-reaction core and source-specific
    reference numbering are preserved; unrelated organism interfaces retain their
    taxon scope.
  accessed_at: '2026-12-14T09:43:59Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID6336729,16731973,31850327,15995211,18218709,17173928,35682733,36002154,12003946,24699140,9202484,3275622,33482812
    and explicitly limited abstracts
  locator: primary-reading-progress.json; ethylene-glycol-abstract-reading-receipt.json;
    exact ethylene-glycol edge-level assay locators
  summary: Target-specific primary receipts distinguish the historical E15-derived
    strains, recombinant proteins, reporters and engineered strains. Original page
    scans, derived 1997 text and abstract-only access retain their recorded limits,
    including missing figure pixels and unavailable detailed bodies.
  accessed_at: '2026-12-14T09:43:59Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/ethylene-glycol-degradation.yaml; pages/records/MetaCyc_PWY0-1280.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T09:43:59Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 82 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ethylene-glycol-ecoli-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T09:43:59Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: chemistry
  area: graph
  topic: Exact chemistry, direction and source boundaries
  outcome: supported
  summary: This record contains 8 local reaction nodes and 82 edges, with 11 explicit
    material-role coefficients. Exact directed source roles and the recorded chemical-form,
    carrier and interface limits remain scoped; local node counts do not establish
    complete physiological flux.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY0-1280
- assessment_id: scope
  area: evidence
  topic: Experimental preparations and regulatory interpretation
  outcome: supported
  summary: The 21 endpoint qualifiers preserve historical E15-derived, recombinant,
    reporter and engineered-strain evidence. The two-reaction core retains 11 material
    coefficients; kinetic-unit and FucO numbering discrepancies remain explicit. Downstream
    chemical compatibility does not establish coupled flux.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:PWY0-1280
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY0-1280
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Historical E15-derived EG3, recombinant preparations and modern engineered strains
  are not ordinary wild-type MG1655 sole-carbon growth.
- The 1997 primary is retained as derived exact web text without figure pixels; the
  1988 source is a manifest of original page scans, not a PDF.
- The 2019 kinetic-unit inconsistency and historical/current FucO numbering remain
  unresolved. Exact full construct identity is not assumed.
- Two downstream links rely on separately inspected pathway input boundaries, including
  a Paracoccus pathway; chemical compatibility is not observed coupled flux.
- Four unused historical native objects remain unrecovered. The 1987 detailed excerpt
  and two2024 full bodies remain unavailable; selected abstracts do not verify their
  former detailed narrative claims.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Preserve all 193 baseline
  edge identities and endpoints. Add eleven exact ethylene-glycol material coefficients,
  remove an unsupported NsrR assay-strain assignment, and rebind selected sources
  with explicit primary-article, abstract and native-version scope. Correct reporter
  versus extract-activity interpretation, retain quantitative TdcC assay conflicts,
  and distinguish source-defined downstream chemical compatibility from measured coupled
  flux.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
