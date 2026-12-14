# Scientific self-review of nitrate reduction VIII (dissimilatory)

- Review: 20261214T171951Z-nitrate-dissimilatory-ecoli-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T16:24:35Z
- Finished UTC: 2026-12-14T17:19:51Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The100-edge E. coli graph gains63 explicit coefficients, repaired evidence locators and exact inhibitor identities. Formal reaction projections balance, while conflicting NRZ assembly annotations remain unresolved and quinone/coupling claims retain their source scope.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d2df9bf535f5853fdc6835265f0e3ba23c949af2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY0-1352 | data/pathways/nitrate-reduction-viii.yaml | maintained | nitrate reduction VIII (dissimilatory) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY0-1352 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY0-1352 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY0-1352 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY0-1352 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY0-1352 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY0-1352 | ========== 8341 passed, 3 skipped, 22 warnings in 3272.53s (0:54:32) =========== |
| just lint | passed | True | MetaCyc:PWY0-1352 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY0-1352 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY0-1352 | Four exact PAO1 chemical mappings added; all25 existing E. coli mappings and all unrelated parsed rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch116/kgx | passed | True | MetaCyc:PWY0-1352 | All 100 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY0-1352 | No whitespace errors. |

## Scientific And Domain Assessments

### Directional reaction and material bookkeeping

graph: supported. Targets: MetaCyc:PWY0-1352.

Four oriented projections of two biological events independently balance by element, charge and polymer repeat count. Menaquinone/menaquinol retain shared generic repeat index n. Formal balance does not determine native pumping stoichiometry or physiological quinone preference.

### Source identifiers and experimental preparation scope

identity: supported. Targets: MetaCyc:PWY0-1352.

All110 reference files are retained and hash-verified.26 material,20 native assembly and17 per-subunit cofactor coefficients are explicit.25 identifier mappings and seven additional chemical identities are verified. Seven quotation occurrences match exact originals, including the later BL21FS construct excerpt. Native component annotations are not promoted to measured assembly stoichiometry.

### Remaining exact-source or assembly support

completeness: unknown. Targets: MetaCyc:PWY0-1352.

The native NRZ complex and its protein annotations give conflicting component multiplicities. Current explicit coefficients formalize one source object, but neither inspected abstracts nor source labels resolve a measured whole-complex ratio. The limitation is retained instead of choosing a physical assembly from molecular-mass estimates.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY0-1352.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### nrz-assembly-conflict: NRZ assembly annotations do not establish one measured component ratio

major / open / confirmed; issue key: nitrate-viii-20261213-nrz-assembly.

The native NRZ complex and its protein annotations give conflicting component multiplicities. Current explicit coefficients formalize one source object, but neither inspected abstracts nor source labels resolve a measured whole-complex ratio. The limitation is retained instead of choosing a physical assembly from molecular-mass estimates.

## Recommended Actions And Acceptance Checks

### resolve-nrz-assembly-conflict

Inspect original NRZ purification/composition evidence and source-version history, distinguish per-subunit cofactors from total complex multiplicities, and retain source-specific counts until a supported assembly interpretation is available.

- Preserve exact source versions, organism and preparation boundaries; do not replace unavailable originals with older snapshots without documenting changes.
- Save supported record changes through native history, run required gates, inspect generated projections and persist a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc/EcoCyc, UniProt, ChEBI255, GO2026-07-26 and Rhea142 as applicable; draft-identifier-check.json; selected-source-files.json; draft-report.json; denit-coefficient-mapping-proof.json; denit-protein-replay.json; ecoli-evidence-replay.json; ecoli-additional-chemical-proof.json | supports | All110 reference files are retained and hash-verified.26 material,20 native assembly and17 per-subunit cofactor coefficients are explicit.25 identifier mappings and seven additional chemical identities are verified. Seven quotation occurrences match exact originals, including the later BL21FS construct excerpt. Native component annotations are not promoted to measured assembly stoichiometry. |
| chemistry | MetaCyc:PWY0-1352; denit-formal-chemistry-proof.json; denit-older-source-comparison.json; ecoli-chemistry-proof.json | supports | Four oriented projections of two biological events independently balance by element, charge and polymer repeat count. Menaquinone/menaquinol retain shared generic repeat index n. Formal balance does not determine native pumping stoichiometry or physiological quinone preference. |
| primary | PMID:27118783,34026733,31186428,34135385,34308841,35087069; sixteen additional indexed primary abstracts; primary-reading-progress.json; ecoli-indexed-primary-reading-receipt.json; denit-primary-reading-progress.json; denit-additional-reading-receipt.json; denit-structure-sequence-proof.json | supports | Six scientific main texts and16 indexed abstracts retain distinct scopes. Tagged/reconstituted preparations, quinone analogues, relative coupling, time/growth-phase effects and proposed models remain separate. The historical outward Nar catalytic-orientation proposal is not adopted over later structure. NRZ abstract and native annotation evidence do not resolve conflicting assembly counts. |
| projection | data/pathways/nitrate-reduction-viii.yaml; pages/records/MetaCyc_PWY0-1352.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 100 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/nitrate-dissimilatory-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Native NRZ assembly annotations disagree; formal component counts are source-scoped and not a settled measured whole-complex stoichiometry.
- Generic menaquinone capability does not establish exclusive or preferred in-vivo flux; condition-specific proton-coupling interpretations remain distinct.
- Full-text and indexed-abstract scopes, construct differences and competing NDH-I mechanistic models remain explicit.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Preserve all175 microbial edge identities and endpoints. Add99 explicit source-scoped coefficients and four chemical mappings, qualify two cNOR structural preparations, correct the ambiguous NorB repeat deletion and NarL3 reporter assertion, repair E. coli evidence locators and verify inhibitor identities. Preserve the24 unrecovered denitrification originals, nitrate vectorial-proton version mismatch, NRZ assembly conflict and condition-specific coupling limits.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T171951Z-nitrate-dissimilatory-ecoli-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of nitrate reduction VIII (dissimilatory)
started_at: '2026-12-14T16:24:35Z'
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
summary: The100-edge E. coli graph gains63 explicit coefficients, repaired evidence
  locators and exact inhibitor identities. Formal reaction projections balance, while
  conflicting NRZ assembly annotations remain unresolved and quinone/coupling claims
  retain their source scope.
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
  - path: data/pathways/nitrate-reduction-viii.yaml
    sha256: e5cda4673f8e5ea68da1721523a3dd06db42da3cabbc650f9658af467e883634
    role: target
  - path: research/causal_graphs/2026-12-10/hundred-and-sixteenth-batch-authority-additions.json
    sha256: bb9fa2445501a3011cd588d2f8ed688b0f82db02c32a37a6d4a6433057d967aa
    role: context
  - path: research/causal_graphs/2026-12-10/nitrate-dissimilatory-ecoli-sources.json
    sha256: cd059a07eddad20abc2afd17319f731e6f74658252b4d041527be9af9859fe8c
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
    role: context
targets:
- target_id: MetaCyc:PWY0-1352
  path: data/pathways/nitrate-reduction-viii.yaml
  label: nitrate reduction VIII (dissimilatory)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nitrate-reduction-viii.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY0-1352
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1352
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1352
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1352
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1352
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1352
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8341 passed, 3 skipped, 22 warnings in 3272.53s (0:54:32) ===========
  target_ids:
  - MetaCyc:PWY0-1352
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY0-1352
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY0-1352
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Four exact PAO1 chemical mappings added; all25 existing E. coli mappings
    and all unrelated parsed rows preserved.
  target_ids:
  - MetaCyc:PWY0-1352
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch116/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch116/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 100 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY0-1352
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY0-1352
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc/EcoCyc, UniProt, ChEBI255, GO2026-07-26 and Rhea142 as applicable
  locator: draft-identifier-check.json; selected-source-files.json; draft-report.json;
    denit-coefficient-mapping-proof.json; denit-protein-replay.json; ecoli-evidence-replay.json;
    ecoli-additional-chemical-proof.json
  summary: All110 reference files are retained and hash-verified.26 material,20 native
    assembly and17 per-subunit cofactor coefficients are explicit.25 identifier mappings
    and seven additional chemical identities are verified. Seven quotation occurrences
    match exact originals, including the later BL21FS construct excerpt. Native component
    annotations are not promoted to measured assembly stoichiometry.
  accessed_at: '2026-12-14T17:19:51Z'
  support: supports
- evidence_id: chemistry
  kind: record_content
  reference: MetaCyc:PWY0-1352
  locator: denit-formal-chemistry-proof.json; denit-older-source-comparison.json;
    ecoli-chemistry-proof.json
  summary: Four oriented projections of two biological events independently balance
    by element, charge and polymer repeat count. Menaquinone/menaquinol retain shared
    generic repeat index n. Formal balance does not determine native pumping stoichiometry
    or physiological quinone preference.
  accessed_at: '2026-12-14T17:19:51Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:27118783,34026733,31186428,34135385,34308841,35087069; sixteen additional
    indexed primary abstracts
  locator: primary-reading-progress.json; ecoli-indexed-primary-reading-receipt.json;
    denit-primary-reading-progress.json; denit-additional-reading-receipt.json; denit-structure-sequence-proof.json
  summary: Six scientific main texts and16 indexed abstracts retain distinct scopes.
    Tagged/reconstituted preparations, quinone analogues, relative coupling, time/growth-phase
    effects and proposed models remain separate. The historical outward Nar catalytic-orientation
    proposal is not adopted over later structure. NRZ abstract and native annotation
    evidence do not resolve conflicting assembly counts.
  accessed_at: '2026-12-14T17:19:51Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/nitrate-reduction-viii.yaml; pages/records/MetaCyc_PWY0-1352.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T17:19:51Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 100 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/nitrate-dissimilatory-ecoli-sources.json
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
  summary: Four oriented projections of two biological events independently balance
    by element, charge and polymer repeat count. Menaquinone/menaquinol retain shared
    generic repeat index n. Formal balance does not determine native pumping stoichiometry
    or physiological quinone preference.
  evidence_ids:
  - chemistry
  target_ids:
  - MetaCyc:PWY0-1352
- assessment_id: identity
  area: identity
  topic: Source identifiers and experimental preparation scope
  outcome: supported
  summary: All110 reference files are retained and hash-verified.26 material,20 native
    assembly and17 per-subunit cofactor coefficients are explicit.25 identifier mappings
    and seven additional chemical identities are verified. Seven quotation occurrences
    match exact originals, including the later BL21FS construct excerpt. Native component
    annotations are not promoted to measured assembly stoichiometry.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:PWY0-1352
- assessment_id: coverage
  area: completeness
  topic: Remaining exact-source or assembly support
  outcome: unknown
  summary: The native NRZ complex and its protein annotations give conflicting component
    multiplicities. Current explicit coefficients formalize one source object, but
    neither inspected abstracts nor source labels resolve a measured whole-complex
    ratio. The limitation is retained instead of choosing a physical assembly from
    molecular-mass estimates.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:PWY0-1352
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY0-1352
  evidence_ids:
  - projection
findings:
- finding_id: nrz-assembly-conflict
  issue_key: nitrate-viii-20261213-nrz-assembly
  category: quantity
  severity: major
  status: open
  certainty: confirmed
  title: NRZ assembly annotations do not establish one measured component ratio
  description: The native NRZ complex and its protein annotations give conflicting
    component multiplicities. Current explicit coefficients formalize one source object,
    but neither inspected abstracts nor source labels resolve a measured whole-complex
    ratio. The limitation is retained instead of choosing a physical assembly from
    molecular-mass estimates.
  target_ids:
  - MetaCyc:PWY0-1352
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nitrate-reduction-viii.yaml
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
- action_id: resolve-nrz-assembly-conflict
  description: Inspect original NRZ purification/composition evidence and source-version
    history, distinguish per-subunit cofactors from total complex multiplicities,
    and retain source-specific counts until a supported assembly interpretation is
    available.
  finding_ids:
  - nrz-assembly-conflict
  target_ids:
  - MetaCyc:PWY0-1352
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nitrate-reduction-viii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Preserve exact source versions, organism and preparation boundaries; do not replace
    unavailable originals with older snapshots without documenting changes.
  - Save supported record changes through native history, run required gates, inspect
    generated projections and persist a successor scientific assessment.
limitations:
- Agent self-review, not independent or human approval.
- Native NRZ assembly annotations disagree; formal component counts are source-scoped
  and not a settled measured whole-complex stoichiometry.
- Generic menaquinone capability does not establish exclusive or preferred in-vivo
  flux; condition-specific proton-coupling interpretations remain distinct.
- Full-text and indexed-abstract scopes, construct differences and competing NDH-I
  mechanistic models remain explicit.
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
