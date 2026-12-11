# Scientific self-review of D-galacturonate degradation I graph

- Review: 20261211T092844Z-galacturonate-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T08:31:43Z
- Finished UTC: 2026-12-11T09:28:44Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Five balanced reactions and four exact handoffs connect D-galacturonate through tagaturonate, altronate, KDG and KDPG to pyruvate and D-glyceraldehyde 3-phosphate. Forty-eight edges distinguish native protein annotations, Eda assembly and preparation-specific UxaC/UxaA/UxaB experiments.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base bbfbe94655ba936a3ab9730d6d0ccc5187c09f1a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:GALACTUROCAT-PWY | data/pathways/d-galacturonate-degradation-i.yaml | maintained | D-galacturonate degradation I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:GALACTUROCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:GALACTUROCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:GALACTUROCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:GALACTUROCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:GALACTUROCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:GALACTUROCAT-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 2737.68s (0:45:37) =========== |
| just lint | passed | True | MetaCyc:GALACTUROCAT-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:GALACTUROCAT-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:GALACTUROCAT-PWY | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch28/kgx | passed | True | MetaCyc:GALACTUROCAT-PWY | All 48 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:GALACTUROCAT-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:GALACTUROCAT-PWY.

Reviewed K-12 P0A8G3/UxaC, P0A6L7/UxaB, P42604/UxaA, P37647/KdgK and P0A955/Eda and native MG1655 joins were inspected. Eda trimer composition is explicit. Historical Hfr H (S3000), unspecified native K-12 preparations, recombinant pET28/BL21(DE3) and pKK-223 preparations are separately qualified.

### Complete material chemistry

graph: supported. Targets: MetaCyc:GALACTUROCAT-PWY.

The full 27-edge baseline and native pathway, reaction, catalyst and assembly context were read. Eighteen Rhea material roles independently balance with ChEBI formulas and charges. RHEA:17815 retains reverse orientation relative to its master equation; five source memberships and four handoffs preserve exact chemical identity.

### Catalytic and regulatory evidence

evidence: supported. Targets: MetaCyc:GALACTUROCAT-PWY.

Original UxaC 2009 author PDF corrects the 2006 apparent metal-independent interpretation; its zinc assay used D-glucuronate and its crystals used B. halodurans. Original UxaA 1987 Wiley PDF supports assay-specific Fe2+, Mn2+ and Co2+ activity. Original UxaB 1972 Wiley PDF supports condition-specific NADH-first forward kinetics. Allard 2001 supports an Eda trimer and a tetrahedral Lys133-pyruvate carbinolamine model.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:GALACTUROCAT-PWY.

All 27 baseline facts retain dispositions; 18 material roles, four handoffs and five source memberships connect the route. Five exact reference proteins, native Eda trimer and separately qualified primary activity/cofactor/composition evidence yield 48 edges. Complete 120-line draft projection and final refinements were read; ten short quotation uses match source text.

### Unresolved experimental scope

evidence: unknown. Targets: MetaCyc:GALACTUROCAT-PWY.

KdgK metal alternatives remain native database annotations because the historical 1971 full text was unavailable. UxaC glucuronate assays and B. halodurans structures are not direct galacturonate-specific metal or E. coli atomic mechanism measurements. Historical sequence equivalence, source nomenclature conflicts and the UxaB reverse-recipe mannonate discrepancy remain unresolved. Eda protonation and proton routes remain interpretations.

### Native and generated agreement

representation: supported. Targets: MetaCyc:GALACTUROCAT-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:GALACTUROCAT-PWY; Rhea142; ChEBI255; reviewed UniProtKB entries; Complete selected native objects and scientific protein projections; original snapshots and hash-bound replay. | supports | The full 27-edge baseline and native pathway, reaction, catalyst and assembly context were read. Eighteen Rhea material roles independently balance with ChEBI formulas and charges. RHEA:17815 retains reverse orientation relative to its master equation; five source memberships and four handoffs preserve exact chemical identity. |
| identity | MetaCyc:GALACTUROCAT-PWY; Rhea142; ChEBI255; reviewed UniProtKB entries; Complete selected native objects and scientific protein projections; original snapshots and hash-bound replay. | supports | Reviewed K-12 P0A8G3/UxaC, P0A6L7/UxaB, P42604/UxaA, P37647/KdgK and P0A955/Eda and native MG1655 joins were inspected. Eda trimer composition is explicit. Historical Hfr H (S3000), unspecified native K-12 preparations, recombinant pET28/BL21(DE3) and pKK-223 preparations are separately qualified. |
| primary | PMID:19678710; PMID:16768441; PMID:3038546; PMID:4351434; PMID:11274385; Original author PDFs for19678710/16768441, complete scientific text and all scientific tables/figures/schemes; all eight Wiley pages3038546 and nine Wiley pages4351434; validated PMC31111 original HTML identity, indexed complete body/Table1 and all six original figure/scheme images. | supports | Original UxaC 2009 author PDF corrects the 2006 apparent metal-independent interpretation; its zinc assay used D-glucuronate and its crystals used B. halodurans. Original UxaA 1987 Wiley PDF supports assay-specific Fe2+, Mn2+ and Co2+ activity. Original UxaB 1972 Wiley PDF supports condition-specific NADH-first forward kinetics. Allard 2001 supports an Eda trimer and a tetrahedral Lys133-pyruvate carbinolamine model. |
| boundaries | PMID:19678710; PMID:16768441; PMID:3038546; PMID:4351434; PMID:11274385; Original author PDFs for19678710/16768441, complete scientific text and all scientific tables/figures/schemes; all eight Wiley pages3038546 and nine Wiley pages4351434; validated PMC31111 original HTML identity, indexed complete body/Table1 and all six original figure/scheme images. | supports | KdgK metal alternatives remain native database annotations because the historical 1971 full text was unavailable. UxaC glucuronate assays and B. halodurans structures are not direct galacturonate-specific metal or E. coli atomic mechanism measurements. Historical sequence equivalence, source nomenclature conflicts and the UxaB reverse-recipe mannonate discrepancy remain unresolved. Eda protonation and proton routes remain interpretations. |
| projection | data/pathways/d-galacturonate-degradation-i.yaml; pages/records/MetaCyc_GALACTUROCAT-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 48 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/galacturonate-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- KdgK metal alternatives remain native database annotations because the historical 1971 full text was unavailable. UxaC glucuronate assays and B. halodurans structures are not direct galacturonate-specific metal or E. coli atomic mechanism measurements. Historical sequence equivalence, source nomenclature conflicts and the UxaB reverse-recipe mannonate discrepancy remain unresolved. Eda protonation and proton routes remain interpretations.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Eighty graph edges preserve exact galactonate versus galacturonate chemistry, twenty-nine balanced material roles, six handoffs and eight unchanged source mappings. Four reviewed protein authorities were added without replacing prior terms. Catalysis, repression and assembly preserve explicit construct and evidence scope.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T092844Z-galacturonate-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of D-galacturonate degradation I graph
started_at: '2026-12-11T08:31:43Z'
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
summary: Five balanced reactions and four exact handoffs connect D-galacturonate through
  tagaturonate, altronate, KDG and KDPG to pyruvate and D-glyceraldehyde 3-phosphate.
  Forty-eight edges distinguish native protein annotations, Eda assembly and preparation-specific
  UxaC/UxaA/UxaB experiments.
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
  - path: data/pathways/d-galacturonate-degradation-i.yaml
    sha256: 24ab9c6d93567fae179a9084c67f11f11c3de1818ba577412989beb741c81357
    role: target
  - path: research/causal_graphs/2026-12-10/galacturonate-bacteria-sources.json
    sha256: 8eb3bf1d1460c3298f6ee2395eefa7b5964d8aaff5c93df78bb84f72c8c2577a
    role: context
  - path: research/causal_graphs/2026-12-10/twenty-eighth-batch-authority-additions.json
    sha256: 114afc6b25d92f66b5709d18c8f612a98a756dae104c47f833b05118ac539c13
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:GALACTUROCAT-PWY
  path: data/pathways/d-galacturonate-degradation-i.yaml
  label: D-galacturonate degradation I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/d-galacturonate-degradation-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:GALACTUROCAT-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GALACTUROCAT-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GALACTUROCAT-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GALACTUROCAT-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GALACTUROCAT-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GALACTUROCAT-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2737.68s (0:45:37) ===========
  target_ids:
  - MetaCyc:GALACTUROCAT-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:GALACTUROCAT-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:GALACTUROCAT-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:GALACTUROCAT-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch28/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch28/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 48 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:GALACTUROCAT-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:GALACTUROCAT-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:GALACTUROCAT-PWY; Rhea142; ChEBI255; reviewed UniProtKB entries
  locator: Complete selected native objects and scientific protein projections; original
    snapshots and hash-bound replay.
  summary: The full 27-edge baseline and native pathway, reaction, catalyst and assembly
    context were read. Eighteen Rhea material roles independently balance with ChEBI
    formulas and charges. RHEA:17815 retains reverse orientation relative to its master
    equation; five source memberships and four handoffs preserve exact chemical identity.
  accessed_at: '2026-12-11T09:28:44Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:GALACTUROCAT-PWY; Rhea142; ChEBI255; reviewed UniProtKB entries
  locator: Complete selected native objects and scientific protein projections; original
    snapshots and hash-bound replay.
  summary: Reviewed K-12 P0A8G3/UxaC, P0A6L7/UxaB, P42604/UxaA, P37647/KdgK and P0A955/Eda
    and native MG1655 joins were inspected. Eda trimer composition is explicit. Historical
    Hfr H (S3000), unspecified native K-12 preparations, recombinant pET28/BL21(DE3)
    and pKK-223 preparations are separately qualified.
  accessed_at: '2026-12-11T09:28:44Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:19678710; PMID:16768441; PMID:3038546; PMID:4351434; PMID:11274385
  locator: Original author PDFs for19678710/16768441, complete scientific text and
    all scientific tables/figures/schemes; all eight Wiley pages3038546 and nine Wiley
    pages4351434; validated PMC31111 original HTML identity, indexed complete body/Table1
    and all six original figure/scheme images.
  summary: Original UxaC 2009 author PDF corrects the 2006 apparent metal-independent
    interpretation; its zinc assay used D-glucuronate and its crystals used B. halodurans.
    Original UxaA 1987 Wiley PDF supports assay-specific Fe2+, Mn2+ and Co2+ activity.
    Original UxaB 1972 Wiley PDF supports condition-specific NADH-first forward kinetics.
    Allard 2001 supports an Eda trimer and a tetrahedral Lys133-pyruvate carbinolamine
    model.
  accessed_at: '2026-12-11T09:28:44Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:19678710; PMID:16768441; PMID:3038546; PMID:4351434; PMID:11274385
  locator: Original author PDFs for19678710/16768441, complete scientific text and
    all scientific tables/figures/schemes; all eight Wiley pages3038546 and nine Wiley
    pages4351434; validated PMC31111 original HTML identity, indexed complete body/Table1
    and all six original figure/scheme images.
  summary: KdgK metal alternatives remain native database annotations because the
    historical 1971 full text was unavailable. UxaC glucuronate assays and B. halodurans
    structures are not direct galacturonate-specific metal or E. coli atomic mechanism
    measurements. Historical sequence equivalence, source nomenclature conflicts and
    the UxaB reverse-recipe mannonate discrepancy remain unresolved. Eda protonation
    and proton routes remain interpretations.
  accessed_at: '2026-12-11T09:28:44Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/d-galacturonate-degradation-i.yaml; pages/records/MetaCyc_GALACTUROCAT-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T09:28:44Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 48 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/galacturonate-bacteria-sources.json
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
  summary: Reviewed K-12 P0A8G3/UxaC, P0A6L7/UxaB, P42604/UxaA, P37647/KdgK and P0A955/Eda
    and native MG1655 joins were inspected. Eda trimer composition is explicit. Historical
    Hfr H (S3000), unspecified native K-12 preparations, recombinant pET28/BL21(DE3)
    and pKK-223 preparations are separately qualified.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:GALACTUROCAT-PWY
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: The full 27-edge baseline and native pathway, reaction, catalyst and assembly
    context were read. Eighteen Rhea material roles independently balance with ChEBI
    formulas and charges. RHEA:17815 retains reverse orientation relative to its master
    equation; five source memberships and four handoffs preserve exact chemical identity.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:GALACTUROCAT-PWY
- assessment_id: causality
  area: evidence
  topic: Catalytic and regulatory evidence
  outcome: supported
  summary: Original UxaC 2009 author PDF corrects the 2006 apparent metal-independent
    interpretation; its zinc assay used D-glucuronate and its crystals used B. halodurans.
    Original UxaA 1987 Wiley PDF supports assay-specific Fe2+, Mn2+ and Co2+ activity.
    Original UxaB 1972 Wiley PDF supports condition-specific NADH-first forward kinetics.
    Allard 2001 supports an Eda trimer and a tetrahedral Lys133-pyruvate carbinolamine
    model.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:GALACTUROCAT-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All 27 baseline facts retain dispositions; 18 material roles, four handoffs
    and five source memberships connect the route. Five exact reference proteins,
    native Eda trimer and separately qualified primary activity/cofactor/composition
    evidence yield 48 edges. Complete 120-line draft projection and final refinements
    were read; ten short quotation uses match source text.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Native MG1655 annotation, reviewed K-12 identity, historical Hfr H and
      unspecified K-12 preparations, recombinant BL21(DE3) and separate B. halodurans
      structural homolog remain distinct.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: The full 27-edge baseline and native pathway, reaction, catalyst and assembly
      context were read. Eighteen Rhea material roles independently balance with ChEBI
      formulas and charges. RHEA:17815 retains reverse orientation relative to its
      master equation; five source memberships and four handoffs preserve exact chemical
      identity.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 27 baseline facts retain dispositions; 18 material roles, four handoffs
      and five source memberships connect the route. Five exact reference proteins,
      native Eda trimer and separately qualified primary activity/cofactor/composition
      evidence yield 48 edges. Complete 120-line draft projection and final refinements
      were read; ten short quotation uses match source text.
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
  - MetaCyc:GALACTUROCAT-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: KdgK metal alternatives remain native database annotations because the
    historical 1971 full text was unavailable. UxaC glucuronate assays and B. halodurans
    structures are not direct galacturonate-specific metal or E. coli atomic mechanism
    measurements. Historical sequence equivalence, source nomenclature conflicts and
    the UxaB reverse-recipe mannonate discrepancy remain unresolved. Eda protonation
    and proton routes remain interpretations.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:GALACTUROCAT-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:GALACTUROCAT-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- KdgK metal alternatives remain native database annotations because the historical
  1971 full text was unavailable. UxaC glucuronate assays and B. halodurans structures
  are not direct galacturonate-specific metal or E. coli atomic mechanism measurements.
  Historical sequence equivalence, source nomenclature conflicts and the UxaB reverse-recipe
  mannonate discrepancy remain unresolved. Eda protonation and proton routes remain
  interpretations.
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
