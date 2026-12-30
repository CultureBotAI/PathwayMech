# Scientific self-review of microbial mycothiol biosynthesis

- Review: 20261211T172746Z-mycothiol-biosynthesis-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T16:39:45Z
- Finished UTC: 2026-12-11T17:27:46Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Eighty-five evidence-scoped edges connect seven balanced mycothiol reaction activities. Exact intermediate handoffs, primary enzyme evidence and conditional metal associations strengthen the graph while retaining an unassigned M.tuberculosis phosphatase and a weak alternative Mca route.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 5154c73470f2d287c22dedd78f4070ea05a44929.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| Reactome:R-MTU-879299 | data/pathways/mycothiol-biosynthesis.yaml | maintained | Mycothiol biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | Reactome:R-MTU-879299 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | Reactome:R-MTU-879299 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | Reactome:R-MTU-879299 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | Reactome:R-MTU-879299 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | Reactome:R-MTU-879299 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | Reactome:R-MTU-879299 | ========== 8251 passed, 3 skipped, 12 warnings in 2628.00s (0:43:47) =========== |
| just lint | passed | True | Reactome:R-MTU-879299 | All checks passed. |
| just render-pages | passed | True | Reactome:R-MTU-879299 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | Reactome:R-MTU-879299 | 2 exact source-element locator comments refreshed; all mapping identities and every other export byte preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch40/kgx | passed | True | Reactome:R-MTU-879299 | All 85 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | Reactome:R-MTU-879299 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: Reactome:R-MTU-879299.

Six current H37Rv reference identities are verified. MshA complementation uses H37Rv Rv0486 in M.smegmatis, whereas direct chemical/structural assays include M.smegmatis and C.glutamicum. MshC primary activity is from M.smegmatis and H37Rv zinc annotation is by similarity. MshB Rv1170 and MshD Rv0819 recombinant evidence retain their actual construct and access scope.

### Material chemistry and reaction scope

graph: supported. Targets: Reactome:R-MTU-879299.

The native stereochemical and ionic corrections are retained against persistent BioPAX xref errors. All seven native equations have explicit unit material coefficients and independently balance. Seven shared-intermediate handoffs connect Ino1, MshA, phosphatase, MshB/Mca, MshC and MshD chemistry. Source cytosol and zinc-containing assembly assertions are distinct from direct cellular localization or occupancy measurements.

### Bounded primary causal evidence

evidence: supported. Targets: Reactome:R-MTU-879299.

Primary evidence supports MshB deacetylation and weaker alternative Mca deacetylation without equal native flux. Conditional Mca Fe/Zn associations are supported by expression/purification experiments, while physiological metal preference is inference. Free-zinc-to-reaction enables duplication is removed. The combined Mt/Ms MshB study does not justify assigning every iron panel to exact H37Rv, so that new cofactor edge is deferred.

### Bidirectional source coverage

completeness: supported. Targets: Reactome:R-MTU-879299.

Every original baseline edge has a disposition, including removal of one redundant free-metal enables edge. Fresh BioPAX fragments are checked against all revised locators, and historical source assertions remain in native revision history. The added MshB route and seven handoffs are distinguished from the imported Mca route; no unsupported phosphatase catalyst is invented.

### Unresolved preparation and physiological scope

evidence: unknown. Targets: Reactome:R-MTU-879299.

The M.tuberculosis mycothiol phosphatase remains unassigned. Rv3137 has direct histidinol-phosphatase evidence, but GlcNAc-Ins-P was not tested in the inspected study; neither MshA2 identity nor exclusion of dual activity is asserted. Several papers remain abstract-only and supplements are unavailable. Recombinant metal occupancy, surrogate substrates and cross-species assays do not establish native physiological flux or metal switching.

### Native and generated agreement

representation: supported. Targets: Reactome:R-MTU-879299.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Current original Reactome:R-MTU-879299 BioPAX; six complete H37Rv UniProt entries; six Rhea142 reaction families and ChEBI255; PMID11092856,12005437,12033919,12375100,12754249,12958317,14556638,14763976,16326705,16630724,16940050,18390549,20167072,21507949,26044118,29752410; All251 original BioPAX objects; complete current protein scientific projections and original chemical sides/coefficients; original six full scientific article bodies plus reused Mca PDF, selected figure pixels and nine primary abstracts within documented access limits. | supports | The native stereochemical and ionic corrections are retained against persistent BioPAX xref errors. All seven native equations have explicit unit material coefficients and independently balance. Seven shared-intermediate handoffs connect Ino1, MshA, phosphatase, MshB/Mca, MshC and MshD chemistry. Source cytosol and zinc-containing assembly assertions are distinct from direct cellular localization or occupancy measurements. |
| identity | Current original Reactome:R-MTU-879299 BioPAX; six complete H37Rv UniProt entries; six Rhea142 reaction families and ChEBI255; PMID11092856,12005437,12033919,12375100,12754249,12958317,14556638,14763976,16326705,16630724,16940050,18390549,20167072,21507949,26044118,29752410; All251 original BioPAX objects; complete current protein scientific projections and original chemical sides/coefficients; original six full scientific article bodies plus reused Mca PDF, selected figure pixels and nine primary abstracts within documented access limits. | supports | Six current H37Rv reference identities are verified. MshA complementation uses H37Rv Rv0486 in M.smegmatis, whereas direct chemical/structural assays include M.smegmatis and C.glutamicum. MshC primary activity is from M.smegmatis and H37Rv zinc annotation is by similarity. MshB Rv1170 and MshD Rv0819 recombinant evidence retain their actual construct and access scope. |
| primary | Current original Reactome:R-MTU-879299 BioPAX; six complete H37Rv UniProt entries; six Rhea142 reaction families and ChEBI255; PMID11092856,12005437,12033919,12375100,12754249,12958317,14556638,14763976,16326705,16630724,16940050,18390549,20167072,21507949,26044118,29752410; All251 original BioPAX objects; complete current protein scientific projections and original chemical sides/coefficients; original six full scientific article bodies plus reused Mca PDF, selected figure pixels and nine primary abstracts within documented access limits. | supports | Primary evidence supports MshB deacetylation and weaker alternative Mca deacetylation without equal native flux. Conditional Mca Fe/Zn associations are supported by expression/purification experiments, while physiological metal preference is inference. Free-zinc-to-reaction enables duplication is removed. The combined Mt/Ms MshB study does not justify assigning every iron panel to exact H37Rv, so that new cofactor edge is deferred. |
| boundaries | Current original Reactome:R-MTU-879299 BioPAX; six complete H37Rv UniProt entries; six Rhea142 reaction families and ChEBI255; PMID11092856,12005437,12033919,12375100,12754249,12958317,14556638,14763976,16326705,16630724,16940050,18390549,20167072,21507949,26044118,29752410; All251 original BioPAX objects; complete current protein scientific projections and original chemical sides/coefficients; original six full scientific article bodies plus reused Mca PDF, selected figure pixels and nine primary abstracts within documented access limits. | supports | The M.tuberculosis mycothiol phosphatase remains unassigned. Rv3137 has direct histidinol-phosphatase evidence, but GlcNAc-Ins-P was not tested in the inspected study; neither MshA2 identity nor exclusion of dual activity is asserted. Several papers remain abstract-only and supplements are unavailable. Recombinant metal occupancy, surrogate substrates and cross-species assays do not establish native physiological flux or metal switching. |
| projection | data/pathways/mycothiol-biosynthesis.yaml; pages/records/Reactome_R-MTU-879299.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 85 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/mycothiol-biosynthesis-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The M.tuberculosis mycothiol phosphatase remains unassigned. Rv3137 has direct histidinol-phosphatase evidence, but GlcNAc-Ins-P was not tested in the inspected study; neither MshA2 identity nor exclusion of dual activity is asserted. Several papers remain abstract-only and supplements are unavailable. Recombinant metal occupancy, surrogate substrates and cross-species assays do not establish native physiological flux or metal switching.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. One hundred thirteen edges retain qualified mycothiol synthesis and add cytosolic Dug2-Dug3 glutathione hydrolysis with downstream Dug1. Nine exact chemical equations balance; the source Ecm38 transfer reaction has a generic acceptor without a fixed formula. Eight shared-intermediate links are supported, and the unproven vacuolar-to-cytosolic handoff is removed.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T172746Z-mycothiol-biosynthesis-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of microbial mycothiol biosynthesis
started_at: '2026-12-11T16:39:45Z'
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
summary: Eighty-five evidence-scoped edges connect seven balanced mycothiol reaction
  activities. Exact intermediate handoffs, primary enzyme evidence and conditional
  metal associations strengthen the graph while retaining an unassigned M.tuberculosis
  phosphatase and a weak alternative Mca route.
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
  - path: data/pathways/mycothiol-biosynthesis.yaml
    sha256: 222ce47902f625002c176a38f38f8c200c1689c7085f77468ed3632f520f3639
    role: target
  - path: research/causal_graphs/2026-12-10/fortieth-batch-authority-additions.json
    sha256: 7e7a78d41bacd3b8878d595beab042adf41a86c7d789bbf2431060471841ad0b
    role: context
  - path: research/causal_graphs/2026-12-10/glutathione-degradation-source-uuid-correction.json
    sha256: 4910edb1a22ba37b6757912ee1e36d3961e4c61526849149b8a22eeac790700c
    role: context
  - path: research/causal_graphs/2026-12-10/mycothiol-biosynthesis-sources.json
    sha256: 34650153baaca8927e522d923e4d774223e653d2d73185ad2ce3805a21c1227c
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: Reactome:R-MTU-879299
  path: data/pathways/mycothiol-biosynthesis.yaml
  label: Mycothiol biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mycothiol-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - Reactome:R-MTU-879299
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - Reactome:R-MTU-879299
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - Reactome:R-MTU-879299
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - Reactome:R-MTU-879299
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - Reactome:R-MTU-879299
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - Reactome:R-MTU-879299
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2628.00s (0:43:47) ===========
  target_ids:
  - Reactome:R-MTU-879299
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - Reactome:R-MTU-879299
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - Reactome:R-MTU-879299
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: 2 exact source-element locator comments refreshed; all mapping identities
    and every other export byte preserved.
  target_ids:
  - Reactome:R-MTU-879299
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch40/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch40/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 85 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - Reactome:R-MTU-879299
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - Reactome:R-MTU-879299
evidence:
- evidence_id: native
  kind: database
  reference: Current original Reactome:R-MTU-879299 BioPAX; six complete H37Rv UniProt
    entries; six Rhea142 reaction families and ChEBI255; PMID11092856,12005437,12033919,12375100,12754249,12958317,14556638,14763976,16326705,16630724,16940050,18390549,20167072,21507949,26044118,29752410
  locator: All251 original BioPAX objects; complete current protein scientific projections
    and original chemical sides/coefficients; original six full scientific article
    bodies plus reused Mca PDF, selected figure pixels and nine primary abstracts
    within documented access limits.
  summary: The native stereochemical and ionic corrections are retained against persistent
    BioPAX xref errors. All seven native equations have explicit unit material coefficients
    and independently balance. Seven shared-intermediate handoffs connect Ino1, MshA,
    phosphatase, MshB/Mca, MshC and MshD chemistry. Source cytosol and zinc-containing
    assembly assertions are distinct from direct cellular localization or occupancy
    measurements.
  accessed_at: '2026-12-11T17:27:46Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: Current original Reactome:R-MTU-879299 BioPAX; six complete H37Rv UniProt
    entries; six Rhea142 reaction families and ChEBI255; PMID11092856,12005437,12033919,12375100,12754249,12958317,14556638,14763976,16326705,16630724,16940050,18390549,20167072,21507949,26044118,29752410
  locator: All251 original BioPAX objects; complete current protein scientific projections
    and original chemical sides/coefficients; original six full scientific article
    bodies plus reused Mca PDF, selected figure pixels and nine primary abstracts
    within documented access limits.
  summary: Six current H37Rv reference identities are verified. MshA complementation
    uses H37Rv Rv0486 in M.smegmatis, whereas direct chemical/structural assays include
    M.smegmatis and C.glutamicum. MshC primary activity is from M.smegmatis and H37Rv
    zinc annotation is by similarity. MshB Rv1170 and MshD Rv0819 recombinant evidence
    retain their actual construct and access scope.
  accessed_at: '2026-12-11T17:27:46Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: Current original Reactome:R-MTU-879299 BioPAX; six complete H37Rv UniProt
    entries; six Rhea142 reaction families and ChEBI255; PMID11092856,12005437,12033919,12375100,12754249,12958317,14556638,14763976,16326705,16630724,16940050,18390549,20167072,21507949,26044118,29752410
  locator: All251 original BioPAX objects; complete current protein scientific projections
    and original chemical sides/coefficients; original six full scientific article
    bodies plus reused Mca PDF, selected figure pixels and nine primary abstracts
    within documented access limits.
  summary: Primary evidence supports MshB deacetylation and weaker alternative Mca
    deacetylation without equal native flux. Conditional Mca Fe/Zn associations are
    supported by expression/purification experiments, while physiological metal preference
    is inference. Free-zinc-to-reaction enables duplication is removed. The combined
    Mt/Ms MshB study does not justify assigning every iron panel to exact H37Rv, so
    that new cofactor edge is deferred.
  accessed_at: '2026-12-11T17:27:46Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: Current original Reactome:R-MTU-879299 BioPAX; six complete H37Rv UniProt
    entries; six Rhea142 reaction families and ChEBI255; PMID11092856,12005437,12033919,12375100,12754249,12958317,14556638,14763976,16326705,16630724,16940050,18390549,20167072,21507949,26044118,29752410
  locator: All251 original BioPAX objects; complete current protein scientific projections
    and original chemical sides/coefficients; original six full scientific article
    bodies plus reused Mca PDF, selected figure pixels and nine primary abstracts
    within documented access limits.
  summary: The M.tuberculosis mycothiol phosphatase remains unassigned. Rv3137 has
    direct histidinol-phosphatase evidence, but GlcNAc-Ins-P was not tested in the
    inspected study; neither MshA2 identity nor exclusion of dual activity is asserted.
    Several papers remain abstract-only and supplements are unavailable. Recombinant
    metal occupancy, surrogate substrates and cross-species assays do not establish
    native physiological flux or metal switching.
  accessed_at: '2026-12-11T17:27:46Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/mycothiol-biosynthesis.yaml; pages/records/Reactome_R-MTU-879299.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T17:27:46Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 85 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/mycothiol-biosynthesis-sources.json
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
  summary: Six current H37Rv reference identities are verified. MshA complementation
    uses H37Rv Rv0486 in M.smegmatis, whereas direct chemical/structural assays include
    M.smegmatis and C.glutamicum. MshC primary activity is from M.smegmatis and H37Rv
    zinc annotation is by similarity. MshB Rv1170 and MshD Rv0819 recombinant evidence
    retain their actual construct and access scope.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - Reactome:R-MTU-879299
- assessment_id: material
  area: graph
  topic: Material chemistry and reaction scope
  outcome: supported
  summary: The native stereochemical and ionic corrections are retained against persistent
    BioPAX xref errors. All seven native equations have explicit unit material coefficients
    and independently balance. Seven shared-intermediate handoffs connect Ino1, MshA,
    phosphatase, MshB/Mca, MshC and MshD chemistry. Source cytosol and zinc-containing
    assembly assertions are distinct from direct cellular localization or occupancy
    measurements.
  evidence_ids:
  - native
  target_ids:
  - Reactome:R-MTU-879299
- assessment_id: causality
  area: evidence
  topic: Bounded primary causal evidence
  outcome: supported
  summary: Primary evidence supports MshB deacetylation and weaker alternative Mca
    deacetylation without equal native flux. Conditional Mca Fe/Zn associations are
    supported by expression/purification experiments, while physiological metal preference
    is inference. Free-zinc-to-reaction enables duplication is removed. The combined
    Mt/Ms MshB study does not justify assigning every iron panel to exact H37Rv, so
    that new cofactor edge is deferred.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - Reactome:R-MTU-879299
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: Every original baseline edge has a disposition, including removal of one
    redundant free-metal enables edge. Fresh BioPAX fragments are checked against
    all revised locators, and historical source assertions remain in native revision
    history. The added MshB route and seven handoffs are distinguished from the imported
    Mca route; no unsupported phosphatase catalyst is invented.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: M.tuberculosis source scope and H37Rv reference sequences versus M.smegmatis,
      C.glutamicum and heterologous E.coli experimental preparations are explicit.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: The native stereochemical and ionic corrections are retained against persistent
      BioPAX xref errors. All seven native equations have explicit unit material coefficients
      and independently balance. Seven shared-intermediate handoffs connect Ino1,
      MshA, phosphatase, MshB/Mca, MshC and MshD chemistry. Source cytosol and zinc-containing
      assembly assertions are distinct from direct cellular localization or occupancy
      measurements.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Every original baseline edge has a disposition, including removal of one
      redundant free-metal enables edge. Fresh BioPAX fragments are checked against
      all revised locators, and historical source assertions remain in native revision
      history. The added MshB route and seven handoffs are distinguished from the
      imported Mca route; no unsupported phosphatase catalyst is invented.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Original primary bodies, selected figure pixels, primary abstracts, reviewed
      similarity annotations and source-model assertions have distinct scope.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - Reactome:R-MTU-879299
- assessment_id: limits
  area: evidence
  topic: Unresolved preparation and physiological scope
  outcome: unknown
  summary: The M.tuberculosis mycothiol phosphatase remains unassigned. Rv3137 has
    direct histidinol-phosphatase evidence, but GlcNAc-Ins-P was not tested in the
    inspected study; neither MshA2 identity nor exclusion of dual activity is asserted.
    Several papers remain abstract-only and supplements are unavailable. Recombinant
    metal occupancy, surrogate substrates and cross-species assays do not establish
    native physiological flux or metal switching.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - Reactome:R-MTU-879299
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - Reactome:R-MTU-879299
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The M.tuberculosis mycothiol phosphatase remains unassigned. Rv3137 has direct histidinol-phosphatase
  evidence, but GlcNAc-Ins-P was not tested in the inspected study; neither MshA2
  identity nor exclusion of dual activity is asserted. Several papers remain abstract-only
  and supplements are unavailable. Recombinant metal occupancy, surrogate substrates
  and cross-species assays do not establish native physiological flux or metal switching.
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
