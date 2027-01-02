# Scientific successor review of superpathway of N-acetylglucosamine, N-acetylmannosamine and N-acetylneuraminate degradation

- Review: 20261215T214147Z-amino-sugar-nagc-operator-assays
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Two primary studies place GlcNAc6P inhibition of NagC on operator-bound material and distinguish the NagC, Mlc and cAMP/CAP effects on manX expression. The D-ManNAc pool retains its evidence-supported resolution.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:GLCMANNANAUT-PWY | data/pathways/amino-sugar-superpathway.yaml | maintained | superpathway of N-acetylglucosamine, N-acetylmannosamine and N-acetylneuraminate degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:GLCMANNANAUT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:GLCMANNANAUT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | MetaCyc:GLCMANNANAUT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:GLCMANNANAUT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:GLCMANNANAUT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:GLCMANNANAUT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:GLCMANNANAUT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:GLCMANNANAUT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:GLCMANNANAUT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:GLCMANNANAUT-PWY | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | MetaCyc:GLCMANNANAUT-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:GLCMANNANAUT-PWY.

Two primary studies place GlcNAc6P inhibition of NagC on operator-bound material and distinguish the NagC, Mlc and cAMP/CAP effects on manX expression. The D-ManNAc pool retains its evidence-supported resolution.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:GLCMANNANAUT-PWY.

Five regulatory edges now distinguish matched WT and mutant extracts, overexpression, chromosomal genotype, promoter-specific response and the earlier NagB activity observations. The input-structure finding retains its existing minor scope. The Pennetier and Plumbridge publisher PDFs provide original gels and gene-expression reporter comparisons. The 1995 operator-binding abstract and the 2009 NagB and regulon experiments carry separate endpoints. The independently replayed model and chemical-identifier history remain applicable.

### Explicit predecessor finding reassessment

completeness: concern. Targets: MetaCyc:GLCMANNANAUT-PWY.

Retain the open minor D-ManNAc identifier and transported-anomer finding. The regulation studies address a distinct evidence-placement and direction question.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:GLCMANNANAUT-PWY.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### bigg-input-stereochemistry: Current universal structural cross-reference and transporter-selected sugar form remain unresolved

minor / open / confirmed; issue key: amino-sugar-bacteria-20261213-bigg-input-stereochemistry.

The modeled input is the D-ManNAc pool. The later universal key matches the historical open-chain drawing, which is the enantiomer of current ChEBI:17122. The assayed uptake pool supplies no microscopic anomer and the model carries both open-chain and cyclic cross-references. An exact chemical alias or exclusive transported form still lacks evidence.

## Recommended Actions And Acceptance Checks

### resolve-bigg-input-stereochemistry

Retain BiGG:acmana as the original D-series model pool. Reassess the external annotation if the issuer documents its provenance or correction. An exact transported molecular form requires a K-12 ManNAc experiment that distinguishes anomers or open chain.

- Retain exact inspected source bytes, claim-specific locators and preparation or structure identity.
- Write supported changes through native history and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/amino-sugar-superpathway.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 134 top-level edges, 0 detailed contexts, and 82 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T143113Z-amino-sugar-mannac-model-deposit/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Retain the open minor D-ManNAc identifier and transported-anomer finding. The regulation studies address a distinct evidence-placement and direction question. |
| projection | Final generated record page and KGX export for MetaCyc:GLCMANNANAUT-PWY; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | Five regulatory edges now distinguish matched WT and mutant extracts, overexpression, chromosomal genotype, promoter-specific response and the earlier NagB activity observations. The input-structure finding retains its existing minor scope. |
| model-deposit | PMID:29020004 https://doi.org/10.1038/nbt.3956; Supplementary Data set 1, iML1515.json and gzip-compressed iML1515.xml. Inspect acmana_p, acmanap_c and ACMANAptspp in both representations. | supports | The original author files specify the D-series name and one-to-one transported substrate and product. Only the archived SBML records chemical cross-references, including both open-chain and cyclic entries. |
| whole-cell-uptake | PMID:9864311 https://pmc.ncbi.nlm.nih.gov/articles/PMC103530/; Transport assays, Table 5, Results on manXYZ and nagBA gene products, and Discussion of the C2 epimer of GlcNAc. | supports | The authors measured uptake of [6-3H]ManNAc with cold carrier in K-12 derivatives. Values of 0.66 and 1.39 for Ymc and its mlc::Tc derivative are means of two cultures. The paper identifies ManNAc as the C2 epimer and leaves the transported anomer unmeasured. |
| universal-structure | BiGG:acmana https://bigg.ucsd.edu/universal/metabolites/acmana; Universal metabolite database_links entries for ChEBI, MNX Chemical and InChI Key. | supports | The universal BiGG entry carries the disputed key and historical MNXM2403 link. |
| pubchem-structure | PubChem:22952041 https://pubchem.ncbi.nlm.nih.gov/compound/22952041; CID, complete Standard InChI, IUPAC stereocentres and matching universal key. | supports | This structure reproduces the archived open-chain enantiomer. |
| historic-map | https://www.metanetx.org/ftp/2.0/chem_xref.tsv; Complete release 2.0 chem_xref.tsv lines 891 and 13384. Exact rows retained. | supports | The BiGG link was inferred, whereas the CHEBI:17122 link was attributed structural identity. |
| historic-structure | https://www.metanetx.org/ftp/3.0/chem_prop.tsv; Complete release 3.0 chem_prop.tsv line 2478. Exact row retained. | supports | MNXM2403 was named D-ManNAc and carried the /m0/s1 drawing and the universal BiGG key. The source column names chebi:17122. |
| chebi-before | https://ftp.ebi.ac.uk/pub/databases/chebi/archive/chebi_legacy/archive/rel156/Flat_file_tab_delimited/chebiId_inchi_3star.tsv; Release 156 chebiId_inchi_3star.tsv, rows 1602 and 20021. | supports | On the October 2017 release, 17122 has the /m0/s1 open-chain structure and 63153 has an unspecified ring anomer. |
| chebi-after | https://ftp.ebi.ac.uk/pub/databases/chebi/archive/chebi_legacy/archive/rel157/Flat_file_tab_delimited/chebiId_inchi_3star.tsv; Release 157 chebiId_inchi_3star.tsv, rows 1602 and 20025. | supports | On the November 2017 release, 17122 has the /m1/s1 open-chain structure and the ring entry retains its previous InChI. |
| superseded-id | https://www.metanetx.org/ftp/4.0/chem_depr.tsv; Release 4.0 chem_depr.tsv lines 15885–15889, selected rows. | supports | Five replacements were issued for MNXM2403. |
| default-resolution | https://www.metanetx.org/chem_info/MNXM2403; Deprecation banner and JSON-LD. | supports | The default current display selects alpha-D and explicitly notes alternative mappings. |
| catalog-context | https://arcincusa.com/templates/archome/images/arc_images/catalog/ARC_2025_CATALOG.pdf; Manufacturer 2025 catalogue, ART 0102-250 µCi and ART 0102-1 mCi. | context_only | The later catalog names the matching C6-labeled class as D-ManNAc, with specific activity 30–60 Ci/mmol. The original study reported 15 Ci/mmol. The 1999 lot is unidentified. |
| nagc-effector-gel | PMID:18067539; Pp. 368–369, Figures 4B and 5; p. 375, EMSA. | supports | Extract-derived WT NagC lost DNA complexes on added GlcNAc6P; the E244A and E266A preparations retained binding. nagE reporter complementation provides a separate cellular readout. |
| manx-regulator-comparisons | PMID:9484892; Pp. 373–374, Tables 2–5, reporter and strain footnotes. | supports | Δcya cAMP addition and Δcrp complementation test the positive system. Chromosomal nagC disruption and overexpressed NagC affect manX reporter expression on separate baselines. |

## Limits And Additional Notes

- The extract EMSA reports a concentration-dependent recovery of DNA-bound complexes across extract dilutions at one effector concentration. It supplies neither a purified NagC–sugar binding constant nor a measure of physiological operator occupancy.
- High-copy repression of manX and the smaller native-dose reporter effect have different strain and preparation contexts. The quantitative assays do not establish a universal growth-condition response.
- The original D-ManNAc model pool is supported; the transported anomer and external universal-key reconciliation remain explicitly unresolved.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-amino-sugar-nagc-operator-assays
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of superpathway of N-acetylglucosamine, N-acetylmannosamine
  and N-acetylneuraminate degradation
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
summary: Two primary studies place GlcNAc6P inhibition of NagC on operator-bound material
  and distinguish the NagC, Mlc and cAMP/CAP effects on manX expression. The D-ManNAc
  pool retains its evidence-supported resolution.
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
  - path: data/pathways/amino-sugar-superpathway.yaml
    sha256: e90e70ca81ac24109a6210f307dca1cd423c9f14532842ffb3d1b45b14e319b1
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261215T143113Z-amino-sugar-mannac-model-deposit/review.yaml
    sha256: 393541f7b0246605b69fc99405f0a478584fea2db8e31fdec8fd4e06d8b21177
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
- target_id: MetaCyc:GLCMANNANAUT-PWY
  path: data/pathways/amino-sugar-superpathway.yaml
  label: superpathway of N-acetylglucosamine, N-acetylmannosamine and N-acetylneuraminate
    degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/amino-sugar-superpathway.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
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
  - MetaCyc:GLCMANNANAUT-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/amino-sugar-superpathway.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: e90e70ca81ac24109a6210f307dca1cd423c9f14532842ffb3d1b45b14e319b1
  summary: The current native record has 134 top-level edges, 0 detailed contexts,
    and 82 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T143113Z-amino-sugar-mannac-model-deposit/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: 393541f7b0246605b69fc99405f0a478584fea2db8e31fdec8fd4e06d8b21177
  summary: Retain the open minor D-ManNAc identifier and transported-anomer finding.
    The regulation studies address a distinct evidence-placement and direction question.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:GLCMANNANAUT-PWY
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
  summary: Five regulatory edges now distinguish matched WT and mutant extracts, overexpression,
    chromosomal genotype, promoter-specific response and the earlier NagB activity
    observations. The input-structure finding retains its existing minor scope.
- evidence_id: model-deposit
  kind: primary_source
  reference: PMID:29020004 https://doi.org/10.1038/nbt.3956
  locator: Supplementary Data set 1, iML1515.json and gzip-compressed iML1515.xml.
    Inspect acmana_p, acmanap_c and ACMANAptspp in both representations.
  snapshot_sha256: e799bb0e266224f3f79a63ccffad98d4bec9a9aa29b4884de86be177138770a1
  support: supports
  summary: The original author files specify the D-series name and one-to-one transported
    substrate and product. Only the archived SBML records chemical cross-references,
    including both open-chain and cyclic entries.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: whole-cell-uptake
  kind: primary_source
  reference: PMID:9864311 https://pmc.ncbi.nlm.nih.gov/articles/PMC103530/
  locator: Transport assays, Table 5, Results on manXYZ and nagBA gene products, and
    Discussion of the C2 epimer of GlcNAc.
  snapshot_sha256: 97f5ff5403babf4d137e00ce9387ed2c83b3d11ad796788ac6108d008fda74ac
  support: supports
  summary: The authors measured uptake of [6-3H]ManNAc with cold carrier in K-12 derivatives.
    Values of 0.66 and 1.39 for Ymc and its mlc::Tc derivative are means of two cultures.
    The paper identifies ManNAc as the C2 epimer and leaves the transported anomer
    unmeasured.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: universal-structure
  kind: database
  reference: BiGG:acmana https://bigg.ucsd.edu/universal/metabolites/acmana
  locator: Universal metabolite database_links entries for ChEBI, MNX Chemical and
    InChI Key.
  snapshot_sha256: 8e743394275d7d02cbda062775c72166305426085cfaf56450184544fd86f3d5
  support: supports
  summary: The universal BiGG entry carries the disputed key and historical MNXM2403
    link.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pubchem-structure
  kind: database
  reference: PubChem:22952041 https://pubchem.ncbi.nlm.nih.gov/compound/22952041
  locator: CID, complete Standard InChI, IUPAC stereocentres and matching universal
    key.
  snapshot_sha256: 652d2eab7c31f8e8cf58320c19f30543bad2067fc1a7553f049813cca24b5485
  support: supports
  summary: This structure reproduces the archived open-chain enantiomer.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: historic-map
  kind: database
  reference: https://www.metanetx.org/ftp/2.0/chem_xref.tsv
  locator: Complete release 2.0 chem_xref.tsv lines 891 and 13384. Exact rows retained.
  snapshot_sha256: 20b6750b90654c734e18a02dfeef0cc716237681b98611473f2d86ccd765ab1c
  support: supports
  summary: The BiGG link was inferred, whereas the CHEBI:17122 link was attributed
    structural identity.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: historic-structure
  kind: database
  reference: https://www.metanetx.org/ftp/3.0/chem_prop.tsv
  locator: Complete release 3.0 chem_prop.tsv line 2478. Exact row retained.
  snapshot_sha256: 5f75bb0d131f14be31b902de76b859e2116bc5d2076b8bbf4ae2e906c31d64a6
  support: supports
  summary: MNXM2403 was named D-ManNAc and carried the /m0/s1 drawing and the universal
    BiGG key. The source column names chebi:17122.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: chebi-before
  kind: database
  reference: https://ftp.ebi.ac.uk/pub/databases/chebi/archive/chebi_legacy/archive/rel156/Flat_file_tab_delimited/chebiId_inchi_3star.tsv
  locator: Release 156 chebiId_inchi_3star.tsv, rows 1602 and 20021.
  snapshot_sha256: 8ddb1836588d8716865a60b95d05a6fb16e1d27b77c1acd07adab91da04076f5
  support: supports
  summary: On the October 2017 release, 17122 has the /m0/s1 open-chain structure
    and 63153 has an unspecified ring anomer.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: chebi-after
  kind: database
  reference: https://ftp.ebi.ac.uk/pub/databases/chebi/archive/chebi_legacy/archive/rel157/Flat_file_tab_delimited/chebiId_inchi_3star.tsv
  locator: Release 157 chebiId_inchi_3star.tsv, rows 1602 and 20025.
  snapshot_sha256: 15ba9e84cbdd8956a4e0eca9e4b050d5748f1133c6c0f2eb7124ee2bd5ab7a96
  support: supports
  summary: On the November 2017 release, 17122 has the /m1/s1 open-chain structure
    and the ring entry retains its previous InChI.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: superseded-id
  kind: database
  reference: https://www.metanetx.org/ftp/4.0/chem_depr.tsv
  locator: Release 4.0 chem_depr.tsv lines 15885–15889, selected rows.
  snapshot_sha256: 08a590735c1ab8e7715fa17be2690fc12b7703855f6b7279aaf6066cf9d0b267
  support: supports
  summary: Five replacements were issued for MNXM2403.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: default-resolution
  kind: database
  reference: https://www.metanetx.org/chem_info/MNXM2403
  locator: Deprecation banner and JSON-LD.
  snapshot_sha256: 40e03d5dfd1c272e7a26ddf5bfd9bbd183f6e727aaf618bbd8c735a028bfbe88
  support: supports
  summary: The default current display selects alpha-D and explicitly notes alternative
    mappings.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: catalog-context
  kind: database
  reference: https://arcincusa.com/templates/archome/images/arc_images/catalog/ARC_2025_CATALOG.pdf
  locator: Manufacturer 2025 catalogue, ART 0102-250 µCi and ART 0102-1 mCi.
  snapshot_sha256: b61bd27f030551d6423a2cb1c29563200cd391ca11923665e6560ae22f4e48b1
  support: context_only
  summary: The later catalog names the matching C6-labeled class as D-ManNAc, with
    specific activity 30–60 Ci/mmol. The original study reported 15 Ci/mmol. The 1999
    lot is unidentified.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: nagc-effector-gel
  kind: primary_source
  reference: PMID:18067539
  locator: Pp. 368–369, Figures 4B and 5; p. 375, EMSA.
  snapshot_sha256: 6ce1b27d31e8db5111a64aa7e71db8012e153413cf2f9f64190cf29e880f2b45
  support: supports
  summary: Extract-derived WT NagC lost DNA complexes on added GlcNAc6P; the E244A
    and E266A preparations retained binding. nagE reporter complementation provides
    a separate cellular readout.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: manx-regulator-comparisons
  kind: primary_source
  reference: PMID:9484892
  locator: Pp. 373–374, Tables 2–5, reporter and strain footnotes.
  snapshot_sha256: d948eaf235af4c897edf7adb070eecdb464cd96633b67e7a211739212f0ee317
  support: supports
  summary: Δcya cAMP addition and Δcrp complementation test the positive system. Chromosomal
    nagC disruption and overexpressed NagC affect manX reporter expression on separate
    baselines.
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Two primary studies place GlcNAc6P inhibition of NagC on operator-bound
    material and distinguish the NagC, Mlc and cAMP/CAP effects on manX expression.
    The D-ManNAc pool retains its evidence-supported resolution.
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
  evidence_ids:
  - native
  - model-deposit
  - whole-cell-uptake
  - universal-structure
  - pubchem-structure
  - historic-map
  - historic-structure
  - chebi-before
  - chebi-after
  - superseded-id
  - default-resolution
  - catalog-context
  - nagc-effector-gel
  - manx-regulator-comparisons
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Five regulatory edges now distinguish matched WT and mutant extracts, overexpression,
    chromosomal genotype, promoter-specific response and the earlier NagB activity
    observations. The input-structure finding retains its existing minor scope. The
    Pennetier and Plumbridge publisher PDFs provide original gels and gene-expression
    reporter comparisons. The 1995 operator-binding abstract and the 2009 NagB and
    regulon experiments carry separate endpoints. The independently replayed model
    and chemical-identifier history remain applicable.
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
  evidence_ids:
  - native
  - model-deposit
  - whole-cell-uptake
  - universal-structure
  - pubchem-structure
  - historic-map
  - historic-structure
  - chebi-before
  - chebi-after
  - superseded-id
  - default-resolution
  - catalog-context
  - nagc-effector-gel
  - manx-regulator-comparisons
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Retain the open minor D-ManNAc identifier and transported-anomer finding.
    The regulation studies address a distinct evidence-placement and direction question.
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
  evidence_ids:
  - native
  - model-deposit
  - whole-cell-uptake
  - universal-structure
  - pubchem-structure
  - historic-map
  - historic-structure
  - chebi-before
  - chebi-after
  - superseded-id
  - default-resolution
  - catalog-context
  - nagc-effector-gel
  - manx-regulator-comparisons
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
  evidence_ids:
  - projection
findings:
- finding_id: bigg-input-stereochemistry
  issue_key: amino-sugar-bacteria-20261213-bigg-input-stereochemistry
  category: identity
  severity: minor
  status: open
  certainty: confirmed
  title: Current universal structural cross-reference and transporter-selected sugar
    form remain unresolved
  description: The modeled input is the D-ManNAc pool. The later universal key matches
    the historical open-chain drawing, which is the enantiomer of current ChEBI:17122.
    The assayed uptake pool supplies no microscopic anomer and the model carries both
    open-chain and cyclic cross-references. An exact chemical alias or exclusive transported
    form still lacks evidence.
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
  field_paths:
  - description
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - model-deposit
  - whole-cell-uptake
  - universal-structure
  - pubchem-structure
  - historic-map
  - historic-structure
  - chebi-before
  - chebi-after
  - superseded-id
  - default-resolution
  - catalog-context
  - nagc-effector-gel
  - manx-regulator-comparisons
  - predecessor
  normalization_reason: Use the original author model and K-12 primary study to determine
    biological scope. The issuer release change and MNXref row comparison account
    for the chemical discrepancy without requiring an exact substrate microstate for
    the supported transport edge.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/amino-sugar-superpathway.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T000111Z-amino-sugar-bacteria-causal-graph
    finding_id: bigg-input-stereochemistry
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T070100Z-amino-sugar-structure-followup
    finding_id: bigg-input-stereochemistry
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-amino-sugar-mannac-model-deposit
    finding_id: bigg-input-stereochemistry
actions:
- action_id: resolve-bigg-input-stereochemistry
  description: Retain BiGG:acmana as the original D-series model pool. Reassess the
    external annotation if the issuer documents its provenance or correction. An exact
    transported molecular form requires a K-12 ManNAc experiment that distinguishes
    anomers or open chain.
  finding_ids:
  - bigg-input-stereochemistry
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/amino-sugar-superpathway.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain exact inspected source bytes, claim-specific locators and preparation or
    structure identity.
  - Write supported changes through native history and save a successor scientific
    review.
limitations:
- The extract EMSA reports a concentration-dependent recovery of DNA-bound complexes
  across extract dilutions at one effector concentration. It supplies neither a purified
  NagC–sugar binding constant nor a measure of physiological operator occupancy.
- High-copy repression of manX and the smaller native-dose reporter effect have different
  strain and preparation contexts. The quantitative assays do not establish a universal
  growth-condition response.
- The original D-ManNAc model pool is supported; the transported anomer and external
  universal-key reconciliation remain explicitly unresolved.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T143113Z-amino-sugar-mannac-model-deposit
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
