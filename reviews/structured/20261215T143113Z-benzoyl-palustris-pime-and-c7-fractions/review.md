# Scientific successor review of benzoyl-CoA degradation III (anaerobic)

- Review: 20261215T143113Z-benzoyl-palustris-pime-and-c7-fractions
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T14:30:40.269880Z
- Finished UTC: 2026-12-15T14:31:13.280409Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Eleven of 112 edges gain organism- and preparation-specific evidence. CGA009 cells and extracts support the route through pimeloyl-CoA. Two partially purified activities yielded the downstream C7 hydroxyacyl-CoA. Comparative genome evidence confirms the frameshifted PimE annotation. The identity of the lower C7 catalysts remains open.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 55efc0b5d23d60b71dfcc3681438f9ff54771012.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:P321-PWY | data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml | maintained | benzoyl-CoA degradation III (anaerobic) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:P321-PWY | 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43) |
| git diff --check | passed | True | MetaCyc:P321-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:P321-PWY.

Eleven of 112 edges gain organism- and preparation-specific evidence. CGA009 cells and extracts support the route through pimeloyl-CoA. Two partially purified activities yielded the downstream C7 hydroxyacyl-CoA. Comparative genome evidence confirms the frameshifted PimE annotation. The identity of the lower C7 catalysts remains open.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:P321-PWY.

The 1994 CGA009 original shows the co-migrating hydroxy and keto standards, an extract-dependent coupled assay, and mass spectra of derivatized pimelate. In 2000 the reported coupled preparative conversion supplied an authentic assay substrate. The 2020 RNA comparison independently supports conditional expression in the related SA008.1.07 strain. The four genome records retain the complete 772-base PimE span and frameshift annotation in both historic and corrected coordinates. The 1994 reaction product and the 2000 C7 preparation answer chemical questions. The 2005 operon study and 2020 RNA measurements answer genetic and expression questions. The 2020 badE-labeled mutant also deletes neighboring badD and badF coding sequence. GenBank and RefSeq feature tables were compared directly and linked to the papers identifying their genome accessions. Corrected CGA009 and CGA0092 have separate deposits. The historical RefSeq and original GenBank entries share a source sequence.

### Explicit predecessor finding reassessment

completeness: concern. Targets: MetaCyc:P321-PWY.

Retain lower-catalyst-gap. The presence of two lower activities in a partially purified preparation is supported. Subunit-level catalytic assignments, C7 oxidation by a substitute for PimE, the native physiological electron acceptor and exact PimB thiolysis remain open.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:P321-PWY.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### lower-catalyst-gap: Individual lower C7 catalysts in R. palustris remain unresolved

major / open / confirmed; issue key: p321-20261212-lower-catalysts.

The paired preparation from benzoate-grown cells gave 3-hydroxypimeloyl-CoA, but was not identified as PimCD and PimF. The frameshifted PimE locus is conserved across original and corrected sequence deposits. Neither PimF nor another protein has direct evidence here for the remaining C7 oxidation. Induced pimB RNA does not establish 3-oxopimeloyl-CoA thiolysis by PimB.

## Recommended Actions And Acceptance Checks

### resolve-lower-catalysts

Seek isolated or specifically perturbed R. palustris C7 dehydrogenation, hydration and thiolysis with product identification and protein identity. Resolve electron coupling and any bifunctional PimF assignment within the tested preparation.

- Verify enzyme identity, taxon or strain, construct, reaction substrates/products and direct biochemical or genetic evidence.
- Preserve prediction versus measurement and cross-species distinctions; save supported changes through native history with a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 112 top-level edges, 0 detailed contexts, and 122 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261213T053831Z-benzoyl-coa-anaerobic-iii-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Retain lower-catalyst-gap. The presence of two lower activities in a partially purified preparation is supported. Subunit-level catalytic assignments, C7 oxidation by a substitute for PimE, the native physiological electron acceptor and exact PimB thiolysis remain open. |
| projection | Final generated record page and KGX export for MetaCyc:P321-PWY; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The 1994 CGA009 original shows the co-migrating hydroxy and keto standards, an extract-dependent coupled assay, and mass spectra of derivatized pimelate. In 2000 the reported coupled preparative conversion supplied an authentic assay substrate. The 2020 RNA comparison independently supports conditional expression in the related SA008.1.07 strain. The four genome records retain the complete 772-base PimE span and frameshift annotation in both historic and corrected coordinates. |
| 1994-extract | PMID:16349272 https://doi.org/10.1128/aem.60.6.1775-1782.1994; Original scan pp. 1778–1781, Figures 3, 4 and 6, and Table 3 including its direction-specific footnotes. | supports | Benzoate-induced extracts supported coupled hydration and oxidation. Cell TLC did not resolve the two cyclic keto/hydroxy compounds. The hydrolase extract yielded derivatized pimelate for GC–MS. |
| lower-fractions | PMID:10781543; Materials and Methods, substrate synthesis paragraph; Results, purified tagged BadH substrate comparisons. | supports | The authors generated the C7 hydroxy product with two partially purified activities. They identify neither protein and give no underlying fractionation dataset. Purified BadH separately lacked detected activity on the C7 hydroxyacyl-CoA. |
| harrison-genetics | PMID:15758219; 2005 article pp. 728–734, Table 2, Figure 1 and Discussion of the −1 frameshift at historical genomic position 4192036. | supports | The lower operon deletion has a growth phenotype. The authors propose PimF bifunctionality based on sequence motifs and discuss alternative dehydrogenases. |
| lower-transcripts | PMID:31732577 https://doi.org/10.1128/AEM.01888-19; Oshlag et al. Tables 1–2 and Methods, RNA-seq and construction of SAΔbadE. | supports | SA008.1.07 has higher pimC, pimD, pimF and pimB RNA on hydroxybenzoate than succinate. In the bad-locus mutant benzoate remained after mixed-substrate feeding. The deletion includes flanking badD and badF segments. |
| genome-correction | PMID:37078874 https://doi.org/10.1128/mra.01285-22; Table 1, accession numbers in Data availability, and comparison of the two sequenced strains. | supports | The three corrections to CGA009 lie outside PimE. The reported difference in the related CGA0092 strain lies in ppsR2. |
| pime-feature-1 | https://www.ncbi.nlm.nih.gov/nuccore/BX571963.1; Reverse-strand CDS at 4191642 through 4192413, locus RPA3712, /pseudo and frameshift note. | supports | The full 772-base feature span matches the historic CGA009 sequence. The deposited feature is annotated as a pseudogene. |
| pime-feature-2 | https://www.ncbi.nlm.nih.gov/nuccore/NC_005296.1; Reverse-strand CDS at 4191642 through 4192413, locus TX73_RS18950, /pseudo and frameshift note. | supports | The full 772-base feature span matches the historic CGA009 sequence. The deposited feature is annotated as a pseudogene. |
| pime-feature-3 | https://www.ncbi.nlm.nih.gov/nuccore/CP116810.1; Reverse-strand CDS at 4191643 through 4192414, locus TX73_019230, /pseudo and frameshift note. | supports | The full 772-base feature span matches the historic CGA009 sequence. The deposited feature is annotated as a pseudogene. |
| pime-feature-4 | https://www.ncbi.nlm.nih.gov/nuccore/CP113083.1; Reverse-strand CDS at 4190965 through 4191736, locus OR798_19235, /pseudo and frameshift note. | supports | The full 772-base feature span matches the historic CGA009 sequence. The deposited feature is annotated as a pseudogene. |

## Limits And Additional Notes

- Scientific self-review. The two partially purified lower activities were reported in a methods paragraph citing unpublished fractionation work. Individual rates, cofactors and protein sequences were not given.
- The 1994 TLC system did not resolve cyclic keto and hydroxy intermediates. Its mass spectrum reports the derivatized free acid following extraction. The native thioester is supported separately.
- The two historic genome files represent an archival annotation and its RefSeq counterpart. An intact substrate assay is still needed to determine which protein replaces PimE. The RNA-seq strain SA008.1.07 was an adapted derivative.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T143113Z-benzoyl-palustris-pime-and-c7-fractions
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of benzoyl-CoA degradation III (anaerobic)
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
summary: Eleven of 112 edges gain organism- and preparation-specific evidence. CGA009
  cells and extracts support the route through pimeloyl-CoA. Two partially purified
  activities yielded the downstream C7 hydroxyacyl-CoA. Comparative genome evidence
  confirms the frameshifted PimE annotation. The identity of the lower C7 catalysts
  remains open.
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
  - path: data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml
    sha256: 69c0e6aec06a99a21c9b0235fdf1e82ac91eb8d18372cd06074e6e155cc48ced
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
    sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
    role: context
  - path: reviews/structured/20261213T053831Z-benzoyl-coa-anaerobic-iii-causal-graph/review.yaml
    sha256: a3f890c97a6a06abb2e57d6fb3419034cde1dbae1319dac6be7a3ede966f8c86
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
- target_id: MetaCyc:P321-PWY
  path: data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml
  label: benzoyl-CoA degradation III (anaerobic)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:P321-PWY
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
  - MetaCyc:P321-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:P321-PWY
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:P321-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:P321-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:P321-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:P321-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:P321-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:P321-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:P321-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43)
  target_ids:
  - MetaCyc:P321-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:P321-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: 69c0e6aec06a99a21c9b0235fdf1e82ac91eb8d18372cd06074e6e155cc48ced
  summary: The current native record has 112 top-level edges, 0 detailed contexts,
    and 122 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261213T053831Z-benzoyl-coa-anaerobic-iii-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: context_only
  snapshot_sha256: a3f890c97a6a06abb2e57d6fb3419034cde1dbae1319dac6be7a3ede966f8c86
  summary: Retain lower-catalyst-gap. The presence of two lower activities in a partially
    purified preparation is supported. Subunit-level catalytic assignments, C7 oxidation
    by a substitute for PimE, the native physiological electron acceptor and exact
    PimB thiolysis remain open.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:P321-PWY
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
  summary: The 1994 CGA009 original shows the co-migrating hydroxy and keto standards,
    an extract-dependent coupled assay, and mass spectra of derivatized pimelate.
    In 2000 the reported coupled preparative conversion supplied an authentic assay
    substrate. The 2020 RNA comparison independently supports conditional expression
    in the related SA008.1.07 strain. The four genome records retain the complete
    772-base PimE span and frameshift annotation in both historic and corrected coordinates.
- evidence_id: 1994-extract
  kind: primary_source
  reference: PMID:16349272 https://doi.org/10.1128/aem.60.6.1775-1782.1994
  locator: Original scan pp. 1778–1781, Figures 3, 4 and 6, and Table 3 including
    its direction-specific footnotes.
  snapshot_sha256: 6c79818e36612e7507e0a61752395556a49da13671292de3cb97786878cdbce0
  support: supports
  summary: Benzoate-induced extracts supported coupled hydration and oxidation. Cell
    TLC did not resolve the two cyclic keto/hydroxy compounds. The hydrolase extract
    yielded derivatized pimelate for GC–MS.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: lower-fractions
  kind: primary_source
  reference: PMID:10781543
  locator: Materials and Methods, substrate synthesis paragraph; Results, purified
    tagged BadH substrate comparisons.
  snapshot_sha256: ca41160644aceaf3565144d651519b2baa940cd2907b5cc6e6c0e6944cf88eb7
  support: supports
  summary: The authors generated the C7 hydroxy product with two partially purified
    activities. They identify neither protein and give no underlying fractionation
    dataset. Purified BadH separately lacked detected activity on the C7 hydroxyacyl-CoA.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: harrison-genetics
  kind: primary_source
  reference: PMID:15758219
  locator: 2005 article pp. 728–734, Table 2, Figure 1 and Discussion of the −1 frameshift
    at historical genomic position 4192036.
  snapshot_sha256: d3cb08cb4c39d928e7c3b0e9591306823c7f7fad152d99359229a17da94e9344
  support: supports
  summary: The lower operon deletion has a growth phenotype. The authors propose PimF
    bifunctionality based on sequence motifs and discuss alternative dehydrogenases.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: lower-transcripts
  kind: primary_source
  reference: PMID:31732577 https://doi.org/10.1128/AEM.01888-19
  locator: Oshlag et al. Tables 1–2 and Methods, RNA-seq and construction of SAΔbadE.
  snapshot_sha256: 9139bca059e0c391e2d76366830fb35fbf35b4cd8b8be94d98b387e63497fd71
  support: supports
  summary: SA008.1.07 has higher pimC, pimD, pimF and pimB RNA on hydroxybenzoate
    than succinate. In the bad-locus mutant benzoate remained after mixed-substrate
    feeding. The deletion includes flanking badD and badF segments.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: genome-correction
  kind: primary_source
  reference: PMID:37078874 https://doi.org/10.1128/mra.01285-22
  locator: Table 1, accession numbers in Data availability, and comparison of the
    two sequenced strains.
  snapshot_sha256: 50befabd77ab8f24115a9e3ac7efecc304056ff47b4ff62c1107b0e03a44b3a4
  support: supports
  summary: The three corrections to CGA009 lie outside PimE. The reported difference
    in the related CGA0092 strain lies in ppsR2.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: pime-feature-1
  kind: database
  reference: https://www.ncbi.nlm.nih.gov/nuccore/BX571963.1
  locator: Reverse-strand CDS at 4191642 through 4192413, locus RPA3712, /pseudo and
    frameshift note.
  snapshot_sha256: 623f93e39aa4b8751b995b2982b9f6d609f53dc8679c55a1c7492bcbd49e95bb
  support: supports
  summary: The full 772-base feature span matches the historic CGA009 sequence. The
    deposited feature is annotated as a pseudogene.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: pime-feature-2
  kind: database
  reference: https://www.ncbi.nlm.nih.gov/nuccore/NC_005296.1
  locator: Reverse-strand CDS at 4191642 through 4192413, locus TX73_RS18950, /pseudo
    and frameshift note.
  snapshot_sha256: cc17dfed6ac1aac6aaf780137f7a8678938c294e0ec21b7faa1aec75c044d67d
  support: supports
  summary: The full 772-base feature span matches the historic CGA009 sequence. The
    deposited feature is annotated as a pseudogene.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: pime-feature-3
  kind: database
  reference: https://www.ncbi.nlm.nih.gov/nuccore/CP116810.1
  locator: Reverse-strand CDS at 4191643 through 4192414, locus TX73_019230, /pseudo
    and frameshift note.
  snapshot_sha256: 2d68002ff2704f98de315a04dc89dce27a320adae33c889e37482ca8591e900e
  support: supports
  summary: The full 772-base feature span matches the historic CGA009 sequence. The
    deposited feature is annotated as a pseudogene.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: pime-feature-4
  kind: database
  reference: https://www.ncbi.nlm.nih.gov/nuccore/CP113083.1
  locator: Reverse-strand CDS at 4190965 through 4191736, locus OR798_19235, /pseudo
    and frameshift note.
  snapshot_sha256: 2a17fdb8a67a3a2841d59477fe36f6e124272fd4788ae9acb1af4280933d8d51
  support: supports
  summary: The full 772-base feature span matches the historic CGA009 sequence. The
    deposited feature is annotated as a pseudogene.
  accessed_at: '2026-12-15T14:31:13.280409Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Eleven of 112 edges gain organism- and preparation-specific evidence. CGA009
    cells and extracts support the route through pimeloyl-CoA. Two partially purified
    activities yielded the downstream C7 hydroxyacyl-CoA. Comparative genome evidence
    confirms the frameshifted PimE annotation. The identity of the lower C7 catalysts
    remains open.
  target_ids:
  - MetaCyc:P321-PWY
  evidence_ids:
  - native
  - 1994-extract
  - lower-fractions
  - harrison-genetics
  - lower-transcripts
  - genome-correction
  - pime-feature-1
  - pime-feature-2
  - pime-feature-3
  - pime-feature-4
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The 1994 CGA009 original shows the co-migrating hydroxy and keto standards,
    an extract-dependent coupled assay, and mass spectra of derivatized pimelate.
    In 2000 the reported coupled preparative conversion supplied an authentic assay
    substrate. The 2020 RNA comparison independently supports conditional expression
    in the related SA008.1.07 strain. The four genome records retain the complete
    772-base PimE span and frameshift annotation in both historic and corrected coordinates.
    The 1994 reaction product and the 2000 C7 preparation answer chemical questions.
    The 2005 operon study and 2020 RNA measurements answer genetic and expression
    questions. The 2020 badE-labeled mutant also deletes neighboring badD and badF
    coding sequence. GenBank and RefSeq feature tables were compared directly and
    linked to the papers identifying their genome accessions. Corrected CGA009 and
    CGA0092 have separate deposits. The historical RefSeq and original GenBank entries
    share a source sequence.
  target_ids:
  - MetaCyc:P321-PWY
  evidence_ids:
  - native
  - 1994-extract
  - lower-fractions
  - harrison-genetics
  - lower-transcripts
  - genome-correction
  - pime-feature-1
  - pime-feature-2
  - pime-feature-3
  - pime-feature-4
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Retain lower-catalyst-gap. The presence of two lower activities in a partially
    purified preparation is supported. Subunit-level catalytic assignments, C7 oxidation
    by a substitute for PimE, the native physiological electron acceptor and exact
    PimB thiolysis remain open.
  target_ids:
  - MetaCyc:P321-PWY
  evidence_ids:
  - native
  - 1994-extract
  - lower-fractions
  - harrison-genetics
  - lower-transcripts
  - genome-correction
  - pime-feature-1
  - pime-feature-2
  - pime-feature-3
  - pime-feature-4
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - MetaCyc:P321-PWY
  evidence_ids:
  - projection
findings:
- finding_id: lower-catalyst-gap
  issue_key: p321-20261212-lower-catalysts
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Individual lower C7 catalysts in R. palustris remain unresolved
  description: The paired preparation from benzoate-grown cells gave 3-hydroxypimeloyl-CoA,
    but was not identified as PimCD and PimF. The frameshifted PimE locus is conserved
    across original and corrected sequence deposits. Neither PimF nor another protein
    has direct evidence here for the remaining C7 oxidation. Induced pimB RNA does
    not establish 3-oxopimeloyl-CoA thiolysis by PimB.
  target_ids:
  - MetaCyc:P321-PWY
  field_paths:
  - reactions
  - mechanistic_edges
  evidence_ids:
  - native
  - 1994-extract
  - lower-fractions
  - harrison-genetics
  - lower-transcripts
  - genome-correction
  - pime-feature-1
  - pime-feature-2
  - pime-feature-3
  - pime-feature-4
  - predecessor
  normalization_reason: The deposited locus, operon phenotype, distinct substrate-dependent
    transcripts and measured coupled preparation each answer a different part of the
    mechanism. They cannot specify the missing catalyst.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T053831Z-benzoyl-coa-anaerobic-iii-causal-graph
    finding_id: lower-catalyst-gap
actions:
- action_id: resolve-lower-catalysts
  description: Seek isolated or specifically perturbed R. palustris C7 dehydrogenation,
    hydration and thiolysis with product identification and protein identity. Resolve
    electron coupling and any bifunctional PimF assignment within the tested preparation.
  finding_ids:
  - lower-catalyst-gap
  target_ids:
  - MetaCyc:P321-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify enzyme identity, taxon or strain, construct, reaction substrates/products
    and direct biochemical or genetic evidence.
  - Preserve prediction versus measurement and cross-species distinctions; save supported
    changes through native history with a successor scientific review.
limitations:
- Scientific self-review. The two partially purified lower activities were reported
  in a methods paragraph citing unpublished fractionation work. Individual rates,
  cofactors and protein sequences were not given.
- The 1994 TLC system did not resolve cyclic keto and hydroxy intermediates. Its mass
  spectrum reports the derivatized free acid following extraction. The native thioester
  is supported separately.
- The two historic genome files represent an archival annotation and its RefSeq counterpart.
  An intact substrate assay is still needed to determine which protein replaces PimE.
  The RNA-seq strain SA008.1.07 was an adapted derivative.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261213T053831Z-benzoyl-coa-anaerobic-iii-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
