# Scientific successor review of nitrate reduction I (denitrification)

- Review: 20261215T143113Z-nitrate-denitrification-vectorial-equation-source
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T14:30:40.269880Z
- Finished UTC: 2026-12-15T14:31:13.280409Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The exact external source row for MetaCyc:RXN-11236 supplies coefficients 2 for reactant PROTON@CCO-IN and 2 for product PROTON@CCO-OUT. The two new native integer coefficients now project onto the two existing hydron edges. Keep native-source-gap open. One exact source-version discrepancy is narrowed to an evidenced change between the independently distributed MetaCyc 25.0 and 27.1 rows. The original 27.0 raw object and the broader source replay remain outstanding.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 55efc0b5d23d60b71dfcc3681438f9ff54771012.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:DENITRIFICATION-PWY | data/pathways/nitrate-reduction-i-denitrification.yaml | maintained | nitrate reduction I (denitrification) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:DENITRIFICATION-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:DENITRIFICATION-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx | passed | True | MetaCyc:DENITRIFICATION-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:DENITRIFICATION-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:DENITRIFICATION-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:DENITRIFICATION-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:DENITRIFICATION-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:DENITRIFICATION-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:DENITRIFICATION-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:DENITRIFICATION-PWY | 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43) |
| git diff --check | passed | True | MetaCyc:DENITRIFICATION-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:DENITRIFICATION-PWY.

The exact external source row for MetaCyc:RXN-11236 supplies coefficients 2 for reactant PROTON@CCO-IN and 2 for product PROTON@CCO-OUT. The two new native integer coefficients now project onto the two existing hydron edges. Keep native-source-gap open. One exact source-version discrepancy is narrowed to an evidenced change between the independently distributed MetaCyc 25.0 and 27.1 rows. The original 27.0 raw object and the broader source replay remain outstanding.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:DENITRIFICATION-PWY.

The exact external source row for MetaCyc:RXN-11236 supplies coefficients 2 for reactant PROTON@CCO-IN and 2 for product PROTON@CCO-OUT. The two new native integer coefficients now project onto the two existing hydron edges. The source resource and upstream versions were read in both release headers and the two source aliases independently re-extracted at their original line numbers. MNXref 4.5 documentation defines column 3 as the external-source equation. The current Rhea cross-reference for the exact identifier is unsided; it cannot verify the proton placements. The left-to-right pathway traversal is separately inherited from the native source.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: MetaCyc:DENITRIFICATION-PWY.

Keep native-source-gap open. One exact source-version discrepancy is narrowed to an evidenced change between the independently distributed MetaCyc 25.0 and 27.1 rows. The original 27.0 raw object and the broader source replay remain outstanding.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:DENITRIFICATION-PWY.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### native-source-gap: Later MetaCyc release corroborates the vectorial proton counts; historical source replay remains incomplete

major / open / confirmed; issue key: denitrification-20261213-source-version-gap.

Keep native-source-gap open. One exact source-version discrepancy is narrowed to an evidenced change between the independently distributed MetaCyc 25.0 and 27.1 rows. The original 27.0 raw object and the broader source replay remain outstanding. The exact original 27.0 XML remains unrecovered. The 27.1 projection corroborates the signed sided terms in the earlier 27.0 author projection. It does not recover all 24 historical bodies or demonstrate taxon-specific rates, native proton pumping, or physiological coupling stoichiometry.

## Recommended Actions And Acceptance Checks

### resolve-native-source-gap

Retain the independently located 25.0 and 27.1 source rows and the two now corroborated formal proton coefficients. Remaining work includes recovering the original 27.0 bodies or obtaining documented successors for the other assertions. Separate future biological evidence would be required for organism-specific proton coupling.

- Preserve exact source versions, organism and preparation boundaries; do not replace unavailable originals with older snapshots without documenting changes.
- Save supported record changes through native history, run required gates, inspect generated projections and persist a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/nitrate-reduction-i-denitrification.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 75 top-level edges, 0 detailed contexts, and 73 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261214T171951Z-denitrification-pao1-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Keep native-source-gap open. One exact source-version discrepancy is narrowed to an evidenced change between the independently distributed MetaCyc 25.0 and 27.1 rows. The original 27.0 raw object and the broader source replay remain outstanding. |
| projection | Final generated record page and KGX export for MetaCyc:DENITRIFICATION-PWY; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The exact external source row for MetaCyc:RXN-11236 supplies coefficients 2 for reactant PROTON@CCO-IN and 2 for product PROTON@CCO-OUT. The two new native integer coefficients now project onto the two existing hydron edges. |
| metacyc-27-1-row | MetaCyc:RXN-11236; MNXref 4.5 reac_xref.tsv original lines 181–183, 383788–383789. Field 3 in metacycR:RXN-11236 and its exact alias, external reaction MNXR196586. | supports | The MetaCyc 27.1 source row downloaded 2024-02-28 gives two internal reactant protons and two external product protons. The two prefix aliases describe the same observation. |
| metacyc-25-0-row | MetaCyc:RXN-11236; MNXref 4.4 reac_xref.tsv original lines 175–177, 87943–87944. Field 3 in metacycR:RXN-11236, external reaction MNXR116791. | supports | As distributed in MNXref 4.4, the MetaCyc 25.0 source equation for the same identifier omits both proton terms. The source version header reports download on 2021-06-03. |
| mnx-source-convention | MetaNetX MNXref release 4.5; Issuer documentation, Reactions/Data source version table and reac_xref.tsv column 3; independently checked against the source equation under Similar chemical equations in external resources in the MNXR196586 detail page. | supports | MetaNetX identifies its reaction input as MetaCyc 27.1. Field 3 reproduces the external-resource equation, distinct from the compartmentalized and undirected MNXref reconciliation in reac_prop.tsv. |
| metacyc-22-5-xml | MetaCyc:RXN-11236; MetaCyc PGDB 22.5 ptools-xml, /Reaction/left/Compound and /Reaction/right/Compound sets. | supports | The older original XML likewise has no explicit protons. It is a genuine version comparator. |
| metacyc-27-manifest | MetaCyc:RXN-11236; Historical source manifest, accepted object with 5,828 bytes and SHA-256 6da8edb0079cd32cee8668e80f6af61602c5c18dddd38e5d812fe3421dbae047. Corresponding preserved original projection identifies /Reaction/left[3] and /Reaction/right[2]. | supports | The digest and two historical projections remain traceable. A fresh replay of the complete 27.0 XML needs the original bytes. |
| rhea-net-mapping | RHEA:56147; Rhea SPARQL exact rdfs:seeAlso http://identifiers.org/biocyc/METACYC:RXN-11236; returned rh:56147 and rh:equation. | supports | The linked bidirectional Rhea equation is unsided and omits explicit protons. It supports only a compartment-collapsed comparison. |

## Limits And Additional Notes

- This scientific self-review used the applied record. The regenerated pathway page and KGX export were checked, and the required repository checks passed.
- The exact original 27.0 XML remains unrecovered. The 27.1 projection corroborates the signed sided terms in the earlier 27.0 author projection. It does not recover all 24 historical bodies or demonstrate taxon-specific rates, native proton pumping, or physiological coupling stoichiometry.
- Both MNXref source rows use an undirected arrow and report carrier compartment conventions. The two proton terms alone are transferred onto the existing left-to-right formal pathway traversal. The earliest release that introduced the change is undetermined.
- This source-only follow-up adds no organism-specific physiological or protein evidence.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T143113Z-nitrate-denitrification-vectorial-equation-source
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of nitrate reduction I (denitrification)
started_at: '2026-12-15T14:30:40.269880Z'
finished_at: '2026-12-15T14:31:13.280409Z'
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
summary: The exact external source row for MetaCyc:RXN-11236 supplies coefficients
  2 for reactant PROTON@CCO-IN and 2 for product PROTON@CCO-OUT. The two new native
  integer coefficients now project onto the two existing hydron edges. Keep native-source-gap
  open. One exact source-version discrepancy is narrowed to an evidenced change between
  the independently distributed MetaCyc 25.0 and 27.1 rows. The original 27.0 raw
  object and the broader source replay remain outstanding.
source:
  git_revision: 55efc0b5d23d60b71dfcc3681438f9ff54771012
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 38dc8dd0f81b9809c1825bdf76c95073783616eaaffd4b5466e46342bbf9af97
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: e51da6a8a7b52f3eb58b316a5f4ce1e3582dad89180e97674028061bd132f2c0
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: a22108341dfec5720b243e7ee1b1750bc8ecbda1f953d9929648eb5cffe0b67c
    role: context
  - path: data/pathways/nitrate-reduction-i-denitrification.yaml
    sha256: 3834caf0b9bd1a3f4bb81d00770366ec7e36c0df2cd9237ea941e1ec0d5869e0
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
    sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
    role: context
  - path: reviews/structured/20261214T171951Z-denitrification-pao1-causal-graph/review.yaml
    sha256: 9bd697c423d021addebe1400cdd897b842fdf83879064176d75c4bb6ed72b572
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
- target_id: MetaCyc:DENITRIFICATION-PWY
  path: data/pathways/nitrate-reduction-i-denitrification.yaml
  label: nitrate reduction I (denitrification)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nitrate-reduction-i-denitrification.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:DENITRIFICATION-PWY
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
  - MetaCyc:DENITRIFICATION-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:DENITRIFICATION-PWY
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:DENITRIFICATION-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:DENITRIFICATION-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:DENITRIFICATION-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:DENITRIFICATION-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:DENITRIFICATION-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:DENITRIFICATION-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:DENITRIFICATION-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43)
  target_ids:
  - MetaCyc:DENITRIFICATION-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:DENITRIFICATION-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/nitrate-reduction-i-denitrification.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: 3834caf0b9bd1a3f4bb81d00770366ec7e36c0df2cd9237ea941e1ec0d5869e0
  summary: The current native record has 75 top-level edges, 0 detailed contexts,
    and 73 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261214T171951Z-denitrification-pao1-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: context_only
  snapshot_sha256: 9bd697c423d021addebe1400cdd897b842fdf83879064176d75c4bb6ed72b572
  summary: Keep native-source-gap open. One exact source-version discrepancy is narrowed
    to an evidenced change between the independently distributed MetaCyc 25.0 and
    27.1 rows. The original 27.0 raw object and the broader source replay remain outstanding.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:DENITRIFICATION-PWY
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  summary: Complete candidate projection reading and lossless comparison followed
    by every final residual and new history. Target KGX edges, nested contexts, evidence,
    qualifiers and coefficients match the native record; unrelated records and mappings
    remain unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings; implementation scope and source-access limits.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
  summary: The exact external source row for MetaCyc:RXN-11236 supplies coefficients
    2 for reactant PROTON@CCO-IN and 2 for product PROTON@CCO-OUT. The two new native
    integer coefficients now project onto the two existing hydron edges.
- evidence_id: metacyc-27-1-row
  kind: primary_source
  reference: MetaCyc:RXN-11236
  locator: MNXref 4.5 reac_xref.tsv original lines 181–183, 383788–383789. Field 3
    in metacycR:RXN-11236 and its exact alias, external reaction MNXR196586.
  support: supports
  snapshot_sha256: 79fd75799e4475c5ec1905dccaf363b1840544e31512ba935ed5a82d436fbdc0
  summary: The MetaCyc 27.1 source row downloaded 2024-02-28 gives two internal reactant
    protons and two external product protons. The two prefix aliases describe the
    same observation.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: metacyc-25-0-row
  kind: primary_source
  reference: MetaCyc:RXN-11236
  locator: MNXref 4.4 reac_xref.tsv original lines 175–177, 87943–87944. Field 3 in
    metacycR:RXN-11236, external reaction MNXR116791.
  support: supports
  snapshot_sha256: f3bbf6ab8d15387cfc08d3bb509fa8d318442335a19d2e3b2c37d30c313c4b01
  summary: As distributed in MNXref 4.4, the MetaCyc 25.0 source equation for the
    same identifier omits both proton terms. The source version header reports download
    on 2021-06-03.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: mnx-source-convention
  kind: primary_source
  reference: MetaNetX MNXref release 4.5
  locator: Issuer documentation, Reactions/Data source version table and reac_xref.tsv
    column 3; independently checked against the source equation under Similar chemical
    equations in external resources in the MNXR196586 detail page.
  support: supports
  snapshot_sha256: 2c4c0b583929710df598bb7c023f50aad6f567229fd937fd7c2aa46cd57f7294
  summary: MetaNetX identifies its reaction input as MetaCyc 27.1. Field 3 reproduces
    the external-resource equation, distinct from the compartmentalized and undirected
    MNXref reconciliation in reac_prop.tsv.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: metacyc-22-5-xml
  kind: primary_source
  reference: MetaCyc:RXN-11236
  locator: MetaCyc PGDB 22.5 ptools-xml, /Reaction/left/Compound and /Reaction/right/Compound
    sets.
  support: supports
  snapshot_sha256: 206b59b7588c420291a8a00b925b360eab55189fb11f59fe566c07b321f2c360
  summary: The older original XML likewise has no explicit protons. It is a genuine
    version comparator.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: metacyc-27-manifest
  kind: primary_source
  reference: MetaCyc:RXN-11236
  locator: Historical source manifest, accepted object with 5,828 bytes and SHA-256
    6da8edb0079cd32cee8668e80f6af61602c5c18dddd38e5d812fe3421dbae047. Corresponding
    preserved original projection identifies /Reaction/left[3] and /Reaction/right[2].
  support: supports
  snapshot_sha256: d252e7352357011a8ac9bdb78881358c6d73c2868e545f4c6ef2f9f61b4c8e4e
  summary: The digest and two historical projections remain traceable. A fresh replay
    of the complete 27.0 XML needs the original bytes.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: rhea-net-mapping
  kind: primary_source
  reference: RHEA:56147
  locator: Rhea SPARQL exact rdfs:seeAlso http://identifiers.org/biocyc/METACYC:RXN-11236;
    returned rh:56147 and rh:equation.
  support: supports
  snapshot_sha256: 085dc16bc6943183c8229b19d3c57ee2728589c9a183e0efffb781ae7ce78d41
  summary: The linked bidirectional Rhea equation is unsided and omits explicit protons.
    It supports only a compartment-collapsed comparison.
  accessed_at: '2026-12-15T14:31:13.280409Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The exact external source row for MetaCyc:RXN-11236 supplies coefficients
    2 for reactant PROTON@CCO-IN and 2 for product PROTON@CCO-OUT. The two new native
    integer coefficients now project onto the two existing hydron edges. Keep native-source-gap
    open. One exact source-version discrepancy is narrowed to an evidenced change
    between the independently distributed MetaCyc 25.0 and 27.1 rows. The original
    27.0 raw object and the broader source replay remain outstanding.
  target_ids:
  - MetaCyc:DENITRIFICATION-PWY
  evidence_ids:
  - native
  - metacyc-27-1-row
  - metacyc-25-0-row
  - mnx-source-convention
  - metacyc-22-5-xml
  - metacyc-27-manifest
  - rhea-net-mapping
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The exact external source row for MetaCyc:RXN-11236 supplies coefficients
    2 for reactant PROTON@CCO-IN and 2 for product PROTON@CCO-OUT. The two new native
    integer coefficients now project onto the two existing hydron edges. The source
    resource and upstream versions were read in both release headers and the two source
    aliases independently re-extracted at their original line numbers. MNXref 4.5
    documentation defines column 3 as the external-source equation. The current Rhea
    cross-reference for the exact identifier is unsided; it cannot verify the proton
    placements. The left-to-right pathway traversal is separately inherited from the
    native source.
  target_ids:
  - MetaCyc:DENITRIFICATION-PWY
  evidence_ids:
  - native
  - metacyc-27-1-row
  - metacyc-25-0-row
  - mnx-source-convention
  - metacyc-22-5-xml
  - metacyc-27-manifest
  - rhea-net-mapping
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: Keep native-source-gap open. One exact source-version discrepancy is narrowed
    to an evidenced change between the independently distributed MetaCyc 25.0 and
    27.1 rows. The original 27.0 raw object and the broader source replay remain outstanding.
  target_ids:
  - MetaCyc:DENITRIFICATION-PWY
  evidence_ids:
  - native
  - metacyc-27-1-row
  - metacyc-25-0-row
  - mnx-source-convention
  - metacyc-22-5-xml
  - metacyc-27-manifest
  - rhea-net-mapping
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - MetaCyc:DENITRIFICATION-PWY
  evidence_ids:
  - projection
findings:
- finding_id: native-source-gap
  issue_key: denitrification-20261213-source-version-gap
  category: provenance
  severity: major
  status: open
  certainty: confirmed
  title: Later MetaCyc release corroborates the vectorial proton counts; historical
    source replay remains incomplete
  description: Keep native-source-gap open. One exact source-version discrepancy is
    narrowed to an evidenced change between the independently distributed MetaCyc
    25.0 and 27.1 rows. The original 27.0 raw object and the broader source replay
    remain outstanding. The exact original 27.0 XML remains unrecovered. The 27.1
    projection corroborates the signed sided terms in the earlier 27.0 author projection.
    It does not recover all 24 historical bodies or demonstrate taxon-specific rates,
    native proton pumping, or physiological coupling stoichiometry.
  target_ids:
  - MetaCyc:DENITRIFICATION-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nitrate-reduction-i-denitrification.yaml
    role: maintained pathway record
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - predecessor
  - metacyc-27-1-row
  - metacyc-25-0-row
  - mnx-source-convention
  - metacyc-22-5-xml
  - metacyc-27-manifest
  - rhea-net-mapping
  normalization_reason: Give the two hydron edges machine-readable coefficients of
    two. Preserve the source-release distinction and the original XML digest, and
    treat the cross-reference row as formal chemistry.
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T171951Z-denitrification-pao1-causal-graph
    finding_id: native-source-gap
actions:
- action_id: resolve-native-source-gap
  description: Retain the independently located 25.0 and 27.1 source rows and the
    two now corroborated formal proton coefficients. Remaining work includes recovering
    the original 27.0 bodies or obtaining documented successors for the other assertions.
    Separate future biological evidence would be required for organism-specific proton
    coupling.
  finding_ids:
  - native-source-gap
  target_ids:
  - MetaCyc:DENITRIFICATION-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nitrate-reduction-i-denitrification.yaml
    role: maintained pathway record
  acceptance_checks:
  - Preserve exact source versions, organism and preparation boundaries; do not replace
    unavailable originals with older snapshots without documenting changes.
  - Save supported record changes through native history, run required gates, inspect
    generated projections and persist a successor scientific assessment.
limitations:
- This scientific self-review used the applied record. The regenerated pathway page
  and KGX export were checked, and the required repository checks passed.
- The exact original 27.0 XML remains unrecovered. The 27.1 projection corroborates
  the signed sided terms in the earlier 27.0 author projection. It does not recover
  all 24 historical bodies or demonstrate taxon-specific rates, native proton pumping,
  or physiological coupling stoichiometry.
- Both MNXref source rows use an undirected arrow and report carrier compartment conventions.
  The two proton terms alone are transferred onto the existing left-to-right formal
  pathway traversal. The earliest release that introduced the change is undetermined.
- This source-only follow-up adds no organism-specific physiological or protein evidence.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T171951Z-denitrification-pao1-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
