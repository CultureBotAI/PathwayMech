# E. coli proline biosynthesis: balanced route, ProB feedback and experimental preparation boundaries

- Review: 20261210T154222Z-proline-ecoli-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T15:11:13Z
- Finished UTC: 2026-12-10T15:42:22Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The four-step route preserves all 33 original endpoints, with 19 balanced material coefficients, four memberships and three intermediate handoffs. Qualified primary evidence supports ProB and ProC catalysis and ADP/proline inhibition of ProB; ProA reverse assays, conflicting ProA-ProB requirements and preparation-dependent assemblies remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 12993143150019923c77e820eeda9067a12ede32.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PROSYN-PWY | data/pathways/l-proline-biosynthesis-i-from-l-glutamate.yaml | maintained | L-proline biosynthesis I (from L-glutamate) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PROSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PROSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PROSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PROSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PROSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PROSYN-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 2401.68s (0:40:01) =========== |
| just lint | passed | True | MetaCyc:PROSYN-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:PROSYN-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PROSYN-PWY | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch8/kgx | passed | True | MetaCyc:PROSYN-PWY | All 43 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PROSYN-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PROSYN-PWY.

ProA/ProB/ProC reference activities and cytoplasm annotations retain their evidence tier. ProB free-magnesium requirement is annotated, without inferring metal occupancy from supplementation. ProC NADH use remains an alternative annotation to the selected NADPH equation.

### Complete material chemistry

graph: supported. Targets: MetaCyc:PROSYN-PWY.

All four source steps and 19 material roles balance, including two protons in ProC reduction. Spontaneous semialdehyde cyclization is distinguished from enzymatic steps; human source-pathway evidence is not reused as bacterial evidence.

### Catalytic and cofactor support

evidence: supported. Targets: MetaCyc:PROSYN-PWY.

Preparation-specific ProB/ProC activity and ProB inhibition are supported. Hayzer and Newton ProA assays run in reverse. Smith resistant-source ProB is distinct from its wild-type-source fraction; Newton untagged ProB activity does not require ProA. Zhang proline feedback persists in a filament-disrupting mutant.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:PROSYN-PWY.

Every source reaction, material role and original endpoint is retained. Cofactor alternatives and spontaneous chemistry are explicit. Proposed protein channeling and assembly states are assessed as unresolved rather than added as fixed component or causal edges.

### Unresolved experimental scope

evidence: unknown. Targets: MetaCyc:PROSYN-PWY.

No obligatory ProA-ProB complex, substrate channeling, universal oligomer count or cellular filament assembly is established. Conflicting requirement/size estimates and reporting discrepancies are retained. Newton GP lifetime/diffusion calculations are not direct tracking.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PROSYN-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PROSYN-PWY; RHEA:14878; RHEA:19543; RHEA:28235; RHEA:14111; ChEBI255; Exact pathway and linked monomer XML, complete Rhea142 reaction-family/side/compound closure and independent chemical terms. | supports | All four source steps and 19 material roles balance, including two protons in ProC reduction. Spontaneous semialdehyde cyclization is distinguished from enzymatic steps; human source-pathway evidence is not reused as bacterial evidence. |
| identity | UniProtKB:P07004; UniProtKB:P0A7B5; UniProtKB:P0A9L8; Complete reviewed entries, exact MetaCyc cross-references, functional/cofactor/location comments, features and reference metadata. | supports | ProA/ProB/ProC reference activities and cytoplasm annotations retain their evidence tier. ProB free-magnesium requirement is annotated, without inferring metal occupancy from supplementation. ProC NADH use remains an alternative annotation to the selected NADPH equation. |
| primary | PMID:6319365; PMID:6296787; PMID:7035170; PMID:39514317; DOI:10.1002/agt2.70400; All original Smith 7-page and Deutch 14-page scans; Hayzer 5-page Wiley PDF; Newton complete JATS/Table1/six figures; Zhang 15-page Wiley PDF/eight figures/three tables. | supports | Preparation-specific ProB/ProC activity and ProB inhibition are supported. Hayzer and Newton ProA assays run in reverse. Smith resistant-source ProB is distinct from its wild-type-source fraction; Newton untagged ProB activity does not require ProA. Zhang proline feedback persists in a filament-disrupting mutant. |
| boundaries | Smith1984; Hayzer1982; Deutch1982; Newton2024; Zhang2026; Assay compositions, construct purification, assembly estimates, Table1/Fig5C in Newton and figure captions/tables in Zhang. | supports | No obligatory ProA-ProB complex, substrate channeling, universal oligomer count or cellular filament assembly is established. Conflicting requirement/size estimates and reporting discrepancies are retained. Newton GP lifetime/diffusion calculations are not direct tracking. |
| projection | data/pathways/l-proline-biosynthesis-i-from-l-glutamate.yaml; pages/records/MetaCyc_PROSYN-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 43 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/proline-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Newton and Zhang supplements were unavailable; Zhang full construct, host and residual tag status remain unresolved.
- Historical protein sequences are incompletely matched to modern reference entries; Smith resistant proB lesion is undefined.
- ProA kinetic measurements inspected here use the reverse reaction, not physiological forward constants.
- Newton Table1 specificity-ratio and Fig5C lower-row genotype labels conflict with other reported information.
- Zhang figure-caption colors conflict with plotted legends and introductory affinity wording conflicts with lower mutant Khalf values.
- Reported ProA/ProB/ProC assembly sizes and ProA-ProB requirement differ by preparation and assay; physiological structures remain unresolved.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All five selected microbial records were held unchanged during the required full suite. Four authority terms were added from independent ChEBI/Rhea snapshots and exact native UniProt queries; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T154222Z-proline-ecoli-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'E. coli proline biosynthesis: balanced route, ProB feedback and experimental
  preparation boundaries'
started_at: '2026-12-10T15:11:13Z'
finished_at: '2026-12-10T15:42:22Z'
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
summary: The four-step route preserves all 33 original endpoints, with 19 balanced
  material coefficients, four memberships and three intermediate handoffs. Qualified
  primary evidence supports ProB and ProC catalysis and ADP/proline inhibition of
  ProB; ProA reverse assays, conflicting ProA-ProB requirements and preparation-dependent
  assemblies remain explicit.
source:
  git_revision: 12993143150019923c77e820eeda9067a12ede32
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 9f83c5b114091ede47136d190133c0cd5f108fdf31f7344a87a01d986271401c
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 241daa811cb6cffa7bd2e413a980652b1630c7a5b65ed4a1a4459fa953a55c7e
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 406acd8400c8235d12fcf13480fe08b0adf6b11d57c567134f191a5f6cfd39e2
    role: context
  - path: data/pathways/l-proline-biosynthesis-i-from-l-glutamate.yaml
    sha256: c12051f91e4a07502081df25c333b6d0eaefe1182b02150dd8ce5cc530177074
    role: target
  - path: research/causal_graphs/2026-12-10/proline-ecoli-sources.json
    sha256: 72bcdf8a82de5eb547dae647f2cb77df0c30fa871b5648c25fa3eec93bd67589
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PROSYN-PWY
  path: data/pathways/l-proline-biosynthesis-i-from-l-glutamate.yaml
  kind: maintained
  label: L-proline biosynthesis I (from L-glutamate)
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-proline-biosynthesis-i-from-l-glutamate.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PROSYN-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PROSYN-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PROSYN-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PROSYN-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PROSYN-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PROSYN-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2401.68s (0:40:01) ===========
  target_ids:
  - MetaCyc:PROSYN-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PROSYN-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PROSYN-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:PROSYN-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch8/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch8/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 43 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PROSYN-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PROSYN-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PROSYN-PWY; RHEA:14878; RHEA:19543; RHEA:28235; RHEA:14111; ChEBI255
  locator: Exact pathway and linked monomer XML, complete Rhea142 reaction-family/side/compound
    closure and independent chemical terms.
  summary: All four source steps and 19 material roles balance, including two protons
    in ProC reduction. Spontaneous semialdehyde cyclization is distinguished from
    enzymatic steps; human source-pathway evidence is not reused as bacterial evidence.
  accessed_at: '2026-12-10T15:42:22Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P07004; UniProtKB:P0A7B5; UniProtKB:P0A9L8
  locator: Complete reviewed entries, exact MetaCyc cross-references, functional/cofactor/location
    comments, features and reference metadata.
  summary: ProA/ProB/ProC reference activities and cytoplasm annotations retain their
    evidence tier. ProB free-magnesium requirement is annotated, without inferring
    metal occupancy from supplementation. ProC NADH use remains an alternative annotation
    to the selected NADPH equation.
  accessed_at: '2026-12-10T15:42:22Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:6319365; PMID:6296787; PMID:7035170; PMID:39514317; DOI:10.1002/agt2.70400
  locator: All original Smith 7-page and Deutch 14-page scans; Hayzer 5-page Wiley
    PDF; Newton complete JATS/Table1/six figures; Zhang 15-page Wiley PDF/eight figures/three
    tables.
  summary: Preparation-specific ProB/ProC activity and ProB inhibition are supported.
    Hayzer and Newton ProA assays run in reverse. Smith resistant-source ProB is distinct
    from its wild-type-source fraction; Newton untagged ProB activity does not require
    ProA. Zhang proline feedback persists in a filament-disrupting mutant.
  accessed_at: '2026-12-10T15:42:22Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: Smith1984; Hayzer1982; Deutch1982; Newton2024; Zhang2026
  locator: Assay compositions, construct purification, assembly estimates, Table1/Fig5C
    in Newton and figure captions/tables in Zhang.
  summary: No obligatory ProA-ProB complex, substrate channeling, universal oligomer
    count or cellular filament assembly is established. Conflicting requirement/size
    estimates and reporting discrepancies are retained. Newton GP lifetime/diffusion
    calculations are not direct tracking.
  accessed_at: '2026-12-10T15:42:22Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-proline-biosynthesis-i-from-l-glutamate.yaml; pages/records/MetaCyc_PROSYN-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T15:42:22Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 43 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/proline-ecoli-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T15:42:22Z'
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
  summary: ProA/ProB/ProC reference activities and cytoplasm annotations retain their
    evidence tier. ProB free-magnesium requirement is annotated, without inferring
    metal occupancy from supplementation. ProC NADH use remains an alternative annotation
    to the selected NADPH equation.
  evidence_ids:
  - identity
  - primary
  dimensions:
  - name: taxon_condition
    value: E. coli reference entries are separate from Smith BRL806/BRL1945, Hayzer
      CSH52, Newton engineered BL21 and Deutch BRL1945 preparations; Zhang expression
      host unresolved.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All four source steps and 19 material roles balance, including two protons
      in ProC reduction. Spontaneous semialdehyde cyclization is distinguished from
      enzymatic steps; human source-pathway evidence is not reused as bacterial evidence.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Every source reaction, material role and original endpoint is retained.
      Cofactor alternatives and spontaneous chemistry are explicit. Proposed protein
      channeling and assembly states are assessed as unresolved rather than added
      as fixed component or causal edges.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, measured biochemical activities, genetic contributions
      and unresolved interpretations are distinguished.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PROSYN-PWY
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All four source steps and 19 material roles balance, including two protons
    in ProC reduction. Spontaneous semialdehyde cyclization is distinguished from
    enzymatic steps; human source-pathway evidence is not reused as bacterial evidence.
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: E. coli reference entries are separate from Smith BRL806/BRL1945, Hayzer
      CSH52, Newton engineered BL21 and Deutch BRL1945 preparations; Zhang expression
      host unresolved.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All four source steps and 19 material roles balance, including two protons
      in ProC reduction. Spontaneous semialdehyde cyclization is distinguished from
      enzymatic steps; human source-pathway evidence is not reused as bacterial evidence.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Every source reaction, material role and original endpoint is retained.
      Cofactor alternatives and spontaneous chemistry are explicit. Proposed protein
      channeling and assembly states are assessed as unresolved rather than added
      as fixed component or causal edges.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, measured biochemical activities, genetic contributions
      and unresolved interpretations are distinguished.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PROSYN-PWY
- assessment_id: causality
  area: evidence
  topic: Catalytic and cofactor support
  outcome: supported
  summary: Preparation-specific ProB/ProC activity and ProB inhibition are supported.
    Hayzer and Newton ProA assays run in reverse. Smith resistant-source ProB is distinct
    from its wild-type-source fraction; Newton untagged ProB activity does not require
    ProA. Zhang proline feedback persists in a filament-disrupting mutant.
  evidence_ids:
  - primary
  - identity
  dimensions:
  - name: taxon_condition
    value: E. coli reference entries are separate from Smith BRL806/BRL1945, Hayzer
      CSH52, Newton engineered BL21 and Deutch BRL1945 preparations; Zhang expression
      host unresolved.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All four source steps and 19 material roles balance, including two protons
      in ProC reduction. Spontaneous semialdehyde cyclization is distinguished from
      enzymatic steps; human source-pathway evidence is not reused as bacterial evidence.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Every source reaction, material role and original endpoint is retained.
      Cofactor alternatives and spontaneous chemistry are explicit. Proposed protein
      channeling and assembly states are assessed as unresolved rather than added
      as fixed component or causal edges.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, measured biochemical activities, genetic contributions
      and unresolved interpretations are distinguished.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PROSYN-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: Every source reaction, material role and original endpoint is retained.
    Cofactor alternatives and spontaneous chemistry are explicit. Proposed protein
    channeling and assembly states are assessed as unresolved rather than added as
    fixed component or causal edges.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: E. coli reference entries are separate from Smith BRL806/BRL1945, Hayzer
      CSH52, Newton engineered BL21 and Deutch BRL1945 preparations; Zhang expression
      host unresolved.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All four source steps and 19 material roles balance, including two protons
      in ProC reduction. Spontaneous semialdehyde cyclization is distinguished from
      enzymatic steps; human source-pathway evidence is not reused as bacterial evidence.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Every source reaction, material role and original endpoint is retained.
      Cofactor alternatives and spontaneous chemistry are explicit. Proposed protein
      channeling and assembly states are assessed as unresolved rather than added
      as fixed component or causal edges.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, measured biochemical activities, genetic contributions
      and unresolved interpretations are distinguished.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PROSYN-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: No obligatory ProA-ProB complex, substrate channeling, universal oligomer
    count or cellular filament assembly is established. Conflicting requirement/size
    estimates and reporting discrepancies are retained. Newton GP lifetime/diffusion
    calculations are not direct tracking.
  evidence_ids:
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: E. coli reference entries are separate from Smith BRL806/BRL1945, Hayzer
      CSH52, Newton engineered BL21 and Deutch BRL1945 preparations; Zhang expression
      host unresolved.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All four source steps and 19 material roles balance, including two protons
      in ProC reduction. Spontaneous semialdehyde cyclization is distinguished from
      enzymatic steps; human source-pathway evidence is not reused as bacterial evidence.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Every source reaction, material role and original endpoint is retained.
      Cofactor alternatives and spontaneous chemistry are explicit. Proposed protein
      channeling and assembly states are assessed as unresolved rather than added
      as fixed component or causal edges.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, measured biochemical activities, genetic contributions
      and unresolved interpretations are distinguished.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PROSYN-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PROSYN-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Newton and Zhang supplements were unavailable; Zhang full construct, host and residual
  tag status remain unresolved.
- Historical protein sequences are incompletely matched to modern reference entries;
  Smith resistant proB lesion is undefined.
- ProA kinetic measurements inspected here use the reverse reaction, not physiological
  forward constants.
- Newton Table1 specificity-ratio and Fig5C lower-row genotype labels conflict with
  other reported information.
- Zhang figure-caption colors conflict with plotted legends and introductory affinity
  wording conflicts with lower mutant Khalf values.
- Reported ProA/ProB/ProC assembly sizes and ProA-ProB requirement differ by preparation
  and assay; physiological structures remain unresolved.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All five selected microbial records were held unchanged during the required full
  suite. Four authority terms were added from independent ChEBI/Rhea snapshots and
  exact native UniProt queries; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
