# Scientific successor review of benzoyl-CoA degradation I (aerobic)

- Review: 20261215T214147Z-benzoyl-lb400-chromosomal-aldh
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The LB400 Q13WK4 assignment to the CoA-linked semialdehyde reaction is now marked as a prediction. The KB740 preparation supplies the direct native-substrate oxidation result. The 68-edge graph retains the separate KB740 tracer evidence for lower intermediates.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-1361 | data/pathways/benzoyl-coa-degradation-i-aerobic.yaml | maintained | benzoyl-CoA degradation I (aerobic) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:PWY-1361 | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | MetaCyc:PWY-1361 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:PWY-1361.

The LB400 Q13WK4 assignment to the CoA-linked semialdehyde reaction is now marked as a prediction. The KB740 preparation supplies the direct native-substrate oxidation result. The 68-edge graph retains the separate KB740 tracer evidence for lower intermediates.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:PWY-1361.

The LB400 Bxe_A1420 submitted name and the original author’s pathway interpretation support a prediction for RHEA:25392. With propionaldehyde, the purified LB400 enzyme had turnover numbers of 26.8 per minute with NAD+ and 161 per minute with NADP+. The separate KB740 preparation oxidized the pathway substrate, and the lower-intermediate tracer and sequence observations retain their strain and preparation scope. The Bains dissertation identifies Chapter 4 as adapted from the 2008 article. Methods and Table 5 identify the untested native CoA semialdehyde. The comparative cofactor kinetics in Table 6 were measured with propionaldehyde. The 2VRO coordinate file identifies both Q13WK4 chains and bound NADPH and polyethylene glycol models. The earlier primary reports and source assignments retain their original scopes.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: MetaCyc:PWY-1361.

KB740 extracts yield the trans enoyl and 3-hydroxyadipyl intermediates. The cis enoyl NMR measurement in the 2001 paper used the thermophile comparator. The open-chain product’s absolute configuration and order of formation relative to the lactone remain uncertain. ORF 14 has sequence support. Lower isomerase, hydratase, dehydrogenase and thiolase activities remain unassigned to directly tested KB740 catalysts. The added LB400 experiments address the upper aldehyde-dehydrogenase step. They supply no direct evidence for the four lower KB740 assignments. The LB400 substrate prediction preserves that distinction in the exported relationship.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:PWY-1361.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### box-lower-catalysts: KB740 tracer products and an ORF 14 candidate narrow the four unresolved lower Box enzyme assignments

major / open / confirmed; issue key: box-20261212-kb740-lower-catalysts.

KB740 extracts yield the trans enoyl and 3-hydroxyadipyl intermediates. The cis enoyl NMR measurement in the 2001 paper used the thermophile comparator. The open-chain product’s absolute configuration and order of formation relative to the lactone remain uncertain. ORF 14 has sequence support. Lower isomerase, hydratase, dehydrogenase and thiolase activities remain unassigned to directly tested KB740 catalysts. The separately curated LB400 protein concerns step three and leaves these lower assignments open.

## Recommended Actions And Acceptance Checks

### verify-box-lower-catalysts

Retain the predecessor action for direct activity or genetic evidence on each lower enzyme. Preserve the observed KB740 intermediates, the possible interconversion during workup and the ORF 14 homology prediction as distinct observations.

- Verify enzyme identity, strain, reaction substrates/products and primary assay or genetic evidence for each proposed lower activity.
- Keep KB740, EbN1, CIB and LB400 evidence separate and save any supported change through native history with a successor assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/benzoyl-coa-degradation-i-aerobic.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 68 top-level edges, 0 detailed contexts, and 76 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T143113Z-benzoyl-aerobic-kb740-isotope-products/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | KB740 extracts yield the trans enoyl and 3-hydroxyadipyl intermediates. The cis enoyl NMR measurement in the 2001 paper used the thermophile comparator. The open-chain product’s absolute configuration and order of formation relative to the lactone remain uncertain. ORF 14 has sequence support. Lower isomerase, hydratase, dehydrogenase and thiolase activities remain unassigned to directly tested KB740 catalysts. The added LB400 experiments address the upper aldehyde-dehydrogenase step. They supply no direct evidence for the four lower KB740 assignments. The LB400 substrate prediction preserves that distinction in the exported relationship. |
| projection | Final generated record page and KGX export for MetaCyc:PWY-1361; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The LB400 Bxe_A1420 submitted name and the original author’s pathway interpretation support a prediction for RHEA:25392. With propionaldehyde, the purified LB400 enzyme had turnover numbers of 26.8 per minute with NAD+ and 161 per minute with NADP+. The separate KB740 preparation oxidized the pathway substrate, and the lower-intermediate tracer and sequence observations retain their strain and preparation scope. |
| kb740-trans-product | PMID:11306574; Zaar et al., JBC 276, p. 24997 bacterial cultures; p. 25000 Fig. 4A; p. 25001 Table II compound 20 H-2 and text; p. 25002 separate thermophile experiment. | supports | The 2001 paper names KB740 and prints DSM6869. KB740 extract product 2 had H-2 at 6.10 ppm and a 15 Hz coupling, supporting trans-2,3-dehydroadipyl-CoA. Under the separate thermophile conditions, product 4 had 7 Hz couplings supporting the cis-3,4 assignment. |
| kb740-hydroxy-product | PMID:11306574; Zaar et al., pp. 25000–25001, KB740 product fraction 1, Table II compounds 21 and 22 and Results; pp. 25003–25004 Fig. 8 and discussion. | supports | KB740 fraction 1 contained 3-hydroxyadipyl-CoA and a tentatively assigned 3,6-lactone in an estimated 1:2 open-chain-to-lactone ratio after isolation. The two possible routes and C3 absolute configuration were unresolved by the reported experiment. |
| kb740-orf14 | PMID:12399500; Gescher et al., J. Bacteriol. 184, Table 4, ORF 14 and following thiolase comparison row; Results on the predicted ORF 14 product. | supports | The authors identify ORF 14 as a candidate based on sequence similarity. Table 4 includes a 68% identity comparison to the Acinetobacter thiolase. The KB740 ORF was not assayed for catalytic activity in this study. |
| lb400-source-name | UniProtKB:Q13WK4; Original unreviewed entry 124, sequence 1. Source submission, Bxe_A1420 locus, organism and protein name. | supports | The deposited name assigns the LB400 chromosomal protein to semialdehyde oxidation at source-annotation scope. |
| lb400-primary | hdl:1828/3640 https://hdl.handle.net/1828/3640; Author dissertation, chapter 4 pp. 72–87, especially Methods pp. 73–74, Tables 5–6 p. 77 and the cofactor density description on pp. 83–85. | supports | The CoA semialdehyde was untested. With propionaldehyde the Km was 40.0 µM for NADP+ and 501 µM for NAD+. Heptaldehyde had the highest reported efficiency in the aldehyde panel. |
| lb400-structure | DOI:10.2210/pdb2vro/pdb https://www.rcsb.org/structure/2VRO; Original wwPDB mmCIF. _struct_ref, _struct_ref_seq, _refine.ls_d_res_high, _pdbx_entity_nonpoly and _atom_site. | supports | Both deposited chains align to Q13WK4. The 1.60 Å model contains NDP and ETE or P6G fragments. It does not model the native aldehyde. |
| lb400-paper | PMID:18462753 https://doi.org/10.1016/j.jmb.2008.04.031; Indexed original author abstract, compound preference and NADPH-bound structural model. | supports | The abstract reports a preference for linear aldehydes and NADP+. The author chapter specifies the individual substrates used. |

## Limits And Additional Notes

- The native source equation retains the (3S) hydroxy product. The tracer experiment measured the carbon skeleton without assigning C3 absolute configuration. The final thiolysis was outside this product measurement.
- The 2001 authors print DSM6869 for KB740. The issuer identifier discrepancy, separate CIB regulatory evidence, EbN1 context and remaining historical-access gaps retain the predecessor boundaries.
- The 2008 study was inspected through an author-adapted dissertation chapter, the indexed article abstract and its original structure deposit. The deposited NADPH model includes weak density in the nicotinamide region.
- The LB400 study used non-CoA aldehydes in its kinetic assays. Direct native-substrate measurements on the A. evansii preparation remain organism-specific.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-benzoyl-lb400-chromosomal-aldh
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of benzoyl-CoA degradation I (aerobic)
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
verdict: needs_curation
scientific_review: true
summary: The LB400 Q13WK4 assignment to the CoA-linked semialdehyde reaction is now
  marked as a prediction. The KB740 preparation supplies the direct native-substrate
  oxidation result. The 68-edge graph retains the separate KB740 tracer evidence for
  lower intermediates.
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
  - path: data/pathways/benzoyl-coa-degradation-i-aerobic.yaml
    sha256: b33bc6d167c48fb6ea3c11adfd5dd2c78b909834d12cb5424c42cbb0f3f6a80a
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261215T143113Z-benzoyl-aerobic-kb740-isotope-products/review.yaml
    sha256: 4307a1ae112b2c020a5e6fc7c65c09bd18fde77893f3dfc69dc67929b3ff9cb0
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
- target_id: MetaCyc:PWY-1361
  path: data/pathways/benzoyl-coa-degradation-i-aerobic.yaml
  label: benzoyl-CoA degradation I (aerobic)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-i-aerobic.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-1361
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
  - MetaCyc:PWY-1361
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
  target_ids:
  - MetaCyc:PWY-1361
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-1361
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/benzoyl-coa-degradation-i-aerobic.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: b33bc6d167c48fb6ea3c11adfd5dd2c78b909834d12cb5424c42cbb0f3f6a80a
  summary: The current native record has 68 top-level edges, 0 detailed contexts,
    and 76 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T143113Z-benzoyl-aerobic-kb740-isotope-products/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: 4307a1ae112b2c020a5e6fc7c65c09bd18fde77893f3dfc69dc67929b3ff9cb0
  summary: KB740 extracts yield the trans enoyl and 3-hydroxyadipyl intermediates.
    The cis enoyl NMR measurement in the 2001 paper used the thermophile comparator.
    The open-chain product’s absolute configuration and order of formation relative
    to the lactone remain uncertain. ORF 14 has sequence support. Lower isomerase,
    hydratase, dehydrogenase and thiolase activities remain unassigned to directly
    tested KB740 catalysts. The added LB400 experiments address the upper aldehyde-dehydrogenase
    step. They supply no direct evidence for the four lower KB740 assignments. The
    LB400 substrate prediction preserves that distinction in the exported relationship.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:PWY-1361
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
  summary: The LB400 Bxe_A1420 submitted name and the original author’s pathway interpretation
    support a prediction for RHEA:25392. With propionaldehyde, the purified LB400
    enzyme had turnover numbers of 26.8 per minute with NAD+ and 161 per minute with
    NADP+. The separate KB740 preparation oxidized the pathway substrate, and the
    lower-intermediate tracer and sequence observations retain their strain and preparation
    scope.
- evidence_id: kb740-trans-product
  kind: primary_source
  reference: PMID:11306574
  locator: Zaar et al., JBC 276, p. 24997 bacterial cultures; p. 25000 Fig. 4A; p.
    25001 Table II compound 20 H-2 and text; p. 25002 separate thermophile experiment.
  summary: The 2001 paper names KB740 and prints DSM6869. KB740 extract product 2
    had H-2 at 6.10 ppm and a 15 Hz coupling, supporting trans-2,3-dehydroadipyl-CoA.
    Under the separate thermophile conditions, product 4 had 7 Hz couplings supporting
    the cis-3,4 assignment.
  snapshot_sha256: 1c4ee55f3ad3767cf71cf02144ece5effb5110d3503dae3ce17b275134b8c5bb
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: kb740-hydroxy-product
  kind: primary_source
  reference: PMID:11306574
  locator: Zaar et al., pp. 25000–25001, KB740 product fraction 1, Table II compounds
    21 and 22 and Results; pp. 25003–25004 Fig. 8 and discussion.
  summary: KB740 fraction 1 contained 3-hydroxyadipyl-CoA and a tentatively assigned
    3,6-lactone in an estimated 1:2 open-chain-to-lactone ratio after isolation. The
    two possible routes and C3 absolute configuration were unresolved by the reported
    experiment.
  snapshot_sha256: 1c4ee55f3ad3767cf71cf02144ece5effb5110d3503dae3ce17b275134b8c5bb
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: kb740-orf14
  kind: primary_source
  reference: PMID:12399500
  locator: Gescher et al., J. Bacteriol. 184, Table 4, ORF 14 and following thiolase
    comparison row; Results on the predicted ORF 14 product.
  summary: The authors identify ORF 14 as a candidate based on sequence similarity.
    Table 4 includes a 68% identity comparison to the Acinetobacter thiolase. The
    KB740 ORF was not assayed for catalytic activity in this study.
  snapshot_sha256: ed2e8090407ef04071f6849ae83e8065e68d6981f0bc324cb8a0a7ff39144e99
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: lb400-source-name
  kind: database
  reference: UniProtKB:Q13WK4
  locator: Original unreviewed entry 124, sequence 1. Source submission, Bxe_A1420
    locus, organism and protein name.
  snapshot_sha256: 3c625f3a397b31eb9a518c5a82be18ebcfbde906f05eb746d82476c35e77d8b5
  support: supports
  summary: The deposited name assigns the LB400 chromosomal protein to semialdehyde
    oxidation at source-annotation scope.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: lb400-primary
  kind: primary_source
  reference: hdl:1828/3640 https://hdl.handle.net/1828/3640
  locator: Author dissertation, chapter 4 pp. 72–87, especially Methods pp. 73–74,
    Tables 5–6 p. 77 and the cofactor density description on pp. 83–85.
  snapshot_sha256: 5f4096ca467e59ded97744b79ccfbfd2d14a6457f09650f909ea260b33bb327c
  support: supports
  summary: The CoA semialdehyde was untested. With propionaldehyde the Km was 40.0
    µM for NADP+ and 501 µM for NAD+. Heptaldehyde had the highest reported efficiency
    in the aldehyde panel.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: lb400-structure
  kind: database
  reference: DOI:10.2210/pdb2vro/pdb https://www.rcsb.org/structure/2VRO
  locator: Original wwPDB mmCIF. _struct_ref, _struct_ref_seq, _refine.ls_d_res_high,
    _pdbx_entity_nonpoly and _atom_site.
  snapshot_sha256: c03d6821e62546babc9a9f42fbd901526dcef4680da5ec2e38e78a5af1dc7cb4
  support: supports
  summary: Both deposited chains align to Q13WK4. The 1.60 Å model contains NDP and
    ETE or P6G fragments. It does not model the native aldehyde.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: lb400-paper
  kind: primary_source
  reference: PMID:18462753 https://doi.org/10.1016/j.jmb.2008.04.031
  locator: Indexed original author abstract, compound preference and NADPH-bound structural
    model.
  snapshot_sha256: 1aa991447f4ee0ed0f2ade1dc33242bb9a525c1c916ebea712c301303dd91592
  support: supports
  summary: The abstract reports a preference for linear aldehydes and NADP+. The author
    chapter specifies the individual substrates used.
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The LB400 Q13WK4 assignment to the CoA-linked semialdehyde reaction is
    now marked as a prediction. The KB740 preparation supplies the direct native-substrate
    oxidation result. The 68-edge graph retains the separate KB740 tracer evidence
    for lower intermediates.
  target_ids:
  - MetaCyc:PWY-1361
  evidence_ids:
  - native
  - kb740-trans-product
  - kb740-hydroxy-product
  - kb740-orf14
  - lb400-source-name
  - lb400-primary
  - lb400-structure
  - lb400-paper
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The LB400 Bxe_A1420 submitted name and the original author’s pathway interpretation
    support a prediction for RHEA:25392. With propionaldehyde, the purified LB400
    enzyme had turnover numbers of 26.8 per minute with NAD+ and 161 per minute with
    NADP+. The separate KB740 preparation oxidized the pathway substrate, and the
    lower-intermediate tracer and sequence observations retain their strain and preparation
    scope. The Bains dissertation identifies Chapter 4 as adapted from the 2008 article.
    Methods and Table 5 identify the untested native CoA semialdehyde. The comparative
    cofactor kinetics in Table 6 were measured with propionaldehyde. The 2VRO coordinate
    file identifies both Q13WK4 chains and bound NADPH and polyethylene glycol models.
    The earlier primary reports and source assignments retain their original scopes.
  target_ids:
  - MetaCyc:PWY-1361
  evidence_ids:
  - native
  - kb740-trans-product
  - kb740-hydroxy-product
  - kb740-orf14
  - lb400-source-name
  - lb400-primary
  - lb400-structure
  - lb400-paper
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: KB740 extracts yield the trans enoyl and 3-hydroxyadipyl intermediates.
    The cis enoyl NMR measurement in the 2001 paper used the thermophile comparator.
    The open-chain product’s absolute configuration and order of formation relative
    to the lactone remain uncertain. ORF 14 has sequence support. Lower isomerase,
    hydratase, dehydrogenase and thiolase activities remain unassigned to directly
    tested KB740 catalysts. The added LB400 experiments address the upper aldehyde-dehydrogenase
    step. They supply no direct evidence for the four lower KB740 assignments. The
    LB400 substrate prediction preserves that distinction in the exported relationship.
  target_ids:
  - MetaCyc:PWY-1361
  evidence_ids:
  - native
  - kb740-trans-product
  - kb740-hydroxy-product
  - kb740-orf14
  - lb400-source-name
  - lb400-primary
  - lb400-structure
  - lb400-paper
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - MetaCyc:PWY-1361
  evidence_ids:
  - projection
findings:
- finding_id: box-lower-catalysts
  issue_key: box-20261212-kb740-lower-catalysts
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: KB740 tracer products and an ORF 14 candidate narrow the four unresolved
    lower Box enzyme assignments
  description: KB740 extracts yield the trans enoyl and 3-hydroxyadipyl intermediates.
    The cis enoyl NMR measurement in the 2001 paper used the thermophile comparator.
    The open-chain product’s absolute configuration and order of formation relative
    to the lactone remain uncertain. ORF 14 has sequence support. Lower isomerase,
    hydratase, dehydrogenase and thiolase activities remain unassigned to directly
    tested KB740 catalysts. The separately curated LB400 protein concerns step three
    and leaves these lower assignments open.
  target_ids:
  - MetaCyc:PWY-1361
  field_paths:
  - reactions
  - mechanistic_edges[chem024]
  - mechanistic_edges[chem028]
  - mechanistic_edges[chem034]
  - mechanistic_edges[chem039]
  evidence_ids:
  - native
  - predecessor
  - kb740-trans-product
  - kb740-hydroxy-product
  - kb740-orf14
  normalization_reason: Retain the predecessor action for direct activity or genetic
    evidence on each lower enzyme. Preserve the observed KB740 intermediates, the
    possible interconversion during workup and the ORF 14 homology prediction as distinct
    observations.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-i-aerobic.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T193542Z-benzoyl-coa-aerobic-causal-graph
    finding_id: box-lower-catalysts
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-benzoyl-aerobic-kb740-isotope-products
    finding_id: box-lower-catalysts
actions:
- action_id: verify-box-lower-catalysts
  description: Retain the predecessor action for direct activity or genetic evidence
    on each lower enzyme. Preserve the observed KB740 intermediates, the possible
    interconversion during workup and the ORF 14 homology prediction as distinct observations.
  finding_ids:
  - box-lower-catalysts
  target_ids:
  - MetaCyc:PWY-1361
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-i-aerobic.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify enzyme identity, strain, reaction substrates/products and primary assay
    or genetic evidence for each proposed lower activity.
  - Keep KB740, EbN1, CIB and LB400 evidence separate and save any supported change
    through native history with a successor assessment.
limitations:
- The native source equation retains the (3S) hydroxy product. The tracer experiment
  measured the carbon skeleton without assigning C3 absolute configuration. The final
  thiolysis was outside this product measurement.
- The 2001 authors print DSM6869 for KB740. The issuer identifier discrepancy, separate
  CIB regulatory evidence, EbN1 context and remaining historical-access gaps retain
  the predecessor boundaries.
- The 2008 study was inspected through an author-adapted dissertation chapter, the
  indexed article abstract and its original structure deposit. The deposited NADPH
  model includes weak density in the nicotinamide region.
- The LB400 study used non-CoA aldehydes in its kinetic assays. Direct native-substrate
  measurements on the A. evansii preparation remain organism-specific.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T143113Z-benzoyl-aerobic-kb740-isotope-products
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
