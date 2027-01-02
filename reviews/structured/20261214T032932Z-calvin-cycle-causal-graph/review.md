# Microbial carbon assimilation: calvin-cycle

- Review: 20261214T032932Z-calvin-cycle-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T02:36:50Z
- Finished UTC: 2026-12-14T03:29:32Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The118-edge Calvin cycle retains48 material and7 assembly coefficients, adds16 endpoint qualifiers and narrows two protein activity predicates. CP12 and FBP/SBPase construct sequences are checked; four historical aldolase source bodies remain unrecovered, preventing a clean scientific pass.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 138d3e628cc5e6184bebfd46bf18f3c9f293bd09.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:CALVIN-PWY | data/pathways/calvin-cycle.yaml | maintained | Calvin-Benson-Bassham cycle |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:CALVIN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:CALVIN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:CALVIN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:CALVIN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:CALVIN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:CALVIN-PWY | ========== 8294 passed, 3 skipped, 12 warnings in 3115.10s (0:51:55) =========== |
| just lint | passed | True | MetaCyc:CALVIN-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:CALVIN-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:CALVIN-PWY | No exact protein mappings added; all existing parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch108/kgx | passed | True | MetaCyc:CALVIN-PWY | All 118 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:CALVIN-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Directed chemistry and assembly scope

graph: supported. Targets: MetaCyc:CALVIN-PWY.

This record contains 13 local reactions and 118 edges, with 48 explicit material coefficients and 7 preparation-specific assembly coefficients. Directed source roles and the recorded chemical-form or carrier limits are preserved; formal balance does not establish measured physiological flux.

### Experimental preparations and source scope

evidence: supported. Targets: MetaCyc:CALVIN-PWY.

The 16 endpoint qualifiers preserve tested constructs, conditional assemblies, metal use and genetic-complementation scope. CP12 binding is distinguished from direct enzyme inhibition; historical aldolase complex/accession assertions remain provisional.

### Native and generated agreement

representation: supported. Targets: MetaCyc:CALVIN-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### aldolase-source-recovery: Recover the historical aldolase complex and accession sources

major / open / confirmed; issue key: calvin-cycle-20261213-aldolase-source-recovery.

Four exact historical MetaCyc27 bodies are unavailable. The older mirror has no CPLX-9465/CPLX-9466 and lacks the two monomer UniProt links. Primary assembly data do not independently verify these arbitrary database identifiers; two exact mappings and six complex edges remain provisional.

## Recommended Actions And Acceptance Checks

### recover-aldolase-sources

Recover and inspect the four exact historical bodies or a current authoritative replacement; reconcile components, coefficients, enzyme links and UniProt accessions before treating these edges and mappings as fully verified.

- Retain the historical hashes and acquisition failures.
- Inspect exact complex component coefficients and monomer accession links with strain scope.
- Update dependent edges and mappings through native curation history; rerun required gates and scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Selected Rhea142, MetaCyc22.5 and current UniProt sources; historical MetaCyc27 gaps distinguished; baseline-record-reading-receipt.json; native-scientific-reading-receipt.json; rhea-directed-material-roles.json; sequence-bridge-checks.json; chemical-balance-checks.json | supports | The selected Calvin-cycle baseline and projection were read, with directed material roles and source fields inspected. Four historical aldolase source bodies remain unrecovered; their exact complex and accession assertions remain provisional. |
| primary | https://pubmed.ncbi.nlm.nih.gov/24286336/; https://pubmed.ncbi.nlm.nih.gov/36330266/; Target-specific PMID reading receipts; CP12 supplement and RCSB construct alignment; exact edge locators | supports | Selected Calvin-cycle primary evidence includes CP12 and FBP/SBPase construct checks, bounded Gap2 evidence, and transformed aldolase/RPE text. Assay, construct, metal and assembly limitations remain explicit; the unavailable historical aldolase database objects are a separate provenance gap. |
| projection | data/pathways/calvin-cycle.yaml; pages/records/MetaCyc_CALVIN-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 118 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/calvin-cycle-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Final assessment requires maintained application, generated projection reading, required gates and full suite.
- MetaCyc27 CPLX-9465/CPLX-9466 and FBAASYN/FBABSYN exact accession bridges are historical assertions whose original bytes could not be re-fetched.
- The accessible MetaCyc22.5 mirror names aldolase monomers in the activity frames and cannot verify the newer complexes or accession mappings.
- Gap2 full methods remain unavailable; aldolase and RPE main text was read through provider transforms.
- Inferred metal occupancy, native transketolase accession equivalence, crystal-versus-solution RPE assembly and direct CP12 enzyme inhibition remain limited.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Recheck102 material coefficients and12 assembly counts, making59 previously untyped glyoxylate roles explicit. Preserve225 edge identities and endpoints; narrow two native transketolase predicates. Add39 construct/state qualifiers, correct absolute R-isomer exclusion and retain four unrecovered Calvin source bodies as explicit provenance gaps.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T032932Z-calvin-cycle-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'Microbial carbon assimilation: calvin-cycle'
started_at: '2026-12-14T02:36:50Z'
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
verdict: needs_curation
scientific_review: true
summary: The118-edge Calvin cycle retains48 material and7 assembly coefficients, adds16
  endpoint qualifiers and narrows two protein activity predicates. CP12 and FBP/SBPase
  construct sequences are checked; four historical aldolase source bodies remain unrecovered,
  preventing a clean scientific pass.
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
  - path: data/pathways/calvin-cycle.yaml
    sha256: 8c257c662c5a07d472a4f3bdfab1b699e3ad642aebff458aa55dd222165e0c10
    role: target
  - path: research/causal_graphs/2026-12-10/calvin-cycle-sources.json
    sha256: b6ca383eefd7a583457211272b6e8313310063d549fa422af5540a11f477da9b
    role: context
  - path: research/causal_graphs/2026-12-10/hundred-and-eighth-batch-authority-additions.json
    sha256: e5fc595ffd08ac6ad435b7b541895e328a3c68d37a80909bb3546ac834633a68
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:CALVIN-PWY
  path: data/pathways/calvin-cycle.yaml
  label: Calvin-Benson-Bassham cycle
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/calvin-cycle.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:CALVIN-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:CALVIN-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:CALVIN-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:CALVIN-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:CALVIN-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:CALVIN-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8294 passed, 3 skipped, 12 warnings in 3115.10s (0:51:55) ===========
  target_ids:
  - MetaCyc:CALVIN-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:CALVIN-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:CALVIN-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: No exact protein mappings added; all existing parsed export rows preserved.
  target_ids:
  - MetaCyc:CALVIN-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch108/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch108/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 118 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:CALVIN-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:CALVIN-PWY
evidence:
- evidence_id: native
  kind: database
  reference: Selected Rhea142, MetaCyc22.5 and current UniProt sources; historical
    MetaCyc27 gaps distinguished
  locator: baseline-record-reading-receipt.json; native-scientific-reading-receipt.json;
    rhea-directed-material-roles.json; sequence-bridge-checks.json; chemical-balance-checks.json
  summary: The selected Calvin-cycle baseline and projection were read, with directed
    material roles and source fields inspected. Four historical aldolase source bodies
    remain unrecovered; their exact complex and accession assertions remain provisional.
  accessed_at: '2026-12-14T03:29:32Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/24286336/; https://pubmed.ncbi.nlm.nih.gov/36330266/
  locator: Target-specific PMID reading receipts; CP12 supplement and RCSB construct
    alignment; exact edge locators
  summary: Selected Calvin-cycle primary evidence includes CP12 and FBP/SBPase construct
    checks, bounded Gap2 evidence, and transformed aldolase/RPE text. Assay, construct,
    metal and assembly limitations remain explicit; the unavailable historical aldolase
    database objects are a separate provenance gap.
  accessed_at: '2026-12-14T03:29:32Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/calvin-cycle.yaml; pages/records/MetaCyc_CALVIN-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T03:29:32Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 118 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/calvin-cycle-sources.json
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
  summary: This record contains 13 local reactions and 118 edges, with 48 explicit
    material coefficients and 7 preparation-specific assembly coefficients. Directed
    source roles and the recorded chemical-form or carrier limits are preserved; formal
    balance does not establish measured physiological flux.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:CALVIN-PWY
- assessment_id: preparation-scope
  area: evidence
  topic: Experimental preparations and source scope
  outcome: supported
  summary: The 16 endpoint qualifiers preserve tested constructs, conditional assemblies,
    metal use and genetic-complementation scope. CP12 binding is distinguished from
    direct enzyme inhibition; historical aldolase complex/accession assertions remain
    provisional.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:CALVIN-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:CALVIN-PWY
  evidence_ids:
  - projection
findings:
- finding_id: aldolase-source-recovery
  issue_key: calvin-cycle-20261213-aldolase-source-recovery
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Recover the historical aldolase complex and accession sources
  description: Four exact historical MetaCyc27 bodies are unavailable. The older mirror
    has no CPLX-9465/CPLX-9466 and lacks the two monomer UniProt links. Primary assembly
    data do not independently verify these arbitrary database identifiers; two exact
    mappings and six complex edges remain provisional.
  target_ids:
  - MetaCyc:CALVIN-PWY
  field_paths:
  - source_mappings[4]
  - source_mappings[5]
  - mechanistic_edges[calvin-edge-085]
  - mechanistic_edges[calvin-edge-086]
  - mechanistic_edges[calvin-edge-092]
  - mechanistic_edges[calvin-edge-093]
  - mechanistic_edges[calvin-edge-094]
  - mechanistic_edges[calvin-edge-095]
  evidence_ids:
  - native
  - primary
  normalization_reason: Unavailable source bytes are not replaced with older frames
    that do not contain the claimed assertion.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/calvin-cycle.yaml
    role: maintained pathway record
actions:
- action_id: recover-aldolase-sources
  description: Recover and inspect the four exact historical bodies or a current authoritative
    replacement; reconcile components, coefficients, enzyme links and UniProt accessions
    before treating these edges and mappings as fully verified.
  finding_ids:
  - aldolase-source-recovery
  target_ids:
  - MetaCyc:CALVIN-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/calvin-cycle.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain the historical hashes and acquisition failures.
  - Inspect exact complex component coefficients and monomer accession links with
    strain scope.
  - Update dependent edges and mappings through native curation history; rerun required
    gates and scientific review.
limitations:
- Agent self-review, not independent or human approval.
- Final assessment requires maintained application, generated projection reading,
  required gates and full suite.
- MetaCyc27 CPLX-9465/CPLX-9466 and FBAASYN/FBABSYN exact accession bridges are historical
  assertions whose original bytes could not be re-fetched.
- The accessible MetaCyc22.5 mirror names aldolase monomers in the activity frames
  and cannot verify the newer complexes or accession mappings.
- Gap2 full methods remain unavailable; aldolase and RPE main text was read through
  provider transforms.
- Inferred metal occupancy, native transketolase accession equivalence, crystal-versus-solution
  RPE assembly and direct CP12 enzyme inhibition remain limited.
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
