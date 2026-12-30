# Scientific successor review of leucine degradation

- Review: 20261220T142727Z-yeast-leucine-reduction-and-mitochondrial-pools
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-20T14:27:24.464482Z
- Finished UTC: 2026-12-20T14:27:27.728749Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Leucine carbon reaches isoamyl alcohol. Six proposed NADH-dependent reductions of 3-methylbutanal still lack individual forward measurements. Adh3 has a soluble matrix pool. The inner membrane assignment remains a prediction.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 1c3acf1ff5986cb256ab0688b427ebef99a26d6b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-4112 | data/pathways/leucine-degradation.yaml | maintained | leucine degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-expression-and-mitochondrial-localization-1220/kgx | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-4112 | 8448 passed, 3 skipped, 22 warnings in 8208.11s (2:16:48) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-4112 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-4112.

Leucine carbon reaches isoamyl alcohol. Six proposed NADH-dependent reductions of 3-methylbutanal still lack individual forward measurements. Adh3 has a soluble matrix pool. The inner membrane assignment remains a prediction.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-4112.

Bap2 contributes to cellular uptake and Avt1 to vacuolar uptake. The leucine tracer distinguishes recovery in protein from recovery in isoamyl alcohol. Cytosolic Bat2 can supply decarboxylation. Adh6, Adh7 and Gre2 have substrate-specific NADPH evidence. The Adh2 reporter was cytosolic in all six atlas conditions. The mitochondrial map classified both Adh3 and Adh4 as soluble. Checked the original latency controls, the alkali fractions, the ADH3 import comparisons and the solubility and proximity tables. Compared the protein assignments with the yeast locus records and reporter calls. Checked the reversed GO equation against all five NADPH reaction roles and its Rhea cross-reference.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: gomodel:YeastPathways_PWY3O-4112.

Keep the isozyme finding open. Labeled alcohol and changes in total extract activity cannot establish the donor and compartment for individual reductases. Protein identity, metal binding and model compartment assignments supply separate constraints.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-4112.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### isozyme-aldehyde-reduction: Forward NADH turnover and compartmental flux remain unresolved for the six assigned isozymes

major / open / confirmed; issue key: leucine-20261212-isozyme-aldehyde-reduction.

The six NADH assignments still lack individual forward evidence with 3-methylbutanal. Alcohol production persisted in different deletion backgrounds. Each of the two five-gene backgrounds retains a member of the original panel and leaves other possible reductases. Neither label in isoamyl alcohol nor the aldehyde response of whole extracts specifies which enzyme used NADH. Adh3 import and matrix activity were measured with other substrates or readouts. The proteome map places mitochondrial Adh4 in the matrix. Its use in the modeled cytosolic reaction remains uncertain.

Disposition: Keep the finding open. The model permits aldehyde entry and alcohol exit for Adh3. It assigns Adh4 to a cytosolic reaction despite the mitochondrial protein annotation. Neither transfer is established in cells. The Yhm2 experiment measured amino acid accumulation in oocytes. The Adh6, Adh7 and Gre2 assays used NADPH. The metal counts cannot identify a substrate or electron donor. Yim1 is a separate candidate. The abstract covers both donors and BRENDA assigns NADPH to 3-methylbutanal.

## Recommended Actions And Acceptance Checks

### resolve-aldehyde-reduction

Retain the source-specific Gre2, Adh6 and Adh7 NADPH observations. Continue seeking direct forward 3-methylbutanal/NADH measurements on each unresolved yeast isozyme and independent physiological or compartment-specific flux evidence.

- Distinguish whole-cell genetic support from direct enzyme assays.
- Verify each assigned substrate, cofactor, construct and compartment.
- Do not infer mitochondrial transport from chemical matching.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/leucine-degradation.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 209 top-level edges and 120 references. Bap2 contributes to cellular uptake and Avt1 to vacuolar uptake. The leucine tracer distinguishes recovery in protein from recovery in isoamyl alcohol. Cytosolic Bat2 can supply decarboxylation. Adh6, Adh7 and Gre2 have substrate-specific NADPH evidence. The Adh2 reporter was cytosolic in all six atlas conditions. The mitochondrial map classified both Adh3 and Adh4 as soluble. |
| predecessor | reviews/structured/20261220T064742Z-yeast-leucine-transport-and-carbon-fate/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Keep the isozyme finding open. Labeled alcohol and changes in total extract activity cannot establish the donor and compartment for individual reductases. Protein identity, metal binding and model compartment assignments supply separate constraints. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4112; .temp/causal-graphs-2026-12-10/yeast-expression-and-mitochondrial-localization-1220/final-projection-reading.json and .temp/causal-graphs-2026-12-10/yeast-expression-and-mitochondrial-localization-1220/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. The source mappings are unchanged. The primary and auxiliary source files are distinguished by their checksums. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-expression-and-mitochondrial-localization-1220-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | Bap2 contributes to cellular uptake and Avt1 to vacuolar uptake. The leucine tracer distinguishes recovery in protein from recovery in isoamyl alcohol. Cytosolic Bat2 can supply decarboxylation. Adh6, Adh7 and Gre2 have substrate-specific NADPH evidence. The Adh2 reporter was cytosolic in all six atlas conditions. The mitochondrial map classified both Adh3 and Adh4 as soluble. |
| leucine-label | PMID:9341119; Dickinson et al. (1997), Figs. 1–3 and Results, pp. 26872–26875. Table IV on p. 26875. | supports | IWD72 transferred the label from leucine C2 to ketoisocaproate C2 and isoamyl alcohol C1. The lpd1 strain retained the alcohol signal without an isovalerate signal. IWD72 homogenates converted the keto acid to alcohol. The extract experiment did not assign a specific reductase. |
| residual-alcohol | PMID:9341119; Tables I and II, pp. 26872 and 26874. Compare the YSH5.127.-17C, JRD815–1.2 and JRD815–6.1 rows and the carbon-source footnote. | supports | The pdc triple mutant and both quadruple mutants also lacking YDL080c produced isoamyl alcohol. All three used ethanol. The assignment of the major catalytic role to YDL080c in the paper rested on mutant phenotypes. |
| ydr-comparison | PMID:12499363; Dickinson et al. (2003), Table I and first Results subsection, p. 8029. | supports | The additional loss of YDR380w in the quintuple mutant coincided with an undetectable alcohol result. The earlier JRD815–1.2 observation is a comparison with residual alcohol in another strain. Those endpoints cannot partition the flux of a wild-type culture. |
| leucine-panel | PMID:12499363; Table I on p. 8029, Table IV on p. 8033, rows for the six single disruptions, 62.3.17, 66.1.3 and IWD72, and first paragraph on p. 8034. | supports | Each single disruption retained isoamyl alcohol production. With five of the six panel genes disabled, 62.3.17 and 66.1.3 yielded 9.0 and 7.0 µg per million cells. The IWD72 value was 5.4. The mutants retain other possible reductases. The study reports no strain with all six genes disrupted. |
| extract-cofactors | DOI:10.1094/ASBCJ-57-0109; Evellin, Perpète and Collin (1999), pp. 109–112, strain descriptions, Figs. 2–3, Aldehyde Reductase Assay and the four comparison factors below Fig. 7. | supports | The 3-methylbutanal comparisons gave factors of 13.61 with NADPH and 2.04 with NADH across ADH1 backgrounds. The high MC76-T10 NADH bar is the hexanal measurement. Neither donor-specific signal identifies a purified protein. |
| primary | PMID:11742541; PMID:12423374; hdl:10803/3550; Larroy2006 original institutional PDF: complete article reprints PDF49-58 and75-82; Table2/3 pixels on54,80,81; Methods50-51 and76. | supports | Separate purified Adh6 and Adh7 preparations directly support NADPH-dependent 3-methylbutanal reduction with precise donor/expression-host and cofactor conditions. Physiological assignments remain bounded. |
| physiological-comparison | hdl:10803/3550; Original thesis chapterIV PDF103-110 and117-129; Figure9 PDF121 visually inspected; nonquantitative GC-MS method PDF109 and discussion PDF129. | supports | The WT/adh6-deletion volatile comparison under glucose/leucine growth found no detectable difference. Extract activity and purified catalytic capability are not equated with an essential cellular route. |
| source-definition | GO:0052675; RHEA:18525; RHEA:18527; Pinned GO2026-07-26 exact term/definition/xref; original Rhea142 family18525, side/participant/compound nodes; independently checked ChEBI formulas and charges in chemistry.json. | supports | The five exact material terms balance in the NADPH reduction orientation. Chemical identity and balance remain distinct from enzyme attribution and native physiological flux. |
| protein-authorities | UniProtKB:Q04894; UniProtKB:P25377; Paired original authority JSON objects under /Q04894 and /P25377. Original JSON entry versions196/187; identity, genes, sequence, all comments, GO/SGD cross-references and selected exact citation identities. | supports | Reviewed authority identities connect ADH6/ADH7 to the original papers and exact NADPH activity. Adh6 zinc evidence is experimentally attributed; Adh7 is explicitly similarity-based. |
| nadh-figures | PMID:13856344; Printed pp. 568–569 (strain 5 and supplier), 572 (Figs. 2–3, filled circles) and 575 (discussion). Internet Archive microfilm, volume 74, issue 3, leaves 155–163. | supports | At pH 8.8, 3-methylbutanal addition lowered the NADH absorbance signal in two independently specified yeast preparations. The plots measure NADH oxidation. They do not identify an isozyme or directly quantify alcohol product. |
| adh1-oxidation | PMID:8463307; Archived publisher PDF, pp. 7793, 7795–7796. Table V fixes NAD+ and distinguishes wild type from the variants. Table II lists the aldehydes and identifies the provenance of its wild-type column. | supports | Wild-type Adh1 had no measurable oxidation of 3-methyl-1-butanol in the tested concentration range up to 100 mM. The W93A variant oxidized this alcohol. The aldehyde comparison did not supply a wild-type measurement with the branched aldehyde in this record. |
| gre2-reference-protein | UniProtKB:Q12068; Reviewed entry 178, sequence 1, organism 559292, YOL151W, SGD:S000005511, catalytic and physiological Rhea annotations and evidence links. | supports | The 342-residue S288C gene product is assigned 3-methylbutanal/NADPH reduction in direction RHEA:18527. UniProt cites the original yeast extract paper for this activity. |
| gre2-extract-comparison | PMID:16999827; Original Wiley PDF, Table 1 p. 85, enzyme assays p. 86, Results p. 88 and Table 4 p. 89, rightmost column with footnote. | supports | Induced IWD72 extracts gave 11.79 ± 0.1 and 71.1.2 gre2::KANMX4, leu2Δ0 extracts gave 5.19 ± 0.3 mOD/min/mg with isovaleraldehyde and NADPH. This was the mean ± SE of two cultures with duplicate determinations. Substrate-free buffer was used as the spectrophotometric blank. |
| gre2-purified-wt | PMID:34324879; Original Figure 6B reaction schematic and green WT absorption curves in 6C and 6D. Key resources, plasmid construction, protein purification and Gre2p activity assay in the corresponding published paper. | supports | A synthetic S. cerevisiae Gre2 comparator expressed in E. coli BL21 DE3 RIPL showed an A340 decrease with 1.5 mM isovaleraldehyde and 0.25 mM NADPH. The assigned alcohol was shown in the schematic. No product-specific assay was reported for these traces. |
| gre2-wt-specific-activity | PMID:34324879, original Document S1; Supplement PDF p. 8, Table S1 WT row, specific activity column and caption. The original deposited supplement and the selected page are identified by SHA-256. | supports | The WT comparator gave 1,892 ± 294 µmol NADPH min⁻¹ per µmol protein, mean ± SD of three biological replicates. The table heading transposes the letters of NADPH. The caption and the published assay specify the cofactor identity. |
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
| oac1-identity | UniProtKB:P32332; Entry version 193, results[0], organism, genes[0] and uniProtKBCrossReferences at indices 20 and 23. | supports | Oac1 is the S288C protein at YKL120W, GeneID 853739 and SGD S000001603. The reference identity is independent of the constructs used in the laboratory measurements. |
| zap1-identity | UniProtKB:P47043; Entry version 197, results[0], organism, genes[0] and uniProtKBCrossReferences at indices 17 and 20. | supports | Zap1 is the S288C protein at YJL056C, GeneID 853390 and SGD S000003592. The reference identity is independent of the constructs used in the laboratory measurements. |
| pdc1-d28a-sites | DOI:10.2210/pdb2vk1/pdb; 2VK1, _entity_poly, _entity_src_gen, _struct_ref_seq, _atom_site and _struct_conn. | supports | Each D28A Pdc1 chain has a magnesium ion beside thiamine diphosphate. Four further substitutions distinguish the polymer from S288C P06169. |
| pdc1-e477q-sites | DOI:10.2210/pdb2vk8/pdb; 2VK8, _entity_poly, _entity_src_gen, _struct_ref_seq, _atom_site and _struct_conn. | supports | The E477Q model also places magnesium next to thiamine diphosphate in all four chains. Three further differences from P06169 are present. |
| pdc1-preparations | PMID:19246454; Overall Structures, Table 1, variant provenance and coordinate deposit statement. | supports | The two recombinant variants support the cofactor contacts. The authors discuss possible thiazolium ring damage in the E477Q crystal. These structures cannot establish the wild-type response to leucine breakdown products. |
| pdc-template | PMID:10651824; pp. 862–863, purification and structure refinement. | supports | For the WS34/70 preparation the authors adjusted a Pdc1 template to the density without the sequence of the source gene. |
| pdc-sample | DOI:10.2210/pdb1qpb/pdb; 1QPB, _entity_src_nat, _struct_ref, _struct_ref_seq_dif and _pdbx_nonpoly_scheme. | supports | The two chains of the brewer’s yeast enzyme are from S. pastorianus. Alignment to P06169 cannot establish the preparation as S288C Pdc1. |
| adh1-zinc-sites | DOI:10.2210/pdb4w6z/pdb; 4W6Z, _entity_src_gen, _struct_ref_seq, _atom_site and _struct_conn, chains A–D. | supports | The YEP13 yeast construct matches residues 2–348 of P00330. Zinc 401 has a trifluoroethanol contact in two chains and a Glu67 contact in the other two. Zinc 402 has four cysteine ligands in each chain. These contacts do not establish aldehyde specificity. |
| adh4-annotation | UniProtKB:P10127; Version 194, comments[3].cofactors[0–1] and note.texts[0]. | supports | Both metal annotations cite the same article. The note limits the iron proposal to a possible alternative under zinc limitation. |
| adh4-metal-comparison | PMID:3282541; Europe PMC MED record, resultList.result[0].abstractText, sentences 1–3 and final sentence. | supports | Zinc activated the purified, overexpressed yeast Adh4 preparation. Ferrous ions did not activate it. The abstract leaves metal occupancy in zinc-limited cells unresolved. |
| adh-zinc-response | PMID:17139254; pp. 5727–5733, Figs. 1–7, strain comparisons and Discussion. | supports | In zinc-limited cells Zap1 supports repression of ADH1 and ADH3 and induction of ADH4. ADH1 promoter changes and the tagged Zap1 chromatin comparison support the ZRR1 mechanism. Disrupting ZAP1 relieved repression of ADH3 RNA while Adh3-HA remained low. The paper proposes iron binding by Adh4 as one possible explanation for induction. |
| bat-growth | PMID:21267457; Tables 2 and 4, CLA1-2 and CLA31–33, glucose and leucine as the nitrogen source. See also the RNA and fluorescence methods. | supports | Relative growth on leucine was 100, 78, 78 and 0 percent for wild type, bat1, bat2 and the double deletion. Growth phenotypes cannot assign a compartmental flux. |
| bat-fluorescence | DOI:10.1371/journal.pone.0016099; Original PDF of PMID 21267457, pp. 5 and 7, Figs. 2A–D and 3C. | supports | Bat1-yECitrine colocalized with mitochondrial staining. Bat2-yECitrine gave diffuse fluorescence. BAT2 RNA was stronger on leucine than with ammonium or glutamine. The label of 4 cannot be read as a fold change over the zero printed under ammonium. |
| bat-gfp | PMID:29850466; Table 1, Fig. 2B and microscopy methods, pp. 295 and 297–299. | supports | Full-length Bat1-yeGFP and Bat2-yeGFP in BY4741 gave mitochondrial and diffuse fluorescence, respectively. The altered targeting sequences were separate controls. |
| bat-lysine | PMID:26659116; Fig. 4A and C, p. 7. Plasmid construction, p. 16. | supports | The plasmid controls support separate BAT1 and BAT2 gene products. Substitutions at Lys219 or Lys202 impaired complementation. Some protein signals differed and the experiment did not measure PLP binding. |
| bat-fractions | PMID:8798704; pp. 24459–24463, Figs. 2–6 and Discussion. | supports | Protease protection, disruption and fractionation support soluble matrix Bat1 and a postmitochondrial Bat2 band. The cleavage position after residue 16 is inferred. The transaminase measurements concerned amino acid synthesis. The authors proposed metabolite exchange without measuring transport. |
| bat-purified | PMID:35699439; Table 2, Leu substrate, wild-type rows and footnote. See construct, purification and BCAT methods. | supports | In the catabolic direction the apparent Km for leucine was 0.285 mM with truncated Bat1 and 0.189 mM with full-length Bat2. PLP was supplied. The listed reagents and the supplement resolve conflicting statements about the optical signal. |
| bat-readout | DOI:10.1128/aem.00557-22.1; Supplement pp. 9, 12 and 13, Figs. S2, S5 and S6. | supports | The purified ΔN16 Bat1 and full-length Bat2 preparations are distinct from the variants. The GDH loop in Fig. S6 measures glutamate release through NADH formation. Fig. S2 illustrates a human BCAT. |
| bat-transcription | PMID:28912343; Table 1 and Figs. 2, 4–5 and 7–8, RNA, promoter substitutions and tagged regulators. The individual figures are bound in the source register. | supports | On mixed branched-chain amino acids BAT2 RNA fell from 1.0 to 0.15 in gln3Δ, despite a contrary statement in Results. Changing its GATA site lowered the signal to 0.25. Put3 also supported BAT2. Leu3 promoted BAT1, while Gcn4 contributed to BAT2 derepression on glutamine in cells lacking LEU3. Ure2 comparisons depend on strain context. |
| carrier-comparison | PMID:18682385; pp. 28445–28448 and 28452, Figs. 2, 4 and 9. Compare internal substrates with external inhibitors. | supports | External ketoisocaproate competitively inhibited sulfate and α-isopropylmalate exchange with Ki 91 ± 14 µM. The kinetic data were reported without a plot. Very little ketoisocaproate self-exchange was observed. |
| tagged-yeast-atlas | PMID:24150937; Sheet1, A, B, F, K, P, U, V and AA. Rows 15, 49, 207, 524, 614, 1041, 3519 and 4526. | supports | Pdc6 scored nuclear in all six columns despite the independent cytoplasmic annotation. Bat1 and Bat2 were below threshold in the control and scored cytosolic in three stresses. These data do not localize catalysis. |
| tag-design | DOI:10.1093/nar/gkt933; Advance access p. 1, description of the yeast GFP library. | supports | The atlas uses C-terminal GFP tags with the proteins expressed from their own promoters. |
| atlas-threshold | DOI:10.1083/jcb.201301120; pp. 847–848, image analysis and autofluorescence. | supports | The study reports manual localization calls, a condition-specific fluorescence threshold and exceptions for localized signals. A call below threshold cannot establish absence from a compartment. |
| keto-acid-assay | PMID:22904058; pp. 7539–7545, Tables 1, 3 and 5, Fig. 4 and the coupled aldehyde assay. | supports | The three PDC extracts were unsaturated with the leucine keto acid. The ARO10 extract gave a fitted Km of 2.1 mM. Tables 1 and 5 identify IMZ030 with PDC1 and IMZ031 with PDC6. The plot caption interchanges the strains. |
| adh-genetics | PMID:12499363; Tables I and IV and p. 8034, discussion of the six-gene comparison. | supports | The table lists isoamyl alcohol from leucine. The growth limitation attributed to ADH2 repression concerns a strain with five other genes disrupted. The ADH2 single deletion is a different comparison. Neither identifies a forward activity of purified Adh2. |
| adh1-direction | PMID:8463307; Expression and Table V, pp. 7793 and 7796, Sc I and variant rows. | supports | The purified yeast Adh1 comparator measured oxidation of the alcohol with NAD⁺. The wild-type entry was below detection up to 100 mM. The W93A variant result cannot be assigned to wild-type Adh1. |
| adh6-reduction | PMID:11742541; Larroy et al., pp. 165 and 168, activity methods and Table 2 and Table 3. | supports | With 1 mM 3-methylbutanal and 0.5 mM NADPH, purified Adh6 gave 84% of the cinnamaldehyde rate. The separate oxidation assay used NADP⁺. The fitted aldehyde Km was 0.129 mM. |
| adh7-reduction | PMID:12423374; Larroy et al., pp. 5739 and 5743–5744, activity methods and Table 2 and Table 3. | supports | With 1 mM 3-methylbutanal and 0.2 mM NADPH, purified Adh7 gave 79% of the cinnamaldehyde rate. The separate oxidation assay used NADP⁺. The fitted aldehyde Km was 0.048 mM. |
| gre2-substrates | PMID:20237665; Author reprint, pp. 37–38, 41–43 and 45–47, especially Table 4 and its continuation. | supports | In the NADPH screen with recombinant Gre2 the relative activities for 3-methylbutanal and 2-methylpropanal were 174% and 153% against 2,5-hexanedione. This comparison does not resolve the NADH assignments. |
| adh6-zinc-pair | DOI:10.2210/pdb1piw/pdb; 1PIW, _entity_poly, _entity_src_gen, _atom_site and _struct_conn, chains A and B. | supports | Both yeast Adh6 chains model the same two zinc sites. The NAP coordinate sets have different occupancies, with 0.20 at every modeled atom in H and 0.01 at nine atoms in E. |
| adh6-zinc-single | DOI:10.2210/pdb1ps0/pdb; 1PS0, _struct_ref_seq, _atom_site and _struct_conn, chain A, metalc1–metalc7. | supports | The second deposit from the same study matches all 360 residues of Q04894. It shows the same seven zinc contacts. The NAP in D is modeled at full occupancy. |
| leu-model-pdc | BiGG:iMM904; #/reactions/445, #/metabolites/82, #/metabolites/657, #/metabolites/121, #/metabolites/387 / #/reactions/445, #/genes/95, #/genes/92 | supports | 4MOPDC consumes one cytosolic 4-methyl-2-oxopentanoate and one proton to form one 3-methylbutanal and one CO₂. The zero lower bound excludes reverse flux in the model. The alternatives in 4MOPDC are YDL080C (THI3) and YDR380W (ARO10). The reconstruction does not distinguish these alternatives by assay outcome. It omits the three PDC genes from this rule. |
| leu-model-cytosolic-nadh | BiGG:iMM904; #/reactions/96, #/metabolites/121, #/metabolites/590, #/metabolites/657, #/metabolites/847, #/metabolites/860 / #/reactions/96, #/genes/8, #/genes/17, #/genes/13, #/genes/3, #/genes/18 | supports | ALCD24xi uses one cytosolic 3-methylbutanal, NADH and proton to form one isoamyl alcohol and NAD⁺. The lower bound is zero. The permitted direction is reduction despite the dehydrogenase name. The cytosolic ALCD24xi gene rule lists SFA1, ADH4, ADH2, ADH1 and ADH5 as alternatives. It places the reaction involving YGL256W (ADH4, S000003225) in cytosol without measuring protein localization. |
| leu-model-bat2 | BiGG:iMM904; #/reactions/983, #/genes/632, #/metabolites/757, #/metabolites/232, #/metabolites/82, #/metabolites/624 | supports | LEUTA assigns reversible cytosolic transamination to YJR148W (BAT2, S000003909). The catabolic direction consumes one L-leucine and one 2-oxoglutarate and yields one 4-methyl-2-oxopentanoate and one L-glutamate. |
| leu-model-bat1 | BiGG:iMM904; #/reactions/984, #/genes/634, #/metabolites/763, #/metabolites/234, #/metabolites/84, #/metabolites/627 | supports | LEUTAm assigns mitochondrial transamination to YHR208W (BAT1, S000001251). The reaction converts leucine and 2-oxoglutarate to the keto acid and glutamate with unit coefficients. The bounds also allow the reverse direction. |
| leu-model-amino-acid | BiGG:iMM904; #/metabolites/757, #/metabolites/758, #/metabolites/763, #/metabolites/765, #/compartments/c, #/compartments/e, #/compartments/m, #/compartments/v | supports | The leu__L entries in cytosol, extracellular space, mitochondria and vacuole specify L-leucine with formula C6H13NO2 and charge zero. Each cross-reference list includes CHEBI:57427. |
| leu-model-keto-acid | BiGG:iMM904; #/metabolites/82, #/metabolites/84 | supports | The 4mop entries in cytosol and mitochondria both specify 4-methyl-2-oxopentanoate with formula C6H9O3 and charge −1. Both list CHEBI:17865. The two pools have distinct compartment codes. |
| leu-model-aldehyde | BiGG:iMM904; #/metabolites/121, #/metabolites/126, #/metabolites/590, #/metabolites/596 | supports | The two 3mbald entries identify neutral 3-methylbutanal, CHEBI:16638. The two iamoh entries identify the C5 alcohol, CHEBI:15837. Each compound has the same formula, charge and InChIKey in cytosol and mitochondria. |
| leu-model-matrix-nadh | BiGG:iMM904; #/reactions/97, #/genes/25, #/metabolites/126, #/metabolites/596, #/metabolites/668, #/metabolites/848, #/metabolites/862 | supports | ALCD24xim links YMR083W (ADH3, S000004688) to mitochondrial reduction. One 3-methylbutanal, one NADH and one proton yield one isoamyl alcohol and one NAD⁺ in that compartment. |
| leu-model-alcohol-transfer | BiGG:iMM904; #/reactions/959, #/metabolites/590, #/metabolites/596 | supports | IAMOHtm permits bidirectional movement of one isoamyl alcohol between cytosol and mitochondria. Its stored orientation points into mitochondria. Movement back to the cytosol requires the reverse direction. The gene rule is empty. |
| leu-model-aldehyde-transfer | BiGG:iMM904; #/reactions/222, #/metabolites/121, #/metabolites/126 | supports | 3MBALDtm takes one cytosolic 3-methylbutanal to the mitochondrial pool. The model permits both directions and supplies no gene rule. This equation cannot establish permeability or identify a carrier. |
| leu-model-nadph | BiGG:iMM904; #/reactions/106, #/metabolites/121, #/metabolites/590, #/metabolites/657, #/metabolites/871, #/metabolites/883 / #/reactions/106, #/genes/26, #/genes/27 | supports | In ALCD24yi one cytosolic 3-methylbutanal, one NADPH and one proton yield one isoamyl alcohol and one NADP⁺. The bounds permit reduction only. The ALCD24yi alternatives are YMR318C (ADH6) and YBR036C (CSG2). The latter differs from YCR105W (ADH7). The model rule neither demonstrates Csg2 catalysis nor excludes Adh7 or Gre2. |
| leu-model-protons | BiGG:iMM904; #/metabolites/657, #/metabolites/660, #/metabolites/668, #/metabolites/674 | supports | h_c, h_e, h_m and h_v each specify H at charge +1 and list CHEBI:15378. The four compartment codes distinguish cytosol, extracellular space, mitochondria and vacuole. |
| leu-model-uptake | BiGG:iMM904; #/reactions/999, #/genes/29, #/genes/366, #/genes/364, #/genes/24, #/genes/28, #/genes/131 | supports | LEUt2r permits both directions. Inward movement brings one external L-leucine and one H⁺ to cytosol. The model lists TAT1, GAP1, AGP1, BAP2, BAP3 and GNP1 as alternatives without allocating uptake among them. |
| leu-model-access | BiGG:iMM904; #/reactions/984, #/reactions/986, #/reactions/1227, #/metabolites/763, #/metabolites/84 | supports | Among the 1,577 reactions, only LEUTAm and LEUTRSm use leu__L_m. Only LEUTAm and OMCDCm use 4mop_m. None directly transfers either molecule between the mitochondrial and cytosolic pools. This inventory concerns iMM904 only. |
| leu-model-storage | BiGG:iMM904; #/reactions/1000, #/genes/133 | supports | LEUt6 assigns YJR001W (AVT1) to uptake of one cytosolic L-leucine into the vacuole with one proton leaving it. The model lower bound is zero. |
| leu-model-release | BiGG:iMM904; #/reactions/1001, #/genes/134, #/genes/136 | supports | LEUt7 models transport of one leucine with one proton from vacuole to cytosol. The lower bound is zero. The gene rule lists YNL101W (AVT4) or YKL146W (AVT3). It does not measure a proton ratio or exclude other transporters. |
| leu-direct-recovery | PMID:28115380; Results, Fates of aliphatic amino acids consumed during the growth phase. Fig. 5F, arrow to protein leucine, and Fig. 5 legend. | supports | Using consumed leucine as denominator, Fig. 5F assigns 86.0%, 82.0% and 77.3% to protein leucine at the three growth stages. The authors calculate these fractions from molar amounts of labeled product and consumed amino acid. |
| leu-diet | PMID:28115380; Materials and Methods, strain and tracers. Figs. 4A and 5D, protein leucine. Results on the origin of proteinogenic amino acids. | supports | With ¹³C₆-L-leucine among several nitrogen sources, the labeled fraction of protein leucine in EC1118 fell from 50% to 19% during growth. The denominator here is all leucine in protein. The end of growth (NT) precedes the end of fermentation (EF). |
| leu-tracer | PMID:28115380; Fig. 5E, isoamyl alcohol bars. Fig. 5F, arrow to isoamyl alcohol. Orange NT entries and legend. | supports | At NT in the leucine tracer experiment, the label accounted for 2% of the isoamyl alcohol pool (Fig. 5E). The authors assigned 21.5% of consumed leucine to isoamyl alcohol (Fig. 5F). These percentages answer different questions. The tracer does not identify a reductase or cofactor. |
| leu-tracer-branch | PMID:28115380; Fig. 5A–C, valine tracer, and D–F, leucine tracer. Results on labeled valine. | supports | Labeled valine also contributed carbon to protein leucine and isoamyl alcohol. The authors infer conversion between the two keto acids. Fig. 5B shows the alcohol results for labeled valine. The reference to panel E in the accompanying text points to the leucine experiment. |
| leu-bat-location | PMID:8798704; Figs. 4–5, pp. 24461–24462, MITO and SUP panels. Compare bat1 and bat2 deletion lanes and the Fas1 and Tim44 controls. | supports | Bat1 was detected in the mitochondrial fraction of wild type and the bat2 mutant. A faster cross-reacting band persisted in the postmitochondrial supernatant of the bat1 mutant and disappeared upon BAT2 deletion. The authors report recovery in the high-speed supernatant. |
| leu-bat-direction | PMID:8798704; Transaminase results, p. 24462, and Fig. 6, p. 24463, upper row, 2-ketoisocaproate and pyruvate columns. | supports | The coupled assay on mitochondria from galactose-grown yeast tested the opposite direction, formation of leucine from 2-ketoisocaproate. The authors report a tenfold reduction for bat1 deletion. Pyruvate served as a comparison. The experiment did not track passage across membranes. |
| leu-oac1 | PMID:18682385; Fig. 2A, p. 28447, KIC and NaCl bars, and Results, p. 28448. See Fig. 4, p. 28448. | supports | With KIC inside reconstituted Oac1 liposomes, sulfate uptake was low and comparable to the NaCl control. Fig. 4 also shows virtually no KIC self-exchange. |
| leu-pdc1-d28a | DOI:10.2210/pdb2vk1/pdb; 2VK1 PDBx/mmCIF, _atom_site model 1. MG 601 in author chains A–D, label_asym_id F, J, N and R. / 2VK1 PDBx/mmCIF, _atom_site model 1. TPP 600 in author chains A–D, label_asym_id E, I, M and Q. | supports | The D28A model contains one MG per Pdc1 chain. Each of the four metal atoms has modeled occupancy 1.00. Each chain has one 26-atom TPP model. All 104 TPP atom records have occupancy 1.00. |
| leu-pdc1-e477q | DOI:10.2210/pdb2vk8/pdb; 2VK8 PDBx/mmCIF, _atom_site model 1. MG 1565 in author chains A–D, label_asym_id F, I, L and O. / 2VK8 PDBx/mmCIF, _atom_site model 1. TPP 1564, label_asym_id E, H, K and N. C2 atom IDs 17303, 17336, 17369 and 17402. | supports | The E477Q model contains one MG per Pdc1 chain. Each of the four metal atoms has modeled occupancy 1.00. One 26-atom TPP is modeled per chain. Occupancy of C2 is 0.06, 0.05, 0.03 and 0.09 in chains A–D, respectively. The other TPP atoms have occupancy 1.00. This local difference cannot be read as loss of the entire cofactor. |
| leu-adh1-sites | DOI:10.2210/pdb4w6z/pdb; 4W6Z PDBx/mmCIF, _atom_site model 1. ZN 401 and ZN 402 in author chains A–D, label_asym_id E/F, I/J, L/M and P/Q. | supports | There are eight zinc atoms at modeled occupancy 1.00 across four Adh1 chains. The coefficient counts two sites per chain. |
| leu-adh6-sites-a | DOI:10.2210/pdb1piw/pdb; 1PIW PDBx/mmCIF, _atom_site model 1. ZN 1501 and ZN 1502 in author chains A and B, label_asym_id C/D and F/G. | supports | The deposited dimer contains four zinc atoms, two per modeled chain with occupancy 1.00. The variable occupancies of the dinucleotide atoms do not apply to zinc. |
| leu-adh6-sites-b | DOI:10.2210/pdb1ps0/pdb; 1PS0 PDBx/mmCIF, _atom_site model 1. ZN 1501 and ZN 1502 in author chain A, label_asym_id B and C. | supports | The asymmetric unit contains one modeled Adh6 chain and two zinc atoms. Both zinc atoms have occupancy 1.00. |
| leu-adh4-metals | UniProtKB:P10127; #/comments/3/cofactors/0/cofactorCrossReference, #/comments/3/cofactors/0/evidences/0, #/comments/3/note/texts/0 / #/comments/3/cofactors/1/cofactorCrossReference, #/comments/3/cofactors/1/evidences/0, #/comments/3/note/texts/0 | supports | The Zn²⁺ item names CHEBI:29105 and cites the purified Adh4 study, PMID 3282541. The note distinguishes zinc from a possible iron alternative. The Fe²⁺ item points to CHEBI:29033 and cites PMID 3282541 with ECO:0000269. The note proposes iron binding under zinc limitation. The evidence code alone does not establish that binding occurred. |
| leu-bap2-gene | Entrez:852360; Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version. | supports | NCBI Gene assigns BAP2 (YBR068C, SGD S000000272) to S. cerevisiae S288C, taxon 559292. It lists transcript NM_001178416.4 and protein NP_009624.4. Its Swiss-Prot cross-reference is P38084. |
| leu-bap2-protein | UniProtKB:P38084; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/18, #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/3 | supports | The S288C BAP2 entry links YBR068C to GeneID 852360, SGD S000000272 and RefSeq NP_009624.4 on NM_001178416.4. The reviewed protein has 609 residues. |
| leu-bap2-membrane | UniProtKB:P38084; #/comments/2/subcellularLocations/0, #/uniProtKBCrossReferences/35 / #/comments/0/texts/0, #/uniProtKBCrossReferences/36, #/uniProtKBCrossReferences/40 | supports | UniProtKB assigns Bap2 to the cell membrane as a multipass protein and cites PMID 14562095. The SGD cross-reference assigns plasma membrane GO:0005886 by direct assay. The function comment names isoleucine, leucine and valine. The amino acid transport activity is broader. The separate plasma membrane import annotation is specific to leucine. |
| leu-bap2-atlas | PMID:24150937; Sheet1, row 5144, A, B, F, K, P, U, V and AA. Compare row 1. | supports | For YBR068C (BAP2), the control, Pup2-DAmP and MA3 entries are below threshold. DTT, peroxide and starvation each have a cytosol call for the C-terminal GFP reporter. These calls do not resolve a membrane or identify the active protein pool. |
| leu-avt1-gene | Entrez:853457; Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version. | supports | NCBI Gene assigns AVT1 (YJR001W, SGD S000003761) to S. cerevisiae S288C, taxon 559292. It lists transcript NM_001181658.1 and protein NP_012534.1. Its Swiss-Prot cross-reference is P47082. |
| leu-avt1-protein | UniProtKB:P47082; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/18, #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/4 | supports | The S288C AVT1 entry links YJR001W to GeneID 853457, SGD S000003761 and RefSeq NP_012534.1 on NM_001181658.1. The reviewed protein has 602 residues. |
| leu-avt1-membrane | UniProtKB:P47082; #/comments/3/subcellularLocations/0, #/uniProtKBCrossReferences/36, #/uniProtKBCrossReferences/37 / #/comments/0/texts/0, #/comments/1/reaction, #/comments/2/kineticParameters/michaelisConstants/1, #/uniProtKBCrossReferences/40 | supports | The entry assigns multipass Avt1 to the vacuolar membrane and cites PMIDs 11274162 and 25747199. Its location terms include GO:0000329 and GO:0005774. Avt1 is annotated for amino acid import into the vacuole by proton exchange. The isoleucine Km entry gives 0.8 mM and cites PMID 25747199. The RHEA:71135 cross-reference concerns histidine and sodium. It does not specify the isoleucine equation. |
| leu-avt1-atlas | PMID:24150937; Sheet1, row 2073, A, B, F, K, P, U, V and AA. Compare row 1. | supports | For YJR001W (AVT1), the control, Pup2-DAmP and MA3 entries are below threshold. DTT, peroxide and starvation each have a cytosol call for the C-terminal GFP reporter. These calls do not resolve a membrane or identify the active protein pool. |
| leu-avt3-gene | Entrez:853710; Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version. | supports | NCBI Gene assigns AVT3 (YKL146W, SGD S000001629) to S. cerevisiae S288C, taxon 559292. It lists transcript NM_001179712.1 and protein NP_012776.1. Its Swiss-Prot cross-reference is P36062. |
| leu-avt3-protein | UniProtKB:P36062; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/17, #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/4 | supports | The S288C AVT3 entry links YKL146W to GeneID 853710, SGD S000001629 and RefSeq NP_012776.1 on NM_001179712.1. The reviewed protein has 692 residues. |
| leu-avt3-membrane | UniProtKB:P36062; #/comments/2/subcellularLocations/0, #/uniProtKBCrossReferences/33, #/uniProtKBCrossReferences/34 / #/comments/0/texts/0, #/uniProtKBCrossReferences/36, #/uniProtKBCrossReferences/38 | supports | The reviewed Avt3 entry cites PMID 11274162 for the vacuolar membrane assignment. SGD assigns the fungal vacuole membrane by mutant phenotype. GO:0005774 uses a phylogenetic inference. The Avt3 function comment lists leucine and isoleucine among large neutral amino acids leaving the vacuole. Valine is not listed there. The SGD annotations for isoleucine transport and general vacuolar amino acid release both use mutant phenotypes. |
| leu-avt3-atlas | PMID:24150937; Sheet1, row 3002, A, B, F, K, P, U, V and AA. Compare row 1. | supports | For YKL146W (AVT3), the control, Pup2-DAmP and MA3 entries are below threshold. DTT, peroxide and starvation each have a cytosol call for the C-terminal GFP reporter. These calls do not resolve a membrane or identify the active protein pool. |
| leu-avt4-gene | Entrez:855622; Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version. | supports | NCBI Gene assigns AVT4 (YNL101W, SGD S000005045) to S. cerevisiae S288C, taxon 559292. It lists transcript NM_001182939.1 and protein NP_014298.1. Its Swiss-Prot cross-reference is P50944. |
| leu-avt4-protein | UniProtKB:P50944; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/17, #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/4 | supports | The S288C AVT4 entry links YNL101W to GeneID 855622, SGD S000005045 and RefSeq NP_014298.1 on NM_001182939.1. The reviewed protein has 713 residues. |
| leu-avt4-membrane | UniProtKB:P50944; #/comments/1/subcellularLocations/0, #/uniProtKBCrossReferences/33, #/uniProtKBCrossReferences/34 / #/comments/0/texts/0, #/uniProtKBCrossReferences/37, #/uniProtKBCrossReferences/39 | supports | The reviewed Avt4 entry cites PMID 11274162 for the vacuolar membrane assignment. SGD assigns the fungal vacuole membrane by mutant phenotype. GO:0005774 uses a phylogenetic inference. The Avt4 function comment lists leucine and isoleucine among large neutral amino acids leaving the vacuole. Valine is not listed there. The SGD annotations for isoleucine transport and general vacuolar amino acid release both use mutant phenotypes. |
| leu-avt4-atlas | PMID:24150937; Sheet1, row 2687, A, B, F, K, P, U, V and AA. Compare row 1. | supports | For YNL101W (AVT4), the control, Pup2-DAmP and MA3 entries are below threshold. DTT, peroxide and starvation each have a cytosol call for the C-terminal GFP reporter. These calls do not resolve a membrane or identify the active protein pool. |
| leu-avt4-contact | UniProtKB:P50944; #/uniProtKBCrossReferences/35 | supports | SGD also assigns Avt4 to a vacuole–mitochondrion contact site by direct assay. This location supplies no substrate assignment for transport across a mitochondrial membrane. |
| leu-atg22-gene | Entrez:850319; Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version. | supports | NCBI Gene assigns ATG22 (YCL038C, SGD S000000543) to S. cerevisiae S288C, taxon 559292. It lists transcript NM_001178683.1 and protein NP_009892.1. Its Swiss-Prot cross-reference is P25568. |
| leu-atg22-protein | UniProtKB:P25568; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/17, #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/3 | supports | The S288C ATG22 entry links YCL038C to GeneID 850319, SGD S000000543 and RefSeq NP_009892.1 on NM_001178683.1. The reviewed protein has 528 residues. |
| leu-atg22-membrane | UniProtKB:P25568; #/comments/1/subcellularLocations/0, #/uniProtKBCrossReferences/32 / #/comments/0/texts/0, #/uniProtKBCrossReferences/33, #/uniProtKBCrossReferences/34 | supports | P25568 is assigned to the vacuolar membrane with experimental support from PMID 17021250. The fungal vacuole membrane term GO:0000329 has direct assay evidence from SGD. The reviewed entry assigns Atg22 a role in leucine release after autophagy. The broad transporter activity annotation uses phylogenetic inference. The vacuolar amino acid export annotation uses mutant phenotype evidence. |
| leu-atg22-atlas | PMID:24150937; Sheet1, row 5260, A, B, F, K, P, U, V and AA. Compare row 1. | supports | For YCL038C (ATG22), the control, Pup2-DAmP and MA3 entries are below threshold. DTT, peroxide and starvation each have a cytosol call for the C-terminal GFP reporter. These calls do not resolve a membrane or identify the active protein pool. |
| leu-atg22-localization | PMID:17021250; Figure 3B–C and Results on fractionation and localization. Strains ZFY36 and ZFY16. | supports | C-terminally tagged Atg22-3xHA sedimented with membranes and was solubilized by detergent. The separate chromosomal C-terminal Atg22-GFP fusion under its own promoter overlapped FM 4-64 primarily at the vacuolar membrane. |
| leu-atg22-amount | PMID:17021250; Fig. 5A–C, numerical table in B and legend. Strain order SEY6210, ZFY6, ZFY20 and ZFY22. | supports | For wild type, atg22Δ, avt3Δ avt4Δ and the triple mutant, vacuolar leucine values were 15.58, 18.27, 19.05 and 20.07 nmol per 10⁸ cells. The authors normalized to the highest arginine value across three experiments. The assay measures a pool size. |
| leu-atg22-limit | PMID:17021250; Discussion, paragraph beginning with the biochemical analysis of Atg22. | supports | The authors report that they could not measure amino acid efflux from radiolabeled vacuoles. Their proposed role for Atg22 in leucine release rests on accumulation and phenotypes. The near-constant valine values in Fig. 5B do not establish an Atg22 assignment for valine. |
| leu-atg22-phenotype | PMID:17021250; Results and Fig. 7A–D, comparison of starvation for leucine or lysine. | supports | Ape1 and Prc1 synthesis was delayed in the avt3Δ avt4Δ strain and barely detectable in the additional atg22Δ mutant under leucine deprivation. The lysine comparison was different. This downstream readout supports a recycling role without measuring the release step. |
| leu-yhm2-gene | Entrez:855282; Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version. | supports | NCBI Gene assigns YHM2 (YMR241W, SGD S000004854) to S. cerevisiae S288C, taxon 559292. It lists transcript NM_001182748.1 and protein NP_013968.1. Its Swiss-Prot cross-reference is Q04013. |
| leu-yhm2-protein | UniProtKB:Q04013; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/17, #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/3 | supports | The S288C YHM2 entry links YMR241W to GeneID 855282, SGD S000004854 and RefSeq NP_013968.1 on NM_001182748.1. The reviewed protein has 314 residues. |
| leu-yhm2-membrane | UniProtKB:Q04013; #/comments/3/subcellularLocations/0, #/uniProtKBCrossReferences/32, #/uniProtKBCrossReferences/34 / #/comments/0/texts/0, #/uniProtKBCrossReferences/35 | supports | The multipass inner membrane assignment for Yhm2 includes experimental evidence. GO:0005743 is the inner membrane. GO:0005739 identifies the organelle. The reviewed function and the SGD assignment of GO:0180056 identify a citrate and 2-oxoglutarate antiporter. The annotation does not assign branched-chain amino acid transport. |
| leu-yhm2-atlas | PMID:24150937; Sheet1, row 424, A, B, F, K, P, U, V and AA. Compare row 1. | supports | The atlas identifies YMR241W as YHM2. All six columns, including control, score Yhm2-GFP in mitochondria. This assay cannot resolve the inner membrane or substrate access. |
| leu-yhm2-citrate | PMID:20371607; Results and Fig. 2A, labeled citrate and oxoglutarate uptake into reconstituted proteoliposomes. | supports | Reconstituted Yhm2 supported exchange of citrate and oxoglutarate, with negligible uptake in the absence of internal substrate. The experiment concerns those organic acids. It does not establish a coupling partner for the later amino acid signal. |
| leu-atlas-score | DOI:10.1083/jcb.201301120; Image analysis, p. 847, and Detection of autofluorescence, p. 848. | supports | The authors manually classified localization. They used a condition-specific threshold based on the untagged mean plus 2.58 standard deviations and describe exceptions for localized signals other than cytosolic or ambiguous calls. |
| leu-permease-equation | BiGG:LEUt2r; #/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction / #/bigg_id, #/old_identifiers, #/metabolites | supports | LEUt2r balances one extracellular L-leucine and one extracellular proton against one of each in the cytosol. Its model list includes iMM904 for S288C. LEUt6 is a historical name for LEUt2r. The current LEUt2r record uses e and c. The separate current LEUt6 reaction uses c and v. Joining by the historical name would mix the cell surface and vacuole. |
| leu-bap2-loss | PMID:7495881; Europe PMC MED, #/resultList/result/0/abstractText, opening screen and uptake assay design. / Europe PMC MED, #/resultList/result/0/abstractText, comparison after BAP2 deletion. | supports | The screen used an isoleucine-dependent ilv1 cha1 strain. Subsequent uptake comparisons used a background lacking the general amino acid permease. The authors describe a chromosome II open reading frame of 609 codons. Deleting BAP2 decreased uptake of leucine, isoleucine and valine by 25–50% across the three substrates. The abstract does not separate the three percentages. Uptake of eight other amino acids was unchanged or slightly higher. |
| leu-bap2-copy | PMID:7495881; Europe PMC MED, #/resultList/result/0/abstractText, last two sentences on gene dosage and the altered C terminus. | supports | An extra intact copy increased leucine uptake by 50% and increased valine and isoleucine uptake by smaller amounts. The larger response involved replacement of the last 29 codons of the plasmid copy. It is a distinct construct and cannot set the rate for the reference protein. |
| leu-bap2-reporter | PMID:8606179; Europe PMC MED, #/resultList/result/0/abstractText, BAP2 reporter and leucine response. | supports | In ammonium medium, 0.2 mM leucine increased the BAP2-lacZ reporter signal about twentyfold. At 10 µM the reported increase was fivefold. The authors saw no induction with proline as nitrogen source. The proposed Gcn4 and Leu3 sites were dispensable for this reporter response. |
| leu-bap2-residual | PMID:8606179; Europe PMC MED, #/resultList/result/0/abstractText, last three sentences on uptake and the double mutant. | supports | The increase in branched-chain amino acid uptake after leucine exposure persisted in a strain lacking both GAP1 and BAP2. The paper infers an additional inducible uptake route. This comparison does not specify its protein or resolve rates for individual substrates. |
| leu-bap2-competition | PMID:24699373; Europe PMC MED, #/resultList/result/0/abstractText, Bap2 uptake inhibition ranking. | supports | Valine inhibited Bap2-mediated leucine import less strongly than methionine and tyrosine but more strongly than tryptophan. The substrate monitored was leucine. An inhibition ranking cannot establish a valine transport rate. |
| leu-bap2-affinity | PMID:9153753; Europe PMC MED, #/resultList/result/0/abstractText, disruption, kinetic analysis and S1 assignment. | supports | Comparison of leucine uptake kinetics in BAP2-disrupted cells and the parental strain identified Bap2 as the high-affinity component S1. The low-affinity component is distinct. |
| leu-transport-go | GO:0015190; #/terms/GO:0015190/fields | supports | The GO definition specifies movement of L-leucine across a membrane. This term leaves both the mechanism and the identity of any exchanged solute open. |
| leu-carrier-host | NCBITaxon:8355; #/terms/NCBITaxon:8355/fields | supports | Taxon 8355 identifies Xenopus laevis, the African clawed frog. The oocyte host is distinct from the organism that supplies the yeast transporter gene. |
| leu-carrier-prep | PMID:41683871; Table 1, Yhm2. Results, uptake of labeled amino acids. Fig. 3 legend. | supports | The yeast Yhm2 construct corresponds to YMR241W. The experiment compared Xenopus laevis oocytes expressing individual carriers with GFP controls. The LC-MS signal from the labeled Pichia extract was normalized to the mean of GFP controls. Each of four replicates used three to six oocytes. |
| leu-carrier-result | PMID:41683871; Results on the ¹³C-labeled extract, Fig. 3, Yhm2 boxplots, and Fig. 4B, Yhm2 column. | supports | The authors report a 6.29-fold signal for leucine and 6.67-fold for isoleucine in the Yhm2 comparison. Fig. 3 marks the leucine row with one star. Fig. 4B also indicates a difference. The two isomers are reported separately, but the paper gives no chromatogram demonstrating their separation. |
| leu-carrier-limit | PMID:41683871; Fig. 3 caption, LC-MS analysis and Discussion of oocyte uptake. | supports | The plotted response measures accumulation in oocytes exposed to a mixture. The caption names both a Welch test and ANOVA. This comparison does not demonstrate transport by isolated protein, identify a counter-substrate or establish the direction in the native yeast organelle. |
| leu-crc1-text | PMID:41683871; Results on Crc1 and the labeled extract. Fig. 3, Crc1 leucine row. Compare the citation of Supplementary Fig. S1B. | supports | The prose describes leucine in Crc1 oocytes with no uptake in controls, but the normalized Crc1 leucine box lies below one relative to GFP. This inconsistency prevents assigning Crc1 as an additional leucine transporter here. |
| leu-crc1-supplement | DOI:10.3390/ijms27031450; ijms-4113875-supplementary.pdf, p. 1, Fig. S1A–B and caption. | supports | Panel A shows aspartate with Ctp1 or Yhm2 and GFP. Panel B shows glutamate, glutathione and threonine with Pet9 and GFP. Neither panel contains a Crc1 or leucine result. The supplementary citation cannot verify the Crc1 comparison. |
| leu-aldehyde-transfer | BiGG:3MBALDtm; #/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction | supports | 3MBALDtm has a cytosolic reactant and a mitochondrial product. Each side contains one 3-methylbutanal. The model list includes S. cerevisiae S288C. |
| leu-alcohol-transfer | BiGG:IAMOHtm; #/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction | supports | IAMOHtm has one cytosolic isoamyl alcohol on the left and one mitochondrial molecule on the right. Return to the cytosol uses the reverse direction. |
| leu-storage-balance | BiGG:LEUt6; #/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction | supports | LEUt6 exchanges cytosolic L-leucine for a proton from the vacuole. The current identifier and the cytosolic and vacuolar compartments identify this reaction separately from the historical name of LEUt2r. |
| leu-release-balance | BiGG:LEUt7; #/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction | supports | LEUt7 puts one leucine and one proton in the vacuole on the left and one of each in cytosol on the right. The model list includes iMM904. |
| leu-avt1-background | DOI:10.1080/09168451.2014.998621; Table of strains and Fig. 2. Indexed lines 288–299, 352–366 and 535–543. | supports | The uptake comparisons used STY3828 lacking AVT3 and AVT4 and STY4109 additionally lacking AVT1. Both derive from STY3807 in the X2180-1B background. The Fig. 2 caption reports means and SD from three independent experiments. |
| leu-avt1-location | DOI:10.1080/09168451.2014.998621; Fig. 1C and localization paragraph, pp. 783–784. Indexed lines 389–394 continued at 328–329. | supports | In cells lacking AVT1, AVT3 and AVT4, a GFP fusion to the amino terminus of Avt1 under the ADH promoter overlapped FM4-64 at the vacuolar membrane. This fusion and the proteins assayed in vesicles are separate comparisons. |
| leu-avt1-pools | DOI:10.1080/09168451.2014.998621; Fig. 7A, indexed lines 668–679 and 817–822. | supports | In YPD, the vacuolar amounts of both leucine and valine rose in the avt3Δ avt4Δ double mutant and fell on additional loss of AVT1. The comparison joins the effects of two exporters and does not measure unidirectional rates. |
| leu-avt1-dosage | DOI:10.1080/09168451.2014.998621; Fig. 7B, indexed lines 688–697 and 817–822. | supports | In SD plus Cas, additional AVT1 expression increased both vacuolar leucine and valine in wild type and in the avt3Δ avt4Δ background compared with their respective vector controls. |
| leu-avt1-import | PMID:11274162; Europe PMC MED, #/resultList/result/0/abstractText, Avt1 substrate list and transport dependencies. | supports | The authors include leucine among the large neutral amino acids requiring Avt1 for vacuolar uptake. The abstract does not name valine in that list. They report ATP dependence and sensitivity to nigericin for Avt1 transport. |
| leu-avt1-competition | DOI:10.1080/09168451.2014.998621; Fig. 6 and Results on inhibition, indexed lines 601–605, 632–644 and 732–737. | supports | Leucine and valine each moderately inhibited isoleucine uptake. Neither inhibitor was the transported tracer. The inhibition constant reported for histidine cannot be assigned to either branched-chain amino acid. |
| leu-avt1-exchange | PMID:25747199; Europe PMC MED, #/resultList/result/0/abstractText, exporter mutant, ATP dependence and acidification. | supports | Adding an AVT1 deletion to an exporter mutant abolished ATP-dependent vesicle uptake of isoleucine and histidine. These two substrates also reduced acidification in an Avt1-dependent comparison. The authors infer proton exchange for vacuolar uptake. |
| leu-avt1-gradient | DOI:10.1080/09168451.2014.998621; Fig. 5 and Results on quinacrine, indexed lines 589–599 and 627–631. | supports | Isoleucine relieved ATP-dependent quinacrine quenching more strongly in vesicles with additional Avt1 than in the vector comparison. This supports proton exchange with isoleucine. It supplies no proton count for leucine. |
| leu-avt34-scope | PMID:11274162; Europe PMC MED, #/resultList/result/0/abstractText, efflux assignments for Avt3, Avt4 and Avt6. | supports | The authors associate Avt3 and Avt4 with release of tyrosine and other large neutral amino acids. The abstract names leucine in the Avt1 uptake list. It assigns aspartate and glutamate efflux to Avt6. |
| leu-avt34-background | DOI:10.1080/09168451.2014.910095; Materials and methods, Table 1 and Fig. 2 legend. Indexed lines 74–76, 83, 101–105 and 267. | supports | The double mutant STY3828 lacks AVT3 and AVT4 and derives from X2180-1B via STY3807. The study compared empty vector with separate plasmids expressing N-terminal GFP fusions to Avt3 or Avt4 from the GPD promoter. |
| leu-avt34-localization | DOI:10.1080/09168451.2014.910095; Fig. 1A–B and accompanying Results on the vacuolar fraction. Indexed lines 147–151. | supports | The authors localized both GFP fusions to the vacuolar membrane. Each reduced neutral amino acid levels in the double mutant. The paper gives no blot image for the estimates of overproduction relative to the native promoters. |
| leu-avt34-release | DOI:10.1080/09168451.2014.910095; Fig. 2, Val, and Results on net efflux. Indexed lines 152–155 and 267. | supports | Retained valine label increased with ATP in preloaded double-mutant vesicles carrying the vector. It fell rapidly with ATP in separate GFP-Avt3 and GFP-Avt4 preparations. The rapid fall was absent without ATP. The three comparisons used circles, triangles and squares, respectively, with means and SD from three experiments. |
| leu-avt34-limits | DOI:10.1080/09168451.2014.910095; Figs. 2 and 3, Results on efflux. Indexed lines 152–156 and 267. | supports | The release assay covered alanine, valine and proline. It did not test leucine. The protonophore and V-ATPase inhibitor comparison in Fig. 3 used alanine. The authors propose symport but do not measure a proton ratio for leucine. |
| leu-vacuole-fraction | PMID:22972345; Table 1 and footnotes, p. 120372-2, BY4741. See text on p. 120372-1. | supports | The vacuolar fraction contained 55.8% of whole-cell leucine. The estimated concentrations were 3.03 mM in the vacuole and 0.46 mM in cytosol. The calculation assumes that vacuoles occupy about a quarter of the cell volume. |
| leu-vma-pool | PMID:22972345; Table 2, Leu row, p. 120372-2. The BY4741 comparison reuses Table 1 data. | supports | Vacuolar leucine amounts in wild type and the vma1Δ strain were 11.0 ± 1.0 and 19.6 ± 0.2 nmol per 5 × 10⁸ cells, respectively. These are means and SD of three experiments. Loss of V-ATPase activity changes several pools and cannot identify one transporter. |
| leu-vesicles | PMID:22972345; Fig. 1 panels and legend, p. 120372-3, compared with Tables 1 and 2. | supports | Figure 1 follows preloaded alanine, valine, proline and isoleucine. The paper gives leucine pool sizes but does not include a leucine release curve in this experiment. |
| leu-pdc1-crystal-source | PMID:19246454; Results, Overall Structures, Table 1, acknowledgments and coordinate deposit statement. | supports | The D28A and E477Q Pdc1 models each have one thiamine diphosphate and one Mg²⁺ per modeled subunit. The authors discuss possible damage to the E477Q thiazolium ring. The crystal models do not measure cofactor occupancy in wild-type cells. |
| leu-adh4-metal-assay | PMID:3282541; resultList.result[0].abstractText, first two sentences and final sentence. | supports | The authors purified Adh4 after multicopy ADH4 expression in S. cerevisiae. Zinc activated the enzyme. Ferrous ions did not activate it in that experiment. |
| leu-adh4-iron-proposal | PMID:17139254; Discussion, p. 5733, left column, paragraph discussing Adh4 and iron. | supports | The authors distinguish the earlier purified zinc-containing enzyme from a proposed alternative in cells grown with limited zinc. They describe iron binding in the latter condition as one of several explanations for ADH4 induction. |
| leu-atlas-construct | DOI:10.1093/nar/gkt933; Advance access p. 1, Introduction, right column, GFP library paragraph. | supports | The atlas used a yeast collection expressing proteins under their natural promoters with GFP at the C terminus. |
| leu-model-version | https://bigg.ucsd.edu/api/v2/database_version; BiGG Models version response, bigg_models_version, api_version and last_updated. | supports | The database reports version 1.6.0, API v2, last updated 2019-10-31. The signed metabolite entries in five universal reactions agree with iMM904 for S288C. The individual model bounds determine which directions are available. |
| leu-sekito-abstract | PMID:25036121; Europe PMC MED, resultList.result[0].abstractText, final two sentences. | supports | The abstract distinguishes effects on basic amino acid pools from vesicle release of neutral amino acids dependent on Avt3 or Avt4. The substrate list and construct details come from the indexed text of the same study. |
| leu-image-2006-5 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/5d3c/1679675/730b54c90e7c/zmk0120678730005.jpg; Yang et al., PMC1679675, Fig. 5B. Leu, Val and Arg rows across the four strain columns. | supports | The table shows larger vacuolar leucine amounts across the four genotypes, with a much smaller change in valine. Values in the Arg row are identical after normalization. The graph cannot use these amounts as individual efflux rates. |
| leu-image-2017-4 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/efb4/5311416/354d8d683201/zam9991176920004.jpg; Crépin et al., PMC5311416, Fig. 4A and C. Compare Fig. 5 and the growth-stage legend. | supports | The fraction of labeled amino acid in protein depends on both amino acid identity and growth stage. This denominator differs from consumed substrate in the fate diagrams. |
| leu-image-2017-5a | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/efb4/5311416/ad4d43604064/zam999117692005a.jpg; Crépin et al., PMC5311416, Fig. 5A–C, orange NT marks and labeled valine diagram. | supports | Valine label appears in protein valine, protein leucine, isobutanol and isoamyl alcohol. Panel B gives 3% for isobutanol enrichment and panel C assigns 15.5% of consumed valine to isobutanol. |
| leu-image-2017-5b | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/efb4/5311416/624310ba4676/zam999117692005b.jpg; Crépin et al., PMC5311416, Fig. 5D–F, orange NT marks and leucine diagram. | supports | The labeled leucine experiment occupies the second part of the figure. At the end of growth 19% of protein leucine was labeled. The authors assign 77.3% of consumed leucine to protein and 21.5% to isoamyl alcohol. The labeled fraction of the alcohol is 2%. |
| leu-image-2026-3 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4bcb/12897880/06c44e635384/ijms-27-01450-g003.jpg; PMC12897880, Fig. 3, Yhm2 boxplots and significance marks. | supports | The leucine row has one star and the valine row has two. The caption concerns normalized uptake in oocytes and does not identify exchange substrates or a transport direction in yeast. |
| leu-image-2026-4b | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4bcb/12897880/b99107d8ff50/ijms-27-01450-g004b.jpg; PMC12897880, Fig. 4B, Yhm2 column and legend. | supports | The heatmap also marks the two Yhm2 comparisons. The valine cell appears salmon, so the two figures should not be combined into a single precise significance threshold. |
| leu-yim1-equation | DOI:10.1016/j.jbiosc.2020.09.004; BRENDA 763285, Substrates and Products, 3-methylbutanal entries for EC 1.1.1.1 and EC 1.1.1.265. | supports | Both sets of annotations pair 3-methylbutanal, NADPH and a proton with 3-methylbutanol and NADP⁺. Their reversibility flags disagree. Only the reductive direction has support here. Rhea supplies the ionic forms and coefficients. |
| leu-yim1-donor | DOI:10.1016/j.jbiosc.2020.09.004; BRENDA 763285, Specific Activity, EC 1.1.1.1, 0.74 row. Compare KM Value for acetaldehyde and Substrates and Products, EC 1.1.1.265, additional information on MBA and BZA. | supports | The curated summary assigns 0.74 U/mg to reduction of 3-methylbutanal with NADPH. The EC 1.1.1.265 comment spells out the donor split across substrates. The separate 0.74 mM entry is the Michaelis constant for acetaldehyde. |
| leu-yim1-abstract | PMID:32967812; Europe PMC MED, resultList.result[0].abstractText, sentences 3 and 4. | supports | The authors identify S. cerevisiae YMR152W as an aldehyde reductase and include 3-methylbutanal among its substrates. The abstract gives NADH or NADPH for the panel. It assigns the 190.86 U/mg NADH result to acetaldehyde. |
| leu-yim1-gene | Entrez:855183; Entrezgene, Gene-track_geneid, Org-ref_db, Gene-ref_locus, Gene-ref_locus-tag and Gene-ref_db. Compare Gene-commentary products and Swiss-Prot cross-reference. | supports | Gene 855183 identifies YIM1 as YMR152W in S288C, taxon 559292. The SGD identifier is S000004760. RefSeq lists NM_001182654.1 and NP_013872.1. The protein cross-reference is P28625. |
| leu-yim1-protein | UniProtKB:P28625; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/6, #/uniProtKBCrossReferences/18, #/uniProtKBCrossReferences/21 | supports | The reviewed S288C entry for YIM1 names YMR152W and links GeneID 855183, SGD S000004760 and RefSeq NP_013872.1 on NM_001182654.1. The reference sequence contains 365 residues. |
| leu-yim1-location | UniProtKB:P28625; #/comments/0/subcellularLocations/0, #/uniProtKBCrossReferences/37 | supports | The location comment includes lipid droplets. SGD assigns GO:0005811 by direct assay. The entry lists several locations and does not identify where aldehyde reduction occurs. |
| leu-yim1-proteome | PMID:21820081; Grillitsch et al., Table 6 (t0030), YIM1, YMR152W row. Compare D and O columns and the caption. | supports | The lipid particle proteome lists four identifying fragments for Yim1 in the oleate column. The glucose entry is blank. The LP/C/M field gives earlier SGD locations. The two growth conditions do not measure reductase activity. |
| leu-yim1-profile | PMID:24868093; Table 1 (tbl1), YMR152W row, column headings and note. Results accompanying Fig. 2A and reference 69. | supports | Yim1 is among 35 proteins that specifically copurified with yeast lipid droplets. A and G denote two earlier proteomes including Grillitsch et al. The microscopy column cites Natter et al. (2005). It does not report new imaging of Yim1. |
| leu-yim1-atlas | PMID:24150937; Sheet1, row 5273. Columns A, B, F, K, P, U, V and AA against the headers in row 1. | supports | The YMR152W row names YIM1. The control, Pup2-DAmP and MA3 entries fall below threshold. DTT, peroxide and starvation each have a cytosol call. Column C describes prior knowledge and supplies no additional imaging result. |
| leu-yim1-function | UniProtKB:P28625; #/uniProtKBCrossReferences/39 | supports | The SGD direct assay annotation is for GO:0018455, a general NAD(P)⁺ alcohol dehydrogenase activity. The term alone cannot assign 3-methylbutanal or distinguish the reduced donors. |
| leu-yim1-construct | DOI:10.1016/j.jbiosc.2020.09.004; BRENDA 763285, Cloned (Commentary), EC 1.1.1.1 and EC 1.1.1.265. Compare Organism rows for P28625. | supports | The BRENDA entry identifies YIM1 and YMR152W, a BY4742 gene source and recombinant expression in INVSc1. The organism rows link P28625. A cross-reference alone cannot establish complete sequence identity with S288C. |
| local-kinetics | PMID:3546317; Europe PMC resultList.result[0].abstractText, cloned wild-type yeast ADH forms and the comparison with ethanol and butanol. | supports | The three cloned S. cerevisiae isozymes showed mainly ordered kinetics with ethanol. Adh2 had lower Michaelis and inhibition constants for ethanol. The longer-chain alcohol comparison with a substituted Adh1 does not establish the native Adh3 substrate range. |
| local-ndi1-control | PMID:10940011; PMC111347, Tables 1 and 6 with footnote a. Results on residual mitochondrial activity just before Table 6. | supports | CEN.PK209-1B lacks NDI1 and CEN.PK289-2B lacks ADH3 and NDI1. The reported latency is the difference after and before disruption of washed mitochondria. Table 6 presents one preparation per strain. The authors describe similar results with an independent preparation. |
| local-residual | PMID:10940011; PMC111347, Table 6, before, after and latency rows. Compare Results on alcohol dehydrogenase in the double mutant. | supports | Without NDI1, latent ethanol oxidation was 1.09 ± 0.03 with ADH3 and 0.31 ± 0.01 without it, in µmol per minute per mg mitochondrial protein. The corresponding pentanol activities were 0.06 ± 0.01 and below 0.01. Residual ethanol activity precludes assigning all mitochondrial activity to Adh3. |
| local-adh3-map | DOI:10.1038/s41467-017-00359-0; Supplementary Data 5, A2:Q2 and A16:Q16. Compare Supplementary Data 2, A7:E7 and S7, AF7, AS7, BF7, BS7, CF7, CS7 and DF7. | supports | ADH3 at YMR083W had mean supernatant to pellet ratios of 22.8749 after sonication and 24.6079 after carbonate. Its whole-yeast to mitochondrial ratio was 0.5795. G16 and Q16 mark soluble and matrix. The soluble, peripheral and integral scores were 0.9625, 0.0002 and 0. O16 is blank. |
| local-probe-comparison | PMID:40524011; PMC12317151, initial Results on APEX localization, Figure 1G–J and Figure EV1, especially panel C. | supports | The wild-type comparison used separate matrix and intermembrane space probes and a control without APEX. Mass spectrometry followed affinity recovery of labeled proteins. Inner membrane proteins showed mixed patterns depending on topology. Preferential labeling indicates proximity but cannot establish solubility. |
| local-adh3-proximity | DOI:10.1038/s44318-025-00486-1; Dataset EV1, Description A12:B20, Normalized signal sum A105:D105 and AC105:AN105, MR6 IMS - MR6 Su9 A175:G175 and MR6 Matrix - MR6 mock A74:G74. | supports | For Adh3 (P07246, YMR083W, S000004688), the log₂ difference for the intermembrane space probe minus matrix probe was −3.9566. Matrix probe minus mock was +4.5412. Both agree with differences of mean log₂ signals from four values per group in wild-type MR6. |
| local-adh4-map | DOI:10.1038/s41467-017-00359-0; Supplementary Data 5, A2:Q2 and A17:Q17. Compare Supplementary Data 2, A679:E679 and S679, AF679, AS679, BF679, BS679, CF679, CS679 and DF679. | supports | ADH4 at YGL256W had ratios of 6.2547 after sonication and 15.532 after carbonate. The latter mean uses two defined ratios. G17 and Q17 mark soluble and matrix. The soluble score is 0.9585. The whole-yeast to mitochondrial ratio is 9.0745, so the assignment need not apply to all cellular Adh4. |
| local-adh4-proximity | DOI:10.1038/s44318-025-00486-1; Dataset EV1, Description A12:B20, Normalized signal sum A183:D183 and AC183:AN183, MR6 IMS - MR6 Su9 A294:G294 and MR6 Matrix - MR6 mock, column A. | supports | For Adh4 (P10127, YGL256W, S000003225), the reported intermembrane space minus matrix log₂ difference is −4.9883. One intermembrane space value is missing. The available values alone yield −4.9740. All four mock signals are missing and there is no separate matrix versus mock result for Adh4. |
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
| local-adh4-entry | UniProtKB:P10127; #/genes/0, #/uniProtKBCrossReferences/19 and #/comments/7/subcellularLocations/0/location. | supports | P10127 is the ADH4 product at YGL256W, SGD S000003225. The location annotation SL-0173 gives the organelle. It does not distinguish matrix from other mitochondrial compartments. |
| local-adh3-orf | UniProtKB:P07246; #/genes/0/geneName, #/genes/0/orderedLocusNames/0 | supports | The reviewed S288C protein entry links ADH3 to YMR083W, the open reading frame scored in the localization atlas. |
| local-adh2-atlas | PMID:24150937; Sheet1, A2305 and B2305, then F, K, P, U, V and AA on row 2305. Headers in row 1. | supports | YMR303C corresponds to ADH2. The calls for control, DTT, peroxide, starvation, Pup2-DAmP and MA3 are cytosol, cytosol, cytosol, cytosol, cytosol and cytosol, respectively. |
| local-adh2-orf | UniProtKB:P00331; #/genes/0/geneName, #/genes/0/orderedLocusNames/0 | supports | The reviewed S288C protein entry links ADH2 to YMR303C, the open reading frame scored in the localization atlas. |
| local-nadph-direction | GO:0052675; GO 2026-07-26 Semantic SQL, statements with subject GO:0052675, IAO:0000115 and oio:hasDbXref RHEA:18525. | supports | The GO definition gives oxidation and an exact Rhea link. In reverse, the aldehyde, NADPH and a proton are consumed. The alcohol and NADP⁺ are formed. This equation cannot establish an NADH-dependent catalyst assignment. |
| local-solubility-repeats | https://pmc-oa-opendata.s3.amazonaws.com/PMC5561175.1/41467_2017_359_MOESM4_ESM.xlsx; Supplementary Data 2, rows 7, 679 and 998. See row 3 for ratios in S, AF, AS, BF, BS, CF, CS and DF and unique peptide counts in L, Y, AL, AY, BL, BY, CL and CY. | supports | Adh3 had 15 to 33 unique peptides in each of the eight measurements. Direction-corrected means reproduce 22.8749 after sonication and 24.6079 after carbonate. Adh4 has two defined carbonate ratios and Tat1 has one. Undefined values were omitted from the corresponding checks. |
| local-med-2937632 | https://europepmc.org/article/MED/2937632; Europe PMC MED JSON, #/resultList/result/0. See title, pmid, doi and abstractText. | supports | The abstract describes a location inside the inner membrane. The full text clarifies that the authors mean the matrix side and leave attachment open. The abstract and article report the same study. |
| local-med-10940011 | https://europepmc.org/article/MED/10940011; Europe PMC MED JSON, #/resultList/result/0. See title, pmid, doi and abstractText. | supports | The authors report residual alcohol dehydrogenase activity without ADH3 and NDI1. The substrate-specific values are in Table 6. The abstract and article report the same study. |
| local-med-2188098 | https://europepmc.org/article/MED/2188098; Europe PMC MED JSON, #/resultList/result/0. See title, pmid, doi and abstractText. | supports | The authors identify Gln25 as the start of mature wild-type Adh3. The full paper limits the direct determination to material processed in vitro. The abstract and article report the same study. |
| local-med-2943982 | https://europepmc.org/article/MED/2943982; Europe PMC MED JSON, #/resultList/result/0. See title, pmid, doi and abstractText. | supports | The authors identify the structural gene by integration and distinguish a sequence extension from the rest of the protein. The abstract and article report the same study. |
| local-med-3550419 | https://europepmc.org/article/MED/3550419; Europe PMC MED JSON, #/resultList/result/0. See title, pmid, doi and abstractText. | supports | The authors report a larger Adh3 precursor and its conversion to a smaller form in yeast. Matrix assignment in the paper uses latency and fractionation together. The abstract and article report the same study. |

## Limits And Additional Notes

- Hauser compared extracts of prototrophic IWD72 with the cross-derived gre2::KANMX4, leu2Δ0 segregant 71.1.2 after 5.5 h of isoamyl-alcohol exposure. The 44% residual is the measured total extract activity under that condition. Its enzymatic source was not identified.
- The purified WT comparator expresses a synthetic yeast gene in a bacterial host. The paper identifies the yeast species and does not give a particular yeast donor strain. The reviewed S288C accession identifies the reference protein separately.
- Adh3 latency, retention, import and fractionation support a soluble matrix pool. Alkali released 95% of the antigen. Loose association with the inner membrane is possible. Neither membrane integration nor the fraction bound in vivo is established.
- The ADH3 deletion in an ndi1 background left about 28% of the latent ethanol oxidation signal in the tabulated preparation. The two strains do not identify the source of the remaining activity. The tagged reporters, modified precursors and native protein have different evidential scopes.
- The solubility and proximity scores classify relative enrichment. Missing intensities limit the comparisons. The article, supplementary tables, figures and indexed abstract of each study count as one study.
- The Adh4 classification applies to the mitochondrial preparation. A high whole-cell to mitochondrial ratio and incomplete probe controls limit its interpretation. A cytosolic pool remains possible. Neither location by itself verifies an aldehyde transfer or a reductase assignment.
- The NADPH equation establishes the roles of the aldehyde, donor, proton, alcohol and oxidized cofactor. It cannot identify an NADH-dependent enzyme.
- The isotope experiment traces carbon to isoamyl alcohol. It cannot distinguish the six proposed NADH-dependent reductions of 3-methylbutanal. The NADPH measurements establish a different donor, and the Adh3 fractionation measures location.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T142727Z-yeast-leucine-reduction-and-mitochondrial-pools
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of leucine degradation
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
verdict: needs_curation
scientific_review: true
summary: Leucine carbon reaches isoamyl alcohol. Six proposed NADH-dependent reductions
  of 3-methylbutanal still lack individual forward measurements. Adh3 has a soluble
  matrix pool. The inner membrane assignment remains a prediction.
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
  - path: data/pathways/leucine-degradation.yaml
    sha256: f74059edb1f059cbdb28e3b2be97e735fa33fd36c9541e85692cee12b1fa4077
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-expression-and-mitochondrial-localization-1220-application.json
    sha256: 3457769b95c8f7dad3140e877bae65b77ea980857ff9d762d7d716183a4f306c
    role: context
  - path: reviews/structured/20261220T064742Z-yeast-leucine-transport-and-carbon-fate/review.yaml
    sha256: a530c1a993e0d5aecea86b3747762e5fcc420338fa41f335f4d77a3d3b42b1e5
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
- target_id: gomodel:YeastPathways_PWY3O-4112
  path: data/pathways/leucine-degradation.yaml
  label: leucine degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/leucine-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-4112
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
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-expression-and-mitochondrial-localization-1220/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-expression-and-mitochondrial-localization-1220/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 8208.11s (2:16:48)
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/leucine-degradation.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-20T14:27:27.728749Z'
  support: supports
  snapshot_sha256: f74059edb1f059cbdb28e3b2be97e735fa33fd36c9541e85692cee12b1fa4077
  summary: The record has 209 top-level edges and 120 references. Bap2 contributes
    to cellular uptake and Avt1 to vacuolar uptake. The leucine tracer distinguishes
    recovery in protein from recovery in isoamyl alcohol. Cytosolic Bat2 can supply
    decarboxylation. Adh6, Adh7 and Gre2 have substrate-specific NADPH evidence. The
    Adh2 reporter was cytosolic in all six atlas conditions. The mitochondrial map
    classified both Adh3 and Adh4 as soluble.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261220T064742Z-yeast-leucine-transport-and-carbon-fate/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-20T14:27:27.728749Z'
  support: context_only
  snapshot_sha256: a530c1a993e0d5aecea86b3747762e5fcc420338fa41f335f4d77a3d3b42b1e5
  summary: Keep the isozyme finding open. Labeled alcohol and changes in total extract
    activity cannot establish the donor and compartment for individual reductases.
    Protein identity, metal binding and model compartment assignments supply separate
    constraints.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4112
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
  summary: Bap2 contributes to cellular uptake and Avt1 to vacuolar uptake. The leucine
    tracer distinguishes recovery in protein from recovery in isoamyl alcohol. Cytosolic
    Bat2 can supply decarboxylation. Adh6, Adh7 and Gre2 have substrate-specific NADPH
    evidence. The Adh2 reporter was cytosolic in all six atlas conditions. The mitochondrial
    map classified both Adh3 and Adh4 as soluble.
- evidence_id: leucine-label
  kind: primary_source
  reference: PMID:9341119
  locator: Dickinson et al. (1997), Figs. 1–3 and Results, pp. 26872–26875. Table
    IV on p. 26875.
  snapshot_sha256: fdd709dd2e7b156c8ff49605f7716e41811f5aaf758e5cf91dff21e554424c2c
  summary: IWD72 transferred the label from leucine C2 to ketoisocaproate C2 and isoamyl
    alcohol C1. The lpd1 strain retained the alcohol signal without an isovalerate
    signal. IWD72 homogenates converted the keto acid to alcohol. The extract experiment
    did not assign a specific reductase.
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: supports
- evidence_id: residual-alcohol
  kind: primary_source
  reference: PMID:9341119
  locator: Tables I and II, pp. 26872 and 26874. Compare the YSH5.127.-17C, JRD815–1.2
    and JRD815–6.1 rows and the carbon-source footnote.
  snapshot_sha256: fdd709dd2e7b156c8ff49605f7716e41811f5aaf758e5cf91dff21e554424c2c
  summary: The pdc triple mutant and both quadruple mutants also lacking YDL080c produced
    isoamyl alcohol. All three used ethanol. The assignment of the major catalytic
    role to YDL080c in the paper rested on mutant phenotypes.
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: supports
- evidence_id: ydr-comparison
  kind: primary_source
  reference: PMID:12499363
  locator: Dickinson et al. (2003), Table I and first Results subsection, p. 8029.
  snapshot_sha256: b6eec732ccb9d79d674fd56319e2afbee91888ffcd84e9693c422a747f304148
  summary: The additional loss of YDR380w in the quintuple mutant coincided with an
    undetectable alcohol result. The earlier JRD815–1.2 observation is a comparison
    with residual alcohol in another strain. Those endpoints cannot partition the
    flux of a wild-type culture.
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: supports
- evidence_id: leucine-panel
  kind: primary_source
  reference: PMID:12499363
  locator: Table I on p. 8029, Table IV on p. 8033, rows for the six single disruptions,
    62.3.17, 66.1.3 and IWD72, and first paragraph on p. 8034.
  snapshot_sha256: b6eec732ccb9d79d674fd56319e2afbee91888ffcd84e9693c422a747f304148
  summary: Each single disruption retained isoamyl alcohol production. With five of
    the six panel genes disabled, 62.3.17 and 66.1.3 yielded 9.0 and 7.0 µg per million
    cells. The IWD72 value was 5.4. The mutants retain other possible reductases.
    The study reports no strain with all six genes disrupted.
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: supports
- evidence_id: extract-cofactors
  kind: primary_source
  reference: DOI:10.1094/ASBCJ-57-0109
  locator: Evellin, Perpète and Collin (1999), pp. 109–112, strain descriptions, Figs.
    2–3, Aldehyde Reductase Assay and the four comparison factors below Fig. 7.
  snapshot_sha256: 0a1cc1cbf91ad2003953ce41ae1fd1b2dbb8c2def57f4c3be12f801f1dd56505
  summary: The 3-methylbutanal comparisons gave factors of 13.61 with NADPH and 2.04
    with NADH across ADH1 backgrounds. The high MC76-T10 NADH bar is the hexanal measurement.
    Neither donor-specific signal identifies a purified protein.
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:11742541; PMID:12423374; hdl:10803/3550
  locator: 'Larroy2006 original institutional PDF: complete article reprints PDF49-58
    and75-82; Table2/3 pixels on54,80,81; Methods50-51 and76.'
  support: supports
  snapshot_sha256: 4a31cce3a2cf89eaa20666e01b71be7a909479837236b49a1ab0f0f9876a35c2
  summary: Separate purified Adh6 and Adh7 preparations directly support NADPH-dependent
    3-methylbutanal reduction with precise donor/expression-host and cofactor conditions.
    Physiological assignments remain bounded.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: physiological-comparison
  kind: primary_source
  reference: hdl:10803/3550
  locator: Original thesis chapterIV PDF103-110 and117-129; Figure9 PDF121 visually
    inspected; nonquantitative GC-MS method PDF109 and discussion PDF129.
  support: supports
  snapshot_sha256: 4a31cce3a2cf89eaa20666e01b71be7a909479837236b49a1ab0f0f9876a35c2
  summary: The WT/adh6-deletion volatile comparison under glucose/leucine growth found
    no detectable difference. Extract activity and purified catalytic capability are
    not equated with an essential cellular route.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: source-definition
  kind: database
  reference: GO:0052675; RHEA:18525; RHEA:18527
  locator: Pinned GO2026-07-26 exact term/definition/xref; original Rhea142 family18525,
    side/participant/compound nodes; independently checked ChEBI formulas and charges
    in chemistry.json.
  support: supports
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  summary: The five exact material terms balance in the NADPH reduction orientation.
    Chemical identity and balance remain distinct from enzyme attribution and native
    physiological flux.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: protein-authorities
  kind: database
  reference: UniProtKB:Q04894; UniProtKB:P25377
  locator: Paired original authority JSON objects under /Q04894 and /P25377. Original
    JSON entry versions196/187; identity, genes, sequence, all comments, GO/SGD cross-references
    and selected exact citation identities.
  support: supports
  summary: Reviewed authority identities connect ADH6/ADH7 to the original papers
    and exact NADPH activity. Adh6 zinc evidence is experimentally attributed; Adh7
    is explicitly similarity-based.
  snapshot_sha256: c71a188db6f33495c8347781aba7fb67b7fbd03ead27efbb5c963d00c585dd96
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: nadh-figures
  kind: primary_source
  reference: PMID:13856344
  locator: Printed pp. 568–569 (strain 5 and supplier), 572 (Figs. 2–3, filled circles)
    and 575 (discussion). Internet Archive microfilm, volume 74, issue 3, leaves 155–163.
  support: supports
  snapshot_sha256: 6b30151a540c5ef5a677125d45cf7764559bbc3877b2561bff79540df34c77c7
  summary: At pH 8.8, 3-methylbutanal addition lowered the NADH absorbance signal
    in two independently specified yeast preparations. The plots measure NADH oxidation.
    They do not identify an isozyme or directly quantify alcohol product.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: adh1-oxidation
  kind: primary_source
  reference: PMID:8463307
  locator: Archived publisher PDF, pp. 7793, 7795–7796. Table V fixes NAD+ and distinguishes
    wild type from the variants. Table II lists the aldehydes and identifies the provenance
    of its wild-type column.
  support: supports
  snapshot_sha256: ccd1e391c8accaf925680a14b3d872b3b3487ce0c6e0f1abec66221e19bf27a2
  summary: Wild-type Adh1 had no measurable oxidation of 3-methyl-1-butanol in the
    tested concentration range up to 100 mM. The W93A variant oxidized this alcohol.
    The aldehyde comparison did not supply a wild-type measurement with the branched
    aldehyde in this record.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: gre2-reference-protein
  kind: database
  reference: UniProtKB:Q12068
  locator: Reviewed entry 178, sequence 1, organism 559292, YOL151W, SGD:S000005511,
    catalytic and physiological Rhea annotations and evidence links.
  support: supports
  snapshot_sha256: 6fd4b20e980363ab0645ff8d83a9fa9d5c529312ffc0dd3e666c17c504f57d88
  summary: The 342-residue S288C gene product is assigned 3-methylbutanal/NADPH reduction
    in direction RHEA:18527. UniProt cites the original yeast extract paper for this
    activity.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: gre2-extract-comparison
  kind: primary_source
  reference: PMID:16999827
  locator: Original Wiley PDF, Table 1 p. 85, enzyme assays p. 86, Results p. 88 and
    Table 4 p. 89, rightmost column with footnote.
  support: supports
  snapshot_sha256: cfafb4b428110ebd2cd3ff4169c581858a14322f5acd5c906e634a9b81be69d8
  summary: Induced IWD72 extracts gave 11.79 ± 0.1 and 71.1.2 gre2::KANMX4, leu2Δ0
    extracts gave 5.19 ± 0.3 mOD/min/mg with isovaleraldehyde and NADPH. This was
    the mean ± SE of two cultures with duplicate determinations. Substrate-free buffer
    was used as the spectrophotometric blank.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: gre2-purified-wt
  kind: primary_source
  reference: PMID:34324879
  locator: Original Figure 6B reaction schematic and green WT absorption curves in
    6C and 6D. Key resources, plasmid construction, protein purification and Gre2p
    activity assay in the corresponding published paper.
  support: supports
  snapshot_sha256: 092eb01f1b52b5e5cfe348afbf661e2b8bd5789910288cea2afe1a580ef468d7
  summary: A synthetic S. cerevisiae Gre2 comparator expressed in E. coli BL21 DE3
    RIPL showed an A340 decrease with 1.5 mM isovaleraldehyde and 0.25 mM NADPH. The
    assigned alcohol was shown in the schematic. No product-specific assay was reported
    for these traces.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: gre2-wt-specific-activity
  kind: primary_source
  reference: PMID:34324879, original Document S1
  locator: Supplement PDF p. 8, Table S1 WT row, specific activity column and caption.
    The original deposited supplement and the selected page are identified by SHA-256.
  support: supports
  snapshot_sha256: 2f5b1e2c28ebd678453fac59171ec50569da700d11509ae116f114debf83830f
  summary: The WT comparator gave 1,892 ± 294 µmol NADPH min⁻¹ per µmol protein, mean
    ± SD of three biological replicates. The table heading transposes the letters
    of NADPH. The caption and the published assay specify the cofactor identity.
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
- evidence_id: oac1-identity
  kind: database
  reference: UniProtKB:P32332
  locator: Entry version 193, results[0], organism, genes[0] and uniProtKBCrossReferences
    at indices 20 and 23.
  snapshot_sha256: 59e97014eaac0e381b6c2ed481befe930a4f1af70206b49f699e633f0b53ca09
  support: supports
  summary: Oac1 is the S288C protein at YKL120W, GeneID 853739 and SGD S000001603.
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
    cannot establish the wild-type response to leucine breakdown products.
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
  locator: Tables 2 and 4, CLA1-2 and CLA31–33, glucose and leucine as the nitrogen
    source. See also the RNA and fluorescence methods.
  snapshot_sha256: 01104168689f310bc7f6d2e419f9da61a292cd91989f73eff257519670ed38f9
  support: supports
  summary: Relative growth on leucine was 100, 78, 78 and 0 percent for wild type,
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
    gave diffuse fluorescence. BAT2 RNA was stronger on leucine than with ammonium
    or glutamine. The label of 4 cannot be read as a fold change over the zero printed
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
  locator: Table 2, Leu substrate, wild-type rows and footnote. See construct, purification
    and BCAT methods.
  snapshot_sha256: 6dceeda8084a8af854ba294f894bedb578a35ed52702f1c947b4d4f7e51bd042
  support: supports
  summary: In the catabolic direction the apparent Km for leucine was 0.285 mM with
    truncated Bat1 and 0.189 mM with full-length Bat2. PLP was supplied. The listed
    reagents and the supplement resolve conflicting statements about the optical signal.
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
  summary: External ketoisocaproate competitively inhibited sulfate and α-isopropylmalate
    exchange with Ki 91 ± 14 µM. The kinetic data were reported without a plot. Very
    little ketoisocaproate self-exchange was observed.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: tagged-yeast-atlas
  kind: database
  reference: PMID:24150937
  locator: Sheet1, A, B, F, K, P, U, V and AA. Rows 15, 49, 207, 524, 614, 1041, 3519
    and 4526.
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
  reference: PMID:22904058
  locator: pp. 7539–7545, Tables 1, 3 and 5, Fig. 4 and the coupled aldehyde assay.
  snapshot_sha256: 5f7829f14a79f652d43ec10a4fd6ad1f8cf5c5a1367232276bc31c80de8c2247
  support: supports
  summary: The three PDC extracts were unsaturated with the leucine keto acid. The
    ARO10 extract gave a fitted Km of 2.1 mM. Tables 1 and 5 identify IMZ030 with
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
  locator: Larroy et al., pp. 165 and 168, activity methods and Table 2 and Table
    3.
  snapshot_sha256: 4a31cce3a2cf89eaa20666e01b71be7a909479837236b49a1ab0f0f9876a35c2
  support: supports
  summary: With 1 mM 3-methylbutanal and 0.5 mM NADPH, purified Adh6 gave 84% of the
    cinnamaldehyde rate. The separate oxidation assay used NADP⁺. The fitted aldehyde
    Km was 0.129 mM.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh7-reduction
  kind: primary_source
  reference: PMID:12423374
  locator: Larroy et al., pp. 5739 and 5743–5744, activity methods and Table 2 and
    Table 3.
  snapshot_sha256: 4a31cce3a2cf89eaa20666e01b71be7a909479837236b49a1ab0f0f9876a35c2
  support: supports
  summary: With 1 mM 3-methylbutanal and 0.2 mM NADPH, purified Adh7 gave 79% of the
    cinnamaldehyde rate. The separate oxidation assay used NADP⁺. The fitted aldehyde
    Km was 0.048 mM.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: gre2-substrates
  kind: primary_source
  reference: PMID:20237665
  locator: Author reprint, pp. 37–38, 41–43 and 45–47, especially Table 4 and its
    continuation.
  snapshot_sha256: 17704f00c85185f8aa8048b2cbd997a7179fe17d4a6cccd19e2b595eddc5d07f
  support: supports
  summary: In the NADPH screen with recombinant Gre2 the relative activities for 3-methylbutanal
    and 2-methylpropanal were 174% and 153% against 2,5-hexanedione. This comparison
    does not resolve the NADH assignments.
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
- evidence_id: leu-model-pdc
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/445, #/metabolites/82, #/metabolites/657, #/metabolites/121,
    #/metabolites/387 / #/reactions/445, #/genes/95, #/genes/92'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: 4MOPDC consumes one cytosolic 4-methyl-2-oxopentanoate and one proton to
    form one 3-methylbutanal and one CO₂. The zero lower bound excludes reverse flux
    in the model. The alternatives in 4MOPDC are YDL080C (THI3) and YDR380W (ARO10).
    The reconstruction does not distinguish these alternatives by assay outcome. It
    omits the three PDC genes from this rule.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-model-cytosolic-nadh
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/96, #/metabolites/121, #/metabolites/590, #/metabolites/657,
    #/metabolites/847, #/metabolites/860 / #/reactions/96, #/genes/8, #/genes/17,
    #/genes/13, #/genes/3, #/genes/18'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: ALCD24xi uses one cytosolic 3-methylbutanal, NADH and proton to form one
    isoamyl alcohol and NAD⁺. The lower bound is zero. The permitted direction is
    reduction despite the dehydrogenase name. The cytosolic ALCD24xi gene rule lists
    SFA1, ADH4, ADH2, ADH1 and ADH5 as alternatives. It places the reaction involving
    YGL256W (ADH4, S000003225) in cytosol without measuring protein localization.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-model-bat2
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/983, #/genes/632, #/metabolites/757, #/metabolites/232, #/metabolites/82,
    #/metabolites/624'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: LEUTA assigns reversible cytosolic transamination to YJR148W (BAT2, S000003909).
    The catabolic direction consumes one L-leucine and one 2-oxoglutarate and yields
    one 4-methyl-2-oxopentanoate and one L-glutamate.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-model-bat1
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/984, #/genes/634, #/metabolites/763, #/metabolites/234, #/metabolites/84,
    #/metabolites/627'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: LEUTAm assigns mitochondrial transamination to YHR208W (BAT1, S000001251).
    The reaction converts leucine and 2-oxoglutarate to the keto acid and glutamate
    with unit coefficients. The bounds also allow the reverse direction.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-model-amino-acid
  kind: database
  reference: BiGG:iMM904
  locator: '#/metabolites/757, #/metabolites/758, #/metabolites/763, #/metabolites/765,
    #/compartments/c, #/compartments/e, #/compartments/m, #/compartments/v'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: The leu__L entries in cytosol, extracellular space, mitochondria and vacuole
    specify L-leucine with formula C6H13NO2 and charge zero. Each cross-reference
    list includes CHEBI:57427.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-model-keto-acid
  kind: database
  reference: BiGG:iMM904
  locator: '#/metabolites/82, #/metabolites/84'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: The 4mop entries in cytosol and mitochondria both specify 4-methyl-2-oxopentanoate
    with formula C6H9O3 and charge −1. Both list CHEBI:17865. The two pools have distinct
    compartment codes.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-model-aldehyde
  kind: database
  reference: BiGG:iMM904
  locator: '#/metabolites/121, #/metabolites/126, #/metabolites/590, #/metabolites/596'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: The two 3mbald entries identify neutral 3-methylbutanal, CHEBI:16638. The
    two iamoh entries identify the C5 alcohol, CHEBI:15837. Each compound has the
    same formula, charge and InChIKey in cytosol and mitochondria.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-model-matrix-nadh
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/97, #/genes/25, #/metabolites/126, #/metabolites/596, #/metabolites/668,
    #/metabolites/848, #/metabolites/862'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: ALCD24xim links YMR083W (ADH3, S000004688) to mitochondrial reduction.
    One 3-methylbutanal, one NADH and one proton yield one isoamyl alcohol and one
    NAD⁺ in that compartment.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-model-alcohol-transfer
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/959, #/metabolites/590, #/metabolites/596'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: IAMOHtm permits bidirectional movement of one isoamyl alcohol between cytosol
    and mitochondria. Its stored orientation points into mitochondria. Movement back
    to the cytosol requires the reverse direction. The gene rule is empty.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-model-aldehyde-transfer
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/222, #/metabolites/121, #/metabolites/126'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: 3MBALDtm takes one cytosolic 3-methylbutanal to the mitochondrial pool.
    The model permits both directions and supplies no gene rule. This equation cannot
    establish permeability or identify a carrier.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-model-nadph
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/106, #/metabolites/121, #/metabolites/590, #/metabolites/657,
    #/metabolites/871, #/metabolites/883 / #/reactions/106, #/genes/26, #/genes/27'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: In ALCD24yi one cytosolic 3-methylbutanal, one NADPH and one proton yield
    one isoamyl alcohol and one NADP⁺. The bounds permit reduction only. The ALCD24yi
    alternatives are YMR318C (ADH6) and YBR036C (CSG2). The latter differs from YCR105W
    (ADH7). The model rule neither demonstrates Csg2 catalysis nor excludes Adh7 or
    Gre2.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-model-protons
  kind: database
  reference: BiGG:iMM904
  locator: '#/metabolites/657, #/metabolites/660, #/metabolites/668, #/metabolites/674'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: h_c, h_e, h_m and h_v each specify H at charge +1 and list CHEBI:15378.
    The four compartment codes distinguish cytosol, extracellular space, mitochondria
    and vacuole.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-model-uptake
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/999, #/genes/29, #/genes/366, #/genes/364, #/genes/24, #/genes/28,
    #/genes/131'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: LEUt2r permits both directions. Inward movement brings one external L-leucine
    and one H⁺ to cytosol. The model lists TAT1, GAP1, AGP1, BAP2, BAP3 and GNP1 as
    alternatives without allocating uptake among them.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-model-access
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/984, #/reactions/986, #/reactions/1227, #/metabolites/763,
    #/metabolites/84'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: Among the 1,577 reactions, only LEUTAm and LEUTRSm use leu__L_m. Only LEUTAm
    and OMCDCm use 4mop_m. None directly transfers either molecule between the mitochondrial
    and cytosolic pools. This inventory concerns iMM904 only.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-model-storage
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/1000, #/genes/133'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: LEUt6 assigns YJR001W (AVT1) to uptake of one cytosolic L-leucine into
    the vacuole with one proton leaving it. The model lower bound is zero.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-model-release
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/1001, #/genes/134, #/genes/136'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: LEUt7 models transport of one leucine with one proton from vacuole to cytosol.
    The lower bound is zero. The gene rule lists YNL101W (AVT4) or YKL146W (AVT3).
    It does not measure a proton ratio or exclude other transporters.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-direct-recovery
  kind: primary_source
  reference: PMID:28115380
  locator: Results, Fates of aliphatic amino acids consumed during the growth phase.
    Fig. 5F, arrow to protein leucine, and Fig. 5 legend.
  snapshot_sha256: 6ca97592afe8985c618346232b3841b56a2dd8d454936f6c38fc01989671c741
  support: supports
  summary: Using consumed leucine as denominator, Fig. 5F assigns 86.0%, 82.0% and
    77.3% to protein leucine at the three growth stages. The authors calculate these
    fractions from molar amounts of labeled product and consumed amino acid.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-diet
  kind: primary_source
  reference: PMID:28115380
  locator: Materials and Methods, strain and tracers. Figs. 4A and 5D, protein leucine.
    Results on the origin of proteinogenic amino acids.
  snapshot_sha256: 6ca97592afe8985c618346232b3841b56a2dd8d454936f6c38fc01989671c741
  support: supports
  summary: With ¹³C₆-L-leucine among several nitrogen sources, the labeled fraction
    of protein leucine in EC1118 fell from 50% to 19% during growth. The denominator
    here is all leucine in protein. The end of growth (NT) precedes the end of fermentation
    (EF).
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-tracer
  kind: primary_source
  reference: PMID:28115380
  locator: Fig. 5E, isoamyl alcohol bars. Fig. 5F, arrow to isoamyl alcohol. Orange
    NT entries and legend.
  snapshot_sha256: 6ca97592afe8985c618346232b3841b56a2dd8d454936f6c38fc01989671c741
  support: supports
  summary: At NT in the leucine tracer experiment, the label accounted for 2% of the
    isoamyl alcohol pool (Fig. 5E). The authors assigned 21.5% of consumed leucine
    to isoamyl alcohol (Fig. 5F). These percentages answer different questions. The
    tracer does not identify a reductase or cofactor.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-tracer-branch
  kind: primary_source
  reference: PMID:28115380
  locator: Fig. 5A–C, valine tracer, and D–F, leucine tracer. Results on labeled valine.
  snapshot_sha256: 6ca97592afe8985c618346232b3841b56a2dd8d454936f6c38fc01989671c741
  support: supports
  summary: Labeled valine also contributed carbon to protein leucine and isoamyl alcohol.
    The authors infer conversion between the two keto acids. Fig. 5B shows the alcohol
    results for labeled valine. The reference to panel E in the accompanying text
    points to the leucine experiment.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-bat-location
  kind: primary_source
  reference: PMID:8798704
  locator: Figs. 4–5, pp. 24461–24462, MITO and SUP panels. Compare bat1 and bat2
    deletion lanes and the Fas1 and Tim44 controls.
  snapshot_sha256: 3bdae67086d8051688b8b311fafeca796b4e8a6df6c69fe78b236bd49fc47617
  support: supports
  summary: Bat1 was detected in the mitochondrial fraction of wild type and the bat2
    mutant. A faster cross-reacting band persisted in the postmitochondrial supernatant
    of the bat1 mutant and disappeared upon BAT2 deletion. The authors report recovery
    in the high-speed supernatant.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-bat-direction
  kind: primary_source
  reference: PMID:8798704
  locator: Transaminase results, p. 24462, and Fig. 6, p. 24463, upper row, 2-ketoisocaproate
    and pyruvate columns.
  snapshot_sha256: 3bdae67086d8051688b8b311fafeca796b4e8a6df6c69fe78b236bd49fc47617
  support: supports
  summary: The coupled assay on mitochondria from galactose-grown yeast tested the
    opposite direction, formation of leucine from 2-ketoisocaproate. The authors report
    a tenfold reduction for bat1 deletion. Pyruvate served as a comparison. The experiment
    did not track passage across membranes.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-oac1
  kind: primary_source
  reference: PMID:18682385
  locator: Fig. 2A, p. 28447, KIC and NaCl bars, and Results, p. 28448. See Fig. 4,
    p. 28448.
  snapshot_sha256: b3d0cb76eb44c28dc38b8dd4234725f556888b29b2a1e09bde2dc6b4688ce515
  support: supports
  summary: With KIC inside reconstituted Oac1 liposomes, sulfate uptake was low and
    comparable to the NaCl control. Fig. 4 also shows virtually no KIC self-exchange.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-pdc1-d28a
  kind: primary_source
  reference: DOI:10.2210/pdb2vk1/pdb
  locator: 2VK1 PDBx/mmCIF, _atom_site model 1. MG 601 in author chains A–D, label_asym_id
    F, J, N and R. / 2VK1 PDBx/mmCIF, _atom_site model 1. TPP 600 in author chains
    A–D, label_asym_id E, I, M and Q.
  snapshot_sha256: 04b95bc7c726cf5c075fc34a16e575f9e56770b22fb4d2114f044e8be7dcebe8
  support: supports
  summary: The D28A model contains one MG per Pdc1 chain. Each of the four metal atoms
    has modeled occupancy 1.00. Each chain has one 26-atom TPP model. All 104 TPP
    atom records have occupancy 1.00.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-pdc1-e477q
  kind: primary_source
  reference: DOI:10.2210/pdb2vk8/pdb
  locator: 2VK8 PDBx/mmCIF, _atom_site model 1. MG 1565 in author chains A–D, label_asym_id
    F, I, L and O. / 2VK8 PDBx/mmCIF, _atom_site model 1. TPP 1564, label_asym_id
    E, H, K and N. C2 atom IDs 17303, 17336, 17369 and 17402.
  snapshot_sha256: 36e3dbfc317e405d16e356e29af02011a54a0446b5f8429f313bf1e1b7672e8c
  support: supports
  summary: The E477Q model contains one MG per Pdc1 chain. Each of the four metal
    atoms has modeled occupancy 1.00. One 26-atom TPP is modeled per chain. Occupancy
    of C2 is 0.06, 0.05, 0.03 and 0.09 in chains A–D, respectively. The other TPP
    atoms have occupancy 1.00. This local difference cannot be read as loss of the
    entire cofactor.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-adh1-sites
  kind: primary_source
  reference: DOI:10.2210/pdb4w6z/pdb
  locator: 4W6Z PDBx/mmCIF, _atom_site model 1. ZN 401 and ZN 402 in author chains
    A–D, label_asym_id E/F, I/J, L/M and P/Q.
  snapshot_sha256: 9fc8fa837e5f640361b44e60c155540a5e538f807eb3a966cc243a58b7385fd9
  support: supports
  summary: There are eight zinc atoms at modeled occupancy 1.00 across four Adh1 chains.
    The coefficient counts two sites per chain.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-adh6-sites-a
  kind: primary_source
  reference: DOI:10.2210/pdb1piw/pdb
  locator: 1PIW PDBx/mmCIF, _atom_site model 1. ZN 1501 and ZN 1502 in author chains
    A and B, label_asym_id C/D and F/G.
  snapshot_sha256: e621ee4d0a134684355b565702a1d0baa9aae0e1e84fd96986034f5717a6e660
  support: supports
  summary: The deposited dimer contains four zinc atoms, two per modeled chain with
    occupancy 1.00. The variable occupancies of the dinucleotide atoms do not apply
    to zinc.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-adh6-sites-b
  kind: primary_source
  reference: DOI:10.2210/pdb1ps0/pdb
  locator: 1PS0 PDBx/mmCIF, _atom_site model 1. ZN 1501 and ZN 1502 in author chain
    A, label_asym_id B and C.
  snapshot_sha256: ad3143ba1178a7b2ad2a4f1a02ce40817406925f99caa161cb88260998ebbbd4
  support: supports
  summary: The asymmetric unit contains one modeled Adh6 chain and two zinc atoms.
    Both zinc atoms have occupancy 1.00.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-adh4-metals
  kind: authority
  reference: UniProtKB:P10127
  locator: '#/comments/3/cofactors/0/cofactorCrossReference, #/comments/3/cofactors/0/evidences/0,
    #/comments/3/note/texts/0 / #/comments/3/cofactors/1/cofactorCrossReference, #/comments/3/cofactors/1/evidences/0,
    #/comments/3/note/texts/0'
  snapshot_sha256: e17b4a3281a77859f6716fb9072a8282ceffe3efb7ebbaf208589f1c18573cfd
  support: supports
  summary: The Zn²⁺ item names CHEBI:29105 and cites the purified Adh4 study, PMID
    3282541. The note distinguishes zinc from a possible iron alternative. The Fe²⁺
    item points to CHEBI:29033 and cites PMID 3282541 with ECO:0000269. The note proposes
    iron binding under zinc limitation. The evidence code alone does not establish
    that binding occurred.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-bap2-gene
  kind: authority
  reference: Entrez:852360
  locator: Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag,
    Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version.
  snapshot_sha256: 61e34a814ac89ab241dcf74162fab569e41a98018bd38bf1e55ff35c83f6d6ad
  support: supports
  summary: NCBI Gene assigns BAP2 (YBR068C, SGD S000000272) to S. cerevisiae S288C,
    taxon 559292. It lists transcript NM_001178416.4 and protein NP_009624.4. Its
    Swiss-Prot cross-reference is P38084.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-bap2-protein
  kind: authority
  reference: UniProtKB:P38084
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/18,
    #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/3'
  snapshot_sha256: e328a1bd31ef335fa52c7a5d2d863582521524f2f4b945e3a1bda67db055de06
  support: supports
  summary: The S288C BAP2 entry links YBR068C to GeneID 852360, SGD S000000272 and
    RefSeq NP_009624.4 on NM_001178416.4. The reviewed protein has 609 residues.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-bap2-membrane
  kind: authority
  reference: UniProtKB:P38084
  locator: '#/comments/2/subcellularLocations/0, #/uniProtKBCrossReferences/35 / #/comments/0/texts/0,
    #/uniProtKBCrossReferences/36, #/uniProtKBCrossReferences/40'
  snapshot_sha256: e328a1bd31ef335fa52c7a5d2d863582521524f2f4b945e3a1bda67db055de06
  support: supports
  summary: UniProtKB assigns Bap2 to the cell membrane as a multipass protein and
    cites PMID 14562095. The SGD cross-reference assigns plasma membrane GO:0005886
    by direct assay. The function comment names isoleucine, leucine and valine. The
    amino acid transport activity is broader. The separate plasma membrane import
    annotation is specific to leucine.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-bap2-atlas
  kind: database
  reference: PMID:24150937
  locator: Sheet1, row 5144, A, B, F, K, P, U, V and AA. Compare row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: For YBR068C (BAP2), the control, Pup2-DAmP and MA3 entries are below threshold.
    DTT, peroxide and starvation each have a cytosol call for the C-terminal GFP reporter.
    These calls do not resolve a membrane or identify the active protein pool.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-avt1-gene
  kind: authority
  reference: Entrez:853457
  locator: Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag,
    Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version.
  snapshot_sha256: 7cc14676d0608c67656db59eb46e9cb864a17865bf975691ebf24d1f9903b682
  support: supports
  summary: NCBI Gene assigns AVT1 (YJR001W, SGD S000003761) to S. cerevisiae S288C,
    taxon 559292. It lists transcript NM_001181658.1 and protein NP_012534.1. Its
    Swiss-Prot cross-reference is P47082.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-avt1-protein
  kind: authority
  reference: UniProtKB:P47082
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/18,
    #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/4'
  snapshot_sha256: 0c3506a74a107ac58e26868f9c68b4c7f6914f56c4b893a723cf5f643ca61520
  support: supports
  summary: The S288C AVT1 entry links YJR001W to GeneID 853457, SGD S000003761 and
    RefSeq NP_012534.1 on NM_001181658.1. The reviewed protein has 602 residues.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-avt1-membrane
  kind: authority
  reference: UniProtKB:P47082
  locator: '#/comments/3/subcellularLocations/0, #/uniProtKBCrossReferences/36, #/uniProtKBCrossReferences/37
    / #/comments/0/texts/0, #/comments/1/reaction, #/comments/2/kineticParameters/michaelisConstants/1,
    #/uniProtKBCrossReferences/40'
  snapshot_sha256: 0c3506a74a107ac58e26868f9c68b4c7f6914f56c4b893a723cf5f643ca61520
  support: supports
  summary: The entry assigns multipass Avt1 to the vacuolar membrane and cites PMIDs
    11274162 and 25747199. Its location terms include GO:0000329 and GO:0005774. Avt1
    is annotated for amino acid import into the vacuole by proton exchange. The isoleucine
    Km entry gives 0.8 mM and cites PMID 25747199. The RHEA:71135 cross-reference
    concerns histidine and sodium. It does not specify the isoleucine equation.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-avt1-atlas
  kind: database
  reference: PMID:24150937
  locator: Sheet1, row 2073, A, B, F, K, P, U, V and AA. Compare row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: For YJR001W (AVT1), the control, Pup2-DAmP and MA3 entries are below threshold.
    DTT, peroxide and starvation each have a cytosol call for the C-terminal GFP reporter.
    These calls do not resolve a membrane or identify the active protein pool.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-avt3-gene
  kind: authority
  reference: Entrez:853710
  locator: Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag,
    Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version.
  snapshot_sha256: daa8bb0edbbbcf4a9c459918f5a0329f4734ac843f1f2e9c236cd48e4fca26bd
  support: supports
  summary: NCBI Gene assigns AVT3 (YKL146W, SGD S000001629) to S. cerevisiae S288C,
    taxon 559292. It lists transcript NM_001179712.1 and protein NP_012776.1. Its
    Swiss-Prot cross-reference is P36062.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-avt3-protein
  kind: authority
  reference: UniProtKB:P36062
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/17,
    #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/4'
  snapshot_sha256: aaf1dedbca7ab551561020c678e01eccee8c05a6b15239fdaba36fad362c0632
  support: supports
  summary: The S288C AVT3 entry links YKL146W to GeneID 853710, SGD S000001629 and
    RefSeq NP_012776.1 on NM_001179712.1. The reviewed protein has 692 residues.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-avt3-membrane
  kind: authority
  reference: UniProtKB:P36062
  locator: '#/comments/2/subcellularLocations/0, #/uniProtKBCrossReferences/33, #/uniProtKBCrossReferences/34
    / #/comments/0/texts/0, #/uniProtKBCrossReferences/36, #/uniProtKBCrossReferences/38'
  snapshot_sha256: aaf1dedbca7ab551561020c678e01eccee8c05a6b15239fdaba36fad362c0632
  support: supports
  summary: The reviewed Avt3 entry cites PMID 11274162 for the vacuolar membrane assignment.
    SGD assigns the fungal vacuole membrane by mutant phenotype. GO:0005774 uses a
    phylogenetic inference. The Avt3 function comment lists leucine and isoleucine
    among large neutral amino acids leaving the vacuole. Valine is not listed there.
    The SGD annotations for isoleucine transport and general vacuolar amino acid release
    both use mutant phenotypes.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-avt3-atlas
  kind: database
  reference: PMID:24150937
  locator: Sheet1, row 3002, A, B, F, K, P, U, V and AA. Compare row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: For YKL146W (AVT3), the control, Pup2-DAmP and MA3 entries are below threshold.
    DTT, peroxide and starvation each have a cytosol call for the C-terminal GFP reporter.
    These calls do not resolve a membrane or identify the active protein pool.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-avt4-gene
  kind: authority
  reference: Entrez:855622
  locator: Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag,
    Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version.
  snapshot_sha256: 3b06c85d02693c203831f854e85884298f050dc720f250825994f0d9d73e7de1
  support: supports
  summary: NCBI Gene assigns AVT4 (YNL101W, SGD S000005045) to S. cerevisiae S288C,
    taxon 559292. It lists transcript NM_001182939.1 and protein NP_014298.1. Its
    Swiss-Prot cross-reference is P50944.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-avt4-protein
  kind: authority
  reference: UniProtKB:P50944
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/17,
    #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/4'
  snapshot_sha256: 5a4a5545dce9c0392906a460cb6b0d938940809221e5e75838f65c344f15b22b
  support: supports
  summary: The S288C AVT4 entry links YNL101W to GeneID 855622, SGD S000005045 and
    RefSeq NP_014298.1 on NM_001182939.1. The reviewed protein has 713 residues.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-avt4-membrane
  kind: authority
  reference: UniProtKB:P50944
  locator: '#/comments/1/subcellularLocations/0, #/uniProtKBCrossReferences/33, #/uniProtKBCrossReferences/34
    / #/comments/0/texts/0, #/uniProtKBCrossReferences/37, #/uniProtKBCrossReferences/39'
  snapshot_sha256: 5a4a5545dce9c0392906a460cb6b0d938940809221e5e75838f65c344f15b22b
  support: supports
  summary: The reviewed Avt4 entry cites PMID 11274162 for the vacuolar membrane assignment.
    SGD assigns the fungal vacuole membrane by mutant phenotype. GO:0005774 uses a
    phylogenetic inference. The Avt4 function comment lists leucine and isoleucine
    among large neutral amino acids leaving the vacuole. Valine is not listed there.
    The SGD annotations for isoleucine transport and general vacuolar amino acid release
    both use mutant phenotypes.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-avt4-atlas
  kind: database
  reference: PMID:24150937
  locator: Sheet1, row 2687, A, B, F, K, P, U, V and AA. Compare row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: For YNL101W (AVT4), the control, Pup2-DAmP and MA3 entries are below threshold.
    DTT, peroxide and starvation each have a cytosol call for the C-terminal GFP reporter.
    These calls do not resolve a membrane or identify the active protein pool.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-avt4-contact
  kind: authority
  reference: UniProtKB:P50944
  locator: '#/uniProtKBCrossReferences/35'
  snapshot_sha256: 5a4a5545dce9c0392906a460cb6b0d938940809221e5e75838f65c344f15b22b
  support: supports
  summary: SGD also assigns Avt4 to a vacuole–mitochondrion contact site by direct
    assay. This location supplies no substrate assignment for transport across a mitochondrial
    membrane.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-atg22-gene
  kind: authority
  reference: Entrez:850319
  locator: Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag,
    Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version.
  snapshot_sha256: 994ae0e7d70593cd3621dc8660583adb056a9904de2e97c9f89e0315a6250eca
  support: supports
  summary: NCBI Gene assigns ATG22 (YCL038C, SGD S000000543) to S. cerevisiae S288C,
    taxon 559292. It lists transcript NM_001178683.1 and protein NP_009892.1. Its
    Swiss-Prot cross-reference is P25568.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-atg22-protein
  kind: authority
  reference: UniProtKB:P25568
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/17,
    #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/3'
  snapshot_sha256: 12396119ec84d85b3ad45f386c7e9b53b51030f3297b3673a8519b457d7966e5
  support: supports
  summary: The S288C ATG22 entry links YCL038C to GeneID 850319, SGD S000000543 and
    RefSeq NP_009892.1 on NM_001178683.1. The reviewed protein has 528 residues.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-atg22-membrane
  kind: authority
  reference: UniProtKB:P25568
  locator: '#/comments/1/subcellularLocations/0, #/uniProtKBCrossReferences/32 / #/comments/0/texts/0,
    #/uniProtKBCrossReferences/33, #/uniProtKBCrossReferences/34'
  snapshot_sha256: 12396119ec84d85b3ad45f386c7e9b53b51030f3297b3673a8519b457d7966e5
  support: supports
  summary: P25568 is assigned to the vacuolar membrane with experimental support from
    PMID 17021250. The fungal vacuole membrane term GO:0000329 has direct assay evidence
    from SGD. The reviewed entry assigns Atg22 a role in leucine release after autophagy.
    The broad transporter activity annotation uses phylogenetic inference. The vacuolar
    amino acid export annotation uses mutant phenotype evidence.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-atg22-atlas
  kind: database
  reference: PMID:24150937
  locator: Sheet1, row 5260, A, B, F, K, P, U, V and AA. Compare row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: For YCL038C (ATG22), the control, Pup2-DAmP and MA3 entries are below threshold.
    DTT, peroxide and starvation each have a cytosol call for the C-terminal GFP reporter.
    These calls do not resolve a membrane or identify the active protein pool.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-atg22-localization
  kind: primary_source
  reference: PMID:17021250
  locator: Figure 3B–C and Results on fractionation and localization. Strains ZFY36
    and ZFY16.
  snapshot_sha256: a415ad80f78397a5261f39d1426576414c1b53e5eee1feb55e2c8844e3e8f2c6
  support: supports
  summary: C-terminally tagged Atg22-3xHA sedimented with membranes and was solubilized
    by detergent. The separate chromosomal C-terminal Atg22-GFP fusion under its own
    promoter overlapped FM 4-64 primarily at the vacuolar membrane.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-atg22-amount
  kind: primary_source
  reference: PMID:17021250
  locator: Fig. 5A–C, numerical table in B and legend. Strain order SEY6210, ZFY6,
    ZFY20 and ZFY22.
  snapshot_sha256: a415ad80f78397a5261f39d1426576414c1b53e5eee1feb55e2c8844e3e8f2c6
  support: supports
  summary: For wild type, atg22Δ, avt3Δ avt4Δ and the triple mutant, vacuolar leucine
    values were 15.58, 18.27, 19.05 and 20.07 nmol per 10⁸ cells. The authors normalized
    to the highest arginine value across three experiments. The assay measures a pool
    size.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-atg22-limit
  kind: primary_source
  reference: PMID:17021250
  locator: Discussion, paragraph beginning with the biochemical analysis of Atg22.
  snapshot_sha256: a415ad80f78397a5261f39d1426576414c1b53e5eee1feb55e2c8844e3e8f2c6
  support: supports
  summary: The authors report that they could not measure amino acid efflux from radiolabeled
    vacuoles. Their proposed role for Atg22 in leucine release rests on accumulation
    and phenotypes. The near-constant valine values in Fig. 5B do not establish an
    Atg22 assignment for valine.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-atg22-phenotype
  kind: primary_source
  reference: PMID:17021250
  locator: Results and Fig. 7A–D, comparison of starvation for leucine or lysine.
  snapshot_sha256: a415ad80f78397a5261f39d1426576414c1b53e5eee1feb55e2c8844e3e8f2c6
  support: supports
  summary: Ape1 and Prc1 synthesis was delayed in the avt3Δ avt4Δ strain and barely
    detectable in the additional atg22Δ mutant under leucine deprivation. The lysine
    comparison was different. This downstream readout supports a recycling role without
    measuring the release step.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-yhm2-gene
  kind: authority
  reference: Entrez:855282
  locator: Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag,
    Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version.
  snapshot_sha256: a1936e868d90c0085bf210dc309e4bf7568262e4c1b319af7fbb23e26adcef44
  support: supports
  summary: NCBI Gene assigns YHM2 (YMR241W, SGD S000004854) to S. cerevisiae S288C,
    taxon 559292. It lists transcript NM_001182748.1 and protein NP_013968.1. Its
    Swiss-Prot cross-reference is Q04013.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-yhm2-protein
  kind: authority
  reference: UniProtKB:Q04013
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/17,
    #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/3'
  snapshot_sha256: c7bebe3c9a5d22be200f1016f6a92475641b2b5724a0040a0b4a7410e436417e
  support: supports
  summary: The S288C YHM2 entry links YMR241W to GeneID 855282, SGD S000004854 and
    RefSeq NP_013968.1 on NM_001182748.1. The reviewed protein has 314 residues.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-yhm2-membrane
  kind: authority
  reference: UniProtKB:Q04013
  locator: '#/comments/3/subcellularLocations/0, #/uniProtKBCrossReferences/32, #/uniProtKBCrossReferences/34
    / #/comments/0/texts/0, #/uniProtKBCrossReferences/35'
  snapshot_sha256: c7bebe3c9a5d22be200f1016f6a92475641b2b5724a0040a0b4a7410e436417e
  support: supports
  summary: The multipass inner membrane assignment for Yhm2 includes experimental
    evidence. GO:0005743 is the inner membrane. GO:0005739 identifies the organelle.
    The reviewed function and the SGD assignment of GO:0180056 identify a citrate
    and 2-oxoglutarate antiporter. The annotation does not assign branched-chain amino
    acid transport.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-yhm2-atlas
  kind: database
  reference: PMID:24150937
  locator: Sheet1, row 424, A, B, F, K, P, U, V and AA. Compare row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: The atlas identifies YMR241W as YHM2. All six columns, including control,
    score Yhm2-GFP in mitochondria. This assay cannot resolve the inner membrane or
    substrate access.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-yhm2-citrate
  kind: primary_source
  reference: PMID:20371607
  locator: Results and Fig. 2A, labeled citrate and oxoglutarate uptake into reconstituted
    proteoliposomes.
  snapshot_sha256: fb7ab614695687f986928510e7ce78c4532022ae30db634bf93669b0b93ca018
  support: supports
  summary: Reconstituted Yhm2 supported exchange of citrate and oxoglutarate, with
    negligible uptake in the absence of internal substrate. The experiment concerns
    those organic acids. It does not establish a coupling partner for the later amino
    acid signal.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-atlas-score
  kind: primary_source
  reference: DOI:10.1083/jcb.201301120
  locator: Image analysis, p. 847, and Detection of autofluorescence, p. 848.
  snapshot_sha256: 8474d94c7a20cbd3a05ebaaa753dd867c61c2d24bf764e9a37e2438155876f3c
  support: supports
  summary: The authors manually classified localization. They used a condition-specific
    threshold based on the untagged mean plus 2.58 standard deviations and describe
    exceptions for localized signals other than cytosolic or ambiguous calls.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-permease-equation
  kind: database
  reference: BiGG:LEUt2r
  locator: '#/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction
    / #/bigg_id, #/old_identifiers, #/metabolites'
  snapshot_sha256: 8f2efdbe0fd55d5dc09d9885c1266c997bf9c6db193363443cea9bc3e66e02f9
  support: supports
  summary: LEUt2r balances one extracellular L-leucine and one extracellular proton
    against one of each in the cytosol. Its model list includes iMM904 for S288C.
    LEUt6 is a historical name for LEUt2r. The current LEUt2r record uses e and c.
    The separate current LEUt6 reaction uses c and v. Joining by the historical name
    would mix the cell surface and vacuole.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-bap2-loss
  kind: primary_source
  reference: PMID:7495881
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, opening screen and
    uptake assay design. / Europe PMC MED, #/resultList/result/0/abstractText, comparison
    after BAP2 deletion.'
  snapshot_sha256: 95f939472f952d35cf90e3ca6fe03035b19711e0d2885f13f11fc8a4f7d2519b
  support: supports
  summary: The screen used an isoleucine-dependent ilv1 cha1 strain. Subsequent uptake
    comparisons used a background lacking the general amino acid permease. The authors
    describe a chromosome II open reading frame of 609 codons. Deleting BAP2 decreased
    uptake of leucine, isoleucine and valine by 25–50% across the three substrates.
    The abstract does not separate the three percentages. Uptake of eight other amino
    acids was unchanged or slightly higher.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-bap2-copy
  kind: primary_source
  reference: PMID:7495881
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, last two sentences
    on gene dosage and the altered C terminus.'
  snapshot_sha256: 95f939472f952d35cf90e3ca6fe03035b19711e0d2885f13f11fc8a4f7d2519b
  support: supports
  summary: An extra intact copy increased leucine uptake by 50% and increased valine
    and isoleucine uptake by smaller amounts. The larger response involved replacement
    of the last 29 codons of the plasmid copy. It is a distinct construct and cannot
    set the rate for the reference protein.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-bap2-reporter
  kind: primary_source
  reference: PMID:8606179
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, BAP2 reporter and
    leucine response.'
  snapshot_sha256: f58f21a9d5f41070213f7b4fb1a53a7d93d496b357a0b1de2c99177667f4b4ed
  support: supports
  summary: In ammonium medium, 0.2 mM leucine increased the BAP2-lacZ reporter signal
    about twentyfold. At 10 µM the reported increase was fivefold. The authors saw
    no induction with proline as nitrogen source. The proposed Gcn4 and Leu3 sites
    were dispensable for this reporter response.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-bap2-residual
  kind: primary_source
  reference: PMID:8606179
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, last three sentences
    on uptake and the double mutant.'
  snapshot_sha256: f58f21a9d5f41070213f7b4fb1a53a7d93d496b357a0b1de2c99177667f4b4ed
  support: supports
  summary: The increase in branched-chain amino acid uptake after leucine exposure
    persisted in a strain lacking both GAP1 and BAP2. The paper infers an additional
    inducible uptake route. This comparison does not specify its protein or resolve
    rates for individual substrates.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-bap2-competition
  kind: primary_source
  reference: PMID:24699373
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, Bap2 uptake inhibition
    ranking.'
  snapshot_sha256: ed079433d54b2cb57c1ac708669c74157f7689c9d3a2dd2599db370410bada98
  support: supports
  summary: Valine inhibited Bap2-mediated leucine import less strongly than methionine
    and tyrosine but more strongly than tryptophan. The substrate monitored was leucine.
    An inhibition ranking cannot establish a valine transport rate.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-bap2-affinity
  kind: primary_source
  reference: PMID:9153753
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, disruption, kinetic
    analysis and S1 assignment.'
  snapshot_sha256: 779ee5cbbd2d18a1f064bae987bf2942de46ff8ae302a2018431b7eefbda6302
  support: supports
  summary: Comparison of leucine uptake kinetics in BAP2-disrupted cells and the parental
    strain identified Bap2 as the high-affinity component S1. The low-affinity component
    is distinct.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-transport-go
  kind: database
  reference: GO:0015190
  locator: '#/terms/GO:0015190/fields'
  snapshot_sha256: e28a8579957a2488c4f404c7eaa78a137ae71154cdf6cfb2221698d50d91ba8c
  support: supports
  summary: The GO definition specifies movement of L-leucine across a membrane. This
    term leaves both the mechanism and the identity of any exchanged solute open.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-carrier-host
  kind: database
  reference: NCBITaxon:8355
  locator: '#/terms/NCBITaxon:8355/fields'
  snapshot_sha256: b4982ed6e71f59a0d01854b8cdac86c2e0755a4eed96ffeaf11edac221702f68
  support: supports
  summary: Taxon 8355 identifies Xenopus laevis, the African clawed frog. The oocyte
    host is distinct from the organism that supplies the yeast transporter gene.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-carrier-prep
  kind: primary_source
  reference: PMID:41683871
  locator: Table 1, Yhm2. Results, uptake of labeled amino acids. Fig. 3 legend.
  snapshot_sha256: 788403f75e69ebccb665153e57481211fdf6d676c0e45f208bf5bed11d3e36f5
  support: supports
  summary: The yeast Yhm2 construct corresponds to YMR241W. The experiment compared
    Xenopus laevis oocytes expressing individual carriers with GFP controls. The LC-MS
    signal from the labeled Pichia extract was normalized to the mean of GFP controls.
    Each of four replicates used three to six oocytes.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-carrier-result
  kind: primary_source
  reference: PMID:41683871
  locator: Results on the ¹³C-labeled extract, Fig. 3, Yhm2 boxplots, and Fig. 4B,
    Yhm2 column.
  snapshot_sha256: 788403f75e69ebccb665153e57481211fdf6d676c0e45f208bf5bed11d3e36f5
  support: supports
  summary: The authors report a 6.29-fold signal for leucine and 6.67-fold for isoleucine
    in the Yhm2 comparison. Fig. 3 marks the leucine row with one star. Fig. 4B also
    indicates a difference. The two isomers are reported separately, but the paper
    gives no chromatogram demonstrating their separation.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-carrier-limit
  kind: primary_source
  reference: PMID:41683871
  locator: Fig. 3 caption, LC-MS analysis and Discussion of oocyte uptake.
  snapshot_sha256: 788403f75e69ebccb665153e57481211fdf6d676c0e45f208bf5bed11d3e36f5
  support: supports
  summary: The plotted response measures accumulation in oocytes exposed to a mixture.
    The caption names both a Welch test and ANOVA. This comparison does not demonstrate
    transport by isolated protein, identify a counter-substrate or establish the direction
    in the native yeast organelle.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-crc1-text
  kind: primary_source
  reference: PMID:41683871
  locator: Results on Crc1 and the labeled extract. Fig. 3, Crc1 leucine row. Compare
    the citation of Supplementary Fig. S1B.
  snapshot_sha256: 788403f75e69ebccb665153e57481211fdf6d676c0e45f208bf5bed11d3e36f5
  support: supports
  summary: The prose describes leucine in Crc1 oocytes with no uptake in controls,
    but the normalized Crc1 leucine box lies below one relative to GFP. This inconsistency
    prevents assigning Crc1 as an additional leucine transporter here.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-crc1-supplement
  kind: primary_source
  reference: DOI:10.3390/ijms27031450
  locator: ijms-4113875-supplementary.pdf, p. 1, Fig. S1A–B and caption.
  snapshot_sha256: f17c6508f00be8118852f626990b2c5b70b8281a62fd60d34e52c2fe1541f401
  support: supports
  summary: Panel A shows aspartate with Ctp1 or Yhm2 and GFP. Panel B shows glutamate,
    glutathione and threonine with Pet9 and GFP. Neither panel contains a Crc1 or
    leucine result. The supplementary citation cannot verify the Crc1 comparison.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-aldehyde-transfer
  kind: database
  reference: BiGG:3MBALDtm
  locator: '#/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction'
  snapshot_sha256: 1c63ea50495cc7faadc263526e306062e82f0b9263118c5b9738c6c73fea0ada
  support: supports
  summary: 3MBALDtm has a cytosolic reactant and a mitochondrial product. Each side
    contains one 3-methylbutanal. The model list includes S. cerevisiae S288C.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-alcohol-transfer
  kind: database
  reference: BiGG:IAMOHtm
  locator: '#/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction'
  snapshot_sha256: c0521a3d17284dce2f86d70f1476f86e9c9d957f7cd7bf8dbe585286da202d7b
  support: supports
  summary: IAMOHtm has one cytosolic isoamyl alcohol on the left and one mitochondrial
    molecule on the right. Return to the cytosol uses the reverse direction.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-storage-balance
  kind: database
  reference: BiGG:LEUt6
  locator: '#/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction'
  snapshot_sha256: 1842576210a0a1d767294612534295dd137354b643a389ffd93f5eaf8e7d51ea
  support: supports
  summary: LEUt6 exchanges cytosolic L-leucine for a proton from the vacuole. The
    current identifier and the cytosolic and vacuolar compartments identify this reaction
    separately from the historical name of LEUt2r.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-release-balance
  kind: database
  reference: BiGG:LEUt7
  locator: '#/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction'
  snapshot_sha256: 70b1f5f416a56eeb62dd464dc0ddecb34d030146a682aea9b99e777d76f10487
  support: supports
  summary: LEUt7 puts one leucine and one proton in the vacuole on the left and one
    of each in cytosol on the right. The model list includes iMM904.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-avt1-background
  kind: primary_source
  reference: DOI:10.1080/09168451.2014.998621
  locator: Table of strains and Fig. 2. Indexed lines 288–299, 352–366 and 535–543.
  snapshot_sha256: 4e3f6f0e9edb0f9b0e52ab02017535179da39d93f4b86f26a054e506f3e56dec
  support: supports
  summary: The uptake comparisons used STY3828 lacking AVT3 and AVT4 and STY4109 additionally
    lacking AVT1. Both derive from STY3807 in the X2180-1B background. The Fig. 2
    caption reports means and SD from three independent experiments.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-avt1-location
  kind: primary_source
  reference: DOI:10.1080/09168451.2014.998621
  locator: Fig. 1C and localization paragraph, pp. 783–784. Indexed lines 389–394
    continued at 328–329.
  snapshot_sha256: 4e3f6f0e9edb0f9b0e52ab02017535179da39d93f4b86f26a054e506f3e56dec
  support: supports
  summary: In cells lacking AVT1, AVT3 and AVT4, a GFP fusion to the amino terminus
    of Avt1 under the ADH promoter overlapped FM4-64 at the vacuolar membrane. This
    fusion and the proteins assayed in vesicles are separate comparisons.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-avt1-pools
  kind: primary_source
  reference: DOI:10.1080/09168451.2014.998621
  locator: Fig. 7A, indexed lines 668–679 and 817–822.
  snapshot_sha256: 4e3f6f0e9edb0f9b0e52ab02017535179da39d93f4b86f26a054e506f3e56dec
  support: supports
  summary: In YPD, the vacuolar amounts of both leucine and valine rose in the avt3Δ
    avt4Δ double mutant and fell on additional loss of AVT1. The comparison joins
    the effects of two exporters and does not measure unidirectional rates.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-avt1-dosage
  kind: primary_source
  reference: DOI:10.1080/09168451.2014.998621
  locator: Fig. 7B, indexed lines 688–697 and 817–822.
  snapshot_sha256: 4e3f6f0e9edb0f9b0e52ab02017535179da39d93f4b86f26a054e506f3e56dec
  support: supports
  summary: In SD plus Cas, additional AVT1 expression increased both vacuolar leucine
    and valine in wild type and in the avt3Δ avt4Δ background compared with their
    respective vector controls.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-avt1-import
  kind: primary_source
  reference: PMID:11274162
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, Avt1 substrate list
    and transport dependencies.'
  snapshot_sha256: dfdef28b46ae0368d7eec4509018486f849052adbebbb9f984ca5d26a5703d3b
  support: supports
  summary: The authors include leucine among the large neutral amino acids requiring
    Avt1 for vacuolar uptake. The abstract does not name valine in that list. They
    report ATP dependence and sensitivity to nigericin for Avt1 transport.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-avt1-competition
  kind: primary_source
  reference: DOI:10.1080/09168451.2014.998621
  locator: Fig. 6 and Results on inhibition, indexed lines 601–605, 632–644 and 732–737.
  snapshot_sha256: 4e3f6f0e9edb0f9b0e52ab02017535179da39d93f4b86f26a054e506f3e56dec
  support: supports
  summary: Leucine and valine each moderately inhibited isoleucine uptake. Neither
    inhibitor was the transported tracer. The inhibition constant reported for histidine
    cannot be assigned to either branched-chain amino acid.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-avt1-exchange
  kind: primary_source
  reference: PMID:25747199
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, exporter mutant, ATP
    dependence and acidification.'
  snapshot_sha256: 77be480067f112cdfa0fe7952e74743de8f6e4d4a0362ae7cb6412ea77b8e7c7
  support: supports
  summary: Adding an AVT1 deletion to an exporter mutant abolished ATP-dependent vesicle
    uptake of isoleucine and histidine. These two substrates also reduced acidification
    in an Avt1-dependent comparison. The authors infer proton exchange for vacuolar
    uptake.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-avt1-gradient
  kind: primary_source
  reference: DOI:10.1080/09168451.2014.998621
  locator: Fig. 5 and Results on quinacrine, indexed lines 589–599 and 627–631.
  snapshot_sha256: 4e3f6f0e9edb0f9b0e52ab02017535179da39d93f4b86f26a054e506f3e56dec
  support: supports
  summary: Isoleucine relieved ATP-dependent quinacrine quenching more strongly in
    vesicles with additional Avt1 than in the vector comparison. This supports proton
    exchange with isoleucine. It supplies no proton count for leucine.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-avt34-scope
  kind: primary_source
  reference: PMID:11274162
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, efflux assignments
    for Avt3, Avt4 and Avt6.'
  snapshot_sha256: dfdef28b46ae0368d7eec4509018486f849052adbebbb9f984ca5d26a5703d3b
  support: supports
  summary: The authors associate Avt3 and Avt4 with release of tyrosine and other
    large neutral amino acids. The abstract names leucine in the Avt1 uptake list.
    It assigns aspartate and glutamate efflux to Avt6.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-avt34-background
  kind: primary_source
  reference: DOI:10.1080/09168451.2014.910095
  locator: Materials and methods, Table 1 and Fig. 2 legend. Indexed lines 74–76,
    83, 101–105 and 267.
  snapshot_sha256: 04dc138562f1fbc574895bd84c9c6663275e0a1475b30bce1d5cbb3c872dc27e
  support: supports
  summary: The double mutant STY3828 lacks AVT3 and AVT4 and derives from X2180-1B
    via STY3807. The study compared empty vector with separate plasmids expressing
    N-terminal GFP fusions to Avt3 or Avt4 from the GPD promoter.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-avt34-localization
  kind: primary_source
  reference: DOI:10.1080/09168451.2014.910095
  locator: Fig. 1A–B and accompanying Results on the vacuolar fraction. Indexed lines
    147–151.
  snapshot_sha256: 04dc138562f1fbc574895bd84c9c6663275e0a1475b30bce1d5cbb3c872dc27e
  support: supports
  summary: The authors localized both GFP fusions to the vacuolar membrane. Each reduced
    neutral amino acid levels in the double mutant. The paper gives no blot image
    for the estimates of overproduction relative to the native promoters.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-avt34-release
  kind: primary_source
  reference: DOI:10.1080/09168451.2014.910095
  locator: Fig. 2, Val, and Results on net efflux. Indexed lines 152–155 and 267.
  snapshot_sha256: 04dc138562f1fbc574895bd84c9c6663275e0a1475b30bce1d5cbb3c872dc27e
  support: supports
  summary: Retained valine label increased with ATP in preloaded double-mutant vesicles
    carrying the vector. It fell rapidly with ATP in separate GFP-Avt3 and GFP-Avt4
    preparations. The rapid fall was absent without ATP. The three comparisons used
    circles, triangles and squares, respectively, with means and SD from three experiments.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-avt34-limits
  kind: primary_source
  reference: DOI:10.1080/09168451.2014.910095
  locator: Figs. 2 and 3, Results on efflux. Indexed lines 152–156 and 267.
  snapshot_sha256: 04dc138562f1fbc574895bd84c9c6663275e0a1475b30bce1d5cbb3c872dc27e
  support: supports
  summary: The release assay covered alanine, valine and proline. It did not test
    leucine. The protonophore and V-ATPase inhibitor comparison in Fig. 3 used alanine.
    The authors propose symport but do not measure a proton ratio for leucine.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-vacuole-fraction
  kind: primary_source
  reference: PMID:22972345
  locator: Table 1 and footnotes, p. 120372-2, BY4741. See text on p. 120372-1.
  snapshot_sha256: 7b47c4bf4fd6ef2a7dc01d1ccb45b10de39fa680096c1f5eee5853e95062dbf7
  support: supports
  summary: The vacuolar fraction contained 55.8% of whole-cell leucine. The estimated
    concentrations were 3.03 mM in the vacuole and 0.46 mM in cytosol. The calculation
    assumes that vacuoles occupy about a quarter of the cell volume.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-vma-pool
  kind: primary_source
  reference: PMID:22972345
  locator: Table 2, Leu row, p. 120372-2. The BY4741 comparison reuses Table 1 data.
  snapshot_sha256: 7b47c4bf4fd6ef2a7dc01d1ccb45b10de39fa680096c1f5eee5853e95062dbf7
  support: supports
  summary: Vacuolar leucine amounts in wild type and the vma1Δ strain were 11.0 ±
    1.0 and 19.6 ± 0.2 nmol per 5 × 10⁸ cells, respectively. These are means and SD
    of three experiments. Loss of V-ATPase activity changes several pools and cannot
    identify one transporter.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-vesicles
  kind: primary_source
  reference: PMID:22972345
  locator: Fig. 1 panels and legend, p. 120372-3, compared with Tables 1 and 2.
  snapshot_sha256: 7b47c4bf4fd6ef2a7dc01d1ccb45b10de39fa680096c1f5eee5853e95062dbf7
  support: supports
  summary: Figure 1 follows preloaded alanine, valine, proline and isoleucine. The
    paper gives leucine pool sizes but does not include a leucine release curve in
    this experiment.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-pdc1-crystal-source
  kind: primary_source
  reference: PMID:19246454
  locator: Results, Overall Structures, Table 1, acknowledgments and coordinate deposit
    statement.
  snapshot_sha256: 06182d62588fcfae1d3c878b066c8b5772e5758b7152e157834af161e89f1586
  support: supports
  summary: The D28A and E477Q Pdc1 models each have one thiamine diphosphate and one
    Mg²⁺ per modeled subunit. The authors discuss possible damage to the E477Q thiazolium
    ring. The crystal models do not measure cofactor occupancy in wild-type cells.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-adh4-metal-assay
  kind: primary_source
  reference: PMID:3282541
  locator: resultList.result[0].abstractText, first two sentences and final sentence.
  snapshot_sha256: f343184bdada32aef4b019227f62210134871b15694c4c6e10d3b61c093746e2
  support: supports
  summary: The authors purified Adh4 after multicopy ADH4 expression in S. cerevisiae.
    Zinc activated the enzyme. Ferrous ions did not activate it in that experiment.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-adh4-iron-proposal
  kind: primary_source
  reference: PMID:17139254
  locator: Discussion, p. 5733, left column, paragraph discussing Adh4 and iron.
  snapshot_sha256: ae512eab8a40af958b3340f4c53851334dec17f1df263deab6634db08a856355
  support: supports
  summary: The authors distinguish the earlier purified zinc-containing enzyme from
    a proposed alternative in cells grown with limited zinc. They describe iron binding
    in the latter condition as one of several explanations for ADH4 induction.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-atlas-construct
  kind: primary_source
  reference: DOI:10.1093/nar/gkt933
  locator: Advance access p. 1, Introduction, right column, GFP library paragraph.
  snapshot_sha256: cd7208baef193038737d86f83a5c589d8fdda3ca52aceeccb7fb0471a4eb86ca
  support: supports
  summary: The atlas used a yeast collection expressing proteins under their natural
    promoters with GFP at the C terminus.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-model-version
  kind: database
  reference: https://bigg.ucsd.edu/api/v2/database_version
  locator: BiGG Models version response, bigg_models_version, api_version and last_updated.
  snapshot_sha256: 8c4e51728ae57c9727c2a00040f313d5e4a0d85948886cf7970e4ae03f7fff63
  support: supports
  summary: The database reports version 1.6.0, API v2, last updated 2019-10-31. The
    signed metabolite entries in five universal reactions agree with iMM904 for S288C.
    The individual model bounds determine which directions are available.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-sekito-abstract
  kind: primary_source
  reference: PMID:25036121
  locator: Europe PMC MED, resultList.result[0].abstractText, final two sentences.
  snapshot_sha256: 677922da5118459501c1d126cc334376222339fcb08cfe4e67023f943f9c73c6
  support: supports
  summary: The abstract distinguishes effects on basic amino acid pools from vesicle
    release of neutral amino acids dependent on Avt3 or Avt4. The substrate list and
    construct details come from the indexed text of the same study.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-image-2006-5
  kind: database
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/5d3c/1679675/730b54c90e7c/zmk0120678730005.jpg
  locator: Yang et al., PMC1679675, Fig. 5B. Leu, Val and Arg rows across the four
    strain columns.
  snapshot_sha256: 7c5de7cbc5563db577def39813b7741ebca5c79fc67aab27a3a5cafcad121648
  support: supports
  summary: The table shows larger vacuolar leucine amounts across the four genotypes,
    with a much smaller change in valine. Values in the Arg row are identical after
    normalization. The graph cannot use these amounts as individual efflux rates.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-image-2017-4
  kind: database
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/efb4/5311416/354d8d683201/zam9991176920004.jpg
  locator: Crépin et al., PMC5311416, Fig. 4A and C. Compare Fig. 5 and the growth-stage
    legend.
  snapshot_sha256: 4a05eafa05846d8f056d31051b32836a233b6afc5029dab7acb7a17eb3712b2d
  support: supports
  summary: The fraction of labeled amino acid in protein depends on both amino acid
    identity and growth stage. This denominator differs from consumed substrate in
    the fate diagrams.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-image-2017-5a
  kind: database
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/efb4/5311416/ad4d43604064/zam999117692005a.jpg
  locator: Crépin et al., PMC5311416, Fig. 5A–C, orange NT marks and labeled valine
    diagram.
  snapshot_sha256: 812626ddf23c7fae13b48afd4b6516049d96e927bf86be9fdcd096e504f80782
  support: supports
  summary: Valine label appears in protein valine, protein leucine, isobutanol and
    isoamyl alcohol. Panel B gives 3% for isobutanol enrichment and panel C assigns
    15.5% of consumed valine to isobutanol.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-image-2017-5b
  kind: database
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/efb4/5311416/624310ba4676/zam999117692005b.jpg
  locator: Crépin et al., PMC5311416, Fig. 5D–F, orange NT marks and leucine diagram.
  snapshot_sha256: 0fc50893a1bffc89cd48756002e458ab8c5fc37b120620e6b2a7c6cdbc07294c
  support: supports
  summary: The labeled leucine experiment occupies the second part of the figure.
    At the end of growth 19% of protein leucine was labeled. The authors assign 77.3%
    of consumed leucine to protein and 21.5% to isoamyl alcohol. The labeled fraction
    of the alcohol is 2%.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-image-2026-3
  kind: database
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4bcb/12897880/06c44e635384/ijms-27-01450-g003.jpg
  locator: PMC12897880, Fig. 3, Yhm2 boxplots and significance marks.
  snapshot_sha256: 0d5df402da1634be2495fa9f4b9e18c998e7270d6d8d886c216f9730b0d918b3
  support: supports
  summary: The leucine row has one star and the valine row has two. The caption concerns
    normalized uptake in oocytes and does not identify exchange substrates or a transport
    direction in yeast.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-image-2026-4b
  kind: database
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4bcb/12897880/b99107d8ff50/ijms-27-01450-g004b.jpg
  locator: PMC12897880, Fig. 4B, Yhm2 column and legend.
  snapshot_sha256: 86aba56ac623722c08c977f75d87228b1a2e36d71406799e81d0499e21b4451b
  support: supports
  summary: The heatmap also marks the two Yhm2 comparisons. The valine cell appears
    salmon, so the two figures should not be combined into a single precise significance
    threshold.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-yim1-equation
  kind: database
  reference: DOI:10.1016/j.jbiosc.2020.09.004
  locator: BRENDA 763285, Substrates and Products, 3-methylbutanal entries for EC
    1.1.1.1 and EC 1.1.1.265.
  snapshot_sha256: a0f09127ffea720ea987f8c12ec8ae3fbbb58fb1b8e01d50ba063d612016c03d
  support: supports
  summary: Both sets of annotations pair 3-methylbutanal, NADPH and a proton with
    3-methylbutanol and NADP⁺. Their reversibility flags disagree. Only the reductive
    direction has support here. Rhea supplies the ionic forms and coefficients.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-yim1-donor
  kind: database
  reference: DOI:10.1016/j.jbiosc.2020.09.004
  locator: BRENDA 763285, Specific Activity, EC 1.1.1.1, 0.74 row. Compare KM Value
    for acetaldehyde and Substrates and Products, EC 1.1.1.265, additional information
    on MBA and BZA.
  snapshot_sha256: a0f09127ffea720ea987f8c12ec8ae3fbbb58fb1b8e01d50ba063d612016c03d
  support: supports
  summary: The curated summary assigns 0.74 U/mg to reduction of 3-methylbutanal with
    NADPH. The EC 1.1.1.265 comment spells out the donor split across substrates.
    The separate 0.74 mM entry is the Michaelis constant for acetaldehyde.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-yim1-abstract
  kind: primary_source
  reference: PMID:32967812
  locator: Europe PMC MED, resultList.result[0].abstractText, sentences 3 and 4.
  snapshot_sha256: 91c59de68094d74fb778b1fb72b7e2547ec9449de0c89a8e6506220730993bd2
  support: supports
  summary: The authors identify S. cerevisiae YMR152W as an aldehyde reductase and
    include 3-methylbutanal among its substrates. The abstract gives NADH or NADPH
    for the panel. It assigns the 190.86 U/mg NADH result to acetaldehyde.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-yim1-gene
  kind: authority
  reference: Entrez:855183
  locator: Entrezgene, Gene-track_geneid, Org-ref_db, Gene-ref_locus, Gene-ref_locus-tag
    and Gene-ref_db. Compare Gene-commentary products and Swiss-Prot cross-reference.
  snapshot_sha256: 2f258ec06f0b7bff3b6d6452eb642a59f49363c4d6aa4517e4428ad9f453069c
  support: supports
  summary: Gene 855183 identifies YIM1 as YMR152W in S288C, taxon 559292. The SGD
    identifier is S000004760. RefSeq lists NM_001182654.1 and NP_013872.1. The protein
    cross-reference is P28625.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-yim1-protein
  kind: authority
  reference: UniProtKB:P28625
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/6,
    #/uniProtKBCrossReferences/18, #/uniProtKBCrossReferences/21'
  snapshot_sha256: acad52659e7905c5c06cc94f54b64fe518c618f0ff90a535e757cec388ab0e80
  support: supports
  summary: The reviewed S288C entry for YIM1 names YMR152W and links GeneID 855183,
    SGD S000004760 and RefSeq NP_013872.1 on NM_001182654.1. The reference sequence
    contains 365 residues.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-yim1-location
  kind: authority
  reference: UniProtKB:P28625
  locator: '#/comments/0/subcellularLocations/0, #/uniProtKBCrossReferences/37'
  snapshot_sha256: acad52659e7905c5c06cc94f54b64fe518c618f0ff90a535e757cec388ab0e80
  support: supports
  summary: The location comment includes lipid droplets. SGD assigns GO:0005811 by
    direct assay. The entry lists several locations and does not identify where aldehyde
    reduction occurs.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-yim1-proteome
  kind: primary_source
  reference: PMID:21820081
  locator: Grillitsch et al., Table 6 (t0030), YIM1, YMR152W row. Compare D and O
    columns and the caption.
  snapshot_sha256: aa587f5a932c80571a5c84a3ab7e1b9cc2d92f9e63ec3188db0e1087ed9604d1
  support: supports
  summary: The lipid particle proteome lists four identifying fragments for Yim1 in
    the oleate column. The glucose entry is blank. The LP/C/M field gives earlier
    SGD locations. The two growth conditions do not measure reductase activity.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-yim1-profile
  kind: primary_source
  reference: PMID:24868093
  locator: Table 1 (tbl1), YMR152W row, column headings and note. Results accompanying
    Fig. 2A and reference 69.
  snapshot_sha256: 8afefa6277b941407d3cb6cb5a2f0d4842ca71b1fe401f20d2d47d6506acd54d
  support: supports
  summary: Yim1 is among 35 proteins that specifically copurified with yeast lipid
    droplets. A and G denote two earlier proteomes including Grillitsch et al. The
    microscopy column cites Natter et al. (2005). It does not report new imaging of
    Yim1.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-yim1-atlas
  kind: database
  reference: PMID:24150937
  locator: Sheet1, row 5273. Columns A, B, F, K, P, U, V and AA against the headers
    in row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: The YMR152W row names YIM1. The control, Pup2-DAmP and MA3 entries fall
    below threshold. DTT, peroxide and starvation each have a cytosol call. Column
    C describes prior knowledge and supplies no additional imaging result.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-yim1-function
  kind: authority
  reference: UniProtKB:P28625
  locator: '#/uniProtKBCrossReferences/39'
  snapshot_sha256: acad52659e7905c5c06cc94f54b64fe518c618f0ff90a535e757cec388ab0e80
  support: supports
  summary: The SGD direct assay annotation is for GO:0018455, a general NAD(P)⁺ alcohol
    dehydrogenase activity. The term alone cannot assign 3-methylbutanal or distinguish
    the reduced donors.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: leu-yim1-construct
  kind: database
  reference: DOI:10.1016/j.jbiosc.2020.09.004
  locator: BRENDA 763285, Cloned (Commentary), EC 1.1.1.1 and EC 1.1.1.265. Compare
    Organism rows for P28625.
  snapshot_sha256: a0f09127ffea720ea987f8c12ec8ae3fbbb58fb1b8e01d50ba063d612016c03d
  support: supports
  summary: The BRENDA entry identifies YIM1 and YMR152W, a BY4742 gene source and
    recombinant expression in INVSc1. The organism rows link P28625. A cross-reference
    alone cannot establish complete sequence identity with S288C.
  accessed_at: '2026-12-20T06:47:42.800012Z'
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
- evidence_id: local-adh4-map
  kind: primary_source
  reference: DOI:10.1038/s41467-017-00359-0
  locator: Supplementary Data 5, A2:Q2 and A17:Q17. Compare Supplementary Data 2,
    A679:E679 and S679, AF679, AS679, BF679, BS679, CF679, CS679 and DF679.
  snapshot_sha256: b31619df13a0b0b321f9f0e38b425e83f87534ad8ca1c7d454a356eb78f1d1f7
  support: supports
  summary: ADH4 at YGL256W had ratios of 6.2547 after sonication and 15.532 after
    carbonate. The latter mean uses two defined ratios. G17 and Q17 mark soluble and
    matrix. The soluble score is 0.9585. The whole-yeast to mitochondrial ratio is
    9.0745, so the assignment need not apply to all cellular Adh4.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh4-proximity
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1
  locator: Dataset EV1, Description A12:B20, Normalized signal sum A183:D183 and AC183:AN183,
    MR6 IMS - MR6 Su9 A294:G294 and MR6 Matrix - MR6 mock, column A.
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
  summary: For Adh4 (P10127, YGL256W, S000003225), the reported intermembrane space
    minus matrix log₂ difference is −4.9883. One intermembrane space value is missing.
    The available values alone yield −4.9740. All four mock signals are missing and
    there is no separate matrix versus mock result for Adh4.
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
- evidence_id: local-adh4-entry
  kind: database
  reference: UniProtKB:P10127
  locator: '#/genes/0, #/uniProtKBCrossReferences/19 and #/comments/7/subcellularLocations/0/location.'
  snapshot_sha256: e17b4a3281a77859f6716fb9072a8282ceffe3efb7ebbaf208589f1c18573cfd
  support: supports
  summary: P10127 is the ADH4 product at YGL256W, SGD S000003225. The location annotation
    SL-0173 gives the organelle. It does not distinguish matrix from other mitochondrial
    compartments.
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
- evidence_id: local-nadph-direction
  kind: database
  reference: GO:0052675
  locator: GO 2026-07-26 Semantic SQL, statements with subject GO:0052675, IAO:0000115
    and oio:hasDbXref RHEA:18525.
  snapshot_sha256: 018a7ef0a5bd1c0767abc3d71b413264a25be7579533daf5349f739cd9a122cd
  support: supports
  summary: The GO definition gives oxidation and an exact Rhea link. In reverse, the
    aldehyde, NADPH and a proton are consumed. The alcohol and NADP⁺ are formed. This
    equation cannot establish an NADH-dependent catalyst assignment.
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
  summary: Leucine carbon reaches isoamyl alcohol. Six proposed NADH-dependent reductions
    of 3-methylbutanal still lack individual forward measurements. Adh3 has a soluble
    matrix pool. The inner membrane assignment remains a prediction.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
  evidence_ids:
  - native
  - local-kinetics
  - local-ndi1-control
  - local-residual
  - local-adh3-map
  - local-probe-comparison
  - local-adh3-proximity
  - local-adh4-map
  - local-adh4-proximity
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
  - local-adh4-entry
  - local-adh3-orf
  - local-adh2-atlas
  - local-adh2-orf
  - local-nadph-direction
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
  summary: Bap2 contributes to cellular uptake and Avt1 to vacuolar uptake. The leucine
    tracer distinguishes recovery in protein from recovery in isoamyl alcohol. Cytosolic
    Bat2 can supply decarboxylation. Adh6, Adh7 and Gre2 have substrate-specific NADPH
    evidence. The Adh2 reporter was cytosolic in all six atlas conditions. The mitochondrial
    map classified both Adh3 and Adh4 as soluble. Checked the original latency controls,
    the alkali fractions, the ADH3 import comparisons and the solubility and proximity
    tables. Compared the protein assignments with the yeast locus records and reporter
    calls. Checked the reversed GO equation against all five NADPH reaction roles
    and its Rhea cross-reference.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
  evidence_ids:
  - native
  - local-kinetics
  - local-ndi1-control
  - local-residual
  - local-adh3-map
  - local-probe-comparison
  - local-adh3-proximity
  - local-adh4-map
  - local-adh4-proximity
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
  - local-adh4-entry
  - local-adh3-orf
  - local-adh2-atlas
  - local-adh2-orf
  - local-nadph-direction
  - local-solubility-repeats
  - local-med-2937632
  - local-med-10940011
  - local-med-2188098
  - local-med-2943982
  - local-med-3550419
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: Keep the isozyme finding open. Labeled alcohol and changes in total extract
    activity cannot establish the donor and compartment for individual reductases.
    Protein identity, metal binding and model compartment assignments supply separate
    constraints.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
  evidence_ids:
  - native
  - local-kinetics
  - local-ndi1-control
  - local-residual
  - local-adh3-map
  - local-probe-comparison
  - local-adh3-proximity
  - local-adh4-map
  - local-adh4-proximity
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
  - local-adh4-entry
  - local-adh3-orf
  - local-adh2-atlas
  - local-adh2-orf
  - local-nadph-direction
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
  - gomodel:YeastPathways_PWY3O-4112
  evidence_ids:
  - projection
findings:
- finding_id: isozyme-aldehyde-reduction
  issue_key: leucine-20261212-isozyme-aldehyde-reduction
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Forward NADH turnover and compartmental flux remain unresolved for the six
    assigned isozymes
  description: The six NADH assignments still lack individual forward evidence with
    3-methylbutanal. Alcohol production persisted in different deletion backgrounds.
    Each of the two five-gene backgrounds retains a member of the original panel and
    leaves other possible reductases. Neither label in isoamyl alcohol nor the aldehyde
    response of whole extracts specifies which enzyme used NADH. Adh3 import and matrix
    activity were measured with other substrates or readouts. The proteome map places
    mitochondrial Adh4 in the matrix. Its use in the modeled cytosolic reaction remains
    uncertain.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
  field_paths:
  - mechanistic_edges[id=edge-005]
  - mechanistic_edges[id=edge-036]
  - mechanistic_edges[id=edge-045]
  - mechanistic_edges[id=edge-054]
  - mechanistic_edges[id=edge-056]
  - mechanistic_edges[id=edge-061]
  - mechanistic_edges[id=edge-046]
  - mechanistic_edges[id=edge-049]
  - mechanistic_edges[id=edge-042]
  - mechanistic_edges[id=adh67-nadph-material-4]
  - mechanistic_edges[id=mitochondrial-aldehyde-input]
  - mechanistic_edges[id=mitochondrial-aldehyde-output]
  - mechanistic_edges[id=mitochondrial-aldehyde-to-adh3]
  - mechanistic_edges[id=mitochondrial-alcohol-input]
  - mechanistic_edges[id=mitochondrial-alcohol-output]
  - mechanistic_edges[id=adh3-to-alcohol-return]
  - mechanistic_edges[id=yhm2-leu-candidate]
  - mechanistic_edges[id=leu-uptake-to-bat2]
  - mechanistic_edges[id=leu-release-to-bat2]
  - mechanistic_edges[id=yim1-nadph-reduction]
  - mechanistic_edges[id=location-7f1495b92dc9]
  - mechanistic_edges[id=location-36703d5e93fc]
  - mechanistic_edges[id=location-b5d74d4cb0f4]
  - mechanistic_edges[id=location-c3e54c00840d]
  - mechanistic_edges[id=location-83d9f7cee755]
  - mechanistic_edges[id=adh67-nadph-material-1]
  - mechanistic_edges[id=adh67-nadph-material-2]
  - mechanistic_edges[id=adh67-nadph-material-3]
  - mechanistic_edges[id=adh67-nadph-material-5]
  - mechanistic_edges[id=adh3-gfp-mitochondria]
  - mechanistic_edges[id=adh2-gfp-cytosol]
  - mechanistic_edges[id=adh4-matrix-candidate]
  evidence_ids:
  - native
  - leucine-label
  - leucine-panel
  - extract-cofactors
  - predecessor
  - primary
  - nadh-figures
  - adh1-oxidation
  - gre2-extract-comparison
  - gre2-purified-wt
  - gre2-wt-specific-activity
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
  - gre2-substrates
  - carrier-comparison
  - leu-model-cytosolic-nadh
  - leu-model-matrix-nadh
  - leu-model-aldehyde-transfer
  - leu-model-alcohol-transfer
  - leu-model-nadph
  - leu-aldehyde-transfer
  - leu-alcohol-transfer
  - leu-tracer
  - leu-tracer-branch
  - leu-direct-recovery
  - leu-carrier-host
  - leu-carrier-result
  - leu-carrier-limit
  - leu-yhm2-citrate
  - leu-adh4-metals
  - leu-adh4-metal-assay
  - leu-adh4-iron-proposal
  - leu-adh1-sites
  - leu-yim1-abstract
  - leu-yim1-construct
  - leu-yim1-donor
  - leu-yim1-equation
  - leu-yim1-function
  - local-kinetics
  - local-ndi1-control
  - local-residual
  - local-adh3-map
  - local-adh3-proximity
  - local-matrix-retention
  - local-alkali
  - local-import
  - local-membrane-annotation
  - local-adh3-atlas
  - local-adh4-map
  - local-adh4-proximity
  - local-adh4-entry
  - local-nadph-direction
  - local-adh2-atlas
  - local-adh2-orf
  - local-adh3-orf
  normalization_reason: The alcohol persists in cells with one remaining member of
    the six-gene panel. The other possible reductases and mixed genotypes prevent
    attribution to the remaining panel member. The independent Gre2, Adh6 and Adh7
    results concern NADPH.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/leucine-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001018Z-leucine-degradation-yeast-causal-graph
    finding_id: isozyme-aldehyde-reduction
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-leucine-adh67-nadph-followup
    finding_id: isozyme-aldehyde-reduction
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-leucine-degradation-evidence-levels
    finding_id: isozyme-aldehyde-reduction
  - repository: CultureBotAI/PathwayMech
    review_id: 20261217T093311Z-leucine-yeast-isotope-evidence
    finding_id: isozyme-aldehyde-reduction
  - repository: CultureBotAI/PathwayMech
    review_id: 20261219T005553Z-yeast-leucine-bat-activity-and-zinc-response
    finding_id: isozyme-aldehyde-reduction
  - repository: CultureBotAI/PathwayMech
    review_id: 20261220T064742Z-yeast-leucine-transport-and-carbon-fate
    finding_id: isozyme-aldehyde-reduction
  disposition_reason: Keep the finding open. The model permits aldehyde entry and
    alcohol exit for Adh3. It assigns Adh4 to a cytosolic reaction despite the mitochondrial
    protein annotation. Neither transfer is established in cells. The Yhm2 experiment
    measured amino acid accumulation in oocytes. The Adh6, Adh7 and Gre2 assays used
    NADPH. The metal counts cannot identify a substrate or electron donor. Yim1 is
    a separate candidate. The abstract covers both donors and BRENDA assigns NADPH
    to 3-methylbutanal.
actions:
- action_id: resolve-aldehyde-reduction
  description: Retain the source-specific Gre2, Adh6 and Adh7 NADPH observations.
    Continue seeking direct forward 3-methylbutanal/NADH measurements on each unresolved
    yeast isozyme and independent physiological or compartment-specific flux evidence.
  finding_ids:
  - isozyme-aldehyde-reduction
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/leucine-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Distinguish whole-cell genetic support from direct enzyme assays.
  - Verify each assigned substrate, cofactor, construct and compartment.
  - Do not infer mitochondrial transport from chemical matching.
limitations:
- Hauser compared extracts of prototrophic IWD72 with the cross-derived gre2::KANMX4,
  leu2Δ0 segregant 71.1.2 after 5.5 h of isoamyl-alcohol exposure. The 44% residual
  is the measured total extract activity under that condition. Its enzymatic source
  was not identified.
- The purified WT comparator expresses a synthetic yeast gene in a bacterial host.
  The paper identifies the yeast species and does not give a particular yeast donor
  strain. The reviewed S288C accession identifies the reference protein separately.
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
- The Adh4 classification applies to the mitochondrial preparation. A high whole-cell
  to mitochondrial ratio and incomplete probe controls limit its interpretation. A
  cytosolic pool remains possible. Neither location by itself verifies an aldehyde
  transfer or a reductase assignment.
- The NADPH equation establishes the roles of the aldehyde, donor, proton, alcohol
  and oxidized cofactor. It cannot identify an NADH-dependent enzyme.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261220T064742Z-yeast-leucine-transport-and-carbon-fate
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The isotope experiment traces carbon to isoamyl alcohol. It cannot distinguish the
  six proposed NADH-dependent reductions of 3-methylbutanal. The NADPH measurements
  establish a different donor, and the Adh3 fractionation measures location.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
