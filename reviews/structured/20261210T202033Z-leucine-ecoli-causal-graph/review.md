# E. coli leucine synthesis: overall chemistry, enzyme assemblies and qualified primary evidence

- Review: 20261210T202033Z-leucine-ecoli-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T19:49:04Z
- Finished UTC: 2026-12-10T20:20:33Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Eight reactions are connected by 85 evidence-bearing edges. Overall LeuCD isomerization and LeuB oxidative decarboxylation remain distinct from their chemical components. Four native complexes, component links, material handoffs and cytosol locations are explicit. TyrB alternative capacity and qualified LeuA, LeuB, LeuCD and IlvE observations retain their actual source and assay limits.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7a701c50ab2d1bf33cfa2df0126d548292797271.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:LEUSYN-PWY | data/pathways/l-leucine-biosynthesis.yaml | maintained | L-leucine biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:LEUSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:LEUSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:LEUSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:LEUSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:LEUSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:LEUSYN-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 1868.93s (0:31:08) =========== |
| just lint | passed | True | MetaCyc:LEUSYN-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:LEUSYN-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:LEUSYN-PWY | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch13/kgx | passed | True | MetaCyc:LEUSYN-PWY | All 85 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:LEUSYN-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:LEUSYN-PWY.

LeuCD, LeuB, IlvE and TyrB source assemblies are explicit. LeuCD 1:1 composition remains source-inferred, not measured in the inspected E. coli paper. LeuB magnesium/manganese are alternatives. TyrB leucine assignment comes from its native enzymatic activity, not a nonexistent UniProt leucine reaction annotation.

### Complete material chemistry

graph: supported. Targets: MetaCyc:LEUSYN-PWY.

All eight equations balance. RHEA:16295+10678 sum exactly to 32289; 10893+25079 sum to 32272. Native RXN-13163 sides support the overall isomerase despite its hydration-only Rhea cross-reference. The chemical sum does not assign isolated intermediate reactions to complete enzyme assemblies.

### Catalytic and regulatory evidence

evidence: supported. Targets: MetaCyc:LEUSYN-PWY.

LeuA extract activity and leucine inhibition, LeuB mutant loss of activity, LeuCD complementation and extract assays, and IlvE forward transamination support three qualified functional/catalytic edges plus one IlvE catalytic edge and one regulation edge. Purified turnover, mutant functional assignments and source annotations retain separate scope.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:LEUSYN-PWY.

All six issued reactions plus two independently balanced overall equations, 32 material roles, five handoffs, eight pathway memberships, four component memberships, four enzyme complexes, five assembly links and six cytosol locations are represented. TyrB leucine capacity is source-scoped. The incorrect single-component Rhea cross-reference on native RXN-13163 is not propagated as the overall reaction. LeuA inferred homodimer is not instantiated without an exact source node.

### Unresolved experimental scope

evidence: unknown. Targets: MetaCyc:LEUSYN-PWY.

LeuA product identity was not independently established in the cited extract assay; LeuCD assay used dimethylcitraconate and earlier full methods. IlvE partial N terminus differs from the current reference and full forward buffer details refer elsewhere. LeuB and TyrB background full methods remain unavailable; no atomic mechanism or channeling is inferred.

### Native and generated agreement

representation: supported. Targets: MetaCyc:LEUSYN-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:LEUSYN-PWY and exact native frames; Rhea 142; ChEBI 255; Native pathway/reaction material roles; eight-family closure; independent chemical formulas, charges and exact component cancellation. | supports | All eight equations balance. RHEA:16295+10678 sum exactly to 32289; 10893+25079 sum to 32272. Native RXN-13163 sides support the overall isomerase despite its hydration-only Rhea cross-reference. The chemical sum does not assign isolated intermediate reactions to complete enzyme assemblies. |
| identity | Six reviewed UniProt entries and exact MetaCyc proteins/complexes; Native component coefficients, cytosol locations, cofactor evidence, reciprocal protein mappings and exact original name sources. | supports | LeuCD, LeuB, IlvE and TyrB source assemblies are explicit. LeuCD 1:1 composition remains source-inferred, not measured in the inspected E. coli paper. LeuB magnesium/manganese are alternatives. TyrB leucine assignment comes from its native enzymatic activity, not a nonexistent UniProt leucine reaction annotation. |
| primary | PMID:4829932; PMID:4570778; PMID:4587614; PMID:378964; All Stieglitz, Somers, Yang and Lee/Peng original scans, including methods, tables and figures. | supports | LeuA extract activity and leucine inhibition, LeuB mutant loss of activity, LeuCD complementation and extract assays, and IlvE forward transamination support three qualified functional/catalytic edges plus one IlvE catalytic edge and one regulation edge. Purified turnover, mutant functional assignments and source annotations retain separate scope. |
| boundaries | The four inspected primary papers; native evidence and inaccessible background papers; Actual strains, referenced assay recipes, unresolved sequences, substrate readouts and inferred assemblies. | supports | LeuA product identity was not independently established in the cited extract assay; LeuCD assay used dimethylcitraconate and earlier full methods. IlvE partial N terminus differs from the current reference and full forward buffer details refer elsewhere. LeuB and TyrB background full methods remain unavailable; no atomic mechanism or channeling is inferred. |
| projection | data/pathways/l-leucine-biosynthesis.yaml; pages/records/MetaCyc_LEUSYN-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 85 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/leucine-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- MetaCyc RXN-13163 has an incorrect single-step Rhea cross-reference; its material sides and independently verified overall equation take precedence.
- LeuC/LeuD 1:1 assembly is inferred in the source, not a measured native E. coli stoichiometry. LeuA inferred homodimer is not instantiated without an exact source complex node.
- Historical assay sequences and modern-reference correspondence remain unresolved; E. coli B, B/r and K-12 preparations remain distinct.
- Stieglitz assays did not independently establish products; Yang used dimethylcitraconate and referenced full assay details. Somers supports mutant functional assignments, not purified kinetics.
- IlvE partial N terminus differs from current P0AB80; full forward buffer methods are referenced rather than inspected.
- Wallon LeuB and Carlsen complementation full methods were inaccessible; their abstracts and database annotations are not promoted to complete primary assays. TyrB leucine assignment remains source-scoped.
- Original 1960s Salmonella/Neurospora papers are historical context, not E. coli primary support. No atomic mechanism, channeling or invariant physiological complex occupancy is asserted.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected microbial records were held unchanged during the required full suite. Six MetaCyc complex identities were added from independently inspected native XML names or canonical HTML titles; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T202033Z-leucine-ecoli-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'E. coli leucine synthesis: overall chemistry, enzyme assemblies and qualified
  primary evidence'
started_at: '2026-12-10T19:49:04Z'
finished_at: '2026-12-10T20:20:33Z'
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
summary: Eight reactions are connected by 85 evidence-bearing edges. Overall LeuCD
  isomerization and LeuB oxidative decarboxylation remain distinct from their chemical
  components. Four native complexes, component links, material handoffs and cytosol
  locations are explicit. TyrB alternative capacity and qualified LeuA, LeuB, LeuCD
  and IlvE observations retain their actual source and assay limits.
source:
  git_revision: 7a701c50ab2d1bf33cfa2df0126d548292797271
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 9f83c5b114091ede47136d190133c0cd5f108fdf31f7344a87a01d986271401c
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: d963ee557fa1f612f89e262a30c3565d5e47859b61f825fe9aa232d3409f8ea8
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 201a0e7dc621f874ddd93600a3b0f3a2229ceb0aebfa4b4e77913e5f31d666a1
    role: context
  - path: data/pathways/l-leucine-biosynthesis.yaml
    sha256: d9f02a98511b0be21a8c8f51d6c9ced74a52d9dcc638f3427457e450d15b5456
    role: target
  - path: research/causal_graphs/2026-12-10/leucine-ecoli-sources.json
    sha256: 3540561f5bf9825b841f982d73c11a84d49c474bce427aa0892d02785bb69a3a
    role: context
  - path: research/causal_graphs/2026-12-10/thirteenth-batch-authority-additions.json
    sha256: 2de594119bf58f5a43826570d5d67e59eea933c9d56c9404c7c440afec28a94e
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:LEUSYN-PWY
  path: data/pathways/l-leucine-biosynthesis.yaml
  label: L-leucine biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-leucine-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:LEUSYN-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:LEUSYN-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:LEUSYN-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:LEUSYN-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:LEUSYN-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:LEUSYN-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 1868.93s (0:31:08) ===========
  target_ids:
  - MetaCyc:LEUSYN-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:LEUSYN-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:LEUSYN-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:LEUSYN-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch13/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch13/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 85 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:LEUSYN-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:LEUSYN-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:LEUSYN-PWY and exact native frames; Rhea 142; ChEBI 255
  locator: Native pathway/reaction material roles; eight-family closure; independent
    chemical formulas, charges and exact component cancellation.
  summary: All eight equations balance. RHEA:16295+10678 sum exactly to 32289; 10893+25079
    sum to 32272. Native RXN-13163 sides support the overall isomerase despite its
    hydration-only Rhea cross-reference. The chemical sum does not assign isolated
    intermediate reactions to complete enzyme assemblies.
  accessed_at: '2026-12-10T20:20:33Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: Six reviewed UniProt entries and exact MetaCyc proteins/complexes
  locator: Native component coefficients, cytosol locations, cofactor evidence, reciprocal
    protein mappings and exact original name sources.
  summary: LeuCD, LeuB, IlvE and TyrB source assemblies are explicit. LeuCD 1:1 composition
    remains source-inferred, not measured in the inspected E. coli paper. LeuB magnesium/manganese
    are alternatives. TyrB leucine assignment comes from its native enzymatic activity,
    not a nonexistent UniProt leucine reaction annotation.
  accessed_at: '2026-12-10T20:20:33Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:4829932; PMID:4570778; PMID:4587614; PMID:378964
  locator: All Stieglitz, Somers, Yang and Lee/Peng original scans, including methods,
    tables and figures.
  summary: LeuA extract activity and leucine inhibition, LeuB mutant loss of activity,
    LeuCD complementation and extract assays, and IlvE forward transamination support
    three qualified functional/catalytic edges plus one IlvE catalytic edge and one
    regulation edge. Purified turnover, mutant functional assignments and source annotations
    retain separate scope.
  accessed_at: '2026-12-10T20:20:33Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: The four inspected primary papers; native evidence and inaccessible background
    papers
  locator: Actual strains, referenced assay recipes, unresolved sequences, substrate
    readouts and inferred assemblies.
  summary: LeuA product identity was not independently established in the cited extract
    assay; LeuCD assay used dimethylcitraconate and earlier full methods. IlvE partial
    N terminus differs from the current reference and full forward buffer details
    refer elsewhere. LeuB and TyrB background full methods remain unavailable; no
    atomic mechanism or channeling is inferred.
  accessed_at: '2026-12-10T20:20:33Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-leucine-biosynthesis.yaml; pages/records/MetaCyc_LEUSYN-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T20:20:33Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 85 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/leucine-ecoli-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T20:20:33Z'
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
  summary: LeuCD, LeuB, IlvE and TyrB source assemblies are explicit. LeuCD 1:1 composition
    remains source-inferred, not measured in the inspected E. coli paper. LeuB magnesium/manganese
    are alternatives. TyrB leucine assignment comes from its native enzymatic activity,
    not a nonexistent UniProt leucine reaction annotation.
  evidence_ids:
  - identity
  - primary
  dimensions:
  - name: taxon_condition
    value: K-12 reference entries remain distinct from E. coli B synthase extract,
      AB264-derived K-12 auxotrophs, B/r complementation strains and CU406(pGMM101)
      IlvE. Cross-species Salmonella complementation does not establish native E.
      coli complex stoichiometry; historical full protein sequences remain unresolved.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All eight equations balance. RHEA:16295+10678 sum exactly to 32289; 10893+25079
      sum to 32272. Native RXN-13163 sides support the overall isomerase despite its
      hydration-only Rhea cross-reference. The chemical sum does not assign isolated
      intermediate reactions to complete enzyme assemblies.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All six issued reactions plus two independently balanced overall equations,
      32 material roles, five handoffs, eight pathway memberships, four component
      memberships, four enzyme complexes, five assembly links and six cytosol locations
      are represented. TyrB leucine capacity is source-scoped. The incorrect single-component
      Rhea cross-reference on native RXN-13163 is not propagated as the overall reaction.
      LeuA inferred homodimer is not instantiated without an exact source node.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, preparation-specific experiments
      and unresolved interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:LEUSYN-PWY
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All eight equations balance. RHEA:16295+10678 sum exactly to 32289; 10893+25079
    sum to 32272. Native RXN-13163 sides support the overall isomerase despite its
    hydration-only Rhea cross-reference. The chemical sum does not assign isolated
    intermediate reactions to complete enzyme assemblies.
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: K-12 reference entries remain distinct from E. coli B synthase extract,
      AB264-derived K-12 auxotrophs, B/r complementation strains and CU406(pGMM101)
      IlvE. Cross-species Salmonella complementation does not establish native E.
      coli complex stoichiometry; historical full protein sequences remain unresolved.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All eight equations balance. RHEA:16295+10678 sum exactly to 32289; 10893+25079
      sum to 32272. Native RXN-13163 sides support the overall isomerase despite its
      hydration-only Rhea cross-reference. The chemical sum does not assign isolated
      intermediate reactions to complete enzyme assemblies.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All six issued reactions plus two independently balanced overall equations,
      32 material roles, five handoffs, eight pathway memberships, four component
      memberships, four enzyme complexes, five assembly links and six cytosol locations
      are represented. TyrB leucine capacity is source-scoped. The incorrect single-component
      Rhea cross-reference on native RXN-13163 is not propagated as the overall reaction.
      LeuA inferred homodimer is not instantiated without an exact source node.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, preparation-specific experiments
      and unresolved interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:LEUSYN-PWY
- assessment_id: causality
  area: evidence
  topic: Catalytic and regulatory evidence
  outcome: supported
  summary: LeuA extract activity and leucine inhibition, LeuB mutant loss of activity,
    LeuCD complementation and extract assays, and IlvE forward transamination support
    three qualified functional/catalytic edges plus one IlvE catalytic edge and one
    regulation edge. Purified turnover, mutant functional assignments and source annotations
    retain separate scope.
  evidence_ids:
  - primary
  - identity
  dimensions:
  - name: taxon_condition
    value: K-12 reference entries remain distinct from E. coli B synthase extract,
      AB264-derived K-12 auxotrophs, B/r complementation strains and CU406(pGMM101)
      IlvE. Cross-species Salmonella complementation does not establish native E.
      coli complex stoichiometry; historical full protein sequences remain unresolved.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All eight equations balance. RHEA:16295+10678 sum exactly to 32289; 10893+25079
      sum to 32272. Native RXN-13163 sides support the overall isomerase despite its
      hydration-only Rhea cross-reference. The chemical sum does not assign isolated
      intermediate reactions to complete enzyme assemblies.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All six issued reactions plus two independently balanced overall equations,
      32 material roles, five handoffs, eight pathway memberships, four component
      memberships, four enzyme complexes, five assembly links and six cytosol locations
      are represented. TyrB leucine capacity is source-scoped. The incorrect single-component
      Rhea cross-reference on native RXN-13163 is not propagated as the overall reaction.
      LeuA inferred homodimer is not instantiated without an exact source node.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, preparation-specific experiments
      and unresolved interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:LEUSYN-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All six issued reactions plus two independently balanced overall equations,
    32 material roles, five handoffs, eight pathway memberships, four component memberships,
    four enzyme complexes, five assembly links and six cytosol locations are represented.
    TyrB leucine capacity is source-scoped. The incorrect single-component Rhea cross-reference
    on native RXN-13163 is not propagated as the overall reaction. LeuA inferred homodimer
    is not instantiated without an exact source node.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: K-12 reference entries remain distinct from E. coli B synthase extract,
      AB264-derived K-12 auxotrophs, B/r complementation strains and CU406(pGMM101)
      IlvE. Cross-species Salmonella complementation does not establish native E.
      coli complex stoichiometry; historical full protein sequences remain unresolved.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All eight equations balance. RHEA:16295+10678 sum exactly to 32289; 10893+25079
      sum to 32272. Native RXN-13163 sides support the overall isomerase despite its
      hydration-only Rhea cross-reference. The chemical sum does not assign isolated
      intermediate reactions to complete enzyme assemblies.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All six issued reactions plus two independently balanced overall equations,
      32 material roles, five handoffs, eight pathway memberships, four component
      memberships, four enzyme complexes, five assembly links and six cytosol locations
      are represented. TyrB leucine capacity is source-scoped. The incorrect single-component
      Rhea cross-reference on native RXN-13163 is not propagated as the overall reaction.
      LeuA inferred homodimer is not instantiated without an exact source node.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, preparation-specific experiments
      and unresolved interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:LEUSYN-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: LeuA product identity was not independently established in the cited extract
    assay; LeuCD assay used dimethylcitraconate and earlier full methods. IlvE partial
    N terminus differs from the current reference and full forward buffer details
    refer elsewhere. LeuB and TyrB background full methods remain unavailable; no
    atomic mechanism or channeling is inferred.
  evidence_ids:
  - boundaries
  - primary
  dimensions:
  - name: taxon_condition
    value: K-12 reference entries remain distinct from E. coli B synthase extract,
      AB264-derived K-12 auxotrophs, B/r complementation strains and CU406(pGMM101)
      IlvE. Cross-species Salmonella complementation does not establish native E.
      coli complex stoichiometry; historical full protein sequences remain unresolved.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All eight equations balance. RHEA:16295+10678 sum exactly to 32289; 10893+25079
      sum to 32272. Native RXN-13163 sides support the overall isomerase despite its
      hydration-only Rhea cross-reference. The chemical sum does not assign isolated
      intermediate reactions to complete enzyme assemblies.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All six issued reactions plus two independently balanced overall equations,
      32 material roles, five handoffs, eight pathway memberships, four component
      memberships, four enzyme complexes, five assembly links and six cytosol locations
      are represented. TyrB leucine capacity is source-scoped. The incorrect single-component
      Rhea cross-reference on native RXN-13163 is not propagated as the overall reaction.
      LeuA inferred homodimer is not instantiated without an exact source node.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, preparation-specific experiments
      and unresolved interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:LEUSYN-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:LEUSYN-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- MetaCyc RXN-13163 has an incorrect single-step Rhea cross-reference; its material
  sides and independently verified overall equation take precedence.
- LeuC/LeuD 1:1 assembly is inferred in the source, not a measured native E. coli
  stoichiometry. LeuA inferred homodimer is not instantiated without an exact source
  complex node.
- Historical assay sequences and modern-reference correspondence remain unresolved;
  E. coli B, B/r and K-12 preparations remain distinct.
- Stieglitz assays did not independently establish products; Yang used dimethylcitraconate
  and referenced full assay details. Somers supports mutant functional assignments,
  not purified kinetics.
- IlvE partial N terminus differs from current P0AB80; full forward buffer methods
  are referenced rather than inspected.
- Wallon LeuB and Carlsen complementation full methods were inaccessible; their abstracts
  and database annotations are not promoted to complete primary assays. TyrB leucine
  assignment remains source-scoped.
- Original 1960s Salmonella/Neurospora papers are historical context, not E. coli
  primary support. No atomic mechanism, channeling or invariant physiological complex
  occupancy is asserted.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected microbial records were held unchanged during the required full suite.
  Six MetaCyc complex identities were added from independently inspected native XML
  names or canonical HTML titles; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
