# Scientific successor review of citrate lyase activation

- Review: 20261214T083509Z-citrate-evidence-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T08:34:21Z
- Finished UTC: 2026-12-14T08:35:09Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Two primary abstract paraphrases become short exact quotations with precise locations; their interpretations remain in descriptions. All 22 triples and carrier-state distinctions are preserved.

## Scope And Provenance

Complete maintained microbial pathway and generated projection, with exact-source reuse and the bounded follow-up changes.

Selection: One exact microbial pathway from the285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 01a1a641329c0e2240571388f59244dd63e941d8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:P2-PWY | data/pathways/citrate-lyase-activation.yaml | maintained | citrate lyase activation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:P2-PWY | Actual check exited0 at 2026-12-14T07:42:13.172806+00:00. Scientific support is assessed separately. |
| just sssom-export | passed | True | MetaCyc:P2-PWY | Actual check exited0 at 2026-12-14T07:42:47.510817+00:00. Scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/evidence-format-three-followup/kgx | passed | True | MetaCyc:P2-PWY | Actual check exited0 at 2026-12-14T07:43:26.759578+00:00. Scientific support is assessed separately. |
| just lint | passed | True | MetaCyc:P2-PWY | Actual check exited0 at 2026-12-14T07:43:27.186699+00:00. Scientific support is assessed separately. |
| just validate-strict | passed | True | MetaCyc:P2-PWY | Actual check exited0 at 2026-12-14T07:44:15.574485+00:00. Scientific support is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:P2-PWY | Actual check exited0 at 2026-12-14T07:45:04.942888+00:00. Scientific support is assessed separately. |
| just validate-history | passed | True | MetaCyc:P2-PWY | Actual check exited0 at 2026-12-14T07:45:20.536890+00:00. Scientific support is assessed separately. |
| just check-pages | passed | True | MetaCyc:P2-PWY | Actual check exited0 at 2026-12-14T07:46:56.452820+00:00. Scientific support is assessed separately. |
| just validate | passed | True | MetaCyc:P2-PWY | Actual check exited0 at 2026-12-14T07:52:31.467794+00:00. Scientific support is assessed separately. |
| just test | passed | True | MetaCyc:P2-PWY | ========== 8294 passed, 3 skipped, 12 warnings in 2476.46s (0:41:16) =========== |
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

### Source representation and unchanged biological scope

evidence: supported. Targets: MetaCyc:P2-PWY.

Two primary abstract paraphrases become short exact quotations with precise locations; their interpretations remain in descriptions. All 22 triples and carrier-state distinctions are preserved.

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
| followup | PMID:10924139; PMID:11042274; Source-specific fields in research/causal_graphs/2026-12-10/evidence-format-three-followup-curation.json for MetaCyc:P2-PWY; exact original/library-object/catalog hashes and candidate reading receipt retained. | supports | Two primary abstract paraphrases become short exact quotations with precise locations; their interpretations remain in descriptions. All 22 triples and carrier-state distinctions are preserved. CitC support remains annotation and organism-assay evidence without sequence-specific isolated-protein purification. CitG/CitX channeling and metal stoichiometry remain unestablished. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- PMID10924139 was inspected through complete extracted scientific text and captions, without original PDF pixels. PMID6354265 remains an explicitly truncated abstract. The original tags and assay concentrations are source-specific; no CitC ligand or sequence-resolved enzymology is inferred. Six historical source hashes were not recovered in bounded local searches including ignored files; refreshed references preserve prior hash metadata in the curation report.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- CitC support remains annotation and organism-assay evidence without sequence-specific isolated-protein purification. CitG/CitX channeling and metal stoichiometry remain unestablished.
- Unchanged scientific assessments reuse the exact previously read native/source baseline and immutable prior review. All bounded candidate changes and final rendered differences require explicit reading; no unavailable full Methods or new biological experiment is inferred.
- All285 native files and all frozen technical inputs remained unchanged throughout the full test run.
- Earlier complete source/record/projection readings are reused only through exact baseline hashes, with all bounded candidate and final rendered changes read.
- Finding dispositions concern the maintained assertions and do not resolve unavailable primary experiments or imply whole-corpus completion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T083509Z-citrate-evidence-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of citrate lyase activation
started_at: '2026-12-14T08:34:21Z'
finished_at: '2026-12-14T08:35:09Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same agent curated and reassessed the complete target; no independent
    or human approval.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Two primary abstract paraphrases become short exact quotations with precise
  locations; their interpretations remain in descriptions. All 22 triples and carrier-state
  distinctions are preserved.
source:
  git_revision: 01a1a641329c0e2240571388f59244dd63e941d8
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 1770d8e79533c12a76ec91dde25c39d4c0f99f5026a096e5e0d7d1e4c93504ba
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 002627dbcd699eb32e8fd4b0ac227f503173d48d824ab880a2353af6d95e6d48
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: c45701a0915b598520699f180426a808e1ae96ba402e5ba09188c72df131e44f
    role: context
  - path: data/pathways/citrate-lyase-activation.yaml
    sha256: 3dd0572a2565aa00002557ce8606dc356af17ebd4f8356b1eab34db5c2d8b584
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/evidence-format-three-followup-curation.json
    sha256: 5e25c4382e887e06244ef6654a87163a521e0f7afa9b8bd35c75cc62bf500f01
    role: context
  - path: reviews/structured/20261213T094619Z-citrate-lyase-activation-causal-graph/review.yaml
    sha256: b61762389fc8ca504865afea8ecee37f78fe46e8d899a840876ac43209030932
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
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
  description: Complete maintained microbial pathway and generated projection, with
    exact-source reuse and the bounded follow-up changes.
  selection: One exact microbial pathway from the285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:P2-PWY
checks:
- check_id: gate-1
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T07:42:13.172806+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:P2-PWY
- check_id: gate-2
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T07:42:47.510817+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:P2-PWY
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/evidence-format-three-followup/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/evidence-format-three-followup/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T07:43:26.759578+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:P2-PWY
- check_id: gate-4
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T07:43:27.186699+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:P2-PWY
- check_id: gate-5
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T07:44:15.574485+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:P2-PWY
- check_id: gate-6
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T07:45:04.942888+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:P2-PWY
- check_id: gate-7
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T07:45:20.536890+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:P2-PWY
- check_id: gate-8
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T07:46:56.452820+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:P2-PWY
- check_id: gate-9
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T07:52:31.467794+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:P2-PWY
- check_id: gate-10
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8294 passed, 3 skipped, 12 warnings in 2476.46s (0:41:16) ===========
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
  accessed_at: '2026-12-14T07:45:52Z'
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
- evidence_id: followup
  kind: primary_source
  reference: PMID:10924139; PMID:11042274
  locator: Source-specific fields in research/causal_graphs/2026-12-10/evidence-format-three-followup-curation.json
    for MetaCyc:P2-PWY; exact original/library-object/catalog hashes and candidate
    reading receipt retained.
  summary: Two primary abstract paraphrases become short exact quotations with precise
    locations; their interpretations remain in descriptions. All 22 triples and carrier-state
    distinctions are preserved. CitC support remains annotation and organism-assay
    evidence without sequence-specific isolated-protein purification. CitG/CitX channeling
    and metal stoichiometry remain unestablished.
  support: supports
  accessed_at: '2026-12-13T18:19:57Z'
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
  evidence_ids:
  - projection
  target_ids:
  - MetaCyc:P2-PWY
- assessment_id: evidence-followup
  area: evidence
  topic: Source representation and unchanged biological scope
  outcome: supported
  summary: Two primary abstract paraphrases become short exact quotations with precise
    locations; their interpretations remain in descriptions. All 22 triples and carrier-state
    distinctions are preserved.
  evidence_ids:
  - followup
  dimensions:
  - name: evidence_tier
    value: Primary prose is quoted briefly; table, figure and deposited-structure
      observations remain traceable assertions. Interpretation and unresolved limits
      stay in descriptions.
    definition: Source representation checked separately from biological support.
    evidence_ids:
    - followup
  - name: taxon_condition
    value: CitC support remains annotation and organism-assay evidence without sequence-specific
      isolated-protein purification. CitG/CitX channeling and metal stoichiometry
      remain unestablished.
    definition: Exact experimental preparation and unresolved scope retained.
    evidence_ids:
    - followup
  target_ids:
  - MetaCyc:P2-PWY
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
- CitC support remains annotation and organism-assay evidence without sequence-specific
  isolated-protein purification. CitG/CitX channeling and metal stoichiometry remain
  unestablished.
- Unchanged scientific assessments reuse the exact previously read native/source baseline
  and immutable prior review. All bounded candidate changes and final rendered differences
  require explicit reading; no unavailable full Methods or new biological experiment
  is inferred.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261213T094619Z-citrate-lyase-activation-causal-graph
  relationship: Successor observation of the updated complete target. The prior observation
    had no findings; its limitations are preserved. Immutable history is preserved.
notes:
- All285 native files and all frozen technical inputs remained unchanged throughout
  the full test run.
- Earlier complete source/record/projection readings are reused only through exact
  baseline hashes, with all bounded candidate and final rendered changes read.
- Finding dispositions concern the maintained assertions and do not resolve unavailable
  primary experiments or imply whole-corpus completion.
```
