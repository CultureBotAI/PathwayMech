# Scientific self-review of the evidence-limited galactarate graph

- Review: 20261211T092647Z-galactarate-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T08:31:34Z
- Finished UTC: 2026-12-11T09:26:47Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Sixty-one edges preserve the four-event galactarate route, distinguish recombinant GarD assembly and activity, and clarify regulatory and complementation scopes. Exact historical stereochemistry and four MetaCyc 27.0 source objects remain unrecovered; this record is not counted as a completed graph enrichment.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base bbfbe94655ba936a3ab9730d6d0ccc5187c09f1a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:GALACTARDEG-PWY | data/pathways/d-galactarate-degradation-i.yaml | maintained | D-galactarate degradation I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:GALACTARDEG-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:GALACTARDEG-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:GALACTARDEG-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:GALACTARDEG-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:GALACTARDEG-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:GALACTARDEG-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 2737.68s (0:45:37) =========== |
| just lint | passed | True | MetaCyc:GALACTARDEG-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:GALACTARDEG-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:GALACTARDEG-PWY | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch27/kgx | passed | True | MetaCyc:GALACTARDEG-PWY | All 61 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:GALACTARDEG-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:GALACTARDEG-PWY.

Six reviewed K-12 proteins and their native MG1655 links were inspected. Recombinant pMCSG53 GarD in BL21(DE3)(pMagic), MC4100 regulatory experiments, four-deletion GarK selection and BW25113 complementation remain separate. Primary dimer evidence applies to the tested GarD preparation; complete historical construct equivalence is unresolved.

### Material chemistry and source scope

graph: unknown. Targets: MetaCyc:GALACTARDEG-PWY.

Fifteen compatible MetaCyc 22.5 objects and four exact recovered 27.0 chemical objects were inspected. Eight Rhea material roles for the first and last reactions balance independently with ChEBI formulas and charges. The middle steps retain historical CPD-26279 rather than substituting generic tartronate semialdehyde. Three source-order handoffs and all four source mappings retain bounded support.

### Bounded primary causal evidence

evidence: supported. Targets: MetaCyc:GALACTARDEG-PWY.

PMID31811683 supports recombinant GarD dimer assembly and activity with added FeSO4 under reducing conditions; it does not establish exact product stereochemistry or an iron-binding site. PMID10762278 supports MC4100 transcriptional regulation by loss/rescue and reporters, not direct CdaR ligand binding. PMID25823014 supports GarK product assignment through engineered metabolic selection. PMID39875389 supports bounded pathway participation through induced complementation and a 48-hour acidification endpoint.

### Bidirectional source coverage

completeness: unknown. Targets: MetaCyc:GALACTARDEG-PWY.

All sixty baseline edges have dispositions; the additional preparation-qualified GarD dimer edge is independently supported. All 61 edges, complete evidence and qualifiers, four mappings and 35 references were read. Two quotations match the original article-derived text. Current sources corroborate substantial biology but do not close the exact historical middle-step identity gap.

### Unresolved source and experimental scope

evidence: unknown. Targets: MetaCyc:GALACTARDEG-PWY.

Original 27.0 bytes for CPD-26279, KDGALDOL-RXN, TSA-REDUCT-RXN and CPLX0-8537 were not recovered. Accessible 22.5 middle reactions use stereounspecified TARTRONATE-S-ALD. Prior reviews documented the historical evidence, which is retained without claiming it was freshly verified. GarL alternative metals remain reviewed annotations; source-specific construct, donor and residue-numbering uncertainties remain explicit.

### Native and generated agreement

representation: supported. Targets: MetaCyc:GALACTARDEG-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### historical-source-gap: Exact middle-step evidence cannot yet be independently replayed

major / open / confirmed; issue key: galactarate-20261210-unrecovered-exact-native-evidence.

Original 27.0 bytes for CPD-26279, KDGALDOL-RXN, TSA-REDUCT-RXN and CPLX0-8537 were not recovered. Accessible 22.5 middle reactions use stereounspecified TARTRONATE-S-ALD. Prior reviews documented the historical evidence, which is retained without claiming it was freshly verified. GarL alternative metals remain reviewed annotations; source-specific construct, donor and residue-numbering uncertainties remain explicit. This is a present verification gap, not a claim that the historical chemistry is false. The previous resolved description finding remains distinct.

## Recommended Actions And Acceptance Checks

### recover-exact-native-evidence

Recover the four historical original objects with their recorded hashes, or inspect independent exact replacements and curate only the claims those replacements support.

- Verify original identity and hash, complete stereochemistry, reaction orientation, NAD(P) alternatives and assembly-to-protein link.
- Compare every affected material, membership and catalyst edge against inspected exact source objects; preserve distinctions from stereounspecified Rhea chemistry.
- Publish any supported changes through the native curation and history paths, regenerate projections, run required gates and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:GALACTARDEG-PWY; Rhea142; ChEBI255; reviewed UniProtKB entries; Complete selected native scientific objects and protein projections; hash-bound source replay. | supports | Fifteen compatible MetaCyc 22.5 objects and four exact recovered 27.0 chemical objects were inspected. Eight Rhea material roles for the first and last reactions balance independently with ChEBI formulas and charges. The middle steps retain historical CPD-26279 rather than substituting generic tartronate semialdehyde. Three source-order handoffs and all four source mappings retain bounded support. |
| identity | MetaCyc:GALACTARDEG-PWY; Rhea142; ChEBI255; reviewed UniProtKB entries; Complete selected native scientific objects and protein projections; hash-bound source replay. | supports | Six reviewed K-12 proteins and their native MG1655 links were inspected. Recombinant pMCSG53 GarD in BL21(DE3)(pMagic), MC4100 regulatory experiments, four-deletion GarK selection and BW25113 complementation remain separate. Primary dimer evidence applies to the tested GarD preparation; complete historical construct equivalence is unresolved. |
| primary | PMID:31811683; PMID:10762278; PMID:25823014; PMID:39875389; Validated original PMC7021002 HTML and all six figures; attributed indexed PMC111340 scientific body/Table 1 and two original figures; original JATS, cloning primers/Table 1 and two figures for PMID25823014; original JATS scientific body and eight main figures for PMID39875389. | supports | PMID31811683 supports recombinant GarD dimer assembly and activity with added FeSO4 under reducing conditions; it does not establish exact product stereochemistry or an iron-binding site. PMID10762278 supports MC4100 transcriptional regulation by loss/rescue and reporters, not direct CdaR ligand binding. PMID25823014 supports GarK product assignment through engineered metabolic selection. PMID39875389 supports bounded pathway participation through induced complementation and a 48-hour acidification endpoint. |
| boundaries | PMID:31811683; PMID:10762278; PMID:25823014; PMID:39875389; Validated original PMC7021002 HTML and all six figures; attributed indexed PMC111340 scientific body/Table 1 and two original figures; original JATS, cloning primers/Table 1 and two figures for PMID25823014; original JATS scientific body and eight main figures for PMID39875389. | supports | Original 27.0 bytes for CPD-26279, KDGALDOL-RXN, TSA-REDUCT-RXN and CPLX0-8537 were not recovered. Accessible 22.5 middle reactions use stereounspecified TARTRONATE-S-ALD. Prior reviews documented the historical evidence, which is retained without claiming it was freshly verified. GarL alternative metals remain reviewed annotations; source-specific construct, donor and residue-numbering uncertainties remain explicit. |
| projection | data/pathways/d-galactarate-degradation-i.yaml; pages/records/MetaCyc_GALACTARDEG-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 61 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/galactarate-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Original 27.0 bytes for CPD-26279, KDGALDOL-RXN, TSA-REDUCT-RXN and CPLX0-8537 were not recovered. Accessible 22.5 middle reactions use stereounspecified TARTRONATE-S-ALD. Prior reviews documented the historical evidence, which is retained without claiming it was freshly verified. GarL alternative metals remain reviewed annotations; source-specific construct, donor and residue-numbering uncertainties remain explicit.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All ninety baseline facts have dispositions; 113 edges preserve explicit source and preparation scopes. Glucarate has twenty-one balanced material roles and five exact handoffs. Galactarate has eight balanced first/last-step roles; its historical middle-step and assembly objects remain evidence-limited. One exact GudD protein and one Klebsiella taxonomy authority were added; existing Rhea authorities were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T092647Z-galactarate-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of the evidence-limited galactarate graph
started_at: '2026-12-11T08:31:34Z'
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
verdict: needs_curation
scientific_review: true
summary: Sixty-one edges preserve the four-event galactarate route, distinguish recombinant
  GarD assembly and activity, and clarify regulatory and complementation scopes. Exact
  historical stereochemistry and four MetaCyc 27.0 source objects remain unrecovered;
  this record is not counted as a completed graph enrichment.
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
  - path: data/pathways/d-galactarate-degradation-i.yaml
    sha256: 6f56ce46886d258bfd1d1a8bd4556491154efa20317a47d4fceb9956e5e2f1c0
    role: target
  - path: research/causal_graphs/2026-12-10/galactarate-bacteria-sources.json
    sha256: d899267b6ff9815575405bd4ae0dbf6ba0c695f17e799725e3c9ac0badd1f2ce
    role: context
  - path: research/causal_graphs/2026-12-10/twenty-seventh-batch-authority-additions.json
    sha256: 89d673dd229cc4ddfdab184f1bbb3bbb8281595444cee20efd7a840b82546508
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:GALACTARDEG-PWY
  path: data/pathways/d-galactarate-degradation-i.yaml
  label: D-galactarate degradation I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/d-galactarate-degradation-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:GALACTARDEG-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2737.68s (0:45:37) ===========
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch27/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch27/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 61 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:GALACTARDEG-PWY; Rhea142; ChEBI255; reviewed UniProtKB entries
  locator: Complete selected native scientific objects and protein projections; hash-bound
    source replay.
  summary: Fifteen compatible MetaCyc 22.5 objects and four exact recovered 27.0 chemical
    objects were inspected. Eight Rhea material roles for the first and last reactions
    balance independently with ChEBI formulas and charges. The middle steps retain
    historical CPD-26279 rather than substituting generic tartronate semialdehyde.
    Three source-order handoffs and all four source mappings retain bounded support.
  accessed_at: '2026-12-11T09:26:47Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:GALACTARDEG-PWY; Rhea142; ChEBI255; reviewed UniProtKB entries
  locator: Complete selected native scientific objects and protein projections; hash-bound
    source replay.
  summary: Six reviewed K-12 proteins and their native MG1655 links were inspected.
    Recombinant pMCSG53 GarD in BL21(DE3)(pMagic), MC4100 regulatory experiments,
    four-deletion GarK selection and BW25113 complementation remain separate. Primary
    dimer evidence applies to the tested GarD preparation; complete historical construct
    equivalence is unresolved.
  accessed_at: '2026-12-11T09:26:47Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:31811683; PMID:10762278; PMID:25823014; PMID:39875389
  locator: Validated original PMC7021002 HTML and all six figures; attributed indexed
    PMC111340 scientific body/Table 1 and two original figures; original JATS, cloning
    primers/Table 1 and two figures for PMID25823014; original JATS scientific body
    and eight main figures for PMID39875389.
  summary: PMID31811683 supports recombinant GarD dimer assembly and activity with
    added FeSO4 under reducing conditions; it does not establish exact product stereochemistry
    or an iron-binding site. PMID10762278 supports MC4100 transcriptional regulation
    by loss/rescue and reporters, not direct CdaR ligand binding. PMID25823014 supports
    GarK product assignment through engineered metabolic selection. PMID39875389 supports
    bounded pathway participation through induced complementation and a 48-hour acidification
    endpoint.
  accessed_at: '2026-12-11T09:26:47Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:31811683; PMID:10762278; PMID:25823014; PMID:39875389
  locator: Validated original PMC7021002 HTML and all six figures; attributed indexed
    PMC111340 scientific body/Table 1 and two original figures; original JATS, cloning
    primers/Table 1 and two figures for PMID25823014; original JATS scientific body
    and eight main figures for PMID39875389.
  summary: Original 27.0 bytes for CPD-26279, KDGALDOL-RXN, TSA-REDUCT-RXN and CPLX0-8537
    were not recovered. Accessible 22.5 middle reactions use stereounspecified TARTRONATE-S-ALD.
    Prior reviews documented the historical evidence, which is retained without claiming
    it was freshly verified. GarL alternative metals remain reviewed annotations;
    source-specific construct, donor and residue-numbering uncertainties remain explicit.
  accessed_at: '2026-12-11T09:26:47Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/d-galactarate-degradation-i.yaml; pages/records/MetaCyc_GALACTARDEG-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T09:26:47Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 61 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/galactarate-bacteria-sources.json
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
  summary: Six reviewed K-12 proteins and their native MG1655 links were inspected.
    Recombinant pMCSG53 GarD in BL21(DE3)(pMagic), MC4100 regulatory experiments,
    four-deletion GarK selection and BW25113 complementation remain separate. Primary
    dimer evidence applies to the tested GarD preparation; complete historical construct
    equivalence is unresolved.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
- assessment_id: material
  area: graph
  topic: Material chemistry and source scope
  outcome: unknown
  summary: Fifteen compatible MetaCyc 22.5 objects and four exact recovered 27.0 chemical
    objects were inspected. Eight Rhea material roles for the first and last reactions
    balance independently with ChEBI formulas and charges. The middle steps retain
    historical CPD-26279 rather than substituting generic tartronate semialdehyde.
    Three source-order handoffs and all four source mappings retain bounded support.
  evidence_ids:
  - native
  - boundaries
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
- assessment_id: causality
  area: evidence
  topic: Bounded primary causal evidence
  outcome: supported
  summary: PMID31811683 supports recombinant GarD dimer assembly and activity with
    added FeSO4 under reducing conditions; it does not establish exact product stereochemistry
    or an iron-binding site. PMID10762278 supports MC4100 transcriptional regulation
    by loss/rescue and reporters, not direct CdaR ligand binding. PMID25823014 supports
    GarK product assignment through engineered metabolic selection. PMID39875389 supports
    bounded pathway participation through induced complementation and a 48-hour acidification
    endpoint.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: unknown
  summary: All sixty baseline edges have dispositions; the additional preparation-qualified
    GarD dimer edge is independently supported. All 61 edges, complete evidence and
    qualifiers, four mappings and 35 references were read. Two quotations match the
    original article-derived text. Current sources corroborate substantial biology
    but do not close the exact historical middle-step identity gap.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Reference K-12 and database MG1655 annotations are separate from MC4100
      reporters, BL21(DE3)(pMagic) recombinant activity and BW25113 complementation.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Fifteen compatible MetaCyc 22.5 objects and four exact recovered 27.0 chemical
      objects were inspected. Eight Rhea material roles for the first and last reactions
      balance independently with ChEBI formulas and charges. The middle steps retain
      historical CPD-26279 rather than substituting generic tartronate semialdehyde.
      Three source-order handoffs and all four source mappings retain bounded support.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All sixty baseline edges have dispositions; the additional preparation-qualified
      GarD dimer edge is independently supported. All 61 edges, complete evidence
      and qualifiers, four mappings and 35 references were read. Two quotations match
      the original article-derived text. Current sources corroborate substantial biology
      but do not close the exact historical middle-step identity gap.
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
  - MetaCyc:GALACTARDEG-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved source and experimental scope
  outcome: unknown
  summary: Original 27.0 bytes for CPD-26279, KDGALDOL-RXN, TSA-REDUCT-RXN and CPLX0-8537
    were not recovered. Accessible 22.5 middle reactions use stereounspecified TARTRONATE-S-ALD.
    Prior reviews documented the historical evidence, which is retained without claiming
    it was freshly verified. GarL alternative metals remain reviewed annotations;
    source-specific construct, donor and residue-numbering uncertainties remain explicit.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
  evidence_ids:
  - projection
findings:
- finding_id: historical-source-gap
  issue_key: galactarate-20261210-unrecovered-exact-native-evidence
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Exact middle-step evidence cannot yet be independently replayed
  description: Original 27.0 bytes for CPD-26279, KDGALDOL-RXN, TSA-REDUCT-RXN and
    CPLX0-8537 were not recovered. Accessible 22.5 middle reactions use stereounspecified
    TARTRONATE-S-ALD. Prior reviews documented the historical evidence, which is retained
    without claiming it was freshly verified. GarL alternative metals remain reviewed
    annotations; source-specific construct, donor and residue-numbering uncertainties
    remain explicit. This is a present verification gap, not a claim that the historical
    chemistry is false. The previous resolved description finding remains distinct.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
  field_paths:
  - references[id=MetaCyc:CPD-26279]
  - references[id=MetaCyc:KDGALDOL-RXN]
  - references[id=MetaCyc:TSA-REDUCT-RXN]
  - references[id=MetaCyc:CPLX0-8537]
  - mechanistic_edges[id=galactarate-013..galactarate-020]
  evidence_ids:
  - native
  - boundaries
  - acquisition
  normalization_reason: The unrecovered evidence governs exact identities in two central
    material transformations, preventing a fully supported whole-record graph assessment.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/d-galactarate-degradation-i.yaml
    role: maintained pathway record
actions:
- action_id: recover-exact-native-evidence
  description: Recover the four historical original objects with their recorded hashes,
    or inspect independent exact replacements and curate only the claims those replacements
    support.
  finding_ids:
  - historical-source-gap
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/d-galactarate-degradation-i.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify original identity and hash, complete stereochemistry, reaction orientation,
    NAD(P) alternatives and assembly-to-protein link.
  - Compare every affected material, membership and catalyst edge against inspected
    exact source objects; preserve distinctions from stereounspecified Rhea chemistry.
  - Publish any supported changes through the native curation and history paths, regenerate
    projections, run required gates and save a successor scientific assessment.
limitations:
- Agent self-review, not independent or human approval.
- Original 27.0 bytes for CPD-26279, KDGALDOL-RXN, TSA-REDUCT-RXN and CPLX0-8537 were
  not recovered. Accessible 22.5 middle reactions use stereounspecified TARTRONATE-S-ALD.
  Prior reviews documented the historical evidence, which is retained without claiming
  it was freshly verified. GarL alternative metals remain reviewed annotations; source-specific
  construct, donor and residue-numbering uncertainties remain explicit.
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
native_verdict: evidence_limited
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261014T062110Z-galactarate245-resolved-scientific
  relationship: Historical description resolution retained; current independent source-recovery
    gap is a separate observation.
```
