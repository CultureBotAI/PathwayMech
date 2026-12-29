# Scientific successor review of fatty acid oxidation pathway

- Review: 20261220T103054Z-yeast-fatty-acid-import-and-diene-specificity
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-20T10:30:50.464578Z
- Finished UTC: 2026-12-20T10:30:54.468049Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The yeast graph distinguishes effects of Pex5 on cargo import, Dci1 on Eci1 targeting and loss of Pex3 on localization and abundance. The native enzyme for diene isomerization remains unidentified.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base a399e5a39d992ed1fd7f184045623c0b8d9232d8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_YEAST-FAO-PWY | data/pathways/fatty-acid-oxidation-pathway.yaml | maintained | fatty acid oxidation pathway |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-compartments-and-substrate-evidence-1220/kgx | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | 8448 passed, 3 skipped, 22 warnings in 9386.25s (2:36:26) |
| git diff --check | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_YEAST-FAO-PWY.

The yeast graph distinguishes effects of Pex5 on cargo import, Dci1 on Eci1 targeting and loss of Pex3 on localization and abundance. The native enzyme for diene isomerization remains unidentified.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_YEAST-FAO-PWY.

The cargo controls distinguish Pox1 import from conventional terminal signal recognition. The Pex3 deletion affects Pox1 and thiolase protection together. In a separate acetate comparison, Eci1 and Pox1 protein decreased despite increased transcripts. Blots support increases in Pex5 and Pot1. Residual puncta constrain the claim that Dci1 is required for Eci1 targeting. All 98 model facts and 15 directional Rhea equations were checked, including material roles and charge. The reviewed receptor and biogenesis entries match the S288C collection. The Faa2 study uses PAS10 for PEX5. In the publisher supplement the yeast strain table, four worksheets, complementation controls and individual blots distinguish the effects of organelle loss from the separate whole-cell copy estimates.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: gomodel:YeastPathways_YEAST-FAO-PWY.

Retain the resolved C20 substrate connection. Keep the catalyst finding open and diene pathway membership predicted. Growth, reporter localization and relative protein abundance cannot identify the catalyst of a specific diene conversion.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_YEAST-FAO-PWY.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### dci1-branch-continuity: The C20 assay establishes an upstream route to the diene substrate

major / resolved / confirmed; issue key: fao-yeast-20261213-dci1-branch-continuity.

The C20 assay sequence remains explicit at both specific and generic levels. The two orientations of positional isomerization are distinct. The reporter supplied the final conversion in the coupled test.

Disposition: The reaction directions and intermediate classes retain the experimentally supported C20 substrate connection. The rat reporter and the distinction between assay sequence and native pathway flux remain explicit. The new import evidence does not change this resolution.

### dci1-catalyst-assignment: The native catalyst for the yeast diene isomerization remains unresolved

major / open / confirmed; issue key: fao-yeast-20261214-dci1-catalyst-assignment.

The positive C20 and C6 assays used DCI1-enriched yeast extracts. Deletion extracts retained C8 conversion, whereas the purified MBP fusion lacked detectable C8 activity. Dci1 affects targeting of Eci1, and extra copies of DCI1 supported growth in the absence of Eci1. Neither effect identifies the native diene catalyst. The GO-CAM reaction differs from RHEA:45241, and the reviewed diene assignment still traces to the earlier study.

Disposition: The studies differ in substrate, strain and preparation. Loss of Dci1 changes a tagged Eci1 localization phenotype. That result cannot identify the catalyst of 3,5-to-2,4 isomerization. The UniProt attribution traces to the earlier extract study. The pathway assignment remains a prediction.

## Recommended Actions And Acceptance Checks

### resolve-dci1-branch-continuity

Retain the C20 connection, separate the rat reporter from the yeast lysate and preserve the uncertainty about physiological flux and the native diene catalyst.

- Retain exact inspected sources, claim-specific locators and preparation or chemical identity.
- Write supported changes through native history and save a successor scientific review.

### resolve-dci1-catalyst-assignment

Seek primary yeast evidence matching the protein preparation, strain, chain length and double-bond geometry to the immediate 3,5-to-2,4 conversion. Distinguish the yeast enzyme from the coupled reporter, changes in Eci1 targeting and rescue with extra DCI1 copies. Keep the physiological role separate from extract activity.

- Inspect primary evidence that directly establishes the protein responsible for the declared dienoyl-isomerization reaction, with exact construct and substrate scope.
- Do not transfer heterologous complementation, crude-lysate activity or a negative tagged-protein assay to an unqualified native-protein claim.
- Apply supported corrections through managed history and save a linked scientific successor.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/fatty-acid-oxidation-pathway.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 188 top-level edges and 88 references. The cargo controls distinguish Pox1 import from conventional terminal signal recognition. The Pex3 deletion affects Pox1 and thiolase protection together. In a separate acetate comparison, Eci1 and Pox1 protein decreased despite increased transcripts. Blots support increases in Pex5 and Pot1. Residual puncta constrain the claim that Dci1 is required for Eci1 targeting. |
| predecessor | reviews/structured/20261219T104733Z-yeast-peroxisomal-oxidation-and-diene-fates/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Retain the resolved C20 substrate connection. Keep the catalyst finding open and diene pathway membership predicted. Growth, reporter localization and relative protein abundance cannot identify the catalyst of a specific diene conversion. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_YEAST-FAO-PWY; .temp/causal-graphs-2026-12-10/yeast-compartments-and-substrate-evidence-1220/final-projection-reading.json and .temp/causal-graphs-2026-12-10/yeast-compartments-and-substrate-evidence-1220/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. The source mappings are unchanged. The primary and auxiliary source files are distinguished by their checksums. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-compartments-and-substrate-evidence-1220-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The cargo controls distinguish Pox1 import from conventional terminal signal recognition. The Pex3 deletion affects Pox1 and thiolase protection together. In a separate acetate comparison, Eci1 and Pox1 protein decreased despite increased transcripts. Blots support increases in Pex5 and Pot1. Residual puncta constrain the claim that Dci1 is required for Eci1 targeting. |
| dci-matrix | PMID:10381339; Geisbrecht et al. 1999, indexed abstract, second and third sentences and later import observation. | supports | The authors report PEX8-dependent GFP targeting and mass spectrometric detection in a peroxisomal matrix preparation. They report impaired Eci1 import following YOR180C deletion. |
| dci-fig2c | PMID:10455114; Gurvitz et al., Table I and Experimental Procedures, p. 24515, Results p. 24517 and Figure 2C, p. 24518. | supports | The reporter appears punctate in BJ1991 and diffuse in the pex6 deletion strain. The Figure 2C caption and Methods agree on GFP-Dci1. The plasmid names in Table I reverse the order. This establishes localization of the tested fusion. |
| dci-survival | PMID:10455114; Gurvitz et al., Results p. 24518, Figure 4 and Table III, p. 24519. | supports | The BJ1991 derivatives lacking DCI1, ECI1 or POX1 gave 110%, 18% and 9% of the wild-type colony count, respectively. The comparison measures viability in an oleate experiment. |
| pox-phenotype | PMID:2189786; Dmochowska et al., indexed abstract, gene identification and disruption phenotype. | supports | The study identified POX1 by homology and reported reduced growth on oleate after disruption. The genetic observation supports physiological involvement without identifying a purified enzyme product. |
| eci-activity | PMID:9837886; Geisbrecht et al. 1998, indexed abstract, growth, loss of activity and bacterially expressed enzyme. | supports | YLR284C loss eliminated detectable isomerase activity. The expressed enzyme converted a cis-3 C8 substrate to the trans-2 product. The corrected fluorescence panel is excluded from this evidence. |
| eci-targeting | PMID:11302517; Yang et al., indexed abstract, GFP fusion and terminal HRL comparisons. | supports | The GFP fusion required Dci1. An exposed HRL could instead support targeting when Dci1 was absent. This limits generalization to all forms of Eci1. |
| dci-eci-location | PMID:10639339; Karpichev and Small, indexed abstract, localization and receptor comparisons. | supports | Both proteins were reported in peroxisomes. The receptor comparisons differ from the dependencies reported for other constructs. The indexed abstract does not permit a matched comparison of the constructs. |
| coupled-c20-entry | PMID:10455114 https://doi.org/10.1074/jbc.274.35.24514; Original JBC Table I and Enzyme Assays p. 24515; Results below Fig. 5 on p. 24519. | supports | In oleate-grown BJ1991 eci1-deletion lysates, endogenous Pox1 supplied the 2,5 intermediate and the DCI1-enriched extract supported formation of the 3,5 intermediate. The reporter reaction used excess purified recombinant rat di-isomerase. |
| c20-extract-traces | PMID:10455114 https://doi.org/10.1074/jbc.274.35.24514; Original Fig. 5A–C, Table III and accompanying Results p. 24519. | supports | The C20 diene assay in the dci1-deletion background showed a flat vector trace, an A300 increase in the enriched yAG851 soluble extract at 6 nmol/min/mg and a separate rat positive control. Wild-type-like growth in the single dci1 deletion did not establish an obligatory native reaction. |
| fox2-utilization | PMID:11032827 https://doi.org/10.1074/jbc.M003305200; Original JBC Fig. 5 p. 900 and Figs. 6–7 p. 901, accompanying Results and strain table. | supports | The clearing assays compare two substrate geometries, deletion backgrounds, and native and rat complementation constructs. They support a possible direct downstream route in the reported yeast context. |
| rumenic-reporter | PMID:16040271 https://doi.org/10.1016/j.bbalip.2005.06.003; Original published article reproduced in UFRGS dissertation, pp. 205, 208–211; Fig. 5, especially the values beneath each histogram. | supports | After rumenic acid feeding, the PHA reporter gave 16.1 ± 2.4 in wild type, 8.2 ± 1.1 in dci1Δ and 11.8 ± 1.7 in dci1Δ sps19Δ, in the figure’s PHA/dry-weight units × 10⁻⁴. The proposed 3Z,5E C12 intermediate is distinct from the C20 3E,5Z substrate. |
| c20-chemical-roles | Rhea release 142, RHEA:45230 and RHEA:45225; Directional and master RDF objects, substrate and product side URIs and contains1 participants. | supports | The approved Δ2-to-Δ3 and C20 di-isomerization equations identify the formal material roles. The first is oriented right-to-left relative to its master, and the second left-to-right. |
| c20-class | CHEBI:85090 https://www.ebi.ac.uk/chebi/CHEBI:85090; Public compound, default_structure, chemical_data and outgoing is-a relation to CHEBI:85110. | supports | The 3E,5Z C20 pentaenoyl-CoA is an explicit member of the formal 3E,5Z-dienoyl substrate class. |
| c20-input-stereochemistry | CHEBI:233774 https://www.ebi.ac.uk/chebi/CHEBI:233774; Public compound ascii_name, default_structure.standard_inchi and chemical_data; comparison with release 255. | supports | The 2E,5Z,8Z,11Z,14Z intermediate has five double bonds. The issued ChEBI ion and the original study anchor its identity; neither its exact chemical structure nor the first two steps depend on a preliminary reaction name. |
| rhea-family-status | Rhea SPARQL endpoint https://sparql.rhea-db.org/sparql; Issuer results for master accessions 84859, 84503, 45224 and 45228. | supports | Rhea returned preliminary status for the first two specific C20 families. The selected class and C20 di-isomerization masters were approved, in agreement with the release RDF. |
| faa2-issuer-locations | UniProtKB:P39518; Entry version 194, SUBCELLULAR LOCATION, two location terms, their ECO-linked publications, topology, orientation and PTS1 import note. | supports | The reviewed entry assigns broad cytoplasm from the 1994 paper and peripheral, matrix-side peroxisomal membrane from the 1996 paper. |
| faa2-fragment-import | PMID:7988550; Original p. 5531 abstract, pp. 5535–5536 Results, Figure 6 p. 5536 and import Methods p. 5537. | supports | Only the extended N-terminal suppressor fragment entered isolated mitochondria in the in vitro test. Proteinase K and valinomycin distinguished import. Wild-type full-length cytosolic location was a hypothesis. |
| faa2-membrane-location | PMID:8670886; Results pp. 3815–3817, Figure 5A–B p. 3816, Figures 6 and 7B p. 3817 and construct methods p. 3820. | supports | In oleate-grown BJ1991-derived cells, the full-length N-terminally tagged construct with its native terminus cofractionated with the peroxisomal markers and localized to the membrane by immunogold microscopy. Detergent-dependent protease protection established the inner orientation. A C-terminal lysine extension disrupted targeting while retaining lysate activity. |
| faa2-screen-design | DOI:10.1083/jcb.201301120; Original 2013 JCB pp. 839–840, Figure 1a–b and Methods pp. 847–848. | supports | The stress screen used C-terminal GFP, condition-matched autofluorescence thresholds from a strain without GFP and constitutive mCherry for cell segmentation. Manual image inspection assigned compartments. DTT, hydrogen peroxide and nitrogen starvation were sampled after 3 h, 60 min and 15 h, respectively. |
| faa2-workbook | PMID:24150937, LoQAtE Proteome Summary; Original worksheet Sheet1, header row 1 and YER015W/FAA2 row 3080. Localization fields F/K/P/U, abundance flags J/O/T and separate genetic conditions V/AA. | supports | The GFP fusion was below threshold in the control and scored cytosolic in the three environmental stress conditions. The separate abundance flags were zero. These data cannot establish movement of untagged Faa2 or the site of enzymatic activity. |
| model-activities | gomodel:YeastPathways_YEAST-FAO-PWY; YeastPathways_YEAST-FAO-PWY.json, all 98 facts, especially 13, 22, 41, 70, 92 and 93. | supports | The model places a GO:0004165 activity in the pathway and connects it to Dci1. Its inputs and outputs differ from diene isomerization. Fact 13 specifies a saturated ligase product but lacks its own evidence. The other 97 carry ECO:0000245. |
| protein-collection | https://rest.uniprot.org/uniprotkb/stream?query=taxonomy_id%3A559292+AND+reviewed%3Atrue&amp;format=json&amp;fields=accession%2Cprotein_name%2Cxref_sgd%2Ccc_cofactor%2Corganism_id%2Ccc_caution; Reviewed taxonomy 559292 collection, 2026_03, 6,733 results. SGD cross-references in results 771, 826, 1321, 1536, 1562, 1826, 1993, 2412, 2689, 2894 and 3301. | supports | The ten prior SGD mappings and the TES1 mapping agree with the corresponding individual records. These identify the reference proteins. They do not establish equivalence to experimental inserts. |
| orientation-table | https://ftp.expasy.org/databases/rhea/tsv/rhea-directions.tsv; Rhea 142 directions TSV. Rows for masters 26526 and 21564, RHEA_ID_RL column. Compare 45228 across LR and RL. | supports | The table confirms right-to-left hydration and cleavage for 26528 and 21566. The two orientations of the 45228 isomerization have different uses in the model. |
| yeast-rhea-26528 | RHEA:26528; Rhea 142 RDF, directional equation, substrates, products and participant coefficients. 26526_R to 26526_L. | supports | Hydration consumes a trans-2 ester and water and yields a 3R hydroxyacyl ester. The master starts with dehydration. |
| yeast-rhea-32712 | RHEA:32712; Rhea 142 RDF, directional equation, substrates, products and participant coefficients. 32711_L to 32711_R. | supports | Oxidation uses the same 3R ester and NAD⁺. Its keto product is the thiolase substrate. |
| yeast-rhea-21566 | RHEA:21566; Rhea 142 RDF, directional equation, substrates, products and participant coefficients. 21564_R to 21564_L. | supports | Cleavage consumes one keto thioester and one CoA. Condensation is the opposite orientation. |
| yeast-rhea-38960 | RHEA:38960; Rhea 142 RDF, directional equation, substrates, products and participant coefficients. 38959_L to 38959_R. | supports | The first oxidation consumes oxygen and gives peroxide. Its product carries the 2E bond needed for hydration. |
| yeast-rhea-54537 | RHEA:54537; Rhea 142 RDF, directional equation, substrates, products and participant coefficients. 54536_L to 54536_R. | supports | This activation specifies a very long chain. Its compatibility with the oxidase still depends on saturation. |
| yeast-rhea-15422 | RHEA:15422; Rhea 142 RDF, directional equation, substrates, products and participant coefficients. 15421_L to 15421_R. | supports | The equation supports the ATP, CoA, AMP and diphosphate roles. It has broader product scope than the four imported ligase activities. |
| yeast-rhea-33608 | RHEA:33608; Rhea 142 RDF, directional equation, substrates, products and participant coefficients. 33607_L to 33607_R. | supports | Oleoyl-CoA retains the 9Z double bond. Its formation cannot be recorded as production of saturated fatty acyl-CoA. |
| yeast-rhea-45901 | RHEA:45901; Rhea 142 RDF, directional equation, substrates, products and participant coefficients. 45900_L to 45900_R, master cross-reference GO:0004165. | supports | The cis-3 substrate yields a trans-2 product with position 4 saturated. This differs from a 2,4 diene. |
| yeast-rhea-45229 | RHEA:45229; Rhea 142 RDF, directional equation, substrates, products and participant coefficients. 45228_L to 45228_R, master cross-reference GO:0004165. | supports | The trans-3 substrate gives the same trans-2 product class as the cis-3 reaction. |
| yeast-rhea-45230 | RHEA:45230; Rhea 142 RDF, directional equation, substrates, products and participant coefficients. 45228_R to 45228_L. | supports | Reverse positional isomerization gives a 3E product. The broad class does not specify a C20 substrate or the native yeast enzyme. |
| yeast-rhea-45241 | RHEA:45241; Rhea 142 RDF, directional equation, substrates, products and participant coefficients. 45240_L to 45240_R, master cross-reference GO:0051750. | supports | The 3E,5Z substrate gives a 2E,4E diene. The GO activity differs from the one attached to Dci1 in this imported model. |
| yeast-rhea-45225 | RHEA:45225; Rhea 142 RDF, directional equation, substrates, products and participant coefficients. 45224_L to 45224_R. | supports | The specific C20 equation retains the distal 8Z, 11Z and 14Z double bonds. The formal geometry is more precise than a spectral readout. |
| yeast-rhea-45913 | RHEA:45913; Rhea 142 RDF, directional equation, substrates, products and participant coefficients. 45912_L to 45912_R. | supports | The substrate is 2E,4E. The assigned 3E geometry of the reduction product exceeds the specificity of the original product assay. |
| yeast-rhea-61893 | RHEA:61893; Rhea 142 RDF, directional equation, substrates, products and participant coefficients. 61892_L to 61892_R. | supports | The 2E,4Z reaction consumes NADPH and a proton. The purified trans/trans assay does not directly test this isomer. |
| yeast-rhea-16782 | RHEA:16782; Rhea 142 RDF, directional equation, substrates, products and participant coefficients. 16781_L to 16781_R, master EC field. | supports | The equation specifies hydrolysis with one water and free CoA release. It supplies generic stoichiometry without transferring EC 3.1.2.20 to the yeast protein. |
| yeast-class-71627 | CHEBI:71627; ChEBI 255, selected_rows for CHEBI:71627 and related labels, definitions and subclass links in the shared extraction. | supports | The model input requires saturation at positions 2–4. This requirement alone permits unsaturation farther along the chain. |
| yeast-class-77332 | CHEBI:77332; ChEBI 255, selected_rows for CHEBI:77332 and related labels, definitions and subclass links in the shared extraction. | supports | The modeled product is fully saturated. Only the saturated subset of the input class gives this product upon activation. |
| yeast-class-65111 | CHEBI:65111; ChEBI 255, selected_rows for CHEBI:65111 and related labels, definitions and subclass links in the shared extraction. | supports | This oxidase substrate class is included in the acyl-CoA products of thiolysis. The inclusion cannot be reversed. |
| yeast-class-138261 | CHEBI:138261; ChEBI 255, selected_rows for CHEBI:138261 and related labels, definitions and subclass links in the shared extraction. | supports | Very-long-chain acyl-CoA is specified by chain length. The oxidase requires additional structural compatibility. |
| yeast-class-85489 | CHEBI:85489; ChEBI 255, selected_rows for CHEBI:85489 and related labels, definitions and subclass links in the shared extraction. | supports | The cis-3 thioester is an acyl-CoA. Its inclusion supports a conditional route from thiolysis to isomerization. |
| yeast-class-85091 | CHEBI:85091; ChEBI 255, selected_rows for CHEBI:85091 and related labels, definitions and subclass links in the shared extraction. | supports | The C20 2E,4E product falls under the diene and enoyl classes through 85111 and 85101. That hierarchy alone cannot select hydration or reduction. |
| yeast-class-85099 | CHEBI:85099; ChEBI 255, selected_rows for CHEBI:85099 and related labels, definitions and subclass links in the shared extraction. | supports | The 2E,4Z isomer is a trans-2 enoyl thioester. Its second double bond distinguishes it from the trans/trans product. |
| yeast-class-58856 | CHEBI:58856; ChEBI 255, selected_rows for CHEBI:58856 and related labels, definitions and subclass links in the shared extraction. | supports | The 2E C20 intermediate falls within the enoyl product class through 233774 and 83727. The chemical hierarchy does not identify a catalyst. |
| yeast-class-58521 | CHEBI:58521; ChEBI 255, selected_rows for CHEBI:58521 and related labels, definitions and subclass links in the shared extraction. | supports | The C20 3E,5Z example falls within the trans-3 class via 85090 and 85110. This is a class relationship, independent of the conversion assay. |
| fox2-specificity | PMID:1551874; Pages 6647–6653, Figures 2–3 and 5–9, miniprint construction and purification, Table 1. | supports | The full protein coupled hydration to D-specific oxidation. The shortened preparation retained oxidation. The construct account describes a 304-residue loss and a 33-residue addition. The caption reports another length. Assembly also changed. |
| fox2-reference | UniProtKB:Q02207; Comments 0–5 and sequence. | supports | The catalytic annotations share a 3R intermediate. The function text mentions epimerization, which the stereochemical study did not require. The monomer annotation rests on similarity. |
| thiolase-endogenous | PMID:7754706; Pages 1173–1180, purification, Table 1, Figures 1–6 and N-terminal analysis. | supports | The X2180-1A preparation supports a dimer. The authors considered loss of five residues a likely purification artifact. Activity, marker separation, immunolabeling and complementation support peroxisomal thiolase. |
| thiolase-proposal | PMID:9402066; Europe PMC indexed abstract, description of structure and substrate modeling. | supports | The structure was unliganded. The proposed placement of acetoacetyl-CoA was a model. |
| thiolase-structure | DOI:10.2210/pdb1afw/pdb; 1AFW, assembly 1, entity, alignment and atomic coordinates, chains A and B. | supports | The deposited dimer spans reference residues 25–417 on both chains. The model includes a diol and water but no bound thioester. The N terminus differs from that of the biochemical preparation. |
| thiolase-ims | PMID:22984289; PMC3518125 Table I, YIL160C and footnotes, YPH499 SILAC design and Results on biochemical confirmation. | supports | Pot1 appeared in the mitochondrial release screen. Its row lacks the additional confirmation mark. This secondary location remains a prediction and provides no evidence of mitochondrial thiolysis. |
| oxidase-import | PMID:11967269; Pages 25012–25017, Figures 1–3 and 9, fractionation, protease protection and fusion controls. | supports | Pox1 import depended on Pex5 but persisted in the N393D comparison that affected a conventional cargo. The binding comparison used recombinant fusions. The fractionation controls included thiolase. |
| entry-reporters | PMID:22493507; Pages 20145–20152, Figures 2–7, gradient controls, oxygen labeling and strain comparisons. | supports | The CPT2 reporter supports hydrolysis and reactivation for oleate. The C22 series implicates Faa2 and Fat1. The Figure 5B triple-deletion profile differs from the wording on p. 20148. Figure 6 separately compares the two ligases. |
| fat1-yeast-control | PMID:15699031; Pages 16830–16835, construct account and Tables I–VI. | supports | Only the yeast comparator is used here. T7-Fat1 elevated C24 synthetase activity in extracts retaining FAA4, with a separate fluorescent uptake readout. The prose and table differ on the template for pDB304. |
| synthetase-panel | PMID:8206942; Pages 16349–16355, expression and assay sections, Equation 1, Figures 1–8 and Table I. | supports | Tagged Faa1, Faa2 and Faa3 activate overlapping substrate classes. Faa3 favored the tested cis-9 monoenes. The coupled assay used a Candida oxidase. The metabolic labeling series tested untagged enzymes in bacteria. Neither measures a transfer to Pox1. |
| cellular-activation | PMID:11477098; Pages 37052–37056, strain panel, Figures 1–5 and Tables I–III. | supports | The FAA1 and FAA4 deletions affected oleoyl-CoA formation and oxidation. The filtration assay had a clumping problem in the double deletion. Comparing that strain to the four-gene deletion cannot isolate a contribution from Faa3. |
| faa1-kinetics | PMID:17604220; PMC2223485, preparation and product assays, Tables I and II, legends for Figures 2, 4 and 5, abstract and Results. | supports | Recombinant Faa1 activated oleate with magnesium. AMP and diphosphate inhibited turnover. The reported substrate affinity differs between abstract and Results. The fixed oleate concentrations in the Figure 4C legend and Table II also differ. |
| faa1-abstract | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A17604220+AND+SRC%3AMED&amp;format=json&amp;resultType=core; Europe PMC MED result 0, abstractText and identifier block for PMID 17604220. | supports | The indexed abstract also gives 71.1 µM for oleate, in contrast to 55.1 µM in the manuscript Results. These are two representations of one study. |
| faa1-plots | https://pmc.ncbi.nlm.nih.gov/articles/PMC2223485/; PMC2223485, nihms31264f1, f2, f4 and f5 images, with their manuscript legends. | supports | The purification, substrate and product series concern a defined tagged preparation. The inhibition series use different varied substrates. The plots do not measure cellular feedback. |
| acyl-localization | PMID:27136724; PMC4853782, Figures 1c,e–h and 4c–g, yeast strains, plasmids and ACS assay. | supports | The Faa1 and Faa4 localization reporters differ from the tagged Faa1 activity panel. The labeled palmitoyl-CoA assay and uptake assays have distinct readouts. Figure 4e and Methods differ on sample preparation. |
| acyl-images | https://pmc.ncbi.nlm.nih.gov/articles/PMC4853782/; srep25469-f1.jpg, panels e–h. srep25469-f4.jpg, panels c–g. | supports | The Faa4 image includes prominent internal signal. The Faa1 blot and activity panels compare vector, wild-type insert and two substitutions. The illustrated segments match P30624, including the two marked residues. |
| acyl-droplet-proteomics | PMID:21820081; PMC3229976, Table 6, FAA1, FAA3, FAA4, FAT1 and POX1, D and O columns. Methods and Figures 5–7. | supports | Faa1, Faa4 and Fat1 were detected in both droplet preparations. Faa3 and Pox1 each had three fragments under one condition. The fragment counts alone cannot establish residence at the droplet. |
| acyl-droplet-selection | PMID:24868093; PMC4076087, Table 1, profiling and imaging methods and Results for Figures 1–2. | supports | The 35 selected proteins include Faa1, Faa4 and Fat1. The authors imaged Faa1 and cited earlier microscopy for the other two. The Faa1 reporter also labeled other sites. |
| acyl-droplet-images | https://pmc.ncbi.nlm.nih.gov/articles/PMC4076087/; 1465fig1.jpg panels D–F and 1465fig2.jpg panels A, B, E and F. | supports | Figure 1E begins with 1,002 entries while Results mention 959 calculable ratios. Both end with 35. The merged Faa1 image and the two different colocalization measures support a droplet pool without assigning local turnover. |
| eci1-cis-assays | PMID:9837886; Pages 33184–33191, pathway scheme, strains, constructs, Figures 3 and 5–7 and Table I. | supports | The MBP fusion converted cis-3 C8 substrate. The fractionation series used C10 and a deletion control. The central scheme explains the shortened cis-3 product, while the shunt diagram leaves the diene catalyst unresolved. |
| eci1-correction | DOI:10.1016/s0021-9258(19)60658-7; Page 13203, attached correction on PDF page 10, Figure 8A–C. | supports | The authors withdrew the duplicated pex8 image. The replacement fields compare two markers in wild-type BY4733. They cannot establish a requirement for Pex8. |
| eci1-trans-assays | PMID:9813046; Pages 31367–31373, Tables I and III, Figures 4–7 and assay and expression details. | supports | The bacterial preparation carried M25I and converted trans-3 C6 substrate with a coupled readout. The yeast rescue and the PEX6 reporter used separate constructs. The assay did not detect diene isomerization by Eci1. |
| eci1-structure | DOI:10.2210/pdb4zdc/pdb; 4ZDC, entity, alignment and sequence differences, modified residues, assembly and coordinates for A–C and CO8. | supports | The protein segment has Ile25 and a preceding extension. Octanoyl-CoA is saturated. Neither partial ligand density nor the shared substitution equates this structure with the kinetic experiment. |
| eci1-receptor | PMID:40376748; PMC12273641, Figures 1–4, expression, quantitative microscopy, SPR and local refinement. | supports | Loss of Dci1 reduced the abundance and colocalization of Eci1 with a masked targeting sequence. Residual puncta remained. The receptor interaction persisted after HRL removal in a distinct preparation. The experiment addresses targeting, not the native diene reaction. |
| eci1-reporter-images | https://pmc.ncbi.nlm.nih.gov/articles/PMC12273641/; joces-138-263890-g1 through g4, especially 1B–C, 2, 3A–B and 4A–D. | supports | The high-resolution matrix image and the receptor and deletion comparisons use distinct backgrounds. The selected reconstruction shows one bound receptor, without establishing fixed occupancy in vivo. |
| eci1-strain-table | https://pmc-oa-opendata.s3.amazonaws.com/PMC12273641.1/joces-138-263890-TableS1.xlsx; joces-138-263890-TableS1.xlsx, Sheet1 A5:E10, A13:E14 and A35:C36. | supports | The tagged S288C series distinguishes the pex11 imaging strain, HO control and pex5, pex7 and dci1 comparisons. The recombinant HRL comparison is separate. |
| eci1-global | DOI:10.2210/pdb9fgz/pdb; 9FGZ, polymer and alignment, resolution, author chains A–F and coordinate spans. | supports | Each Eci1 chain has Met25. Only chain A resolves the complete C terminus. The other five end at Gln270 in the model, which need not represent sequence truncation. |
| eci1-local | DOI:10.2210/pdb9fh0/pdb; 9FH0, local model, Eci1 Asp71 OD1 and Pex5 Arg294 NH1 in author chains A and G. | supports | The atoms are approximately 2.5 Å apart. The contact lies outside HRL. Local refinement covers part of the assembly and cannot identify the diene catalyst. |
| sps19-diene | PMID:9268358; Pages 22141–22146, Tables I and II, Figures 1–5 and product discussion. | supports | The purified enzyme reduced a 2E,4E C6 thioester. A coupled test supported a 3-enoyl product without resolving its geometry. The petroselinate assay tested utilization. The N-terminal sequence differs from the current reference. |
| sps19-reference | UniProtKB:P32573; Sequence, catalytic comments 1–2 and initiation cautions 8–11. | supports | One paper underlies both diene annotations. The reference has Lys10 where the purified protein report gives alanine. The older start-site cautions do not resolve this difference. |
| dci-annotation | UniProtKB:Q08558; Comments 0, 1 and 4, physiological reaction and location evidence. | supports | The annotation assigning RHEA:45241 to Dci1 cites the extract study. It adds no independent purified-protein test. A separate location annotation concerns the peroxisome. |
| dci-assay-contrast | PMID:10455114; Pages 24515–24519, Table I, Table III and Figures 2C and 5A–C. | supports | The positive C20 and reported C6 results concern enriched extracts. A distinct coupled comparison used a rat reporter. The dci1 deletion preserved oleate utilization. None identifies a native catalyst in a matched purified comparison. |
| dci-counterexample | PMID:19830908; PMC3005976, Tables 1–2, Methods, Results and Discussion for Figures 1–6. | supports | C8 conversion persisted in W3031A-derived deletion extracts. The MBP-Yor180c preparation fell below the reported detection limit. The C14 diene hydrolysis, medium analysis and heterologous rescue address different steps. |
| dci-comparisons | https://pmc.ncbi.nlm.nih.gov/articles/PMC3005976/; nihms229628f1–f7, Scheme 1 and Figures 1–6, particularly Figure 3 bars and Figures 4–5 traces. | supports | The hydrolysis series compares C14 substrates. The separate C8 spectra and chromatography show conversion in both yeast extracts. Rat protein supplies a reference. The scheme proposes competing fates without quantifying their shares. |
| tes1-protein | UniProtKB:P41903; Genes, recommended name, SGD cross-reference 22, sequence, comments 0–2. | supports | TES1, PTE1 and YJR019C identify one yeast protein. The reviewed reaction specifies palmitoyl-CoA. Direct support for other substrates comes from the cited assays. |
| tes1-sequence | PMID:10092594; Pages 9217 and 9219–9220, Figures 2–5, sequencing, localization and activity. | supports | The endogenous peroxisomal protein matched YJR019C at the amino terminus. The GFP comparison was PEX3 dependent. The MBP assay used the C10 substrate. |
| tes1-substrates | PMID:16490786; Pages 11730 and 11732–11735, Figures 6–9 and Table 2. | supports | The His-tagged protein hydrolyzed oleoyl-CoA. The inhibition assay used octanoyl-CoA. The authors propose both maintenance of free CoA for thiolase and removal of inhibitory esters. |
| screen-correction | DOI:10.1083/jcb.2013011202012c; PMC3628514.1, body, paragraph on replacement of Table S1. | supports | The authors corrected localization phenotypes and standard deviations without specifying which rows changed. |
| screen-calls | PMID:23509072; PMC3601363.1, Table S1, Sheet1, rows 5, 685, 1411, 1424 and 1889, A–B, E, H, K, O, S and W. | supports | POX1, FAA2, FAA3 and ECI1 were below threshold in the controls. The cytosolic calls under stress do not demonstrate redistribution of untagged proteins. |
| screen-exclusions | https://pmc-oa-opendata.s3.amazonaws.com/PMC3601363.1/supp_jcb.201301120_JCB_201301120_TableS13.xlsx; Table S13, Sheet1, A2:B2 and rows 88, 109, 155 and 189. | supports | The exclusion table assigns PTS1 as the reason for POT1, FOX2, SPS19 and DCI1. That is the screen’s category. The table does not experimentally establish their import signals. |
| screen-agreement | PMID:24150937; LoQAtE summary, Sheet1, rows 1, 3080, 3569, 4943 and 5115, columns F, J–K, O–P and T–U. | supports | All four ORFs agree with the current Table S1. The abundance significance flags are zero. These tables represent the same screen. |
| fat1-abstract | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A17679730+AND+SRC%3AMED&amp;format=json&amp;resultType=core; Europe PMC result 0, abstractText, chimeras and final topology interpretation. | supports | The abstract summarizes six chimeras. The full paper distinguishes the separate terminal tag, internal insertions and different subsets tested. The abstract alone does not give their activity controls. |
| fat1-topology | PMID:17679730; Pages 2355–2362, LS2086 strain, Tables 1–2, Figures 1–8 and protection analysis. | supports | The control and active HA derivatives support a plasma membrane pool with cytosolic ends. Table 2 reports neither measurable transport nor C24 synthetase activity for the 193 insertion. The 648 insertion lies upstream of the terminus. Residue labels vary within the article. |
| fat1-reference | UniProtKB:P38225; Sequence positions 88–89, 193–194, 579–580 and 648–649 and location comment 4. | supports | The reference sequence agrees with Q88, D193, N579 and Y648. The plasma membrane model cannot be extended to the peroxisomal membrane from this comparison. |
| oxidase-survey | PMID:24373875; PMC3991850, Table 1 (t0005), entry 8, genome survey and legend for italicized family assignments. | context_only | The survey lists FAD and a peroxisomal location for YGL205W. The structural family entry indicates homology. The table supplies an assignment without a binding measurement. |
| oxidase-model | PMID:32292783; PMC7135854, ScAOx modeling, receptor and import comparisons in Figures 1–3, folding alternatives in Discussion. | supports | The model imported FAD coordinates from Yarrowia 5YS9. Receptor interaction and reporter localization are distinct assays. Changes in folding could explain effects near the modeled pocket. |
| oxidase-panels | https://pmc.ncbi.nlm.nih.gov/articles/PMC7135854/; fcell-08-00198-g001 through g003, particularly the model in Figure 2 and controls in Figure 3A–B. | supports | The two-hybrid fragment and full-length reporter comparisons address different questions. Figure 3A displays two of three localization categories. These plots do not show direct measurement of bound FAD. |
| fao-import-growth | PMID:10455114; Results and Figure 7, p. 24520. Compare Table III and preceding text on pp. 24518–24519. / Figure 3 and associated Results, p. 24518. Figure 6 and Discussion, p. 24520. | supports | Dense eci1Δ and eci1Δ dci1Δ spots both gave faint clearing on oleate. In the separate 48-hour liquid comparison the single and double mutants gave 13% and 11% of wild-type viable counts. Table III reports a different comparison at 75 hours. Extra DCI1 copies supported clearing by eci1 mutants on oleate and petroselinate. The authors did not expect the alternative diene routes to operate on petroselinate. Trans-3-hexenoyl-CoA isomerization was below detection in the Dci1-enriched extract. Rescue does not identify the reaction responsible. |
| fao-import-two-hybrid | PMID:10381339; Indexed abstract, last three sentences, YOR180C deletion and two-hybrid readout. | supports | Loss of YOR180C impaired peroxisomal import of Eci1. The authors also detected an interaction in a yeast two-hybrid assay. These results do not identify a transported complex. |
| fao-import-partial | PMID:40376748; Figure 1C, images, arrows, bars and legend. Results immediately before Figure 2. / JCS263890F1, Figure 1C and associated Results on DCI1 deletion. Methods, image quantification. | supports | Marker overlap fell from roughly half in the control to about one third without Dci1. Residual puncta are visible despite weaker green signal. These are visual estimates from one experiment with three technical repeats per strain. The dci1 deletion reduced total Eci1–mNG signal and its overlap with the peroxisomal marker. Some puncta remained. Each bar summarizes three imaging fields from one experiment. The assay measures reporter distribution and cannot establish an import rate or diene isomerization. |
| fao-import-hrl | PMID:11302517; Indexed abstract, disruption comparison and terminal HRL experiments in the final four sentences. / Indexed abstract, Eci1p-GFP, two-hybrid and Pex5p(N495K) comparisons. | supports | The authors report Dci1 dependence for Eci1 with GFP appended. In the absence of Dci1 they found a requirement for the terminal HRL of Eci1. That test differs from placing a fluorescent tag after HRL. The C-terminal GFP fusion depended on Pex5 and remained targeted without Pex7. Removing HRL from the fusion did not abolish targeting. Pex5 N495K disrupted fusion targeting and the two-hybrid interaction with HRL-deleted Eci1. |
| fao-import-earlier | PMID:10639339; Indexed abstract, sentences on the terminal motifs and the two receptor pathways. | supports | The earlier report described peroxisomal targeting of both proteins in the absence of either receptor and found the apparent type 1 signal dispensable. The abstract does not supply matched reporter intensities for comparison with the later study. |
| fao-import-receptor | PMID:40376748; Figure 2, control, single and combined deletions, bar graph and caption. / JCS263890F2, Figure 2 and Results, PEX5, PEX7 and PEX9 comparisons. | supports | Control and pex7Δ reporter overlap was near 50%. The pex5Δ and pex5Δ pex7Δ bars were near 10%. These approximate values describe one imaging experiment with three technical repeats per strain. Eci1–mNG overlap with the peroxisomal marker was low without Pex5. The pex7 deletion resembled the control. Overexpression of Pex7 or Pex9 did not restore the signal in the pex5 deletion. This series tests the masked reporter. |
| fao-import-direct | PMID:40376748; Figure 3A–B and Results on single-cycle kinetics and model fitting. / JCS263890F3, Figure 3A–B. Results on binding and SPR fits. Methods, protein expression. Supplementary Table S1, Sheet1 A35:C36. | supports | An elution band persisted without HRL. On separate channels bearing Pex5, binding was detectable at the lowest concentration for intact Eci1 but only above 15 nM for the truncation. These thresholds differ from the fitted initial dissociation constant of about 0.15 µM for the intact protein in a bivalent model. Neither model fitted the truncation. In the recombinant comparison, FLAG-tagged Eci1 still copurified with His–SUMO–Pex5 after deletion of HRL. Purified Eci1 lacking HRL retained weaker binding. Its sensorgram fit neither the simple nor the bivalent model. Binding alone does not establish transport. |
| fao-import-contact | DOI:10.2210/pdb9fh0/pdb; _em_3d_reconstruction.resolution, _struct_ref_seq and _atom_site, author chains A and G. Eci1 Asp71 OD1 and Pex5 Arg294 NH1. | supports | The local 2.9 Å model pairs Eci1 with Pex5 residues in the span 276–612. The specified atoms are approximately 2.5 Å apart in the model, supporting a contact away from Eci1’s terminal HRL. This local model cannot determine the number of receptors on a hexamer. |
| fao-import-whole-cell | PMID:41686312; Methods on yeast strain, mass spectrometry and estimation of protein copy numbers. Figure 1a and Table 1 column headings. / Table 1, YOR180C and YLR284C rows. Compare the two carbon sources within each row. | supports | A separate study of BY4741 used four biological replicates for each carbon source and a histone-based proteomic ruler. The values are estimated means for whole cells. They do not measure the organellar fraction or the stoichiometry of bound complexes. The mean estimates for Dci1 and Eci1 were 4,659 and 20,883 copies per cell on oleate, versus 34 and 423 on glucose. Co-occurrence is compatible with an interaction but cannot establish obligatory joint import or diene isomerization. |
| fao-import-protection | PMID:11967269; Figure 2A–B, pp. 25013–25014 and Results on protection of Pox1 and thiolase. | supports | Without detergent the pex3 deletion exposed both Pox1 and thiolase to protease. In the pex5 deletion Pox1 lost protection while thiolase remained protected. The pex7 deletion spared Pox1. The pex3 control tests organelle integrity more broadly than either receptor deletion. |
| fao-import-substitutions | PMID:11967269; Figures 1 and 2B, pp. 25013–25014. Figure 9A–B, p. 25017 and associated Results. / Figure 3 and accompanying text, p. 25014. Figure 9A–B and Results, p. 25017. | supports | N393D retained protected Pox1 despite impaired import of tagged Mdh3. With Y253N the Pox1 immunoblot signal shifted toward the supernatant even though GFP–SKL still formed puncta. GFP marked the control reporter. The authors detected Pox1 separately. Recombinant GST–Pex5 coeluted with MBP–Pox1. The single-tag controls did not. In the yeast fractionation comparison, Pex5 Y253N shifted Pox1 toward the supernatant while retaining punctate GFP–SKL. Figure 9A shows the separate reporter. |
| fao-import-pex5 | UniProtKB:P35056; #/primaryAccession, #/organism/taxonId, #/genes/0 and #/uniProtKBCrossReferences/25 / #/comments/0/texts/0 and #/comments/3/note/texts/0 | supports | The reviewed S288C receptor P35056 is PEX5, YDR244W, SGD:S000002652. Its PAS10 synonym is supported by PMID 8265627. This resolves the earlier pas10 designation in the Faa2 study. The reviewed PTS1 pathway includes cytosolic cargo recognition, docking at the peroxisome and return of the receptor to the cytosol. The general annotation does not establish the signal used by each client. |
| fao-import-pex5-pools | UniProtKB:P35056; #/comments/3/subcellularLocations/0 and #/uniProtKBCrossReferences/39 / #/comments/3/subcellularLocations/1 and #/uniProtKBCrossReferences/43 | supports | UniProt assigns the cytosolic pool to SL-0091. GO:0005829 carries IDA from UniProtKB with PMID 15283676. The second location includes the peroxisomal pool. GO:0005777 has an SGD direct assay annotation citing PMID 15632140. |
| fao-import-annotation | UniProtKB:Q08558; #/comments/0/texts/0, #/comments/1 and #/genes/0 | supports | The Dci1 entry combines two claims. The Eci1 localization statement cites PMIDs 10381339 and 11302517. Assignment of the diene reaction relies on earlier work and is not evidence from the targeting assays. |
| fao-import-dci1 | DOI:10.15698/mic2025.02.842; Table S1c, A5298:N5298, and Table S1b, row 2174, YOR180C. | supports | The DCI1 row lacks a protein ratio. The transcript ratio is 1.12 with P = 0.353. These data cannot show that Dci1 protein is depleted or explain the lower Eci1 level by loss of Dci1. |
| fao-import-faa2 | PMID:8670886; Results on targeting of Faa2, p. 3816, text describing the pas10 control. Figure 6, p. 3817, for the distinct C-terminal extension experiment. / Results, p. 3817 and Figure 7A–B. The laurate comparison is separate from long-chain activation. | supports | The authors report cytoplasmic NH-Faa2 in the pas10 deletion. Figure 6 compares the native terminus with an additional lysine in a faa2 background. It does not display the pas10 comparison. Both tagged Faa2 variants gave substantial lauroyl-CoA synthetase activity in lysates. The correctly targeted protein restored whole-cell laurate oxidation, whereas the active, mistargeted variant restored it only partly. |
| fao-import-tes1 | PMID:10092594; Methods, p. 9217 and Figure 3, p. 9219, wild-type and pex3 fluorescence panels. | supports | The GFP–YJR019C fusion produced discrete foci in FY86. Fluorescence was dispersed in the corresponding pex3 mutant. The imaging experiment did not measure thioester hydrolysis or the amount of native Tes1. |
| fao-import-pex3 | UniProtKB:P28795; #/primaryAccession, #/organism/taxonId, #/genes/0 and #/uniProtKBCrossReferences/21 / #/comments/3/subcellularLocations/0 and #/uniProtKBCrossReferences/37 / #/comments/0/texts/0 and #/comments/3/subcellularLocations | supports | P28795 represents the S288C peroxisomal biogenesis factor Pex3. The gene record pairs PEX3 with YDR329C and SGD:S000002737. The first location places a single-pass protein in SL-0203. The GO:0005778 cross-reference records an SGD direct assay annotation with PMID 1894692. The entry links Pex3 to peroxisome biogenesis and membrane protein insertion. It lists both peroxisomal and endoplasmic reticulum membranes. Loss of organelles can affect multiple proteins without individual cargo recognition by Pex3. |
| fao-import-tes1-abundance | DOI:10.15698/mic2025.02.842; Table S1c, A612:N612 and Table S1a, row 606, YJR019C. | supports | For Tes1 the pex3 to wild-type protein ratio of 1.26 had P = 0.078, whereas the transcript ratio was 1.52 with P below 0.05. A change in localization of the separate GFP reporter need not entail a change in total Tes1. |
| fao-import-masked | PMID:40376748; Supplementary material, supplementary-material3, joces-138-263890-TableS1.xlsx, Sheet1 A5:E10 and A13:E14. / Results, Figure 1A–B (JCS263890F1). Methods on C-terminal labeling and high-resolution microscopy. | supports | The S288C series includes the tagged parent yMS5940, pex11 deletion yMS6654, HO control yMS5987, pex5 deletion yMS5989, pex7 deletion yMS5991 and dci1 deletion yMS5993. These strains carry Pex3–mScarlet and Eci1 with a C-terminal green tag. Genomic C-terminal mNeonGreen masks the terminal targeting motif. Eci1–mNG overlapped Pex3–mScarlet puncta. Higher resolution imaging in the separate pex11 deletion placed Eci1–mNG in the enlarged peroxisomal matrix. |
| fao-import-protein-numbers | PMID:41686312; Table 1, YDR329C (Pex3), oleate and glucose means and standard deviations. / Table 1, YDR244W (Pex5), oleate and glucose means and standard deviations. | supports | For Pex3 the authors estimated 1,501 ± 313 copies per cell on oleate and 586 ± 116 on glucose. This carbon-source comparison did not test a PEX3 deletion. For Pex5 the authors estimated 274 ± 54 copies per cell on oleate and 49 ± 18 on glucose. This carbon-source comparison did not test a PEX3 deletion. |
| fao-import-conditions | PMID:40012703; Figure 2a–d and legend, p. 13. Yeast strains and culture conditions, pp. 23–24, and MS data analysis, p. 26. / Figure 2 legend, p. 13 and MS data analysis, p. 26. See the companion workbook, Table S1c, row 252. | supports | The authors compared acetate-grown yeast lacking Pex3 with wild type. Protein and RNA measurements used the same samples, with three biological replicates. The table flags nominal P values below 0.05. The functional enrichment analysis also used a fold-change filter. The Pex3 ratio in the proteomics output reflects software processing. It does not establish residual protein in the deletion strain. The study measured whole-cell abundance, without assigning subcellular pools from these ratios. |
| fao-import-deletion | DOI:10.15698/mic2025.02.842; Supplemental PDF, Figure S1a–b, p. 2 and Table S3, p. 8, first two S. cerevisiae rows. | supports | BY4741 and its pex3 derivative grew on acetate. The deletion impaired growth on oleate. The normalized Pex3 blot signals for wild type, deletion and plasmid complement were 1.0, 0 and 1.3. Reintroduction of PEX3 restored oleate growth. |
| fao-import-pot1 | DOI:10.15698/mic2025.02.842; Table S1c, A6:N6 (YIL160C). Columns G–J report protein and K–N report transcript. See Table S1d, row 5. / Table S1a, B5:E5 and M5:V5. Table S1b, B11:I11. | supports | The pex3 to wild-type mean ratio for Pot1 was 2.373 at the protein level (P = 2.93e-05) and 2.176 for POT1 RNA (P = 2.68e-12). These P values are nominal. The POT1 protein group lists a single accession, P27796. The three normalized log2 ratios agree with the corresponding imputed columns to six decimal places. The transcript row matches locus YIL160C. |
| fao-import-antibodies | DOI:10.15698/mic2025.02.842; Supplemental PDF, Figure S2a–b, pp. 3–4. Pot1 and Pex5 blots, Pyc1 controls and normalized MS data. / Supplemental PDF, Figure S2c and legend, pp. 3–4. Pot1 and porin, three lanes. | supports | All three relative immunoblot measurements were positive on the log scale for both Pot1 and Pex5 in the deletion relative to wild type. The mass spectrometry data showed the same direction. The single validation blot shows relative Pot1 signals of 1.0 for wild type, 2.2 after loss of Pex3 and 1.4 with plasmid complementation. This panel provides a qualitative check on the three-replicate comparison. |
| fao-import-transcripts | DOI:10.15698/mic2025.02.842; Supplemental PDF, Figure S2e and legend, pp. 3–4. ECI1, PEX5 and POT1 groups. | supports | In a three-replicate qPCR comparison the mean transcript signals for ECI1, PEX5 and POT1 were higher in the mutant than in wild type and lower again after complementation. The graph measures RNA. |
| fao-import-eci1 | DOI:10.15698/mic2025.02.842; Table S1c, A7:N7 (YLR284C). Columns G–J report protein and K–N report transcript. See Table S1d, row 6. / Table S1a, B6:E6 and M6:V6. Table S1b, B28:I28. | supports | The pex3 to wild-type mean ratio for Eci1 was 0.136 at the protein level (P = 3.58e-05) and 1.663 for ECI1 RNA (P = 8.72e-06). These P values are nominal. The ECI1 protein group lists a single accession, Q05871. The three normalized log2 ratios agree with the corresponding imputed columns to six decimal places. The transcript row matches locus YLR284C. |
| fao-import-opposite | PMID:40012703; Results discussing Pox1 and Eci1, pp. 14–16, Figure 3a–b and Discussion on reduced protein levels. | supports | Eci1 and Pox1 declined despite increased transcripts. The authors propose explanations involving protein stability or turnover. The comparisons do not identify a degradation mechanism. |
| fao-import-pex5-response | DOI:10.15698/mic2025.02.842; Table S1c, A8:N8 (YDR244W). Columns G–J report protein and K–N report transcript. See Table S1d, row 7. / Table S1a, B7:E7 and M7:V7. Table S1b, B217:I217. | supports | The pex3 to wild-type mean ratio for Pex5 was 2.735 at the protein level (P = 3.75e-05) and 1.184 for PEX5 RNA (P = 0.0143). These P values are nominal. The PEX5 protein group lists a single accession, P35056. The three normalized log2 ratios agree with the corresponding imputed columns to six decimal places. The transcript row matches locus YDR244W. |
| fao-import-faa2-response | DOI:10.15698/mic2025.02.842; Table S1c, A15:N15 (YER015W). Columns G–J report protein and K–N report transcript. See Table S1d, row 14. / Table S1a, B14:E14 and M14:V14. Table S1b, B9:I9. | supports | The pex3 to wild-type mean ratio for Faa2 was 1.579 at the protein level (P = 0.00068) and 1.927 for FAA2 RNA (P = 2.07e-12). These P values are nominal. The FAA2 protein group lists a single accession, P39518. The three normalized log2 ratios agree with the corresponding imputed columns to six decimal places. The transcript row matches locus YER015W. |
| fao-import-pox1 | DOI:10.15698/mic2025.02.842; Table S1c, A30:N30 (YGL205W). Columns G–J report protein and K–N report transcript. See Table S1d, row 29. / Table S1a, B29:E29 and M29:V29. Table S1b, B3:I3. | supports | The pex3 to wild-type mean ratio for Pox1 was 0.530 at the protein level (P = 0.00171) and 2.600 for POX1 RNA (P = 1.17e-27). These P values are nominal. The POX1 protein group lists a single accession, P13711. The three normalized log2 ratios agree with the corresponding imputed columns to six decimal places. The transcript row matches locus YGL205W. |
| fao-import-fox2 | DOI:10.15698/mic2025.02.842; Table S1c, A46:N46 (YKR009C). Columns G–J report protein and K–N report transcript. See Table S1d, row 45. / Table S1a, B45:E45 and M45:V45. Table S1b, B37:I37. | supports | The pex3 to wild-type mean ratio for Fox2 was 1.402 at the protein level (P = 0.00321) and 1.619 for FOX2 RNA (P = 6.41e-05). These P values are nominal. The FOX2 protein group lists a single accession, Q02207. The three normalized log2 ratios agree with the corresponding imputed columns to six decimal places. The transcript row matches locus YKR009C. |
| fao-import-copy-context | PMID:41686312; Table 1, YIL160C (Pot1), oleate and glucose means and standard deviations. / Table 1, YGL205W (Pox1), oleate and glucose means and standard deviations. | supports | For Pot1 the authors estimated 116,065 ± 21,848 copies per cell on oleate and 7,230 ± 2,197 on glucose. This carbon-source comparison did not test a PEX3 deletion. For Pox1 the authors estimated 51,385 ± 9,549 copies per cell on oleate and 93 ± 25 on glucose. This carbon-source comparison did not test a PEX3 deletion. |
| fao-import-terminus | PMID:8670886; Results p. 3816, Figure 6 p. 3817, trypsin with and without 0.3% Triton X-100. Figure 7B p. 3817, independent lysate activity. Expression constructs and BJ1991 background p. 3820. | supports | The NH epitope on full-length Faa2 with the native EKL terminus remained protected from trypsin until detergent was added. The otherwise matched extra-lysine variant became sensitive to trypsin without detergent. Both variants retained lauroyl-CoA synthetase activity in lysates. The authors report cytoplasmic mislocalization of NH-Faa2 in the pas10-deletion import control. |
| fao-import-oxidase | PMID:11967269; Strains and fractionation, p. 25012. Figure 1A and Results, p. 25013. / Figure 2A–B and corresponding Results, pp. 25013–25014. | supports | In the oleate-grown BJ1991 series, Pox1 was recovered in the organelle pellet in wild type and pex7Δ but shifted to supernatant in pex5Δ. The thiolase control instead shifted to supernatant in pex7Δ. The tagged protein in this comparison was the separate Mdh3 control. Pox1 was protected from protease without detergent in wild type and pex7Δ, but lost protection in pex5Δ and pex3Δ. Pex5 N393D preserved Pox1 protection even though the tagged Mdh3 control lost protection. Thiolase stayed protected in pex5Δ. |
| fao-import-activity | gomodel:YeastPathways_YEAST-FAO-PWY; ./YeastPathways_YEAST-FAO-PWY.json#/facts/41, #/facts/22, #/facts/93 and #/facts/70. Individuals 19, 69, 7, 166 and 28. | supports | The activity assigned to DCI1 is GO:0004165 with input CHEBI:27773 and output CHEBI:50998. Its membership in GO:0019395 concerns this 3-to-2 isomerization. Fact 41 does not specify the 3,5-to-2,4 diene reaction. The controller cannot be transferred between these activities. |
| fao-import-c20 | PMID:10455114; Table I and Enzyme Assays, p. 24515. Results pp. 24518–24519, Figure 5A–C, p. 24519. | supports | The BJ1991 dci1Δ overexpression extract yAG851 gave an absorbance increase for the C20 substrate, reported as 6 nmol/min/mg. The empty vector trace was flat. Purified rat enzyme was the positive control. Activity with the C6 diene was reported without a displayed trace. |
| fao-import-c8 | PMID:19830908; PMC3005976, Table 1, P5–P6, P10–P12, P16, Table 2 and its footnote. | supports | With a C8 diene, wild-type and YOR180c-deletion extracts gave 9.2 and 39.1 mU/mg. Purified MBP-Yor180c from E. coli was below the stated 0.46 mU/mg detection limit. The W3031A comparison differs in strain, preparation and chain length from the earlier BJ1991 assay. |
| fao-import-product | PMID:19830908; PMC3005976, P16, Figure 4A–C and Figure 5A–C captions. | supports | Both yeast extracts showed spectral changes. The HPLC product was compared with a trans-2,trans-4 C8 standard and was present after deletion of YOR180c. The purified reference in the spectral comparison was rat enzyme. The evidence establishes conversion in extracts without identifying the yeast catalyst. |
| fao-import-specificity | PMID:19830908; PMC3005976, P10–P12, P17, P19. | supports | The purified MBP-Eci1 preparation had enoyl isomerase activity without detectable diene isomerization or hydration. The tested Ehd3 fusion lacked all three activities. The authors did not identify the enzyme underlying the C8 activity in the deletion strain. |
| fao-import-annotations | UniProtKB:Q08558; #/comments/0, #/comments/1/reaction, #/comments/1/physiologicalReactions/0 | supports | The reviewed record names master 45240 and direction 45241 for Dci1. Both reaction annotations cite PMID 10455114. They reproduce an attribution based on the overexpression study and supply no independent purified yeast assay. |
| fao-import-reductase | PMID:16040271; Reprint pp. 208–210, Figures 3 and 5 and associated text, thesis PDF pages 84–86. | supports | A peroxisomal PHA reporter measured products from rumenic acid in BJ1991 derivatives. The dci1 single deletion retained about half the wild-type polymer and the dci1 sps19 double deletion retained about 70%. The proposed C12 route and readout differ from the oleate experiments. |
| fao-import-collection | https://rest.uniprot.org/uniprotkb/stream?query=taxonomy_id%3A559292+AND+reviewed%3Atrue&amp;format=json&amp;fields=accession%2Cprotein_name%2Cxref_sgd%2Ccc_cofactor%2Corganism_id%2Ccc_caution; Reviewed S288C collection, UniProtKB 2026_03, #/results/802 and #/results/1143. Compare the individual records in 2026_04. | supports | The P28795 and P35056 entries each have a unique SGD cross-reference among 6,733 reviewed entries. Their recommended names, gene symbols, organism and SGD identifiers agree with the current individual records. Assay strains are specified separately. |

## Limits And Additional Notes

- The upstream assay used yeast lysate plus a rat reporter and did not resolve the individual endogenous isomerase.
- The 3,5 intermediate was inferred through the coupled assay. The A300 measurement is a conjugated-diene readout and does not independently identify all five double-bond geometries.
- The rumenic-acid PHA reporter samples a differently configured C12 branch and does not quantify C20 native flux.
- The historical Sps19 product-geometry and Eci1 preparation limitations remain in force.
- The 1994 mitochondrial experiment did not measure the location of full-length wild-type Faa2 in intact cells. The 1996 full-length localization experiment used an N-terminal tag under an oleate-inducible promoter.
- The LoQAtE Faa2 fusion places GFP after the protein’s native C terminus. The 1996 extra-lysine control establishes sensitivity to one specific C-terminal extension. A matched comparison is needed to establish the effect of GFP on Faa2 targeting.
- The fluorescence baseline was below threshold, so the stress calls do not establish redistribution. Localization of the untagged protein or its catalytic activity under those conditions was not measured.
- The 1999 Gurvitz publisher PDF was inspected directly. The Geisbrecht, Yang, Dmochowska and Karpichev comparisons added here use their indexed abstracts. The latter do not support a complete comparison of reporter designs or strain backgrounds.
- The BJ1991 Table III percentages describe one colony count comparison. They do not measure metabolic flux or identify the native diene isomerase.
- The yeast trans/trans reductase assay distinguishes double-bond position. It does not determine product geometry or directly test the 2E,4Z substrate. Tag placement and sequence differences also constrain comparison of Eci1 and Sps19 preparations.
- The cofactor survey, receptor assays and homology model do not establish the number of FAD molecules bound to Pox1. A Fat1 topology study examined the plasma membrane. Hydrolysis during long-chain entry does not identify Tes1 as the import hydrolase.
- The mitochondrial Pot1 screen lacked a separate biochemical confirmation for that row. Fractionation, tagged reporters and enzyme assays have different spatial resolution. The corrected Table S1 and the LoQAtE workbook represent one screen.
- The thiolase substrate proposal is supported at indexed abstract scope and by inspection of the unliganded structure. The construct descriptions for Fox2 and Fat1 and the Faa1 kinetic summaries contain internal differences recorded at the affected edges.
- The Pex3 comparison reports whole-cell responses to organelle loss. It does not show direct binding of Pex3 to these proteins. The FOX2 response met a nominal P value criterion but fell below the enrichment fold-change threshold. The Pex3 deletion blot and the software caveat control interpretation of the apparent residual Pex3 ratio.
- The three technical repeats in each reporter comparison represent one experiment. The two conditions in the absolute proteome study differ from the acetate deletion series. Neither the total copy numbers nor the relative abundance ratios measure import rates or physical stoichiometry.
- The PAS10 comparison is stated in the paper. The displayed Faa2 protection assay tests a terminal extension instead. The older reports of Eci1 receptor dependence remain at abstract scope.
- The residual Eci1 puncta limit the inference from loss of Dci1. Protein and transcript changes after loss of Pex3 differ in direction for Eci1 and Pox1. Neither comparison identifies the diene isomerase.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T103054Z-yeast-fatty-acid-import-and-diene-specificity
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of fatty acid oxidation pathway
started_at: '2026-12-20T10:30:50.464578Z'
finished_at: '2026-12-20T10:30:54.468049Z'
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
summary: The yeast graph distinguishes effects of Pex5 on cargo import, Dci1 on Eci1
  targeting and loss of Pex3 on localization and abundance. The native enzyme for
  diene isomerization remains unidentified.
source:
  git_revision: a399e5a39d992ed1fd7f184045623c0b8d9232d8
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 00a33ced7e572adac6c0c5c58206de15c173735d616d404916372eddb089358e
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 13af76ce8a601f3ca5c5be41a34214c4055385a86ae44c05091cc10919b37845
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: dd62b7fbee0a6b833401581949dc4eea7a942aa581f568ea8da024d21f69a01e
    role: context
  - path: data/pathways/fatty-acid-oxidation-pathway.yaml
    sha256: 75d2ea791f00bd48d531b2118d815dc81586f3d8471eb7b56beb956f1ea62e54
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-compartments-and-substrate-evidence-1220-application.json
    sha256: 8053648e6437bf31e887af637b8db75c96884451a980e8ee7164ef1345e6a608
    role: context
  - path: reviews/structured/20261219T104733Z-yeast-peroxisomal-oxidation-and-diene-fates/review.yaml
    sha256: f6ca8337270a665b8cd9c3997bc8f5487bc5f958e890440369409d74f8766b65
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
- target_id: gomodel:YeastPathways_YEAST-FAO-PWY
  path: data/pathways/fatty-acid-oxidation-pathway.yaml
  label: fatty acid oxidation pathway
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/fatty-acid-oxidation-pathway.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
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
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-compartments-and-substrate-evidence-1220/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-compartments-and-substrate-evidence-1220/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 9386.25s (2:36:26)
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/fatty-acid-oxidation-pathway.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-20T10:30:54.468049Z'
  support: supports
  snapshot_sha256: 75d2ea791f00bd48d531b2118d815dc81586f3d8471eb7b56beb956f1ea62e54
  summary: The record has 188 top-level edges and 88 references. The cargo controls
    distinguish Pox1 import from conventional terminal signal recognition. The Pex3
    deletion affects Pox1 and thiolase protection together. In a separate acetate
    comparison, Eci1 and Pox1 protein decreased despite increased transcripts. Blots
    support increases in Pex5 and Pot1. Residual puncta constrain the claim that Dci1
    is required for Eci1 targeting.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261219T104733Z-yeast-peroxisomal-oxidation-and-diene-fates/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-20T10:30:54.468049Z'
  support: context_only
  snapshot_sha256: f6ca8337270a665b8cd9c3997bc8f5487bc5f958e890440369409d74f8766b65
  summary: Retain the resolved C20 substrate connection. Keep the catalyst finding
    open and diene pathway membership predicted. Growth, reporter localization and
    relative protein abundance cannot identify the catalyst of a specific diene conversion.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_YEAST-FAO-PWY
  locator: .temp/causal-graphs-2026-12-10/yeast-compartments-and-substrate-evidence-1220/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/yeast-compartments-and-substrate-evidence-1220/final-output-checks.json
  accessed_at: '2026-12-20T10:30:54.468049Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. The source mappings are unchanged. The primary and auxiliary source files
    are distinguished by their checksums.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/yeast-compartments-and-substrate-evidence-1220-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-20T10:30:54.468049Z'
  support: supports
  snapshot_sha256: 8053648e6437bf31e887af637b8db75c96884451a980e8ee7164ef1345e6a608
  summary: The cargo controls distinguish Pox1 import from conventional terminal signal
    recognition. The Pex3 deletion affects Pox1 and thiolase protection together.
    In a separate acetate comparison, Eci1 and Pox1 protein decreased despite increased
    transcripts. Blots support increases in Pex5 and Pot1. Residual puncta constrain
    the claim that Dci1 is required for Eci1 targeting.
- evidence_id: dci-matrix
  kind: primary_source
  reference: PMID:10381339
  locator: Geisbrecht et al. 1999, indexed abstract, second and third sentences and
    later import observation.
  snapshot_sha256: b8b7b245b02c04732d1d565174e7d066d9a89dbe6fdfda1ec5d8548e1eeacf7a
  support: supports
  summary: The authors report PEX8-dependent GFP targeting and mass spectrometric
    detection in a peroxisomal matrix preparation. They report impaired Eci1 import
    following YOR180C deletion.
  accessed_at: '2026-12-17T17:33:03.470308Z'
- evidence_id: dci-fig2c
  kind: primary_source
  reference: PMID:10455114
  locator: Gurvitz et al., Table I and Experimental Procedures, p. 24515, Results
    p. 24517 and Figure 2C, p. 24518.
  snapshot_sha256: 072ce8a0693c6d1d8502f60a515efa412618a5563a7a09a1f7573a836eb036d8
  support: supports
  summary: The reporter appears punctate in BJ1991 and diffuse in the pex6 deletion
    strain. The Figure 2C caption and Methods agree on GFP-Dci1. The plasmid names
    in Table I reverse the order. This establishes localization of the tested fusion.
  accessed_at: '2026-12-17T17:33:03.470308Z'
- evidence_id: dci-survival
  kind: primary_source
  reference: PMID:10455114
  locator: Gurvitz et al., Results p. 24518, Figure 4 and Table III, p. 24519.
  snapshot_sha256: 072ce8a0693c6d1d8502f60a515efa412618a5563a7a09a1f7573a836eb036d8
  support: supports
  summary: The BJ1991 derivatives lacking DCI1, ECI1 or POX1 gave 110%, 18% and 9%
    of the wild-type colony count, respectively. The comparison measures viability
    in an oleate experiment.
  accessed_at: '2026-12-17T17:33:03.470308Z'
- evidence_id: pox-phenotype
  kind: primary_source
  reference: PMID:2189786
  locator: Dmochowska et al., indexed abstract, gene identification and disruption
    phenotype.
  snapshot_sha256: b28ead499cf49c0eafcc6c485657b45371466c83aca2ac3234a8cbb4a3ce1cb3
  support: supports
  summary: The study identified POX1 by homology and reported reduced growth on oleate
    after disruption. The genetic observation supports physiological involvement without
    identifying a purified enzyme product.
  accessed_at: '2026-12-17T17:33:03.470308Z'
- evidence_id: eci-activity
  kind: primary_source
  reference: PMID:9837886
  locator: Geisbrecht et al. 1998, indexed abstract, growth, loss of activity and
    bacterially expressed enzyme.
  snapshot_sha256: 14ff0890e91ca802c23bbdf2b9a0c8d2ccce7b8032a979f73d2d91bbb35a0273
  support: supports
  summary: YLR284C loss eliminated detectable isomerase activity. The expressed enzyme
    converted a cis-3 C8 substrate to the trans-2 product. The corrected fluorescence
    panel is excluded from this evidence.
  accessed_at: '2026-12-17T17:33:03.470308Z'
- evidence_id: eci-targeting
  kind: primary_source
  reference: PMID:11302517
  locator: Yang et al., indexed abstract, GFP fusion and terminal HRL comparisons.
  snapshot_sha256: 33e9a7a39016c1e1500aa64319bad2bcacc7bf4401e7e29ecdcf2fd16962dad2
  support: supports
  summary: The GFP fusion required Dci1. An exposed HRL could instead support targeting
    when Dci1 was absent. This limits generalization to all forms of Eci1.
  accessed_at: '2026-12-17T17:33:03.470308Z'
- evidence_id: dci-eci-location
  kind: primary_source
  reference: PMID:10639339
  locator: Karpichev and Small, indexed abstract, localization and receptor comparisons.
  snapshot_sha256: 10db6b720ffe4a58f75e8d1d4cc73d49213cf58e155b0fee4735638ecfe4b780
  support: supports
  summary: Both proteins were reported in peroxisomes. The receptor comparisons differ
    from the dependencies reported for other constructs. The indexed abstract does
    not permit a matched comparison of the constructs.
  accessed_at: '2026-12-17T17:33:03.470308Z'
- evidence_id: coupled-c20-entry
  kind: primary_source
  reference: PMID:10455114 https://doi.org/10.1074/jbc.274.35.24514
  locator: Original JBC Table I and Enzyme Assays p. 24515; Results below Fig. 5 on
    p. 24519.
  snapshot_sha256: 072ce8a0693c6d1d8502f60a515efa412618a5563a7a09a1f7573a836eb036d8
  support: supports
  summary: In oleate-grown BJ1991 eci1-deletion lysates, endogenous Pox1 supplied
    the 2,5 intermediate and the DCI1-enriched extract supported formation of the
    3,5 intermediate. The reporter reaction used excess purified recombinant rat di-isomerase.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: c20-extract-traces
  kind: primary_source
  reference: PMID:10455114 https://doi.org/10.1074/jbc.274.35.24514
  locator: Original Fig. 5A–C, Table III and accompanying Results p. 24519.
  snapshot_sha256: 072ce8a0693c6d1d8502f60a515efa412618a5563a7a09a1f7573a836eb036d8
  support: supports
  summary: The C20 diene assay in the dci1-deletion background showed a flat vector
    trace, an A300 increase in the enriched yAG851 soluble extract at 6 nmol/min/mg
    and a separate rat positive control. Wild-type-like growth in the single dci1
    deletion did not establish an obligatory native reaction.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fox2-utilization
  kind: primary_source
  reference: PMID:11032827 https://doi.org/10.1074/jbc.M003305200
  locator: Original JBC Fig. 5 p. 900 and Figs. 6–7 p. 901, accompanying Results and
    strain table.
  snapshot_sha256: ff498cdaf8508c48889f575a8663206884ee86eb6c2d40a00fb15c260d3c22a0
  support: supports
  summary: The clearing assays compare two substrate geometries, deletion backgrounds,
    and native and rat complementation constructs. They support a possible direct
    downstream route in the reported yeast context.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: rumenic-reporter
  kind: primary_source
  reference: PMID:16040271 https://doi.org/10.1016/j.bbalip.2005.06.003
  locator: Original published article reproduced in UFRGS dissertation, pp. 205, 208–211;
    Fig. 5, especially the values beneath each histogram.
  snapshot_sha256: 4e135d25b8816d131542fa8b3f959eff1de8fa360e9d9160bc74d38c5400f9ac
  support: supports
  summary: After rumenic acid feeding, the PHA reporter gave 16.1 ± 2.4 in wild type,
    8.2 ± 1.1 in dci1Δ and 11.8 ± 1.7 in dci1Δ sps19Δ, in the figure’s PHA/dry-weight
    units × 10⁻⁴. The proposed 3Z,5E C12 intermediate is distinct from the C20 3E,5Z
    substrate.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: c20-chemical-roles
  kind: authority
  reference: Rhea release 142, RHEA:45230 and RHEA:45225
  locator: Directional and master RDF objects, substrate and product side URIs and
    contains1 participants.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved Δ2-to-Δ3 and C20 di-isomerization equations identify the formal
    material roles. The first is oriented right-to-left relative to its master, and
    the second left-to-right.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: c20-class
  kind: database
  reference: CHEBI:85090 https://www.ebi.ac.uk/chebi/CHEBI:85090
  locator: Public compound, default_structure, chemical_data and outgoing is-a relation
    to CHEBI:85110.
  snapshot_sha256: 4c746dd147ea7cc4123f61fdfe8e0f6b9785fcc6ad82cf1a808bef197fc01047
  support: supports
  summary: The 3E,5Z C20 pentaenoyl-CoA is an explicit member of the formal 3E,5Z-dienoyl
    substrate class.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: c20-input-stereochemistry
  kind: database
  reference: CHEBI:233774 https://www.ebi.ac.uk/chebi/CHEBI:233774
  locator: Public compound ascii_name, default_structure.standard_inchi and chemical_data;
    comparison with release 255.
  snapshot_sha256: e086198748e9dfdb87d0faeeecff299c43d1577a51cf4ae8d7f8a430665aab3a
  support: supports
  summary: The 2E,5Z,8Z,11Z,14Z intermediate has five double bonds. The issued ChEBI
    ion and the original study anchor its identity; neither its exact chemical structure
    nor the first two steps depend on a preliminary reaction name.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: rhea-family-status
  kind: database
  reference: Rhea SPARQL endpoint https://sparql.rhea-db.org/sparql
  locator: Issuer results for master accessions 84859, 84503, 45224 and 45228.
  snapshot_sha256: c958268537c82a156d03cb20d64bcad35027b755792a32ce9fdeff9c6f16d53c
  support: supports
  summary: Rhea returned preliminary status for the first two specific C20 families.
    The selected class and C20 di-isomerization masters were approved, in agreement
    with the release RDF.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: faa2-issuer-locations
  kind: database
  reference: UniProtKB:P39518
  locator: Entry version 194, SUBCELLULAR LOCATION, two location terms, their ECO-linked
    publications, topology, orientation and PTS1 import note.
  snapshot_sha256: ae33b49ce1fb631649666837a26d28b90bf92c759eac004097c65a111a764f66
  support: supports
  summary: The reviewed entry assigns broad cytoplasm from the 1994 paper and peripheral,
    matrix-side peroxisomal membrane from the 1996 paper.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: faa2-fragment-import
  kind: primary_source
  reference: PMID:7988550
  locator: Original p. 5531 abstract, pp. 5535–5536 Results, Figure 6 p. 5536 and
    import Methods p. 5537.
  snapshot_sha256: c3c80d813af423da1161e7849c0c827e58a618a16f957d7aff9c4f2015f028a7
  support: supports
  summary: Only the extended N-terminal suppressor fragment entered isolated mitochondria
    in the in vitro test. Proteinase K and valinomycin distinguished import. Wild-type
    full-length cytosolic location was a hypothesis.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: faa2-membrane-location
  kind: primary_source
  reference: PMID:8670886
  locator: Results pp. 3815–3817, Figure 5A–B p. 3816, Figures 6 and 7B p. 3817 and
    construct methods p. 3820.
  snapshot_sha256: 1e2b4c6dce79ea7a2fec31f697564842e55033390b7284ab991dbb9b4691ea46
  support: supports
  summary: In oleate-grown BJ1991-derived cells, the full-length N-terminally tagged
    construct with its native terminus cofractionated with the peroxisomal markers
    and localized to the membrane by immunogold microscopy. Detergent-dependent protease
    protection established the inner orientation. A C-terminal lysine extension disrupted
    targeting while retaining lysate activity.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: faa2-screen-design
  kind: primary_source
  reference: DOI:10.1083/jcb.201301120
  locator: Original 2013 JCB pp. 839–840, Figure 1a–b and Methods pp. 847–848.
  snapshot_sha256: 8474d94c7a20cbd3a05ebaaa753dd867c61c2d24bf764e9a37e2438155876f3c
  support: supports
  summary: The stress screen used C-terminal GFP, condition-matched autofluorescence
    thresholds from a strain without GFP and constitutive mCherry for cell segmentation.
    Manual image inspection assigned compartments. DTT, hydrogen peroxide and nitrogen
    starvation were sampled after 3 h, 60 min and 15 h, respectively.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: faa2-workbook
  kind: primary_source
  reference: PMID:24150937, LoQAtE Proteome Summary
  locator: Original worksheet Sheet1, header row 1 and YER015W/FAA2 row 3080. Localization
    fields F/K/P/U, abundance flags J/O/T and separate genetic conditions V/AA.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: The GFP fusion was below threshold in the control and scored cytosolic
    in the three environmental stress conditions. The separate abundance flags were
    zero. These data cannot establish movement of untagged Faa2 or the site of enzymatic
    activity.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: model-activities
  kind: database
  reference: gomodel:YeastPathways_YEAST-FAO-PWY
  locator: YeastPathways_YEAST-FAO-PWY.json, all 98 facts, especially 13, 22, 41,
    70, 92 and 93.
  snapshot_sha256: 7a6999245e9265f2167d6e47c7565adb17433ad26611f1a877dc79564279523b
  support: supports
  summary: The model places a GO:0004165 activity in the pathway and connects it to
    Dci1. Its inputs and outputs differ from diene isomerization. Fact 13 specifies
    a saturated ligase product but lacks its own evidence. The other 97 carry ECO:0000245.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: protein-collection
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/stream?query=taxonomy_id%3A559292+AND+reviewed%3Atrue&format=json&fields=accession%2Cprotein_name%2Cxref_sgd%2Ccc_cofactor%2Corganism_id%2Ccc_caution
  locator: Reviewed taxonomy 559292 collection, 2026_03, 6,733 results. SGD cross-references
    in results 771, 826, 1321, 1536, 1562, 1826, 1993, 2412, 2689, 2894 and 3301.
  snapshot_sha256: 1378282d22c5518215707964664b55946f468ba74a227a6ea1bbf27db69ddbc4
  support: supports
  summary: The ten prior SGD mappings and the TES1 mapping agree with the corresponding
    individual records. These identify the reference proteins. They do not establish
    equivalence to experimental inserts.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: orientation-table
  kind: database
  reference: https://ftp.expasy.org/databases/rhea/tsv/rhea-directions.tsv
  locator: Rhea 142 directions TSV. Rows for masters 26526 and 21564, RHEA_ID_RL column.
    Compare 45228 across LR and RL.
  snapshot_sha256: deae1911da372c70ee8fc97992809c7923e63b288a8702fc4396edcb2633fb04
  support: supports
  summary: The table confirms right-to-left hydration and cleavage for 26528 and 21566.
    The two orientations of the 45228 isomerization have different uses in the model.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: yeast-rhea-26528
  kind: database
  reference: RHEA:26528
  locator: Rhea 142 RDF, directional equation, substrates, products and participant
    coefficients. 26526_R to 26526_L.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Hydration consumes a trans-2 ester and water and yields a 3R hydroxyacyl
    ester. The master starts with dehydration.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: yeast-rhea-32712
  kind: database
  reference: RHEA:32712
  locator: Rhea 142 RDF, directional equation, substrates, products and participant
    coefficients. 32711_L to 32711_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Oxidation uses the same 3R ester and NAD⁺. Its keto product is the thiolase
    substrate.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: yeast-rhea-21566
  kind: database
  reference: RHEA:21566
  locator: Rhea 142 RDF, directional equation, substrates, products and participant
    coefficients. 21564_R to 21564_L.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Cleavage consumes one keto thioester and one CoA. Condensation is the opposite
    orientation.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: yeast-rhea-38960
  kind: database
  reference: RHEA:38960
  locator: Rhea 142 RDF, directional equation, substrates, products and participant
    coefficients. 38959_L to 38959_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The first oxidation consumes oxygen and gives peroxide. Its product carries
    the 2E bond needed for hydration.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: yeast-rhea-54537
  kind: database
  reference: RHEA:54537
  locator: Rhea 142 RDF, directional equation, substrates, products and participant
    coefficients. 54536_L to 54536_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: This activation specifies a very long chain. Its compatibility with the
    oxidase still depends on saturation.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: yeast-rhea-15422
  kind: database
  reference: RHEA:15422
  locator: Rhea 142 RDF, directional equation, substrates, products and participant
    coefficients. 15421_L to 15421_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The equation supports the ATP, CoA, AMP and diphosphate roles. It has broader
    product scope than the four imported ligase activities.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: yeast-rhea-33608
  kind: database
  reference: RHEA:33608
  locator: Rhea 142 RDF, directional equation, substrates, products and participant
    coefficients. 33607_L to 33607_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Oleoyl-CoA retains the 9Z double bond. Its formation cannot be recorded
    as production of saturated fatty acyl-CoA.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: yeast-rhea-45901
  kind: database
  reference: RHEA:45901
  locator: Rhea 142 RDF, directional equation, substrates, products and participant
    coefficients. 45900_L to 45900_R, master cross-reference GO:0004165.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The cis-3 substrate yields a trans-2 product with position 4 saturated.
    This differs from a 2,4 diene.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: yeast-rhea-45229
  kind: database
  reference: RHEA:45229
  locator: Rhea 142 RDF, directional equation, substrates, products and participant
    coefficients. 45228_L to 45228_R, master cross-reference GO:0004165.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The trans-3 substrate gives the same trans-2 product class as the cis-3
    reaction.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: yeast-rhea-45230
  kind: database
  reference: RHEA:45230
  locator: Rhea 142 RDF, directional equation, substrates, products and participant
    coefficients. 45228_R to 45228_L.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Reverse positional isomerization gives a 3E product. The broad class does
    not specify a C20 substrate or the native yeast enzyme.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: yeast-rhea-45241
  kind: database
  reference: RHEA:45241
  locator: Rhea 142 RDF, directional equation, substrates, products and participant
    coefficients. 45240_L to 45240_R, master cross-reference GO:0051750.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The 3E,5Z substrate gives a 2E,4E diene. The GO activity differs from the
    one attached to Dci1 in this imported model.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: yeast-rhea-45225
  kind: database
  reference: RHEA:45225
  locator: Rhea 142 RDF, directional equation, substrates, products and participant
    coefficients. 45224_L to 45224_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The specific C20 equation retains the distal 8Z, 11Z and 14Z double bonds.
    The formal geometry is more precise than a spectral readout.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: yeast-rhea-45913
  kind: database
  reference: RHEA:45913
  locator: Rhea 142 RDF, directional equation, substrates, products and participant
    coefficients. 45912_L to 45912_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The substrate is 2E,4E. The assigned 3E geometry of the reduction product
    exceeds the specificity of the original product assay.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: yeast-rhea-61893
  kind: database
  reference: RHEA:61893
  locator: Rhea 142 RDF, directional equation, substrates, products and participant
    coefficients. 61892_L to 61892_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The 2E,4Z reaction consumes NADPH and a proton. The purified trans/trans
    assay does not directly test this isomer.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: yeast-rhea-16782
  kind: database
  reference: RHEA:16782
  locator: Rhea 142 RDF, directional equation, substrates, products and participant
    coefficients. 16781_L to 16781_R, master EC field.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The equation specifies hydrolysis with one water and free CoA release.
    It supplies generic stoichiometry without transferring EC 3.1.2.20 to the yeast
    protein.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: yeast-class-71627
  kind: database
  reference: CHEBI:71627
  locator: ChEBI 255, selected_rows for CHEBI:71627 and related labels, definitions
    and subclass links in the shared extraction.
  snapshot_sha256: f3f68bb96ffdb08305e195257465001538f82f3dcb24e04d655963101ab2ce46
  support: supports
  summary: The model input requires saturation at positions 2–4. This requirement
    alone permits unsaturation farther along the chain.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: yeast-class-77332
  kind: database
  reference: CHEBI:77332
  locator: ChEBI 255, selected_rows for CHEBI:77332 and related labels, definitions
    and subclass links in the shared extraction.
  snapshot_sha256: f3f68bb96ffdb08305e195257465001538f82f3dcb24e04d655963101ab2ce46
  support: supports
  summary: The modeled product is fully saturated. Only the saturated subset of the
    input class gives this product upon activation.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: yeast-class-65111
  kind: database
  reference: CHEBI:65111
  locator: ChEBI 255, selected_rows for CHEBI:65111 and related labels, definitions
    and subclass links in the shared extraction.
  snapshot_sha256: f3f68bb96ffdb08305e195257465001538f82f3dcb24e04d655963101ab2ce46
  support: supports
  summary: This oxidase substrate class is included in the acyl-CoA products of thiolysis.
    The inclusion cannot be reversed.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: yeast-class-138261
  kind: database
  reference: CHEBI:138261
  locator: ChEBI 255, selected_rows for CHEBI:138261 and related labels, definitions
    and subclass links in the shared extraction.
  snapshot_sha256: f3f68bb96ffdb08305e195257465001538f82f3dcb24e04d655963101ab2ce46
  support: supports
  summary: Very-long-chain acyl-CoA is specified by chain length. The oxidase requires
    additional structural compatibility.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: yeast-class-85489
  kind: database
  reference: CHEBI:85489
  locator: ChEBI 255, selected_rows for CHEBI:85489 and related labels, definitions
    and subclass links in the shared extraction.
  snapshot_sha256: f3f68bb96ffdb08305e195257465001538f82f3dcb24e04d655963101ab2ce46
  support: supports
  summary: The cis-3 thioester is an acyl-CoA. Its inclusion supports a conditional
    route from thiolysis to isomerization.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: yeast-class-85091
  kind: database
  reference: CHEBI:85091
  locator: ChEBI 255, selected_rows for CHEBI:85091 and related labels, definitions
    and subclass links in the shared extraction.
  snapshot_sha256: f3f68bb96ffdb08305e195257465001538f82f3dcb24e04d655963101ab2ce46
  support: supports
  summary: The C20 2E,4E product falls under the diene and enoyl classes through 85111
    and 85101. That hierarchy alone cannot select hydration or reduction.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: yeast-class-85099
  kind: database
  reference: CHEBI:85099
  locator: ChEBI 255, selected_rows for CHEBI:85099 and related labels, definitions
    and subclass links in the shared extraction.
  snapshot_sha256: f3f68bb96ffdb08305e195257465001538f82f3dcb24e04d655963101ab2ce46
  support: supports
  summary: The 2E,4Z isomer is a trans-2 enoyl thioester. Its second double bond distinguishes
    it from the trans/trans product.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: yeast-class-58856
  kind: database
  reference: CHEBI:58856
  locator: ChEBI 255, selected_rows for CHEBI:58856 and related labels, definitions
    and subclass links in the shared extraction.
  snapshot_sha256: f3f68bb96ffdb08305e195257465001538f82f3dcb24e04d655963101ab2ce46
  support: supports
  summary: The 2E C20 intermediate falls within the enoyl product class through 233774
    and 83727. The chemical hierarchy does not identify a catalyst.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: yeast-class-58521
  kind: database
  reference: CHEBI:58521
  locator: ChEBI 255, selected_rows for CHEBI:58521 and related labels, definitions
    and subclass links in the shared extraction.
  snapshot_sha256: f3f68bb96ffdb08305e195257465001538f82f3dcb24e04d655963101ab2ce46
  support: supports
  summary: The C20 3E,5Z example falls within the trans-3 class via 85090 and 85110.
    This is a class relationship, independent of the conversion assay.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: fox2-specificity
  kind: primary_source
  reference: PMID:1551874
  locator: Pages 6647–6653, Figures 2–3 and 5–9, miniprint construction and purification,
    Table 1.
  snapshot_sha256: 38e4b6db0dca5a14a60961af3c3b91549cafd93791584ad5d1cde3de49b9daa0
  support: supports
  summary: The full protein coupled hydration to D-specific oxidation. The shortened
    preparation retained oxidation. The construct account describes a 304-residue
    loss and a 33-residue addition. The caption reports another length. Assembly also
    changed.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: fox2-reference
  kind: database
  reference: UniProtKB:Q02207
  locator: Comments 0–5 and sequence.
  snapshot_sha256: 991dcff65da7fba4a56efcf047ebdbf06ac4c2ad1dcd148be216dfb646a52be0
  support: supports
  summary: The catalytic annotations share a 3R intermediate. The function text mentions
    epimerization, which the stereochemical study did not require. The monomer annotation
    rests on similarity.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: thiolase-endogenous
  kind: primary_source
  reference: PMID:7754706
  locator: Pages 1173–1180, purification, Table 1, Figures 1–6 and N-terminal analysis.
  snapshot_sha256: 992fb08b1489174652c84d2fe7978cdd6e111171c8431c27be1ea312d7de1246
  support: supports
  summary: The X2180-1A preparation supports a dimer. The authors considered loss
    of five residues a likely purification artifact. Activity, marker separation,
    immunolabeling and complementation support peroxisomal thiolase.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: thiolase-proposal
  kind: primary_source
  reference: PMID:9402066
  locator: Europe PMC indexed abstract, description of structure and substrate modeling.
  snapshot_sha256: 085e3d95f5f1cb98f1f00f4e9628d7766f63693ec3df4b27a167a08ebaa2de84
  support: supports
  summary: The structure was unliganded. The proposed placement of acetoacetyl-CoA
    was a model.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: thiolase-structure
  kind: database
  reference: DOI:10.2210/pdb1afw/pdb
  locator: 1AFW, assembly 1, entity, alignment and atomic coordinates, chains A and
    B.
  snapshot_sha256: 3d958b07b5a0a8fe6619e70779c1194b56683c3e0bc4a9f59ffef5b96b3c4699
  support: supports
  summary: The deposited dimer spans reference residues 25–417 on both chains. The
    model includes a diol and water but no bound thioester. The N terminus differs
    from that of the biochemical preparation.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: thiolase-ims
  kind: primary_source
  reference: PMID:22984289
  locator: PMC3518125 Table I, YIL160C and footnotes, YPH499 SILAC design and Results
    on biochemical confirmation.
  snapshot_sha256: 4a5b8ff533f6dd696b260eba2472cafe853f96831c99d8e5bffb68c872f621b1
  support: supports
  summary: Pot1 appeared in the mitochondrial release screen. Its row lacks the additional
    confirmation mark. This secondary location remains a prediction and provides no
    evidence of mitochondrial thiolysis.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: oxidase-import
  kind: primary_source
  reference: PMID:11967269
  locator: Pages 25012–25017, Figures 1–3 and 9, fractionation, protease protection
    and fusion controls.
  snapshot_sha256: a7af98e8bb10025a019f245ddf0a987ce89fa472d269f4784fbc4bf671d0a3b9
  support: supports
  summary: Pox1 import depended on Pex5 but persisted in the N393D comparison that
    affected a conventional cargo. The binding comparison used recombinant fusions.
    The fractionation controls included thiolase.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: entry-reporters
  kind: primary_source
  reference: PMID:22493507
  locator: Pages 20145–20152, Figures 2–7, gradient controls, oxygen labeling and
    strain comparisons.
  snapshot_sha256: 542a48bfd04b9b3d84912733f5632c86ecffabe2f9ea57b37c861fb5099cb8f7
  support: supports
  summary: The CPT2 reporter supports hydrolysis and reactivation for oleate. The
    C22 series implicates Faa2 and Fat1. The Figure 5B triple-deletion profile differs
    from the wording on p. 20148. Figure 6 separately compares the two ligases.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: fat1-yeast-control
  kind: primary_source
  reference: PMID:15699031
  locator: Pages 16830–16835, construct account and Tables I–VI.
  snapshot_sha256: 645c043df943a06af0deeb727930c068e3deda49f14ce8eabcaeabd664f603fc
  support: supports
  summary: Only the yeast comparator is used here. T7-Fat1 elevated C24 synthetase
    activity in extracts retaining FAA4, with a separate fluorescent uptake readout.
    The prose and table differ on the template for pDB304.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: synthetase-panel
  kind: primary_source
  reference: PMID:8206942
  locator: Pages 16349–16355, expression and assay sections, Equation 1, Figures 1–8
    and Table I.
  snapshot_sha256: 9e22f7bb1e6c27ec3c1b0525dcc392fbfbf7b5069fdde986fb27a44313d9ffa0
  support: supports
  summary: Tagged Faa1, Faa2 and Faa3 activate overlapping substrate classes. Faa3
    favored the tested cis-9 monoenes. The coupled assay used a Candida oxidase. The
    metabolic labeling series tested untagged enzymes in bacteria. Neither measures
    a transfer to Pox1.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: cellular-activation
  kind: primary_source
  reference: PMID:11477098
  locator: Pages 37052–37056, strain panel, Figures 1–5 and Tables I–III.
  snapshot_sha256: 69f9f37508c4eb1777f30a561c66b4e68b2c7a46cec9bbd38e3b96821d4ffade
  support: supports
  summary: The FAA1 and FAA4 deletions affected oleoyl-CoA formation and oxidation.
    The filtration assay had a clumping problem in the double deletion. Comparing
    that strain to the four-gene deletion cannot isolate a contribution from Faa3.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: faa1-kinetics
  kind: primary_source
  reference: PMID:17604220
  locator: PMC2223485, preparation and product assays, Tables I and II, legends for
    Figures 2, 4 and 5, abstract and Results.
  snapshot_sha256: 6c66426c486c60d6819ebcd76a971d046e85fd8d9de879a9bec9652c6f3f9dce
  support: supports
  summary: Recombinant Faa1 activated oleate with magnesium. AMP and diphosphate inhibited
    turnover. The reported substrate affinity differs between abstract and Results.
    The fixed oleate concentrations in the Figure 4C legend and Table II also differ.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: faa1-abstract
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A17604220+AND+SRC%3AMED&format=json&resultType=core
  locator: Europe PMC MED result 0, abstractText and identifier block for PMID 17604220.
  snapshot_sha256: c2de6bb8c4e943139083bd553c836b58878e9caef250ea7b3db3f5ce5f6d8bd0
  support: supports
  summary: The indexed abstract also gives 71.1 µM for oleate, in contrast to 55.1
    µM in the manuscript Results. These are two representations of one study.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: faa1-plots
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC2223485/
  locator: PMC2223485, nihms31264f1, f2, f4 and f5 images, with their manuscript legends.
  snapshot_sha256: f4915fb0bf12ea02e20062784a9d7c6dd9b74d9e2e7b161de3c2d83eb2948cf5
  support: supports
  summary: The purification, substrate and product series concern a defined tagged
    preparation. The inhibition series use different varied substrates. The plots
    do not measure cellular feedback.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: acyl-localization
  kind: primary_source
  reference: PMID:27136724
  locator: PMC4853782, Figures 1c,e–h and 4c–g, yeast strains, plasmids and ACS assay.
  snapshot_sha256: 499d7adccc7f0d545f1cb93e65593d0cbfffceefb5a73383251a2af6fd8ab796
  support: supports
  summary: The Faa1 and Faa4 localization reporters differ from the tagged Faa1 activity
    panel. The labeled palmitoyl-CoA assay and uptake assays have distinct readouts.
    Figure 4e and Methods differ on sample preparation.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: acyl-images
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC4853782/
  locator: srep25469-f1.jpg, panels e–h. srep25469-f4.jpg, panels c–g.
  snapshot_sha256: 021f9554b6b8233a23c59f3e0c1579a0a8801a51bd549484b40001091dbbbb4c
  support: supports
  summary: The Faa4 image includes prominent internal signal. The Faa1 blot and activity
    panels compare vector, wild-type insert and two substitutions. The illustrated
    segments match P30624, including the two marked residues.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: acyl-droplet-proteomics
  kind: primary_source
  reference: PMID:21820081
  locator: PMC3229976, Table 6, FAA1, FAA3, FAA4, FAT1 and POX1, D and O columns.
    Methods and Figures 5–7.
  snapshot_sha256: aa587f5a932c80571a5c84a3ab7e1b9cc2d92f9e63ec3188db0e1087ed9604d1
  support: supports
  summary: Faa1, Faa4 and Fat1 were detected in both droplet preparations. Faa3 and
    Pox1 each had three fragments under one condition. The fragment counts alone cannot
    establish residence at the droplet.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: acyl-droplet-selection
  kind: primary_source
  reference: PMID:24868093
  locator: PMC4076087, Table 1, profiling and imaging methods and Results for Figures
    1–2.
  snapshot_sha256: 8afefa6277b941407d3cb6cb5a2f0d4842ca71b1fe401f20d2d47d6506acd54d
  support: supports
  summary: The 35 selected proteins include Faa1, Faa4 and Fat1. The authors imaged
    Faa1 and cited earlier microscopy for the other two. The Faa1 reporter also labeled
    other sites.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: acyl-droplet-images
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC4076087/
  locator: 1465fig1.jpg panels D–F and 1465fig2.jpg panels A, B, E and F.
  snapshot_sha256: 160f1bd054e72cf76029f3ed095c9f749fd2488dd8a918db3315bdc50e9bddb9
  support: supports
  summary: Figure 1E begins with 1,002 entries while Results mention 959 calculable
    ratios. Both end with 35. The merged Faa1 image and the two different colocalization
    measures support a droplet pool without assigning local turnover.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: eci1-cis-assays
  kind: primary_source
  reference: PMID:9837886
  locator: Pages 33184–33191, pathway scheme, strains, constructs, Figures 3 and 5–7
    and Table I.
  snapshot_sha256: a46ac4ef9ef02c00cb45b34e320ab3543ee2d57703854b40d8acc5cf6d6a8d85
  support: supports
  summary: The MBP fusion converted cis-3 C8 substrate. The fractionation series used
    C10 and a deletion control. The central scheme explains the shortened cis-3 product,
    while the shunt diagram leaves the diene catalyst unresolved.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: eci1-correction
  kind: primary_source
  reference: DOI:10.1016/s0021-9258(19)60658-7
  locator: Page 13203, attached correction on PDF page 10, Figure 8A–C.
  snapshot_sha256: a46ac4ef9ef02c00cb45b34e320ab3543ee2d57703854b40d8acc5cf6d6a8d85
  support: supports
  summary: The authors withdrew the duplicated pex8 image. The replacement fields
    compare two markers in wild-type BY4733. They cannot establish a requirement for
    Pex8.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: eci1-trans-assays
  kind: primary_source
  reference: PMID:9813046
  locator: Pages 31367–31373, Tables I and III, Figures 4–7 and assay and expression
    details.
  snapshot_sha256: 5cd5067e3e3831c0c2457e84b3a224fcd82a565883f9f05da31eb5389c669d17
  support: supports
  summary: The bacterial preparation carried M25I and converted trans-3 C6 substrate
    with a coupled readout. The yeast rescue and the PEX6 reporter used separate constructs.
    The assay did not detect diene isomerization by Eci1.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: eci1-structure
  kind: database
  reference: DOI:10.2210/pdb4zdc/pdb
  locator: 4ZDC, entity, alignment and sequence differences, modified residues, assembly
    and coordinates for A–C and CO8.
  snapshot_sha256: 55cca6b2cfcf751cc17699f9528b7d291209097db853f7b46072a2ca241c844d
  support: supports
  summary: The protein segment has Ile25 and a preceding extension. Octanoyl-CoA is
    saturated. Neither partial ligand density nor the shared substitution equates
    this structure with the kinetic experiment.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: eci1-receptor
  kind: primary_source
  reference: PMID:40376748
  locator: PMC12273641, Figures 1–4, expression, quantitative microscopy, SPR and
    local refinement.
  snapshot_sha256: 9ee92c466e151eac34e3424ed341aa3396c5383d4d880421f2df354f0f7b3575
  support: supports
  summary: Loss of Dci1 reduced the abundance and colocalization of Eci1 with a masked
    targeting sequence. Residual puncta remained. The receptor interaction persisted
    after HRL removal in a distinct preparation. The experiment addresses targeting,
    not the native diene reaction.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: eci1-reporter-images
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC12273641/
  locator: joces-138-263890-g1 through g4, especially 1B–C, 2, 3A–B and 4A–D.
  snapshot_sha256: 8022d30a11fc99810e37b5da72a56ba066064f197ccbdb3a231e712e0aa32918
  support: supports
  summary: The high-resolution matrix image and the receptor and deletion comparisons
    use distinct backgrounds. The selected reconstruction shows one bound receptor,
    without establishing fixed occupancy in vivo.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: eci1-strain-table
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12273641.1/joces-138-263890-TableS1.xlsx
  locator: joces-138-263890-TableS1.xlsx, Sheet1 A5:E10, A13:E14 and A35:C36.
  snapshot_sha256: d92243d683caffbf917fbcd43edd61b9577390abd342124783bfd77ed938462f
  support: supports
  summary: The tagged S288C series distinguishes the pex11 imaging strain, HO control
    and pex5, pex7 and dci1 comparisons. The recombinant HRL comparison is separate.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: eci1-global
  kind: database
  reference: DOI:10.2210/pdb9fgz/pdb
  locator: 9FGZ, polymer and alignment, resolution, author chains A–F and coordinate
    spans.
  snapshot_sha256: 3ff8e402ddba38c7d7a6ef228cd629092688d667fac0a559a8b4703e8b016e47
  support: supports
  summary: Each Eci1 chain has Met25. Only chain A resolves the complete C terminus.
    The other five end at Gln270 in the model, which need not represent sequence truncation.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: eci1-local
  kind: database
  reference: DOI:10.2210/pdb9fh0/pdb
  locator: 9FH0, local model, Eci1 Asp71 OD1 and Pex5 Arg294 NH1 in author chains
    A and G.
  snapshot_sha256: 5dc010ab880ae3492fec71f0c2c9de3f1c595244c94ed9674565491f0d832403
  support: supports
  summary: The atoms are approximately 2.5 Å apart. The contact lies outside HRL.
    Local refinement covers part of the assembly and cannot identify the diene catalyst.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: sps19-diene
  kind: primary_source
  reference: PMID:9268358
  locator: Pages 22141–22146, Tables I and II, Figures 1–5 and product discussion.
  snapshot_sha256: dbadefb9783eabd5faeba97abc03f863d9f037f8b4b51a0b5a87dec579183fa9
  support: supports
  summary: The purified enzyme reduced a 2E,4E C6 thioester. A coupled test supported
    a 3-enoyl product without resolving its geometry. The petroselinate assay tested
    utilization. The N-terminal sequence differs from the current reference.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: sps19-reference
  kind: database
  reference: UniProtKB:P32573
  locator: Sequence, catalytic comments 1–2 and initiation cautions 8–11.
  snapshot_sha256: eac4f4749600e0236a54a8e08e5cbd26ce36a2a8d8635e1f40e70cf05572ad54
  support: supports
  summary: One paper underlies both diene annotations. The reference has Lys10 where
    the purified protein report gives alanine. The older start-site cautions do not
    resolve this difference.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: dci-annotation
  kind: database
  reference: UniProtKB:Q08558
  locator: Comments 0, 1 and 4, physiological reaction and location evidence.
  snapshot_sha256: 74c9db45c5d7860e86f1a176809eb07b7f0b1e90b682b1fa409f3e1b0ea89dad
  support: supports
  summary: The annotation assigning RHEA:45241 to Dci1 cites the extract study. It
    adds no independent purified-protein test. A separate location annotation concerns
    the peroxisome.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: dci-assay-contrast
  kind: primary_source
  reference: PMID:10455114
  locator: Pages 24515–24519, Table I, Table III and Figures 2C and 5A–C.
  snapshot_sha256: 072ce8a0693c6d1d8502f60a515efa412618a5563a7a09a1f7573a836eb036d8
  support: supports
  summary: The positive C20 and reported C6 results concern enriched extracts. A distinct
    coupled comparison used a rat reporter. The dci1 deletion preserved oleate utilization.
    None identifies a native catalyst in a matched purified comparison.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: dci-counterexample
  kind: primary_source
  reference: PMID:19830908
  locator: PMC3005976, Tables 1–2, Methods, Results and Discussion for Figures 1–6.
  snapshot_sha256: 9d28c1e89180fbb25b096340b1928f7f54bf82dc650b10ed32653ed67487e3e1
  support: supports
  summary: C8 conversion persisted in W3031A-derived deletion extracts. The MBP-Yor180c
    preparation fell below the reported detection limit. The C14 diene hydrolysis,
    medium analysis and heterologous rescue address different steps.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: dci-comparisons
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC3005976/
  locator: nihms229628f1–f7, Scheme 1 and Figures 1–6, particularly Figure 3 bars
    and Figures 4–5 traces.
  snapshot_sha256: 45cc6d09f692af6249990a72e5bfee9890c5b303e1d74ea868ff5cb83b3c00b0
  support: supports
  summary: The hydrolysis series compares C14 substrates. The separate C8 spectra
    and chromatography show conversion in both yeast extracts. Rat protein supplies
    a reference. The scheme proposes competing fates without quantifying their shares.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: tes1-protein
  kind: database
  reference: UniProtKB:P41903
  locator: Genes, recommended name, SGD cross-reference 22, sequence, comments 0–2.
  snapshot_sha256: 565e67ba18329848dda258da48883a7e03ccb0f0f7b90dca0d2a080ef2d2608e
  support: supports
  summary: TES1, PTE1 and YJR019C identify one yeast protein. The reviewed reaction
    specifies palmitoyl-CoA. Direct support for other substrates comes from the cited
    assays.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: tes1-sequence
  kind: primary_source
  reference: PMID:10092594
  locator: Pages 9217 and 9219–9220, Figures 2–5, sequencing, localization and activity.
  snapshot_sha256: 07e0ec4c8dd61081b305cfc114a6a466c3326f440b9e6b4843c51491e5f4c6a3
  support: supports
  summary: The endogenous peroxisomal protein matched YJR019C at the amino terminus.
    The GFP comparison was PEX3 dependent. The MBP assay used the C10 substrate.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: tes1-substrates
  kind: primary_source
  reference: PMID:16490786
  locator: Pages 11730 and 11732–11735, Figures 6–9 and Table 2.
  snapshot_sha256: 1079cdfa342c7d444075e7bb8588756757cc5f0dc1ddbb0fc2aaf7cf8fd72ae8
  support: supports
  summary: The His-tagged protein hydrolyzed oleoyl-CoA. The inhibition assay used
    octanoyl-CoA. The authors propose both maintenance of free CoA for thiolase and
    removal of inhibitory esters.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: screen-correction
  kind: primary_source
  reference: DOI:10.1083/jcb.2013011202012c
  locator: PMC3628514.1, body, paragraph on replacement of Table S1.
  snapshot_sha256: fc450a1fb5125e54d5d9da0022aeeb5ff5f5bbdd9a7ed3d6824e271932792470
  support: supports
  summary: The authors corrected localization phenotypes and standard deviations without
    specifying which rows changed.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: screen-calls
  kind: primary_source
  reference: PMID:23509072
  locator: PMC3601363.1, Table S1, Sheet1, rows 5, 685, 1411, 1424 and 1889, A–B,
    E, H, K, O, S and W.
  snapshot_sha256: b7719e240e7bde35c6d85a5621275c2de1d65b96764fc9911f0fdf39c951363f
  support: supports
  summary: POX1, FAA2, FAA3 and ECI1 were below threshold in the controls. The cytosolic
    calls under stress do not demonstrate redistribution of untagged proteins.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: screen-exclusions
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC3601363.1/supp_jcb.201301120_JCB_201301120_TableS13.xlsx
  locator: Table S13, Sheet1, A2:B2 and rows 88, 109, 155 and 189.
  snapshot_sha256: e409fdf2e3f81d6983c85567c492e02d2b137e4c92cf690e1bf10a57c2516ba6
  support: supports
  summary: The exclusion table assigns PTS1 as the reason for POT1, FOX2, SPS19 and
    DCI1. That is the screen’s category. The table does not experimentally establish
    their import signals.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: screen-agreement
  kind: primary_source
  reference: PMID:24150937
  locator: LoQAtE summary, Sheet1, rows 1, 3080, 3569, 4943 and 5115, columns F, J–K,
    O–P and T–U.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: All four ORFs agree with the current Table S1. The abundance significance
    flags are zero. These tables represent the same screen.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: fat1-abstract
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A17679730+AND+SRC%3AMED&format=json&resultType=core
  locator: Europe PMC result 0, abstractText, chimeras and final topology interpretation.
  snapshot_sha256: ba78fc0520924fe66b99afcf7a4aa7df68d452031d169aaf52bdf956b63fe440
  support: supports
  summary: The abstract summarizes six chimeras. The full paper distinguishes the
    separate terminal tag, internal insertions and different subsets tested. The abstract
    alone does not give their activity controls.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: fat1-topology
  kind: primary_source
  reference: PMID:17679730
  locator: Pages 2355–2362, LS2086 strain, Tables 1–2, Figures 1–8 and protection
    analysis.
  snapshot_sha256: 0070771a9966b2e6d15c028c759564c6790ae32f442f4abfaa382b20a31fee70
  support: supports
  summary: The control and active HA derivatives support a plasma membrane pool with
    cytosolic ends. Table 2 reports neither measurable transport nor C24 synthetase
    activity for the 193 insertion. The 648 insertion lies upstream of the terminus.
    Residue labels vary within the article.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: fat1-reference
  kind: database
  reference: UniProtKB:P38225
  locator: Sequence positions 88–89, 193–194, 579–580 and 648–649 and location comment
    4.
  snapshot_sha256: 4479a9f4c891744ef64a8f0406e659d2efb616fd8b94c5f2ac66fd9e31aba3dc
  support: supports
  summary: The reference sequence agrees with Q88, D193, N579 and Y648. The plasma
    membrane model cannot be extended to the peroxisomal membrane from this comparison.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: oxidase-survey
  kind: primary_source
  reference: PMID:24373875
  locator: PMC3991850, Table 1 (t0005), entry 8, genome survey and legend for italicized
    family assignments.
  snapshot_sha256: 426f900ef17d169730941809d923401bfe2facee6036fffb1b4632ce696f6e2a
  support: context_only
  summary: The survey lists FAD and a peroxisomal location for YGL205W. The structural
    family entry indicates homology. The table supplies an assignment without a binding
    measurement.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: oxidase-model
  kind: primary_source
  reference: PMID:32292783
  locator: PMC7135854, ScAOx modeling, receptor and import comparisons in Figures
    1–3, folding alternatives in Discussion.
  snapshot_sha256: 7ba2a382679aeb213c54e81bd11432b07108047f5656d6a698cda1964de7be7d
  support: supports
  summary: The model imported FAD coordinates from Yarrowia 5YS9. Receptor interaction
    and reporter localization are distinct assays. Changes in folding could explain
    effects near the modeled pocket.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: oxidase-panels
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC7135854/
  locator: fcell-08-00198-g001 through g003, particularly the model in Figure 2 and
    controls in Figure 3A–B.
  snapshot_sha256: 31123fc5ee86014e91510058d8b7aac550903d0218554095f94109737eaf1ad1
  support: supports
  summary: The two-hybrid fragment and full-length reporter comparisons address different
    questions. Figure 3A displays two of three localization categories. These plots
    do not show direct measurement of bound FAD.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: fao-import-growth
  kind: primary_source
  reference: PMID:10455114
  locator: Results and Figure 7, p. 24520. Compare Table III and preceding text on
    pp. 24518–24519. / Figure 3 and associated Results, p. 24518. Figure 6 and Discussion,
    p. 24520.
  snapshot_sha256: 072ce8a0693c6d1d8502f60a515efa412618a5563a7a09a1f7573a836eb036d8
  support: supports
  summary: Dense eci1Δ and eci1Δ dci1Δ spots both gave faint clearing on oleate. In
    the separate 48-hour liquid comparison the single and double mutants gave 13%
    and 11% of wild-type viable counts. Table III reports a different comparison at
    75 hours. Extra DCI1 copies supported clearing by eci1 mutants on oleate and petroselinate.
    The authors did not expect the alternative diene routes to operate on petroselinate.
    Trans-3-hexenoyl-CoA isomerization was below detection in the Dci1-enriched extract.
    Rescue does not identify the reaction responsible.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-two-hybrid
  kind: primary_source
  reference: PMID:10381339
  locator: Indexed abstract, last three sentences, YOR180C deletion and two-hybrid
    readout.
  snapshot_sha256: b8b7b245b02c04732d1d565174e7d066d9a89dbe6fdfda1ec5d8548e1eeacf7a
  support: supports
  summary: Loss of YOR180C impaired peroxisomal import of Eci1. The authors also detected
    an interaction in a yeast two-hybrid assay. These results do not identify a transported
    complex.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-partial
  kind: primary_source
  reference: PMID:40376748
  locator: Figure 1C, images, arrows, bars and legend. Results immediately before
    Figure 2. / JCS263890F1, Figure 1C and associated Results on DCI1 deletion. Methods,
    image quantification.
  snapshot_sha256: 9ee92c466e151eac34e3424ed341aa3396c5383d4d880421f2df354f0f7b3575
  support: supports
  summary: Marker overlap fell from roughly half in the control to about one third
    without Dci1. Residual puncta are visible despite weaker green signal. These are
    visual estimates from one experiment with three technical repeats per strain.
    The dci1 deletion reduced total Eci1–mNG signal and its overlap with the peroxisomal
    marker. Some puncta remained. Each bar summarizes three imaging fields from one
    experiment. The assay measures reporter distribution and cannot establish an import
    rate or diene isomerization.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-hrl
  kind: primary_source
  reference: PMID:11302517
  locator: Indexed abstract, disruption comparison and terminal HRL experiments in
    the final four sentences. / Indexed abstract, Eci1p-GFP, two-hybrid and Pex5p(N495K)
    comparisons.
  snapshot_sha256: 33e9a7a39016c1e1500aa64319bad2bcacc7bf4401e7e29ecdcf2fd16962dad2
  support: supports
  summary: The authors report Dci1 dependence for Eci1 with GFP appended. In the absence
    of Dci1 they found a requirement for the terminal HRL of Eci1. That test differs
    from placing a fluorescent tag after HRL. The C-terminal GFP fusion depended on
    Pex5 and remained targeted without Pex7. Removing HRL from the fusion did not
    abolish targeting. Pex5 N495K disrupted fusion targeting and the two-hybrid interaction
    with HRL-deleted Eci1.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-earlier
  kind: primary_source
  reference: PMID:10639339
  locator: Indexed abstract, sentences on the terminal motifs and the two receptor
    pathways.
  snapshot_sha256: 10db6b720ffe4a58f75e8d1d4cc73d49213cf58e155b0fee4735638ecfe4b780
  support: supports
  summary: The earlier report described peroxisomal targeting of both proteins in
    the absence of either receptor and found the apparent type 1 signal dispensable.
    The abstract does not supply matched reporter intensities for comparison with
    the later study.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-receptor
  kind: primary_source
  reference: PMID:40376748
  locator: Figure 2, control, single and combined deletions, bar graph and caption.
    / JCS263890F2, Figure 2 and Results, PEX5, PEX7 and PEX9 comparisons.
  snapshot_sha256: 9ee92c466e151eac34e3424ed341aa3396c5383d4d880421f2df354f0f7b3575
  support: supports
  summary: Control and pex7Δ reporter overlap was near 50%. The pex5Δ and pex5Δ pex7Δ
    bars were near 10%. These approximate values describe one imaging experiment with
    three technical repeats per strain. Eci1–mNG overlap with the peroxisomal marker
    was low without Pex5. The pex7 deletion resembled the control. Overexpression
    of Pex7 or Pex9 did not restore the signal in the pex5 deletion. This series tests
    the masked reporter.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-direct
  kind: primary_source
  reference: PMID:40376748
  locator: Figure 3A–B and Results on single-cycle kinetics and model fitting. / JCS263890F3,
    Figure 3A–B. Results on binding and SPR fits. Methods, protein expression. Supplementary
    Table S1, Sheet1 A35:C36.
  snapshot_sha256: 9ee92c466e151eac34e3424ed341aa3396c5383d4d880421f2df354f0f7b3575
  support: supports
  summary: An elution band persisted without HRL. On separate channels bearing Pex5,
    binding was detectable at the lowest concentration for intact Eci1 but only above
    15 nM for the truncation. These thresholds differ from the fitted initial dissociation
    constant of about 0.15 µM for the intact protein in a bivalent model. Neither
    model fitted the truncation. In the recombinant comparison, FLAG-tagged Eci1 still
    copurified with His–SUMO–Pex5 after deletion of HRL. Purified Eci1 lacking HRL
    retained weaker binding. Its sensorgram fit neither the simple nor the bivalent
    model. Binding alone does not establish transport.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-contact
  kind: primary_source
  reference: DOI:10.2210/pdb9fh0/pdb
  locator: _em_3d_reconstruction.resolution, _struct_ref_seq and _atom_site, author
    chains A and G. Eci1 Asp71 OD1 and Pex5 Arg294 NH1.
  snapshot_sha256: 5dc010ab880ae3492fec71f0c2c9de3f1c595244c94ed9674565491f0d832403
  support: supports
  summary: The local 2.9 Å model pairs Eci1 with Pex5 residues in the span 276–612.
    The specified atoms are approximately 2.5 Å apart in the model, supporting a contact
    away from Eci1’s terminal HRL. This local model cannot determine the number of
    receptors on a hexamer.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-whole-cell
  kind: primary_source
  reference: PMID:41686312
  locator: Methods on yeast strain, mass spectrometry and estimation of protein copy
    numbers. Figure 1a and Table 1 column headings. / Table 1, YOR180C and YLR284C
    rows. Compare the two carbon sources within each row.
  snapshot_sha256: 34528871c1d47cb9f5e7a96f1a85e86f2739046c3d9a742c739e1c5dc9c804a5
  support: supports
  summary: A separate study of BY4741 used four biological replicates for each carbon
    source and a histone-based proteomic ruler. The values are estimated means for
    whole cells. They do not measure the organellar fraction or the stoichiometry
    of bound complexes. The mean estimates for Dci1 and Eci1 were 4,659 and 20,883
    copies per cell on oleate, versus 34 and 423 on glucose. Co-occurrence is compatible
    with an interaction but cannot establish obligatory joint import or diene isomerization.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-protection
  kind: primary_source
  reference: PMID:11967269
  locator: Figure 2A–B, pp. 25013–25014 and Results on protection of Pox1 and thiolase.
  snapshot_sha256: a7af98e8bb10025a019f245ddf0a987ce89fa472d269f4784fbc4bf671d0a3b9
  support: supports
  summary: Without detergent the pex3 deletion exposed both Pox1 and thiolase to protease.
    In the pex5 deletion Pox1 lost protection while thiolase remained protected. The
    pex7 deletion spared Pox1. The pex3 control tests organelle integrity more broadly
    than either receptor deletion.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-substitutions
  kind: primary_source
  reference: PMID:11967269
  locator: Figures 1 and 2B, pp. 25013–25014. Figure 9A–B, p. 25017 and associated
    Results. / Figure 3 and accompanying text, p. 25014. Figure 9A–B and Results,
    p. 25017.
  snapshot_sha256: a7af98e8bb10025a019f245ddf0a987ce89fa472d269f4784fbc4bf671d0a3b9
  support: supports
  summary: N393D retained protected Pox1 despite impaired import of tagged Mdh3. With
    Y253N the Pox1 immunoblot signal shifted toward the supernatant even though GFP–SKL
    still formed puncta. GFP marked the control reporter. The authors detected Pox1
    separately. Recombinant GST–Pex5 coeluted with MBP–Pox1. The single-tag controls
    did not. In the yeast fractionation comparison, Pex5 Y253N shifted Pox1 toward
    the supernatant while retaining punctate GFP–SKL. Figure 9A shows the separate
    reporter.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-pex5
  kind: database
  reference: UniProtKB:P35056
  locator: '#/primaryAccession, #/organism/taxonId, #/genes/0 and #/uniProtKBCrossReferences/25
    / #/comments/0/texts/0 and #/comments/3/note/texts/0'
  snapshot_sha256: 7aa6d30f5f32e55b27ed8dd8ecc136e9cc9959386abaf3947ea55b12a839ed70
  support: supports
  summary: The reviewed S288C receptor P35056 is PEX5, YDR244W, SGD:S000002652. Its
    PAS10 synonym is supported by PMID 8265627. This resolves the earlier pas10 designation
    in the Faa2 study. The reviewed PTS1 pathway includes cytosolic cargo recognition,
    docking at the peroxisome and return of the receptor to the cytosol. The general
    annotation does not establish the signal used by each client.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-pex5-pools
  kind: database
  reference: UniProtKB:P35056
  locator: '#/comments/3/subcellularLocations/0 and #/uniProtKBCrossReferences/39
    / #/comments/3/subcellularLocations/1 and #/uniProtKBCrossReferences/43'
  snapshot_sha256: 7aa6d30f5f32e55b27ed8dd8ecc136e9cc9959386abaf3947ea55b12a839ed70
  support: supports
  summary: UniProt assigns the cytosolic pool to SL-0091. GO:0005829 carries IDA from
    UniProtKB with PMID 15283676. The second location includes the peroxisomal pool.
    GO:0005777 has an SGD direct assay annotation citing PMID 15632140.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-annotation
  kind: database
  reference: UniProtKB:Q08558
  locator: '#/comments/0/texts/0, #/comments/1 and #/genes/0'
  snapshot_sha256: 74c9db45c5d7860e86f1a176809eb07b7f0b1e90b682b1fa409f3e1b0ea89dad
  support: supports
  summary: The Dci1 entry combines two claims. The Eci1 localization statement cites
    PMIDs 10381339 and 11302517. Assignment of the diene reaction relies on earlier
    work and is not evidence from the targeting assays.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-dci1
  kind: primary_source
  reference: DOI:10.15698/mic2025.02.842
  locator: Table S1c, A5298:N5298, and Table S1b, row 2174, YOR180C.
  snapshot_sha256: c30cde9ad3e2307a0686a3614d26f9ad7d35b8bdfcadcd33d9a93282c5f7908d
  support: supports
  summary: The DCI1 row lacks a protein ratio. The transcript ratio is 1.12 with P
    = 0.353. These data cannot show that Dci1 protein is depleted or explain the lower
    Eci1 level by loss of Dci1.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-faa2
  kind: primary_source
  reference: PMID:8670886
  locator: Results on targeting of Faa2, p. 3816, text describing the pas10 control.
    Figure 6, p. 3817, for the distinct C-terminal extension experiment. / Results,
    p. 3817 and Figure 7A–B. The laurate comparison is separate from long-chain activation.
  snapshot_sha256: 1e2b4c6dce79ea7a2fec31f697564842e55033390b7284ab991dbb9b4691ea46
  support: supports
  summary: The authors report cytoplasmic NH-Faa2 in the pas10 deletion. Figure 6
    compares the native terminus with an additional lysine in a faa2 background. It
    does not display the pas10 comparison. Both tagged Faa2 variants gave substantial
    lauroyl-CoA synthetase activity in lysates. The correctly targeted protein restored
    whole-cell laurate oxidation, whereas the active, mistargeted variant restored
    it only partly.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-tes1
  kind: primary_source
  reference: PMID:10092594
  locator: Methods, p. 9217 and Figure 3, p. 9219, wild-type and pex3 fluorescence
    panels.
  snapshot_sha256: 07e0ec4c8dd61081b305cfc114a6a466c3326f440b9e6b4843c51491e5f4c6a3
  support: supports
  summary: The GFP–YJR019C fusion produced discrete foci in FY86. Fluorescence was
    dispersed in the corresponding pex3 mutant. The imaging experiment did not measure
    thioester hydrolysis or the amount of native Tes1.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-pex3
  kind: database
  reference: UniProtKB:P28795
  locator: '#/primaryAccession, #/organism/taxonId, #/genes/0 and #/uniProtKBCrossReferences/21
    / #/comments/3/subcellularLocations/0 and #/uniProtKBCrossReferences/37 / #/comments/0/texts/0
    and #/comments/3/subcellularLocations'
  snapshot_sha256: f19764d0045debf2608c16020e666d5b15b59855246d369d9f9eeafedb7ff1ae
  support: supports
  summary: P28795 represents the S288C peroxisomal biogenesis factor Pex3. The gene
    record pairs PEX3 with YDR329C and SGD:S000002737. The first location places a
    single-pass protein in SL-0203. The GO:0005778 cross-reference records an SGD
    direct assay annotation with PMID 1894692. The entry links Pex3 to peroxisome
    biogenesis and membrane protein insertion. It lists both peroxisomal and endoplasmic
    reticulum membranes. Loss of organelles can affect multiple proteins without individual
    cargo recognition by Pex3.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-tes1-abundance
  kind: primary_source
  reference: DOI:10.15698/mic2025.02.842
  locator: Table S1c, A612:N612 and Table S1a, row 606, YJR019C.
  snapshot_sha256: c30cde9ad3e2307a0686a3614d26f9ad7d35b8bdfcadcd33d9a93282c5f7908d
  support: supports
  summary: For Tes1 the pex3 to wild-type protein ratio of 1.26 had P = 0.078, whereas
    the transcript ratio was 1.52 with P below 0.05. A change in localization of the
    separate GFP reporter need not entail a change in total Tes1.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-masked
  kind: primary_source
  reference: PMID:40376748
  locator: Supplementary material, supplementary-material3, joces-138-263890-TableS1.xlsx,
    Sheet1 A5:E10 and A13:E14. / Results, Figure 1A–B (JCS263890F1). Methods on C-terminal
    labeling and high-resolution microscopy.
  snapshot_sha256: 9ee92c466e151eac34e3424ed341aa3396c5383d4d880421f2df354f0f7b3575
  support: supports
  summary: The S288C series includes the tagged parent yMS5940, pex11 deletion yMS6654,
    HO control yMS5987, pex5 deletion yMS5989, pex7 deletion yMS5991 and dci1 deletion
    yMS5993. These strains carry Pex3–mScarlet and Eci1 with a C-terminal green tag.
    Genomic C-terminal mNeonGreen masks the terminal targeting motif. Eci1–mNG overlapped
    Pex3–mScarlet puncta. Higher resolution imaging in the separate pex11 deletion
    placed Eci1–mNG in the enlarged peroxisomal matrix.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-protein-numbers
  kind: primary_source
  reference: PMID:41686312
  locator: Table 1, YDR329C (Pex3), oleate and glucose means and standard deviations.
    / Table 1, YDR244W (Pex5), oleate and glucose means and standard deviations.
  snapshot_sha256: 34528871c1d47cb9f5e7a96f1a85e86f2739046c3d9a742c739e1c5dc9c804a5
  support: supports
  summary: For Pex3 the authors estimated 1,501 ± 313 copies per cell on oleate and
    586 ± 116 on glucose. This carbon-source comparison did not test a PEX3 deletion.
    For Pex5 the authors estimated 274 ± 54 copies per cell on oleate and 49 ± 18
    on glucose. This carbon-source comparison did not test a PEX3 deletion.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-conditions
  kind: primary_source
  reference: PMID:40012703
  locator: Figure 2a–d and legend, p. 13. Yeast strains and culture conditions, pp.
    23–24, and MS data analysis, p. 26. / Figure 2 legend, p. 13 and MS data analysis,
    p. 26. See the companion workbook, Table S1c, row 252.
  snapshot_sha256: 66713a79a455653711d7725f222224599cd4d359e6aa5f744ce485ed15c17b47
  support: supports
  summary: The authors compared acetate-grown yeast lacking Pex3 with wild type. Protein
    and RNA measurements used the same samples, with three biological replicates.
    The table flags nominal P values below 0.05. The functional enrichment analysis
    also used a fold-change filter. The Pex3 ratio in the proteomics output reflects
    software processing. It does not establish residual protein in the deletion strain.
    The study measured whole-cell abundance, without assigning subcellular pools from
    these ratios.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-deletion
  kind: primary_source
  reference: DOI:10.15698/mic2025.02.842
  locator: Supplemental PDF, Figure S1a–b, p. 2 and Table S3, p. 8, first two S. cerevisiae
    rows.
  snapshot_sha256: c30cde9ad3e2307a0686a3614d26f9ad7d35b8bdfcadcd33d9a93282c5f7908d
  support: supports
  summary: BY4741 and its pex3 derivative grew on acetate. The deletion impaired growth
    on oleate. The normalized Pex3 blot signals for wild type, deletion and plasmid
    complement were 1.0, 0 and 1.3. Reintroduction of PEX3 restored oleate growth.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-pot1
  kind: primary_source
  reference: DOI:10.15698/mic2025.02.842
  locator: Table S1c, A6:N6 (YIL160C). Columns G–J report protein and K–N report transcript.
    See Table S1d, row 5. / Table S1a, B5:E5 and M5:V5. Table S1b, B11:I11.
  snapshot_sha256: c30cde9ad3e2307a0686a3614d26f9ad7d35b8bdfcadcd33d9a93282c5f7908d
  support: supports
  summary: The pex3 to wild-type mean ratio for Pot1 was 2.373 at the protein level
    (P = 2.93e-05) and 2.176 for POT1 RNA (P = 2.68e-12). These P values are nominal.
    The POT1 protein group lists a single accession, P27796. The three normalized
    log2 ratios agree with the corresponding imputed columns to six decimal places.
    The transcript row matches locus YIL160C.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-antibodies
  kind: primary_source
  reference: DOI:10.15698/mic2025.02.842
  locator: Supplemental PDF, Figure S2a–b, pp. 3–4. Pot1 and Pex5 blots, Pyc1 controls
    and normalized MS data. / Supplemental PDF, Figure S2c and legend, pp. 3–4. Pot1
    and porin, three lanes.
  snapshot_sha256: c30cde9ad3e2307a0686a3614d26f9ad7d35b8bdfcadcd33d9a93282c5f7908d
  support: supports
  summary: All three relative immunoblot measurements were positive on the log scale
    for both Pot1 and Pex5 in the deletion relative to wild type. The mass spectrometry
    data showed the same direction. The single validation blot shows relative Pot1
    signals of 1.0 for wild type, 2.2 after loss of Pex3 and 1.4 with plasmid complementation.
    This panel provides a qualitative check on the three-replicate comparison.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-transcripts
  kind: primary_source
  reference: DOI:10.15698/mic2025.02.842
  locator: Supplemental PDF, Figure S2e and legend, pp. 3–4. ECI1, PEX5 and POT1 groups.
  snapshot_sha256: c30cde9ad3e2307a0686a3614d26f9ad7d35b8bdfcadcd33d9a93282c5f7908d
  support: supports
  summary: In a three-replicate qPCR comparison the mean transcript signals for ECI1,
    PEX5 and POT1 were higher in the mutant than in wild type and lower again after
    complementation. The graph measures RNA.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-eci1
  kind: primary_source
  reference: DOI:10.15698/mic2025.02.842
  locator: Table S1c, A7:N7 (YLR284C). Columns G–J report protein and K–N report transcript.
    See Table S1d, row 6. / Table S1a, B6:E6 and M6:V6. Table S1b, B28:I28.
  snapshot_sha256: c30cde9ad3e2307a0686a3614d26f9ad7d35b8bdfcadcd33d9a93282c5f7908d
  support: supports
  summary: The pex3 to wild-type mean ratio for Eci1 was 0.136 at the protein level
    (P = 3.58e-05) and 1.663 for ECI1 RNA (P = 8.72e-06). These P values are nominal.
    The ECI1 protein group lists a single accession, Q05871. The three normalized
    log2 ratios agree with the corresponding imputed columns to six decimal places.
    The transcript row matches locus YLR284C.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-opposite
  kind: primary_source
  reference: PMID:40012703
  locator: Results discussing Pox1 and Eci1, pp. 14–16, Figure 3a–b and Discussion
    on reduced protein levels.
  snapshot_sha256: 66713a79a455653711d7725f222224599cd4d359e6aa5f744ce485ed15c17b47
  support: supports
  summary: Eci1 and Pox1 declined despite increased transcripts. The authors propose
    explanations involving protein stability or turnover. The comparisons do not identify
    a degradation mechanism.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-pex5-response
  kind: primary_source
  reference: DOI:10.15698/mic2025.02.842
  locator: Table S1c, A8:N8 (YDR244W). Columns G–J report protein and K–N report transcript.
    See Table S1d, row 7. / Table S1a, B7:E7 and M7:V7. Table S1b, B217:I217.
  snapshot_sha256: c30cde9ad3e2307a0686a3614d26f9ad7d35b8bdfcadcd33d9a93282c5f7908d
  support: supports
  summary: The pex3 to wild-type mean ratio for Pex5 was 2.735 at the protein level
    (P = 3.75e-05) and 1.184 for PEX5 RNA (P = 0.0143). These P values are nominal.
    The PEX5 protein group lists a single accession, P35056. The three normalized
    log2 ratios agree with the corresponding imputed columns to six decimal places.
    The transcript row matches locus YDR244W.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-faa2-response
  kind: primary_source
  reference: DOI:10.15698/mic2025.02.842
  locator: Table S1c, A15:N15 (YER015W). Columns G–J report protein and K–N report
    transcript. See Table S1d, row 14. / Table S1a, B14:E14 and M14:V14. Table S1b,
    B9:I9.
  snapshot_sha256: c30cde9ad3e2307a0686a3614d26f9ad7d35b8bdfcadcd33d9a93282c5f7908d
  support: supports
  summary: The pex3 to wild-type mean ratio for Faa2 was 1.579 at the protein level
    (P = 0.00068) and 1.927 for FAA2 RNA (P = 2.07e-12). These P values are nominal.
    The FAA2 protein group lists a single accession, P39518. The three normalized
    log2 ratios agree with the corresponding imputed columns to six decimal places.
    The transcript row matches locus YER015W.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-pox1
  kind: primary_source
  reference: DOI:10.15698/mic2025.02.842
  locator: Table S1c, A30:N30 (YGL205W). Columns G–J report protein and K–N report
    transcript. See Table S1d, row 29. / Table S1a, B29:E29 and M29:V29. Table S1b,
    B3:I3.
  snapshot_sha256: c30cde9ad3e2307a0686a3614d26f9ad7d35b8bdfcadcd33d9a93282c5f7908d
  support: supports
  summary: The pex3 to wild-type mean ratio for Pox1 was 0.530 at the protein level
    (P = 0.00171) and 2.600 for POX1 RNA (P = 1.17e-27). These P values are nominal.
    The POX1 protein group lists a single accession, P13711. The three normalized
    log2 ratios agree with the corresponding imputed columns to six decimal places.
    The transcript row matches locus YGL205W.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-fox2
  kind: primary_source
  reference: DOI:10.15698/mic2025.02.842
  locator: Table S1c, A46:N46 (YKR009C). Columns G–J report protein and K–N report
    transcript. See Table S1d, row 45. / Table S1a, B45:E45 and M45:V45. Table S1b,
    B37:I37.
  snapshot_sha256: c30cde9ad3e2307a0686a3614d26f9ad7d35b8bdfcadcd33d9a93282c5f7908d
  support: supports
  summary: The pex3 to wild-type mean ratio for Fox2 was 1.402 at the protein level
    (P = 0.00321) and 1.619 for FOX2 RNA (P = 6.41e-05). These P values are nominal.
    The FOX2 protein group lists a single accession, Q02207. The three normalized
    log2 ratios agree with the corresponding imputed columns to six decimal places.
    The transcript row matches locus YKR009C.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-copy-context
  kind: primary_source
  reference: PMID:41686312
  locator: Table 1, YIL160C (Pot1), oleate and glucose means and standard deviations.
    / Table 1, YGL205W (Pox1), oleate and glucose means and standard deviations.
  snapshot_sha256: 34528871c1d47cb9f5e7a96f1a85e86f2739046c3d9a742c739e1c5dc9c804a5
  support: supports
  summary: For Pot1 the authors estimated 116,065 ± 21,848 copies per cell on oleate
    and 7,230 ± 2,197 on glucose. This carbon-source comparison did not test a PEX3
    deletion. For Pox1 the authors estimated 51,385 ± 9,549 copies per cell on oleate
    and 93 ± 25 on glucose. This carbon-source comparison did not test a PEX3 deletion.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-terminus
  kind: primary_source
  reference: PMID:8670886
  locator: Results p. 3816, Figure 6 p. 3817, trypsin with and without 0.3% Triton
    X-100. Figure 7B p. 3817, independent lysate activity. Expression constructs and
    BJ1991 background p. 3820.
  snapshot_sha256: 1e2b4c6dce79ea7a2fec31f697564842e55033390b7284ab991dbb9b4691ea46
  support: supports
  summary: The NH epitope on full-length Faa2 with the native EKL terminus remained
    protected from trypsin until detergent was added. The otherwise matched extra-lysine
    variant became sensitive to trypsin without detergent. Both variants retained
    lauroyl-CoA synthetase activity in lysates. The authors report cytoplasmic mislocalization
    of NH-Faa2 in the pas10-deletion import control.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-oxidase
  kind: primary_source
  reference: PMID:11967269
  locator: Strains and fractionation, p. 25012. Figure 1A and Results, p. 25013. /
    Figure 2A–B and corresponding Results, pp. 25013–25014.
  snapshot_sha256: a7af98e8bb10025a019f245ddf0a987ce89fa472d269f4784fbc4bf671d0a3b9
  support: supports
  summary: In the oleate-grown BJ1991 series, Pox1 was recovered in the organelle
    pellet in wild type and pex7Δ but shifted to supernatant in pex5Δ. The thiolase
    control instead shifted to supernatant in pex7Δ. The tagged protein in this comparison
    was the separate Mdh3 control. Pox1 was protected from protease without detergent
    in wild type and pex7Δ, but lost protection in pex5Δ and pex3Δ. Pex5 N393D preserved
    Pox1 protection even though the tagged Mdh3 control lost protection. Thiolase
    stayed protected in pex5Δ.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-activity
  kind: database
  reference: gomodel:YeastPathways_YEAST-FAO-PWY
  locator: './YeastPathways_YEAST-FAO-PWY.json#/facts/41, #/facts/22, #/facts/93 and
    #/facts/70. Individuals 19, 69, 7, 166 and 28.'
  snapshot_sha256: 7a6999245e9265f2167d6e47c7565adb17433ad26611f1a877dc79564279523b
  support: supports
  summary: The activity assigned to DCI1 is GO:0004165 with input CHEBI:27773 and
    output CHEBI:50998. Its membership in GO:0019395 concerns this 3-to-2 isomerization.
    Fact 41 does not specify the 3,5-to-2,4 diene reaction. The controller cannot
    be transferred between these activities.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-c20
  kind: primary_source
  reference: PMID:10455114
  locator: Table I and Enzyme Assays, p. 24515. Results pp. 24518–24519, Figure 5A–C,
    p. 24519.
  snapshot_sha256: 072ce8a0693c6d1d8502f60a515efa412618a5563a7a09a1f7573a836eb036d8
  support: supports
  summary: The BJ1991 dci1Δ overexpression extract yAG851 gave an absorbance increase
    for the C20 substrate, reported as 6 nmol/min/mg. The empty vector trace was flat.
    Purified rat enzyme was the positive control. Activity with the C6 diene was reported
    without a displayed trace.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-c8
  kind: primary_source
  reference: PMID:19830908
  locator: PMC3005976, Table 1, P5–P6, P10–P12, P16, Table 2 and its footnote.
  snapshot_sha256: 9d28c1e89180fbb25b096340b1928f7f54bf82dc650b10ed32653ed67487e3e1
  support: supports
  summary: With a C8 diene, wild-type and YOR180c-deletion extracts gave 9.2 and 39.1
    mU/mg. Purified MBP-Yor180c from E. coli was below the stated 0.46 mU/mg detection
    limit. The W3031A comparison differs in strain, preparation and chain length from
    the earlier BJ1991 assay.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-product
  kind: primary_source
  reference: PMID:19830908
  locator: PMC3005976, P16, Figure 4A–C and Figure 5A–C captions.
  snapshot_sha256: 9d28c1e89180fbb25b096340b1928f7f54bf82dc650b10ed32653ed67487e3e1
  support: supports
  summary: Both yeast extracts showed spectral changes. The HPLC product was compared
    with a trans-2,trans-4 C8 standard and was present after deletion of YOR180c.
    The purified reference in the spectral comparison was rat enzyme. The evidence
    establishes conversion in extracts without identifying the yeast catalyst.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-specificity
  kind: primary_source
  reference: PMID:19830908
  locator: PMC3005976, P10–P12, P17, P19.
  snapshot_sha256: 9d28c1e89180fbb25b096340b1928f7f54bf82dc650b10ed32653ed67487e3e1
  support: supports
  summary: The purified MBP-Eci1 preparation had enoyl isomerase activity without
    detectable diene isomerization or hydration. The tested Ehd3 fusion lacked all
    three activities. The authors did not identify the enzyme underlying the C8 activity
    in the deletion strain.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-annotations
  kind: database
  reference: UniProtKB:Q08558
  locator: '#/comments/0, #/comments/1/reaction, #/comments/1/physiologicalReactions/0'
  snapshot_sha256: 74c9db45c5d7860e86f1a176809eb07b7f0b1e90b682b1fa409f3e1b0ea89dad
  support: supports
  summary: The reviewed record names master 45240 and direction 45241 for Dci1. Both
    reaction annotations cite PMID 10455114. They reproduce an attribution based on
    the overexpression study and supply no independent purified yeast assay.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-reductase
  kind: primary_source
  reference: PMID:16040271
  locator: Reprint pp. 208–210, Figures 3 and 5 and associated text, thesis PDF pages
    84–86.
  snapshot_sha256: 4e135d25b8816d131542fa8b3f959eff1de8fa360e9d9160bc74d38c5400f9ac
  support: supports
  summary: A peroxisomal PHA reporter measured products from rumenic acid in BJ1991
    derivatives. The dci1 single deletion retained about half the wild-type polymer
    and the dci1 sps19 double deletion retained about 70%. The proposed C12 route
    and readout differ from the oleate experiments.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: fao-import-collection
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/stream?query=taxonomy_id%3A559292+AND+reviewed%3Atrue&format=json&fields=accession%2Cprotein_name%2Cxref_sgd%2Ccc_cofactor%2Corganism_id%2Ccc_caution
  locator: 'Reviewed S288C collection, UniProtKB 2026_03, #/results/802 and #/results/1143.
    Compare the individual records in 2026_04.'
  snapshot_sha256: 1378282d22c5518215707964664b55946f468ba74a227a6ea1bbf27db69ddbc4
  support: supports
  summary: The P28795 and P35056 entries each have a unique SGD cross-reference among
    6,733 reviewed entries. Their recommended names, gene symbols, organism and SGD
    identifiers agree with the current individual records. Assay strains are specified
    separately.
  accessed_at: '2026-12-20T10:30:54.468049Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The yeast graph distinguishes effects of Pex5 on cargo import, Dci1 on
    Eci1 targeting and loss of Pex3 on localization and abundance. The native enzyme
    for diene isomerization remains unidentified.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
  evidence_ids:
  - native
  - fao-import-growth
  - fao-import-two-hybrid
  - fao-import-partial
  - fao-import-hrl
  - fao-import-earlier
  - fao-import-receptor
  - fao-import-direct
  - fao-import-contact
  - fao-import-whole-cell
  - fao-import-protection
  - fao-import-substitutions
  - fao-import-pex5
  - fao-import-pex5-pools
  - fao-import-annotation
  - fao-import-dci1
  - fao-import-faa2
  - fao-import-tes1
  - fao-import-pex3
  - fao-import-tes1-abundance
  - fao-import-masked
  - fao-import-protein-numbers
  - fao-import-conditions
  - fao-import-deletion
  - fao-import-pot1
  - fao-import-antibodies
  - fao-import-transcripts
  - fao-import-eci1
  - fao-import-opposite
  - fao-import-pex5-response
  - fao-import-faa2-response
  - fao-import-pox1
  - fao-import-fox2
  - fao-import-copy-context
  - fao-import-terminus
  - fao-import-oxidase
  - fao-import-activity
  - fao-import-c20
  - fao-import-c8
  - fao-import-product
  - fao-import-specificity
  - fao-import-annotations
  - fao-import-reductase
  - fao-import-collection
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The cargo controls distinguish Pox1 import from conventional terminal signal
    recognition. The Pex3 deletion affects Pox1 and thiolase protection together.
    In a separate acetate comparison, Eci1 and Pox1 protein decreased despite increased
    transcripts. Blots support increases in Pex5 and Pot1. Residual puncta constrain
    the claim that Dci1 is required for Eci1 targeting. All 98 model facts and 15
    directional Rhea equations were checked, including material roles and charge.
    The reviewed receptor and biogenesis entries match the S288C collection. The Faa2
    study uses PAS10 for PEX5. In the publisher supplement the yeast strain table,
    four worksheets, complementation controls and individual blots distinguish the
    effects of organelle loss from the separate whole-cell copy estimates.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
  evidence_ids:
  - native
  - fao-import-growth
  - fao-import-two-hybrid
  - fao-import-partial
  - fao-import-hrl
  - fao-import-earlier
  - fao-import-receptor
  - fao-import-direct
  - fao-import-contact
  - fao-import-whole-cell
  - fao-import-protection
  - fao-import-substitutions
  - fao-import-pex5
  - fao-import-pex5-pools
  - fao-import-annotation
  - fao-import-dci1
  - fao-import-faa2
  - fao-import-tes1
  - fao-import-pex3
  - fao-import-tes1-abundance
  - fao-import-masked
  - fao-import-protein-numbers
  - fao-import-conditions
  - fao-import-deletion
  - fao-import-pot1
  - fao-import-antibodies
  - fao-import-transcripts
  - fao-import-eci1
  - fao-import-opposite
  - fao-import-pex5-response
  - fao-import-faa2-response
  - fao-import-pox1
  - fao-import-fox2
  - fao-import-copy-context
  - fao-import-terminus
  - fao-import-oxidase
  - fao-import-activity
  - fao-import-c20
  - fao-import-c8
  - fao-import-product
  - fao-import-specificity
  - fao-import-annotations
  - fao-import-reductase
  - fao-import-collection
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: Retain the resolved C20 substrate connection. Keep the catalyst finding
    open and diene pathway membership predicted. Growth, reporter localization and
    relative protein abundance cannot identify the catalyst of a specific diene conversion.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
  evidence_ids:
  - native
  - fao-import-growth
  - fao-import-two-hybrid
  - fao-import-partial
  - fao-import-hrl
  - fao-import-earlier
  - fao-import-receptor
  - fao-import-direct
  - fao-import-contact
  - fao-import-whole-cell
  - fao-import-protection
  - fao-import-substitutions
  - fao-import-pex5
  - fao-import-pex5-pools
  - fao-import-annotation
  - fao-import-dci1
  - fao-import-faa2
  - fao-import-tes1
  - fao-import-pex3
  - fao-import-tes1-abundance
  - fao-import-masked
  - fao-import-protein-numbers
  - fao-import-conditions
  - fao-import-deletion
  - fao-import-pot1
  - fao-import-antibodies
  - fao-import-transcripts
  - fao-import-eci1
  - fao-import-opposite
  - fao-import-pex5-response
  - fao-import-faa2-response
  - fao-import-pox1
  - fao-import-fox2
  - fao-import-copy-context
  - fao-import-terminus
  - fao-import-oxidase
  - fao-import-activity
  - fao-import-c20
  - fao-import-c8
  - fao-import-product
  - fao-import-specificity
  - fao-import-annotations
  - fao-import-reductase
  - fao-import-collection
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
  evidence_ids:
  - projection
findings:
- finding_id: dci1-branch-continuity
  issue_key: fao-yeast-20261213-dci1-branch-continuity
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: The C20 assay establishes an upstream route to the diene substrate
  description: The C20 assay sequence remains explicit at both specific and generic
    levels. The two orientations of positional isomerization are distinct. The reporter
    supplied the final conversion in the coupled test.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
  field_paths:
  - mechanistic_edges[id=pox1-c20-to-delta2-delta3]
  - mechanistic_edges[id=c20-delta2-delta3-to-specific-diene]
  - mechanistic_edges[id=c20-delta2-delta3-to-formal-diene]
  evidence_ids:
  - native
  - coupled-c20-entry
  - c20-extract-traces
  - c20-chemical-roles
  - c20-class
  - c20-input-stereochemistry
  - dci-survival
  - pox-phenotype
  - eci-activity
  - predecessor
  - source-bindings
  - yeast-rhea-45230
  - yeast-rhea-45225
  - yeast-rhea-45241
  - yeast-class-58521
  - yeast-class-58856
  - dci-assay-contrast
  - fao-import-c20
  - fao-import-activity
  - fao-import-annotations
  normalization_reason: The historical action asked for source-specific upstream chemistry
    with the native-flux and catalyst limits retained. The original coupled assay
    and independent ionic and reaction checks supply that missing link.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/fatty-acid-oxidation-pathway.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T000329Z-fao-yeast-causal-graph
    finding_id: dci1-branch-continuity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-yeast-fatty-acid-diene-entry
    finding_id: dci1-branch-continuity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-fatty-acid-oxidation-pathway-knowledge-level
    finding_id: dci1-branch-continuity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261217T173303Z-yeast-fatty-acid-oxidation-and-targeting
    finding_id: dci1-branch-continuity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261217T182131Z-yeast-dci1-evidence-clarification
    finding_id: dci1-branch-continuity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261219T104733Z-yeast-peroxisomal-oxidation-and-diene-fates
    finding_id: dci1-branch-continuity
  disposition_reason: The reaction directions and intermediate classes retain the
    experimentally supported C20 substrate connection. The rat reporter and the distinction
    between assay sequence and native pathway flux remain explicit. The new import
    evidence does not change this resolution.
- finding_id: dci1-catalyst-assignment
  issue_key: fao-yeast-20261214-dci1-catalyst-assignment
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The native catalyst for the yeast diene isomerization remains unresolved
  description: The positive C20 and C6 assays used DCI1-enriched yeast extracts. Deletion
    extracts retained C8 conversion, whereas the purified MBP fusion lacked detectable
    C8 activity. Dci1 affects targeting of Eci1, and extra copies of DCI1 supported
    growth in the absence of Eci1. Neither effect identifies the native diene catalyst.
    The GO-CAM reaction differs from RHEA:45241, and the reviewed diene assignment
    still traces to the earlier study.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
  field_paths:
  - mechanistic_edges[id=edge-042]
  - mechanistic_edges[id=dci1-product-to-fox2-hydration]
  - mechanistic_edges[id=dci1-product-to-sps19-reduction]
  - mechanistic_edges[id=location-8759024aa2e2]
  - mechanistic_edges[id=c14-isomerization-to-tes1]
  - mechanistic_edges[id=tes1-diene-assay]
  - mechanistic_edges[id=yeast-dci1-eci1-targeting]
  - mechanistic_edges[id=yeast-pex5-eci1-targeting]
  - mechanistic_edges[id=yeast-pex3-eci1-response]
  evidence_ids:
  - native
  - predecessor
  - c20-extract-traces
  - rumenic-reporter
  - dci-matrix
  - dci-fig2c
  - dci-survival
  - dci-eci-location
  - source-bindings
  - model-activities
  - dci-annotation
  - dci-assay-contrast
  - dci-counterexample
  - dci-comparisons
  - yeast-rhea-45241
  - eci1-receptor
  - eci1-cis-assays
  - eci1-trans-assays
  - tes1-substrates
  - fao-import-activity
  - fao-import-annotations
  - fao-import-growth
  - fao-import-two-hybrid
  - fao-import-partial
  - fao-import-hrl
  - fao-import-earlier
  - fao-import-receptor
  - fao-import-direct
  - fao-import-contact
  - fao-import-whole-cell
  - fao-import-annotation
  - fao-import-dci1
  - fao-import-opposite
  - fao-import-eci1
  - fao-import-c20
  - fao-import-c8
  - fao-import-product
  - fao-import-specificity
  - fao-import-reductase
  normalization_reason: Separating the original assays rules out a transfer of substrate
    specificity or protein identity between them. A matched native preparation and
    compound-specific product measurement are still required.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/fatty-acid-oxidation-pathway.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T000329Z-fao-yeast-causal-graph
    finding_id: dci1-catalyst-assignment
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-yeast-fatty-acid-diene-entry
    finding_id: dci1-catalyst-assignment
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-fatty-acid-oxidation-pathway-knowledge-level
    finding_id: dci1-catalyst-assignment
  - repository: CultureBotAI/PathwayMech
    review_id: 20261217T173303Z-yeast-fatty-acid-oxidation-and-targeting
    finding_id: dci1-catalyst-assignment
  - repository: CultureBotAI/PathwayMech
    review_id: 20261217T182131Z-yeast-dci1-evidence-clarification
    finding_id: dci1-catalyst-assignment
  - repository: CultureBotAI/PathwayMech
    review_id: 20261219T104733Z-yeast-peroxisomal-oxidation-and-diene-fates
    finding_id: dci1-catalyst-assignment
  disposition_reason: The studies differ in substrate, strain and preparation. Loss
    of Dci1 changes a tagged Eci1 localization phenotype. That result cannot identify
    the catalyst of 3,5-to-2,4 isomerization. The UniProt attribution traces to the
    earlier extract study. The pathway assignment remains a prediction.
actions:
- action_id: resolve-dci1-branch-continuity
  description: Retain the C20 connection, separate the rat reporter from the yeast
    lysate and preserve the uncertainty about physiological flux and the native diene
    catalyst.
  finding_ids:
  - dci1-branch-continuity
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/fatty-acid-oxidation-pathway.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain exact inspected sources, claim-specific locators and preparation or chemical
    identity.
  - Write supported changes through native history and save a successor scientific
    review.
- action_id: resolve-dci1-catalyst-assignment
  description: Seek primary yeast evidence matching the protein preparation, strain,
    chain length and double-bond geometry to the immediate 3,5-to-2,4 conversion.
    Distinguish the yeast enzyme from the coupled reporter, changes in Eci1 targeting
    and rescue with extra DCI1 copies. Keep the physiological role separate from extract
    activity.
  finding_ids:
  - dci1-catalyst-assignment
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/fatty-acid-oxidation-pathway.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect primary evidence that directly establishes the protein responsible for
    the declared dienoyl-isomerization reaction, with exact construct and substrate
    scope.
  - Do not transfer heterologous complementation, crude-lysate activity or a negative
    tagged-protein assay to an unqualified native-protein claim.
  - Apply supported corrections through managed history and save a linked scientific
    successor.
limitations:
- The upstream assay used yeast lysate plus a rat reporter and did not resolve the
  individual endogenous isomerase.
- The 3,5 intermediate was inferred through the coupled assay. The A300 measurement
  is a conjugated-diene readout and does not independently identify all five double-bond
  geometries.
- The rumenic-acid PHA reporter samples a differently configured C12 branch and does
  not quantify C20 native flux.
- The historical Sps19 product-geometry and Eci1 preparation limitations remain in
  force.
- The 1994 mitochondrial experiment did not measure the location of full-length wild-type
  Faa2 in intact cells. The 1996 full-length localization experiment used an N-terminal
  tag under an oleate-inducible promoter.
- The LoQAtE Faa2 fusion places GFP after the protein’s native C terminus. The 1996
  extra-lysine control establishes sensitivity to one specific C-terminal extension.
  A matched comparison is needed to establish the effect of GFP on Faa2 targeting.
- The fluorescence baseline was below threshold, so the stress calls do not establish
  redistribution. Localization of the untagged protein or its catalytic activity under
  those conditions was not measured.
- The 1999 Gurvitz publisher PDF was inspected directly. The Geisbrecht, Yang, Dmochowska
  and Karpichev comparisons added here use their indexed abstracts. The latter do
  not support a complete comparison of reporter designs or strain backgrounds.
- The BJ1991 Table III percentages describe one colony count comparison. They do not
  measure metabolic flux or identify the native diene isomerase.
- The yeast trans/trans reductase assay distinguishes double-bond position. It does
  not determine product geometry or directly test the 2E,4Z substrate. Tag placement
  and sequence differences also constrain comparison of Eci1 and Sps19 preparations.
- The cofactor survey, receptor assays and homology model do not establish the number
  of FAD molecules bound to Pox1. A Fat1 topology study examined the plasma membrane.
  Hydrolysis during long-chain entry does not identify Tes1 as the import hydrolase.
- The mitochondrial Pot1 screen lacked a separate biochemical confirmation for that
  row. Fractionation, tagged reporters and enzyme assays have different spatial resolution.
  The corrected Table S1 and the LoQAtE workbook represent one screen.
- The thiolase substrate proposal is supported at indexed abstract scope and by inspection
  of the unliganded structure. The construct descriptions for Fox2 and Fat1 and the
  Faa1 kinetic summaries contain internal differences recorded at the affected edges.
- The Pex3 comparison reports whole-cell responses to organelle loss. It does not
  show direct binding of Pex3 to these proteins. The FOX2 response met a nominal P
  value criterion but fell below the enrichment fold-change threshold. The Pex3 deletion
  blot and the software caveat control interpretation of the apparent residual Pex3
  ratio.
- The three technical repeats in each reporter comparison represent one experiment.
  The two conditions in the absolute proteome study differ from the acetate deletion
  series. Neither the total copy numbers nor the relative abundance ratios measure
  import rates or physical stoichiometry.
- The PAS10 comparison is stated in the paper. The displayed Faa2 protection assay
  tests a terminal extension instead. The older reports of Eci1 receptor dependence
  remain at abstract scope.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261219T104733Z-yeast-peroxisomal-oxidation-and-diene-fates
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The residual Eci1 puncta limit the inference from loss of Dci1. Protein and transcript
  changes after loss of Pex3 differ in direction for Eci1 and Pox1. Neither comparison
  identifies the diene isomerase.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
