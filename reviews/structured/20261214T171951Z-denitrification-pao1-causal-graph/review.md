# Scientific self-review of nitrate reduction I (denitrification)

- Review: 20261214T171951Z-denitrification-pao1-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T16:24:32Z
- Finished UTC: 2026-12-14T17:19:51Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The75-edge PAO1 graph gains36 explicit coefficients, four chemical mappings and two structure-preparation qualifications. Primary source bindings and the NarL3 assertion are corrected;24 original source bodies and the version-specific nitrate proton terms remain unresolved.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d2df9bf535f5853fdc6835265f0e3ba23c949af2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:DENITRIFICATION-PWY | data/pathways/nitrate-reduction-i-denitrification.yaml | maintained | nitrate reduction I (denitrification) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:DENITRIFICATION-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:DENITRIFICATION-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:DENITRIFICATION-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:DENITRIFICATION-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:DENITRIFICATION-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:DENITRIFICATION-PWY | ========== 8341 passed, 3 skipped, 22 warnings in 3272.53s (0:54:32) =========== |
| just lint | passed | True | MetaCyc:DENITRIFICATION-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:DENITRIFICATION-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:DENITRIFICATION-PWY | Four exact PAO1 chemical mappings added; all25 existing E. coli mappings and all unrelated parsed rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch116/kgx | passed | True | MetaCyc:DENITRIFICATION-PWY | All 75 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:DENITRIFICATION-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Directional reaction and material bookkeeping

graph: supported. Targets: MetaCyc:DENITRIFICATION-PWY.

Five formal equations cover29 material occurrences. Carrier scaffolds and relative redox-equivalent charges are conditional bookkeeping, not absolute protein formulas. Vectorial proton terms retained from native descriptions balance formally but are absent from the older comparison source.

### Source identifiers and experimental preparation scope

identity: supported. Targets: MetaCyc:DENITRIFICATION-PWY.

Thirty exact original file bindings,18 verified external Semantic SQL bindings with registered selected projections and one web-only main article are distinguished from24 unrecovered historical originals.27 material coefficients are corroborated in22.5; nine cofactor counts retain their annotation evidence tier. Two omitted vectorial terms are not verified by22.5.

### Remaining exact-source or assembly support

completeness: unknown. Targets: MetaCyc:DENITRIFICATION-PWY.

Twenty-four cited27.0 original bodies remain unrecovered. The independently inspected22.5 nitrate-reductase equation lacks two vectorial proton terms retained by the graph. Formal balance and physiological Nar evidence do not independently verify those source-version-specific terms.

### Native and generated agreement

representation: supported. Targets: MetaCyc:DENITRIFICATION-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### native-source-gap: Native nitrate vectorial-proton source cannot be fully replayed

major / open / confirmed; issue key: denitrification-20261213-source-version-gap.

Twenty-four cited27.0 original bodies remain unrecovered. The independently inspected22.5 nitrate-reductase equation lacks two vectorial proton terms retained by the graph. Formal balance and physiological Nar evidence do not independently verify those source-version-specific terms.

## Recommended Actions And Acceptance Checks

### resolve-native-source-gap

Recover and inspect the exact27.0 source bodies or a documented current successor, then verify each native pathway/reaction/carrier assertion and resolve vectorial proton bookkeeping with organism-specific evidence.

- Preserve exact source versions, organism and preparation boundaries; do not replace unavailable originals with older snapshots without documenting changes.
- Save supported record changes through native history, run required gates, inspect generated projections and persist a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc/EcoCyc, UniProt, ChEBI255, GO2026-07-26 and Rhea142 as applicable; draft-identifier-check.json; selected-source-files.json; draft-report.json; denit-coefficient-mapping-proof.json; denit-protein-replay.json; ecoli-evidence-replay.json; ecoli-additional-chemical-proof.json | supports | Thirty exact original file bindings,18 verified external Semantic SQL bindings with registered selected projections and one web-only main article are distinguished from24 unrecovered historical originals.27 material coefficients are corroborated in22.5; nine cofactor counts retain their annotation evidence tier. Two omitted vectorial terms are not verified by22.5. |
| chemistry | MetaCyc:DENITRIFICATION-PWY; denit-formal-chemistry-proof.json; denit-older-source-comparison.json; ecoli-chemistry-proof.json | supports | Five formal equations cover29 material occurrences. Carrier scaffolds and relative redox-equivalent charges are conditional bookkeeping, not absolute protein formulas. Vectorial proton terms retained from native descriptions balance formally but are absent from the older comparison source. |
| primary | PMID:16391109,17400734,19935885,7768875,3937493,30093706,25386171,9331415,21109633,7711073,15504726,9308169; DOI:10.1126/science.1195591; DOI:10.2210/pdb3o0r/pdb; primary-reading-progress.json; ecoli-indexed-primary-reading-receipt.json; denit-primary-reading-progress.json; denit-additional-reading-receipt.json; denit-structure-sequence-proof.json | supports | PAO1 regulatory and transport studies retain mutant, promoter, strain and assay limits. The NarL3 table retains activity despite stronger prose. Corrections were separately read. The cNOR main article was read through author-uploaded web text, not a local full-text body.3O0R has one fewer NorB arginine within a repeat and a NorC N100/K100 difference; no unique deleted arginine or sequence-exact current preparation is claimed. |
| projection | data/pathways/nitrate-reduction-i-denitrification.yaml; pages/records/MetaCyc_DENITRIFICATION-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 75 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/denitrification-pao1-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Original MetaCyc27.0 bodies for24references remain unavailable. The22.5 nitrate-reductase equation lacks two vectorial proton terms and is not an equivalent replacement.
- Formal antiport convention does not establish an exact PAO1 transport mode or unique catalyst; generic carriers do not fix physiological partners.
- Rule-based cofactor counts and whole-cell expression evidence retain their evidence tier; cNOR nonpumping interpretation is not a fresh calibrated measurement.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Preserve all175 microbial edge identities and endpoints. Add99 explicit source-scoped coefficients and four chemical mappings, qualify two cNOR structural preparations, correct the ambiguous NorB repeat deletion and NarL3 reporter assertion, repair E. coli evidence locators and verify inhibitor identities. Preserve the24 unrecovered denitrification originals, nitrate vectorial-proton version mismatch, NRZ assembly conflict and condition-specific coupling limits.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T171951Z-denitrification-pao1-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of nitrate reduction I (denitrification)
started_at: '2026-12-14T16:24:32Z'
finished_at: '2026-12-14T17:19:51Z'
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
summary: The75-edge PAO1 graph gains36 explicit coefficients, four chemical mappings
  and two structure-preparation qualifications. Primary source bindings and the NarL3
  assertion are corrected;24 original source bodies and the version-specific nitrate
  proton terms remain unresolved.
source:
  git_revision: d2df9bf535f5853fdc6835265f0e3ba23c949af2
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 49621e6342ab2be09c45166e21287ecf8878b9b51d3d7844be96643e47c9fde4
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: aa90b69c0967e1f414910de940147bf324bcbb65cd03d685810b395824ed9858
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 2c1b4ebb3acd3f662de93b9a25fe5553cea05808049f279dcdcf6cdd14180064
    role: context
  - path: data/pathways/nitrate-reduction-i-denitrification.yaml
    sha256: bd6cde51d14873bd632467ac179d50bb14df78edf1dc4e9dc6eb32beecccc00e
    role: target
  - path: research/causal_graphs/2026-12-10/denitrification-pao1-sources.json
    sha256: c0ac5cf846843a4a1acaf8d92bcd659c4079aa3050797b5eb40c5f1bfd043957
    role: context
  - path: research/causal_graphs/2026-12-10/hundred-and-sixteenth-batch-authority-additions.json
    sha256: bb9fa2445501a3011cd588d2f8ed688b0f82db02c32a37a6d4a6433057d967aa
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
    role: context
targets:
- target_id: MetaCyc:DENITRIFICATION-PWY
  path: data/pathways/nitrate-reduction-i-denitrification.yaml
  label: nitrate reduction I (denitrification)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nitrate-reduction-i-denitrification.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:DENITRIFICATION-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:DENITRIFICATION-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:DENITRIFICATION-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:DENITRIFICATION-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:DENITRIFICATION-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:DENITRIFICATION-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8341 passed, 3 skipped, 22 warnings in 3272.53s (0:54:32) ===========
  target_ids:
  - MetaCyc:DENITRIFICATION-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:DENITRIFICATION-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:DENITRIFICATION-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Four exact PAO1 chemical mappings added; all25 existing E. coli mappings
    and all unrelated parsed rows preserved.
  target_ids:
  - MetaCyc:DENITRIFICATION-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch116/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch116/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 75 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:DENITRIFICATION-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:DENITRIFICATION-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc/EcoCyc, UniProt, ChEBI255, GO2026-07-26 and Rhea142 as applicable
  locator: draft-identifier-check.json; selected-source-files.json; draft-report.json;
    denit-coefficient-mapping-proof.json; denit-protein-replay.json; ecoli-evidence-replay.json;
    ecoli-additional-chemical-proof.json
  summary: Thirty exact original file bindings,18 verified external Semantic SQL bindings
    with registered selected projections and one web-only main article are distinguished
    from24 unrecovered historical originals.27 material coefficients are corroborated
    in22.5; nine cofactor counts retain their annotation evidence tier. Two omitted
    vectorial terms are not verified by22.5.
  accessed_at: '2026-12-14T17:19:51Z'
  support: supports
- evidence_id: chemistry
  kind: record_content
  reference: MetaCyc:DENITRIFICATION-PWY
  locator: denit-formal-chemistry-proof.json; denit-older-source-comparison.json;
    ecoli-chemistry-proof.json
  summary: Five formal equations cover29 material occurrences. Carrier scaffolds and
    relative redox-equivalent charges are conditional bookkeeping, not absolute protein
    formulas. Vectorial proton terms retained from native descriptions balance formally
    but are absent from the older comparison source.
  accessed_at: '2026-12-14T17:19:51Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:16391109,17400734,19935885,7768875,3937493,30093706,25386171,9331415,21109633,7711073,15504726,9308169;
    DOI:10.1126/science.1195591; DOI:10.2210/pdb3o0r/pdb
  locator: primary-reading-progress.json; ecoli-indexed-primary-reading-receipt.json;
    denit-primary-reading-progress.json; denit-additional-reading-receipt.json; denit-structure-sequence-proof.json
  summary: PAO1 regulatory and transport studies retain mutant, promoter, strain and
    assay limits. The NarL3 table retains activity despite stronger prose. Corrections
    were separately read. The cNOR main article was read through author-uploaded web
    text, not a local full-text body.3O0R has one fewer NorB arginine within a repeat
    and a NorC N100/K100 difference; no unique deleted arginine or sequence-exact
    current preparation is claimed.
  accessed_at: '2026-12-14T17:19:51Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/nitrate-reduction-i-denitrification.yaml; pages/records/MetaCyc_DENITRIFICATION-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T17:19:51Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 75 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/denitrification-pao1-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T17:19:51Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: formal-chemistry
  area: graph
  topic: Directional reaction and material bookkeeping
  outcome: supported
  summary: Five formal equations cover29 material occurrences. Carrier scaffolds and
    relative redox-equivalent charges are conditional bookkeeping, not absolute protein
    formulas. Vectorial proton terms retained from native descriptions balance formally
    but are absent from the older comparison source.
  evidence_ids:
  - chemistry
  target_ids:
  - MetaCyc:DENITRIFICATION-PWY
- assessment_id: identity
  area: identity
  topic: Source identifiers and experimental preparation scope
  outcome: supported
  summary: Thirty exact original file bindings,18 verified external Semantic SQL bindings
    with registered selected projections and one web-only main article are distinguished
    from24 unrecovered historical originals.27 material coefficients are corroborated
    in22.5; nine cofactor counts retain their annotation evidence tier. Two omitted
    vectorial terms are not verified by22.5.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:DENITRIFICATION-PWY
- assessment_id: coverage
  area: completeness
  topic: Remaining exact-source or assembly support
  outcome: unknown
  summary: Twenty-four cited27.0 original bodies remain unrecovered. The independently
    inspected22.5 nitrate-reductase equation lacks two vectorial proton terms retained
    by the graph. Formal balance and physiological Nar evidence do not independently
    verify those source-version-specific terms.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:DENITRIFICATION-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:DENITRIFICATION-PWY
  evidence_ids:
  - projection
findings:
- finding_id: native-source-gap
  issue_key: denitrification-20261213-source-version-gap
  category: provenance
  severity: major
  status: open
  certainty: confirmed
  title: Native nitrate vectorial-proton source cannot be fully replayed
  description: Twenty-four cited27.0 original bodies remain unrecovered. The independently
    inspected22.5 nitrate-reductase equation lacks two vectorial proton terms retained
    by the graph. Formal balance and physiological Nar evidence do not independently
    verify those source-version-specific terms.
  target_ids:
  - MetaCyc:DENITRIFICATION-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nitrate-reduction-i-denitrification.yaml
    role: maintained pathway record
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - chemistry
  - primary
  normalization_reason: Source assertions, formal consistency and physiological observations
    are distinct evidence levels; unresolved provenance or component counts remain
    open curation work.
actions:
- action_id: resolve-native-source-gap
  description: Recover and inspect the exact27.0 source bodies or a documented current
    successor, then verify each native pathway/reaction/carrier assertion and resolve
    vectorial proton bookkeeping with organism-specific evidence.
  finding_ids:
  - native-source-gap
  target_ids:
  - MetaCyc:DENITRIFICATION-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nitrate-reduction-i-denitrification.yaml
    role: maintained pathway record
  acceptance_checks:
  - Preserve exact source versions, organism and preparation boundaries; do not replace
    unavailable originals with older snapshots without documenting changes.
  - Save supported record changes through native history, run required gates, inspect
    generated projections and persist a successor scientific assessment.
limitations:
- Agent self-review, not independent or human approval.
- Original MetaCyc27.0 bodies for24references remain unavailable. The22.5 nitrate-reductase
  equation lacks two vectorial proton terms and is not an equivalent replacement.
- Formal antiport convention does not establish an exact PAO1 transport mode or unique
  catalyst; generic carriers do not fix physiological partners.
- Rule-based cofactor counts and whole-cell expression evidence retain their evidence
  tier; cNOR nonpumping interpretation is not a fresh calibrated measurement.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Preserve all175 microbial
  edge identities and endpoints. Add99 explicit source-scoped coefficients and four
  chemical mappings, qualify two cNOR structural preparations, correct the ambiguous
  NorB repeat deletion and NarL3 reporter assertion, repair E. coli evidence locators
  and verify inhibitor identities. Preserve the24 unrecovered denitrification originals,
  nitrate vectorial-proton version mismatch, NRZ assembly conflict and condition-specific
  coupling limits.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
native_verdict: evidence_limited
```
