# Scientific self-review of pyridoxal 5'-phosphate biosynthesis I

- Review: 20261214T210440Z-plp-biosyn-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T20:17:23Z
- Finished UTC: 2026-12-14T21:04:40Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 75-edge PLP graph adds bound-cofactor regeneration, material handoffs and PdxH inhibition with exact source and assay boundaries.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 107d293c779152d0c68c45a911bd7f99ee53f38e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PYRIDOXSYN-PWY | data/pathways/pyridoxal-5-phosphate-biosynthesis-i.yaml | maintained | pyridoxal 5'-phosphate biosynthesis I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PYRIDOXSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PYRIDOXSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PYRIDOXSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PYRIDOXSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PYRIDOXSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PYRIDOXSYN-PWY | ========== 8341 passed, 3 skipped, 22 warnings in 2401.53s (0:40:01) =========== |
| just lint | passed | True | MetaCyc:PYRIDOXSYN-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:PYRIDOXSYN-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PYRIDOXSYN-PWY | No source mappings changed; all parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch124/kgx | passed | True | MetaCyc:PYRIDOXSYN-PWY | All 75 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PYRIDOXSYN-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Source-scoped chemistry and dependencies

graph: supported. Targets: MetaCyc:PYRIDOXSYN-PWY.

Eight issued Rhea directions have 40 explicit material roles, including a balanced alpha-ketoglutarate reduction. Six exact material handoffs connect the biosynthesis branches; NAD(H) cycling remains enzyme-bound in the PdxB interpretation.

### Exact reference and organism identity

identity: supported. Targets: MetaCyc:PYRIDOXSYN-PWY.

One MetaCyc original, seven UniProt originals, nine primary sources and Rhea142 bind all 32 references. New CHEBI:15801 and RHEA:49614 have independently inspected authority coverage; the record keeps species scope and K-12 protein examples distinct.

### Pathway boundary and experimental limits

completeness: supported. Targets: MetaCyc:PYRIDOXSYN-PWY.

The DXP-dependent E. coli PLP pathway includes both precursor branches, PdxB regeneration and biochemical PdxH end-product inhibition. PdxA decarboxylation timing and the differing PdxH FMN occupancy reports remain explicit rather than silently reconciled.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PYRIDOXSYN-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc, UniProt, Rhea142 and ChEBI255; private-source-bindings.json; selected-source-files.json; source-reading-progress.json | supports | One MetaCyc original, seven UniProt originals, nine primary sources and Rhea142 bind all 32 references. New CHEBI:15801 and RHEA:49614 have independently inspected authority coverage; the record keeps species scope and K-12 protein examples distinct. |
| chemistry | MetaCyc:PYRIDOXSYN-PWY; draft-formal-chemistry-check.json; private-checks.json | supports | Eight issued Rhea directions have 40 explicit material roles, including a balanced alpha-ketoglutarate reduction. Six exact material handoffs connect the biosynthesis branches; NAD(H) cycling remains enzyme-bound in the PdxB interpretation. |
| primary | PMID:20831184,9696782,7751290,12896974,15026039,8706854,10225425,9371765,7860596; source-reading-progress.json; quote-text-check.json; retained original text and figure files | supports | PdxB bound-NAD regeneration is supported by cofactor extraction/HPLC and SerC/PdxA-coupled turnover. The R-product is inferred from stereoselective inhibition, and physiological ketoacid use is not measured flux. Epd/GapA redundancy, reverse-direction SerC assays, PdxA final-product MS, coupled PdxJ PNP formation, Dxs ThDP dependence and PdxH oxygen-dependent activity/inhibition retain preparation and access limits. |
| projection | data/pathways/pyridoxal-5-phosphate-biosynthesis-i.yaml; pages/records/MetaCyc_PYRIDOXSYN-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 75 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/plp-biosyn-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Exact database assertions, primary full text and indexed primary abstracts have distinct evidence scopes.
- CBORG quota limits and shared-library retrieval failures do not establish source absence.
- Drive publication of new imports remains pending until a successful publication receipt exists.
- PdxB regeneration is experimentally supported, while R-product stereochemistry and relative in vivo ketoacid flux remain inferred.
- Epd/GapA genetic redundancy does not directly establish isolated GapA catalysis.
- PdxA final product is supported; the location of the decarboxylation substep remains unresolved.
- The current PdxH annotation and the 1995 abstract differ in reported FMN occupancy; both source scopes remain explicit.
- Six selected primary studies were available only as indexed abstracts; detailed methods were not inspected.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Make 84 material, seven assembly and ten existing cofactor coefficients explicit; add seven molybdenum-cofactor handoffs, six PLP material handoffs, PdxB cofactor regeneration and PdxH inhibition; preserve construct and inference boundaries and exact source versions.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T210440Z-plp-biosyn-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of pyridoxal 5'-phosphate biosynthesis I
started_at: '2026-12-14T20:17:23Z'
finished_at: '2026-12-14T21:04:40Z'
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
summary: The 75-edge PLP graph adds bound-cofactor regeneration, material handoffs
  and PdxH inhibition with exact source and assay boundaries.
source:
  git_revision: 107d293c779152d0c68c45a911bd7f99ee53f38e
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 49621e6342ab2be09c45166e21287ecf8878b9b51d3d7844be96643e47c9fde4
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 6b42b9167bd92cd0a999aa491ae053c571c0a4603902bd643f2339f1d2b4422e
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 7b84a91f7d80e63a3fba2e9de3b7a93c6737e20ad6b10d60fa22851317a0a18d
    role: context
  - path: data/pathways/pyridoxal-5-phosphate-biosynthesis-i.yaml
    sha256: ea0cd131486b1af8add275538d88c34358710477a7d2c398b0ccdee39897a650
    role: target
  - path: research/causal_graphs/2026-12-10/hundred-and-twenty-fourth-batch-authority-additions.json
    sha256: 2ce34cb1ef1dc68d0dbc2d1a576a1e911139d027c64e880c20d94e719a7e43be
    role: context
  - path: research/causal_graphs/2026-12-10/plp-biosyn-bacteria-sources.json
    sha256: 51bac1dce175d993eca09a14e998bfc9ef9d7afc579007f763277924a3febe35
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
    role: context
targets:
- target_id: MetaCyc:PYRIDOXSYN-PWY
  path: data/pathways/pyridoxal-5-phosphate-biosynthesis-i.yaml
  label: pyridoxal 5'-phosphate biosynthesis I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pyridoxal-5-phosphate-biosynthesis-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PYRIDOXSYN-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PYRIDOXSYN-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PYRIDOXSYN-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PYRIDOXSYN-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PYRIDOXSYN-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PYRIDOXSYN-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8341 passed, 3 skipped, 22 warnings in 2401.53s (0:40:01) ===========
  target_ids:
  - MetaCyc:PYRIDOXSYN-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PYRIDOXSYN-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PYRIDOXSYN-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: No source mappings changed; all parsed export rows preserved.
  target_ids:
  - MetaCyc:PYRIDOXSYN-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch124/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch124/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 75 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PYRIDOXSYN-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PYRIDOXSYN-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc, UniProt, Rhea142 and ChEBI255
  locator: private-source-bindings.json; selected-source-files.json; source-reading-progress.json
  summary: One MetaCyc original, seven UniProt originals, nine primary sources and
    Rhea142 bind all 32 references. New CHEBI:15801 and RHEA:49614 have independently
    inspected authority coverage; the record keeps species scope and K-12 protein
    examples distinct.
  accessed_at: '2026-12-14T21:04:40Z'
  support: supports
- evidence_id: chemistry
  kind: record_content
  reference: MetaCyc:PYRIDOXSYN-PWY
  locator: draft-formal-chemistry-check.json; private-checks.json
  summary: Eight issued Rhea directions have 40 explicit material roles, including
    a balanced alpha-ketoglutarate reduction. Six exact material handoffs connect
    the biosynthesis branches; NAD(H) cycling remains enzyme-bound in the PdxB interpretation.
  accessed_at: '2026-12-14T21:04:40Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:20831184,9696782,7751290,12896974,15026039,8706854,10225425,9371765,7860596
  locator: source-reading-progress.json; quote-text-check.json; retained original
    text and figure files
  summary: PdxB bound-NAD regeneration is supported by cofactor extraction/HPLC and
    SerC/PdxA-coupled turnover. The R-product is inferred from stereoselective inhibition,
    and physiological ketoacid use is not measured flux. Epd/GapA redundancy, reverse-direction
    SerC assays, PdxA final-product MS, coupled PdxJ PNP formation, Dxs ThDP dependence
    and PdxH oxygen-dependent activity/inhibition retain preparation and access limits.
  accessed_at: '2026-12-14T21:04:40Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/pyridoxal-5-phosphate-biosynthesis-i.yaml; pages/records/MetaCyc_PYRIDOXSYN-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T21:04:40Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 75 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/plp-biosyn-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T21:04:40Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: chemistry
  area: graph
  topic: Source-scoped chemistry and dependencies
  outcome: supported
  summary: Eight issued Rhea directions have 40 explicit material roles, including
    a balanced alpha-ketoglutarate reduction. Six exact material handoffs connect
    the biosynthesis branches; NAD(H) cycling remains enzyme-bound in the PdxB interpretation.
  evidence_ids:
  - chemistry
  - primary
  target_ids:
  - MetaCyc:PYRIDOXSYN-PWY
- assessment_id: identity
  area: identity
  topic: Exact reference and organism identity
  outcome: supported
  summary: One MetaCyc original, seven UniProt originals, nine primary sources and
    Rhea142 bind all 32 references. New CHEBI:15801 and RHEA:49614 have independently
    inspected authority coverage; the record keeps species scope and K-12 protein
    examples distinct.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:PYRIDOXSYN-PWY
- assessment_id: coverage
  area: completeness
  topic: Pathway boundary and experimental limits
  outcome: supported
  summary: The DXP-dependent E. coli PLP pathway includes both precursor branches,
    PdxB regeneration and biochemical PdxH end-product inhibition. PdxA decarboxylation
    timing and the differing PdxH FMN occupancy reports remain explicit rather than
    silently reconciled.
  evidence_ids:
  - native
  - chemistry
  - primary
  target_ids:
  - MetaCyc:PYRIDOXSYN-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PYRIDOXSYN-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Exact database assertions, primary full text and indexed primary abstracts have
  distinct evidence scopes.
- CBORG quota limits and shared-library retrieval failures do not establish source
  absence.
- Drive publication of new imports remains pending until a successful publication
  receipt exists.
- PdxB regeneration is experimentally supported, while R-product stereochemistry and
  relative in vivo ketoacid flux remain inferred.
- Epd/GapA genetic redundancy does not directly establish isolated GapA catalysis.
- PdxA final product is supported; the location of the decarboxylation substep remains
  unresolved.
- The current PdxH annotation and the 1995 abstract differ in reported FMN occupancy;
  both source scopes remain explicit.
- Six selected primary studies were available only as indexed abstracts; detailed
  methods were not inspected.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Make 84 material, seven assembly
  and ten existing cofactor coefficients explicit; add seven molybdenum-cofactor handoffs,
  six PLP material handoffs, PdxB cofactor regeneration and PdxH inhibition; preserve
  construct and inference boundaries and exact source versions.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
