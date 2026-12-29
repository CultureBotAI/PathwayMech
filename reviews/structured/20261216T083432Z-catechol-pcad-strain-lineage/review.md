# PcaD strain ancestry and subunit evidence in catechol degradation

- Review: 20261216T083432Z-catechol-pcad-strain-lineage
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-16T08:33:40.255271Z
- Finished UTC: 2026-12-16T08:34:32.265766Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The PcaD hydrolase used to support the catechol branch came from PRS2260. Its documented ancestry reaches the Pseudomonas putida type strain. That history and the measured peptide sequences support comparison with the NBRC 14164 translation while leaving the historical assembly unresolved.

## Scope And Provenance

I reviewed the maintained pathway, its generated page and graph export, and all findings from the preceding review.

Selection: The catechol pathway cites the PRS2260 PcaD preparation on cat-027. The new evidence concerns the ancestry of that preparation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 95e5cca01d78c3785fdfac2bd29a6e9b68e8b038.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | data/pathways/catechol-degradation-to-beta-ketoadipate.yaml | maintained | catechol degradation to β-ketoadipate |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | The check passed on the two updated records and their shared repository context. |
| just sssom-export | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | The check passed on the two updated records and their shared repository context. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/pcad-strain-lineage-1216/kgx | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | The check passed on the two updated records and their shared repository context. |
| just lint | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | The check passed on the two updated records and their shared repository context. |
| just validate-strict | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | The check passed on the two updated records and their shared repository context. |
| just check-identifiers | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | The check passed on the two updated records and their shared repository context. |
| just validate-history | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | The check passed on the two updated records and their shared repository context. |
| just check-pages | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | The check passed on the two updated records and their shared repository context. |
| just validate | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | The check passed on the two updated records and their shared repository context. |
| just test | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | 8422 passed, 3 skipped, 22 warnings in 8414.70s (2:20:14) |
| git diff --check | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY.

The PcaD hydrolase used to support the catechol branch came from PRS2260. Its documented ancestry reaches the Pseudomonas putida type strain. That history and the measured peptide sequences support comparison with the NBRC 14164 translation while leaving the historical assembly unresolved.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY.

McCorkle et al. name strain 2178 as the parent of PRS2260. The strain tables connect PRS2178 through PRS2015 and PRS2000 to PRS1 (ATCC 12633). NBRC lists that accession as a corresponding deposit of NBRC 14164. BAN52781.1 and the 1980 N terminus agree at 36 of 37 measured positions. A separate peptide matches 21 of 21 residues, but that peptide has no documented source strain.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY.

The 1980 native and denatured mass estimates led to a trimer interpretation. The 1984 monomer statement cites unpublished sequencing. The strain pedigree identifies an ancestral line, while the allele and number of chains in the PRS2260 preparation remain unresolved.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY.

The generated page and graph export agree with cat-027. Both strain tables qualify the PcaD preparation. The substrate, product and catalytic evidence are unchanged.

## Findings

### pcad-assembly: PRS2260 descends from the type strain. The PcaD subunit count remains open.

major / open / confirmed; issue key: aromatic-cleavage-20261212-pcad-assembly.

McCorkle et al. name strain 2178 as the parent of PRS2260. The strain tables connect PRS2178 through PRS2015 and PRS2000 to PRS1 (ATCC 12633). NBRC lists that accession as a corresponding deposit of NBRC 14164. BAN52781.1 and the 1980 N terminus agree at 36 of 37 measured positions. A separate peptide matches 21 of 21 residues, but that peptide has no documented source strain. The 1980 native and denatured mass estimates led to a trimer interpretation. The 1984 monomer statement cites unpublished sequencing. The strain pedigree identifies an ancestral line, while the allele and number of chains in the PRS2260 preparation remain unresolved.

## Recommended Actions And Acceptance Checks

### resolve-pcad-assembly

Seek sequence-resolved native mass or subunit-count evidence for PRS2260 PcaD. Preserve the distinction between the PRS strain pedigree, the NBRC translation and the unassigned donor of the separate peptide.

- Inspect original preparation-specific oligomer measurements and exact sequence or strain identity.
- Preserve competing historical evidence and source-access limits. Write supported corrections through native history and save a successor assessment after required checks.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/catechol-degradation-to-beta-ketoadipate.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 39 top-level edges and 48 references. The strain evidence qualifies the source of PcaD on the RHEA:10185 catalytic edge. |
| predecessor | reviews/structured/20261215T143113Z-catechol-ortho-pcad-peptide-evidence/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The 1980 native and denatured mass estimates led to a trimer interpretation. The 1984 monomer statement cites unpublished sequencing. The strain pedigree identifies an ancestral line, while the allele and number of chains in the PRS2260 preparation remain unresolved. |
| projection | Final generated record page and KGX export for MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/pcad-strain-lineage-1216/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/pcad-strain-lineage-1216/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/pcad-pedigree-application.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | McCorkle et al. name strain 2178 as the parent of PRS2260. The strain tables connect PRS2178 through PRS2015 and PRS2000 to PRS1 (ATCC 12633). NBRC lists that accession as a corresponding deposit of NBRC 14164. |
| pcad-isolate | PMID:7391022; Retained web extraction, Bacterial Strain and Growth Conditions, lines 2147–2167. | supports | The authors describe the hydrolase source PRS2260 as a phage-resistant isolate from strain 2178. |
| pcad-parents | PMID:6501217; Scanned article p. 624, Table 1, PRS2178 and PRS2015 rows, Parent strain column. | supports | The table lists PRS2015 as the parent of PRS2178 and PRS2000 as the parent of PRS2015. |
| pcad-type-origin | PMID:8083169; Scanned article p. 5773, Table 1, first P. putida row. | supports | The strain list identifies PRS2000 as a wild-type derivative of PRS1 (ATCC 12633). |
| pcad-type-catalogue | https://www.nite.go.jp/nbrc/catalogue/NBRCCatalogueDetailServlet?CAT=00014164&amp;ID=IFO; NBRC 14164, catalogue heading and Other Culture Collection No. row. Digest covers only those two public HTML elements separated by a newline. | supports | The issuing catalogue for Pseudomonas putida NBRC 14164 lists ATCC 12633 as a corresponding deposit. |
| pcad-n-terminus | PMID:6776535; Scanned p. 5368, Figure 6, Pseudomonas Hydrolase rows numbered 1–20 and 21–37; Figure 7, bottom row, checks positions 1–30. P. 5366 and reference 4 on p. 5369 identify the source study. | supports | Mature residues 18–19 are Glu–Asn. Residue 36 is Arg. The full numbered N-terminal sequence was inspected against both comparator translations. |
| pcad-tryptic | PMID:3804974; Scanned p. 708, Figure 5, lower enol-lactone hydrolase row and caption, with accompanying Discussion and acknowledgments. | supports | The 21-residue tryptic peptide from P. putida enol-lactone hydrolase was supplied by Yeh. The printed position 60 pertains to the separate dienelactone hydrolase row. The location in the enol-lactone hydrolase and the source strain were not specified. |
| pcad-type-translation | NCBIProtein:BAN52781.1; DDBJ DAD translation, NBRC 14164, gene pcaD, locus PP4_09280, precursor residues 2–38 and 172–192. | supports | Of the N-terminal residues, 36/37 agree. The historical Arg36 aligns to Trp37 of the 263-residue reference translation. The internal peptide matches all 21 residues at 172–192. |
| pcad-kt2440 | UniProtKB:Q88N36; Retained UniProtKB entry, /sequence/value, precursor residues 2–38 and 172–192. | supports | KT2440 differs at three positions in the N-terminal comparison and at two positions in the independently published tryptic peptide comparison. |

## Limits And Additional Notes

- The 1980 strain statement comes from a retained text extraction. Both subsequent strain tables were examined in original page scans.
- PcaD peptide data distinguish the compared protein sequences. Their combination does not establish a complete PRS2260 sequence, exact equality to NBRC 14164, a catalytic cysteine, or the native oligomeric state. The explicit PcaD trimer membership remains withheld.
- The strain tables identify ancestry. The measured peptide sequences and molecular masses retain their original experimental scopes.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T083432Z-catechol-pcad-strain-lineage
kind: record
repository: CultureBotAI/PathwayMech
title: PcaD strain ancestry and subunit evidence in catechol degradation
started_at: '2026-12-16T08:33:40.255271Z'
finished_at: '2026-12-16T08:34:32.265766Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator performed this self-review. It has no independent
    or human sign-off.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: The PcaD hydrolase used to support the catechol branch came from PRS2260.
  Its documented ancestry reaches the Pseudomonas putida type strain. That history
  and the measured peptide sequences support comparison with the NBRC 14164 translation
  while leaving the historical assembly unresolved.
source:
  git_revision: 95e5cca01d78c3785fdfac2bd29a6e9b68e8b038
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
  - path: data/pathways/catechol-degradation-to-beta-ketoadipate.yaml
    sha256: e5b834ce601759a178cce3b0652bc5de5235a023d3df671d17aa626ce268e4ec
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/pcad-pedigree-application.json
    sha256: 84557729cf7656414ecb2bf52df4ca7a98e2dcf9772f784862af35b3575ae6a9
    role: context
  - path: reviews/structured/20261215T143113Z-catechol-ortho-pcad-peptide-evidence/review.yaml
    sha256: cb690816a65a52c60cb500b81f15caf0cd6d6523a3f1315987905f775c7799c8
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
- target_id: MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  path: data/pathways/catechol-degradation-to-beta-ketoadipate.yaml
  label: catechol degradation to β-ketoadipate
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/catechol-degradation-to-beta-ketoadipate.yaml
    role: maintained pathway record
scope:
  description: I reviewed the maintained pathway, its generated page and graph export,
    and all findings from the preceding review.
  selection: The catechol pathway cites the PRS2260 PcaD preparation on cat-027. The
    new evidence concerns the ancestry of that preparation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
checks:
- check_id: gate-1
  name: just render-pages
  command: just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: The check passed on the two updated records and their shared repository
    context.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: The check passed on the two updated records and their shared repository
    context.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/pcad-strain-lineage-1216/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/pcad-strain-lineage-1216/kgx
  status: passed
  required: true
  exit_code: 0
  summary: The check passed on the two updated records and their shared repository
    context.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: The check passed on the two updated records and their shared repository
    context.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: The check passed on the two updated records and their shared repository
    context.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: The check passed on the two updated records and their shared repository
    context.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: The check passed on the two updated records and their shared repository
    context.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: The check passed on the two updated records and their shared repository
    context.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: The check passed on the two updated records and their shared repository
    context.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8422 passed, 3 skipped, 22 warnings in 8414.70s (2:20:14)
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/catechol-degradation-to-beta-ketoadipate.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-16T08:33:43.653892Z'
  support: supports
  snapshot_sha256: e5b834ce601759a178cce3b0652bc5de5235a023d3df671d17aa626ce268e4ec
  summary: The record has 39 top-level edges and 48 references. The strain evidence
    qualifies the source of PcaD on the RHEA:10185 catalytic edge.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T143113Z-catechol-ortho-pcad-peptide-evidence/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-16T08:33:43.653892Z'
  support: context_only
  snapshot_sha256: cb690816a65a52c60cb500b81f15caf0cd6d6523a3f1315987905f775c7799c8
  summary: The 1980 native and denatured mass estimates led to a trimer interpretation.
    The 1984 monomer statement cites unpublished sequencing. The strain pedigree identifies
    an ancestral line, while the allele and number of chains in the PRS2260 preparation
    remain unresolved.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/pcad-strain-lineage-1216/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/pcad-strain-lineage-1216/final-output-checks.json
  accessed_at: '2026-12-16T08:33:43.653892Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. Other records and mappings are unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/pcad-pedigree-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings; implementation scope and source-access limits.
  accessed_at: '2026-12-16T08:33:43.653892Z'
  support: supports
  snapshot_sha256: 84557729cf7656414ecb2bf52df4ca7a98e2dcf9772f784862af35b3575ae6a9
  summary: McCorkle et al. name strain 2178 as the parent of PRS2260. The strain tables
    connect PRS2178 through PRS2015 and PRS2000 to PRS1 (ATCC 12633). NBRC lists that
    accession as a corresponding deposit of NBRC 14164.
- evidence_id: pcad-isolate
  kind: primary_source
  reference: PMID:7391022
  locator: Retained web extraction, Bacterial Strain and Growth Conditions, lines
    2147–2167.
  snapshot_sha256: 86421807d2b899e4bbff1294861b2b459b38042fef2d24712c0f52a8c3690bea
  support: supports
  summary: The authors describe the hydrolase source PRS2260 as a phage-resistant
    isolate from strain 2178.
  accessed_at: '2026-12-16T08:33:43.653892Z'
- evidence_id: pcad-parents
  kind: primary_source
  reference: PMID:6501217
  locator: Scanned article p. 624, Table 1, PRS2178 and PRS2015 rows, Parent strain
    column.
  snapshot_sha256: 97a9a7f3d4330d46686f0695de875383b259936dcf58cb05b4dbe2367ae409b3
  support: supports
  summary: The table lists PRS2015 as the parent of PRS2178 and PRS2000 as the parent
    of PRS2015.
  accessed_at: '2026-12-16T08:33:43.653892Z'
- evidence_id: pcad-type-origin
  kind: primary_source
  reference: PMID:8083169
  locator: Scanned article p. 5773, Table 1, first P. putida row.
  snapshot_sha256: e5f47abbeb8771c15867605846d4baece79616c397a1e975c47c6299d52c45d4
  support: supports
  summary: The strain list identifies PRS2000 as a wild-type derivative of PRS1 (ATCC
    12633).
  accessed_at: '2026-12-16T08:33:43.653892Z'
- evidence_id: pcad-type-catalogue
  kind: database
  reference: https://www.nite.go.jp/nbrc/catalogue/NBRCCatalogueDetailServlet?CAT=00014164&ID=IFO
  locator: NBRC 14164, catalogue heading and Other Culture Collection No. row. Digest
    covers only those two public HTML elements separated by a newline.
  snapshot_sha256: 6814a47dcd58ec88f59305438632af17be0ffccaf3f68dc2a2d0c975e8bb1ae3
  support: supports
  summary: The issuing catalogue for Pseudomonas putida NBRC 14164 lists ATCC 12633
    as a corresponding deposit.
  accessed_at: '2026-12-16T08:33:43.653892Z'
- evidence_id: pcad-n-terminus
  kind: primary_source
  reference: PMID:6776535
  locator: Scanned p. 5368, Figure 6, Pseudomonas Hydrolase rows numbered 1–20 and
    21–37; Figure 7, bottom row, checks positions 1–30. P. 5366 and reference 4 on
    p. 5369 identify the source study.
  support: supports
  snapshot_sha256: da334714258d021e1f51bf57ad0f5b3f514e976e9c0cd979688cd7ed85da7a0f
  summary: Mature residues 18–19 are Glu–Asn. Residue 36 is Arg. The full numbered
    N-terminal sequence was inspected against both comparator translations.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: pcad-tryptic
  kind: primary_source
  reference: PMID:3804974
  locator: Scanned p. 708, Figure 5, lower enol-lactone hydrolase row and caption,
    with accompanying Discussion and acknowledgments.
  support: supports
  snapshot_sha256: 8cd69e142b70dd859ea39b76f4273699eb7a951fa70db210a7ee36a1d687afdc
  summary: The 21-residue tryptic peptide from P. putida enol-lactone hydrolase was
    supplied by Yeh. The printed position 60 pertains to the separate dienelactone
    hydrolase row. The location in the enol-lactone hydrolase and the source strain
    were not specified.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: pcad-type-translation
  kind: primary_source
  reference: NCBIProtein:BAN52781.1
  locator: DDBJ DAD translation, NBRC 14164, gene pcaD, locus PP4_09280, precursor
    residues 2–38 and 172–192.
  support: supports
  snapshot_sha256: 9b5566928226110f862a9dc4e83f11ebf8a1b9916ba2c46d6f163828ff8fe67b
  summary: Of the N-terminal residues, 36/37 agree. The historical Arg36 aligns to
    Trp37 of the 263-residue reference translation. The internal peptide matches all
    21 residues at 172–192.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: pcad-kt2440
  kind: primary_source
  reference: UniProtKB:Q88N36
  locator: Retained UniProtKB entry, /sequence/value, precursor residues 2–38 and
    172–192.
  support: supports
  snapshot_sha256: ddd53c9c676d8848d435db93b0abd422af2b88ad7854893f2770299fe861eef1
  summary: KT2440 differs at three positions in the N-terminal comparison and at two
    positions in the independently published tryptic peptide comparison.
  accessed_at: '2026-12-15T14:31:13.280409Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The PcaD hydrolase used to support the catechol branch came from PRS2260.
    Its documented ancestry reaches the Pseudomonas putida type strain. That history
    and the measured peptide sequences support comparison with the NBRC 14164 translation
    while leaving the historical assembly unresolved.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  evidence_ids:
  - native
  - pcad-isolate
  - pcad-parents
  - pcad-type-origin
  - pcad-type-catalogue
  - pcad-n-terminus
  - pcad-tryptic
  - pcad-type-translation
  - pcad-kt2440
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: McCorkle et al. name strain 2178 as the parent of PRS2260. The strain tables
    connect PRS2178 through PRS2015 and PRS2000 to PRS1 (ATCC 12633). NBRC lists that
    accession as a corresponding deposit of NBRC 14164. BAN52781.1 and the 1980 N
    terminus agree at 36 of 37 measured positions. A separate peptide matches 21 of
    21 residues, but that peptide has no documented source strain.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  evidence_ids:
  - native
  - pcad-isolate
  - pcad-parents
  - pcad-type-origin
  - pcad-type-catalogue
  - pcad-n-terminus
  - pcad-tryptic
  - pcad-type-translation
  - pcad-kt2440
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: The 1980 native and denatured mass estimates led to a trimer interpretation.
    The 1984 monomer statement cites unpublished sequencing. The strain pedigree identifies
    an ancestral line, while the allele and number of chains in the PRS2260 preparation
    remain unresolved.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  evidence_ids:
  - native
  - pcad-isolate
  - pcad-parents
  - pcad-type-origin
  - pcad-type-catalogue
  - pcad-n-terminus
  - pcad-tryptic
  - pcad-type-translation
  - pcad-kt2440
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The generated page and graph export agree with cat-027. Both strain tables
    qualify the PcaD preparation. The substrate, product and catalytic evidence are
    unchanged.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  evidence_ids:
  - projection
findings:
- finding_id: pcad-assembly
  issue_key: aromatic-cleavage-20261212-pcad-assembly
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: PRS2260 descends from the type strain. The PcaD subunit count remains open.
  description: McCorkle et al. name strain 2178 as the parent of PRS2260. The strain
    tables connect PRS2178 through PRS2015 and PRS2000 to PRS1 (ATCC 12633). NBRC
    lists that accession as a corresponding deposit of NBRC 14164. BAN52781.1 and
    the 1980 N terminus agree at 36 of 37 measured positions. A separate peptide matches
    21 of 21 residues, but that peptide has no documented source strain. The 1980
    native and denatured mass estimates led to a trimer interpretation. The 1984 monomer
    statement cites unpublished sequencing. The strain pedigree identifies an ancestral
    line, while the allele and number of chains in the PRS2260 preparation remain
    unresolved.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  field_paths:
  - participants[id=MetaCyc:CPLX-2761]
  - mechanistic_edges[id=cat-027]
  - references[id=PMID:7391022]
  - references[id=PMID:6501217]
  - references[id=PMID:8083169]
  - references[id=NCBIProtein:BAN52781.1]
  evidence_ids:
  - native
  - pcad-isolate
  - pcad-parents
  - pcad-type-origin
  - pcad-type-catalogue
  - pcad-n-terminus
  - pcad-tryptic
  - pcad-type-translation
  - pcad-kt2440
  - predecessor
  normalization_reason: The PRS2260 ancestry and the comparator choice are documented.
    The available data do not establish the oligomeric state of that preparation.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/catechol-degradation-to-beta-ketoadipate.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T161317Z-catechol-ortho-putida-causal-graph
    finding_id: pcad-assembly
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-pcad-catechol-ortho-putida-evidence-followup
    finding_id: pcad-assembly
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-catechol-ortho-pcad-peptide-evidence
    finding_id: pcad-assembly
actions:
- action_id: resolve-pcad-assembly
  description: Seek sequence-resolved native mass or subunit-count evidence for PRS2260
    PcaD. Preserve the distinction between the PRS strain pedigree, the NBRC translation
    and the unassigned donor of the separate peptide.
  finding_ids:
  - pcad-assembly
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/catechol-degradation-to-beta-ketoadipate.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect original preparation-specific oligomer measurements and exact sequence
    or strain identity.
  - Preserve competing historical evidence and source-access limits. Write supported
    corrections through native history and save a successor assessment after required
    checks.
limitations:
- The 1980 strain statement comes from a retained text extraction. Both subsequent
  strain tables were examined in original page scans.
- PcaD peptide data distinguish the compared protein sequences. Their combination
  does not establish a complete PRS2260 sequence, exact equality to NBRC 14164, a
  catalytic cysteine, or the native oligomeric state. The explicit PcaD trimer membership
  remains withheld.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T143113Z-catechol-ortho-pcad-peptide-evidence
  relationship: This review reassesses every finding in the preceding review and retains
    its issue keys.
notes:
- The strain tables identify ancestry. The measured peptide sequences and molecular
  masses retain their original experimental scopes.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
