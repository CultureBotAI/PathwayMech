# Scientific successor review of biotin biosynthesis I

- Review: 20261215T184330Z-biotin-acpp-structure-and-bioh
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T18:43:15.650707Z
- Finished UTC: 2026-12-15T18:43:30.030763Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Six edges now distinguish the 4ETW terminal carrier, BioH binding and hydrolysis, and the BioH/BioF order-of-addition assay. The weaker reverse-order signal arises through reported off-target reactions in that condition. The first condensation catalyst and several earlier carrier states remain uncertain.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 8d16bfe68a3c27297fe81cd5b11a8676d5192330.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | data/pathways/biotin-biosynthesis-i.yaml | maintained | biotin biosynthesis I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/kgx | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | 8405 passed, 3 skipped, 22 warnings in 5736.90s (1:35:36) |
| git diff --check | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:BIOTIN-BIOSYNTHESIS-PWY.

Six edges now distinguish the 4ETW terminal carrier, BioH binding and hydrolysis, and the BioH/BioF order-of-addition assay. The weaker reverse-order signal arises through reported off-target reactions in that condition. The first condensation catalyst and several earlier carrier states remain uncertain.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:BIOTIN-BIOSYNTHESIS-PWY.

All 126 asserted triples and 83 coefficients are retained. A molecular-state qualifier identifies the terminal carrier used in the structural experiment, and the BioH construct qualifier separates the active, inactive and affinity-tagged assays. The main paper and original supplement provide gel time courses, controls and distinct constructs. The coordinate deposit and two K-12 reference sequences allow an end-to-end sequence comparison while exposing the inconsistent residue numbering and taxon labels.

### Explicit predecessor finding reassessment

completeness: concern. Targets: MetaCyc:BIOTIN-BIOSYNTHESIS-PWY.

Retain the first-condensation finding. Narrow the carrier-state finding to unmeasured upstream states and hydroxy stereochemistry, while preserving the conditional formula checks and the disagreement between source annotations.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:BIOTIN-BIOSYNTHESIS-PWY.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### first-condensation-enzyme: The first ACP condensation lacks a uniquely verified catalyst

major / open / confirmed; issue key: biotin-20261212-first-condensation-enzyme.

MetaCyc:RXN-11474 is represented with source-supported chemistry but no exact E. coli catalyst edge. The inspected sources exclude the older FabH assignment without identifying a unique FabB/F enzyme.

### generic-acp-formulas: Unmeasured upstream ACP states and hydroxy stereochemistry remain unresolved

major / open / confirmed; issue key: biotin-20261212-generic-acp-formulas.

The recovered structure resolves a C7 terminal methyl ester on a carrier whose sequence matches mature K-12 AcpP. A distinct biochemical preparation supplies measured binding and hydrolysis context for saturated C5/C7 carrier species. The 4ETW taxon attribution and published versus deposited serine numbering are explicitly qualified. The seven historically proposed FAS intermediates and their hydroxy stereochemistry cannot all be assigned exact whole-state formulas from this terminal structure.

## Recommended Actions And Acceptance Checks

### resolve-first-condensation

Inspect enzyme-specific E. coli first-condensation experiments, including any applicable complete reconstitution studies; add an assignment only if the exact substrate and protein identity are established.

- Retain inspected primary Methods, construct and substrate identity.
- Write supported changes through native history and save a successor scientific review.

### ground-acp-formulas

Seek direct identification of the earlier elongation intermediates, especially the hydroxy stereochemistry. Retain the structurally measured terminal carrier, the reference sequence crosswalk and the conditional calculations without transferring the terminal measurement to other states.

- Exact chemical identity, stereochemistry and carrier-state mapping must be supported.
- Do not invent formulas merely to force balance.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/biotin-biosynthesis-i.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 126 top-level edges, 0 detailed contexts, and 78 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T011152Z-biotin-primary-followup/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Retain the first-condensation finding. Narrow the carrier-state finding to unmeasured upstream states and hydroxy stereochemistry, while preserving the conditional formula checks and the disagreement between source annotations. |
| projection | Final generated record page and KGX export for MetaCyc:BIOTIN-BIOSYNTHESIS-PWY; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post30-thirteen-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | All 126 asserted triples and 83 coefficients are retained. A molecular-state qualifier identifies the terminal carrier used in the structural experiment, and the BioH construct qualifier separates the active, inactive and affinity-tagged assays. |
| bioh-loaded-carrier | DOI:10.2210/pdb4etw/pdb; 4ETW: entity 2 sequence, nonpolymer ZMK, covale1/2 and deposited organism fields. | supports | Both crystallographic carrier copies link the terminal C7 phosphopantetheine methyl ester to polymer label Ser36. The paper and deposit differ on numbering and source-organism attribution. |
| acpp-mature-sequence | UniProtKB:P0A6A8; Reviewed K-12 entry, complete sequence and feature annotations, precursor Ser37. | supports | The mature carrier residues 2–78 match all 77 residues in 4ETW entity 2. The published Ser35 label remains distinct from precursor Ser37, deposited label Ser36 and author residue 535. |
| bioh-reference-sequence | UniProtKB:P13001; Reviewed K-12 sequence, compared end to end with 4ETW entity 1. | supports | The deposited enzyme matches the K-12 core except for the S82A change and carries a C-terminal purification extension. The second difference listed against the deposited reference is already the K-12 residue. |
| bioh-gel-assays | DOI:10.1073/pnas.1207028109; Main Figures 2 and 5, SI preparation, Figure S6A–B with C5 and C7 rows and time courses. | supports | The inactive construct trapped the substrate and bound prepared C5 and C7 esters with different apparent affinities. A separately assayed wild-type preparation hydrolyzed the C7 substrate to pimeloyl-ACP. |
| bioh-gatekeeping-order | PMID:23045647; Original SI pp. 1–3, Figure S1 and reaction key, plus comparison in main Results p. 17407. | supports | Pep-85-tagged enzyme preparations gave signal in both orders, with greater reporter growth after BioH was added first. The independent preparation and controls qualify the pathway ordering. |

## Limits And Additional Notes

- Identical mature sequence cannot establish the organism of origin of material in the crystal. The deposited taxon and the authors’ K-12 description differ.
- Upstream 3R intermediates, whole-carrier formulas across the route and the identity of a specific first-condensation catalyst remain unresolved.
- The binding gel, hydrolysis gel and sequential bioassay used distinct material. The structure describes a trapped substrate rather than a turnover event.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T184330Z-biotin-acpp-structure-and-bioh
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of biotin biosynthesis I
started_at: '2026-12-15T18:43:15.650707Z'
finished_at: '2026-12-15T18:43:30.030763Z'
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
summary: Six edges now distinguish the 4ETW terminal carrier, BioH binding and hydrolysis,
  and the BioH/BioF order-of-addition assay. The weaker reverse-order signal arises
  through reported off-target reactions in that condition. The first condensation
  catalyst and several earlier carrier states remain uncertain.
source:
  git_revision: 8d16bfe68a3c27297fe81cd5b11a8676d5192330
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 38dc8dd0f81b9809c1825bdf76c95073783616eaaffd4b5466e46342bbf9af97
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: c3b70421a052a02991122088f236e35bd4766cdbc5e3a7b6b7c0f6c5f81921d7
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: a22108341dfec5720b243e7ee1b1750bc8ecbda1f953d9929648eb5cffe0b67c
    role: context
  - path: data/pathways/biotin-biosynthesis-i.yaml
    sha256: 9657f074f9d34d638244b7337c5a44eacbc88717c5c0921cddfcf1d2a77d498c
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post30-thirteen-followup.json
    sha256: 5b42c6dfa2186611eba1cc17fc3d5b363885a181769302d6cecff07e8c3f5bc6
    role: context
  - path: reviews/structured/20261215T011152Z-biotin-primary-followup/review.yaml
    sha256: 1a0ecf9f4c9f386e1fdf9454bc49abb965be68c271c08e5f7640cf8de74655cb
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/reaction_mechanisms.py
    sha256: 6b9efe0e147ba6356fd7a686bbc8f6325902224f15bcf62ee08a974c37a28d07
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 2cccc606f5e21deacf581271dc542b15f9c46200a2ec5da259815d1a925cb3ed
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 6b405883e9f4acc68a659cc2f880510cf522294f664a2fcfe1d513af97851484
    role: context
targets:
- target_id: MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  path: data/pathways/biotin-biosynthesis-i.yaml
  label: biotin biosynthesis I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/biotin-biosynthesis-i.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
checks:
- check_id: gate-1
  name: just render-pages
  command: just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 5736.90s (1:35:36)
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/biotin-biosynthesis-i.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T18:43:30.030763Z'
  support: supports
  snapshot_sha256: 9657f074f9d34d638244b7337c5a44eacbc88717c5c0921cddfcf1d2a77d498c
  summary: The current native record has 126 top-level edges, 0 detailed contexts,
    and 78 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T011152Z-biotin-primary-followup/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T18:43:30.030763Z'
  support: context_only
  snapshot_sha256: 1a0ecf9f4c9f386e1fdf9454bc49abb965be68c271c08e5f7640cf8de74655cb
  summary: Retain the first-condensation finding. Narrow the carrier-state finding
    to unmeasured upstream states and hydroxy stereochemistry, while preserving the
    conditional formula checks and the disagreement between source annotations.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/final-output-checks.json
  accessed_at: '2026-12-15T18:43:30.030763Z'
  support: supports
  summary: Complete candidate projection reading and lossless comparison followed
    by every final residual and new history. Target KGX edges, nested contexts, evidence,
    qualifiers and coefficients match the native record; unrelated records and mappings
    remain unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-evidence-post30-thirteen-followup.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings; implementation scope and source-access limits.
  accessed_at: '2026-12-15T18:43:30.030763Z'
  support: supports
  snapshot_sha256: 5b42c6dfa2186611eba1cc17fc3d5b363885a181769302d6cecff07e8c3f5bc6
  summary: All 126 asserted triples and 83 coefficients are retained. A molecular-state
    qualifier identifies the terminal carrier used in the structural experiment, and
    the BioH construct qualifier separates the active, inactive and affinity-tagged
    assays.
- evidence_id: bioh-loaded-carrier
  kind: database
  reference: DOI:10.2210/pdb4etw/pdb
  locator: '4ETW: entity 2 sequence, nonpolymer ZMK, covale1/2 and deposited organism
    fields.'
  snapshot_sha256: 594b2e65c7029e09cf6897b52cc0fa3f74f0d723fcacfcbe2190883fde5fc83e
  support: supports
  summary: Both crystallographic carrier copies link the terminal C7 phosphopantetheine
    methyl ester to polymer label Ser36. The paper and deposit differ on numbering
    and source-organism attribution.
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: acpp-mature-sequence
  kind: database
  reference: UniProtKB:P0A6A8
  locator: Reviewed K-12 entry, complete sequence and feature annotations, precursor
    Ser37.
  snapshot_sha256: 2a42842022663d9621533a2236762f1c40c8fd4dd53767b9c82a7b2cc666f7d3
  support: supports
  summary: The mature carrier residues 2–78 match all 77 residues in 4ETW entity 2.
    The published Ser35 label remains distinct from precursor Ser37, deposited label
    Ser36 and author residue 535.
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: bioh-reference-sequence
  kind: database
  reference: UniProtKB:P13001
  locator: Reviewed K-12 sequence, compared end to end with 4ETW entity 1.
  snapshot_sha256: bec55afc7ca968361017b0f640dbc5122e27d0aa8cd34d0243f5aa9cb087f419
  support: supports
  summary: The deposited enzyme matches the K-12 core except for the S82A change and
    carries a C-terminal purification extension. The second difference listed against
    the deposited reference is already the K-12 residue.
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: bioh-gel-assays
  kind: primary_source
  reference: DOI:10.1073/pnas.1207028109
  locator: Main Figures 2 and 5, SI preparation, Figure S6A–B with C5 and C7 rows
    and time courses.
  snapshot_sha256: 1ef5ff65e35f5a7629cc6d6e6d9e8d16616a32d3bcd4c8f5938c3449cb8e407c
  support: supports
  summary: The inactive construct trapped the substrate and bound prepared C5 and
    C7 esters with different apparent affinities. A separately assayed wild-type preparation
    hydrolyzed the C7 substrate to pimeloyl-ACP.
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: bioh-gatekeeping-order
  kind: primary_source
  reference: PMID:23045647
  locator: Original SI pp. 1–3, Figure S1 and reaction key, plus comparison in main
    Results p. 17407.
  snapshot_sha256: 1ef5ff65e35f5a7629cc6d6e6d9e8d16616a32d3bcd4c8f5938c3449cb8e407c
  support: supports
  summary: Pep-85-tagged enzyme preparations gave signal in both orders, with greater
    reporter growth after BioH was added first. The independent preparation and controls
    qualify the pathway ordering.
  accessed_at: '2026-12-15T18:43:30.030763Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Six edges now distinguish the 4ETW terminal carrier, BioH binding and hydrolysis,
    and the BioH/BioF order-of-addition assay. The weaker reverse-order signal arises
    through reported off-target reactions in that condition. The first condensation
    catalyst and several earlier carrier states remain uncertain.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  evidence_ids:
  - native
  - bioh-loaded-carrier
  - acpp-mature-sequence
  - bioh-reference-sequence
  - bioh-gel-assays
  - bioh-gatekeeping-order
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: All 126 asserted triples and 83 coefficients are retained. A molecular-state
    qualifier identifies the terminal carrier used in the structural experiment, and
    the BioH construct qualifier separates the active, inactive and affinity-tagged
    assays. The main paper and original supplement provide gel time courses, controls
    and distinct constructs. The coordinate deposit and two K-12 reference sequences
    allow an end-to-end sequence comparison while exposing the inconsistent residue
    numbering and taxon labels.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  evidence_ids:
  - native
  - bioh-loaded-carrier
  - acpp-mature-sequence
  - bioh-reference-sequence
  - bioh-gel-assays
  - bioh-gatekeeping-order
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Retain the first-condensation finding. Narrow the carrier-state finding
    to unmeasured upstream states and hydroxy stereochemistry, while preserving the
    conditional formula checks and the disagreement between source annotations.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  evidence_ids:
  - native
  - bioh-loaded-carrier
  - acpp-mature-sequence
  - bioh-reference-sequence
  - bioh-gel-assays
  - bioh-gatekeeping-order
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  evidence_ids:
  - projection
findings:
- finding_id: first-condensation-enzyme
  issue_key: biotin-20261212-first-condensation-enzyme
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The first ACP condensation lacks a uniquely verified catalyst
  description: MetaCyc:RXN-11474 is represented with source-supported chemistry but
    no exact E. coli catalyst edge. The inspected sources exclude the older FabH assignment
    without identifying a unique FabB/F enzyme.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - bioh-loaded-carrier
  - acpp-mature-sequence
  - bioh-reference-sequence
  - bioh-gel-assays
  - bioh-gatekeeping-order
  - predecessor
  normalization_reason: A represented reaction and pathway-level genetic support do
    not establish an exact enzyme assignment.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/biotin-biosynthesis-i.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T094849Z-biotin-bacteria-causal-graph
    finding_id: first-condensation-enzyme
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-biotin-primary-followup
    finding_id: first-condensation-enzyme
- finding_id: generic-acp-formulas
  issue_key: biotin-20261212-generic-acp-formulas
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Unmeasured upstream ACP states and hydroxy stereochemistry remain unresolved
  description: The recovered structure resolves a C7 terminal methyl ester on a carrier
    whose sequence matches mature K-12 AcpP. A distinct biochemical preparation supplies
    measured binding and hydrolysis context for saturated C5/C7 carrier species. The
    4ETW taxon attribution and published versus deposited serine numbering are explicitly
    qualified. The seven historically proposed FAS intermediates and their hydroxy
    stereochemistry cannot all be assigned exact whole-state formulas from this terminal
    structure.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  field_paths:
  - participants
  - mechanistic_edges
  evidence_ids:
  - native
  - bioh-loaded-carrier
  - acpp-mature-sequence
  - bioh-reference-sequence
  - bioh-gel-assays
  - bioh-gatekeeping-order
  - predecessor
  normalization_reason: The C7 terminal carrier is directly observed in the trap and
    the prepared C5 carrier is assayed. The earlier conditional reactive-part balances
    are retained. Other carrier-state and stereochemical assignments still require
    their own measurements.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/biotin-biosynthesis-i.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T094849Z-biotin-bacteria-causal-graph
    finding_id: generic-acp-formulas
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-biotin-primary-followup
    finding_id: generic-acp-formulas
actions:
- action_id: resolve-first-condensation
  description: Inspect enzyme-specific E. coli first-condensation experiments, including
    any applicable complete reconstitution studies; add an assignment only if the
    exact substrate and protein identity are established.
  finding_ids:
  - first-condensation-enzyme
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/biotin-biosynthesis-i.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain inspected primary Methods, construct and substrate identity.
  - Write supported changes through native history and save a successor scientific
    review.
- action_id: ground-acp-formulas
  description: Seek direct identification of the earlier elongation intermediates,
    especially the hydroxy stereochemistry. Retain the structurally measured terminal
    carrier, the reference sequence crosswalk and the conditional calculations without
    transferring the terminal measurement to other states.
  finding_ids:
  - generic-acp-formulas
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/biotin-biosynthesis-i.yaml
    role: maintained pathway record
  acceptance_checks:
  - Exact chemical identity, stereochemistry and carrier-state mapping must be supported.
  - Do not invent formulas merely to force balance.
limitations:
- Identical mature sequence cannot establish the organism of origin of material in
  the crystal. The deposited taxon and the authors’ K-12 description differ.
- Upstream 3R intermediates, whole-carrier formulas across the route and the identity
  of a specific first-condensation catalyst remain unresolved.
- The binding gel, hydrolysis gel and sequential bioassay used distinct material.
  The structure describes a trapped substrate rather than a turnover event.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T011152Z-biotin-primary-followup
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
