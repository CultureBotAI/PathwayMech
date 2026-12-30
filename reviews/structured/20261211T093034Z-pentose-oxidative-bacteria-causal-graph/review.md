# Scientific self-review of the bacterial oxidative pentose-phosphate graph

- Review: 20261211T093034Z-pentose-oxidative-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T08:31:47Z
- Finished UTC: 2026-12-11T09:30:34Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Twenty-nine edges connect three balanced oxidative reactions through two exact material handoffs and three pathway memberships. E.coli reference annotations are separated from modified Zwf, crude-extract Pgl and native RW184 Gnd preparations; NADPH inhibition and cytosol annotations retain source-specific scope.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base bbfbe94655ba936a3ab9730d6d0ccc5187c09f1a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:OXIDATIVEPENT-PWY | data/pathways/pentose-phosphate-pathway-oxidative-branch-i.yaml | maintained | pentose phosphate pathway (oxidative branch) I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:OXIDATIVEPENT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:OXIDATIVEPENT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:OXIDATIVEPENT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:OXIDATIVEPENT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:OXIDATIVEPENT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:OXIDATIVEPENT-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 2737.68s (0:45:37) =========== |
| just lint | passed | True | MetaCyc:OXIDATIVEPENT-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:OXIDATIVEPENT-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:OXIDATIVEPENT-PWY | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch29/kgx | passed | True | MetaCyc:OXIDATIVEPENT-PWY | All 29 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:OXIDATIVEPENT-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and preparation identity

identity: supported. Targets: MetaCyc:OXIDATIVEPENT-PWY.

Current reviewed P00350, P0AC53 and P52697 identities and complete selected biological annotations were inspected. Native22.5 monomers explicitly bridge the accessions. RW184 native Gnd, BL21(DE3) thrombin-cleaved Zwf and DY378/MG1655 Pgl constructs remain distinct from exact current sequences.

### Complete material chemistry

graph: supported. Targets: MetaCyc:OXIDATIVEPENT-PWY.

All22 baseline facts remain accounted for. Fourteen material roles independently balance with Rhea142 and ChEBI255. Generic D-glucopyranose6-phosphate is not narrowed to beta from pathway prose. Three issued directions, two exact handoffs and three unchanged mappings preserve native identity.

### Catalysis and inhibition scope

evidence: supported. Targets: MetaCyc:OXIDATIVEPENT-PWY.

All14 original pages of PMID22519976, original Pgl scientific body and five figures, and all five scanned pages of PMID35519 were inspected. Direct NADPH inhibition of the modified Zwf preparation is represented; native Gnd NADP specificity and Pgl deletion/complementation evidence support their separate activities.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:OXIDATIVEPENT-PWY.

Complete76-line lossless draft projection,29edges,20references and all endpoint qualifiers read. Seven exact quote instances verified. Baseline19chemical/class/order facts plus3protein attributions remain; seven new membership/location/inhibition edges add no unsupported elementary chemistry.

### Unresolved preparation and source scope

evidence: unknown. Targets: MetaCyc:OXIDATIVEPENT-PWY.

Gnd dimer is supported by native biochemical/curated evidence but lacks a new separate complex node because the original authority service was unavailable and the22.5 proxy host fails strict new-authority parsing. The protein activity explicitly does not mean isolated-monomer sufficiency. Primary localization papers were not directly reread. Gnd FBP inhibition has preparation/anomer limits and is not added; Zwf physiological flux modeling is not measured flux. Historical exact donor/sequence identities and the2012 supplement remain unresolved.

### Native and generated agreement

representation: supported. Targets: MetaCyc:OXIDATIVEPENT-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:OXIDATIVEPENT-PWY; selected native22.5 protein/reaction frames; Rhea142; ChEBI255; UniProtKB:P00350/P0AC53/P52697; Complete selected original source objects and pinned replay. | supports | All22 baseline facts remain accounted for. Fourteen material roles independently balance with Rhea142 and ChEBI255. Generic D-glucopyranose6-phosphate is not narrowed to beta from pathway prose. Three issued directions, two exact handoffs and three unchanged mappings preserve native identity. |
| identity | MetaCyc:OXIDATIVEPENT-PWY; selected native22.5 protein/reaction frames; Rhea142; ChEBI255; UniProtKB:P00350/P0AC53/P52697; Complete selected original source objects and pinned replay. | supports | Current reviewed P00350, P0AC53 and P52697 identities and complete selected biological annotations were inspected. Native22.5 monomers explicitly bridge the accessions. RW184 native Gnd, BL21(DE3) thrombin-cleaved Zwf and DY378/MG1655 Pgl constructs remain distinct from exact current sequences. |
| primary | PMID:22519976; PMID:15576773; PMID:35519; Original Wiley PDF Figures1-7/Tables1-4/Methods; original PMC532434 scientific body and Figures1-5; original PMC218254 pages171-175. | supports | All14 original pages of PMID22519976, original Pgl scientific body and five figures, and all five scanned pages of PMID35519 were inspected. Direct NADPH inhibition of the modified Zwf preparation is represented; native Gnd NADP specificity and Pgl deletion/complementation evidence support their separate activities. |
| boundaries | PMID:22519976; PMID:15576773; PMID:35519; Original Wiley PDF Figures1-7/Tables1-4/Methods; original PMC532434 scientific body and Figures1-5; original PMC218254 pages171-175. | supports | Gnd dimer is supported by native biochemical/curated evidence but lacks a new separate complex node because the original authority service was unavailable and the22.5 proxy host fails strict new-authority parsing. The protein activity explicitly does not mean isolated-monomer sufficiency. Primary localization papers were not directly reread. Gnd FBP inhibition has preparation/anomer limits and is not added; Zwf physiological flux modeling is not measured flux. Historical exact donor/sequence identities and the2012 supplement remain unresolved. |
| projection | data/pathways/pentose-phosphate-pathway-oxidative-branch-i.yaml; pages/records/MetaCyc_OXIDATIVEPENT-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 29 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pentose-oxidative-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Gnd dimer is supported by native biochemical/curated evidence but lacks a new separate complex node because the original authority service was unavailable and the22.5 proxy host fails strict new-authority parsing. The protein activity explicitly does not mean isolated-monomer sufficiency. Primary localization papers were not directly reread. Gnd FBP inhibition has preparation/anomer limits and is not added; Zwf physiological flux modeling is not measured flux. Historical exact donor/sequence identities and the2012 supplement remain unresolved.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Sixty-seven graph edges preserve generic versus beta-specific glucose chemistry, thirty-four balanced material roles, six handoffs and four unchanged source mappings. No new authority terms were needed. All primary preparation and inference limits remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T093034Z-pentose-oxidative-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of the bacterial oxidative pentose-phosphate graph
started_at: '2026-12-11T08:31:47Z'
finished_at: '2026-12-11T09:30:34Z'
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
summary: Twenty-nine edges connect three balanced oxidative reactions through two
  exact material handoffs and three pathway memberships. E.coli reference annotations
  are separated from modified Zwf, crude-extract Pgl and native RW184 Gnd preparations;
  NADPH inhibition and cytosol annotations retain source-specific scope.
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
  - path: data/pathways/pentose-phosphate-pathway-oxidative-branch-i.yaml
    sha256: 6b45e88bdcee7fece7bc350c4fc5d9adccf424410e45a1d15d4ac29b04335e53
    role: target
  - path: research/causal_graphs/2026-12-10/pentose-oxidative-bacteria-sources.json
    sha256: 4f31cef3bf192113b3f58e0a35b0e88ec43459e44aedfd1c85fee3f61152e360
    role: context
  - path: research/causal_graphs/2026-12-10/twenty-ninth-batch-authority-additions.json
    sha256: e79a716a67e4d3c79035660577b606257b37efadf90974ce620cf8952c72e8f0
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:OXIDATIVEPENT-PWY
  path: data/pathways/pentose-phosphate-pathway-oxidative-branch-i.yaml
  label: pentose phosphate pathway (oxidative branch) I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pentose-phosphate-pathway-oxidative-branch-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:OXIDATIVEPENT-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:OXIDATIVEPENT-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:OXIDATIVEPENT-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:OXIDATIVEPENT-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:OXIDATIVEPENT-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:OXIDATIVEPENT-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2737.68s (0:45:37) ===========
  target_ids:
  - MetaCyc:OXIDATIVEPENT-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:OXIDATIVEPENT-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:OXIDATIVEPENT-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:OXIDATIVEPENT-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch29/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch29/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 29 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:OXIDATIVEPENT-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:OXIDATIVEPENT-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:OXIDATIVEPENT-PWY; selected native22.5 protein/reaction frames;
    Rhea142; ChEBI255; UniProtKB:P00350/P0AC53/P52697
  locator: Complete selected original source objects and pinned replay.
  summary: All22 baseline facts remain accounted for. Fourteen material roles independently
    balance with Rhea142 and ChEBI255. Generic D-glucopyranose6-phosphate is not narrowed
    to beta from pathway prose. Three issued directions, two exact handoffs and three
    unchanged mappings preserve native identity.
  accessed_at: '2026-12-11T09:30:34Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:OXIDATIVEPENT-PWY; selected native22.5 protein/reaction frames;
    Rhea142; ChEBI255; UniProtKB:P00350/P0AC53/P52697
  locator: Complete selected original source objects and pinned replay.
  summary: Current reviewed P00350, P0AC53 and P52697 identities and complete selected
    biological annotations were inspected. Native22.5 monomers explicitly bridge the
    accessions. RW184 native Gnd, BL21(DE3) thrombin-cleaved Zwf and DY378/MG1655
    Pgl constructs remain distinct from exact current sequences.
  accessed_at: '2026-12-11T09:30:34Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:22519976; PMID:15576773; PMID:35519
  locator: Original Wiley PDF Figures1-7/Tables1-4/Methods; original PMC532434 scientific
    body and Figures1-5; original PMC218254 pages171-175.
  summary: All14 original pages of PMID22519976, original Pgl scientific body and
    five figures, and all five scanned pages of PMID35519 were inspected. Direct NADPH
    inhibition of the modified Zwf preparation is represented; native Gnd NADP specificity
    and Pgl deletion/complementation evidence support their separate activities.
  accessed_at: '2026-12-11T09:30:34Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:22519976; PMID:15576773; PMID:35519
  locator: Original Wiley PDF Figures1-7/Tables1-4/Methods; original PMC532434 scientific
    body and Figures1-5; original PMC218254 pages171-175.
  summary: Gnd dimer is supported by native biochemical/curated evidence but lacks
    a new separate complex node because the original authority service was unavailable
    and the22.5 proxy host fails strict new-authority parsing. The protein activity
    explicitly does not mean isolated-monomer sufficiency. Primary localization papers
    were not directly reread. Gnd FBP inhibition has preparation/anomer limits and
    is not added; Zwf physiological flux modeling is not measured flux. Historical
    exact donor/sequence identities and the2012 supplement remain unresolved.
  accessed_at: '2026-12-11T09:30:34Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/pentose-phosphate-pathway-oxidative-branch-i.yaml; pages/records/MetaCyc_OXIDATIVEPENT-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T09:30:34Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 29 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pentose-oxidative-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T09:30:34Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Reference and preparation identity
  outcome: supported
  summary: Current reviewed P00350, P0AC53 and P52697 identities and complete selected
    biological annotations were inspected. Native22.5 monomers explicitly bridge the
    accessions. RW184 native Gnd, BL21(DE3) thrombin-cleaved Zwf and DY378/MG1655
    Pgl constructs remain distinct from exact current sequences.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:OXIDATIVEPENT-PWY
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All22 baseline facts remain accounted for. Fourteen material roles independently
    balance with Rhea142 and ChEBI255. Generic D-glucopyranose6-phosphate is not narrowed
    to beta from pathway prose. Three issued directions, two exact handoffs and three
    unchanged mappings preserve native identity.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:OXIDATIVEPENT-PWY
- assessment_id: causality
  area: evidence
  topic: Catalysis and inhibition scope
  outcome: supported
  summary: All14 original pages of PMID22519976, original Pgl scientific body and
    five figures, and all five scanned pages of PMID35519 were inspected. Direct NADPH
    inhibition of the modified Zwf preparation is represented; native Gnd NADP specificity
    and Pgl deletion/complementation evidence support their separate activities.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:OXIDATIVEPENT-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: Complete76-line lossless draft projection,29edges,20references and all
    endpoint qualifiers read. Seven exact quote instances verified. Baseline19chemical/class/order
    facts plus3protein attributions remain; seven new membership/location/inhibition
    edges add no unsupported elementary chemistry.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: K12 reference proteins, native RW184 Gnd, BL21(DE3) modified Zwf and MG1655
      deletion/complementation Pgl evidence retain their individual scope.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All22 baseline facts remain accounted for. Fourteen material roles independently
      balance with Rhea142 and ChEBI255. Generic D-glucopyranose6-phosphate is not
      narrowed to beta from pathway prose. Three issued directions, two exact handoffs
      and three unchanged mappings preserve native identity.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Complete76-line lossless draft projection,29edges,20references and all
      endpoint qualifiers read. Seven exact quote instances verified. Baseline19chemical/class/order
      facts plus3protein attributions remain; seven new membership/location/inhibition
      edges add no unsupported elementary chemistry.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Reference annotations, direct biochemical/genetic observations, structure
      and kinetic models retain separate evidence levels.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:OXIDATIVEPENT-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved preparation and source scope
  outcome: unknown
  summary: Gnd dimer is supported by native biochemical/curated evidence but lacks
    a new separate complex node because the original authority service was unavailable
    and the22.5 proxy host fails strict new-authority parsing. The protein activity
    explicitly does not mean isolated-monomer sufficiency. Primary localization papers
    were not directly reread. Gnd FBP inhibition has preparation/anomer limits and
    is not added; Zwf physiological flux modeling is not measured flux. Historical
    exact donor/sequence identities and the2012 supplement remain unresolved.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:OXIDATIVEPENT-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:OXIDATIVEPENT-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Gnd dimer is supported by native biochemical/curated evidence but lacks a new separate
  complex node because the original authority service was unavailable and the22.5
  proxy host fails strict new-authority parsing. The protein activity explicitly does
  not mean isolated-monomer sufficiency. Primary localization papers were not directly
  reread. Gnd FBP inhibition has preparation/anomer limits and is not added; Zwf physiological
  flux modeling is not measured flux. Historical exact donor/sequence identities and
  the2012 supplement remain unresolved.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Sixty-seven graph
  edges preserve generic versus beta-specific glucose chemistry, thirty-four balanced
  material roles, six handoffs and four unchanged source mappings. No new authority
  terms were needed. All primary preparation and inference limits remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
