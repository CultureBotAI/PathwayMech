# Scientific self-review of mycothiol conjugate catabolism

- Review: 20261211T172402Z-mycothiol-catabolism-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T16:39:39Z
- Finished UTC: 2026-12-11T17:24:02Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Fourteen qualified edges retain the corrected mycothiol S-conjugate hydrolysis and conditional metal evidence. Current original Reactome and UniProt inputs, exact class chemistry and primary preparation data support the graph; physiological iron preference remains an inference.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 5154c73470f2d287c22dedd78f4070ea05a44929.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| Reactome:R-MTU-879325 | data/pathways/mycothiol-catabolism.yaml | maintained | mycothiol S-conjugate catabolism |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | Reactome:R-MTU-879325 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | Reactome:R-MTU-879325 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | Reactome:R-MTU-879325 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | Reactome:R-MTU-879325 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | Reactome:R-MTU-879325 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | Reactome:R-MTU-879325 | ========== 8251 passed, 3 skipped, 12 warnings in 2628.00s (0:43:47) =========== |
| just lint | passed | True | Reactome:R-MTU-879325 | All checks passed. |
| just render-pages | passed | True | Reactome:R-MTU-879325 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | Reactome:R-MTU-879325 | 6 exact source-element locator comments refreshed; all mapping identities and every other export byte preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch39/kgx | passed | True | Reactome:R-MTU-879325 | All 14 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | Reactome:R-MTU-879325 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: Reactome:R-MTU-879325.

The current P9WJN1 H37Rv sequence is distinct from the unspecified-strain recombinant M. tuberculosis preparation. BL21(DE3), His-MBP and Halo-TEV processing are experimental context; partial mass-spectrometry coverage does not establish complete sequence equivalence.

### Material chemistry and reaction scope

graph: supported. Targets: Reactome:R-MTU-879325.

The source reaction incorrectly uses free mycothiol and S-acetylcysteine endpoints. The curated graph retains the independently grounded conjugate classes CHEBI59633/58718/58886 with water and four unit coefficients. The formal variable-substituent equation balances. Source catalytic control, cytosol and zinc-containing assembly are scoped database assertions.

### Bounded primary causal evidence

evidence: supported. Targets: Reactome:R-MTU-879325.

The inspected 2015 metal-occupancy and activity experiments distinguish aerobic and anaerobic media conditions, iron-enriched and zinc-enriched preparations. Protein-cofactor relations are conditional; the redundant free-iron-to-reaction enables edge is removed. The 2003 zinc measurement is retained at its abstract-level scope.

### Bidirectional source coverage

completeness: supported. Targets: Reactome:R-MTU-879325.

All 14 baseline edges have explicit dispositions. The final graph has 14 edges, nine participants, one reaction, six references and one unchanged protein mapping. A redundant iron enables edge is removed and a conditional zinc-cofactor relation added; source assembly and physiological occupancy remain distinct.

### Unresolved preparation and physiological scope

evidence: unknown. Targets: Reactome:R-MTU-879325.

Native physiological iron preference and macrophage adaptation remain hypotheses. Exact dissociation constants are omitted because the paper contains conflicting values. Supplemental data and the complete 2003 article were not inspected; historical Reactome bytes were not recovered by the documented bounded search.

### Native and generated agreement

representation: supported. Targets: Reactome:R-MTU-879325.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Reactome:R-MTU-879325 current original export; UniProtKB:P9WJN1; Rhea36543/36544 and ChEBI255; PMID26044118 and PMID14556638; All 69 original Reactome97 objects; complete current H37Rv UniProt scientific projection; original Rhea142 and independent ChEBI255; original nine-page2015 PDF with all tables/figures; 2003 primary abstract. | supports | The source reaction incorrectly uses free mycothiol and S-acetylcysteine endpoints. The curated graph retains the independently grounded conjugate classes CHEBI59633/58718/58886 with water and four unit coefficients. The formal variable-substituent equation balances. Source catalytic control, cytosol and zinc-containing assembly are scoped database assertions. |
| identity | Reactome:R-MTU-879325 current original export; UniProtKB:P9WJN1; Rhea36543/36544 and ChEBI255; PMID26044118 and PMID14556638; All 69 original Reactome97 objects; complete current H37Rv UniProt scientific projection; original Rhea142 and independent ChEBI255; original nine-page2015 PDF with all tables/figures; 2003 primary abstract. | supports | The current P9WJN1 H37Rv sequence is distinct from the unspecified-strain recombinant M. tuberculosis preparation. BL21(DE3), His-MBP and Halo-TEV processing are experimental context; partial mass-spectrometry coverage does not establish complete sequence equivalence. |
| primary | Reactome:R-MTU-879325 current original export; UniProtKB:P9WJN1; Rhea36543/36544 and ChEBI255; PMID26044118 and PMID14556638; All 69 original Reactome97 objects; complete current H37Rv UniProt scientific projection; original Rhea142 and independent ChEBI255; original nine-page2015 PDF with all tables/figures; 2003 primary abstract. | supports | The inspected 2015 metal-occupancy and activity experiments distinguish aerobic and anaerobic media conditions, iron-enriched and zinc-enriched preparations. Protein-cofactor relations are conditional; the redundant free-iron-to-reaction enables edge is removed. The 2003 zinc measurement is retained at its abstract-level scope. |
| boundaries | Reactome:R-MTU-879325 current original export; UniProtKB:P9WJN1; Rhea36543/36544 and ChEBI255; PMID26044118 and PMID14556638; All 69 original Reactome97 objects; complete current H37Rv UniProt scientific projection; original Rhea142 and independent ChEBI255; original nine-page2015 PDF with all tables/figures; 2003 primary abstract. | supports | Native physiological iron preference and macrophage adaptation remain hypotheses. Exact dissociation constants are omitted because the paper contains conflicting values. Supplemental data and the complete 2003 article were not inspected; historical Reactome bytes were not recovered by the documented bounded search. |
| projection | data/pathways/mycothiol-catabolism.yaml; pages/records/Reactome_R-MTU-879325.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 14 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/mycothiol-catabolism-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Native physiological iron preference and macrophage adaptation remain hypotheses. Exact dissociation constants are omitted because the paper contains conflicting values. Supplemental data and the complete 2003 article were not inspected; historical Reactome bytes were not recovered by the documented bounded search.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Fifty-five edges retain the mycothiol conjugate chemistry and conditional metal evidence, and extend the yeast glutathione graph with exact Hyr1 H2O2 chemistry and a generic glutaredoxin reduction branch. Seven native equations balance, with protein reactive parts and variable conjugates explicit. Six current SGD-UniProt source-element locators are verified; no unspecified glutaredoxin isoform was invented.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T172402Z-mycothiol-catabolism-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of mycothiol conjugate catabolism
started_at: '2026-12-11T16:39:39Z'
finished_at: '2026-12-11T17:24:02Z'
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
summary: Fourteen qualified edges retain the corrected mycothiol S-conjugate hydrolysis
  and conditional metal evidence. Current original Reactome and UniProt inputs, exact
  class chemistry and primary preparation data support the graph; physiological iron
  preference remains an inference.
source:
  git_revision: 5154c73470f2d287c22dedd78f4070ea05a44929
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 5ed4013830212cfe9516cdd686fed67bfbeeb436f540aac30dfe8979643b40e8
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: d3aaaa928cd7af747a2ce3d5cfc3406127b614de0bab1a84db4bc2d207c58b20
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: a63e58419486ce657b80345c694cc35c467095d1676ec007162df49323b33529
    role: context
  - path: data/pathways/mycothiol-catabolism.yaml
    sha256: 6df2686351f4c30b405996a900dad26505ce39e23f1d2b02e9db66eff80b76e8
    role: target
  - path: research/causal_graphs/2026-12-10/mycothiol-catabolism-sources.json
    sha256: 8de146a154f7fd8699eaad1f5c2898cb4f147de2b2b65be7d860ecd1201c8f73
    role: context
  - path: research/causal_graphs/2026-12-10/thirty-ninth-batch-authority-additions.json
    sha256: 32adabf8a36f9e192205c2abacbd307b12048f54af83c8e5fde0a54e6ee5aad0
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: Reactome:R-MTU-879325
  path: data/pathways/mycothiol-catabolism.yaml
  label: mycothiol S-conjugate catabolism
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mycothiol-catabolism.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - Reactome:R-MTU-879325
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - Reactome:R-MTU-879325
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - Reactome:R-MTU-879325
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - Reactome:R-MTU-879325
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - Reactome:R-MTU-879325
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - Reactome:R-MTU-879325
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2628.00s (0:43:47) ===========
  target_ids:
  - Reactome:R-MTU-879325
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - Reactome:R-MTU-879325
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - Reactome:R-MTU-879325
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: 6 exact source-element locator comments refreshed; all mapping identities
    and every other export byte preserved.
  target_ids:
  - Reactome:R-MTU-879325
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch39/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch39/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 14 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - Reactome:R-MTU-879325
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - Reactome:R-MTU-879325
evidence:
- evidence_id: native
  kind: database
  reference: Reactome:R-MTU-879325 current original export; UniProtKB:P9WJN1; Rhea36543/36544
    and ChEBI255; PMID26044118 and PMID14556638
  locator: All 69 original Reactome97 objects; complete current H37Rv UniProt scientific
    projection; original Rhea142 and independent ChEBI255; original nine-page2015
    PDF with all tables/figures; 2003 primary abstract.
  summary: The source reaction incorrectly uses free mycothiol and S-acetylcysteine
    endpoints. The curated graph retains the independently grounded conjugate classes
    CHEBI59633/58718/58886 with water and four unit coefficients. The formal variable-substituent
    equation balances. Source catalytic control, cytosol and zinc-containing assembly
    are scoped database assertions.
  accessed_at: '2026-12-11T17:24:02Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: Reactome:R-MTU-879325 current original export; UniProtKB:P9WJN1; Rhea36543/36544
    and ChEBI255; PMID26044118 and PMID14556638
  locator: All 69 original Reactome97 objects; complete current H37Rv UniProt scientific
    projection; original Rhea142 and independent ChEBI255; original nine-page2015
    PDF with all tables/figures; 2003 primary abstract.
  summary: The current P9WJN1 H37Rv sequence is distinct from the unspecified-strain
    recombinant M. tuberculosis preparation. BL21(DE3), His-MBP and Halo-TEV processing
    are experimental context; partial mass-spectrometry coverage does not establish
    complete sequence equivalence.
  accessed_at: '2026-12-11T17:24:02Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: Reactome:R-MTU-879325 current original export; UniProtKB:P9WJN1; Rhea36543/36544
    and ChEBI255; PMID26044118 and PMID14556638
  locator: All 69 original Reactome97 objects; complete current H37Rv UniProt scientific
    projection; original Rhea142 and independent ChEBI255; original nine-page2015
    PDF with all tables/figures; 2003 primary abstract.
  summary: The inspected 2015 metal-occupancy and activity experiments distinguish
    aerobic and anaerobic media conditions, iron-enriched and zinc-enriched preparations.
    Protein-cofactor relations are conditional; the redundant free-iron-to-reaction
    enables edge is removed. The 2003 zinc measurement is retained at its abstract-level
    scope.
  accessed_at: '2026-12-11T17:24:02Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: Reactome:R-MTU-879325 current original export; UniProtKB:P9WJN1; Rhea36543/36544
    and ChEBI255; PMID26044118 and PMID14556638
  locator: All 69 original Reactome97 objects; complete current H37Rv UniProt scientific
    projection; original Rhea142 and independent ChEBI255; original nine-page2015
    PDF with all tables/figures; 2003 primary abstract.
  summary: Native physiological iron preference and macrophage adaptation remain hypotheses.
    Exact dissociation constants are omitted because the paper contains conflicting
    values. Supplemental data and the complete 2003 article were not inspected; historical
    Reactome bytes were not recovered by the documented bounded search.
  accessed_at: '2026-12-11T17:24:02Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/mycothiol-catabolism.yaml; pages/records/Reactome_R-MTU-879325.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T17:24:02Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 14 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/mycothiol-catabolism-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T17:24:02Z'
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
  summary: The current P9WJN1 H37Rv sequence is distinct from the unspecified-strain
    recombinant M. tuberculosis preparation. BL21(DE3), His-MBP and Halo-TEV processing
    are experimental context; partial mass-spectrometry coverage does not establish
    complete sequence equivalence.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - Reactome:R-MTU-879325
- assessment_id: material
  area: graph
  topic: Material chemistry and reaction scope
  outcome: supported
  summary: The source reaction incorrectly uses free mycothiol and S-acetylcysteine
    endpoints. The curated graph retains the independently grounded conjugate classes
    CHEBI59633/58718/58886 with water and four unit coefficients. The formal variable-substituent
    equation balances. Source catalytic control, cytosol and zinc-containing assembly
    are scoped database assertions.
  evidence_ids:
  - native
  target_ids:
  - Reactome:R-MTU-879325
- assessment_id: causality
  area: evidence
  topic: Bounded primary causal evidence
  outcome: supported
  summary: The inspected 2015 metal-occupancy and activity experiments distinguish
    aerobic and anaerobic media conditions, iron-enriched and zinc-enriched preparations.
    Protein-cofactor relations are conditional; the redundant free-iron-to-reaction
    enables edge is removed. The 2003 zinc measurement is retained at its abstract-level
    scope.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - Reactome:R-MTU-879325
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All 14 baseline edges have explicit dispositions. The final graph has 14
    edges, nine participants, one reaction, six references and one unchanged protein
    mapping. A redundant iron enables edge is removed and a conditional zinc-cofactor
    relation added; source assembly and physiological occupancy remain distinct.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: H37Rv reference identity; unspecified M. tuberculosis recombinant donor
      and E. coli expression host kept separate.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: The source reaction incorrectly uses free mycothiol and S-acetylcysteine
      endpoints. The curated graph retains the independently grounded conjugate classes
      CHEBI59633/58718/58886 with water and four unit coefficients. The formal variable-substituent
      equation balances. Source catalytic control, cytosol and zinc-containing assembly
      are scoped database assertions.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 14 baseline edges have explicit dispositions. The final graph has 14
      edges, nine participants, one reaction, six references and one unchanged protein
      mapping. A redundant iron enables edge is removed and a conditional zinc-cofactor
      relation added; source assembly and physiological occupancy remain distinct.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Original primary preparation data, abstract-only earlier evidence, exact
      chemical class balance and source database assertions remain distinct.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - Reactome:R-MTU-879325
- assessment_id: limits
  area: evidence
  topic: Unresolved preparation and physiological scope
  outcome: unknown
  summary: Native physiological iron preference and macrophage adaptation remain hypotheses.
    Exact dissociation constants are omitted because the paper contains conflicting
    values. Supplemental data and the complete 2003 article were not inspected; historical
    Reactome bytes were not recovered by the documented bounded search.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - Reactome:R-MTU-879325
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - Reactome:R-MTU-879325
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Native physiological iron preference and macrophage adaptation remain hypotheses.
  Exact dissociation constants are omitted because the paper contains conflicting
  values. Supplemental data and the complete 2003 article were not inspected; historical
  Reactome bytes were not recovered by the documented bounded search.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Fifty-five edges
  retain the mycothiol conjugate chemistry and conditional metal evidence, and extend
  the yeast glutathione graph with exact Hyr1 H2O2 chemistry and a generic glutaredoxin
  reduction branch. Seven native equations balance, with protein reactive parts and
  variable conjugates explicit. Six current SGD-UniProt source-element locators are
  verified; no unspecified glutaredoxin isoform was invented.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
