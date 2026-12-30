# Scientific successor review of epoxysqualene biosynthesis

- Review: 20261220T064742Z-yeast-erg9-and-erg1-oxygen-responses
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-20T06:47:38.145371Z
- Finished UTC: 2026-12-20T06:47:42.800012Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Erg9 forms squalene through presqualene diphosphate. Erg1 uses squalene and oxygen. RNA, recovered activity and protein distribution responded differently across the yeast studies. The immediate electron donor to Erg1 remains unresolved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d43be58d4df23bb77e2734c4fa28136b65197f7e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-5670-1 | data/pathways/epoxysqualene-biosynthesis.yaml | maintained | epoxysqualene biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/kgx | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY-5670-1 | 8448 passed, 3 skipped, 22 warnings in 8875.89s (2:27:55) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-5670-1 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY-5670-1.

Erg9 forms squalene through presqualene diphosphate. Erg1 uses squalene and oxygen. RNA, recovered activity and protein distribution responded differently across the yeast studies. The immediate electron donor to Erg1 remains unresolved.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY-5670-1.

The two partial reactions sum to the NADPH equation. The 6:1 assay product ratio describes accumulation. NCBI Gene and UniProt link each S288C locus to its RNA and protein. Five location edges distinguish tagged proteins from native membrane and lipid-particle assignments. The 1999 abstract reports less ERG9 expression without oxygen. The later arrays show more ERG9 RNA in the anaerobic steady state. Matched probe sets in the deposited matrix confirm the group comparison. ERG1 sample ranges overlap. The JM43 time course distinguishes the response to oxygen withdrawal from recovery.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: gomodel:YeastPathways_PWY-5670-1.

Keep the Erg1 carrier finding open. The reductase class equation, common RNA response and restoration of activity on fraction mixing do not identify a physiological electron donor.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-5670-1.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### erg1-redox-partner: The immediate donor of electrons to yeast Erg1 remains unidentified

major / open / confirmed; issue key: epoxysqualene-yeast-20261212-erg1-donor.

Yeast particulate assays support oxygen-dependent epoxidation. The model supplies distinct generic redox endpoints. Rhea represents oxidation of a protein-bound reduced FMN group and releases a proton. It does not select a yeast accession. The predicted FAD cofactor on Erg1 is a separate question. The JM43 glucose cluster includes ERG1, NCP1 and CYB5, but common transcript behavior does not establish direct transfer.

Disposition: Keep the immediate donor open. The new degradation and localization evidence does not determine which carrier supplies reducing equivalents during epoxidation.

## Recommended Actions And Acceptance Checks

### resolve-erg1-redox-partner

Retain the formal donor and acceptor until a matched yeast source identifies the immediate carrier during squalene epoxidation. Check the exact protein forms, redox states, proton accounting and experimental readout. Keep oxygen effects on RNA, protein turnover and recovered activity distinct.

- Verify exact yeast protein, construct, donor redox states, coefficients and assay conditions against inspected primary evidence.
- Regenerate projections, pass required checks and save a successor scientific assessment preserving this review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/epoxysqualene-biosynthesis.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 46 top-level edges and 37 references. The two partial reactions sum to the NADPH equation. The 6:1 assay product ratio describes accumulation. NCBI Gene and UniProt link each S288C locus to its RNA and protein. Five location edges distinguish tagged proteins from native membrane and lipid-particle assignments. |
| predecessor | reviews/structured/20261218T112621Z-yeast-erg1-turnover-and-oxygen/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Keep the Erg1 carrier finding open. The reductase class equation, common RNA response and restoration of activity on fraction mixing do not identify a physiological electron donor. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY-5670-1; .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-projection-reading.json and .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. The source mappings are unchanged. The primary and auxiliary source files are distinguished by their checksums. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-cohort-1220-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The two partial reactions sum to the NADPH equation. The 6:1 assay product ratio describes accumulation. NCBI Gene and UniProt link each S288C locus to its RNA and protein. Five location edges distinguish tagged proteins from native membrane and lipid-particle assignments. |
| lk2g12-particulate | PMID:6348021 https://pmc.ncbi.nlm.nih.gov/articles/PMC217714/; Printed pp. 488–492, especially Figs. 2 and 3 and Tables 1 and 2. All five original scan images visually inspected. | supports | LK2G12 total particulate converted endogenous labeled squalene to 2,3-oxidosqualene without added squalene. Fig. 3 gives an apparent oxygen Km of 0.38% by volume; competing particulate oxygen use limits attribution. Table 1 recovered activity in the operational 15,000 and 100,000 × g pellets under both conditions. No localized mitochondrial Erg1 protein or donor identity follows. |
| coupled-fpp | PMID:3307781 https://pubmed.ncbi.nlm.nih.gov/3307781/; Original NLM author abstract only, single-record E-utilities XML. | supports | The microsomal route starting with labeled farnesyl diphosphate yielded squalene, epoxide and lanosterol with NADPH preferred to NADH. This coupled readout has a different scope from a squalene-substrate assay. |
| cpr-complementation | PMID:9661017 https://pmc.ncbi.nlm.nih.gov/articles/PMC105679/; Original full article, Methods and Tables 2 and 4 and Fig. 4. | context_only | JL20 compared with JL20D and the CPR, CYP51 and fusion transformants. Whole-cell ergosterol and cell-free [2-14C]mevalonate incorporation into ergosterol cover several enzymes. The separate microsomal substrate assay isolates CYP51 demethylation. The authors infer complementation of several monooxygenases; the measurements leave the Erg1 donor assignment open. |
| purified-cyp51 | PMID:10622712 https://doi.org/10.1016/S0014-5793(99)01548-3; Original publisher PDF, pp. 284–287, §§2.4–2.6, 3.2 and Fig. 3. | context_only | Purified yeast redox proteins supported 14-demethylation of 24-methylene-24,25-dihydrolanosterol by Candida albicans CYP51. Erg1 and squalene lay outside the reconstitution. |
| cellular-pools | PMID:37440478 https://pmc.ncbi.nlm.nih.gov/articles/PMC10471228/; Original PMC full article, strains and media, neutral lipid analysis and Fig. 5B. | context_only | S. cerevisiae CYB5/NCR1 genetics changes squalene, lanosterol and ergosterol pools. The double mutant has less squalene than wild type or either single mutant. The cellular pool comparison cannot distinguish Erg9 synthesis, Erg1 utilization or compensatory sterol regulation. |
| erg1-fad-table | PMID:8358382; Printed p. 350, Table I, yeast microsomal activity by added cofactor, and p. 351, Discussion of the proposed tightly bound FAD. | supports | The washed yeast microsomes produced 2,3-oxidosqualene at 21.06 pmol/mg/min with NADPH alone and 27.64 with NADPH plus FAD (76.2% and 100% of the standard assay). FAD alone gave 0.54, and no added cofactor gave 0.23 pmol/mg/min. The authors proposed tight FAD binding to explain activity without added FAD. They assayed microsomal turnover and did not measure flavin occupancy on isolated Erg1. |
| erg1-fad-inference | UniProtKB:P32476; Reviewed COFACTOR comment, FAD, provenance ECO:0000250 and Q14534. | supports | The reviewed yeast entry assigns FAD (CHEBI:57692) by sequence similarity (ECO:0000250) to human Q14534. |
| erg9-label-accounting | PMID:8157649; p. 11202, Scheme 1 and both initial velocity assays. Table I and Discussion, p. 11207. | supports | Tritium release reports formation of presqualene diphosphate. Label in separated squalene reports the overall reaction. The assays have different NADPH responses and do not directly measure net proton uptake. |
| erg9-condensation | RHEA:22672; RHEA:22673, equation, 22672_L and 22672_R. | supports | Two farnesyl diphosphates supply presqualene diphosphate and diphosphate. The balanced ionic equation lacks a separate proton product. The radiochemical paper shows H+ release in its first step. |
| erg9-reduction | RHEA:22232; RHEA:22233, equation, 22232_L and 22232_R. | supports | The second step consumes the same presqualene diphosphate, NADPH and a proton. Both Rhea equations balance in the selected ionic forms. |
| oxygen-exposure | PMID:6348021; Printed pp. 488–491, LK2G12 preparation, Figs. 1–3 and Tables 1–2. | supports | The authors exposed cells to different gases and measured recovered activity. A different assay varied oxygen in the particulate preparation. The response of cells was sensitive to cycloheximide. |
| fpp-sterol-series | PMID:3307781; Indexed abstract, substrate, cofactor comparison, products and closing sentence. | supports | FPP yielded squalene, epoxide and lanosterol in microsomes. The authors report no direct inhibition of activity by lanosterol or ergosterol in that assay. The assay does not test regulated loss of Erg1 protein. |
| epoxide-nucleotides | PMID:8358382; pp. 349–351, standard assay, Figs. 1 and 4, Table I. | supports | The authors measured conversion of added squalene. The NADPH-alone row lists 1 mM, while the standard Methods list 3 mM. The combined rows do not repeat the concentrations. NADH with FAD gave very little activity. |
| fraction-rescue | PMID:9450962; Retained PMC text, Tables 2 and 3, Results following Table 3 and Discussion on reductase. | supports | Only the combined W303 [pAF22] particles and KLN microsomes restored activity in the complementation comparison. The Discussion calls the donor wild type. Table 3 and the corresponding Results identify an overproducer. No electron carrier was isolated. |
| erg1-endogenous-chase | PMID:23898401; Figs. 1B–C and 3, pp. 3–7, strain and SILAC methods on p. 13. | supports | The SILAC analysis measured steady-state abundance in BY4742 derivatives. The chase measured endogenous protein turnover. Deleting DOA10, UBC7 or UBC6 impaired the loss of Erg1. |
| erg1-feedback | PMID:23898401; Figs. 3B–H, legend and Results on pp. 5–7. | supports | Sterol synthesis perturbations altered turnover. The authors favor lanosterol as the signal. The graph labels this assignment as predicted and makes no assertion of direct binding. |
| erg1-lipid-response | PMID:36368908; Figs. 2A–D and 3C, F, pp. 4–6. Discussion on p. 11 and strain methods on p. 14. | supports | In W303-derived ole1-20 cells the accelerated loss of Erg1 depended on Doa10 and Ubc7. Loss of Ubc6 did not stabilize Erg1. The tagged proteins and the differential solubilization data address distinct questions. |
| reference-doa10 | UniProtKB:P40318; UniProtKB 2026_04, results[0], gene, locus, organism, SGD, function and comments[5]. | supports | SSM4 and DOA10 denote YIL030C. The reviewed reference assigns the E3 to the ER membrane. |
| reference-ubc7 | UniProtKB:Q02159; UniProtKB 2026_04, results[1], gene, locus, organism, SGD, function and comments[5]. | supports | The reviewed entry links Ubc7 to YMR022W. Its curated location note describes anchoring through Cue1. |
| reference-ubc6 | UniProtKB:P33296; UniProtKB 2026_04, results[2], gene, locus, organism, SGD, function and comments[4]. | supports | The reviewed entry links Ubc6 to YER100W and reports the ER membrane location with experimental evidence. |
| foresti-strains | DOI:10.7554/eLife.00953.013; Supplementary file 1A, A4:B7, A10:B11, A14:B15, A17:B17 and A19:B19. | supports | The table lists multiple backgrounds. The lys2Δ0 strains yPC5447, yPC5448 and yPC5928 carry the DOA10, UBC6 and UBC7 disruptions, respectively. Other rows list disruptions in different backgrounds. The table does not assign each strain to an immunoblot lane. |
| yeast-model-facts | gomodel:YeastPathways_PWY-5670-1; GO-CAM JSON, facts 0–23 and corresponding individuals, evidence, source and with fields. | supports | All 21 retained facts reference the upstream yeast pathway through GO_REF:0000123. The two generic redox individuals have distinct identifiers and the same chemical entity type. The three rule-based cytosolic location facts do not specify an experimental compartment. |
| synthase-condensation | RHEA:22672; Rhea 142 RDF, 22673 rh:equation, 22672_L and 22672_R, contains2 and contains1 participants. | supports | Two farnesyl diphosphates yield presqualene diphosphate and one diphosphate. The selected ionic forms balance. This is the first of two linked activities. |
| synthase-reduction | RHEA:22232; Rhea 142 RDF, 22233 rh:equation, 22232_L and 22232_R, contains1 participants. | supports | Reduction consumes the intermediate, a proton and NADPH. It yields squalene, a second diphosphate and NADP. This equation is separate from the NADH alternative. |
| synthase-net | RHEA:32295; Rhea 142 RDF, 32296 rh:equation and 32295_L and 32295_R, rh:contains2 for Compound_1582 and Compound_2106. | supports | The combined reaction consumes two farnesyl diphosphates, NADPH and one proton. It yields one squalene, two diphosphates and NADP. Adding 22673 to 22233 cancels one presqualene diphosphate and reproduces each coefficient. |
| synthase-nadh-comparison | RHEA:32299; Rhea 142 RDF, 32300 rh:equation and 32299_L and 32299_R, rh:contains1 for the two nicotinamide cofactors. | supports | The separate net reaction consumes NADH (CHEBI:57945) and returns NAD (CHEBI:57540). It leaves the carbon substrate and both diphosphate coefficients unchanged. Its existence does not identify the nucleotide in a given preparation. |
| reductase-flavin-accounting | RHEA:25282; Rhea 142 RDF, 25283 rh:equation and 25282_L and 25282_R, rh:contains1 and participant compound links. / Rhea 142 RDF, 25283 rh:equation and Compound_11964 and Compound_11965, rh:reactivePart, rh:formula, rh:charge and rh:chebi. | supports | The reductase equation consumes squalene and dioxygen and produces (S)-2,3-epoxysqualene and water. It also produces a proton. Its protein substrates refer to a reductase class, without a particular yeast sequence. The reduced protein carries an FMNH₂ group (CHEBI:57618, charge −2). The oxidized form carries FMN (CHEBI:58210, charge −3). Their formulas differ by three hydrogens. One proton is released in this convention. This comparison does not assign free FMN to the yeast reaction. |
| erg9-yeast-identity | UniProtKB:P29704; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/18, #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/41 / #/uniProtKBCrossReferences/5, #/uniProtKBCrossReferences/18, #/uniProtKBCrossReferences/21 / #/comments/1/reaction, #/comments/2/reaction / #/comments/6/subcellularLocations/0, #/uniProtKBCrossReferences/37 / #/comments/3/cofactors/0 / #/comments/7/texts/0 | supports | The reviewed S288C entry links ERG9 (YHR190W, GeneID 856597) to SGD:S000001233 and the 444-residue protein. Its activity cross-reference is GO:0051996. This identifies the reference sequence, independently of the material used in the assay. The reference protein entry cross-references RefSeq NP_012060.1 with nucleotide sequence NM_001179321.1, GeneID 856597 and SGD:S000001233. The two net equations assign NADPH (RHEA:32295) and NADH (RHEA:32299) separately. Both comments cite the same two studies. These annotations are not independent measurements of nucleotide preference. UniProt places Erg9 at the ER membrane (SL-0097, GO:0005789) with ECO:0000269. Single-pass topology has a separate sequence-based code, ECO:0000255. The Mg²⁺ assignment points to CHEBI:18420 and to PMID:8323279 with ECO:0000269. The source describes soluble, C-terminally truncated synthase. The induction comment cites PMID:10209263 for a decrease under anaerobic conditions. This repeats the earlier report and supplies no independent comparison with the steady-state arrays. |
| erg1-yeast-identity | UniProtKB:P32476; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/18, #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/41 / #/uniProtKBCrossReferences/4, #/uniProtKBCrossReferences/18, #/uniProtKBCrossReferences/21 / #/comments/1/reaction, #/comments/1/reaction/evidences / #/comments/7/subcellularLocations/1, #/uniProtKBCrossReferences/38 / #/comments/7/subcellularLocations/2, #/uniProtKBCrossReferences/39 / #/comments/2/cofactors/0 | supports | The reviewed S288C entry links ERG1 (YGR175C, GeneID 853086) to SGD:S000003407 and the 496-residue protein. Its activity cross-reference is GO:0004506. This identifies the reference sequence, independently of the material used in the assay. The reference protein entry cross-references RefSeq NP_011691.1 with nucleotide sequence NM_001181304.1, GeneID 853086 and SGD:S000003407. The catalytic annotation cites RHEA:25282 with generic reduced and oxidized NADPH–hemoprotein reductase. The listed sources include the microsomal activity and fraction-mixing studies. The equation names no specific yeast reductase accession. The ER membrane location (SL-0097) cites PMID:9450962 with ECO:0000269. The multipass topology has ECO:0000305, a curator inference. The lipid droplet location (SL-0154, GO:0005811) cites PMID:9450962 with ECO:0000269. The source distinguishes protein distribution from activity. The cofactor field names FAD and cross-references CHEBI:57692. Its evidence is transferred by similarity. This annotation concerns the epoxidase and is separate from the flavin group of the annotated donor protein. |
| erg9-s288c-locus | Entrez:856597; Entrezgene_track-info/Gene-track, Entrezgene_type, Entrezgene_source/BioSource/BioSource_org and Entrezgene_gene/Gene-ref. / Entrezgene_locus/Gene-commentary, nested Gene-commentary_products, accession and version at the transcript and peptide levels. | supports | The protein-coding record for ERG9 has locus tag YHR190W, cross-reference SGD:S000001233 and organism taxon 559292. The record identifies the S288C locus used to name the gene. The ERG9 record links transcript NM_001179321.1 to protein NP_012060.1. These accessions describe the S288C reference. The expression studies used other yeast backgrounds. |
| erg1-s288c-locus | Entrez:853086; Entrezgene_track-info/Gene-track, Entrezgene_type, Entrezgene_source/BioSource/BioSource_org and Entrezgene_gene/Gene-ref. / Entrezgene_locus/Gene-commentary, nested Gene-commentary_products, accession and version at the transcript and peptide levels. | supports | The protein-coding record for ERG1 has locus tag YGR175C, cross-reference SGD:S000003407 and organism taxon 559292. The record identifies the S288C locus used to name the gene. The ERG1 record links transcript NM_001181304.1 to protein NP_011691.1. These accessions describe the S288C reference. The expression studies used other yeast backgrounds. |
| erg9-cloning | PMID:1807826; Europe PMC, #/resultList/result/0/abstractText. Complementation, expressed activity and reading frame. | supports | A yeast DNA fragment complemented erg9-1 and yielded synthase activity in E. coli. The sequence predicts 444 residues. Its hydrophobic C-terminal region suggests membrane association, without determining topology. |
| erg9-linkage | PMID:2068081; Europe PMC, #/resultList/result/0/abstractText. Linkage analysis, functional complementation and protein model. | supports | Yeast complementation, genetic linkage and enzyme activity in E. coli support the ERG9 assignment. The authors predict a 444-residue chain and discuss one or two possible membrane spans. |
| synthase-copurification | PMID:3805037; Europe PMC, #/resultList/result/0/abstractText. Partial purification, gel bands and activity comparison. | supports | Presqualene diphosphate and squalene synthesis co-purified from solubilized yeast microsomes. The major denatured band was about 53 kDa. A 47 kDa form was also present and the authors raised possible proteolysis. |
| synthase-product-comparison | PMID:3277535; Europe PMC, #/resultList/result/0/abstractText. Purified yeast enzyme and product comparison with crude microsomes. | supports | The purified yeast preparation contained a polypeptide of apparent mass 47 kDa and formed squalene via presqualene diphosphate. With reduced pyridine nucleotides, both the purified and microsomal preparations gave a 6:1 ratio of presqualene diphosphate to squalene. |
| synthase-truncated-monomer | PMID:8323279; Europe PMC, #/resultList/result/0/abstractText. Soluble protein, assembly state and reaction. | supports | The C-terminally truncated yeast synthase purified after expression in E. coli was monomeric. It converted farnesyl diphosphate to squalene through presqualene diphosphate in the presence of magnesium and NADPH. |
| erg-atlas-methods | DOI:10.1093/nar/gkt933; PDF pp. 1–2, Introduction on the yeast GFP library and Advanced search, item 1. | supports | The atlas scores the localization of C-terminal GFP fusions under their natural promoters. Fluorescence intensity is a separate measurement. The localization field allows a below-threshold call. |
| erg-atlas-rows | PMID:24150937; Sheet1, row 1 headers, A5229:B5229 and F5229, K5229, P5229, U5229, V5229, AA5229. / Sheet1, row 1 headers, A1444:B1444 and F1444, K1444, P1444, U1444, V1444, AA1444. / Sheet1, row 1 headers, A2624:B2624 and F2624, K2624, P2624, U2624, V2624, AA2624. / Sheet1, row 1 headers, A478:B478 and F478, K478, P478, U478, V478, AA478. | supports | ERG9 (YHR190W). The DTT, peroxide and starvation columns read cytosol. Control, Pup2-DAmP and MA3 read below threshold. SSM4 (YIL030C). Control, DTT, peroxide, starvation and MA3 read ER. The Pup2-DAmP column reads cytosol. UBC7 (YMR022W). The DTT, peroxide and starvation columns read cytosol. Control, Pup2-DAmP and MA3 read below threshold. ERG1 (YGR175C). All six calls include ER and punctate staining. The punctuation changes between columns. These calls alone do not establish the identity of the puncta. |
| erg9-promoter-abstract | PMID:10209263; Europe PMC, #/resultList/result/0/abstractText. Promoter screen and the anaerobic comparison. | supports | The authors report lower ERG9 expression under anaerobic conditions. Their screen used an ERG9–lacZ promoter fusion. The abstract does not specify the assay for every result, so this observation cannot be treated as an endogenous RNA measurement. |
| erg-steady-state | PMID:19804647; PMC2767370 HTML, section #sec17, paragraph 1 (direct p elements). / PMC2767370 HTML, section #sec18, paragraphs 1, 3 (direct p elements). / PMC2767370 HTML, section #sec9, paragraphs 2, 3 (direct p elements). | supports | The glucose-limited cultures used S. cerevisiae CEN.PK113-1A with ergosterol and Tween 80. The oxygen comparisons concern the feed gas. Microarrays compared steady states at five oxygen levels. Several samples came from the same cultures. The authors used RMA normalization and linear models and identified their series as GSE12442. The authors assign ERG9 and ERG1 to cluster 14. Transcript levels in this cluster were lower in all oxygen-containing conditions than in the anaerobic comparison. The intermediate-oxygen minimum belongs to cluster 3. |
| erg1-shift-and-recovery | PMID:16963631; PMC1563586 HTML, section #sec2, paragraphs 1, 2 (direct p elements). / PMC1563586 HTML, section #sec15, paragraphs 2, 3 (direct p elements). / PMC1563586 HTML, section #sec19, paragraph 3 (direct p elements). | supports | Wild-type S. cerevisiae JM43 was followed from an aerobic baseline through anaerobiosis and aerobic recovery in separate glucose and galactose experiments. The combined Cg17 and Cg18 discussion includes ERG1. These galactose groups showed delayed RNA induction after oxygen withdrawal. Many transcripts stayed high or increased further after reoxygenation. The passage does not assign a single recovery pattern to every gene. The glucose cluster Cd13 includes ERG1, CYB5 and NCP1. The group responded late after oxygen removal and rose further on reoxygenation. Shared RNA responses do not demonstrate electron transfer between their protein products. |
| erg-array-probe-identities | https://ftp.ncbi.nlm.nih.gov/geo/platforms/GPL2nnn/GPL2529/annot/GPL2529.annot.gz; GPL2529 annotation, header line 29, rows 3010 and 6643. ID, Gene symbol, Gene ID and Platform_ORF. | supports | Probe set 1772350_at links ERG1, 853086 and YGR175C. Set 1776061_at links ERG9, 856597 and YHR190W. These four fields distinguish the two probes on the mixed-species array. |
| erg-array-steady-state-values | https://ftp.ncbi.nlm.nih.gov/geo/series/GSE12nnn/GSE12442/matrix/GSE12442_series_matrix.txt.gz; GSE12442 matrix, lines 25–26, 32, 34, 45–46 and 57. Probe rows 1626 and 3567. Medians across 4, 4, 6, 4 and 4 sample columns grouped by the feed gas label. | supports | At 0, 0.5, 1, 2.8 and 20.9 percent oxygen, descriptive medians of deposited RMA values were 12.961, 11.991, 11.884, 11.685, 12.083 for ERG1 and 12.062, 11.063, 11.227, 11.144, 11.521 for ERG9. Air and anaerobic sample ranges overlap for ERG1. Repeated samples preclude treating all columns as independent cultures. |

## Limits And Additional Notes

- The curator performed this self-review. It carries no independent or human sign-off.
- The 1983 differential pellets do not establish mitochondrial Erg1 localization. Oxygen Km belongs to the crude particulate system, and its chromatography does not identify the product stereochemistry independently.
- The 1987 report was inspected as an author abstract. The full paper was not obtained and its coupled FPP assay cannot identify the immediate donor.
- The 1998 ER/lipid comparison and biochemical activity in a different LK2G12 preparation have distinct fractionation and strain contexts.
- The cited CPR and CYB5 experiments leave the identities and molecular stoichiometry behind the formal H2A/A pair unresolved.
- The washed microsomal activity response to FAD does not measure protein-bound flavin or the molecular identity and stoichiometry of the immediate electron donor.
- The 1998 evidence comes from retained article text, tables and figure captions. The figure images were not used for the new claims. Table 3 and the Results take precedence over conflicting wording in the Discussion.
- The yeast backgrounds and endpoints differ across studies. The Ubc6 results do not establish that a single variable caused the difference. Lanosterol as the feedback signal and individual FAD occupancy remain predictions.
- The 1987 and 1988 synthase purifications, the two 1991 cloning reports, the 1993 soluble construct and the 1999 promoter study are used at abstract scope. Apparent subunit mass does not resolve the native membrane assembly.
- The RNA studies use CEN.PK113-1A and JM43. Their results do not specify S288C expression levels. The 1999 abstract describes a promoter fusion but does not identify the assay used for every result. The source of the differing ERG9 responses remains uncertain.
- The GSE12442 medians describe deposited sample columns. Repeated sampling, the reported outlier exclusion and strain differences limit cross-study comparisons. The 2006 time-course claims use the main text. The supplemental archive could not be verified.
- LoQAtE reports C-terminal GFP fusions. A cytosolic score does not establish the site of a reaction. The ER and punctate categories do not establish a membrane topology or identify a lipid droplet.
- A reductase class with flavin reactive groups, a formal donor pair and direct evidence of an identified yeast carrier are different levels of information. Neither coexpression nor rescue by a mixed fraction identifies the carrier.
- ERG9 RNA differs between the promoter report and the oxygen series. The two partial synthase equations agree with the net reaction. Restoration of epoxidase activity by mixing fractions does not identify the immediate donor.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T064742Z-yeast-erg9-and-erg1-oxygen-responses
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of epoxysqualene biosynthesis
started_at: '2026-12-20T06:47:38.145371Z'
finished_at: '2026-12-20T06:47:42.800012Z'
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
summary: Erg9 forms squalene through presqualene diphosphate. Erg1 uses squalene and
  oxygen. RNA, recovered activity and protein distribution responded differently across
  the yeast studies. The immediate electron donor to Erg1 remains unresolved.
source:
  git_revision: d43be58d4df23bb77e2734c4fa28136b65197f7e
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 383117d93bf94eb5d99515bfd5ab2d6b5bd545243c2522bc32c87d148821b68b
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 3a9d9d2974346429be8d29f00a4943babd033714ef8045e2af7f996dfe43b42f
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: bc1f8e7983457f99581055892e9512f26544fa34786f972207cfde29a4c7d935
    role: context
  - path: data/pathways/epoxysqualene-biosynthesis.yaml
    sha256: b34154c07fa0b0f67f2c1425589617506ad963514ee0796aae3f0a9c506ea877
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-cohort-1220-application.json
    sha256: 8dd572bc34606a744d042302d941f459822e375b3062a409fd2669ac90398245
    role: context
  - path: reviews/structured/20261218T112621Z-yeast-erg1-turnover-and-oxygen/review.yaml
    sha256: 77efaf3c6ccb1953023d1c52c74644c8a6cabbf2e20ef42f94c5759e354b1f95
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
- target_id: gomodel:YeastPathways_PWY-5670-1
  path: data/pathways/epoxysqualene-biosynthesis.yaml
  label: epoxysqualene biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/epoxysqualene-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY-5670-1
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
  - gomodel:YeastPathways_PWY-5670-1
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 8875.89s (2:27:55)
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/epoxysqualene-biosynthesis.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: supports
  snapshot_sha256: b34154c07fa0b0f67f2c1425589617506ad963514ee0796aae3f0a9c506ea877
  summary: The record has 46 top-level edges and 37 references. The two partial reactions
    sum to the NADPH equation. The 6:1 assay product ratio describes accumulation.
    NCBI Gene and UniProt link each S288C locus to its RNA and protein. Five location
    edges distinguish tagged proteins from native membrane and lipid-particle assignments.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261218T112621Z-yeast-erg1-turnover-and-oxygen/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: context_only
  snapshot_sha256: 77efaf3c6ccb1953023d1c52c74644c8a6cabbf2e20ef42f94c5759e354b1f95
  summary: Keep the Erg1 carrier finding open. The reductase class equation, common
    RNA response and restoration of activity on fraction mixing do not identify a
    physiological electron donor.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY-5670-1
  locator: .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-output-checks.json
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. The source mappings are unchanged. The primary and auxiliary source files
    are distinguished by their checksums.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-evidence-cohort-1220-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: supports
  snapshot_sha256: 8dd572bc34606a744d042302d941f459822e375b3062a409fd2669ac90398245
  summary: The two partial reactions sum to the NADPH equation. The 6:1 assay product
    ratio describes accumulation. NCBI Gene and UniProt link each S288C locus to its
    RNA and protein. Five location edges distinguish tagged proteins from native membrane
    and lipid-particle assignments.
- evidence_id: lk2g12-particulate
  kind: primary_source
  reference: PMID:6348021 https://pmc.ncbi.nlm.nih.gov/articles/PMC217714/
  locator: Printed pp. 488–492, especially Figs. 2 and 3 and Tables 1 and 2. All five
    original scan images visually inspected.
  support: supports
  snapshot_sha256: d0a3f508f82d2f1b366cd86b43b82b8863e59a33f3e49e7a5c9be60e812b3d76
  summary: LK2G12 total particulate converted endogenous labeled squalene to 2,3-oxidosqualene
    without added squalene. Fig. 3 gives an apparent oxygen Km of 0.38% by volume;
    competing particulate oxygen use limits attribution. Table 1 recovered activity
    in the operational 15,000 and 100,000 × g pellets under both conditions. No localized
    mitochondrial Erg1 protein or donor identity follows.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: coupled-fpp
  kind: primary_source
  reference: PMID:3307781 https://pubmed.ncbi.nlm.nih.gov/3307781/
  locator: Original NLM author abstract only, single-record E-utilities XML.
  support: supports
  snapshot_sha256: 686a2ffca089de1e9bc7c025dc5e7da29f8e1c7c8577c3e92edce87c018ed92e
  summary: The microsomal route starting with labeled farnesyl diphosphate yielded
    squalene, epoxide and lanosterol with NADPH preferred to NADH. This coupled readout
    has a different scope from a squalene-substrate assay.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: cpr-complementation
  kind: primary_source
  reference: PMID:9661017 https://pmc.ncbi.nlm.nih.gov/articles/PMC105679/
  locator: Original full article, Methods and Tables 2 and 4 and Fig. 4.
  support: context_only
  snapshot_sha256: 1b6d7c7647765fdf011c7773bcb84079c988a6e8152aced39dab25877ae94008
  summary: JL20 compared with JL20D and the CPR, CYP51 and fusion transformants. Whole-cell
    ergosterol and cell-free [2-14C]mevalonate incorporation into ergosterol cover
    several enzymes. The separate microsomal substrate assay isolates CYP51 demethylation.
    The authors infer complementation of several monooxygenases; the measurements
    leave the Erg1 donor assignment open.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: purified-cyp51
  kind: primary_source
  reference: PMID:10622712 https://doi.org/10.1016/S0014-5793(99)01548-3
  locator: Original publisher PDF, pp. 284–287, §§2.4–2.6, 3.2 and Fig. 3.
  support: context_only
  snapshot_sha256: 5bc1c1af094d934d7db21d6afcfaa8108c19d4a063747330e8c89df999772a2b
  summary: Purified yeast redox proteins supported 14-demethylation of 24-methylene-24,25-dihydrolanosterol
    by Candida albicans CYP51. Erg1 and squalene lay outside the reconstitution.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: cellular-pools
  kind: primary_source
  reference: PMID:37440478 https://pmc.ncbi.nlm.nih.gov/articles/PMC10471228/
  locator: Original PMC full article, strains and media, neutral lipid analysis and
    Fig. 5B.
  support: context_only
  snapshot_sha256: 16c3f44550473a286ac81537c078848f808ad1f4dcf4184f0a30d827b4744322
  summary: S. cerevisiae CYB5/NCR1 genetics changes squalene, lanosterol and ergosterol
    pools. The double mutant has less squalene than wild type or either single mutant.
    The cellular pool comparison cannot distinguish Erg9 synthesis, Erg1 utilization
    or compensatory sterol regulation.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: erg1-fad-table
  kind: primary_source
  reference: PMID:8358382
  locator: Printed p. 350, Table I, yeast microsomal activity by added cofactor, and
    p. 351, Discussion of the proposed tightly bound FAD.
  support: supports
  snapshot_sha256: 490ba689cf321346be174df752147ec1839897dead380b4e0124b1c9d9bd2e4c
  summary: The washed yeast microsomes produced 2,3-oxidosqualene at 21.06 pmol/mg/min
    with NADPH alone and 27.64 with NADPH plus FAD (76.2% and 100% of the standard
    assay). FAD alone gave 0.54, and no added cofactor gave 0.23 pmol/mg/min. The
    authors proposed tight FAD binding to explain activity without added FAD. They
    assayed microsomal turnover and did not measure flavin occupancy on isolated Erg1.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: erg1-fad-inference
  kind: database
  reference: UniProtKB:P32476
  locator: Reviewed COFACTOR comment, FAD, provenance ECO:0000250 and Q14534.
  support: supports
  snapshot_sha256: d6d9440506d919bffbc3d029936b6176c02467cade355e7a2f63984e2ba3ba8f
  summary: The reviewed yeast entry assigns FAD (CHEBI:57692) by sequence similarity
    (ECO:0000250) to human Q14534.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: erg9-label-accounting
  kind: primary_source
  reference: PMID:8157649
  locator: p. 11202, Scheme 1 and both initial velocity assays. Table I and Discussion,
    p. 11207.
  snapshot_sha256: b057da22221eefb1aaed7d75b403bd02c85ac4cb8b405f7fdd0263943ff12db0
  support: supports
  summary: Tritium release reports formation of presqualene diphosphate. Label in
    separated squalene reports the overall reaction. The assays have different NADPH
    responses and do not directly measure net proton uptake.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: erg9-condensation
  kind: database
  reference: RHEA:22672
  locator: RHEA:22673, equation, 22672_L and 22672_R.
  snapshot_sha256: 913b84d7b7489f975e46b40c7c66f3cb9120718475b775eb647a2123c08ea1cb
  support: supports
  summary: Two farnesyl diphosphates supply presqualene diphosphate and diphosphate.
    The balanced ionic equation lacks a separate proton product. The radiochemical
    paper shows H+ release in its first step.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: erg9-reduction
  kind: database
  reference: RHEA:22232
  locator: RHEA:22233, equation, 22232_L and 22232_R.
  snapshot_sha256: 913b84d7b7489f975e46b40c7c66f3cb9120718475b775eb647a2123c08ea1cb
  support: supports
  summary: The second step consumes the same presqualene diphosphate, NADPH and a
    proton. Both Rhea equations balance in the selected ionic forms.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: oxygen-exposure
  kind: primary_source
  reference: PMID:6348021
  locator: Printed pp. 488–491, LK2G12 preparation, Figs. 1–3 and Tables 1–2.
  snapshot_sha256: d0a3f508f82d2f1b366cd86b43b82b8863e59a33f3e49e7a5c9be60e812b3d76
  support: supports
  summary: The authors exposed cells to different gases and measured recovered activity.
    A different assay varied oxygen in the particulate preparation. The response of
    cells was sensitive to cycloheximide.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: fpp-sterol-series
  kind: primary_source
  reference: PMID:3307781
  locator: Indexed abstract, substrate, cofactor comparison, products and closing
    sentence.
  snapshot_sha256: 686a2ffca089de1e9bc7c025dc5e7da29f8e1c7c8577c3e92edce87c018ed92e
  support: supports
  summary: FPP yielded squalene, epoxide and lanosterol in microsomes. The authors
    report no direct inhibition of activity by lanosterol or ergosterol in that assay.
    The assay does not test regulated loss of Erg1 protein.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: epoxide-nucleotides
  kind: primary_source
  reference: PMID:8358382
  locator: pp. 349–351, standard assay, Figs. 1 and 4, Table I.
  snapshot_sha256: 490ba689cf321346be174df752147ec1839897dead380b4e0124b1c9d9bd2e4c
  support: supports
  summary: The authors measured conversion of added squalene. The NADPH-alone row
    lists 1 mM, while the standard Methods list 3 mM. The combined rows do not repeat
    the concentrations. NADH with FAD gave very little activity.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: fraction-rescue
  kind: primary_source
  reference: PMID:9450962
  locator: Retained PMC text, Tables 2 and 3, Results following Table 3 and Discussion
    on reductase.
  snapshot_sha256: efa9ad9527c0ada6ae2825c7758bd25bf21c03fdb005359960cd2597e337c3c4
  support: supports
  summary: Only the combined W303 [pAF22] particles and KLN microsomes restored activity
    in the complementation comparison. The Discussion calls the donor wild type. Table
    3 and the corresponding Results identify an overproducer. No electron carrier
    was isolated.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: erg1-endogenous-chase
  kind: primary_source
  reference: PMID:23898401
  locator: Figs. 1B–C and 3, pp. 3–7, strain and SILAC methods on p. 13.
  snapshot_sha256: ba9cfe3a0efec559fff78cf73135822872ab8dccf8987393baad2ad792ed1195
  support: supports
  summary: The SILAC analysis measured steady-state abundance in BY4742 derivatives.
    The chase measured endogenous protein turnover. Deleting DOA10, UBC7 or UBC6 impaired
    the loss of Erg1.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: erg1-feedback
  kind: primary_source
  reference: PMID:23898401
  locator: Figs. 3B–H, legend and Results on pp. 5–7.
  snapshot_sha256: ba9cfe3a0efec559fff78cf73135822872ab8dccf8987393baad2ad792ed1195
  support: supports
  summary: Sterol synthesis perturbations altered turnover. The authors favor lanosterol
    as the signal. The graph labels this assignment as predicted and makes no assertion
    of direct binding.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: erg1-lipid-response
  kind: primary_source
  reference: PMID:36368908
  locator: Figs. 2A–D and 3C, F, pp. 4–6. Discussion on p. 11 and strain methods on
    p. 14.
  snapshot_sha256: 3fae03cf089de56f3472ef7e4ba26f74f6a31a2cb4393d7199f3c3a9ffb0bc2c
  support: supports
  summary: In W303-derived ole1-20 cells the accelerated loss of Erg1 depended on
    Doa10 and Ubc7. Loss of Ubc6 did not stabilize Erg1. The tagged proteins and the
    differential solubilization data address distinct questions.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: reference-doa10
  kind: database
  reference: UniProtKB:P40318
  locator: UniProtKB 2026_04, results[0], gene, locus, organism, SGD, function and
    comments[5].
  snapshot_sha256: c4906a5ce5df4891fa85569f588bd469091c4ebae2c7b72d513fda8932397e1f
  support: supports
  summary: SSM4 and DOA10 denote YIL030C. The reviewed reference assigns the E3 to
    the ER membrane.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: reference-ubc7
  kind: database
  reference: UniProtKB:Q02159
  locator: UniProtKB 2026_04, results[1], gene, locus, organism, SGD, function and
    comments[5].
  snapshot_sha256: c4906a5ce5df4891fa85569f588bd469091c4ebae2c7b72d513fda8932397e1f
  support: supports
  summary: The reviewed entry links Ubc7 to YMR022W. Its curated location note describes
    anchoring through Cue1.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: reference-ubc6
  kind: database
  reference: UniProtKB:P33296
  locator: UniProtKB 2026_04, results[2], gene, locus, organism, SGD, function and
    comments[4].
  snapshot_sha256: c4906a5ce5df4891fa85569f588bd469091c4ebae2c7b72d513fda8932397e1f
  support: supports
  summary: The reviewed entry links Ubc6 to YER100W and reports the ER membrane location
    with experimental evidence.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: foresti-strains
  kind: primary_source
  reference: DOI:10.7554/eLife.00953.013
  locator: Supplementary file 1A, A4:B7, A10:B11, A14:B15, A17:B17 and A19:B19.
  snapshot_sha256: 8b088fa4ddaf5821eb7f9b0b4e3c1c88bd0b678dc38adab18111604cd5a39800
  support: supports
  summary: The table lists multiple backgrounds. The lys2Δ0 strains yPC5447, yPC5448
    and yPC5928 carry the DOA10, UBC6 and UBC7 disruptions, respectively. Other rows
    list disruptions in different backgrounds. The table does not assign each strain
    to an immunoblot lane.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: yeast-model-facts
  kind: database
  reference: gomodel:YeastPathways_PWY-5670-1
  locator: GO-CAM JSON, facts 0–23 and corresponding individuals, evidence, source
    and with fields.
  snapshot_sha256: a8edd400f19d3d409850515e7008ace9b9b1a39240f7c6113c3225ef05e8bfe4
  support: supports
  summary: All 21 retained facts reference the upstream yeast pathway through GO_REF:0000123.
    The two generic redox individuals have distinct identifiers and the same chemical
    entity type. The three rule-based cytosolic location facts do not specify an experimental
    compartment.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: synthase-condensation
  kind: database
  reference: RHEA:22672
  locator: Rhea 142 RDF, 22673 rh:equation, 22672_L and 22672_R, contains2 and contains1
    participants.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Two farnesyl diphosphates yield presqualene diphosphate and one diphosphate.
    The selected ionic forms balance. This is the first of two linked activities.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: synthase-reduction
  kind: database
  reference: RHEA:22232
  locator: Rhea 142 RDF, 22233 rh:equation, 22232_L and 22232_R, contains1 participants.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Reduction consumes the intermediate, a proton and NADPH. It yields squalene,
    a second diphosphate and NADP. This equation is separate from the NADH alternative.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: synthase-net
  kind: database
  reference: RHEA:32295
  locator: Rhea 142 RDF, 32296 rh:equation and 32295_L and 32295_R, rh:contains2 for
    Compound_1582 and Compound_2106.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The combined reaction consumes two farnesyl diphosphates, NADPH and one
    proton. It yields one squalene, two diphosphates and NADP. Adding 22673 to 22233
    cancels one presqualene diphosphate and reproduces each coefficient.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: synthase-nadh-comparison
  kind: database
  reference: RHEA:32299
  locator: Rhea 142 RDF, 32300 rh:equation and 32299_L and 32299_R, rh:contains1 for
    the two nicotinamide cofactors.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The separate net reaction consumes NADH (CHEBI:57945) and returns NAD (CHEBI:57540).
    It leaves the carbon substrate and both diphosphate coefficients unchanged. Its
    existence does not identify the nucleotide in a given preparation.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: reductase-flavin-accounting
  kind: database
  reference: RHEA:25282
  locator: Rhea 142 RDF, 25283 rh:equation and 25282_L and 25282_R, rh:contains1 and
    participant compound links. / Rhea 142 RDF, 25283 rh:equation and Compound_11964
    and Compound_11965, rh:reactivePart, rh:formula, rh:charge and rh:chebi.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The reductase equation consumes squalene and dioxygen and produces (S)-2,3-epoxysqualene
    and water. It also produces a proton. Its protein substrates refer to a reductase
    class, without a particular yeast sequence. The reduced protein carries an FMNH₂
    group (CHEBI:57618, charge −2). The oxidized form carries FMN (CHEBI:58210, charge
    −3). Their formulas differ by three hydrogens. One proton is released in this
    convention. This comparison does not assign free FMN to the yeast reaction.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: erg9-yeast-identity
  kind: authority
  reference: UniProtKB:P29704
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/18,
    #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/41 / #/uniProtKBCrossReferences/5,
    #/uniProtKBCrossReferences/18, #/uniProtKBCrossReferences/21 / #/comments/1/reaction,
    #/comments/2/reaction / #/comments/6/subcellularLocations/0, #/uniProtKBCrossReferences/37
    / #/comments/3/cofactors/0 / #/comments/7/texts/0'
  snapshot_sha256: a120530174dda1e92c4d9471ebe81e9d62249349d431e64d7fa4d649b48fae0e
  support: supports
  summary: The reviewed S288C entry links ERG9 (YHR190W, GeneID 856597) to SGD:S000001233
    and the 444-residue protein. Its activity cross-reference is GO:0051996. This
    identifies the reference sequence, independently of the material used in the assay.
    The reference protein entry cross-references RefSeq NP_012060.1 with nucleotide
    sequence NM_001179321.1, GeneID 856597 and SGD:S000001233. The two net equations
    assign NADPH (RHEA:32295) and NADH (RHEA:32299) separately. Both comments cite
    the same two studies. These annotations are not independent measurements of nucleotide
    preference. UniProt places Erg9 at the ER membrane (SL-0097, GO:0005789) with
    ECO:0000269. Single-pass topology has a separate sequence-based code, ECO:0000255.
    The Mg²⁺ assignment points to CHEBI:18420 and to PMID:8323279 with ECO:0000269.
    The source describes soluble, C-terminally truncated synthase. The induction comment
    cites PMID:10209263 for a decrease under anaerobic conditions. This repeats the
    earlier report and supplies no independent comparison with the steady-state arrays.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: erg1-yeast-identity
  kind: authority
  reference: UniProtKB:P32476
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/18,
    #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/41 / #/uniProtKBCrossReferences/4,
    #/uniProtKBCrossReferences/18, #/uniProtKBCrossReferences/21 / #/comments/1/reaction,
    #/comments/1/reaction/evidences / #/comments/7/subcellularLocations/1, #/uniProtKBCrossReferences/38
    / #/comments/7/subcellularLocations/2, #/uniProtKBCrossReferences/39 / #/comments/2/cofactors/0'
  snapshot_sha256: d6d9440506d919bffbc3d029936b6176c02467cade355e7a2f63984e2ba3ba8f
  support: supports
  summary: The reviewed S288C entry links ERG1 (YGR175C, GeneID 853086) to SGD:S000003407
    and the 496-residue protein. Its activity cross-reference is GO:0004506. This
    identifies the reference sequence, independently of the material used in the assay.
    The reference protein entry cross-references RefSeq NP_011691.1 with nucleotide
    sequence NM_001181304.1, GeneID 853086 and SGD:S000003407. The catalytic annotation
    cites RHEA:25282 with generic reduced and oxidized NADPH–hemoprotein reductase.
    The listed sources include the microsomal activity and fraction-mixing studies.
    The equation names no specific yeast reductase accession. The ER membrane location
    (SL-0097) cites PMID:9450962 with ECO:0000269. The multipass topology has ECO:0000305,
    a curator inference. The lipid droplet location (SL-0154, GO:0005811) cites PMID:9450962
    with ECO:0000269. The source distinguishes protein distribution from activity.
    The cofactor field names FAD and cross-references CHEBI:57692. Its evidence is
    transferred by similarity. This annotation concerns the epoxidase and is separate
    from the flavin group of the annotated donor protein.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: erg9-s288c-locus
  kind: authority
  reference: Entrez:856597
  locator: Entrezgene_track-info/Gene-track, Entrezgene_type, Entrezgene_source/BioSource/BioSource_org
    and Entrezgene_gene/Gene-ref. / Entrezgene_locus/Gene-commentary, nested Gene-commentary_products,
    accession and version at the transcript and peptide levels.
  snapshot_sha256: dc220692e44066d41ce4231de019a6f97e42634db6f3bad355dd51a35161d9bf
  support: supports
  summary: The protein-coding record for ERG9 has locus tag YHR190W, cross-reference
    SGD:S000001233 and organism taxon 559292. The record identifies the S288C locus
    used to name the gene. The ERG9 record links transcript NM_001179321.1 to protein
    NP_012060.1. These accessions describe the S288C reference. The expression studies
    used other yeast backgrounds.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: erg1-s288c-locus
  kind: authority
  reference: Entrez:853086
  locator: Entrezgene_track-info/Gene-track, Entrezgene_type, Entrezgene_source/BioSource/BioSource_org
    and Entrezgene_gene/Gene-ref. / Entrezgene_locus/Gene-commentary, nested Gene-commentary_products,
    accession and version at the transcript and peptide levels.
  snapshot_sha256: efd10f5f396eb95d927704419bc389eded80ac6b0f37613cd59a18827cbef3e4
  support: supports
  summary: The protein-coding record for ERG1 has locus tag YGR175C, cross-reference
    SGD:S000003407 and organism taxon 559292. The record identifies the S288C locus
    used to name the gene. The ERG1 record links transcript NM_001181304.1 to protein
    NP_011691.1. These accessions describe the S288C reference. The expression studies
    used other yeast backgrounds.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: erg9-cloning
  kind: primary_source
  reference: PMID:1807826
  locator: 'Europe PMC, #/resultList/result/0/abstractText. Complementation, expressed
    activity and reading frame.'
  snapshot_sha256: bba1dd5183a7557da02aab519e11da6f74c089b312d22ff91ff24e852a8dcd73
  support: supports
  summary: A yeast DNA fragment complemented erg9-1 and yielded synthase activity
    in E. coli. The sequence predicts 444 residues. Its hydrophobic C-terminal region
    suggests membrane association, without determining topology.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: erg9-linkage
  kind: primary_source
  reference: PMID:2068081
  locator: 'Europe PMC, #/resultList/result/0/abstractText. Linkage analysis, functional
    complementation and protein model.'
  snapshot_sha256: 8d99a6d2ce300f22288d8cf4b9f0900274aac4896a2245b055af2f92707cdd50
  support: supports
  summary: Yeast complementation, genetic linkage and enzyme activity in E. coli support
    the ERG9 assignment. The authors predict a 444-residue chain and discuss one or
    two possible membrane spans.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: synthase-copurification
  kind: primary_source
  reference: PMID:3805037
  locator: 'Europe PMC, #/resultList/result/0/abstractText. Partial purification,
    gel bands and activity comparison.'
  snapshot_sha256: 0d59a9a54dcf23fc67a5a5d741353ec7e3be23fdf964db04de3b2642556b2df4
  support: supports
  summary: Presqualene diphosphate and squalene synthesis co-purified from solubilized
    yeast microsomes. The major denatured band was about 53 kDa. A 47 kDa form was
    also present and the authors raised possible proteolysis.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: synthase-product-comparison
  kind: primary_source
  reference: PMID:3277535
  locator: 'Europe PMC, #/resultList/result/0/abstractText. Purified yeast enzyme
    and product comparison with crude microsomes.'
  snapshot_sha256: 206bd1bb3f2dc854d20f5781ff1988890eff97799e9fb74693012f21a98d9d33
  support: supports
  summary: The purified yeast preparation contained a polypeptide of apparent mass
    47 kDa and formed squalene via presqualene diphosphate. With reduced pyridine
    nucleotides, both the purified and microsomal preparations gave a 6:1 ratio of
    presqualene diphosphate to squalene.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: synthase-truncated-monomer
  kind: primary_source
  reference: PMID:8323279
  locator: 'Europe PMC, #/resultList/result/0/abstractText. Soluble protein, assembly
    state and reaction.'
  snapshot_sha256: 15f5afcaf87392e762656aad3a200965e75c1709aaab603737ca46d4a2959c6f
  support: supports
  summary: The C-terminally truncated yeast synthase purified after expression in
    E. coli was monomeric. It converted farnesyl diphosphate to squalene through presqualene
    diphosphate in the presence of magnesium and NADPH.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: erg-atlas-methods
  kind: primary_source
  reference: DOI:10.1093/nar/gkt933
  locator: PDF pp. 1–2, Introduction on the yeast GFP library and Advanced search,
    item 1.
  snapshot_sha256: cd7208baef193038737d86f83a5c589d8fdda3ca52aceeccb7fb0471a4eb86ca
  support: supports
  summary: The atlas scores the localization of C-terminal GFP fusions under their
    natural promoters. Fluorescence intensity is a separate measurement. The localization
    field allows a below-threshold call.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: erg-atlas-rows
  kind: database
  reference: PMID:24150937
  locator: Sheet1, row 1 headers, A5229:B5229 and F5229, K5229, P5229, U5229, V5229,
    AA5229. / Sheet1, row 1 headers, A1444:B1444 and F1444, K1444, P1444, U1444, V1444,
    AA1444. / Sheet1, row 1 headers, A2624:B2624 and F2624, K2624, P2624, U2624, V2624,
    AA2624. / Sheet1, row 1 headers, A478:B478 and F478, K478, P478, U478, V478, AA478.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: ERG9 (YHR190W). The DTT, peroxide and starvation columns read cytosol.
    Control, Pup2-DAmP and MA3 read below threshold. SSM4 (YIL030C). Control, DTT,
    peroxide, starvation and MA3 read ER. The Pup2-DAmP column reads cytosol. UBC7
    (YMR022W). The DTT, peroxide and starvation columns read cytosol. Control, Pup2-DAmP
    and MA3 read below threshold. ERG1 (YGR175C). All six calls include ER and punctate
    staining. The punctuation changes between columns. These calls alone do not establish
    the identity of the puncta.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: erg9-promoter-abstract
  kind: primary_source
  reference: PMID:10209263
  locator: 'Europe PMC, #/resultList/result/0/abstractText. Promoter screen and the
    anaerobic comparison.'
  snapshot_sha256: 37ee51c34141b8f7239a7784cb7882c30abb4e5868a7b1bf2c3d379fbe0494d1
  support: supports
  summary: The authors report lower ERG9 expression under anaerobic conditions. Their
    screen used an ERG9–lacZ promoter fusion. The abstract does not specify the assay
    for every result, so this observation cannot be treated as an endogenous RNA measurement.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: erg-steady-state
  kind: primary_source
  reference: PMID:19804647
  locator: 'PMC2767370 HTML, section #sec17, paragraph 1 (direct p elements). / PMC2767370
    HTML, section #sec18, paragraphs 1, 3 (direct p elements). / PMC2767370 HTML,
    section #sec9, paragraphs 2, 3 (direct p elements).'
  snapshot_sha256: 9c86acf98b8f22fb5802ffabcf6209f579e89f63604e5be2cfc039e38596be81
  support: supports
  summary: The glucose-limited cultures used S. cerevisiae CEN.PK113-1A with ergosterol
    and Tween 80. The oxygen comparisons concern the feed gas. Microarrays compared
    steady states at five oxygen levels. Several samples came from the same cultures.
    The authors used RMA normalization and linear models and identified their series
    as GSE12442. The authors assign ERG9 and ERG1 to cluster 14. Transcript levels
    in this cluster were lower in all oxygen-containing conditions than in the anaerobic
    comparison. The intermediate-oxygen minimum belongs to cluster 3.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: erg1-shift-and-recovery
  kind: primary_source
  reference: PMID:16963631
  locator: 'PMC1563586 HTML, section #sec2, paragraphs 1, 2 (direct p elements). /
    PMC1563586 HTML, section #sec15, paragraphs 2, 3 (direct p elements). / PMC1563586
    HTML, section #sec19, paragraph 3 (direct p elements).'
  snapshot_sha256: f847eb87040cd6e7bab148e3ef9289acfaac6ac835783af64902333b808f3a00
  support: supports
  summary: Wild-type S. cerevisiae JM43 was followed from an aerobic baseline through
    anaerobiosis and aerobic recovery in separate glucose and galactose experiments.
    The combined Cg17 and Cg18 discussion includes ERG1. These galactose groups showed
    delayed RNA induction after oxygen withdrawal. Many transcripts stayed high or
    increased further after reoxygenation. The passage does not assign a single recovery
    pattern to every gene. The glucose cluster Cd13 includes ERG1, CYB5 and NCP1.
    The group responded late after oxygen removal and rose further on reoxygenation.
    Shared RNA responses do not demonstrate electron transfer between their protein
    products.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: erg-array-probe-identities
  kind: database
  reference: https://ftp.ncbi.nlm.nih.gov/geo/platforms/GPL2nnn/GPL2529/annot/GPL2529.annot.gz
  locator: GPL2529 annotation, header line 29, rows 3010 and 6643. ID, Gene symbol,
    Gene ID and Platform_ORF.
  snapshot_sha256: 2a7fc8d5afd093b094bd0051743a5a390d244463639fa17c6529da7d82f6079e
  support: supports
  summary: Probe set 1772350_at links ERG1, 853086 and YGR175C. Set 1776061_at links
    ERG9, 856597 and YHR190W. These four fields distinguish the two probes on the
    mixed-species array.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: erg-array-steady-state-values
  kind: database
  reference: https://ftp.ncbi.nlm.nih.gov/geo/series/GSE12nnn/GSE12442/matrix/GSE12442_series_matrix.txt.gz
  locator: GSE12442 matrix, lines 25–26, 32, 34, 45–46 and 57. Probe rows 1626 and
    3567. Medians across 4, 4, 6, 4 and 4 sample columns grouped by the feed gas label.
  snapshot_sha256: c2e535489c914af102eba18391e8413c0cf6f86dcbc1493ec27343a516f206a0
  support: supports
  summary: At 0, 0.5, 1, 2.8 and 20.9 percent oxygen, descriptive medians of deposited
    RMA values were 12.961, 11.991, 11.884, 11.685, 12.083 for ERG1 and 12.062, 11.063,
    11.227, 11.144, 11.521 for ERG9. Air and anaerobic sample ranges overlap for ERG1.
    Repeated samples preclude treating all columns as independent cultures.
  accessed_at: '2026-12-20T06:47:42.800012Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Erg9 forms squalene through presqualene diphosphate. Erg1 uses squalene
    and oxygen. RNA, recovered activity and protein distribution responded differently
    across the yeast studies. The immediate electron donor to Erg1 remains unresolved.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
  evidence_ids:
  - native
  - yeast-model-facts
  - synthase-condensation
  - synthase-reduction
  - synthase-net
  - synthase-nadh-comparison
  - reductase-flavin-accounting
  - erg9-yeast-identity
  - erg1-yeast-identity
  - erg9-s288c-locus
  - erg1-s288c-locus
  - erg9-cloning
  - erg9-linkage
  - synthase-copurification
  - synthase-product-comparison
  - synthase-truncated-monomer
  - erg-atlas-methods
  - erg-atlas-rows
  - erg9-promoter-abstract
  - erg-steady-state
  - erg1-shift-and-recovery
  - erg-array-probe-identities
  - erg-array-steady-state-values
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The two partial reactions sum to the NADPH equation. The 6:1 assay product
    ratio describes accumulation. NCBI Gene and UniProt link each S288C locus to its
    RNA and protein. Five location edges distinguish tagged proteins from native membrane
    and lipid-particle assignments. The 1999 abstract reports less ERG9 expression
    without oxygen. The later arrays show more ERG9 RNA in the anaerobic steady state.
    Matched probe sets in the deposited matrix confirm the group comparison. ERG1
    sample ranges overlap. The JM43 time course distinguishes the response to oxygen
    withdrawal from recovery.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
  evidence_ids:
  - native
  - yeast-model-facts
  - synthase-condensation
  - synthase-reduction
  - synthase-net
  - synthase-nadh-comparison
  - reductase-flavin-accounting
  - erg9-yeast-identity
  - erg1-yeast-identity
  - erg9-s288c-locus
  - erg1-s288c-locus
  - erg9-cloning
  - erg9-linkage
  - synthase-copurification
  - synthase-product-comparison
  - synthase-truncated-monomer
  - erg-atlas-methods
  - erg-atlas-rows
  - erg9-promoter-abstract
  - erg-steady-state
  - erg1-shift-and-recovery
  - erg-array-probe-identities
  - erg-array-steady-state-values
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: Keep the Erg1 carrier finding open. The reductase class equation, common
    RNA response and restoration of activity on fraction mixing do not identify a
    physiological electron donor.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
  evidence_ids:
  - native
  - yeast-model-facts
  - synthase-condensation
  - synthase-reduction
  - synthase-net
  - synthase-nadh-comparison
  - reductase-flavin-accounting
  - erg9-yeast-identity
  - erg1-yeast-identity
  - erg9-s288c-locus
  - erg1-s288c-locus
  - erg9-cloning
  - erg9-linkage
  - synthase-copurification
  - synthase-product-comparison
  - synthase-truncated-monomer
  - erg-atlas-methods
  - erg-atlas-rows
  - erg9-promoter-abstract
  - erg-steady-state
  - erg1-shift-and-recovery
  - erg-array-probe-identities
  - erg-array-steady-state-values
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
  evidence_ids:
  - projection
findings:
- finding_id: erg1-redox-partner
  issue_key: epoxysqualene-yeast-20261212-erg1-donor
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The immediate donor of electrons to yeast Erg1 remains unidentified
  description: Yeast particulate assays support oxygen-dependent epoxidation. The
    model supplies distinct generic redox endpoints. Rhea represents oxidation of
    a protein-bound reduced FMN group and releases a proton. It does not select a
    yeast accession. The predicted FAD cofactor on Erg1 is a separate question. The
    JM43 glucose cluster includes ERG1, NCP1 and CYB5, but common transcript behavior
    does not establish direct transfer.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
  field_paths:
  - description
  - mechanistic_edges[id=edge-010]
  - mechanistic_edges[id=edge-022]
  - mechanistic_edges[id=edge-011]
  - mechanistic_edges[id=cofactor-429df05173b0]
  - mechanistic_edges[id=erg1-oxygen-expression]
  - mechanistic_edges[id=erg1-oxygen-response]
  evidence_ids:
  - native
  - lk2g12-particulate
  - coupled-fpp
  - cpr-complementation
  - purified-cyp51
  - cellular-pools
  - erg1-fad-table
  - erg1-fad-inference
  - predecessor
  - source-bindings
  - epoxide-nucleotides
  - fraction-rescue
  - fpp-sterol-series
  - erg1-endogenous-chase
  - erg1-lipid-response
  - erg1-feedback
  - yeast-model-facts
  - reductase-flavin-accounting
  - erg1-yeast-identity
  - erg1-s288c-locus
  - erg1-shift-and-recovery
  - erg-steady-state
  - erg-array-probe-identities
  - erg-array-steady-state-values
  normalization_reason: The activity and cofactor comparisons concern different assay
    substrates. The strong positive measurements of Erg1 activity and of CYP51 electron
    transfer in their respective preparations do not justify a new yeast donor protein
    edge.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/epoxysqualene-biosynthesis.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T101350Z-epoxysqualene-yeast-causal-graph
    finding_id: erg1-redox-partner
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-epoxysqualene-yeast-redox-genetics
    finding_id: erg1-redox-partner
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-epoxysqualene-yeast-erg1-flavin-occupancy
    finding_id: erg1-redox-partner
  - repository: CultureBotAI/PathwayMech
    review_id: 20261218T112621Z-yeast-erg1-turnover-and-oxygen
    finding_id: erg1-redox-partner
  disposition_reason: Keep the immediate donor open. The new degradation and localization
    evidence does not determine which carrier supplies reducing equivalents during
    epoxidation.
actions:
- action_id: resolve-erg1-redox-partner
  description: Retain the formal donor and acceptor until a matched yeast source identifies
    the immediate carrier during squalene epoxidation. Check the exact protein forms,
    redox states, proton accounting and experimental readout. Keep oxygen effects
    on RNA, protein turnover and recovered activity distinct.
  finding_ids:
  - erg1-redox-partner
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/epoxysqualene-biosynthesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify exact yeast protein, construct, donor redox states, coefficients and assay
    conditions against inspected primary evidence.
  - Regenerate projections, pass required checks and save a successor scientific assessment
    preserving this review.
limitations:
- The curator performed this self-review. It carries no independent or human sign-off.
- The 1983 differential pellets do not establish mitochondrial Erg1 localization.
  Oxygen Km belongs to the crude particulate system, and its chromatography does not
  identify the product stereochemistry independently.
- The 1987 report was inspected as an author abstract. The full paper was not obtained
  and its coupled FPP assay cannot identify the immediate donor.
- The 1998 ER/lipid comparison and biochemical activity in a different LK2G12 preparation
  have distinct fractionation and strain contexts.
- The cited CPR and CYB5 experiments leave the identities and molecular stoichiometry
  behind the formal H2A/A pair unresolved.
- The washed microsomal activity response to FAD does not measure protein-bound flavin
  or the molecular identity and stoichiometry of the immediate electron donor.
- The 1998 evidence comes from retained article text, tables and figure captions.
  The figure images were not used for the new claims. Table 3 and the Results take
  precedence over conflicting wording in the Discussion.
- The yeast backgrounds and endpoints differ across studies. The Ubc6 results do not
  establish that a single variable caused the difference. Lanosterol as the feedback
  signal and individual FAD occupancy remain predictions.
- The 1987 and 1988 synthase purifications, the two 1991 cloning reports, the 1993
  soluble construct and the 1999 promoter study are used at abstract scope. Apparent
  subunit mass does not resolve the native membrane assembly.
- The RNA studies use CEN.PK113-1A and JM43. Their results do not specify S288C expression
  levels. The 1999 abstract describes a promoter fusion but does not identify the
  assay used for every result. The source of the differing ERG9 responses remains
  uncertain.
- The GSE12442 medians describe deposited sample columns. Repeated sampling, the reported
  outlier exclusion and strain differences limit cross-study comparisons. The 2006
  time-course claims use the main text. The supplemental archive could not be verified.
- LoQAtE reports C-terminal GFP fusions. A cytosolic score does not establish the
  site of a reaction. The ER and punctate categories do not establish a membrane topology
  or identify a lipid droplet.
- A reductase class with flavin reactive groups, a formal donor pair and direct evidence
  of an identified yeast carrier are different levels of information. Neither coexpression
  nor rescue by a mixed fraction identifies the carrier.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261218T112621Z-yeast-erg1-turnover-and-oxygen
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- ERG9 RNA differs between the promoter report and the oxygen series. The two partial
  synthase equations agree with the net reaction. Restoration of epoxidase activity
  by mixing fractions does not identify the immediate donor.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
