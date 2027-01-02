# Yeast GABA degradation: complete material accounting and primary construct scope

- Review: 20261210T122028Z-gaba-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T11:40:38Z
- Finished UTC: 2026-12-10T12:20:28Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The two-step source graph now balances GABA transamination and NAD/NADP-dependent succinate-semialdehyde oxidation. Primary catalysis, native PLP dependence and inhibitor edges retain the tested protein preparations and assay conditions.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base beb8ed6432ecfbc931b13b23f33b9642799c037d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY | data/pathways/4-aminobutyrate-degradation.yaml | maintained | 4-aminobutyrate degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 2644.80s (0:44:04) =========== |
| just lint | passed | True | gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch4/kgx | passed | True | gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY | All 30 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference versus tested proteins

identity: supported. Targets: gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY.

S288C reference identities are correct and qualified NRRL Y-12632/W303-1A/Sigma1278b preparations remain explicit.

### Cofactor alternatives and intermediate handoff

graph: supported. Targets: gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY.

All source reaction participants and coefficients are complete; generic NAD(P) chemistry is checked through both molecular alternatives.

### Primary activity, PLP and inhibition

evidence: supported. Targets: gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY.

Construct-qualified primary edges support each enzyme activity, native PLP dependence and concentration-specific inhibition. Assay coupling reagents are not pathway reactants.

### Two-step source coverage

graph: supported. Targets: gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY.

Both defined reactions, memberships and the exact shared intermediate are represented. Detailed Uga2 mechanism, exact tag sequence and physiological regulation remain unproven.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| chemistry | gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY; MetaCyc:RXN0-5293; RHEA:23353; RHEA:13218; RHEA:13214; All16 GO-CAM facts and typed/evidence nodes; complete native MetaCyc22.5 XML; Rhea142 closures; independent ChEBI255 formulas/charges | supports | Ten material coefficients include two output protons for oxidation. NAD(P) classes are alternatives, independently balanced as NAD/NADH and NADP/NADPH, not simultaneous cofactors. The shared semialdehyde supports an exact handoff. |
| uga1 | PMID:17355287; GenBank:DQ512723.1; Publisher HTML Methods and Table4 ScUga1 result; original GenBank XML/translation independently compared with P17649 | supports | NRRL Y-12632 ScUga1 retains the33-residue pET151 tag and R240, whereas current S288C has H240. The relevant assay is discontinuous glutamate/GDH detection. Table5 kinetics and apoenzyme rescue concern other proteins. |
| uga2 | PMID:25092794; DOI:10.1002/yea.3035; Original ten-page Wiley PDF Methods/Results/Discussion; original Fig3-5 and Tables2-3 visually inspected | supports | W303-1A His-tagged Uga2 oxidizes semialdehyde with either NAD or NADP. Substrate/product/adenylate inhibition is concentration-specific in-vitro evidence; no cellular regulation or detailed ping-pong mechanism is inferred. |
| native | PMID:3888627; DOI:10.1111/j.1432-1033.1985.tb08939.x; Original four-page Wiley PDF Methods/Results/Discussion; original Tables1-2 viewed | supports | Native Sigma1278b transaminase fraction requires added PLP after polyanion chromatography. The fraction is not a sequence-verified purified S288C protein; conditional GABA growth genetics is not universal essentiality. |
| identity | UniProtKB:P17649; UniProtKB:P38067; Exact reviewed two-entry query, sequences and SGD cross-references; relevant catalytic, cofactor and location comments | supports | Both exact S288C protein links are verified. Database localization remains distinct from primary activity assays. The PLP annotation citing Andersen2007 does not turn its SkPyd4 rescue experiment into an ScUga1 experiment. |
| projection | data/pathways/4-aminobutyrate-degradation.yaml; pages/records/gomodel_YeastPathways_YEAST-4AMINOBUTMETAB-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 30 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/gaba-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- ScUga1 experiment uses NRRL Y-12632 R240 and a retained33-residue tag; exact S288C H240 identity is not asserted.
- ScUga1 detailed kinetic constants and apoenzyme rescue cannot be taken from SkUga1/SkPyd4 experiments.
- Uga2 W303-1A pET16b tag sequence and exact S288C sequence equivalence remain unverified.
- The2014 assay text prints100 micromolar pyrophosphate, whereas buffer optimization uses0.1 M; buffer strength is not silently corrected or encoded.
- Generic NAD(P) nodes lack a single molecular formula; their alternatives are independently balanced, not jointly consumed.
- Inhibition is an in-vitro result under specified concentrations. Detailed Uga2 mechanism and intracellular regulation remain hypotheses.
- Cytosolic/cytoplasmic annotations retain database evidence; localization papers were not independently reviewed.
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
review_id: 20261210T122028Z-gaba-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'Yeast GABA degradation: complete material accounting and primary construct
  scope'
started_at: '2026-12-10T11:40:38Z'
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
summary: The two-step source graph now balances GABA transamination and NAD/NADP-dependent
  succinate-semialdehyde oxidation. Primary catalysis, native PLP dependence and inhibitor
  edges retain the tested protein preparations and assay conditions.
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
  - path: data/pathways/4-aminobutyrate-degradation.yaml
    sha256: a77fe2d4ecb87f4e35f8e16d4cf8ae25aec6431ef037d0a74ccef6684ddb4a07
    role: target
  - path: research/causal_graphs/2026-12-10/gaba-sources.json
    sha256: ae74308244d634da84b44e6f2bf133d2ed61766ceab138ec18831377bb21e1de
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 0763413b2174e746c8a06800e20853f79502fc03ed61ace403696fc4f396ea75
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY
  path: data/pathways/4-aminobutyrate-degradation.yaml
  label: 4-aminobutyrate degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/4-aminobutyrate-degradation.yaml
    role: maintained scientific pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2644.80s (0:44:04) ===========
  target_ids:
  - gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch4/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch4/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 30 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY
evidence:
- evidence_id: chemistry
  kind: database
  reference: gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY; MetaCyc:RXN0-5293; RHEA:23353;
    RHEA:13218; RHEA:13214
  locator: All16 GO-CAM facts and typed/evidence nodes; complete native MetaCyc22.5
    XML; Rhea142 closures; independent ChEBI255 formulas/charges
  summary: Ten material coefficients include two output protons for oxidation. NAD(P)
    classes are alternatives, independently balanced as NAD/NADH and NADP/NADPH, not
    simultaneous cofactors. The shared semialdehyde supports an exact handoff.
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
- evidence_id: uga1
  kind: primary_source
  reference: PMID:17355287; GenBank:DQ512723.1
  locator: Publisher HTML Methods and Table4 ScUga1 result; original GenBank XML/translation
    independently compared with P17649
  summary: NRRL Y-12632 ScUga1 retains the33-residue pET151 tag and R240, whereas
    current S288C has H240. The relevant assay is discontinuous glutamate/GDH detection.
    Table5 kinetics and apoenzyme rescue concern other proteins.
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
- evidence_id: uga2
  kind: primary_source
  reference: PMID:25092794; DOI:10.1002/yea.3035
  locator: Original ten-page Wiley PDF Methods/Results/Discussion; original Fig3-5
    and Tables2-3 visually inspected
  summary: W303-1A His-tagged Uga2 oxidizes semialdehyde with either NAD or NADP.
    Substrate/product/adenylate inhibition is concentration-specific in-vitro evidence;
    no cellular regulation or detailed ping-pong mechanism is inferred.
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
- evidence_id: native
  kind: primary_source
  reference: PMID:3888627; DOI:10.1111/j.1432-1033.1985.tb08939.x
  locator: Original four-page Wiley PDF Methods/Results/Discussion; original Tables1-2
    viewed
  summary: Native Sigma1278b transaminase fraction requires added PLP after polyanion
    chromatography. The fraction is not a sequence-verified purified S288C protein;
    conditional GABA growth genetics is not universal essentiality.
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P17649; UniProtKB:P38067
  locator: Exact reviewed two-entry query, sequences and SGD cross-references; relevant
    catalytic, cofactor and location comments
  summary: Both exact S288C protein links are verified. Database localization remains
    distinct from primary activity assays. The PLP annotation citing Andersen2007
    does not turn its SkPyd4 rescue experiment into an ScUga1 experiment.
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/4-aminobutyrate-degradation.yaml; pages/records/gomodel_YeastPathways_YEAST-4AMINOBUTMETAB-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 30 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/gaba-sources.json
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
  topic: Reference versus tested proteins
  summary: S288C reference identities are correct and qualified NRRL Y-12632/W303-1A/Sigma1278b
    preparations remain explicit.
  evidence_ids:
  - identity
  - uga1
  - uga2
  - native
  outcome: supported
  dimensions:
  - name: taxon_condition
    value: S288C source model; NRRL Y-12632 tagged R240 Uga1, W303-1A recombinant
      Uga2 and native Sigma1278b fractions.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - identity
    - uga1
    - uga2
    - native
  - name: source_object
    value: Exact GO-CAM model, generic MetaCyc RXN0-5293 and matched NAD/NADP Rhea
      alternatives.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - identity
    - uga1
    - uga2
    - native
  - name: component_role
    value: Two reaction activities, material metabolites/cofactor alternatives, PLP
      and condition-specific inhibitors.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - identity
    - uga1
    - uga2
    - native
  - name: evidence_tier
    value: Exact structured-source assertions remain distinct from inspected primary
      experiments; inferred annotations are not promoted to direct measurements.
    definition: Evidence origin and strength are retained per edge.
    evidence_ids:
    - identity
    - uga1
    - uga2
    - native
  target_ids:
  - gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY
- assessment_id: material
  area: graph
  topic: Cofactor alternatives and intermediate handoff
  summary: All source reaction participants and coefficients are complete; generic
    NAD(P) chemistry is checked through both molecular alternatives.
  evidence_ids:
  - chemistry
  outcome: supported
  dimensions:
  - name: taxon_condition
    value: S288C source model; NRRL Y-12632 tagged R240 Uga1, W303-1A recombinant
      Uga2 and native Sigma1278b fractions.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
  - name: source_object
    value: Exact GO-CAM model, generic MetaCyc RXN0-5293 and matched NAD/NADP Rhea
      alternatives.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
  - name: component_role
    value: Two reaction activities, material metabolites/cofactor alternatives, PLP
      and condition-specific inhibitors.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
  - name: evidence_tier
    value: Exact structured-source assertions remain distinct from inspected primary
      experiments; inferred annotations are not promoted to direct measurements.
    definition: Evidence origin and strength are retained per edge.
    evidence_ids:
    - chemistry
  target_ids:
  - gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY
- assessment_id: causality
  area: evidence
  topic: Primary activity, PLP and inhibition
  summary: Construct-qualified primary edges support each enzyme activity, native
    PLP dependence and concentration-specific inhibition. Assay coupling reagents
    are not pathway reactants.
  evidence_ids:
  - uga1
  - uga2
  - native
  outcome: supported
  dimensions:
  - name: taxon_condition
    value: S288C source model; NRRL Y-12632 tagged R240 Uga1, W303-1A recombinant
      Uga2 and native Sigma1278b fractions.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - uga1
    - uga2
    - native
  - name: source_object
    value: Exact GO-CAM model, generic MetaCyc RXN0-5293 and matched NAD/NADP Rhea
      alternatives.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - uga1
    - uga2
    - native
  - name: component_role
    value: Two reaction activities, material metabolites/cofactor alternatives, PLP
      and condition-specific inhibitors.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - uga1
    - uga2
    - native
  - name: evidence_tier
    value: Exact structured-source assertions remain distinct from inspected primary
      experiments; inferred annotations are not promoted to direct measurements.
    definition: Evidence origin and strength are retained per edge.
    evidence_ids:
    - uga1
    - uga2
    - native
  target_ids:
  - gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY
- assessment_id: coverage
  area: graph
  topic: Two-step source coverage
  summary: Both defined reactions, memberships and the exact shared intermediate are
    represented. Detailed Uga2 mechanism, exact tag sequence and physiological regulation
    remain unproven.
  evidence_ids:
  - chemistry
  - uga1
  - uga2
  outcome: supported
  dimensions:
  - name: taxon_condition
    value: S288C source model; NRRL Y-12632 tagged R240 Uga1, W303-1A recombinant
      Uga2 and native Sigma1278b fractions.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
    - uga1
    - uga2
  - name: source_object
    value: Exact GO-CAM model, generic MetaCyc RXN0-5293 and matched NAD/NADP Rhea
      alternatives.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
    - uga1
    - uga2
  - name: component_role
    value: Two reaction activities, material metabolites/cofactor alternatives, PLP
      and condition-specific inhibitors.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
    - uga1
    - uga2
  - name: evidence_tier
    value: Exact structured-source assertions remain distinct from inspected primary
      experiments; inferred annotations are not promoted to direct measurements.
    definition: Evidence origin and strength are retained per edge.
    evidence_ids:
    - chemistry
    - uga1
    - uga2
  target_ids:
  - gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- ScUga1 experiment uses NRRL Y-12632 R240 and a retained33-residue tag; exact S288C
  H240 identity is not asserted.
- ScUga1 detailed kinetic constants and apoenzyme rescue cannot be taken from SkUga1/SkPyd4
  experiments.
- Uga2 W303-1A pET16b tag sequence and exact S288C sequence equivalence remain unverified.
- The2014 assay text prints100 micromolar pyrophosphate, whereas buffer optimization
  uses0.1 M; buffer strength is not silently corrected or encoded.
- Generic NAD(P) nodes lack a single molecular formula; their alternatives are independently
  balanced, not jointly consumed.
- Inhibition is an in-vitro result under specified concentrations. Detailed Uga2 mechanism
  and intracellular regulation remain hypotheses.
- Cytosolic/cytoplasmic annotations retain database evidence; localization papers
  were not independently reviewed.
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
