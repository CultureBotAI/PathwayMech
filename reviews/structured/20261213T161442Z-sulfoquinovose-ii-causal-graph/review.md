# Scientific self-review of sulfoquinovose degradation II

- Review: 20261213T161442Z-sulfoquinovose-ii-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T15:22:19Z
- Finished UTC: 2026-12-13T16:14:42Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

48 microbial graph edges retain scoped primary support and independently replayed material roles. Newly released aldolase assembly evidence is restricted to the exact altered-N-terminal construct.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d5ecb3f82c314d8c793345c73c9c64b1bf0c7bcf.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-7722 | data/pathways/sulfoquinovose-degradation-ii.yaml | maintained | sulfoquinovose degradation II |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-7722 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-7722 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-7722 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-7722 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-7722 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-7722 | ========== 8291 passed, 3 skipped, 12 warnings in 2609.56s (0:43:29) =========== |
| just lint | passed | True | MetaCyc:PWY-7722 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-7722 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-7722 | Original target mappings and all other parsed export rows remain unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch94/kgx | passed | True | MetaCyc:PWY-7722 | All 48 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-7722 | No whitespace errors. |

## Scientific And Domain Assessments

### Native proteins and assayed constructs

identity: supported. Targets: MetaCyc:PWY-7722.

The 2025 tagged SQDH contains the exact 260-aa P0DOV5 core. PDB 9TDO/9TDP contain an altered N terminus followed by P0DOV8 residues 2-255; those 280-aa constructs are not equated with the native 255-aa gene call. The 2015 cloning primer and current genomic start remain distinct.

### Reaction material roles and pathway order

graph: supported. Targets: MetaCyc:PWY-7722.

Six directed Rhea activities, 27 material coefficients and five shared-intermediate connections were independently replayed against ChEBI 255. These represent five transformations because terminal NAD and NADP activities are alternatives; both final equations retain two hydrons.

### Direct primary evidence and explicit inference

evidence: supported. Targets: MetaCyc:PWY-7722.

Original 2015 reconstitution supports five SQ1 enzymes. The 2025 SQDH solution tetramer and product inhibition are construct-scoped. Newly released PDB assembly 1 annotations report six protein instances and author SEC-MALS support for the sequence-checked aldolase construct. Similarity-derived metal assignments remain explicit; no native-cell assembly or exact metal occupancy is inferred.

### Bidirectional source and graph coverage

completeness: supported. Targets: MetaCyc:PWY-7722.

All 48 original edge triples retain explicit dispositions. Full baseline and changed draft scalars were read with exact reconstruction. Source identities, materials, assembly, regulation, construct scope and reference representation were assessed.

### Remaining scientific and access limits

evidence: unknown. Targets: MetaCyc:PWY-7722.

The 2026 aldolase full article and supplement were not recovered; deposited structured evidence does not establish complete assay conditions or native-cell assembly. Lactonase and dehydratase metal/assembly details remain reviewed similarity inferences. SQ1 SLA assays were not enantiomer-resolved; R. leguminosarum results are not transferred. The 2025 NADP kinetic table has an internal arithmetic inconsistency; no new recomputed efficiency is asserted.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-7722.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Native MetaCyc, Rhea, ChEBI and UniProt sources; native-source-index.json; rhea-replay.json; chemical-selected-statements.json | supports | Six directed Rhea activities, 27 material coefficients and five shared-intermediate connections were independently replayed against ChEBI 255. These represent five transformations because terminal NAD and NADP activities are alternatives; both final equations retain two hydrons. |
| identity | construct-sequence-check.json; aldolase-construct-comparison.json; Exact sequence comparisons and source-specific construct qualifiers | supports | The 2025 tagged SQDH contains the exact 260-aa P0DOV5 core. PDB 9TDO/9TDP contain an altered N terminus followed by P0DOV8 residues 2-255; those 280-aa constructs are not equated with the native 255-aa gene call. The 2015 cloning primer and current genomic start remain distinct. |
| primary | PMID:26195800; PMID:39840830; PMID:37886098; PMID:41830472; DOI:10.2210/pdb9tdo/pdb; DOI:10.2210/pdb9tdp/pdb; Source-specific primary reading receipts; retained original PDFs/JATS/HTML and RCSB API responses | supports | Original 2015 reconstitution supports five SQ1 enzymes. The 2025 SQDH solution tetramer and product inhibition are construct-scoped. Newly released PDB assembly 1 annotations report six protein instances and author SEC-MALS support for the sequence-checked aldolase construct. Similarity-derived metal assignments remain explicit; no native-cell assembly or exact metal occupancy is inferred. |
| boundaries | Historical source recovery, acquisition and source-gap receipts; Bounded local catalog/workspace recovery and legal primary-source ladder | supports | The 2026 aldolase full article and supplement were not recovered; deposited structured evidence does not establish complete assay conditions or native-cell assembly. Lactonase and dehydratase metal/assembly details remain reviewed similarity inferences. SQ1 SLA assays were not enantiomer-resolved; R. leguminosarum results are not transferred. The 2025 NADP kinetic table has an internal arithmetic inconsistency; no new recomputed efficiency is asserted. |
| projection | data/pathways/sulfoquinovose-degradation-ii.yaml; pages/records/MetaCyc_PWY-7722.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 48 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/sulfoquinovose-ii-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The 2026 aldolase full article and supplement were not recovered; deposited structured evidence does not establish complete assay conditions or native-cell assembly.
- Lactonase and dehydratase metal/assembly details remain reviewed similarity inferences.
- SQ1 SLA assays were not enantiomer-resolved; R. leguminosarum results are not transferred.
- The 2025 NADP kinetic table has an internal arithmetic inconsistency; no new recomputed efficiency is asserted.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. All 89 original edge triples and assembly coefficients are preserved. Forty-two material coefficients, ten directed equations and eight intermediate handoffs were replayed. Conditional cellular SQ regulation, tagged enzyme preparations, alternate aldolase starts and the newly released six-mer deposits are scoped explicitly. YihT assay conflicts, source-specific reading limits and inferred metal assignments remain visible.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T161442Z-sulfoquinovose-ii-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of sulfoquinovose degradation II
started_at: '2026-12-13T15:22:19Z'
finished_at: '2026-12-13T16:14:42Z'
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
summary: 48 microbial graph edges retain scoped primary support and independently
  replayed material roles. Newly released aldolase assembly evidence is restricted
  to the exact altered-N-terminal construct.
source:
  git_revision: d5ecb3f82c314d8c793345c73c9c64b1bf0c7bcf
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 496a7f9ef88e99a8a5eac8f1604faaae9849b75210e8b45974537d26ff16a694
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: aeb1b1afa69d64ffcbcf10f0ac953d09f1f9501261ccd5ad7cc464d7af5c71a5
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 2bc418432f0af6454951ba766f7ec53bc454ca66a9e3177f69a0823f9ddffcec
    role: context
  - path: data/pathways/sulfoquinovose-degradation-ii.yaml
    sha256: 29088f32c0efa7e62f11dab6c4a175405b34c449a637c2d82be2fcd0a35b5d5e
    role: target
  - path: research/causal_graphs/2026-12-10/ninety-fourth-batch-authority-additions.json
    sha256: ca0327c21e5c696961982d6f6469eb9bedfe3eadb5e619fa7f3032878596377e
    role: context
  - path: research/causal_graphs/2026-12-10/sulfoquinovose-ii-sources.json
    sha256: 660abc2b8adf0430b56cbd591c44e76f37716e86b61022b2d4e1d1d8c458eaa6
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-7722
  path: data/pathways/sulfoquinovose-degradation-ii.yaml
  label: sulfoquinovose degradation II
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/sulfoquinovose-degradation-ii.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-7722
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-7722
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-7722
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-7722
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-7722
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-7722
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8291 passed, 3 skipped, 12 warnings in 2609.56s (0:43:29) ===========
  target_ids:
  - MetaCyc:PWY-7722
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-7722
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-7722
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Original target mappings and all other parsed export rows remain unchanged.
  target_ids:
  - MetaCyc:PWY-7722
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch94/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch94/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 48 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-7722
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-7722
evidence:
- evidence_id: native
  kind: database
  reference: Native MetaCyc, Rhea, ChEBI and UniProt sources
  locator: native-source-index.json; rhea-replay.json; chemical-selected-statements.json
  summary: Six directed Rhea activities, 27 material coefficients and five shared-intermediate
    connections were independently replayed against ChEBI 255. These represent five
    transformations because terminal NAD and NADP activities are alternatives; both
    final equations retain two hydrons.
  accessed_at: '2026-12-13T16:14:42Z'
  support: supports
- evidence_id: identity
  kind: record_content
  reference: construct-sequence-check.json; aldolase-construct-comparison.json
  locator: Exact sequence comparisons and source-specific construct qualifiers
  summary: The 2025 tagged SQDH contains the exact 260-aa P0DOV5 core. PDB 9TDO/9TDP
    contain an altered N terminus followed by P0DOV8 residues 2-255; those 280-aa
    constructs are not equated with the native 255-aa gene call. The 2015 cloning
    primer and current genomic start remain distinct.
  accessed_at: '2026-12-13T16:14:42Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:26195800; PMID:39840830; PMID:37886098; PMID:41830472; DOI:10.2210/pdb9tdo/pdb;
    DOI:10.2210/pdb9tdp/pdb
  locator: Source-specific primary reading receipts; retained original PDFs/JATS/HTML
    and RCSB API responses
  summary: Original 2015 reconstitution supports five SQ1 enzymes. The 2025 SQDH solution
    tetramer and product inhibition are construct-scoped. Newly released PDB assembly
    1 annotations report six protein instances and author SEC-MALS support for the
    sequence-checked aldolase construct. Similarity-derived metal assignments remain
    explicit; no native-cell assembly or exact metal occupancy is inferred.
  accessed_at: '2026-12-13T16:14:42Z'
  support: supports
- evidence_id: boundaries
  kind: search
  reference: Historical source recovery, acquisition and source-gap receipts
  locator: Bounded local catalog/workspace recovery and legal primary-source ladder
  summary: The 2026 aldolase full article and supplement were not recovered; deposited
    structured evidence does not establish complete assay conditions or native-cell
    assembly. Lactonase and dehydratase metal/assembly details remain reviewed similarity
    inferences. SQ1 SLA assays were not enantiomer-resolved; R. leguminosarum results
    are not transferred. The 2025 NADP kinetic table has an internal arithmetic inconsistency;
    no new recomputed efficiency is asserted.
  search_scope: Named microbial pathways and exact source objects; hidden/ignored
    files included in bounded local absence checks. Failed access does not establish
    global absence.
  accessed_at: '2026-12-13T16:14:42Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/sulfoquinovose-degradation-ii.yaml; pages/records/MetaCyc_PWY-7722.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T16:14:42Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 48 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/sulfoquinovose-ii-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T16:14:42Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Native proteins and assayed constructs
  outcome: supported
  summary: The 2025 tagged SQDH contains the exact 260-aa P0DOV5 core. PDB 9TDO/9TDP
    contain an altered N terminus followed by P0DOV8 residues 2-255; those 280-aa
    constructs are not equated with the native 255-aa gene call. The 2015 cloning
    primer and current genomic start remain distinct.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - MetaCyc:PWY-7722
- assessment_id: material
  area: graph
  topic: Reaction material roles and pathway order
  outcome: supported
  summary: Six directed Rhea activities, 27 material coefficients and five shared-intermediate
    connections were independently replayed against ChEBI 255. These represent five
    transformations because terminal NAD and NADP activities are alternatives; both
    final equations retain two hydrons.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - MetaCyc:PWY-7722
- assessment_id: causality
  area: evidence
  topic: Direct primary evidence and explicit inference
  outcome: supported
  summary: Original 2015 reconstitution supports five SQ1 enzymes. The 2025 SQDH solution
    tetramer and product inhibition are construct-scoped. Newly released PDB assembly
    1 annotations report six protein instances and author SEC-MALS support for the
    sequence-checked aldolase construct. Similarity-derived metal assignments remain
    explicit; no native-cell assembly or exact metal occupancy is inferred.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - MetaCyc:PWY-7722
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source and graph coverage
  outcome: supported
  summary: All 48 original edge triples retain explicit dispositions. Full baseline
    and changed draft scalars were read with exact reconstruction. Source identities,
    materials, assembly, regulation, construct scope and reference representation
    were assessed.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: The 2025 tagged SQDH contains the exact 260-aa P0DOV5 core. PDB 9TDO/9TDP
      contain an altered N terminus followed by P0DOV8 residues 2-255; those 280-aa
      constructs are not equated with the native 255-aa gene call. The 2015 cloning
      primer and current genomic start remain distinct.
    definition: Bounded scientific source and claim scope.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: The 2026 aldolase full article and supplement were not recovered; deposited
      structured evidence does not establish complete assay conditions or native-cell
      assembly. Lactonase and dehydratase metal/assembly details remain reviewed similarity
      inferences. SQ1 SLA assays were not enantiomer-resolved; R. leguminosarum results
      are not transferred. The 2025 NADP kinetic table has an internal arithmetic
      inconsistency; no new recomputed efficiency is asserted.
    definition: Bounded scientific source and claim scope.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Six directed Rhea activities, 27 material coefficients and five shared-intermediate
      connections were independently replayed against ChEBI 255. These represent five
      transformations because terminal NAD and NADP activities are alternatives; both
      final equations retain two hydrons.
    definition: Bounded scientific source and claim scope.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Original 2015 reconstitution supports five SQ1 enzymes. The 2025 SQDH solution
      tetramer and product inhibition are construct-scoped. Newly released PDB assembly
      1 annotations report six protein instances and author SEC-MALS support for the
      sequence-checked aldolase construct. Similarity-derived metal assignments remain
      explicit; no native-cell assembly or exact metal occupancy is inferred.
    definition: Bounded scientific source and claim scope.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY-7722
- assessment_id: limits
  area: evidence
  topic: Remaining scientific and access limits
  outcome: unknown
  summary: The 2026 aldolase full article and supplement were not recovered; deposited
    structured evidence does not establish complete assay conditions or native-cell
    assembly. Lactonase and dehydratase metal/assembly details remain reviewed similarity
    inferences. SQ1 SLA assays were not enantiomer-resolved; R. leguminosarum results
    are not transferred. The 2025 NADP kinetic table has an internal arithmetic inconsistency;
    no new recomputed efficiency is asserted.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - MetaCyc:PWY-7722
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-7722
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The 2026 aldolase full article and supplement were not recovered; deposited structured
  evidence does not establish complete assay conditions or native-cell assembly.
- Lactonase and dehydratase metal/assembly details remain reviewed similarity inferences.
- SQ1 SLA assays were not enantiomer-resolved; R. leguminosarum results are not transferred.
- The 2025 NADP kinetic table has an internal arithmetic inconsistency; no new recomputed
  efficiency is asserted.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. All 89 original edge triples
  and assembly coefficients are preserved. Forty-two material coefficients, ten directed
  equations and eight intermediate handoffs were replayed. Conditional cellular SQ
  regulation, tagged enzyme preparations, alternate aldolase starts and the newly
  released six-mer deposits are scoped explicitly. YihT assay conflicts, source-specific
  reading limits and inferred metal assignments remain visible.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
