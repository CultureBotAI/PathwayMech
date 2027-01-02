# E. coli homoserine synthesis: NADPH branch, exact source proteins and qualified ThrA assays

- Review: 20261210T172556Z-homoserine-ecoli-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T16:50:40Z
- Finished UTC: 2026-12-10T17:25:56Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

All three reactions and 37 edges are traced through balanced chemistry, exact source proteins, two material handoffs and three pathway memberships. Four source-scoped cytosol annotations and two qualified wild-type ThrA assay edges are added. Native NAD(P) breadth, mixed crude-extract activity, reverse HSDH assays, recombinant identity limits and contradictory source fields remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base f91b455b4cad8a5678ae2d976016d26700ca7fdb.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:HOMOSERSYN-PWY | data/pathways/l-homoserine-biosynthesis.yaml | maintained | L-homoserine biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:HOMOSERSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:HOMOSERSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:HOMOSERSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:HOMOSERSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:HOMOSERSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:HOMOSERSYN-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 2101.88s (0:35:01) =========== |
| just lint | passed | True | MetaCyc:HOMOSERSYN-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:HOMOSERSYN-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:HOMOSERSYN-PWY | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch10/kgx | passed | True | MetaCyc:HOMOSERSYN-PWY | All 37 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:HOMOSERSYN-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:HOMOSERSYN-PWY.

Four exact protein mappings and four cytosol annotations are supported. ThrA/MetL catalytic activities use similarity evidence; entry organism is not assay strain. MetaCyc MetL dimer versus UniProt homotetramer remains unresolved, with no fixed cellular assembly asserted.

### Complete material chemistry

graph: supported. Targets: MetaCyc:HOMOSERSYN-PWY.

All three maintained reactions and 15 material roles balance. The native homoserine reaction permits NAD(P), while this graph represents the independently supported NADPH branch. Two shared-material connections do not establish substrate channeling.

### Catalytic and regulatory evidence

evidence: supported. Targets: MetaCyc:HOMOSERSYN-PWY.

Crude-extract assays support all three activity classes without purified isozyme attribution. Recombinant wild-type ThrA directly supports forward kinase catalysis and threonine inhibition; reverse HSDH measurements are not assigned to the forward reaction. The correction changes the selection compound, not enzyme assays.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:HOMOSERSYN-PWY.

All 28 original edge endpoints, three reactions, four protein participants, regulation and exact protein mappings are accounted for. Three memberships, four cytosol annotations and two primary edges extend the core. Native NAD(P) breadth, source assembly disagreement and ancillary reagent or expression regulation are assessed without importing unsupported mechanisms.

### Unresolved experimental scope

evidence: unknown. Targets: MetaCyc:HOMOSERSYN-PWY.

The native purified-protein coding for Chassagnole conflicts with its crude-extract methods; a positive HSDH threonine mode conflicts with its inhibition comment and is not imported. Exact recombinant tag topology and full construct sequence are unresolved. Historical full methods unavailable; no Kotaka atomic or assembly mechanism imported from abstract alone.

### Native and generated agreement

representation: supported. Targets: MetaCyc:HOMOSERSYN-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:HOMOSERSYN-PWY; 17 related native reaction/protein/complex/enzyme-reaction frames; Rhea142; ChEBI255; Original full XML scientific fields, reaction ordering/layout, exact protein links and locations; complete selected Rhea-family closure and independently verified chemical formulae/charges. | supports | All three maintained reactions and 15 material roles balance. The native homoserine reaction permits NAD(P), while this graph represents the independently supported NADPH branch. Two shared-material connections do not establish substrate channeling. |
| identity | UniProtKB:P00561; UniProtKB:P00562; UniProtKB:P08660; UniProtKB:P0A9Q9; Complete reviewed JSON comments/references, exact BioCyc mappings and native monomer UniProt links/CCO-CYTOSOL locations. | supports | Four exact protein mappings and four cytosol annotations are supported. ThrA/MetL catalytic activities use similarity evidence; entry organism is not assay strain. MetaCyc MetL dimer versus UniProt homotetramer remains unresolved, with no fixed cellular assembly asserted. |
| primary | PMID:11368768; PMID:34455479; PMID:34536108; Chassagnole derived main text/table/captions; Isogai complete original JATS, all four main figures, Table 1, original supplement Fig. S1 and original one-page correction. | supports | Crude-extract assays support all three activity classes without purified isozyme attribution. Recombinant wild-type ThrA directly supports forward kinase catalysis and threonine inhibition; reverse HSDH measurements are not assigned to the forward reaction. The correction changes the selection compound, not enzyme assays. |
| boundaries | Native enzyme-reaction annotations; primary assay methods; PMID:2241177 and PMID:16905770 metadata/abstracts; Native evidence-code and regulator fields, source assembly statements, experimental constructs and assay direction. | supports | The native purified-protein coding for Chassagnole conflicts with its crude-extract methods; a positive HSDH threonine mode conflicts with its inhibition comment and is not imported. Exact recombinant tag topology and full construct sequence are unresolved. Historical full methods unavailable; no Kotaka atomic or assembly mechanism imported from abstract alone. |
| projection | data/pathways/l-homoserine-biosynthesis.yaml; pages/records/MetaCyc_HOMOSERSYN-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 37 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/homoserine-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The native homoserine reaction permits NAD(P); this record is the NADPH branch, without claiming NADH absence.
- MetL dimer versus homotetramer source discrepancy is unresolved; no fixed assembly or channeling.
- MetaCyc threonine mode+ for homoserine dehydrogenase conflicts with its inhibition comment and primary data; activation is not imported.
- MetaCyc purified-protein coding for Chassagnole ThrA does not override the inspected crude-extract methods.
- Isogai HSDH activity was successfully measured only in reverse; failed forward detection is not proof of absent forward activity.
- Exact recombinant tag topology and complete construct sequence remain unresolved; mutant effects are not assigned to reference proteins.
- Primary full Kotaka2006 and Angeles1990 methods unavailable. Additional database-only reagent inhibition and gene-expression regulation are outside the bounded core graph.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All three selected microbial records were held unchanged during the required full suite. One PathBank component identity was added from its independently inspected native pathway member; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T172556Z-homoserine-ecoli-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'E. coli homoserine synthesis: NADPH branch, exact source proteins and qualified
  ThrA assays'
started_at: '2026-12-10T16:50:40Z'
finished_at: '2026-12-10T17:25:56Z'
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
summary: All three reactions and 37 edges are traced through balanced chemistry, exact
  source proteins, two material handoffs and three pathway memberships. Four source-scoped
  cytosol annotations and two qualified wild-type ThrA assay edges are added. Native
  NAD(P) breadth, mixed crude-extract activity, reverse HSDH assays, recombinant identity
  limits and contradictory source fields remain explicit.
source:
  git_revision: f91b455b4cad8a5678ae2d976016d26700ca7fdb
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 9f83c5b114091ede47136d190133c0cd5f108fdf31f7344a87a01d986271401c
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: d963ee557fa1f612f89e262a30c3565d5e47859b61f825fe9aa232d3409f8ea8
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: d7aa8a7fab57ab3aafba404070c5b23d99e391ee2e50023876492e8f596025fe
    role: context
  - path: data/pathways/l-homoserine-biosynthesis.yaml
    sha256: 6cd1908acd9ee3aaccd63c25fdb14ddec3adc2750d5b9a61975b97e5c6ec7e32
    role: target
  - path: research/causal_graphs/2026-12-10/homoserine-ecoli-sources.json
    sha256: e093654d7bd29d4dc250901550837e7cca5f5b3c2da10dae01297d0d53f13156
    role: context
  - path: research/causal_graphs/2026-12-10/tenth-batch-authority-additions.json
    sha256: 50a3f0fe8eba05954f7e92f8da35ab2cba29cd02182bd9895b5b02bb33ef3e73
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:HOMOSERSYN-PWY
  path: data/pathways/l-homoserine-biosynthesis.yaml
  label: L-homoserine biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-homoserine-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:HOMOSERSYN-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:HOMOSERSYN-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:HOMOSERSYN-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:HOMOSERSYN-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:HOMOSERSYN-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:HOMOSERSYN-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2101.88s (0:35:01) ===========
  target_ids:
  - MetaCyc:HOMOSERSYN-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:HOMOSERSYN-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:HOMOSERSYN-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:HOMOSERSYN-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch10/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch10/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 37 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:HOMOSERSYN-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:HOMOSERSYN-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:HOMOSERSYN-PWY; 17 related native reaction/protein/complex/enzyme-reaction
    frames; Rhea142; ChEBI255
  locator: Original full XML scientific fields, reaction ordering/layout, exact protein
    links and locations; complete selected Rhea-family closure and independently verified
    chemical formulae/charges.
  summary: All three maintained reactions and 15 material roles balance. The native
    homoserine reaction permits NAD(P), while this graph represents the independently
    supported NADPH branch. Two shared-material connections do not establish substrate
    channeling.
  accessed_at: '2026-12-10T17:25:56Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P00561; UniProtKB:P00562; UniProtKB:P08660; UniProtKB:P0A9Q9
  locator: Complete reviewed JSON comments/references, exact BioCyc mappings and native
    monomer UniProt links/CCO-CYTOSOL locations.
  summary: Four exact protein mappings and four cytosol annotations are supported.
    ThrA/MetL catalytic activities use similarity evidence; entry organism is not
    assay strain. MetaCyc MetL dimer versus UniProt homotetramer remains unresolved,
    with no fixed cellular assembly asserted.
  accessed_at: '2026-12-10T17:25:56Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:11368768; PMID:34455479; PMID:34536108
  locator: Chassagnole derived main text/table/captions; Isogai complete original
    JATS, all four main figures, Table 1, original supplement Fig. S1 and original
    one-page correction.
  summary: Crude-extract assays support all three activity classes without purified
    isozyme attribution. Recombinant wild-type ThrA directly supports forward kinase
    catalysis and threonine inhibition; reverse HSDH measurements are not assigned
    to the forward reaction. The correction changes the selection compound, not enzyme
    assays.
  accessed_at: '2026-12-10T17:25:56Z'
  support: supports
- evidence_id: boundaries
  kind: database
  reference: Native enzyme-reaction annotations; primary assay methods; PMID:2241177
    and PMID:16905770 metadata/abstracts
  locator: Native evidence-code and regulator fields, source assembly statements,
    experimental constructs and assay direction.
  summary: The native purified-protein coding for Chassagnole conflicts with its crude-extract
    methods; a positive HSDH threonine mode conflicts with its inhibition comment
    and is not imported. Exact recombinant tag topology and full construct sequence
    are unresolved. Historical full methods unavailable; no Kotaka atomic or assembly
    mechanism imported from abstract alone.
  accessed_at: '2026-12-10T17:25:56Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-homoserine-biosynthesis.yaml; pages/records/MetaCyc_HOMOSERSYN-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T17:25:56Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 37 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/homoserine-ecoli-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T17:25:56Z'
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
  summary: Four exact protein mappings and four cytosol annotations are supported.
    ThrA/MetL catalytic activities use similarity evidence; entry organism is not
    assay strain. MetaCyc MetL dimer versus UniProt homotetramer remains unresolved,
    with no fixed cellular assembly asserted.
  evidence_ids:
  - identity
  - primary
  dimensions:
  - name: taxon_condition
    value: E. coli reference annotations remain distinct from native K12 Tir8 crude
      extracts and recombinant wild-type thrA cloned from BW38029 and expressed in
      BL21(DE3). Mutant stress phenotypes are not assigned to the reference protein.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All three maintained reactions and 15 material roles balance. The native
      homoserine reaction permits NAD(P), while this graph represents the independently
      supported NADPH branch. Two shared-material connections do not establish substrate
      channeling.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 28 original edge endpoints, three reactions, four protein participants,
      regulation and exact protein mappings are accounted for. Three memberships,
      four cytosol annotations and two primary edges extend the core. Native NAD(P)
      breadth, source assembly disagreement and ancillary reagent or expression regulation
      are assessed without importing unsupported mechanisms.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, exact reference annotations, primary preparation-specific
      measurements and unresolved physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:HOMOSERSYN-PWY
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All three maintained reactions and 15 material roles balance. The native
    homoserine reaction permits NAD(P), while this graph represents the independently
    supported NADPH branch. Two shared-material connections do not establish substrate
    channeling.
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: E. coli reference annotations remain distinct from native K12 Tir8 crude
      extracts and recombinant wild-type thrA cloned from BW38029 and expressed in
      BL21(DE3). Mutant stress phenotypes are not assigned to the reference protein.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All three maintained reactions and 15 material roles balance. The native
      homoserine reaction permits NAD(P), while this graph represents the independently
      supported NADPH branch. Two shared-material connections do not establish substrate
      channeling.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 28 original edge endpoints, three reactions, four protein participants,
      regulation and exact protein mappings are accounted for. Three memberships,
      four cytosol annotations and two primary edges extend the core. Native NAD(P)
      breadth, source assembly disagreement and ancillary reagent or expression regulation
      are assessed without importing unsupported mechanisms.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, exact reference annotations, primary preparation-specific
      measurements and unresolved physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:HOMOSERSYN-PWY
- assessment_id: causality
  area: evidence
  topic: Catalytic and regulatory evidence
  outcome: supported
  summary: Crude-extract assays support all three activity classes without purified
    isozyme attribution. Recombinant wild-type ThrA directly supports forward kinase
    catalysis and threonine inhibition; reverse HSDH measurements are not assigned
    to the forward reaction. The correction changes the selection compound, not enzyme
    assays.
  evidence_ids:
  - primary
  - identity
  dimensions:
  - name: taxon_condition
    value: E. coli reference annotations remain distinct from native K12 Tir8 crude
      extracts and recombinant wild-type thrA cloned from BW38029 and expressed in
      BL21(DE3). Mutant stress phenotypes are not assigned to the reference protein.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All three maintained reactions and 15 material roles balance. The native
      homoserine reaction permits NAD(P), while this graph represents the independently
      supported NADPH branch. Two shared-material connections do not establish substrate
      channeling.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 28 original edge endpoints, three reactions, four protein participants,
      regulation and exact protein mappings are accounted for. Three memberships,
      four cytosol annotations and two primary edges extend the core. Native NAD(P)
      breadth, source assembly disagreement and ancillary reagent or expression regulation
      are assessed without importing unsupported mechanisms.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, exact reference annotations, primary preparation-specific
      measurements and unresolved physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:HOMOSERSYN-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All 28 original edge endpoints, three reactions, four protein participants,
    regulation and exact protein mappings are accounted for. Three memberships, four
    cytosol annotations and two primary edges extend the core. Native NAD(P) breadth,
    source assembly disagreement and ancillary reagent or expression regulation are
    assessed without importing unsupported mechanisms.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: E. coli reference annotations remain distinct from native K12 Tir8 crude
      extracts and recombinant wild-type thrA cloned from BW38029 and expressed in
      BL21(DE3). Mutant stress phenotypes are not assigned to the reference protein.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All three maintained reactions and 15 material roles balance. The native
      homoserine reaction permits NAD(P), while this graph represents the independently
      supported NADPH branch. Two shared-material connections do not establish substrate
      channeling.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 28 original edge endpoints, three reactions, four protein participants,
      regulation and exact protein mappings are accounted for. Three memberships,
      four cytosol annotations and two primary edges extend the core. Native NAD(P)
      breadth, source assembly disagreement and ancillary reagent or expression regulation
      are assessed without importing unsupported mechanisms.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, exact reference annotations, primary preparation-specific
      measurements and unresolved physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:HOMOSERSYN-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: The native purified-protein coding for Chassagnole conflicts with its crude-extract
    methods; a positive HSDH threonine mode conflicts with its inhibition comment
    and is not imported. Exact recombinant tag topology and full construct sequence
    are unresolved. Historical full methods unavailable; no Kotaka atomic or assembly
    mechanism imported from abstract alone.
  evidence_ids:
  - boundaries
  - primary
  dimensions:
  - name: taxon_condition
    value: E. coli reference annotations remain distinct from native K12 Tir8 crude
      extracts and recombinant wild-type thrA cloned from BW38029 and expressed in
      BL21(DE3). Mutant stress phenotypes are not assigned to the reference protein.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All three maintained reactions and 15 material roles balance. The native
      homoserine reaction permits NAD(P), while this graph represents the independently
      supported NADPH branch. Two shared-material connections do not establish substrate
      channeling.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 28 original edge endpoints, three reactions, four protein participants,
      regulation and exact protein mappings are accounted for. Three memberships,
      four cytosol annotations and two primary edges extend the core. Native NAD(P)
      breadth, source assembly disagreement and ancillary reagent or expression regulation
      are assessed without importing unsupported mechanisms.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, exact reference annotations, primary preparation-specific
      measurements and unresolved physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:HOMOSERSYN-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:HOMOSERSYN-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The native homoserine reaction permits NAD(P); this record is the NADPH branch,
  without claiming NADH absence.
- MetL dimer versus homotetramer source discrepancy is unresolved; no fixed assembly
  or channeling.
- MetaCyc threonine mode+ for homoserine dehydrogenase conflicts with its inhibition
  comment and primary data; activation is not imported.
- MetaCyc purified-protein coding for Chassagnole ThrA does not override the inspected
  crude-extract methods.
- Isogai HSDH activity was successfully measured only in reverse; failed forward detection
  is not proof of absent forward activity.
- Exact recombinant tag topology and complete construct sequence remain unresolved;
  mutant effects are not assigned to reference proteins.
- Primary full Kotaka2006 and Angeles1990 methods unavailable. Additional database-only
  reagent inhibition and gene-expression regulation are outside the bounded core graph.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All three selected microbial records were held unchanged during the required full
  suite. One PathBank component identity was added from its independently inspected
  native pathway member; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
