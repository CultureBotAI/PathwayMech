# Microbial nonoxidative pentose-phosphate pathway: II

- Review: 20261214T032947Z-pentose-nonoxidative-ii-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T02:36:55Z
- Finished UTC: 2026-12-14T03:29:47Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The51-edge microbial PPi-S7P branch has20 inferred unit coefficients, five shared-material handoffs and15 protein qualifiers. Three protein catalysis predicates are narrowed; the aldolase source-side attribution is corrected. The historical PWY-8178 body and gene-context joins remain unresolved, preventing a clean scientific pass.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 138d3e628cc5e6184bebfd46bf18f3c9f293bd09.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-8178 | data/pathways/pentose-phosphate-pathway-non-oxidative-branch-ii.yaml | maintained | pentose phosphate pathway (non-oxidative branch) II |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-8178 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-8178 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-8178 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-8178 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-8178 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-8178 | ========== 8294 passed, 3 skipped, 12 warnings in 3115.10s (0:51:55) =========== |
| just lint | passed | True | MetaCyc:PWY-8178 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-8178 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-8178 | No exact protein mappings added; all existing parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch109/kgx | passed | True | MetaCyc:PWY-8178 | All 51 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-8178 | No whitespace errors. |

## Scientific And Domain Assessments

### Directed chemistry and pathway connections

graph: supported. Targets: MetaCyc:PWY-8178.

This record contains 6 local reactions and 51 edges, with 20 explicit material coefficients and 0 preparation-specific assembly coefficients. Directed source roles and the recorded chemical-form or carrier limits are preserved; formal balance does not establish measured physiological flux.

### Assay and protein scope

evidence: supported. Targets: MetaCyc:PWY-8178.

The 15 endpoint qualifiers distinguish purified/recombinant proteins, extracts and genetic interventions. Entamoeba evidence stays at EC level. Reverse flux, SBP cleavage by an untested clostridial aldolase and signed Rex regulation are not inferred.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-8178.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### historical-source-recovery: Recover the pathway original and historical locus joins

major / open / confirmed; issue key: pentose-nonoxidative-ii-20261213-source-recovery.

The exact historical PWY-8178 body remains unrecovered. The older22.5 source lacks this pathway and cannot independently establish its full definition, layout or pathway-wide association inventory. The recovered exact RXN-21730 original resolves that reaction identity, chemistry, backlink and scoped association only. Historical TktAB modern-to-old locus joins and retired-sequence context also lack recovered originals in this review.

## Recommended Actions And Acceptance Checks

### recover-source-provenance

Recover the exact historical native bodies and locus-join evidence, or independently verify a current authoritative replacement. Reconcile source-side/order/association claims and protein joins before removing their provisional status.

- Preserve historical hashes and bounded access-failure receipts.
- Inspect exact frame identities, side/layout fields and scoped enzyme associations.
- Verify modern/old TktAB loci and accession joins from authoritative sequence or gene records.
- Apply supported corrections through native curation history and repeat required gates and scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Selected Rhea142, MetaCyc22.5, ENZYME2026-11-04, UniProt and NCBI source objects for the PPi-S7P branch; two exact historical clostridial RpiB PDB files; baseline-record-reading-receipt.json; ii-native-reading-receipt.json; ii-production-checks.json | supports | All baseline records/projections and selected native scientific fields inspected. Directed chemical roles and representative balances checked; historical source gaps and generic compound classes remain explicit. |
| primary | https://doi.org/10.1074/jbc.RA119.011239; https://doi.org/10.1042/bj2040191; Target-specific PMID reading receipts; two retained thesis PDFs, original 1982 page scans and edge-level assay locators | supports | Selected PPi-S7P evidence distinguishes clostridial purified or recombinant assays, crude extracts, genetic interventions and computational models. Entamoeba activity stays at EC level; unavailable RpiB source bodies, historical locus joins and the pathway original remain explicitly limited. |
| projection | data/pathways/pentose-phosphate-pathway-non-oxidative-branch-ii.yaml; pages/records/MetaCyc_PWY-8178.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 51 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pentose-nonoxidative-ii-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Final assessment requires maintained application, generated projection reading, required gates and a passing full suite.
- The historical MetaCyc27 PWY-8178 body is unrecovered; full pathway layout and pathway-wide association assertions remain provisional. The exact RXN-21730 original now verifies its own chemistry, pathway backlink and scoped enzyme association.
- Retired-gene/sequence context and excluded MONOMER-21313/G-80830 cross-reference conflicts are retained as historical curation assertions without fresh authority verification.
- Primary21253719/18984017 full bodies and19923736 crystallization body remain unavailable.
- Representative chemical balance does not create exact mappings for generic compound classes or resolve the inconsistent PPI ChEBI cross-reference.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Preserve100 baseline edge identities/endpoints and add the primary-supported TktA second-reaction link. Encode36 material coefficients, re-ground ten material handoffs, narrow three PPi-PFK protein predicates and add30 endpoint qualifiers. Correct two source-order/side attributions and retain the unrecovered PWY-8178 body plus historical gene-context limits; exact RXN-21730 original recovered.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T032947Z-pentose-nonoxidative-ii-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'Microbial nonoxidative pentose-phosphate pathway: II'
started_at: '2026-12-14T02:36:55Z'
finished_at: '2026-12-14T03:29:47Z'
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
summary: The51-edge microbial PPi-S7P branch has20 inferred unit coefficients, five
  shared-material handoffs and15 protein qualifiers. Three protein catalysis predicates
  are narrowed; the aldolase source-side attribution is corrected. The historical
  PWY-8178 body and gene-context joins remain unresolved, preventing a clean scientific
  pass.
source:
  git_revision: 138d3e628cc5e6184bebfd46bf18f3c9f293bd09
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
  - path: data/pathways/pentose-phosphate-pathway-non-oxidative-branch-ii.yaml
    sha256: e0338f4c6fec879514e3482659d84d5d6a64a5c481e485ba363f679b8f9707b6
    role: target
  - path: research/causal_graphs/2026-12-10/hundred-and-ninth-batch-authority-additions.json
    sha256: dc047923e905a46bb51a53b21e8f695a329806cbcfe0bb8fd81600d497415fc2
    role: context
  - path: research/causal_graphs/2026-12-10/pentose-nonoxidative-ii-sources.json
    sha256: edf70998bdd9fe7bf2931575821e6d36ac2b5beea0d6fd70d1db36cf5bf88b5a
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-8178
  path: data/pathways/pentose-phosphate-pathway-non-oxidative-branch-ii.yaml
  label: pentose phosphate pathway (non-oxidative branch) II
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pentose-phosphate-pathway-non-oxidative-branch-ii.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-8178
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-8178
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-8178
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-8178
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-8178
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-8178
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8294 passed, 3 skipped, 12 warnings in 3115.10s (0:51:55) ===========
  target_ids:
  - MetaCyc:PWY-8178
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-8178
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-8178
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: No exact protein mappings added; all existing parsed export rows preserved.
  target_ids:
  - MetaCyc:PWY-8178
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch109/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch109/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 51 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-8178
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-8178
evidence:
- evidence_id: native
  kind: database
  reference: Selected Rhea142, MetaCyc22.5, ENZYME2026-11-04, UniProt and NCBI source
    objects for the PPi-S7P branch; two exact historical clostridial RpiB PDB files
  locator: baseline-record-reading-receipt.json; ii-native-reading-receipt.json; ii-production-checks.json
  summary: All baseline records/projections and selected native scientific fields
    inspected. Directed chemical roles and representative balances checked; historical
    source gaps and generic compound classes remain explicit.
  accessed_at: '2026-12-14T03:29:47Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: https://doi.org/10.1074/jbc.RA119.011239; https://doi.org/10.1042/bj2040191
  locator: Target-specific PMID reading receipts; two retained thesis PDFs, original
    1982 page scans and edge-level assay locators
  summary: Selected PPi-S7P evidence distinguishes clostridial purified or recombinant
    assays, crude extracts, genetic interventions and computational models. Entamoeba
    activity stays at EC level; unavailable RpiB source bodies, historical locus joins
    and the pathway original remain explicitly limited.
  accessed_at: '2026-12-14T03:29:47Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/pentose-phosphate-pathway-non-oxidative-branch-ii.yaml;
    pages/records/MetaCyc_PWY-8178.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T03:29:47Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 51 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pentose-nonoxidative-ii-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T03:29:47Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: reaction-roles
  area: graph
  topic: Directed chemistry and pathway connections
  outcome: supported
  summary: This record contains 6 local reactions and 51 edges, with 20 explicit material
    coefficients and 0 preparation-specific assembly coefficients. Directed source
    roles and the recorded chemical-form or carrier limits are preserved; formal balance
    does not establish measured physiological flux.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:PWY-8178
- assessment_id: preparation-scope
  area: evidence
  topic: Assay and protein scope
  outcome: supported
  summary: The 15 endpoint qualifiers distinguish purified/recombinant proteins, extracts
    and genetic interventions. Entamoeba evidence stays at EC level. Reverse flux,
    SBP cleavage by an untested clostridial aldolase and signed Rex regulation are
    not inferred.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:PWY-8178
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-8178
  evidence_ids:
  - projection
findings:
- finding_id: historical-source-recovery
  issue_key: pentose-nonoxidative-ii-20261213-source-recovery
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Recover the pathway original and historical locus joins
  description: The exact historical PWY-8178 body remains unrecovered. The older22.5
    source lacks this pathway and cannot independently establish its full definition,
    layout or pathway-wide association inventory. The recovered exact RXN-21730 original
    resolves that reaction identity, chemistry, backlink and scoped association only.
    Historical TktAB modern-to-old locus joins and retired-sequence context also lack
    recovered originals in this review.
  target_ids:
  - MetaCyc:PWY-8178
  field_paths:
  - references[MetaCyc:PWY-8178]
  - description
  - mechanistic_edges[ppi-049]
  - mechanistic_edges[ppi-050]
  evidence_ids:
  - native
  - primary
  normalization_reason: Current primary assays support the chemistry but do not identify
    arbitrary database frames or verify historical accession joins.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pentose-phosphate-pathway-non-oxidative-branch-ii.yaml
    role: maintained pathway record
actions:
- action_id: recover-source-provenance
  description: Recover the exact historical native bodies and locus-join evidence,
    or independently verify a current authoritative replacement. Reconcile source-side/order/association
    claims and protein joins before removing their provisional status.
  finding_ids:
  - historical-source-recovery
  target_ids:
  - MetaCyc:PWY-8178
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pentose-phosphate-pathway-non-oxidative-branch-ii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Preserve historical hashes and bounded access-failure receipts.
  - Inspect exact frame identities, side/layout fields and scoped enzyme associations.
  - Verify modern/old TktAB loci and accession joins from authoritative sequence or
    gene records.
  - Apply supported corrections through native curation history and repeat required
    gates and scientific review.
limitations:
- Agent self-review, not independent or human approval.
- Final assessment requires maintained application, generated projection reading,
  required gates and a passing full suite.
- The historical MetaCyc27 PWY-8178 body is unrecovered; full pathway layout and pathway-wide
  association assertions remain provisional. The exact RXN-21730 original now verifies
  its own chemistry, pathway backlink and scoped enzyme association.
- Retired-gene/sequence context and excluded MONOMER-21313/G-80830 cross-reference
  conflicts are retained as historical curation assertions without fresh authority
  verification.
- Primary21253719/18984017 full bodies and19923736 crystallization body remain unavailable.
- Representative chemical balance does not create exact mappings for generic compound
  classes or resolve the inconsistent PPI ChEBI cross-reference.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Preserve100 baseline edge
  identities/endpoints and add the primary-supported TktA second-reaction link. Encode36
  material coefficients, re-ground ten material handoffs, narrow three PPi-PFK protein
  predicates and add30 endpoint qualifiers. Correct two source-order/side attributions
  and retain the unrecovered PWY-8178 body plus historical gene-context limits; exact
  RXN-21730 original recovered.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
