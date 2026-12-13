# Scientific self-review of biotin biosynthesis I

- Review: 20261213T094849Z-biotin-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T09:42:50Z
- Finished UTC: 2026-12-13T09:48:49Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

126 edges gain stronger construct-specific biotin evidence; unresolved first-condensation identity and generic ACP formulas prevent a complete support verdict.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base e77d1cfffb4559483b7f4d81644f4e8e3734c978.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | data/pathways/biotin-biosynthesis-i.yaml | maintained | biotin biosynthesis I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | ========== 8251 passed, 3 skipped, 12 warnings in 2360.37s (0:39:20) =========== Full suite ran once for unchanged cohort86–88 at e77d1cfffb4559483b7f4d81644f4e8e3734c978. |
| just lint | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | All checks passed at the same frozen cohort revision. |
| just render-pages | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | Original target mappings and all other parsed export rows remain unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch88/kgx | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | All 126 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Pathway and preparation identity

identity: supported. Targets: MetaCyc:BIOTIN-BIOSYNTHESIS-PWY.

Existing E. coli pathway taxa and 10 reviewed K-12 protein identities are retained. Source organism, genomic donor, recombinant host and actual assay preparation remain distinct; B. cereus BioC does not become an E. coli purified-protein experiment.

### Directed material chemistry

graph: unknown. Targets: MetaCyc:BIOTIN-BIOSYNTHESIS-PWY.

Fourteen activities retain 73 material roles and 13 ordered chemical connections. All six Rhea activities independently balance. The eight native fatty-acid reactions match all 38 source roles, but seven generic ACP intermediate classes lack an independently verified whole-state formula.

### Causal predicates and empirical scope

evidence: supported. Targets: MetaCyc:BIOTIN-BIOSYNTHESIS-PWY.

Inspected primary evidence distinguishes BioC homolog assays, inactive BioH structural trapping, direct ACP-dependent BioF catalysis and BioB electron-transfer conditions. Tagged preparations, coupled ordering assays and turnover-dependent cluster occupancy remain qualified. Two of each BioB cluster are represented only for the fully loaded annotated dimer.

### Graph and source coverage

completeness: supported. Targets: MetaCyc:BIOTIN-BIOSYNTHESIS-PWY.

All 126 current edges have local endpoints and source coverage. Existing participants, reactions and mappings are retained; every current reference has a selected hash-verified object. This does not equate source coverage with direct experimental support.

### Remaining biological and source limitations

evidence: unknown. Targets: MetaCyc:BIOTIN-BIOSYNTHESIS-PWY.

The first condensation reaction lacks a uniquely established E. coli FabB/F catalyst. The inspected 2024 BioC abstract concerns other bacterial homologs and does not close that gap. Historical primary page claims were narrowed to current inspected scope; originals remain in provenance. Web text lacks original figure/SI inspection and several older studies remain abstracts.

### Native and generated agreement

representation: supported. Targets: MetaCyc:BIOTIN-BIOSYNTHESIS-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### first-condensation-enzyme: The first ACP condensation lacks a uniquely verified catalyst

major / open / confirmed; issue key: biotin-20261212-first-condensation-enzyme.

MetaCyc:RXN-11474 is represented with source-supported chemistry but no exact E. coli catalyst edge. The inspected sources exclude the older FabH assignment without identifying a unique FabB/F enzyme.

### generic-acp-formulas: Eight native reactions lack independent formula validation

major / open / confirmed; issue key: biotin-20261212-generic-acp-formulas.

Fourteen activities retain 73 material roles and 13 ordered chemical connections. All six Rhea activities independently balance. The eight native fatty-acid reactions match all 38 source roles, but seven generic ACP intermediate classes lack an independently verified whole-state formula.

## Recommended Actions And Acceptance Checks

### resolve-first-condensation

Inspect enzyme-specific E. coli first-condensation experiments, including any applicable complete reconstitution studies; add an assignment only if the exact substrate and protein identity are established.

- Retain inspected primary Methods, construct and substrate identity.
- Write supported changes through native history and save a successor scientific review.

### ground-acp-formulas

Resolve the seven generic ACP chemical-state structures and reactive-part formulas against authoritative source objects, preserving the whole-carrier distinction; repeat all eight independent element/charge balances.

- Exact chemical identity, stereochemistry and carrier-state mapping must be supported.
- Do not invent formulas merely to force balance.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Exact MetaCyc objects, directed Rhea and pinned ChEBI authority; native-reading-receipt.json; formal-chemistry-check.json; native-fas-chemistry-check.json | supports | Fourteen activities retain 73 material roles and 13 ordered chemical connections. All six Rhea activities independently balance. The eight native fatty-acid reactions match all 38 source roles, but seven generic ACP intermediate classes lack an independently verified whole-state formula. |
| identity | Complete baseline and private draft with endpoint qualifiers; baseline-record-reading-receipt.json; protein-reading-receipt.json; draft-reading-receipt.json | supports | Existing E. coli pathway taxa and 10 reviewed K-12 protein identities are retained. Source organism, genomic donor, recombinant host and actual assay preparation remain distinct; B. cereus BioC does not become an E. coli purified-protein experiment. |
| primary | PMID:22965231; PMID:23045647; PMID:29054876; PMID:20961145; PMID:14704425; Source-specific primary reading receipts and selected original/derived evidence files | supports | Inspected primary evidence distinguishes BioC homolog assays, inactive BioH structural trapping, direct ACP-dependent BioF catalysis and BioB electron-transfer conditions. Tagged preparations, coupled ordering assays and turnover-dependent cluster occupancy remain qualified. Two of each BioB cluster are represented only for the fully loaded annotated dimer. |
| boundaries | Selected source acquisition, original-hash comparison and challenge rejection; historical-source-gaps.json; primary reading receipts; preview-curation.json | supports | The first condensation reaction lacks a uniquely established E. coli FabB/F catalyst. The inspected 2024 BioC abstract concerns other bacterial homologs and does not close that gap. Historical primary page claims were narrowed to current inspected scope; originals remain in provenance. Web text lacks original figure/SI inspection and several older studies remain abstracts. |
| projection | data/pathways/biotin-biosynthesis-i.yaml; pages/records/MetaCyc_BIOTIN-BIOSYNTHESIS-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 126 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/biotin-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The first condensation reaction lacks a uniquely established E. coli FabB/F catalyst. The inspected 2024 BioC abstract concerns other bacterial homologs and does not close that gap. Historical primary page claims were narrowed to current inspected scope; originals remain in provenance. Web text lacks original figure/SI inspection and several older studies remain abstracts.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. All 211 edges have local endpoints. The 79 Rhea material roles and 15 independent balances were inspected; 38 additional native biotin roles match source equations without an independent formula claim. Flavin gains the verified aminouracil recycling connection. Primary assay and construct scope, alternative phosphatases, annotation conflicts and the unresolved biotin first-condensation catalyst remain explicit. Source-specific receipts distinguish original scanned pages, web extractions, abstracts and rejected browser challenges.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T094849Z-biotin-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of biotin biosynthesis I
started_at: '2026-12-13T09:42:50Z'
finished_at: '2026-12-13T09:48:49Z'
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
summary: 126 edges gain stronger construct-specific biotin evidence; unresolved first-condensation
  identity and generic ACP formulas prevent a complete support verdict.
source:
  git_revision: e77d1cfffb4559483b7f4d81644f4e8e3734c978
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 2680908ef1c61dd4b335982065e22cd87ebd5d2c8e7b130691fd294c93a401e4
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: aeb1b1afa69d64ffcbcf10f0ac953d09f1f9501261ccd5ad7cc464d7af5c71a5
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 29961821ea8167402b8272535d33d05c850d42b84d17477074da459a29175532
    role: context
  - path: data/pathways/biotin-biosynthesis-i.yaml
    sha256: 7730f69f12236f8a73f590b748dfc5060a84b6c062d402b4c1ebd7fb8bc7d20f
    role: target
  - path: research/causal_graphs/2026-12-10/biotin-bacteria-sources.json
    sha256: 5523a19ef4798912aa3a2356b7f5392edbfcfc313cb3fddf67c57e3bab35a671
    role: context
  - path: research/causal_graphs/2026-12-10/eighty-eighth-batch-authority-additions.json
    sha256: 8cc3ea5ea0d761553c6df3e170d5357533027a7f0bec005c057c7ed2a0dc7d8e
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  path: data/pathways/biotin-biosynthesis-i.yaml
  label: biotin biosynthesis I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/biotin-biosynthesis-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2360.37s (0:39:20) ===========
    Full suite ran once for unchanged cohort86–88 at e77d1cfffb4559483b7f4d81644f4e8e3734c978.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed at the same frozen cohort revision.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Original target mappings and all other parsed export rows remain unchanged.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch88/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch88/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 126 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
evidence:
- evidence_id: native
  kind: database
  reference: Exact MetaCyc objects, directed Rhea and pinned ChEBI authority
  locator: native-reading-receipt.json; formal-chemistry-check.json; native-fas-chemistry-check.json
  summary: Fourteen activities retain 73 material roles and 13 ordered chemical connections.
    All six Rhea activities independently balance. The eight native fatty-acid reactions
    match all 38 source roles, but seven generic ACP intermediate classes lack an
    independently verified whole-state formula.
  accessed_at: '2026-12-13T09:48:49Z'
  support: supports
- evidence_id: identity
  kind: record_content
  reference: Complete baseline and private draft with endpoint qualifiers
  locator: baseline-record-reading-receipt.json; protein-reading-receipt.json; draft-reading-receipt.json
  summary: Existing E. coli pathway taxa and 10 reviewed K-12 protein identities are
    retained. Source organism, genomic donor, recombinant host and actual assay preparation
    remain distinct; B. cereus BioC does not become an E. coli purified-protein experiment.
  accessed_at: '2026-12-13T09:48:49Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:22965231; PMID:23045647; PMID:29054876; PMID:20961145; PMID:14704425
  locator: Source-specific primary reading receipts and selected original/derived
    evidence files
  summary: Inspected primary evidence distinguishes BioC homolog assays, inactive
    BioH structural trapping, direct ACP-dependent BioF catalysis and BioB electron-transfer
    conditions. Tagged preparations, coupled ordering assays and turnover-dependent
    cluster occupancy remain qualified. Two of each BioB cluster are represented only
    for the fully loaded annotated dimer.
  accessed_at: '2026-12-13T09:48:49Z'
  support: supports
- evidence_id: boundaries
  kind: search
  reference: Selected source acquisition, original-hash comparison and challenge rejection
  locator: historical-source-gaps.json; primary reading receipts; preview-curation.json
  summary: The first condensation reaction lacks a uniquely established E. coli FabB/F
    catalyst. The inspected 2024 BioC abstract concerns other bacterial homologs and
    does not close that gap. Historical primary page claims were narrowed to current
    inspected scope; originals remain in provenance. Web text lacks original figure/SI
    inspection and several older studies remain abstracts.
  search_scope: Exact selected pathway claims and named primary leads; local recovery
    included hidden and ignored files. Selected source mismatch does not establish
    global absence.
  accessed_at: '2026-12-13T09:48:49Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/biotin-biosynthesis-i.yaml; pages/records/MetaCyc_BIOTIN-BIOSYNTHESIS-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T09:48:49Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 126 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/biotin-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T09:48:49Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Pathway and preparation identity
  outcome: supported
  summary: Existing E. coli pathway taxa and 10 reviewed K-12 protein identities are
    retained. Source organism, genomic donor, recombinant host and actual assay preparation
    remain distinct; B. cereus BioC does not become an E. coli purified-protein experiment.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- assessment_id: material
  area: graph
  topic: Directed material chemistry
  outcome: unknown
  summary: Fourteen activities retain 73 material roles and 13 ordered chemical connections.
    All six Rhea activities independently balance. The eight native fatty-acid reactions
    match all 38 source roles, but seven generic ACP intermediate classes lack an
    independently verified whole-state formula.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- assessment_id: causality
  area: evidence
  topic: Causal predicates and empirical scope
  outcome: supported
  summary: Inspected primary evidence distinguishes BioC homolog assays, inactive
    BioH structural trapping, direct ACP-dependent BioF catalysis and BioB electron-transfer
    conditions. Tagged preparations, coupled ordering assays and turnover-dependent
    cluster occupancy remain qualified. Two of each BioB cluster are represented only
    for the fully loaded annotated dimer.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- assessment_id: coverage
  area: completeness
  topic: Graph and source coverage
  outcome: supported
  summary: All 126 current edges have local endpoints and source coverage. Existing
    participants, reactions and mappings are retained; every current reference has
    a selected hash-verified object. This does not equate source coverage with direct
    experimental support.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Existing E. coli pathway taxa and 10 reviewed K-12 protein identities are
      retained. Source organism, genomic donor, recombinant host and actual assay
      preparation remain distinct; B. cereus BioC does not become an E. coli purified-protein
      experiment.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: The first condensation reaction lacks a uniquely established E. coli FabB/F
      catalyst. The inspected 2024 BioC abstract concerns other bacterial homologs
      and does not close that gap. Historical primary page claims were narrowed to
      current inspected scope; originals remain in provenance. Web text lacks original
      figure/SI inspection and several older studies remain abstracts.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 126 current edges have local endpoints and source coverage. Existing
      participants, reactions and mappings are retained; every current reference has
      a selected hash-verified object. This does not equate source coverage with direct
      experimental support.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Purified proteins, coupled assays, complementation, structural trapping
      and database inference remain distinct.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- assessment_id: limits
  area: evidence
  topic: Remaining biological and source limitations
  outcome: unknown
  summary: The first condensation reaction lacks a uniquely established E. coli FabB/F
    catalyst. The inspected 2024 BioC abstract concerns other bacterial homologs and
    does not close that gap. Historical primary page claims were narrowed to current
    inspected scope; originals remain in provenance. Web text lacks original figure/SI
    inspection and several older studies remain abstracts.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  evidence_ids:
  - projection
findings:
- finding_id: first-condensation-enzyme
  issue_key: biotin-20261212-first-condensation-enzyme
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The first ACP condensation lacks a uniquely verified catalyst
  description: MetaCyc:RXN-11474 is represented with source-supported chemistry but
    no exact E. coli catalyst edge. The inspected sources exclude the older FabH assignment
    without identifying a unique FabB/F enzyme.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - primary
  - boundaries
  normalization_reason: A represented reaction and pathway-level genetic support do
    not establish an exact enzyme assignment.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/biotin-biosynthesis-i.yaml
    role: maintained pathway record
- finding_id: generic-acp-formulas
  issue_key: biotin-20261212-generic-acp-formulas
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Eight native reactions lack independent formula validation
  description: Fourteen activities retain 73 material roles and 13 ordered chemical
    connections. All six Rhea activities independently balance. The eight native fatty-acid
    reactions match all 38 source roles, but seven generic ACP intermediate classes
    lack an independently verified whole-state formula.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  field_paths:
  - participants
  - mechanistic_edges
  evidence_ids:
  - native
  - boundaries
  normalization_reason: Matching source equations does not independently validate
    generic ACP intermediate formulas.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/biotin-biosynthesis-i.yaml
    role: maintained pathway record
actions:
- action_id: resolve-first-condensation
  description: Inspect enzyme-specific E. coli first-condensation experiments, including
    any applicable complete reconstitution studies; add an assignment only if the
    exact substrate and protein identity are established.
  finding_ids:
  - first-condensation-enzyme
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/biotin-biosynthesis-i.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain inspected primary Methods, construct and substrate identity.
  - Write supported changes through native history and save a successor scientific
    review.
- action_id: ground-acp-formulas
  description: Resolve the seven generic ACP chemical-state structures and reactive-part
    formulas against authoritative source objects, preserving the whole-carrier distinction;
    repeat all eight independent element/charge balances.
  finding_ids:
  - generic-acp-formulas
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/biotin-biosynthesis-i.yaml
    role: maintained pathway record
  acceptance_checks:
  - Exact chemical identity, stereochemistry and carrier-state mapping must be supported.
  - Do not invent formulas merely to force balance.
limitations:
- Agent self-review, not independent or human approval.
- The first condensation reaction lacks a uniquely established E. coli FabB/F catalyst.
  The inspected 2024 BioC abstract concerns other bacterial homologs and does not
  close that gap. Historical primary page claims were narrowed to current inspected
  scope; originals remain in provenance. Web text lacks original figure/SI inspection
  and several older studies remain abstracts.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. All 211 edges have local
  endpoints. The 79 Rhea material roles and 15 independent balances were inspected;
  38 additional native biotin roles match source equations without an independent
  formula claim. Flavin gains the verified aminouracil recycling connection. Primary
  assay and construct scope, alternative phosphatases, annotation conflicts and the
  unresolved biotin first-condensation catalyst remain explicit. Source-specific receipts
  distinguish original scanned pages, web extractions, abstracts and rejected browser
  challenges.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
