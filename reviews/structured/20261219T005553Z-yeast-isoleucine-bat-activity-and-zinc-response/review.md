# Scientific successor review of Isoleucine degradation

- Review: 20261219T005553Z-yeast-isoleucine-bat-activity-and-zinc-response
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-19T00:55:49.772744Z
- Finished UTC: 2026-12-19T00:55:53.546063Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Bat2 can supply cytosolic isoleucine breakdown. Bat1 also transaminates isoleucine in vitro, but its matrix location leaves keto acid export open. Purified Adh6 and Adh7 reduce 2-methylbutanal with NADPH. Individual NADH activities remain unresolved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 3a744721606d16b79545505906bbc02028cd5c2a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| WikiPathways:WP178 | data/pathways/isoleucine-degradation.yaml | maintained | Isoleucine degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-and-s16-release-1218/kgx | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | WikiPathways:WP178 | 8448 passed, 3 skipped, 22 warnings in 7441.92s (2:04:01) |
| git diff --check | passed | True | WikiPathways:WP178 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: WikiPathways:WP178.

Bat2 can supply cytosolic isoleucine breakdown. Bat1 also transaminates isoleucine in vitro, but its matrix location leaves keto acid export open. Purified Adh6 and Adh7 reduce 2-methylbutanal with NADPH. Individual NADH activities remain unresolved.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: WikiPathways:WP178.

Individual nitrogen sources, a mixed amino acid supply and the enzyme assay give complementary evidence. Both proteins can form glutamate from isoleucine and 2-oxoglutarate. The labeled keto acid and alcohol support the overall route. Independent measurements support both aldehyde reduction branches. The coupled transaminase assay follows glutamate release through NADH formation. Figure S6 agrees with the reagents despite contradictory wording in Methods. The strain tables distinguish the PDC1 and PDC6 extracts despite interchanged labels in the plot caption. Zinc activated the purified Adh4 preparation. The iron proposal concerns a different cellular condition and remains a prediction.

### Explicit predecessor finding reassessment

completeness: concern. Targets: WikiPathways:WP178.

Keep the transport and reductase findings open. Cytosolic Bat2 avoids an obligatory membrane transfer. The evidence for that route does not establish export from Bat1 or resolve the Gre2 figure attribution.

### Native and generated graph agreement

representation: supported. Targets: WikiPathways:WP178.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### aminotransferase: Mitochondrial transfer from the Bat1 reaction remains unresolved

major / open / confirmed; issue key: isoleucine-degradation-20261212-aminotransferase.

The in vitro data identify the catabolic activity of both isoforms. The remaining localization question concerns passage of the keto acid between mitochondrial Bat1 and downstream cytosolic reactions. Protease protection and soluble fractionation support matrix Bat1. Cytoplasmic Bat2 can supply the cytosolic reaction. Oac1 liposomes gave little sulfate uptake with internal ketomethylvalerate, whose stereochemistry was unspecified. These comparisons do not demonstrate mitochondrial export.

Disposition: The previously demonstrated in vitro Bat1 and Bat2 reactions retain their own evidence. The current aldehyde assays do not address transport from mitochondrial Bat1.

### aldehyde-reductase: Individual NADH-dependent isozyme contributions remain unresolved

major / open / confirmed; issue key: isoleucine-degradation-20261212-aldehyde-reductase.

The grant reports low Adh1 activity with 2-methylbutanal and leaves the donor and exact preparation unspecified. Ford measured the aldehyde with NADH in a commercial yeast ADH preparation without isozyme assignment. The Gre2-labelled NADPH result and the purified Ypr1/Adh6/Adh7 NADPH assays support a separate route. The six individual forward NADH assignments and native mitochondrial contributions remain unresolved. The purified preparations support two NADPH activities. The Adh1 test on 2-methylbutanol measured the opposite direction. Zinc-responsive expression cannot identify the protein in the disputed figure or the source of NADH turnover.

Disposition: The forward aldehyde comparison narrows the Adh1 substrate question, but its donor is unknown. The prior six-isozyme NADH question and compartmental contributions remain open.

## Recommended Actions And Acceptance Checks

### resolve-aminotransferase

Retain the two enzyme assignments and their distinct localizations. Seek measured mitochondrial export of (S)-3-methyl-2-oxopentanoate in the relevant yeast background. Keep the Oac1 comparison separate from any positive transport assignment.

- Find primary evidence for each exact enzyme/material pair.
- Distinguish whole-cell genetics, extract activity and purified assays.
- Verify donor, expression host, tag, reaction direction and compartment scope.

### resolve-aldehyde-reductase

Retain the low Adh1 forward signal with its donor unspecified, the donor-specific but incompletely characterized Gre2 panel, and the independently purified NADPH preparations. Seek matched individual forward NADH assays and experimental evidence for physiological mitochondrial transfer.

- Find primary evidence for each exact enzyme/material pair.
- Distinguish whole-cell genetics, extract activity and purified assays.
- Verify donor, expression host, tag, reaction direction and compartment scope.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/isoleucine-degradation.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 106 top-level edges and 69 references. Individual nitrogen sources, a mixed amino acid supply and the enzyme assay give complementary evidence. Both proteins can form glutamate from isoleucine and 2-oxoglutarate. The labeled keto acid and alcohol support the overall route. Independent measurements support both aldehyde reduction branches. |
| predecessor | reviews/structured/20261217T093311Z-isoleucine-yeast-isotope-evidence/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Keep the transport and reductase findings open. Cytosolic Bat2 avoids an obligatory membrane transfer. The evidence for that route does not establish export from Bat1 or resolve the Gre2 figure attribution. |
| projection | Final generated record page and KGX export for WikiPathways:WP178; .temp/causal-graphs-2026-12-10/yeast-and-s16-release-1218/final-projection-reading.json and .temp/causal-graphs-2026-12-10/yeast-and-s16-release-1218/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-and-s16-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | Individual nitrogen sources, a mixed amino acid supply and the enzyme assay give complementary evidence. Both proteins can form glutamate from isoleucine and 2-oxoglutarate. The labeled keto acid and alcohol support the overall route. Independent measurements support both aldehyde reduction branches. |
| isoleucine-label | PMID:10753893; Dickinson et al. (2000), Fig. 1, p. 10938, wild-type Results and Fig. 2, p. 10939. | supports | Uniformly labeled isoleucine gave α-keto-β-methylvalerate, α-methylbutyrate and 2-methylbutanol labeled at every position. The authors identified a labeled leucine contaminant in the feed. The alternate routes share the keto acid. |
| isoleucine-genetics | PMID:10753893; Table I, p. 10938, and Table II, p. 10940, genotypes and paired GC-MS columns by carbon source. | supports | YSH5.127.-17C, JRD815–6.1 and 56.9.2 yielded 396, 145 and 0 µg/mL 2-methylbutanol on ethanol. The three PDC genes were disrupted in all three strains. The remaining two carry additional disruptions in YDL080c alone or YDL080c and YDR380w. |
| alcohol-panel | PMID:12499363; Dickinson et al. (2003), Table I, p. 8029, Table IV, p. 8033, and first paragraph on p. 8034. | context_only | The measured product in Table IV is isoamyl alcohol from leucine. Other single amino acid results were grouped in the text. The authors could not recover a haploid defective in all six genes. The table cannot resolve an individual isoleucine reductase or donor. |
| primary | PMID:12210903; Wiley ten-page version of record, printed pp. 1088–1093. Recombinant purification, Table 2 kinetics, Table 3 comparison and Table 4 cell extracts. | supports | S150-2B Ypr1p expressed as an N-terminal His-tagged protein in E. coli reduced the aldehyde. Deleting YPR1 reduced extract activity by 48.4% at 1 mM aldehyde and pH 6.6. |
| adh6-adh7 | PMID:11742541, PMID:12423374, hdl:10803/3550; Institutional thesis containing both published articles, PDF pp. 54 and 80, Table 2 of each. Chapter IV pp. 95–96 and Figure 10. | supports | Adh6 and Adh7 had relative NADPH-dependent reduction rates of 92% and 89% with 2-methylbutanal in the two assays. The native adh6 deletion comparison gave similar volatile profiles. |
| bat-kinetics | PMID:35699439; NCBI original JATS, Materials and Methods, recombinant BCAT purification and enzyme assay, Table 2 (Ile rows). | supports | The truncated Bat1 reference construct and full-length Bat2 each showed isoleucine turnover with apparent Km of 0.220 and 0.119 mM, respectively. |
| adh1-oxidation | PMID:8463307; Printed p. 7796, Table V, Sc I row, highest tested concentrations panel and footnote a. | supports | WT Adh1 had no measurable oxidation of (S)- or racemic 2-methyl-1-butanol up to 100 mM. The assay used NAD+. |
| source-definition | GO:0032018, RHEA:84375, RHEA:84377; Rhea release 142 original RDF, reaction direction table, five native chemical components. GO release 2026-07-26 cross-reference and separate ChEBI 255 replay. | supports | The approved family specifies the exact substrates, products and coefficients of the NADPH-dependent activity. The direction reverses the alcohol oxidation equation. |
| ypr1-identity | UniProtKB:Q12458; Reviewed UniProt release entry 186, full JSON, gene and organism, catalytic activity, evidence and phenotype. | supports | S288c YPR1 is linked to the Ford and Ellis activity assay. The physiological direction has separately graded evidence. |
| gre2-reference | UniProtKB:Q12068; Reviewed entry 178, taxon 559292, locus YOL151W, SGD:S000005511 and cross-references. EMBL Z48239 ProteinId CAA88277.1 is the counterpart of CAA88277 in grant Table 1. | supports | GRE2 maps to the S288C reference product with 342 amino acids. The source-specific substrate measurements are separate primary evidence. This gene-list join does not identify the preparation used in Figure 30. |
| patent-adh1-forward | google.patent:US9080188B2; Original issued PDF, sheet 28 of 78, Figure 27, three bars, Figure 27 description and Example 7. | supports | S. cerevisiae Adh1 showed 3 U/min/mg with 2-methylbutanal versus 15,800 with acetaldehyde and 3,800 with butyraldehyde, using the units printed on the figure. The donor, alcohol measurement and precise preparation are unspecified. |
| patent-gre2-nadph | google.patent:US9080188B2; Original issued PDF, sheet 31 of 78, Figure 30, NADPH oxidation axis and symbol labels, Table 1 protein accessions, Figure 30 description and Example 7. | supports | Figure 30 and its figure description identify Gre2. Approximately 295 mU/min was read from the 2-methylbutanal curve at 5 mM. The comparator for 3-methylbutanal was approximately 385 mU/min. The assay does not report alcohol recovery, a fitted Km or a panel-specific purification. Example 7 references Figures 30 and 31 while discussing Adh6. The figure label and the inconsistency are documented. |
| patent-adh6-kinetics | google.patent:US9080188B2; Example 7; original grant sheets 29–30, Figures 28–29. The upper Figure 28 graph is explicitly titled for the branched aldehyde, and the lower graph is titled for acetaldehyde. The brief description reverses their letter order. | supports | A yeast Adh6-overexpression extract had reported NADPH-dependent activity with 2-methylbutanal. A separate affinity-purified His-Adh6 preparation gave apparent Km values of 0.36 mM for the branched aldehyde and 0.58 mM for acetaldehyde. The purified comparison followed A340 with 0.5 mM NADPH. Figure 29B shows a higher Vmax for the branched aldehyde. |
| patent-adh7-extract | google.patent:US9080188B2; Example 7, screening of the two separate TEF-driven yeast overexpression extracts and subsequent affinity purification of Adh6. | supports | The authors specify 2-methylbutanal and NADPH for the Adh7-expressing yeast crude extract. They report no numerical rate or background subtraction for that Adh7 extract. This observation has a different preparation from the earlier purified Adh7 study. |
| pdc5-thdp-extracts | PMID:2185016; Printed pp. 617–620, Table 1b, Fig. 5 and p. 620 Discussion, “Pyruvate decarboxylase structure”. The discussion reports the ThDP comparison as data not shown. | supports | The authors compared the Pdc1 and Pdc5 activities in reciprocal-deletion yeast extracts and reported no detectable difference in apparent affinity for thiamin diphosphate. They did not give numerical ThDP values or determine bound cofactor stoichiometry. |
| bat1-identity | Entrez:856615; S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag and Gene-ref_db. Compare the reviewed protein record. | supports | BAT1 at YHR208W is the coding gene linked to SGD S000001251. The reviewed P38891 sequence entry identifies the same gene and protein. The experimental strain backgrounds differ. |
| bat2-identity | Entrez:853613; S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag and Gene-ref_db. Compare the reviewed protein record. | supports | BAT2 at YJR148W is the coding gene linked to SGD S000003909. The reviewed P47176 sequence entry identifies the same gene and protein. The experimental strain backgrounds differ. |
| adh1-identity | Entrez:854068; S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag and Gene-ref_db. Compare the reviewed protein record. | supports | ADH1 at YOL086C is the coding gene linked to SGD S000005446. The reviewed P00330 sequence entry identifies the same gene and protein. The experimental strain backgrounds differ. |
| adh3-identity | Entrez:855107; S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag and Gene-ref_db. Compare the reviewed protein record. | supports | ADH3 at YMR083W is the coding gene linked to SGD S000004688. The reviewed P07246 sequence entry identifies the same gene and protein. The experimental strain backgrounds differ. |
| adh4-identity | Entrez:852636; S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag and Gene-ref_db. Compare the reviewed protein record. | supports | ADH4 at YGL256W is the coding gene linked to SGD S000003225. The reviewed P10127 sequence entry identifies the same gene and protein. The experimental strain backgrounds differ. |
| leu3-identity | UniProtKB:P08638; Entry version 198, results[0], organism, genes[0] and uniProtKBCrossReferences at indices 20 and 23. | supports | Leu3 is the S288C protein at YLR451W, GeneID 851172 and SGD S000004443. The reference identity is independent of the constructs used in the laboratory measurements. |
| put3-identity | UniProtKB:P25502; Entry version 194, results[0], organism, genes[0] and uniProtKBCrossReferences at indices 19 and 22. | supports | Put3 is the S288C protein at YKL015W, GeneID 853854 and SGD S000001498. The reference identity is independent of the constructs used in the laboratory measurements. |
| gcn4-identity | UniProtKB:P03069; Entry version 246, results[0], organism, genes[0] and uniProtKBCrossReferences at indices 219 and 222. | supports | Gcn4 is the S288C protein at YEL009C, GeneID 856709 and SGD S000000735. The reference identity is independent of the constructs used in the laboratory measurements. |
| gln3-identity | UniProtKB:P18494; Entry version 200, results[0], organism, genes[0] and uniProtKBCrossReferences at indices 17 and 20. | supports | Gln3 is the S288C protein at YER040W, GeneID 856763 and SGD S000000842. The reference identity is independent of the constructs used in the laboratory measurements. |
| ure2-identity | UniProtKB:P23202; Entry version 221, results[0], organism, genes[0] and uniProtKBCrossReferences at indices 46 and 49. | supports | Ure2 is the S288C protein at YNL229C, GeneID 855492 and SGD S000005173. The reference identity is independent of the constructs used in the laboratory measurements. |
| zap1-identity | UniProtKB:P47043; Entry version 197, results[0], organism, genes[0] and uniProtKBCrossReferences at indices 17 and 20. | supports | Zap1 is the S288C protein at YJL056C, GeneID 853390 and SGD S000003592. The reference identity is independent of the constructs used in the laboratory measurements. |
| pdc1-d28a-sites | DOI:10.2210/pdb2vk1/pdb; 2VK1, _entity_poly, _entity_src_gen, _struct_ref_seq, _atom_site and _struct_conn. | supports | Each D28A Pdc1 chain has a magnesium ion beside thiamine diphosphate. Four further substitutions distinguish the polymer from S288C P06169. |
| pdc1-e477q-sites | DOI:10.2210/pdb2vk8/pdb; 2VK8, _entity_poly, _entity_src_gen, _struct_ref_seq, _atom_site and _struct_conn. | supports | The E477Q model also places magnesium next to thiamine diphosphate in all four chains. Three further differences from P06169 are present. |
| pdc1-preparations | PMID:19246454; Overall Structures, Table 1, variant provenance and coordinate deposit statement. | supports | The two recombinant variants support the cofactor contacts. The authors discuss possible thiazolium ring damage in the E477Q crystal. These structures cannot establish the wild-type response to isoleucine breakdown products. |
| pdc-template | PMID:10651824; pp. 862–863, purification and structure refinement. | supports | For the WS34/70 preparation the authors adjusted a Pdc1 template to the density without the sequence of the source gene. |
| pdc-sample | DOI:10.2210/pdb1qpb/pdb; 1QPB, _entity_src_nat, _struct_ref, _struct_ref_seq_dif and _pdbx_nonpoly_scheme. | supports | The two chains of the brewer’s yeast enzyme are from S. pastorianus. Alignment to P06169 cannot establish the preparation as S288C Pdc1. |
| adh1-zinc-sites | DOI:10.2210/pdb4w6z/pdb; 4W6Z, _entity_src_gen, _struct_ref_seq, _atom_site and _struct_conn, chains A–D. | supports | The YEP13 yeast construct matches residues 2–348 of P00330. Zinc 401 has a trifluoroethanol contact in two chains and a Glu67 contact in the other two. Zinc 402 has four cysteine ligands in each chain. These contacts do not establish aldehyde specificity. |
| adh4-annotation | UniProtKB:P10127; Version 194, comments[3].cofactors[0–1] and note.texts[0]. | supports | Both metal annotations cite the same article. The note limits the iron proposal to a possible alternative under zinc limitation. |
| adh4-metal-comparison | PMID:3282541; Europe PMC MED record, resultList.result[0].abstractText, sentences 1–3 and final sentence. | supports | Zinc activated the purified, overexpressed yeast Adh4 preparation. Ferrous ions did not activate it. The abstract leaves metal occupancy in zinc-limited cells unresolved. |
| adh-zinc-response | PMID:17139254; pp. 5727–5733, Figs. 1–7, strain comparisons and Discussion. | supports | In zinc-limited cells Zap1 supports repression of ADH1 and ADH3 and induction of ADH4. ADH1 promoter changes and the tagged Zap1 chromatin comparison support the ZRR1 mechanism. Disrupting ZAP1 relieved repression of ADH3 RNA while Adh3-HA remained low. The paper proposes iron binding by Adh4 as one possible explanation for induction. |
| bat-growth | PMID:21267457; Tables 2 and 4, CLA1-2 and CLA31–33, glucose and isoleucine as the nitrogen source. See also the RNA and fluorescence methods. | supports | Relative growth on isoleucine was 100, 88, 52 and 0 percent for wild type, bat1, bat2 and the double deletion. Growth phenotypes cannot assign a compartmental flux. |
| bat-fluorescence | DOI:10.1371/journal.pone.0016099; Original PDF of PMID 21267457, pp. 5 and 7, Figs. 2A–D and 3C. | supports | Bat1-yECitrine colocalized with mitochondrial staining. Bat2-yECitrine gave diffuse fluorescence. BAT2 RNA was stronger on isoleucine than with ammonium or glutamine. The label of 2 cannot be read as a fold change over the zero printed under ammonium. |
| bat-gfp | PMID:29850466; Table 1, Fig. 2B and microscopy methods, pp. 295 and 297–299. | supports | Full-length Bat1-yeGFP and Bat2-yeGFP in BY4741 gave mitochondrial and diffuse fluorescence, respectively. The altered targeting sequences were separate controls. |
| bat-lysine | PMID:26659116; Fig. 4A and C, p. 7. Plasmid construction, p. 16. | supports | The plasmid controls support separate BAT1 and BAT2 gene products. Substitutions at Lys219 or Lys202 impaired complementation. Some protein signals differed and the experiment did not measure PLP binding. |
| bat-fractions | PMID:8798704; pp. 24459–24463, Figs. 2–6 and Discussion. | supports | Protease protection, disruption and fractionation support soluble matrix Bat1 and a postmitochondrial Bat2 band. The cleavage position after residue 16 is inferred. The transaminase measurements concerned amino acid synthesis. The authors proposed metabolite exchange without measuring transport. |
| bat-purified | PMID:35699439; Table 2, Ile substrate, wild-type rows and footnote. See construct, purification and BCAT methods. | supports | In the catabolic direction the apparent Km for isoleucine was 0.220 mM with truncated Bat1 and 0.119 mM with full-length Bat2. PLP was supplied. The listed reagents and the supplement resolve conflicting statements about the optical signal. |
| bat-readout | DOI:10.1128/aem.00557-22.1; Supplement pp. 9, 12 and 13, Figs. S2, S5 and S6. | supports | The purified ΔN16 Bat1 and full-length Bat2 preparations are distinct from the variants. The GDH loop in Fig. S6 measures glutamate release through NADH formation. Fig. S2 illustrates a human BCAT. |
| bat-transcription | PMID:28912343; Table 1 and Figs. 2, 4–5 and 7–8, RNA, promoter substitutions and tagged regulators. The individual figures are bound in the source register. | supports | On mixed branched-chain amino acids BAT2 RNA fell from 1.0 to 0.15 in gln3Δ, despite a contrary statement in Results. Changing its GATA site lowered the signal to 0.25. Put3 also supported BAT2. Leu3 promoted BAT1, while Gcn4 contributed to BAT2 derepression on glutamine in cells lacking LEU3. Ure2 comparisons depend on strain context. |
| carrier-comparison | PMID:18682385; pp. 28445–28448 and 28452, Figs. 2, 4 and 9. Compare internal substrates with external inhibitors. | supports | The assay found little sulfate uptake with internal ketomethylvalerate. The stereochemistry of that material is unspecified. The result does not establish transfer of the specific isoleucine keto acid. |
| tagged-yeast-atlas | PMID:24150937; Sheet1, A, B, F, K, P, U, V and AA. Rows 15, 49, 182, 207, 524, 614, 1041, 3519 and 4526. | supports | Pdc6 scored nuclear in all six columns despite the independent cytoplasmic annotation. Bat1 and Bat2 were below threshold in the control and scored cytosolic in three stresses. These data do not localize catalysis. |
| tag-design | DOI:10.1093/nar/gkt933; Advance access p. 1, description of the yeast GFP library. | supports | The atlas uses C-terminal GFP tags with the proteins expressed from their own promoters. |
| atlas-threshold | DOI:10.1083/jcb.201301120; pp. 847–848, image analysis and autofluorescence. | supports | The study reports manual localization calls, a condition-specific fluorescence threshold and exceptions for localized signals. A call below threshold cannot establish absence from a compartment. |
| keto-acid-assay | DOI:10.1128/AEM.01675-12; pp. 7539–7545, Tables 1, 3 and 5, Fig. 4 and the coupled aldehyde assay. | supports | The three PDC extracts were unsaturated with the isoleucine keto acid. The ARO10 extract gave a fitted Km of 4.7 mM. Tables 1 and 5 identify IMZ030 with PDC1 and IMZ031 with PDC6. The plot caption interchanges the strains. |
| adh-genetics | PMID:12499363; Tables I and IV and p. 8034, discussion of the six-gene comparison. | supports | The table lists isoamyl alcohol from leucine. The growth limitation attributed to ADH2 repression concerns a strain with five other genes disrupted. The ADH2 single deletion is a different comparison. Neither identifies a forward activity of purified Adh2. |
| adh1-direction | PMID:8463307; Expression and Table V, pp. 7793 and 7796, Sc I and variant rows. | supports | The purified yeast Adh1 comparator measured oxidation of the alcohol with NAD⁺. The wild-type entry was below detection up to 100 mM. The W93A variant result cannot be assigned to wild-type Adh1. |
| adh6-reduction | PMID:11742541; Larroy et al., pp. 165 and 168, activity methods and Table 2. | supports | With 1 mM 2-methylbutanal and 0.5 mM NADPH, purified Adh6 gave 92% of the cinnamaldehyde rate. The separate oxidation assay used NADP⁺. |
| adh7-reduction | PMID:12423374; Larroy et al., pp. 5739 and 5743–5744, activity methods and Table 2. | supports | With 1 mM 2-methylbutanal and 0.2 mM NADPH, purified Adh7 gave 89% of the cinnamaldehyde rate. The separate oxidation assay used NADP⁺. |
| adh6-zinc-pair | DOI:10.2210/pdb1piw/pdb; 1PIW, _entity_poly, _entity_src_gen, _atom_site and _struct_conn, chains A and B. | supports | Both yeast Adh6 chains model the same two zinc sites. The NAP coordinate sets have different occupancies, with 0.20 at every modeled atom in H and 0.01 at nine atoms in E. |
| adh6-zinc-single | DOI:10.2210/pdb1ps0/pdb; 1PS0, _struct_ref_seq, _atom_site and _struct_conn, chain A, metalc1–metalc7. | supports | The second deposit from the same study matches all 360 residues of Q04894. It shows the same seven zinc contacts. The NAP in D is modeled at full occupancy. |

## Limits And Additional Notes

- The named enantiomer of the 2-methylbutanal tested in the reductase assays was unspecified.
- The S150 extract comparison measured reductase activity. It provides no fractional estimate of the integrated flux in growing cells.
- The FY834α/FY18 volatile comparison used arbitrary units and is specific to its isoleucine culture conditions.
- The previously documented measurements of decarboxylases and the cytosolic handoffs retain their construct and compartment limits.
- The grant gives no donor or identifiable purification for its Adh1 comparison. One cannot combine that observation with the unassigned commercial NADH preparation to infer purified Adh1/NADH turnover.
- Figure 30 measures NADPH oxidation. It omits a panel-specific construct, purification, fitted Km, error estimate, substrate-free blank and direct alcohol readout. Example 7 also cites that figure while interpreting Adh6, despite the Gre2 figure label and matching figure description. The accession join identifies the S. cerevisiae gene-list entry. It cannot decide whether Gre2 or Adh6 produced the plotted activity or identify the assay preparation’s donor strain.
- The abstract and Results call the first reaction decarboxylation. Fig. 2 shows transamination. The BCAAT arrow and its substrate pair agree with the independent transaminase assays. The carbon trace does not establish the stereochemistry of the assay aldehyde.
- The localization studies used endogenous proteins, targeted fusions and a GFP collection under different conditions. A below-threshold control cannot establish redistribution. Tagged Pdc6 scored nuclear in all six atlas columns despite the cytoplasmic annotation.
- The mixed nitrogen experiment cannot identify an individual amino acid as the signal for every regulator. Some promoter effects are indirect. The Lys substitutions and PLP-supplemented activity assays do not determine PLP occupancy.
- The upstream zinc response and the metal assignments do not allocate aldehyde reduction among the enzymes. In the zap1 mutant, recovery of ADH3 RNA during zinc limitation did not restore the Adh3-HA signal to its zinc-replete level.
- The recombinant Pdc1 and Adh1 structures establish modeled contacts. They do not measure wild-type intracellular occupancy, kinetic rates for the pathway intermediates or transport between compartments.
- This scientific self-review carries no independent or human approval.
- The purified Adh4 preparation responded to zinc. Iron binding during zinc limitation remains a prediction. The changes in expression do not identify the enzyme that reduced the pathway aldehyde.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T005553Z-yeast-isoleucine-bat-activity-and-zinc-response
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of Isoleucine degradation
started_at: '2026-12-19T00:55:49.772744Z'
finished_at: '2026-12-19T00:55:53.546063Z'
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
summary: Bat2 can supply cytosolic isoleucine breakdown. Bat1 also transaminates isoleucine
  in vitro, but its matrix location leaves keto acid export open. Purified Adh6 and
  Adh7 reduce 2-methylbutanal with NADPH. Individual NADH activities remain unresolved.
source:
  git_revision: 3a744721606d16b79545505906bbc02028cd5c2a
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 037cc8027aab360a457d81f08e9d62d1f87c1d72b3bc7081e4332b640e74377f
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: e30c73a3b7063981134e72a11b67ad852161afb0ab330ccbd9dfedd37416656b
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 44e9dbeb386ac7417e5e1bf998814f7beae8b4a759d1bf0d0e2ba8cd9adf08bd
    role: context
  - path: data/pathways/isoleucine-degradation.yaml
    sha256: 317d4411ab3ca75ab740296db3553aa777719aa86eca181d150ae39fc0bc644f
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-and-s16-application.json
    sha256: c744459cdd41f039d3f8d89d80066e6fda3091cd62f400bf33eae33f1bb0e82a
    role: context
  - path: reviews/structured/20261217T093311Z-isoleucine-yeast-isotope-evidence/review.yaml
    sha256: 7c28ffc063beb2da52eb508b6e22cc081f186f7636afcbd3e93cc61fbd637eae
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
- target_id: WikiPathways:WP178
  path: data/pathways/isoleucine-degradation.yaml
  label: Isoleucine degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoleucine-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - WikiPathways:WP178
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
  - WikiPathways:WP178
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-and-s16-release-1218/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-and-s16-release-1218/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 7441.92s (2:04:01)
  target_ids:
  - WikiPathways:WP178
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - WikiPathways:WP178
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/isoleucine-degradation.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-19T00:55:53.546063Z'
  support: supports
  snapshot_sha256: 317d4411ab3ca75ab740296db3553aa777719aa86eca181d150ae39fc0bc644f
  summary: The record has 106 top-level edges and 69 references. Individual nitrogen
    sources, a mixed amino acid supply and the enzyme assay give complementary evidence.
    Both proteins can form glutamate from isoleucine and 2-oxoglutarate. The labeled
    keto acid and alcohol support the overall route. Independent measurements support
    both aldehyde reduction branches.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261217T093311Z-isoleucine-yeast-isotope-evidence/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-19T00:55:53.546063Z'
  support: context_only
  snapshot_sha256: 7c28ffc063beb2da52eb508b6e22cc081f186f7636afcbd3e93cc61fbd637eae
  summary: Keep the transport and reductase findings open. Cytosolic Bat2 avoids an
    obligatory membrane transfer. The evidence for that route does not establish export
    from Bat1 or resolve the Gre2 figure attribution.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for WikiPathways:WP178
  locator: .temp/causal-graphs-2026-12-10/yeast-and-s16-release-1218/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/yeast-and-s16-release-1218/final-output-checks.json
  accessed_at: '2026-12-19T00:55:53.546063Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. Other records and mappings are unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/yeast-and-s16-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-19T00:55:53.546063Z'
  support: supports
  snapshot_sha256: c744459cdd41f039d3f8d89d80066e6fda3091cd62f400bf33eae33f1bb0e82a
  summary: Individual nitrogen sources, a mixed amino acid supply and the enzyme assay
    give complementary evidence. Both proteins can form glutamate from isoleucine
    and 2-oxoglutarate. The labeled keto acid and alcohol support the overall route.
    Independent measurements support both aldehyde reduction branches.
- evidence_id: isoleucine-label
  kind: primary_source
  reference: PMID:10753893
  locator: Dickinson et al. (2000), Fig. 1, p. 10938, wild-type Results and Fig. 2,
    p. 10939.
  snapshot_sha256: 18fea32084ff63f7ed1d919aabc05c5155d2626e662b17a89636bb1e54051378
  summary: Uniformly labeled isoleucine gave α-keto-β-methylvalerate, α-methylbutyrate
    and 2-methylbutanol labeled at every position. The authors identified a labeled
    leucine contaminant in the feed. The alternate routes share the keto acid.
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: supports
- evidence_id: isoleucine-genetics
  kind: primary_source
  reference: PMID:10753893
  locator: Table I, p. 10938, and Table II, p. 10940, genotypes and paired GC-MS columns
    by carbon source.
  snapshot_sha256: 18fea32084ff63f7ed1d919aabc05c5155d2626e662b17a89636bb1e54051378
  summary: YSH5.127.-17C, JRD815–6.1 and 56.9.2 yielded 396, 145 and 0 µg/mL 2-methylbutanol
    on ethanol. The three PDC genes were disrupted in all three strains. The remaining
    two carry additional disruptions in YDL080c alone or YDL080c and YDR380w.
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: supports
- evidence_id: alcohol-panel
  kind: primary_source
  reference: PMID:12499363
  locator: Dickinson et al. (2003), Table I, p. 8029, Table IV, p. 8033, and first
    paragraph on p. 8034.
  snapshot_sha256: b6eec732ccb9d79d674fd56319e2afbee91888ffcd84e9693c422a747f304148
  summary: The measured product in Table IV is isoamyl alcohol from leucine. Other
    single amino acid results were grouped in the text. The authors could not recover
    a haploid defective in all six genes. The table cannot resolve an individual isoleucine
    reductase or donor.
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: context_only
- evidence_id: primary
  kind: primary_source
  reference: PMID:12210903
  locator: Wiley ten-page version of record, printed pp. 1088–1093. Recombinant purification,
    Table 2 kinetics, Table 3 comparison and Table 4 cell extracts.
  support: supports
  snapshot_sha256: c12add99baf101b2c8851fbae5dc4e5d6c2e177496608c72f30d8b220ce605e5
  summary: S150-2B Ypr1p expressed as an N-terminal His-tagged protein in E. coli
    reduced the aldehyde. Deleting YPR1 reduced extract activity by 48.4% at 1 mM
    aldehyde and pH 6.6.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: adh6-adh7
  kind: primary_source
  reference: PMID:11742541, PMID:12423374, hdl:10803/3550
  locator: Institutional thesis containing both published articles, PDF pp. 54 and
    80, Table 2 of each. Chapter IV pp. 95–96 and Figure 10.
  support: supports
  snapshot_sha256: 4a31cce3a2cf89eaa20666e01b71be7a909479837236b49a1ab0f0f9876a35c2
  summary: Adh6 and Adh7 had relative NADPH-dependent reduction rates of 92% and 89%
    with 2-methylbutanal in the two assays. The native adh6 deletion comparison gave
    similar volatile profiles.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: bat-kinetics
  kind: primary_source
  reference: PMID:35699439
  locator: NCBI original JATS, Materials and Methods, recombinant BCAT purification
    and enzyme assay, Table 2 (Ile rows).
  support: supports
  snapshot_sha256: 6dceeda8084a8af854ba294f894bedb578a35ed52702f1c947b4d4f7e51bd042
  summary: The truncated Bat1 reference construct and full-length Bat2 each showed
    isoleucine turnover with apparent Km of 0.220 and 0.119 mM, respectively.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: adh1-oxidation
  kind: primary_source
  reference: PMID:8463307
  locator: Printed p. 7796, Table V, Sc I row, highest tested concentrations panel
    and footnote a.
  support: supports
  snapshot_sha256: ccd1e391c8accaf925680a14b3d872b3b3487ce0c6e0f1abec66221e19bf27a2
  summary: WT Adh1 had no measurable oxidation of (S)- or racemic 2-methyl-1-butanol
    up to 100 mM. The assay used NAD+.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: source-definition
  kind: database
  reference: GO:0032018, RHEA:84375, RHEA:84377
  locator: Rhea release 142 original RDF, reaction direction table, five native chemical
    components. GO release 2026-07-26 cross-reference and separate ChEBI 255 replay.
  support: supports
  snapshot_sha256: 7b0718ee37ebb0f4e0d5f36e10cbe02a9b50c69b2774675b34355b0836310d87
  summary: The approved family specifies the exact substrates, products and coefficients
    of the NADPH-dependent activity. The direction reverses the alcohol oxidation
    equation.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ypr1-identity
  kind: database
  reference: UniProtKB:Q12458
  locator: Reviewed UniProt release entry 186, full JSON, gene and organism, catalytic
    activity, evidence and phenotype.
  support: supports
  snapshot_sha256: 09264ba29cf70f69ef0566f4a7b5fc05a7b5fa3e56f1b57482efc805aae4b20c
  summary: S288c YPR1 is linked to the Ford and Ellis activity assay. The physiological
    direction has separately graded evidence.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: gre2-reference
  kind: database
  reference: UniProtKB:Q12068
  locator: Reviewed entry 178, taxon 559292, locus YOL151W, SGD:S000005511 and cross-references.
    EMBL Z48239 ProteinId CAA88277.1 is the counterpart of CAA88277 in grant Table
    1.
  support: supports
  snapshot_sha256: 6fd4b20e980363ab0645ff8d83a9fa9d5c529312ffc0dd3e666c17c504f57d88
  summary: GRE2 maps to the S288C reference product with 342 amino acids. The source-specific
    substrate measurements are separate primary evidence. This gene-list join does
    not identify the preparation used in Figure 30.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: patent-adh1-forward
  kind: primary_source
  reference: google.patent:US9080188B2
  locator: Original issued PDF, sheet 28 of 78, Figure 27, three bars, Figure 27 description
    and Example 7.
  support: supports
  snapshot_sha256: ef0f9b33dea67b57db68cacd710ed8a6f33a875d5882f3c67e8719af7e75a818
  summary: S. cerevisiae Adh1 showed 3 U/min/mg with 2-methylbutanal versus 15,800
    with acetaldehyde and 3,800 with butyraldehyde, using the units printed on the
    figure. The donor, alcohol measurement and precise preparation are unspecified.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: patent-gre2-nadph
  kind: primary_source
  reference: google.patent:US9080188B2
  locator: Original issued PDF, sheet 31 of 78, Figure 30, NADPH oxidation axis and
    symbol labels, Table 1 protein accessions, Figure 30 description and Example 7.
  support: supports
  snapshot_sha256: ef0f9b33dea67b57db68cacd710ed8a6f33a875d5882f3c67e8719af7e75a818
  summary: Figure 30 and its figure description identify Gre2. Approximately 295 mU/min
    was read from the 2-methylbutanal curve at 5 mM. The comparator for 3-methylbutanal
    was approximately 385 mU/min. The assay does not report alcohol recovery, a fitted
    Km or a panel-specific purification. Example 7 references Figures 30 and 31 while
    discussing Adh6. The figure label and the inconsistency are documented.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: patent-adh6-kinetics
  kind: primary_source
  reference: google.patent:US9080188B2
  locator: Example 7; original grant sheets 29–30, Figures 28–29. The upper Figure
    28 graph is explicitly titled for the branched aldehyde, and the lower graph is
    titled for acetaldehyde. The brief description reverses their letter order.
  support: supports
  snapshot_sha256: ef0f9b33dea67b57db68cacd710ed8a6f33a875d5882f3c67e8719af7e75a818
  summary: A yeast Adh6-overexpression extract had reported NADPH-dependent activity
    with 2-methylbutanal. A separate affinity-purified His-Adh6 preparation gave apparent
    Km values of 0.36 mM for the branched aldehyde and 0.58 mM for acetaldehyde. The
    purified comparison followed A340 with 0.5 mM NADPH. Figure 29B shows a higher
    Vmax for the branched aldehyde.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: patent-adh7-extract
  kind: primary_source
  reference: google.patent:US9080188B2
  locator: Example 7, screening of the two separate TEF-driven yeast overexpression
    extracts and subsequent affinity purification of Adh6.
  support: supports
  snapshot_sha256: ef0f9b33dea67b57db68cacd710ed8a6f33a875d5882f3c67e8719af7e75a818
  summary: The authors specify 2-methylbutanal and NADPH for the Adh7-expressing yeast
    crude extract. They report no numerical rate or background subtraction for that
    Adh7 extract. This observation has a different preparation from the earlier purified
    Adh7 study.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pdc5-thdp-extracts
  kind: primary_source
  reference: PMID:2185016
  locator: Printed pp. 617–620, Table 1b, Fig. 5 and p. 620 Discussion, “Pyruvate
    decarboxylase structure”. The discussion reports the ThDP comparison as data not
    shown.
  snapshot_sha256: e437935c3360bcad4aa7dd012d4726fcfce3c61dc43f0c60e17531d966345428
  support: supports
  summary: The authors compared the Pdc1 and Pdc5 activities in reciprocal-deletion
    yeast extracts and reported no detectable difference in apparent affinity for
    thiamin diphosphate. They did not give numerical ThDP values or determine bound
    cofactor stoichiometry.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: bat1-identity
  kind: database
  reference: Entrez:856615
  locator: S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag
    and Gene-ref_db. Compare the reviewed protein record.
  snapshot_sha256: b75363fb087dc5b28c1090ada0a2449c31d3af42a9abfdd2ae89ab681ffeeb23
  support: supports
  summary: BAT1 at YHR208W is the coding gene linked to SGD S000001251. The reviewed
    P38891 sequence entry identifies the same gene and protein. The experimental strain
    backgrounds differ.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: bat2-identity
  kind: database
  reference: Entrez:853613
  locator: S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag
    and Gene-ref_db. Compare the reviewed protein record.
  snapshot_sha256: c8e596d207271195beb0a34c6642a8389bbee0dca2293c0fd84bbfc474b688a0
  support: supports
  summary: BAT2 at YJR148W is the coding gene linked to SGD S000003909. The reviewed
    P47176 sequence entry identifies the same gene and protein. The experimental strain
    backgrounds differ.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh1-identity
  kind: database
  reference: Entrez:854068
  locator: S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag
    and Gene-ref_db. Compare the reviewed protein record.
  snapshot_sha256: 18249641d038adc539d09128963bf2664b16fc14e607edbdb8c374558a161c41
  support: supports
  summary: ADH1 at YOL086C is the coding gene linked to SGD S000005446. The reviewed
    P00330 sequence entry identifies the same gene and protein. The experimental strain
    backgrounds differ.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh3-identity
  kind: database
  reference: Entrez:855107
  locator: S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag
    and Gene-ref_db. Compare the reviewed protein record.
  snapshot_sha256: 1a9107f8fd3ec593c77dbdb68dc71119795c468f16cc51b373c8467876feff5a
  support: supports
  summary: ADH3 at YMR083W is the coding gene linked to SGD S000004688. The reviewed
    P07246 sequence entry identifies the same gene and protein. The experimental strain
    backgrounds differ.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh4-identity
  kind: database
  reference: Entrez:852636
  locator: S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag
    and Gene-ref_db. Compare the reviewed protein record.
  snapshot_sha256: 7634b834852e774baadb94cd58c14d45fecf5fe22936eda09e158f1fb2512abf
  support: supports
  summary: ADH4 at YGL256W is the coding gene linked to SGD S000003225. The reviewed
    P10127 sequence entry identifies the same gene and protein. The experimental strain
    backgrounds differ.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: leu3-identity
  kind: database
  reference: UniProtKB:P08638
  locator: Entry version 198, results[0], organism, genes[0] and uniProtKBCrossReferences
    at indices 20 and 23.
  snapshot_sha256: 4f0af6a58fa713deb572100097b551ee1c4640885dfc9816b0a01fd23deb280c
  support: supports
  summary: Leu3 is the S288C protein at YLR451W, GeneID 851172 and SGD S000004443.
    The reference identity is independent of the constructs used in the laboratory
    measurements.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: put3-identity
  kind: database
  reference: UniProtKB:P25502
  locator: Entry version 194, results[0], organism, genes[0] and uniProtKBCrossReferences
    at indices 19 and 22.
  snapshot_sha256: a7570522bdc51f1a8e6e5dd997d55c75ba27fe21b8795c7c1f7115f425353fec
  support: supports
  summary: Put3 is the S288C protein at YKL015W, GeneID 853854 and SGD S000001498.
    The reference identity is independent of the constructs used in the laboratory
    measurements.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: gcn4-identity
  kind: database
  reference: UniProtKB:P03069
  locator: Entry version 246, results[0], organism, genes[0] and uniProtKBCrossReferences
    at indices 219 and 222.
  snapshot_sha256: 89bde6dbcd6f7352be47f79d2ff6fa3974ecd9af6474bd784067c44ab6e5baa0
  support: supports
  summary: Gcn4 is the S288C protein at YEL009C, GeneID 856709 and SGD S000000735.
    The reference identity is independent of the constructs used in the laboratory
    measurements.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: gln3-identity
  kind: database
  reference: UniProtKB:P18494
  locator: Entry version 200, results[0], organism, genes[0] and uniProtKBCrossReferences
    at indices 17 and 20.
  snapshot_sha256: bfd5b82234ddef5424983154aa82e37e0bd65628d6c08ef5ae05b7ae1dcdd695
  support: supports
  summary: Gln3 is the S288C protein at YER040W, GeneID 856763 and SGD S000000842.
    The reference identity is independent of the constructs used in the laboratory
    measurements.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: ure2-identity
  kind: database
  reference: UniProtKB:P23202
  locator: Entry version 221, results[0], organism, genes[0] and uniProtKBCrossReferences
    at indices 46 and 49.
  snapshot_sha256: f6f4ac877820819ff77ec4885b3cb59dbcca4fc61125d1ef6469fbd3297734b0
  support: supports
  summary: Ure2 is the S288C protein at YNL229C, GeneID 855492 and SGD S000005173.
    The reference identity is independent of the constructs used in the laboratory
    measurements.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: zap1-identity
  kind: database
  reference: UniProtKB:P47043
  locator: Entry version 197, results[0], organism, genes[0] and uniProtKBCrossReferences
    at indices 17 and 20.
  snapshot_sha256: 09be15e84384dbd762e8d2506341cbe066e48fe4620be5b68b95e6961a5d7c18
  support: supports
  summary: Zap1 is the S288C protein at YJL056C, GeneID 853390 and SGD S000003592.
    The reference identity is independent of the constructs used in the laboratory
    measurements.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc1-d28a-sites
  kind: database
  reference: DOI:10.2210/pdb2vk1/pdb
  locator: 2VK1, _entity_poly, _entity_src_gen, _struct_ref_seq, _atom_site and _struct_conn.
  snapshot_sha256: 04b95bc7c726cf5c075fc34a16e575f9e56770b22fb4d2114f044e8be7dcebe8
  support: supports
  summary: Each D28A Pdc1 chain has a magnesium ion beside thiamine diphosphate. Four
    further substitutions distinguish the polymer from S288C P06169.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc1-e477q-sites
  kind: database
  reference: DOI:10.2210/pdb2vk8/pdb
  locator: 2VK8, _entity_poly, _entity_src_gen, _struct_ref_seq, _atom_site and _struct_conn.
  snapshot_sha256: 36e3dbfc317e405d16e356e29af02011a54a0446b5f8429f313bf1e1b7672e8c
  support: supports
  summary: The E477Q model also places magnesium next to thiamine diphosphate in all
    four chains. Three further differences from P06169 are present.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc1-preparations
  kind: primary_source
  reference: PMID:19246454
  locator: Overall Structures, Table 1, variant provenance and coordinate deposit
    statement.
  snapshot_sha256: 06182d62588fcfae1d3c878b066c8b5772e5758b7152e157834af161e89f1586
  support: supports
  summary: The two recombinant variants support the cofactor contacts. The authors
    discuss possible thiazolium ring damage in the E477Q crystal. These structures
    cannot establish the wild-type response to isoleucine breakdown products.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc-template
  kind: primary_source
  reference: PMID:10651824
  locator: pp. 862–863, purification and structure refinement.
  snapshot_sha256: 314207e7f508e3a27a00abb5922b9af2489adb786f5063b4cbcc94d0df8bba7f
  support: supports
  summary: For the WS34/70 preparation the authors adjusted a Pdc1 template to the
    density without the sequence of the source gene.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc-sample
  kind: database
  reference: DOI:10.2210/pdb1qpb/pdb
  locator: 1QPB, _entity_src_nat, _struct_ref, _struct_ref_seq_dif and _pdbx_nonpoly_scheme.
  snapshot_sha256: a6039180bd0a7a3c60ad4b906b59bfa52454d58afc5d818792147368c0d8b101
  support: supports
  summary: The two chains of the brewer’s yeast enzyme are from S. pastorianus. Alignment
    to P06169 cannot establish the preparation as S288C Pdc1.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh1-zinc-sites
  kind: database
  reference: DOI:10.2210/pdb4w6z/pdb
  locator: 4W6Z, _entity_src_gen, _struct_ref_seq, _atom_site and _struct_conn, chains
    A–D.
  snapshot_sha256: 9fc8fa837e5f640361b44e60c155540a5e538f807eb3a966cc243a58b7385fd9
  support: supports
  summary: The YEP13 yeast construct matches residues 2–348 of P00330. Zinc 401 has
    a trifluoroethanol contact in two chains and a Glu67 contact in the other two.
    Zinc 402 has four cysteine ligands in each chain. These contacts do not establish
    aldehyde specificity.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh4-annotation
  kind: database
  reference: UniProtKB:P10127
  locator: Version 194, comments[3].cofactors[0–1] and note.texts[0].
  snapshot_sha256: e17b4a3281a77859f6716fb9072a8282ceffe3efb7ebbaf208589f1c18573cfd
  support: supports
  summary: Both metal annotations cite the same article. The note limits the iron
    proposal to a possible alternative under zinc limitation.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh4-metal-comparison
  kind: primary_source
  reference: PMID:3282541
  locator: Europe PMC MED record, resultList.result[0].abstractText, sentences 1–3
    and final sentence.
  snapshot_sha256: f343184bdada32aef4b019227f62210134871b15694c4c6e10d3b61c093746e2
  support: supports
  summary: Zinc activated the purified, overexpressed yeast Adh4 preparation. Ferrous
    ions did not activate it. The abstract leaves metal occupancy in zinc-limited
    cells unresolved.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh-zinc-response
  kind: primary_source
  reference: PMID:17139254
  locator: pp. 5727–5733, Figs. 1–7, strain comparisons and Discussion.
  snapshot_sha256: ae512eab8a40af958b3340f4c53851334dec17f1df263deab6634db08a856355
  support: supports
  summary: In zinc-limited cells Zap1 supports repression of ADH1 and ADH3 and induction
    of ADH4. ADH1 promoter changes and the tagged Zap1 chromatin comparison support
    the ZRR1 mechanism. Disrupting ZAP1 relieved repression of ADH3 RNA while Adh3-HA
    remained low. The paper proposes iron binding by Adh4 as one possible explanation
    for induction.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: bat-growth
  kind: primary_source
  reference: PMID:21267457
  locator: Tables 2 and 4, CLA1-2 and CLA31–33, glucose and isoleucine as the nitrogen
    source. See also the RNA and fluorescence methods.
  snapshot_sha256: 01104168689f310bc7f6d2e419f9da61a292cd91989f73eff257519670ed38f9
  support: supports
  summary: Relative growth on isoleucine was 100, 88, 52 and 0 percent for wild type,
    bat1, bat2 and the double deletion. Growth phenotypes cannot assign a compartmental
    flux.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: bat-fluorescence
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0016099
  locator: Original PDF of PMID 21267457, pp. 5 and 7, Figs. 2A–D and 3C.
  snapshot_sha256: 10263fbb5c22fb9c2300c969e6f2f70c010a4a00611e4fd7e99eac703460e40f
  support: supports
  summary: Bat1-yECitrine colocalized with mitochondrial staining. Bat2-yECitrine
    gave diffuse fluorescence. BAT2 RNA was stronger on isoleucine than with ammonium
    or glutamine. The label of 2 cannot be read as a fold change over the zero printed
    under ammonium.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: bat-gfp
  kind: primary_source
  reference: PMID:29850466
  locator: Table 1, Fig. 2B and microscopy methods, pp. 295 and 297–299.
  snapshot_sha256: 87d23624f09b6c1f7897185997195ed499e64ebb0f9423146234a048b75955d6
  support: supports
  summary: Full-length Bat1-yeGFP and Bat2-yeGFP in BY4741 gave mitochondrial and
    diffuse fluorescence, respectively. The altered targeting sequences were separate
    controls.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: bat-lysine
  kind: primary_source
  reference: PMID:26659116
  locator: Fig. 4A and C, p. 7. Plasmid construction, p. 16.
  snapshot_sha256: 3957e70e8b53992cf942b3848d076418127fec069cfbf0d346b8250d4863fb04
  support: supports
  summary: The plasmid controls support separate BAT1 and BAT2 gene products. Substitutions
    at Lys219 or Lys202 impaired complementation. Some protein signals differed and
    the experiment did not measure PLP binding.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: bat-fractions
  kind: primary_source
  reference: PMID:8798704
  locator: pp. 24459–24463, Figs. 2–6 and Discussion.
  snapshot_sha256: 3bdae67086d8051688b8b311fafeca796b4e8a6df6c69fe78b236bd49fc47617
  support: supports
  summary: Protease protection, disruption and fractionation support soluble matrix
    Bat1 and a postmitochondrial Bat2 band. The cleavage position after residue 16
    is inferred. The transaminase measurements concerned amino acid synthesis. The
    authors proposed metabolite exchange without measuring transport.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: bat-purified
  kind: primary_source
  reference: PMID:35699439
  locator: Table 2, Ile substrate, wild-type rows and footnote. See construct, purification
    and BCAT methods.
  snapshot_sha256: 6dceeda8084a8af854ba294f894bedb578a35ed52702f1c947b4d4f7e51bd042
  support: supports
  summary: In the catabolic direction the apparent Km for isoleucine was 0.220 mM
    with truncated Bat1 and 0.119 mM with full-length Bat2. PLP was supplied. The
    listed reagents and the supplement resolve conflicting statements about the optical
    signal.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: bat-readout
  kind: primary_source
  reference: DOI:10.1128/aem.00557-22.1
  locator: Supplement pp. 9, 12 and 13, Figs. S2, S5 and S6.
  snapshot_sha256: 10bdc1c00607cff3f765ccf5903df3172dbac97899b2023d5690b88723314ad8
  support: supports
  summary: The purified ΔN16 Bat1 and full-length Bat2 preparations are distinct from
    the variants. The GDH loop in Fig. S6 measures glutamate release through NADH
    formation. Fig. S2 illustrates a human BCAT.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: bat-transcription
  kind: primary_source
  reference: PMID:28912343
  locator: Table 1 and Figs. 2, 4–5 and 7–8, RNA, promoter substitutions and tagged
    regulators. The individual figures are bound in the source register.
  snapshot_sha256: 519a230db4da8226cfab21856509639c7c6fbd9fdde33ea36881493397de985d
  support: supports
  summary: On mixed branched-chain amino acids BAT2 RNA fell from 1.0 to 0.15 in gln3Δ,
    despite a contrary statement in Results. Changing its GATA site lowered the signal
    to 0.25. Put3 also supported BAT2. Leu3 promoted BAT1, while Gcn4 contributed
    to BAT2 derepression on glutamine in cells lacking LEU3. Ure2 comparisons depend
    on strain context.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: carrier-comparison
  kind: primary_source
  reference: PMID:18682385
  locator: pp. 28445–28448 and 28452, Figs. 2, 4 and 9. Compare internal substrates
    with external inhibitors.
  snapshot_sha256: b3d0cb76eb44c28dc38b8dd4234725f556888b29b2a1e09bde2dc6b4688ce515
  support: supports
  summary: The assay found little sulfate uptake with internal ketomethylvalerate.
    The stereochemistry of that material is unspecified. The result does not establish
    transfer of the specific isoleucine keto acid.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: tagged-yeast-atlas
  kind: database
  reference: PMID:24150937
  locator: Sheet1, A, B, F, K, P, U, V and AA. Rows 15, 49, 182, 207, 524, 614, 1041,
    3519 and 4526.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: Pdc6 scored nuclear in all six columns despite the independent cytoplasmic
    annotation. Bat1 and Bat2 were below threshold in the control and scored cytosolic
    in three stresses. These data do not localize catalysis.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: tag-design
  kind: primary_source
  reference: DOI:10.1093/nar/gkt933
  locator: Advance access p. 1, description of the yeast GFP library.
  snapshot_sha256: cd7208baef193038737d86f83a5c589d8fdda3ca52aceeccb7fb0471a4eb86ca
  support: supports
  summary: The atlas uses C-terminal GFP tags with the proteins expressed from their
    own promoters.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: atlas-threshold
  kind: primary_source
  reference: DOI:10.1083/jcb.201301120
  locator: pp. 847–848, image analysis and autofluorescence.
  snapshot_sha256: 8474d94c7a20cbd3a05ebaaa753dd867c61c2d24bf764e9a37e2438155876f3c
  support: supports
  summary: The study reports manual localization calls, a condition-specific fluorescence
    threshold and exceptions for localized signals. A call below threshold cannot
    establish absence from a compartment.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: keto-acid-assay
  kind: primary_source
  reference: DOI:10.1128/AEM.01675-12
  locator: pp. 7539–7545, Tables 1, 3 and 5, Fig. 4 and the coupled aldehyde assay.
  snapshot_sha256: 5f7829f14a79f652d43ec10a4fd6ad1f8cf5c5a1367232276bc31c80de8c2247
  support: supports
  summary: The three PDC extracts were unsaturated with the isoleucine keto acid.
    The ARO10 extract gave a fitted Km of 4.7 mM. Tables 1 and 5 identify IMZ030 with
    PDC1 and IMZ031 with PDC6. The plot caption interchanges the strains.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh-genetics
  kind: primary_source
  reference: PMID:12499363
  locator: Tables I and IV and p. 8034, discussion of the six-gene comparison.
  snapshot_sha256: b6eec732ccb9d79d674fd56319e2afbee91888ffcd84e9693c422a747f304148
  support: supports
  summary: The table lists isoamyl alcohol from leucine. The growth limitation attributed
    to ADH2 repression concerns a strain with five other genes disrupted. The ADH2
    single deletion is a different comparison. Neither identifies a forward activity
    of purified Adh2.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh1-direction
  kind: primary_source
  reference: PMID:8463307
  locator: Expression and Table V, pp. 7793 and 7796, Sc I and variant rows.
  snapshot_sha256: ccd1e391c8accaf925680a14b3d872b3b3487ce0c6e0f1abec66221e19bf27a2
  support: supports
  summary: The purified yeast Adh1 comparator measured oxidation of the alcohol with
    NAD⁺. The wild-type entry was below detection up to 100 mM. The W93A variant result
    cannot be assigned to wild-type Adh1.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh6-reduction
  kind: primary_source
  reference: PMID:11742541
  locator: Larroy et al., pp. 165 and 168, activity methods and Table 2.
  snapshot_sha256: 4a31cce3a2cf89eaa20666e01b71be7a909479837236b49a1ab0f0f9876a35c2
  support: supports
  summary: With 1 mM 2-methylbutanal and 0.5 mM NADPH, purified Adh6 gave 92% of the
    cinnamaldehyde rate. The separate oxidation assay used NADP⁺.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh7-reduction
  kind: primary_source
  reference: PMID:12423374
  locator: Larroy et al., pp. 5739 and 5743–5744, activity methods and Table 2.
  snapshot_sha256: 4a31cce3a2cf89eaa20666e01b71be7a909479837236b49a1ab0f0f9876a35c2
  support: supports
  summary: With 1 mM 2-methylbutanal and 0.2 mM NADPH, purified Adh7 gave 89% of the
    cinnamaldehyde rate. The separate oxidation assay used NADP⁺.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh6-zinc-pair
  kind: database
  reference: DOI:10.2210/pdb1piw/pdb
  locator: 1PIW, _entity_poly, _entity_src_gen, _atom_site and _struct_conn, chains
    A and B.
  snapshot_sha256: e621ee4d0a134684355b565702a1d0baa9aae0e1e84fd96986034f5717a6e660
  support: supports
  summary: Both yeast Adh6 chains model the same two zinc sites. The NAP coordinate
    sets have different occupancies, with 0.20 at every modeled atom in H and 0.01
    at nine atoms in E.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh6-zinc-single
  kind: database
  reference: DOI:10.2210/pdb1ps0/pdb
  locator: 1PS0, _struct_ref_seq, _atom_site and _struct_conn, chain A, metalc1–metalc7.
  snapshot_sha256: ad3143ba1178a7b2ad2a4f1a02ce40817406925f99caa161cb88260998ebbbd4
  support: supports
  summary: The second deposit from the same study matches all 360 residues of Q04894.
    It shows the same seven zinc contacts. The NAP in D is modeled at full occupancy.
  accessed_at: '2026-12-19T00:55:53.546063Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Bat2 can supply cytosolic isoleucine breakdown. Bat1 also transaminates
    isoleucine in vitro, but its matrix location leaves keto acid export open. Purified
    Adh6 and Adh7 reduce 2-methylbutanal with NADPH. Individual NADH activities remain
    unresolved.
  target_ids:
  - WikiPathways:WP178
  evidence_ids:
  - native
  - bat1-identity
  - bat2-identity
  - adh1-identity
  - adh3-identity
  - adh4-identity
  - leu3-identity
  - put3-identity
  - gcn4-identity
  - gln3-identity
  - ure2-identity
  - zap1-identity
  - pdc1-d28a-sites
  - pdc1-e477q-sites
  - pdc1-preparations
  - pdc-template
  - pdc-sample
  - adh1-zinc-sites
  - adh4-annotation
  - adh4-metal-comparison
  - adh-zinc-response
  - bat-growth
  - bat-fluorescence
  - bat-gfp
  - bat-lysine
  - bat-fractions
  - bat-purified
  - bat-readout
  - bat-transcription
  - carrier-comparison
  - tagged-yeast-atlas
  - tag-design
  - atlas-threshold
  - keto-acid-assay
  - adh-genetics
  - adh1-direction
  - adh6-reduction
  - adh7-reduction
  - adh6-zinc-pair
  - adh6-zinc-single
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Individual nitrogen sources, a mixed amino acid supply and the enzyme assay
    give complementary evidence. Both proteins can form glutamate from isoleucine
    and 2-oxoglutarate. The labeled keto acid and alcohol support the overall route.
    Independent measurements support both aldehyde reduction branches. The coupled
    transaminase assay follows glutamate release through NADH formation. Figure S6
    agrees with the reagents despite contradictory wording in Methods. The strain
    tables distinguish the PDC1 and PDC6 extracts despite interchanged labels in the
    plot caption. Zinc activated the purified Adh4 preparation. The iron proposal
    concerns a different cellular condition and remains a prediction.
  target_ids:
  - WikiPathways:WP178
  evidence_ids:
  - native
  - bat1-identity
  - bat2-identity
  - adh1-identity
  - adh3-identity
  - adh4-identity
  - leu3-identity
  - put3-identity
  - gcn4-identity
  - gln3-identity
  - ure2-identity
  - zap1-identity
  - pdc1-d28a-sites
  - pdc1-e477q-sites
  - pdc1-preparations
  - pdc-template
  - pdc-sample
  - adh1-zinc-sites
  - adh4-annotation
  - adh4-metal-comparison
  - adh-zinc-response
  - bat-growth
  - bat-fluorescence
  - bat-gfp
  - bat-lysine
  - bat-fractions
  - bat-purified
  - bat-readout
  - bat-transcription
  - carrier-comparison
  - tagged-yeast-atlas
  - tag-design
  - atlas-threshold
  - keto-acid-assay
  - adh-genetics
  - adh1-direction
  - adh6-reduction
  - adh7-reduction
  - adh6-zinc-pair
  - adh6-zinc-single
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Keep the transport and reductase findings open. Cytosolic Bat2 avoids an
    obligatory membrane transfer. The evidence for that route does not establish export
    from Bat1 or resolve the Gre2 figure attribution.
  target_ids:
  - WikiPathways:WP178
  evidence_ids:
  - native
  - bat1-identity
  - bat2-identity
  - adh1-identity
  - adh3-identity
  - adh4-identity
  - leu3-identity
  - put3-identity
  - gcn4-identity
  - gln3-identity
  - ure2-identity
  - zap1-identity
  - pdc1-d28a-sites
  - pdc1-e477q-sites
  - pdc1-preparations
  - pdc-template
  - pdc-sample
  - adh1-zinc-sites
  - adh4-annotation
  - adh4-metal-comparison
  - adh-zinc-response
  - bat-growth
  - bat-fluorescence
  - bat-gfp
  - bat-lysine
  - bat-fractions
  - bat-purified
  - bat-readout
  - bat-transcription
  - carrier-comparison
  - tagged-yeast-atlas
  - tag-design
  - atlas-threshold
  - keto-acid-assay
  - adh-genetics
  - adh1-direction
  - adh6-reduction
  - adh7-reduction
  - adh6-zinc-pair
  - adh6-zinc-single
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - WikiPathways:WP178
  evidence_ids:
  - projection
findings:
- finding_id: aminotransferase
  issue_key: isoleucine-degradation-20261212-aminotransferase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Mitochondrial transfer from the Bat1 reaction remains unresolved
  description: The in vitro data identify the catabolic activity of both isoforms.
    The remaining localization question concerns passage of the keto acid between
    mitochondrial Bat1 and downstream cytosolic reactions. Protease protection and
    soluble fractionation support matrix Bat1. Cytoplasmic Bat2 can supply the cytosolic
    reaction. Oac1 liposomes gave little sulfate uptake with internal ketomethylvalerate,
    whose stereochemistry was unspecified. These comparisons do not demonstrate mitochondrial
    export.
  target_ids:
  - WikiPathways:WP178
  field_paths:
  - mechanistic_edges[causal-review-11]
  - mechanistic_edges[causal-review-12]
  - mechanistic_edges[isoleucine-transamination-handoff]
  - mechanistic_edges[id=causal-review-1]
  - mechanistic_edges[id=causal-review-2]
  - mechanistic_edges[id=causal-review-5]
  evidence_ids:
  - native
  - isoleucine-label
  - primary
  - adh6-adh7
  - bat-kinetics
  - adh1-oxidation
  - source-definition
  - ypr1-identity
  - gre2-reference
  - patent-adh1-forward
  - patent-gre2-nadph
  - patent-adh6-kinetics
  - patent-adh7-extract
  - pdc5-thdp-extracts
  - predecessor
  - source-bindings
  - bat1-identity
  - bat2-identity
  - bat-growth
  - bat-purified
  - bat-readout
  - bat-fractions
  - bat-fluorescence
  - bat-gfp
  - tagged-yeast-atlas
  - carrier-comparison
  normalization_reason: The isotope study identifies the keto acid in supernatant
    without resolving the compartment, stereochemical state or a route from Bat1.
    The existing cytosolic handoff retains its Bat2 restriction.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoleucine-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001049Z-isoleucine-degradation-yeast-causal-graph
    finding_id: aminotransferase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-isoleucine-bat-ypr1-assays
    finding_id: aminotransferase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-isoleucine-degradation-evidence-levels
    finding_id: aminotransferase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261217T093311Z-isoleucine-yeast-isotope-evidence
    finding_id: aminotransferase
  disposition_reason: The previously demonstrated in vitro Bat1 and Bat2 reactions
    retain their own evidence. The current aldehyde assays do not address transport
    from mitochondrial Bat1.
- finding_id: aldehyde-reductase
  issue_key: isoleucine-degradation-20261212-aldehyde-reductase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Individual NADH-dependent isozyme contributions remain unresolved
  description: The grant reports low Adh1 activity with 2-methylbutanal and leaves
    the donor and exact preparation unspecified. Ford measured the aldehyde with NADH
    in a commercial yeast ADH preparation without isozyme assignment. The Gre2-labelled
    NADPH result and the purified Ypr1/Adh6/Adh7 NADPH assays support a separate route.
    The six individual forward NADH assignments and native mitochondrial contributions
    remain unresolved. The purified preparations support two NADPH activities. The
    Adh1 test on 2-methylbutanol measured the opposite direction. Zinc-responsive
    expression cannot identify the protein in the disputed figure or the source of
    NADH turnover.
  target_ids:
  - WikiPathways:WP178
  field_paths:
  - mechanistic_edges[causal-review-8]
  - mechanistic_edges[causal-review-9]
  - mechanistic_edges[causal-review-10]
  - mechanistic_edges[added-P00330-catalysis]
  - mechanistic_edges[added-P00331-catalysis]
  - mechanistic_edges[added-P07246-catalysis]
  - mechanistic_edges[id=causal-review-4]
  - mechanistic_edges[id=nadph-reduction-material-4]
  evidence_ids:
  - native
  - isoleucine-label
  - isoleucine-genetics
  - alcohol-panel
  - primary
  - adh1-oxidation
  - ypr1-identity
  - adh6-adh7
  - gre2-reference
  - patent-adh1-forward
  - patent-gre2-nadph
  - predecessor
  - source-bindings
  - adh-genetics
  - adh1-direction
  - adh6-reduction
  - adh7-reduction
  - adh6-zinc-pair
  - adh6-zinc-single
  - tagged-yeast-atlas
  - adh1-identity
  - adh3-identity
  - adh4-identity
  - zap1-identity
  - adh-zinc-response
  - adh1-zinc-sites
  - adh4-metal-comparison
  - adh4-annotation
  normalization_reason: Whole-cell product labeling and GC-MS cannot select among
    the possible donors or identify individual ADH proteins. The independent NADPH
    measurements and the conflicting attribution of the Gre2 panel retain their earlier
    scopes.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoleucine-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001049Z-isoleucine-degradation-yeast-causal-graph
    finding_id: aldehyde-reductase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-isoleucine-bat-ypr1-assays
    finding_id: aldehyde-reductase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-isoleucine-degradation-evidence-levels
    finding_id: aldehyde-reductase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261217T093311Z-isoleucine-yeast-isotope-evidence
    finding_id: aldehyde-reductase
  disposition_reason: The forward aldehyde comparison narrows the Adh1 substrate question,
    but its donor is unknown. The prior six-isozyme NADH question and compartmental
    contributions remain open.
actions:
- action_id: resolve-aminotransferase
  description: Retain the two enzyme assignments and their distinct localizations.
    Seek measured mitochondrial export of (S)-3-methyl-2-oxopentanoate in the relevant
    yeast background. Keep the Oac1 comparison separate from any positive transport
    assignment.
  finding_ids:
  - aminotransferase
  target_ids:
  - WikiPathways:WP178
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoleucine-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Find primary evidence for each exact enzyme/material pair.
  - Distinguish whole-cell genetics, extract activity and purified assays.
  - Verify donor, expression host, tag, reaction direction and compartment scope.
- action_id: resolve-aldehyde-reductase
  description: Retain the low Adh1 forward signal with its donor unspecified, the
    donor-specific but incompletely characterized Gre2 panel, and the independently
    purified NADPH preparations. Seek matched individual forward NADH assays and experimental
    evidence for physiological mitochondrial transfer.
  finding_ids:
  - aldehyde-reductase
  target_ids:
  - WikiPathways:WP178
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoleucine-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Find primary evidence for each exact enzyme/material pair.
  - Distinguish whole-cell genetics, extract activity and purified assays.
  - Verify donor, expression host, tag, reaction direction and compartment scope.
limitations:
- The named enantiomer of the 2-methylbutanal tested in the reductase assays was unspecified.
- The S150 extract comparison measured reductase activity. It provides no fractional
  estimate of the integrated flux in growing cells.
- The FY834α/FY18 volatile comparison used arbitrary units and is specific to its
  isoleucine culture conditions.
- The previously documented measurements of decarboxylases and the cytosolic handoffs
  retain their construct and compartment limits.
- The grant gives no donor or identifiable purification for its Adh1 comparison. One
  cannot combine that observation with the unassigned commercial NADH preparation
  to infer purified Adh1/NADH turnover.
- Figure 30 measures NADPH oxidation. It omits a panel-specific construct, purification,
  fitted Km, error estimate, substrate-free blank and direct alcohol readout. Example
  7 also cites that figure while interpreting Adh6, despite the Gre2 figure label
  and matching figure description. The accession join identifies the S. cerevisiae
  gene-list entry. It cannot decide whether Gre2 or Adh6 produced the plotted activity
  or identify the assay preparation’s donor strain.
- The abstract and Results call the first reaction decarboxylation. Fig. 2 shows transamination.
  The BCAAT arrow and its substrate pair agree with the independent transaminase assays.
  The carbon trace does not establish the stereochemistry of the assay aldehyde.
- The localization studies used endogenous proteins, targeted fusions and a GFP collection
  under different conditions. A below-threshold control cannot establish redistribution.
  Tagged Pdc6 scored nuclear in all six atlas columns despite the cytoplasmic annotation.
- The mixed nitrogen experiment cannot identify an individual amino acid as the signal
  for every regulator. Some promoter effects are indirect. The Lys substitutions and
  PLP-supplemented activity assays do not determine PLP occupancy.
- The upstream zinc response and the metal assignments do not allocate aldehyde reduction
  among the enzymes. In the zap1 mutant, recovery of ADH3 RNA during zinc limitation
  did not restore the Adh3-HA signal to its zinc-replete level.
- The recombinant Pdc1 and Adh1 structures establish modeled contacts. They do not
  measure wild-type intracellular occupancy, kinetic rates for the pathway intermediates
  or transport between compartments.
- This scientific self-review carries no independent or human approval.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261217T093311Z-isoleucine-yeast-isotope-evidence
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The purified Adh4 preparation responded to zinc. Iron binding during zinc limitation
  remains a prediction. The changes in expression do not identify the enzyme that
  reduced the pathway aldehyde.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
