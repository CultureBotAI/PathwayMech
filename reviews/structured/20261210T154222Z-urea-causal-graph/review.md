# Yeast urea degradation: preserve native facts and qualify chemistry and protein states

- Review: 20261210T154222Z-urea-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T15:11:07Z
- Finished UTC: 2026-12-10T15:42:22Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

All25 native GO-CAM facts remain traceable with13 explicit material coefficients and transparent ionic-state normalization. Qualified W303-derived assays support the two activities; biotin is represented as the attached group with sequence-inferred site and historical-processing limits. The allophanate handoff is not treated as a proven channel.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 12993143150019923c77e820eeda9067a12ede32.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-5703 | data/pathways/urea-degradation-i.yaml | maintained | urea degradation I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-5703 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-5703 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-5703 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-5703 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY-5703 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY-5703 | ========== 8252 passed, 3 skipped, 12 warnings in 2401.68s (0:40:01) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY-5703 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-5703 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-5703 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch8/kgx | passed | True | gomodel:YeastPathways_PWY-5703 | All 25 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-5703 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWY-5703.

Exact source identity is preserved with explicit sequence and preparation limits.

### Complete material chemistry

graph: supported. Targets: gomodel:YeastPathways_PWY-5703.

All native material roles and multiplicities are checked; selected orientation and any chemical normalization are explicit.

### Catalytic and cofactor support

evidence: supported. Targets: gomodel:YeastPathways_PWY-5703.

Primary experiments support only the qualified activities and conditions; annotations and inferred states retain their evidence tier.

### Bidirectional source coverage

completeness: supported. Targets: gomodel:YeastPathways_PWY-5703.

All internal source facts/reactions are accounted for; excluded components and unverified mechanisms are explicitly bounded.

### Unresolved experimental scope

evidence: unknown. Targets: gomodel:YeastPathways_PWY-5703.

Remaining exact sequence, assembly, mechanistic and assay-discrepancy limits are retained as open scientific questions.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-5703.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY-5703; RHEA:20897; RHEA:19030; ChEBI255; Complete recovered original model with25 facts and49 individuals; complete selected Rhea142 closure; ChEBI255 chemical states and independently computed balances. | supports | Native CO2-plus-water carboxylase chemistry is retained as a hydration-equivalent equation, distinct from Rhea bicarbonate chemistry. ATP/ADP/phosphate normalization is explicitly a curator change; source endpoint types and native assertions remain traceable. Allophanate hydrolysis retains coefficients1,1,3,2,2. |
| identity | UniProtKB:P32528; SGD:S000000412; CHEBI:22885; Complete current entry, exact SGD cross-reference, catalytic/cofactor comments and modified-residue features; canonical ChEBI255 term extraction. | supports | S288C reference identity is distinct from W303-derived and historical M25 preparations. Lys1798 biotinylation is sequence/similarity evidence; the bound biotinyl group is distinguished from free biotinate. No measured occupancy or atomic intermediate is asserted. |
| primary | PMID:27452902; DOI:10.1002/pro.2990; Original HTML, complete main scientific text, original Table1 row/cell structure and original Figure5 viewed; original supplement unavailable. | supports | Tagged W303-derived ScUAL was produced in MLY40alpha dur1,2 deletion cells. Separate ATP-cleavage, allophanate-hydrolysis and overall assays support the qualified pathway activities. Direct competition/crowding channeling experiments are bacterial; yeast coupling is low under tested conditions, with an unresolved Table1/Figure5 numerical relationship. |
| boundaries | PMID:6152837; PMID:6124544; PMID:1802034; All five original1982 processing article scans pp800-804 and Figures1-4; other1982 multifunctional-protein and1991 sequence papers indexed abstracts only. | supports | M25 induction and avidin immunoprecipitation support delayed attachment of a biotin prosthetic group without identifying Lys1798, complete sequence identity or occupancy. Unseen full-text methods and other-species structures are not transferred. |
| projection | data/pathways/urea-degradation-i.yaml; pages/records/gomodel_YeastPathways_PWY-5703.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 25 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/urea-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The 2016 cloning supplement and complete assay-protein sequence remain unavailable; tagged W303-derived material is not an independently verified S288C sequence.
- The source CO2-plus-water carboxylase equation is hydration-equivalent, not an exact Rhea equation or direct CO2-activation mechanism.
- Direct bacterial channeling tests do not establish absence of channeling in living yeast.
- The Table1/Figure5 numerical coupling relationship remains unresolved.
- Lys1798 and modification occupancy were not directly measured in the historical M25 processing study.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All five selected microbial records were held unchanged during the required full suite. Four authority terms were added from independent ChEBI/Rhea snapshots and exact native UniProt queries; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T154222Z-urea-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'Yeast urea degradation: preserve native facts and qualify chemistry and protein
  states'
started_at: '2026-12-10T15:11:07Z'
finished_at: '2026-12-10T15:42:22Z'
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
summary: All25 native GO-CAM facts remain traceable with13 explicit material coefficients
  and transparent ionic-state normalization. Qualified W303-derived assays support
  the two activities; biotin is represented as the attached group with sequence-inferred
  site and historical-processing limits. The allophanate handoff is not treated as
  a proven channel.
source:
  git_revision: 12993143150019923c77e820eeda9067a12ede32
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 9f83c5b114091ede47136d190133c0cd5f108fdf31f7344a87a01d986271401c
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 241daa811cb6cffa7bd2e413a980652b1630c7a5b65ed4a1a4459fa953a55c7e
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 406acd8400c8235d12fcf13480fe08b0adf6b11d57c567134f191a5f6cfd39e2
    role: context
  - path: data/pathways/urea-degradation-i.yaml
    sha256: d099c615cb772a7eda7f9b4af9b7a21161d576899436f0ef8d903f6c76606a95
    role: target
  - path: research/causal_graphs/2026-12-10/urea-sources.json
    sha256: b8122654761d126647b3d524e822e8803ace04001c0bb07fc9ce0e1d0b7a5c08
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY-5703
  path: data/pathways/urea-degradation-i.yaml
  kind: maintained
  label: urea degradation I
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/urea-degradation-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY-5703
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5703
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5703
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5703
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5703
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5703
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2401.68s (0:40:01) ===========
  target_ids:
  - gomodel:YeastPathways_PWY-5703
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY-5703
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY-5703
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - gomodel:YeastPathways_PWY-5703
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch8/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch8/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 25 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY-5703
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY-5703
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY-5703; RHEA:20897; RHEA:19030; ChEBI255
  locator: Complete recovered original model with25 facts and49 individuals; complete
    selected Rhea142 closure; ChEBI255 chemical states and independently computed
    balances.
  summary: Native CO2-plus-water carboxylase chemistry is retained as a hydration-equivalent
    equation, distinct from Rhea bicarbonate chemistry. ATP/ADP/phosphate normalization
    is explicitly a curator change; source endpoint types and native assertions remain
    traceable. Allophanate hydrolysis retains coefficients1,1,3,2,2.
  accessed_at: '2026-12-10T15:42:22Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P32528; SGD:S000000412; CHEBI:22885
  locator: Complete current entry, exact SGD cross-reference, catalytic/cofactor comments
    and modified-residue features; canonical ChEBI255 term extraction.
  summary: S288C reference identity is distinct from W303-derived and historical M25
    preparations. Lys1798 biotinylation is sequence/similarity evidence; the bound
    biotinyl group is distinguished from free biotinate. No measured occupancy or
    atomic intermediate is asserted.
  accessed_at: '2026-12-10T15:42:22Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:27452902; DOI:10.1002/pro.2990
  locator: Original HTML, complete main scientific text, original Table1 row/cell
    structure and original Figure5 viewed; original supplement unavailable.
  summary: Tagged W303-derived ScUAL was produced in MLY40alpha dur1,2 deletion cells.
    Separate ATP-cleavage, allophanate-hydrolysis and overall assays support the qualified
    pathway activities. Direct competition/crowding channeling experiments are bacterial;
    yeast coupling is low under tested conditions, with an unresolved Table1/Figure5
    numerical relationship.
  accessed_at: '2026-12-10T15:42:22Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:6152837; PMID:6124544; PMID:1802034
  locator: All five original1982 processing article scans pp800-804 and Figures1-4;
    other1982 multifunctional-protein and1991 sequence papers indexed abstracts only.
  summary: M25 induction and avidin immunoprecipitation support delayed attachment
    of a biotin prosthetic group without identifying Lys1798, complete sequence identity
    or occupancy. Unseen full-text methods and other-species structures are not transferred.
  accessed_at: '2026-12-10T15:42:22Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/urea-degradation-i.yaml; pages/records/gomodel_YeastPathways_PWY-5703.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T15:42:22Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 25 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/urea-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T15:42:22Z'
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
  summary: Exact source identity is preserved with explicit sequence and preparation
    limits.
  evidence_ids:
  - identity
  - primary
  dimensions:
  - name: taxon_condition
    value: S288C native source model; separately qualified W303-derived tagged preparation
      and historical M25 evidence.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Complete exact microbial pathway, linked native source objects and independently
      inspected chemical authorities.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Material chemistry, enzyme activities, handoff, location, membership and
      cofactor state distinguished from fixed assembly or atomic mechanism.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Original database assertions, primary methods/results and abstract-only
      leads remain distinguishable.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_PWY-5703
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All native material roles and multiplicities are checked; selected orientation
    and any chemical normalization are explicit.
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: S288C native source model; separately qualified W303-derived tagged preparation
      and historical M25 evidence.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Complete exact microbial pathway, linked native source objects and independently
      inspected chemical authorities.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Material chemistry, enzyme activities, handoff, location, membership and
      cofactor state distinguished from fixed assembly or atomic mechanism.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Original database assertions, primary methods/results and abstract-only
      leads remain distinguishable.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_PWY-5703
- assessment_id: causality
  area: evidence
  topic: Catalytic and cofactor support
  outcome: supported
  summary: Primary experiments support only the qualified activities and conditions;
    annotations and inferred states retain their evidence tier.
  evidence_ids:
  - primary
  - identity
  - boundaries
  dimensions:
  - name: taxon_condition
    value: S288C native source model; separately qualified W303-derived tagged preparation
      and historical M25 evidence.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Complete exact microbial pathway, linked native source objects and independently
      inspected chemical authorities.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Material chemistry, enzyme activities, handoff, location, membership and
      cofactor state distinguished from fixed assembly or atomic mechanism.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Original database assertions, primary methods/results and abstract-only
      leads remain distinguishable.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_PWY-5703
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All internal source facts/reactions are accounted for; excluded components
    and unverified mechanisms are explicitly bounded.
  evidence_ids:
  - native
  - identity
  - boundaries
  dimensions:
  - name: taxon_condition
    value: S288C native source model; separately qualified W303-derived tagged preparation
      and historical M25 evidence.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Complete exact microbial pathway, linked native source objects and independently
      inspected chemical authorities.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Material chemistry, enzyme activities, handoff, location, membership and
      cofactor state distinguished from fixed assembly or atomic mechanism.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Original database assertions, primary methods/results and abstract-only
      leads remain distinguishable.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_PWY-5703
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: Remaining exact sequence, assembly, mechanistic and assay-discrepancy limits
    are retained as open scientific questions.
  evidence_ids:
  - primary
  - identity
  - boundaries
  dimensions:
  - name: taxon_condition
    value: S288C native source model; separately qualified W303-derived tagged preparation
      and historical M25 evidence.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Complete exact microbial pathway, linked native source objects and independently
      inspected chemical authorities.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Material chemistry, enzyme activities, handoff, location, membership and
      cofactor state distinguished from fixed assembly or atomic mechanism.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Original database assertions, primary methods/results and abstract-only
      leads remain distinguishable.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_PWY-5703
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY-5703
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The 2016 cloning supplement and complete assay-protein sequence remain unavailable;
  tagged W303-derived material is not an independently verified S288C sequence.
- The source CO2-plus-water carboxylase equation is hydration-equivalent, not an exact
  Rhea equation or direct CO2-activation mechanism.
- Direct bacterial channeling tests do not establish absence of channeling in living
  yeast.
- The Table1/Figure5 numerical coupling relationship remains unresolved.
- Lys1798 and modification occupancy were not directly measured in the historical
  M25 processing study.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All five selected microbial records were held unchanged during the required full
  suite. Four authority terms were added from independent ChEBI/Rhea snapshots and
  exact native UniProt queries; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
