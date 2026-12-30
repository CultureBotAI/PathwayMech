# Scientific self-review of S-methyl-5-thio-α-D-ribose 1-phosphate degradation III

- Review: 20261211T154945Z-methylthioribose-anaerobic-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T14:54:17Z
- Finished UTC: 2026-12-11T15:49:45Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Forty-four bacterial edges retain the native DHAP–ethylene pathway with balanced molecular chemistry, explicit putative/carrier limits and preparation-specific primary evidence. Current protein and structural evidence strengthen support without assigning an unknown aldehyde reductase or physiological electron donor.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 239e694c01207d4d69a62aeb278c3ebda333de06.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-8132 | data/pathways/s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii.yaml | maintained | S-methyl-5-thio-α-D-ribose 1-phosphate degradation III |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-8132 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-8132 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-8132 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-8132 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-8132 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-8132 | ========== 8251 passed, 3 skipped, 12 warnings in 2886.44s (0:48:06) =========== |
| just lint | passed | True | MetaCyc:PWY-8132 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-8132 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-8132 | 9 exact source-element locator comments refreshed; all mapping identities and every other export byte preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch36/kgx | passed | True | MetaCyc:PWY-8132 | All 44 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-8132 | No whitespace errors. |

## Scientific And Domain Assessments

### Exact identity and experimental scope

identity: supported. Targets: MetaCyc:PWY-8132.

Six exact current R. rubrum protein entries retain source-strain identity, sequence and locus scope. Five are reviewed; Oah Q2RWB7 remains unreviewed with automated PLP support. Historical MarD/K/H subassemblies are not replaced by the tagged cryoEM encounter complex. Database organism fields are not experimental assay qualifiers.

### Material chemistry and source correspondence

graph: supported. Targets: MetaCyc:PWY-8132.

Five native reactions and all twenty-nine participants remain unchanged. Fifteen molecular roles balance; seven Mar carrier roles retain a formal two-electron/proton equation without a known physiological donor. Three Rhea correspondences are exact; Mar is a related carrier-limited equation. The aldehyde reduction is an exact native YES-PUTATIVE MetaCyc equation and has no Rhea aminotransferase citation.

### Edge-specific experimental support

evidence: supported. Targets: MetaCyc:PWY-8132.

Native isotope feeding and deletion/complementation, purified recombinant Ald2 assays, recombinant Mar metal/structural reconstitution and the 2026 engineered family survey are distinguished. The 2017 analytical yeast ADH/NADH reagent does not identify the bacterial reductase. Main original figures were read within the exact scientific-reading receipt; 2025 tagged constructs and 2026 activity thresholds do not expand the native complete-pathway taxa.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:PWY-8132.

All44 original edge endpoints and predicates, five reactions, twenty-nine participants and twenty source mappings remain. Twenty-two native material roles and four shared-intermediate handoffs were reconciled. All93 baseline source objects were recovered; six protein references were refreshed. Twenty database/reference-organism assay qualifiers were removed while primary experimental qualifiers remain.

### Unresolved biochemical and source scope

evidence: unknown. Targets: MetaCyc:PWY-8132.

Native aldehyde reductase/coenzyme, Mar electron donor and ATP stoichiometry remain unresolved. The 2012 SI and some later figures/supporting files were unavailable or uninspected; older kinetic and locus-transcription defects stay qualified. The 2026 construct inventory is not a gas raw-data table and was not exhaustively sequence-translated.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-8132.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY-8132 and exact native reaction/protein/chemical objects; UniProtKB:Q2RXI0/Q2RXI1/Q2RWB7/Q2RW96/Q2RW97/Q2RW98; Rhea142/ChEBI255; PMID:23042035,29133429,29636438,31950558,32855335,41140912,42836650; Exact registered source bytes; hash-bound scientific-reading receipts; all14 native reaction correspondences; current sequence/structure mappings; specified original figures and scoped supplements. | supports | Five native reactions and all twenty-nine participants remain unchanged. Fifteen molecular roles balance; seven Mar carrier roles retain a formal two-electron/proton equation without a known physiological donor. Three Rhea correspondences are exact; Mar is a related carrier-limited equation. The aldehyde reduction is an exact native YES-PUTATIVE MetaCyc equation and has no Rhea aminotransferase citation. |
| identity | MetaCyc:PWY-8132 and exact native reaction/protein/chemical objects; UniProtKB:Q2RXI0/Q2RXI1/Q2RWB7/Q2RW96/Q2RW97/Q2RW98; Rhea142/ChEBI255; PMID:23042035,29133429,29636438,31950558,32855335,41140912,42836650; Exact registered source bytes; hash-bound scientific-reading receipts; all14 native reaction correspondences; current sequence/structure mappings; specified original figures and scoped supplements. | supports | Six exact current R. rubrum protein entries retain source-strain identity, sequence and locus scope. Five are reviewed; Oah Q2RWB7 remains unreviewed with automated PLP support. Historical MarD/K/H subassemblies are not replaced by the tagged cryoEM encounter complex. Database organism fields are not experimental assay qualifiers. |
| primary | MetaCyc:PWY-8132 and exact native reaction/protein/chemical objects; UniProtKB:Q2RXI0/Q2RXI1/Q2RWB7/Q2RW96/Q2RW97/Q2RW98; Rhea142/ChEBI255; PMID:23042035,29133429,29636438,31950558,32855335,41140912,42836650; Exact registered source bytes; hash-bound scientific-reading receipts; all14 native reaction correspondences; current sequence/structure mappings; specified original figures and scoped supplements. | supports | Native isotope feeding and deletion/complementation, purified recombinant Ald2 assays, recombinant Mar metal/structural reconstitution and the 2026 engineered family survey are distinguished. The 2017 analytical yeast ADH/NADH reagent does not identify the bacterial reductase. Main original figures were read within the exact scientific-reading receipt; 2025 tagged constructs and 2026 activity thresholds do not expand the native complete-pathway taxa. |
| boundaries | MetaCyc:PWY-8132 and exact native reaction/protein/chemical objects; UniProtKB:Q2RXI0/Q2RXI1/Q2RWB7/Q2RW96/Q2RW97/Q2RW98; Rhea142/ChEBI255; PMID:23042035,29133429,29636438,31950558,32855335,41140912,42836650; Exact registered source bytes; hash-bound scientific-reading receipts; all14 native reaction correspondences; current sequence/structure mappings; specified original figures and scoped supplements. | supports | Native aldehyde reductase/coenzyme, Mar electron donor and ATP stoichiometry remain unresolved. The 2012 SI and some later figures/supporting files were unavailable or uninspected; older kinetic and locus-transcription defects stay qualified. The 2026 construct inventory is not a gas raw-data table and was not exhaustively sequence-translated. |
| projection | data/pathways/s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii.yaml; pages/records/MetaCyc_PWY-8132.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 44 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/methylthioribose-anaerobic-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Native aldehyde reductase and physiological coenzyme are unknown; a formal NADH equation is not a demonstrated protein-specific mechanism.
- Mar physiological electron donor and ATP stoichiometry remain unknown; source ferredoxin and generic AH2/A equations are not exact carrier equivalents.
- 2012 detailed SI remains unavailable; old kinetics, construct details and native transcription defects retain their existing qualifications.
- 2026 supplementary construct sequences have not been exhaustively translated or audited; no sequence-specific new biological equivalence is asserted.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. One hundred thirty-three edges retain all original endpoints and predicates and add seven yeast chemical handoffs. Thirty-four molecular material roles, twenty-three bounded generic/carrier roles and eleven handoffs were inspected. Native protonation, putative reduction, compartment limits and experimental constructs remain explicit. Ten exact Rhea master authorities were added; biological nodes and mappings are unchanged.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T154945Z-methylthioribose-anaerobic-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of S-methyl-5-thio-α-D-ribose 1-phosphate degradation
  III
started_at: '2026-12-11T14:54:17Z'
finished_at: '2026-12-11T15:49:45Z'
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
summary: Forty-four bacterial edges retain the native DHAP–ethylene pathway with balanced
  molecular chemistry, explicit putative/carrier limits and preparation-specific primary
  evidence. Current protein and structural evidence strengthen support without assigning
  an unknown aldehyde reductase or physiological electron donor.
source:
  git_revision: 239e694c01207d4d69a62aeb278c3ebda333de06
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 88036715a12291b357d603b338ff84b71be4aa7a85f20b12116aeb27c605d157
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: dd3b900424421d56f34b8b2b32d2b0221ad3fc127faf6fdbef84774d6de80628
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 4d0bd1cd6c31e02d1936472f1f82befcd93d09f8166463b7bda8161dfbf6f150
    role: context
  - path: data/pathways/s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii.yaml
    sha256: 70aab6ba5e78d2dc11f8a1d1632729b27b93bf544c176283ab2dfa640d7eb14e
    role: target
  - path: research/causal_graphs/2026-12-10/methylthioribose-anaerobic-sources.json
    sha256: 085e158112d88338e055fff192d76cfc9f98da627d9fab5c1826eda34f2f49ac
    role: context
  - path: research/causal_graphs/2026-12-10/thirty-sixth-batch-authority-additions.json
    sha256: ee4db72b967cefee8bd039355c42708ca1577b8c17ecf063bf9d2ffcb767a611
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-8132
  path: data/pathways/s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii.yaml
  label: S-methyl-5-thio-α-D-ribose 1-phosphate degradation III
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-8132
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-8132
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-8132
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-8132
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-8132
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-8132
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2886.44s (0:48:06) ===========
  target_ids:
  - MetaCyc:PWY-8132
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-8132
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-8132
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: 9 exact source-element locator comments refreshed; all mapping identities
    and every other export byte preserved.
  target_ids:
  - MetaCyc:PWY-8132
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch36/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch36/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 44 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-8132
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-8132
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PWY-8132 and exact native reaction/protein/chemical objects;
    UniProtKB:Q2RXI0/Q2RXI1/Q2RWB7/Q2RW96/Q2RW97/Q2RW98; Rhea142/ChEBI255; PMID:23042035,29133429,29636438,31950558,32855335,41140912,42836650
  locator: Exact registered source bytes; hash-bound scientific-reading receipts;
    all14 native reaction correspondences; current sequence/structure mappings; specified
    original figures and scoped supplements.
  summary: Five native reactions and all twenty-nine participants remain unchanged.
    Fifteen molecular roles balance; seven Mar carrier roles retain a formal two-electron/proton
    equation without a known physiological donor. Three Rhea correspondences are exact;
    Mar is a related carrier-limited equation. The aldehyde reduction is an exact
    native YES-PUTATIVE MetaCyc equation and has no Rhea aminotransferase citation.
  accessed_at: '2026-12-11T15:49:45Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:PWY-8132 and exact native reaction/protein/chemical objects;
    UniProtKB:Q2RXI0/Q2RXI1/Q2RWB7/Q2RW96/Q2RW97/Q2RW98; Rhea142/ChEBI255; PMID:23042035,29133429,29636438,31950558,32855335,41140912,42836650
  locator: Exact registered source bytes; hash-bound scientific-reading receipts;
    all14 native reaction correspondences; current sequence/structure mappings; specified
    original figures and scoped supplements.
  summary: Six exact current R. rubrum protein entries retain source-strain identity,
    sequence and locus scope. Five are reviewed; Oah Q2RWB7 remains unreviewed with
    automated PLP support. Historical MarD/K/H subassemblies are not replaced by the
    tagged cryoEM encounter complex. Database organism fields are not experimental
    assay qualifiers.
  accessed_at: '2026-12-11T15:49:45Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:PWY-8132 and exact native reaction/protein/chemical objects;
    UniProtKB:Q2RXI0/Q2RXI1/Q2RWB7/Q2RW96/Q2RW97/Q2RW98; Rhea142/ChEBI255; PMID:23042035,29133429,29636438,31950558,32855335,41140912,42836650
  locator: Exact registered source bytes; hash-bound scientific-reading receipts;
    all14 native reaction correspondences; current sequence/structure mappings; specified
    original figures and scoped supplements.
  summary: Native isotope feeding and deletion/complementation, purified recombinant
    Ald2 assays, recombinant Mar metal/structural reconstitution and the 2026 engineered
    family survey are distinguished. The 2017 analytical yeast ADH/NADH reagent does
    not identify the bacterial reductase. Main original figures were read within the
    exact scientific-reading receipt; 2025 tagged constructs and 2026 activity thresholds
    do not expand the native complete-pathway taxa.
  accessed_at: '2026-12-11T15:49:45Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:PWY-8132 and exact native reaction/protein/chemical objects;
    UniProtKB:Q2RXI0/Q2RXI1/Q2RWB7/Q2RW96/Q2RW97/Q2RW98; Rhea142/ChEBI255; PMID:23042035,29133429,29636438,31950558,32855335,41140912,42836650
  locator: Exact registered source bytes; hash-bound scientific-reading receipts;
    all14 native reaction correspondences; current sequence/structure mappings; specified
    original figures and scoped supplements.
  summary: Native aldehyde reductase/coenzyme, Mar electron donor and ATP stoichiometry
    remain unresolved. The 2012 SI and some later figures/supporting files were unavailable
    or uninspected; older kinetic and locus-transcription defects stay qualified.
    The 2026 construct inventory is not a gas raw-data table and was not exhaustively
    sequence-translated.
  accessed_at: '2026-12-11T15:49:45Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii.yaml;
    pages/records/MetaCyc_PWY-8132.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T15:49:45Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 44 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/methylthioribose-anaerobic-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T15:49:45Z'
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
  summary: Six exact current R. rubrum protein entries retain source-strain identity,
    sequence and locus scope. Five are reviewed; Oah Q2RWB7 remains unreviewed with
    automated PLP support. Historical MarD/K/H subassemblies are not replaced by the
    tagged cryoEM encounter complex. Database organism fields are not experimental
    assay qualifiers.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY-8132
- assessment_id: material
  area: graph
  topic: Material chemistry and source correspondence
  outcome: supported
  summary: Five native reactions and all twenty-nine participants remain unchanged.
    Fifteen molecular roles balance; seven Mar carrier roles retain a formal two-electron/proton
    equation without a known physiological donor. Three Rhea correspondences are exact;
    Mar is a related carrier-limited equation. The aldehyde reduction is an exact
    native YES-PUTATIVE MetaCyc equation and has no Rhea aminotransferase citation.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY-8132
- assessment_id: causality
  area: evidence
  topic: Edge-specific experimental support
  outcome: supported
  summary: Native isotope feeding and deletion/complementation, purified recombinant
    Ald2 assays, recombinant Mar metal/structural reconstitution and the 2026 engineered
    family survey are distinguished. The 2017 analytical yeast ADH/NADH reagent does
    not identify the bacterial reductase. Main original figures were read within the
    exact scientific-reading receipt; 2025 tagged constructs and 2026 activity thresholds
    do not expand the native complete-pathway taxa.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PWY-8132
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All44 original edge endpoints and predicates, five reactions, twenty-nine
    participants and twenty source mappings remain. Twenty-two native material roles
    and four shared-intermediate handoffs were reconciled. All93 baseline source objects
    were recovered; six protein references were refreshed. Twenty database/reference-organism
    assay qualifiers were removed while primary experimental qualifiers remain.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: R. rubrum native physiological scope; separate recombinant E. coli and
      engineered R. capsulatus/R. rubrum preparations. Reference locus identities
      are not exact historical construct identities.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Five native reactions and all twenty-nine participants remain unchanged.
      Fifteen molecular roles balance; seven Mar carrier roles retain a formal two-electron/proton
      equation without a known physiological donor. Three Rhea correspondences are
      exact; Mar is a related carrier-limited equation. The aldehyde reduction is
      an exact native YES-PUTATIVE MetaCyc equation and has no Rhea aminotransferase
      citation.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All44 original edge endpoints and predicates, five reactions, twenty-nine
      participants and twenty source mappings remain. Twenty-two native material roles
      and four shared-intermediate handoffs were reconciled. All93 baseline source
      objects were recovered; six protein references were refreshed. Twenty database/reference-organism
      assay qualifiers were removed while primary experimental qualifiers remain.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Genetic physiology, crude-extract or purified assays, structure, model
      assertions and inferred annotation retain distinct scope.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY-8132
- assessment_id: limits
  area: evidence
  topic: Unresolved biochemical and source scope
  outcome: unknown
  summary: Native aldehyde reductase/coenzyme, Mar electron donor and ATP stoichiometry
    remain unresolved. The 2012 SI and some later figures/supporting files were unavailable
    or uninspected; older kinetic and locus-transcription defects stay qualified.
    The 2026 construct inventory is not a gas raw-data table and was not exhaustively
    sequence-translated.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PWY-8132
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-8132
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Native aldehyde reductase and physiological coenzyme are unknown; a formal NADH
  equation is not a demonstrated protein-specific mechanism.
- Mar physiological electron donor and ATP stoichiometry remain unknown; source ferredoxin
  and generic AH2/A equations are not exact carrier equivalents.
- 2012 detailed SI remains unavailable; old kinetics, construct details and native
  transcription defects retain their existing qualifications.
- 2026 supplementary construct sequences have not been exhaustively translated or
  audited; no sequence-specific new biological equivalence is asserted.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. One hundred thirty-three
  edges retain all original endpoints and predicates and add seven yeast chemical
  handoffs. Thirty-four molecular material roles, twenty-three bounded generic/carrier
  roles and eleven handoffs were inspected. Native protonation, putative reduction,
  compartment limits and experimental constructs remain explicit. Ten exact Rhea master
  authorities were added; biological nodes and mappings are unchanged.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
