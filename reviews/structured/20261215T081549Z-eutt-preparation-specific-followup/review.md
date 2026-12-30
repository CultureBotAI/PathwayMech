# Scientific successor review of ethanolamine utilization

- Review: 20261215T081549Z-eutt-preparation-specific-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T08:15:32.258766Z
- Finished UTC: 2026-12-15T08:15:49.692123Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 97-edge microbial ethanolamine graph retains five supported core reactions and an explicitly unresolved ancillary EutT equation. Three existing product edges gain preparation-specific primary evidence. Distinct phosphate and corrinoid assays strengthen product support without establishing a complete common donor/proton equation.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 8d6cf9390e1229d1d767885a862a0317e56c9789.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY0-1477 | data/pathways/ethanolamine-utilization.yaml | maintained | ethanolamine utilization |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:PWY0-1477 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:PWY0-1477 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/eutt-preparation1/kgx | passed | True | MetaCyc:PWY0-1477 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:PWY0-1477 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:PWY0-1477 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY0-1477 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY0-1477 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY0-1477 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:PWY0-1477 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:PWY0-1477 | 8405 passed, 3 skipped, 22 warnings in 2614.89s (0:43:34) |
| git diff --check | passed | True | MetaCyc:PWY0-1477 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:PWY0-1477.

The 97-edge microbial ethanolamine graph retains five supported core reactions and an explicitly unresolved ancillary EutT equation. Three existing product edges gain preparation-specific primary evidence. Distinct phosphate and corrinoid assays strengthen product support without establishing a complete common donor/proton equation.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:PWY0-1477.

The identified 2006 primary-paper mirror reports increased diphosphate and phosphate signals in a CHAPS-solubilized, approximately 70%-homogeneous Salmonella EutT preparation assayed with Ti(III)citrate. Residual ATP and triphosphate, unresolved contaminants and the chemically reduced Co(I) substrate preclude treating these observations as a complete net or a native Co(II)-donor experiment. The 2014 original full text independently identifies adenosylcobalamin from a homogeneous tag-cleaved EutT preparation using free flavin/Fre/NADH after corrinoid pre-reduction. The 2018 study, inspected as a permitted dissertation reprint, also shows positive Salmonella SeEutT control activity in the labeled Fre/FAD and FldA/Fpr Co(II) assays. These are scoped product and assay observations, not direct physiological donor assignments or measured native coefficients. All 97 top-level triples, coefficients and endpoint qualifiers remain preserved.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: MetaCyc:PWY0-1477.

The major eutt-ancillary-chemistry finding remains open with its original issue key. Newly inspected product evidence and the explicit ionic-state comparison narrow the outstanding work, but do not resolve the native generic donor states, proton count or a common preparation's complete stoichiometry. The new evidence also prevents overgeneralizing the weak 2006 FldA/Fpr response as a universal negative. The five core reactions and unchanged claims retain the complete predecessor's source-specific support and limitations.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:PWY0-1477.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### eutt-ancillary-chemistry: Ancillary EutT donor and ionic net remain unresolved despite stronger product evidence

major / open / confirmed; issue key: ethanolamine-20261213-eutt-ancillary-chemistry.

The new 2006 phosphate observations, 2014 free-flavin/Fre/NADH adenosylcobalamin assay and 2018 SeEutT donor-system controls concern distinct preparations. They do not jointly establish one complete net. RXN-19336 retains two product protons while the compared Rhea equation has three under generic carrier assumptions. The native PPI structure is diphosphate(3-) but its cross-reference denotes neutral diphosphoric acid. Exact physiological donor identity, carrier states and reconciled ancillary stoichiometry remain unresolved.

## Recommended Actions And Acceptance Checks

### resolve-eutt-ancillary-chemistry

Retain the explicit unresolved source equation while seeking source-specific substrate oxidation-state, donor-state, complete product and protonation evidence. A demonstrated alternative context must use one defensible preparation and distinguish formal balance from measured quantities. Do not combine the 2006 CHAPS/Ti(III), 2014 free-flavin/Fre/NADH and 2018 control preparations into a measured aggregate, or transfer Listeria triphosphate chemistry to Salmonella.

- Verify exact substrate oxidation state, donor state, product identity and protonation convention.
- Inspect primary preparation and assay evidence; do not substitute balanced Rhea chemistry for experimental specificity.
- Apply supported changes through native history and repeat required validation plus successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/ethanolamine-utilization.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 97 top-level edges, 0 detailed contexts, and 292 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261214T094411Z-ethanolamine-bacteria-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The major eutt-ancillary-chemistry finding remains open with its original issue key. Newly inspected product evidence and the explicit ionic-state comparison narrow the outstanding work, but do not resolve the native generic donor states, proton count or a common preparation's complete stoichiometry. The new evidence also prevents overgeneralizing the weak 2006 FldA/Fpr response as a universal negative. The five core reactions and unchanged claims retain the complete predecessor's source-specific support and limitations. |
| projection | Final generated record page and KGX export for MetaCyc:PWY0-1477; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/eutt-preparation1/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/eutt-preparation1/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records, authorities and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/eutt-preparation-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The identified 2006 primary-paper mirror reports increased diphosphate and phosphate signals in a CHAPS-solubilized, approximately 70%-homogeneous Salmonella EutT preparation assayed with Ti(III)citrate. Residual ATP and triphosphate, unresolved contaminants and the chemically reduced Co(I) substrate preclude treating these observations as a complete net or a native Co(II)-donor experiment. The 2014 original full text independently identifies adenosylcobalamin from a homogeneous tag-cleaved EutT preparation using free flavin/Fre/NADH after corrinoid pre-reduction. The 2018 study, inspected as a permitted dissertation reprint, also shows positive Salmonella SeEutT control activity in the labeled Fre/FAD and FldA/Fpr Co(II) assays. These are scoped product and assay observations, not direct physiological donor assignments or measured native coefficients. All 97 top-level triples, coefficients and endpoint qualifiers remain preserved. |
| primary | PMID:16636051; DOI:10.1074/jbc.M603069200; Identified primary-paper mirror captured as two unaltered web-rendered responses; main-paper lines 0-95. Methods and phosphate-product Results inspected, with interleaved-column and uninspected-figure limits preserved. | supports | The CHAPS/Ti(III) preparation reports increased diphosphate and phosphate with residual ATP and triphosphate. This supports product presence in that preparation without identifying a physiological donor, complete ionic stoichiometry or homogeneous-protein sufficiency. |
| free-flavin-assay | PMID:24336938; DOI:10.1128/JB.01304-13; Original PMC full text: Methods, in vitro adenosyltransferase assays; Results, free-dihydroflavin-supported adenosylation; Figure 2 product spectrum/caption. Complete extracted text read, including Methods, Results, tables and captions. | supports | Tag-cleaved LT2 JE6583 EutT expressed in BL21 supports adenosylcobalamin production using free flavin/Fre/NADH after Co(III)-to-Co(II) pre-reduction. Phosphate products, donor coefficient and a complete ionic net were not measured. |
| seutt-control-assays | PMID:30071718; DOI:10.1021/acs.biochem.8b00715; source:uga:5250; Costa2020 original institutional dissertation PDF, chapter 3 permitted reprint, printed65-106 complete text and bibliography. Printed103 Figure3.9 and printed104 Figure3.10 pixels inspected on PDF115-116; Methods printed73-74 and Results printed80-81. | supports | Figure3.9 shows positive SeEutT cobalamin control activity in both Fre/FAD and FldA/Fpr Co(II) conditions. The separate Co(I)/Ti(III) control and LmEutT triphosphate experiment remain distinct. Exact SeEutT preparation details, native donor assignment and full net stoichiometry are not established. |
| source-definition | MetaCyc:PPI; Exact native 27.2 original CML formula/charge, complete InChI and ChEBI cross-reference; source/catalog bindings and independently selected ChEBI properties in the curation report and source-revalidation.json. | supports | The original structure and formula HO7P2 with charge minus3 describe diphosphate(3-). Its CHEBI:29888 cross-reference denotes neutral acid; formula agreement with CHEBI:33019 does not silently replace the issued identity or resolve the native donor equation. |

## Limits And Additional Notes

- Agent self-review; no independent or human approval.
- The ancillary EutT equation remains evidence-limited, with unresolved native carrier/proton accounting and a PPI ionic-state cross-reference conflict.
- The 2006 main paper was inspected through an identified mirrored text rendering with interleaved columns. Its original PDF, figure pixels and supplemental Table 1s remain uninspected.
- The 2014 product spectrum supports adenosylcobalamin formation but does not measure a complete donor/phosphate net. Its tag-cleaved LT2 JE6583 preparation is distinct from the 2006 CHAPS preparation.
- The 2018 study was inspected as the permitted Costa2020 dissertation reprint. The original journal PDF was not acquired. Only Figures 3.9 and 3.10 were inspected visually; no exact rate or error metric is transcribed from the broken-axis control graph.
- The exact SeEutT control allele, tag boundaries, metal occupancy and auxiliary-protein sequences are not independently established by the inspected reprint. Detailed LmEutT preparation or phosphate chemistry is not transferred to that Salmonella control.
- Neither the weak 2006 FldA/Fpr result nor the positive 2018 control assay establishes a universal physiological donor claim.
- Co(I) versus Co(II) cobinamide behavior, proposed direct EutT-to-EAL transfer and the uninspected 2015 supporting experiments remain distinct limitations.
- All unchanged core-pathway, protein, shell, strain and compartment claims retain the immutable predecessor's claim-specific access and evidence scope. No universal flux, shell stoichiometry or growth requirement follows.
- Source objects and local catalog entries are verified. Latest recorded publication attempts remain pending; no new successful shared availability is claimed.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T081549Z-eutt-preparation-specific-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of ethanolamine utilization
started_at: '2026-12-15T08:15:32.258766Z'
finished_at: '2026-12-15T08:15:49.692123Z'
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
summary: The 97-edge microbial ethanolamine graph retains five supported core reactions
  and an explicitly unresolved ancillary EutT equation. Three existing product edges
  gain preparation-specific primary evidence. Distinct phosphate and corrinoid assays
  strengthen product support without establishing a complete common donor/proton equation.
source:
  git_revision: 8d6cf9390e1229d1d767885a862a0317e56c9789
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: db56ff7ab31244928e68075cc7f43fbff4e1bae2a436459ab84ed878b4e26fac
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 9e62dcdfb3e1d9453bceecf37abbf5e9d9eeaab5582d6b8e05226c0aea42ea7e
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: d17d8449012eff692edff30ac44decb859bca9e4b961d6c96f9fe408e7d5612a
    role: context
  - path: data/pathways/ethanolamine-utilization.yaml
    sha256: 9f35626956f4db80c02b7843ca5d3673acc1041d33e6c3e0d8f45aaa2c517843
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/eutt-preparation-followup.json
    sha256: 65d8f434481e35c2ae29feeb8e40b2184258641de76a00a9781a4310f5c9331a
    role: context
  - path: reviews/structured/20261214T094411Z-ethanolamine-bacteria-causal-graph/review.yaml
    sha256: 1043172f08c4bf25d6c73025edb73c9856413b3f0fef676d8daef6ed2fd7057b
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
- target_id: MetaCyc:PWY0-1477
  path: data/pathways/ethanolamine-utilization.yaml
  label: ethanolamine utilization
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ethanolamine-utilization.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY0-1477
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
  - MetaCyc:PWY0-1477
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY0-1477
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/eutt-preparation1/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/eutt-preparation1/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY0-1477
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY0-1477
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY0-1477
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY0-1477
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY0-1477
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY0-1477
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY0-1477
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 2614.89s (0:43:34)
  target_ids:
  - MetaCyc:PWY0-1477
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY0-1477
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/ethanolamine-utilization.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T08:15:49.692123Z'
  support: supports
  snapshot_sha256: 9f35626956f4db80c02b7843ca5d3673acc1041d33e6c3e0d8f45aaa2c517843
  summary: The current native record has 97 top-level edges, 0 detailed contexts,
    and 292 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261214T094411Z-ethanolamine-bacteria-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T08:15:49.692123Z'
  support: context_only
  snapshot_sha256: 1043172f08c4bf25d6c73025edb73c9856413b3f0fef676d8daef6ed2fd7057b
  summary: The major eutt-ancillary-chemistry finding remains open with its original
    issue key. Newly inspected product evidence and the explicit ionic-state comparison
    narrow the outstanding work, but do not resolve the native generic donor states,
    proton count or a common preparation's complete stoichiometry. The new evidence
    also prevents overgeneralizing the weak 2006 FldA/Fpr response as a universal
    negative. The five core reactions and unchanged claims retain the complete predecessor's
    source-specific support and limitations.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:PWY0-1477
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/eutt-preparation1/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/eutt-preparation1/final-output-checks.json
  accessed_at: '2026-12-15T08:15:49.692123Z'
  support: supports
  summary: Complete candidate projection reading and lossless comparison followed
    by every final residual and new history. Target KGX edges, nested contexts, evidence,
    qualifiers and coefficients match the native record; unrelated records, authorities
    and mappings remain unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/eutt-preparation-followup.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings; implementation scope and source-access limits.
  accessed_at: '2026-12-15T08:15:49.692123Z'
  support: supports
  snapshot_sha256: 65d8f434481e35c2ae29feeb8e40b2184258641de76a00a9781a4310f5c9331a
  summary: The identified 2006 primary-paper mirror reports increased diphosphate
    and phosphate signals in a CHAPS-solubilized, approximately 70%-homogeneous Salmonella
    EutT preparation assayed with Ti(III)citrate. Residual ATP and triphosphate, unresolved
    contaminants and the chemically reduced Co(I) substrate preclude treating these
    observations as a complete net or a native Co(II)-donor experiment. The 2014 original
    full text independently identifies adenosylcobalamin from a homogeneous tag-cleaved
    EutT preparation using free flavin/Fre/NADH after corrinoid pre-reduction. The
    2018 study, inspected as a permitted dissertation reprint, also shows positive
    Salmonella SeEutT control activity in the labeled Fre/FAD and FldA/Fpr Co(II)
    assays. These are scoped product and assay observations, not direct physiological
    donor assignments or measured native coefficients. All 97 top-level triples, coefficients
    and endpoint qualifiers remain preserved.
- evidence_id: primary
  kind: primary_source
  reference: PMID:16636051; DOI:10.1074/jbc.M603069200
  locator: Identified primary-paper mirror captured as two unaltered web-rendered
    responses; main-paper lines 0-95. Methods and phosphate-product Results inspected,
    with interleaved-column and uninspected-figure limits preserved.
  support: supports
  snapshot_sha256: d5561212095bb84ecdb95b6b6535022987774cc8f2ccc6285bf6eee3bf78f442
  summary: The CHAPS/Ti(III) preparation reports increased diphosphate and phosphate
    with residual ATP and triphosphate. This supports product presence in that preparation
    without identifying a physiological donor, complete ionic stoichiometry or homogeneous-protein
    sufficiency.
  accessed_at: '2026-12-15T08:15:49.692123Z'
- evidence_id: free-flavin-assay
  kind: primary_source
  reference: PMID:24336938; DOI:10.1128/JB.01304-13
  locator: 'Original PMC full text: Methods, in vitro adenosyltransferase assays;
    Results, free-dihydroflavin-supported adenosylation; Figure 2 product spectrum/caption.
    Complete extracted text read, including Methods, Results, tables and captions.'
  support: supports
  snapshot_sha256: 1dfda8826f6768be2ad2b0cde758b945f4e6b80017edd70486997bce09ce03e7
  summary: Tag-cleaved LT2 JE6583 EutT expressed in BL21 supports adenosylcobalamin
    production using free flavin/Fre/NADH after Co(III)-to-Co(II) pre-reduction. Phosphate
    products, donor coefficient and a complete ionic net were not measured.
  accessed_at: '2026-12-15T08:15:49.692123Z'
- evidence_id: seutt-control-assays
  kind: primary_source
  reference: PMID:30071718; DOI:10.1021/acs.biochem.8b00715; source:uga:5250
  locator: Costa2020 original institutional dissertation PDF, chapter 3 permitted
    reprint, printed65-106 complete text and bibliography. Printed103 Figure3.9 and
    printed104 Figure3.10 pixels inspected on PDF115-116; Methods printed73-74 and
    Results printed80-81.
  support: supports
  snapshot_sha256: 6ec9bb7877468799d1126e014d96da5cb3c6fc1632422265ad3f02730ddb71f5
  summary: Figure3.9 shows positive SeEutT cobalamin control activity in both Fre/FAD
    and FldA/Fpr Co(II) conditions. The separate Co(I)/Ti(III) control and LmEutT
    triphosphate experiment remain distinct. Exact SeEutT preparation details, native
    donor assignment and full net stoichiometry are not established.
  accessed_at: '2026-12-15T08:15:49.692123Z'
- evidence_id: source-definition
  kind: database
  reference: MetaCyc:PPI
  locator: Exact native 27.2 original CML formula/charge, complete InChI and ChEBI
    cross-reference; source/catalog bindings and independently selected ChEBI properties
    in the curation report and source-revalidation.json.
  support: supports
  snapshot_sha256: f05985a2eb421b0377d549dff696bd292908326a80e6f19b18a45a54bac40290
  summary: The original structure and formula HO7P2 with charge minus3 describe diphosphate(3-).
    Its CHEBI:29888 cross-reference denotes neutral acid; formula agreement with CHEBI:33019
    does not silently replace the issued identity or resolve the native donor equation.
  accessed_at: '2026-12-15T08:15:49.692123Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The 97-edge microbial ethanolamine graph retains five supported core reactions
    and an explicitly unresolved ancillary EutT equation. Three existing product edges
    gain preparation-specific primary evidence. Distinct phosphate and corrinoid assays
    strengthen product support without establishing a complete common donor/proton
    equation.
  target_ids:
  - MetaCyc:PWY0-1477
  evidence_ids:
  - native
  - primary
  - source-definition
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The identified 2006 primary-paper mirror reports increased diphosphate
    and phosphate signals in a CHAPS-solubilized, approximately 70%-homogeneous Salmonella
    EutT preparation assayed with Ti(III)citrate. Residual ATP and triphosphate, unresolved
    contaminants and the chemically reduced Co(I) substrate preclude treating these
    observations as a complete net or a native Co(II)-donor experiment. The 2014 original
    full text independently identifies adenosylcobalamin from a homogeneous tag-cleaved
    EutT preparation using free flavin/Fre/NADH after corrinoid pre-reduction. The
    2018 study, inspected as a permitted dissertation reprint, also shows positive
    Salmonella SeEutT control activity in the labeled Fre/FAD and FldA/Fpr Co(II)
    assays. These are scoped product and assay observations, not direct physiological
    donor assignments or measured native coefficients. All 97 top-level triples, coefficients
    and endpoint qualifiers remain preserved.
  target_ids:
  - MetaCyc:PWY0-1477
  evidence_ids:
  - native
  - primary
  - source-definition
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: The major eutt-ancillary-chemistry finding remains open with its original
    issue key. Newly inspected product evidence and the explicit ionic-state comparison
    narrow the outstanding work, but do not resolve the native generic donor states,
    proton count or a common preparation's complete stoichiometry. The new evidence
    also prevents overgeneralizing the weak 2006 FldA/Fpr response as a universal
    negative. The five core reactions and unchanged claims retain the complete predecessor's
    source-specific support and limitations.
  target_ids:
  - MetaCyc:PWY0-1477
  evidence_ids:
  - native
  - primary
  - source-definition
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - MetaCyc:PWY0-1477
  evidence_ids:
  - projection
findings:
- finding_id: eutt-ancillary-chemistry
  issue_key: ethanolamine-20261213-eutt-ancillary-chemistry
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Ancillary EutT donor and ionic net remain unresolved despite stronger product
    evidence
  description: The new 2006 phosphate observations, 2014 free-flavin/Fre/NADH adenosylcobalamin
    assay and 2018 SeEutT donor-system controls concern distinct preparations. They
    do not jointly establish one complete net. RXN-19336 retains two product protons
    while the compared Rhea equation has three under generic carrier assumptions.
    The native PPI structure is diphosphate(3-) but its cross-reference denotes neutral
    diphosphoric acid. Exact physiological donor identity, carrier states and reconciled
    ancillary stoichiometry remain unresolved.
  target_ids:
  - MetaCyc:PWY0-1477
  field_paths:
  - mechanistic_edges[eutt-equation-right-1]
  - mechanistic_edges[eutt-equation-right-2]
  - mechanistic_edges[eutt-equation-right-3]
  - mechanistic_edges[eutt-equation-right-5]
  - description
  evidence_ids:
  - native
  - primary
  - source-definition
  - predecessor
  normalization_reason: Preparation-specific product evidence does not validate all
    material coefficients, establish native electron transfer or make the distinct
    phosphate ion and acid exact aliases.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ethanolamine-utilization.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T094411Z-ethanolamine-bacteria-causal-graph
    finding_id: eutt-ancillary-chemistry
actions:
- action_id: resolve-eutt-ancillary-chemistry
  description: Retain the explicit unresolved source equation while seeking source-specific
    substrate oxidation-state, donor-state, complete product and protonation evidence.
    A demonstrated alternative context must use one defensible preparation and distinguish
    formal balance from measured quantities. Do not combine the 2006 CHAPS/Ti(III),
    2014 free-flavin/Fre/NADH and 2018 control preparations into a measured aggregate,
    or transfer Listeria triphosphate chemistry to Salmonella.
  finding_ids:
  - eutt-ancillary-chemistry
  target_ids:
  - MetaCyc:PWY0-1477
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ethanolamine-utilization.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify exact substrate oxidation state, donor state, product identity and protonation
    convention.
  - Inspect primary preparation and assay evidence; do not substitute balanced Rhea
    chemistry for experimental specificity.
  - Apply supported changes through native history and repeat required validation
    plus successor scientific review.
limitations:
- Agent self-review; no independent or human approval.
- The ancillary EutT equation remains evidence-limited, with unresolved native carrier/proton
  accounting and a PPI ionic-state cross-reference conflict.
- The 2006 main paper was inspected through an identified mirrored text rendering
  with interleaved columns. Its original PDF, figure pixels and supplemental Table
  1s remain uninspected.
- The 2014 product spectrum supports adenosylcobalamin formation but does not measure
  a complete donor/phosphate net. Its tag-cleaved LT2 JE6583 preparation is distinct
  from the 2006 CHAPS preparation.
- The 2018 study was inspected as the permitted Costa2020 dissertation reprint. The
  original journal PDF was not acquired. Only Figures 3.9 and 3.10 were inspected
  visually; no exact rate or error metric is transcribed from the broken-axis control
  graph.
- The exact SeEutT control allele, tag boundaries, metal occupancy and auxiliary-protein
  sequences are not independently established by the inspected reprint. Detailed LmEutT
  preparation or phosphate chemistry is not transferred to that Salmonella control.
- Neither the weak 2006 FldA/Fpr result nor the positive 2018 control assay establishes
  a universal physiological donor claim.
- Co(I) versus Co(II) cobinamide behavior, proposed direct EutT-to-EAL transfer and
  the uninspected 2015 supporting experiments remain distinct limitations.
- All unchanged core-pathway, protein, shell, strain and compartment claims retain
  the immutable predecessor's claim-specific access and evidence scope. No universal
  flux, shell stoichiometry or growth requirement follows.
- Source objects and local catalog entries are verified. Latest recorded publication
  attempts remain pending; no new successful shared availability is claimed.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T094411Z-ethanolamine-bacteria-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
