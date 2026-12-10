# Violacein: balanced terminal chemistry with locus and construct scope

- Review: 20261210T122028Z-violacein-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T11:40:37Z
- Finished UTC: 2026-12-10T12:20:28Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The refined JCM1249 AB032799.1 graph adds two balanced Rhea reactions, fifteen material edges, a precursor handoff and membership. VioC enables a net reaction containing spontaneous chemistry; VioD evidence remains mixture based.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base beb8ed6432ecfbc931b13b23f33b9642799c037d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MIBiG:BGC0000829 | data/pathways/chromobacterium-violaceum-violacein-biosynthetic-gene-cluster.yaml | maintained | Chromobacterium violaceum violacein biosynthetic gene cluster |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MIBiG:BGC0000829 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MIBiG:BGC0000829 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MIBiG:BGC0000829 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MIBiG:BGC0000829 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MIBiG:BGC0000829 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MIBiG:BGC0000829 | ========== 8252 passed, 3 skipped, 12 warnings in 2644.80s (0:44:04) =========== |
| just lint | passed | True | MIBiG:BGC0000829 | All checks passed. |
| just render-pages | passed | True | MIBiG:BGC0000829 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MIBiG:BGC0000829 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch3/kgx | passed | True | MIBiG:BGC0000829 | All 24 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MIBiG:BGC0000829 | No whitespace errors. |

## Scientific And Domain Assessments

### Experimental locus lineage

identity: supported. Targets: MIBiG:BGC0000829.

AB-derived protein identities and the active/retired MIBiG lineage are explicitly separated. The complete sequence comparisons support the limited identities asserted.

### Reaction equations and handoff

graph: supported. Targets: MIBiG:BGC0000829.

All fifteen material coefficients independently balance and the two reactions share the identical protoviolaceinate anion. Canonical labels agree with the verified Rhea authority.

### Measured and proposed terminal chemistry

evidence: supported. Targets: MIBiG:BGC0000829.

Mixture-based VioD contribution and construct-qualified VioC-enabled product formation remain distinct from isolated elementary catalysis. The proposed final intermediate is not an observed node.

### Remaining pathway and construct coverage

graph: unknown. Targets: MIBiG:BGC0000829.

Upstream elementary steps, the deoxy branch and exact VioC expression-host/tag/termini details remain unresolved in the inspected sources.

### Native and generated agreement

representation: supported. Targets: MIBiG:BGC0000829.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| primary | PMID:17925955; DOI:10.1039/b705358d; Original repository PDF, all three article pages; original Fig1/2 and Schemes1/2 visually checked; SHA256 1cd331f218cedb73bbb1a82c2f9c6901720735434b971c29c959474c5836f3a070 | supports | Isolated acid precursors, VioABE versus VioABED products and a Ni-NTA-purified VioC preparation support the terminal branch. Proposed violaceinic acid was not isolated. The supplement was unavailable. |
| chemistry | RHEA:49124; RHEA:49728; CHEBI:90907; CHEBI:90898; Complete Rhea142 RDF families and side/participant/compound closure; independent ChEBI255 chemistry; fifteen atom/charge-balanced material edges | supports | Forward49125 hydroxylates protodeoxyviolaceinate; forward49729 is the balanced net conversion to violacein. The latter family records multiple transformations and is not assigned whole-reaction VioC catalysis. |
| identity | MIBiG:BGC0000829; MIBiG:BGC0000828; GenBank:AB032799.1; GenBank:AF172851.1; Complete active entry5 and retired entry from official MIBiG4 archive; original nucleotide/protein XMLs and reproduced full-translation comparisons | supports | Active0829 uses AF172851.1, while the experimentally cloned JCM1249 locus is AB032799.1. Exact AB-derived VioE comparison is retained without equating all AF proteins or claiming absence of function. |
| projection | data/pathways/chromobacterium-violaceum-violacein-biosynthetic-gene-cluster.yaml; pages/records/MIBiG_BGC0000829.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 24 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/violacein-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Upstream elementary transformations and the deoxyviolacein branch are not added.
- Violaceinic acid remains proposed and unisolated in the inspected primary study; no observed intermediate node is asserted.
- VioD contribution is mixture-based; no isolated-enzyme kinetic claim is made.
- The supplement was inaccessible (404/403); expression host, tag identity and termini are not independently verified.
- Rhea balances ionic states and coefficients; these are not all directly quantified in the paper.
- Active and retired MIBiG source quality flags remain unchanged.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- The preceding full run failed two tests: construct-specific display nodes were omitted from a graph-test expectation, and ten source-mapping paths were stale. The expectation was corrected without weakening base-node coverage, SSSOM was regenerated, and all 85 focused tests passed. The complete combined suite recorded here subsequently passed.
- Shared authority inputs changed by exactly three independently verified Rhea additions for batch 4. Existing authority objects and all batch 3 native records remained unchanged; the source context was re-inspected and assessed before this review.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T122028Z-violacein-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'Violacein: balanced terminal chemistry with locus and construct scope'
started_at: '2026-12-10T11:40:37Z'
finished_at: '2026-12-10T12:20:28Z'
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
summary: The refined JCM1249 AB032799.1 graph adds two balanced Rhea reactions, fifteen
  material edges, a precursor handoff and membership. VioC enables a net reaction
  containing spontaneous chemistry; VioD evidence remains mixture based.
source:
  git_revision: beb8ed6432ecfbc931b13b23f33b9642799c037d
  state: working_tree
  inputs:
  - path: data/identifier_authorities/ontology.json
    sha256: a727033eb385343e6ae65719ac60e02ac16e79b03674d43f8cfc29cbfb3a9a95
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: b6e88c50294e15419959d3399b682987c20c3e57a6a9f30e6fe43729264614da
    role: context
  - path: data/pathways/chromobacterium-violaceum-violacein-biosynthetic-gene-cluster.yaml
    sha256: eda6f7e927e4a0536ba1156e900b73b35a96da33e1095715f0bf84e8721bdc3c
    role: target
  - path: research/causal_graphs/2026-12-10/violacein-sources.json
    sha256: 5eb0fdd499060fbf60283d2503d92a01eedd015c903ac098c3d1cde777908161
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 0763413b2174e746c8a06800e20853f79502fc03ed61ace403696fc4f396ea75
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MIBiG:BGC0000829
  path: data/pathways/chromobacterium-violaceum-violacein-biosynthetic-gene-cluster.yaml
  label: Chromobacterium violaceum violacein biosynthetic gene cluster
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/chromobacterium-violaceum-violacein-biosynthetic-gene-cluster.yaml
    role: maintained scientific pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MIBiG:BGC0000829
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MIBiG:BGC0000829
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MIBiG:BGC0000829
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MIBiG:BGC0000829
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MIBiG:BGC0000829
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MIBiG:BGC0000829
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2644.80s (0:44:04) ===========
  target_ids:
  - MIBiG:BGC0000829
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MIBiG:BGC0000829
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MIBiG:BGC0000829
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MIBiG:BGC0000829
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch3/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch3/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 24 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MIBiG:BGC0000829
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MIBiG:BGC0000829
evidence:
- evidence_id: primary
  kind: primary_source
  reference: PMID:17925955; DOI:10.1039/b705358d
  locator: Original repository PDF, all three article pages; original Fig1/2 and Schemes1/2
    visually checked; SHA256 1cd331f218cedb73bbb1a82c2f9c6901720735434b971c29c959474c5836f3a070
  summary: Isolated acid precursors, VioABE versus VioABED products and a Ni-NTA-purified
    VioC preparation support the terminal branch. Proposed violaceinic acid was not
    isolated. The supplement was unavailable.
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
- evidence_id: chemistry
  kind: database
  reference: RHEA:49124; RHEA:49728; CHEBI:90907; CHEBI:90898
  locator: Complete Rhea142 RDF families and side/participant/compound closure; independent
    ChEBI255 chemistry; fifteen atom/charge-balanced material edges
  summary: Forward49125 hydroxylates protodeoxyviolaceinate; forward49729 is the balanced
    net conversion to violacein. The latter family records multiple transformations
    and is not assigned whole-reaction VioC catalysis.
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MIBiG:BGC0000829; MIBiG:BGC0000828; GenBank:AB032799.1; GenBank:AF172851.1
  locator: Complete active entry5 and retired entry from official MIBiG4 archive;
    original nucleotide/protein XMLs and reproduced full-translation comparisons
  summary: Active0829 uses AF172851.1, while the experimentally cloned JCM1249 locus
    is AB032799.1. Exact AB-derived VioE comparison is retained without equating all
    AF proteins or claiming absence of function.
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/chromobacterium-violaceum-violacein-biosynthetic-gene-cluster.yaml;
    pages/records/MIBiG_BGC0000829.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 24 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/violacein-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Experimental locus lineage
  summary: AB-derived protein identities and the active/retired MIBiG lineage are
    explicitly separated. The complete sequence comparisons support the limited identities
    asserted.
  evidence_ids:
  - identity
  outcome: supported
  target_ids:
  - MIBiG:BGC0000829
- assessment_id: material
  area: graph
  topic: Reaction equations and handoff
  summary: All fifteen material coefficients independently balance and the two reactions
    share the identical protoviolaceinate anion. Canonical labels agree with the verified
    Rhea authority.
  evidence_ids:
  - chemistry
  outcome: supported
  target_ids:
  - MIBiG:BGC0000829
- assessment_id: causality
  area: evidence
  topic: Measured and proposed terminal chemistry
  summary: Mixture-based VioD contribution and construct-qualified VioC-enabled product
    formation remain distinct from isolated elementary catalysis. The proposed final
    intermediate is not an observed node.
  evidence_ids:
  - primary
  - chemistry
  outcome: supported
  target_ids:
  - MIBiG:BGC0000829
- assessment_id: coverage
  area: graph
  topic: Remaining pathway and construct coverage
  summary: Upstream elementary steps, the deoxy branch and exact VioC expression-host/tag/termini
    details remain unresolved in the inspected sources.
  evidence_ids:
  - primary
  - identity
  outcome: unknown
  target_ids:
  - MIBiG:BGC0000829
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MIBiG:BGC0000829
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Upstream elementary transformations and the deoxyviolacein branch are not added.
- Violaceinic acid remains proposed and unisolated in the inspected primary study;
  no observed intermediate node is asserted.
- VioD contribution is mixture-based; no isolated-enzyme kinetic claim is made.
- The supplement was inaccessible (404/403); expression host, tag identity and termini
  are not independently verified.
- Rhea balances ionic states and coefficients; these are not all directly quantified
  in the paper.
- Active and retired MIBiG source quality flags remain unchanged.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- 'The preceding full run failed two tests: construct-specific display nodes were
  omitted from a graph-test expectation, and ten source-mapping paths were stale.
  The expectation was corrected without weakening base-node coverage, SSSOM was regenerated,
  and all 85 focused tests passed. The complete combined suite recorded here subsequently
  passed.'
- Shared authority inputs changed by exactly three independently verified Rhea additions
  for batch 4. Existing authority objects and all batch 3 native records remained
  unchanged; the source context was re-inspected and assessed before this review.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
