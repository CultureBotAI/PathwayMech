# Scientific self-review of bacterial glucarate degradation

- Review: 20261211T092647Z-glucarate-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T08:31:37Z
- Finished UTC: 2026-12-11T09:26:47Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Fifty-two edges connect four native pathway events with five balanced reaction alternatives, four exact reference proteins, GarL hexamer composition and preparation-specific functional evidence. NADH and NADPH alternatives are not extra sequential steps. Native MG1655 and Klebsiella annotations remain distinct from experimental K-12 examples.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base bbfbe94655ba936a3ab9730d6d0ccc5187c09f1a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:GLUCARDEG-PWY | data/pathways/d-glucarate-degradation-i.yaml | maintained | D-glucarate degradation I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:GLUCARDEG-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:GLUCARDEG-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:GLUCARDEG-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:GLUCARDEG-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:GLUCARDEG-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:GLUCARDEG-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 2737.68s (0:45:37) =========== |
| just lint | passed | True | MetaCyc:GLUCARDEG-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:GLUCARDEG-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:GLUCARDEG-PWY | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch27/kgx | passed | True | MetaCyc:GLUCARDEG-PWY | All 52 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:GLUCARDEG-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:GLUCARDEG-PWY.

Reviewed K-12 GudD/P0AES2, GarL/P23522, GarR/P0ABQ2 and GarK/P23524 and native MG1655 joins were inspected. Native GarL has six subunits. Klebsiella aerogenes is an exact source-database organism annotation with an independently checked issuing taxonomy snapshot, not a newly inspected Klebsiella strain experiment.

### Material chemistry and source scope

graph: supported. Targets: MetaCyc:GLUCARDEG-PWY.

The full thirty-edge baseline and complete selected native pathway, reaction, protein and GarL assembly context were read. Twenty-one material roles balance independently with Rhea 142 and ChEBI 255. Five exact handoffs and five memberships preserve source orientation, including bidirectional native Rhea27729 versus pathway-selected27727. Generic tartronate semialdehyde is not equated with the adjacent galactarate record's historical (2R) species.

### Bounded primary causal evidence

evidence: supported. Targets: MetaCyc:GLUCARDEG-PWY.

Original GarL structural material supports hexamer composition; the proposed phosphate catalytic role is not adopted. GudD primary abstracts provide bounded characterization and magnesium context without complete construct or assay recipes. Engineered GarK growth selection supports 2-phosphoglycerate production. BW25113 GarL/GarR complementation supports pathway participation through acidification, not purified enzymatic chemistry.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:GLUCARDEG-PWY.

All thirty baseline edges have explicit dispositions; twenty-two added edges cover exact membership, reference activities, GarL composition, metal alternatives, functional assays and bounded taxa. All 52 edges, complete evidence and qualifiers and 30 references were read. Five primary quotation uses were checked against inspected source text.

### Unresolved source and experimental scope

evidence: unknown. Targets: MetaCyc:GLUCARDEG-PWY.

PMID9772162,10769114 and11513584 remain abstract-only after the legal access ladder. GarL historical CR63 metal alternatives remain reviewed annotation evidence. Homolog studies do not establish exact GarL residue chemistry; disputed phosphate catalysis is not adopted. Relative physiological NADH/NADPH use, native flux and exact equivalence of historical constructs remain unresolved.

### Native and generated agreement

representation: supported. Targets: MetaCyc:GLUCARDEG-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:GLUCARDEG-PWY; Rhea142; ChEBI255; reviewed UniProtKB entries; Complete selected native scientific objects and protein projections; hash-bound source replay. | supports | The full thirty-edge baseline and complete selected native pathway, reaction, protein and GarL assembly context were read. Twenty-one material roles balance independently with Rhea 142 and ChEBI 255. Five exact handoffs and five memberships preserve source orientation, including bidirectional native Rhea27729 versus pathway-selected27727. Generic tartronate semialdehyde is not equated with the adjacent galactarate record's historical (2R) species. |
| identity | MetaCyc:GLUCARDEG-PWY; Rhea142; ChEBI255; reviewed UniProtKB entries; Complete selected native scientific objects and protein projections; hash-bound source replay. | supports | Reviewed K-12 GudD/P0AES2, GarL/P23522, GarR/P0ABQ2 and GarK/P23524 and native MG1655 joins were inspected. Native GarL has six subunits. Klebsiella aerogenes is an exact source-database organism annotation with an independently checked issuing taxonomy snapshot, not a newly inspected Klebsiella strain experiment. |
| primary | PMID:9772162; PMID:10769114; PMID:11513584; PMID:10921867; PMID:25823014; PMID:39875389; Original Europe PMC metadata and abstracts for9772162/10769114/11513584; original PMC GarL scientific body/Table I and all four figures/eight panels; original JATS and all scientific tables/figures for25823014; original JATS and eight main figures for39875389. | supports | Original GarL structural material supports hexamer composition; the proposed phosphate catalytic role is not adopted. GudD primary abstracts provide bounded characterization and magnesium context without complete construct or assay recipes. Engineered GarK growth selection supports 2-phosphoglycerate production. BW25113 GarL/GarR complementation supports pathway participation through acidification, not purified enzymatic chemistry. |
| boundaries | PMID:9772162; PMID:10769114; PMID:11513584; PMID:10921867; PMID:25823014; PMID:39875389; Original Europe PMC metadata and abstracts for9772162/10769114/11513584; original PMC GarL scientific body/Table I and all four figures/eight panels; original JATS and all scientific tables/figures for25823014; original JATS and eight main figures for39875389. | supports | PMID9772162,10769114 and11513584 remain abstract-only after the legal access ladder. GarL historical CR63 metal alternatives remain reviewed annotation evidence. Homolog studies do not establish exact GarL residue chemistry; disputed phosphate catalysis is not adopted. Relative physiological NADH/NADPH use, native flux and exact equivalence of historical constructs remain unresolved. |
| projection | data/pathways/d-glucarate-degradation-i.yaml; pages/records/MetaCyc_GLUCARDEG-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 52 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/glucarate-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- PMID9772162,10769114 and11513584 remain abstract-only after the legal access ladder. GarL historical CR63 metal alternatives remain reviewed annotation evidence. Homolog studies do not establish exact GarL residue chemistry; disputed phosphate catalysis is not adopted. Relative physiological NADH/NADPH use, native flux and exact equivalence of historical constructs remain unresolved.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All ninety baseline facts have dispositions; 113 edges preserve explicit source and preparation scopes. Glucarate has twenty-one balanced material roles and five exact handoffs. Galactarate has eight balanced first/last-step roles; its historical middle-step and assembly objects remain evidence-limited. One exact GudD protein and one Klebsiella taxonomy authority were added; existing Rhea authorities were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T092647Z-glucarate-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of bacterial glucarate degradation
started_at: '2026-12-11T08:31:37Z'
finished_at: '2026-12-11T09:26:47Z'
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
summary: Fifty-two edges connect four native pathway events with five balanced reaction
  alternatives, four exact reference proteins, GarL hexamer composition and preparation-specific
  functional evidence. NADH and NADPH alternatives are not extra sequential steps.
  Native MG1655 and Klebsiella annotations remain distinct from experimental K-12
  examples.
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
  - path: data/pathways/d-glucarate-degradation-i.yaml
    sha256: a16907f2bbdb3c28641a7b7d755d57766a9e56b76bf435396438f12d4735dbd6
    role: target
  - path: research/causal_graphs/2026-12-10/glucarate-bacteria-sources.json
    sha256: 675dcc9a334cac470b7a8eb56926f25475965f778b17091c8e1b6431e34b55d6
    role: context
  - path: research/causal_graphs/2026-12-10/twenty-seventh-batch-authority-additions.json
    sha256: 89d673dd229cc4ddfdab184f1bbb3bbb8281595444cee20efd7a840b82546508
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:GLUCARDEG-PWY
  path: data/pathways/d-glucarate-degradation-i.yaml
  label: D-glucarate degradation I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/d-glucarate-degradation-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:GLUCARDEG-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GLUCARDEG-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GLUCARDEG-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GLUCARDEG-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GLUCARDEG-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GLUCARDEG-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2737.68s (0:45:37) ===========
  target_ids:
  - MetaCyc:GLUCARDEG-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:GLUCARDEG-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:GLUCARDEG-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:GLUCARDEG-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch27/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch27/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 52 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:GLUCARDEG-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:GLUCARDEG-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:GLUCARDEG-PWY; Rhea142; ChEBI255; reviewed UniProtKB entries
  locator: Complete selected native scientific objects and protein projections; hash-bound
    source replay.
  summary: The full thirty-edge baseline and complete selected native pathway, reaction,
    protein and GarL assembly context were read. Twenty-one material roles balance
    independently with Rhea 142 and ChEBI 255. Five exact handoffs and five memberships
    preserve source orientation, including bidirectional native Rhea27729 versus pathway-selected27727.
    Generic tartronate semialdehyde is not equated with the adjacent galactarate record's
    historical (2R) species.
  accessed_at: '2026-12-11T09:26:47Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:GLUCARDEG-PWY; Rhea142; ChEBI255; reviewed UniProtKB entries
  locator: Complete selected native scientific objects and protein projections; hash-bound
    source replay.
  summary: Reviewed K-12 GudD/P0AES2, GarL/P23522, GarR/P0ABQ2 and GarK/P23524 and
    native MG1655 joins were inspected. Native GarL has six subunits. Klebsiella aerogenes
    is an exact source-database organism annotation with an independently checked
    issuing taxonomy snapshot, not a newly inspected Klebsiella strain experiment.
  accessed_at: '2026-12-11T09:26:47Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:9772162; PMID:10769114; PMID:11513584; PMID:10921867; PMID:25823014;
    PMID:39875389
  locator: Original Europe PMC metadata and abstracts for9772162/10769114/11513584;
    original PMC GarL scientific body/Table I and all four figures/eight panels; original
    JATS and all scientific tables/figures for25823014; original JATS and eight main
    figures for39875389.
  summary: Original GarL structural material supports hexamer composition; the proposed
    phosphate catalytic role is not adopted. GudD primary abstracts provide bounded
    characterization and magnesium context without complete construct or assay recipes.
    Engineered GarK growth selection supports 2-phosphoglycerate production. BW25113
    GarL/GarR complementation supports pathway participation through acidification,
    not purified enzymatic chemistry.
  accessed_at: '2026-12-11T09:26:47Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:9772162; PMID:10769114; PMID:11513584; PMID:10921867; PMID:25823014;
    PMID:39875389
  locator: Original Europe PMC metadata and abstracts for9772162/10769114/11513584;
    original PMC GarL scientific body/Table I and all four figures/eight panels; original
    JATS and all scientific tables/figures for25823014; original JATS and eight main
    figures for39875389.
  summary: PMID9772162,10769114 and11513584 remain abstract-only after the legal access
    ladder. GarL historical CR63 metal alternatives remain reviewed annotation evidence.
    Homolog studies do not establish exact GarL residue chemistry; disputed phosphate
    catalysis is not adopted. Relative physiological NADH/NADPH use, native flux and
    exact equivalence of historical constructs remain unresolved.
  accessed_at: '2026-12-11T09:26:47Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/d-glucarate-degradation-i.yaml; pages/records/MetaCyc_GLUCARDEG-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T09:26:47Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 52 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/glucarate-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T09:26:47Z'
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
  summary: Reviewed K-12 GudD/P0AES2, GarL/P23522, GarR/P0ABQ2 and GarK/P23524 and
    native MG1655 joins were inspected. Native GarL has six subunits. Klebsiella aerogenes
    is an exact source-database organism annotation with an independently checked
    issuing taxonomy snapshot, not a newly inspected Klebsiella strain experiment.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:GLUCARDEG-PWY
- assessment_id: material
  area: graph
  topic: Material chemistry and source scope
  outcome: supported
  summary: The full thirty-edge baseline and complete selected native pathway, reaction,
    protein and GarL assembly context were read. Twenty-one material roles balance
    independently with Rhea 142 and ChEBI 255. Five exact handoffs and five memberships
    preserve source orientation, including bidirectional native Rhea27729 versus pathway-selected27727.
    Generic tartronate semialdehyde is not equated with the adjacent galactarate record's
    historical (2R) species.
  evidence_ids:
  - native
  - boundaries
  target_ids:
  - MetaCyc:GLUCARDEG-PWY
- assessment_id: causality
  area: evidence
  topic: Bounded primary causal evidence
  outcome: supported
  summary: Original GarL structural material supports hexamer composition; the proposed
    phosphate catalytic role is not adopted. GudD primary abstracts provide bounded
    characterization and magnesium context without complete construct or assay recipes.
    Engineered GarK growth selection supports 2-phosphoglycerate production. BW25113
    GarL/GarR complementation supports pathway participation through acidification,
    not purified enzymatic chemistry.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:GLUCARDEG-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All thirty baseline edges have explicit dispositions; twenty-two added
    edges cover exact membership, reference activities, GarL composition, metal alternatives,
    functional assays and bounded taxa. All 52 edges, complete evidence and qualifiers
    and 30 references were read. Five primary quotation uses were checked against
    inspected source text.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: K-12 reference proteins, native MG1655 and Klebsiella species annotations,
      historical CR63 biochemical context, engineered GarK selection and BW25113 induced
      complementation retain separate scope.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: The full thirty-edge baseline and complete selected native pathway, reaction,
      protein and GarL assembly context were read. Twenty-one material roles balance
      independently with Rhea 142 and ChEBI 255. Five exact handoffs and five memberships
      preserve source orientation, including bidirectional native Rhea27729 versus
      pathway-selected27727. Generic tartronate semialdehyde is not equated with the
      adjacent galactarate record's historical (2R) species.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All thirty baseline edges have explicit dispositions; twenty-two added
      edges cover exact membership, reference activities, GarL composition, metal
      alternatives, functional assays and bounded taxa. All 52 edges, complete evidence
      and qualifiers and 30 references were read. Five primary quotation uses were
      checked against inspected source text.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Source database assertions, reviewed annotations, primary observations
      and mechanistic proposals remain distinct.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:GLUCARDEG-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved source and experimental scope
  outcome: unknown
  summary: PMID9772162,10769114 and11513584 remain abstract-only after the legal access
    ladder. GarL historical CR63 metal alternatives remain reviewed annotation evidence.
    Homolog studies do not establish exact GarL residue chemistry; disputed phosphate
    catalysis is not adopted. Relative physiological NADH/NADPH use, native flux and
    exact equivalence of historical constructs remain unresolved.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:GLUCARDEG-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:GLUCARDEG-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- PMID9772162,10769114 and11513584 remain abstract-only after the legal access ladder.
  GarL historical CR63 metal alternatives remain reviewed annotation evidence. Homolog
  studies do not establish exact GarL residue chemistry; disputed phosphate catalysis
  is not adopted. Relative physiological NADH/NADPH use, native flux and exact equivalence
  of historical constructs remain unresolved.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All ninety baseline
  facts have dispositions; 113 edges preserve explicit source and preparation scopes.
  Glucarate has twenty-one balanced material roles and five exact handoffs. Galactarate
  has eight balanced first/last-step roles; its historical middle-step and assembly
  objects remain evidence-limited. One exact GudD protein and one Klebsiella taxonomy
  authority were added; existing Rhea authorities were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
