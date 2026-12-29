# Scientific successor review of Acetogenesis

- Review: 20261215T214147Z-woodii-native-and-alternate-catalysts
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

WikiPathways proposes FdhF1/HycB1 as alternative HDCR components in A. woodii. The physiological complex captured by purification contained FdhF2/HycB2/HycB3/HydA2. Mixed-cell peptides distinguish HycB1 and the modern FolD candidate Awo_c09280. The mass-spectrometric FdhF1 match is ambiguous after allowing isobaric I/L residues. Both alternative HDCR assignments and the assignment of the measured NAD(H) activity to H6LBX6 are predictions. Bound the measured native-complex flavin spectrum, chromatographic FMN identity and 1.9 FMN per complex to the two predicted MetF and RnfC2 binding sites.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| WikiPathways:WP5019 | data/pathways/acetogenesis.yaml | maintained | Acetogenesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | WikiPathways:WP5019 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | WikiPathways:WP5019 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | WikiPathways:WP5019 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | WikiPathways:WP5019 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | WikiPathways:WP5019 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | WikiPathways:WP5019 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | WikiPathways:WP5019 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | WikiPathways:WP5019 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | WikiPathways:WP5019 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | WikiPathways:WP5019 | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | WikiPathways:WP5019 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: WikiPathways:WP5019.

WikiPathways proposes FdhF1/HycB1 as alternative HDCR components in A. woodii. The physiological complex captured by purification contained FdhF2/HycB2/HycB3/HydA2. Mixed-cell peptides distinguish HycB1 and the modern FolD candidate Awo_c09280. The mass-spectrometric FdhF1 match is ambiguous after allowing isobaric I/L residues. Both alternative HDCR assignments and the assignment of the measured NAD(H) activity to H6LBX6 are predictions. Bound the measured native-complex flavin spectrum, chromatographic FMN identity and 1.9 FMN per complex to the two predicted MetF and RnfC2 binding sites.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: WikiPathways:WP5019.

The four biochemically isolated HDCR subunits each have independently distinguishable peptides in the whole-cell proteome. One HycB1 peptide is diagnostic in the search database under isobaric Ile/Leu matching. The alternative FdhF1 assignment remains ambiguous even though MaxQuant labels one peptide unique. Modern FolD peptides establish expression of the exact Awo_c09280 protein. WikiPathways assigns H6LBX6 to NADH-dependent methenyl-THF reduction. The 1984 purified enzyme and later preparations establish NAD(H)-dependent activity in A. woodii. PXD026569 identifies the Awo_c09280 product in whole cells. The exact gene-to-activity assignment on this edge remains a prediction: no measured peptide links the purified 1984 enzyme to this protein. WikiPathways proposes FdhF1/HycB1 as alternative HDCR components in A. woodii. The physiological complex captured by purification contained FdhF2/HycB2/HycB3/HydA2. Mixed-cell peptides distinguish HycB1 and the modern FolD candidate Awo_c09280. The mass-spectrometric FdhF1 match is ambiguous after allowing isobaric I/L residues. Both alternative HDCR assignments and the assignment of the measured NAD(H) activity to H6LBX6 are predictions. The native MetF/MetV/RnfC2 complex purified without added flavins showed a spectral peak near 380 nm. Thin-layer chromatography identified FMN after acid precipitation of the protein. The authors calculated 1.9 mol FMN per mol of complex and proposed flavin-binding sites in MetF and RnfC2. The measurements did not localize either FMN to an individual chain. Read the deposited MaxQuant protein groups, peptide-level tandem identifications, raw-file-to-experiment summary, original sample key and exact reference FASTA for PXD026569. Compared all seven sequences against independently issued UniProt records, checked all candidate peptides against the complete search proteome and read the independent 2023 paper’s Table 1 as transcript counts. Read the original spectrum caption and adjacent chromatographic and stoichiometric results in PMID:25733614.

### Explicit predecessor finding reassessment

completeness: concern. Targets: WikiPathways:WP5019.

The current Awo_c09280 gene product is detected by 28 distinct peptide sequences and HycB1 by one distinguishing peptide in defined cultures. All three peptides listed for FdhF1 are shared or isobaric with FdhF2. Modern protein occurrence leaves two questions open: the molecular identity and NADP(H) comparison of the historical enzyme, and the composition and activity of the proposed FdhF1/HycB1 complex. The relevant projected edge explicitly marks the untested molecular assignment as a prediction. The additional two source-level assignments retain their endpoints and are explicitly marked as predictions.

### Native and generated graph agreement

representation: supported. Targets: WikiPathways:WP5019.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### woodii-protein-assignments: Historical folate dehydrogenase identity, cofactor discrimination and alternative HDCR assembly remain unresolved

major / open / confirmed; issue key: woodii-20261213-folate-hdcr-assignments.

The current Awo_c09280 gene product is detected by 28 distinct peptide sequences and HycB1 by one distinguishing peptide in defined cultures. All three peptides listed for FdhF1 are shared or isobaric with FdhF2. Modern protein occurrence leaves two questions open: the molecular identity and NADP(H) comparison of the historical enzyme, and the composition and activity of the proposed FdhF1/HycB1 complex.

## Recommended Actions And Acceptance Checks

### resolve-woodii-protein-assignments

Seek evidence linking the original purified dehydrogenase to the exact FolD protein and a direct NADP(H) comparison. Distinguish FdhF1 from FdhF2 using diagnostic evidence other than equal-mass Ile/Leu substitutions, and test whether a defined active complex includes FdhF1 with HycB1.

- Distinguish native strain, purified enzyme, recombinant construct and inferred homology evidence.
- Do not substitute NADP/cyclohydrolase or membrane-Rnf automatic annotations for organism-specific experiments.
- Preserve original source assertions, save corrections through native history and persist a successor scientific assessment after all gates and generated review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/acetogenesis.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 97 top-level edges, 0 detailed contexts, and 42 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T143113Z-woodii-folate-hdcr-preparations/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The current Awo_c09280 gene product is detected by 28 distinct peptide sequences and HycB1 by one distinguishing peptide in defined cultures. All three peptides listed for FdhF1 are shared or isobaric with FdhF2. Modern protein occurrence leaves two questions open: the molecular identity and NADP(H) comparison of the historical enzyme, and the composition and activity of the proposed FdhF1/HycB1 complex. The relevant projected edge explicitly marks the untested molecular assignment as a prediction. The additional two source-level assignments retain their endpoints and are explicitly marked as predictions. |
| projection | Final generated record page and KGX export for WikiPathways:WP5019; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The four biochemically isolated HDCR subunits each have independently distinguishable peptides in the whole-cell proteome. One HycB1 peptide is diagnostic in the search database under isobaric Ile/Leu matching. The alternative FdhF1 assignment remains ambiguous even though MaxQuant labels one peptide unique. Modern FolD peptides establish expression of the exact Awo_c09280 protein. WikiPathways assigns H6LBX6 to NADH-dependent methenyl-THF reduction. The 1984 purified enzyme and later preparations establish NAD(H)-dependent activity in A. woodii. PXD026569 identifies the Awo_c09280 product in whole cells. The exact gene-to-activity assignment on this edge remains a prediction: no measured peptide links the purified 1984 enzyme to this protein. WikiPathways proposes FdhF1/HycB1 as alternative HDCR components in A. woodii. The physiological complex captured by purification contained FdhF2/HycB2/HycB3/HydA2. Mixed-cell peptides distinguish HycB1 and the modern FolD candidate Awo_c09280. The mass-spectrometric FdhF1 match is ambiguous after allowing isobaric I/L residues. Both alternative HDCR assignments and the assignment of the measured NAD(H) activity to H6LBX6 are predictions. The native MetF/MetV/RnfC2 complex purified without added flavins showed a spectral peak near 380 nm. Thin-layer chromatography identified FMN after acid precipitation of the protein. The authors calculated 1.9 mol FMN per mol of complex and proposed flavin-binding sites in MetF and RnfC2. The measurements did not localize either FMN to an individual chain. |
| folate-kinetics | PMID:6608524 https://pubmed.ncbi.nlm.nih.gov/6608524/; Europe PMC author abstract, kinetics and enzyme properties. | supports | The purified A. woodii enzyme reduced methenyl-THF with NADH and oxidized methylene-THF with NAD+. The abstract gives Km values for NAD, NADH and the folates, and reports no cyclohydrolase activity in this preparation. The original comparative NADP(H) data and protein sequence remain unverified. |
| folate-preparations | PMID:25733614 https://pubmed.ncbi.nlm.nih.gov/25733614/; Original PMC HTML. Experimental methods, MTHF-DH activity assay. Results, electron-donor experiment for purified MTHFR and final paragraph on stimulation of methyl-THF oxidation. Figure 5. | supports | The separate enriched dehydrogenase fraction oxidized methylene-THF with NAD+ and had a major band near 33 kDa. The coupled assay used this fraction with purified MTHFR to oxidize methyl-THF and reduce NAD+. The negative NADPH result concerns purified MTHFR in the separate electron-donor experiment. |
| woodii-extracts | PMID:30003650 https://publikationen.ub.uni-frankfurt.de/files/54776/kremp_2018_postprint.pdf; Institutional PDF, Results p. 4371, right column. Strain and cell-extract preparation pp. 4380–4381. Enzyme assays p. 4381. | supports | Kremp et al. associate methylene-THF dehydrogenase transcripts with Awo_c09280 and report activities of 11.9 and 12.7 U/mg in native extracts from fructose- and methanol-grown DSMZ 1030, respectively. The assay monitored methylene-THF-dependent reduction of 1 mM NAD+. These extract measurements do not isolate activity of a sequence-identified protein. |
| locus-identity | UniProtKB:H6LBX6 https://rest.uniprot.org/uniprotkb/H6LBX6.json; Exact unreviewed entry, primaryAccession, genes[0].orderedLocusNames, sequence, proteinDescription, annotation attribution. | supports | H6LBX6 is the 301-residue Awo_c09280 product with predicted mass 32,784 Da. The bifunctional NADP/cyclohydrolase annotation has homology-based evidence. Mass agreement with an enriched band cannot establish sequence identity. |
| conditional-hdcr-expression | PMID:34313456 https://pmc.ncbi.nlm.nih.gov/articles/PMC8407422/; NCBI JATS, Results, Genome-scale determination of translation levels. First HDCR comparison at Fig. 1B and Text S1. Growth conditions and profiling methods. | supports | The authors classified fdhF1 and hycB1 as unexpressed at transcript and ribosome-profiling levels in both fructose- and H2/CO2-grown cells. Other HDCR genes showed higher transcription and translation under H2/CO2. The experiment does not measure assembly or establish protein absence under other conditions. |
| purified-hdcr | PMID:26833643 https://pubmed.ncbi.nlm.nih.gov/26833643/; Original Wiley PDF, Results, p. 1312 and Fig. 1A on p. 1313. | supports | The native heterotrophic preparation contains four subunits. Fig. 1A identifies FdhF2, HycB2, HycB3 and HydA2. The study discusses FdhF1 as a possible alternative. No FdhF1/HycB1 complex was isolated in the inspected preparation. |
| diagram-catalysts | WikiPathways:WP5019 https://raw.githubusercontent.com/wikipathways/wikipathways-assets/main/pathways/WP5019/WP5019.gpml; Exact original GPML id192c7b4a, cffef, id58e440b7 and ide2e37f0. | supports | The source assigns FolD on the methenyl-to-methylene step and proposes FdhF1/HycB1 in a separate alternative HDCR. These source assertions identify the scope of each retained positive edge. |
| proteome-affiliation | PMID:34537366; PXD026569 project and published original sample and search tables. PRIDE project reference lists PMID 34537366. | supports | The deposited sample key covers five conditions. The raw-file summary links experiment D8 to sample key D88. Protein groups and peptide records measure peptide-level evidence in separate cultures; they do not measure assembly. |
| proteome-isoforms | PMID:34537366; PXD026569 proteinGroups.txt and peptides.txt. WP_014355214.1/215.1/216.1 and deposited RefSeq search FASTA. | supports | FdhF1 has three assigned peptide sequences. Two are directly shared with FdhF2 and the third differs only in isobaric leucine/isoleucine positions. HycB1 has one distinguishing peptide with eight tandem assignments. Different runs contain the independently distinguishable peptides of the four isolated subunits. |
| proteome-fold | PMID:34537366; PXD026569 WP_014355322.1, peptides.txt and proteinGroups.txt. Whole-sequence comparison against UniProt H6LBX6 and original search FASTA. | supports | FolD has 28 distinguishing peptides across the dataset with 72.8% protein-group sequence coverage. Distinguishing tandem evidence occurs in each of fifteen sample runs. The modern proteome neither measures cofactor specificity nor assigns the older purification. |
| fructose-transcripts | PMID:37150590; Original article Table 1, fructose-grown wild type and ∆metVF; Methods, harvest at OD600 0.2. | supports | Table 1 reports 256, 44 and 11,292 wild-type counts for fdhF1, hycB1 and folD, respectively. The deletion sample gave 280, 38 and 48,052. These counts are distinct from threshold calls in earlier transcript and ribosome profiling and from the later-inspected peptide data. |
| state-or-assignment-observation | PMID:34537366; PXD026569, MaxQuant proteinGroups.txt and peptides.txt paired to the deposited FASTA; DSM1030 whole-cell material in the 5-member community. | supports | Twenty-eight sequence-distinguishing peptides identify the Awo_c09280 product in whole-cell material. Protein expression does not determine the sequence of the historical enzyme preparation. |
| explicit-source-predictions | WikiPathways:WP5019; GPML directed catalyst links for FdhF1 and HycB1 to idee9950c3. | supports | The source proposes two alternative HDCR protein assignments. The purified complex used different paralogs. |
| mthfr-intact-fmn-sites | PMID:25733614 https://pubmed.ncbi.nlm.nih.gov/25733614/; Results, “Basic biochemical properties of the MTHFR of A. woodii,” first paragraph and Figure 3. Figure 3 plots the spectrum of the intact preparation. The accompanying results report flavin extraction, thin-layer chromatography, the calculated FMN content and the proposed protein sites. | supports | The native MetF/MetV/RnfC2 complex purified without added flavins showed a spectral peak near 380 nm. Thin-layer chromatography identified FMN after acid precipitation of the protein. The authors calculated 1.9 mol FMN per mol of complex and proposed flavin-binding sites in MetF and RnfC2. The measurements did not localize either FMN to an individual chain. |

## Limits And Additional Notes

- The original 1984 article remains available here only through its author abstract. The unreviewed 301-residue UniProt assignment and 33-kDa major band do not establish a sequence correspondence.
- The 2015 negative NADPH result applies to purified MTHFR. Its coupled Figure 5 assayed NAD+ and does not rank the dinucleotide preferences of the enriched dehydrogenase.
- The 2018 rates refer to complete cell extracts. The source assigns a locus to transcripts and does not give a purified, sequence-identified Awo_c09280 cofactor comparison.
- The 2021 expression classification applies to the sampled fructose and H2/CO2 cultures. Other conditions and the physical existence and polarity of an alternative HDCR remain open.
- The earlier limits for additional diagram catalysts, FMN site attribution, HydC/HydD preparation scope, model ferredoxin, membrane-Rnf connections and adapted CO-growth phenotypes remain.
- The PXD026569 analysis used authors’ reported search results. Counting distinguishable peptides does not estimate abundance across different proteins or establish composition of a purified enzyme preparation. The manuscript’s physiological flux model is not used as an experimental reaction measurement.
- Figure 3 and the FMN measurement concern the intact native enzyme. The sequence-site assignments do not establish which subunit carries a particular flavin or the amount bound to either subunit.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-woodii-native-and-alternate-catalysts
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of Acetogenesis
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
summary: WikiPathways proposes FdhF1/HycB1 as alternative HDCR components in A. woodii.
  The physiological complex captured by purification contained FdhF2/HycB2/HycB3/HydA2.
  Mixed-cell peptides distinguish HycB1 and the modern FolD candidate Awo_c09280.
  The mass-spectrometric FdhF1 match is ambiguous after allowing isobaric I/L residues.
  Both alternative HDCR assignments and the assignment of the measured NAD(H) activity
  to H6LBX6 are predictions. Bound the measured native-complex flavin spectrum, chromatographic
  FMN identity and 1.9 FMN per complex to the two predicted MetF and RnfC2 binding
  sites.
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
  - path: data/pathways/acetogenesis.yaml
    sha256: c1283065ff968339a135d9e1591bb0b6a54bd9f1a7f5a08a1f3d54bd8e766d3a
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261215T143113Z-woodii-folate-hdcr-preparations/review.yaml
    sha256: f44199bd54ce5893bef1372cc1227171afef50a20b1a074e396719131bf0f7db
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
- target_id: WikiPathways:WP5019
  path: data/pathways/acetogenesis.yaml
  label: Acetogenesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/acetogenesis.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - WikiPathways:WP5019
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
  - WikiPathways:WP5019
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5019
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5019
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5019
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5019
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5019
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5019
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5019
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5019
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
  target_ids:
  - WikiPathways:WP5019
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - WikiPathways:WP5019
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/acetogenesis.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: c1283065ff968339a135d9e1591bb0b6a54bd9f1a7f5a08a1f3d54bd8e766d3a
  summary: The current native record has 97 top-level edges, 0 detailed contexts,
    and 42 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T143113Z-woodii-folate-hdcr-preparations/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: f44199bd54ce5893bef1372cc1227171afef50a20b1a074e396719131bf0f7db
  summary: 'The current Awo_c09280 gene product is detected by 28 distinct peptide
    sequences and HycB1 by one distinguishing peptide in defined cultures. All three
    peptides listed for FdhF1 are shared or isobaric with FdhF2. Modern protein occurrence
    leaves two questions open: the molecular identity and NADP(H) comparison of the
    historical enzyme, and the composition and activity of the proposed FdhF1/HycB1
    complex. The relevant projected edge explicitly marks the untested molecular assignment
    as a prediction. The additional two source-level assignments retain their endpoints
    and are explicitly marked as predictions.'
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for WikiPathways:WP5019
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
  summary: 'The four biochemically isolated HDCR subunits each have independently
    distinguishable peptides in the whole-cell proteome. One HycB1 peptide is diagnostic
    in the search database under isobaric Ile/Leu matching. The alternative FdhF1
    assignment remains ambiguous even though MaxQuant labels one peptide unique. Modern
    FolD peptides establish expression of the exact Awo_c09280 protein. WikiPathways
    assigns H6LBX6 to NADH-dependent methenyl-THF reduction. The 1984 purified enzyme
    and later preparations establish NAD(H)-dependent activity in A. woodii. PXD026569
    identifies the Awo_c09280 product in whole cells. The exact gene-to-activity assignment
    on this edge remains a prediction: no measured peptide links the purified 1984
    enzyme to this protein. WikiPathways proposes FdhF1/HycB1 as alternative HDCR
    components in A. woodii. The physiological complex captured by purification contained
    FdhF2/HycB2/HycB3/HydA2. Mixed-cell peptides distinguish HycB1 and the modern
    FolD candidate Awo_c09280. The mass-spectrometric FdhF1 match is ambiguous after
    allowing isobaric I/L residues. Both alternative HDCR assignments and the assignment
    of the measured NAD(H) activity to H6LBX6 are predictions. The native MetF/MetV/RnfC2
    complex purified without added flavins showed a spectral peak near 380 nm. Thin-layer
    chromatography identified FMN after acid precipitation of the protein. The authors
    calculated 1.9 mol FMN per mol of complex and proposed flavin-binding sites in
    MetF and RnfC2. The measurements did not localize either FMN to an individual
    chain.'
- evidence_id: folate-kinetics
  kind: primary_source
  reference: PMID:6608524 https://pubmed.ncbi.nlm.nih.gov/6608524/
  locator: Europe PMC author abstract, kinetics and enzyme properties.
  support: supports
  snapshot_sha256: 8b50bdf90ea4498473e5adaf47104cc45278616db3f6b7f73fc8ac4175c83ff3
  summary: The purified A. woodii enzyme reduced methenyl-THF with NADH and oxidized
    methylene-THF with NAD+. The abstract gives Km values for NAD, NADH and the folates,
    and reports no cyclohydrolase activity in this preparation. The original comparative
    NADP(H) data and protein sequence remain unverified.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: folate-preparations
  kind: primary_source
  reference: PMID:25733614 https://pubmed.ncbi.nlm.nih.gov/25733614/
  locator: Original PMC HTML. Experimental methods, MTHF-DH activity assay. Results,
    electron-donor experiment for purified MTHFR and final paragraph on stimulation
    of methyl-THF oxidation. Figure 5.
  support: supports
  snapshot_sha256: 5ed710896af8baec495b404fd1738ab93b24a13ca2cce1b5074a428683213d7e
  summary: The separate enriched dehydrogenase fraction oxidized methylene-THF with
    NAD+ and had a major band near 33 kDa. The coupled assay used this fraction with
    purified MTHFR to oxidize methyl-THF and reduce NAD+. The negative NADPH result
    concerns purified MTHFR in the separate electron-donor experiment.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: woodii-extracts
  kind: primary_source
  reference: PMID:30003650 https://publikationen.ub.uni-frankfurt.de/files/54776/kremp_2018_postprint.pdf
  locator: Institutional PDF, Results p. 4371, right column. Strain and cell-extract
    preparation pp. 4380–4381. Enzyme assays p. 4381.
  support: supports
  snapshot_sha256: 8039afeb8cd7d50cebb8e2589bf8f858f7840955cf8828320486c6cada8135a0
  summary: Kremp et al. associate methylene-THF dehydrogenase transcripts with Awo_c09280
    and report activities of 11.9 and 12.7 U/mg in native extracts from fructose-
    and methanol-grown DSMZ 1030, respectively. The assay monitored methylene-THF-dependent
    reduction of 1 mM NAD+. These extract measurements do not isolate activity of
    a sequence-identified protein.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: locus-identity
  kind: database
  reference: UniProtKB:H6LBX6 https://rest.uniprot.org/uniprotkb/H6LBX6.json
  locator: Exact unreviewed entry, primaryAccession, genes[0].orderedLocusNames, sequence,
    proteinDescription, annotation attribution.
  support: supports
  snapshot_sha256: cddefdbe1e0c4b2919ff5132cc4591a8029d7cfd256ed846cbffb50d200d9ba9
  summary: H6LBX6 is the 301-residue Awo_c09280 product with predicted mass 32,784
    Da. The bifunctional NADP/cyclohydrolase annotation has homology-based evidence.
    Mass agreement with an enriched band cannot establish sequence identity.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: conditional-hdcr-expression
  kind: primary_source
  reference: PMID:34313456 https://pmc.ncbi.nlm.nih.gov/articles/PMC8407422/
  locator: NCBI JATS, Results, Genome-scale determination of translation levels. First
    HDCR comparison at Fig. 1B and Text S1. Growth conditions and profiling methods.
  support: supports
  snapshot_sha256: a1c986818d93a9ef5b9618d89cef9e48294fa8737bceee980b91fdfc95a264c6
  summary: The authors classified fdhF1 and hycB1 as unexpressed at transcript and
    ribosome-profiling levels in both fructose- and H2/CO2-grown cells. Other HDCR
    genes showed higher transcription and translation under H2/CO2. The experiment
    does not measure assembly or establish protein absence under other conditions.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: purified-hdcr
  kind: primary_source
  reference: PMID:26833643 https://pubmed.ncbi.nlm.nih.gov/26833643/
  locator: Original Wiley PDF, Results, p. 1312 and Fig. 1A on p. 1313.
  support: supports
  snapshot_sha256: 8b5519b0a938a1d6495dcce485d0017c3d6b6c3ea1aa7db2bae3dd76dd487e60
  summary: The native heterotrophic preparation contains four subunits. Fig. 1A identifies
    FdhF2, HycB2, HycB3 and HydA2. The study discusses FdhF1 as a possible alternative.
    No FdhF1/HycB1 complex was isolated in the inspected preparation.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: diagram-catalysts
  kind: database
  reference: WikiPathways:WP5019 https://raw.githubusercontent.com/wikipathways/wikipathways-assets/main/pathways/WP5019/WP5019.gpml
  locator: Exact original GPML id192c7b4a, cffef, id58e440b7 and ide2e37f0.
  support: supports
  snapshot_sha256: 6e9813b9ec10cf602774230591614b93cc000004b2c91e241ab253239f47924a
  summary: The source assigns FolD on the methenyl-to-methylene step and proposes
    FdhF1/HycB1 in a separate alternative HDCR. These source assertions identify the
    scope of each retained positive edge.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: proteome-affiliation
  kind: database
  reference: PMID:34537366
  locator: PXD026569 project and published original sample and search tables. PRIDE
    project reference lists PMID 34537366.
  snapshot_sha256: 545a61e0d04075ba50e09bd15c2731cb46ab52d1cf6e1944d13ca50556be086f
  summary: The deposited sample key covers five conditions. The raw-file summary links
    experiment D8 to sample key D88. Protein groups and peptide records measure peptide-level
    evidence in separate cultures; they do not measure assembly.
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: proteome-isoforms
  kind: primary_source
  reference: PMID:34537366
  locator: PXD026569 proteinGroups.txt and peptides.txt. WP_014355214.1/215.1/216.1
    and deposited RefSeq search FASTA.
  snapshot_sha256: faffbb70d678d1c43be5908335b650947a5c2908dc392c3e982dd42a185e8dcb
  summary: FdhF1 has three assigned peptide sequences. Two are directly shared with
    FdhF2 and the third differs only in isobaric leucine/isoleucine positions. HycB1
    has one distinguishing peptide with eight tandem assignments. Different runs contain
    the independently distinguishable peptides of the four isolated subunits.
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: proteome-fold
  kind: primary_source
  reference: PMID:34537366
  locator: PXD026569 WP_014355322.1, peptides.txt and proteinGroups.txt. Whole-sequence
    comparison against UniProt H6LBX6 and original search FASTA.
  snapshot_sha256: faffbb70d678d1c43be5908335b650947a5c2908dc392c3e982dd42a185e8dcb
  summary: FolD has 28 distinguishing peptides across the dataset with 72.8% protein-group
    sequence coverage. Distinguishing tandem evidence occurs in each of fifteen sample
    runs. The modern proteome neither measures cofactor specificity nor assigns the
    older purification.
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fructose-transcripts
  kind: primary_source
  reference: PMID:37150590
  locator: Original article Table 1, fructose-grown wild type and ∆metVF; Methods,
    harvest at OD600 0.2.
  snapshot_sha256: 8645c008b81bdd681fea7faa6fa38ead326598f6af73ae02b04dcad6bd90c614
  summary: Table 1 reports 256, 44 and 11,292 wild-type counts for fdhF1, hycB1 and
    folD, respectively. The deletion sample gave 280, 38 and 48,052. These counts
    are distinct from threshold calls in earlier transcript and ribosome profiling
    and from the later-inspected peptide data.
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: state-or-assignment-observation
  kind: primary_source
  reference: PMID:34537366
  locator: PXD026569, MaxQuant proteinGroups.txt and peptides.txt paired to the deposited
    FASTA; DSM1030 whole-cell material in the 5-member community.
  summary: Twenty-eight sequence-distinguishing peptides identify the Awo_c09280 product
    in whole-cell material. Protein expression does not determine the sequence of
    the historical enzyme preparation.
  snapshot_sha256: 600c4aff34606af0d6bf8c2d03bbf15cd1b92a9c41fa937bda1075ace910a340
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: explicit-source-predictions
  kind: database
  reference: WikiPathways:WP5019
  locator: GPML directed catalyst links for FdhF1 and HycB1 to idee9950c3.
  summary: The source proposes two alternative HDCR protein assignments. The purified
    complex used different paralogs.
  snapshot_sha256: 6e9813b9ec10cf602774230591614b93cc000004b2c91e241ab253239f47924a
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: mthfr-intact-fmn-sites
  kind: primary_source
  reference: PMID:25733614 https://pubmed.ncbi.nlm.nih.gov/25733614/
  locator: Results, “Basic biochemical properties of the MTHFR of A. woodii,” first
    paragraph and Figure 3. Figure 3 plots the spectrum of the intact preparation.
    The accompanying results report flavin extraction, thin-layer chromatography,
    the calculated FMN content and the proposed protein sites.
  support: supports
  snapshot_sha256: 5ed710896af8baec495b404fd1738ab93b24a13ca2cce1b5074a428683213d7e
  summary: The native MetF/MetV/RnfC2 complex purified without added flavins showed
    a spectral peak near 380 nm. Thin-layer chromatography identified FMN after acid
    precipitation of the protein. The authors calculated 1.9 mol FMN per mol of complex
    and proposed flavin-binding sites in MetF and RnfC2. The measurements did not
    localize either FMN to an individual chain.
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: WikiPathways proposes FdhF1/HycB1 as alternative HDCR components in A.
    woodii. The physiological complex captured by purification contained FdhF2/HycB2/HycB3/HydA2.
    Mixed-cell peptides distinguish HycB1 and the modern FolD candidate Awo_c09280.
    The mass-spectrometric FdhF1 match is ambiguous after allowing isobaric I/L residues.
    Both alternative HDCR assignments and the assignment of the measured NAD(H) activity
    to H6LBX6 are predictions. Bound the measured native-complex flavin spectrum,
    chromatographic FMN identity and 1.9 FMN per complex to the two predicted MetF
    and RnfC2 binding sites.
  target_ids:
  - WikiPathways:WP5019
  evidence_ids:
  - native
  - folate-kinetics
  - folate-preparations
  - woodii-extracts
  - locus-identity
  - conditional-hdcr-expression
  - purified-hdcr
  - diagram-catalysts
  - proteome-affiliation
  - proteome-isoforms
  - proteome-fold
  - fructose-transcripts
  - state-or-assignment-observation
  - explicit-source-predictions
  - mthfr-intact-fmn-sites
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: 'The four biochemically isolated HDCR subunits each have independently
    distinguishable peptides in the whole-cell proteome. One HycB1 peptide is diagnostic
    in the search database under isobaric Ile/Leu matching. The alternative FdhF1
    assignment remains ambiguous even though MaxQuant labels one peptide unique. Modern
    FolD peptides establish expression of the exact Awo_c09280 protein. WikiPathways
    assigns H6LBX6 to NADH-dependent methenyl-THF reduction. The 1984 purified enzyme
    and later preparations establish NAD(H)-dependent activity in A. woodii. PXD026569
    identifies the Awo_c09280 product in whole cells. The exact gene-to-activity assignment
    on this edge remains a prediction: no measured peptide links the purified 1984
    enzyme to this protein. WikiPathways proposes FdhF1/HycB1 as alternative HDCR
    components in A. woodii. The physiological complex captured by purification contained
    FdhF2/HycB2/HycB3/HydA2. Mixed-cell peptides distinguish HycB1 and the modern
    FolD candidate Awo_c09280. The mass-spectrometric FdhF1 match is ambiguous after
    allowing isobaric I/L residues. Both alternative HDCR assignments and the assignment
    of the measured NAD(H) activity to H6LBX6 are predictions. The native MetF/MetV/RnfC2
    complex purified without added flavins showed a spectral peak near 380 nm. Thin-layer
    chromatography identified FMN after acid precipitation of the protein. The authors
    calculated 1.9 mol FMN per mol of complex and proposed flavin-binding sites in
    MetF and RnfC2. The measurements did not localize either FMN to an individual
    chain. Read the deposited MaxQuant protein groups, peptide-level tandem identifications,
    raw-file-to-experiment summary, original sample key and exact reference FASTA
    for PXD026569. Compared all seven sequences against independently issued UniProt
    records, checked all candidate peptides against the complete search proteome and
    read the independent 2023 paper’s Table 1 as transcript counts. Read the original
    spectrum caption and adjacent chromatographic and stoichiometric results in PMID:25733614.'
  target_ids:
  - WikiPathways:WP5019
  evidence_ids:
  - native
  - folate-kinetics
  - folate-preparations
  - woodii-extracts
  - locus-identity
  - conditional-hdcr-expression
  - purified-hdcr
  - diagram-catalysts
  - proteome-affiliation
  - proteome-isoforms
  - proteome-fold
  - fructose-transcripts
  - state-or-assignment-observation
  - explicit-source-predictions
  - mthfr-intact-fmn-sites
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: 'The current Awo_c09280 gene product is detected by 28 distinct peptide
    sequences and HycB1 by one distinguishing peptide in defined cultures. All three
    peptides listed for FdhF1 are shared or isobaric with FdhF2. Modern protein occurrence
    leaves two questions open: the molecular identity and NADP(H) comparison of the
    historical enzyme, and the composition and activity of the proposed FdhF1/HycB1
    complex. The relevant projected edge explicitly marks the untested molecular assignment
    as a prediction. The additional two source-level assignments retain their endpoints
    and are explicitly marked as predictions.'
  target_ids:
  - WikiPathways:WP5019
  evidence_ids:
  - native
  - folate-kinetics
  - folate-preparations
  - woodii-extracts
  - locus-identity
  - conditional-hdcr-expression
  - purified-hdcr
  - diagram-catalysts
  - proteome-affiliation
  - proteome-isoforms
  - proteome-fold
  - fructose-transcripts
  - state-or-assignment-observation
  - explicit-source-predictions
  - mthfr-intact-fmn-sites
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - WikiPathways:WP5019
  evidence_ids:
  - projection
findings:
- finding_id: woodii-protein-assignments
  issue_key: woodii-20261213-folate-hdcr-assignments
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: Historical folate dehydrogenase identity, cofactor discrimination and alternative
    HDCR assembly remain unresolved
  description: 'The current Awo_c09280 gene product is detected by 28 distinct peptide
    sequences and HycB1 by one distinguishing peptide in defined cultures. All three
    peptides listed for FdhF1 are shared or isobaric with FdhF2. Modern protein occurrence
    leaves two questions open: the molecular identity and NADP(H) comparison of the
    historical enzyme, and the composition and activity of the proposed FdhF1/HycB1
    complex.'
  target_ids:
  - WikiPathways:WP5019
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/acetogenesis.yaml
    role: maintained pathway record
  field_paths:
  - mechanistic_edges[id=causal-review-46]
  - mechanistic_edges[id=causal-review-30]
  - mechanistic_edges[id=causal-review-31]
  - references[id=PMID:6608524]
  - references[id=PMID:30003650]
  - references[id=PMID:34313456]
  evidence_ids:
  - native
  - folate-kinetics
  - folate-preparations
  - woodii-extracts
  - locus-identity
  - conditional-hdcr-expression
  - purified-hdcr
  - diagram-catalysts
  - predecessor
  - proteome-affiliation
  - proteome-isoforms
  - proteome-fold
  - fructose-transcripts
  normalization_reason: Keep native sequence detection, historical enzyme identity
    and physical assembly as separate claims. Search-table uniqueness alone did not
    distinguish the formate-dehydrogenase paralogs.
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T173557Z-acetogenesis-woodii-causal-graph
    finding_id: woodii-protein-assignments
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-woodii-folate-hdcr-preparations
    finding_id: woodii-protein-assignments
actions:
- action_id: resolve-woodii-protein-assignments
  description: Seek evidence linking the original purified dehydrogenase to the exact
    FolD protein and a direct NADP(H) comparison. Distinguish FdhF1 from FdhF2 using
    diagnostic evidence other than equal-mass Ile/Leu substitutions, and test whether
    a defined active complex includes FdhF1 with HycB1.
  finding_ids:
  - woodii-protein-assignments
  target_ids:
  - WikiPathways:WP5019
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/acetogenesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Distinguish native strain, purified enzyme, recombinant construct and inferred
    homology evidence.
  - Do not substitute NADP/cyclohydrolase or membrane-Rnf automatic annotations for
    organism-specific experiments.
  - Preserve original source assertions, save corrections through native history and
    persist a successor scientific assessment after all gates and generated review.
limitations:
- The original 1984 article remains available here only through its author abstract.
  The unreviewed 301-residue UniProt assignment and 33-kDa major band do not establish
  a sequence correspondence.
- The 2015 negative NADPH result applies to purified MTHFR. Its coupled Figure 5 assayed
  NAD+ and does not rank the dinucleotide preferences of the enriched dehydrogenase.
- The 2018 rates refer to complete cell extracts. The source assigns a locus to transcripts
  and does not give a purified, sequence-identified Awo_c09280 cofactor comparison.
- The 2021 expression classification applies to the sampled fructose and H2/CO2 cultures.
  Other conditions and the physical existence and polarity of an alternative HDCR
  remain open.
- The earlier limits for additional diagram catalysts, FMN site attribution, HydC/HydD
  preparation scope, model ferredoxin, membrane-Rnf connections and adapted CO-growth
  phenotypes remain.
- The PXD026569 analysis used authors’ reported search results. Counting distinguishable
  peptides does not estimate abundance across different proteins or establish composition
  of a purified enzyme preparation. The manuscript’s physiological flux model is not
  used as an experimental reaction measurement.
- Figure 3 and the FMN measurement concern the intact native enzyme. The sequence-site
  assignments do not establish which subunit carries a particular flavin or the amount
  bound to either subunit.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T143113Z-woodii-folate-hdcr-preparations
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
