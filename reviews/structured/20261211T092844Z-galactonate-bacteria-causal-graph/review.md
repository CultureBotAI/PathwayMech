# Scientific self-review of D-galactonate degradation graph

- Review: 20261211T092844Z-galactonate-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T08:31:40Z
- Finished UTC: 2026-12-11T09:28:44Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Three balanced reactions and two exact material handoffs connect D-galactonate to pyruvate and D-glyceraldehyde 3-phosphate. Thirty-two edges preserve source-scoped protein annotation and distinguish recombinant DgoA catalysis from three DgoR experimental preparations.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base bbfbe94655ba936a3ab9730d6d0ccc5187c09f1a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:GALACTCAT-PWY | data/pathways/d-galactonate-degradation.yaml | maintained | D-galactonate degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:GALACTCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:GALACTCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:GALACTCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:GALACTCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:GALACTCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:GALACTCAT-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 2737.68s (0:45:37) =========== |
| just lint | passed | True | MetaCyc:GALACTCAT-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:GALACTCAT-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:GALACTCAT-PWY | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch28/kgx | passed | True | MetaCyc:GALACTCAT-PWY | All 32 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:GALACTCAT-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:GALACTCAT-PWY.

Reviewed K-12 DgoD Q6BF17, DgoK P31459, DgoA Q6BF16 and DgoR P31460 identities and all relevant annotations were read. Native MG1655 links remain distinct from recombinant DF71, BL21(DE3), BW25113 reporters and crystallographic DgoR residues 90–229.

### Complete material chemistry

graph: supported. Targets: MetaCyc:GALACTCAT-PWY.

The full 27-edge baseline and complete native biological context were read. Seven original MetaCyc 22.5 frames are byte-identical to baseline sources. Eleven Rhea material roles independently balance with ChEBI formulas and charges; both intermediate handoffs preserve exact stereochemistry. Three source mappings are retained.

### Catalytic and regulatory evidence

evidence: supported. Targets: MetaCyc:GALACTCAT-PWY.

Walters 2008 supports C-terminal His6 DgoA catalysis and its crystal substrate-adduct model; LDH/NADH is an assay reporter. Singh 2019, Zhang 2020 and Singh 2025 support DgoR repression and effector response under separate preparations. pACYC177 natural-promoter cellular constructs are distinguished from pRC10/Ptrc purified proteins. Cooper 1978 provides only original-abstract genetic/induction context.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:GALACTCAT-PWY.

Every baseline fact has an explicit disposition. Eleven balanced material roles, two handoffs and native protein/regulatory annotations remain; five qualified primary edges distinguish DgoA catalysis, two additional effector assays and cellular repression. All 32 edges, endpoint qualifiers and 22 references were read. Seven exact primary excerpts were verified.

### Unresolved experimental scope

evidence: unknown. Targets: MetaCyc:GALACTCAT-PWY.

PMID 30455279 is attributed indexed full scientific text, with original figure pixels and supplements unavailable; PMID 211976 is original abstract only. DgoA table/prose numeric conflicts preclude a pooled rate or selectivity ratio. DgoR modeled contacts and proposed oligomer changes are not direct full-length structural observations. Affinity assays and constructs are not pooled.

### Native and generated agreement

representation: supported. Targets: MetaCyc:GALACTCAT-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:GALACTCAT-PWY; Rhea142; ChEBI255; reviewed UniProtKB entries; Complete selected native objects and scientific protein projections; original snapshots and hash-bound replay. | supports | The full 27-edge baseline and complete native biological context were read. Seven original MetaCyc 22.5 frames are byte-identical to baseline sources. Eleven Rhea material roles independently balance with ChEBI formulas and charges; both intermediate handoffs preserve exact stereochemistry. Three source mappings are retained. |
| identity | MetaCyc:GALACTCAT-PWY; Rhea142; ChEBI255; reviewed UniProtKB entries; Complete selected native objects and scientific protein projections; original snapshots and hash-bound replay. | supports | Reviewed K-12 DgoD Q6BF17, DgoK P31459, DgoA Q6BF16 and DgoR P31460 identities and all relevant annotations were read. Native MG1655 links remain distinct from recombinant DF71, BL21(DE3), BW25113 reporters and crystallographic DgoR residues 90–229. |
| primary | PMID:17981470; PMID:30455279; PMID:33224125; PMID:39777470; PMID:211976; Original PMC3326530 tables and six figures; attributed indexed PMC6351737 scientific text; original PMC7674646 JATS and seven figures; original PMC11705089 JATS identity/captions and nine figures plus indexed scientific text; original Springer abstract for PMID211976. | supports | Walters 2008 supports C-terminal His6 DgoA catalysis and its crystal substrate-adduct model; LDH/NADH is an assay reporter. Singh 2019, Zhang 2020 and Singh 2025 support DgoR repression and effector response under separate preparations. pACYC177 natural-promoter cellular constructs are distinguished from pRC10/Ptrc purified proteins. Cooper 1978 provides only original-abstract genetic/induction context. |
| boundaries | PMID:17981470; PMID:30455279; PMID:33224125; PMID:39777470; PMID:211976; Original PMC3326530 tables and six figures; attributed indexed PMC6351737 scientific text; original PMC7674646 JATS and seven figures; original PMC11705089 JATS identity/captions and nine figures plus indexed scientific text; original Springer abstract for PMID211976. | supports | PMID 30455279 is attributed indexed full scientific text, with original figure pixels and supplements unavailable; PMID 211976 is original abstract only. DgoA table/prose numeric conflicts preclude a pooled rate or selectivity ratio. DgoR modeled contacts and proposed oligomer changes are not direct full-length structural observations. Affinity assays and constructs are not pooled. |
| projection | data/pathways/d-galactonate-degradation.yaml; pages/records/MetaCyc_GALACTCAT-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 32 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/galactonate-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- PMID 30455279 is attributed indexed full scientific text, with original figure pixels and supplements unavailable; PMID 211976 is original abstract only. DgoA table/prose numeric conflicts preclude a pooled rate or selectivity ratio. DgoR modeled contacts and proposed oligomer changes are not direct full-length structural observations. Affinity assays and constructs are not pooled.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Eighty graph edges preserve exact galactonate versus galacturonate chemistry, twenty-nine balanced material roles, six handoffs and eight unchanged source mappings. Four reviewed protein authorities were added without replacing prior terms. Catalysis, repression and assembly preserve explicit construct and evidence scope.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T092844Z-galactonate-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of D-galactonate degradation graph
started_at: '2026-12-11T08:31:40Z'
finished_at: '2026-12-11T09:28:44Z'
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
summary: Three balanced reactions and two exact material handoffs connect D-galactonate
  to pyruvate and D-glyceraldehyde 3-phosphate. Thirty-two edges preserve source-scoped
  protein annotation and distinguish recombinant DgoA catalysis from three DgoR experimental
  preparations.
source:
  git_revision: bbfbe94655ba936a3ab9730d6d0ccc5187c09f1a
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 88036715a12291b357d603b338ff84b71be4aa7a85f20b12116aeb27c605d157
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 75190db148fa17fbe6806ccf02890661ba3f2c61310f2919d1912ee07828a695
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 4d0bd1cd6c31e02d1936472f1f82befcd93d09f8166463b7bda8161dfbf6f150
    role: context
  - path: data/pathways/d-galactonate-degradation.yaml
    sha256: eff2f6045363ae6c0d86f69f7013062c803108e3fffca05b438740616e4c0320
    role: target
  - path: research/causal_graphs/2026-12-10/galactonate-bacteria-sources.json
    sha256: 7dd24d119c22912a9f39272afdfc21fc6365a787d6b7a6ea7a599527afc30f55
    role: context
  - path: research/causal_graphs/2026-12-10/twenty-eighth-batch-authority-additions.json
    sha256: 114afc6b25d92f66b5709d18c8f612a98a756dae104c47f833b05118ac539c13
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:GALACTCAT-PWY
  path: data/pathways/d-galactonate-degradation.yaml
  label: D-galactonate degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/d-galactonate-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:GALACTCAT-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GALACTCAT-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GALACTCAT-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GALACTCAT-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GALACTCAT-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GALACTCAT-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2737.68s (0:45:37) ===========
  target_ids:
  - MetaCyc:GALACTCAT-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:GALACTCAT-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:GALACTCAT-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:GALACTCAT-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch28/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch28/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 32 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:GALACTCAT-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:GALACTCAT-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:GALACTCAT-PWY; Rhea142; ChEBI255; reviewed UniProtKB entries
  locator: Complete selected native objects and scientific protein projections; original
    snapshots and hash-bound replay.
  summary: The full 27-edge baseline and complete native biological context were read.
    Seven original MetaCyc 22.5 frames are byte-identical to baseline sources. Eleven
    Rhea material roles independently balance with ChEBI formulas and charges; both
    intermediate handoffs preserve exact stereochemistry. Three source mappings are
    retained.
  accessed_at: '2026-12-11T09:28:44Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:GALACTCAT-PWY; Rhea142; ChEBI255; reviewed UniProtKB entries
  locator: Complete selected native objects and scientific protein projections; original
    snapshots and hash-bound replay.
  summary: Reviewed K-12 DgoD Q6BF17, DgoK P31459, DgoA Q6BF16 and DgoR P31460 identities
    and all relevant annotations were read. Native MG1655 links remain distinct from
    recombinant DF71, BL21(DE3), BW25113 reporters and crystallographic DgoR residues
    90–229.
  accessed_at: '2026-12-11T09:28:44Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:17981470; PMID:30455279; PMID:33224125; PMID:39777470; PMID:211976
  locator: Original PMC3326530 tables and six figures; attributed indexed PMC6351737
    scientific text; original PMC7674646 JATS and seven figures; original PMC11705089
    JATS identity/captions and nine figures plus indexed scientific text; original
    Springer abstract for PMID211976.
  summary: Walters 2008 supports C-terminal His6 DgoA catalysis and its crystal substrate-adduct
    model; LDH/NADH is an assay reporter. Singh 2019, Zhang 2020 and Singh 2025 support
    DgoR repression and effector response under separate preparations. pACYC177 natural-promoter
    cellular constructs are distinguished from pRC10/Ptrc purified proteins. Cooper
    1978 provides only original-abstract genetic/induction context.
  accessed_at: '2026-12-11T09:28:44Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:17981470; PMID:30455279; PMID:33224125; PMID:39777470; PMID:211976
  locator: Original PMC3326530 tables and six figures; attributed indexed PMC6351737
    scientific text; original PMC7674646 JATS and seven figures; original PMC11705089
    JATS identity/captions and nine figures plus indexed scientific text; original
    Springer abstract for PMID211976.
  summary: PMID 30455279 is attributed indexed full scientific text, with original
    figure pixels and supplements unavailable; PMID 211976 is original abstract only.
    DgoA table/prose numeric conflicts preclude a pooled rate or selectivity ratio.
    DgoR modeled contacts and proposed oligomer changes are not direct full-length
    structural observations. Affinity assays and constructs are not pooled.
  accessed_at: '2026-12-11T09:28:44Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/d-galactonate-degradation.yaml; pages/records/MetaCyc_GALACTCAT-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T09:28:44Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 32 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/galactonate-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T09:28:44Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Reference and experimental identity
  outcome: supported
  summary: Reviewed K-12 DgoD Q6BF17, DgoK P31459, DgoA Q6BF16 and DgoR P31460 identities
    and all relevant annotations were read. Native MG1655 links remain distinct from
    recombinant DF71, BL21(DE3), BW25113 reporters and crystallographic DgoR residues
    90–229.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:GALACTCAT-PWY
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: The full 27-edge baseline and complete native biological context were read.
    Seven original MetaCyc 22.5 frames are byte-identical to baseline sources. Eleven
    Rhea material roles independently balance with ChEBI formulas and charges; both
    intermediate handoffs preserve exact stereochemistry. Three source mappings are
    retained.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:GALACTCAT-PWY
- assessment_id: causality
  area: evidence
  topic: Catalytic and regulatory evidence
  outcome: supported
  summary: Walters 2008 supports C-terminal His6 DgoA catalysis and its crystal substrate-adduct
    model; LDH/NADH is an assay reporter. Singh 2019, Zhang 2020 and Singh 2025 support
    DgoR repression and effector response under separate preparations. pACYC177 natural-promoter
    cellular constructs are distinguished from pRC10/Ptrc purified proteins. Cooper
    1978 provides only original-abstract genetic/induction context.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:GALACTCAT-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: Every baseline fact has an explicit disposition. Eleven balanced material
    roles, two handoffs and native protein/regulatory annotations remain; five qualified
    primary edges distinguish DgoA catalysis, two additional effector assays and cellular
    repression. All 32 edges, endpoint qualifiers and 22 references were read. Seven
    exact primary excerpts were verified.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Current K-12 references, native MG1655 annotations, DF71 eda-minus DgoA
      expression, BL21(DE3) DgoR expression and BW25113 cellular reporters retain
      their own scope.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: The full 27-edge baseline and complete native biological context were read.
      Seven original MetaCyc 22.5 frames are byte-identical to baseline sources. Eleven
      Rhea material roles independently balance with ChEBI formulas and charges; both
      intermediate handoffs preserve exact stereochemistry. Three source mappings
      are retained.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Every baseline fact has an explicit disposition. Eleven balanced material
      roles, two handoffs and native protein/regulatory annotations remain; five qualified
      primary edges distinguish DgoA catalysis, two additional effector assays and
      cellular repression. All 32 edges, endpoint qualifiers and 22 references were
      read. Seven exact primary excerpts were verified.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Database annotations, primary genetic or biochemical evidence, crystal
      observations and proposed elementary mechanisms remain distinct.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:GALACTCAT-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: PMID 30455279 is attributed indexed full scientific text, with original
    figure pixels and supplements unavailable; PMID 211976 is original abstract only.
    DgoA table/prose numeric conflicts preclude a pooled rate or selectivity ratio.
    DgoR modeled contacts and proposed oligomer changes are not direct full-length
    structural observations. Affinity assays and constructs are not pooled.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:GALACTCAT-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:GALACTCAT-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- PMID 30455279 is attributed indexed full scientific text, with original figure pixels
  and supplements unavailable; PMID 211976 is original abstract only. DgoA table/prose
  numeric conflicts preclude a pooled rate or selectivity ratio. DgoR modeled contacts
  and proposed oligomer changes are not direct full-length structural observations.
  Affinity assays and constructs are not pooled.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Eighty graph edges
  preserve exact galactonate versus galacturonate chemistry, twenty-nine balanced
  material roles, six handoffs and eight unchanged source mappings. Four reviewed
  protein authorities were added without replacing prior terms. Catalysis, repression
  and assembly preserve explicit construct and evidence scope.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
