# Scientific self-review of 5'-deoxyadenosine degradation I

- Review: 20261211T132225Z-deoxyadenosine-phosphorolysis-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T12:37:38Z
- Finished UTC: 2026-12-11T13:22:25Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

21 edges preserve the exact microbial pathway with independently balanced material chemistry and experimentally qualified enzyme evidence. Refreshed protein references and recovered figures strengthen support while source and physiological limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 47230fa206965a0ec48751e3ae89703311ba6ba2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-8130 | data/pathways/5-prime-deoxyadenosine-degradation-i.yaml | maintained | 5'-deoxyadenosine degradation I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-8130 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-8130 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-8130 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-8130 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-8130 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-8130 | ========== 8252 passed, 3 skipped, 12 warnings in 2128.53s (0:35:28) =========== |
| just lint | passed | True | MetaCyc:PWY-8130 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-8130 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-8130 | Regenerated mapping export is byte-identical; eleven existing source mappings preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch35/kgx | passed | True | MetaCyc:PWY-8130 | All 21 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-8130 | No whitespace errors. |

## Scientific And Domain Assessments

### Exact identity and experimental scope

identity: supported. Targets: MetaCyc:PWY-8130.

Reviewed R. rubrum Q2RXH9/Q2RXI0/Q2RXI1 sequences remain unchanged. Native MtnP chain/subassemblies are preserved; the CPLX-8604 dimer label conflicts with its three-chain coefficient. HAMAP assembly inference is not a measured assay result.

### Material chemistry and source direction

graph: supported. Targets: MetaCyc:PWY-8130.

All native reaction-list, order, component, catalytic and evidence slots were re-inspected from exact historical MetaCyc 27.0 originals. Nine material occurrences match full native/ChEBI structures and balanced Rhea families; native reversible final nodes remain distinct from pathway orientation.

### Edge-specific experimental support

evidence: supported. Targets: MetaCyc:PWY-8130.

Native R. rubrum isotope-feeding deletion/complementation experiments support whole-route degradation. Separate purified recombinant assays support the three activities; original 2020 figures and Table 1 were read. Co/Ni are alternative apoenzyme conditions, not known native occupancy.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:PWY-8130.

All 21 original edges retain their endpoints and predicates with explicit dispositions. 14 participants, 3 native reactions, 9 material roles, 2 handoffs and 10 mappings are covered. Protein membership, catalysis, assay conditions and formal chemistry remain separate.

### Unresolved preparation and source scope

evidence: unknown. Targets: MetaCyc:PWY-8130.

The 2012 SI/figure bodies and 2020 supporting files remain unavailable. Earlier kinetic attribution, MtnA evidence tiers, native assembly conflicts, inferred stereochemistry and alternative metal preparations remain explicit; unavailable files do not support unique adopted claims.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-8130.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY-8130; exact retained reaction/protein/chemical XML; current UniProt/RefSeq; Rhea 142 and ChEBI 255; PMID:31950558; PMID:23042035; Exact retained original source hashes; scientific-reading-receipt; complete chemical and sequence replay; original main figures and scoped scientific supplements. | supports | All native reaction-list, order, component, catalytic and evidence slots were re-inspected from exact historical MetaCyc 27.0 originals. Nine material occurrences match full native/ChEBI structures and balanced Rhea families; native reversible final nodes remain distinct from pathway orientation. |
| identity | MetaCyc:PWY-8130; exact retained reaction/protein/chemical XML; current UniProt/RefSeq; Rhea 142 and ChEBI 255; PMID:31950558; PMID:23042035; Exact retained original source hashes; scientific-reading-receipt; complete chemical and sequence replay; original main figures and scoped scientific supplements. | supports | Reviewed R. rubrum Q2RXH9/Q2RXI0/Q2RXI1 sequences remain unchanged. Native MtnP chain/subassemblies are preserved; the CPLX-8604 dimer label conflicts with its three-chain coefficient. HAMAP assembly inference is not a measured assay result. |
| primary | MetaCyc:PWY-8130; exact retained reaction/protein/chemical XML; current UniProt/RefSeq; Rhea 142 and ChEBI 255; PMID:31950558; PMID:23042035; Exact retained original source hashes; scientific-reading-receipt; complete chemical and sequence replay; original main figures and scoped scientific supplements. | supports | Native R. rubrum isotope-feeding deletion/complementation experiments support whole-route degradation. Separate purified recombinant assays support the three activities; original 2020 figures and Table 1 were read. Co/Ni are alternative apoenzyme conditions, not known native occupancy. |
| boundaries | MetaCyc:PWY-8130; exact retained reaction/protein/chemical XML; current UniProt/RefSeq; Rhea 142 and ChEBI 255; PMID:31950558; PMID:23042035; Exact retained original source hashes; scientific-reading-receipt; complete chemical and sequence replay; original main figures and scoped scientific supplements. | supports | The 2012 SI/figure bodies and 2020 supporting files remain unavailable. Earlier kinetic attribution, MtnA evidence tiers, native assembly conflicts, inferred stereochemistry and alternative metal preparations remain explicit; unavailable files do not support unique adopted claims. |
| projection | data/pathways/5-prime-deoxyadenosine-degradation-i.yaml; pages/records/MetaCyc_PWY-8130.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 21 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/deoxyadenosine-phosphorolysis-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The 2012 SI/figure bodies and 2020 scientific supporting files remain unavailable; construct details requiring them remain unasserted.
- Historical MetaCyc conflicts, source-specific kinetic attribution, inferred stereochemistry and assembly, and protein-specific alternative metal preparations remain explicit.
- MtnR ligand and exact DNA binding site remain unresolved; 2025 regulation is contextual narrative without invented graph endpoints.
- Local source registration and remote publication are recorded separately; pending publication is not shared availability.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Fifty-nine edges preserve all original endpoints and predicates, including twenty-three balanced material roles and five exact handoffs. Source-specific reversible reactions, native assembly conflicts, experimental preparations and metal alternatives remain explicit. No biological node, mapping or authority change was introduced.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T132225Z-deoxyadenosine-phosphorolysis-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of 5'-deoxyadenosine degradation I
started_at: '2026-12-11T12:37:38Z'
finished_at: '2026-12-11T13:22:25Z'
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
summary: 21 edges preserve the exact microbial pathway with independently balanced
  material chemistry and experimentally qualified enzyme evidence. Refreshed protein
  references and recovered figures strengthen support while source and physiological
  limits remain explicit.
source:
  git_revision: 47230fa206965a0ec48751e3ae89703311ba6ba2
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 88036715a12291b357d603b338ff84b71be4aa7a85f20b12116aeb27c605d157
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 851ef0af1be291a882f0ab2a8c1a73975cb0f7b839157edd999e534859666271
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 4d0bd1cd6c31e02d1936472f1f82befcd93d09f8166463b7bda8161dfbf6f150
    role: context
  - path: data/pathways/5-prime-deoxyadenosine-degradation-i.yaml
    sha256: 32e481c6d1e6d19cc8039f7105fe6ff9de7d1d60bdb24b1fb5950d0d62af044c
    role: target
  - path: research/causal_graphs/2026-12-10/deoxyadenosine-phosphorolysis-sources.json
    sha256: ad0f73757a9af793d2418ba8aaeb9f0eb4f5dd4196616481e0f9565aa2e75cd5
    role: context
  - path: research/causal_graphs/2026-12-10/thirty-fifth-batch-authority-additions.json
    sha256: b031a8fdd1ec8bcfc50b12f8e517caf13092a92e477b721f031fa29ec43d0908
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-8130
  path: data/pathways/5-prime-deoxyadenosine-degradation-i.yaml
  label: 5'-deoxyadenosine degradation I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/5-prime-deoxyadenosine-degradation-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-8130
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-8130
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-8130
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-8130
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-8130
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-8130
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2128.53s (0:35:28) ===========
  target_ids:
  - MetaCyc:PWY-8130
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-8130
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-8130
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated mapping export is byte-identical; eleven existing source mappings
    preserved.
  target_ids:
  - MetaCyc:PWY-8130
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch35/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch35/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 21 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-8130
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-8130
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PWY-8130; exact retained reaction/protein/chemical XML; current
    UniProt/RefSeq; Rhea 142 and ChEBI 255; PMID:31950558; PMID:23042035
  locator: Exact retained original source hashes; scientific-reading-receipt; complete
    chemical and sequence replay; original main figures and scoped scientific supplements.
  summary: All native reaction-list, order, component, catalytic and evidence slots
    were re-inspected from exact historical MetaCyc 27.0 originals. Nine material
    occurrences match full native/ChEBI structures and balanced Rhea families; native
    reversible final nodes remain distinct from pathway orientation.
  accessed_at: '2026-12-11T13:22:25Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:PWY-8130; exact retained reaction/protein/chemical XML; current
    UniProt/RefSeq; Rhea 142 and ChEBI 255; PMID:31950558; PMID:23042035
  locator: Exact retained original source hashes; scientific-reading-receipt; complete
    chemical and sequence replay; original main figures and scoped scientific supplements.
  summary: Reviewed R. rubrum Q2RXH9/Q2RXI0/Q2RXI1 sequences remain unchanged. Native
    MtnP chain/subassemblies are preserved; the CPLX-8604 dimer label conflicts with
    its three-chain coefficient. HAMAP assembly inference is not a measured assay
    result.
  accessed_at: '2026-12-11T13:22:25Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:PWY-8130; exact retained reaction/protein/chemical XML; current
    UniProt/RefSeq; Rhea 142 and ChEBI 255; PMID:31950558; PMID:23042035
  locator: Exact retained original source hashes; scientific-reading-receipt; complete
    chemical and sequence replay; original main figures and scoped scientific supplements.
  summary: Native R. rubrum isotope-feeding deletion/complementation experiments support
    whole-route degradation. Separate purified recombinant assays support the three
    activities; original 2020 figures and Table 1 were read. Co/Ni are alternative
    apoenzyme conditions, not known native occupancy.
  accessed_at: '2026-12-11T13:22:25Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:PWY-8130; exact retained reaction/protein/chemical XML; current
    UniProt/RefSeq; Rhea 142 and ChEBI 255; PMID:31950558; PMID:23042035
  locator: Exact retained original source hashes; scientific-reading-receipt; complete
    chemical and sequence replay; original main figures and scoped scientific supplements.
  summary: The 2012 SI/figure bodies and 2020 supporting files remain unavailable.
    Earlier kinetic attribution, MtnA evidence tiers, native assembly conflicts, inferred
    stereochemistry and alternative metal preparations remain explicit; unavailable
    files do not support unique adopted claims.
  accessed_at: '2026-12-11T13:22:25Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/5-prime-deoxyadenosine-degradation-i.yaml; pages/records/MetaCyc_PWY-8130.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T13:22:25Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 21 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/deoxyadenosine-phosphorolysis-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T13:22:25Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Exact identity and experimental scope
  outcome: supported
  summary: Reviewed R. rubrum Q2RXH9/Q2RXI0/Q2RXI1 sequences remain unchanged. Native
    MtnP chain/subassemblies are preserved; the CPLX-8604 dimer label conflicts with
    its three-chain coefficient. HAMAP assembly inference is not a measured assay
    result.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY-8130
- assessment_id: material
  area: graph
  topic: Material chemistry and source direction
  outcome: supported
  summary: All native reaction-list, order, component, catalytic and evidence slots
    were re-inspected from exact historical MetaCyc 27.0 originals. Nine material
    occurrences match full native/ChEBI structures and balanced Rhea families; native
    reversible final nodes remain distinct from pathway orientation.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY-8130
- assessment_id: causality
  area: evidence
  topic: Edge-specific experimental support
  outcome: supported
  summary: Native R. rubrum isotope-feeding deletion/complementation experiments support
    whole-route degradation. Separate purified recombinant assays support the three
    activities; original 2020 figures and Table 1 were read. Co/Ni are alternative
    apoenzyme conditions, not known native occupancy.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PWY-8130
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All 21 original edges retain their endpoints and predicates with explicit
    dispositions. 14 participants, 3 native reactions, 9 material roles, 2 handoffs
    and 10 mappings are covered. Protein membership, catalysis, assay conditions and
    formal chemistry remain separate.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: R. rubrum ATCC 11170 physiology; heterologous recombinant assays.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All native reaction-list, order, component, catalytic and evidence slots
      were re-inspected from exact historical MetaCyc 27.0 originals. Nine material
      occurrences match full native/ChEBI structures and balanced Rhea families; native
      reversible final nodes remain distinct from pathway orientation.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 21 original edges retain their endpoints and predicates with explicit
      dispositions. 14 participants, 3 native reactions, 9 material roles, 2 handoffs
      and 10 mappings are covered. Protein membership, catalysis, assay conditions
      and formal chemistry remain separate.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Direct primary experiments, native database assertions, exact sequence/chemical
      identity and inferred annotations retain different evidential scope.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY-8130
- assessment_id: limits
  area: evidence
  topic: Unresolved preparation and source scope
  outcome: unknown
  summary: The 2012 SI/figure bodies and 2020 supporting files remain unavailable.
    Earlier kinetic attribution, MtnA evidence tiers, native assembly conflicts, inferred
    stereochemistry and alternative metal preparations remain explicit; unavailable
    files do not support unique adopted claims.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PWY-8130
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-8130
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The 2012 SI/figure bodies and 2020 scientific supporting files remain unavailable;
  construct details requiring them remain unasserted.
- Historical MetaCyc conflicts, source-specific kinetic attribution, inferred stereochemistry
  and assembly, and protein-specific alternative metal preparations remain explicit.
- MtnR ligand and exact DNA binding site remain unresolved; 2025 regulation is contextual
  narrative without invented graph endpoints.
- Local source registration and remote publication are recorded separately; pending
  publication is not shared availability.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Fifty-nine edges
  preserve all original endpoints and predicates, including twenty-three balanced
  material roles and five exact handoffs. Source-specific reversible reactions, native
  assembly conflicts, experimental preparations and metal alternatives remain explicit.
  No biological node, mapping or authority change was introduced.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
