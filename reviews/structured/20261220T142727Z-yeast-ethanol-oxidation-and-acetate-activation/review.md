# Scientific successor review of ethanol degradation

- Review: 20261220T142727Z-yeast-ethanol-oxidation-and-acetate-activation
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-20T14:27:24.464482Z
- Finished UTC: 2026-12-20T14:27:27.728749Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The yeast graph links ethanol oxidation to acetaldehyde oxidation by Ald3 and acetate activation. The mitochondrial experiments support an Adh3 contribution to ethanol oxidation. Acs2 was predominantly nuclear with nucleolar and weaker cytosolic signals. The graph retains the cytosolic route without assigning flux through every pool.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 1c3acf1ff5986cb256ab0688b427ebef99a26d6b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-4300 | data/pathways/ethanol-degradation.yaml | maintained | ethanol degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-4300 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-4300 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-expression-and-mitochondrial-localization-1220/kgx | passed | True | gomodel:YeastPathways_PWY3O-4300 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-4300 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-4300 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-4300 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-4300 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-4300 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-4300 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-4300 | 8448 passed, 3 skipped, 22 warnings in 8208.11s (2:16:48) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-4300 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-4300.

The yeast graph links ethanol oxidation to acetaldehyde oxidation by Ald3 and acetate activation. The mitochondrial experiments support an Adh3 contribution to ethanol oxidation. Acs2 was predominantly nuclear with nucleolar and weaker cytosolic signals. The graph retains the cytosolic route without assigning flux through every pool.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-4300.

The yeast ADH1 and ADH3 loci match their proteins. The four Adh1 chains in 4W6Z each contain two modeled zinc ions. Ald2 and Ald3 have separate cytosolic reporter observations. Purified Ald3 supports the retained reaction. The deletion comparisons distinguish Acs2 staining from Acs1. Checked the original latency controls, the alkali fractions, the ADH3 import comparisons and the solubility and proximity tables. Compared the protein assignments with the yeast locus records and reporter calls. Compared the W303 backgrounds with the ethanol results, inspected the zinc sites by chain and checked the Acs2 immunoblots and optical sections against both deletion controls. The Acs1 cytosol assignment relies on the database annotation. The cited abstract does not establish localization.

### Reassessment of previous findings and remaining evidence gaps

completeness: unknown. Targets: gomodel:YeastPathways_PWY3O-4300.

The earlier correction remains valid. The Ald2 reporter identifies a compartment. The joint deletion and the direct Ald3 experiment provide no individual Ald2 turnover measurement. The unsupported catalyst edge remains absent.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-4300.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### ald2-specificity: Resolve ald2 specificity evidence

major / resolved / confirmed; issue key: ethanol-degradation-20261212-ald2-specificity.

The two cytosol reporter calls distinguish the yeast loci. The NAD-dependent acetaldehyde assay used Ald3. Neither the double deletion nor the historical mitochondrial ALD2 name identifies present-day Ald2 as a catalyst here. The correction resolves the unsupported assertion and leaves the activity of Ald2 open.

Disposition: Native curation removes edge-044, preserves its exact source provenance, retains the supported ALD3 activity and clarifies the joint deletion and historical gene-name scopes. No positive ALD2/acetaldehyde edge remains.

## Recommended Actions And Acceptance Checks

### resolve-ald2-specificity

Retain the individual Ald3 measurement and the separate Ald2 localization. Require a published substrate and cofactor measurement for the present-day Ald2 protein before restoring any individual catalytic assignment.

- Find primary evidence for each exact enzyme/material pair.
- Distinguish whole-cell genetics, extract activity and purified assays.
- Verify donor, expression host, tag, reaction direction and compartment scope.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/ethanol-degradation.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 78 top-level edges and 35 references. The yeast ADH1 and ADH3 loci match their proteins. The four Adh1 chains in 4W6Z each contain two modeled zinc ions. Ald2 and Ald3 have separate cytosolic reporter observations. Purified Ald3 supports the retained reaction. The deletion comparisons distinguish Acs2 staining from Acs1. |
| predecessor | reviews/structured/20261215T054254Z-ald2-catalyst-scope-correction/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The earlier correction remains valid. The Ald2 reporter identifies a compartment. The joint deletion and the direct Ald3 experiment provide no individual Ald2 turnover measurement. The unsupported catalyst edge remains absent. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4300; .temp/causal-graphs-2026-12-10/yeast-expression-and-mitochondrial-localization-1220/final-projection-reading.json and .temp/causal-graphs-2026-12-10/yeast-expression-and-mitochondrial-localization-1220/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. The source mappings are unchanged. The primary and auxiliary source files are distinguished by their checksums. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-expression-and-mitochondrial-localization-1220-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The yeast ADH1 and ADH3 loci match their proteins. The four Adh1 chains in 4W6Z each contain two modeled zinc ions. Ald2 and Ald3 have separate cytosolic reporter observations. Purified Ald3 supports the retained reaction. The deletion comparisons distinguish Acs2 staining from Acs1. |
| local-kinetics | PMID:3546317; Europe PMC resultList.result[0].abstractText, cloned wild-type yeast ADH forms and the comparison with ethanol and butanol. | supports | The three cloned S. cerevisiae isozymes showed mainly ordered kinetics with ethanol. Adh2 had lower Michaelis and inhibition constants for ethanol. The longer-chain alcohol comparison with a substituted Adh1 does not establish the native Adh3 substrate range. |
| local-ndi1-control | PMID:10940011; PMC111347, Tables 1 and 6 with footnote a. Results on residual mitochondrial activity just before Table 6. | supports | CEN.PK209-1B lacks NDI1 and CEN.PK289-2B lacks ADH3 and NDI1. The reported latency is the difference after and before disruption of washed mitochondria. Table 6 presents one preparation per strain. The authors describe similar results with an independent preparation. |
| local-residual | PMID:10940011; PMC111347, Table 6, before, after and latency rows. Compare Results on alcohol dehydrogenase in the double mutant. | supports | Without NDI1, latent ethanol oxidation was 1.09 ± 0.03 with ADH3 and 0.31 ± 0.01 without it, in µmol per minute per mg mitochondrial protein. The corresponding pentanol activities were 0.06 ± 0.01 and below 0.01. Residual ethanol activity precludes assigning all mitochondrial activity to Adh3. |
| local-adh3-map | DOI:10.1038/s41467-017-00359-0; Supplementary Data 5, A2:Q2 and A16:Q16. Compare Supplementary Data 2, A7:E7 and S7, AF7, AS7, BF7, BS7, CF7, CS7 and DF7. | supports | ADH3 at YMR083W had mean supernatant to pellet ratios of 22.8749 after sonication and 24.6079 after carbonate. Its whole-yeast to mitochondrial ratio was 0.5795. G16 and Q16 mark soluble and matrix. The soluble, peripheral and integral scores were 0.9625, 0.0002 and 0. O16 is blank. |
| local-probe-comparison | PMID:40524011; PMC12317151, initial Results on APEX localization, Figure 1G–J and Figure EV1, especially panel C. | supports | The wild-type comparison used separate matrix and intermembrane space probes and a control without APEX. Mass spectrometry followed affinity recovery of labeled proteins. Inner membrane proteins showed mixed patterns depending on topology. Preferential labeling indicates proximity but cannot establish solubility. |
| local-adh3-proximity | DOI:10.1038/s44318-025-00486-1; Dataset EV1, Description A12:B20, Normalized signal sum A105:D105 and AC105:AN105, MR6 IMS - MR6 Su9 A175:G175 and MR6 Matrix - MR6 mock A74:G74. | supports | For Adh3 (P07246, YMR083W, S000004688), the log₂ difference for the intermembrane space probe minus matrix probe was −3.9566. Matrix probe minus mock was +4.5412. Both agree with differences of mean log₂ signals from four values per group in wild-type MR6. |
| local-matrix-annotation | UniProtKB:P07246; #/comments/9/subcellularLocations/0/location and #/uniProtKBCrossReferences/36, including the evidence lists. | supports | The matrix annotation SL-0170 cites PMIDs 1101965, 2188098 and 2943982. The SGD link to GO:0005759 cites PMID 3550419. These links identify sources, which address differing aspects of localization and import. |
| local-activity-latency | PMID:3550419; PMC365069, p. 298, Tables 1 and 2 with footnotes and Results describing the plasmid series in 900-17-1A. | supports | In the YEpADH3-9 comparison, 94% of ADH activity copurified with mitochondria and disruption unmasked activity sevenfold. Fumarase recovery was 76%. With YEpADH2, only 0.4% of ADH activity copurified with mitochondria. These are activity fractions, distinct from the earlier antigen measurements. |
| local-matrix-retention | PMID:3550419; PMC365069, pp. 298–299, Figure 5, Table 2 and Results on matrix localization and the m77 comparison. | supports | The intermembrane space marker was released while wild-type Adh3 activity remained with mitoplasts. The authors used this retention together with latency to infer a matrix location. They discuss possible binding outside the matrix for a modified precursor, m77, whose latency was only twofold. |
| local-precursor | PMID:3550419; PMC365069, p. 297, Figures 2–4 and Results on precursor and mature forms. Figure 4, lanes b–d. | supports | In cells expressing wild-type ADH3 from a plasmid, the larger band visible during labeling disappeared during the chase while the mature band persisted. The time course supports processing in yeast. The gel cannot establish the precise first residue of the mature protein. |
| local-antigen-strain | PMID:2937632; PMC1166709, pp. 161–162, initial Results, Table I note and discussion of the single genomic copy. Compare p. 163, Figure 3 caption. | supports | The Table I strain 900-17 lacked cytosolic Adh1 and Adh2 and carried intact ADH3 on a plasmid. The authors mention similar localization at genomic dosage without showing those data. The fusion assays used a different recipient, 900-17-1A, lacking all three isozymes. |
| local-antigen | PMID:2937632; PMC1166709, pp. 161–162, first Results subsection, Figure 1 and Table I A and B with footnotes. | supports | In strain 900-17 carrying YEpADH3-9, 68% of Adh3 antigen fractionated with mitochondria, compared with 66% for citrate synthase and 2% for hexokinase. After outer membrane disruption, 99% of Adh3 remained with mitoplasts versus 94% for citrate synthase and 44% for cytochrome b₂. |
| local-nad-latency | PMID:2937632; PMC1166709, pp. 161–162, Table I C and text on NAD⁺ accessibility. Page 165, final methods paragraph. | supports | Ethanol-dependent NAD⁺ reduction gave 94 mU per mg mitochondrial protein with intact mitochondria and 2,220 after solubilization. The authors interpret this latency as localization on the matrix side of the inner membrane. |
| local-alkali | PMID:2937632; PMC1166709, p. 162, Table I D and last paragraph in the left column, read with the final paragraph of p. 161. | supports | After alkali treatment 95% of Adh3 antigen was in the supernatant. For the integral membrane control cytochrome c₁, 90% was in the pellet. The authors leave two possibilities open, soluble matrix protein or loose association with the matrix face of the inner membrane. |
| local-precursor-entry | UniProtKB:P07246; #/features/0 and #/features/1 including locations, #/sequence/value positions 25–26 and #/sequence/length. | supports | The S288C entry assigns residues 1–24 of the 375-residue precursor to a transit peptide and starts the chain at Gln25. The next residue is Ser26. The transit feature cites PMID 2188098. |
| local-cleavage-proposal | PMID:2943982; PMC369115, Discussion on p. 3032, comparison to Adh1 and Adh2, proposed cleavage and N-terminal extension. | supports | The authors described a 27-residue extension relative to Adh1 and Adh2. Ser26 was a proposed mature N terminus, inferred from comparison with other proteins. The alignment length is not a measurement of the cleaved segment. |
| local-import | PMID:2188098; PMC360641, p. 2803, initial Results and controls, p. 2804, Figure 1A, WT lanes, and p. 2806, Discussion. | supports | The protected product from wild-type precursor in isolated yeast mitochondria migrated as a mature species. The authors report loss of protection after mitochondrial lysis without showing the control. Their analysis distinguishes translocation into the matrix from removal of the presequence. |
| local-mature | PMID:2188098; PMC360641, pp. 2805–2806, Mature amino terminus of ADH III and Figure 4 with the following interpretation. | supports | Direct sequencing of the purified wild-type enzyme was unsuccessful. Radiolabel peaks in cycles 4 and 5 for alanine and cycle 6 for isoleucine placed the start of the matrix protease product at Gln25 in vitro. The authors explicitly leave the in vivo start unconfirmed. |
| local-map-design | PMID:28819139; PMC5561175, Quantitative mapping of mitochondrial proteins, Figure 1 and Methods on yeast strains, sample preparation and statistical classification. | supports | The study of YPH499 derivatives used two biological replicates with label reversal. Sonication separated soluble protein from the membrane fraction. Carbonate also released peripheral proteins. Classification used both ratios. The class scores do not give the fraction of protein present at each site. |
| local-class-design | PMID:28819139; PMC5561175, Integrating a map of submitochondrial protein distribution, Figure 4f and Methods on inner and outer membrane assignment. | supports | The study integrated the fractionation results with outer membrane and intermembrane space reference proteomes. Solubility and matrix assignment are distinct results. Direct comparison of membrane fractions concerned integral proteins. |
| local-early-isozyme | PMID:1101965; Europe PMC resultList.result[0].abstractText, comparison of isolated mitochondria with total cellular activity. | supports | The authors assigned the activity in their isolated mitochondria to Adh3 and estimated at most 10% of total cellular activity in mitochondria. Electrophoresis resolved five sub-bands. The abstract does not localize them to a mitochondrial subcompartment. |
| local-atlas-design | DOI:10.1093/nar/gkt933; Advance access p. 1, Introduction, GFP library paragraph. | supports | The atlas used the yeast GFP collection with proteins tagged at their C termini and expressed under their natural promoters. |
| local-atlas-scoring | DOI:10.1083/jcb.201301120; pp. 839 and 847–848, GFP library, Image analysis and Detection of autofluorescence. | supports | GFP was integrated at the chromosomal locus. Locations were assigned manually. The detection threshold was the untagged mean plus 2.58 standard deviations for the condition, with exceptions for recognizable signals other than cytosol or ambiguous calls. |
| local-adh3-atlas | PMID:24150937; Sheet1, A518 and B518, then F, K, P, U, V and AA on row 518. Headers in row 1. | supports | YMR083W corresponds to ADH3. The calls for control, DTT, peroxide, starvation, Pup2-DAmP and MA3 are mitochondria, mitochondria, mitochondria, mitochondria, mitochondria and mitochondria, respectively. |
| local-membrane-annotation | UniProtKB:P07246; #/comments/9/subcellularLocations/1/location and #/uniProtKBCrossReferences/35, including both evidence lists. | supports | UniProtKB assigns SL-0168 and GO:0005743. Both cite only PMID 2937632 for this location. The two fields repeat one interpretation of the same experiment. |
| local-contamination | PMID:28819139; PMC5561175, Identification of novel mitochondrial proteins, Figure 3 and comparison of yeast to mitochondrial abundance. | supports | The authors discuss co-isolation of proteins from other compartments and multiple localization. Lower whole-yeast to mitochondrial ratios indicate mitochondrial enrichment. The ratio alone cannot localize a protein within mitochondria. |
| local-ambiguous | DOI:10.1038/s41467-017-00359-0; Supplementary Data 5, A2:Q2 and A14:Q15. Compare the class flags in G–J to the model scores in K–M. | supports | ADH1 and ADH2 both carry the ambiguous flag in J and no compartment flag in N–Q. Their whole-yeast to mitochondrial ratios are 18.8 and 31.0. Their recovery in the preparation alone does not confirm mitochondrial residence. |
| local-adh1-proximity | DOI:10.1038/s44318-025-00486-1; Dataset EV1, Normalized signal sum A16:D16 and AC16:AN16, MR6 IMS - MR6 Su9 A286:G286 and MR6 Matrix - MR6 mock A102:G102. | supports | For Adh1, the intermembrane space versus matrix log₂ difference was +4.4123. Matrix versus mock was −4.9651. This contrasts with Adh3. Relative enrichment over the matrix probe alone cannot distinguish the intermembrane space from material outside mitochondria. |
| local-sites | UniProtKB:P07246; #/features/2 and #/features/6 through #/features/12, ligand, location and evidence for each feature. | supports | All eight zinc-binding site features, at precursor positions 71, 94, 95, 125, 128, 131, 139 and 181, trace to P00330. Eight annotated positions do not imply eight ions or establish occupancy in yeast. |
| local-conservation | PMID:2943982; PMC369115, p. 3032, Table 5 and first paragraph beneath it. | supports | The Adh3 sequence conserved the sites compared with yeast Adh1 for the active site, cofactor and noncatalytic zinc. The comparison does not measure bound zinc in purified Adh3. |
| local-linkage | PMID:2943982; PMC369115, pp. 3027 and 3029, disruption results, Figure 5 and Integration of the cloned gene at the ADH3 locus. | supports | The disrupted locus gave the expected DNA fragment shift. After crossing strain 900-17-101a with SF4-1B, all spores lacked Adh3 activity. The authors identify ADH3 as the structural gene for the third yeast isozyme. |
| local-adh3-activity | PMID:2943982; PMC369115, p. 3027, Table 3, activity columns for glucose and glycerol-lactate. | supports | In 900-17-1A the two activities were below 2 and below 3 mU per mg protein. With YEpADH3-9 in the same recipient they were 580 and 1,900, respectively. Strain 301.10a with chromosomal ADH3 gave 150 and 450. The plasmid comparison does not measure native abundance. |
| local-adh3-ha | PMID:17139254; Fig. 7F, p. 5732, and ADH3 expression results, p. 5731. Compare WT, ABY71 and ABY74. | supports | The authors tagged Adh3 at its C terminus with three HA epitopes. Adh3-HA was prominent in the zinc-replete samples and weak during zinc limitation even in the zap1 mutant. |
| local-fusion | PMID:2937632; PMC1166709, pp. 162–163, Figures 1–3 and Table II, mitochondrial and cytosolic columns. | supports | The intact Adh3 construct gave 78% mitochondrial and 21% cytosolic antigen. Replacing the first 28 residues in the Adh1/3 or Adh2/3 fusion shifted these percentages to 5 and 92 or 8 and 89, respectively. The Adh3/2 fusion containing the first 48 Adh3 residues gave 80% mitochondrial antigen. |
| local-fusion-latency | PMID:2937632; PMC1166709, p. 163, Table III and notes. Compare Figure 1 and the separate assay in Table I C. | supports | In the fusion series the mitochondrial fraction showed 34-fold unmasking for intact Adh3 and 55-fold for Adh3/2. This series used a different detergent from Table I. Targeting of a chimera does not establish membrane attachment of native Adh3. |
| local-adh3-orf | UniProtKB:P07246; #/genes/0/geneName, #/genes/0/orderedLocusNames/0 | supports | The reviewed S288C protein entry links ADH3 to YMR083W, the open reading frame scored in the localization atlas. |
| local-adh2-atlas | PMID:24150937; Sheet1, A2305 and B2305, then F, K, P, U, V and AA on row 2305. Headers in row 1. | supports | YMR303C corresponds to ADH2. The calls for control, DTT, peroxide, starvation, Pup2-DAmP and MA3 are cytosol, cytosol, cytosol, cytosol, cytosol and cytosol, respectively. |
| local-adh2-orf | UniProtKB:P00331; #/genes/0/geneName, #/genes/0/orderedLocusNames/0 | supports | The reviewed S288C protein entry links ADH2 to YMR303C, the open reading frame scored in the localization atlas. |
| local-affinity | PMID:3546317; Europe PMC MED, resultList.result[0].abstractText. Comparison of the three wild-type S. cerevisiae isozymes. | supports | With ethanol, isozyme II had Michaelis and inhibition constants reported as 10–20 times lower than those of the other enzymes. The study compared wild-type enzymes produced from cloned genes. |
| local-q2 | PMID:22094012; Table1 genotypes; Figure5; Methods, Cultivation conditions; Results, Ethanol as substrate | supports | Figure5 shows ethanol assimilation and growth in Q2, with ADH2 remaining among ADH1-5; Q4 and Q5 fail to grow on ethanol under these conditions. |
| local-ald3-atlas | PMID:24150937; Sheet1, row 1726, columns A, B, F, K, P, U, V and AA. Headers in row 1. | supports | YMR169C identifies ALD3. All six calls, for control, DTT, peroxide, starvation, Pup2-DAmP and MA3, read cytosol. |
| local-ald3-orf | UniProtKB:P54114; #/genes/0/geneName and #/genes/0/orderedLocusNames/0. | supports | The S288C entry pairs ALD3 with YMR169C, the ORF in the localization workbook. |
| local-acs2-specificity | PMID:19618123; PMC3618671, Strains and Figures 1b, 1d and 1e with Results on antibody specificity. | supports | The antibody identified as 40E10 detected an approximately 75 kDa band in T2-3D and GG621 lacking ACS1. The band was absent from GG625 lacking ACS2. Nuclear and nucleolus-enriched fractions contained an immunoreactive band. |
| local-acs2-label | PMID:19618123; PMC3618671, Figures 1a–b and 2, image headings and legends, and Results describing immunofluorescence. | supports | The Figure 2 column heading reads 41E10. The Figure 2 legend, accompanying text and Figure 1 use 40E10. The paper describes detection by antibody in wild-type and deletion backgrounds. |
| local-acs2-staining | PMID:19618123; PMC3618671, Figure 2a–l and Results on intracellular localization. | supports | Strong nuclear staining appeared in wild-type and acs1 deletion cells. The corresponding acs2 deletion panel lacked that signal. The authors also observed granular or punctate cytosolic staining in some cells. |
| local-residual-method | PMID:10940011; PMC111347, Methods, assay of mitochondrial alcohol dehydrogenase. Table 6 with note a. | supports | The spectrophotometric assay supplied NAD⁺ with ethanol or pentanol separately. Paired readings distinguish exposed activity from activity released on disruption. This difference is the reported internal activity. |
| local-acs1-go | UniProtKB:Q01574; #/uniProtKBCrossReferences/39, id, properties and evidences. | supports | The S288C Acs1 record links GO:0005829 to a direct-assay annotation from SGD with PMID 9711835. |
| local-acs1-atlas | PMID:24150937; Sheet1, row 5, columns A, B, F, K, P, U, V and AA. Headers in row 1. | supports | YAL054C identifies ACS1. All six calls, for control, DTT, peroxide, starvation, Pup2-DAmP and MA3, read nucleus. |
| local-q1 | PMID:22094012; Table1 genotypes; Figure5; Methods, Cultivation conditions; Results, Ethanol as substrate | supports | Figure5 shows ethanol assimilation and growth in Q1, with ADH1 remaining among ADH1-5; Q4 and Q5 fail to grow on ethanol under these conditions. |
| local-q3 | PMID:22094012; Table1 genotypes; Figure5; Methods, Cultivation conditions; Results, Ethanol as substrate | supports | Figure5 shows ethanol assimilation and growth in Q3, with ADH3 remaining among ADH1-5; Q4 and Q5 fail to grow on ethanol under these conditions. |
| local-acs2-cytosol | UniProtKB:P52910; #/uniProtKBCrossReferences/39, id, properties and evidences. | supports | The SGD cytosol annotation on P52910 cites PMIDs 16857587 and 9711835. |
| local-acs2-nucleus | UniProtKB:P52910; #/uniProtKBCrossReferences/41, id, properties and evidences. | supports | P52910 links Acs2 to the nucleus through SGD and cites PMIDs 16857587 and 19618123. |
| local-acs2-optical | PMID:19618123; PMC3618671, Figure 2a–o and legend, Results on the deconvolved optical sections. | supports | The authors compared the Acs2 signal with Nop2 staining and DAPI. They report signal in both the nucleoplasm and the nucleolus. The optical sections in panels m–o include the interior of the nucleus. |
| local-ald2-atlas | PMID:24150937; Sheet1, row 1641, columns A, B, F, K, P, U, V and AA. Headers in row 1. | supports | YMR170C identifies ALD2. All six calls, for control, DTT, peroxide, starvation, Pup2-DAmP and MA3, read cytosol. |
| local-ald2-orf | UniProtKB:P47771; #/genes/0/geneName and #/genes/0/orderedLocusNames/0. | supports | The S288C entry pairs ALD2 with YMR170C, the ORF in the localization workbook. |
| local-acs1-orf | UniProtKB:Q01574; #/genes/0/geneName and #/genes/0/orderedLocusNames/0. | supports | The S288C entry pairs ACS1 with YAL054C, the ORF in the localization workbook. |
| local-adh2-zinc | UniProtKB:P00331; comments[6].cofactors[0] (CHEBI:29105).evidences[0]. | supports | UniProt assigns Zn²⁺ to Adh2 by sequence similarity to UniProtKB:P00330, using ECO:0000250. |
| local-adh1-geometry | DOI:10.2210/pdb4w6z/pdb; 4W6Z, _atom_site and _struct_conn, chains A–D, ZN 401 and 402. See _chem_comp for ETF and 8ID. | supports | Each chain contains two modeled zinc ions. Site 401 contacts Cys43, His66 and Cys153. The fourth recorded ligand is trifluoroethanol in A and C and Glu67 in B and D. Site 402 contacts Cys97, Cys100, Cys103 and Cys111. These are author residue numbers. |
| local-adh1-numbering | UniProtKB:P00330; Entry 240, features[0, 2, 6–12], sequence and uniProtKBCrossReferences[8]. | supports | P00330 links to 4W6Z and annotates removal of the initial methionine. Site 1 includes Cys44, His67, Cys154 and open-state Glu68. Site 2 includes Cys98, Cys101, Cys104 and Cys112. |
| local-adh1-occupancy | DOI:10.2210/pdb4w6z/pdb; 4W6Z PDBx/mmCIF, _atom_site model 1. ZN 401 and ZN 402 in author chains A–D, label_asym_id E/F, I/J, L/M and P/Q. | supports | There are eight zinc atoms at modeled occupancy 1.00 across four Adh1 chains. The coefficient counts two sites per chain. |
| local-adh1-preparation | DOI:10.2210/pdb4w6z/pdb; 4W6Z, _entity_src_gen, _entity_poly, _struct_ref_seq and _atom_site. | supports | The deposited S288C ADH1 construct used YEP13 in yeast strain 302-21#2. All 347 residues align exactly with positions 2–348 of P00330. The model includes the iodinated dinucleotide 8ID in chains A and C. |
| local-adh3-zinc | UniProtKB:P07246; comments[6].cofactors[0] (CHEBI:29105).evidences[0]. | supports | UniProt assigns Zn²⁺ to Adh3 by sequence similarity to UniProtKB:P00330, using ECO:0000250. |
| local-adh1-locus | Entrez:854068; Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag and SGD under Gene-ref_db. | supports | GeneID 854068 identifies the protein-coding yeast gene ADH1 at YOL086C and links it to SGD S000005446. |
| local-adh1-orf | UniProtKB:P00330; Reviewed entry version 240, genes[0] and uniProtKBCrossReferences[28, 31]. | supports | The S288C protein P00330 is encoded by ADH1 at YOL086C. The entry links GeneID 854068 to SGD S000005446. |
| local-adh1-ha | PMID:17139254; Fig. 1C–D and Results, p. 5727. See also Fig. 5F–H, pp. 5730–5731. | supports | ABY69 carrying genomic ADH1 with three C-terminal HA epitopes grew comparably to the parent in the spot test. The Adh1-HA band was stronger in zinc-replete cells. The shift experiment detected the protein after a delay. |
| local-adh3-locus | Entrez:855107; Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag and SGD under Gene-ref_db. | supports | GeneID 855107 identifies the protein-coding yeast gene ADH3 at YMR083W and links it to SGD S000004688. |
| local-adh3-sgd | UniProtKB:P07246; Reviewed entry version 216, genes[0] and uniProtKBCrossReferences[18, 21]. | supports | The S288C protein P07246 is encoded by ADH3 at YMR083W. The entry links GeneID 855107 to SGD S000004688. |
| local-acs2-nucleolus | UniProtKB:P52910; #/uniProtKBCrossReferences/40, id, properties and evidences. | supports | The SGD nucleolus annotation on P52910 cites PMID 19618123, the same antibody study. |
| local-q4-q5 | PMID:22094012; Table 1, p. 34, Q1–Q5. Figure 5a–c and caption, p. 44. | supports | Q1, Q2 and Q3 retain ADH1, ADH2 and ADH3 respectively among the five genes and all three are MATa. Q4 retains ADH4 and is MATα. Q5 retains ADH5 and is MATa. The caption reports no growth on ethanol for Q4 and Q5. The plots show only Q1–Q3. |
| local-adh4-control | UniProtKB:P10127; #/genes/0 and #/uniProtKBCrossReferences/19. | supports | The S288C entry maps the comparison gene ADH4 to YGL256W and SGD:S000003225. This link identifies the locus without establishing the sequence of the W303 allele. |
| local-adh5-control | UniProtKB:P38113; #/genes/0 and #/uniProtKBCrossReferences/18. | supports | The S288C entry maps the comparison gene ADH5 to YBR145W and SGD:S000000349. This link identifies the locus without establishing the sequence of the W303 allele. |
| local-med-19618123 | https://europepmc.org/article/MED/19618123; Europe PMC MED, resultList.result[0], title, pmid, doi and abstractText. | supports | The abstract reports predominantly nuclear Acs2 with a smaller cytosolic pool. It summarizes the same study as the manuscript. The Figure 2 labeling discrepancy is visible only in the image comparison. |
| local-med-9711835 | https://europepmc.org/article/MED/9711835; Europe PMC MED, resultList.result[0], title, pmid, doi and abstractText. | supports | The indexed abstract reports acetate after a glucose pulse in cells with increased ACS1 or ACS2 expression. It does not present a localization result. The Acs1 cytosol annotation remains separate database evidence. |
| local-ald3-direct | PMID:10407263; Printed pp. 830, 832, 837–838, read in the preceding assessment. See the retained Ald3 qualifier and the joint ALD2/ALD3 deletion in that study. | supports | The cleaved recombinant Ald3 preparation oxidized acetaldehyde with NAD. The joint deletion does not establish activity of Ald2 separately. The historical mitochondrial ALD2 name refers to a different locus. |
| local-acs-extract | PMID:8910545; Table I, GG621 and GG625 cell-free extracts, read in the previous assessment. See the retained ACS1 and ACS2 catalyst evidence. | supports | The deletion backgrounds distinguish the acetate and ATP dependent activities. They do not measure contributions from the nucleus or cytosol in intact cells. |
| local-solubility-repeats | https://pmc-oa-opendata.s3.amazonaws.com/PMC5561175.1/41467_2017_359_MOESM4_ESM.xlsx; Supplementary Data 2, rows 7, 679 and 998. See row 3 for ratios in S, AF, AS, BF, BS, CF, CS and DF and unique peptide counts in L, Y, AL, AY, BL, BY, CL and CY. | supports | Adh3 had 15 to 33 unique peptides in each of the eight measurements. Direction-corrected means reproduce 22.8749 after sonication and 24.6079 after carbonate. Adh4 has two defined carbonate ratios and Tat1 has one. Undefined values were omitted from the corresponding checks. |
| local-med-2937632 | https://europepmc.org/article/MED/2937632; Europe PMC MED JSON, #/resultList/result/0. See title, pmid, doi and abstractText. | supports | The abstract describes a location inside the inner membrane. The full text clarifies that the authors mean the matrix side and leave attachment open. The abstract and article report the same study. |
| local-med-10940011 | https://europepmc.org/article/MED/10940011; Europe PMC MED JSON, #/resultList/result/0. See title, pmid, doi and abstractText. | supports | The authors report residual alcohol dehydrogenase activity without ADH3 and NDI1. The substrate-specific values are in Table 6. The abstract and article report the same study. |
| local-med-2188098 | https://europepmc.org/article/MED/2188098; Europe PMC MED JSON, #/resultList/result/0. See title, pmid, doi and abstractText. | supports | The authors identify Gln25 as the start of mature wild-type Adh3. The full paper limits the direct determination to material processed in vitro. The abstract and article report the same study. |
| local-med-2943982 | https://europepmc.org/article/MED/2943982; Europe PMC MED JSON, #/resultList/result/0. See title, pmid, doi and abstractText. | supports | The authors identify the structural gene by integration and distinguish a sequence extension from the rest of the protein. The abstract and article report the same study. |
| local-med-3550419 | https://europepmc.org/article/MED/3550419; Europe PMC MED JSON, #/resultList/result/0. See title, pmid, doi and abstractText. | supports | The authors report a larger Adh3 precursor and its conversion to a smaller form in yeast. Matrix assignment in the paper uses latency and fractionation together. The abstract and article report the same study. |

## Limits And Additional Notes

- Adh3 latency, retention, import and fractionation support a soluble matrix pool. Alkali released 95% of the antigen. Loose association with the inner membrane is possible. Neither membrane integration nor the fraction bound in vivo is established.
- The ADH3 deletion in an ndi1 background left about 28% of the latent ethanol oxidation signal in the tabulated preparation. The two strains do not identify the source of the remaining activity. The tagged reporters, modified precursors and native protein have different evidential scopes.
- The solubility and proximity scores classify relative enrichment. Missing intensities limit the comparisons. The article, supplementary tables, figures and indexed abstract of each study count as one study.
- The zinc count is per crystallographic Adh1 chain. The two Adh2 and Adh3 zinc assignments rely on similarity. The W303 comparisons do not quantify catalytic shares. Q4 and Q5 differ in mating type.
- The Figure 2 heading reads 41E10 while the caption, methods and Figure 1 identify 40E10. The Acs2 assignment depends on the deletion controls. Nucleolar enrichment and cytosolic staining do not measure acetate activation at either site.
- Acs1 gave nuclear calls in the six atlas conditions. Its cytosolic location remains a prediction here. The Acs1 and Acs2 extract activities do not resolve compartment flux. Transfer of acetaldehyde from mitochondria remains unverified.
- The current Ald2 protein has no individual acetaldehyde assignment in this record. No conclusion about inactivity or Ald3 essentiality follows. Backgrounds differ across the biochemical, localization and genetic studies.
- The Ald3 assay used a cleaved recombinant preparation. The combined deletion leaves Ald2 activity unresolved. The soluble Adh3 pool and the Acs2 staining results localize proteins without quantifying flux through the corresponding compartments.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T142727Z-yeast-ethanol-oxidation-and-acetate-activation
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of ethanol degradation
started_at: '2026-12-20T14:27:24.464482Z'
finished_at: '2026-12-20T14:27:27.728749Z'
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
summary: The yeast graph links ethanol oxidation to acetaldehyde oxidation by Ald3
  and acetate activation. The mitochondrial experiments support an Adh3 contribution
  to ethanol oxidation. Acs2 was predominantly nuclear with nucleolar and weaker cytosolic
  signals. The graph retains the cytosolic route without assigning flux through every
  pool.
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
  - path: data/pathways/ethanol-degradation.yaml
    sha256: 61bd06415a2937dc6f41042de6cb7070d4be774612d9921b88dacba5565f3507
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-expression-and-mitochondrial-localization-1220-application.json
    sha256: 3457769b95c8f7dad3140e877bae65b77ea980857ff9d762d7d716183a4f306c
    role: context
  - path: reviews/structured/20261215T054254Z-ald2-catalyst-scope-correction/review.yaml
    sha256: 06d4decf8f3464a5752cf571cb4a8024346360ae03a614d4cd2b7ba8be075af9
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
- target_id: gomodel:YeastPathways_PWY3O-4300
  path: data/pathways/ethanol-degradation.yaml
  label: ethanol degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ethanol-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-4300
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
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-expression-and-mitochondrial-localization-1220/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-expression-and-mitochondrial-localization-1220/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 8208.11s (2:16:48)
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/ethanol-degradation.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-20T14:27:27.728749Z'
  support: supports
  snapshot_sha256: 61bd06415a2937dc6f41042de6cb7070d4be774612d9921b88dacba5565f3507
  summary: The record has 78 top-level edges and 35 references. The yeast ADH1 and
    ADH3 loci match their proteins. The four Adh1 chains in 4W6Z each contain two
    modeled zinc ions. Ald2 and Ald3 have separate cytosolic reporter observations.
    Purified Ald3 supports the retained reaction. The deletion comparisons distinguish
    Acs2 staining from Acs1.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T054254Z-ald2-catalyst-scope-correction/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-20T14:27:27.728749Z'
  support: context_only
  snapshot_sha256: 06d4decf8f3464a5752cf571cb4a8024346360ae03a614d4cd2b7ba8be075af9
  summary: The earlier correction remains valid. The Ald2 reporter identifies a compartment.
    The joint deletion and the direct Ald3 experiment provide no individual Ald2 turnover
    measurement. The unsupported catalyst edge remains absent.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4300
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
  summary: The yeast ADH1 and ADH3 loci match their proteins. The four Adh1 chains
    in 4W6Z each contain two modeled zinc ions. Ald2 and Ald3 have separate cytosolic
    reporter observations. Purified Ald3 supports the retained reaction. The deletion
    comparisons distinguish Acs2 staining from Acs1.
- evidence_id: local-kinetics
  kind: primary_source
  reference: PMID:3546317
  locator: Europe PMC resultList.result[0].abstractText, cloned wild-type yeast ADH
    forms and the comparison with ethanol and butanol.
  snapshot_sha256: e9f47289e8b4e21df6e4950ced1645a46f456c1533bec8a44740b13221e3756d
  support: supports
  summary: The three cloned S. cerevisiae isozymes showed mainly ordered kinetics
    with ethanol. Adh2 had lower Michaelis and inhibition constants for ethanol. The
    longer-chain alcohol comparison with a substituted Adh1 does not establish the
    native Adh3 substrate range.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-ndi1-control
  kind: primary_source
  reference: PMID:10940011
  locator: PMC111347, Tables 1 and 6 with footnote a. Results on residual mitochondrial
    activity just before Table 6.
  snapshot_sha256: ab833ac00171d0296ee20ce8af14c152b8afe3fa65540edc7ef3719cce5035a3
  support: supports
  summary: CEN.PK209-1B lacks NDI1 and CEN.PK289-2B lacks ADH3 and NDI1. The reported
    latency is the difference after and before disruption of washed mitochondria.
    Table 6 presents one preparation per strain. The authors describe similar results
    with an independent preparation.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-residual
  kind: primary_source
  reference: PMID:10940011
  locator: PMC111347, Table 6, before, after and latency rows. Compare Results on
    alcohol dehydrogenase in the double mutant.
  snapshot_sha256: ab833ac00171d0296ee20ce8af14c152b8afe3fa65540edc7ef3719cce5035a3
  support: supports
  summary: Without NDI1, latent ethanol oxidation was 1.09 ± 0.03 with ADH3 and 0.31
    ± 0.01 without it, in µmol per minute per mg mitochondrial protein. The corresponding
    pentanol activities were 0.06 ± 0.01 and below 0.01. Residual ethanol activity
    precludes assigning all mitochondrial activity to Adh3.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh3-map
  kind: primary_source
  reference: DOI:10.1038/s41467-017-00359-0
  locator: Supplementary Data 5, A2:Q2 and A16:Q16. Compare Supplementary Data 2,
    A7:E7 and S7, AF7, AS7, BF7, BS7, CF7, CS7 and DF7.
  snapshot_sha256: b31619df13a0b0b321f9f0e38b425e83f87534ad8ca1c7d454a356eb78f1d1f7
  support: supports
  summary: ADH3 at YMR083W had mean supernatant to pellet ratios of 22.8749 after
    sonication and 24.6079 after carbonate. Its whole-yeast to mitochondrial ratio
    was 0.5795. G16 and Q16 mark soluble and matrix. The soluble, peripheral and integral
    scores were 0.9625, 0.0002 and 0. O16 is blank.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-probe-comparison
  kind: primary_source
  reference: PMID:40524011
  locator: PMC12317151, initial Results on APEX localization, Figure 1G–J and Figure
    EV1, especially panel C.
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
  summary: The wild-type comparison used separate matrix and intermembrane space probes
    and a control without APEX. Mass spectrometry followed affinity recovery of labeled
    proteins. Inner membrane proteins showed mixed patterns depending on topology.
    Preferential labeling indicates proximity but cannot establish solubility.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh3-proximity
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1
  locator: Dataset EV1, Description A12:B20, Normalized signal sum A105:D105 and AC105:AN105,
    MR6 IMS - MR6 Su9 A175:G175 and MR6 Matrix - MR6 mock A74:G74.
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
  summary: For Adh3 (P07246, YMR083W, S000004688), the log₂ difference for the intermembrane
    space probe minus matrix probe was −3.9566. Matrix probe minus mock was +4.5412.
    Both agree with differences of mean log₂ signals from four values per group in
    wild-type MR6.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-matrix-annotation
  kind: database
  reference: UniProtKB:P07246
  locator: '#/comments/9/subcellularLocations/0/location and #/uniProtKBCrossReferences/36,
    including the evidence lists.'
  snapshot_sha256: b5b0b572319caff70d91d2eb95aa313a57a626868dd9c416ab818ba6bba6ef35
  support: supports
  summary: The matrix annotation SL-0170 cites PMIDs 1101965, 2188098 and 2943982.
    The SGD link to GO:0005759 cites PMID 3550419. These links identify sources, which
    address differing aspects of localization and import.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-activity-latency
  kind: primary_source
  reference: PMID:3550419
  locator: PMC365069, p. 298, Tables 1 and 2 with footnotes and Results describing
    the plasmid series in 900-17-1A.
  snapshot_sha256: 168bab7b24ce812fdd8f9578aafe54ccc90469e501e4fe43d7abf23b4e774866
  support: supports
  summary: In the YEpADH3-9 comparison, 94% of ADH activity copurified with mitochondria
    and disruption unmasked activity sevenfold. Fumarase recovery was 76%. With YEpADH2,
    only 0.4% of ADH activity copurified with mitochondria. These are activity fractions,
    distinct from the earlier antigen measurements.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-matrix-retention
  kind: primary_source
  reference: PMID:3550419
  locator: PMC365069, pp. 298–299, Figure 5, Table 2 and Results on matrix localization
    and the m77 comparison.
  snapshot_sha256: 168bab7b24ce812fdd8f9578aafe54ccc90469e501e4fe43d7abf23b4e774866
  support: supports
  summary: The intermembrane space marker was released while wild-type Adh3 activity
    remained with mitoplasts. The authors used this retention together with latency
    to infer a matrix location. They discuss possible binding outside the matrix for
    a modified precursor, m77, whose latency was only twofold.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-precursor
  kind: primary_source
  reference: PMID:3550419
  locator: PMC365069, p. 297, Figures 2–4 and Results on precursor and mature forms.
    Figure 4, lanes b–d.
  snapshot_sha256: 168bab7b24ce812fdd8f9578aafe54ccc90469e501e4fe43d7abf23b4e774866
  support: supports
  summary: In cells expressing wild-type ADH3 from a plasmid, the larger band visible
    during labeling disappeared during the chase while the mature band persisted.
    The time course supports processing in yeast. The gel cannot establish the precise
    first residue of the mature protein.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-antigen-strain
  kind: primary_source
  reference: PMID:2937632
  locator: PMC1166709, pp. 161–162, initial Results, Table I note and discussion of
    the single genomic copy. Compare p. 163, Figure 3 caption.
  snapshot_sha256: ec446198ab54e2eefc78b09a0e09c9563fcac72c6184a9344649e8aaf05e5e4f
  support: supports
  summary: The Table I strain 900-17 lacked cytosolic Adh1 and Adh2 and carried intact
    ADH3 on a plasmid. The authors mention similar localization at genomic dosage
    without showing those data. The fusion assays used a different recipient, 900-17-1A,
    lacking all three isozymes.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-antigen
  kind: primary_source
  reference: PMID:2937632
  locator: PMC1166709, pp. 161–162, first Results subsection, Figure 1 and Table I
    A and B with footnotes.
  snapshot_sha256: ec446198ab54e2eefc78b09a0e09c9563fcac72c6184a9344649e8aaf05e5e4f
  support: supports
  summary: In strain 900-17 carrying YEpADH3-9, 68% of Adh3 antigen fractionated with
    mitochondria, compared with 66% for citrate synthase and 2% for hexokinase. After
    outer membrane disruption, 99% of Adh3 remained with mitoplasts versus 94% for
    citrate synthase and 44% for cytochrome b₂.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-nad-latency
  kind: primary_source
  reference: PMID:2937632
  locator: PMC1166709, pp. 161–162, Table I C and text on NAD⁺ accessibility. Page
    165, final methods paragraph.
  snapshot_sha256: ec446198ab54e2eefc78b09a0e09c9563fcac72c6184a9344649e8aaf05e5e4f
  support: supports
  summary: Ethanol-dependent NAD⁺ reduction gave 94 mU per mg mitochondrial protein
    with intact mitochondria and 2,220 after solubilization. The authors interpret
    this latency as localization on the matrix side of the inner membrane.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-alkali
  kind: primary_source
  reference: PMID:2937632
  locator: PMC1166709, p. 162, Table I D and last paragraph in the left column, read
    with the final paragraph of p. 161.
  snapshot_sha256: ec446198ab54e2eefc78b09a0e09c9563fcac72c6184a9344649e8aaf05e5e4f
  support: supports
  summary: After alkali treatment 95% of Adh3 antigen was in the supernatant. For
    the integral membrane control cytochrome c₁, 90% was in the pellet. The authors
    leave two possibilities open, soluble matrix protein or loose association with
    the matrix face of the inner membrane.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-precursor-entry
  kind: database
  reference: UniProtKB:P07246
  locator: '#/features/0 and #/features/1 including locations, #/sequence/value positions
    25–26 and #/sequence/length.'
  snapshot_sha256: b5b0b572319caff70d91d2eb95aa313a57a626868dd9c416ab818ba6bba6ef35
  support: supports
  summary: The S288C entry assigns residues 1–24 of the 375-residue precursor to a
    transit peptide and starts the chain at Gln25. The next residue is Ser26. The
    transit feature cites PMID 2188098.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-cleavage-proposal
  kind: primary_source
  reference: PMID:2943982
  locator: PMC369115, Discussion on p. 3032, comparison to Adh1 and Adh2, proposed
    cleavage and N-terminal extension.
  snapshot_sha256: 9b58e2c2410a2f68c0a34d69148f0931afdea8a0dd3fee4d94cd5fa425e3216d
  support: supports
  summary: The authors described a 27-residue extension relative to Adh1 and Adh2.
    Ser26 was a proposed mature N terminus, inferred from comparison with other proteins.
    The alignment length is not a measurement of the cleaved segment.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-import
  kind: primary_source
  reference: PMID:2188098
  locator: PMC360641, p. 2803, initial Results and controls, p. 2804, Figure 1A, WT
    lanes, and p. 2806, Discussion.
  snapshot_sha256: 1d6dcbbd7e33c76f50449210107eb7e4ac4e2e9aa9faa2f195593506c392c0af
  support: supports
  summary: The protected product from wild-type precursor in isolated yeast mitochondria
    migrated as a mature species. The authors report loss of protection after mitochondrial
    lysis without showing the control. Their analysis distinguishes translocation
    into the matrix from removal of the presequence.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-mature
  kind: primary_source
  reference: PMID:2188098
  locator: PMC360641, pp. 2805–2806, Mature amino terminus of ADH III and Figure 4
    with the following interpretation.
  snapshot_sha256: 1d6dcbbd7e33c76f50449210107eb7e4ac4e2e9aa9faa2f195593506c392c0af
  support: supports
  summary: Direct sequencing of the purified wild-type enzyme was unsuccessful. Radiolabel
    peaks in cycles 4 and 5 for alanine and cycle 6 for isoleucine placed the start
    of the matrix protease product at Gln25 in vitro. The authors explicitly leave
    the in vivo start unconfirmed.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-map-design
  kind: primary_source
  reference: PMID:28819139
  locator: PMC5561175, Quantitative mapping of mitochondrial proteins, Figure 1 and
    Methods on yeast strains, sample preparation and statistical classification.
  snapshot_sha256: 25bbbde34f60fcc7a047ba8fcdd8971f4ea9c76acaf3827007613aad3d21b2df
  support: supports
  summary: The study of YPH499 derivatives used two biological replicates with label
    reversal. Sonication separated soluble protein from the membrane fraction. Carbonate
    also released peripheral proteins. Classification used both ratios. The class
    scores do not give the fraction of protein present at each site.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-class-design
  kind: primary_source
  reference: PMID:28819139
  locator: PMC5561175, Integrating a map of submitochondrial protein distribution,
    Figure 4f and Methods on inner and outer membrane assignment.
  snapshot_sha256: 25bbbde34f60fcc7a047ba8fcdd8971f4ea9c76acaf3827007613aad3d21b2df
  support: supports
  summary: The study integrated the fractionation results with outer membrane and
    intermembrane space reference proteomes. Solubility and matrix assignment are
    distinct results. Direct comparison of membrane fractions concerned integral proteins.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-early-isozyme
  kind: primary_source
  reference: PMID:1101965
  locator: Europe PMC resultList.result[0].abstractText, comparison of isolated mitochondria
    with total cellular activity.
  snapshot_sha256: dd55afb55e945f8b9f7bdc23655d52f5efa0dbac01f251a113e28048dbec4543
  support: supports
  summary: The authors assigned the activity in their isolated mitochondria to Adh3
    and estimated at most 10% of total cellular activity in mitochondria. Electrophoresis
    resolved five sub-bands. The abstract does not localize them to a mitochondrial
    subcompartment.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-atlas-design
  kind: primary_source
  reference: DOI:10.1093/nar/gkt933
  locator: Advance access p. 1, Introduction, GFP library paragraph.
  snapshot_sha256: cd7208baef193038737d86f83a5c589d8fdda3ca52aceeccb7fb0471a4eb86ca
  support: supports
  summary: The atlas used the yeast GFP collection with proteins tagged at their C
    termini and expressed under their natural promoters.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-atlas-scoring
  kind: primary_source
  reference: DOI:10.1083/jcb.201301120
  locator: pp. 839 and 847–848, GFP library, Image analysis and Detection of autofluorescence.
  snapshot_sha256: 8474d94c7a20cbd3a05ebaaa753dd867c61c2d24bf764e9a37e2438155876f3c
  support: supports
  summary: GFP was integrated at the chromosomal locus. Locations were assigned manually.
    The detection threshold was the untagged mean plus 2.58 standard deviations for
    the condition, with exceptions for recognizable signals other than cytosol or
    ambiguous calls.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh3-atlas
  kind: primary_source
  reference: PMID:24150937
  locator: Sheet1, A518 and B518, then F, K, P, U, V and AA on row 518. Headers in
    row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: YMR083W corresponds to ADH3. The calls for control, DTT, peroxide, starvation,
    Pup2-DAmP and MA3 are mitochondria, mitochondria, mitochondria, mitochondria,
    mitochondria and mitochondria, respectively.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-membrane-annotation
  kind: database
  reference: UniProtKB:P07246
  locator: '#/comments/9/subcellularLocations/1/location and #/uniProtKBCrossReferences/35,
    including both evidence lists.'
  snapshot_sha256: b5b0b572319caff70d91d2eb95aa313a57a626868dd9c416ab818ba6bba6ef35
  support: supports
  summary: UniProtKB assigns SL-0168 and GO:0005743. Both cite only PMID 2937632 for
    this location. The two fields repeat one interpretation of the same experiment.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-contamination
  kind: primary_source
  reference: PMID:28819139
  locator: PMC5561175, Identification of novel mitochondrial proteins, Figure 3 and
    comparison of yeast to mitochondrial abundance.
  snapshot_sha256: 25bbbde34f60fcc7a047ba8fcdd8971f4ea9c76acaf3827007613aad3d21b2df
  support: supports
  summary: The authors discuss co-isolation of proteins from other compartments and
    multiple localization. Lower whole-yeast to mitochondrial ratios indicate mitochondrial
    enrichment. The ratio alone cannot localize a protein within mitochondria.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-ambiguous
  kind: primary_source
  reference: DOI:10.1038/s41467-017-00359-0
  locator: Supplementary Data 5, A2:Q2 and A14:Q15. Compare the class flags in G–J
    to the model scores in K–M.
  snapshot_sha256: b31619df13a0b0b321f9f0e38b425e83f87534ad8ca1c7d454a356eb78f1d1f7
  support: supports
  summary: ADH1 and ADH2 both carry the ambiguous flag in J and no compartment flag
    in N–Q. Their whole-yeast to mitochondrial ratios are 18.8 and 31.0. Their recovery
    in the preparation alone does not confirm mitochondrial residence.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh1-proximity
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1
  locator: Dataset EV1, Normalized signal sum A16:D16 and AC16:AN16, MR6 IMS - MR6
    Su9 A286:G286 and MR6 Matrix - MR6 mock A102:G102.
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
  summary: For Adh1, the intermembrane space versus matrix log₂ difference was +4.4123.
    Matrix versus mock was −4.9651. This contrasts with Adh3. Relative enrichment
    over the matrix probe alone cannot distinguish the intermembrane space from material
    outside mitochondria.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-sites
  kind: database
  reference: UniProtKB:P07246
  locator: '#/features/2 and #/features/6 through #/features/12, ligand, location
    and evidence for each feature.'
  snapshot_sha256: b5b0b572319caff70d91d2eb95aa313a57a626868dd9c416ab818ba6bba6ef35
  support: supports
  summary: All eight zinc-binding site features, at precursor positions 71, 94, 95,
    125, 128, 131, 139 and 181, trace to P00330. Eight annotated positions do not
    imply eight ions or establish occupancy in yeast.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-conservation
  kind: primary_source
  reference: PMID:2943982
  locator: PMC369115, p. 3032, Table 5 and first paragraph beneath it.
  snapshot_sha256: 9b58e2c2410a2f68c0a34d69148f0931afdea8a0dd3fee4d94cd5fa425e3216d
  support: supports
  summary: The Adh3 sequence conserved the sites compared with yeast Adh1 for the
    active site, cofactor and noncatalytic zinc. The comparison does not measure bound
    zinc in purified Adh3.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-linkage
  kind: primary_source
  reference: PMID:2943982
  locator: PMC369115, pp. 3027 and 3029, disruption results, Figure 5 and Integration
    of the cloned gene at the ADH3 locus.
  snapshot_sha256: 9b58e2c2410a2f68c0a34d69148f0931afdea8a0dd3fee4d94cd5fa425e3216d
  support: supports
  summary: The disrupted locus gave the expected DNA fragment shift. After crossing
    strain 900-17-101a with SF4-1B, all spores lacked Adh3 activity. The authors identify
    ADH3 as the structural gene for the third yeast isozyme.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh3-activity
  kind: primary_source
  reference: PMID:2943982
  locator: PMC369115, p. 3027, Table 3, activity columns for glucose and glycerol-lactate.
  snapshot_sha256: 9b58e2c2410a2f68c0a34d69148f0931afdea8a0dd3fee4d94cd5fa425e3216d
  support: supports
  summary: In 900-17-1A the two activities were below 2 and below 3 mU per mg protein.
    With YEpADH3-9 in the same recipient they were 580 and 1,900, respectively. Strain
    301.10a with chromosomal ADH3 gave 150 and 450. The plasmid comparison does not
    measure native abundance.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh3-ha
  kind: primary_source
  reference: PMID:17139254
  locator: Fig. 7F, p. 5732, and ADH3 expression results, p. 5731. Compare WT, ABY71
    and ABY74.
  snapshot_sha256: ae512eab8a40af958b3340f4c53851334dec17f1df263deab6634db08a856355
  support: supports
  summary: The authors tagged Adh3 at its C terminus with three HA epitopes. Adh3-HA
    was prominent in the zinc-replete samples and weak during zinc limitation even
    in the zap1 mutant.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-fusion
  kind: primary_source
  reference: PMID:2937632
  locator: PMC1166709, pp. 162–163, Figures 1–3 and Table II, mitochondrial and cytosolic
    columns.
  snapshot_sha256: ec446198ab54e2eefc78b09a0e09c9563fcac72c6184a9344649e8aaf05e5e4f
  support: supports
  summary: The intact Adh3 construct gave 78% mitochondrial and 21% cytosolic antigen.
    Replacing the first 28 residues in the Adh1/3 or Adh2/3 fusion shifted these percentages
    to 5 and 92 or 8 and 89, respectively. The Adh3/2 fusion containing the first
    48 Adh3 residues gave 80% mitochondrial antigen.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-fusion-latency
  kind: primary_source
  reference: PMID:2937632
  locator: PMC1166709, p. 163, Table III and notes. Compare Figure 1 and the separate
    assay in Table I C.
  snapshot_sha256: ec446198ab54e2eefc78b09a0e09c9563fcac72c6184a9344649e8aaf05e5e4f
  support: supports
  summary: In the fusion series the mitochondrial fraction showed 34-fold unmasking
    for intact Adh3 and 55-fold for Adh3/2. This series used a different detergent
    from Table I. Targeting of a chimera does not establish membrane attachment of
    native Adh3.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh3-orf
  kind: database
  reference: UniProtKB:P07246
  locator: '#/genes/0/geneName, #/genes/0/orderedLocusNames/0'
  snapshot_sha256: b5b0b572319caff70d91d2eb95aa313a57a626868dd9c416ab818ba6bba6ef35
  support: supports
  summary: The reviewed S288C protein entry links ADH3 to YMR083W, the open reading
    frame scored in the localization atlas.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh2-atlas
  kind: primary_source
  reference: PMID:24150937
  locator: Sheet1, A2305 and B2305, then F, K, P, U, V and AA on row 2305. Headers
    in row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: YMR303C corresponds to ADH2. The calls for control, DTT, peroxide, starvation,
    Pup2-DAmP and MA3 are cytosol, cytosol, cytosol, cytosol, cytosol and cytosol,
    respectively.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh2-orf
  kind: database
  reference: UniProtKB:P00331
  locator: '#/genes/0/geneName, #/genes/0/orderedLocusNames/0'
  snapshot_sha256: bd965e7606ec92960bffdbde8cfaece0d4e9f63eb4cdbc778ebd1b0ee07dff0a
  support: supports
  summary: The reviewed S288C protein entry links ADH2 to YMR303C, the open reading
    frame scored in the localization atlas.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-affinity
  kind: primary_source
  reference: PMID:3546317
  locator: Europe PMC MED, resultList.result[0].abstractText. Comparison of the three
    wild-type S. cerevisiae isozymes.
  snapshot_sha256: e9f47289e8b4e21df6e4950ced1645a46f456c1533bec8a44740b13221e3756d
  support: supports
  summary: With ethanol, isozyme II had Michaelis and inhibition constants reported
    as 10–20 times lower than those of the other enzymes. The study compared wild-type
    enzymes produced from cloned genes.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-q2
  kind: primary_source
  reference: PMID:22094012
  locator: Table1 genotypes; Figure5; Methods, Cultivation conditions; Results, Ethanol
    as substrate
  snapshot_sha256: 169c09ca45ba81eba4769418047ea883678b75a056c9e1acb4fa3d89e052adec
  support: supports
  summary: Figure5 shows ethanol assimilation and growth in Q2, with ADH2 remaining
    among ADH1-5; Q4 and Q5 fail to grow on ethanol under these conditions.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-ald3-atlas
  kind: primary_source
  reference: PMID:24150937
  locator: Sheet1, row 1726, columns A, B, F, K, P, U, V and AA. Headers in row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: YMR169C identifies ALD3. All six calls, for control, DTT, peroxide, starvation,
    Pup2-DAmP and MA3, read cytosol.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-ald3-orf
  kind: database
  reference: UniProtKB:P54114
  locator: '#/genes/0/geneName and #/genes/0/orderedLocusNames/0.'
  snapshot_sha256: 21cdcae7adf9759f94bcfd056e53ddc1c645bc23a6a9329b20b072b2354c1b3c
  support: supports
  summary: The S288C entry pairs ALD3 with YMR169C, the ORF in the localization workbook.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-acs2-specificity
  kind: primary_source
  reference: PMID:19618123
  locator: PMC3618671, Strains and Figures 1b, 1d and 1e with Results on antibody
    specificity.
  snapshot_sha256: 082548f5fe65ece4b5077b5705c097004cd004574347b8674010d4a9d7948cac
  support: supports
  summary: The antibody identified as 40E10 detected an approximately 75 kDa band
    in T2-3D and GG621 lacking ACS1. The band was absent from GG625 lacking ACS2.
    Nuclear and nucleolus-enriched fractions contained an immunoreactive band.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-acs2-label
  kind: primary_source
  reference: PMID:19618123
  locator: PMC3618671, Figures 1a–b and 2, image headings and legends, and Results
    describing immunofluorescence.
  snapshot_sha256: 082548f5fe65ece4b5077b5705c097004cd004574347b8674010d4a9d7948cac
  support: supports
  summary: The Figure 2 column heading reads 41E10. The Figure 2 legend, accompanying
    text and Figure 1 use 40E10. The paper describes detection by antibody in wild-type
    and deletion backgrounds.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-acs2-staining
  kind: primary_source
  reference: PMID:19618123
  locator: PMC3618671, Figure 2a–l and Results on intracellular localization.
  snapshot_sha256: 082548f5fe65ece4b5077b5705c097004cd004574347b8674010d4a9d7948cac
  support: supports
  summary: Strong nuclear staining appeared in wild-type and acs1 deletion cells.
    The corresponding acs2 deletion panel lacked that signal. The authors also observed
    granular or punctate cytosolic staining in some cells.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-residual-method
  kind: primary_source
  reference: PMID:10940011
  locator: PMC111347, Methods, assay of mitochondrial alcohol dehydrogenase. Table
    6 with note a.
  snapshot_sha256: ab833ac00171d0296ee20ce8af14c152b8afe3fa65540edc7ef3719cce5035a3
  support: supports
  summary: The spectrophotometric assay supplied NAD⁺ with ethanol or pentanol separately.
    Paired readings distinguish exposed activity from activity released on disruption.
    This difference is the reported internal activity.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-acs1-go
  kind: database
  reference: UniProtKB:Q01574
  locator: '#/uniProtKBCrossReferences/39, id, properties and evidences.'
  snapshot_sha256: c5ff07a5a2d28c2b47677d855d36296a4280985902c1e59c7231eff962912f82
  support: supports
  summary: The S288C Acs1 record links GO:0005829 to a direct-assay annotation from
    SGD with PMID 9711835.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-acs1-atlas
  kind: primary_source
  reference: PMID:24150937
  locator: Sheet1, row 5, columns A, B, F, K, P, U, V and AA. Headers in row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: YAL054C identifies ACS1. All six calls, for control, DTT, peroxide, starvation,
    Pup2-DAmP and MA3, read nucleus.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-q1
  kind: primary_source
  reference: PMID:22094012
  locator: Table1 genotypes; Figure5; Methods, Cultivation conditions; Results, Ethanol
    as substrate
  snapshot_sha256: 169c09ca45ba81eba4769418047ea883678b75a056c9e1acb4fa3d89e052adec
  support: supports
  summary: Figure5 shows ethanol assimilation and growth in Q1, with ADH1 remaining
    among ADH1-5; Q4 and Q5 fail to grow on ethanol under these conditions.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-q3
  kind: primary_source
  reference: PMID:22094012
  locator: Table1 genotypes; Figure5; Methods, Cultivation conditions; Results, Ethanol
    as substrate
  snapshot_sha256: 169c09ca45ba81eba4769418047ea883678b75a056c9e1acb4fa3d89e052adec
  support: supports
  summary: Figure5 shows ethanol assimilation and growth in Q3, with ADH3 remaining
    among ADH1-5; Q4 and Q5 fail to grow on ethanol under these conditions.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-acs2-cytosol
  kind: database
  reference: UniProtKB:P52910
  locator: '#/uniProtKBCrossReferences/39, id, properties and evidences.'
  snapshot_sha256: 8a549693fe33154ea5058a2ca7e5e7d507779b40cc68b2e9e22a69803e92badf
  support: supports
  summary: The SGD cytosol annotation on P52910 cites PMIDs 16857587 and 9711835.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-acs2-nucleus
  kind: database
  reference: UniProtKB:P52910
  locator: '#/uniProtKBCrossReferences/41, id, properties and evidences.'
  snapshot_sha256: 8a549693fe33154ea5058a2ca7e5e7d507779b40cc68b2e9e22a69803e92badf
  support: supports
  summary: P52910 links Acs2 to the nucleus through SGD and cites PMIDs 16857587 and
    19618123.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-acs2-optical
  kind: primary_source
  reference: PMID:19618123
  locator: PMC3618671, Figure 2a–o and legend, Results on the deconvolved optical
    sections.
  snapshot_sha256: 082548f5fe65ece4b5077b5705c097004cd004574347b8674010d4a9d7948cac
  support: supports
  summary: The authors compared the Acs2 signal with Nop2 staining and DAPI. They
    report signal in both the nucleoplasm and the nucleolus. The optical sections
    in panels m–o include the interior of the nucleus.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-ald2-atlas
  kind: primary_source
  reference: PMID:24150937
  locator: Sheet1, row 1641, columns A, B, F, K, P, U, V and AA. Headers in row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: YMR170C identifies ALD2. All six calls, for control, DTT, peroxide, starvation,
    Pup2-DAmP and MA3, read cytosol.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-ald2-orf
  kind: database
  reference: UniProtKB:P47771
  locator: '#/genes/0/geneName and #/genes/0/orderedLocusNames/0.'
  snapshot_sha256: 36de5c28317838b97c4b142e49744202be04249d2f800db77d88cc54ed5fd96b
  support: supports
  summary: The S288C entry pairs ALD2 with YMR170C, the ORF in the localization workbook.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-acs1-orf
  kind: database
  reference: UniProtKB:Q01574
  locator: '#/genes/0/geneName and #/genes/0/orderedLocusNames/0.'
  snapshot_sha256: c5ff07a5a2d28c2b47677d855d36296a4280985902c1e59c7231eff962912f82
  support: supports
  summary: The S288C entry pairs ACS1 with YAL054C, the ORF in the localization workbook.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh2-zinc
  kind: database
  reference: UniProtKB:P00331
  locator: comments[6].cofactors[0] (CHEBI:29105).evidences[0].
  snapshot_sha256: bd965e7606ec92960bffdbde8cfaece0d4e9f63eb4cdbc778ebd1b0ee07dff0a
  support: supports
  summary: UniProt assigns Zn²⁺ to Adh2 by sequence similarity to UniProtKB:P00330,
    using ECO:0000250.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh1-geometry
  kind: database
  reference: DOI:10.2210/pdb4w6z/pdb
  locator: 4W6Z, _atom_site and _struct_conn, chains A–D, ZN 401 and 402. See _chem_comp
    for ETF and 8ID.
  snapshot_sha256: 9fc8fa837e5f640361b44e60c155540a5e538f807eb3a966cc243a58b7385fd9
  support: supports
  summary: Each chain contains two modeled zinc ions. Site 401 contacts Cys43, His66
    and Cys153. The fourth recorded ligand is trifluoroethanol in A and C and Glu67
    in B and D. Site 402 contacts Cys97, Cys100, Cys103 and Cys111. These are author
    residue numbers.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh1-numbering
  kind: database
  reference: UniProtKB:P00330
  locator: Entry 240, features[0, 2, 6–12], sequence and uniProtKBCrossReferences[8].
  snapshot_sha256: e2519c06af995910acd4c1dd61da51efa6f91345107bc443d6d10d953ffc6827
  support: supports
  summary: P00330 links to 4W6Z and annotates removal of the initial methionine. Site
    1 includes Cys44, His67, Cys154 and open-state Glu68. Site 2 includes Cys98, Cys101,
    Cys104 and Cys112.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh1-occupancy
  kind: database
  reference: DOI:10.2210/pdb4w6z/pdb
  locator: 4W6Z PDBx/mmCIF, _atom_site model 1. ZN 401 and ZN 402 in author chains
    A–D, label_asym_id E/F, I/J, L/M and P/Q.
  snapshot_sha256: 9fc8fa837e5f640361b44e60c155540a5e538f807eb3a966cc243a58b7385fd9
  support: supports
  summary: There are eight zinc atoms at modeled occupancy 1.00 across four Adh1 chains.
    The coefficient counts two sites per chain.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh1-preparation
  kind: database
  reference: DOI:10.2210/pdb4w6z/pdb
  locator: 4W6Z, _entity_src_gen, _entity_poly, _struct_ref_seq and _atom_site.
  snapshot_sha256: 9fc8fa837e5f640361b44e60c155540a5e538f807eb3a966cc243a58b7385fd9
  support: supports
  summary: The deposited S288C ADH1 construct used YEP13 in yeast strain 302-21#2.
    All 347 residues align exactly with positions 2–348 of P00330. The model includes
    the iodinated dinucleotide 8ID in chains A and C.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh3-zinc
  kind: database
  reference: UniProtKB:P07246
  locator: comments[6].cofactors[0] (CHEBI:29105).evidences[0].
  snapshot_sha256: b5b0b572319caff70d91d2eb95aa313a57a626868dd9c416ab818ba6bba6ef35
  support: supports
  summary: UniProt assigns Zn²⁺ to Adh3 by sequence similarity to UniProtKB:P00330,
    using ECO:0000250.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh1-locus
  kind: database
  reference: Entrez:854068
  locator: Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag
    and SGD under Gene-ref_db.
  snapshot_sha256: 18249641d038adc539d09128963bf2664b16fc14e607edbdb8c374558a161c41
  support: supports
  summary: GeneID 854068 identifies the protein-coding yeast gene ADH1 at YOL086C
    and links it to SGD S000005446.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh1-orf
  kind: database
  reference: UniProtKB:P00330
  locator: Reviewed entry version 240, genes[0] and uniProtKBCrossReferences[28, 31].
  snapshot_sha256: e2519c06af995910acd4c1dd61da51efa6f91345107bc443d6d10d953ffc6827
  support: supports
  summary: The S288C protein P00330 is encoded by ADH1 at YOL086C. The entry links
    GeneID 854068 to SGD S000005446.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh1-ha
  kind: primary_source
  reference: PMID:17139254
  locator: Fig. 1C–D and Results, p. 5727. See also Fig. 5F–H, pp. 5730–5731.
  snapshot_sha256: ae512eab8a40af958b3340f4c53851334dec17f1df263deab6634db08a856355
  support: supports
  summary: ABY69 carrying genomic ADH1 with three C-terminal HA epitopes grew comparably
    to the parent in the spot test. The Adh1-HA band was stronger in zinc-replete
    cells. The shift experiment detected the protein after a delay.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh3-locus
  kind: database
  reference: Entrez:855107
  locator: Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag
    and SGD under Gene-ref_db.
  snapshot_sha256: 1a9107f8fd3ec593c77dbdb68dc71119795c468f16cc51b373c8467876feff5a
  support: supports
  summary: GeneID 855107 identifies the protein-coding yeast gene ADH3 at YMR083W
    and links it to SGD S000004688.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh3-sgd
  kind: database
  reference: UniProtKB:P07246
  locator: Reviewed entry version 216, genes[0] and uniProtKBCrossReferences[18, 21].
  snapshot_sha256: b5b0b572319caff70d91d2eb95aa313a57a626868dd9c416ab818ba6bba6ef35
  support: supports
  summary: The S288C protein P07246 is encoded by ADH3 at YMR083W. The entry links
    GeneID 855107 to SGD S000004688.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-acs2-nucleolus
  kind: database
  reference: UniProtKB:P52910
  locator: '#/uniProtKBCrossReferences/40, id, properties and evidences.'
  snapshot_sha256: 8a549693fe33154ea5058a2ca7e5e7d507779b40cc68b2e9e22a69803e92badf
  support: supports
  summary: The SGD nucleolus annotation on P52910 cites PMID 19618123, the same antibody
    study.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-q4-q5
  kind: primary_source
  reference: PMID:22094012
  locator: Table 1, p. 34, Q1–Q5. Figure 5a–c and caption, p. 44.
  snapshot_sha256: 169c09ca45ba81eba4769418047ea883678b75a056c9e1acb4fa3d89e052adec
  support: supports
  summary: Q1, Q2 and Q3 retain ADH1, ADH2 and ADH3 respectively among the five genes
    and all three are MATa. Q4 retains ADH4 and is MATα. Q5 retains ADH5 and is MATa.
    The caption reports no growth on ethanol for Q4 and Q5. The plots show only Q1–Q3.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh4-control
  kind: database
  reference: UniProtKB:P10127
  locator: '#/genes/0 and #/uniProtKBCrossReferences/19.'
  snapshot_sha256: e17b4a3281a77859f6716fb9072a8282ceffe3efb7ebbaf208589f1c18573cfd
  support: supports
  summary: The S288C entry maps the comparison gene ADH4 to YGL256W and SGD:S000003225.
    This link identifies the locus without establishing the sequence of the W303 allele.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh5-control
  kind: database
  reference: UniProtKB:P38113
  locator: '#/genes/0 and #/uniProtKBCrossReferences/18.'
  snapshot_sha256: a19cdee97684d2e8ab44d85aeb4ecc4963b0701ae80d5028ceb5a19aa7d06845
  support: supports
  summary: The S288C entry maps the comparison gene ADH5 to YBR145W and SGD:S000000349.
    This link identifies the locus without establishing the sequence of the W303 allele.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-med-19618123
  kind: primary_source
  reference: https://europepmc.org/article/MED/19618123
  locator: Europe PMC MED, resultList.result[0], title, pmid, doi and abstractText.
  snapshot_sha256: 4f78d317edc7474e4e08c3045047f07f1c26a640a42d3b8ba5380658533691f9
  support: supports
  summary: The abstract reports predominantly nuclear Acs2 with a smaller cytosolic
    pool. It summarizes the same study as the manuscript. The Figure 2 labeling discrepancy
    is visible only in the image comparison.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-med-9711835
  kind: primary_source
  reference: https://europepmc.org/article/MED/9711835
  locator: Europe PMC MED, resultList.result[0], title, pmid, doi and abstractText.
  snapshot_sha256: b77eff74b5bcef08feccc0f3ad56a5bcfee478f1a4d6f7d3a979b701cb2dd133
  support: supports
  summary: The indexed abstract reports acetate after a glucose pulse in cells with
    increased ACS1 or ACS2 expression. It does not present a localization result.
    The Acs1 cytosol annotation remains separate database evidence.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-ald3-direct
  kind: primary_source
  reference: PMID:10407263
  locator: Printed pp. 830, 832, 837–838, read in the preceding assessment. See the
    retained Ald3 qualifier and the joint ALD2/ALD3 deletion in that study.
  snapshot_sha256: 75b6677592ceb2b95db16accb4b72851080354e6fb53328b5cfb86ad384b25c4
  support: supports
  summary: The cleaved recombinant Ald3 preparation oxidized acetaldehyde with NAD.
    The joint deletion does not establish activity of Ald2 separately. The historical
    mitochondrial ALD2 name refers to a different locus.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-acs-extract
  kind: primary_source
  reference: PMID:8910545
  locator: Table I, GG621 and GG625 cell-free extracts, read in the previous assessment.
    See the retained ACS1 and ACS2 catalyst evidence.
  snapshot_sha256: b222f72f51a2ee1817c6335f8671224ec68a929208c43f9472c423af826e77dd
  support: supports
  summary: The deletion backgrounds distinguish the acetate and ATP dependent activities.
    They do not measure contributions from the nucleus or cytosol in intact cells.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-solubility-repeats
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5561175.1/41467_2017_359_MOESM4_ESM.xlsx
  locator: Supplementary Data 2, rows 7, 679 and 998. See row 3 for ratios in S, AF,
    AS, BF, BS, CF, CS and DF and unique peptide counts in L, Y, AL, AY, BL, BY, CL
    and CY.
  snapshot_sha256: 92817f80b8f41954a4379cd073a50efe3e829756663eedf792f718545d518a6b
  support: supports
  summary: Adh3 had 15 to 33 unique peptides in each of the eight measurements. Direction-corrected
    means reproduce 22.8749 after sonication and 24.6079 after carbonate. Adh4 has
    two defined carbonate ratios and Tat1 has one. Undefined values were omitted from
    the corresponding checks.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-med-2937632
  kind: primary_source
  reference: https://europepmc.org/article/MED/2937632
  locator: 'Europe PMC MED JSON, #/resultList/result/0. See title, pmid, doi and abstractText.'
  snapshot_sha256: 4423547d732c58763bf0903789f1ab23b7e8953728ef226ca6cf4433a3367a74
  support: supports
  summary: The abstract describes a location inside the inner membrane. The full text
    clarifies that the authors mean the matrix side and leave attachment open. The
    abstract and article report the same study.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-med-10940011
  kind: primary_source
  reference: https://europepmc.org/article/MED/10940011
  locator: 'Europe PMC MED JSON, #/resultList/result/0. See title, pmid, doi and abstractText.'
  snapshot_sha256: d198648f9c199ba25c30fa60162678fcf51c5623174af970b43fb28f84d65215
  support: supports
  summary: The authors report residual alcohol dehydrogenase activity without ADH3
    and NDI1. The substrate-specific values are in Table 6. The abstract and article
    report the same study.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-med-2188098
  kind: primary_source
  reference: https://europepmc.org/article/MED/2188098
  locator: 'Europe PMC MED JSON, #/resultList/result/0. See title, pmid, doi and abstractText.'
  snapshot_sha256: 77cf7c9d31bdf879ae2f33e149a474a0fb96ab4227dad18b1cbd4015683f8a86
  support: supports
  summary: The authors identify Gln25 as the start of mature wild-type Adh3. The full
    paper limits the direct determination to material processed in vitro. The abstract
    and article report the same study.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-med-2943982
  kind: primary_source
  reference: https://europepmc.org/article/MED/2943982
  locator: 'Europe PMC MED JSON, #/resultList/result/0. See title, pmid, doi and abstractText.'
  snapshot_sha256: 7d785c2ce00ca4f232cbb5f7a3d72014fad97a98f16f17e943c37fcec8e0909b
  support: supports
  summary: The authors identify the structural gene by integration and distinguish
    a sequence extension from the rest of the protein. The abstract and article report
    the same study.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-med-3550419
  kind: primary_source
  reference: https://europepmc.org/article/MED/3550419
  locator: 'Europe PMC MED JSON, #/resultList/result/0. See title, pmid, doi and abstractText.'
  snapshot_sha256: b1c30eed0466bd4f7ee34dc838f8f4f73c7d7fd220f50fdc27629f7b8e87f9ac
  support: supports
  summary: The authors report a larger Adh3 precursor and its conversion to a smaller
    form in yeast. Matrix assignment in the paper uses latency and fractionation together.
    The abstract and article report the same study.
  accessed_at: '2026-12-20T14:27:27.728749Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The yeast graph links ethanol oxidation to acetaldehyde oxidation by Ald3
    and acetate activation. The mitochondrial experiments support an Adh3 contribution
    to ethanol oxidation. Acs2 was predominantly nuclear with nucleolar and weaker
    cytosolic signals. The graph retains the cytosolic route without assigning flux
    through every pool.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
  evidence_ids:
  - native
  - local-kinetics
  - local-ndi1-control
  - local-residual
  - local-adh3-map
  - local-probe-comparison
  - local-adh3-proximity
  - local-matrix-annotation
  - local-activity-latency
  - local-matrix-retention
  - local-precursor
  - local-antigen-strain
  - local-antigen
  - local-nad-latency
  - local-alkali
  - local-precursor-entry
  - local-cleavage-proposal
  - local-import
  - local-mature
  - local-map-design
  - local-class-design
  - local-early-isozyme
  - local-atlas-design
  - local-atlas-scoring
  - local-adh3-atlas
  - local-membrane-annotation
  - local-contamination
  - local-ambiguous
  - local-adh1-proximity
  - local-sites
  - local-conservation
  - local-linkage
  - local-adh3-activity
  - local-adh3-ha
  - local-fusion
  - local-fusion-latency
  - local-adh3-orf
  - local-adh2-atlas
  - local-adh2-orf
  - local-affinity
  - local-q2
  - local-ald3-atlas
  - local-ald3-orf
  - local-acs2-specificity
  - local-acs2-label
  - local-acs2-staining
  - local-residual-method
  - local-acs1-go
  - local-acs1-atlas
  - local-q1
  - local-q3
  - local-acs2-cytosol
  - local-acs2-nucleus
  - local-acs2-optical
  - local-ald2-atlas
  - local-ald2-orf
  - local-acs1-orf
  - local-adh2-zinc
  - local-adh1-geometry
  - local-adh1-numbering
  - local-adh1-occupancy
  - local-adh1-preparation
  - local-adh3-zinc
  - local-adh1-locus
  - local-adh1-orf
  - local-adh1-ha
  - local-adh3-locus
  - local-adh3-sgd
  - local-acs2-nucleolus
  - local-q4-q5
  - local-adh4-control
  - local-adh5-control
  - local-med-19618123
  - local-med-9711835
  - local-ald3-direct
  - local-acs-extract
  - local-solubility-repeats
  - local-med-2937632
  - local-med-10940011
  - local-med-2188098
  - local-med-2943982
  - local-med-3550419
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The yeast ADH1 and ADH3 loci match their proteins. The four Adh1 chains
    in 4W6Z each contain two modeled zinc ions. Ald2 and Ald3 have separate cytosolic
    reporter observations. Purified Ald3 supports the retained reaction. The deletion
    comparisons distinguish Acs2 staining from Acs1. Checked the original latency
    controls, the alkali fractions, the ADH3 import comparisons and the solubility
    and proximity tables. Compared the protein assignments with the yeast locus records
    and reporter calls. Compared the W303 backgrounds with the ethanol results, inspected
    the zinc sites by chain and checked the Acs2 immunoblots and optical sections
    against both deletion controls. The Acs1 cytosol assignment relies on the database
    annotation. The cited abstract does not establish localization.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
  evidence_ids:
  - native
  - local-kinetics
  - local-ndi1-control
  - local-residual
  - local-adh3-map
  - local-probe-comparison
  - local-adh3-proximity
  - local-matrix-annotation
  - local-activity-latency
  - local-matrix-retention
  - local-precursor
  - local-antigen-strain
  - local-antigen
  - local-nad-latency
  - local-alkali
  - local-precursor-entry
  - local-cleavage-proposal
  - local-import
  - local-mature
  - local-map-design
  - local-class-design
  - local-early-isozyme
  - local-atlas-design
  - local-atlas-scoring
  - local-adh3-atlas
  - local-membrane-annotation
  - local-contamination
  - local-ambiguous
  - local-adh1-proximity
  - local-sites
  - local-conservation
  - local-linkage
  - local-adh3-activity
  - local-adh3-ha
  - local-fusion
  - local-fusion-latency
  - local-adh3-orf
  - local-adh2-atlas
  - local-adh2-orf
  - local-affinity
  - local-q2
  - local-ald3-atlas
  - local-ald3-orf
  - local-acs2-specificity
  - local-acs2-label
  - local-acs2-staining
  - local-residual-method
  - local-acs1-go
  - local-acs1-atlas
  - local-q1
  - local-q3
  - local-acs2-cytosol
  - local-acs2-nucleus
  - local-acs2-optical
  - local-ald2-atlas
  - local-ald2-orf
  - local-acs1-orf
  - local-adh2-zinc
  - local-adh1-geometry
  - local-adh1-numbering
  - local-adh1-occupancy
  - local-adh1-preparation
  - local-adh3-zinc
  - local-adh1-locus
  - local-adh1-orf
  - local-adh1-ha
  - local-adh3-locus
  - local-adh3-sgd
  - local-acs2-nucleolus
  - local-q4-q5
  - local-adh4-control
  - local-adh5-control
  - local-med-19618123
  - local-med-9711835
  - local-ald3-direct
  - local-acs-extract
  - local-solubility-repeats
  - local-med-2937632
  - local-med-10940011
  - local-med-2188098
  - local-med-2943982
  - local-med-3550419
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: unknown
  summary: The earlier correction remains valid. The Ald2 reporter identifies a compartment.
    The joint deletion and the direct Ald3 experiment provide no individual Ald2 turnover
    measurement. The unsupported catalyst edge remains absent.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
  evidence_ids:
  - native
  - local-kinetics
  - local-ndi1-control
  - local-residual
  - local-adh3-map
  - local-probe-comparison
  - local-adh3-proximity
  - local-matrix-annotation
  - local-activity-latency
  - local-matrix-retention
  - local-precursor
  - local-antigen-strain
  - local-antigen
  - local-nad-latency
  - local-alkali
  - local-precursor-entry
  - local-cleavage-proposal
  - local-import
  - local-mature
  - local-map-design
  - local-class-design
  - local-early-isozyme
  - local-atlas-design
  - local-atlas-scoring
  - local-adh3-atlas
  - local-membrane-annotation
  - local-contamination
  - local-ambiguous
  - local-adh1-proximity
  - local-sites
  - local-conservation
  - local-linkage
  - local-adh3-activity
  - local-adh3-ha
  - local-fusion
  - local-fusion-latency
  - local-adh3-orf
  - local-adh2-atlas
  - local-adh2-orf
  - local-affinity
  - local-q2
  - local-ald3-atlas
  - local-ald3-orf
  - local-acs2-specificity
  - local-acs2-label
  - local-acs2-staining
  - local-residual-method
  - local-acs1-go
  - local-acs1-atlas
  - local-q1
  - local-q3
  - local-acs2-cytosol
  - local-acs2-nucleus
  - local-acs2-optical
  - local-ald2-atlas
  - local-ald2-orf
  - local-acs1-orf
  - local-adh2-zinc
  - local-adh1-geometry
  - local-adh1-numbering
  - local-adh1-occupancy
  - local-adh1-preparation
  - local-adh3-zinc
  - local-adh1-locus
  - local-adh1-orf
  - local-adh1-ha
  - local-adh3-locus
  - local-adh3-sgd
  - local-acs2-nucleolus
  - local-q4-q5
  - local-adh4-control
  - local-adh5-control
  - local-med-19618123
  - local-med-9711835
  - local-ald3-direct
  - local-acs-extract
  - local-solubility-repeats
  - local-med-2937632
  - local-med-10940011
  - local-med-2188098
  - local-med-2943982
  - local-med-3550419
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
  evidence_ids:
  - projection
findings:
- finding_id: ald2-specificity
  issue_key: ethanol-degradation-20261212-ald2-specificity
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Resolve ald2 specificity evidence
  description: The two cytosol reporter calls distinguish the yeast loci. The NAD-dependent
    acetaldehyde assay used Ald3. Neither the double deletion nor the historical mitochondrial
    ALD2 name identifies present-day Ald2 as a catalyst here. The correction resolves
    the unsupported assertion and leaves the activity of Ald2 open.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
  field_paths:
  - mechanistic_edges[id=added-ald3-enables]
  - mechanistic_edges[id=location-3b70e1ade62c]
  - mechanistic_edges[id=ald2-gfp-cytosol]
  - mechanistic_edges[id=ald3-gfp-cytosol]
  - mechanistic_edges[id=location-P54114-0005737]
  evidence_ids:
  - native
  - predecessor
  - source-bindings
  - local-ald3-direct
  - local-ald2-atlas
  - local-ald2-orf
  - local-ald3-atlas
  - local-ald3-orf
  normalization_reason: The review finding identified a positive individual catalyst
    assertion exceeding the inspected experiment. Withdrawing that extra pairing resolves
    the graph defect without claiming a new experiment or settling ALD2 biochemistry.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ethanol-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001049Z-ethanol-degradation-yeast-causal-graph
    finding_id: ald2-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-ald3-primary-followup
    finding_id: ald2-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T054254Z-ald2-catalyst-scope-correction
    finding_id: ald2-specificity
  disposition_reason: Native curation removes edge-044, preserves its exact source
    provenance, retains the supported ALD3 activity and clarifies the joint deletion
    and historical gene-name scopes. No positive ALD2/acetaldehyde edge remains.
actions:
- action_id: resolve-ald2-specificity
  description: Retain the individual Ald3 measurement and the separate Ald2 localization.
    Require a published substrate and cofactor measurement for the present-day Ald2
    protein before restoring any individual catalytic assignment.
  finding_ids:
  - ald2-specificity
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ethanol-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Find primary evidence for each exact enzyme/material pair.
  - Distinguish whole-cell genetics, extract activity and purified assays.
  - Verify donor, expression host, tag, reaction direction and compartment scope.
limitations:
- Adh3 latency, retention, import and fractionation support a soluble matrix pool.
  Alkali released 95% of the antigen. Loose association with the inner membrane is
  possible. Neither membrane integration nor the fraction bound in vivo is established.
- The ADH3 deletion in an ndi1 background left about 28% of the latent ethanol oxidation
  signal in the tabulated preparation. The two strains do not identify the source
  of the remaining activity. The tagged reporters, modified precursors and native
  protein have different evidential scopes.
- The solubility and proximity scores classify relative enrichment. Missing intensities
  limit the comparisons. The article, supplementary tables, figures and indexed abstract
  of each study count as one study.
- The zinc count is per crystallographic Adh1 chain. The two Adh2 and Adh3 zinc assignments
  rely on similarity. The W303 comparisons do not quantify catalytic shares. Q4 and
  Q5 differ in mating type.
- The Figure 2 heading reads 41E10 while the caption, methods and Figure 1 identify
  40E10. The Acs2 assignment depends on the deletion controls. Nucleolar enrichment
  and cytosolic staining do not measure acetate activation at either site.
- Acs1 gave nuclear calls in the six atlas conditions. Its cytosolic location remains
  a prediction here. The Acs1 and Acs2 extract activities do not resolve compartment
  flux. Transfer of acetaldehyde from mitochondria remains unverified.
- The current Ald2 protein has no individual acetaldehyde assignment in this record.
  No conclusion about inactivity or Ald3 essentiality follows. Backgrounds differ
  across the biochemical, localization and genetic studies.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T054254Z-ald2-catalyst-scope-correction
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The Ald3 assay used a cleaved recombinant preparation. The combined deletion leaves
  Ald2 activity unresolved. The soluble Adh3 pool and the Acs2 staining results localize
  proteins without quantifying flux through the corresponding compartments.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
