# Scientific successor review of nicotine degradation II (pyrrolidine pathway)

- Review: 20261215T214147Z-nicotine-degradation-ii-knowledge-level
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The proposed MCD association with the S16 complex lacks a direct cofactor measurement on the purified preparation. Keep the source-native chemical identity and the genetic/complementation assignment for the overall hydroxylation. The cultured strain’s locus is supported by proteomics and a disruption phenotype. Its assignment to the precise NADP-linked aldehyde step remains an inference. The substrate and enzyme measurements in other preparations have narrower scope.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-6993 | data/pathways/nicotine-degradation-ii.yaml | maintained | nicotine degradation II (pyrrolidine pathway) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:PWY-6993 | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | MetaCyc:PWY-6993 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:PWY-6993.

The proposed MCD association with the S16 complex lacks a direct cofactor measurement on the purified preparation. Keep the source-native chemical identity and the genetic/complementation assignment for the overall hydroxylation. The cultured strain’s locus is supported by proteomics and a disruption phenotype. Its assignment to the precise NADP-linked aldehyde step remains an inference. The substrate and enzyme measurements in other preparations have narrower scope.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:PWY-6993.

All 99 pathway triples, 55 coefficients, eight endpoint qualifiers and the detailed HspB chemical interpretation are preserved. A citation to spmABC on the aldehyde step has been replaced with direct Sapd evidence. Original source tables, phenotype figure and GenPept record establish the link between PPS_4079, its translated protein and the S16 proteomic observation. The 2012 study distinguishes the preparation used for activity testing from the purified preparation used for gel filtration. The 2026 article and supplement describe a purified enzyme whose source strain remains unspecified.

### Explicit predecessor finding reassessment

completeness: concern. Targets: MetaCyc:PWY-6993.

The pathway page and KGX export now distinguish 2 indirect assignments as predictions. Narrow the S16 oxidation finding to direct biochemical specificity of the identified S16 candidate. Retain the SpmABC physiological acceptor and cofactor finding.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:PWY-6993.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### spmabc-physiological-support: SpmABC acceptor and cofactor require direct support

major / open / confirmed; issue key: nicotine-bacteria-20261213-spmabc-physiological-support.

The physiological SpmABC electron acceptor and directly purified cofactor identity remain unresolved. Native CPD0-1882 and its ChEBI cross-reference differ in formula/charge and remain distinct. The new HspB experiment does not resolve these upstream assignments.

### s16-oxidation-catalysts: Native S16 Sapd activity and nicotinamide cofactor specificity remain unverified

major / open / confirmed; issue key: nicotine-bacteria-20261213-s16-oxidation-catalysts.

S16 proteomics and a disruption phenotype identify the locus-associated candidate as AEJ14618.1 and support its pathway involvement. HZN6 cofactor tests used a recombinant extract, and the later purified preparation has no identified source accession. A biochemical assignment of the S16 enzyme to the formal NADP-linked aldehyde oxidation remains open. The direct HspB succinate-product correction is retained.

## Recommended Actions And Acceptance Checks

### resolve-spmabc-physiological-support

Inspect physiological partner and purified SpmABC cofactor evidence; retain the distinction between the conflicting cofactor identities.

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
| native | data/pathways/nicotine-degradation-ii.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 99 top-level edges, 1 detailed contexts, and 62 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T184330Z-s16-sapd-native-proteomics/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The pathway page and KGX export now distinguish 2 indirect assignments as predictions. Narrow the S16 oxidation finding to direct biochemical specificity of the identified S16 candidate. Retain the SpmABC physiological acceptor and cofactor finding. |
| projection | Final generated record page and KGX export for MetaCyc:PWY-6993; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | All 99 pathway triples, 55 coefficients, eight endpoint qualifiers and the detailed HspB chemical interpretation are preserved. A citation to spmABC on the aldehyde step has been replaced with direct Sapd evidence. |
| sapd-old | PMID:24204321; Tang et al. 2013, Results, proteomics comparison preceding Figure 3 and disruption phenotype with Figure S4. | supports | S16 proteomics ties Sapd to the PPS_4079 locus. Disrupting the locus delayed growth during nicotine utilization. |
| sapd-s1 | DOI:10.1371/journal.pgen.1003923.s006; Supplementary Table S1, row 6, six sample columns and Hits/UniquePep. | supports | PPS_4079 has 15 distinct peptides in the study and reported counts above zero in all three nicotine samples. |
| sapd-s2 | DOI:10.1371/journal.pgen.1003923.s007; Supplementary Table S2, row 6, annotation and counts. | supports | The authors annotate the locus as aldehyde dehydrogenase (adh) and reproduce the six count values in Table S1. |
| sapd-s4 | DOI:10.1371/journal.pgen.1003923.s004; Supplementary Figure S4 A–C. | supports | The parent and disrupted mutant grew on nicotine. The mutant lag narrowed by the last measured time. |
| sapd-gb | NCBIProtein:AEJ14618.1; GenPept accession-version, source organism, product and CDS locus_tag, coded_by. | supports | GenPept identifies the conceptual translation of the S16 locus as the 474-residue AEJ14618.1. |
| sapd-hzn6 | PMID:22267672; Results, purification and gel filtration of SAPD, coupled activity assay and Figure 4 caption. | supports | The HZN6 study tested NADP and NAD under separate conditions in a coupled cell-extract assay. The gel-filtration inference used purified tagged Sap. |
| sapd-new | PMID:42126763; Construction of recombinant plasmids, Figure 2B and caption, Figure 3. | supports | A purified recombinant preparation converted the aldehyde to succinoylpyridine. The source accession of its Sapd sequence is unspecified. |
| sapd-si | DOI:10.1186/s40643-026-01066-9; Publisher Supplementary Material 1, Table S1, Sapd row and substrate definitions. | supports | The free recombinant enzyme was separately assayed with the aldehyde substrate. The supplement leaves its strain and sequence accession unspecified. |

## Limits And Additional Notes

- A native S16 growth phenotype and protein enrichment do not determine the cofactor preference or quantify flux through this reaction.
- The HZN6 and 2026 measurements use distinct preparations. The 2026 manuscript and supplement leave the Sapd sequence origin unspecified.
- The physiological SpmABC acceptor and its purified cofactor identity remain unresolved.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-nicotine-degradation-ii-knowledge-level
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of nicotine degradation II (pyrrolidine pathway)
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
summary: The proposed MCD association with the S16 complex lacks a direct cofactor
  measurement on the purified preparation. Keep the source-native chemical identity
  and the genetic/complementation assignment for the overall hydroxylation. The cultured
  strain’s locus is supported by proteomics and a disruption phenotype. Its assignment
  to the precise NADP-linked aldehyde step remains an inference. The substrate and
  enzyme measurements in other preparations have narrower scope.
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
  - path: data/pathways/nicotine-degradation-ii.yaml
    sha256: f781a42c5585de2dbbece01946d1fd45cac4cb6c2fff660715dff77fd14f5b6c
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261215T184330Z-s16-sapd-native-proteomics/review.yaml
    sha256: 78077e813018c815d100004ac7cfe118a3b994bfacb4f7c404cb3427ee023f2d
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
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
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
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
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
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: f781a42c5585de2dbbece01946d1fd45cac4cb6c2fff660715dff77fd14f5b6c
  summary: The current native record has 99 top-level edges, 1 detailed contexts,
    and 62 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T184330Z-s16-sapd-native-proteomics/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: 78077e813018c815d100004ac7cfe118a3b994bfacb4f7c404cb3427ee023f2d
  summary: The pathway page and KGX export now distinguish 2 indirect assignments
    as predictions. Narrow the S16 oxidation finding to direct biochemical specificity
    of the identified S16 candidate. Retain the SpmABC physiological acceptor and
    cofactor finding.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:PWY-6993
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
  summary: All 99 pathway triples, 55 coefficients, eight endpoint qualifiers and
    the detailed HspB chemical interpretation are preserved. A citation to spmABC
    on the aldehyde step has been replaced with direct Sapd evidence.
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
  summary: The proposed MCD association with the S16 complex lacks a direct cofactor
    measurement on the purified preparation. Keep the source-native chemical identity
    and the genetic/complementation assignment for the overall hydroxylation. The
    cultured strain’s locus is supported by proteomics and a disruption phenotype.
    Its assignment to the precise NADP-linked aldehyde step remains an inference.
    The substrate and enzyme measurements in other preparations have narrower scope.
  target_ids:
  - MetaCyc:PWY-6993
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
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: All 99 pathway triples, 55 coefficients, eight endpoint qualifiers and
    the detailed HspB chemical interpretation are preserved. A citation to spmABC
    on the aldehyde step has been replaced with direct Sapd evidence. Original source
    tables, phenotype figure and GenPept record establish the link between PPS_4079,
    its translated protein and the S16 proteomic observation. The 2012 study distinguishes
    the preparation used for activity testing from the purified preparation used for
    gel filtration. The 2026 article and supplement describe a purified enzyme whose
    source strain remains unspecified.
  target_ids:
  - MetaCyc:PWY-6993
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
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: The pathway page and KGX export now distinguish 2 indirect assignments
    as predictions. Narrow the S16 oxidation finding to direct biochemical specificity
    of the identified S16 candidate. Retain the SpmABC physiological acceptor and
    cofactor finding.
  target_ids:
  - MetaCyc:PWY-6993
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
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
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
  title: SpmABC acceptor and cofactor require direct support
  description: The physiological SpmABC electron acceptor and directly purified cofactor
    identity remain unresolved. Native CPD0-1882 and its ChEBI cross-reference differ
    in formula/charge and remain distinct. The new HspB experiment does not resolve
    these upstream assignments.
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
  normalization_reason: Retaining an explicitly limited source assertion does not
    resolve its missing mechanistic support.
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
actions:
- action_id: resolve-spmabc-physiological-support
  description: Inspect physiological partner and purified SpmABC cofactor evidence;
    retain the distinction between the conflicting cofactor identities.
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
- A native S16 growth phenotype and protein enrichment do not determine the cofactor
  preference or quantify flux through this reaction.
- The HZN6 and 2026 measurements use distinct preparations. The 2026 manuscript and
  supplement leave the Sapd sequence origin unspecified.
- The physiological SpmABC acceptor and its purified cofactor identity remain unresolved.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T184330Z-s16-sapd-native-proteomics
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
