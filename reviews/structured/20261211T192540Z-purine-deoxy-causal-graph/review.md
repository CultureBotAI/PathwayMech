# Scientific self-review of E. coli purine deoxyribonucleoside degradation

- Review: 20261211T192540Z-purine-deoxy-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T18:20:21Z
- Finished UTC: 2026-12-11T19:25:40Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

52 evidence-scoped edges preserve every original reaction and add three supported inhibition relations. Exact chemistry, primary assay conditions and source-identity limits are retained.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 69ab312e2c2e3a7540b92a760a5780adc25d6d03.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| PathBank:SMP0002089 | data/pathways/purine-deoxyribonucleosides-degradation.yaml | maintained | Purine Deoxyribonucleosides Degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | PathBank:SMP0002089 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | PathBank:SMP0002089 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | PathBank:SMP0002089 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | PathBank:SMP0002089 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | PathBank:SMP0002089 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | PathBank:SMP0002089 | ========== 8251 passed, 3 skipped, 12 warnings in 3557.16s (0:59:17) =========== |
| just lint | passed | True | PathBank:SMP0002089 | All checks passed. |
| just render-pages | passed | True | PathBank:SMP0002089 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | PathBank:SMP0002089 | Every source mapping and SSSOM export byte preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch44/kgx | passed | True | PathBank:SMP0002089 | All 52 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | PathBank:SMP0002089 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: PathBank:SMP0002089.

Modern K-12 Add, DeoD, DeoB and DeoC reference identities are verified separately from historical preparations. The 1970 DeoB source is strain 103 thy- dra- met-, derived from K-12 58-161. The 1995 DERA source is DH5alpha/pVH17; 2007 E. coli comparator donor/expression strain remains unresolved. Historical Add sequence and inferred zinc are not equated to an exact present-day assayed construct.

### Balanced chemistry and exact handoffs

graph: supported. Targets: PathBank:SMP0002089.

Six reactions and 22 formal material roles independently balance against exact Rhea 142 directions and ChEBI 255 formulas/charges. Five exact chemical handoffs connect alternative deamination/phosphorolysis branches to DeoB and DeoC. PathBank RIGHT_TO_LEFT Add and reversible DeoD orientations are respected. Four source chemical representations need contextual protonation/stereochemistry bridges, not new exactMatch assertions.

### Preparation-specific catalysis, assembly and inhibition

evidence: supported. Targets: PathBank:SMP0002089.

The complete 1970 paper directly supports DeoB interconversion, alternative Co/Mn/Ni activation, phosphate inhibition dependent on pH, and added-zinc inhibition. Two-Mn stoichiometry is a modern by-similarity annotation, not a result of that paper. Full 1995 DERA evidence shows preparation/time-dependent monomer/dimer behavior. The full 2007 study directly measures E. coli DRP cleavage and high-acetaldehyde time-dependent inactivation; hyperthermophile properties and coupling reagents are not transferred.

### Bidirectional source coverage

completeness: supported. Targets: PathBank:SMP0002089.

All 49 original edges, participants, reactions and protein mappings are preserved. Three inhibition edges are added. Fourteen unsupported assay-taxon annotations are removed. Native and PathBank six-subunit DeoD coefficients agree; 1975 association language remains qualified. Every PathBank object and thirteen native MetaCyc frames were read.

### Unresolved physiological and source details

evidence: unknown. Targets: PathBank:SMP0002089.

The Add 1978 full paper remains unavailable; its exact assay context is not inferred and the Zn relation remains HAMAP-derived. DeoB 1975, DeoD 1975 and DERA 1982/2001 sources are abstract-only here. The 1970 and 1975 molecular-mass estimates are distinct. Physiological metal occupancy, intracellular inhibition strength and organism-wide flux remain unresolved.

### Native and generated agreement

representation: supported. Targets: PathBank:SMP0002089.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Original PathBank PW002077.owl; exact native MetaCyc frames; reviewed P22333/P0ABP8/P0A6K6/P0A6L0; Rhea 142 and ChEBI 255; PMID235429,1089430,6749498,7675789,30337572,4992818,17905878,1998686,11598300; Exact source hashes, complete reading receipts and edge-level locators retained with the selected sources. Full texts, original figure/page pixels, indexed abstracts and reviewed-source annotations retain distinct scopes. | supports | Six reactions and 22 formal material roles independently balance against exact Rhea 142 directions and ChEBI 255 formulas/charges. Five exact chemical handoffs connect alternative deamination/phosphorolysis branches to DeoB and DeoC. PathBank RIGHT_TO_LEFT Add and reversible DeoD orientations are respected. Four source chemical representations need contextual protonation/stereochemistry bridges, not new exactMatch assertions. |
| identity | Original PathBank PW002077.owl; exact native MetaCyc frames; reviewed P22333/P0ABP8/P0A6K6/P0A6L0; Rhea 142 and ChEBI 255; PMID235429,1089430,6749498,7675789,30337572,4992818,17905878,1998686,11598300; Exact source hashes, complete reading receipts and edge-level locators retained with the selected sources. Full texts, original figure/page pixels, indexed abstracts and reviewed-source annotations retain distinct scopes. | supports | Modern K-12 Add, DeoD, DeoB and DeoC reference identities are verified separately from historical preparations. The 1970 DeoB source is strain 103 thy- dra- met-, derived from K-12 58-161. The 1995 DERA source is DH5alpha/pVH17; 2007 E. coli comparator donor/expression strain remains unresolved. Historical Add sequence and inferred zinc are not equated to an exact present-day assayed construct. |
| primary | Original PathBank PW002077.owl; exact native MetaCyc frames; reviewed P22333/P0ABP8/P0A6K6/P0A6L0; Rhea 142 and ChEBI 255; PMID235429,1089430,6749498,7675789,30337572,4992818,17905878,1998686,11598300; Exact source hashes, complete reading receipts and edge-level locators retained with the selected sources. Full texts, original figure/page pixels, indexed abstracts and reviewed-source annotations retain distinct scopes. | supports | The complete 1970 paper directly supports DeoB interconversion, alternative Co/Mn/Ni activation, phosphate inhibition dependent on pH, and added-zinc inhibition. Two-Mn stoichiometry is a modern by-similarity annotation, not a result of that paper. Full 1995 DERA evidence shows preparation/time-dependent monomer/dimer behavior. The full 2007 study directly measures E. coli DRP cleavage and high-acetaldehyde time-dependent inactivation; hyperthermophile properties and coupling reagents are not transferred. |
| boundaries | Original PathBank PW002077.owl; exact native MetaCyc frames; reviewed P22333/P0ABP8/P0A6K6/P0A6L0; Rhea 142 and ChEBI 255; PMID235429,1089430,6749498,7675789,30337572,4992818,17905878,1998686,11598300; Exact source hashes, complete reading receipts and edge-level locators retained with the selected sources. Full texts, original figure/page pixels, indexed abstracts and reviewed-source annotations retain distinct scopes. | supports | The Add 1978 full paper remains unavailable; its exact assay context is not inferred and the Zn relation remains HAMAP-derived. DeoB 1975, DeoD 1975 and DERA 1982/2001 sources are abstract-only here. The 1970 and 1975 molecular-mass estimates are distinct. Physiological metal occupancy, intracellular inhibition strength and organism-wide flux remain unresolved. |
| projection | data/pathways/purine-deoxyribonucleosides-degradation.yaml; pages/records/PathBank_SMP0002089.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 52 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/purine-deoxy-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The Add 1978 full paper remains unavailable; its exact assay context is not inferred and the Zn relation remains HAMAP-derived. DeoB 1975, DeoD 1975 and DERA 1982/2001 sources are abstract-only here. The 1970 and 1975 molecular-mass estimates are distinct. Physiological metal occupancy, intracellular inhibition strength and organism-wide flux remain unresolved.
- No intracellular channeling, measured solution microspecies, universal microbial regulation or wild-type pathway flux is established.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Eighty edges preserve all seventy-four baseline edges and add six primary-supported inhibition relations. Nine reactions independently balance with thirty-five exact material roles. Historical assay strains, concentration-dependent effects, alternative metal activation, analog-bound assemblies and inferred cofactors retain their distinct evidence scopes. The corrected source pointer for PMID17827303 matches the inspected complete PMC article; the rejected CAPTCHA response is not selected evidence.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T192540Z-purine-deoxy-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of E. coli purine deoxyribonucleoside degradation
started_at: '2026-12-11T18:20:21Z'
finished_at: '2026-12-11T19:25:40Z'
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
summary: 52 evidence-scoped edges preserve every original reaction and add three supported
  inhibition relations. Exact chemistry, primary assay conditions and source-identity
  limits are retained.
source:
  git_revision: 69ab312e2c2e3a7540b92a760a5780adc25d6d03
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 5ed4013830212cfe9516cdd686fed67bfbeeb436f540aac30dfe8979643b40e8
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 41561c392d071fcce6e806366d14e2026bd990f920c35eb17a3aa636ddd1ef37
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: a63e58419486ce657b80345c694cc35c467095d1676ec007162df49323b33529
    role: context
  - path: data/pathways/purine-deoxyribonucleosides-degradation.yaml
    sha256: ffaa2cc32ed8495b26c25765dba0118b5b507a265c4a74dbaef269a76c071e9b
    role: target
  - path: research/causal_graphs/2026-12-10/forty-fourth-batch-authority-additions.json
    sha256: 6673052722750dd4ee8957811567110aeb73fd225ed1f58dc5e0a46f1ebe09d4
    role: context
  - path: research/causal_graphs/2026-12-10/purine-deoxy-sources.json
    sha256: b2aae15715ba6b59b582ce3a151b578c7ebd5cef56ad1ef8d90ad5ef6dc31faa
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: PathBank:SMP0002089
  path: data/pathways/purine-deoxyribonucleosides-degradation.yaml
  label: Purine Deoxyribonucleosides Degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/purine-deoxyribonucleosides-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - PathBank:SMP0002089
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002089
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002089
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002089
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002089
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002089
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 3557.16s (0:59:17) ===========
  target_ids:
  - PathBank:SMP0002089
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - PathBank:SMP0002089
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - PathBank:SMP0002089
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Every source mapping and SSSOM export byte preserved.
  target_ids:
  - PathBank:SMP0002089
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch44/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch44/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 52 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - PathBank:SMP0002089
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - PathBank:SMP0002089
evidence:
- evidence_id: native
  kind: database
  reference: Original PathBank PW002077.owl; exact native MetaCyc frames; reviewed
    P22333/P0ABP8/P0A6K6/P0A6L0; Rhea 142 and ChEBI 255; PMID235429,1089430,6749498,7675789,30337572,4992818,17905878,1998686,11598300
  locator: Exact source hashes, complete reading receipts and edge-level locators
    retained with the selected sources. Full texts, original figure/page pixels, indexed
    abstracts and reviewed-source annotations retain distinct scopes.
  summary: Six reactions and 22 formal material roles independently balance against
    exact Rhea 142 directions and ChEBI 255 formulas/charges. Five exact chemical
    handoffs connect alternative deamination/phosphorolysis branches to DeoB and DeoC.
    PathBank RIGHT_TO_LEFT Add and reversible DeoD orientations are respected. Four
    source chemical representations need contextual protonation/stereochemistry bridges,
    not new exactMatch assertions.
  accessed_at: '2026-12-11T19:25:40Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: Original PathBank PW002077.owl; exact native MetaCyc frames; reviewed
    P22333/P0ABP8/P0A6K6/P0A6L0; Rhea 142 and ChEBI 255; PMID235429,1089430,6749498,7675789,30337572,4992818,17905878,1998686,11598300
  locator: Exact source hashes, complete reading receipts and edge-level locators
    retained with the selected sources. Full texts, original figure/page pixels, indexed
    abstracts and reviewed-source annotations retain distinct scopes.
  summary: Modern K-12 Add, DeoD, DeoB and DeoC reference identities are verified
    separately from historical preparations. The 1970 DeoB source is strain 103 thy-
    dra- met-, derived from K-12 58-161. The 1995 DERA source is DH5alpha/pVH17; 2007
    E. coli comparator donor/expression strain remains unresolved. Historical Add
    sequence and inferred zinc are not equated to an exact present-day assayed construct.
  accessed_at: '2026-12-11T19:25:40Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: Original PathBank PW002077.owl; exact native MetaCyc frames; reviewed
    P22333/P0ABP8/P0A6K6/P0A6L0; Rhea 142 and ChEBI 255; PMID235429,1089430,6749498,7675789,30337572,4992818,17905878,1998686,11598300
  locator: Exact source hashes, complete reading receipts and edge-level locators
    retained with the selected sources. Full texts, original figure/page pixels, indexed
    abstracts and reviewed-source annotations retain distinct scopes.
  summary: The complete 1970 paper directly supports DeoB interconversion, alternative
    Co/Mn/Ni activation, phosphate inhibition dependent on pH, and added-zinc inhibition.
    Two-Mn stoichiometry is a modern by-similarity annotation, not a result of that
    paper. Full 1995 DERA evidence shows preparation/time-dependent monomer/dimer
    behavior. The full 2007 study directly measures E. coli DRP cleavage and high-acetaldehyde
    time-dependent inactivation; hyperthermophile properties and coupling reagents
    are not transferred.
  accessed_at: '2026-12-11T19:25:40Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: Original PathBank PW002077.owl; exact native MetaCyc frames; reviewed
    P22333/P0ABP8/P0A6K6/P0A6L0; Rhea 142 and ChEBI 255; PMID235429,1089430,6749498,7675789,30337572,4992818,17905878,1998686,11598300
  locator: Exact source hashes, complete reading receipts and edge-level locators
    retained with the selected sources. Full texts, original figure/page pixels, indexed
    abstracts and reviewed-source annotations retain distinct scopes.
  summary: The Add 1978 full paper remains unavailable; its exact assay context is
    not inferred and the Zn relation remains HAMAP-derived. DeoB 1975, DeoD 1975 and
    DERA 1982/2001 sources are abstract-only here. The 1970 and 1975 molecular-mass
    estimates are distinct. Physiological metal occupancy, intracellular inhibition
    strength and organism-wide flux remain unresolved.
  accessed_at: '2026-12-11T19:25:40Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/purine-deoxyribonucleosides-degradation.yaml; pages/records/PathBank_SMP0002089.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T19:25:40Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 52 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/purine-deoxy-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T19:25:40Z'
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
  summary: Modern K-12 Add, DeoD, DeoB and DeoC reference identities are verified
    separately from historical preparations. The 1970 DeoB source is strain 103 thy-
    dra- met-, derived from K-12 58-161. The 1995 DERA source is DH5alpha/pVH17; 2007
    E. coli comparator donor/expression strain remains unresolved. Historical Add
    sequence and inferred zinc are not equated to an exact present-day assayed construct.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - PathBank:SMP0002089
- assessment_id: material
  area: graph
  topic: Balanced chemistry and exact handoffs
  outcome: supported
  summary: Six reactions and 22 formal material roles independently balance against
    exact Rhea 142 directions and ChEBI 255 formulas/charges. Five exact chemical
    handoffs connect alternative deamination/phosphorolysis branches to DeoB and DeoC.
    PathBank RIGHT_TO_LEFT Add and reversible DeoD orientations are respected. Four
    source chemical representations need contextual protonation/stereochemistry bridges,
    not new exactMatch assertions.
  evidence_ids:
  - native
  target_ids:
  - PathBank:SMP0002089
- assessment_id: causality
  area: evidence
  topic: Preparation-specific catalysis, assembly and inhibition
  outcome: supported
  summary: The complete 1970 paper directly supports DeoB interconversion, alternative
    Co/Mn/Ni activation, phosphate inhibition dependent on pH, and added-zinc inhibition.
    Two-Mn stoichiometry is a modern by-similarity annotation, not a result of that
    paper. Full 1995 DERA evidence shows preparation/time-dependent monomer/dimer
    behavior. The full 2007 study directly measures E. coli DRP cleavage and high-acetaldehyde
    time-dependent inactivation; hyperthermophile properties and coupling reagents
    are not transferred.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - PathBank:SMP0002089
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All 49 original edges, participants, reactions and protein mappings are
    preserved. Three inhibition edges are added. Fourteen unsupported assay-taxon
    annotations are removed. Native and PathBank six-subunit DeoD coefficients agree;
    1975 association language remains qualified. Every PathBank object and thirteen
    native MetaCyc frames were read.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Modern K-12 Add, DeoD, DeoB and DeoC reference identities are verified
      separately from historical preparations. The 1970 DeoB source is strain 103
      thy- dra- met-, derived from K-12 58-161. The 1995 DERA source is DH5alpha/pVH17;
      2007 E. coli comparator donor/expression strain remains unresolved. Historical
      Add sequence and inferred zinc are not equated to an exact present-day assayed
      construct.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Six reactions and 22 formal material roles independently balance against
      exact Rhea 142 directions and ChEBI 255 formulas/charges. Five exact chemical
      handoffs connect alternative deamination/phosphorolysis branches to DeoB and
      DeoC. PathBank RIGHT_TO_LEFT Add and reversible DeoD orientations are respected.
      Four source chemical representations need contextual protonation/stereochemistry
      bridges, not new exactMatch assertions.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 49 original edges, participants, reactions and protein mappings are
      preserved. Three inhibition edges are added. Fourteen unsupported assay-taxon
      annotations are removed. Native and PathBank six-subunit DeoD coefficients agree;
      1975 association language remains qualified. Every PathBank object and thirteen
      native MetaCyc frames were read.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Original complete papers and figure/page pixels, primary abstracts, database
      assertions and inferred annotations are distinguished; explicit source contradictions
      remain bounded.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - PathBank:SMP0002089
- assessment_id: limits
  area: evidence
  topic: Unresolved physiological and source details
  outcome: unknown
  summary: The Add 1978 full paper remains unavailable; its exact assay context is
    not inferred and the Zn relation remains HAMAP-derived. DeoB 1975, DeoD 1975 and
    DERA 1982/2001 sources are abstract-only here. The 1970 and 1975 molecular-mass
    estimates are distinct. Physiological metal occupancy, intracellular inhibition
    strength and organism-wide flux remain unresolved.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - PathBank:SMP0002089
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - PathBank:SMP0002089
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The Add 1978 full paper remains unavailable; its exact assay context is not inferred
  and the Zn relation remains HAMAP-derived. DeoB 1975, DeoD 1975 and DERA 1982/2001
  sources are abstract-only here. The 1970 and 1975 molecular-mass estimates are distinct.
  Physiological metal occupancy, intracellular inhibition strength and organism-wide
  flux remain unresolved.
- No intracellular channeling, measured solution microspecies, universal microbial
  regulation or wild-type pathway flux is established.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Eighty edges preserve
  all seventy-four baseline edges and add six primary-supported inhibition relations.
  Nine reactions independently balance with thirty-five exact material roles. Historical
  assay strains, concentration-dependent effects, alternative metal activation, analog-bound
  assemblies and inferred cofactors retain their distinct evidence scopes. The corrected
  source pointer for PMID17827303 matches the inspected complete PMC article; the
  rejected CAPTCHA response is not selected evidence.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
