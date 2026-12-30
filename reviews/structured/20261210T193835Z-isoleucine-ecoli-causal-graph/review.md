# E. coli isoleucine synthesis: overall threonine deamination, scoped components and primary causal evidence

- Review: 20261210T193835Z-isoleucine-ecoli-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T19:05:28Z
- Finished UTC: 2026-12-10T19:38:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Eight reactions are represented in 106 edges, including overall threonine deamination and its three components. Balanced material roles and handoffs, seven source complexes, nine component relations and cytosol annotations are explicit. Primary assays qualify IlvA regulation, AHAS-I/III, IlvC and IlvE activity; component chemistry and alternative enzyme scope remain bounded.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base f819fd7b777f646b5fc1087b7942e0ad2588443f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:ILEUSYN-PWY | data/pathways/l-isoleucine-biosynthesis-i-from-threonine.yaml | maintained | L-isoleucine biosynthesis I (from threonine) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:ILEUSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:ILEUSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:ILEUSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:ILEUSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:ILEUSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:ILEUSYN-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 1935.29s (0:32:15) =========== |
| just lint | passed | True | MetaCyc:ILEUSYN-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:ILEUSYN-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:ILEUSYN-PWY | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch12/kgx | passed | True | MetaCyc:ILEUSYN-PWY | All 106 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:ILEUSYN-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:ILEUSYN-PWY.

TdcB is an alternative catabolic capacity, not a required major biosynthetic catalyst. RidA remains similarity-supported. Source complex coefficients are not invariant cellular occupancy. IlvD cluster nuclearity remains unresolved; FAD and other cofactor annotations retain their evidence tiers.

### Complete material chemistry

graph: supported. Targets: MetaCyc:ILEUSYN-PWY.

All eight equations balance; RHEA:40676 + RHEA:39968 + RHEA:39976 cancel exactly to RHEA:22109. Native enamine/imine intermediates differ in protonation and E/Z specificity from Rhea. Their correspondence is explicitly contextual, not an exact chemical mapping.

### Catalytic and regulatory evidence

evidence: supported. Targets: MetaCyc:ILEUSYN-PWY.

IlvA overall 2-oxobutanoate formation and effector shifts, AHAS chromatography, K-12 IlvC extract assays and IlvE coupled forward transamination support five qualified catalytic and four regulatory edges. Fisher reports relative specific activity, not an explicitly measured Vmax.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:ILEUSYN-PWY.

All seven source component/downstream reactions plus the overall reaction, 29 material roles, six handoffs, eight pathway memberships and three component-to-overall memberships are covered. Seven source complexes and nine component/location relations are explicit. EC and IlvA/TdcB overall activity do not establish isolated-component turnover. Six existing mappings are refreshed; additional source regulatory or side-reaction assertions are not silently promoted.

### Unresolved experimental scope

evidence: unknown. Targets: MetaCyc:ILEUSYN-PWY.

IlvE substrate stereoisomer mixture does not directly resolve the exact S-isomer reaction; its partial sequence differs from the reference. Ratzkin uses racemic substrate and has conflicting Table 3 strain labels. IlvD and E. coli RidA primary methods remain uninspected. No isoleucinosome, channeling or atomic mechanism is inferred.

### Native and generated agreement

representation: supported. Targets: MetaCyc:ILEUSYN-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:ILEUSYN-PWY and 35 exact native frames; Rhea 142; ChEBI 255; Original pathway order and reaction material roles; complete eight-family closure; independent structures, formulas, charge and component cancellation. | supports | All eight equations balance; RHEA:40676 + RHEA:39968 + RHEA:39976 cancel exactly to RHEA:22109. Native enamine/imine intermediates differ in protonation and E/Z specificity from Rhea. Their correspondence is explicitly contextual, not an exact chemical mapping. |
| identity | Ten reviewed UniProt entries and exact native protein/complex frames; Catalytic and cofactor evidence codes, native taxa/components/locations, six mapping locators and intermediate structures. | supports | TdcB is an alternative catabolic capacity, not a required major biosynthetic catalyst. RidA remains similarity-supported. Source complex coefficients are not invariant cellular occupancy. IlvD cluster nuclearity remains unresolved; FAD and other cofactor annotations retain their evidence tiers. |
| primary | PMID:8407838; PMID:4562389; PMID:3301814; PMID:378964; Complete Fisher original PDF and all figures/tables; all Ratzkin, Barak and Lee/Peng original scans. | supports | IlvA overall 2-oxobutanoate formation and effector shifts, AHAS chromatography, K-12 IlvC extract assays and IlvE coupled forward transamination support five qualified catalytic and four regulatory edges. Fisher reports relative specific activity, not an explicitly measured Vmax. |
| boundaries | Four inspected primary papers; native component/annotation conflicts; inaccessible background full texts; WT versus mutants, constructs, substrate mixtures, Table 3 strain labels, referenced readout methods and component chemistry. | supports | IlvE substrate stereoisomer mixture does not directly resolve the exact S-isomer reaction; its partial sequence differs from the reference. Ratzkin uses racemic substrate and has conflicting Table 3 strain labels. IlvD and E. coli RidA primary methods remain uninspected. No isoleucinosome, channeling or atomic mechanism is inferred. |
| projection | data/pathways/l-isoleucine-biosynthesis-i-from-threonine.yaml; pages/records/MetaCyc_ILEUSYN-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 106 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/isoleucine-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Threonine component representations differ from native MetaCyc in protonation and enamine E/Z specificity; they are not exact chemical mappings.
- Complete primary IlvD assay methods and E. coli RidA assays were not inspected; these catalytic assignments remain source-scoped. Iron-sulfur cluster nuclearity remains unresolved.
- TdcB is retained only as alternative catabolic capacity; neither a required nor a major biosynthetic contribution is asserted.
- Historical full construct sequences remain unresolved. IlvE partial sequence differs from modern P0AB80; its substrate mixture does not directly resolve the exact S-isomer reaction.
- Ratzkin assays are extract activity; full readout details refer to an earlier method, and Table 3 strain labels conflict. No atomic mechanism, channeling, or isoleucinosome is inferred.
- Complex stoichiometry and cofactor annotations do not establish invariant cellular occupancy.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected microbial records were held unchanged during the required full suite. Seven MetaCyc complex identities were added from their independently inspected native frames; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T193835Z-isoleucine-ecoli-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'E. coli isoleucine synthesis: overall threonine deamination, scoped components
  and primary causal evidence'
started_at: '2026-12-10T19:05:28Z'
finished_at: '2026-12-10T19:38:35Z'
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
summary: Eight reactions are represented in 106 edges, including overall threonine
  deamination and its three components. Balanced material roles and handoffs, seven
  source complexes, nine component relations and cytosol annotations are explicit.
  Primary assays qualify IlvA regulation, AHAS-I/III, IlvC and IlvE activity; component
  chemistry and alternative enzyme scope remain bounded.
source:
  git_revision: f819fd7b777f646b5fc1087b7942e0ad2588443f
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 9f83c5b114091ede47136d190133c0cd5f108fdf31f7344a87a01d986271401c
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: d963ee557fa1f612f89e262a30c3565d5e47859b61f825fe9aa232d3409f8ea8
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 6f30df17d926362844734e05a68dfdee77181b1296b7ff16fd38a33bf0becf2b
    role: context
  - path: data/pathways/l-isoleucine-biosynthesis-i-from-threonine.yaml
    sha256: 76954f049748278729c715761bf00fa29e98c58cc35d82f966a332427e1f3e27
    role: target
  - path: research/causal_graphs/2026-12-10/isoleucine-ecoli-sources.json
    sha256: bfc4af78578247debdacd3a81dadcaada9e984dad8b7db1d040f17cc61a8fbf1
    role: context
  - path: research/causal_graphs/2026-12-10/twelfth-batch-authority-additions.json
    sha256: 1ca79588500c62dcc9f2eba5c6d913faf78303ad0f4e12d3b9e9582e52ff4934
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:ILEUSYN-PWY
  path: data/pathways/l-isoleucine-biosynthesis-i-from-threonine.yaml
  label: L-isoleucine biosynthesis I (from threonine)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-isoleucine-biosynthesis-i-from-threonine.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:ILEUSYN-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:ILEUSYN-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:ILEUSYN-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:ILEUSYN-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:ILEUSYN-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:ILEUSYN-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 1935.29s (0:32:15) ===========
  target_ids:
  - MetaCyc:ILEUSYN-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:ILEUSYN-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:ILEUSYN-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:ILEUSYN-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch12/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch12/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 106 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:ILEUSYN-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:ILEUSYN-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:ILEUSYN-PWY and 35 exact native frames; Rhea 142; ChEBI 255
  locator: Original pathway order and reaction material roles; complete eight-family
    closure; independent structures, formulas, charge and component cancellation.
  summary: All eight equations balance; RHEA:40676 + RHEA:39968 + RHEA:39976 cancel
    exactly to RHEA:22109. Native enamine/imine intermediates differ in protonation
    and E/Z specificity from Rhea. Their correspondence is explicitly contextual,
    not an exact chemical mapping.
  accessed_at: '2026-12-10T19:38:35Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: Ten reviewed UniProt entries and exact native protein/complex frames
  locator: Catalytic and cofactor evidence codes, native taxa/components/locations,
    six mapping locators and intermediate structures.
  summary: TdcB is an alternative catabolic capacity, not a required major biosynthetic
    catalyst. RidA remains similarity-supported. Source complex coefficients are not
    invariant cellular occupancy. IlvD cluster nuclearity remains unresolved; FAD
    and other cofactor annotations retain their evidence tiers.
  accessed_at: '2026-12-10T19:38:35Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:8407838; PMID:4562389; PMID:3301814; PMID:378964
  locator: Complete Fisher original PDF and all figures/tables; all Ratzkin, Barak
    and Lee/Peng original scans.
  summary: IlvA overall 2-oxobutanoate formation and effector shifts, AHAS chromatography,
    K-12 IlvC extract assays and IlvE coupled forward transamination support five
    qualified catalytic and four regulatory edges. Fisher reports relative specific
    activity, not an explicitly measured Vmax.
  accessed_at: '2026-12-10T19:38:35Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: Four inspected primary papers; native component/annotation conflicts;
    inaccessible background full texts
  locator: WT versus mutants, constructs, substrate mixtures, Table 3 strain labels,
    referenced readout methods and component chemistry.
  summary: IlvE substrate stereoisomer mixture does not directly resolve the exact
    S-isomer reaction; its partial sequence differs from the reference. Ratzkin uses
    racemic substrate and has conflicting Table 3 strain labels. IlvD and E. coli
    RidA primary methods remain uninspected. No isoleucinosome, channeling or atomic
    mechanism is inferred.
  accessed_at: '2026-12-10T19:38:35Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-isoleucine-biosynthesis-i-from-threonine.yaml; pages/records/MetaCyc_ILEUSYN-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T19:38:35Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 106 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/isoleucine-ecoli-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T19:38:35Z'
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
  summary: TdcB is an alternative catabolic capacity, not a required major biosynthetic
    catalyst. RidA remains similarity-supported. Source complex coefficients are not
    invariant cellular occupancy. IlvD cluster nuclearity remains unresolved; FAD
    and other cofactor annotations retain their evidence tiers.
  evidence_ids:
  - identity
  - primary
  dimensions:
  - name: taxon_condition
    value: Reference K-12 proteins remain distinct from pEE28 IlvA crude extract in
      T31-4-452, Barak AHAS preparations, Ratzkin K-12 extracts and CU406(pGMM101)
      IlvE. TdcB retains catabolic alternative scope. RidA functional annotation is
      transferred from Salmonella by similarity, not a newly inspected E. coli experiment.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All eight equations balance; RHEA:40676 + RHEA:39968 + RHEA:39976 cancel
      exactly to RHEA:22109. Native enamine/imine intermediates differ in protonation
      and E/Z specificity from Rhea. Their correspondence is explicitly contextual,
      not an exact chemical mapping.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All seven source component/downstream reactions plus the overall reaction,
      29 material roles, six handoffs, eight pathway memberships and three component-to-overall
      memberships are covered. Seven source complexes and nine component/location
      relations are explicit. EC and IlvA/TdcB overall activity do not establish isolated-component
      turnover. Six existing mappings are refreshed; additional source regulatory
      or side-reaction assertions are not silently promoted.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, annotation evidence, preparation-specific measurements
      and unresolved interpretation are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:ILEUSYN-PWY
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All eight equations balance; RHEA:40676 + RHEA:39968 + RHEA:39976 cancel
    exactly to RHEA:22109. Native enamine/imine intermediates differ in protonation
    and E/Z specificity from Rhea. Their correspondence is explicitly contextual,
    not an exact chemical mapping.
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: Reference K-12 proteins remain distinct from pEE28 IlvA crude extract in
      T31-4-452, Barak AHAS preparations, Ratzkin K-12 extracts and CU406(pGMM101)
      IlvE. TdcB retains catabolic alternative scope. RidA functional annotation is
      transferred from Salmonella by similarity, not a newly inspected E. coli experiment.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All eight equations balance; RHEA:40676 + RHEA:39968 + RHEA:39976 cancel
      exactly to RHEA:22109. Native enamine/imine intermediates differ in protonation
      and E/Z specificity from Rhea. Their correspondence is explicitly contextual,
      not an exact chemical mapping.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All seven source component/downstream reactions plus the overall reaction,
      29 material roles, six handoffs, eight pathway memberships and three component-to-overall
      memberships are covered. Seven source complexes and nine component/location
      relations are explicit. EC and IlvA/TdcB overall activity do not establish isolated-component
      turnover. Six existing mappings are refreshed; additional source regulatory
      or side-reaction assertions are not silently promoted.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, annotation evidence, preparation-specific measurements
      and unresolved interpretation are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:ILEUSYN-PWY
- assessment_id: causality
  area: evidence
  topic: Catalytic and regulatory evidence
  outcome: supported
  summary: IlvA overall 2-oxobutanoate formation and effector shifts, AHAS chromatography,
    K-12 IlvC extract assays and IlvE coupled forward transamination support five
    qualified catalytic and four regulatory edges. Fisher reports relative specific
    activity, not an explicitly measured Vmax.
  evidence_ids:
  - primary
  - identity
  dimensions:
  - name: taxon_condition
    value: Reference K-12 proteins remain distinct from pEE28 IlvA crude extract in
      T31-4-452, Barak AHAS preparations, Ratzkin K-12 extracts and CU406(pGMM101)
      IlvE. TdcB retains catabolic alternative scope. RidA functional annotation is
      transferred from Salmonella by similarity, not a newly inspected E. coli experiment.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All eight equations balance; RHEA:40676 + RHEA:39968 + RHEA:39976 cancel
      exactly to RHEA:22109. Native enamine/imine intermediates differ in protonation
      and E/Z specificity from Rhea. Their correspondence is explicitly contextual,
      not an exact chemical mapping.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All seven source component/downstream reactions plus the overall reaction,
      29 material roles, six handoffs, eight pathway memberships and three component-to-overall
      memberships are covered. Seven source complexes and nine component/location
      relations are explicit. EC and IlvA/TdcB overall activity do not establish isolated-component
      turnover. Six existing mappings are refreshed; additional source regulatory
      or side-reaction assertions are not silently promoted.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, annotation evidence, preparation-specific measurements
      and unresolved interpretation are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:ILEUSYN-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All seven source component/downstream reactions plus the overall reaction,
    29 material roles, six handoffs, eight pathway memberships and three component-to-overall
    memberships are covered. Seven source complexes and nine component/location relations
    are explicit. EC and IlvA/TdcB overall activity do not establish isolated-component
    turnover. Six existing mappings are refreshed; additional source regulatory or
    side-reaction assertions are not silently promoted.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Reference K-12 proteins remain distinct from pEE28 IlvA crude extract in
      T31-4-452, Barak AHAS preparations, Ratzkin K-12 extracts and CU406(pGMM101)
      IlvE. TdcB retains catabolic alternative scope. RidA functional annotation is
      transferred from Salmonella by similarity, not a newly inspected E. coli experiment.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All eight equations balance; RHEA:40676 + RHEA:39968 + RHEA:39976 cancel
      exactly to RHEA:22109. Native enamine/imine intermediates differ in protonation
      and E/Z specificity from Rhea. Their correspondence is explicitly contextual,
      not an exact chemical mapping.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All seven source component/downstream reactions plus the overall reaction,
      29 material roles, six handoffs, eight pathway memberships and three component-to-overall
      memberships are covered. Seven source complexes and nine component/location
      relations are explicit. EC and IlvA/TdcB overall activity do not establish isolated-component
      turnover. Six existing mappings are refreshed; additional source regulatory
      or side-reaction assertions are not silently promoted.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, annotation evidence, preparation-specific measurements
      and unresolved interpretation are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:ILEUSYN-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: IlvE substrate stereoisomer mixture does not directly resolve the exact
    S-isomer reaction; its partial sequence differs from the reference. Ratzkin uses
    racemic substrate and has conflicting Table 3 strain labels. IlvD and E. coli
    RidA primary methods remain uninspected. No isoleucinosome, channeling or atomic
    mechanism is inferred.
  evidence_ids:
  - boundaries
  - primary
  dimensions:
  - name: taxon_condition
    value: Reference K-12 proteins remain distinct from pEE28 IlvA crude extract in
      T31-4-452, Barak AHAS preparations, Ratzkin K-12 extracts and CU406(pGMM101)
      IlvE. TdcB retains catabolic alternative scope. RidA functional annotation is
      transferred from Salmonella by similarity, not a newly inspected E. coli experiment.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All eight equations balance; RHEA:40676 + RHEA:39968 + RHEA:39976 cancel
      exactly to RHEA:22109. Native enamine/imine intermediates differ in protonation
      and E/Z specificity from Rhea. Their correspondence is explicitly contextual,
      not an exact chemical mapping.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All seven source component/downstream reactions plus the overall reaction,
      29 material roles, six handoffs, eight pathway memberships and three component-to-overall
      memberships are covered. Seven source complexes and nine component/location
      relations are explicit. EC and IlvA/TdcB overall activity do not establish isolated-component
      turnover. Six existing mappings are refreshed; additional source regulatory
      or side-reaction assertions are not silently promoted.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, annotation evidence, preparation-specific measurements
      and unresolved interpretation are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:ILEUSYN-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:ILEUSYN-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Threonine component representations differ from native MetaCyc in protonation and
  enamine E/Z specificity; they are not exact chemical mappings.
- Complete primary IlvD assay methods and E. coli RidA assays were not inspected;
  these catalytic assignments remain source-scoped. Iron-sulfur cluster nuclearity
  remains unresolved.
- TdcB is retained only as alternative catabolic capacity; neither a required nor
  a major biosynthetic contribution is asserted.
- Historical full construct sequences remain unresolved. IlvE partial sequence differs
  from modern P0AB80; its substrate mixture does not directly resolve the exact S-isomer
  reaction.
- Ratzkin assays are extract activity; full readout details refer to an earlier method,
  and Table 3 strain labels conflict. No atomic mechanism, channeling, or isoleucinosome
  is inferred.
- Complex stoichiometry and cofactor annotations do not establish invariant cellular
  occupancy.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected microbial records were held unchanged during the required full suite.
  Seven MetaCyc complex identities were added from their independently inspected native
  frames; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
