# Scientific successor review of L-tryptophan degradation to 2-amino-3-carboxymuconate semialdehyde

- Review: 20261220T142727Z-yeast-kynurenine-regulation-and-localization
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-20T14:27:24.464482Z
- Finished UTC: 2026-12-20T14:27:27.728749Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Budding yeast Bna2, Bna7, Bna4, Bna5 and Bna1 connect tryptophan to the ring-opened semialdehyde. The graph distinguishes changes in four transcripts from changes in three tagged enzymes. Both the Bna1 metal assignment and the Bna4 membrane orientation remain open.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 1c3acf1ff5986cb256ab0688b427ebef99a26d6b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-5651 | data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml | maintained | L-tryptophan degradation to 2-amino-3-carboxymuconate semialdehyde |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-5651 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-5651 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-expression-and-mitochondrial-localization-1220/kgx | passed | True | gomodel:YeastPathways_PWY-5651 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY-5651 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-5651 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-5651 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-5651 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-5651 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY-5651 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY-5651 | 8448 passed, 3 skipped, 22 warnings in 8208.11s (2:16:48) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-5651 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY-5651.

Budding yeast Bna2, Bna7, Bna4, Bna5 and Bna1 connect tryptophan to the ring-opened semialdehyde. The graph distinguishes changes in four transcripts from changes in three tagged enzymes. Both the Bna1 metal assignment and the Bna4 membrane orientation remain open.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY-5651.

Two studies report higher BNA1, BNA2, BNA4 and BNA5 RNA after loss of Hst1. Mac1 loss also increased these transcripts, whereas Rpd3 loss decreased them. The BNA2 promoter comparisons support chromatin association. A distinct deletion screen found more free tryptophan after loss of Bna4, Bna5 or Bna7. This does not specify flux or the location of the affected reaction. Checked 47 source facts, including the Bna7 membership assertion without a linked evidence individual. All five directional equations and 24 native material roles balance after accounting for protonation at the Bna1 product. The three Bna4 deposits agree with the supplement at Ala394. Two reporter surveys, a peroxisome inventory and a stationary-phase study distinguish condition-dependent location from catalytic activity.

### Reassessment of previous findings and remaining evidence gaps

completeness: unknown. Targets: gomodel:YeastPathways_PWY-5651.

The Bna5 substrate finding stays resolved for the original extract evidence. Keep the two minor findings open. The additional data distinguish the Bna1 sequence and metal questions and broaden Bna4 localization without establishing transport. The four cytosolic reaction placements, two proposed material transfers and three cofactor assignments are predictions. The Bna5 substrate finding remains resolved within the separate limits of the W303-derived extract and S288C fraction.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-5651.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### bna5-substrate: Available Bna5 extract assays are integrated with their experimental limits

major / resolved / confirmed; issue key: l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde-20261212-bna5-substrate.

The W303-derived extract links BNA5 to turnover of racemic hydroxykynurenine. An S288C fraction separately converted the L substrate and responded to supplemental pyridoxal phosphate. The locus records agree on YLR231C. They cannot identify the protein in the historical peak, establish D-substrate turnover or measure native cofactor occupancy.

Disposition: The predecessor had already resolved the omitted extract evidence; the new work preserves the exact finding status and limitations.

### bna1-structural-allele: The yeast rescue cosmid encodes Gly47 and both chains of the nickel-bound 1ZVF construct contain Asp47

minor / open / confirmed; issue key: l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde-20261212-bna1-structural-allele.

The sequenced αS288C rescue donor cosmid encodes all 177 residues of P47096, including Gly47. Both chains of 1ZVF contain Asp47. Its nickel was measured after nickel-affinity purification. Neither the Fe(II) annotation nor the tagged protein measurements identify the metal in the native enzyme. The crystal clone donor and origin of Asp47 remain unclear.

Disposition: The functional clone donor is identified and the crystal discrepancy is verified at residue level. The structural allele donor and native metal requirement remain open.

### bna4-compartment: Native organelle and protease data support Bna4 outer-membrane localization while its catalytic face remains unresolved

minor / open / confirmed; issue key: l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde-20261212-bna4-compartment.

Fractionation, peptide identification and protease accessibility support mitochondrial outer membrane localization. A separate N-terminal reporter localized to mitochondria and peroxisomes, including a native promoter check in oleate. Imaging grouped the peroxisome membrane with its periphery. Neither whole-cell metabolite changes nor the three truncated structures identify the catalytic face or the route of substrate entry and product release.

Disposition: The new assays narrow the compartment evidence to native organelle activity and protein-level accessibility. Neither the physiological catalytic face nor metabolite transport is experimentally localized.

## Recommended Actions And Acceptance Checks

### resolve-bna1-structural-allele

Check the original 1ZVF insert or donor record for the source of Asp47. Seek native yeast metal measurements or iron dependence with a verified Gly47 preparation. Preserve the separate W303 extract and donor-cosmid evidence.

- Resolve the exact enzyme/substrate or compartment question with inspected primary evidence.
- Identify donor, expression host, tag, mutation/truncation and assay conditions.
- Separate negative assays, genetic requirement, extract activity, purified turnover and structural models.

### resolve-bna4-compartment

Seek direct evidence for the orientation of the catalytic domain of full-length yeast Bna4. Distinguish the two organelles, tag positions and carbon sources. Require independent evidence for kynurenine access and 3-hydroxykynurenine passage before assigning a material transfer.

- Resolve the exact enzyme/substrate or compartment question with inspected primary evidence.
- Identify donor, expression host, tag, mutation/truncation and assay conditions.
- Separate negative assays, genetic requirement, extract activity, purified turnover and structural models.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 81 top-level edges and 57 references. Two studies report higher BNA1, BNA2, BNA4 and BNA5 RNA after loss of Hst1. Mac1 loss also increased these transcripts, whereas Rpd3 loss decreased them. The BNA2 promoter comparisons support chromatin association. A distinct deletion screen found more free tryptophan after loss of Bna4, Bna5 or Bna7. This does not specify flux or the location of the affected reaction. |
| predecessor | reviews/structured/20261215T214147Z-kynurenine-bna5-s288c-activity-fraction/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The Bna5 substrate finding stays resolved for the original extract evidence. Keep the two minor findings open. The additional data distinguish the Bna1 sequence and metal questions and broaden Bna4 localization without establishing transport. The four cytosolic reaction placements, two proposed material transfers and three cofactor assignments are predictions. The Bna5 substrate finding remains resolved within the separate limits of the W303-derived extract and S288C fraction. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY-5651; .temp/causal-graphs-2026-12-10/yeast-expression-and-mitochondrial-localization-1220/final-projection-reading.json and .temp/causal-graphs-2026-12-10/yeast-expression-and-mitochondrial-localization-1220/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. The source mappings are unchanged. The primary and auxiliary source files are distinguished by their checksums. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-expression-and-mitochondrial-localization-1220-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | Two studies report higher BNA1, BNA2, BNA4 and BNA5 RNA after loss of Hst1. Mac1 loss also increased these transcripts, whereas Rpd3 loss decreased them. The BNA2 promoter comparisons support chromatin association. A distinct deletion screen found more free tryptophan after loss of Bna4, Bna5 or Bna7. This does not specify flux or the location of the affected reaction. |
| bna1-extract | PMID:9539135; Original pp. 127–129, §§2.1–2.2/2.4, Fig. 3A–C and Results. | supports | Desalted W303-derived yeast extracts converted 3-hydroxyanthranilate to the A360 semialdehyde product. WT, deletion, centromeric rescue and multicopy rescue gave 0.21, 0.0, 0.62 and 4.93 mmol/min/mg protein as printed in both the table and legend; the independent determinations numbered 2, 2, 3 and 3. Apparent extract Km values were 19.2 and 15.9 µM for WT and centromeric rescue. The Fig. 3C plot and legend disagree on the rescued segregant number. |
| cosmid-sequencing | PMID:8619316; Zagulski et al., pp. 1179–1181, pEJ103 in Methods and Fig. 1. | supports | The authors sequenced the genomic cosmid pEJ103 from an αS288C yeast library. The pEJ103 fragment used for the 1998 complementation has an identifiable donor. |
| cosmid-record | GenBank:X87297.1 / CAA60720.1; Original GenBank CDS J1550, complement(1214..1747), protein CAA60720.1. | supports | The translated 177-residue ORF matches the complete current P47096 sequence, including Gly47. This identifies the source cosmid. The finished plasmids and endogenous W303 allele were not resequenced in the assay. |
| bna1-crystal | PMID:16522801, 1ZVF; wwPDB PDBx/mmCIF 1ZVF release 1.4, _struct_ref_seq_dif, _entity_src_gen and _atom_site. Published Fig. 1, Fig. 3, Table 1 and metal identification. | supports | Both chains contain Asp at author position 47, corresponding to Gly47 in P47096. The 2.4 Å structure has two nickel ions per chain. Atomic absorption detected only Ni among six elements tested. The 2.2 molar Ni/protein ratio follows nickel-affinity purification. The yeast genomic donor strain is unspecified. |
| native-kmo | PMID:7009578; Original print p. 1327 assay method, p. 1330 Results and p. 1331 Fig. 5 center panel, S288c open triangles. | supports | S288c mitochondrial preparations yielded temperature-dependent L-kynurenine hydroxylase activity (12–40 °C in Figure 5, reported activation energy 12.2 kcal). Assays associated activity with a native organelle preparation. Gene dependence, substrate-side access and flux through a Bna4-containing complex were untested. |
| fraction-markers | PMID:16453466; Riezman et al., pp. 1106–1107 Fig. 1 and Table I, p. 1110 strain D273-10B, Figs. 5–7 separate sidedness probes. | supports | The relative specific activities for kynurenine hydroxylase were 1.0 (mitochondria), 0.43 (inner membrane), 5.6 (outer membrane) and 0.06 (rough microsomes). The inner-membrane complex III subunit and 29-kDa outer-membrane marker separated as expected. Protease and antibody orientation controls addressed other proteins. |
| outer-proteomics | PMID:16407407; Zahedi et al., sample isolation and Table 1 BNA4/YBL098w row, including MSF and BAC/SDS-PAGE columns. | supports | Independent peptides from purified YPH499 outer-membrane vesicles identified Bna4 at 33% sequence coverage. The BAC/SDS-PAGE column is marked and the separate mitochondrial surface fraction column is blank. |
| accessibility-data | PMID:28658629 Table S2; Original mmc3.xlsx, Table S2G row 56, N56:W56, and S2I. | supports | The three mean treated/control abundance ratios at the gel slice of maximal untreated Bna4 signal were 0.555, 0.437 and 0.518 (SEM 0.032, 0.016 and 0.033; n=3 for each). This is cluster 4, outside the three compartment signatures. No Bna4 row was found in the original S2I peptide table. |
| accessibility-method | PMID:28658629 supplementary procedures; Figure S6A with its gel-slice selection and Protease accessibility assay, supplement PDF pp. 15, 25–26; main Figure 5A–C. | supports | Untagged proteins in gradient-purified mitochondria were compared by SILAC in three independent replicates. Before trypsin/proteinase K the preparations were intact (S1), treated with digitonin (S2) or lysed with Triton X-100 (S3); M was the untreated comparator. Tom20/Tom22, Pam18/Mic12 and Mdm38/Tim44 calibrate the signature interpretations. |
| bna5-extract | DOI:10.1016/S0014-5793(02)02585-1; Original printed pp. 97–101, §2, Table 1, Table 2 and §3.5; previous resolved occurrence. | supports | The existing W303 deletion/rescue evidence on edge-037 remains source-bound and restricted to DL-3-hydroxykynurenine in extracts; L-specific purified turnover and PLP dependence were not measured. |
| s288c-bna5-preparation | PMID:4266242; p. 1128, Materials and Methods, strain and kinetic preparation. | supports | The authors specify wild-type S288C and chromatographic fractionation of native extracts. |
| s288c-bna5-enrichment | PMID:4266242; p. 1130, Fig. 2 and Table 2, peak fraction 145. | supports | Wild-type S288C DEAE peak fraction 145 was enriched 76.3-fold. Apparent Km was 6.7 µM with L-3-hydroxykynurenine and 540 µM with L-kynurenine. The preparation was not sequence-identified. |
| s288c-bna5-kinetics-plp | PMID:4266242; p. 1131, Fig. 3A–B, Fig. 4 and Results. | supports | The S288C peak fraction converted L-3-hydroxykynurenine to 3-hydroxyanthranilate, monitored by increasing fluorescence. Separate assays followed anthranilate formation from L-kynurenine. The S288C fraction had initial activity without added pyridoxal phosphate. The rate then declined. With supplementation, product formation from L-3-hydroxykynurenine remained linear for 5–10 min and from L-kynurenine for over 40 min. Neither cofactor occupancy nor a PLP Km was measured. |
| kyn-atlas-design | DOI:10.1093/nar/gkt933; Advance Access p. 1, abstract and Introduction, right column. | supports | The atlas used chromosomal C-terminal GFP fusions under the genes’ own promoters. The microscopy classification of location is separate from the fluorescence intensity measurement. |
| kyn-atlas-locations | PMID:24150937; LoQAtE Proteome Summary, Sheet1, row 2426, columns A–B, F, K, P, U, V and AA. Headers in row 1. / LoQAtE Proteome Summary, Sheet1, row 1424, columns A–B, F, K, P, U, V and AA. Headers in row 1. / LoQAtE Proteome Summary, Sheet1, row 1338, columns A–B, F, K, P, U, V and AA. Headers in row 1. | supports | BNA2 (YJR078W). The control, DTT, peroxide, starvation, Pup2-DAmP and MA3 columns all give the location cytosol. BNA5 (YLR231C). The control, DTT, peroxide, starvation, Pup2-DAmP and MA3 columns all give the location cytosol. BNA1 (YJR025C). The control, DTT, peroxide, starvation, Pup2-DAmP and MA3 columns all give the location cytosol. |
| kyn-atlas-reporters | PMID:24150937; LoQAtE Proteome Summary, Sheet1, row 2664, columns A–B, F, K, P, U, V and AA. Headers in row 1. / LoQAtE Proteome Summary, Sheet1, row 2034, columns A–B, F, K, P, U, V and AA. Headers in row 1. / LoQAtE Proteome Summary, Sheet1, row 1401, columns A–B, F, K, P, U, V and AA. Headers in row 1. | supports | BNA4 (YBL098W). The control, DTT, peroxide, starvation, Pup2-DAmP and MA3 columns all give the location mitochondria. HST1 (YOL068C). The control, DTT, peroxide, starvation, Pup2-DAmP and MA3 columns all give the location nucleus. RPD3 (YNL330C). The control, DTT, peroxide, starvation, Pup2-DAmP and MA3 columns all give the location nucleus. |
| kyn-atlas-limits | PMID:24150937; LoQAtE Proteome Summary, Sheet1, row 4840, columns A–B, F, K, P, U, V and AA. Headers in row 1. | supports | BNA7 (YDR428C). The control, Pup2-DAmP and MA3 columns are below threshold. DTT, peroxide and starvation are labeled cytosol. This pattern recurs for 2,371 of 2,429 rows below threshold in the control column. It is weak evidence for individual protein localization. |
| kyn-kmo-text | PMID:23575632; Main text, paragraph 4 and Figure 1b legend. Methods, Cloning, expression and purification of Saccharomyces cerevisiae kynurenine 3-monooxygenase. / Methods, yeast KMO expression and purification and Crystallisation of Saccharomyces cerevisiae KMO. | supports | The paper identifies P38169 as the yeast reference and describes the engineered ΔKMO-394 protein as missing residues 394–460. The active preparation gave 3-hydroxykynurenine by HPLC. The paper distinguishes this preparation from the proteolytic fragment. The study used a synthetic yeast BNA4 sequence in E. coli BL21(DE3). Purification included added FAD. The crystal series includes a preparation with the tag removed. The activity assay does not independently establish the tag state. |
| kyn-kmo-design | DOI:10.1038/nature12039; Supplementary Table S1, ΔKMO-394 row, both strands. Compare the reported stop with P38169 positions 390–394. | supports | The two entries agree. The five amino acids immediately preceding the stop match P38169 residues 390–394 uniquely, so the design retains Ala394. This differs by one residue from the main-text description and does not verify the final assay preparation. |
| kyn-kmo-reference | UniProtKB:P38169; #/sequence/value, amino acids 390–395 (one-based), and #/sequence/length. / #/comments/2/cofactors/0 and #/sequence/length. | supports | P38169 has 460 residues. Ala394 is the last residue of a unique five-residue segment spanning positions 390–394. The S288C reference continues beyond this position. The reviewed entry associates the 460-residue reference protein with FAD, CHEBI:57692. The PDB ligand code FAD identifies the flavin. The crystal coordinates do not establish its physiological protonation. |
| kyn-spectrum | DOI:10.1038/nature12039; Figure S3 legend, yeast ΔKMO-394 series. / Figure S2 legend, purified recombinant yeast ΔKMO-394. | supports | The yeast series relates initial velocity to L-kynurenine concentration and gives a Michaelis–Menten fit. This series concerns a truncated protein. The comparison in the other species does not characterize yeast Bna4. The authors report absorbance maxima at 375 and 450 nm and a shoulder near 460 nm. They attribute the shoulder to the environment of the bound flavin. Spectral shape does not quantify the fraction of enzyme occupied in vivo. |
| kyn-4j33 | DOI:10.2210/pdb4j33/pdb; _entity_poly.pdbx_seq_one_letter_code_can, _struct_ref, _struct_ref_seq and _atom_site ATOM rows, auth_asym_id and auth_seq_id. / _atom_site rows with auth_comp_id FAD, auth_asym_id A and B, auth_seq_id 401, occupancy. See also _chem_comp.id. | supports | 4J33 lists 21 additional N-terminal residues. Positions 22–415 match P38169 residues 1–394 in full. Chains A and B both map through Ala394. The highest modeled protein residue numbers are 390 in A and 381 in B, so the terminal Ala is a sequence annotation. 4J33 has 53 atom records for FAD at residue 401 in each of chains A and B. Each atom has modeled occupancy 1.00. These are crystal model parameters for the truncated yeast protein. |
| kyn-4j34 | DOI:10.2210/pdb4j34/pdb; _entity_poly.pdbx_seq_one_letter_code_can, _struct_ref, _struct_ref_seq and _atom_site ATOM rows, auth_asym_id and auth_seq_id. / _atom_site rows with auth_comp_id FAD, auth_asym_id A and B, auth_seq_id 401, occupancy. See also _chem_comp.id. | supports | 4J34 lists one additional N-terminal residue. Positions 2–395 match P38169 residues 1–394 in full. Chains A and B both map through Ala394. The highest modeled protein residue numbers are 379 in A and 390 in B, so the terminal Ala is a sequence annotation. 4J34 has 53 atom records for FAD at residue 401 in each of chains A and B. Each atom has modeled occupancy 1.00. These are crystal model parameters for the truncated yeast protein. |
| kyn-5x6r | DOI:10.2210/pdb5x6r/pdb; _entity_poly.pdbx_seq_one_letter_code_can, _struct_ref, _struct_ref_seq and _atom_site ATOM rows, auth_asym_id and auth_seq_id. / _atom_site rows with auth_comp_id FAD, auth_asym_id A and B, auth_seq_id 401, occupancy. See also _chem_comp.id. | supports | 5X6R lists 26 additional N-terminal residues. Positions 27–420 match P38169 residues 1–394 in full. Chains A and B both map through Ala394. The highest modeled protein residue numbers are 390 in A and 379 in B, so the terminal Ala is a sequence annotation. 5X6R has 53 atom records for FAD at residue 401 in each of chains A and B. Each atom has modeled occupancy 1.00. These are crystal model parameters for the truncated yeast protein. |
| kyn-kmo-index | PMID:29429898; Europe PMC core JSON, #/resultList/result/0/abstractText, yeast structure with Ro 61-8048. | supports | The abstract reports an inhibitor-bound Saccharomyces cerevisiae KMO structure. The corresponding 5X6R coordinates identify the modeled FAD. The abstract alone does not specify the yeast construct or establish physiological flavin occupancy. |
| kyn-peroxisome-study | PMID:36164978; Results, A high-content screen maps the peroxi-ome and Figure 1A–B legend. Materials and Methods, Yeast strains and strain construction. / Results, High-resolution imaging reveals the sub-organellar distribution of the peroxi-ome and Figure 2A legend. | supports | The screen used N-terminal GFP fusions under a constitutive promoter and a Pex3-mCherry marker. The authors checked candidates under their native promoters. The screen distinguished oleate from glucose and required overlap with the peroxisome marker. The suborganellar imaging used enlarged peroxisomes in a Pex11-mScarlet background with N-terminally GFP-tagged proteins. One category includes both the membrane and the membrane periphery. |
| kyn-bna4-inventory | DOI:10.15252/msb.202211186; Dataset EV1, The Peroxi-ome inventory, A5:H5 and header row. Legend, rows 1–2. / Dataset EV1, The Peroxi-ome inventory, A5:B5 and H5:J5. Legend, rows 3–4. | supports | For YBL098W the authors report mitochondrial and peroxisomal GFP-Bna4. The peroxisome call covers both glucose and oleate in the screen. The native promoter check in oleate also lists mitochondria and peroxisomes. The Bna4 signal was homogeneous on the membrane or membrane periphery. The two transmembrane segments in column I are predictions. Column J supplies no sidedness estimate. |
| kyn-bna4-pool | PMID:36164978; Results, Systematic metabolomic analyses of peroxi-ome mutants, paragraph on 3-hydroxykynurenine after Figure 4. / Methods, Flow injection time-of-flight mass spectrometry for high-throughput metabolomics and Analysis of metabolomics mass spectrometry data. | supports | The authors report a decrease in the signal they assign to 3-hydroxykynurenine after BNA4 deletion. They profiled whole cells. This result does not place turnover in peroxisomes or establish a change in mitochondrial transport. The authors used library-based ion assignments. Their analysis corrected for drift and optical density and removed outliers before calculating normalized changes. The raw signal columns alone do not reproduce the reported effect size. |
| kyn-peroxisome-code | UniProtKB:P38169; #/uniProtKBCrossReferences/47, properties and evidences. | supports | The GO:0005777 cross-reference for P38169 attributes the direct assay annotation to SGD and cites PMID 36164978. It refers to the same study as the localization inventory. |
| kyn-tryptophan-method | PMID:27693354; Figure S5B legend, collection 1 and collection 2. STAR Methods, Yeast and Quality Control and Completeness. / STAR Methods, Strain Quality Management, Robust Estimation of Summary Statistics and Identification of Altered Metabolic Profiles, and Estimation of Intracellular Concentration. | supports | The main screen used a prototrophic derivative of the BY4741 deletion collection in minimal medium. A second collection served for selected comparisons. The Table S3 values refer to the main screen. Of the deletion strains, 4,678 contributed profiles. The per-analyte Z tests use a robust estimate for the screened population with Benjamini–Hochberg adjustment. Concentrations use a population estimate of cell volume. These are neither matched pairs of cultures nor compartment-specific measurements. |
| kyn-pool-reference | DOI:10.1016/j.cell.2016.09.007; Table S3, Overview, B2:B6 and robust_summary_statistics, A19:D19. / Table S3, mmc3.xls. Compare data_raw, columns C–E and W, row 2398, with intracellular_concentration_mM, Z-score and p_value_Z-test, A2438:B2438 and T2438 in each sheet. | supports | The robust reference mean for tryptophan is 0.038978 mM and the standard deviation is 0.004993 mM. The normalized intracellular estimates in mM differ from the raw extract measurements in micromolar units. The BNA2 deletion (YJR078W) has an estimated whole-cell free tryptophan concentration of 0.03884 mM. The reported Z score is -0.028 and the adjusted P value is 0.9984. |
| kyn-early-pools | DOI:10.1016/j.cell.2016.09.007; Table S3, mmc3.xls. Compare data_raw, columns C–E and W, row 176, with intracellular_concentration_mM, Z-score and p_value_Z-test, A158:B158 and T158 in each sheet. / Table S3, mmc3.xls. Compare data_raw, columns C–E and W, row 5171, with intracellular_concentration_mM, Z-score and p_value_Z-test, A1053:B1053 and T1053 in each sheet. | supports | The BNA4 deletion (YBL098W) has an estimated whole-cell free tryptophan concentration of 0.07782 mM. The reported Z score is 7.780 and the adjusted P value is 3.091e-12. The BNA7 deletion (YDR428C) has an estimated whole-cell free tryptophan concentration of 0.06152 mM. The reported Z score is 4.515 and the adjusted P value is 0.000873. |
| kyn-late-pools | DOI:10.1016/j.cell.2016.09.007; Table S3, mmc3.xls. Compare data_raw, columns C–E and W, row 1152, with intracellular_concentration_mM, Z-score and p_value_Z-test, A2971:B2971 and T2971 in each sheet. / Table S3, mmc3.xls. Compare data_raw, columns C–E and W, row 4230, with intracellular_concentration_mM, Z-score and p_value_Z-test, A2402:B2402 and T2402 in each sheet. | supports | The BNA5 deletion (YLR231C) has an estimated whole-cell free tryptophan concentration of 0.06250 mM. The reported Z score is 4.711 and the adjusted P value is 0.0003841. The BNA1 deletion (YJR025C) has an estimated whole-cell free tryptophan concentration of 0.04128 mM. The reported Z score is 0.462 and the adjusted P value is 0.9984. |
| kyn-kynurenine | PMID:28939805; Methods, Extraction of KYN and KA and LC/MS quantification of KYN and KA. Table 1. / Figure 2B–C, printed relative values in the legend and bna2Δ bars in the image. | supports | The study measured intracellular kynurenine and kynurenic acid in BY4741 and mutants in synthetic complete medium at 9 hours. Figure 2B–C used a different LC/MS platform from Figure S3. The two series should be read separately. In bna2Δ the relative kynurenine signal was 0.1 and kynurenic acid was 0.04, each relative to a wild-type value of 1. The figure reports n = 3. Neither panel measures the immediate formylated product of Bna2. |
| kyn-bna4-kynurenine | DOI:10.1038/s41598-017-12392-6; Supplementary PDF p. 4, Figure S3, bna4Δ and wild-type bars, separate axes for kynurenine and kynurenic acid. | supports | In bna4Δ the kynurenine bar lies between 7 and 8 and the kynurenic acid bar between 4 and 5 on scales with wild type at 1. These are visual intervals. Increased pools do not locate the block within the cell. |
| kyn-kynurenine-regulators | DOI:10.1016/j.jbc.2022.102410; Page 6, Figure 3A, tryptophan relative to wild type. / Page 6, Figure 3B, kynurenine relative to wild type. | supports | The whole-cell tryptophan signal is higher in rpd3Δ and lower in both hst1Δ and the double deletion. The double deletion lacks HST1 and RPD3. Several pathway genes respond, so the pool change cannot be assigned to one reaction. The whole-cell kynurenine signal is lower in each single deletion and above the wild-type level in the double deletion. The double deletion lacks HST1 and RPD3. Several pathway genes respond, so the pool change cannot be assigned to one reaction. |
| kyn-hydroxy-pools | DOI:10.1016/j.jbc.2022.102410; Page 6, Figure 3C, 3-hydroxykynurenine relative to wild type. / Page 6, Figure 3D, 3-hydroxyanthranilate relative to wild type. | supports | The whole-cell 3-hydroxykynurenine signal is lower in rpd3Δ and higher in both hst1Δ and the double deletion. The double deletion lacks HST1 and RPD3. Several pathway genes respond, so the pool change cannot be assigned to one reaction. The whole-cell 3-hydroxyanthranilate signal is lower in rpd3Δ and higher in both hst1Δ and the double deletion. The double deletion lacks HST1 and RPD3. Several pathway genes respond, so the pool change cannot be assigned to one reaction. |
| kyn-pool-context | PMID:36007612; Experimental procedures, MS analysis of metabolite levels. Figure 3A–D legend. | supports | The metabolite analysis used cell extracts from late log phase in synthetic complete medium. The authors normalized each metabolite to wild type and report three technical replicates. The measurements are relative abundances, without compartment separation or a tracer. |
| kyn-bna7 | UniProtKB:Q04066; #/comments/0/texts/0, value and evidences/0–1. | supports | The FUNCTION comment assigns N-formyl-L-kynurenine hydrolysis to Bna7. It cites both HAMAP rule MF_03014 (ECO:0000255) and PMID 18205391 (ECO:0000269). The annotated function and the primary citation share evidence. |
| kyn-bna3 | UniProtKB:P47039; #/genes/0, #/proteinDescription/recommendedName, #/comments/0/texts/0 and #/comments/1/reaction. | supports | The S288C entry for BNA3 (YJL060W) describes a probable aminotransferase. The function is inferred by similarity. Its RHEA:65560 annotation concerns kynurenine transamination. It gives no support for assigning the formamidase step to Bna3. |
| kyn-iron | UniProtKB:P47096; #/comments/2/cofactors/0, #/features/2, /3 and /5 and #/sequence/value at positions 49, 55 and 97. | supports | The entry specifies Fe(II) and assigns iron binding to His49, Glu55 and His97. Those fields give no item-specific evidence code. The ligand sites alone do not identify the metal bound in living yeast. |
| kyn-heme | UniProtKB:P47125; #/comments/3/cofactors/0, #/features/1 and #/sequence/value at position 331. | supports | Both the heme assignment and the proposed proximal ligand His331 carry ECO:0000250. These are similarity annotations, without a yeast heme occupancy measurement. |
| kyn-plp | UniProtKB:Q05979; #/comments/3/cofactors/0 and #/features/1 through /9. | supports | The PLP assignment and nine binding annotations derive from the same HAMAP rule MF_03017 with ECO:0000255. They do not represent independent site measurements. |
| kyn-bna1-gene | Entrez:853482; Entrezgene 1, Gene-track_geneid, Gene-ref_locus and locus-tag, Gene-ref_db SGD, BioSource_org taxon and Gene-commentary_accession and version for transcript and protein. | supports | NCBI Gene 853482 assigns BNA1 (YJR025C, SGD:S000003786) to S288C, taxon 559292. The record links transcript NM_001181683.1 and protein NP_012559.1. |
| kyn-bna2-gene | Entrez:853541; Entrezgene 1, Gene-track_geneid, Gene-ref_locus and locus-tag, Gene-ref_db SGD, BioSource_org taxon and Gene-commentary_accession and version for transcript and protein. | supports | NCBI Gene 853541 assigns BNA2 (YJR078W, SGD:S000003839) to S288C, taxon 559292. The record links transcript NM_001181736.3 and protein NP_012612.3. |
| kyn-bna4-gene | Entrez:852179; Entrezgene 1, Gene-track_geneid, Gene-ref_locus and locus-tag, Gene-ref_db SGD, BioSource_org taxon and Gene-commentary_accession and version for transcript and protein. | supports | NCBI Gene 852179 assigns BNA4 (YBL098W, SGD:S000000194) to S288C, taxon 559292. The record links transcript NM_001178338.1 and protein NP_009454.1. |
| kyn-bna5-gene | Entrez:850933; Entrezgene 1, Gene-track_geneid, Gene-ref_locus and locus-tag, Gene-ref_db SGD, BioSource_org taxon and Gene-commentary_accession and version for transcript and protein. | supports | NCBI Gene 850933 assigns BNA5 (YLR231C, SGD:S000004221) to S288C, taxon 559292. The record links transcript NM_001182118.1 and protein NP_013332.1. |
| kyn-bna1 | UniProtKB:P47096; #/organism/taxonId, /genes/0, /sequence/length and /uniProtKBCrossReferences/22 (SGD) and /19 (GeneID). / #/uniProtKBCrossReferences/5, /19 and /22. | supports | The reviewed S288C entry for BNA1 (YJR025C) identifies P47096, SGD:S000003786 and Entrez:853482 for the same locus. The reference protein contains 177 residues. The RefSeq pair for P47096 is NP_012559.1 and NM_001181683.1. Its GeneID and SGD links specify Entrez:853482 and SGD:S000003786. |
| kyn-bna2 | UniProtKB:P47125; #/organism/taxonId, /genes/0, /sequence/length and /uniProtKBCrossReferences/18 (SGD) and /15 (GeneID). / #/uniProtKBCrossReferences/4, /15 and /18. | supports | The reviewed S288C entry for BNA2 (YJR078W) identifies P47125, SGD:S000003839 and Entrez:853541 for the same locus. The reference protein contains 453 residues. The RefSeq pair for P47125 is NP_012612.3 and NM_001181736.3. Its GeneID and SGD links specify Entrez:853541 and SGD:S000003839. |
| kyn-bna4 | UniProtKB:P38169; #/organism/taxonId, /genes/0, /sequence/length and /uniProtKBCrossReferences/28 (SGD) and /25 (GeneID). / #/uniProtKBCrossReferences/5, /25 and /28. | supports | The reviewed S288C entry for BNA4 (YBL098W) identifies P38169, SGD:S000000194 and Entrez:852179 for the same locus. The reference protein contains 460 residues. The RefSeq pair for P38169 is NP_009454.1 and NM_001178338.1. Its GeneID and SGD links specify Entrez:852179 and SGD:S000000194. |
| kyn-bna5 | UniProtKB:Q05979; #/organism/taxonId, /genes/0, /sequence/length and /uniProtKBCrossReferences/18 (SGD) and /15 (GeneID). / #/uniProtKBCrossReferences/3, /15 and /18. | supports | The reviewed S288C entry for BNA5 (YLR231C) identifies Q05979, SGD:S000004221 and Entrez:850933 for the same locus. The reference protein contains 453 residues. The RefSeq pair for Q05979 is NP_013332.1 and NM_001182118.1. Its GeneID and SGD links specify Entrez:850933 and SGD:S000004221. |
| kyn-rpd3 | UniProtKB:P32561; #/organism/taxonId, /genes/0, /sequence/length and /uniProtKBCrossReferences/80 (SGD) and /77 (GeneID). | supports | The reviewed S288C entry for RPD3 (YNL330C) identifies P32561, SGD:S000005274 and Entrez:855386 for the same locus. The reference protein contains 433 residues. |
| kyn-mac1 | UniProtKB:P35192; #/organism/taxonId, /genes/0, /sequence/length and /uniProtKBCrossReferences/20 (SGD) and /17 (GeneID). | supports | The reviewed S288C entry for MAC1 (YMR021C) identifies P35192, SGD:S000004623 and Entrez:855035 for the same locus. The reference protein contains 417 residues. |
| kyn-hst1 | UniProtKB:P53685; #/results/0/organism/taxonId, /results/0/genes/0, /results/0/sequence/length and /results/0/uniProtKBCrossReferences/22 (SGD) and /19 (GeneID). | supports | The reviewed S288C entry for HST1 (YOL068C) identifies P53685, SGD:S000005429 and Entrez:854086 for the same locus. The reference protein contains 503 residues. |
| kyn-qpcr-design | PMID:36007612; Experimental procedures, Yeast strains, growth media, and plasmids and qPCR analysis of gene expression levels. Figure 4A legend. | supports | The parental strain was BY4742. The qPCR comparison used early log phase in synthetic defined medium and TAF10 normalization. The bars show technical triplicates in an experiment representative of three independent experiments. |
| kyn-qpcr-1 | PMID:36007612; Results discussing Figure 4A, paragraph on BNA expression, and Figure 4A legend. | supports | The authors report lower expression of BNA1 after RPD3 deletion. The double deletion generally resembled hst1Δ. The authors explicitly exclude BNA3 and BNA7 from this comparison. The authors report higher expression of BNA1 after HST1 deletion. The double deletion generally resembled hst1Δ. The authors explicitly exclude BNA3 and BNA7 from this comparison. |
| kyn-qpcr-2 | PMID:36007612; Results discussing Figure 4A, paragraph on BNA expression, and Figure 4A legend. | supports | The authors report lower expression of BNA2 after RPD3 deletion. The double deletion generally resembled hst1Δ. The authors explicitly exclude BNA3 and BNA7 from this comparison. The authors report higher expression of BNA2 after HST1 deletion. The double deletion generally resembled hst1Δ. The authors explicitly exclude BNA3 and BNA7 from this comparison. |
| kyn-qpcr-4 | PMID:36007612; Results discussing Figure 4A, paragraph on BNA expression, and Figure 4A legend. | supports | The authors report lower expression of BNA4 after RPD3 deletion. The double deletion generally resembled hst1Δ. The authors explicitly exclude BNA3 and BNA7 from this comparison. The authors report higher expression of BNA4 after HST1 deletion. The double deletion generally resembled hst1Δ. The authors explicitly exclude BNA3 and BNA7 from this comparison. |
| kyn-qpcr-5 | PMID:36007612; Results discussing Figure 4A, paragraph on BNA expression, and Figure 4A legend. | supports | The authors report lower expression of BNA5 after RPD3 deletion. The double deletion generally resembled hst1Δ. The authors explicitly exclude BNA3 and BNA7 from this comparison. The authors report higher expression of BNA5 after HST1 deletion. The double deletion generally resembled hst1Δ. The authors explicitly exclude BNA3 and BNA7 from this comparison. |
| kyn-bars-1-2 | DOI:10.1016/j.jbc.2022.102410; Page 7, Figure 4A, BNA1 group and four genotype labels. / Page 7, Figure 4A, BNA2 group and four genotype labels. | supports | The rpd3Δ bar is below the wild-type bar. For BNA1, the hst1Δ and hst1Δ rpd3Δ bars exceed the wild-type level. The vertical axis reports relative transcript abundance. The wild-type and rpd3Δ bars are both close to the axis. The reported decrease is taken from the text. For BNA2, the hst1Δ and hst1Δ rpd3Δ bars exceed the wild-type level. The vertical axis reports relative transcript abundance. |
| kyn-bars-4-5 | DOI:10.1016/j.jbc.2022.102410; Page 7, Figure 4A, BNA4 group and four genotype labels. / Page 7, Figure 4A, BNA5 group and four genotype labels. | supports | The rpd3Δ bar is below the wild-type bar. For BNA4, the hst1Δ and hst1Δ rpd3Δ bars exceed the wild-type level. The vertical axis reports relative transcript abundance. The rpd3Δ bar is below the wild-type bar. For BNA5, the hst1Δ and hst1Δ rpd3Δ bars exceed the wild-type level. The vertical axis reports relative transcript abundance. |
| kyn-rna-seq | DOI:10.1074/jbc.RA118.006987; Printed pp. 5572–5573, Yeast strains, growth media, and plasmids and Gene expression profile analysis. Figure 3A legend on p. 5566. | supports | The expression study compared BY4742 and deletion strains by RNA sequencing in early log phase in synthetic defined medium. It used biological triplicates and limma-voom. Figure 3A summarizes genes up or down relative to wild type. |
| kyn-rna-1-2 | DOI:10.1074/jbc.RA118.006987; Printed p. 5567, Results discussing Figure 3A, list of BNA genes, and Figure 3B validation. See also p. 5566 legend. | supports | The authors explicitly include BNA1 among the genes with higher transcript levels in both mac1Δ and hst1Δ cells than in wild type. They report agreement with the qPCR expression pattern. This observation is about RNA abundance. The authors explicitly include BNA2 among the genes with higher transcript levels in both mac1Δ and hst1Δ cells than in wild type. They report agreement with the qPCR expression pattern. This observation is about RNA abundance. |
| kyn-rna-4-5 | DOI:10.1074/jbc.RA118.006987; Printed p. 5567, Results discussing Figure 3A, list of BNA genes, and Figure 3B validation. See also p. 5566 legend. | supports | The authors explicitly include BNA4 among the genes with higher transcript levels in both mac1Δ and hst1Δ cells than in wild type. They report agreement with the qPCR expression pattern. This observation is about RNA abundance. The authors explicitly include BNA5 among the genes with higher transcript levels in both mac1Δ and hst1Δ cells than in wild type. They report agreement with the qPCR expression pattern. This observation is about RNA abundance. |
| kyn-rna-index | PMID:30760525; Europe PMC MED /resultList/result/0/abstractText, mutant comparisons and BNA2 ChIP. | supports | The abstract reports derepression of BNA genes in cells lacking either Hst1 or Mac1. It describes ChIP at BNA2, without specifying individual promoter regions. |
| kyn-chip-2019 | DOI:10.1074/jbc.RA118.006987; Printed pp. 5572–5574, yeast strains and ChIP assay. Page 5568, Figure 4A–C legend. | supports | The authors used genomic HA tags on Hst1 and Mac1 in BY4742 derivatives. The Mac1 ChIP used overexpression. Cells were in early log phase in synthetic defined medium. They compared five regions of the BNA2 promoter and normalized relative IP to TAF10. |
| kyn-mac1-chip | DOI:10.1074/jbc.RA118.006987; Printed pp. 5567–5568, Results and Figure 4A, C and D legend. / Printed pp. 5567–5568, Results and Figure 4A–B legend. | supports | Overexpressed HA-tagged Mac1 showed significant enrichment near BNA2 fragment e. The signal was lost in hst1Δ without a significant change in Mac1 protein abundance. Sensitivity at other regions was uncertain. The authors report Hst1 enrichment at all five BNA2 fragments, strongest near fragment e. MAC1 deletion did not significantly change Hst1 binding or Hst1 protein levels in this experiment. |
| kyn-chip-2022 | PMID:36007612; Experimental procedures, Yeast strains, growth media, and plasmids and ChIP assay. Figure 5A–D legend. | supports | The BNA2 ChIP comparisons used genetically HA-tagged Hst1 or Rpd3 in early log phase in synthetic defined medium. The authors report TAF10 normalization and technical triplicates in an experiment representative of three independent experiments. |
| kyn-rpd3-chip | DOI:10.1016/j.jbc.2022.102410; Page 8, Figure 5A and C, Rpd3-HA lanes, promoter diagram and regions 1–5. / Page 8, Figure 5A and D, Hst1-HA lanes, promoter diagram and regions 1–5. | supports | Rpd3 enrichment peaks at region 2 in wild type and region 5 in hst1Δ. The signal at region 3 decreases in hst1Δ. Total tagged Rpd3 appears slightly higher in hst1Δ. Hst1 enrichment in wild type peaks at region 5 near the transcription start. The rpd3Δ series is lower across the promoter. The Hst1-HA protein signal also decreases slightly in rpd3Δ. |
| kyn-chip-seq | PMID:23710766; Results, opening paragraph on ChIP-seq. Materials and methods, strain background and Myc tagging. / Results, Sirtuin binding at the silent mating-type loci and the rDNA tandem array, paragraph discussing Figure 1c. | supports | The yeast study used the GRF167/JB740 background except for a separate rap1-17 series. It describes C-terminal 13×Myc on Hst1, with input controls for ChIP-seq in exponentially growing cells in YPD. At BNA2 the authors report a strong Sum1 promoter peak. Hst1 enrichment extended one or two nucleosomes to either side. They did not detect a Sir2 signal there. |
| kyn-ageing | PMID:30274593; Results, Importance of H3K4me3 in NAD+ biosynthesis gene expression, RNA-seq comparison in Figure 3B. | supports | In a separate ageing study, BNA2 RNA increased with age. Loss of Spp1 impaired this induction. BNA7 showed neither change. This comparison concerns chromatin state and age, without an HST1 deletion. In a separate ageing study, BNA4 RNA increased with age. Loss of Spp1 impaired this induction. BNA7 showed neither change. This comparison concerns chromatin state and age, without an HST1 deletion. |
| kyn-northern | PMID:30274593; Results, Importance of H3K4me3 in NAD+ biosynthesis gene expression, discussion of Figure 3C–D and supplements 1–2. Methods, northern analysis. | supports | In log-phase BY4741 derivatives, spp1Δ reduced induced BNA1 RNA in the northern blot comparison. Lower expression was evident with and without nicotinamide. BNA7 was unresponsive to nicotinamide. This comparison cannot establish Hst1 specificity. In log-phase BY4741 derivatives, spp1Δ reduced induced BNA4 RNA in the northern blot comparison. The deficit was specific to induction. BNA7 was unresponsive to nicotinamide. This comparison cannot establish Hst1 specificity. |
| kyn-ageing-bna5 | PMID:30274593; Results, Importance of H3K4me3 in NAD+ biosynthesis gene expression, RNA-seq comparison in Figure 3B. / Results, Importance of H3K4me3 in NAD+ biosynthesis gene expression, discussion of Figure 3C–D and supplements 1–2. Methods, northern analysis. | supports | In a separate ageing study, BNA5 RNA increased with age. Loss of Spp1 impaired this induction. BNA7 showed neither change. This comparison concerns chromatin state and age, without an HST1 deletion. In log-phase BY4741 derivatives, spp1Δ reduced induced BNA5 RNA in the northern blot comparison. Lower expression was evident with and without nicotinamide. BNA7 was unresponsive to nicotinamide. This comparison cannot establish Hst1 specificity. |
| kyn-protein-design | PMID:36007612; Experimental procedures, Protein extraction and Western blot analysis. Figure 4B legend and Results discussing the three proteins. | supports | The authors compared HA-tagged Bna1, Bna2 and Bna5 by immunoblot in early log phase in synthetic complete medium. They report decreases in rpd3Δ and increases in hst1Δ and the double mutant. The transcript experiment used different medium. |
| kyn-bna1-bna2-blots | DOI:10.1016/j.jbc.2022.102410; Page 7, Figure 4B, Bna1 panel, genotype and no-tag lanes and PGK control. / Page 7, Figure 4B, Bna2 panel, genotype and no-tag lanes and PGK control. | supports | The HA signal for Bna1 is weaker in rpd3Δ than wild type and stronger in hst1Δ and hst1Δ rpd3Δ. The panel includes an untagged control and a PGK loading control. These lanes do not measure catalytic activity. The HA signal for Bna2 is weaker in rpd3Δ than wild type and stronger in hst1Δ and hst1Δ rpd3Δ. The panel includes an untagged control and a PGK loading control. These lanes do not measure catalytic activity. |
| kyn-bna5-blot | DOI:10.1016/j.jbc.2022.102410; Page 7, Figure 4B, Bna5 panel, genotype and no-tag lanes and PGK control. | supports | The HA signal for Bna5 is weaker in rpd3Δ than wild type and stronger in hst1Δ and hst1Δ rpd3Δ. The panel includes an untagged control and a PGK loading control. These lanes do not measure catalytic activity. |
| kyn-gfp-design | PMID:14562095; Page 690, Methods, Construction of GFP-tagged yeast strains and Microscopic imaging of GFP-tagged strains. | supports | Huh et al. used chromosomal C-terminal GFP fusions in the haploid ATCC 201388 parent. Fluorescence microscopy classified reporter localization. |
| kyn-gfp-bna1 | SGD:S000003786; Yeast GFP ORF page for YJR025C, heading and localization icons o4050I0, o4050I1, o4050F0, o4050F1. | supports | The two sets of icons for BNA1 (YJR025C) both list cytoplasm and nucleus. The page attributes localization to Huh et al. |
| kyn-gfp-bna5 | SGD:S000004221; Yeast GFP ORF page for YLR231C, heading and localization icons o1981I0, o1981I1, o1981F0, o1981F1. | supports | The two sets of icons for BNA5 (YLR231C) both list cytoplasm and nucleus. The page attributes localization to Huh et al. |
| kyn-gfp-bna4 | SGD:S000000194; Yeast GFP ORF page for YBL098W, heading and localization icons o1925I0, o1925F0. | supports | The two sets of icons for BNA4 (YBL098W) both list mitochondrion. The page attributes localization to Huh et al. |
| kyn-assembly-definition | GO:0097268; QuickGO results[0], id, name, aspect and definition.text. | supports | GO:0097268 denotes a cytoophidium, a filamentous assembly of metabolic enzymes without a bounding membrane. This is a cellular component. |
| kyn-assembly | PMID:39836171; Methods, Yeast strains and plasmids. Figure 5E legend, control and mutant reporters. / Results, Glt1 cytoophidium disruption alleviates non-quiescence and restores NAD synthesis, text discussing Figure 5E and G–K. | supports | The authors identify BY4741 as the S288c-derived background. The control included Bna5-mTagBFP, Glt1-mCherry and Ura7-mGFP. They distinguish the one-day diauxic phase from the five-day stationary phase. The authors report Bna5 structures in the tagged control at five days and describe adjacency to other fluorescent assemblies. The fraction of positive cells changed in the mutant comparisons. The imaging does not measure kynureninase activity. |
| kyn-assembly-limit | PMID:39836171; Discussion, Metabolic cell biology, first paragraph. | supports | The authors describe a negative correlation of Bna5 assemblies with NAD levels. Their proposal that assembly affects Bna5 activity is a mechanistic interpretation. |
| kyn-assembly-code | UniProtKB:Q05979; #/uniProtKBCrossReferences/34, properties and evidences. | supports | The SGD direct assay annotation to GO:0097268 in Q05979 cites PMID 39836171 and carries ECO:0000314. This is the same study as the imaging result. |
| kyn-microscopy-model | gomodel:YeastPathways_PWY-5651; YeastPathways_PWY-5651.json, facts 32 and 44 (zero-based) and their endpoint types. | supports | The source places the Bna4 activity in cytosol. The graph retains the independently supported outer membrane localization of its protein. The Bna7 part-of statement lacks a linked evidence individual. The model also includes a separate historical activity attributed to Bna3. |
| kyn-bna5-index | PMID:12062417; Europe PMC core JSON, #/resultList/result/0/abstractText, BNA5 and BNA6. | supports | The abstract assigns kynureninase to YLR231C. The substrate form and extract comparison are documented in the separately identified article. |
| kyn-ion-assignment | https://pmc-oa-opendata.s3.amazonaws.com/PMC9513677.1/MSB-18-e11186-s005.xlsx; Dataset EV4, ions A140:I140 and annotation A175:J175. Match ionIdx 139 to intensities row 140. | supports | The top assignment for m/z 223.07222 is 3-hydroxy-L-kynurenine. The annotation sheet also lists 5-hydroxykynurenine. The ion signal does not distinguish those positional isomers or establish stereochemistry. |
| kyn-injections | https://pmc-oa-opendata.s3.amazonaws.com/PMC9513677.1/MSB-18-e11186-s005.xlsx; Dataset EV4, injections rows 687–688, 851–852, 968–969, 1595–1596, 1784–1785 and 1942–1943. Match dsIdx to intensities ZM:ZN, AFU:AFV, AKH:AKI, BIK:BIL, BPR:BPS and BVT:BVU, rows 1 and 140. | supports | The glucose and oleate BNA4 deletion entries each represent three sample names, each with two injections. The twelve raw signal columns are not twelve independent cultures. |
| kyn-kynurenine-image | https://pmc-oa-opendata.s3.amazonaws.com/PMC5610271.1/41598_2017_12392_Fig2_HTML.jpg; Figure 2, panels B and C, wild type and bna2Δ. | supports | Both bna2Δ bars lie well below wild type. The exact relative values are reported in the Figure 2 legend. This image and the cited article are one experiment. |

## Limits And Additional Notes

- The Bna2 and Bna7 primary abstracts leave preparation details open. Bna3 transamination is a similarity annotation. The obsolete Bna3 formamidase step is excluded.
- The Bna5 extract comparison used a racemic substrate. The separate L-substrate fraction was not sequence-identified. PLP supplementation and the tagged Bna5 assemblies do not establish native cofactor occupancy or control of reaction rate.
- The Bna4 paper and sequence evidence disagree at the truncation boundary. The supplement and deposited sequences support retention of Ala394 in the design. The coordinates stop earlier. The exact terminal residue and tag of the activity preparation remain unverified.
- The Bna4 signal in the deletion metabolome is compatible with two positional isomers. The reporter and proteomics studies do not establish the route between organelles or the location of catalysis.
- Measurements of RNA, epitope-tagged proteins and metabolite pools differ in medium and growth stage. Mac1 was overexpressed for ChIP. Chromatin enrichment at BNA2 does not establish direct binding at other genes.
- The 2019 promoter comparisons use the text and legends of selected article pages. The Bna5 assembly comparison uses the authors’ description of the images. Article, figure, supplement and database records that refer to one assay count as one experiment.
- The W303-derived extract and the S288C fraction answer different questions about Bna5. The separate transcript and tagged-protein measurements do not establish Bna4 orientation or the metal bound by native Bna1.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T142727Z-yeast-kynurenine-regulation-and-localization
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of L-tryptophan degradation to 2-amino-3-carboxymuconate
  semialdehyde
started_at: '2026-12-20T14:27:24.464482Z'
finished_at: '2026-12-20T14:27:27.728749Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same agent curated and reassessed the complete target; no independent
    or human approval.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Budding yeast Bna2, Bna7, Bna4, Bna5 and Bna1 connect tryptophan to the ring-opened
  semialdehyde. The graph distinguishes changes in four transcripts from changes in
  three tagged enzymes. Both the Bna1 metal assignment and the Bna4 membrane orientation
  remain open.
source:
  git_revision: 1c3acf1ff5986cb256ab0688b427ebef99a26d6b
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 5b850887f510b2c7d25b1eec8f76ce7f09d804a0a34dad148858ad9ac1e99f81
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: ecb3a645a0deed17465f77ef80d568510b23b8f5fda089a4cff9dfa61ebfe166
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 673a3c97411a3ae97722a66260d43cab46b23f4fb1cdaaa38501d43007ea2627
    role: context
  - path: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
    sha256: 56b7a6d48b941b44a0fc7a5b66be43f5f2680341cad37eb8054c1c5081fb99a9
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-expression-and-mitochondrial-localization-1220-application.json
    sha256: 3457769b95c8f7dad3140e877bae65b77ea980857ff9d762d7d716183a4f306c
    role: context
  - path: reviews/structured/20261215T214147Z-kynurenine-bna5-s288c-activity-fraction/review.yaml
    sha256: ba5efd4385c271d7bfab80c21f66552a791cd4f93c167375a0a4984165d20358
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
- target_id: gomodel:YeastPathways_PWY-5651
  path: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
  label: L-tryptophan degradation to 2-amino-3-carboxymuconate semialdehyde
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY-5651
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
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-expression-and-mitochondrial-localization-1220/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-expression-and-mitochondrial-localization-1220/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 8208.11s (2:16:48)
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-20T14:27:27.728749Z'
  support: supports
  snapshot_sha256: 56b7a6d48b941b44a0fc7a5b66be43f5f2680341cad37eb8054c1c5081fb99a9
  summary: The record has 81 top-level edges and 57 references. Two studies report
    higher BNA1, BNA2, BNA4 and BNA5 RNA after loss of Hst1. Mac1 loss also increased
    these transcripts, whereas Rpd3 loss decreased them. The BNA2 promoter comparisons
    support chromatin association. A distinct deletion screen found more free tryptophan
    after loss of Bna4, Bna5 or Bna7. This does not specify flux or the location of
    the affected reaction.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T214147Z-kynurenine-bna5-s288c-activity-fraction/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-20T14:27:27.728749Z'
  support: context_only
  snapshot_sha256: ba5efd4385c271d7bfab80c21f66552a791cd4f93c167375a0a4984165d20358
  summary: The Bna5 substrate finding stays resolved for the original extract evidence.
    Keep the two minor findings open. The additional data distinguish the Bna1 sequence
    and metal questions and broaden Bna4 localization without establishing transport.
    The four cytosolic reaction placements, two proposed material transfers and three
    cofactor assignments are predictions. The Bna5 substrate finding remains resolved
    within the separate limits of the W303-derived extract and S288C fraction.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY-5651
  locator: .temp/causal-graphs-2026-12-10/yeast-expression-and-mitochondrial-localization-1220/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/yeast-expression-and-mitochondrial-localization-1220/final-output-checks.json
  accessed_at: '2026-12-20T14:27:27.728749Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. The source mappings are unchanged. The primary and auxiliary source files
    are distinguished by their checksums.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/yeast-expression-and-mitochondrial-localization-1220-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-20T14:27:27.728749Z'
  support: supports
  snapshot_sha256: 3457769b95c8f7dad3140e877bae65b77ea980857ff9d762d7d716183a4f306c
  summary: Two studies report higher BNA1, BNA2, BNA4 and BNA5 RNA after loss of Hst1.
    Mac1 loss also increased these transcripts, whereas Rpd3 loss decreased them.
    The BNA2 promoter comparisons support chromatin association. A distinct deletion
    screen found more free tryptophan after loss of Bna4, Bna5 or Bna7. This does
    not specify flux or the location of the affected reaction.
- evidence_id: bna1-extract
  kind: primary_source
  reference: PMID:9539135
  locator: Original pp. 127–129, §§2.1–2.2/2.4, Fig. 3A–C and Results.
  support: supports
  snapshot_sha256: f162623d50733de1862bb5914632585ce6a8431724d501a62311632537aa9f5f
  summary: Desalted W303-derived yeast extracts converted 3-hydroxyanthranilate to
    the A360 semialdehyde product. WT, deletion, centromeric rescue and multicopy
    rescue gave 0.21, 0.0, 0.62 and 4.93 mmol/min/mg protein as printed in both the
    table and legend; the independent determinations numbered 2, 2, 3 and 3. Apparent
    extract Km values were 19.2 and 15.9 µM for WT and centromeric rescue. The Fig.
    3C plot and legend disagree on the rescued segregant number.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: cosmid-sequencing
  kind: primary_source
  reference: PMID:8619316
  locator: Zagulski et al., pp. 1179–1181, pEJ103 in Methods and Fig. 1.
  support: supports
  snapshot_sha256: 050784ce638dbc2e97dcc1b422e6fd49e479a5abe6c2b2f6c5e486c71f659b33
  summary: The authors sequenced the genomic cosmid pEJ103 from an αS288C yeast library.
    The pEJ103 fragment used for the 1998 complementation has an identifiable donor.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: cosmid-record
  kind: primary_source
  reference: GenBank:X87297.1 / CAA60720.1
  locator: Original GenBank CDS J1550, complement(1214..1747), protein CAA60720.1.
  support: supports
  snapshot_sha256: 0fbc1b9f62c8967ce29b398f26af97533fbb79a82a1666b72f0a4ee557518288
  summary: The translated 177-residue ORF matches the complete current P47096 sequence,
    including Gly47. This identifies the source cosmid. The finished plasmids and
    endogenous W303 allele were not resequenced in the assay.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: bna1-crystal
  kind: primary_source
  reference: PMID:16522801, 1ZVF
  locator: wwPDB PDBx/mmCIF 1ZVF release 1.4, _struct_ref_seq_dif, _entity_src_gen
    and _atom_site. Published Fig. 1, Fig. 3, Table 1 and metal identification.
  support: supports
  snapshot_sha256: 76efd9ab122c9d0175d536b6cf12d0d7f20c2449d32203b4aab7c81a6a318c5b
  summary: Both chains contain Asp at author position 47, corresponding to Gly47 in
    P47096. The 2.4 Å structure has two nickel ions per chain. Atomic absorption detected
    only Ni among six elements tested. The 2.2 molar Ni/protein ratio follows nickel-affinity
    purification. The yeast genomic donor strain is unspecified.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: native-kmo
  kind: primary_source
  reference: PMID:7009578
  locator: Original print p. 1327 assay method, p. 1330 Results and p. 1331 Fig. 5
    center panel, S288c open triangles.
  support: supports
  snapshot_sha256: 1a7a61b043124e66226b4c2a7c2716edd0876127352abb1b13b3a737c2369af3
  summary: S288c mitochondrial preparations yielded temperature-dependent L-kynurenine
    hydroxylase activity (12–40 °C in Figure 5, reported activation energy 12.2 kcal).
    Assays associated activity with a native organelle preparation. Gene dependence,
    substrate-side access and flux through a Bna4-containing complex were untested.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fraction-markers
  kind: primary_source
  reference: PMID:16453466
  locator: Riezman et al., pp. 1106–1107 Fig. 1 and Table I, p. 1110 strain D273-10B,
    Figs. 5–7 separate sidedness probes.
  support: supports
  snapshot_sha256: 3a79e166be55294fd307f979239f8ff75b32dee366389a09ae35a74e681fed20
  summary: The relative specific activities for kynurenine hydroxylase were 1.0 (mitochondria),
    0.43 (inner membrane), 5.6 (outer membrane) and 0.06 (rough microsomes). The inner-membrane
    complex III subunit and 29-kDa outer-membrane marker separated as expected. Protease
    and antibody orientation controls addressed other proteins.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: outer-proteomics
  kind: primary_source
  reference: PMID:16407407
  locator: Zahedi et al., sample isolation and Table 1 BNA4/YBL098w row, including
    MSF and BAC/SDS-PAGE columns.
  support: supports
  snapshot_sha256: 9f95c92d20a6e1c4558082c208b8a18e6a3e7358527407fdf8cc09414d56f961
  summary: Independent peptides from purified YPH499 outer-membrane vesicles identified
    Bna4 at 33% sequence coverage. The BAC/SDS-PAGE column is marked and the separate
    mitochondrial surface fraction column is blank.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: accessibility-data
  kind: primary_source
  reference: PMID:28658629 Table S2
  locator: Original mmc3.xlsx, Table S2G row 56, N56:W56, and S2I.
  support: supports
  snapshot_sha256: 1792892f06a12d4e1c80644720d8f6fd9ec0c87be044224a914186946cdc60b5
  summary: The three mean treated/control abundance ratios at the gel slice of maximal
    untreated Bna4 signal were 0.555, 0.437 and 0.518 (SEM 0.032, 0.016 and 0.033;
    n=3 for each). This is cluster 4, outside the three compartment signatures. No
    Bna4 row was found in the original S2I peptide table.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: accessibility-method
  kind: primary_source
  reference: PMID:28658629 supplementary procedures
  locator: Figure S6A with its gel-slice selection and Protease accessibility assay,
    supplement PDF pp. 15, 25–26; main Figure 5A–C.
  support: supports
  snapshot_sha256: df6965a750e713388342d3af9b948647ad22b6f56b9e39c4fd3b8746dd1ad7e3
  summary: Untagged proteins in gradient-purified mitochondria were compared by SILAC
    in three independent replicates. Before trypsin/proteinase K the preparations
    were intact (S1), treated with digitonin (S2) or lysed with Triton X-100 (S3);
    M was the untreated comparator. Tom20/Tom22, Pam18/Mic12 and Mdm38/Tim44 calibrate
    the signature interpretations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: bna5-extract
  kind: primary_source
  reference: DOI:10.1016/S0014-5793(02)02585-1
  locator: Original printed pp. 97–101, §2, Table 1, Table 2 and §3.5; previous resolved
    occurrence.
  support: supports
  snapshot_sha256: affce6b53ab715e8441067368bc743e97de3f11fcc86c6977787cba875ad75d0
  summary: The existing W303 deletion/rescue evidence on edge-037 remains source-bound
    and restricted to DL-3-hydroxykynurenine in extracts; L-specific purified turnover
    and PLP dependence were not measured.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: s288c-bna5-preparation
  kind: primary_source
  reference: PMID:4266242
  locator: p. 1128, Materials and Methods, strain and kinetic preparation.
  support: supports
  snapshot_sha256: 27364deb9c42064eefe4d060927e94646408ae2c82a0e67ecbdab40d667975c7
  summary: The authors specify wild-type S288C and chromatographic fractionation of
    native extracts.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: s288c-bna5-enrichment
  kind: primary_source
  reference: PMID:4266242
  locator: p. 1130, Fig. 2 and Table 2, peak fraction 145.
  support: supports
  snapshot_sha256: 9fc089ab5372dd439ee2b00dd26d402a05ea5e2a2525ce2d43f622512240beb0
  summary: Wild-type S288C DEAE peak fraction 145 was enriched 76.3-fold. Apparent
    Km was 6.7 µM with L-3-hydroxykynurenine and 540 µM with L-kynurenine. The preparation
    was not sequence-identified.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: s288c-bna5-kinetics-plp
  kind: primary_source
  reference: PMID:4266242
  locator: p. 1131, Fig. 3A–B, Fig. 4 and Results.
  support: supports
  snapshot_sha256: a71f69c2e75e90556876593f889a029423decf3a1de3301394ecb1992de71c85
  summary: The S288C peak fraction converted L-3-hydroxykynurenine to 3-hydroxyanthranilate,
    monitored by increasing fluorescence. Separate assays followed anthranilate formation
    from L-kynurenine. The S288C fraction had initial activity without added pyridoxal
    phosphate. The rate then declined. With supplementation, product formation from
    L-3-hydroxykynurenine remained linear for 5–10 min and from L-kynurenine for over
    40 min. Neither cofactor occupancy nor a PLP Km was measured.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: kyn-atlas-design
  kind: primary_source
  reference: DOI:10.1093/nar/gkt933
  locator: Advance Access p. 1, abstract and Introduction, right column.
  snapshot_sha256: cd7208baef193038737d86f83a5c589d8fdda3ca52aceeccb7fb0471a4eb86ca
  support: supports
  summary: The atlas used chromosomal C-terminal GFP fusions under the genes’ own
    promoters. The microscopy classification of location is separate from the fluorescence
    intensity measurement.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-atlas-locations
  kind: primary_source
  reference: PMID:24150937
  locator: LoQAtE Proteome Summary, Sheet1, row 2426, columns A–B, F, K, P, U, V and
    AA. Headers in row 1. / LoQAtE Proteome Summary, Sheet1, row 1424, columns A–B,
    F, K, P, U, V and AA. Headers in row 1. / LoQAtE Proteome Summary, Sheet1, row
    1338, columns A–B, F, K, P, U, V and AA. Headers in row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: BNA2 (YJR078W). The control, DTT, peroxide, starvation, Pup2-DAmP and MA3
    columns all give the location cytosol. BNA5 (YLR231C). The control, DTT, peroxide,
    starvation, Pup2-DAmP and MA3 columns all give the location cytosol. BNA1 (YJR025C).
    The control, DTT, peroxide, starvation, Pup2-DAmP and MA3 columns all give the
    location cytosol.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-atlas-reporters
  kind: primary_source
  reference: PMID:24150937
  locator: LoQAtE Proteome Summary, Sheet1, row 2664, columns A–B, F, K, P, U, V and
    AA. Headers in row 1. / LoQAtE Proteome Summary, Sheet1, row 2034, columns A–B,
    F, K, P, U, V and AA. Headers in row 1. / LoQAtE Proteome Summary, Sheet1, row
    1401, columns A–B, F, K, P, U, V and AA. Headers in row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: BNA4 (YBL098W). The control, DTT, peroxide, starvation, Pup2-DAmP and MA3
    columns all give the location mitochondria. HST1 (YOL068C). The control, DTT,
    peroxide, starvation, Pup2-DAmP and MA3 columns all give the location nucleus.
    RPD3 (YNL330C). The control, DTT, peroxide, starvation, Pup2-DAmP and MA3 columns
    all give the location nucleus.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-atlas-limits
  kind: primary_source
  reference: PMID:24150937
  locator: LoQAtE Proteome Summary, Sheet1, row 4840, columns A–B, F, K, P, U, V and
    AA. Headers in row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: BNA7 (YDR428C). The control, Pup2-DAmP and MA3 columns are below threshold.
    DTT, peroxide and starvation are labeled cytosol. This pattern recurs for 2,371
    of 2,429 rows below threshold in the control column. It is weak evidence for individual
    protein localization.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-kmo-text
  kind: primary_source
  reference: PMID:23575632
  locator: Main text, paragraph 4 and Figure 1b legend. Methods, Cloning, expression
    and purification of Saccharomyces cerevisiae kynurenine 3-monooxygenase. / Methods,
    yeast KMO expression and purification and Crystallisation of Saccharomyces cerevisiae
    KMO.
  snapshot_sha256: 6f9c23c9d11d8e53a4cfbc10ba4fc2ef0795ab22e5da03b21d53d22ec9d94f11
  support: supports
  summary: The paper identifies P38169 as the yeast reference and describes the engineered
    ΔKMO-394 protein as missing residues 394–460. The active preparation gave 3-hydroxykynurenine
    by HPLC. The paper distinguishes this preparation from the proteolytic fragment.
    The study used a synthetic yeast BNA4 sequence in E. coli BL21(DE3). Purification
    included added FAD. The crystal series includes a preparation with the tag removed.
    The activity assay does not independently establish the tag state.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-kmo-design
  kind: primary_source
  reference: DOI:10.1038/nature12039
  locator: Supplementary Table S1, ΔKMO-394 row, both strands. Compare the reported
    stop with P38169 positions 390–394.
  snapshot_sha256: 1e1f348a853d6a3446d733954a3760efe08f8f8d85719962a70fd57a69b25f68
  support: supports
  summary: The two entries agree. The five amino acids immediately preceding the stop
    match P38169 residues 390–394 uniquely, so the design retains Ala394. This differs
    by one residue from the main-text description and does not verify the final assay
    preparation.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-kmo-reference
  kind: database
  reference: UniProtKB:P38169
  locator: '#/sequence/value, amino acids 390–395 (one-based), and #/sequence/length.
    / #/comments/2/cofactors/0 and #/sequence/length.'
  snapshot_sha256: ee466987bc611f3e58770fece67eb16a8f1a0e06bf9e59cac8a0576fa5cf0692
  support: supports
  summary: P38169 has 460 residues. Ala394 is the last residue of a unique five-residue
    segment spanning positions 390–394. The S288C reference continues beyond this
    position. The reviewed entry associates the 460-residue reference protein with
    FAD, CHEBI:57692. The PDB ligand code FAD identifies the flavin. The crystal coordinates
    do not establish its physiological protonation.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-spectrum
  kind: primary_source
  reference: DOI:10.1038/nature12039
  locator: Figure S3 legend, yeast ΔKMO-394 series. / Figure S2 legend, purified recombinant
    yeast ΔKMO-394.
  snapshot_sha256: 1e1f348a853d6a3446d733954a3760efe08f8f8d85719962a70fd57a69b25f68
  support: supports
  summary: The yeast series relates initial velocity to L-kynurenine concentration
    and gives a Michaelis–Menten fit. This series concerns a truncated protein. The
    comparison in the other species does not characterize yeast Bna4. The authors
    report absorbance maxima at 375 and 450 nm and a shoulder near 460 nm. They attribute
    the shoulder to the environment of the bound flavin. Spectral shape does not quantify
    the fraction of enzyme occupied in vivo.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-4j33
  kind: database
  reference: DOI:10.2210/pdb4j33/pdb
  locator: _entity_poly.pdbx_seq_one_letter_code_can, _struct_ref, _struct_ref_seq
    and _atom_site ATOM rows, auth_asym_id and auth_seq_id. / _atom_site rows with
    auth_comp_id FAD, auth_asym_id A and B, auth_seq_id 401, occupancy. See also _chem_comp.id.
  snapshot_sha256: 3e268296fe4f38c2a9ed16119b64ab65050dd80d577a52035d483fe47e07222c
  support: supports
  summary: 4J33 lists 21 additional N-terminal residues. Positions 22–415 match P38169
    residues 1–394 in full. Chains A and B both map through Ala394. The highest modeled
    protein residue numbers are 390 in A and 381 in B, so the terminal Ala is a sequence
    annotation. 4J33 has 53 atom records for FAD at residue 401 in each of chains
    A and B. Each atom has modeled occupancy 1.00. These are crystal model parameters
    for the truncated yeast protein.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-4j34
  kind: database
  reference: DOI:10.2210/pdb4j34/pdb
  locator: _entity_poly.pdbx_seq_one_letter_code_can, _struct_ref, _struct_ref_seq
    and _atom_site ATOM rows, auth_asym_id and auth_seq_id. / _atom_site rows with
    auth_comp_id FAD, auth_asym_id A and B, auth_seq_id 401, occupancy. See also _chem_comp.id.
  snapshot_sha256: a5e44b7288a75a4487a2e9d5b0710fd649af985bfd070b2a3e2e689256f3be01
  support: supports
  summary: 4J34 lists one additional N-terminal residue. Positions 2–395 match P38169
    residues 1–394 in full. Chains A and B both map through Ala394. The highest modeled
    protein residue numbers are 379 in A and 390 in B, so the terminal Ala is a sequence
    annotation. 4J34 has 53 atom records for FAD at residue 401 in each of chains
    A and B. Each atom has modeled occupancy 1.00. These are crystal model parameters
    for the truncated yeast protein.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-5x6r
  kind: database
  reference: DOI:10.2210/pdb5x6r/pdb
  locator: _entity_poly.pdbx_seq_one_letter_code_can, _struct_ref, _struct_ref_seq
    and _atom_site ATOM rows, auth_asym_id and auth_seq_id. / _atom_site rows with
    auth_comp_id FAD, auth_asym_id A and B, auth_seq_id 401, occupancy. See also _chem_comp.id.
  snapshot_sha256: 88b2d1a12f4ecfda2bf4b4513589827e277e12d6211d36d12ee978d66edb2e3e
  support: supports
  summary: 5X6R lists 26 additional N-terminal residues. Positions 27–420 match P38169
    residues 1–394 in full. Chains A and B both map through Ala394. The highest modeled
    protein residue numbers are 390 in A and 379 in B, so the terminal Ala is a sequence
    annotation. 5X6R has 53 atom records for FAD at residue 401 in each of chains
    A and B. Each atom has modeled occupancy 1.00. These are crystal model parameters
    for the truncated yeast protein.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-kmo-index
  kind: primary_source
  reference: PMID:29429898
  locator: 'Europe PMC core JSON, #/resultList/result/0/abstractText, yeast structure
    with Ro 61-8048.'
  snapshot_sha256: 4548a53e5bac9733b8f07bb6bb04264f5865bf9d665f3115414c880dd0035651
  support: supports
  summary: The abstract reports an inhibitor-bound Saccharomyces cerevisiae KMO structure.
    The corresponding 5X6R coordinates identify the modeled FAD. The abstract alone
    does not specify the yeast construct or establish physiological flavin occupancy.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-peroxisome-study
  kind: primary_source
  reference: PMID:36164978
  locator: Results, A high-content screen maps the peroxi-ome and Figure 1A–B legend.
    Materials and Methods, Yeast strains and strain construction. / Results, High-resolution
    imaging reveals the sub-organellar distribution of the peroxi-ome and Figure 2A
    legend.
  snapshot_sha256: 9406b3bfbe96511b75f006a3dbd7d489b17b747b84e02711152fb93466b41cb1
  support: supports
  summary: The screen used N-terminal GFP fusions under a constitutive promoter and
    a Pex3-mCherry marker. The authors checked candidates under their native promoters.
    The screen distinguished oleate from glucose and required overlap with the peroxisome
    marker. The suborganellar imaging used enlarged peroxisomes in a Pex11-mScarlet
    background with N-terminally GFP-tagged proteins. One category includes both the
    membrane and the membrane periphery.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-bna4-inventory
  kind: primary_source
  reference: DOI:10.15252/msb.202211186
  locator: Dataset EV1, The Peroxi-ome inventory, A5:H5 and header row. Legend, rows
    1–2. / Dataset EV1, The Peroxi-ome inventory, A5:B5 and H5:J5. Legend, rows 3–4.
  snapshot_sha256: 048e75b7046809a56139d92bdce18378dbb0381b615908112e6e36e4b15a6ea1
  support: supports
  summary: For YBL098W the authors report mitochondrial and peroxisomal GFP-Bna4.
    The peroxisome call covers both glucose and oleate in the screen. The native promoter
    check in oleate also lists mitochondria and peroxisomes. The Bna4 signal was homogeneous
    on the membrane or membrane periphery. The two transmembrane segments in column
    I are predictions. Column J supplies no sidedness estimate.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-bna4-pool
  kind: primary_source
  reference: PMID:36164978
  locator: Results, Systematic metabolomic analyses of peroxi-ome mutants, paragraph
    on 3-hydroxykynurenine after Figure 4. / Methods, Flow injection time-of-flight
    mass spectrometry for high-throughput metabolomics and Analysis of metabolomics
    mass spectrometry data.
  snapshot_sha256: 9406b3bfbe96511b75f006a3dbd7d489b17b747b84e02711152fb93466b41cb1
  support: supports
  summary: The authors report a decrease in the signal they assign to 3-hydroxykynurenine
    after BNA4 deletion. They profiled whole cells. This result does not place turnover
    in peroxisomes or establish a change in mitochondrial transport. The authors used
    library-based ion assignments. Their analysis corrected for drift and optical
    density and removed outliers before calculating normalized changes. The raw signal
    columns alone do not reproduce the reported effect size.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-peroxisome-code
  kind: database
  reference: UniProtKB:P38169
  locator: '#/uniProtKBCrossReferences/47, properties and evidences.'
  snapshot_sha256: ee466987bc611f3e58770fece67eb16a8f1a0e06bf9e59cac8a0576fa5cf0692
  support: supports
  summary: The GO:0005777 cross-reference for P38169 attributes the direct assay annotation
    to SGD and cites PMID 36164978. It refers to the same study as the localization
    inventory.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-tryptophan-method
  kind: primary_source
  reference: PMID:27693354
  locator: Figure S5B legend, collection 1 and collection 2. STAR Methods, Yeast and
    Quality Control and Completeness. / STAR Methods, Strain Quality Management, Robust
    Estimation of Summary Statistics and Identification of Altered Metabolic Profiles,
    and Estimation of Intracellular Concentration.
  snapshot_sha256: 2ec61144bb52b7f173756c1e8cd84197c951ad05a176425abd369c3d9652127a
  support: supports
  summary: The main screen used a prototrophic derivative of the BY4741 deletion collection
    in minimal medium. A second collection served for selected comparisons. The Table
    S3 values refer to the main screen. Of the deletion strains, 4,678 contributed
    profiles. The per-analyte Z tests use a robust estimate for the screened population
    with Benjamini–Hochberg adjustment. Concentrations use a population estimate of
    cell volume. These are neither matched pairs of cultures nor compartment-specific
    measurements.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-pool-reference
  kind: primary_source
  reference: DOI:10.1016/j.cell.2016.09.007
  locator: Table S3, Overview, B2:B6 and robust_summary_statistics, A19:D19. / Table
    S3, mmc3.xls. Compare data_raw, columns C–E and W, row 2398, with intracellular_concentration_mM,
    Z-score and p_value_Z-test, A2438:B2438 and T2438 in each sheet.
  snapshot_sha256: a7fcb4bc8aa5e394e7f6e2b99e327eaa88fa04111ab5602fc7cb3445f653802e
  support: supports
  summary: The robust reference mean for tryptophan is 0.038978 mM and the standard
    deviation is 0.004993 mM. The normalized intracellular estimates in mM differ
    from the raw extract measurements in micromolar units. The BNA2 deletion (YJR078W)
    has an estimated whole-cell free tryptophan concentration of 0.03884 mM. The reported
    Z score is -0.028 and the adjusted P value is 0.9984.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-early-pools
  kind: primary_source
  reference: DOI:10.1016/j.cell.2016.09.007
  locator: Table S3, mmc3.xls. Compare data_raw, columns C–E and W, row 176, with
    intracellular_concentration_mM, Z-score and p_value_Z-test, A158:B158 and T158
    in each sheet. / Table S3, mmc3.xls. Compare data_raw, columns C–E and W, row
    5171, with intracellular_concentration_mM, Z-score and p_value_Z-test, A1053:B1053
    and T1053 in each sheet.
  snapshot_sha256: a7fcb4bc8aa5e394e7f6e2b99e327eaa88fa04111ab5602fc7cb3445f653802e
  support: supports
  summary: The BNA4 deletion (YBL098W) has an estimated whole-cell free tryptophan
    concentration of 0.07782 mM. The reported Z score is 7.780 and the adjusted P
    value is 3.091e-12. The BNA7 deletion (YDR428C) has an estimated whole-cell free
    tryptophan concentration of 0.06152 mM. The reported Z score is 4.515 and the
    adjusted P value is 0.000873.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-late-pools
  kind: primary_source
  reference: DOI:10.1016/j.cell.2016.09.007
  locator: Table S3, mmc3.xls. Compare data_raw, columns C–E and W, row 1152, with
    intracellular_concentration_mM, Z-score and p_value_Z-test, A2971:B2971 and T2971
    in each sheet. / Table S3, mmc3.xls. Compare data_raw, columns C–E and W, row
    4230, with intracellular_concentration_mM, Z-score and p_value_Z-test, A2402:B2402
    and T2402 in each sheet.
  snapshot_sha256: a7fcb4bc8aa5e394e7f6e2b99e327eaa88fa04111ab5602fc7cb3445f653802e
  support: supports
  summary: The BNA5 deletion (YLR231C) has an estimated whole-cell free tryptophan
    concentration of 0.06250 mM. The reported Z score is 4.711 and the adjusted P
    value is 0.0003841. The BNA1 deletion (YJR025C) has an estimated whole-cell free
    tryptophan concentration of 0.04128 mM. The reported Z score is 0.462 and the
    adjusted P value is 0.9984.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-kynurenine
  kind: primary_source
  reference: PMID:28939805
  locator: Methods, Extraction of KYN and KA and LC/MS quantification of KYN and KA.
    Table 1. / Figure 2B–C, printed relative values in the legend and bna2Δ bars in
    the image.
  snapshot_sha256: 48285947a10a5ae2c34d726049e1fe4a51c8174b910df2157cbfed973da0de56
  support: supports
  summary: The study measured intracellular kynurenine and kynurenic acid in BY4741
    and mutants in synthetic complete medium at 9 hours. Figure 2B–C used a different
    LC/MS platform from Figure S3. The two series should be read separately. In bna2Δ
    the relative kynurenine signal was 0.1 and kynurenic acid was 0.04, each relative
    to a wild-type value of 1. The figure reports n = 3. Neither panel measures the
    immediate formylated product of Bna2.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-bna4-kynurenine
  kind: primary_source
  reference: DOI:10.1038/s41598-017-12392-6
  locator: Supplementary PDF p. 4, Figure S3, bna4Δ and wild-type bars, separate axes
    for kynurenine and kynurenic acid.
  snapshot_sha256: 52c1774e1edd32b93cde7eadc081a8aca6b1d61021340abc837d8bfa09ce0257
  support: supports
  summary: In bna4Δ the kynurenine bar lies between 7 and 8 and the kynurenic acid
    bar between 4 and 5 on scales with wild type at 1. These are visual intervals.
    Increased pools do not locate the block within the cell.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-kynurenine-regulators
  kind: primary_source
  reference: DOI:10.1016/j.jbc.2022.102410
  locator: Page 6, Figure 3A, tryptophan relative to wild type. / Page 6, Figure 3B,
    kynurenine relative to wild type.
  snapshot_sha256: 0a65e4aa58b7807343559eae1076c6ab0de352918923177d9291750ddbce6a18
  support: supports
  summary: The whole-cell tryptophan signal is higher in rpd3Δ and lower in both hst1Δ
    and the double deletion. The double deletion lacks HST1 and RPD3. Several pathway
    genes respond, so the pool change cannot be assigned to one reaction. The whole-cell
    kynurenine signal is lower in each single deletion and above the wild-type level
    in the double deletion. The double deletion lacks HST1 and RPD3. Several pathway
    genes respond, so the pool change cannot be assigned to one reaction.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-hydroxy-pools
  kind: primary_source
  reference: DOI:10.1016/j.jbc.2022.102410
  locator: Page 6, Figure 3C, 3-hydroxykynurenine relative to wild type. / Page 6,
    Figure 3D, 3-hydroxyanthranilate relative to wild type.
  snapshot_sha256: 0a65e4aa58b7807343559eae1076c6ab0de352918923177d9291750ddbce6a18
  support: supports
  summary: The whole-cell 3-hydroxykynurenine signal is lower in rpd3Δ and higher
    in both hst1Δ and the double deletion. The double deletion lacks HST1 and RPD3.
    Several pathway genes respond, so the pool change cannot be assigned to one reaction.
    The whole-cell 3-hydroxyanthranilate signal is lower in rpd3Δ and higher in both
    hst1Δ and the double deletion. The double deletion lacks HST1 and RPD3. Several
    pathway genes respond, so the pool change cannot be assigned to one reaction.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-pool-context
  kind: primary_source
  reference: PMID:36007612
  locator: Experimental procedures, MS analysis of metabolite levels. Figure 3A–D
    legend.
  snapshot_sha256: 381b87d1190eaa066a4ba73c1de153a07b779c7ab627da3aeb841529cea877be
  support: supports
  summary: The metabolite analysis used cell extracts from late log phase in synthetic
    complete medium. The authors normalized each metabolite to wild type and report
    three technical replicates. The measurements are relative abundances, without
    compartment separation or a tracer.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-bna7
  kind: database
  reference: UniProtKB:Q04066
  locator: '#/comments/0/texts/0, value and evidences/0–1.'
  snapshot_sha256: b1eba72cd4274b8d44a5d7ee32e5621b5c992f65efcef2505b6c69c3c809e1d7
  support: supports
  summary: The FUNCTION comment assigns N-formyl-L-kynurenine hydrolysis to Bna7.
    It cites both HAMAP rule MF_03014 (ECO:0000255) and PMID 18205391 (ECO:0000269).
    The annotated function and the primary citation share evidence.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-bna3
  kind: database
  reference: UniProtKB:P47039
  locator: '#/genes/0, #/proteinDescription/recommendedName, #/comments/0/texts/0
    and #/comments/1/reaction.'
  snapshot_sha256: 497e21fe5ab119afb3023c8b59ada8080c23b8beb57393c1ff918375e87feb57
  support: supports
  summary: The S288C entry for BNA3 (YJL060W) describes a probable aminotransferase.
    The function is inferred by similarity. Its RHEA:65560 annotation concerns kynurenine
    transamination. It gives no support for assigning the formamidase step to Bna3.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-iron
  kind: database
  reference: UniProtKB:P47096
  locator: '#/comments/2/cofactors/0, #/features/2, /3 and /5 and #/sequence/value
    at positions 49, 55 and 97.'
  snapshot_sha256: 6768903bb664ee1f9ff09c4e4d15034c2581a8742beed9795dee25cdb734961a
  support: supports
  summary: The entry specifies Fe(II) and assigns iron binding to His49, Glu55 and
    His97. Those fields give no item-specific evidence code. The ligand sites alone
    do not identify the metal bound in living yeast.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-heme
  kind: database
  reference: UniProtKB:P47125
  locator: '#/comments/3/cofactors/0, #/features/1 and #/sequence/value at position
    331.'
  snapshot_sha256: 81b36b31650254830d701e9b01b23d5d3255c3d665003ea54c82db8684082c1b
  support: supports
  summary: Both the heme assignment and the proposed proximal ligand His331 carry
    ECO:0000250. These are similarity annotations, without a yeast heme occupancy
    measurement.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-plp
  kind: database
  reference: UniProtKB:Q05979
  locator: '#/comments/3/cofactors/0 and #/features/1 through /9.'
  snapshot_sha256: 281e509a9975d630de6ac4dfdce42013ced0d9581b63625e7db2241da4951c6a
  support: supports
  summary: The PLP assignment and nine binding annotations derive from the same HAMAP
    rule MF_03017 with ECO:0000255. They do not represent independent site measurements.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-bna1-gene
  kind: database
  reference: Entrez:853482
  locator: Entrezgene 1, Gene-track_geneid, Gene-ref_locus and locus-tag, Gene-ref_db
    SGD, BioSource_org taxon and Gene-commentary_accession and version for transcript
    and protein.
  snapshot_sha256: 41c4db6479a353f66779288ab117e3a40d48cc1bee99e34a9cf82556055ff087
  support: supports
  summary: NCBI Gene 853482 assigns BNA1 (YJR025C, SGD:S000003786) to S288C, taxon
    559292. The record links transcript NM_001181683.1 and protein NP_012559.1.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-bna2-gene
  kind: database
  reference: Entrez:853541
  locator: Entrezgene 1, Gene-track_geneid, Gene-ref_locus and locus-tag, Gene-ref_db
    SGD, BioSource_org taxon and Gene-commentary_accession and version for transcript
    and protein.
  snapshot_sha256: 59a9b57c3a3aaa5429a574d8da5353abbfa0b3a2d8490c962fe9c83c241fd14a
  support: supports
  summary: NCBI Gene 853541 assigns BNA2 (YJR078W, SGD:S000003839) to S288C, taxon
    559292. The record links transcript NM_001181736.3 and protein NP_012612.3.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-bna4-gene
  kind: database
  reference: Entrez:852179
  locator: Entrezgene 1, Gene-track_geneid, Gene-ref_locus and locus-tag, Gene-ref_db
    SGD, BioSource_org taxon and Gene-commentary_accession and version for transcript
    and protein.
  snapshot_sha256: 073aebead47342df11582cd8b35da17e22c48afee0c554a6fe0d8986d8ee09b7
  support: supports
  summary: NCBI Gene 852179 assigns BNA4 (YBL098W, SGD:S000000194) to S288C, taxon
    559292. The record links transcript NM_001178338.1 and protein NP_009454.1.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-bna5-gene
  kind: database
  reference: Entrez:850933
  locator: Entrezgene 1, Gene-track_geneid, Gene-ref_locus and locus-tag, Gene-ref_db
    SGD, BioSource_org taxon and Gene-commentary_accession and version for transcript
    and protein.
  snapshot_sha256: 2bfeb11830ca9acbd0ec753f535feab5ae5fbe579a1317e321225eeee1e3c6c2
  support: supports
  summary: NCBI Gene 850933 assigns BNA5 (YLR231C, SGD:S000004221) to S288C, taxon
    559292. The record links transcript NM_001182118.1 and protein NP_013332.1.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-bna1
  kind: database
  reference: UniProtKB:P47096
  locator: '#/organism/taxonId, /genes/0, /sequence/length and /uniProtKBCrossReferences/22
    (SGD) and /19 (GeneID). / #/uniProtKBCrossReferences/5, /19 and /22.'
  snapshot_sha256: 6768903bb664ee1f9ff09c4e4d15034c2581a8742beed9795dee25cdb734961a
  support: supports
  summary: The reviewed S288C entry for BNA1 (YJR025C) identifies P47096, SGD:S000003786
    and Entrez:853482 for the same locus. The reference protein contains 177 residues.
    The RefSeq pair for P47096 is NP_012559.1 and NM_001181683.1. Its GeneID and SGD
    links specify Entrez:853482 and SGD:S000003786.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-bna2
  kind: database
  reference: UniProtKB:P47125
  locator: '#/organism/taxonId, /genes/0, /sequence/length and /uniProtKBCrossReferences/18
    (SGD) and /15 (GeneID). / #/uniProtKBCrossReferences/4, /15 and /18.'
  snapshot_sha256: 81b36b31650254830d701e9b01b23d5d3255c3d665003ea54c82db8684082c1b
  support: supports
  summary: The reviewed S288C entry for BNA2 (YJR078W) identifies P47125, SGD:S000003839
    and Entrez:853541 for the same locus. The reference protein contains 453 residues.
    The RefSeq pair for P47125 is NP_012612.3 and NM_001181736.3. Its GeneID and SGD
    links specify Entrez:853541 and SGD:S000003839.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-bna4
  kind: database
  reference: UniProtKB:P38169
  locator: '#/organism/taxonId, /genes/0, /sequence/length and /uniProtKBCrossReferences/28
    (SGD) and /25 (GeneID). / #/uniProtKBCrossReferences/5, /25 and /28.'
  snapshot_sha256: ee466987bc611f3e58770fece67eb16a8f1a0e06bf9e59cac8a0576fa5cf0692
  support: supports
  summary: The reviewed S288C entry for BNA4 (YBL098W) identifies P38169, SGD:S000000194
    and Entrez:852179 for the same locus. The reference protein contains 460 residues.
    The RefSeq pair for P38169 is NP_009454.1 and NM_001178338.1. Its GeneID and SGD
    links specify Entrez:852179 and SGD:S000000194.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-bna5
  kind: database
  reference: UniProtKB:Q05979
  locator: '#/organism/taxonId, /genes/0, /sequence/length and /uniProtKBCrossReferences/18
    (SGD) and /15 (GeneID). / #/uniProtKBCrossReferences/3, /15 and /18.'
  snapshot_sha256: 281e509a9975d630de6ac4dfdce42013ced0d9581b63625e7db2241da4951c6a
  support: supports
  summary: The reviewed S288C entry for BNA5 (YLR231C) identifies Q05979, SGD:S000004221
    and Entrez:850933 for the same locus. The reference protein contains 453 residues.
    The RefSeq pair for Q05979 is NP_013332.1 and NM_001182118.1. Its GeneID and SGD
    links specify Entrez:850933 and SGD:S000004221.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-rpd3
  kind: database
  reference: UniProtKB:P32561
  locator: '#/organism/taxonId, /genes/0, /sequence/length and /uniProtKBCrossReferences/80
    (SGD) and /77 (GeneID).'
  snapshot_sha256: eb18571f967664454b27cddc7e79634761d1264e8ff4059707d09df06b29bde7
  support: supports
  summary: The reviewed S288C entry for RPD3 (YNL330C) identifies P32561, SGD:S000005274
    and Entrez:855386 for the same locus. The reference protein contains 433 residues.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-mac1
  kind: database
  reference: UniProtKB:P35192
  locator: '#/organism/taxonId, /genes/0, /sequence/length and /uniProtKBCrossReferences/20
    (SGD) and /17 (GeneID).'
  snapshot_sha256: 717c3806e0eca07032e97c8ec709c46f006b881046ffa7ad35ff02a763522345
  support: supports
  summary: The reviewed S288C entry for MAC1 (YMR021C) identifies P35192, SGD:S000004623
    and Entrez:855035 for the same locus. The reference protein contains 417 residues.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-hst1
  kind: database
  reference: UniProtKB:P53685
  locator: '#/results/0/organism/taxonId, /results/0/genes/0, /results/0/sequence/length
    and /results/0/uniProtKBCrossReferences/22 (SGD) and /19 (GeneID).'
  snapshot_sha256: 6313999fcae3b6460e97861fb4b60752f2f3ccfe1f66c34aad70bbcd02ab2bf2
  support: supports
  summary: The reviewed S288C entry for HST1 (YOL068C) identifies P53685, SGD:S000005429
    and Entrez:854086 for the same locus. The reference protein contains 503 residues.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-qpcr-design
  kind: primary_source
  reference: PMID:36007612
  locator: Experimental procedures, Yeast strains, growth media, and plasmids and
    qPCR analysis of gene expression levels. Figure 4A legend.
  snapshot_sha256: 381b87d1190eaa066a4ba73c1de153a07b779c7ab627da3aeb841529cea877be
  support: supports
  summary: The parental strain was BY4742. The qPCR comparison used early log phase
    in synthetic defined medium and TAF10 normalization. The bars show technical triplicates
    in an experiment representative of three independent experiments.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-qpcr-1
  kind: primary_source
  reference: PMID:36007612
  locator: Results discussing Figure 4A, paragraph on BNA expression, and Figure 4A
    legend.
  snapshot_sha256: 381b87d1190eaa066a4ba73c1de153a07b779c7ab627da3aeb841529cea877be
  support: supports
  summary: The authors report lower expression of BNA1 after RPD3 deletion. The double
    deletion generally resembled hst1Δ. The authors explicitly exclude BNA3 and BNA7
    from this comparison. The authors report higher expression of BNA1 after HST1
    deletion. The double deletion generally resembled hst1Δ. The authors explicitly
    exclude BNA3 and BNA7 from this comparison.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-qpcr-2
  kind: primary_source
  reference: PMID:36007612
  locator: Results discussing Figure 4A, paragraph on BNA expression, and Figure 4A
    legend.
  snapshot_sha256: 381b87d1190eaa066a4ba73c1de153a07b779c7ab627da3aeb841529cea877be
  support: supports
  summary: The authors report lower expression of BNA2 after RPD3 deletion. The double
    deletion generally resembled hst1Δ. The authors explicitly exclude BNA3 and BNA7
    from this comparison. The authors report higher expression of BNA2 after HST1
    deletion. The double deletion generally resembled hst1Δ. The authors explicitly
    exclude BNA3 and BNA7 from this comparison.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-qpcr-4
  kind: primary_source
  reference: PMID:36007612
  locator: Results discussing Figure 4A, paragraph on BNA expression, and Figure 4A
    legend.
  snapshot_sha256: 381b87d1190eaa066a4ba73c1de153a07b779c7ab627da3aeb841529cea877be
  support: supports
  summary: The authors report lower expression of BNA4 after RPD3 deletion. The double
    deletion generally resembled hst1Δ. The authors explicitly exclude BNA3 and BNA7
    from this comparison. The authors report higher expression of BNA4 after HST1
    deletion. The double deletion generally resembled hst1Δ. The authors explicitly
    exclude BNA3 and BNA7 from this comparison.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-qpcr-5
  kind: primary_source
  reference: PMID:36007612
  locator: Results discussing Figure 4A, paragraph on BNA expression, and Figure 4A
    legend.
  snapshot_sha256: 381b87d1190eaa066a4ba73c1de153a07b779c7ab627da3aeb841529cea877be
  support: supports
  summary: The authors report lower expression of BNA5 after RPD3 deletion. The double
    deletion generally resembled hst1Δ. The authors explicitly exclude BNA3 and BNA7
    from this comparison. The authors report higher expression of BNA5 after HST1
    deletion. The double deletion generally resembled hst1Δ. The authors explicitly
    exclude BNA3 and BNA7 from this comparison.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-bars-1-2
  kind: primary_source
  reference: DOI:10.1016/j.jbc.2022.102410
  locator: Page 7, Figure 4A, BNA1 group and four genotype labels. / Page 7, Figure
    4A, BNA2 group and four genotype labels.
  snapshot_sha256: 0a65e4aa58b7807343559eae1076c6ab0de352918923177d9291750ddbce6a18
  support: supports
  summary: The rpd3Δ bar is below the wild-type bar. For BNA1, the hst1Δ and hst1Δ
    rpd3Δ bars exceed the wild-type level. The vertical axis reports relative transcript
    abundance. The wild-type and rpd3Δ bars are both close to the axis. The reported
    decrease is taken from the text. For BNA2, the hst1Δ and hst1Δ rpd3Δ bars exceed
    the wild-type level. The vertical axis reports relative transcript abundance.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-bars-4-5
  kind: primary_source
  reference: DOI:10.1016/j.jbc.2022.102410
  locator: Page 7, Figure 4A, BNA4 group and four genotype labels. / Page 7, Figure
    4A, BNA5 group and four genotype labels.
  snapshot_sha256: 0a65e4aa58b7807343559eae1076c6ab0de352918923177d9291750ddbce6a18
  support: supports
  summary: The rpd3Δ bar is below the wild-type bar. For BNA4, the hst1Δ and hst1Δ
    rpd3Δ bars exceed the wild-type level. The vertical axis reports relative transcript
    abundance. The rpd3Δ bar is below the wild-type bar. For BNA5, the hst1Δ and hst1Δ
    rpd3Δ bars exceed the wild-type level. The vertical axis reports relative transcript
    abundance.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-rna-seq
  kind: primary_source
  reference: DOI:10.1074/jbc.RA118.006987
  locator: Printed pp. 5572–5573, Yeast strains, growth media, and plasmids and Gene
    expression profile analysis. Figure 3A legend on p. 5566.
  snapshot_sha256: 44b360a0e5723e6d055f2962590414f6f157a1279de7a62c02038f1bc6dfa41b
  support: supports
  summary: The expression study compared BY4742 and deletion strains by RNA sequencing
    in early log phase in synthetic defined medium. It used biological triplicates
    and limma-voom. Figure 3A summarizes genes up or down relative to wild type.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-rna-1-2
  kind: primary_source
  reference: DOI:10.1074/jbc.RA118.006987
  locator: Printed p. 5567, Results discussing Figure 3A, list of BNA genes, and Figure
    3B validation. See also p. 5566 legend.
  snapshot_sha256: 44b360a0e5723e6d055f2962590414f6f157a1279de7a62c02038f1bc6dfa41b
  support: supports
  summary: The authors explicitly include BNA1 among the genes with higher transcript
    levels in both mac1Δ and hst1Δ cells than in wild type. They report agreement
    with the qPCR expression pattern. This observation is about RNA abundance. The
    authors explicitly include BNA2 among the genes with higher transcript levels
    in both mac1Δ and hst1Δ cells than in wild type. They report agreement with the
    qPCR expression pattern. This observation is about RNA abundance.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-rna-4-5
  kind: primary_source
  reference: DOI:10.1074/jbc.RA118.006987
  locator: Printed p. 5567, Results discussing Figure 3A, list of BNA genes, and Figure
    3B validation. See also p. 5566 legend.
  snapshot_sha256: 44b360a0e5723e6d055f2962590414f6f157a1279de7a62c02038f1bc6dfa41b
  support: supports
  summary: The authors explicitly include BNA4 among the genes with higher transcript
    levels in both mac1Δ and hst1Δ cells than in wild type. They report agreement
    with the qPCR expression pattern. This observation is about RNA abundance. The
    authors explicitly include BNA5 among the genes with higher transcript levels
    in both mac1Δ and hst1Δ cells than in wild type. They report agreement with the
    qPCR expression pattern. This observation is about RNA abundance.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-rna-index
  kind: primary_source
  reference: PMID:30760525
  locator: Europe PMC MED /resultList/result/0/abstractText, mutant comparisons and
    BNA2 ChIP.
  snapshot_sha256: b076a465468ec632130de62dca5c2619043438ad723ec3883bee6c09785c124d
  support: supports
  summary: The abstract reports derepression of BNA genes in cells lacking either
    Hst1 or Mac1. It describes ChIP at BNA2, without specifying individual promoter
    regions.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-chip-2019
  kind: primary_source
  reference: DOI:10.1074/jbc.RA118.006987
  locator: Printed pp. 5572–5574, yeast strains and ChIP assay. Page 5568, Figure
    4A–C legend.
  snapshot_sha256: 44b360a0e5723e6d055f2962590414f6f157a1279de7a62c02038f1bc6dfa41b
  support: supports
  summary: The authors used genomic HA tags on Hst1 and Mac1 in BY4742 derivatives.
    The Mac1 ChIP used overexpression. Cells were in early log phase in synthetic
    defined medium. They compared five regions of the BNA2 promoter and normalized
    relative IP to TAF10.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-mac1-chip
  kind: primary_source
  reference: DOI:10.1074/jbc.RA118.006987
  locator: Printed pp. 5567–5568, Results and Figure 4A, C and D legend. / Printed
    pp. 5567–5568, Results and Figure 4A–B legend.
  snapshot_sha256: 44b360a0e5723e6d055f2962590414f6f157a1279de7a62c02038f1bc6dfa41b
  support: supports
  summary: Overexpressed HA-tagged Mac1 showed significant enrichment near BNA2 fragment
    e. The signal was lost in hst1Δ without a significant change in Mac1 protein abundance.
    Sensitivity at other regions was uncertain. The authors report Hst1 enrichment
    at all five BNA2 fragments, strongest near fragment e. MAC1 deletion did not significantly
    change Hst1 binding or Hst1 protein levels in this experiment.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-chip-2022
  kind: primary_source
  reference: PMID:36007612
  locator: Experimental procedures, Yeast strains, growth media, and plasmids and
    ChIP assay. Figure 5A–D legend.
  snapshot_sha256: 381b87d1190eaa066a4ba73c1de153a07b779c7ab627da3aeb841529cea877be
  support: supports
  summary: The BNA2 ChIP comparisons used genetically HA-tagged Hst1 or Rpd3 in early
    log phase in synthetic defined medium. The authors report TAF10 normalization
    and technical triplicates in an experiment representative of three independent
    experiments.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-rpd3-chip
  kind: primary_source
  reference: DOI:10.1016/j.jbc.2022.102410
  locator: Page 8, Figure 5A and C, Rpd3-HA lanes, promoter diagram and regions 1–5.
    / Page 8, Figure 5A and D, Hst1-HA lanes, promoter diagram and regions 1–5.
  snapshot_sha256: 0a65e4aa58b7807343559eae1076c6ab0de352918923177d9291750ddbce6a18
  support: supports
  summary: Rpd3 enrichment peaks at region 2 in wild type and region 5 in hst1Δ. The
    signal at region 3 decreases in hst1Δ. Total tagged Rpd3 appears slightly higher
    in hst1Δ. Hst1 enrichment in wild type peaks at region 5 near the transcription
    start. The rpd3Δ series is lower across the promoter. The Hst1-HA protein signal
    also decreases slightly in rpd3Δ.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-chip-seq
  kind: primary_source
  reference: PMID:23710766
  locator: Results, opening paragraph on ChIP-seq. Materials and methods, strain background
    and Myc tagging. / Results, Sirtuin binding at the silent mating-type loci and
    the rDNA tandem array, paragraph discussing Figure 1c.
  snapshot_sha256: cc6866514aa299a9870acc03c4eef2ece1cac2282b9c57f04efbb2916725ae68
  support: supports
  summary: The yeast study used the GRF167/JB740 background except for a separate
    rap1-17 series. It describes C-terminal 13×Myc on Hst1, with input controls for
    ChIP-seq in exponentially growing cells in YPD. At BNA2 the authors report a strong
    Sum1 promoter peak. Hst1 enrichment extended one or two nucleosomes to either
    side. They did not detect a Sir2 signal there.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-ageing
  kind: primary_source
  reference: PMID:30274593
  locator: Results, Importance of H3K4me3 in NAD+ biosynthesis gene expression, RNA-seq
    comparison in Figure 3B.
  snapshot_sha256: 3a393073b0e41a3c2306973d931d4a013d4043cad26ab29780f6df49821a676e
  support: supports
  summary: In a separate ageing study, BNA2 RNA increased with age. Loss of Spp1 impaired
    this induction. BNA7 showed neither change. This comparison concerns chromatin
    state and age, without an HST1 deletion. In a separate ageing study, BNA4 RNA
    increased with age. Loss of Spp1 impaired this induction. BNA7 showed neither
    change. This comparison concerns chromatin state and age, without an HST1 deletion.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-northern
  kind: primary_source
  reference: PMID:30274593
  locator: Results, Importance of H3K4me3 in NAD+ biosynthesis gene expression, discussion
    of Figure 3C–D and supplements 1–2. Methods, northern analysis.
  snapshot_sha256: 3a393073b0e41a3c2306973d931d4a013d4043cad26ab29780f6df49821a676e
  support: supports
  summary: In log-phase BY4741 derivatives, spp1Δ reduced induced BNA1 RNA in the
    northern blot comparison. Lower expression was evident with and without nicotinamide.
    BNA7 was unresponsive to nicotinamide. This comparison cannot establish Hst1 specificity.
    In log-phase BY4741 derivatives, spp1Δ reduced induced BNA4 RNA in the northern
    blot comparison. The deficit was specific to induction. BNA7 was unresponsive
    to nicotinamide. This comparison cannot establish Hst1 specificity.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-ageing-bna5
  kind: primary_source
  reference: PMID:30274593
  locator: Results, Importance of H3K4me3 in NAD+ biosynthesis gene expression, RNA-seq
    comparison in Figure 3B. / Results, Importance of H3K4me3 in NAD+ biosynthesis
    gene expression, discussion of Figure 3C–D and supplements 1–2. Methods, northern
    analysis.
  snapshot_sha256: 3a393073b0e41a3c2306973d931d4a013d4043cad26ab29780f6df49821a676e
  support: supports
  summary: In a separate ageing study, BNA5 RNA increased with age. Loss of Spp1 impaired
    this induction. BNA7 showed neither change. This comparison concerns chromatin
    state and age, without an HST1 deletion. In log-phase BY4741 derivatives, spp1Δ
    reduced induced BNA5 RNA in the northern blot comparison. Lower expression was
    evident with and without nicotinamide. BNA7 was unresponsive to nicotinamide.
    This comparison cannot establish Hst1 specificity.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-protein-design
  kind: primary_source
  reference: PMID:36007612
  locator: Experimental procedures, Protein extraction and Western blot analysis.
    Figure 4B legend and Results discussing the three proteins.
  snapshot_sha256: 381b87d1190eaa066a4ba73c1de153a07b779c7ab627da3aeb841529cea877be
  support: supports
  summary: The authors compared HA-tagged Bna1, Bna2 and Bna5 by immunoblot in early
    log phase in synthetic complete medium. They report decreases in rpd3Δ and increases
    in hst1Δ and the double mutant. The transcript experiment used different medium.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-bna1-bna2-blots
  kind: primary_source
  reference: DOI:10.1016/j.jbc.2022.102410
  locator: Page 7, Figure 4B, Bna1 panel, genotype and no-tag lanes and PGK control.
    / Page 7, Figure 4B, Bna2 panel, genotype and no-tag lanes and PGK control.
  snapshot_sha256: 0a65e4aa58b7807343559eae1076c6ab0de352918923177d9291750ddbce6a18
  support: supports
  summary: The HA signal for Bna1 is weaker in rpd3Δ than wild type and stronger in
    hst1Δ and hst1Δ rpd3Δ. The panel includes an untagged control and a PGK loading
    control. These lanes do not measure catalytic activity. The HA signal for Bna2
    is weaker in rpd3Δ than wild type and stronger in hst1Δ and hst1Δ rpd3Δ. The panel
    includes an untagged control and a PGK loading control. These lanes do not measure
    catalytic activity.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-bna5-blot
  kind: primary_source
  reference: DOI:10.1016/j.jbc.2022.102410
  locator: Page 7, Figure 4B, Bna5 panel, genotype and no-tag lanes and PGK control.
  snapshot_sha256: 0a65e4aa58b7807343559eae1076c6ab0de352918923177d9291750ddbce6a18
  support: supports
  summary: The HA signal for Bna5 is weaker in rpd3Δ than wild type and stronger in
    hst1Δ and hst1Δ rpd3Δ. The panel includes an untagged control and a PGK loading
    control. These lanes do not measure catalytic activity.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-gfp-design
  kind: primary_source
  reference: PMID:14562095
  locator: Page 690, Methods, Construction of GFP-tagged yeast strains and Microscopic
    imaging of GFP-tagged strains.
  snapshot_sha256: 664a4205db1726d46b115fa5a856b3683da811f2a0112ba26d4bada34d40f65c
  support: supports
  summary: Huh et al. used chromosomal C-terminal GFP fusions in the haploid ATCC
    201388 parent. Fluorescence microscopy classified reporter localization.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-gfp-bna1
  kind: database
  reference: SGD:S000003786
  locator: Yeast GFP ORF page for YJR025C, heading and localization icons o4050I0,
    o4050I1, o4050F0, o4050F1.
  snapshot_sha256: 4e64cede42f834fbdee57527c0b9b478ef6fd2ff28d9da43ce030964e0f64928
  support: supports
  summary: The two sets of icons for BNA1 (YJR025C) both list cytoplasm and nucleus.
    The page attributes localization to Huh et al.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-gfp-bna5
  kind: database
  reference: SGD:S000004221
  locator: Yeast GFP ORF page for YLR231C, heading and localization icons o1981I0,
    o1981I1, o1981F0, o1981F1.
  snapshot_sha256: 237a5948b227cdd37fd3f7ef4c94a47ed22866fb6236567c1131395216ae638d
  support: supports
  summary: The two sets of icons for BNA5 (YLR231C) both list cytoplasm and nucleus.
    The page attributes localization to Huh et al.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-gfp-bna4
  kind: database
  reference: SGD:S000000194
  locator: Yeast GFP ORF page for YBL098W, heading and localization icons o1925I0,
    o1925F0.
  snapshot_sha256: 857a2ee5526f612a52535559d4506a53aedeec1ed5576780c1d0452a8265d2ad
  support: supports
  summary: The two sets of icons for BNA4 (YBL098W) both list mitochondrion. The page
    attributes localization to Huh et al.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-assembly-definition
  kind: database
  reference: GO:0097268
  locator: QuickGO results[0], id, name, aspect and definition.text.
  snapshot_sha256: 6795b83ba34e4806b783a9b6f6828d3ee83b31fd1ff9414574ff87a8a877de28
  support: supports
  summary: GO:0097268 denotes a cytoophidium, a filamentous assembly of metabolic
    enzymes without a bounding membrane. This is a cellular component.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-assembly
  kind: primary_source
  reference: PMID:39836171
  locator: Methods, Yeast strains and plasmids. Figure 5E legend, control and mutant
    reporters. / Results, Glt1 cytoophidium disruption alleviates non-quiescence and
    restores NAD synthesis, text discussing Figure 5E and G–K.
  snapshot_sha256: f9222d06efbe71dcddd440f305a1bae34af2e6af3ceb9f0ccd75ba68712306a7
  support: supports
  summary: The authors identify BY4741 as the S288c-derived background. The control
    included Bna5-mTagBFP, Glt1-mCherry and Ura7-mGFP. They distinguish the one-day
    diauxic phase from the five-day stationary phase. The authors report Bna5 structures
    in the tagged control at five days and describe adjacency to other fluorescent
    assemblies. The fraction of positive cells changed in the mutant comparisons.
    The imaging does not measure kynureninase activity.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-assembly-limit
  kind: primary_source
  reference: PMID:39836171
  locator: Discussion, Metabolic cell biology, first paragraph.
  snapshot_sha256: f9222d06efbe71dcddd440f305a1bae34af2e6af3ceb9f0ccd75ba68712306a7
  support: supports
  summary: The authors describe a negative correlation of Bna5 assemblies with NAD
    levels. Their proposal that assembly affects Bna5 activity is a mechanistic interpretation.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-assembly-code
  kind: database
  reference: UniProtKB:Q05979
  locator: '#/uniProtKBCrossReferences/34, properties and evidences.'
  snapshot_sha256: 281e509a9975d630de6ac4dfdce42013ced0d9581b63625e7db2241da4951c6a
  support: supports
  summary: The SGD direct assay annotation to GO:0097268 in Q05979 cites PMID 39836171
    and carries ECO:0000314. This is the same study as the imaging result.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-microscopy-model
  kind: database
  reference: gomodel:YeastPathways_PWY-5651
  locator: YeastPathways_PWY-5651.json, facts 32 and 44 (zero-based) and their endpoint
    types.
  snapshot_sha256: 7a6999245e9265f2167d6e47c7565adb17433ad26611f1a877dc79564279523b
  support: supports
  summary: The source places the Bna4 activity in cytosol. The graph retains the independently
    supported outer membrane localization of its protein. The Bna7 part-of statement
    lacks a linked evidence individual. The model also includes a separate historical
    activity attributed to Bna3.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-bna5-index
  kind: primary_source
  reference: PMID:12062417
  locator: 'Europe PMC core JSON, #/resultList/result/0/abstractText, BNA5 and BNA6.'
  snapshot_sha256: 0a29b7b4c1f38ed2c0963a40035aa540c96ea825d9ab50abb356c8ef197881ef
  support: supports
  summary: The abstract assigns kynureninase to YLR231C. The substrate form and extract
    comparison are documented in the separately identified article.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-ion-assignment
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC9513677.1/MSB-18-e11186-s005.xlsx
  locator: Dataset EV4, ions A140:I140 and annotation A175:J175. Match ionIdx 139
    to intensities row 140.
  snapshot_sha256: ad74ae96803ed14c5e2ae6b8267380d5ae70b3386817373cc475534fc483dc5e
  support: supports
  summary: The top assignment for m/z 223.07222 is 3-hydroxy-L-kynurenine. The annotation
    sheet also lists 5-hydroxykynurenine. The ion signal does not distinguish those
    positional isomers or establish stereochemistry.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-injections
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC9513677.1/MSB-18-e11186-s005.xlsx
  locator: Dataset EV4, injections rows 687–688, 851–852, 968–969, 1595–1596, 1784–1785
    and 1942–1943. Match dsIdx to intensities ZM:ZN, AFU:AFV, AKH:AKI, BIK:BIL, BPR:BPS
    and BVT:BVU, rows 1 and 140.
  snapshot_sha256: ad74ae96803ed14c5e2ae6b8267380d5ae70b3386817373cc475534fc483dc5e
  support: supports
  summary: The glucose and oleate BNA4 deletion entries each represent three sample
    names, each with two injections. The twelve raw signal columns are not twelve
    independent cultures.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: kyn-kynurenine-image
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5610271.1/41598_2017_12392_Fig2_HTML.jpg
  locator: Figure 2, panels B and C, wild type and bna2Δ.
  snapshot_sha256: 7406770fb71a396b484ad378a4ed73a43a23063d7c8f3209be660cb01c07d9db
  support: supports
  summary: Both bna2Δ bars lie well below wild type. The exact relative values are
    reported in the Figure 2 legend. This image and the cited article are one experiment.
  accessed_at: '2026-12-20T14:27:27.728749Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Budding yeast Bna2, Bna7, Bna4, Bna5 and Bna1 connect tryptophan to the
    ring-opened semialdehyde. The graph distinguishes changes in four transcripts
    from changes in three tagged enzymes. Both the Bna1 metal assignment and the Bna4
    membrane orientation remain open.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
  evidence_ids:
  - native
  - kyn-atlas-design
  - kyn-atlas-locations
  - kyn-atlas-reporters
  - kyn-atlas-limits
  - kyn-kmo-text
  - kyn-kmo-design
  - kyn-kmo-reference
  - kyn-spectrum
  - kyn-4j33
  - kyn-4j34
  - kyn-5x6r
  - kyn-kmo-index
  - kyn-peroxisome-study
  - kyn-bna4-inventory
  - kyn-bna4-pool
  - kyn-peroxisome-code
  - kyn-tryptophan-method
  - kyn-pool-reference
  - kyn-early-pools
  - kyn-late-pools
  - kyn-kynurenine
  - kyn-bna4-kynurenine
  - kyn-kynurenine-regulators
  - kyn-hydroxy-pools
  - kyn-pool-context
  - kyn-bna7
  - kyn-bna3
  - kyn-iron
  - kyn-heme
  - kyn-plp
  - kyn-bna1-gene
  - kyn-bna2-gene
  - kyn-bna4-gene
  - kyn-bna5-gene
  - kyn-bna1
  - kyn-bna2
  - kyn-bna4
  - kyn-bna5
  - kyn-rpd3
  - kyn-mac1
  - kyn-hst1
  - kyn-qpcr-design
  - kyn-qpcr-1
  - kyn-qpcr-2
  - kyn-qpcr-4
  - kyn-qpcr-5
  - kyn-bars-1-2
  - kyn-bars-4-5
  - kyn-rna-seq
  - kyn-rna-1-2
  - kyn-rna-4-5
  - kyn-rna-index
  - kyn-chip-2019
  - kyn-mac1-chip
  - kyn-chip-2022
  - kyn-rpd3-chip
  - kyn-chip-seq
  - kyn-ageing
  - kyn-northern
  - kyn-ageing-bna5
  - kyn-protein-design
  - kyn-bna1-bna2-blots
  - kyn-bna5-blot
  - kyn-gfp-design
  - kyn-gfp-bna1
  - kyn-gfp-bna5
  - kyn-gfp-bna4
  - kyn-assembly-definition
  - kyn-assembly
  - kyn-assembly-limit
  - kyn-assembly-code
  - kyn-microscopy-model
  - kyn-bna5-index
  - kyn-ion-assignment
  - kyn-injections
  - kyn-kynurenine-image
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Two studies report higher BNA1, BNA2, BNA4 and BNA5 RNA after loss of Hst1.
    Mac1 loss also increased these transcripts, whereas Rpd3 loss decreased them.
    The BNA2 promoter comparisons support chromatin association. A distinct deletion
    screen found more free tryptophan after loss of Bna4, Bna5 or Bna7. This does
    not specify flux or the location of the affected reaction. Checked 47 source facts,
    including the Bna7 membership assertion without a linked evidence individual.
    All five directional equations and 24 native material roles balance after accounting
    for protonation at the Bna1 product. The three Bna4 deposits agree with the supplement
    at Ala394. Two reporter surveys, a peroxisome inventory and a stationary-phase
    study distinguish condition-dependent location from catalytic activity.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
  evidence_ids:
  - native
  - kyn-atlas-design
  - kyn-atlas-locations
  - kyn-atlas-reporters
  - kyn-atlas-limits
  - kyn-kmo-text
  - kyn-kmo-design
  - kyn-kmo-reference
  - kyn-spectrum
  - kyn-4j33
  - kyn-4j34
  - kyn-5x6r
  - kyn-kmo-index
  - kyn-peroxisome-study
  - kyn-bna4-inventory
  - kyn-bna4-pool
  - kyn-peroxisome-code
  - kyn-tryptophan-method
  - kyn-pool-reference
  - kyn-early-pools
  - kyn-late-pools
  - kyn-kynurenine
  - kyn-bna4-kynurenine
  - kyn-kynurenine-regulators
  - kyn-hydroxy-pools
  - kyn-pool-context
  - kyn-bna7
  - kyn-bna3
  - kyn-iron
  - kyn-heme
  - kyn-plp
  - kyn-bna1-gene
  - kyn-bna2-gene
  - kyn-bna4-gene
  - kyn-bna5-gene
  - kyn-bna1
  - kyn-bna2
  - kyn-bna4
  - kyn-bna5
  - kyn-rpd3
  - kyn-mac1
  - kyn-hst1
  - kyn-qpcr-design
  - kyn-qpcr-1
  - kyn-qpcr-2
  - kyn-qpcr-4
  - kyn-qpcr-5
  - kyn-bars-1-2
  - kyn-bars-4-5
  - kyn-rna-seq
  - kyn-rna-1-2
  - kyn-rna-4-5
  - kyn-rna-index
  - kyn-chip-2019
  - kyn-mac1-chip
  - kyn-chip-2022
  - kyn-rpd3-chip
  - kyn-chip-seq
  - kyn-ageing
  - kyn-northern
  - kyn-ageing-bna5
  - kyn-protein-design
  - kyn-bna1-bna2-blots
  - kyn-bna5-blot
  - kyn-gfp-design
  - kyn-gfp-bna1
  - kyn-gfp-bna5
  - kyn-gfp-bna4
  - kyn-assembly-definition
  - kyn-assembly
  - kyn-assembly-limit
  - kyn-assembly-code
  - kyn-microscopy-model
  - kyn-bna5-index
  - kyn-ion-assignment
  - kyn-injections
  - kyn-kynurenine-image
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: unknown
  summary: The Bna5 substrate finding stays resolved for the original extract evidence.
    Keep the two minor findings open. The additional data distinguish the Bna1 sequence
    and metal questions and broaden Bna4 localization without establishing transport.
    The four cytosolic reaction placements, two proposed material transfers and three
    cofactor assignments are predictions. The Bna5 substrate finding remains resolved
    within the separate limits of the W303-derived extract and S288C fraction.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
  evidence_ids:
  - native
  - kyn-atlas-design
  - kyn-atlas-locations
  - kyn-atlas-reporters
  - kyn-atlas-limits
  - kyn-kmo-text
  - kyn-kmo-design
  - kyn-kmo-reference
  - kyn-spectrum
  - kyn-4j33
  - kyn-4j34
  - kyn-5x6r
  - kyn-kmo-index
  - kyn-peroxisome-study
  - kyn-bna4-inventory
  - kyn-bna4-pool
  - kyn-peroxisome-code
  - kyn-tryptophan-method
  - kyn-pool-reference
  - kyn-early-pools
  - kyn-late-pools
  - kyn-kynurenine
  - kyn-bna4-kynurenine
  - kyn-kynurenine-regulators
  - kyn-hydroxy-pools
  - kyn-pool-context
  - kyn-bna7
  - kyn-bna3
  - kyn-iron
  - kyn-heme
  - kyn-plp
  - kyn-bna1-gene
  - kyn-bna2-gene
  - kyn-bna4-gene
  - kyn-bna5-gene
  - kyn-bna1
  - kyn-bna2
  - kyn-bna4
  - kyn-bna5
  - kyn-rpd3
  - kyn-mac1
  - kyn-hst1
  - kyn-qpcr-design
  - kyn-qpcr-1
  - kyn-qpcr-2
  - kyn-qpcr-4
  - kyn-qpcr-5
  - kyn-bars-1-2
  - kyn-bars-4-5
  - kyn-rna-seq
  - kyn-rna-1-2
  - kyn-rna-4-5
  - kyn-rna-index
  - kyn-chip-2019
  - kyn-mac1-chip
  - kyn-chip-2022
  - kyn-rpd3-chip
  - kyn-chip-seq
  - kyn-ageing
  - kyn-northern
  - kyn-ageing-bna5
  - kyn-protein-design
  - kyn-bna1-bna2-blots
  - kyn-bna5-blot
  - kyn-gfp-design
  - kyn-gfp-bna1
  - kyn-gfp-bna5
  - kyn-gfp-bna4
  - kyn-assembly-definition
  - kyn-assembly
  - kyn-assembly-limit
  - kyn-assembly-code
  - kyn-microscopy-model
  - kyn-bna5-index
  - kyn-ion-assignment
  - kyn-injections
  - kyn-kynurenine-image
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
  evidence_ids:
  - projection
findings:
- finding_id: bna5-substrate
  issue_key: l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde-20261212-bna5-substrate
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Available Bna5 extract assays are integrated with their experimental limits
  description: The W303-derived extract links BNA5 to turnover of racemic hydroxykynurenine.
    An S288C fraction separately converted the L substrate and responded to supplemental
    pyridoxal phosphate. The locus records agree on YLR231C. They cannot identify
    the protein in the historical peak, establish D-substrate turnover or measure
    native cofactor occupancy.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
  field_paths:
  - mechanistic_edges[id=edge-037]
  - mechanistic_edges[id=yeast-bna5-gene-product]
  evidence_ids:
  - native
  - predecessor
  - source-bindings
  - bna5-extract
  - s288c-bna5-preparation
  - s288c-bna5-enrichment
  - s288c-bna5-kinetics-plp
  - kyn-bna5-gene
  - kyn-bna5
  - kyn-bna5-index
  normalization_reason: The previously resolved gene-specific extract assignment is
    retained; the second preparation establishes complementary material and cofactor
    observations.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
    role: maintained pathway record
  disposition_reason: The predecessor had already resolved the omitted extract evidence;
    the new work preserves the exact finding status and limitations.
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001105Z-kynurenine-yeast-causal-graph
    finding_id: bna5-substrate
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T011523Z-bna5-substrate-evidence-followup
    finding_id: bna5-substrate
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-kynurenine-bna5-s288c-activity-fraction
    finding_id: bna5-substrate
- finding_id: bna1-structural-allele
  issue_key: l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde-20261212-bna1-structural-allele
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The yeast rescue cosmid encodes Gly47 and both chains of the nickel-bound
    1ZVF construct contain Asp47
  description: The sequenced αS288C rescue donor cosmid encodes all 177 residues of
    P47096, including Gly47. Both chains of 1ZVF contain Asp47. Its nickel was measured
    after nickel-affinity purification. Neither the Fe(II) annotation nor the tagged
    protein measurements identify the metal in the native enzyme. The crystal clone
    donor and origin of Asp47 remain unclear.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
  field_paths:
  - mechanistic_edges[edge-012]
  - mechanistic_edges[edge-013]
  - mechanistic_edges[edge-028]
  - mechanistic_edges[cofactor-aad2d86e86e3]
  - mechanistic_edges[id=yeast-bna1-gene-product]
  - mechanistic_edges[id=yeast-hst1-bna1-protein]
  - mechanistic_edges[id=yeast-rpd3-bna1-protein]
  evidence_ids:
  - native
  - bna1-extract
  - cosmid-sequencing
  - cosmid-record
  - bna1-crystal
  - predecessor
  - kyn-iron
  - kyn-bna1
  - kyn-bna1-gene
  - kyn-gfp-bna1
  - kyn-bna1-bna2-blots
  normalization_reason: A sequenced parent cosmid, a deletion/rescue assay, a coordinate
    difference and a metal measurement in a nickel-purified sample support different
    claims.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001105Z-kynurenine-yeast-causal-graph
    finding_id: bna1-structural-allele
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T011523Z-bna5-substrate-evidence-followup
    finding_id: bna1-structural-allele
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-kynurenine-bna5-s288c-activity-fraction
    finding_id: bna1-structural-allele
  disposition_reason: The functional clone donor is identified and the crystal discrepancy
    is verified at residue level. The structural allele donor and native metal requirement
    remain open.
- finding_id: bna4-compartment
  issue_key: l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde-20261212-bna4-compartment
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Native organelle and protease data support Bna4 outer-membrane localization
    while its catalytic face remains unresolved
  description: Fractionation, peptide identification and protease accessibility support
    mitochondrial outer membrane localization. A separate N-terminal reporter localized
    to mitochondria and peroxisomes, including a native promoter check in oleate.
    Imaging grouped the peroxisome membrane with its periphery. Neither whole-cell
    metabolite changes nor the three truncated structures identify the catalytic face
    or the route of substrate entry and product release.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
  field_paths:
  - mechanistic_edges[edge-015]
  - mechanistic_edges[location-815c04a28bf2]
  - mechanistic_edges[bna7-to-bna4]
  - mechanistic_edges[bna4-to-bna5]
  - mechanistic_edges[id=yeast-bna4-mitochondrion]
  - mechanistic_edges[id=yeast-bna4-peroxisome]
  - mechanistic_edges[id=cofactor-cdba6ef334fc]
  - mechanistic_edges[id=edge-005]
  - mechanistic_edges[id=edge-038]
  evidence_ids:
  - native
  - native-kmo
  - fraction-markers
  - outer-proteomics
  - accessibility-data
  - accessibility-method
  - predecessor
  - kyn-peroxisome-study
  - kyn-bna4-inventory
  - kyn-atlas-reporters
  - kyn-gfp-bna4
  - kyn-bna4-pool
  - kyn-ion-assignment
  - kyn-bna4-kynurenine
  - kyn-kmo-design
  - kyn-5x6r
  normalization_reason: Mitochondrial activity, outer-membrane protein identification
    and intact-organelle protease response are separately supported. Cluster 4 gives
    no site-specific orientation.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001105Z-kynurenine-yeast-causal-graph
    finding_id: bna4-compartment
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T011523Z-bna5-substrate-evidence-followup
    finding_id: bna4-compartment
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-kynurenine-bna5-s288c-activity-fraction
    finding_id: bna4-compartment
  disposition_reason: The new assays narrow the compartment evidence to native organelle
    activity and protein-level accessibility. Neither the physiological catalytic
    face nor metabolite transport is experimentally localized.
actions:
- action_id: resolve-bna1-structural-allele
  description: Check the original 1ZVF insert or donor record for the source of Asp47.
    Seek native yeast metal measurements or iron dependence with a verified Gly47
    preparation. Preserve the separate W303 extract and donor-cosmid evidence.
  finding_ids:
  - bna1-structural-allele
  target_ids:
  - gomodel:YeastPathways_PWY-5651
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
    role: maintained pathway record
  acceptance_checks:
  - Resolve the exact enzyme/substrate or compartment question with inspected primary
    evidence.
  - Identify donor, expression host, tag, mutation/truncation and assay conditions.
  - Separate negative assays, genetic requirement, extract activity, purified turnover
    and structural models.
- action_id: resolve-bna4-compartment
  description: Seek direct evidence for the orientation of the catalytic domain of
    full-length yeast Bna4. Distinguish the two organelles, tag positions and carbon
    sources. Require independent evidence for kynurenine access and 3-hydroxykynurenine
    passage before assigning a material transfer.
  finding_ids:
  - bna4-compartment
  target_ids:
  - gomodel:YeastPathways_PWY-5651
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
    role: maintained pathway record
  acceptance_checks:
  - Resolve the exact enzyme/substrate or compartment question with inspected primary
    evidence.
  - Identify donor, expression host, tag, mutation/truncation and assay conditions.
  - Separate negative assays, genetic requirement, extract activity, purified turnover
    and structural models.
limitations:
- The Bna2 and Bna7 primary abstracts leave preparation details open. Bna3 transamination
  is a similarity annotation. The obsolete Bna3 formamidase step is excluded.
- The Bna5 extract comparison used a racemic substrate. The separate L-substrate fraction
  was not sequence-identified. PLP supplementation and the tagged Bna5 assemblies
  do not establish native cofactor occupancy or control of reaction rate.
- The Bna4 paper and sequence evidence disagree at the truncation boundary. The supplement
  and deposited sequences support retention of Ala394 in the design. The coordinates
  stop earlier. The exact terminal residue and tag of the activity preparation remain
  unverified.
- The Bna4 signal in the deletion metabolome is compatible with two positional isomers.
  The reporter and proteomics studies do not establish the route between organelles
  or the location of catalysis.
- Measurements of RNA, epitope-tagged proteins and metabolite pools differ in medium
  and growth stage. Mac1 was overexpressed for ChIP. Chromatin enrichment at BNA2
  does not establish direct binding at other genes.
- The 2019 promoter comparisons use the text and legends of selected article pages.
  The Bna5 assembly comparison uses the authors’ description of the images. Article,
  figure, supplement and database records that refer to one assay count as one experiment.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T214147Z-kynurenine-bna5-s288c-activity-fraction
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The W303-derived extract and the S288C fraction answer different questions about
  Bna5. The separate transcript and tagged-protein measurements do not establish Bna4
  orientation or the metal bound by native Bna1.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
