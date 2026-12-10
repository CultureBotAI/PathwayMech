# Scientific self-review of bacterial phosphopantothenate synthesis causal graph

- Review: 20261210T211000Z-panto-ecoli-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T20:39:15Z
- Finished UTC: 2026-12-10T21:10:00Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The bacterial pathway now has four balanced reactions, explicit material handoffs, native PanB/PanC/CoaA assemblies and qualified primary catalytic and feedback evidence. Alternative IlvC reduction is represented as measured capacity, with historical sequence, strain and annotation disagreements preserved.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base c970f2ab52604c2cac55e074ac8592ddf9a8f3c0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PANTO-PWY | data/pathways/phosphopantothenate-biosynthesis-i.yaml | maintained | phosphopantothenate biosynthesis I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PANTO-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PANTO-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PANTO-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PANTO-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PANTO-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PANTO-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 1834.06s (0:30:34) =========== |
| just lint | passed | True | MetaCyc:PANTO-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:PANTO-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PANTO-PWY | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch14/kgx | passed | True | MetaCyc:PANTO-PWY | All 68 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PANTO-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PANTO-PWY.

PanB 10-mer, PanC 2-mer and CoaA 2-mer follow exact native component coefficients and independently verified activity names. PanE remains monomeric. IlvC has an exact source mapping and function-based ketopantoate reduction annotation, without inventing a missing UniProt catalytic reaction cross-reference.

### Complete material chemistry

graph: supported. Targets: MetaCyc:PANTO-PWY.

Four equations balance with22 material roles. RHEA:16235 retains right_to_left source orientation for ketopantoate reduction. Native folate classes can include polyglutamates while the selected Rhea equation specifies monoglutamate chemistry. Three material handoffs and four memberships are explicit.

### Catalytic and regulatory evidence

evidence: supported. Targets: MetaCyc:PANTO-PWY.

PanB isotope and product assays support catalysis, magnesium dependence and preparation-specific feedback. PanE NADPH consumption, PanC isotope incorporation, CoaA radiochemical phosphorylation and IlvC alternative NADPH reduction support separate qualified edges. CoA inhibition of purified CoaA preserves Ki versus binding Kd distinctions.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:PANTO-PWY.

All four issued reactions,22 balanced material roles,three handoffs, four memberships, three complexes, three component edges and five cytosol annotations are represented. Ten primary edges distinguish five catalytic capacities,PanB magnesium and three feedback observations,andCoaA inhibition. No channeling or universal cellular feedback threshold is inferred.

### Unresolved experimental scope

evidence: unknown. Targets: MetaCyc:PANTO-PWY.

Native PanB N-terminal Met-Tyr differs from current P31057; CoaA preparations include N-terminal forms differing eight residues. Miyatake used E. coli B IFO13168, not K12; original thiol inhibition contradicts the current annotation, and potassium Km is mislabeled manganese there. These erroneous annotation claims are not imported. IlvC native flux and independent product stereochemistry remain unresolved.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PANTO-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PANTO-PWY and exact original pathway, reaction, monomer, complex and activity frames; Rhea 142; ChEBI 255; Exact native reaction/fact fields, independent ionic formulas and charge balance. | supports | Four equations balance with22 material roles. RHEA:16235 retains right_to_left source orientation for ketopantoate reduction. Native folate classes can include polyglutamates while the selected Rhea equation specifies monoglutamate chemistry. Three material handoffs and four memberships are explicit. |
| identity | UniProtKB:P31057, P0A9J4, P31663, P0A6I3, P05793; exact MetaCyc assemblies and protein links; Exact source identifiers, versions, component coefficients, reciprocal mappings and preparation qualifiers. | supports | PanB 10-mer, PanC 2-mer and CoaA 2-mer follow exact native component coefficients and independently verified activity names. PanE remains monomeric. IlvC has an exact source mapping and function-based ketopantoate reduction annotation, without inventing a missing UniProt catalytic reaction cross-reference. |
| primary | PMID:776976; PMID:6463; PMID:17229734; PMID:357689; PMID:7929447; PMID:15654896; Teller1976,Powers1976,Ciulli2007,Song1994,Tyagi2005 original derived Methods/Results; all 11 Miyatake 1978 PDF pages visually inspected. | supports | PanB isotope and product assays support catalysis, magnesium dependence and preparation-specific feedback. PanE NADPH consumption, PanC isotope incorporation, CoaA radiochemical phosphorylation and IlvC alternative NADPH reduction support separate qualified edges. CoA inhibition of purified CoaA preserves Ki versus binding Kd distinctions. |
| boundaries | PMID:776976; PMID:6463; PMID:17229734; PMID:357689; PMID:7929447; PMID:15654896; original source annotations; Actual constructs, assay conditions, original conflicting statements and evidence-access limits. | supports | Native PanB N-terminal Met-Tyr differs from current P31057; CoaA preparations include N-terminal forms differing eight residues. Miyatake used E. coli B IFO13168, not K12; original thiol inhibition contradicts the current annotation, and potassium Km is mislabeled manganese there. These erroneous annotation claims are not imported. IlvC native flux and independent product stereochemistry remain unresolved. |
| projection | data/pathways/phosphopantothenate-biosynthesis-i.yaml; pages/records/MetaCyc_PANTO-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 68 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/panto-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Source-oriented right_to_left for RHEA16235 is preserved. Generic native folate classes differ from the selected monoglutamate equation.
- Historical PanB N terminus differs from current reference; CoaA WT preparations include N-terminal isoforms. Complete historical sequences remain unresolved.
- Miyatake1978 assayed E.coliB, not K12. Its original Table6 contradicts UniProt thiol activation and its Km for potassium is mislabeled manganese in the annotation. Those erroneous activation/kinetic assertions are not imported.
- Ciulli PanE host and full purification refer to earlier work. Crystal packing and proposed atomic steps are not native assembly/causal substeps.
- IlvC alternate capacity is measured in vitro; native contribution and product stereochemistry are not independently established by that NADPH assay.
- Historical feedback thresholds are preparation-specific; no obligatory channeling, invariant cellular occupancy or measured full molecular mechanism is asserted.
- Several original publication PDFs were inaccessible; traceable extracted original text is explicitly distinguished from original page pixels.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All three selected microbial records were held unchanged during the required full suite. Five MetaCyc complex identities were added from independently inspected native XML names and exact enzymatic activity backlinks; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T211000Z-panto-ecoli-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of bacterial phosphopantothenate synthesis causal graph
started_at: '2026-12-10T20:39:15Z'
finished_at: '2026-12-10T21:10:00Z'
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
summary: The bacterial pathway now has four balanced reactions, explicit material
  handoffs, native PanB/PanC/CoaA assemblies and qualified primary catalytic and feedback
  evidence. Alternative IlvC reduction is represented as measured capacity, with historical
  sequence, strain and annotation disagreements preserved.
source:
  git_revision: c970f2ab52604c2cac55e074ac8592ddf9a8f3c0
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 9f83c5b114091ede47136d190133c0cd5f108fdf31f7344a87a01d986271401c
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: d963ee557fa1f612f89e262a30c3565d5e47859b61f825fe9aa232d3409f8ea8
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 33db7116094e9f21a527bc4d79c70325379ee5fdce21a5caf4ed79a4899a495a
    role: context
  - path: data/pathways/phosphopantothenate-biosynthesis-i.yaml
    sha256: deed7e368cfb043eb1a0a19537cd1659750300e6f49f1b265ef8af6bde2a9d1b
    role: target
  - path: research/causal_graphs/2026-12-10/fourteenth-batch-authority-additions.json
    sha256: d6bc39e4a6ce053ed9ea7787f6188784cda787a16d656a1b2ce7fa1a9a6fa200
    role: context
  - path: research/causal_graphs/2026-12-10/panto-ecoli-sources.json
    sha256: caeed8fd4ad496c21945c66168462eac12894ad40e45e6309d1035d12a85545d
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PANTO-PWY
  path: data/pathways/phosphopantothenate-biosynthesis-i.yaml
  label: phosphopantothenate biosynthesis I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/phosphopantothenate-biosynthesis-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PANTO-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PANTO-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PANTO-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PANTO-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PANTO-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PANTO-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 1834.06s (0:30:34) ===========
  target_ids:
  - MetaCyc:PANTO-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PANTO-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PANTO-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:PANTO-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch14/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch14/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 68 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PANTO-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PANTO-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PANTO-PWY and exact original pathway, reaction, monomer, complex
    and activity frames; Rhea 142; ChEBI 255
  locator: Exact native reaction/fact fields, independent ionic formulas and charge
    balance.
  summary: Four equations balance with22 material roles. RHEA:16235 retains right_to_left
    source orientation for ketopantoate reduction. Native folate classes can include
    polyglutamates while the selected Rhea equation specifies monoglutamate chemistry.
    Three material handoffs and four memberships are explicit.
  accessed_at: '2026-12-10T21:10:00Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P31057, P0A9J4, P31663, P0A6I3, P05793; exact MetaCyc assemblies
    and protein links
  locator: Exact source identifiers, versions, component coefficients, reciprocal
    mappings and preparation qualifiers.
  summary: PanB 10-mer, PanC 2-mer and CoaA 2-mer follow exact native component coefficients
    and independently verified activity names. PanE remains monomeric. IlvC has an
    exact source mapping and function-based ketopantoate reduction annotation, without
    inventing a missing UniProt catalytic reaction cross-reference.
  accessed_at: '2026-12-10T21:10:00Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:776976; PMID:6463; PMID:17229734; PMID:357689; PMID:7929447; PMID:15654896
  locator: Teller1976,Powers1976,Ciulli2007,Song1994,Tyagi2005 original derived Methods/Results;
    all 11 Miyatake 1978 PDF pages visually inspected.
  summary: PanB isotope and product assays support catalysis, magnesium dependence
    and preparation-specific feedback. PanE NADPH consumption, PanC isotope incorporation,
    CoaA radiochemical phosphorylation and IlvC alternative NADPH reduction support
    separate qualified edges. CoA inhibition of purified CoaA preserves Ki versus
    binding Kd distinctions.
  accessed_at: '2026-12-10T21:10:00Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:776976; PMID:6463; PMID:17229734; PMID:357689; PMID:7929447; PMID:15654896;
    original source annotations
  locator: Actual constructs, assay conditions, original conflicting statements and
    evidence-access limits.
  summary: Native PanB N-terminal Met-Tyr differs from current P31057; CoaA preparations
    include N-terminal forms differing eight residues. Miyatake used E. coli B IFO13168,
    not K12; original thiol inhibition contradicts the current annotation, and potassium
    Km is mislabeled manganese there. These erroneous annotation claims are not imported.
    IlvC native flux and independent product stereochemistry remain unresolved.
  accessed_at: '2026-12-10T21:10:00Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/phosphopantothenate-biosynthesis-i.yaml; pages/records/MetaCyc_PANTO-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T21:10:00Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 68 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/panto-ecoli-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T21:10:00Z'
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
  summary: PanB 10-mer, PanC 2-mer and CoaA 2-mer follow exact native component coefficients
    and independently verified activity names. PanE remains monomeric. IlvC has an
    exact source mapping and function-based ketopantoate reduction annotation, without
    inventing a missing UniProt catalytic reaction cross-reference.
  evidence_ids:
  - identity
  - primary
  dimensions:
  - name: taxon_condition
    value: K12 reference annotations are distinguished from native historical K12
      PanB, E. coli B PanC, pRSETA His-tagged PanE, UB1005/pWS7-13-2/pGP1-2 CoaA and
      BL21(DE3)/pET-C His-tagged IlvC. Full historical sequences and some referred
      purification details remain unknown.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Four equations balance with22 material roles. RHEA:16235 retains right_to_left
      source orientation for ketopantoate reduction. Native folate classes can include
      polyglutamates while the selected Rhea equation specifies monoglutamate chemistry.
      Three material handoffs and four memberships are explicit.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All four issued reactions,22 balanced material roles,three handoffs, four
      memberships, three complexes, three component edges and five cytosol annotations
      are represented. Ten primary edges distinguish five catalytic capacities,PanB
      magnesium and three feedback observations,andCoaA inhibition. No channeling
      or universal cellular feedback threshold is inferred.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, inspected primary experiments
      and unmeasured interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PANTO-PWY
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: Four equations balance with22 material roles. RHEA:16235 retains right_to_left
    source orientation for ketopantoate reduction. Native folate classes can include
    polyglutamates while the selected Rhea equation specifies monoglutamate chemistry.
    Three material handoffs and four memberships are explicit.
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: K12 reference annotations are distinguished from native historical K12
      PanB, E. coli B PanC, pRSETA His-tagged PanE, UB1005/pWS7-13-2/pGP1-2 CoaA and
      BL21(DE3)/pET-C His-tagged IlvC. Full historical sequences and some referred
      purification details remain unknown.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Four equations balance with22 material roles. RHEA:16235 retains right_to_left
      source orientation for ketopantoate reduction. Native folate classes can include
      polyglutamates while the selected Rhea equation specifies monoglutamate chemistry.
      Three material handoffs and four memberships are explicit.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All four issued reactions,22 balanced material roles,three handoffs, four
      memberships, three complexes, three component edges and five cytosol annotations
      are represented. Ten primary edges distinguish five catalytic capacities,PanB
      magnesium and three feedback observations,andCoaA inhibition. No channeling
      or universal cellular feedback threshold is inferred.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, inspected primary experiments
      and unmeasured interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PANTO-PWY
- assessment_id: causality
  area: evidence
  topic: Catalytic and regulatory evidence
  outcome: supported
  summary: PanB isotope and product assays support catalysis, magnesium dependence
    and preparation-specific feedback. PanE NADPH consumption, PanC isotope incorporation,
    CoaA radiochemical phosphorylation and IlvC alternative NADPH reduction support
    separate qualified edges. CoA inhibition of purified CoaA preserves Ki versus
    binding Kd distinctions.
  evidence_ids:
  - primary
  - identity
  dimensions:
  - name: taxon_condition
    value: K12 reference annotations are distinguished from native historical K12
      PanB, E. coli B PanC, pRSETA His-tagged PanE, UB1005/pWS7-13-2/pGP1-2 CoaA and
      BL21(DE3)/pET-C His-tagged IlvC. Full historical sequences and some referred
      purification details remain unknown.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Four equations balance with22 material roles. RHEA:16235 retains right_to_left
      source orientation for ketopantoate reduction. Native folate classes can include
      polyglutamates while the selected Rhea equation specifies monoglutamate chemistry.
      Three material handoffs and four memberships are explicit.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All four issued reactions,22 balanced material roles,three handoffs, four
      memberships, three complexes, three component edges and five cytosol annotations
      are represented. Ten primary edges distinguish five catalytic capacities,PanB
      magnesium and three feedback observations,andCoaA inhibition. No channeling
      or universal cellular feedback threshold is inferred.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, inspected primary experiments
      and unmeasured interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PANTO-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All four issued reactions,22 balanced material roles,three handoffs, four
    memberships, three complexes, three component edges and five cytosol annotations
    are represented. Ten primary edges distinguish five catalytic capacities,PanB
    magnesium and three feedback observations,andCoaA inhibition. No channeling or
    universal cellular feedback threshold is inferred.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: K12 reference annotations are distinguished from native historical K12
      PanB, E. coli B PanC, pRSETA His-tagged PanE, UB1005/pWS7-13-2/pGP1-2 CoaA and
      BL21(DE3)/pET-C His-tagged IlvC. Full historical sequences and some referred
      purification details remain unknown.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Four equations balance with22 material roles. RHEA:16235 retains right_to_left
      source orientation for ketopantoate reduction. Native folate classes can include
      polyglutamates while the selected Rhea equation specifies monoglutamate chemistry.
      Three material handoffs and four memberships are explicit.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All four issued reactions,22 balanced material roles,three handoffs, four
      memberships, three complexes, three component edges and five cytosol annotations
      are represented. Ten primary edges distinguish five catalytic capacities,PanB
      magnesium and three feedback observations,andCoaA inhibition. No channeling
      or universal cellular feedback threshold is inferred.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, inspected primary experiments
      and unmeasured interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PANTO-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: Native PanB N-terminal Met-Tyr differs from current P31057; CoaA preparations
    include N-terminal forms differing eight residues. Miyatake used E. coli B IFO13168,
    not K12; original thiol inhibition contradicts the current annotation, and potassium
    Km is mislabeled manganese there. These erroneous annotation claims are not imported.
    IlvC native flux and independent product stereochemistry remain unresolved.
  evidence_ids:
  - boundaries
  - primary
  dimensions:
  - name: taxon_condition
    value: K12 reference annotations are distinguished from native historical K12
      PanB, E. coli B PanC, pRSETA His-tagged PanE, UB1005/pWS7-13-2/pGP1-2 CoaA and
      BL21(DE3)/pET-C His-tagged IlvC. Full historical sequences and some referred
      purification details remain unknown.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Four equations balance with22 material roles. RHEA:16235 retains right_to_left
      source orientation for ketopantoate reduction. Native folate classes can include
      polyglutamates while the selected Rhea equation specifies monoglutamate chemistry.
      Three material handoffs and four memberships are explicit.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All four issued reactions,22 balanced material roles,three handoffs, four
      memberships, three complexes, three component edges and five cytosol annotations
      are represented. Ten primary edges distinguish five catalytic capacities,PanB
      magnesium and three feedback observations,andCoaA inhibition. No channeling
      or universal cellular feedback threshold is inferred.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, inspected primary experiments
      and unmeasured interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PANTO-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PANTO-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Source-oriented right_to_left for RHEA16235 is preserved. Generic native folate
  classes differ from the selected monoglutamate equation.
- Historical PanB N terminus differs from current reference; CoaA WT preparations
  include N-terminal isoforms. Complete historical sequences remain unresolved.
- Miyatake1978 assayed E.coliB, not K12. Its original Table6 contradicts UniProt thiol
  activation and its Km for potassium is mislabeled manganese in the annotation. Those
  erroneous activation/kinetic assertions are not imported.
- Ciulli PanE host and full purification refer to earlier work. Crystal packing and
  proposed atomic steps are not native assembly/causal substeps.
- IlvC alternate capacity is measured in vitro; native contribution and product stereochemistry
  are not independently established by that NADPH assay.
- Historical feedback thresholds are preparation-specific; no obligatory channeling,
  invariant cellular occupancy or measured full molecular mechanism is asserted.
- Several original publication PDFs were inaccessible; traceable extracted original
  text is explicitly distinguished from original page pixels.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All three selected microbial records were held unchanged during the required full
  suite. Five MetaCyc complex identities were added from independently inspected native
  XML names and exact enzymatic activity backlinks; all previous authority terms and
  sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
