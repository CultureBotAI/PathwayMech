# Scientific successor review of benzoyl-CoA degradation II (anaerobic)

- Review: 20261218T082408Z-cib-benzoate-repression-aab
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-18T08:24:02.004669Z
- Finished UTC: 2026-12-18T08:24:08.871121Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In CIB, BoxR and BzdR repress bzd transcription and benzoyl-CoA relieves BzdR repression in vitro. AabC and AabD remain predictions for the lower reactions. The earlier K172 and SB gaps remain open.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 1e4e3da4b3105638a2a782c6c137deed6d16a7d4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:CENTBENZCOA-PWY | data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml | maintained | benzoyl-CoA degradation II (anaerobic) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-acyl-release-1218/kgx | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:CENTBENZCOA-PWY | 8448 passed, 3 skipped, 22 warnings in 8262.50s (2:17:42) |
| git diff --check | passed | True | MetaCyc:CENTBENZCOA-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:CENTBENZCOA-PWY.

In CIB, BoxR and BzdR repress bzd transcription and benzoyl-CoA relieves BzdR repression in vitro. AabC and AabD remain predictions for the lower reactions. The earlier K172 and SB gaps remain open.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:CENTBENZCOA-PWY.

Native CIB data, separate reporters and tagged protein assays agree on PN repression. Ligand binding in the linker deletion did not restore transcription. The extract experiment supports consumption of benzoyl-CoA with provisional identification of the diene. The CIB model enters at the hydroxyacyl intermediate. Gene identity, growth and expression support two candidates. The evidence leaves their seven-carbon activities unresolved. The eight material transfers retain their individual source scope.

### Explicit predecessor finding reassessment

completeness: concern. Targets: MetaCyc:CENTBENZCOA-PWY.

Keep the K172 enzyme gap open. Preserve the separate SB and CIB predictions and the exact gel label. The CIB evidence cannot identify a K172 catalyst.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:CENTBENZCOA-PWY.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### lower-catalyst-gap: Lower catalysts remain unresolved in K172 and predicted in SB and CIB

major / open / confirmed; issue key: centbenzcoa-20261212-lower-catalysts.

K172 extracts yielded labeled 3-hydroxypimelyl-CoA. The original study treated conversion to glutaryl-CoA as hypothetical. In the separate SB model, Hcd and SaHcd1 are oxidation candidates and Act1 and Act2 are thiolysis candidates. Proteomics also places these proteins in four-carbon metabolism. Their individual seven-carbon activities and the K172 enzyme identities remain unresolved. In CIB, aabC disruption delayed growth on benzoate and aabD transcripts were detected. Neither result assigns the proposed seven-carbon reaction to an individual protein.

## Recommended Actions And Acceptance Checks

### resolve-lower-catalysts

Seek strain-specific evidence for oxidation of 3-hydroxypimelyl-CoA and thiolysis of 3-oxopimeloyl-CoA in K172. Check the substrates, products and nucleotide specificity separately for each SB proposal. Keep the K172 and SB evidence distinct. Check the CIB AabC and AabD substrates separately and resolve the second-cluster discrepancy against independent biochemical evidence.

- Verify enzyme identity, taxon or strain, construct, reaction substrates/products and direct biochemical or genetic evidence.
- Preserve prediction versus measurement and cross-species distinctions; save supported changes through native history with a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 98 top-level edges and 107 references. CIB transcriptional control and relief of repression are distinct from two proposed lower enzyme assignments. The five earlier SB predictions remain. |
| predecessor | reviews/structured/20261216T174424Z-syntrophus-c7-evidence-correction/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Keep the K172 enzyme gap open. Preserve the separate SB and CIB predictions and the exact gel label. The CIB evidence cannot identify a K172 catalyst. |
| projection | Final generated record page and KGX export for MetaCyc:CENTBENZCOA-PWY; .temp/causal-graphs-2026-12-10/microbial-acyl-release-1218/final-projection-reading.json and .temp/causal-graphs-2026-12-10/microbial-acyl-release-1218/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-acyl-reactions-application.json; Record-specific candidate, primary and structured source bindings and separate evidence limitations. | supports | Native CIB data, separate reporters and tagged protein assays agree on PN repression. Ligand binding in the linker deletion did not restore transcription. The extract experiment supports consumption of benzoyl-CoA with provisional identification of the diene. |
| sb-route | DOI:10.1111/1462-2920.14601; OSTI combined PDF pp. 7–9, lines 138–166 and 178–184, and p. 35, Figure 1. Discussion p. 15, lines 328–332. | supports | The SB diagram places the BamQ product before net BamA ring opening. Two oxidoreductases and two thiolases appear beside the lower seven-carbon reactions and again in four-carbon metabolism. The authors distinguish the proposed reverse direction from the forward chemistry. |
| sb-abundance | DOI:10.1111/1462-2920.14601; Table S1, combined PDF pp. 51–54. Benz Cocult column, rows SYN_RS09145, SYN_RS14115, SYN_RS14110 and SYN_RS12490 and footnotes a–c. | supports | The respective peptide shares were 0.536, 1.514, 1.103 and 0.969 percent. The table links new and old locus tags. Neither peptide shares nor co-detection identify the substrate used by each protein. |
| sahcd1-structure | PMID:37227375; Abstract, opening paragraph of the Introduction, Section 2.1, Figure 3c and Section 4, Conclusion. | supports | Dinh et al. identify SaHcd1 as SYN_RS14115. The authors propose NAD+ or NADP+ for seven-carbon oxidation. Their structure supports an oxidoreductase fold. Functional confirmation remains open. |
| sb-proteins | UniProtKB:Q2LXS6; UniProtKB 2026_04 search JSON, results[0–3], primaryAccession, organism, genes[0].orfNames, submitted names and RefSeq cross-references. | supports | The four SB entries map SYN_01681, SYN_01310, SYN_01680 and SYN_02642 to Q2LXR7, Q2LUN4, Q2LXS6 and Q2LWQ5 respectively. The unreviewed entries support identity. Their submitted names do not establish substrate specificity. |
| sb-refseq | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=NC_007759.1&amp;rettype=gff3&amp;retmode=text; NC_007759.1 GFF3, species line, gene and child CDS rows for SYN_RS09145, SYN_RS14115, SYN_RS14110 and SYN_RS12490. | supports | Each gene carries the corresponding old tag from Table S1. Each child protein accession agrees with the UniProt RefSeq cross-reference in taxon 56780. |
| sahcd1-deposition | https://files.rcsb.org/download/7SUB.cif; 7SUB mmCIF, entity source, structure reference sequence differences, entity table and diffraction resolution. | supports | The 1.78 Å deposition links SYN_01680 to Q2LXS6. The deposited chain has tag residues. Glycerol and water are present alongside the protein. The deposit does not show binding of a nicotinamide cofactor or a seven-carbon CoA substrate. |
| lower-oxidation | MetaCyc:1.1.1.259-RXN; MetaCyc 27.0 XML Reaction, left, right, orphan and reaction-direction. | supports | This reversible NAD-dependent reaction remains YES-PUTATIVE without a listed enzyme. Only the NAD+ alternative is represented by this particular equation. |
| k172-nmr-timecourse | PMID:8436125; Koch et al., Eur. J. Biochem. 211, pp. 649–650, K172 identity and extract; pp. 654–655, Table 1 and compound 7 configuration; pp. 656–657 and p. 659, Fig. 7A filled circles. | supports | Benzoate-grown K172 extracts yielded 3-hydroxypimelyl-CoA labeled at C2–C7. Compound 7 appeared after one minute in the radiotracer series. The authors explicitly left its absolute configuration unresolved. |
| k172-onward-hypothesis | PMID:8436125; Koch et al., p. 660, Fig. 8, compounds 7 and 12 and caption; p. 659 discussion adjacent to Fig. 7. | supports | The authors identify the route from measured compound 7 to glutaryl-CoA (12) as hypothetical. Their comparator glutaryl-CoA dehydrogenase study starts downstream of both targeted reactions. |
| cib-reduction | PMID:15317781; Fig. 2A–B and Results on p. 5767. | supports | The CIB extract consumed labeled benzoyl-CoA. Omission of extract and omission of hydrolysis gave distinct controls. Spot 2 migrated with the diene acid from a Thauera preparation. HPLC comigration was reported without a trace. This supports a tentative diene assignment. |
| cib-operon | PMID:15317781; Fig. 3B–C, Table 3 and transcriptional organization on p. 5772. | supports | The tested transcript junctions and the bzdR to bzdN boundary support separate regulatory and catabolic transcripts. The candidate reductase genes lead the PN-controlled operon. Sequence comparison and extract activity provide different levels of support. |
| cib-transcripts | PMID:22303008; PMC3322966, Figs. 8–9 and Results on cross-regulation. | supports | The native bzdN and boxD readouts distinguish two promoters. Native CIB regulator disruptions, shifts with tagged proteins and heterologous reporter assays support repression of PN. The aerobic box promoter ligand result cannot establish BoxR ligand action at PN. |
| cib-pn-reporter | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/cf6b/3322966/41a3f384d8d2/zbc0151202180008.jpg; PMC3322966, Fig. 8A, C and D. Original image verified against the retained compressed media. | supports | BoxR and BzdR extracts shifted PN. In the separate PN reporter assay either regulator reduced signal from roughly 130 to below 10 Miller units. Panel A shows lanes 1–5 and c. The caption describes lanes 2–6 for the titration, so no lane-specific concentrations are assigned. |
| cib-pn-native | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/cf6b/3322966/d5727c3ca389/zbc0151202180009.jpg; PMC3322966, Fig. 9, striped PN bars for the four CIB genotypes. | supports | On alanine the bzdR disruption had the larger single effect. The double mutant reached a PN signal similar to the induced parent. Filled PD bars refer to the other route. |
| cib-proteins | NCBIProtein:AAQ08805.1; Nine-record GenPept XML, entries 7 and 8, source, accession-version and CDS fields. | supports | CIB CCD33120.1 and AAQ08805.1 identify BoxR and BzdR respectively. The source taxon and original CDS records distinguish the two regulators. The XML digest covers both proteins. |
| bzdr-effector | PMID:20826820; Figs. 4–7, pp. 35700–35702. | supports | His6-BzdR bound PN and showed ligand-dependent fluorescence quenching. The single-site fit gave 157 ± 58 µM. In a separate assay with E. coli polymerase and Fnr*, benzoyl-CoA restored the PN transcript suppressed by the intact tagged repressor. |
| bzdr-linker | PMID:20826820; Fig. 7, lanes 7–10, Figs. 9–10 and accompanying Results on pp. 35702–35704. | supports | The tagged linker deletion retained protection of the promoter and ligand binding, with an apparent dissociation constant of 107 ± 15 µM. Benzoyl-CoA failed to relieve repression in that variant. |
| cib-branch | PMID:35768954; Fig. 7A–B, p. 4999. | supports | Benzoate joins the model at 3-hydroxypimelyl-CoA, downstream of the AabA and AabB arrows. The authors propose AabC for NAD-dependent oxidation and AabD for CoA-dependent cleavage to glutaryl-CoA and acetyl-CoA. The figure gives no absolute configuration at C3. |
| cib-growth | PMID:35768954; Table 1, p. 4990, Fig. 8B, legend and discussion, p. 5000. | supports | On benzoate, growth of the AzCIB_1938 mutant lagged behind the parent but continued. Panel A tested cyclohexane carboxylate. The difference supports a role for the locus and leaves the catalytic specificity of the individual proteins open. |
| cib-gels | DOI:10.1111/1462-2920.16093; Supplementary Fig. S5A–C, EMI-24-4987-s002.pdf, Bz, CHC and Pim labels. | supports | The aabD band is visible on benzoate and cyclohexane carboxylate. In panel C the mutant has a stronger band labeled AzCIB_2912. This is expression evidence. It cannot demonstrate compensating enzyme activity. |
| cib-aab-identities | NCBIProtein:AKU11833.1; Two-record GenPept XML, entries 1–2. Check both CDS locus_tag and coded_by fields and the protein annotations. | supports | AzCIB_1938 encodes AKU11833.1 and AzCIB_1937 encodes AKU11832.1. The submitted names refer to 3-hydroxybutyryl-CoA dehydrogenase and acetyl-CoA acetyltransferase. Neither name specifies turnover of a seven-carbon substrate. |
| cib-cds | https://www.ncbi.nlm.nih.gov/sviewer/viewer.fcgi?id=CP011072.1&amp;db=nuccore&amp;report=gff3&amp;retmode=text; GenBank CP011072.1 GFF3, CDS lines 3949, 3951, 5932 and 5938. | supports | The genomic coordinates match both Aab protein records. The article calls AzCIB_2912 an aabC paralogue. Its annotation describes an acyl-CoA dehydrogenase domain, while AzCIB_2915 shares the product description of AzCIB_1938. The graph preserves the printed gel label without choosing a compensating enzyme. |

## Limits And Additional Notes

- The SB peptide measurements do not distinguish four-carbon activity from seven-carbon activity. The figure assigns a net reaction to BamA without resolving the formal substeps experimentally.
- Historical K172 refers to the subject of the benzoate-extract experiment. The separated other-organism assays do not contribute a K172 enzyme identity.
- Oah net catalysis and possible individual co-purifying activities retain their predecessor qualifications. Evidence from strain LP-1 was excluded.
- The CIB extract comparison supports a tentative diene assignment. Operon repression and effector response do not measure full-route flux.
- CIB growth and transcript evidence leave the seven-carbon enzyme assignments provisional. The label in Fig. S5C is retained despite the different annotation of AzCIB_2912.
- The benzoate comparison is Fig. 8B in Sanz and Díaz. The original labels for the two regulator assays and the supplemental gel are retained. None of these tests assigns the K172 enzymes.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T082408Z-cib-benzoate-repression-aab
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of benzoyl-CoA degradation II (anaerobic)
started_at: '2026-12-18T08:24:02.004669Z'
finished_at: '2026-12-18T08:24:08.871121Z'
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
summary: In CIB, BoxR and BzdR repress bzd transcription and benzoyl-CoA relieves
  BzdR repression in vitro. AabC and AabD remain predictions for the lower reactions.
  The earlier K172 and SB gaps remain open.
source:
  git_revision: 1e4e3da4b3105638a2a782c6c137deed6d16a7d4
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 961aee85c6cf2362c90163feafab33ce4705e4f329b0b19d889bfdc9bfc0aee4
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: e30c73a3b7063981134e72a11b67ad852161afb0ab330ccbd9dfedd37416656b
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: bd0b0f221c509e91258e6474ae28cabd2cac88e0d2420896c80c7565305098a0
    role: context
  - path: data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml
    sha256: eab03420a69c8ea21095bc5277400b2aec4e6b763cadda364e0d0a6c8d9efb02
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-acyl-reactions-application.json
    sha256: b4fdbae76ca5b1b8ccd26d2fcfb66223092b8371cecb73afeb364abf6aa63790
    role: context
  - path: reviews/structured/20261216T174424Z-syntrophus-c7-evidence-correction/review.yaml
    sha256: 50afc90826a9c82a597cb15c36eb3a2983d3cfe4af4e2eca34e0d56611dd5696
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
- target_id: MetaCyc:CENTBENZCOA-PWY
  path: data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml
  label: benzoyl-CoA degradation II (anaerobic)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:CENTBENZCOA-PWY
checks:
- check_id: gate-1
  name: just render-pages
  command: just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-acyl-release-1218/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-acyl-release-1218/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 8262.50s (2:17:42)
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-18T08:24:08.871121Z'
  support: supports
  snapshot_sha256: eab03420a69c8ea21095bc5277400b2aec4e6b763cadda364e0d0a6c8d9efb02
  summary: The record has 98 top-level edges and 107 references. CIB transcriptional
    control and relief of repression are distinct from two proposed lower enzyme assignments.
    The five earlier SB predictions remain.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261216T174424Z-syntrophus-c7-evidence-correction/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-18T08:24:08.871121Z'
  support: context_only
  snapshot_sha256: 50afc90826a9c82a597cb15c36eb3a2983d3cfe4af4e2eca34e0d56611dd5696
  summary: Keep the K172 enzyme gap open. Preserve the separate SB and CIB predictions
    and the exact gel label. The CIB evidence cannot identify a K172 catalyst.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:CENTBENZCOA-PWY
  locator: .temp/causal-graphs-2026-12-10/microbial-acyl-release-1218/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/microbial-acyl-release-1218/final-output-checks.json
  accessed_at: '2026-12-18T08:24:08.871121Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. Other records and mappings are unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-acyl-reactions-application.json
  locator: Record-specific candidate, primary and structured source bindings and separate
    evidence limitations.
  accessed_at: '2026-12-18T08:24:08.871121Z'
  support: supports
  snapshot_sha256: b4fdbae76ca5b1b8ccd26d2fcfb66223092b8371cecb73afeb364abf6aa63790
  summary: Native CIB data, separate reporters and tagged protein assays agree on
    PN repression. Ligand binding in the linker deletion did not restore transcription.
    The extract experiment supports consumption of benzoyl-CoA with provisional identification
    of the diene.
- evidence_id: sb-route
  kind: primary_source
  reference: DOI:10.1111/1462-2920.14601
  locator: OSTI combined PDF pp. 7–9, lines 138–166 and 178–184, and p. 35, Figure
    1. Discussion p. 15, lines 328–332.
  snapshot_sha256: 0a681bb7de2475f6478f19127489260ade99b58e4a31956e86b9aff04555d64c
  support: supports
  summary: The SB diagram places the BamQ product before net BamA ring opening. Two
    oxidoreductases and two thiolases appear beside the lower seven-carbon reactions
    and again in four-carbon metabolism. The authors distinguish the proposed reverse
    direction from the forward chemistry.
  accessed_at: '2026-12-16T17:03:49.908414Z'
- evidence_id: sb-abundance
  kind: primary_source
  reference: DOI:10.1111/1462-2920.14601
  locator: Table S1, combined PDF pp. 51–54. Benz Cocult column, rows SYN_RS09145,
    SYN_RS14115, SYN_RS14110 and SYN_RS12490 and footnotes a–c.
  snapshot_sha256: 0a681bb7de2475f6478f19127489260ade99b58e4a31956e86b9aff04555d64c
  support: supports
  summary: The respective peptide shares were 0.536, 1.514, 1.103 and 0.969 percent.
    The table links new and old locus tags. Neither peptide shares nor co-detection
    identify the substrate used by each protein.
  accessed_at: '2026-12-16T17:03:49.908414Z'
- evidence_id: sahcd1-structure
  kind: primary_source
  reference: PMID:37227375
  locator: Abstract, opening paragraph of the Introduction, Section 2.1, Figure 3c
    and Section 4, Conclusion.
  snapshot_sha256: 606b290dafa79fa96a814f6f32753db4a09453b6890479933a5416644a2153fa
  support: supports
  summary: Dinh et al. identify SaHcd1 as SYN_RS14115. The authors propose NAD+ or
    NADP+ for seven-carbon oxidation. Their structure supports an oxidoreductase fold.
    Functional confirmation remains open.
  accessed_at: '2026-12-16T17:03:49.908414Z'
- evidence_id: sb-proteins
  kind: database
  reference: UniProtKB:Q2LXS6
  locator: UniProtKB 2026_04 search JSON, results[0–3], primaryAccession, organism,
    genes[0].orfNames, submitted names and RefSeq cross-references.
  snapshot_sha256: fccdcf751eafb670b4b787085cac431df55a8cb690a63d0dd8e040352763fb3c
  support: supports
  summary: The four SB entries map SYN_01681, SYN_01310, SYN_01680 and SYN_02642 to
    Q2LXR7, Q2LUN4, Q2LXS6 and Q2LWQ5 respectively. The unreviewed entries support
    identity. Their submitted names do not establish substrate specificity.
  accessed_at: '2026-12-16T17:03:49.908414Z'
- evidence_id: sb-refseq
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=NC_007759.1&rettype=gff3&retmode=text
  locator: NC_007759.1 GFF3, species line, gene and child CDS rows for SYN_RS09145,
    SYN_RS14115, SYN_RS14110 and SYN_RS12490.
  snapshot_sha256: 1081e029320376942d864b99e63bcd149488486857b47616c08351840374194f
  support: supports
  summary: Each gene carries the corresponding old tag from Table S1. Each child protein
    accession agrees with the UniProt RefSeq cross-reference in taxon 56780.
  accessed_at: '2026-12-16T17:03:49.908414Z'
- evidence_id: sahcd1-deposition
  kind: database
  reference: https://files.rcsb.org/download/7SUB.cif
  locator: 7SUB mmCIF, entity source, structure reference sequence differences, entity
    table and diffraction resolution.
  snapshot_sha256: 26c3aefb86dcbaecbb6da6ec83f53af1dfd7fa2cdae2177fb31fa10b39a03b99
  support: supports
  summary: The 1.78 Å deposition links SYN_01680 to Q2LXS6. The deposited chain has
    tag residues. Glycerol and water are present alongside the protein. The deposit
    does not show binding of a nicotinamide cofactor or a seven-carbon CoA substrate.
  accessed_at: '2026-12-16T17:03:49.908414Z'
- evidence_id: lower-oxidation
  kind: database
  reference: MetaCyc:1.1.1.259-RXN
  locator: MetaCyc 27.0 XML Reaction, left, right, orphan and reaction-direction.
  snapshot_sha256: b6591668c106849c13141da28a39ee82a6364e085b0dbd4ac30692af9567c502
  support: supports
  summary: This reversible NAD-dependent reaction remains YES-PUTATIVE without a listed
    enzyme. Only the NAD+ alternative is represented by this particular equation.
  accessed_at: '2026-12-16T17:03:49.908414Z'
- evidence_id: k172-nmr-timecourse
  kind: primary_source
  reference: PMID:8436125
  locator: Koch et al., Eur. J. Biochem. 211, pp. 649–650, K172 identity and extract;
    pp. 654–655, Table 1 and compound 7 configuration; pp. 656–657 and p. 659, Fig.
    7A filled circles.
  summary: Benzoate-grown K172 extracts yielded 3-hydroxypimelyl-CoA labeled at C2–C7.
    Compound 7 appeared after one minute in the radiotracer series. The authors explicitly
    left its absolute configuration unresolved.
  snapshot_sha256: 48d1f493d99714c1e3f74a34131ac7d68742fba8c727df2764a1ea9640e579b7
  support: supports
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: k172-onward-hypothesis
  kind: primary_source
  reference: PMID:8436125
  locator: Koch et al., p. 660, Fig. 8, compounds 7 and 12 and caption; p. 659 discussion
    adjacent to Fig. 7.
  summary: The authors identify the route from measured compound 7 to glutaryl-CoA
    (12) as hypothetical. Their comparator glutaryl-CoA dehydrogenase study starts
    downstream of both targeted reactions.
  snapshot_sha256: 48d1f493d99714c1e3f74a34131ac7d68742fba8c727df2764a1ea9640e579b7
  support: supports
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: cib-reduction
  kind: primary_source
  reference: PMID:15317781
  locator: Fig. 2A–B and Results on p. 5767.
  snapshot_sha256: daec5cb5fa04b6354741657cd6262f68df6db24263a070e098da6649c0791efd
  support: supports
  summary: The CIB extract consumed labeled benzoyl-CoA. Omission of extract and omission
    of hydrolysis gave distinct controls. Spot 2 migrated with the diene acid from
    a Thauera preparation. HPLC comigration was reported without a trace. This supports
    a tentative diene assignment.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: cib-operon
  kind: primary_source
  reference: PMID:15317781
  locator: Fig. 3B–C, Table 3 and transcriptional organization on p. 5772.
  snapshot_sha256: daec5cb5fa04b6354741657cd6262f68df6db24263a070e098da6649c0791efd
  support: supports
  summary: The tested transcript junctions and the bzdR to bzdN boundary support separate
    regulatory and catabolic transcripts. The candidate reductase genes lead the PN-controlled
    operon. Sequence comparison and extract activity provide different levels of support.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: cib-transcripts
  kind: primary_source
  reference: PMID:22303008
  locator: PMC3322966, Figs. 8–9 and Results on cross-regulation.
  snapshot_sha256: 363e4fc477b47ed37e0064645a7d67a96b7f861bee1f040dda6b782f4a4d5292
  support: supports
  summary: The native bzdN and boxD readouts distinguish two promoters. Native CIB
    regulator disruptions, shifts with tagged proteins and heterologous reporter assays
    support repression of PN. The aerobic box promoter ligand result cannot establish
    BoxR ligand action at PN.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: cib-pn-reporter
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/cf6b/3322966/41a3f384d8d2/zbc0151202180008.jpg
  locator: PMC3322966, Fig. 8A, C and D. Original image verified against the retained
    compressed media.
  snapshot_sha256: 9ea55ecd1de75f88a23daa1aa2fc763db57df5f759a5e948c81cb3da55cb85db
  support: supports
  summary: BoxR and BzdR extracts shifted PN. In the separate PN reporter assay either
    regulator reduced signal from roughly 130 to below 10 Miller units. Panel A shows
    lanes 1–5 and c. The caption describes lanes 2–6 for the titration, so no lane-specific
    concentrations are assigned.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: cib-pn-native
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/cf6b/3322966/d5727c3ca389/zbc0151202180009.jpg
  locator: PMC3322966, Fig. 9, striped PN bars for the four CIB genotypes.
  snapshot_sha256: 0722139a3f1d92b2c642664f2a94aa35cbeccb53db28650a148e2b2fda9a83e3
  support: supports
  summary: On alanine the bzdR disruption had the larger single effect. The double
    mutant reached a PN signal similar to the induced parent. Filled PD bars refer
    to the other route.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: cib-proteins
  kind: database
  reference: NCBIProtein:AAQ08805.1
  locator: Nine-record GenPept XML, entries 7 and 8, source, accession-version and
    CDS fields.
  snapshot_sha256: 34d8919fcc81de89f5aede038137d867f8c0baf6630d4cd57b18e190c306c2eb
  support: supports
  summary: CIB CCD33120.1 and AAQ08805.1 identify BoxR and BzdR respectively. The
    source taxon and original CDS records distinguish the two regulators. The XML
    digest covers both proteins.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: bzdr-effector
  kind: primary_source
  reference: PMID:20826820
  locator: Figs. 4–7, pp. 35700–35702.
  snapshot_sha256: be702a5826bf202c14f5cf9cdd6f3b13debc2db4f818e8d2e584e624fbb6e653
  support: supports
  summary: His6-BzdR bound PN and showed ligand-dependent fluorescence quenching.
    The single-site fit gave 157 ± 58 µM. In a separate assay with E. coli polymerase
    and Fnr*, benzoyl-CoA restored the PN transcript suppressed by the intact tagged
    repressor.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: bzdr-linker
  kind: primary_source
  reference: PMID:20826820
  locator: Fig. 7, lanes 7–10, Figs. 9–10 and accompanying Results on pp. 35702–35704.
  snapshot_sha256: be702a5826bf202c14f5cf9cdd6f3b13debc2db4f818e8d2e584e624fbb6e653
  support: supports
  summary: The tagged linker deletion retained protection of the promoter and ligand
    binding, with an apparent dissociation constant of 107 ± 15 µM. Benzoyl-CoA failed
    to relieve repression in that variant.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: cib-branch
  kind: primary_source
  reference: PMID:35768954
  locator: Fig. 7A–B, p. 4999.
  snapshot_sha256: 0b4005c53a33f68b3e88fe1b36c411683624ea8333e890db6bd05bb843dedc95
  support: supports
  summary: Benzoate joins the model at 3-hydroxypimelyl-CoA, downstream of the AabA
    and AabB arrows. The authors propose AabC for NAD-dependent oxidation and AabD
    for CoA-dependent cleavage to glutaryl-CoA and acetyl-CoA. The figure gives no
    absolute configuration at C3.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: cib-growth
  kind: primary_source
  reference: PMID:35768954
  locator: Table 1, p. 4990, Fig. 8B, legend and discussion, p. 5000.
  snapshot_sha256: 0b4005c53a33f68b3e88fe1b36c411683624ea8333e890db6bd05bb843dedc95
  support: supports
  summary: On benzoate, growth of the AzCIB_1938 mutant lagged behind the parent but
    continued. Panel A tested cyclohexane carboxylate. The difference supports a role
    for the locus and leaves the catalytic specificity of the individual proteins
    open.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: cib-gels
  kind: primary_source
  reference: DOI:10.1111/1462-2920.16093
  locator: Supplementary Fig. S5A–C, EMI-24-4987-s002.pdf, Bz, CHC and Pim labels.
  snapshot_sha256: e75d8c147491716884340a6cf26cd8e06195a8697d7366ce3e4e9467b8391277
  support: supports
  summary: The aabD band is visible on benzoate and cyclohexane carboxylate. In panel
    C the mutant has a stronger band labeled AzCIB_2912. This is expression evidence.
    It cannot demonstrate compensating enzyme activity.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: cib-aab-identities
  kind: database
  reference: NCBIProtein:AKU11833.1
  locator: Two-record GenPept XML, entries 1–2. Check both CDS locus_tag and coded_by
    fields and the protein annotations.
  snapshot_sha256: bb85c1d0c9658180401670fd73d6a0dbb379aaf1adb5b27848fe4081d1d37657
  support: supports
  summary: AzCIB_1938 encodes AKU11833.1 and AzCIB_1937 encodes AKU11832.1. The submitted
    names refer to 3-hydroxybutyryl-CoA dehydrogenase and acetyl-CoA acetyltransferase.
    Neither name specifies turnover of a seven-carbon substrate.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: cib-cds
  kind: database
  reference: https://www.ncbi.nlm.nih.gov/sviewer/viewer.fcgi?id=CP011072.1&db=nuccore&report=gff3&retmode=text
  locator: GenBank CP011072.1 GFF3, CDS lines 3949, 3951, 5932 and 5938.
  snapshot_sha256: 653f9507a00c1a71e0c427d40c52cd7fcc319181afd6c9492bf88889ad5b2659
  support: supports
  summary: The genomic coordinates match both Aab protein records. The article calls
    AzCIB_2912 an aabC paralogue. Its annotation describes an acyl-CoA dehydrogenase
    domain, while AzCIB_2915 shares the product description of AzCIB_1938. The graph
    preserves the printed gel label without choosing a compensating enzyme.
  accessed_at: '2026-12-18T08:24:08.871121Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: In CIB, BoxR and BzdR repress bzd transcription and benzoyl-CoA relieves
    BzdR repression in vitro. AabC and AabD remain predictions for the lower reactions.
    The earlier K172 and SB gaps remain open.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
  evidence_ids:
  - native
  - cib-reduction
  - cib-operon
  - cib-transcripts
  - cib-pn-reporter
  - cib-pn-native
  - cib-proteins
  - bzdr-effector
  - bzdr-linker
  - cib-branch
  - cib-growth
  - cib-gels
  - cib-aab-identities
  - cib-cds
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Native CIB data, separate reporters and tagged protein assays agree on
    PN repression. Ligand binding in the linker deletion did not restore transcription.
    The extract experiment supports consumption of benzoyl-CoA with provisional identification
    of the diene. The CIB model enters at the hydroxyacyl intermediate. Gene identity,
    growth and expression support two candidates. The evidence leaves their seven-carbon
    activities unresolved. The eight material transfers retain their individual source
    scope.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
  evidence_ids:
  - native
  - cib-reduction
  - cib-operon
  - cib-transcripts
  - cib-pn-reporter
  - cib-pn-native
  - cib-proteins
  - bzdr-effector
  - bzdr-linker
  - cib-branch
  - cib-growth
  - cib-gels
  - cib-aab-identities
  - cib-cds
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Keep the K172 enzyme gap open. Preserve the separate SB and CIB predictions
    and the exact gel label. The CIB evidence cannot identify a K172 catalyst.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
  evidence_ids:
  - native
  - cib-reduction
  - cib-operon
  - cib-transcripts
  - cib-pn-reporter
  - cib-pn-native
  - cib-proteins
  - bzdr-effector
  - bzdr-linker
  - cib-branch
  - cib-growth
  - cib-gels
  - cib-aab-identities
  - cib-cds
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
  evidence_ids:
  - projection
findings:
- finding_id: lower-catalyst-gap
  issue_key: centbenzcoa-20261212-lower-catalysts
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Lower catalysts remain unresolved in K172 and predicted in SB and CIB
  description: K172 extracts yielded labeled 3-hydroxypimelyl-CoA. The original study
    treated conversion to glutaryl-CoA as hypothetical. In the separate SB model,
    Hcd and SaHcd1 are oxidation candidates and Act1 and Act2 are thiolysis candidates.
    Proteomics also places these proteins in four-carbon metabolism. Their individual
    seven-carbon activities and the K172 enzyme identities remain unresolved. In CIB,
    aabC disruption delayed growth on benzoate and aabD transcripts were detected.
    Neither result assigns the proposed seven-carbon reaction to an individual protein.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
  field_paths:
  - reactions
  - mechanistic_edges
  - mechanistic_edges[sb-bamq-bama]
  - mechanistic_edges[sb-bama-to-oxidation]
  - mechanistic_edges[sb-syn-rs09145]
  - mechanistic_edges[sb-syn-rs14115]
  - mechanistic_edges[sb-syn-rs14110]
  - mechanistic_edges[sb-syn-rs12490]
  - mechanistic_edges[e029]
  - mechanistic_edges[e033]
  - mechanistic_edges[e035]
  - mechanistic_edges[e044]
  - mechanistic_edges[e045]
  - mechanistic_edges[cib-aabc]
  - mechanistic_edges[cib-aabd]
  evidence_ids:
  - native
  - sb-route
  - sb-abundance
  - sahcd1-structure
  - sb-proteins
  - sb-refseq
  - sahcd1-deposition
  - lower-oxidation
  - k172-nmr-timecourse
  - k172-onward-hypothesis
  - predecessor
  - cib-branch
  - cib-growth
  - cib-gels
  - cib-aab-identities
  - cib-cds
  normalization_reason: Keep the original K172 question open. Evaluate the SB and
    CIB proposals independently in their own strains.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T053831Z-benzoyl-coa-anaerobic-ii-causal-graph
    finding_id: lower-catalyst-gap
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-benzoyl-anaerobic-k172-isotope-products
    finding_id: lower-catalyst-gap
  - repository: CultureBotAI/PathwayMech
    review_id: 20261216T170349Z-syntrophus-c7
    finding_id: lower-catalyst-gap
  - repository: CultureBotAI/PathwayMech
    review_id: 20261216T174424Z-syntrophus-c7-evidence-correction
    finding_id: lower-catalyst-gap
actions:
- action_id: resolve-lower-catalysts
  description: Seek strain-specific evidence for oxidation of 3-hydroxypimelyl-CoA
    and thiolysis of 3-oxopimeloyl-CoA in K172. Check the substrates, products and
    nucleotide specificity separately for each SB proposal. Keep the K172 and SB evidence
    distinct. Check the CIB AabC and AabD substrates separately and resolve the second-cluster
    discrepancy against independent biochemical evidence.
  finding_ids:
  - lower-catalyst-gap
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify enzyme identity, taxon or strain, construct, reaction substrates/products
    and direct biochemical or genetic evidence.
  - Preserve prediction versus measurement and cross-species distinctions; save supported
    changes through native history with a successor scientific review.
limitations:
- The SB peptide measurements do not distinguish four-carbon activity from seven-carbon
  activity. The figure assigns a net reaction to BamA without resolving the formal
  substeps experimentally.
- Historical K172 refers to the subject of the benzoate-extract experiment. The separated
  other-organism assays do not contribute a K172 enzyme identity.
- Oah net catalysis and possible individual co-purifying activities retain their predecessor
  qualifications. Evidence from strain LP-1 was excluded.
- The CIB extract comparison supports a tentative diene assignment. Operon repression
  and effector response do not measure full-route flux.
- CIB growth and transcript evidence leave the seven-carbon enzyme assignments provisional.
  The label in Fig. S5C is retained despite the different annotation of AzCIB_2912.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261216T174424Z-syntrophus-c7-evidence-correction
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The benzoate comparison is Fig. 8B in Sanz and Díaz. The original labels for the
  two regulator assays and the supplemental gel are retained. None of these tests
  assigns the K172 enzymes.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
