# Scientific self-review of yeast glutathione degradation

- Review: 20261211T172746Z-glutathione-degradation-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T16:39:48Z
- Finished UTC: 2026-12-11T17:27:46Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Twenty-eight qualified edges retain the source Ecm38 transfer chemistry and add the experimentally supported cytosolic Dug2-Dug3 hydrolysis followed by Dug1. Two exact equations balance; generic acceptor chemistry and conditional strain/metal evidence remain explicit, and the unsupported cross-compartment handoff is removed.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 5154c73470f2d287c22dedd78f4070ea05a44929.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWYQT-4432 | data/pathways/glutathione-degradation.yaml | maintained | glutathione degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWYQT-4432 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWYQT-4432 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWYQT-4432 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWYQT-4432 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWYQT-4432 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWYQT-4432 | ========== 8251 passed, 3 skipped, 12 warnings in 2628.00s (0:43:47) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWYQT-4432 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWYQT-4432 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWYQT-4432 | 2 exact source-element locator comments refreshed; all mapping identities and every other export byte preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch40/kgx | passed | True | gomodel:YeastPathways_PWYQT-4432 | All 28 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWYQT-4432 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWYQT-4432.

Four reviewed S288c protein identities are pinned. Two existing SGD-UniProt mapping pointers are refreshed, and Dug2/Dug3 use exact UniProt nodes with canonical names. Their two enabling edges explicitly require coassembly; the canonical probable peptidase name of Dug2 does not authorize an independent hydrolytic or zinc-cofactor claim. Recombinant tags and active-assembly size inference remain experimental context.

### Material chemistry and reaction scope

graph: supported. Targets: gomodel:YeastPathways_PWYQT-4432.

The issued Ecm38 activity retains its explicit amino-acid transfer topology despite a conflicting hydrolase type. Glutathione is normalized to glutathionate(1-), with the original node-name/type discrepancy documented. Its proteinogenic-amino-acid class lacks a fixed formula, so exact balance and universal substrate specificity are not claimed. Newly grounded Dug2-Dug3 hydrolysis and existing Dug1 hydrolysis each balance with explicit unit coefficients.

### Bounded primary causal evidence

evidence: supported. Targets: gomodel:YeastPathways_PWYQT-4432.

Purified Dug2 or Dug3 alone did not cleave glutathione; their mixture produced glutamate and Cys-Gly. Separate Dug1 hydrolyzes that dipeptide downstream. HPLC, size-exclusion, mutant and turnover experiments support the reconstructed cytosolic route within tested conditions. Dug1 zinc/manganese assays are alternatives, and later primary evidence prevents an exclusive-dipeptidase claim.

### Bidirectional source coverage

completeness: supported. Targets: gomodel:YeastPathways_PWYQT-4432.

All20 baseline edges and all15 original GO-CAM facts have explicit dispositions. The unsupported vacuolar Ecm38-to-cytosolic Dug1 handoff is removed; the original imported Ecm38 cytosol rule is not readopted. The missing DUG hydrolysis activity, four material roles, co-required protein components, cytosolic/process context and direct substrate supply to Dug1 are added.

### Unresolved preparation and physiological scope

evidence: unknown. Targets: gomodel:YeastPathways_PWYQT-4432.

Native Dug2-Dug3 assembly stoichiometry and Dug1 intracellular metal occupancy remain unresolved. Ecm38 activity varies between BY4742 and YPH499, and isolated-vacuole evidence includes Sigma1278b rather than every S288c strain. Generic Ecm38 acceptor specificity remains source-defined. Unavailable supplements and abstract-only older/2014 studies do not support unseen detailed methods or native transport claims.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWYQT-4432.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Exact original gomodel:YeastPathways_PWYQT-4432 archive member; UniProtKB:P43616,Q05902,P38149,P53871; Rhea142 families28783,28807,23904 and ChEBI255; PMID19346245,22277648,22170048,11672438,12868055,25427234; All29 GO-CAM individuals,15 facts and11 annotations; four complete protein scientific projections with current exact SGD cross-reference indices; three full primary article bodies and10 selected original figure images, plus three primary abstracts. | supports | The issued Ecm38 activity retains its explicit amino-acid transfer topology despite a conflicting hydrolase type. Glutathione is normalized to glutathionate(1-), with the original node-name/type discrepancy documented. Its proteinogenic-amino-acid class lacks a fixed formula, so exact balance and universal substrate specificity are not claimed. Newly grounded Dug2-Dug3 hydrolysis and existing Dug1 hydrolysis each balance with explicit unit coefficients. |
| identity | Exact original gomodel:YeastPathways_PWYQT-4432 archive member; UniProtKB:P43616,Q05902,P38149,P53871; Rhea142 families28783,28807,23904 and ChEBI255; PMID19346245,22277648,22170048,11672438,12868055,25427234; All29 GO-CAM individuals,15 facts and11 annotations; four complete protein scientific projections with current exact SGD cross-reference indices; three full primary article bodies and10 selected original figure images, plus three primary abstracts. | supports | Four reviewed S288c protein identities are pinned. Two existing SGD-UniProt mapping pointers are refreshed, and Dug2/Dug3 use exact UniProt nodes with canonical names. Their two enabling edges explicitly require coassembly; the canonical probable peptidase name of Dug2 does not authorize an independent hydrolytic or zinc-cofactor claim. Recombinant tags and active-assembly size inference remain experimental context. |
| primary | Exact original gomodel:YeastPathways_PWYQT-4432 archive member; UniProtKB:P43616,Q05902,P38149,P53871; Rhea142 families28783,28807,23904 and ChEBI255; PMID19346245,22277648,22170048,11672438,12868055,25427234; All29 GO-CAM individuals,15 facts and11 annotations; four complete protein scientific projections with current exact SGD cross-reference indices; three full primary article bodies and10 selected original figure images, plus three primary abstracts. | supports | Purified Dug2 or Dug3 alone did not cleave glutathione; their mixture produced glutamate and Cys-Gly. Separate Dug1 hydrolyzes that dipeptide downstream. HPLC, size-exclusion, mutant and turnover experiments support the reconstructed cytosolic route within tested conditions. Dug1 zinc/manganese assays are alternatives, and later primary evidence prevents an exclusive-dipeptidase claim. |
| boundaries | Exact original gomodel:YeastPathways_PWYQT-4432 archive member; UniProtKB:P43616,Q05902,P38149,P53871; Rhea142 families28783,28807,23904 and ChEBI255; PMID19346245,22277648,22170048,11672438,12868055,25427234; All29 GO-CAM individuals,15 facts and11 annotations; four complete protein scientific projections with current exact SGD cross-reference indices; three full primary article bodies and10 selected original figure images, plus three primary abstracts. | supports | Native Dug2-Dug3 assembly stoichiometry and Dug1 intracellular metal occupancy remain unresolved. Ecm38 activity varies between BY4742 and YPH499, and isolated-vacuole evidence includes Sigma1278b rather than every S288c strain. Generic Ecm38 acceptor specificity remains source-defined. Unavailable supplements and abstract-only older/2014 studies do not support unseen detailed methods or native transport claims. |
| projection | data/pathways/glutathione-degradation.yaml; pages/records/gomodel_YeastPathways_PWYQT-4432.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 28 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/glutathione-degradation-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Native Dug2-Dug3 assembly stoichiometry and Dug1 intracellular metal occupancy remain unresolved. Ecm38 activity varies between BY4742 and YPH499, and isolated-vacuole evidence includes Sigma1278b rather than every S288c strain. Generic Ecm38 acceptor specificity remains source-defined. Unavailable supplements and abstract-only older/2014 studies do not support unseen detailed methods or native transport claims.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. One hundred thirteen edges retain qualified mycothiol synthesis and add cytosolic Dug2-Dug3 glutathione hydrolysis with downstream Dug1. Nine exact chemical equations balance; the source Ecm38 transfer reaction has a generic acceptor without a fixed formula. Eight shared-intermediate links are supported, and the unproven vacuolar-to-cytosolic handoff is removed.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T172746Z-glutathione-degradation-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of yeast glutathione degradation
started_at: '2026-12-11T16:39:48Z'
finished_at: '2026-12-11T17:27:46Z'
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
summary: Twenty-eight qualified edges retain the source Ecm38 transfer chemistry and
  add the experimentally supported cytosolic Dug2-Dug3 hydrolysis followed by Dug1.
  Two exact equations balance; generic acceptor chemistry and conditional strain/metal
  evidence remain explicit, and the unsupported cross-compartment handoff is removed.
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
  - path: data/pathways/glutathione-degradation.yaml
    sha256: 873274c12c8154bb13e686459f4e9f23f19c8e847d53db604bd1ca14b854f89c
    role: target
  - path: research/causal_graphs/2026-12-10/fortieth-batch-authority-additions.json
    sha256: 7e7a78d41bacd3b8878d595beab042adf41a86c7d789bbf2431060471841ad0b
    role: context
  - path: research/causal_graphs/2026-12-10/glutathione-degradation-source-uuid-correction.json
    sha256: 4910edb1a22ba37b6757912ee1e36d3961e4c61526849149b8a22eeac790700c
    role: context
  - path: research/causal_graphs/2026-12-10/glutathione-degradation-yeast-sources.json
    sha256: a8d06dba770a43396af302b5331033f2693a4e26bc7ffebc08e13c4e3ad6ef67
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWYQT-4432
  path: data/pathways/glutathione-degradation.yaml
  label: glutathione degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glutathione-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWYQT-4432
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWYQT-4432
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWYQT-4432
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWYQT-4432
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWYQT-4432
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWYQT-4432
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2628.00s (0:43:47) ===========
  target_ids:
  - gomodel:YeastPathways_PWYQT-4432
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWYQT-4432
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWYQT-4432
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: 2 exact source-element locator comments refreshed; all mapping identities
    and every other export byte preserved.
  target_ids:
  - gomodel:YeastPathways_PWYQT-4432
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch40/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch40/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 28 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWYQT-4432
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWYQT-4432
evidence:
- evidence_id: native
  kind: database
  reference: Exact original gomodel:YeastPathways_PWYQT-4432 archive member; UniProtKB:P43616,Q05902,P38149,P53871;
    Rhea142 families28783,28807,23904 and ChEBI255; PMID19346245,22277648,22170048,11672438,12868055,25427234
  locator: All29 GO-CAM individuals,15 facts and11 annotations; four complete protein
    scientific projections with current exact SGD cross-reference indices; three full
    primary article bodies and10 selected original figure images, plus three primary
    abstracts.
  summary: The issued Ecm38 activity retains its explicit amino-acid transfer topology
    despite a conflicting hydrolase type. Glutathione is normalized to glutathionate(1-),
    with the original node-name/type discrepancy documented. Its proteinogenic-amino-acid
    class lacks a fixed formula, so exact balance and universal substrate specificity
    are not claimed. Newly grounded Dug2-Dug3 hydrolysis and existing Dug1 hydrolysis
    each balance with explicit unit coefficients.
  accessed_at: '2026-12-11T17:27:46Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: Exact original gomodel:YeastPathways_PWYQT-4432 archive member; UniProtKB:P43616,Q05902,P38149,P53871;
    Rhea142 families28783,28807,23904 and ChEBI255; PMID19346245,22277648,22170048,11672438,12868055,25427234
  locator: All29 GO-CAM individuals,15 facts and11 annotations; four complete protein
    scientific projections with current exact SGD cross-reference indices; three full
    primary article bodies and10 selected original figure images, plus three primary
    abstracts.
  summary: Four reviewed S288c protein identities are pinned. Two existing SGD-UniProt
    mapping pointers are refreshed, and Dug2/Dug3 use exact UniProt nodes with canonical
    names. Their two enabling edges explicitly require coassembly; the canonical probable
    peptidase name of Dug2 does not authorize an independent hydrolytic or zinc-cofactor
    claim. Recombinant tags and active-assembly size inference remain experimental
    context.
  accessed_at: '2026-12-11T17:27:46Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: Exact original gomodel:YeastPathways_PWYQT-4432 archive member; UniProtKB:P43616,Q05902,P38149,P53871;
    Rhea142 families28783,28807,23904 and ChEBI255; PMID19346245,22277648,22170048,11672438,12868055,25427234
  locator: All29 GO-CAM individuals,15 facts and11 annotations; four complete protein
    scientific projections with current exact SGD cross-reference indices; three full
    primary article bodies and10 selected original figure images, plus three primary
    abstracts.
  summary: Purified Dug2 or Dug3 alone did not cleave glutathione; their mixture produced
    glutamate and Cys-Gly. Separate Dug1 hydrolyzes that dipeptide downstream. HPLC,
    size-exclusion, mutant and turnover experiments support the reconstructed cytosolic
    route within tested conditions. Dug1 zinc/manganese assays are alternatives, and
    later primary evidence prevents an exclusive-dipeptidase claim.
  accessed_at: '2026-12-11T17:27:46Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: Exact original gomodel:YeastPathways_PWYQT-4432 archive member; UniProtKB:P43616,Q05902,P38149,P53871;
    Rhea142 families28783,28807,23904 and ChEBI255; PMID19346245,22277648,22170048,11672438,12868055,25427234
  locator: All29 GO-CAM individuals,15 facts and11 annotations; four complete protein
    scientific projections with current exact SGD cross-reference indices; three full
    primary article bodies and10 selected original figure images, plus three primary
    abstracts.
  summary: Native Dug2-Dug3 assembly stoichiometry and Dug1 intracellular metal occupancy
    remain unresolved. Ecm38 activity varies between BY4742 and YPH499, and isolated-vacuole
    evidence includes Sigma1278b rather than every S288c strain. Generic Ecm38 acceptor
    specificity remains source-defined. Unavailable supplements and abstract-only
    older/2014 studies do not support unseen detailed methods or native transport
    claims.
  accessed_at: '2026-12-11T17:27:46Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/glutathione-degradation.yaml; pages/records/gomodel_YeastPathways_PWYQT-4432.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T17:27:46Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 28 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/glutathione-degradation-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T17:27:46Z'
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
  summary: Four reviewed S288c protein identities are pinned. Two existing SGD-UniProt
    mapping pointers are refreshed, and Dug2/Dug3 use exact UniProt nodes with canonical
    names. Their two enabling edges explicitly require coassembly; the canonical probable
    peptidase name of Dug2 does not authorize an independent hydrolytic or zinc-cofactor
    claim. Recombinant tags and active-assembly size inference remain experimental
    context.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PWYQT-4432
- assessment_id: material
  area: graph
  topic: Material chemistry and reaction scope
  outcome: supported
  summary: The issued Ecm38 activity retains its explicit amino-acid transfer topology
    despite a conflicting hydrolase type. Glutathione is normalized to glutathionate(1-),
    with the original node-name/type discrepancy documented. Its proteinogenic-amino-acid
    class lacks a fixed formula, so exact balance and universal substrate specificity
    are not claimed. Newly grounded Dug2-Dug3 hydrolysis and existing Dug1 hydrolysis
    each balance with explicit unit coefficients.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWYQT-4432
- assessment_id: causality
  area: evidence
  topic: Bounded primary causal evidence
  outcome: supported
  summary: Purified Dug2 or Dug3 alone did not cleave glutathione; their mixture produced
    glutamate and Cys-Gly. Separate Dug1 hydrolyzes that dipeptide downstream. HPLC,
    size-exclusion, mutant and turnover experiments support the reconstructed cytosolic
    route within tested conditions. Dug1 zinc/manganese assays are alternatives, and
    later primary evidence prevents an exclusive-dipeptidase claim.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_PWYQT-4432
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All20 baseline edges and all15 original GO-CAM facts have explicit dispositions.
    The unsupported vacuolar Ecm38-to-cytosolic Dug1 handoff is removed; the original
    imported Ecm38 cytosol rule is not readopted. The missing DUG hydrolysis activity,
    four material roles, co-required protein components, cytosolic/process context
    and direct substrate supply to Dug1 are added.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: S288c reference identifiers versus BY4741/BY4742, W303-derived, YPH499,
      Sigma1278b and E.coli expression contexts remain distinct.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: The issued Ecm38 activity retains its explicit amino-acid transfer topology
      despite a conflicting hydrolase type. Glutathione is normalized to glutathionate(1-),
      with the original node-name/type discrepancy documented. Its proteinogenic-amino-acid
      class lacks a fixed formula, so exact balance and universal substrate specificity
      are not claimed. Newly grounded Dug2-Dug3 hydrolysis and existing Dug1 hydrolysis
      each balance with explicit unit coefficients.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All20 baseline edges and all15 original GO-CAM facts have explicit dispositions.
      The unsupported vacuolar Ecm38-to-cytosolic Dug1 handoff is removed; the original
      imported Ecm38 cytosol rule is not readopted. The missing DUG hydrolysis activity,
      four material roles, co-required protein components, cytosolic/process context
      and direct substrate supply to Dug1 are added.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Direct original assays and turnover experiments, source GO-CAM evidence
      codes, current reviewed annotations, primary abstracts and generic class chemistry
      are distinguished.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_PWYQT-4432
- assessment_id: limits
  area: evidence
  topic: Unresolved preparation and physiological scope
  outcome: unknown
  summary: Native Dug2-Dug3 assembly stoichiometry and Dug1 intracellular metal occupancy
    remain unresolved. Ecm38 activity varies between BY4742 and YPH499, and isolated-vacuole
    evidence includes Sigma1278b rather than every S288c strain. Generic Ecm38 acceptor
    specificity remains source-defined. Unavailable supplements and abstract-only
    older/2014 studies do not support unseen detailed methods or native transport
    claims.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_PWYQT-4432
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWYQT-4432
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Native Dug2-Dug3 assembly stoichiometry and Dug1 intracellular metal occupancy remain
  unresolved. Ecm38 activity varies between BY4742 and YPH499, and isolated-vacuole
  evidence includes Sigma1278b rather than every S288c strain. Generic Ecm38 acceptor
  specificity remains source-defined. Unavailable supplements and abstract-only older/2014
  studies do not support unseen detailed methods or native transport claims.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. One hundred thirteen
  edges retain qualified mycothiol synthesis and add cytosolic Dug2-Dug3 glutathione
  hydrolysis with downstream Dug1. Nine exact chemical equations balance; the source
  Ecm38 transfer reaction has a generic acceptor without a fixed formula. Eight shared-intermediate
  links are supported, and the unproven vacuolar-to-cytosolic handoff is removed.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
