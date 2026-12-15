# Scientific self-review of adenosine nucleotides degradation II

- Review: 20261215T000111Z-adenosine-degradation-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T23:17:01Z
- Finished UTC: 2026-12-15T00:01:11Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 106-edge microbial graph has verified source bindings and improved causal context. Physiological XdhABC electron acceptor and cofactor identity remain unresolved; the retained NAD-linked reactions have putative/inferred catalyst assignments. MocA genetics and MCD proposals do not directly identify the XdhABC-bound cofactor.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 883c9f39848def85955b6fd1e14c25b887eb9e61.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:SALVADEHYPOX-PWY | data/pathways/adenosine-nucleotides-degradation-ii.yaml | maintained | adenosine nucleotides degradation II |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:SALVADEHYPOX-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:SALVADEHYPOX-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:SALVADEHYPOX-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:SALVADEHYPOX-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:SALVADEHYPOX-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:SALVADEHYPOX-PWY | ========== 8344 passed, 3 skipped, 22 warnings in 2482.26s (0:41:22) =========== |
| just lint | passed | True | MetaCyc:SALVADEHYPOX-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:SALVADEHYPOX-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:SALVADEHYPOX-PWY | All twenty exact source mappings and all other parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch127/kgx | passed | True | MetaCyc:SALVADEHYPOX-PWY | All 106 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:SALVADEHYPOX-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Source and protein identity

identity: supported. Targets: MetaCyc:SALVADEHYPOX-PWY.

All 49 references bind exact retained files. Current reviewed UniProt comments, native XML versions22.5/27.0, Rhea142 originals and issuing NCBI Gene identities have separate provenance. All 9 existing mappings remain unchanged. Source taxonomy is not an experimental assay taxon.

### Reaction chemistry and pathway continuity

graph: supported. Targets: MetaCyc:SALVADEHYPOX-PWY.

Five oriented Rhea equations and25 material coefficients independently balance by elements and charge; four intermediate handoffs cite both reaction sides. Neutral uric-acid formal chemistry, compartment alternatives and the opaque downstream interface remain explicit.

### Causal predicate and experimental scope

evidence: supported. Targets: MetaCyc:SALVADEHYPOX-PWY.

W3110 genetics and anaerobic MG1655 xanthine-consumption experiments support XdhA involvement without measuring NAD preference or purified cofactor identity. Recombinant YfiH/PgeF alternative reactions retain concentration and failed-growth-rescue limits. Four GeneID/RefSeq-verified encoding edges connect existing expression regulation to proteins.

### Bidirectional source and graph coverage

completeness: supported. Targets: MetaCyc:SALVADEHYPOX-PWY.

All 106 local edges have traceable evidence. Native pathway components, alternative source routes and source-specific regulatory mechanisms were reviewed; no unsupported pathway membership, exact cross-reference or construct equivalence is inferred.

### Unresolved scientific support

evidence: unknown. Targets: MetaCyc:SALVADEHYPOX-PWY.

Physiological XdhABC electron acceptor and cofactor identity remain unresolved; the retained NAD-linked reactions have putative/inferred catalyst assignments. MocA genetics and MCD proposals do not directly identify the XdhABC-bound cofactor.

### Native and generated agreement

representation: supported. Targets: MetaCyc:SALVADEHYPOX-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### xdhabc-physiological-support: XdhABC physiological acceptor and cofactor assignment needs direct support

major / open / confirmed; issue key: adenosine-degradation-bacteria-20261213-xdhabc-physiological-support.

Physiological XdhABC electron acceptor and cofactor identity remain unresolved; the retained NAD-linked reactions have putative/inferred catalyst assignments. MocA genetics and MCD proposals do not directly identify the XdhABC-bound cofactor.

## Recommended Actions And Acceptance Checks

### resolve-xdhabc-physiological-support

Inspect exact purified XdhABC or physiological electron-partner experiments and source-bound cofactor identification before revising the putative NAD assignment.

- Retain exact inspected source bytes, claim-specific locators and preparation or structure identity.
- Write supported changes through native history and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Exact native XML, reviewed UniProt, Rhea142, NCBI Gene and selected chemical-source objects; Native/protein/gene reading receipts; private-source-bindings.json; source manifest | supports | All 49 references bind exact retained files. Current reviewed UniProt comments, native XML versions22.5/27.0, Rhea142 originals and issuing NCBI Gene identities have separate provenance. All 9 existing mappings remain unchanged. Source taxonomy is not an experimental assay taxon. |
| chemistry | Selected Rhea and BiGG material roles with independent ChEBI formula/charge/structure authority; chemistry-reading-receipt.json; draft-formal-chemistry-check.json; formal-chemistry-check.json; selected-chebi-identity.json where applicable | supports | Five oriented Rhea equations and25 material coefficients independently balance by elements and charge; four intermediate handoffs cite both reaction sides. Neutral uric-acid formal chemistry, compartment alternatives and the opaque downstream interface remain explicit. |
| primary | Claim-specific primary scientific texts and indexed abstracts; Source-specific primary reading receipts and exact original or explicitly derived evidence objects | supports | W3110 genetics and anaerobic MG1655 xanthine-consumption experiments support XdhA involvement without measuring NAD preference or purified cofactor identity. Recombinant YfiH/PgeF alternative reactions retain concentration and failed-growth-rescue limits. Four GeneID/RefSeq-verified encoding edges connect existing expression regulation to proteins. |
| boundaries | Current record, source identities and original experimental limitations; Draft descriptions, endpoint qualifiers and source versions | supports | Physiological XdhABC electron acceptor and cofactor identity remain unresolved; the retained NAD-linked reactions have putative/inferred catalyst assignments. MocA genetics and MCD proposals do not directly identify the XdhABC-bound cofactor. |
| projection | data/pathways/adenosine-nucleotides-degradation-ii.yaml; pages/records/MetaCyc_SALVADEHYPOX-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 106 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/adenosine-degradation-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Source-organism metadata is separated from experimental preparation; UniProt organism fields are not assay taxa.
- Native XML versions22.5 and27.0 are explicitly bound to the actual selected bytes.
- Original source files and derivative web/chemical projections have separate provenance. Acquisition failures do not establish absence of evidence.
- Some primary studies were inspected only as indexed abstracts; no unread methods, figure pixels or supplements are claimed.
- Literature registration and Drive publication remain separate states.
- Physiological XdhABC electron acceptor and purified cofactor identity remain unresolved; NAD-linked equations retain a putative/inferred assignment.
- MocA/MCD genetic inference is distinct from direct XdhABC cofactor measurement and the reviewed Mo-MPT annotation.
- Recombinant YfiH/PgeF activities do not establish native purine flux; weak activity and failed deoD growth rescue remain explicit.
- W3110, MG1655, historical E. coli B and heterologous expression contexts remain distinct.
- PWY-5691 is a downstream interface, not proof of its oxidative reactions in MG1655.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Verify15 oriented Rhea equations,59 material roles and a separate BiGG PTS equation; add15 gene-product links and expression-specific regulation, qualify primary preparations, and retain XdhABC acceptor/cofactor and BiGG substrate-identity gaps.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T000111Z-adenosine-degradation-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of adenosine nucleotides degradation II
started_at: '2026-12-14T23:17:01Z'
finished_at: '2026-12-15T00:01:11Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and reassessed this record; no independent
    or human approval is claimed.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: The 106-edge microbial graph has verified source bindings and improved causal
  context. Physiological XdhABC electron acceptor and cofactor identity remain unresolved;
  the retained NAD-linked reactions have putative/inferred catalyst assignments. MocA
  genetics and MCD proposals do not directly identify the XdhABC-bound cofactor.
source:
  git_revision: 883c9f39848def85955b6fd1e14c25b887eb9e61
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 12b516a9f9d5ba968a92378be8e1d69c566810fd774d9dc9540ce86c8a775e91
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 9e62dcdfb3e1d9453bceecf37abbf5e9d9eeaab5582d6b8e05226c0aea42ea7e
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: c85b8f813102596f36881bc6f377bdedca2c5c8db492e4904a3603954d60c292
    role: context
  - path: data/pathways/adenosine-nucleotides-degradation-ii.yaml
    sha256: 6f4433d3525526c6692c25e4aa8b0ed310a79b2f9209845ca8996dcc6292739a
    role: target
  - path: research/causal_graphs/2026-12-10/adenosine-degradation-bacteria-sources.json
    sha256: ab862a0133b4fff53c818bb0d3bd57809d714e13769f6cdfa386a2a26e200314
    role: context
  - path: research/causal_graphs/2026-12-10/hundred-and-twenty-seventh-batch-authority-additions.json
    sha256: 6f0d31c12eb45d692e387b5312341ab8a513faef2cc63851206fdf9938f9df9d
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
    role: context
targets:
- target_id: MetaCyc:SALVADEHYPOX-PWY
  path: data/pathways/adenosine-nucleotides-degradation-ii.yaml
  label: adenosine nucleotides degradation II
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenosine-nucleotides-degradation-ii.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8344 passed, 3 skipped, 22 warnings in 2482.26s (0:41:22) ===========
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All twenty exact source mappings and all other parsed export rows preserved.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch127/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch127/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 106 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
evidence:
- evidence_id: native
  kind: database
  reference: Exact native XML, reviewed UniProt, Rhea142, NCBI Gene and selected chemical-source
    objects
  locator: Native/protein/gene reading receipts; private-source-bindings.json; source
    manifest
  summary: All 49 references bind exact retained files. Current reviewed UniProt comments,
    native XML versions22.5/27.0, Rhea142 originals and issuing NCBI Gene identities
    have separate provenance. All 9 existing mappings remain unchanged. Source taxonomy
    is not an experimental assay taxon.
  accessed_at: '2026-12-15T00:01:11Z'
  support: supports
- evidence_id: chemistry
  kind: record_content
  reference: Selected Rhea and BiGG material roles with independent ChEBI formula/charge/structure
    authority
  locator: chemistry-reading-receipt.json; draft-formal-chemistry-check.json; formal-chemistry-check.json;
    selected-chebi-identity.json where applicable
  summary: Five oriented Rhea equations and25 material coefficients independently
    balance by elements and charge; four intermediate handoffs cite both reaction
    sides. Neutral uric-acid formal chemistry, compartment alternatives and the opaque
    downstream interface remain explicit.
  accessed_at: '2026-12-15T00:01:11Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: Claim-specific primary scientific texts and indexed abstracts
  locator: Source-specific primary reading receipts and exact original or explicitly
    derived evidence objects
  summary: W3110 genetics and anaerobic MG1655 xanthine-consumption experiments support
    XdhA involvement without measuring NAD preference or purified cofactor identity.
    Recombinant YfiH/PgeF alternative reactions retain concentration and failed-growth-rescue
    limits. Four GeneID/RefSeq-verified encoding edges connect existing expression
    regulation to proteins.
  accessed_at: '2026-12-15T00:01:11Z'
  support: supports
- evidence_id: boundaries
  kind: record_content
  reference: Current record, source identities and original experimental limitations
  locator: Draft descriptions, endpoint qualifiers and source versions
  summary: Physiological XdhABC electron acceptor and cofactor identity remain unresolved;
    the retained NAD-linked reactions have putative/inferred catalyst assignments.
    MocA genetics and MCD proposals do not directly identify the XdhABC-bound cofactor.
  accessed_at: '2026-12-15T00:01:11Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/adenosine-nucleotides-degradation-ii.yaml; pages/records/MetaCyc_SALVADEHYPOX-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-15T00:01:11Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 106 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/adenosine-degradation-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-15T00:01:11Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Source and protein identity
  outcome: supported
  summary: All 49 references bind exact retained files. Current reviewed UniProt comments,
    native XML versions22.5/27.0, Rhea142 originals and issuing NCBI Gene identities
    have separate provenance. All 9 existing mappings remain unchanged. Source taxonomy
    is not an experimental assay taxon.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- assessment_id: material
  area: graph
  topic: Reaction chemistry and pathway continuity
  outcome: supported
  summary: Five oriented Rhea equations and25 material coefficients independently
    balance by elements and charge; four intermediate handoffs cite both reaction
    sides. Neutral uric-acid formal chemistry, compartment alternatives and the opaque
    downstream interface remain explicit.
  evidence_ids:
  - chemistry
  - native
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- assessment_id: causality
  area: evidence
  topic: Causal predicate and experimental scope
  outcome: supported
  summary: W3110 genetics and anaerobic MG1655 xanthine-consumption experiments support
    XdhA involvement without measuring NAD preference or purified cofactor identity.
    Recombinant YfiH/PgeF alternative reactions retain concentration and failed-growth-rescue
    limits. Four GeneID/RefSeq-verified encoding edges connect existing expression
    regulation to proteins.
  evidence_ids:
  - primary
  - native
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source and graph coverage
  outcome: supported
  summary: All 106 local edges have traceable evidence. Native pathway components,
    alternative source routes and source-specific regulatory mechanisms were reviewed;
    no unsupported pathway membership, exact cross-reference or construct equivalence
    is inferred.
  evidence_ids:
  - native
  - primary
  - chemistry
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved scientific support
  outcome: unknown
  summary: Physiological XdhABC electron acceptor and cofactor identity remain unresolved;
    the retained NAD-linked reactions have putative/inferred catalyst assignments.
    MocA genetics and MCD proposals do not directly identify the XdhABC-bound cofactor.
  evidence_ids:
  - boundaries
  - primary
  - native
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
  evidence_ids:
  - projection
findings:
- finding_id: xdhabc-physiological-support
  issue_key: adenosine-degradation-bacteria-20261213-xdhabc-physiological-support
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: XdhABC physiological acceptor and cofactor assignment needs direct support
  description: Physiological XdhABC electron acceptor and cofactor identity remain
    unresolved; the retained NAD-linked reactions have putative/inferred catalyst
    assignments. MocA genetics and MCD proposals do not directly identify the XdhABC-bound
    cofactor.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - primary
  - boundaries
  normalization_reason: Explicitly retaining a source assertion does not resolve the
    experimental or chemical identity gap.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenosine-nucleotides-degradation-ii.yaml
    role: maintained pathway record
actions:
- action_id: resolve-xdhabc-physiological-support
  description: Inspect exact purified XdhABC or physiological electron-partner experiments
    and source-bound cofactor identification before revising the putative NAD assignment.
  finding_ids:
  - xdhabc-physiological-support
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenosine-nucleotides-degradation-ii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain exact inspected source bytes, claim-specific locators and preparation or
    structure identity.
  - Write supported changes through native history and save a successor scientific
    review.
limitations:
- Agent self-review, not independent or human approval.
- Source-organism metadata is separated from experimental preparation; UniProt organism
  fields are not assay taxa.
- Native XML versions22.5 and27.0 are explicitly bound to the actual selected bytes.
- Original source files and derivative web/chemical projections have separate provenance.
  Acquisition failures do not establish absence of evidence.
- Some primary studies were inspected only as indexed abstracts; no unread methods,
  figure pixels or supplements are claimed.
- Literature registration and Drive publication remain separate states.
- Physiological XdhABC electron acceptor and purified cofactor identity remain unresolved;
  NAD-linked equations retain a putative/inferred assignment.
- MocA/MCD genetic inference is distinct from direct XdhABC cofactor measurement and
  the reviewed Mo-MPT annotation.
- Recombinant YfiH/PgeF activities do not establish native purine flux; weak activity
  and failed deoD growth rescue remain explicit.
- W3110, MG1655, historical E. coli B and heterologous expression contexts remain
  distinct.
- PWY-5691 is a downstream interface, not proof of its oxidative reactions in MG1655.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Verify15 oriented Rhea equations,59
  material roles and a separate BiGG PTS equation; add15 gene-product links and expression-specific
  regulation, qualify primary preparations, and retain XdhABC acceptor/cofactor and
  BiGG substrate-identity gaps.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
