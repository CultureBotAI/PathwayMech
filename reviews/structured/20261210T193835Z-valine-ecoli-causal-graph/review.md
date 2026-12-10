# E. coli valine synthesis: balanced chemistry, native enzyme assemblies and qualified primary catalysis

- Review: 20261210T193835Z-valine-ecoli-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T19:05:26Z
- Finished UTC: 2026-12-10T19:38:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Four reactions are connected by 70 evidence-bearing edges. Balanced coefficients, material handoffs, five native complexes, component relations and cytosol locations are explicit. Unsupported native K-12 AHAS-II participation is removed; AHAS-I/III inhibition and IlvC/IlvE turnover retain preparation and assay qualifications.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base f819fd7b777f646b5fc1087b7942e0ad2588443f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:VALSYN-PWY | data/pathways/l-valine-biosynthesis.yaml | maintained | L-valine biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:VALSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:VALSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:VALSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:VALSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:VALSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:VALSYN-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 1935.29s (0:32:15) =========== |
| just lint | passed | True | MetaCyc:VALSYN-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:VALSYN-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:VALSYN-PWY | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch12/kgx | passed | True | MetaCyc:VALSYN-PWY | All 70 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:VALSYN-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:VALSYN-PWY.

K-12 ilvG frameshift excludes inferred native AHAS-II catalysis from the isolated IlvM annotation. FAD and other cofactor assertions retain similarity/rule evidence. IlvD iron-sulfur nuclearity conflicts between sources, so only the broader cluster is represented.

### Complete material chemistry

graph: supported. Targets: MetaCyc:VALSYN-PWY.

All four equations balance, including the coefficient of two for pyruvate. Reaction direction and intermediate handoffs follow exact source chemistry. Five source enzyme complexes retain native composition without asserting invariant cellular occupancy.

### Catalytic and regulatory evidence

evidence: supported. Targets: MetaCyc:VALSYN-PWY.

AHAS product chromatography and valine inhibition, tagged IlvC NADPH-loss assays and IlvE forward transamination support four qualified catalytic edges and two regulatory edges. Forward IlvE conditions are distinguished from reverse assays.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:VALSYN-PWY.

All four pathway reactions, 16 material roles, three handoffs, four memberships, five source complexes, seven component links and seven native cytosol locations are represented. IlvC also has a broader cytoplasm annotation. Cofactor evidence tiers and seven protein mapping locators are checked. No isolated small-subunit sufficiency, obligatory channeling, or active native K-12 AHAS-II is inferred.

### Unresolved experimental scope

evidence: unknown. Targets: MetaCyc:VALSYN-PWY.

Historical complete sequences remain unresolved; IlvE partial N terminus differs from current P0AB80. IlvD full methods remain inaccessible. Tyagi figure pixels and original files were unavailable; ambiguous Table 4 numbers and proposed atomic mechanisms are not graph claims.

### Native and generated agreement

representation: supported. Targets: MetaCyc:VALSYN-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:VALSYN-PWY and 22 exact native frames; Rhea 142; ChEBI 255; Original pathway/reaction/protein/complex fields; complete four-family Rhea closure; independent ionic formulas and charges. | supports | All four equations balance, including the coefficient of two for pyruvate. Reaction direction and intermediate handoffs follow exact source chemistry. Five source enzyme complexes retain native composition without asserting invariant cellular occupancy. |
| identity | Eight reviewed UniProt entries and exact native BioCyc protein identities; Complete relevant scientific comments, evidence codes, references and features; seven mapping locators. | supports | K-12 ilvG frameshift excludes inferred native AHAS-II catalysis from the isolated IlvM annotation. FAD and other cofactor assertions retain similarity/rule evidence. IlvD iron-sulfur nuclearity conflicts between sources, so only the broader cluster is represented. |
| primary | PMID:3301814; PMID:378964; PMID:15654896; All Barak and Lee/Peng original scans; complete derived Tyagi publisher text and captions, including methods and tables. | supports | AHAS product chromatography and valine inhibition, tagged IlvC NADPH-loss assays and IlvE forward transamination support four qualified catalytic edges and two regulatory edges. Forward IlvE conditions are distinguished from reverse assays. |
| boundaries | The three inspected papers; IlvD, AHAS and IlvC metadata/abstracts; native evidence conflicts; Constructs, historical partial sequence, species, coupled readouts and unavailable original figure pixels/method details. | supports | Historical complete sequences remain unresolved; IlvE partial N terminus differs from current P0AB80. IlvD full methods remain inaccessible. Tyagi figure pixels and original files were unavailable; ambiguous Table 4 numbers and proposed atomic mechanisms are not graph claims. |
| projection | data/pathways/l-valine-biosynthesis.yaml; pages/records/MetaCyc_VALSYN-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 70 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/valine-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- IlvD complete primary assay methods remain inaccessible; its catalytic assignment is source-scoped. Iron-sulfur cluster nuclearity remains unresolved across database annotations; the graph retains a broad cluster identity.
- Historical full construct sequences and some older purification methods remain unresolved. The IlvE paper partial N terminus differs from the modern reference sequence.
- IlvC paper was read through derived publisher text; original files and figure pixels were inaccessible. Proposed atomic mechanisms and ambiguous Table 4 values are not promoted to graph claims.
- Native source complex coefficients and cofactor assignments do not establish invariant cellular occupancy. Material handoffs do not establish substrate channeling.
- No native AHAS-II activity is inferred from Salmonella assays or the isolated K-12 IlvM annotation.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected microbial records were held unchanged during the required full suite. Seven MetaCyc complex identities were added from their independently inspected native frames; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T193835Z-valine-ecoli-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'E. coli valine synthesis: balanced chemistry, native enzyme assemblies and
  qualified primary catalysis'
started_at: '2026-12-10T19:05:26Z'
finished_at: '2026-12-10T19:38:35Z'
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
summary: Four reactions are connected by 70 evidence-bearing edges. Balanced coefficients,
  material handoffs, five native complexes, component relations and cytosol locations
  are explicit. Unsupported native K-12 AHAS-II participation is removed; AHAS-I/III
  inhibition and IlvC/IlvE turnover retain preparation and assay qualifications.
source:
  git_revision: f819fd7b777f646b5fc1087b7942e0ad2588443f
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 9f83c5b114091ede47136d190133c0cd5f108fdf31f7344a87a01d986271401c
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: d963ee557fa1f612f89e262a30c3565d5e47859b61f825fe9aa232d3409f8ea8
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 6f30df17d926362844734e05a68dfdee77181b1296b7ff16fd38a33bf0becf2b
    role: context
  - path: data/pathways/l-valine-biosynthesis.yaml
    sha256: 5f40879abb4410f404badb646baa462887f1074679ff3f56daae2b6ca37409eb
    role: target
  - path: research/causal_graphs/2026-12-10/twelfth-batch-authority-additions.json
    sha256: 1ca79588500c62dcc9f2eba5c6d913faf78303ad0f4e12d3b9e9582e52ff4934
    role: context
  - path: research/causal_graphs/2026-12-10/valine-ecoli-sources.json
    sha256: 8fe2e6017ce8d9495e6bc5e473d561d04bb4c62cfc04c1c3b57a9e88ad2eb92c
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:VALSYN-PWY
  path: data/pathways/l-valine-biosynthesis.yaml
  label: L-valine biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-valine-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:VALSYN-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:VALSYN-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:VALSYN-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:VALSYN-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:VALSYN-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:VALSYN-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 1935.29s (0:32:15) ===========
  target_ids:
  - MetaCyc:VALSYN-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:VALSYN-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:VALSYN-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:VALSYN-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch12/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch12/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 70 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:VALSYN-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:VALSYN-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:VALSYN-PWY and 22 exact native frames; Rhea 142; ChEBI 255
  locator: Original pathway/reaction/protein/complex fields; complete four-family
    Rhea closure; independent ionic formulas and charges.
  summary: All four equations balance, including the coefficient of two for pyruvate.
    Reaction direction and intermediate handoffs follow exact source chemistry. Five
    source enzyme complexes retain native composition without asserting invariant
    cellular occupancy.
  accessed_at: '2026-12-10T19:38:35Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: Eight reviewed UniProt entries and exact native BioCyc protein identities
  locator: Complete relevant scientific comments, evidence codes, references and features;
    seven mapping locators.
  summary: K-12 ilvG frameshift excludes inferred native AHAS-II catalysis from the
    isolated IlvM annotation. FAD and other cofactor assertions retain similarity/rule
    evidence. IlvD iron-sulfur nuclearity conflicts between sources, so only the broader
    cluster is represented.
  accessed_at: '2026-12-10T19:38:35Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:3301814; PMID:378964; PMID:15654896
  locator: All Barak and Lee/Peng original scans; complete derived Tyagi publisher
    text and captions, including methods and tables.
  summary: AHAS product chromatography and valine inhibition, tagged IlvC NADPH-loss
    assays and IlvE forward transamination support four qualified catalytic edges
    and two regulatory edges. Forward IlvE conditions are distinguished from reverse
    assays.
  accessed_at: '2026-12-10T19:38:35Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: The three inspected papers; IlvD, AHAS and IlvC metadata/abstracts; native
    evidence conflicts
  locator: Constructs, historical partial sequence, species, coupled readouts and
    unavailable original figure pixels/method details.
  summary: Historical complete sequences remain unresolved; IlvE partial N terminus
    differs from current P0AB80. IlvD full methods remain inaccessible. Tyagi figure
    pixels and original files were unavailable; ambiguous Table 4 numbers and proposed
    atomic mechanisms are not graph claims.
  accessed_at: '2026-12-10T19:38:35Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-valine-biosynthesis.yaml; pages/records/MetaCyc_VALSYN-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T19:38:35Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 70 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/valine-ecoli-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T19:38:35Z'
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
  summary: K-12 ilvG frameshift excludes inferred native AHAS-II catalysis from the
    isolated IlvM annotation. FAD and other cofactor assertions retain similarity/rule
    evidence. IlvD iron-sulfur nuclearity conflicts between sources, so only the broader
    cluster is represented.
  evidence_ids:
  - identity
  - primary
  dimensions:
  - name: taxon_condition
    value: K-12 reference proteins are distinct from partially purified MF2361/pTCN12
      AHAS-I, purified CB88-432 AHAS-III, tagged BL21(DE3)/pET-C IlvC, and CU406(pGMM101)
      IlvE. Salmonella AHAS-II and spinach dehydratase results are not assigned to
      K-12.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All four equations balance, including the coefficient of two for pyruvate.
      Reaction direction and intermediate handoffs follow exact source chemistry.
      Five source enzyme complexes retain native composition without asserting invariant
      cellular occupancy.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All four pathway reactions, 16 material roles, three handoffs, four memberships,
      five source complexes, seven component links and seven native cytosol locations
      are represented. IlvC also has a broader cytoplasm annotation. Cofactor evidence
      tiers and seven protein mapping locators are checked. No isolated small-subunit
      sufficiency, obligatory channeling, or active native K-12 AHAS-II is inferred.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, annotation evidence, preparation-specific measurements
      and unresolved interpretation are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:VALSYN-PWY
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All four equations balance, including the coefficient of two for pyruvate.
    Reaction direction and intermediate handoffs follow exact source chemistry. Five
    source enzyme complexes retain native composition without asserting invariant
    cellular occupancy.
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: K-12 reference proteins are distinct from partially purified MF2361/pTCN12
      AHAS-I, purified CB88-432 AHAS-III, tagged BL21(DE3)/pET-C IlvC, and CU406(pGMM101)
      IlvE. Salmonella AHAS-II and spinach dehydratase results are not assigned to
      K-12.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All four equations balance, including the coefficient of two for pyruvate.
      Reaction direction and intermediate handoffs follow exact source chemistry.
      Five source enzyme complexes retain native composition without asserting invariant
      cellular occupancy.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All four pathway reactions, 16 material roles, three handoffs, four memberships,
      five source complexes, seven component links and seven native cytosol locations
      are represented. IlvC also has a broader cytoplasm annotation. Cofactor evidence
      tiers and seven protein mapping locators are checked. No isolated small-subunit
      sufficiency, obligatory channeling, or active native K-12 AHAS-II is inferred.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, annotation evidence, preparation-specific measurements
      and unresolved interpretation are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:VALSYN-PWY
- assessment_id: causality
  area: evidence
  topic: Catalytic and regulatory evidence
  outcome: supported
  summary: AHAS product chromatography and valine inhibition, tagged IlvC NADPH-loss
    assays and IlvE forward transamination support four qualified catalytic edges
    and two regulatory edges. Forward IlvE conditions are distinguished from reverse
    assays.
  evidence_ids:
  - primary
  - identity
  dimensions:
  - name: taxon_condition
    value: K-12 reference proteins are distinct from partially purified MF2361/pTCN12
      AHAS-I, purified CB88-432 AHAS-III, tagged BL21(DE3)/pET-C IlvC, and CU406(pGMM101)
      IlvE. Salmonella AHAS-II and spinach dehydratase results are not assigned to
      K-12.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All four equations balance, including the coefficient of two for pyruvate.
      Reaction direction and intermediate handoffs follow exact source chemistry.
      Five source enzyme complexes retain native composition without asserting invariant
      cellular occupancy.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All four pathway reactions, 16 material roles, three handoffs, four memberships,
      five source complexes, seven component links and seven native cytosol locations
      are represented. IlvC also has a broader cytoplasm annotation. Cofactor evidence
      tiers and seven protein mapping locators are checked. No isolated small-subunit
      sufficiency, obligatory channeling, or active native K-12 AHAS-II is inferred.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, annotation evidence, preparation-specific measurements
      and unresolved interpretation are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:VALSYN-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All four pathway reactions, 16 material roles, three handoffs, four memberships,
    five source complexes, seven component links and seven native cytosol locations
    are represented. IlvC also has a broader cytoplasm annotation. Cofactor evidence
    tiers and seven protein mapping locators are checked. No isolated small-subunit
    sufficiency, obligatory channeling, or active native K-12 AHAS-II is inferred.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: K-12 reference proteins are distinct from partially purified MF2361/pTCN12
      AHAS-I, purified CB88-432 AHAS-III, tagged BL21(DE3)/pET-C IlvC, and CU406(pGMM101)
      IlvE. Salmonella AHAS-II and spinach dehydratase results are not assigned to
      K-12.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All four equations balance, including the coefficient of two for pyruvate.
      Reaction direction and intermediate handoffs follow exact source chemistry.
      Five source enzyme complexes retain native composition without asserting invariant
      cellular occupancy.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All four pathway reactions, 16 material roles, three handoffs, four memberships,
      five source complexes, seven component links and seven native cytosol locations
      are represented. IlvC also has a broader cytoplasm annotation. Cofactor evidence
      tiers and seven protein mapping locators are checked. No isolated small-subunit
      sufficiency, obligatory channeling, or active native K-12 AHAS-II is inferred.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, annotation evidence, preparation-specific measurements
      and unresolved interpretation are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:VALSYN-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: Historical complete sequences remain unresolved; IlvE partial N terminus
    differs from current P0AB80. IlvD full methods remain inaccessible. Tyagi figure
    pixels and original files were unavailable; ambiguous Table 4 numbers and proposed
    atomic mechanisms are not graph claims.
  evidence_ids:
  - boundaries
  - primary
  dimensions:
  - name: taxon_condition
    value: K-12 reference proteins are distinct from partially purified MF2361/pTCN12
      AHAS-I, purified CB88-432 AHAS-III, tagged BL21(DE3)/pET-C IlvC, and CU406(pGMM101)
      IlvE. Salmonella AHAS-II and spinach dehydratase results are not assigned to
      K-12.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All four equations balance, including the coefficient of two for pyruvate.
      Reaction direction and intermediate handoffs follow exact source chemistry.
      Five source enzyme complexes retain native composition without asserting invariant
      cellular occupancy.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All four pathway reactions, 16 material roles, three handoffs, four memberships,
      five source complexes, seven component links and seven native cytosol locations
      are represented. IlvC also has a broader cytoplasm annotation. Cofactor evidence
      tiers and seven protein mapping locators are checked. No isolated small-subunit
      sufficiency, obligatory channeling, or active native K-12 AHAS-II is inferred.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, annotation evidence, preparation-specific measurements
      and unresolved interpretation are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:VALSYN-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:VALSYN-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- IlvD complete primary assay methods remain inaccessible; its catalytic assignment
  is source-scoped. Iron-sulfur cluster nuclearity remains unresolved across database
  annotations; the graph retains a broad cluster identity.
- Historical full construct sequences and some older purification methods remain unresolved.
  The IlvE paper partial N terminus differs from the modern reference sequence.
- IlvC paper was read through derived publisher text; original files and figure pixels
  were inaccessible. Proposed atomic mechanisms and ambiguous Table 4 values are not
  promoted to graph claims.
- Native source complex coefficients and cofactor assignments do not establish invariant
  cellular occupancy. Material handoffs do not establish substrate channeling.
- No native AHAS-II activity is inferred from Salmonella assays or the isolated K-12
  IlvM annotation.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected microbial records were held unchanged during the required full suite.
  Seven MetaCyc complex identities were added from their independently inspected native
  frames; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
