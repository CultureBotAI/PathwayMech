# Scientific self-review of citrate lyase activation

- Review: 20261213T094619Z-citrate-lyase-activation-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T09:42:45Z
- Finished UTC: 2026-12-13T09:46:19Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

22 edges retain balanced citrate-carrier activation chemistry, purified CitG/CitX evidence and a qualified CitC enabling assignment.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base e77d1cfffb4559483b7f4d81644f4e8e3734c978.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:P2-PWY | data/pathways/citrate-lyase-activation.yaml | maintained | citrate lyase activation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:P2-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:P2-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:P2-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:P2-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:P2-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:P2-PWY | ========== 8251 passed, 3 skipped, 12 warnings in 2360.37s (0:39:20) =========== Full suite ran once for unchanged cohort86–88 at e77d1cfffb4559483b7f4d81644f4e8e3734c978. |
| just lint | passed | True | MetaCyc:P2-PWY | All checks passed at the same frozen cohort revision. |
| just render-pages | passed | True | MetaCyc:P2-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:P2-PWY | Original target mappings and all other parsed export rows remain unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch87/kgx | passed | True | MetaCyc:P2-PWY | All 22 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:P2-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Pathway and preparation identity

identity: supported. Targets: MetaCyc:P2-PWY.

The record retains E. coli K-12 source identity and three verified CitG, CitX and CitC protein accessions. Source organism, recombinant host and experimentally tested construct remain distinct.

### Directed material chemistry

graph: supported. Targets: MetaCyc:P2-PWY.

Three native activities contain 14 explicit material roles and two core connections. Directed Rhea and independent ChEBI element/charge balances pass for all three activities. Whole-protein apo, holo and acetyl states remain distinct.

### Causal predicates and empirical scope

evidence: supported. Targets: MetaCyc:P2-PWY.

Purified tagged CitG and CitX experiments establish precursor formation and carrier modification. The original 2000 precursor PDF, all scientific text and the three pages containing all five figures were inspected. CitG/CitX channeling remains a proposal. CitC is narrowed from catalyzes to enables: the historical ligase activity and current sequence annotation do not establish a purified P77390 preparation.

### Source and graph coverage

completeness: supported. Targets: MetaCyc:P2-PWY.

All 22 original edges retain local endpoints. Native taxa, participants, reactions and source mappings remain unchanged. Every current reference hash has a selected source object.

### Unresolved properties and unavailable sources

evidence: unknown. Targets: MetaCyc:P2-PWY.

PMID10924139 was inspected through complete extracted scientific text and captions, without original PDF pixels. PMID6354265 remains an explicitly truncated abstract. The original tags and assay concentrations are source-specific; no CitC ligand or sequence-resolved enzymology is inferred. Six historical source hashes were not recovered in bounded local searches including ignored files; refreshed references preserve prior hash metadata in the curation report.

### Native and generated agreement

representation: supported. Targets: MetaCyc:P2-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Exact MetaCyc objects, directed Rhea families and pinned ChEBI authority; native-reading-receipt.json; formal-chemistry-check.json; chemistry-reading-receipt.json | supports | Three native activities contain 14 explicit material roles and two core connections. Directed Rhea and independent ChEBI element/charge balances pass for all three activities. Whole-protein apo, holo and acetyl states remain distinct. |
| identity | Complete pathway and source-specific endpoint qualifiers; baseline-reading-receipt.json; protein-reading-receipt.json; draft-reading-receipt.json | supports | The record retains E. coli K-12 source identity and three verified CitG, CitX and CitC protein accessions. Source organism, recombinant host and experimentally tested construct remain distinct. |
| primary | PMID:10924139; PMID:11042274; PMID:6354265; Source-specific primary reading receipts and validated source files | supports | Purified tagged CitG and CitX experiments establish precursor formation and carrier modification. The original 2000 precursor PDF, all scientific text and the three pages containing all five figures were inspected. CitG/CitX channeling remains a proposal. CitC is narrowed from catalyzes to enables: the historical ligase activity and current sequence annotation do not establish a purified P77390 preparation. |
| boundaries | Bounded original-hash recovery and lawful source acquisition; baseline-source-locations.json; primary reading receipts; preview-curation.json | supports | PMID10924139 was inspected through complete extracted scientific text and captions, without original PDF pixels. PMID6354265 remains an explicitly truncated abstract. The original tags and assay concentrations are source-specific; no CitC ligand or sequence-resolved enzymology is inferred. Six historical source hashes were not recovered in bounded local searches including ignored files; refreshed references preserve prior hash metadata in the curation report. |
| projection | data/pathways/citrate-lyase-activation.yaml; pages/records/MetaCyc_P2-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 22 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/citrate-lyase-activation-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- PMID10924139 was inspected through complete extracted scientific text and captions, without original PDF pixels. PMID6354265 remains an explicitly truncated abstract. The original tags and assay concentrations are source-specific; no CitC ligand or sequence-resolved enzymology is inferred. Six historical source hashes were not recovered in bounded local searches including ignored files; refreshed references preserve prior hash metadata in the curation report.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. All 48 edges preserve local endpoints. All 31 material roles retain native coefficients; five Rhea equations balance and four independent ChEBI equations balance. The LipA four-hydrogen authority discrepancy remains unresolved. CitC preparation identity, LipB constructs and LipA rescue species retain explicit evidence boundaries. Source-specific text and image inspection receipts distinguish full texts, abstracts and inaccessible originals.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T094619Z-citrate-lyase-activation-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of citrate lyase activation
started_at: '2026-12-13T09:42:45Z'
finished_at: '2026-12-13T09:46:19Z'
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
summary: 22 edges retain balanced citrate-carrier activation chemistry, purified CitG/CitX
  evidence and a qualified CitC enabling assignment.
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
  - path: data/pathways/citrate-lyase-activation.yaml
    sha256: b45d827f279bf4c1619e562e9eafe0e95128552eb2c1788bec47c1cd5b68652b
    role: target
  - path: research/causal_graphs/2026-12-10/citrate-lyase-activation-sources.json
    sha256: 276ae843b2c53edc8d451dd249fb3682155d4593a14dbe9a1888843e0837279e
    role: context
  - path: research/causal_graphs/2026-12-10/eighty-seventh-batch-authority-additions.json
    sha256: 1c925b3f303c48aa4b558bff33228812516d24c8ff850c1fd6cdca8d279767e4
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:P2-PWY
  path: data/pathways/citrate-lyase-activation.yaml
  label: citrate lyase activation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/citrate-lyase-activation.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:P2-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:P2-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:P2-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:P2-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:P2-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:P2-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2360.37s (0:39:20) ===========
    Full suite ran once for unchanged cohort86–88 at e77d1cfffb4559483b7f4d81644f4e8e3734c978.
  target_ids:
  - MetaCyc:P2-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed at the same frozen cohort revision.
  target_ids:
  - MetaCyc:P2-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:P2-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Original target mappings and all other parsed export rows remain unchanged.
  target_ids:
  - MetaCyc:P2-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch87/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch87/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 22 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:P2-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:P2-PWY
evidence:
- evidence_id: native
  kind: database
  reference: Exact MetaCyc objects, directed Rhea families and pinned ChEBI authority
  locator: native-reading-receipt.json; formal-chemistry-check.json; chemistry-reading-receipt.json
  summary: Three native activities contain 14 explicit material roles and two core
    connections. Directed Rhea and independent ChEBI element/charge balances pass
    for all three activities. Whole-protein apo, holo and acetyl states remain distinct.
  accessed_at: '2026-12-13T09:46:19Z'
  support: supports
- evidence_id: identity
  kind: record_content
  reference: Complete pathway and source-specific endpoint qualifiers
  locator: baseline-reading-receipt.json; protein-reading-receipt.json; draft-reading-receipt.json
  summary: The record retains E. coli K-12 source identity and three verified CitG,
    CitX and CitC protein accessions. Source organism, recombinant host and experimentally
    tested construct remain distinct.
  accessed_at: '2026-12-13T09:46:19Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:10924139; PMID:11042274; PMID:6354265
  locator: Source-specific primary reading receipts and validated source files
  summary: 'Purified tagged CitG and CitX experiments establish precursor formation
    and carrier modification. The original 2000 precursor PDF, all scientific text
    and the three pages containing all five figures were inspected. CitG/CitX channeling
    remains a proposal. CitC is narrowed from catalyzes to enables: the historical
    ligase activity and current sequence annotation do not establish a purified P77390
    preparation.'
  accessed_at: '2026-12-13T09:46:19Z'
  support: supports
- evidence_id: boundaries
  kind: search
  reference: Bounded original-hash recovery and lawful source acquisition
  locator: baseline-source-locations.json; primary reading receipts; preview-curation.json
  summary: PMID10924139 was inspected through complete extracted scientific text and
    captions, without original PDF pixels. PMID6354265 remains an explicitly truncated
    abstract. The original tags and assay concentrations are source-specific; no CitC
    ligand or sequence-resolved enzymology is inferred. Six historical source hashes
    were not recovered in bounded local searches including ignored files; refreshed
    references preserve prior hash metadata in the curation report.
  search_scope: Exact selected pathways and explicitly searched local roots, including
    hidden and ignored files; no global absence claim.
  accessed_at: '2026-12-13T09:46:19Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/citrate-lyase-activation.yaml; pages/records/MetaCyc_P2-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T09:46:19Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 22 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/citrate-lyase-activation-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T09:46:19Z'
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
  summary: The record retains E. coli K-12 source identity and three verified CitG,
    CitX and CitC protein accessions. Source organism, recombinant host and experimentally
    tested construct remain distinct.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:P2-PWY
- assessment_id: material
  area: graph
  topic: Directed material chemistry
  outcome: supported
  summary: Three native activities contain 14 explicit material roles and two core
    connections. Directed Rhea and independent ChEBI element/charge balances pass
    for all three activities. Whole-protein apo, holo and acetyl states remain distinct.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:P2-PWY
- assessment_id: causality
  area: evidence
  topic: Causal predicates and empirical scope
  outcome: supported
  summary: 'Purified tagged CitG and CitX experiments establish precursor formation
    and carrier modification. The original 2000 precursor PDF, all scientific text
    and the three pages containing all five figures were inspected. CitG/CitX channeling
    remains a proposal. CitC is narrowed from catalyzes to enables: the historical
    ligase activity and current sequence annotation do not establish a purified P77390
    preparation.'
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:P2-PWY
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 22 original edges retain local endpoints. Native taxa, participants,
    reactions and source mappings remain unchanged. Every current reference hash has
    a selected source object.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: The record retains E. coli K-12 source identity and three verified CitG,
      CitX and CitC protein accessions. Source organism, recombinant host and experimentally
      tested construct remain distinct.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: PMID10924139 was inspected through complete extracted scientific text and
      captions, without original PDF pixels. PMID6354265 remains an explicitly truncated
      abstract. The original tags and assay concentrations are source-specific; no
      CitC ligand or sequence-resolved enzymology is inferred. Six historical source
      hashes were not recovered in bounded local searches including ignored files;
      refreshed references preserve prior hash metadata in the curation report.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 22 original edges retain local endpoints. Native taxa, participants,
      reactions and source mappings remain unchanged. Every current reference hash
      has a selected source object.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Purified-protein experiments, complementation, historical extracts and
      database annotations retain distinct support levels.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:P2-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved properties and unavailable sources
  outcome: unknown
  summary: PMID10924139 was inspected through complete extracted scientific text and
    captions, without original PDF pixels. PMID6354265 remains an explicitly truncated
    abstract. The original tags and assay concentrations are source-specific; no CitC
    ligand or sequence-resolved enzymology is inferred. Six historical source hashes
    were not recovered in bounded local searches including ignored files; refreshed
    references preserve prior hash metadata in the curation report.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:P2-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:P2-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- PMID10924139 was inspected through complete extracted scientific text and captions,
  without original PDF pixels. PMID6354265 remains an explicitly truncated abstract.
  The original tags and assay concentrations are source-specific; no CitC ligand or
  sequence-resolved enzymology is inferred. Six historical source hashes were not
  recovered in bounded local searches including ignored files; refreshed references
  preserve prior hash metadata in the curation report.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. All 48 edges preserve local
  endpoints. All 31 material roles retain native coefficients; five Rhea equations
  balance and four independent ChEBI equations balance. The LipA four-hydrogen authority
  discrepancy remains unresolved. CitC preparation identity, LipB constructs and LipA
  rescue species retain explicit evidence boundaries. Source-specific text and image
  inspection receipts distinguish full texts, abstracts and inaccessible originals.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
