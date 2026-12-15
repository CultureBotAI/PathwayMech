# Scientific successor review of myxochelin A and B biosynthesis

- Review: 20261215T214147Z-myxochelin-source-equations-and-carriers
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

All nine reactions now carry fully traced material roles. The 78 edges include 46 structured coefficients and retain 14 existing construct qualifiers. The separate 27.0 extraction and 27.1 equations support the nine directions. All 21 distinct reaction participants map to the selected source frame.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-8383 | data/pathways/myxochelin-a-and-b-biosynthesis.yaml | maintained | myxochelin A and B biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:PWY-8383 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:PWY-8383 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | MetaCyc:PWY-8383 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:PWY-8383 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:PWY-8383 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-8383 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-8383 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-8383 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:PWY-8383 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:PWY-8383 | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | MetaCyc:PWY-8383 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:PWY-8383.

All nine reactions now carry fully traced material roles. The 78 edges include 46 structured coefficients and retain 14 existing construct qualifiers. The separate 27.0 extraction and 27.1 equations support the nine directions. All 21 distinct reaction participants map to the selected source frame.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:PWY-8383.

The 27.1 source equations reproduce the full set of 22 consumed and 24 produced terms. The six issued carrier labels match the native classes. The 15 normalized small-molecule structures match the archived native formula, charge and full InChI. All 13 active ChEBI mappings match the issuing chemical statements. A and B retain distinct stereochemical and definitional caveats. The two MNXref aliases of one source equation count as one source observation. The release documentation distinguishes external descriptions and equations from normalized chemical data. The October extraction and independent checks retain exact 27.0 structure, membership and direction fields tied to the original hashes. The UniProt BioCyc cross-references independently corroborate all three monomer accessions used in mappings.

### Explicit predecessor finding reassessment

completeness: supported. Targets: MetaCyc:PWY-8383.

The independent-source acceptance criterion is met for the nine directions, 46 material roles, six carrier classes and 15 small-molecule identities. MetaCyc 27.1 equations and external descriptions agree with the 27.0 field extractions. The raw-byte availability of 27 earlier selected objects remains an archival limitation. Seven original chemical bodies were separately verified across the full lineage, including ATP and PROTON before the previous five recoveries.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:PWY-8383.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### native-originals: Independent versioned data now support all material roles and carrier-class identities

major / resolved / confirmed; issue key: myxochelin-bacteria-20261212-native-originals.

The independent-source acceptance criterion is met for the nine directions, 46 material roles, six carrier classes and 15 small-molecule identities. MetaCyc 27.1 equations and external descriptions agree with the 27.0 field extractions. The raw-byte availability of 27 earlier selected objects remains an archival limitation. Seven original chemical bodies were separately verified across the full lineage, including ATP and PROTON before the previous five recoveries.

Disposition: The graph uses independently inspectable source rows for every material role and distinct carrier class. The unavailable original files and remaining experimental uncertainty are separately documented.

## Recommended Actions And Acceptance Checks

### resolve-native-originals

Preserve the release-specific rows and historical field extractions for the 46 material roles and six carrier classes. An eventual recovery of additional original XML files can extend the archive. Retain the database-specific ordering and bounded carrier chemistry.

- Inspect exact original-source evidence and preserve organism, chemical and construct scope.
- Save supported changes through native history and a successor scientific assessment; do not infer source absence from failed retrieval.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/myxochelin-a-and-b-biosynthesis.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 78 top-level edges, 0 detailed contexts, and 62 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T054254Z-myxochelin-amp-oxoglutarate-source-followup/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The independent-source acceptance criterion is met for the nine directions, 46 material roles, six carrier classes and 15 small-molecule identities. MetaCyc 27.1 equations and external descriptions agree with the 27.0 field extractions. The raw-byte availability of 27 earlier selected objects remains an archival limitation. Seven original chemical bodies were separately verified across the full lineage, including ATP and PROTON before the previous five recoveries. |
| projection | Final generated record page and KGX export for MetaCyc:PWY-8383; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The 27.1 source equations reproduce the full set of 22 consumed and 24 produced terms. The six issued carrier labels match the native classes. The 15 normalized small-molecule structures match the archived native formula, charge and full InChI. All 13 active ChEBI mappings match the issuing chemical statements. A and B retain distinct stereochemical and definitional caveats. |
| external-equations | MetaNetX MNXref 4.5, https://www.metanetx.org/ftp/4.5/reac_xref.tsv; MetaCyc 27.1 headers and the paired exact identifiers for the nine source equations, column 3. | supports | All 22 inputs and 24 outputs occur once in the corresponding source equation. RXN-23314 runs from the printed right side toward the left. Each coefficient is one. |
| earlier-equation | MetaNetX MNXref 4.4, https://www.metanetx.org/ftp/4.4/reac_xref.tsv; Source MetaCyc 25.0, both DHBAMPLIG-RXN aliases, external equation column. | supports | The older table preserves the DHB adenylation equation. Only that frame of the nine occurs in this older table. |
| source-compounds | MetaNetX MNXref 4.5, https://www.metanetx.org/ftp/4.5/chem_xref.tsv; Verbatim MetaCyc 27.1 source descriptions for 21 exact compound frames including all six carrier classes. | supports | The six source classes have six distinct identifiers and the same labels as the maintained protein participants. The external source description of myxochelin B includes the 2S form. |
| chemical-properties | MetaNetX MNXref 4.5, https://www.metanetx.org/ftp/4.5/chem_prop.tsv; Normalized representative, InChI, formula and charge columns for all 21 source-linked compounds. | supports | All 15 small molecules have complete Standard InChIs. Carrier entries have incomplete formulas and display reactive structures. Myxochelin A has a stereospecific KEGG representative. |
| mnxref-fields | MetaNetX MNXref 4.5, https://www.metanetx.org/mnxdoc/mnxref.html; Release documentation for the third source columns and for the normalized property columns. | supports | The reaction cross-reference table preserves the external equation. The chemical cross-reference table preserves descriptions from the source. Formula, charge and structure in the property table describe normalized compounds. |
| archive-values | October MetaCyc 27.0 extraction; Source original receipts, full small-molecule InChIs, native directions, sides, member list and precursor link. | supports | The 27.0 extraction contains all 15 small-molecule structure strings. Its reaction and pathway fields agree with the independent archived audit. Its data values were read directly here. |
| archive-pathway-check | Independent October pathway and structure check; native_pathway, original_equations, chemical_structures and source_body_rehashes. | supports | The original checker recorded nine direct members, the external precursor and zero nested pathways, bound to the exact maintained pathway digest. It preserves the complete structures of A, B and aldehyde including the stereochemical limitation of CML. |
| issuing-chebi | ChEBI 255, http://purl.obolibrary.org/obo/chebi/255/chebi.owl; Pinned issuer chemical statements, structures, elemental formulas and charge fields. | supports | All 13 applied ChEBI endpoint mappings agree with the full native structure fields and normalized properties. ChEBI:31877 has unspecified stereochemistry. The structural comparison for B is independent of its inconsistent narrative definition. |

## Limits And Additional Notes

- The review is an agent scientific self-assessment.
- Twenty-seven of the previously selected source bodies remain unavailable as original bytes. Their relevant values have independent source or historical field coverage.
- Carrier formulas describe reactive scaffolds. The first amidated nitrogen and the physiological carrier-maturation enzyme remain unresolved. The source count gives formal stoichiometry.
- The 2008 main article was available at abstract level. The official supplement supplies separate experimental observations. Existing preparation qualifiers continue to delimit those observations.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-myxochelin-source-equations-and-carriers
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of myxochelin A and B biosynthesis
started_at: '2026-12-15T21:41:42.436852Z'
finished_at: '2026-12-15T21:41:47.405889Z'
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
summary: All nine reactions now carry fully traced material roles. The 78 edges include
  46 structured coefficients and retain 14 existing construct qualifiers. The separate
  27.0 extraction and 27.1 equations support the nine directions. All 21 distinct
  reaction participants map to the selected source frame.
source:
  git_revision: 7e93a88214a2a1c81f38f44eff803bf5368e6e35
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: c495577457528ccae271d3648fed8d33a6f695d29c10f37876f6f9ab7cb02a39
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 18d280aa3c0d9dc6d5b7c49419e117bc7b524739a0deba7835ab42a7b8ee80c2
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 01dac66c338590c04b9cdb43d6a148ceae7e189c0d6e703bfea5cad34f99b1b9
    role: context
  - path: data/pathways/myxochelin-a-and-b-biosynthesis.yaml
    sha256: 9d13abebef44b4b9ed527922e5a6f410eb1f6e5e713a6d8d6fd83f50f1bdf202
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261215T054254Z-myxochelin-amp-oxoglutarate-source-followup/review.yaml
    sha256: 962afa3779b618ae7d8d3d69d30c77a820c577ced808ebf7644975e9b91edb2c
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: d74a41ee95659b8c2beab578e29f63568b8dfe761f050faabde27c1c4a9f9856
    role: context
  - path: src/pathwaymech/reaction_mechanisms.py
    sha256: 6b9efe0e147ba6356fd7a686bbc8f6325902224f15bcf62ee08a974c37a28d07
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 6bb972fb00127699599edb26c21c5b5115dc5bbb8e20597e218c0e34fa5fba17
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: d34c1af555125f17f65b91beb47fd16d3ecf69cbaa7ebda5acbacf0d1d28077b
    role: context
targets:
- target_id: MetaCyc:PWY-8383
  path: data/pathways/myxochelin-a-and-b-biosynthesis.yaml
  label: myxochelin A and B biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/myxochelin-a-and-b-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-8383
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
  - MetaCyc:PWY-8383
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-8383
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-8383
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-8383
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-8383
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-8383
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-8383
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-8383
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-8383
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
  target_ids:
  - MetaCyc:PWY-8383
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-8383
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/myxochelin-a-and-b-biosynthesis.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: 9d13abebef44b4b9ed527922e5a6f410eb1f6e5e713a6d8d6fd83f50f1bdf202
  summary: The current native record has 78 top-level edges, 0 detailed contexts,
    and 62 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T054254Z-myxochelin-amp-oxoglutarate-source-followup/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: 962afa3779b618ae7d8d3d69d30c77a820c577ced808ebf7644975e9b91edb2c
  summary: The independent-source acceptance criterion is met for the nine directions,
    46 material roles, six carrier classes and 15 small-molecule identities. MetaCyc
    27.1 equations and external descriptions agree with the 27.0 field extractions.
    The raw-byte availability of 27 earlier selected objects remains an archival limitation.
    Seven original chemical bodies were separately verified across the full lineage,
    including ATP and PROTON before the previous five recoveries.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:PWY-8383
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  summary: Complete candidate projection reading and lossless comparison followed
    by every final residual and new history. Target KGX edges, nested contexts, evidence,
    qualifiers and coefficients match the native record; unrelated records and mappings
    remain unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings; implementation scope and source-access limits.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
  summary: The 27.1 source equations reproduce the full set of 22 consumed and 24
    produced terms. The six issued carrier labels match the native classes. The 15
    normalized small-molecule structures match the archived native formula, charge
    and full InChI. All 13 active ChEBI mappings match the issuing chemical statements.
    A and B retain distinct stereochemical and definitional caveats.
- evidence_id: external-equations
  kind: database
  reference: MetaNetX MNXref 4.5, https://www.metanetx.org/ftp/4.5/reac_xref.tsv
  locator: MetaCyc 27.1 headers and the paired exact identifiers for the nine source
    equations, column 3.
  snapshot_sha256: 7c845d7a93233ec97395a0b6c4e178ecf4cac229e465f3a2f013694ba1c16b3e
  support: supports
  summary: All 22 inputs and 24 outputs occur once in the corresponding source equation.
    RXN-23314 runs from the printed right side toward the left. Each coefficient is
    one.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: earlier-equation
  kind: database
  reference: MetaNetX MNXref 4.4, https://www.metanetx.org/ftp/4.4/reac_xref.tsv
  locator: Source MetaCyc 25.0, both DHBAMPLIG-RXN aliases, external equation column.
  snapshot_sha256: 2405641aecaf78f135dbdc1a2743ac8d9fa8ab8cb635831ce25ad0019e333f6e
  support: supports
  summary: The older table preserves the DHB adenylation equation. Only that frame
    of the nine occurs in this older table.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: source-compounds
  kind: database
  reference: MetaNetX MNXref 4.5, https://www.metanetx.org/ftp/4.5/chem_xref.tsv
  locator: Verbatim MetaCyc 27.1 source descriptions for 21 exact compound frames
    including all six carrier classes.
  snapshot_sha256: f8e54614102d62f32e70ba4c78c99648545a9890dc4e58f598aba4c3dec5a327
  support: supports
  summary: The six source classes have six distinct identifiers and the same labels
    as the maintained protein participants. The external source description of myxochelin
    B includes the 2S form.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: chemical-properties
  kind: database
  reference: MetaNetX MNXref 4.5, https://www.metanetx.org/ftp/4.5/chem_prop.tsv
  locator: Normalized representative, InChI, formula and charge columns for all 21
    source-linked compounds.
  snapshot_sha256: 5d03664381d0b95b81219b519452b05aae2572702dff8d88a405acb963ed575a
  support: supports
  summary: All 15 small molecules have complete Standard InChIs. Carrier entries have
    incomplete formulas and display reactive structures. Myxochelin A has a stereospecific
    KEGG representative.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: mnxref-fields
  kind: database
  reference: MetaNetX MNXref 4.5, https://www.metanetx.org/mnxdoc/mnxref.html
  locator: Release documentation for the third source columns and for the normalized
    property columns.
  snapshot_sha256: 2c4c0b583929710df598bb7c023f50aad6f567229fd937fd7c2aa46cd57f7294
  support: supports
  summary: The reaction cross-reference table preserves the external equation. The
    chemical cross-reference table preserves descriptions from the source. Formula,
    charge and structure in the property table describe normalized compounds.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: archive-values
  kind: record_content
  reference: October MetaCyc 27.0 extraction
  locator: Source original receipts, full small-molecule InChIs, native directions,
    sides, member list and precursor link.
  snapshot_sha256: d18732f616ab0b9cc006637f245673ecb5e2c502e3e9337d20362a443e2e7cbc
  support: supports
  summary: The 27.0 extraction contains all 15 small-molecule structure strings. Its
    reaction and pathway fields agree with the independent archived audit. Its data
    values were read directly here.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: archive-pathway-check
  kind: record_content
  reference: Independent October pathway and structure check
  locator: native_pathway, original_equations, chemical_structures and source_body_rehashes.
  snapshot_sha256: 78e49e611eb31230749e0e03fafeaf8e03a34d2f15f4920f5ef6019e832a9416
  support: supports
  summary: The original checker recorded nine direct members, the external precursor
    and zero nested pathways, bound to the exact maintained pathway digest. It preserves
    the complete structures of A, B and aldehyde including the stereochemical limitation
    of CML.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: issuing-chebi
  kind: database
  reference: ChEBI 255, http://purl.obolibrary.org/obo/chebi/255/chebi.owl
  locator: Pinned issuer chemical statements, structures, elemental formulas and charge
    fields.
  snapshot_sha256: b0ea5e9f2e9eb000ffd6106343cedafd039d9877edc3cffed5d295d9fba39d43
  support: supports
  summary: All 13 applied ChEBI endpoint mappings agree with the full native structure
    fields and normalized properties. ChEBI:31877 has unspecified stereochemistry.
    The structural comparison for B is independent of its inconsistent narrative definition.
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: All nine reactions now carry fully traced material roles. The 78 edges
    include 46 structured coefficients and retain 14 existing construct qualifiers.
    The separate 27.0 extraction and 27.1 equations support the nine directions. All
    21 distinct reaction participants map to the selected source frame.
  target_ids:
  - MetaCyc:PWY-8383
  evidence_ids:
  - native
  - external-equations
  - earlier-equation
  - source-compounds
  - chemical-properties
  - mnxref-fields
  - archive-values
  - archive-pathway-check
  - issuing-chebi
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The 27.1 source equations reproduce the full set of 22 consumed and 24
    produced terms. The six issued carrier labels match the native classes. The 15
    normalized small-molecule structures match the archived native formula, charge
    and full InChI. All 13 active ChEBI mappings match the issuing chemical statements.
    A and B retain distinct stereochemical and definitional caveats. The two MNXref
    aliases of one source equation count as one source observation. The release documentation
    distinguishes external descriptions and equations from normalized chemical data.
    The October extraction and independent checks retain exact 27.0 structure, membership
    and direction fields tied to the original hashes. The UniProt BioCyc cross-references
    independently corroborate all three monomer accessions used in mappings.
  target_ids:
  - MetaCyc:PWY-8383
  evidence_ids:
  - native
  - external-equations
  - earlier-equation
  - source-compounds
  - chemical-properties
  - mnxref-fields
  - archive-values
  - archive-pathway-check
  - issuing-chebi
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: supported
  summary: The independent-source acceptance criterion is met for the nine directions,
    46 material roles, six carrier classes and 15 small-molecule identities. MetaCyc
    27.1 equations and external descriptions agree with the 27.0 field extractions.
    The raw-byte availability of 27 earlier selected objects remains an archival limitation.
    Seven original chemical bodies were separately verified across the full lineage,
    including ATP and PROTON before the previous five recoveries.
  target_ids:
  - MetaCyc:PWY-8383
  evidence_ids:
  - native
  - external-equations
  - earlier-equation
  - source-compounds
  - chemical-properties
  - mnxref-fields
  - archive-values
  - archive-pathway-check
  - issuing-chebi
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - MetaCyc:PWY-8383
  evidence_ids:
  - projection
findings:
- finding_id: native-originals
  issue_key: myxochelin-bacteria-20261212-native-originals
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Independent versioned data now support all material roles and carrier-class
    identities
  description: The independent-source acceptance criterion is met for the nine directions,
    46 material roles, six carrier classes and 15 small-molecule identities. MetaCyc
    27.1 equations and external descriptions agree with the 27.0 field extractions.
    The raw-byte availability of 27 earlier selected objects remains an archival limitation.
    Seven original chemical bodies were separately verified across the full lineage,
    including ATP and PROTON before the previous five recoveries.
  target_ids:
  - MetaCyc:PWY-8383
  field_paths:
  - mechanistic_edges
  - references
  - description
  evidence_ids:
  - native
  - predecessor
  - external-equations
  - earlier-equation
  - source-compounds
  - chemical-properties
  - mnxref-fields
  - archive-values
  - archive-pathway-check
  - issuing-chebi
  normalization_reason: The graph uses independently inspectable source rows for every
    material role and distinct carrier class. The unavailable original files and remaining
    experimental uncertainty are separately documented.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/myxochelin-a-and-b-biosynthesis.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T201934Z-myxochelin-bacteria-causal-graph
    finding_id: native-originals
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T044629Z-myxochelin-chemical-source-correction
    finding_id: native-originals
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T054254Z-myxochelin-amp-oxoglutarate-source-followup
    finding_id: native-originals
  disposition_reason: The graph uses independently inspectable source rows for every
    material role and distinct carrier class. The unavailable original files and remaining
    experimental uncertainty are separately documented.
actions:
- action_id: resolve-native-originals
  description: Preserve the release-specific rows and historical field extractions
    for the 46 material roles and six carrier classes. An eventual recovery of additional
    original XML files can extend the archive. Retain the database-specific ordering
    and bounded carrier chemistry.
  finding_ids:
  - native-originals
  target_ids:
  - MetaCyc:PWY-8383
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/myxochelin-a-and-b-biosynthesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect exact original-source evidence and preserve organism, chemical and construct
    scope.
  - Save supported changes through native history and a successor scientific assessment;
    do not infer source absence from failed retrieval.
limitations:
- The review is an agent scientific self-assessment.
- Twenty-seven of the previously selected source bodies remain unavailable as original
  bytes. Their relevant values have independent source or historical field coverage.
- Carrier formulas describe reactive scaffolds. The first amidated nitrogen and the
  physiological carrier-maturation enzyme remain unresolved. The source count gives
  formal stoichiometry.
- The 2008 main article was available at abstract level. The official supplement supplies
  separate experimental observations. Existing preparation qualifiers continue to
  delimit those observations.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T054254Z-myxochelin-amp-oxoglutarate-source-followup
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
