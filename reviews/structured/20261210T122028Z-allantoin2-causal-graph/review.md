# Yeast allantoin degradation: 2-step chemistry and qualified DAL evidence

- Review: 20261210T122028Z-allantoin2-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T11:40:38Z
- Finished UTC: 2026-12-10T12:20:28Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The complete 2-step source-defined pathway has balanced chemistry, exact intermediate handoffs and primary DAL gene-to-activity evidence. Historical sequence differences, strain scope and database-only localization/metal annotations remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base beb8ed6432ecfbc931b13b23f33b9642799c037d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-5697 | data/pathways/allantoin-degradation-to-ureidoglycolate-i.yaml | maintained | allantoin degradation to ureidoglycolate I (urea producing) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-5697 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-5697 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-5697 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-5697 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY-5697 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY-5697 | ========== 8252 passed, 3 skipped, 12 warnings in 2644.80s (0:44:04) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY-5697 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-5697 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-5697 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch4/kgx | passed | True | gomodel:YeastPathways_PWY-5697 | All 20 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-5697 | No whitespace errors. |

## Scientific And Domain Assessments

### Nested pathway and protein scope

identity: supported. Targets: gomodel:YeastPathways_PWY-5697.

The 2-step native boundary is retained with exact current source identities and separately qualified primary recipients and donor sequences.

### Complete normalized material flow

graph: supported. Targets: gomodel:YeastPathways_PWY-5697.

All represented reactions are independently atom/charge balanced. Identical intermediate entities support handoff; membership does not imply a physical enzyme complex.

### Genetic contribution versus isolated catalysis

evidence: supported. Targets: gomodel:YeastPathways_PWY-5697.

Primary complementation and extract activity support enables edges. Historical Dal1 sequence differences and the circumstantial DAL3 assignment remain explicit, without fabricated isolated-enzyme stereochemical proof.

### Complete source-defined reaction coverage

graph: supported. Targets: gomodel:YeastPathways_PWY-5697.

All 2 reactions, local material participants, pathway memberships and relevant intermediate connections are represented. The neighboring nested pathway is not silently merged.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-5697.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| chemistry | GO-CAM YeastPathways_PWY-5697/5694; RHEA:17030; RHEA:11017; RHEA:11305; All35 source facts across the two nested models, typed endpoints and ECO245/GOREF123 evidence nodes; complete Rhea142 closures and independent ChEBI255 states | supports | The shorter route stops at ureidoglycolate plus urea; the longer route adds glyoxylate plus a second urea. Exact material handoffs are source-supported and both boundaries are retained. |
| dal1 | PMID:1803816; DOI:10.1002/yea.320070903; Original eleven-page Wiley PDF Methods/Resultspp914-918; originalp914 Tables1-2 viewed | supports | AB320-derived pTC12 restores allantoin growth and allantoinase activity in RH218-derived VT21 dal1-21; curing loses activity. The reported472-residue sequence is not equated with current460-residue S288C Dal1. |
| dal23 | PMID:3915539; DOI:10.1128/mcb.5.9.2279-2288.1985; Original PMC page PNGs; pp2279-2287 visually read including Methods, Table2 and Fig4-6 | supports | AB320 pTC7 restores DAL2-linked extract activity in RH218-derived VT20. DAL3 fragments increase extract activity; W303-1a HIS3 interruption loses activity. The authors call the DAL3 assignment circumstantial; the historical enzyme name does not establish ammonia-releasing chemistry. |
| identity | UniProtKB:P32375; UniProtKB:P25335; UniProtKB:P32459; Exact reviewed entries, sequences and SGD mappings; catalytic/cofactor annotations; original query hash retained | supports | S288C identities are verified. DAL1 zinc stoichiometry is ECO250 similarity evidence, and cytosolic activity location remains a GO-CAM source inference, not a localization experiment in these papers. |
| projection | data/pathways/allantoin-degradation-to-ureidoglycolate-i.yaml; pages/records/gomodel_YeastPathways_PWY-5697.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 20 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/allantoin-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Historical DAL1 sequence length differs from the current S288C reference; exact primary-sequence equivalence is not asserted.
- Primary DAL gene evidence comes from plasmid complementation, cellular extract activity and strain-specific gene disruption, not purified S288C enzymes.
- The DAL3 assignment was described as circumstantial in the1985 study; its historical hydrolase name is not imported as ammonia-producing chemistry.
- Zinc stoichiometry and cytosolic localization retain their explicit database evidence tiers; the inspected primary papers do not measure them.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- The preceding full run failed two tests: construct-specific display nodes were omitted from a graph-test expectation, and ten source-mapping paths were stale. The expectation was corrected without weakening base-node coverage, SSSOM was regenerated, and all 85 focused tests passed. The complete combined suite recorded here subsequently passed.
- Shared authority inputs changed by exactly three independently verified Rhea additions for batch 4. Existing authority objects and all batch 3 native records remained unchanged; the source context was re-inspected and assessed before this review.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T122028Z-allantoin2-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'Yeast allantoin degradation: 2-step chemistry and qualified DAL evidence'
started_at: '2026-12-10T11:40:38Z'
finished_at: '2026-12-10T12:20:28Z'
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
summary: The complete 2-step source-defined pathway has balanced chemistry, exact
  intermediate handoffs and primary DAL gene-to-activity evidence. Historical sequence
  differences, strain scope and database-only localization/metal annotations remain
  explicit.
source:
  git_revision: beb8ed6432ecfbc931b13b23f33b9642799c037d
  state: working_tree
  inputs:
  - path: data/identifier_authorities/ontology.json
    sha256: a727033eb385343e6ae65719ac60e02ac16e79b03674d43f8cfc29cbfb3a9a95
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: b6e88c50294e15419959d3399b682987c20c3e57a6a9f30e6fe43729264614da
    role: context
  - path: data/pathways/allantoin-degradation-to-ureidoglycolate-i.yaml
    sha256: b3f137a76f8b30c0be86d92a48ddd106980dad1c105aca30fbf6c4445de3958c
    role: target
  - path: research/causal_graphs/2026-12-10/allantoin-sources.json
    sha256: 2ba55f35566241f4bb0003494590bf34ba1e4a291a15ad5dbcb5b27fc76598ad
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 0763413b2174e746c8a06800e20853f79502fc03ed61ace403696fc4f396ea75
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY-5697
  path: data/pathways/allantoin-degradation-to-ureidoglycolate-i.yaml
  label: allantoin degradation to ureidoglycolate I (urea producing)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/allantoin-degradation-to-ureidoglycolate-i.yaml
    role: maintained scientific pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY-5697
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5697
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5697
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5697
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5697
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5697
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2644.80s (0:44:04) ===========
  target_ids:
  - gomodel:YeastPathways_PWY-5697
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY-5697
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY-5697
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - gomodel:YeastPathways_PWY-5697
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch4/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch4/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 20 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY-5697
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY-5697
evidence:
- evidence_id: chemistry
  kind: database
  reference: GO-CAM YeastPathways_PWY-5697/5694; RHEA:17030; RHEA:11017; RHEA:11305
  locator: All35 source facts across the two nested models, typed endpoints and ECO245/GOREF123
    evidence nodes; complete Rhea142 closures and independent ChEBI255 states
  summary: The shorter route stops at ureidoglycolate plus urea; the longer route
    adds glyoxylate plus a second urea. Exact material handoffs are source-supported
    and both boundaries are retained.
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
- evidence_id: dal1
  kind: primary_source
  reference: PMID:1803816; DOI:10.1002/yea.320070903
  locator: Original eleven-page Wiley PDF Methods/Resultspp914-918; originalp914 Tables1-2
    viewed
  summary: AB320-derived pTC12 restores allantoin growth and allantoinase activity
    in RH218-derived VT21 dal1-21; curing loses activity. The reported472-residue
    sequence is not equated with current460-residue S288C Dal1.
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
- evidence_id: dal23
  kind: primary_source
  reference: PMID:3915539; DOI:10.1128/mcb.5.9.2279-2288.1985
  locator: Original PMC page PNGs; pp2279-2287 visually read including Methods, Table2
    and Fig4-6
  summary: AB320 pTC7 restores DAL2-linked extract activity in RH218-derived VT20.
    DAL3 fragments increase extract activity; W303-1a HIS3 interruption loses activity.
    The authors call the DAL3 assignment circumstantial; the historical enzyme name
    does not establish ammonia-releasing chemistry.
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P32375; UniProtKB:P25335; UniProtKB:P32459
  locator: Exact reviewed entries, sequences and SGD mappings; catalytic/cofactor
    annotations; original query hash retained
  summary: S288C identities are verified. DAL1 zinc stoichiometry is ECO250 similarity
    evidence, and cytosolic activity location remains a GO-CAM source inference, not
    a localization experiment in these papers.
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/allantoin-degradation-to-ureidoglycolate-i.yaml; pages/records/gomodel_YeastPathways_PWY-5697.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 20 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/allantoin-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Nested pathway and protein scope
  summary: The 2-step native boundary is retained with exact current source identities
    and separately qualified primary recipients and donor sequences.
  evidence_ids:
  - chemistry
  - identity
  - dal1
  - dal23
  outcome: supported
  dimensions:
  - name: taxon_condition
    value: S288C source models; AB320 donor plasmids, RH218-derived VT20/VT21 recipients
      and a separate W303-1a DAL3 disruption.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
    - identity
    - dal1
    - dal23
  - name: source_object
    value: The exact 2-step GO-CAM model; independently checked native Rhea family/side
      assertions.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
    - identity
    - dal1
    - dal23
  - name: component_role
    value: Material metabolites, enzyme-linked activities, intermediate handoffs and
      explicitly inferred zinc/location annotations.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
    - identity
    - dal1
    - dal23
  - name: evidence_tier
    value: Exact structured-source assertions remain distinct from inspected primary
      experiments; inferred annotations are not promoted to direct measurements.
    definition: Evidence origin and strength are retained per edge.
    evidence_ids:
    - chemistry
    - identity
    - dal1
    - dal23
  target_ids:
  - gomodel:YeastPathways_PWY-5697
- assessment_id: material
  area: graph
  topic: Complete normalized material flow
  summary: All represented reactions are independently atom/charge balanced. Identical
    intermediate entities support handoff; membership does not imply a physical enzyme
    complex.
  evidence_ids:
  - chemistry
  outcome: supported
  dimensions:
  - name: taxon_condition
    value: S288C source models; AB320 donor plasmids, RH218-derived VT20/VT21 recipients
      and a separate W303-1a DAL3 disruption.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
  - name: source_object
    value: The exact 2-step GO-CAM model; independently checked native Rhea family/side
      assertions.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
  - name: component_role
    value: Material metabolites, enzyme-linked activities, intermediate handoffs and
      explicitly inferred zinc/location annotations.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
  - name: evidence_tier
    value: Exact structured-source assertions remain distinct from inspected primary
      experiments; inferred annotations are not promoted to direct measurements.
    definition: Evidence origin and strength are retained per edge.
    evidence_ids:
    - chemistry
  target_ids:
  - gomodel:YeastPathways_PWY-5697
- assessment_id: causality
  area: evidence
  topic: Genetic contribution versus isolated catalysis
  summary: Primary complementation and extract activity support enables edges. Historical
    Dal1 sequence differences and the circumstantial DAL3 assignment remain explicit,
    without fabricated isolated-enzyme stereochemical proof.
  evidence_ids:
  - dal1
  - dal23
  outcome: supported
  dimensions:
  - name: taxon_condition
    value: S288C source models; AB320 donor plasmids, RH218-derived VT20/VT21 recipients
      and a separate W303-1a DAL3 disruption.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - dal1
    - dal23
  - name: source_object
    value: The exact 2-step GO-CAM model; independently checked native Rhea family/side
      assertions.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - dal1
    - dal23
  - name: component_role
    value: Material metabolites, enzyme-linked activities, intermediate handoffs and
      explicitly inferred zinc/location annotations.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - dal1
    - dal23
  - name: evidence_tier
    value: Exact structured-source assertions remain distinct from inspected primary
      experiments; inferred annotations are not promoted to direct measurements.
    definition: Evidence origin and strength are retained per edge.
    evidence_ids:
    - dal1
    - dal23
  target_ids:
  - gomodel:YeastPathways_PWY-5697
- assessment_id: coverage
  area: graph
  topic: Complete source-defined reaction coverage
  summary: All 2 reactions, local material participants, pathway memberships and relevant
    intermediate connections are represented. The neighboring nested pathway is not
    silently merged.
  evidence_ids:
  - chemistry
  outcome: supported
  dimensions:
  - name: taxon_condition
    value: S288C source models; AB320 donor plasmids, RH218-derived VT20/VT21 recipients
      and a separate W303-1a DAL3 disruption.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
  - name: source_object
    value: The exact 2-step GO-CAM model; independently checked native Rhea family/side
      assertions.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
  - name: component_role
    value: Material metabolites, enzyme-linked activities, intermediate handoffs and
      explicitly inferred zinc/location annotations.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
  - name: evidence_tier
    value: Exact structured-source assertions remain distinct from inspected primary
      experiments; inferred annotations are not promoted to direct measurements.
    definition: Evidence origin and strength are retained per edge.
    evidence_ids:
    - chemistry
  target_ids:
  - gomodel:YeastPathways_PWY-5697
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY-5697
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Historical DAL1 sequence length differs from the current S288C reference; exact
  primary-sequence equivalence is not asserted.
- Primary DAL gene evidence comes from plasmid complementation, cellular extract activity
  and strain-specific gene disruption, not purified S288C enzymes.
- The DAL3 assignment was described as circumstantial in the1985 study; its historical
  hydrolase name is not imported as ammonia-producing chemistry.
- Zinc stoichiometry and cytosolic localization retain their explicit database evidence
  tiers; the inspected primary papers do not measure them.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- 'The preceding full run failed two tests: construct-specific display nodes were
  omitted from a graph-test expectation, and ten source-mapping paths were stale.
  The expectation was corrected without weakening base-node coverage, SSSOM was regenerated,
  and all 85 focused tests passed. The complete combined suite recorded here subsequently
  passed.'
- Shared authority inputs changed by exactly three independently verified Rhea additions
  for batch 4. Existing authority objects and all batch 3 native records remained
  unchanged; the source context was re-inspected and assessed before this review.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
