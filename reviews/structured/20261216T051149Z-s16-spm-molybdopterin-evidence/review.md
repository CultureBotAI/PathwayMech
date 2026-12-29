# Evidence for SpmABC and molybdopterin dependence in Pseudomonas putida S16

- Review: 20261216T051149Z-s16-spm-molybdopterin-evidence
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-16T05:11:11.308316Z
- Finished UTC: 2026-12-16T05:11:49.857098Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In Pseudomonas putida S16, disruption of either spmABC or moaE interrupts conversion of 3-succinoylpyridine (SP) to 6-hydroxy-3-succinoylpyridine (HSP). The two complementation studies support the reaction assignment and its dependence on molybdopterin synthesis.

## Scope And Provenance

All 99 pathway edges, the detailed HspB mechanism, the generated page and graph export, and both open findings in the previous review.

Selection: The S16 record changed in the curation commit after inspection of the spmABC and moaE complementation studies.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 837efb7e5699ebbb1de9b5dbb41f061287046578.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-6993 | data/pathways/nicotine-degradation-ii.yaml | maintained | nicotine degradation II (pyrrolidine pathway) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/s16-molybdenum-1216/kgx | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:PWY-6993 | 8422 passed, 3 skipped, 22 warnings in 6832.95s (1:53:52) |
| git diff --check | passed | True | MetaCyc:PWY-6993 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:PWY-6993.

In Pseudomonas putida S16, disruption of either spmABC or moaE interrupts conversion of 3-succinoylpyridine (SP) to 6-hydroxy-3-succinoylpyridine (HSP). The two complementation studies support the reaction assignment and its dependence on molybdopterin synthesis.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:PWY-6993.

Jiang et al. report persistent SP in the moaE mutant despite nicotine consumption. HSP is visible in the wild type and in the moaE complement. Tang et al. separately restored SP conversion with the spmABC segment. These observations distinguish disruption of the cofactor pathway from disruption of the enzyme genes. The measured S16 phenotypes support the input and product of RXN-13082 and the SpmABC activity assignment. The issued equation supplies the formal coefficients. The predicted cofactor association remains separate from the genetic result.

### Explicit predecessor finding reassessment

completeness: concern. Targets: MetaCyc:PWY-6993.

The moaE phenotype supports dependence on molybdopterin synthesis. The physiological electron acceptor and the identity of the cofactor bound to SpmABC remain unresolved. The S16 Sapd nicotinamide specificity question is unchanged.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:PWY-6993.

The page and graph export retain the input and product coefficients of one, the SpmABC enables relation and the predicted cofactor association.

## Findings

### spmabc-physiological-support: The S16 moaE phenotype supports cofactor dependence while SpmABC cofactor identity and electron acceptor remain unresolved

major / open / confirmed; issue key: nicotine-bacteria-20261213-spmabc-physiological-support.

The loss and restoration of SP conversion in the moaE study implicate molybdopterin synthesis. The study did not determine which cofactor was bound to SpmABC or identify its physiological electron acceptor. CPD0-1882 and its ChEBI cross-reference differ in charge and formula. The native assignment remains a prediction.

### s16-oxidation-catalysts: Native S16 Sapd activity and nicotinamide cofactor specificity remain unverified

major / open / confirmed; issue key: nicotine-bacteria-20261213-s16-oxidation-catalysts.

S16 proteomics and a disruption phenotype identify the locus-associated candidate as AEJ14618.1 and support its pathway involvement. HZN6 cofactor tests used a recombinant extract, and the later purified preparation has no identified source accession. A biochemical assignment of the S16 enzyme to the formal NADP-linked aldehyde oxidation remains open. The direct HspB succinate-product correction is retained.

## Recommended Actions And Acceptance Checks

### resolve-spmabc-physiological-support

Look for direct identification of the cofactor bound to S16 SpmABC and of its physiological electron acceptor. Keep the native chemical identity separate from the conflicting ChEBI cross-reference pending reconciliation.

- Retain exact inspected sources, claim-specific locators and preparation or chemical identity.
- Write supported changes through native history and save a successor scientific review.

### resolve-s16-oxidation-catalysts

Seek a direct substrate and nicotinamide-cofactor comparison on an identified S16 Sapd preparation. Preserve the verified native protein identity, the separate HZN6 and unspecified recombinant results, and the HspB direct-succinate correction.

- Retain exact inspected sources, claim-specific locators and preparation or chemical identity.
- Write supported changes through native history and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/nicotine-degradation-ii.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record contains 99 top-level edges, a detailed HspB mechanism and 63 references. Edges nic-edge-051, nic-edge-054, nic-edge-068 and nic-edge-096 now cite the S16 moaE study. |
| predecessor | reviews/structured/20261215T214147Z-nicotine-degradation-ii-knowledge-level/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The moaE phenotype supports dependence on molybdopterin synthesis. The physiological electron acceptor and the identity of the cofactor bound to SpmABC remain unresolved. The S16 Sapd nicotinamide specificity question is unchanged. |
| projection | Final generated record page and KGX export for MetaCyc:PWY-6993; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/s16-molybdenum-1216/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/s16-molybdenum-1216/final-output-checks.json | supports | All 99 exported edges match the reviewed preview, including their evidence, qualifiers and coefficients. Only the new history appeared as extra page text. The other 284 records and their exported graph contexts are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/s16-molybdopterin-application.json; Source digests and evidence files for MetaCyc:PWY-6993 in records[0].sources. | supports | Jiang et al. report persistent SP in the moaE mutant despite nicotine consumption. HSP is visible in the wild type and in the moaE complement. Tang et al. separately restored SP conversion with the spmABC segment. These observations distinguish disruption of the cofactor pathway from disruption of the enzyme genes. |
| spm-complement | PMID:24204321; Results, disruption and complementation of spmABC. Figure 5B and 5D and accompanying text. Discussion, inactive recombinant Spm. | supports | The spmABC disruption prevented SP consumption. Complementation restored the SP-to-HSP conversion. The authors proposed a cofactor explanation for inactive recombinant Spm. |
| moae-phenotype | PMID:26304596; Results, pp. 2–3, PPS_4397. Figure 2C, lane 4. Figure 4A, C and D, S16, S16dmoaE and the moaE complement. | supports | The moaE mutant still consumed nicotine but accumulated SP. The wild type and the moaE complement showed transient SP and a peak assigned to HSP. |
| moae-limit | PMID:26304596; Discussion, p. 4, Spm purification and the intact spmABC genes of S16dmoaE. | supports | The authors could not test Mo-MCD content directly. Intact spmABC genes did not preserve SP conversion in the moaE mutant. |
| sapd-old | PMID:24204321; Tang et al. 2013, Results, proteomics comparison preceding Figure 3 and disruption phenotype with Figure S4. | supports | S16 proteomics ties Sapd to the PPS_4079 locus. Disrupting the locus delayed growth during nicotine utilization. |
| sapd-s1 | DOI:10.1371/journal.pgen.1003923.s006; Supplementary Table S1, row 6, six sample columns and Hits/UniquePep. | supports | PPS_4079 has 15 distinct peptides in the study and reported counts above zero in all three nicotine samples. |
| sapd-s2 | DOI:10.1371/journal.pgen.1003923.s007; Supplementary Table S2, row 6, annotation and counts. | supports | The authors annotate the locus as aldehyde dehydrogenase (adh) and reproduce the six count values in Table S1. |
| sapd-s4 | DOI:10.1371/journal.pgen.1003923.s004; Supplementary Figure S4 A–C. | supports | The parent and disrupted mutant grew on nicotine. The mutant lag narrowed by the last measured time. |
| sapd-gb | NCBIProtein:AEJ14618.1; GenPept accession-version, source organism, product and CDS locus_tag, coded_by. | supports | GenPept identifies the conceptual translation of the S16 locus as the 474-residue AEJ14618.1. |
| sapd-hzn6 | PMID:22267672; Results, purification and gel filtration of SAPD, coupled activity assay and Figure 4 caption. | supports | The HZN6 study tested NADP and NAD under separate conditions in a coupled cell-extract assay. The gel-filtration inference used purified tagged Sap. |
| sapd-new | PMID:42126763; Construction of recombinant plasmids, Figure 2B and caption, Figure 3. | supports | A purified recombinant preparation converted the aldehyde to succinoylpyridine. The source accession of its Sapd sequence is unspecified. |
| sapd-si | DOI:10.1186/s40643-026-01066-9; Publisher Supplementary Material 1, Table S1, Sapd row and substrate definitions. | supports | The free recombinant enzyme was separately assayed with the aldehyde substrate. The supplement leaves its strain and sequence accession unspecified. |

## Limits And Additional Notes

- Resting-cell HPLC reports metabolite conversion. Neither S16 complementation result identifies the nucleotide form or occupancy of the cofactor in purified SpmABC.
- A native S16 growth phenotype and protein enrichment do not determine the cofactor preference or quantify flux through this reaction.
- The HZN6 and 2026 measurements use distinct preparations. The 2026 manuscript and supplement leave the Sapd sequence origin unspecified.
- The new evidence concerns SP hydroxylation. The prior Sapd findings retain their original sources, preparation limits and access dates.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T051149Z-s16-spm-molybdopterin-evidence
kind: record
repository: CultureBotAI/PathwayMech
title: Evidence for SpmABC and molybdopterin dependence in Pseudomonas putida S16
started_at: '2026-12-16T05:11:11.308316Z'
finished_at: '2026-12-16T05:11:49.857098Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated the pathway and reviewed its evidence
    and exports.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: In Pseudomonas putida S16, disruption of either spmABC or moaE interrupts
  conversion of 3-succinoylpyridine (SP) to 6-hydroxy-3-succinoylpyridine (HSP). The
  two complementation studies support the reaction assignment and its dependence on
  molybdopterin synthesis.
source:
  git_revision: 837efb7e5699ebbb1de9b5dbb41f061287046578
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
  - path: data/pathways/nicotine-degradation-ii.yaml
    sha256: b43880cf21916056a32eef697c6062fd416499d543deefebe721858c399c4ced
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/s16-molybdopterin-application.json
    sha256: 64f18ef11de89f13183c9a6446756e5d55462e8f6bfcfffe0a9c69ec9815d856
    role: context
  - path: reviews/structured/20261215T214147Z-nicotine-degradation-ii-knowledge-level/review.yaml
    sha256: c38e92cd693a22def16df1c7657f9c0ce900c668c51e7f7683338ddcd45b4c1e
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
- target_id: MetaCyc:PWY-6993
  path: data/pathways/nicotine-degradation-ii.yaml
  label: nicotine degradation II (pyrrolidine pathway)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nicotine-degradation-ii.yaml
    role: maintained pathway record
scope:
  description: All 99 pathway edges, the detailed HspB mechanism, the generated page
    and graph export, and both open findings in the previous review.
  selection: The S16 record changed in the curation commit after inspection of the
    spmABC and moaE complementation studies.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-6993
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
  - MetaCyc:PWY-6993
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6993
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/s16-molybdenum-1216/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/s16-molybdenum-1216/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6993
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6993
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6993
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6993
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6993
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6993
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6993
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8422 passed, 3 skipped, 22 warnings in 6832.95s (1:53:52)
  target_ids:
  - MetaCyc:PWY-6993
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-6993
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/nicotine-degradation-ii.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-16T05:11:16.813537Z'
  support: supports
  snapshot_sha256: b43880cf21916056a32eef697c6062fd416499d543deefebe721858c399c4ced
  summary: The record contains 99 top-level edges, a detailed HspB mechanism and 63
    references. Edges nic-edge-051, nic-edge-054, nic-edge-068 and nic-edge-096 now
    cite the S16 moaE study.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T214147Z-nicotine-degradation-ii-knowledge-level/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-16T05:11:16.813537Z'
  support: context_only
  snapshot_sha256: c38e92cd693a22def16df1c7657f9c0ce900c668c51e7f7683338ddcd45b4c1e
  summary: The moaE phenotype supports dependence on molybdopterin synthesis. The
    physiological electron acceptor and the identity of the cofactor bound to SpmABC
    remain unresolved. The S16 Sapd nicotinamide specificity question is unchanged.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:PWY-6993
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/s16-molybdenum-1216/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/s16-molybdenum-1216/final-output-checks.json
  accessed_at: '2026-12-16T05:11:16.813537Z'
  support: supports
  summary: All 99 exported edges match the reviewed preview, including their evidence,
    qualifiers and coefficients. Only the new history appeared as extra page text.
    The other 284 records and their exported graph contexts are unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/s16-molybdopterin-application.json
  locator: Source digests and evidence files for MetaCyc:PWY-6993 in records[0].sources.
  accessed_at: '2026-12-16T05:11:16.813537Z'
  support: supports
  snapshot_sha256: 64f18ef11de89f13183c9a6446756e5d55462e8f6bfcfffe0a9c69ec9815d856
  summary: Jiang et al. report persistent SP in the moaE mutant despite nicotine consumption.
    HSP is visible in the wild type and in the moaE complement. Tang et al. separately
    restored SP conversion with the spmABC segment. These observations distinguish
    disruption of the cofactor pathway from disruption of the enzyme genes.
- evidence_id: spm-complement
  kind: primary_source
  reference: PMID:24204321
  locator: Results, disruption and complementation of spmABC. Figure 5B and 5D and
    accompanying text. Discussion, inactive recombinant Spm.
  snapshot_sha256: d38ed433e0db6c96c626758afe18bf6407eaddb68bb278e66db979132d1afe7a
  summary: The spmABC disruption prevented SP consumption. Complementation restored
    the SP-to-HSP conversion. The authors proposed a cofactor explanation for inactive
    recombinant Spm.
  support: supports
  accessed_at: '2026-12-16T05:11:16.813537Z'
- evidence_id: moae-phenotype
  kind: primary_source
  reference: PMID:26304596
  locator: Results, pp. 2–3, PPS_4397. Figure 2C, lane 4. Figure 4A, C and D, S16,
    S16dmoaE and the moaE complement.
  snapshot_sha256: aadaaa321a7c62935fab8d3e92aeb2312653276e7efc8bbbfe5a151ee55a4aae
  summary: The moaE mutant still consumed nicotine but accumulated SP. The wild type
    and the moaE complement showed transient SP and a peak assigned to HSP.
  support: supports
  accessed_at: '2026-12-16T05:11:16.813537Z'
- evidence_id: moae-limit
  kind: primary_source
  reference: PMID:26304596
  locator: Discussion, p. 4, Spm purification and the intact spmABC genes of S16dmoaE.
  snapshot_sha256: aadaaa321a7c62935fab8d3e92aeb2312653276e7efc8bbbfe5a151ee55a4aae
  summary: The authors could not test Mo-MCD content directly. Intact spmABC genes
    did not preserve SP conversion in the moaE mutant.
  support: supports
  accessed_at: '2026-12-16T05:11:16.813537Z'
- evidence_id: sapd-old
  kind: primary_source
  reference: PMID:24204321
  locator: Tang et al. 2013, Results, proteomics comparison preceding Figure 3 and
    disruption phenotype with Figure S4.
  summary: S16 proteomics ties Sapd to the PPS_4079 locus. Disrupting the locus delayed
    growth during nicotine utilization.
  support: supports
  snapshot_sha256: d38ed433e0db6c96c626758afe18bf6407eaddb68bb278e66db979132d1afe7a
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sapd-s1
  kind: primary_source
  reference: DOI:10.1371/journal.pgen.1003923.s006
  locator: Supplementary Table S1, row 6, six sample columns and Hits/UniquePep.
  summary: PPS_4079 has 15 distinct peptides in the study and reported counts above
    zero in all three nicotine samples.
  support: supports
  snapshot_sha256: 86e59c77d34e7434169e9f89bf3b8f3e259ffb53f59716efeeef1a249cea423e
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sapd-s2
  kind: primary_source
  reference: DOI:10.1371/journal.pgen.1003923.s007
  locator: Supplementary Table S2, row 6, annotation and counts.
  summary: The authors annotate the locus as aldehyde dehydrogenase (adh) and reproduce
    the six count values in Table S1.
  support: supports
  snapshot_sha256: 450649acce1e2b8ea1c6ac1a8cdc0035efddef163142c16cd039d3973e8fc912
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sapd-s4
  kind: primary_source
  reference: DOI:10.1371/journal.pgen.1003923.s004
  locator: Supplementary Figure S4 A–C.
  summary: The parent and disrupted mutant grew on nicotine. The mutant lag narrowed
    by the last measured time.
  support: supports
  snapshot_sha256: be4acd61bd13ff2a812d8c4a51b728573d3d494ee809ec921f9d53e74b2669e6
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sapd-gb
  kind: database
  reference: NCBIProtein:AEJ14618.1
  locator: GenPept accession-version, source organism, product and CDS locus_tag,
    coded_by.
  summary: GenPept identifies the conceptual translation of the S16 locus as the 474-residue
    AEJ14618.1.
  support: supports
  snapshot_sha256: ddfda45cb806e138767d423f553b853cb4cf2ee69febbfe2d637f1eaeb6429cc
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sapd-hzn6
  kind: primary_source
  reference: PMID:22267672
  locator: Results, purification and gel filtration of SAPD, coupled activity assay
    and Figure 4 caption.
  summary: The HZN6 study tested NADP and NAD under separate conditions in a coupled
    cell-extract assay. The gel-filtration inference used purified tagged Sap.
  support: supports
  snapshot_sha256: 0a89658687443f7a9bf2bf6ed5fdec19c68c39aa654ffe235f2591f26072e61b
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sapd-new
  kind: primary_source
  reference: PMID:42126763
  locator: Construction of recombinant plasmids, Figure 2B and caption, Figure 3.
  summary: A purified recombinant preparation converted the aldehyde to succinoylpyridine.
    The source accession of its Sapd sequence is unspecified.
  support: supports
  snapshot_sha256: cd04813705d818da62e5bb33108a2f57a1af5516fe1f4cbea35a491897cd1700
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sapd-si
  kind: primary_source
  reference: DOI:10.1186/s40643-026-01066-9
  locator: Publisher Supplementary Material 1, Table S1, Sapd row and substrate definitions.
  summary: The free recombinant enzyme was separately assayed with the aldehyde substrate.
    The supplement leaves its strain and sequence accession unspecified.
  support: supports
  snapshot_sha256: 89afd4b1cc3978e4ebf3424531c16a5efebf28ea7815b770e219480d4b65ff73
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: In Pseudomonas putida S16, disruption of either spmABC or moaE interrupts
    conversion of 3-succinoylpyridine (SP) to 6-hydroxy-3-succinoylpyridine (HSP).
    The two complementation studies support the reaction assignment and its dependence
    on molybdopterin synthesis.
  target_ids:
  - MetaCyc:PWY-6993
  evidence_ids:
  - native
  - spm-complement
  - moae-phenotype
  - moae-limit
  - sapd-old
  - sapd-s1
  - sapd-s2
  - sapd-s4
  - sapd-gb
  - sapd-hzn6
  - sapd-new
  - sapd-si
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Jiang et al. report persistent SP in the moaE mutant despite nicotine consumption.
    HSP is visible in the wild type and in the moaE complement. Tang et al. separately
    restored SP conversion with the spmABC segment. These observations distinguish
    disruption of the cofactor pathway from disruption of the enzyme genes. The measured
    S16 phenotypes support the input and product of RXN-13082 and the SpmABC activity
    assignment. The issued equation supplies the formal coefficients. The predicted
    cofactor association remains separate from the genetic result.
  target_ids:
  - MetaCyc:PWY-6993
  evidence_ids:
  - native
  - spm-complement
  - moae-phenotype
  - moae-limit
  - sapd-old
  - sapd-s1
  - sapd-s2
  - sapd-s4
  - sapd-gb
  - sapd-hzn6
  - sapd-new
  - sapd-si
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: The moaE phenotype supports dependence on molybdopterin synthesis. The
    physiological electron acceptor and the identity of the cofactor bound to SpmABC
    remain unresolved. The S16 Sapd nicotinamide specificity question is unchanged.
  target_ids:
  - MetaCyc:PWY-6993
  evidence_ids:
  - native
  - spm-complement
  - moae-phenotype
  - moae-limit
  - sapd-old
  - sapd-s1
  - sapd-s2
  - sapd-s4
  - sapd-gb
  - sapd-hzn6
  - sapd-new
  - sapd-si
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The page and graph export retain the input and product coefficients of
    one, the SpmABC enables relation and the predicted cofactor association.
  target_ids:
  - MetaCyc:PWY-6993
  evidence_ids:
  - projection
findings:
- finding_id: spmabc-physiological-support
  issue_key: nicotine-bacteria-20261213-spmabc-physiological-support
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The S16 moaE phenotype supports cofactor dependence while SpmABC cofactor
    identity and electron acceptor remain unresolved
  description: The loss and restoration of SP conversion in the moaE study implicate
    molybdopterin synthesis. The study did not determine which cofactor was bound
    to SpmABC or identify its physiological electron acceptor. CPD0-1882 and its ChEBI
    cross-reference differ in charge and formula. The native assignment remains a
    prediction.
  target_ids:
  - MetaCyc:PWY-6993
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - spm-complement
  - moae-phenotype
  - moae-limit
  - predecessor
  normalization_reason: The genetic evidence narrows the biochemical question to the
    bound species and physiological partner.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nicotine-degradation-ii.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T000329Z-nicotine-bacteria-causal-graph
    finding_id: spmabc-physiological-support
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T044629Z-nicotine-hspb-product-correction
    finding_id: spmabc-physiological-support
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-s16-sapd-native-proteomics
    finding_id: spmabc-physiological-support
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-nicotine-degradation-ii-knowledge-level
    finding_id: spmabc-physiological-support
- finding_id: s16-oxidation-catalysts
  issue_key: nicotine-bacteria-20261213-s16-oxidation-catalysts
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Native S16 Sapd activity and nicotinamide cofactor specificity remain unverified
  description: S16 proteomics and a disruption phenotype identify the locus-associated
    candidate as AEJ14618.1 and support its pathway involvement. HZN6 cofactor tests
    used a recombinant extract, and the later purified preparation has no identified
    source accession. A biochemical assignment of the S16 enzyme to the formal NADP-linked
    aldehyde oxidation remains open. The direct HspB succinate-product correction
    is retained.
  target_ids:
  - MetaCyc:PWY-6993
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - sapd-old
  - sapd-s1
  - sapd-s2
  - sapd-s4
  - sapd-gb
  - sapd-hzn6
  - sapd-new
  - sapd-si
  - predecessor
  normalization_reason: The locus-to-protein identity and S16 proteomic observation
    are resolved. Direct S16 biochemistry remains unresolved after checking the measured
    preparations and their strain provenance.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nicotine-degradation-ii.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T000329Z-nicotine-bacteria-causal-graph
    finding_id: s16-oxidation-catalysts
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T044629Z-nicotine-hspb-product-correction
    finding_id: s16-oxidation-catalysts
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-s16-sapd-native-proteomics
    finding_id: s16-oxidation-catalysts
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-nicotine-degradation-ii-knowledge-level
    finding_id: s16-oxidation-catalysts
actions:
- action_id: resolve-spmabc-physiological-support
  description: Look for direct identification of the cofactor bound to S16 SpmABC
    and of its physiological electron acceptor. Keep the native chemical identity
    separate from the conflicting ChEBI cross-reference pending reconciliation.
  finding_ids:
  - spmabc-physiological-support
  target_ids:
  - MetaCyc:PWY-6993
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nicotine-degradation-ii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain exact inspected sources, claim-specific locators and preparation or chemical
    identity.
  - Write supported changes through native history and save a successor scientific
    review.
- action_id: resolve-s16-oxidation-catalysts
  description: Seek a direct substrate and nicotinamide-cofactor comparison on an
    identified S16 Sapd preparation. Preserve the verified native protein identity,
    the separate HZN6 and unspecified recombinant results, and the HspB direct-succinate
    correction.
  finding_ids:
  - s16-oxidation-catalysts
  target_ids:
  - MetaCyc:PWY-6993
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nicotine-degradation-ii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain exact inspected sources, claim-specific locators and preparation or chemical
    identity.
  - Write supported changes through native history and save a successor scientific
    review.
limitations:
- Resting-cell HPLC reports metabolite conversion. Neither S16 complementation result
  identifies the nucleotide form or occupancy of the cofactor in purified SpmABC.
- A native S16 growth phenotype and protein enrichment do not determine the cofactor
  preference or quantify flux through this reaction.
- The HZN6 and 2026 measurements use distinct preparations. The 2026 manuscript and
  supplement leave the Sapd sequence origin unspecified.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T214147Z-nicotine-degradation-ii-knowledge-level
  relationship: This review reassesses both open findings from the preceding S16 review.
notes:
- The new evidence concerns SP hydroxylation. The prior Sapd findings retain their
  original sources, preparation limits and access dates.
```
