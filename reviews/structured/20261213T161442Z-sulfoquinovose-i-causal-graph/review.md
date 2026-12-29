# Scientific self-review of sulfoquinovose degradation I

- Review: 20261213T161442Z-sulfoquinovose-i-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T15:22:16Z
- Finished UTC: 2026-12-13T16:14:42Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

41 microbial graph edges retain scoped primary support and independently replayed material roles. Conditional CsqR regulation and enzyme preparation distinctions are explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d5ecb3f82c314d8c793345c73c9c64b1bf0c7bcf.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-7446 | data/pathways/sulfoquinovose-degradation-i.yaml | maintained | sulfoquinovose degradation I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-7446 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-7446 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-7446 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-7446 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-7446 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-7446 | ========== 8291 passed, 3 skipped, 12 warnings in 2609.56s (0:43:29) =========== |
| just lint | passed | True | MetaCyc:PWY-7446 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-7446 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-7446 | Original target mappings and all other parsed export rows remain unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch94/kgx | passed | True | MetaCyc:PWY-7446 | All 41 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-7446 | No whitespace errors. |

## Scientific And Domain Assessments

### Native proteins and assayed constructs

identity: supported. Targets: MetaCyc:PWY-7446.

E. coli YihS and YihV printed 2021 cores exactly match P32140/P32143, with LEHHHHHH tails. EcYihT matches P32141 plus LE but lacks the His6 segment stated in methods. The 2014 N-terminal His6 preparations and 2021 C-terminal preparations are distinct; Salmonella assays are not transferred.

### Reaction material roles and pathway order

graph: supported. Targets: MetaCyc:PWY-7446.

Four directed Rhea equations, 15 material coefficients and three shared-intermediate connections were independently replayed against ChEBI 255. Native YihS and YihU assembly coefficients six and four remain unchanged.

### Direct primary evidence and explicit inference

evidence: supported. Targets: MetaCyc:PWY-7446.

Original 2014 sequential reconstitution supports the four-step route. The 2019 original CsqR study supports pathway-gene repression and conditional cellular SQ induction during glycerol growth, with glucose-associated suppression in exponential phase. SR evidence remains in vitro. SF substrate inhibition is separate from fixed-concentration additive assays.

### Bidirectional source and graph coverage

completeness: supported. Targets: MetaCyc:PWY-7446.

All 41 original edge triples retain explicit dispositions. Full baseline and changed draft scalars were read with exact reconstruction. Source identities, materials, assembly, regulation, construct scope and reference representation were assessed.

### Remaining scientific and access limits

evidence: unknown. Targets: MetaCyc:PWY-7446.

The 2014 coupled E. coli YihT activity and 2021 negative direct assay remain unresolved; Salmonella evidence is not transferred. EcYihT printed sequence lacks the His6 segment stated in the 2021 methods. SR cellular induction and universal intracellular kinase-regulation thresholds are not established. YihU supplement and complete 2014 Extended Data were not comprehensively inspected.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-7446.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Native MetaCyc, Rhea, ChEBI and UniProt sources; native-source-index.json; rhea-replay.json; chemical-selected-statements.json | supports | Four directed Rhea equations, 15 material coefficients and three shared-intermediate connections were independently replayed against ChEBI 255. Native YihS and YihU assembly coefficients six and four remain unchanged. |
| identity | construct-sequence-check.json; aldolase-construct-comparison.json; Exact sequence comparisons and source-specific construct qualifiers | supports | E. coli YihS and YihV printed 2021 cores exactly match P32140/P32143, with LEHHHHHH tails. EcYihT matches P32141 plus LE but lacks the His6 segment stated in methods. The 2014 N-terminal His6 preparations and 2021 C-terminal preparations are distinct; Salmonella assays are not transferred. |
| primary | PMID:24463506; PMID:33791429; DOI:10.1021/acscentsci.0c01285.s001; DOI:10.1021/acscatal.9b04427; PMID:30372406; Source-specific primary reading receipts; retained original PDFs/JATS/HTML and RCSB API responses | supports | Original 2014 sequential reconstitution supports the four-step route. The 2019 original CsqR study supports pathway-gene repression and conditional cellular SQ induction during glycerol growth, with glucose-associated suppression in exponential phase. SR evidence remains in vitro. SF substrate inhibition is separate from fixed-concentration additive assays. |
| boundaries | Historical source recovery, acquisition and source-gap receipts; Bounded local catalog/workspace recovery and legal primary-source ladder | supports | The 2014 coupled E. coli YihT activity and 2021 negative direct assay remain unresolved; Salmonella evidence is not transferred. EcYihT printed sequence lacks the His6 segment stated in the 2021 methods. SR cellular induction and universal intracellular kinase-regulation thresholds are not established. YihU supplement and complete 2014 Extended Data were not comprehensively inspected. |
| projection | data/pathways/sulfoquinovose-degradation-i.yaml; pages/records/MetaCyc_PWY-7446.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 41 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/sulfoquinovose-i-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The 2014 coupled E. coli YihT activity and 2021 negative direct assay remain unresolved; Salmonella evidence is not transferred.
- EcYihT printed sequence lacks the His6 segment stated in the 2021 methods.
- SR cellular induction and universal intracellular kinase-regulation thresholds are not established.
- YihU supplement and complete 2014 Extended Data were not comprehensively inspected.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. All 89 original edge triples and assembly coefficients are preserved. Forty-two material coefficients, ten directed equations and eight intermediate handoffs were replayed. Conditional cellular SQ regulation, tagged enzyme preparations, alternate aldolase starts and the newly released six-mer deposits are scoped explicitly. YihT assay conflicts, source-specific reading limits and inferred metal assignments remain visible.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T161442Z-sulfoquinovose-i-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of sulfoquinovose degradation I
started_at: '2026-12-13T15:22:16Z'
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
summary: 41 microbial graph edges retain scoped primary support and independently
  replayed material roles. Conditional CsqR regulation and enzyme preparation distinctions
  are explicit.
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
  - path: data/pathways/sulfoquinovose-degradation-i.yaml
    sha256: 346543b2ca3f735d8b2e832ffb4136a5110a719b81f02c3cab519b5e8bc2fe1b
    role: target
  - path: research/causal_graphs/2026-12-10/ninety-fourth-batch-authority-additions.json
    sha256: ca0327c21e5c696961982d6f6469eb9bedfe3eadb5e619fa7f3032878596377e
    role: context
  - path: research/causal_graphs/2026-12-10/sulfoquinovose-i-sources.json
    sha256: 4767326432ee603ceedf51fc2a14ae71d265b328943ac9e565f3beb4a1acdc47
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-7446
  path: data/pathways/sulfoquinovose-degradation-i.yaml
  label: sulfoquinovose degradation I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/sulfoquinovose-degradation-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-7446
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-7446
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-7446
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-7446
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-7446
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-7446
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8291 passed, 3 skipped, 12 warnings in 2609.56s (0:43:29) ===========
  target_ids:
  - MetaCyc:PWY-7446
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-7446
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-7446
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Original target mappings and all other parsed export rows remain unchanged.
  target_ids:
  - MetaCyc:PWY-7446
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch94/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch94/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 41 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-7446
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-7446
evidence:
- evidence_id: native
  kind: database
  reference: Native MetaCyc, Rhea, ChEBI and UniProt sources
  locator: native-source-index.json; rhea-replay.json; chemical-selected-statements.json
  summary: Four directed Rhea equations, 15 material coefficients and three shared-intermediate
    connections were independently replayed against ChEBI 255. Native YihS and YihU
    assembly coefficients six and four remain unchanged.
  accessed_at: '2026-12-13T16:14:42Z'
  support: supports
- evidence_id: identity
  kind: record_content
  reference: construct-sequence-check.json; aldolase-construct-comparison.json
  locator: Exact sequence comparisons and source-specific construct qualifiers
  summary: E. coli YihS and YihV printed 2021 cores exactly match P32140/P32143, with
    LEHHHHHH tails. EcYihT matches P32141 plus LE but lacks the His6 segment stated
    in methods. The 2014 N-terminal His6 preparations and 2021 C-terminal preparations
    are distinct; Salmonella assays are not transferred.
  accessed_at: '2026-12-13T16:14:42Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:24463506; PMID:33791429; DOI:10.1021/acscentsci.0c01285.s001; DOI:10.1021/acscatal.9b04427;
    PMID:30372406
  locator: Source-specific primary reading receipts; retained original PDFs/JATS/HTML
    and RCSB API responses
  summary: Original 2014 sequential reconstitution supports the four-step route. The
    2019 original CsqR study supports pathway-gene repression and conditional cellular
    SQ induction during glycerol growth, with glucose-associated suppression in exponential
    phase. SR evidence remains in vitro. SF substrate inhibition is separate from
    fixed-concentration additive assays.
  accessed_at: '2026-12-13T16:14:42Z'
  support: supports
- evidence_id: boundaries
  kind: search
  reference: Historical source recovery, acquisition and source-gap receipts
  locator: Bounded local catalog/workspace recovery and legal primary-source ladder
  summary: The 2014 coupled E. coli YihT activity and 2021 negative direct assay remain
    unresolved; Salmonella evidence is not transferred. EcYihT printed sequence lacks
    the His6 segment stated in the 2021 methods. SR cellular induction and universal
    intracellular kinase-regulation thresholds are not established. YihU supplement
    and complete 2014 Extended Data were not comprehensively inspected.
  search_scope: Named microbial pathways and exact source objects; hidden/ignored
    files included in bounded local absence checks. Failed access does not establish
    global absence.
  accessed_at: '2026-12-13T16:14:42Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/sulfoquinovose-degradation-i.yaml; pages/records/MetaCyc_PWY-7446.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T16:14:42Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 41 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/sulfoquinovose-i-sources.json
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
  summary: E. coli YihS and YihV printed 2021 cores exactly match P32140/P32143, with
    LEHHHHHH tails. EcYihT matches P32141 plus LE but lacks the His6 segment stated
    in methods. The 2014 N-terminal His6 preparations and 2021 C-terminal preparations
    are distinct; Salmonella assays are not transferred.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - MetaCyc:PWY-7446
- assessment_id: material
  area: graph
  topic: Reaction material roles and pathway order
  outcome: supported
  summary: Four directed Rhea equations, 15 material coefficients and three shared-intermediate
    connections were independently replayed against ChEBI 255. Native YihS and YihU
    assembly coefficients six and four remain unchanged.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - MetaCyc:PWY-7446
- assessment_id: causality
  area: evidence
  topic: Direct primary evidence and explicit inference
  outcome: supported
  summary: Original 2014 sequential reconstitution supports the four-step route. The
    2019 original CsqR study supports pathway-gene repression and conditional cellular
    SQ induction during glycerol growth, with glucose-associated suppression in exponential
    phase. SR evidence remains in vitro. SF substrate inhibition is separate from
    fixed-concentration additive assays.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - MetaCyc:PWY-7446
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source and graph coverage
  outcome: supported
  summary: All 41 original edge triples retain explicit dispositions. Full baseline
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
    value: E. coli YihS and YihV printed 2021 cores exactly match P32140/P32143, with
      LEHHHHHH tails. EcYihT matches P32141 plus LE but lacks the His6 segment stated
      in methods. The 2014 N-terminal His6 preparations and 2021 C-terminal preparations
      are distinct; Salmonella assays are not transferred.
    definition: Bounded scientific source and claim scope.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: The 2014 coupled E. coli YihT activity and 2021 negative direct assay remain
      unresolved; Salmonella evidence is not transferred. EcYihT printed sequence
      lacks the His6 segment stated in the 2021 methods. SR cellular induction and
      universal intracellular kinase-regulation thresholds are not established. YihU
      supplement and complete 2014 Extended Data were not comprehensively inspected.
    definition: Bounded scientific source and claim scope.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Four directed Rhea equations, 15 material coefficients and three shared-intermediate
      connections were independently replayed against ChEBI 255. Native YihS and YihU
      assembly coefficients six and four remain unchanged.
    definition: Bounded scientific source and claim scope.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Original 2014 sequential reconstitution supports the four-step route. The
      2019 original CsqR study supports pathway-gene repression and conditional cellular
      SQ induction during glycerol growth, with glucose-associated suppression in
      exponential phase. SR evidence remains in vitro. SF substrate inhibition is
      separate from fixed-concentration additive assays.
    definition: Bounded scientific source and claim scope.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY-7446
- assessment_id: limits
  area: evidence
  topic: Remaining scientific and access limits
  outcome: unknown
  summary: The 2014 coupled E. coli YihT activity and 2021 negative direct assay remain
    unresolved; Salmonella evidence is not transferred. EcYihT printed sequence lacks
    the His6 segment stated in the 2021 methods. SR cellular induction and universal
    intracellular kinase-regulation thresholds are not established. YihU supplement
    and complete 2014 Extended Data were not comprehensively inspected.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - MetaCyc:PWY-7446
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-7446
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The 2014 coupled E. coli YihT activity and 2021 negative direct assay remain unresolved;
  Salmonella evidence is not transferred.
- EcYihT printed sequence lacks the His6 segment stated in the 2021 methods.
- SR cellular induction and universal intracellular kinase-regulation thresholds are
  not established.
- YihU supplement and complete 2014 Extended Data were not comprehensively inspected.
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
