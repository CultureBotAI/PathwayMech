# How does ATP reach yeast peroxisomes during fatty acid oxidation?

- Review: 20270101T193258Z-yeast-peroxisomal-atp
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2027-01-01T19:32:51.544454Z
- Finished UTC: 2027-01-01T19:32:58.920732Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Without a nucleotide preload, ATP uptake by isolated membranes depended on Pxa1 and Pxa2. With ADP inside, membranes from cells lacking Ant1 and both Pxa proteins retained about one fifth of wild-type uptake. Aac2 could contribute to this residual exchange. The targeting change affected peroxisomal ATP and octanoate oxidation differently across strains. The diene isomerase assignment remains open.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: Review the maintained yeast fatty acid oxidation pathway, the Eci1 mechanism and all twelve protein mappings. Check ATP uptake against substrate preloads, fraction markers, targeting constructs and matched genetic backgrounds. Reassess the two Dci1 findings.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 5aadec4b5f5c3d8ecfb090513960da386858c708.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_YEAST-FAO-PWY | data/pathways/fatty-acid-oxidation-pathway.yaml | maintained | fatty acid oxidation pathway |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Rendered all 330 records. |
| just sssom-export | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | All source mappings agree with the earlier export. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/m5-peroxisomal-atp-0101/kgx | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | The independently exported 21,099 edges and 6,874 nodes match the page downloads. |
| just lint | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Ruff checks passed. |
| just validate-strict | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | The closed schema validated 330 records. |
| just check-identifiers | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | All identifier and label policies passed for 330 records. |
| just validate-history | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | History checks passed for all record events. |
| just check-pages | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | All 330 records agree with the generated pages. |
| just validate | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Project validation passed for all 330 records. |
| just test | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | 8527 passed, 3 skipped, 22 warnings. |
| git diff --check | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | The curation commit passed whitespace checks. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_YEAST-FAO-PWY.

The current graph has 108 participants, 34 reactions, 364 edges, 71 predictions and 195 references. I verified all twelve protein mappings and the three links in the unchanged Eci1 proton transfer step.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_YEAST-FAO-PWY.

Purified Ant1 supports ATP entry with ADP inside. In mixed membranes, loss of the Pxa pair eliminated uptake without a preload. Residual uptake with ADP in the triple deletion suggests another route. The localization and retargeting results support Aac2 as a candidate. They do not isolate its activity in the peroxisomal membrane.

The paired entries in Table S1 agree on the key within-background comparisons. In ant1Δ, Aac2 retargeting lowered the peroxisomal ATP signal significantly while the oxidation comparison gave P = 0.1074. In wild type, oxidation fell significantly while the peroxisomal ATP comparison gave P = 0.0887. In the triple deletion, oxidation fell but the authors could not evaluate the reporter response near its detection limit. The data do not establish a fixed relation between ATP concentration and oxidation rate.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: gomodel:YeastPathways_YEAST-FAO-PWY.

The labeled octanoate assay depends on activation and downstream oxidation of a saturated chain. It cannot establish which yeast protein converts a 3,5-diene to a 2,4-diene. The earlier evidence for the C20 reporter sequence remains intact.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_YEAST-FAO-PWY.

All 364 pathway links and three detailed Eci1 links resolve. The export preserves 2,827 direct evidence entries and 252 endpoint entries. The 20,735 edges for other pathways are unchanged.

## Findings

### dci1-branch-continuity: The C20 assay establishes an upstream route to the diene substrate

major / resolved / confirmed; issue key: fao-yeast-20261213-dci1-branch-continuity.

The C20 assay sequence remains explicit at both specific and generic levels. The two orientations of positional isomerization are distinct. The reporter supplied the final conversion in the coupled test.

Disposition: The C20 assay still distinguishes the positional change from the conversion by the rat reporter. The new transport evidence changes neither the order nor the substrate of these reactions.

### dci1-catalyst-assignment: The native catalyst for the yeast diene isomerization remains unresolved

major / open / confirmed; issue key: fao-yeast-20261214-dci1-catalyst-assignment.

The positive C20 and C6 assays used DCI1-enriched yeast extracts. Deletion extracts retained C8 conversion, whereas the purified MBP fusion lacked detectable C8 activity. Dci1 affects targeting of Eci1, and extra copies of DCI1 supported growth in the absence of Eci1. Neither effect identifies the native diene catalyst. The GO-CAM reaction differs from RHEA:45241, and the reviewed diene assignment still traces to the earlier study.

Disposition: The new experiments measured ATP uptake and oxidation of saturated octanoate. Both processes can affect substrate supply, but neither tests the immediate conversion of a 3,5-diene to a 2,4-diene. The deletion extract retained diene conversion. The identity of the native catalyst remains open.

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
| native | data/pathways/fatty-acid-oxidation-pathway.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current graph has 108 participants, 34 reactions, 364 edges, 71 predictions and 195 references. I verified all twelve protein mappings and the three links in the unchanged Eci1 proton transfer step. |
| predecessor | reviews/structured/20270101T171334Z-yeast-diene-balance/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The preceding review confirmed the distinct C8 and C14 balances and preserved the C20 reporter sequence. It left the native diene isomerase unresolved. |
| projection | pages/records/gomodel_YeastPathways_YEAST-FAO-PWY.html; Record page, history, index, map, graph export, Eci1 mechanism and mappings. | supports | All 364 pathway links and three detailed Eci1 links resolve. The export preserves 2,827 direct evidence entries and 252 endpoint entries. The 20,735 edges for other pathways are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-peroxisomal-atp-0101-application.json; Record hash, changed sections, history and edge counts. | supports | The update adds one carrier, one exchange activity and thirteen links. Four older edges received additional support. Two source descriptions now specify the added scope of the reading. The exact authority terms came from the existing S288C and GO releases. |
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
| thiolase-import-fox2-pool | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, A3168–G3168 and M3168 | supports | Q02207 (FOX2) has a mean cytosolic fraction of 0.6809 with standard deviation 0.3340 across six measurements. The complementary fraction of 0.3191 combines all other fractions. |
| thiolase-import-design | PMID:41330938; Results, steady-state maps, Figure 1a–b and Methods, Yeast strains and Cytosolic pool analysis | supports | Unperturbed W303-derived yeast was mapped in three biological replicates with two technical replicates each. The authors estimated the cytosolic fraction using intensities weighted by protein recovery across all seven fractions. |
| thiolase-import-loss | PMID:41330938; Results, recovery in the cytosol fraction, Figure 1 and Supplementary Figure 1 callout | supports | Some organelle contents entered the supernatant. The authors specifically caution that damaged nuclei can release proteins into this fraction. Conversely, cytosolic complexes may sediment with organelles. A recovery estimate need not equal the fraction in the cytosol of intact cells. |
| thiolase-import-native-receptor | PMID:15545321; Figure 1A–B, W303 and Δpex7, Pex7p, thiolase and AOx rows. Results on native Pex7p. | supports | The receptor band in W303 is absent from the deletion control. Thiolase is predominantly in the organelle pellet in W303 and moves to the supernatant without Pex7. Acyl-CoA oxidase remains predominantly in the pellet in both strains. The differential response supports selective loss of thiolase import. |
| thiolase-import-w303-single | PMID:9864360; Figure 4C, W303 and single deletions, anti-thiolase panels and supernatant/pellet lanes. Results on thiolase packaging. | supports | In W303, loss of Pex18 distributed approximately half the thiolase to the cytosol. Signal remained in the pellet. Loss of Pex21 alone gave a predominantly pellet distribution and punctate staining resembling wild type. The authors do not assign a fraction of wild-type import to either co-receptor. |
| thiolase-import-w303-double | PMID:9864360; Figure 4C, single and double deletions, thiolase and multifunctional protein blots, catalase A images. | supports | Thiolase remained partly in the pellet without Pex18 but shifted completely to the supernatant when Pex21 was also lost. The multifunctional protein remained enriched in the pellet and catalase A retained punctate staining. Both co-receptors together account for the selective import phenotype. |
| thiolase-import-gradient | PMID:26276932; Table 1 and Figure 2A, left, Fox3 and Pcs60 rows in all four gradients. Results on the residual import of Fox3. | supports | In the UTL-7A series under osmotic stress with oleate, Fox3 was present in peroxisome-enriched fractions 3 and 4 in wild type and both single deletions. Loss of both co-receptors displaced it to the light end of the gradient while the Pcs60 marker remained in the dense fractions. |
| thiolase-import-stress | PMID:26276932; Results preceding Figure 2 and Figure 2A–B, left-hand Fox3 blots compared with the quantified Gpd1 data. | supports | The authors describe partial Fox3 import defects in both single deletions. The Pex21 result differs from the W303 study. The strain background, conditions and fractionation differ. Panel B measures Gpd1, so it provides no numerical estimate of the thiolase defect. |
| thiolase-import-pellet | PMID:40739340; Figure 2b–c, Pot1 blots and Source Data Fig. 2, MOESM4, Fig. 2c plotted data A1:K3 and C22:G23. | supports | Across three fractionations, mean Pot1 recovery in the organelle pellet fell from 79.3% in wild type to 21.9% without Pex39. The workbook reports a two-sided P value of 0.00247. The denominator is the sum of the supernatant and pellet signals, not total cellular thiolase activity. |
| thiolase-import-raw-pellet | PMID:40739340; Source Data Fig. 2, Fig. 2c raw intensities A39:H50, A123:H134 and A207:H218. Compare Fig. 2c plotted data, D2:J3. | supports | After background subtraction, pellet intensity divided by the sum of pellet and supernatant reproduces all six Pot1 fractions. Every wild-type value exceeds every value in the Pex39-deficient group. Residual pellet signal precludes a claim of complete displacement. |
| thiolase-import-controls | PMID:40739340; Figure 2b–c and Source Data Fig. 2, Fig. 2c plotted data A6:K9. Compare the raw intensities tab for Cta1 and Pex3. | supports | The organelle fraction contained 93.9% and 95.4% of Cta1 in wild-type and Pex39-deficient yeast, respectively. Pex3 recovery was 88.7% and 87.6%. Cta1 had three replicates and Pex3 had two. Retention of both markers argues against general loss of the organelle fraction. |
| thiolase-import-total-pot1 | DOI:10.1038/s41556-025-01711-z; Supplementary Table 3, B3170:M3170 and S3170, AE3170, AQ3170, BC3170 | supports | YIL160C is the sole member of the Pot1 group. Its four normalized log2 ratios give a mean of −0.041 for loss of Pex39 versus wild type. The adjusted P value is 0.975. The whole-cell data show no significant decline in Pot1 and cannot locate the protein. |
| thiolase-import-faa3-pool | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, A1880–G1880 and M1880 | supports | P39002 (FAA3) has a mean cytosolic fraction of 0.0118 with standard deviation 0.0183 across six measurements. The complementary fraction of 0.9882 combines all other fractions. |
| thiolase-import-faa3-marker | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (C) SVM predictions, A2355–F2355. Compare Supplementary Data 2, (B) row 1609 and Supplementary Data 3, SVM predictions row 2355. | supports | The plasma membrane call for Faa3 has high confidence and a score of 0.8303. Faa3 was a plasma membrane marker for the classifier. The call does not test other culture conditions. |
| thiolase-import-classifier | PMID:41330938; Figure 1 and Methods on organelle maps, Support Vector Machine classification and cytosolic pool analysis. | supports | The organelle classifier uses six sedimented fractions. Cytosolic recovery is estimated separately. A protein used to define a compartment for training does not supply an independent test of that compartment label. |
| thiolase-import-tes1-pool | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, A2304–G2304 and M2304 | supports | P41903 (TES1) has a mean cytosolic fraction of 0.0000 with standard deviation 0.0000 across six measurements. The complementary fraction of 1.0000 combines all other fractions. |
| thiolase-import-tes1-marker | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (C) SVM predictions, A2198–F2198. Compare Supplementary Data 2, (B) row 1547 and Supplementary Data 3, SVM predictions row 2198. | supports | The classifier assigned Tes1 to peroxisomes with low confidence and a score of 0.6430. The protein was a peroxisome marker. The call is not independent of the reference annotation. |
| thiolase-import-pex5-pool | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, A1299–G1299 and M1299 | supports | P35056 (PEX5) has a mean cytosolic fraction of 0.4324 with standard deviation 0.2402 across six measurements. The complementary fraction of 0.5676 combines all other fractions. |
| thiolase-import-pex5-marker | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (C) SVM predictions, A2193–F2193. Compare Supplementary Data 2, (B) row 1545 and Supplementary Data 3, SVM predictions row 2193. | supports | The classifier assigned Pex5 to peroxisomes with medium confidence and a score of 0.7494. Pex5 was itself a peroxisome marker. The score does not measure the fraction of receptor inside the organelle. |
| thiolase-import-pex3-pool | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, A891–G891 and M891 | supports | P28795 (PEX3) has a mean cytosolic fraction of 0.0000 with standard deviation 0.0000 across six measurements. The complementary fraction of 1.0000 combines all other fractions. |
| thiolase-import-pex39-id | UniProtKB:P47087; #/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/uniProtKBCrossReferences/19 | supports | The reviewed S288C entry identifies PEX39 at YJR012C, SGD S000003773. The reference sequence is 132 residues long. |
| thiolase-import-pex7-id | UniProtKB:P39108; #/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/uniProtKBCrossReferences/26 | supports | The reviewed S288C entry identifies PEX7 at YDR142C, SGD S000002549. The reference sequence is 375 residues long. |
| thiolase-import-pex39-function | UniProtKB:P47087; #/comments/0/texts/0, #/comments/1/texts/0 | supports | The function annotation links Pex39 to Pex7 and to PTS2 cargo import. It cites the two 2025 papers. The entry summarizes their evidence and does not independently measure protein abundance. |
| thiolase-import-strains | DOI:10.1038/s41556-025-01711-z; Supplementary Table 4, A3:B13 and A33:B38 | supports | The strain list names the BY4741 pair SC174 and SC601 with the same lysine and arginine auxotrophies. SC601 also lacks YJR012C. The microscopy strains yMS6884, yMS7051 and yMS7067 carry Pot1-mNeonGreen and Pex3-mScarlet and differ at PEX39 or PEX7. |
| thiolase-import-silac | PMID:40739340; Figure 2e and Methods, whole-cell SILAC analysis and protein quantification. | supports | The authors compared oleate-induced yeast in four replicates. They used unique peptides, imputation and cyclic loess normalization, then moderated tests with Benjamini–Hochberg adjustment. The figure generally required quantification in three replicates. Pex39 itself was an exception, detected in one. |
| thiolase-import-pex7-drop | DOI:10.1038/s41556-025-01711-z; Supplementary Table 3, A1:M5 and row 5, columns P, AB, AN, AZ and S, AE, AQ, BC | supports | YDR142C forms a single-protein group. Four, four, three and two unique peptides support the respective measurements. All four normalized log2 ratios are negative. Their mean is −1.549 for loss of Pex39 versus wild type, or about 34% of wild-type Pex7. The adjusted P value is 0.0157. |
| thiolase-import-weak-measurements | DOI:10.1038/s41556-025-01711-z; Supplementary Table 3, B–M and replicate columns in rows 2133, 3154, 3167 and 4139 | supports | The Pex3, Pex5 and Cta1 whole-cell comparisons have adjusted P values above 0.95. Pex18 has ratios only in replicates three and four, and its summary cells K4139 and L4139 are blank. The statement about Pex18 in the paper cannot be read as a four-replicate test in this table. |
| thiolase-import-response | PMID:40739340; Results accompanying Figure 2b–e, including the paragraph on Pex7 abundance and Extended Data Figure 3e. | supports | The authors report a fall in Pex7 in yeast lacking Pex39 and confirmation by immunoblot. They interpret the abundance change as one contributor to defective import. The measurement does not establish why Pex7 falls or whether this alone accounts for the import phenotype. |
| thiolase-import-pex7-location | UniProtKB:P39108; #/comments/3/subcellularLocations, #/uniProtKBCrossReferences/42, #/uniProtKBCrossReferences/45 | supports | The curated receptor locations include cytosol and peroxisome. The peroxisome cross-reference cites the W303 study alongside earlier studies. It is not an additional fractionation experiment. |
| thiolase-import-tag-shift | PMID:15545321; Figure 1B–C and Results comparing native Pex7p and Pex7p–GFP. | supports | Most native Pex7 appears in the W303 supernatant, with a weaker pellet signal. In the side-by-side comparison, the C-terminal GFP fusion has a stronger pellet signal than the native protein. The distribution of the fusion cannot quantify the endogenous peroxisomal pool. |
| thiolase-import-pex7-pool | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, A1908–G1908 and M1908 | supports | P39108 (PEX7) has a mean cytosolic fraction of 0.9292 with standard deviation 0.0640 across six measurements. The complementary fraction of 0.0708 combines all other fractions. |
| thiolase-import-synonyms | UniProtKB:P39108; #/genes/0/synonyms, #/comments/0/texts/0 | supports | The entry links PAS7 and PEB1 to PEX7 and identifies thiolase as a cargo with an N-terminal PTS2. It cites the receptor complex study for recognition and earlier yeast work for import. |
| thiolase-import-pot1-id | UniProtKB:P27796; #/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/uniProtKBCrossReferences/24 | supports | The reviewed S288C entry identifies POT1 at YIL160C, SGD S000001422. The reference sequence is 417 residues long. |
| thiolase-import-signal | UniProtKB:P27796; #/genes/0, #/features/2, #/uniProtKBCrossReferences/9 | supports | The POT1 entry also names FOX3. It maps the PTS2 region to residues 1–15 and links the signal peptide structure to 3W15. The peptide location and the structure annotation rely on the same study. |
| thiolase-import-pas7 | PMID:7957058; MED abstract, complementation group 7 and comparison of thiolase with SKL proteins. | supports | The authors identified two mutants in one group and assigned PAS7 to thiolase import. Targeting of proteins bearing SKL was retained. The predicted gene product has 375 residues. The later receptor localization experiment described in the abstract used a Myc tag. |
| thiolase-import-pex18-id | UniProtKB:P38855; #/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/uniProtKBCrossReferences/20 | supports | The reviewed S288C entry identifies PEX18 at YHR160C, SGD S000001203. The reference sequence is 283 residues long. |
| thiolase-import-pex18-location | UniProtKB:P38855; #/comments/3/subcellularLocations, #/uniProtKBCrossReferences/33 | supports | The reviewed annotation includes cytoplasm and the cytoplasmic face of the peroxisomal membrane. The SGD cross-reference lists cytosol with direct assay evidence. These assignments allow a soluble pool and a membrane-associated pool. |
| thiolase-import-coreceptor | UniProtKB:P38855; #/comments/1/texts/0 | supports | The reviewed subunit annotation places Fox3, Pex7 and Pex18 in a cytosolic complex before import. It distinguishes the cargo complex from other partners of Pex18. |
| thiolase-import-cytosolic-recovery | PMID:19183303; Table 1, page 458 and Figure 2A, page 453, untagged control and Fox3–TEV–ProtA lane. See Results on the cytosolic complex, pages 452–453. | supports | In the UTL7-A series, affinity isolation from the cytosolic fraction with tagged Fox3 recovered endogenous Pex18 and Pex7. The untagged control lacked corresponding bands. The tag was on Fox3 in this comparison. The experiment does not distinguish cargo in transit from Fox3 released during fractionation. |
| thiolase-import-pex21-id | UniProtKB:P50091; #/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/uniProtKBCrossReferences/24 | supports | The reviewed S288C entry identifies PEX21 at YGR239C, SGD S000003471. The reference sequence is 288 residues long. |
| thiolase-import-annotation | UniProtKB:P50091; #/comments/0/texts/0, #/uniProtKBCrossReferences/7 | supports | The entry links Pex21 to Pex7 and 3W15 but calls the cargo signal C-terminal. This conflicts with the N-terminal Pot1 signal in the cargo record and in chain C. The C-terminal yeast fragment in chain B belongs to Pex21. |
| thiolase-import-chains | DOI:10.2210/pdb3w15/pdb; _struct_ref_seq alignments 1–3, _entity_poly and _struct_ref_seq_dif rows 1–15 | supports | Chain A represents Pex7 with residues 257–265 deleted. Chain B contains Pex21 residues 190–288. Chain C carries Pot1 residues 1–15 in a fusion. All three chains have extra expression residues. The deposited yeast segments match their S288C references after accounting for these differences. |
| thiolase-import-training-markers | https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM5_ESM.xlsx; Supplementary Data 2, (B) Compartment markers, rows 1545, 1547 and 1609. Compare (A) row 634. | supports | Pex5 and Tes1 were peroxisome markers and Faa3 was a plasma membrane marker. Pex7 had an ambiguous reference label. None of those database labels gives the amount recovered from cytosol. |
| thiolase-import-pools | https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM6_ESM.xlsx; Supplementary Data 3, MC split rows 329, 3826, 3827, 3830, 3831 and 3908. SVM predictions, rows 2193, 2198 and 2355. | supports | The cytosolic fractions agree with Supplementary Data 1. Classification gives medium confidence for Pex5, low for Tes1 and high for Faa3. Pex7 lacks a full steady-state map and classifier assignment. |
| thiolase-import-profiles | https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM17_ESM.zip; Supplementary Data 14, Steady State Maps, ProteinGroups_Yeast_Steady_State_Maps.txt rows 992, 1018, 1406, 1697, 1994, 2022, 2029, 2425, 2701, 3311 and 3749. Compare AnalysedDatasets_Yeast_Steady_State_Maps.json. | supports | Each of the eleven majority accessions identifies a single-protein group. Normalizing intensities within the six sedimented fractions reproduces 49 complete profiles. Pex7 had three unique peptides and signal in all six cytosolic samples, with no complete organelle profile. |
| thiolase-import-receptor-abstract | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A15545321+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1; Europe PMC MED indexed abstract, receptor export experiment. | supports | The re-export comparison uses Pex7 released from a fusion. It concerns receptor recycling. The native W303 band distribution comes from a separate experiment in the paper. |
| thiolase-import-w303-blots | https://pmc-oa-opendata.s3.amazonaws.com/PMC2172567.1/200407119f1.jpg; Figure 1, panels A–C. Native and tagged receptor lanes and import controls. | supports | The native receptor is predominantly soluble and thiolase predominantly pellet-associated in W303. In the absence of Pex7 the thiolase distribution changes while that of oxidase does not. The fusion is more pellet-associated than endogenous Pex7. |
| thiolase-import-distribution-image | https://pmc-oa-opendata.s3.amazonaws.com/PMC12339391.1/41556_2025_1711_Fig2_HTML.jpg; Figure 2b–e. Yeast blot, distribution, fluorescence and whole-cell protein panels. | supports | Pot1 shifts out of the pellet after Pex39 loss while Cta1 remains enriched there. The Pot1 fusion appears more diffuse. The protein abundance plot separates Pex7 from Pot1. The fluorescence reporter does not supply the numerical fractions. |
| thiolase-import-distribution-data | https://pmc-oa-opendata.s3.amazonaws.com/PMC12339391.1/41556_2025_1711_MOESM4_ESM.xlsx; Source Data Figure 2, Fig. 2c raw intensities, rows 39–50, 123–134 and 207–218. Compare Fig. 2c plotted data, rows 2–3 and 22–23. | supports | Background subtraction and normalization to the sum of both fractions give mean organelle recoveries of 0.79266 and 0.21942. A two-sided Welch test reproduces the listed P value of 0.00247. The equal-variance calculation gives 0.00198. The published legend specifies an unpaired two-sided test. |
| thiolase-import-w303-coreceptors | https://pmc-oa-opendata.s3.amazonaws.com/PMC2175223.1/JCB9809010.f4c.jpg; Figure 4C. Anti-thiolase and anti-catalase staining and bottom two immunoblots. | supports | The thiolase signal is split between pellet and supernatant without Pex18 and disappears from the pellet after loss of both co-receptors. Catalase remains punctate, and multifunctional protein is still detectable in the pellet. |
| thiolase-import-gradient-coreceptors | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/7312/4646183/3b0d40c40d87/zbc0441527500002.jpg; Figure 2A, left panels for Fox3 and Pcs60 and fraction labels above wild type. Compare the label of Figure 2B. | supports | Both single deletions retain dense-fraction Fox3 signal. In the double deletion the prominent Fox3 bands are at the light end, while Pcs60 remains at the dense end. The bar chart is for Gpd1. |
| thiolase-import-recycling | https://pmc-oa-opendata.s3.amazonaws.com/PMC12173945.1/PMC12173945.1.xml; PMC12173945.1, Figures 4–7 and Extended Data Figure 7. Yeast protein comparisons only. | supports | The authors distinguish recycling of the Pex7 receptor from initial cargo binding. The comparisons include tagged Pex7, a Pot1 reporter, isolated peptides and models. Their recycling interpretation cannot quantify native thiolase import or explain the entire change in Pex7 abundance. |
| thiolase-import-docking | https://pmc.ncbi.nlm.nih.gov/articles/PMC134009/; Figures 9C and 11A,C and associated Results. | supports | Tagged Pex18 recovered Fox3 in the absence of Pex21 but not Pex7. In a separate comparison, deleting both co-receptors prevented accumulation of Fox3 with tagged Pex7 in the docking mutant. These data address formation of the cargo complex before docking, without excluding peptide binding by Pex7. |
| thiolase-import-docking-summary | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A12167700+AND+SRC%3AMED&amp;format=json&amp;resultType=core; Europe PMC MED indexed abstract, paragraph on Pex7 and docking. | supports | The authors place the requirement for the co-receptors before docking. This is the indexed account of the same work, not a separate experiment. |
| thiolase-import-pre-import-summary | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A19183303+AND+SRC%3AMED&amp;format=json&amp;resultType=core; Europe PMC MED indexed abstract, cytosolic complex and membrane docking. | supports | The authors propose assembly of a ternary complex preceding docking. Apparent molecular mass does not count subunits. |
| thiolase-import-structure-abstract | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A23812376+AND+SRC%3AMED&amp;format=json&amp;resultType=core; Europe PMC MED indexed abstract, crystal structure and hydrophobic interface. | supports | The authors describe the targeting signal on thiolase, the Pex7 platform and the C-terminal region of Pex21. The structural study did not determine the distribution of full-length thiolase in native W303 cells. |
| thiolase-import-cargo-differences | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A26276932+AND+SRC%3AMED&amp;format=json&amp;resultType=core; Europe PMC MED indexed abstract, cargo preference of the two co-receptors. | supports | The authors emphasize the role of Pex18 in oleate-induced thiolase import. The Pex21 requirement for another cargo cannot be applied as an absolute requirement for Fox3. |
| thiolase-import-redundancy | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A9864360+AND+SRC%3AMED&amp;format=json&amp;resultType=core; Europe PMC MED indexed abstract, comparison lacking both peroxins. | supports | The abstract identifies the partial redundancy and joint loss phenotype. The comparison of individual thiolase distributions requires the separate Figure 4C reading. |
| thiolase-import-recognition | DOI:10.2210/pdb3w15/pdb; _atom_site, model 1, assembly operator 1. Cross-check against the polymer sequence and both residue-numbering systems. | supports | All 15 Pot1 residues in the fusion have modeled atoms. At a 4 Å cutoff, ten touch Pex7 and eight touch Pex21. Four touch both and one touches neither. The counts use non-hydrogen atoms with positive occupancy and alternate location A or blank. The geometry does not demonstrate import of intact protein. |
| thiolase-import-coverage | DOI:10.2210/pdb3w15/pdb; _atom_site author chains A–B and _struct_ref_seq_dif. | supports | The coordinates cover 336 Pex7 positions and 72 Pex21 positions. Missing density extends beyond the deleted Pex7 residues. Pex21 begins at residue 190 in the sequence and 197 in the modeled coordinates. |
| thiolase-import-cargo-binding | PMID:19183303; Figures 3–4 and Results, p. 454. | supports | Tagged Fox3 co-isolated Pex7 even in the absence of Pex18 and Pex21. Pex18 was not recovered with tagged Fox3 when Pex7 was absent. Peptide recognition and the later requirement for co-receptors are compatible. The apparent mass near 150 kDa does not establish the proposed subunit ratio. |
| thiolase-import-cargo-selectivity | PMID:26276932; Results for Figure 1B and the Fox3 comparison in Figure 2A. | supports | The authors did not detect Fox3 with tagged Pex21 in a cytosolic preparation under salt stress. This does not exclude a Pex21 contribution to thiolase import in the separate oleate comparison. |
| tes1-mito-identity | UniProtKB:P41903; Entry 195, primaryAccession, genes[0], organism.taxonId, SGD cross-reference and sequence.value. | supports | The S288C reference P41903 identifies TES1, also called PTE1, as YJR019C and links it to SGD:S000003780. The 349 residues match the reference sequence in Table S1. This comparison does not identify every residue in the preparations. |
| tes1-mito-study | DOI:10.1016/j.celrep.2017.06.014; Table S1, Results - Summary of Study, A3697–H3697 and K3697–M3697. | supports | Row 3697 identifies YJR019C, P41903 and TES1. The authors include the protein in the high-confidence mitochondrial set and report membrane-potential-dependent import. List B denotes an earlier mitochondrial assignment from high-throughput work. |
| tes1-mito-protein | DOI:10.1016/j.celrep.2017.06.014; Table S1, Results - Summary of Study, AO3697–AX3697. | supports | Group 1986 shows Tes1 in both the postmitochondrial supernatant and the purified mitochondrial fraction. In the separate mitochondrial comparison, group 2089 was quantified in all four replicates. Its mean log2 ratio of purified to crude mitochondria was 0.119248. The mean alone does not establish localization. |
| tes1-mito-resolution | DOI:10.1016/j.celrep.2017.06.014; Table S1, Results - Summary of Study, BE3697–BJ3697. | supports | The authors classified Tes1 group 806 in the combined matrix and inner membrane category. This profile cannot distinguish those two locations. |
| tes1-mito-dual | PMID:28658629; PMC5494306.1, Results, Mitochondrial Proteins with Dual Localization, and Figure 6C. | supports | The authors report both a peroxisomal and a mitochondrial location for Tes1. The earlier peroxisomal assignment came from single-protein studies. The mitochondrial result does not localize the diene hydrolysis reaction. |
| tes1-mito-assay | PMID:28658629; PMC5494306.1, Results, Mitochondrial Proteins with Dual Localization, and Figure 6B legend. | supports | The authors synthesized seven proteins in a cell-free system with radiolabeled methionine and tested import into isolated wild-type mitochondria. They report membrane-potential-dependent import without processing. This experiment differs from the protein A fractionation in panel A. |
| tes1-mito-matrix | PMID:28658629; PMC5494306.1, Results, Mitochondrial Proteins with Dual Localization, final paragraph and Figure 6B. | supports | The authors interpret protection after swelling and protease treatment as translocation of the seven labeled proteins into the matrix. Tes1 is the protein in lanes 25–30 of panel B. The matrix assignment here applies to the import assay. |
| tes1-mito-figure | https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/gr6.jpg; Figure 6, panels A–C. Panel B, lanes 25–30. | supports | Panel B identifies Tes1 among the radiolabeled proteins. The band persists after protease treatment and swelling with membrane potential. Without potential, the protease-treated lanes lack comparable protection. Tes1 does not appear among the nine protein A panels in A. Panel C shows both peroxisomal and mitochondrial locations. |
| tes1-mito-scope | https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc1.pdf; Document S1, Tables S4B, S6 and S7, YJR019C rows, and yeast strains section, PDF pages 18–21. | supports | The authors list Tes1 among prior high-throughput assignments, report import, retain a combined matrix and inner membrane category for mass spectrometry, and list the prior peroxisome assignment. The strain section lists BY4741, BY4742 and YPH499 backgrounds. Figure 6B alone cannot specify one of them. |
| tes1-mito-groups | https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc3.xlsx; Table S2, sheets A row 1935, B row 671, C row 1884, G row 695 and H row 698. | supports | The YJR019C rows identify groups 1986, 2089 and 806 in different assays. Group 2089 contains one protein with 67 unique peptides across replicates. Group 806 has one protein and matches the three profile ratios in Table S1. Its sequence adds a terminal stop symbol after the same 349 residues. |
| tes1-mito-dispersion | https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc3.xlsx; Table S2B, K671–L671 and Table S2C, H1884–K1884. | context_only | The four log2 ratios are −0.05053, 0.27088, −0.12918 and 0.38582. Their mean is 0.1192475. The column labeled SEM gives 0.248055, matching the sample standard deviation. The standard error calculated from the four values is 0.124028. |
| tes1-mito-classification | https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc4.xlsx; Table S3, High-confidence mito. proteome, A466–J466. | supports | The single TES1 row identifies YJR019C and P41903. It retains the combined matrix and inner membrane assignment. This is a summary from the same study. |
| redox-lysate | PMID:7628449 Europe PMC indexed abstract; MED record, #/resultList/result/0/abstractText, MDH3 disruption. | supports | Disrupting MDH3 impaired fatty acid oxidation in intact yeast. Lysates retained normal activity. The mutant failed to grow on oleate and grew normally on the other nonfermentable carbon sources tested. |
| redox-backgrounds | DOI:10.1038/s41598-017-11942-2 Supplementary Information, 41598_2017_11942_MOESM1_ESM.pdf; Supplementary Table 1, page 2, parental strains and MDH3 and GPD1 deletions. | supports | The strain table includes both BY4741 and BY4742. It assigns the single mdh3 and gpd1 deletions and their combination to BY4741. |
| redox-oleate-growth | PMID:28928432; Figure 2A and Results on redox balance during growth on oleate. | supports | The gpd1 deletion grew much like wild type on oleate. Growth was poor without MDH3 and slightly poorer in the double deletion. The authors compared both plates and liquid cultures. |
| redox-c8 | PMID:28928432 PMC5605654, 41598_2017_11942_Fig2_HTML.jpg; Figure 2E, first five bars and the double deletion with empty vector. Caption and Methods, β-oxidation assays. | supports | In oleate-grown cells, labeled octanoate oxidation was about 85% of wild type for gpd1Δ, 19% for mdh3Δ and 12% for the double deletion. These estimates come from bar heights. The caption reports three independent experiments and standard errors. |
| redox-growth-rescue | PMID:28928432 PMC5605654, 41598_2017_11942_Fig2_HTML.jpg; Figure 2D, liquid oleate growth and plate comparisons. | supports | The double mutant carrying Gpd1-GFP-PTS1 grew better on oleate than the vector control and remained below wild type. The ordinary Gpd1-GFP fusion gave little improvement in liquid oleate medium. |
| redox-rescue-plot | PMID:28928432 PMC5605654, 41598_2017_11942_Fig2_HTML.jpg; Figure 2E, 41598_2017_11942_Fig2_HTML.jpg. Compare the last five bars. | supports | In the double deletion the bar labeled GPD1-mCh-PTS1 reaches about 34% of wild-type octanoate oxidation. The vector, ordinary mCh fusion, PTS2 deletion and GFP bars lie near 9–13%. The plot reports activity relative to wild type. |
| redox-rescue-text | PMID:28928432; Results paragraph citing Figure 2D–E and Methods on plasmid construction. Compare the panel labels. | context_only | The Results call the rescuing fusion Gpd1-GFP-PTS1 for growth and oxidation. The Methods describe Gpd1-mCherry-PTS1. Panel D labels the growth construct GFP-PTS1 and panel E labels the oxidation construct mCh-PTS1. |
| redox-c18 | PMID:43182557; Figure 5A, page 6, and Results on Mdh3 and Gpd1. | supports | Loss of MDH3 lowered oleate oxidation by about 75%. The authors describe gpd1Δ as retaining normal activity. The double deletion retained about 10% of wild type. The legend specifies four technical replicates. |
| redox-readout | PMID:43182557; Materials and methods, yeast strains and fatty acid oxidation activity. Figure 5A–B. | supports | The authors list BY4742 derivatives lacking MDH3, GPD1 or both. They summed labeled carbon dioxide and acid-soluble products from labeled fatty acid. This is a whole-cell oxidation readout. |
| redox-carrier | PMID:43182557; Figure 5B, first two bars from the bottom for wild type and the next two for mdh3Δ. | supports | The oleate oxidation rate in mdh3Δ increased from approximately 12 to 47 pmol per hour per million cells with Pmp47 from Debaryomyces hansenii. Wild type without that carrier gave about 52 in the same panel. Values are estimates from the bars. |
| redox-proxy | PMID:43182557; Figure 5C, page 6, lowest four bars. Results on CPT2-PTS1 and mass spectrometric metabolite analyses. | supports | After palmitate exposure, cells expressing peroxisome-targeted CPT2 gave a hydroxy to keto C16 carnitine ratio near 38 in mdh3Δ and 3 in wild type. The ratio fell to about 10 with Pmp47 in mdh3Δ. The plot reports carnitine derivatives. |
| redox-scheme | PMID:43182557; Introduction, paragraph on the third step of the oxidation cycle, and Figure 1A. | context_only | The authors link NADH formation at the hydroxyacyl-CoA dehydrogenase step to the malate and glycerol phosphate shuttles. They identify Fox2 as the bifunctional protein. Their introduction describes an L intermediate. |
| redox-matrix-method | PMID:40524011 https://doi.org/10.1038/s44318-025-00486-1; PMC12317151.1, Figure 1B–C, G–J, Figure EV1 and Appendix Table S1, page 9. | supports | The reporters label the mitochondrial matrix or intermembrane space. Split GFP and protease protection tested reporter location. The reporter strains include MR6 and W303 derivatives. The FLAG tag belongs to the reporter. |
| redox-matrix-contrast | DOI:10.1038/s44318-025-00486-1 Dataset EV1, 44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, MR6 IMS - MR6 Su9, row 10 and Normalized signal sum, row 881, YJR019C and P41903. | supports | Tes1 has a reported log₂ difference of −5.002 for intermembrane space minus matrix in MR6. All four matrix signals exceed every available intermembrane space value in each wild-type background. One MR6 intermembrane space value and all eight control values are NA. |
| redox-matrix-search | PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245 txt.zip; Data availability, PRIDE PXD057245, txt.zip, txt/proteinGroups.txt line 1298 and txt/peptides.txt group 1296. Compare txt/summary.txt. | supports | The search assigns 25 unique peptides to Tes1. The eight wild-type matrix runs have 10–20 peptides each identified by MS/MS. The corresponding intermembrane space runs have zero to four. One MR6 control has an MS/MS identification and another a match despite zero LFQ intensities. |
| redox-mdh3-identity | UniProtKB:P32419; #/primaryAccession, #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/22 and #/sequence/length | supports | The reviewed S288C entry for Mdh3 links YDL078C to SGD:S000002236. Its reference protein contains 343 residues. |
| redox-mdh3-reaction | UniProtKB:P32419; #/comments/0/reaction, including reactionCrossReferences and evidences | supports | The Mdh3 entry links EC 1.1.1.37 to the undirected Rhea reaction 21432. It writes oxidation of (S)-malate by NAD on the left-to-right reading. The proposed shuttle uses the reverse direction. The reaction annotation uses the PROSITE rule PRU10004. The separate SGD activity annotation cites an experiment. |
| redox-mdh3-chemistry | RHEA:21434; Rhea release 142, rh:21432 rh:directionalReaction rh:21434, rh:21434 rh:substrates rh:21432_R and rh:products rh:21432_L. | supports | The approved reductive direction is oxaloacetate + NADH + H(+) =&gt; (S)-malate + NAD(+). Charge and element counts balance. Rhea identifies the chemistry independently of its role in yeast. |
| redox-mdh3-activity | PMID:1447211 Europe PMC indexed abstract; MED #/resultList/result/0/abstractText, purification, gene identification and immunochemical analysis. | supports | Mdh3 was purified from a haploid yeast strain lacking functional MDH1 and MDH2. The cloned sequence encodes 343 residues and ends in SKL. Immunochemical evidence supported organelle localization. This description does not identify the assay strain as S288C. |
| redox-gpd1-identity | UniProtKB:Q00055; #/primaryAccession, #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/30 and #/sequence/length | supports | The reviewed S288C entry for Gpd1 links YDL022W to SGD:S000002180. Its reference protein contains 391 residues. |
| redox-gpd1-reaction | UniProtKB:Q00055; #/comments/1/reaction, including reactionCrossReferences and evidences | supports | The Gpd1 entry links EC 1.1.1.8 to the undirected Rhea reaction 11092. It writes oxidation of sn-glycerol 3-phosphate by NAD on the left-to-right reading. The proposed shuttle uses the reverse direction. The entry cites PMID 8196651 for this assignment. |
| redox-gpd1-chemistry | RHEA:11094; Rhea release 142, rh:11092 rh:directionalReaction rh:11094, rh:11094 rh:substrates rh:11092_R and rh:products rh:11092_L. | supports | The approved reductive direction is dihydroxyacetone phosphate + NADH + H(+) =&gt; sn-glycerol 3-phosphate + NAD(+). Charge and element counts balance. Rhea identifies the chemistry independently of its role in yeast. |
| redox-gpd1-activity | PMID:8196651 Europe PMC indexed abstract; MED #/resultList/result/0/abstractText, assignment of GPD1 and glycerol response to osmotic stress. | supports | The authors identified GPD1 as encoding a cytosolic NADH-dependent glycerol phosphate dehydrogenase. Loss of GPD1 strongly decreased glycerol production. This work does not address a second protein pool in peroxisomes. |
| redox-mdh3-marker | PMID:36122347; Methods, Yeast library preparation and automated fluorescence microscopy. Figure 4A legend. | supports | The screen compared GFP reporters with a Pex3-mCherry marker in cells expressing wild-type Pex5 or receptor variants. The PTS1 cargo library placed GFP at the N terminus. Images represent a single focal plane. |
| redox-mdh3-variant | PMID:36122347; Results on PTS1 import, Figure 4A, category 3, and text describing Supplementary Figure 4C. | supports | The authors detected no clear reduction of peroxisomal targeting for Lys1, Mdh3 or Cat2 with Pex5 S507D/S523D. Other reporters lost targeting in the same comparison. The cells retained the variant receptor. |
| redox-mdh3-loss | PMID:36122347; Results following Figure 4A and Methods, Yeast library preparation, separate GFP-Mdh3 comparison in Supplementary Figure 4D. | supports | GFP-Mdh3 was cytosolic when PEX5 or PEX8 was deleted. This comparison used separate control and deletion strains. The receptor variant that retained targeting differs from loss of Pex5. |
| redox-gpd1-puncta | PMID:28928432; Figure 2B and caption, Results on the Gpd1 reporter in oleate-grown cells. | supports | Some Gpd1-GFP puncta overlapped HcRed-PTS1 against a diffuse background. The pex3 comparison showed diffuse signal. The display enhanced the ordinary fusion relative to the version with an added targeting signal. |
| redox-gpd1-fractions | PMID:28928432; Figure 2C, fractionation Results and Methods, oleate-grown cells. | supports | Most Gpd1-GFP was in the supernatant. The version with an added C-terminal PTS1 sedimented mainly with the organelle pellet. Both reporters shifted to the supernatant in cells lacking Pex3. Sedimentation alone cannot identify the soluble pool. |
| redox-gpd1-blot | DOI:10.1038/s41598-017-11942-2; Supplementary Figure 1, p. 3, full blots for Figure 2C. Compare pellet and supernatant within each lane group. | supports | The anti-GFP blot shows a stronger pellet band for the added-PTS1 reporter than for Gpd1-GFP in the gpd1 background. Neither reporter shows comparable pellet enrichment in the gpd1 pex3 comparison. The Fox3 and Pgk1 blots show different fractionation patterns. |
| redox-shuttles | PMID:28928432; Figure 1A–B and Discussion comparing glucose and oleate. | supports | The authors propose two alternative reactions for oxidizing peroxisomal NADH. Mdh3 reduces oxaloacetate and Gpd1 reduces dihydroxyacetone phosphate. The cytosolic enzyme in the glycerol phosphate cycle could be Gpd1 or Gpd2. |
| redox-strain-series | PMID:40524011 https://doi.org/10.1038/s44318-025-00486-1 Appendix, 44318_2025_486_MOESM1_ESM.pdf; Appendix Table S1, page 9. MR6 and W303 strains and reporter constructs. | supports | The wild-type series include matrix and intermembrane space reporters in each of two genetic backgrounds. The reporters distinguish the labeled neighborhoods of endogenous proteins. Tes1 itself did not carry the reporter tag. |
| redox-runs | PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245; txt.zip, txt/summary.txt. Experiment and Raw file for the 24 wild-type runs. | supports | S2 designates the MR6 series and S1 the W303 series. Each has four matrix, four intermembrane space and four control runs. The control files for S2_WT_2 and S2_WT_4 map to MR6_2 and MR6_4. |
| redox-peptides | PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245; txt.zip, txt/peptides.txt. Sequence, uniqueness and positions for protein group 1296. | supports | All 25 peptide IDs from group 1296 map to P41903 only in the deposited search. Each sequence matches the indicated interval of the Tes1 reference protein. |
| redox-lfq | PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245; txt.zip, txt/proteinGroups.txt, line 1298. Compare LFQ intensity, identification type and MS/MS counts by run. | context_only | Matrix LFQ intensities exceed the intermembrane space intensities within each background, in agreement with the direction in Dataset EV1. S2_WT_2 has one peptide identified by MS/MS and S2_WT_4 has a match. Both controls have zero LFQ intensity. The workbook marks both entries NA. |
| redox-methods | PMID:40524011 https://doi.org/10.1038/s44318-025-00486-1; Methods, Analysis of mass spectrometry data. Data availability, Dataset 1. | context_only | The authors describe MaxQuant 2.0.1.0 and matching between runs. They link the measurements to PXD057245. |
| redox-parameters | PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245; txt.zip, txt/parameters.txt, lines 2, 28 and 39. | context_only | The parameter table lists MaxQuant 2.6.4.0 and enables matching between runs and second peptides. The reason for the version difference is unresolved. |
| redox-carrier-design | PMID:37759694 PMC10526880; Methods, yeast strains. Results section 3.4 and Figure 4 legend. | context_only | The 2023 authors used BJ1991 derivatives for labeled octanoate oxidation, BY4741 derivatives for spot growth and BY4742 derivatives for acylcarnitine measurements. They expressed the Debaryomyces hansenii carrier in Saccharomyces cerevisiae. The experiments test an alternative source of peroxisomal NAD⁺. |
| redox-carrier-genotypes | PMID:37759694 PMC10526880, biomolecules-13-01294-s001.zip; biomolecules-2542382-supplementary.pdf, Table S2, pages 7–9. Compare the BJ1991, BY4741 and BY4742 entries. | context_only | Table S2 lists the BJ1991 double deletion with mdh3::LEU2 and gpd1::KanMX. The BY4742 series includes mdh3::KanMX. These comparisons use distinct strains and constructs. |
| redox-carrier-c8 | PMID:37759694 PMC10526880, biomolecules-13-01294-g004.jpg; Figure 4A–C. Compare the S. cerevisiae strains with and without DhPmp47. | context_only | The GFP fusion overlaps the peroxisomal marker. The octanoate bars rise from about 80 to 350 pmol per hour per million cells in mdh3Δ and from about 40 to 300 in the double deletion with DhPmp47. Wild type without the carrier reaches about 320. Panel C separately shows better spot growth on oleate in both mutants. |
| redox-carrier-c18-proxy | PMID:37759694 PMC10526880, biomolecules-13-01294-g004.jpg; Figure 4D–E. Compare the upper two bars and the cytosolic CPT2 control. See the Figure 4 legend for replicate type. | context_only | Panel D diagrams a model. Panel E uses peroxisome-targeted human CPT2. With DhPmp47, the hydroxy-C18:1 carnitine signal in mdh3Δ falls from about 9.6 to 6 pmol per hour per million cells. The plot reports three technical replicates. The 2026 C16 ratio uses a different substrate and denominator. |
| odd-chain-status | hdl:10183/7451 https://www.lume.ufrgs.br/bitstream/handle/10183/7451/000544699.pdf; Chapter III title and introduction, PDF pp. 90–95. | context_only | The dissertation labels Chapter III as a submitted manuscript. The authors used a bacterial polymer synthase targeted to yeast peroxisomes. Hydroxyacyl units recovered from polyhydroxyalkanoate (PHA) report a subset of the intermediates produced during oxidation. |
| odd-chain-strain | hdl:10183/7451 https://www.lume.ufrgs.br/bitstream/handle/10183/7451/000544699.pdf; Chapter III, Methods §2.1, Results §3 and Figure 2 legend, PDF pp. 96, 100 and 108. | context_only | Methods and the Figure 2 legend identify BJ1991 and its dci1 derivative. The Results paragraph calls the wild type BJ1999. The authors report a similar BY4742 comparison without a separate panel. |
| odd-chain-chain | hdl:10183/7451 https://www.lume.ufrgs.br/bitstream/handle/10183/7451/000544699.pdf; Chapter III, Results §3 and Figure 1, PDF pp. 99 and 110. | supports | The proposed pathway from 10Z,13Z-C19:2 involves Eci1 and Sps19 during shortening to 5Z-C11:1. The model then assigns oxidation to Pox1, yielding 2E,5Z-C11:2. These C11 thioesters were not isolated in the reporter comparison. |
| odd-chain-marker | hdl:10183/7451 https://www.lume.ufrgs.br/bitstream/handle/10183/7451/000544699.pdf; Chapter III, Results §3 and Figure 2A and B, PDF pp. 100 and 111. | supports | Wild-type polymer contained a small saturated C11 signal (H11:0). The authors report it below detection after loss of DCI1. Unsaturated H11:1 remained the dominant odd-chain signal. Total PHA increased from 9.55 ± 0.48 to 11.8 ± 0.66 in the plotted dry-weight units. |
| odd-chain-discord | hdl:10183/7451 https://www.lume.ufrgs.br/bitstream/handle/10183/7451/000544699.pdf; Chapter III, Results §3, Figure 2 legend and graph, PDF pp. 100, 108 and 111. | context_only | The text gives H11:1 as 68 and 74 mol% in wild type and dci1. The bars are closer to 45 and 51 on the displayed scale. Both indicate an increase. The basis for the numerical discrepancy is unclear. |
| odd-chain-controls | hdl:10183/7451 https://www.lume.ufrgs.br/bitstream/handle/10183/7451/000544699.pdf; Chapter III, Results §3, PDF p. 100, comparisons without panels. | supports | The authors report no substantial change in polymer amount or composition for cta1 or cit2 mutants. They report no polymer from the C19 substrate for eci1 or sps19 mutants. The latter losses can block metabolism before the C11 branch. |
| odd-chain-yeast | hdl:10183/7451 https://www.lume.ufrgs.br/bitstream/handle/10183/7451/000544699.pdf; Chapter III, Results §3, PDF p. 101, multicopy complementation paragraph. | supports | The authors report that a yeast DCI1 plasmid restored detectable H11:0 in the dci1 mutant on the C19 substrate. This result is described without a figure. It cannot identify the immediate enzyme or quantify restoration. |
| odd-chain-multicopy | hdl:10183/7451 https://www.lume.ufrgs.br/bitstream/handle/10183/7451/000544699.pdf; Chapter III, Figure 3 and Figure 4, legends and Results, PDF pp. 101, 108–109 and 112–113. | context_only | In BY4742, extra copies of DCI1, ECI1 or SPS19 increased the respective RNA signals on oleate. In the separate C19 comparison, the authors found no significant shift in polymer composition after overexpression in wild type. The RNA experiment does not measure catalytic activity. |
| odd-chain-capture | hdl:10183/7451 https://www.lume.ufrgs.br/bitstream/handle/10183/7451/000544699.pdf; Chapter III, Results and Discussion, PDF pp. 99–100 and 102, and Figure 1 on PDF p. 110. | supports | The proposed direct Fox2 hydration product retains the 4E bond. The reporter poorly incorporates 3-hydroxyacyl species with a double bond at carbon 4. A small or missing polymer peak cannot exclude the direct hydration route. |
| odd-chain-reporter | PMID:16040662 https://pmc.ncbi.nlm.nih.gov/articles/PMC1183386/; Yeast methods and Results on complementation of dci1Δ. | context_only | BY4742 and its YOR180C deletion derivative carried a peroxisome-targeted bacterial PHA synthase. The rescue strain expressed the Arabidopsis At5g43280 product. The authors credit earlier unpublished reporter work by Bogdawa and colleagues. |
| odd-chain-model | PMID:16040662 https://pmc.ncbi.nlm.nih.gov/articles/PMC1183386/ https://cdn.ncbi.nlm.nih.gov/pmc/blobs/52fc/1183386/c61101e85569/pp1381947f04.jpg; Figure 4, central C11 interconversions and Figure 4 legend. | supports | The yeast pathway diagram names Eci1 for the reversible shift between 2E,5Z and 3E,5Z C11 thioesters. It assigns the next shift to Dci1. The diagram proposes the enzymes. The chromatograms show downstream monomers. |
| odd-chain-reduction | PMID:16040662 https://pmc.ncbi.nlm.nih.gov/articles/PMC1183386/ https://cdn.ncbi.nlm.nih.gov/pmc/blobs/52fc/1183386/c61101e85569/pp1381947f04.jpg; Figure 4, branches downstream of the 2E,4E C11 diene, and Results on complementation. | supports | The scheme places Sps19 before Eci1 and Fox2 on the route to 3-hydroxyundecanoyl-CoA. Direct hydration of the 2E,4E diene would yield the poorly captured 4E hydroxy intermediate instead. |
| odd-chain-chrom | PMID:16040662 https://pmc.ncbi.nlm.nih.gov/articles/PMC1183386/ https://cdn.ncbi.nlm.nih.gov/pmc/blobs/52fc/1183386/959624596a2d/pp1381947f05.jpg; Figure 5A and B, GC/MS traces at m/z 103 and associated Results. | supports | Both C11 monomers are marked in BY4742 after oxidation of 10Z,13Z-nonadecadienoic acid. Only H11:1 is detectable in the dci1 strain. These peaks report the polymer composition and do not measure conversion of the 3,5 diene directly. |
| odd-chain-plant | PMID:16040662 https://pmc.ncbi.nlm.nih.gov/articles/PMC1183386/; Figure 5C, Figure 3C and Results on biochemical activity and complementation. | supports | The H11:0 peak reappeared with plant AtDCI1 in the yeast mutant. The biochemical diene assay in Figure 3C also concerns the plant enzyme. It cannot establish the activity of purified yeast Dci1. |
| odd-chain-select | PMID:16040662 https://pmc.ncbi.nlm.nih.gov/articles/PMC1183386/; Results, Figure 4 and Figure 5 legend, H11:1 assignment. | supports | The authors identify H11:1 as 3-hydroxy-5-cis-undecenoic acid. In the proposed route Fox2 hydrates 2E,5Z-C11:2 before any 3,5 intermediate is required. H11:1 can therefore persist without the diene rearrangement. |
| odd-chain-double | PMID:18657232 https://doi.org/10.1111/j.1365-313x.2008.03635.x; Experimental procedures, p. 739, Yeast strains and plasmid construction. Figures 8 and 9. | context_only | The authors used an eci1 dci1 double mutant in the BY4742 series with a peroxisomal PHA reporter. The yeast ScECI1 insert came from p423GPD-ScECI1 and was expressed from p413GPD. The plant genes were tested separately. |
| odd-chain-c17 | PMID:18657232 https://doi.org/10.1111/j.1365-313x.2008.03635.x; Figure 8a, p. 735 and associated Results on p. 734. | supports | With 10Z-heptadecenoic acid, the odd-chain monomer total was 12 ± 3 µg per g dry weight for the double mutant with empty vector, 439 ± 10 with yeast ECI1 and 402 ± 78 for wild type. The authors report a significant increase over vector with ECI1. |
| odd-chain-c13 | PMID:18657232 https://doi.org/10.1111/j.1365-313x.2008.03635.x; Figure 7a and Figure 8b and legend, pp. 734–735. | supports | With saturated tridecanoic acid, the double mutant produced substantial polymer even with empty vector. The authors report a significant increase over vector only in the unsaturated C17 comparison. The saturated control demonstrates reporter capacity despite the two deletions. |
| odd-chain-c19 | PMID:18657232 https://doi.org/10.1111/j.1365-313x.2008.03635.x; Figure 9 and associated Results, pp. 735–736. | supports | With 10Z,13Z-nonadecadienoic acid, yeast ECI1 in the double mutant increased H11:1. The authors report no significant H11:0 increase. The small residual signal is distinct from the large wild-type H11:0 peak. |
| odd-chain-early | PMID:18657232 https://doi.org/10.1111/j.1365-313x.2008.03635.x; Figure 7b and c, p. 734, steps before the C11 branch. | supports | The C17 model places Sps19 and then Eci1 at the 2E,4Z C11 intermediate. The C19 model draws an earlier Sps19 and Eci1 sequence at C13. An upstream defect can prevent the formation of either C11 marker from C19. |
| odd-chain-late | PMID:18657232 https://doi.org/10.1111/j.1365-313x.2008.03635.x; Figure 7c, p. 734, left and right branches. | supports | The authors label the first C11 positional shift only as an isomerization. Their proposed left branch runs through the 3E,5Z and 2E,4E dienes, then Sps19, Eci1 and Fox2 to H11:0. Direct hydration of the 2E,5Z precursor yields H11:1 on the right. |
| odd-chain-table | PMID:18657232 https://doi.org/10.1111/j.1365-313x.2008.03635.x; Table 1 and Results on in vitro activity, p. 736. | supports | In bacterial extracts expressing yeast Eci1, the coupled 3E-hexenoyl-CoA assay gave 0.91 ± 0.28 µmol per minute per mg (n = 3). The plant AtDCI1 control was below detection. This assay measures the trans-3 to trans-2 direction with downstream coupling enzymes. |
| odd-chain-construct | PMID:10455114 https://doi.org/10.1074/jbc.274.35.24514; Table I, p. 24515, yAG922 and yAG958, and Experimental Procedures on the same page. | context_only | The positional isomerization assay compared a BJ1991 eci1 deletion carrying vector with material overexpressing Dci1 from pAG774 in the same deletion background. Endogenous Pox1 and added rat di-isomerase supplied the flanking reactions. |
| odd-chain-reverse | PMID:10455114 https://doi.org/10.1074/jbc.274.35.24514; Results, p. 24519, Dci1-enriched extracts, yAG922 and yAG958. | supports | The authors report generation of a C20 3,5 intermediate from a 2,5 precursor in the Dci1-enriched eci1 deletion preparation. They give no trace for this comparison. Activity with trans-3-hexenoyl-CoA in the opposite direction was below detection. |
| odd-chain-distinction | PMID:10455114 https://doi.org/10.1074/jbc.274.35.24514; Figures 5 and 6 and corresponding Results, pp. 24519–24520. | context_only | Figure 5 starts with the 3,5 substrate and uses a dci1 deletion with added DCI1 copies. Figure 6 tests growth on petroselinate. Neither is the eci1 deletion extract comparison for the earlier 2,5 to 3,5 shift. |
| c14-47466 | RHEA:47466 https://www.rhea-db.org/rhea/47466; Rhea 142 RDF, rh:47464 rh:directionalReaction rh:47466. Substrates 47464_R, products 47464_L, rh:contains1 and rh:compound for each participant. | supports | (2E,5Z)-tetradecadienoyl-CoA =&gt; (3E,5Z)-tetradecadienoyl-CoA. The reaction runs from 47464_R to 47464_L with coefficient one for each participant. Rhea places this direction under RHEA:45230. |
| c14-47470 | RHEA:47470 https://www.rhea-db.org/rhea/47470; Rhea 142 RDF, rh:47468 rh:directionalReaction rh:47470. Substrates 47468_R, products 47468_L, rh:contains1 and rh:compound for each participant. | supports | (3E,5Z)-tetradecadienoyl-CoA =&gt; (2E,4E)-tetradecadienoyl-CoA. The reaction runs from 47468_R to 47468_L with coefficient one for each participant. Rhea places this direction under RHEA:45241. |
| c14-47473 | RHEA:47473 https://www.rhea-db.org/rhea/47473; Rhea 142 RDF, rh:47472 rh:directionalReaction rh:47473. Substrates 47472_L, products 47472_R, rh:contains1 and rh:compound for each participant. | supports | (2E,4E)-tetradecadienoyl-CoA + NADPH + H(+) =&gt; (3E)-tetradecenoyl-CoA + NADP(+). The reaction runs from 47472_L to 47472_R with coefficient one for each participant. Rhea places this direction under RHEA:45913. |
| c14-47477 | RHEA:47477 https://www.rhea-db.org/rhea/47477; Rhea 142 RDF, rh:47476 rh:directionalReaction rh:47477. Substrates 47476_L, products 47476_R, rh:contains1 and rh:compound for each participant. | supports | (3E)-tetradecenoyl-CoA =&gt; (2E)-tetradecenoyl-CoA. The reaction runs from 47476_L to 47476_R with coefficient one for each participant. Rhea places this direction under RHEA:45229. |
| c14-55045 | RHEA:55045 https://www.rhea-db.org/rhea/55045; Rhea 142 RDF, rh:55044 rh:directionalReaction rh:55045. Substrates 55044_L, products 55044_R, rh:contains1 and rh:compound for each participant. | supports | (3E,5Z)-tetradecadienoyl-CoA + H2O =&gt; (3E,5Z)-tetradecadienoate + CoA + H(+). The reaction runs from 55044_L to 55044_R with coefficient one for each participant. Rhea places this direction under RHEA:67681. |
| c14-entry | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; SBML compartment p, r_2247, r_2265 and r_2299. Species s_2900, s_2901, s_2913 and s_2930. | supports | The model assigns YGL205W to oxidize the 5Z C14 ester with oxygen and release peroxide. Its 2E,5Z product s_2901 can enter hydration or isomerization. The neutral product has a chemical name and formula but lacks a ChEBI link. |
| c14-shift | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; SBML r_2299, YLR284C, reactant s_2901 and product s_2930 in p. | supports | The model assigns the 2E,5Z to 3E,5Z shift on C14 to Eci1. Its product maps to CHEBI:72001. This direction differs from the 3E to 2E shift assigned to the same gene after reduction. |
| c14-diene | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; SBML r_2302, s_2930, s_2933, geneProductAssociation and PubMed annotation. | supports | The model assigns YOR180C to conversion of the 3E,5Z C14 diene to the 2E,4E diene. The product maps to CHEBI:88084. The reaction cites PMID 12697341, a review. |
| c14-reduce | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; SBML r_2304, YNL202W, substrates s_2933, s_1215 and s_0801, products s_2931 and s_1211. | supports | The model consumes the 2E,4E C14 ester, NADPH and a proton. It assigns Sps19 to production of the 3E monoene and NADP. The acyl species are neutral, and the nicotinamide cofactors carry charges of −4 and −3. |
| c14-return | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; SBML r_2300, r_0125 and r_2250. Species s_2931, s_0801 and s_1519. | supports | The model assigns YLR284C to convert a neutral 3E C14 ester to a 2E ester of charge −4 and four protons. The latter ester also arises from oxidation of a saturated substrate. YKR009C uses this shared product for hydration. |
| c14-coupling | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; SBML listOfReactions, all entries containing s_2930, s_2933 or s_2931, and listOfSpecies boundaryCondition. | supports | Each of these internal species has one producer and one consumer at unit stoichiometry. The four forward reactions r_2299, r_2302, r_2304 and r_2300 therefore carry equal flux at steady state in this model. Their lower bounds allow zero flux. |
| c14-dodeca | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; SBML s_2932 name and ChEBI annotation, r_2301 and r_2303. | context_only | The C12 intermediate between isomerization and reduction carries the name trans-2,trans-4-dodecadienoyl-CoA and the identifier CHEBI:28002. |
| c14-dodecaid | CHEBI:28002 http://purl.obolibrary.org/obo/CHEBI_28002; ChEBI 255, CHEBI:28002 rdfs:label and chemrof:generalized_empirical_formula. | context_only | CHEBI:28002 denotes the 3Z,6Z dodecadienoyl ester. Its formula agrees with s_2932 but both double-bond positions and configurations differ from the model name. |
| c14-stereo | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; SBML r_2265, gene YKR009C and product s_2913, name and ChEBI annotation. | context_only | The model calls the product of C14 diene hydration an R hydroxy ester and links it to CHEBI:88072. |
| c14-stereoid | CHEBI:88072 http://purl.obolibrary.org/obo/CHEBI_88072; ChEBI 255, rdfs:label for CHEBI:88072 and CHEBI:87705 and RO:0018034 from CHEBI:88072. | context_only | The neutral compound CHEBI:88072 and its conjugate base CHEBI:87705 both have 3S,5Z configuration. Normalizing charge cannot change the stereocenter to 3R. |
| c14-acids | CHEBI:71586 http://purl.obolibrary.org/obo/CHEBI_71586; ChEBI 255, RO:0018034 restrictions on CHEBI:72001, CHEBI:88084 and CHEBI:88083. Direct parents of the conjugate bases. | supports | The conjugate bases of the neutral C14 species are CHEBI:71586, CHEBI:87712 and CHEBI:87710 respectively. These belong to the 3E,5Z diene, 2E,4E diene and 3E monoene classes CHEBI:85110, CHEBI:85111 and CHEBI:58521. |
| c14-precursor | CHEBI:71586 http://purl.obolibrary.org/obo/CHEBI_71586; ChEBI 255, CHEBI:87701 and CHEBI:71586 labels, charges, formulas and rdfs:subClassOf. | supports | CHEBI:87701 and CHEBI:71586 are distinct C14 dienes of charge −4. The first belongs to CHEBI:85097 and CHEBI:58856. The second belongs to CHEBI:85110. Both retain the 5Z bond. |
| c14-product | CHEBI:61405 http://purl.obolibrary.org/obo/CHEBI_61405; ChEBI 255, CHEBI:61405, CHEBI:85097 and CHEBI:58856, labels and rdfs:subClassOf. | supports | CHEBI:61405 is the 2E C14 monoene of charge −4. It belongs to CHEBI:85097, a subclass of the trans-2 substrate class CHEBI:58856. |
| c14-routes | PMID:12697341 https://academic.oup.com/femsre/article/27/1/35/500066; Section 4.3, paragraph comparing trans,trans and trans,cis 2,4 intermediates. | context_only | The review describes direct use of the trans,trans diene by Fox2 and a sequence through Sps19 and Eci1 for the trans,cis form. The model assigns reduction to the trans,trans C14 diene as well. |
| c14-enzyme | PMID:12697341 https://academic.oup.com/femsre/article/27/1/35/500066; Section 4.3, discussion of Dci1 and Eci1, overproduction and purification. References 149–150. | context_only | The review reports activity in soluble extracts after overproduction and difficulty obtaining active purified yeast Dci1. It cites the earlier Geisbrecht and Gurvitz studies. The review and the model citation do not supply independent enzyme assays. |
| c14-pte | PMID:19830908 https://pmc.ncbi.nlm.nih.gov/articles/PMC3005976/; PMC3005976, P5, P12, P14–P16, Scheme 1 and Figure 3. | supports | The authors prepared and purified C14 thioesters, measured free thiol at 412 nm with the MBP fusion and proposed release of the acid from compound VI. The separate 300 nm diene rearrangement experiment used C8. It did not follow the fate of the C14 substrate. |
| c14-deletion | PMID:19830908 https://pmc.ncbi.nlm.nih.gov/articles/PMC3005976/; PMC3005976, P16, Table 2, Figures 4 and 5. | supports | The YOR180C deletion extract retained conversion of the 3,5 C8 diene and showed higher activity than the parent. The purified MBP fusion lacked detectable activity. The result does not identify the catalyst for the C14 substrate. |
| c14-reentry | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; SBML r_2250, YKR009C, s_1519, s_0809 and s_0054, species name. | context_only | The C14 monoene enters a hydration reaction in the model. Its product s_0054 is explicitly named as the S hydroxy ester. This product conflicts with the stereochemistry supported by the yeast Fox2 study. |
| c14-release | v9.1.2 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.1.2/model/yeast-GEM.xml; Yeast-GEM v9.1.2, peroxisomal reactions 2247, 2250, 2265, 2293, 2299, 2300–2304 and their species, compared with v9.0.2. | context_only | Both releases agree on the ten reaction balances, bounds and gene rules. They share the C12 name conflict, the 3S identifier on the product of C14 diene hydration and the S label on s_0054. The two versions share model history. |
| c14-scope-35951481 | med-35951481 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A35951481+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Europe PMC MED record 35951481, article title and organism scope of the associated Rhea citation. | context_only | The linked review concerns human peroxisomes. The oxidation and hydration entries 86592 and 86596 are preliminary in Rhea 142. |
| c14-scope-11781327 | med-11781327 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A11781327+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Europe PMC MED record 11781327, article title and organism scope of the associated Rhea citation. | context_only | The isomerase study used rat liver. The 47466 and 47477 equations describe chemical directions without identifying the yeast catalyst. |
| c14-scope-18576672 | med-18576672 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A18576672+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Europe PMC MED record 18576672, article title and organism scope of the associated Rhea citation. | context_only | The study concerns an Escherichia coli thioesterase. The yeast Tes1 proposal uses the separate yeast fusion and deletion study. |
| eci-control-oaf | UniProtKB:P39720 https://rest.uniprot.org/uniprotkb/P39720.json; P39720, genes[0], organism, comments[0–1] and SGD cross-reference 18. | supports | OAF1 at YAL051W encodes the S288C transcription factor P39720. The entry describes its association with Pip2 in transcriptional activation of fatty acid oxidation genes. |
| eci-control-pip | UniProtKB:P52960 https://rest.uniprot.org/uniprotkb/P52960.json; P52960, genes[0], organism, comments[0–1] and SGD cross-reference 20. | supports | The S288C PIP2 gene at YOR363C also has the name OAF2. Its product P52960 associates with Oaf1 in transcriptional activation of fatty acid oxidation genes. |
| eci-control-eci | Entrez:850990 https://www.ncbi.nlm.nih.gov/gene/850990; Gene-track_geneid, BioSource, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db and Gene-commentary_accession with version. | supports | S288C gene 850990 is ECI1 at YLR284C. The record links SGD S000004274 and protein NP_013386.1. The XML omits the optional status field. |
| eci-control-dci | Entrez:854352 https://www.ncbi.nlm.nih.gov/gene/854352; Gene-track_geneid, BioSource, Gene-ref, Gene-ref_db and Gene-commentary_accession with version. | supports | S288C gene 854352 is DCI1 at YOR180C, with the synonym ECI2. The record links SGD S000005706 and protein NP_014823.3. The XML omits the optional status field. |
| eci-control-ueci | UniProtKB:Q05871 https://rest.uniprot.org/uniprotkb/Q05871.json; Q05871, genes[0], organism, sequence and cross-references 4, 28 and 31. | supports | The 280-residue S288C protein Q05871 links ECI1, YLR284C, GeneID 850990, SGD S000004274 and NP_013386.1. |
| eci-control-udci | UniProtKB:Q08558 https://rest.uniprot.org/uniprotkb/Q08558.json; Q08558, genes[0], organism, sequence and cross-references 4, 15 and 18. | supports | The 271-residue S288C protein Q08558 links DCI1, YOR180C, GeneID 854352, SGD S000005706 and NP_014823.3. Its synonyms include ECI2. |
| eci-control-transcripts | PMID:9774671 https://pmc.ncbi.nlm.nih.gov/articles/PMC109241/; Results, subsection (i) YLR284c and YOR180c, immediately after Table 4. | supports | The authors report that induction of both transcripts by oleate requires Oaf1 and Pip2. They state that the data for this comparison are not shown. |
| eci-control-blot | PMID:9813046 https://pubmed.ncbi.nlm.nih.gov/9813046/; Figure 3A, p. 31370, legend and Results on oleate induction. | supports | In BJ1991 the oleate lane shows a strong ECI1 RNA signal. That induction is lost in the pip2 oaf1 double deletion. ACT1 served as a control. The exposure did not resolve the weak signal expected on derepression. |
| eci-control-probe | PMID:9813046 https://pubmed.ncbi.nlm.nih.gov/9813046/; Figure 3B, p. 31370, arrow and lanes 1–9. Results on the other shifted bands. | supports | With the labeled ECI1 response element, the arrowed complex appears in wild-type extracts and is lost with either single deletion. Excess unlabeled ECI1 element competes for this band. Other shifted bands persisted in mutant extracts. |
| eci-control-dbl | PMID:10455114 https://doi.org/10.1074/jbc.274.35.24514; Results on YOR180c transcription, p. 24517, and Figure 2A, p. 24518. | supports | After growth on oleate, the authors found very little DCI1 transcript in the pip2 oaf1 double deletion compared with BJ1991. The blot also shows ECI1, SPS19, POX1 and ACT1. The comparison does not quantify each factor separately. |
| eci-control-competition | PMID:10455114 https://doi.org/10.1074/jbc.274.35.24514; Figure 2B, p. 24518, labeled probe and rightmost competitor lane. | supports | The labeled probe was the ECI1 element. A 25-fold excess of the unlabeled DCI1 element competed for the Oaf1- and Pip2-dependent complex. The mutant CTA1 competitor retained the arrowed band. This assay does not measure occupancy of the DCI1 promoter in cells. |
| eci-control-site | PMID:11399063 https://pubmed.ncbi.nlm.nih.gov/11399063/; Author abstract, first two sentences on yeast enzyme geometry and mutagenesis. | supports | The authors propose that Glu158 transfers a proton between C2 and C4 during the shift from a 3-enoyl to a 2-enoyl thioester. Mutagenesis supports the requirement for Glu158. The abstract does not identify a diene substrate for this result. |
| eci-control-mutation | UniProtKB:Q05871 https://rest.uniprot.org/uniprotkb/Q05871.json; Q05871, sequence residue 158 and features[5], Mutagenesis, PubMed 11399063. | supports | The reference has Glu at position 158. The curated entry identifies the alanine substitution and reports loss of activity, citing the structural study. This annotation and its cited experiment are one line of evidence. |
| eci-control-identity | DOI:10.2210/pdb4zdb/pdb https://www.rcsb.org/structure/4ZDB; _struct.title, _entity_src_gen, _entity_poly, _struct_ref_seq, _struct_ref_seq_dif and _atom_site, chains A–C. | supports | The title uses ScECI2, but the source gene is ECI1 at YLR284C. Each chain maps residues 21–300 to Q05871 positions 1–280. The sequence after the extension differs only by M25I. Each chain models Glu158. The gene and sequence distinguish this protein from YOR180C. |
| eci-control-analogue | DOI:10.2210/pdb4zdb/pdb https://www.rcsb.org/structure/4ZDB; _citation.pdbx_database_id_PubMed, _refine.ls_d_res_high, _chem_comp and _atom_site for CAA. | context_only | The 2.14 Å structure cites PMID 26527136. The ligand is acetoacetyl-CoA, with modeled occupancy 0.80 at A305, B303 and C303. These coordinates do not show turnover of an enoyl or dienoyl substrate. |
| eci-control-direction | PMID:26527136 https://pubmed.ncbi.nlm.nih.gov/26527136/; Author abstract, opening reaction, substrate analogues and Glu158. | supports | The authors describe the 3Z or 3E to 2E shift and study binding of analogues to the yeast protein they call ScECI2. They distinguish the well-defined nucleotide portion from the less well defined pantetheine and identify Glu158 as the catalytic base. |
| eci-control-specificity | PMID:9813046 https://pubmed.ncbi.nlm.nih.gov/9813046/; Results beside Figure 6, p. 31371, final sentence before the localization section. | context_only | The authors explicitly name trans-3,5-hexadienoyl-CoA in the negative diene assay with purified Eci1. This six-carbon substrate differs from the 20-carbon material used in the separate yeast extract experiments. |
| eci-control-assay | ISBN:9514266579 https://oulurepo.oulu.fi/server/api/core/bitstreams/dc5e7db0-426f-480d-96dc-07c626349449/content; Mursula, University of Oulu (2002), section 4.9, p. 45 and section 5.1, pp. 51–52, study I. | context_only | The methods name an arachidonoyl-derived C20 substrate for the diene test. The results describe a negative test without restating the chain length. The same section reports the C6 monoene kinetics from the 1998 paper. The C20 description cannot be counted as an independent negative assay. |
| eci-control-mutants | ISBN:9514266579 https://oulurepo.oulu.fi/server/api/core/bitstreams/dc5e7db0-426f-480d-96dc-07c626349449/content; Mursula, section 5.1, p. 52, comparison of the two alanine substitutions. | context_only | The thesis reports loss of enoyl isomerase activity with E158A. It identifies the comparison with Y148A as unpublished. The cited yeast study and this account overlap. The comparison does not resolve the diene catalyst. |
| eci-control-range | ISBN:9514266579 https://oulurepo.oulu.fi/server/api/core/bitstreams/dc5e7db0-426f-480d-96dc-07c626349449/content; Mursula, discussion, p. 59, substrate comparison and Table 2 on p. 60. | context_only | The C6 trans and C8 cis results came from separate studies. The author states that neither group determined a chain-length series. Those rates cannot establish relative preference for a C14 or C20 substrate. |
| eci-control-assembly | PMID:14741345 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A14741345+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Author abstract, crystal forms and intertrimer contacts. | context_only | The authors report a tight hexamer at 2.1 Å and compare the two trimeric disks in different structures. They propose a role for variable packing in substrate specificity. Packing does not identify an enzyme for the yeast diene conversion. |
| eci-control-occupancy | PMID:18285336 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A18285336+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Author abstract, binding under different carbon conditions. | context_only | The study found binding even at some genes without detectable regulation. A binding signal alone would be weak evidence of transcriptional activation. The ECI1 and DCI1 assignments also rely on transcript comparisons. |
| eci-control-exception | PMID:18671944 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A18671944+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Author abstract, nine genes and coimmunoprecipitation. | context_only | The authors report some oleate responses without Pip2 and possible Oaf1 homodimers. The abstract does not identify ECI1 or DCI1 among the exceptions. No universal requirement for this pair follows from the response element alone. |
| rumenic-earlier | PMID:11566445 https://pubmed.ncbi.nlm.nih.gov/11566445/; Gurvitz et al. (2001), indexed abstract, resultList.result[0].abstractText, comparison of the two isomers. | context_only | The abstract reports efficient utilization of the 10E,12Z isomer and poor utilization of 9Z,11E rumenic acid. The authors propose difficulty processing a 3Z,5E intermediate. Their abstract gives no direct measurement of that thioester or its turnover by an isolated enzyme. |
| rumenic-plate | PMID:16040271 https://doi.org/10.1016/j.bbalip.2005.06.003; Bogdawa et al., pp. 206 and 208, clearing assay and Figure 3, and p. 210, Discussion. | context_only | On rumenic acid plates, dense BJ1991 cells produced clearing while individual colonies did not. The authors found no difference in clearing between cells with and without the polymer reporter. Uptake, storage and growth can affect this endpoint. |
| rumenic-reporter-design | PMID:16040271 https://doi.org/10.1016/j.bbalip.2005.06.003; Bogdawa et al., pp. 205–206, sections 2.1 and 2.2, reporter and monomer analysis. | supports | A bacterial PhaC1 synthase with a C-terminal peroxisomal targeting signal trapped hydroxyacyl intermediates in BJ1991 derivatives. The authors washed away free lipids and acyl-CoAs, then analyzed methyl esters from the polymer by GC/MS. H12:1 denotes a 12-carbon hydroxyacid with one double bond. |
| rumenic-vectors | PMID:16040271 https://doi.org/10.1016/j.bbalip.2005.06.003; Bogdawa et al., pp. 205–206, section 2.1, BJ1991 mutants and plasmid assignments. | context_only | The eci1 and dci1 single mutants and both double mutants lacking SPS19 received pYE352-PHA. The eci1 dci1 double mutant received pYIplac111-PHA. The difference in reporter vector limits attribution of the double mutant phenotype solely to loss of the second enzyme. |
| rumenic-controls | PMID:16040271 https://doi.org/10.1016/j.bbalip.2005.06.003; Bogdawa et al., p. 207, section 3.1 and Figure 2, and p. 210, Discussion. | supports | Wild-type cells yielded H12:1 with either conjugated C18 isomer. The oleate comparison had no detectable H12:1. The proposed routes produce different unsaturated C12 intermediates from the two isomers. H12:1 alone therefore cannot assign the double bond position. |
| rumenic-totals | PMID:16040271 https://doi.org/10.1016/j.bbalip.2005.06.003; Bogdawa et al., pp. 208–209, section 3.2 and Figure 5, polymer amounts below the bars. | supports | With rumenic acid, wild type yielded 16.1 ± 2.4 units of polymer per dry cell mass, compared with 8.2 ± 1.1 for dci1Δ, 2.0 ± 0.7 for eci1Δ and 1.1 ± 0.2 for eci1Δ dci1Δ. Values are means with standard deviations in units of 10⁻⁴ by weight. These totals are distinct from the monomer percentages. |
| rumenic-marker | PMID:16040271 https://doi.org/10.1016/j.bbalip.2005.06.003; Bogdawa et al., Figure 5 and section 3.2, p. 209, and Discussion, pp. 210–211. | supports | H12:1 persisted in dci1Δ and at a lower fraction in eci1Δ. It was undetectable in eci1Δ dci1Δ even though some polymer remained. Endogenous fatty acids can contribute to this residual polymer. The comparison supports a role for Eci1 without identifying the catalyst of a 3,5 to 2,4 rearrangement. |
| rumenic-mismatch | PMID:16040271 https://doi.org/10.1016/j.bbalip.2005.06.003; Bogdawa et al., p. 209, Figure 5 lower panel and section 3.2, eci1Δ sps19Δ. | context_only | The Results report H12:1 at 5.0 mol% in eci1Δ sps19Δ. The bar labeled H12:1 lies closer to 9 mol%, while the H12:0 bar is near 5 mol%. Both presentations support detection of H12:1 in this mutant. The exact fraction remains uncertain. |
| rumenic-sizes | PMID:16040271 https://doi.org/10.1016/j.bbalip.2005.06.003; Bogdawa et al., pp. 208–209, Figure 5 and section 3.2, mutants retaining ECI1. | supports | The dci1Δ, sps19Δ and dci1Δ sps19Δ strains had a larger H12:1 mole fraction and a smaller H12:0 fraction than wild type. Each produced less total polymer. A larger mole fraction alone cannot establish increased flux through the isomerase branch. |
| rumenic-cis | PMID:16040271 https://doi.org/10.1016/j.bbalip.2005.06.003; Bogdawa et al., p. 206, Figure 1, pathway 1 through the C14 intermediate, and pp. 210–211, Discussion. | supports | The proposed route shortens the 9Z,11E C18 chain through a 5Z,7E C14 intermediate. After oxidation, hydration and hydroxyacyl oxidation, thiolysis would yield a 3Z,5E C12 thioester. This has the opposite geometry at both sites from the 3E,5Z substrate specified by RHEA:45241. |
| rumenic-hydrate | PMID:16040271 https://doi.org/10.1016/j.bbalip.2005.06.003; Bogdawa et al., pp. 206–207, Figure 1, pathway 1 and section 3.1. | supports | The scheme places Eci1 before Fox2. Isomerization shifts 3Z to 2E in a C12 thioester and leaves 5E intact. Hydration would give a 3-hydroxy intermediate retaining 5E. The authors used its expected recovery as H12:1 to test this branch indirectly. |
| rumenic-blind | PMID:16040271 https://doi.org/10.1016/j.bbalip.2005.06.003; Bogdawa et al., pp. 206–207, Figure 1, pathways 1–3, and section 3.1. | context_only | Direct hydration of the alternative 2E,4E C12 diene would yield a 3-hydroxy product retaining 4E. The authors report poor capture of such substrates by the polymer synthase. The saturated C12 monomer can also come from endogenous fatty acids. Neither marker measures the split between hydration and reduction. |
| rumenic-trans | PMID:16040271 https://doi.org/10.1016/j.bbalip.2005.06.003; Bogdawa et al., p. 206, Figure 1 and legend, pathway 1, 3h,5t-C12 through 3t-C10. | supports | In the proposed branch, Fox2 oxidizes the C12 hydroxy intermediate retaining 5E. Fox3 then removes two carbons, leaving the double bond at 3E in decenoyl-CoA. The polymer reporter intercepts the hydroxy precursor before those steps. It does not directly detect the shortened thioester. |
| rumenic-return | PMID:16040271 https://doi.org/10.1016/j.bbalip.2005.06.003; Bogdawa et al., p. 206, Figure 1, C10 products of pathways 1–3, and p. 211, Discussion. | supports | The scheme returns the 3E C10 product to Eci1 for isomerization to 2E before Fox2 hydration. Several branches converge on the saturated C10 hydroxy intermediate. Recovery of H10:0 cannot identify how the C10 chain reached the hydration step. |
| rumenic-class | CHEBI:58521 https://www.ebi.ac.uk/chebi/searchId.do?chebiId=CHEBI:58521; ChEBI 255, selected_rows for CHEBI:58521 and CHEBI:58342, rdfs:label and rdfs:subClassOf. | supports | ChEBI places trans-3-enoyl-CoA(4-) under acyl-CoA(4-). The trans-3 class is a possible subset of the products of thiolysis. An acyl-CoA product by itself specifies neither chain length nor unsaturation. |
| rumenic-decenoyl | BRENDA:746625 https://www.brenda-enzymes.org/literature.php?e=5.3.3.8&amp;r=746625; BRENDA 2026.1, EC 5.3.3.8, reference 746625 for PMID 26527136, Substrates and Products and Specific Activity, S. cerevisiae rows. | context_only | BRENDA assigns conversion of trans-3-decenoyl-CoA to trans-2-decenoyl-CoA to the yeast enzyme in Onwukwe et al. It lists activity for the reference preparation and separately for F268A, R100A and N101A. This supports acceptance of the proposed C10 substrate at the enzyme level. It does not identify the source of that substrate in yeast. |
| rumenic-kinetic-units | BRENDA:746625 https://www.brenda-enzymes.org/literature.php?e=5.3.3.8&amp;r=746625; BRENDA 2026.1, EC 5.3.3.8, reference 746625, wild type trans-3-decenoyl-CoA rows under KM Value, Turnover Number and kcat/KM. | context_only | Dividing the displayed turnover number by the displayed Michaelis constant gives 88 per millimolar per second. The efficiency table gives 90,000 in the same displayed units. The discrepancy is about a factor of a thousand. A quantitative comparison would require the original table. |
| trans3-substrates | DOI:10.1107/S139900471501559X https://www.brenda-enzymes.org/literature.php?e=5.3.3.8&amp;r=746625; BRENDA 2026.1, EC 5.3.3.8, literature 746625, Substrates and Products, both S. cerevisiae rows. | supports | BRENDA lists trans-3-decenoyl-CoA with trans-2-decenoyl-CoA and trans-3-hexenoyl-CoA with trans-2-hexenoyl-CoA. The two pairs preserve chain length. The table does not identify the source of either substrate in a cell. |
| trans3-control | DOI:10.1107/S139900471501559X https://www.brenda-enzymes.org/literature.php?e=5.3.3.8&amp;r=746625; BRENDA literature 746625, Cloned, Purification and Specific Activity, S. cerevisiae rows labeled wild type. | supports | The database describes bacterial expression and chromatography. It lists activity with the trans-3 C6 and C10 substrates for the preparation labeled wild type. That label does not specify the residue at position 25 or establish the exact sequence used in the assay. |
| trans3-variants | DOI:10.1107/S139900471501559X https://www.brenda-enzymes.org/literature.php?e=5.3.3.8&amp;r=746625; BRENDA literature 746625, Protein Variants and Specific Activity rows for F268A, N101A, R100A, N101S and DELTAH10. | supports | BRENDA reports lower activity for F268A, N101A and R100A than for the reference preparation on each of the two trans-3 substrates. The variant table lists N101S and the helix-10 deletion as inactive. It does not specify a substrate or detection limit for those two entries. |
| trans3-ala | DOI:10.2210/pdb4zde/pdb https://files.rcsb.org/download/4ZDE.cif.gz; 4ZDE, entity_src_gen, entity_poly, struct_ref_seq, struct_ref_seq_dif and atom_site for author residue 268 in A, B and C. | supports | The source gene is ECI1, YLR284C. After a 20-residue extension, the deposited sequence differs from Q05871 at M25I and F268A. All three chains model Ala268. The deposit cites PMID 26527136. It describes a structural preparation and does not establish the full sequence used for kinetics. |
| trans3-tail | DOI:10.2210/pdb4zdf/pdb https://files.rcsb.org/download/4ZDF.cif.gz; 4ZDF, struct.title, entity_poly, struct_ref_seq, struct_ref_seq_dif and atom_site, author chains A and B. | supports | The helix-10 deletion construct retains residues 1–268 of Eci1 with M25I after a 20-residue extension. The sequence ends at Phe268 and omits 269–280. Both chains have coordinates only through residue 267. The absence of coordinates for residue 268 does not mean the construct lacks it. |
| trans3-hole | PMID:26527136 https://pubmed.ncbi.nlm.nih.gov/26527136/; Onwukwe et al., indexed author abstract, catalytic base and oxyanion hole. | supports | The authors identify Glu158 as the catalytic base in yeast ScECI2. They describe its contact with Asn101 and an additional interaction involving Arg100 in the apo structure. The backbone NH groups of Ala70 and Leu126 form the oxyanion hole. |
| trans3-oxy | DOI:10.2210/pdb4zdc/pdb https://www.rcsb.org/structure/4ZDC; 4ZDC, chem_comp_bond and atom_site. Same-chain distances from CO8 thioester O1′ to the backbone N atoms of Ala70 and Leu126, in that order. | supports | Distances calculated from the deposited coordinates are 2.60 and 3.19 Å at A304 and 2.82 and 3.14 Å at C305. The acyl oxygen has occupancy 0.60 at each site. The B304 model lacks the thioester group. These are heavy-atom distances for a saturated analogue. |
| trans3-base | DOI:10.2210/pdb4zdc/pdb https://www.rcsb.org/structure/4ZDC; 4ZDC, atom_site, author chains A and C. Minimum distance from each octanoyl carbon C2′ and C4′ to Glu158 OE1 or OE2 in the same chain. | supports | For C2 and C4 respectively, the nearest modeled Glu158 carboxyl oxygen is 2.98 and 3.33 Å away in A and 3.51 and 2.90 Å away in C. Octanoyl-CoA has no double bond. These coordinates place the side chain near both positions without showing proton transfer. |
| trans3-contrast | DOI:10.2210/pdb4zdb/pdb https://www.rcsb.org/structure/4ZDB; 4ZDB, chem_comp_bond and atom_site. Acetoacetyl-CoA S1P–C1 and C1=O1, author sites A305, B303 and C303. | supports | The six distances calculated from acetoacetyl-CoA O1 to the backbone N atoms of Ala70 and Leu126 in the corresponding author chain range from 11.58 to 12.58 Å. The thioester oxygen has occupancy 0.80. These ligand positions do not show the close contacts seen with octanoyl-CoA. |
| trans3-shuttle | PMID:11399063 https://pubmed.ncbi.nlm.nih.gov/11399063/; Mursula et al., indexed author abstract, first two sentences on the yeast structure and mutagenesis. | supports | The authors propose that a single glutamate, Glu158, takes a proton from substrate C2 and supplies a proton to C4. Their mutagenesis supports a requirement for this residue. The abstract describes a 3-enoyl substrate without assigning this mechanism to a particular chain length. |
| trans3-cis | M-CSA:499 https://www.ebi.ac.uk/thornton-srv/m-csa/entry/499/; Entry 499, reactants, products, proposed mechanism and catalytic residues for Q05871. | context_only | The scheme shows the cis C12 monoene CHEBI:58543 and the trans-2 product CHEBI:57330. It illustrates an enolate and Glu158 acid and base roles. Its substrate differs from the trans-3 C10 monoene and the 3Z,5E C12 diene. |
| trans3-anchor | DOI:10.2210/pdb1pjh/pdb https://files.rcsb.org/download/1PJH.cif.gz; 1PJH, entity_poly, struct_ref_seq, struct_ref_seq_dif and atom_site, chains A to C. | context_only | The structure linked by M-CSA maps to Q05871 positions 1–280 with Ile25 in place of Met25. Glycerol and sulfate appear in the model. There is no acyl-CoA substrate in the coordinates. |
| trans3-sulfate | DOI:10.2210/pdb4zdd/pdb https://files.rcsb.org/download/4ZDD.cif.gz; 4ZDD, entity_src_gen, entity_poly, struct_ref_seq, struct_ref_seq_dif and atom_site. | context_only | The source taxon is 559292. The deposited chain includes a 20-residue extension and Ile25 in the segment corresponding to Eci1 residues 1–280. The structure contains sulfate and lacks an acyl-CoA ligand. It cannot establish the sequence of the kinetic preparation. |
| c8-assay-46045 | RHEA:46045 https://www.rhea-db.org/rhea/46045; Rhea 142 RDF, rh:46044 rh:directionalReaction rh:46045, rh:equation, rh:substrates, rh:products and rh:contains1. | supports | (3Z)-octenoyl-CoA =&gt; (2E)-octenoyl-CoA. Side 46044_L supplies CHEBI:85640 and side 46044_R contains CHEBI:62242. Each coefficient is one. |
| c8-assay-49853 | RHEA:49853 https://www.rhea-db.org/rhea/49853; Rhea 142 RDF, rh:49852 rh:directionalReaction rh:49853, rh:equation, rh:substrates, rh:products and rh:contains1. | supports | (3E)-octenoyl-CoA =&gt; (2E)-octenoyl-CoA. Side 49852_L supplies CHEBI:131962 and side 49852_R contains CHEBI:62242. Each coefficient is one. |
| c8-assay-45245 | RHEA:45245 https://www.rhea-db.org/rhea/45245; Rhea 142 RDF, rh:45244 rh:directionalReaction rh:45245, rh:equation, rh:substrates, rh:products and rh:contains1. | supports | (3E,5Z)-octadienoyl-CoA =&gt; (2E,4E)-octadienoyl-CoA. Side 45244_L supplies CHEBI:85108 and side 45244_R contains CHEBI:62243. Each coefficient is one. |
| c8-assay-orient | RHEA:46045 https://www.rhea-db.org/rhea/46045; Rhea 142 RDF, rdfs:subClassOf and rh:equation at 46045 and 46046. Compare rh:substrates and rh:products at 45901 and 45902. | supports | The explicit 46045 equation converts 3Z to 2E but lists 45902 as a parent. The latter consumes the 2E form. Conversely, 46046 lists 45901 as a parent. The equation and side assignments of 46045 agree with the direction of 45901. |
| c8-assay-term-85640 | CHEBI:85640 http://purl.obolibrary.org/obo/CHEBI_85640; ChEBI 255, CHEBI:85640, rdfs:label, chemrof:inchi_key_string and rdfs:subClassOf. Compare the C8 records in the same extract. | supports | cis-3-octenoyl-CoA(4-) has direct parent CHEBI:85489. The 3Z thioester belongs to the cis-3 substrate class. |
| c8-assay-term-131962 | CHEBI:131962 http://purl.obolibrary.org/obo/CHEBI_131962; ChEBI 255, CHEBI:131962, rdfs:label, chemrof:inchi_key_string and rdfs:subClassOf. Compare the C8 records in the same extract. | supports | (3E)-octenoyl-CoA(4-) has direct parent CHEBI:58521. The 3E thioester belongs to the trans-3 substrate class. Its InChIKey differs from that of the 3Z isomer. |
| c8-assay-term-62242 | CHEBI:62242 http://purl.obolibrary.org/obo/CHEBI_62242; ChEBI 255, CHEBI:62242, rdfs:label, chemrof:inchi_key_string and rdfs:subClassOf. Compare the C8 records in the same extract. | supports | trans-oct-2-enoyl-CoA(4-) has direct parents CHEBI:85097 and CHEBI:58856. The product common to both monoene equations belongs to both the 4-saturated trans-2 and the broader 2,3-trans classes. |
| c8-assay-term-85108 | CHEBI:85108 http://purl.obolibrary.org/obo/CHEBI_85108; ChEBI 255, CHEBI:85108, rdfs:label, chemrof:inchi_key_string and rdfs:subClassOf. Compare the C8 records in the same extract. | supports | trans-3-cis-5-octadienoyl-CoA(4-) has direct parent CHEBI:85110. The specified C8 diene has trans geometry at C3 and cis geometry at C5. |
| c8-assay-term-62243 | CHEBI:62243 http://purl.obolibrary.org/obo/CHEBI_62243; ChEBI 255, CHEBI:62243, rdfs:label, chemrof:inchi_key_string and rdfs:subClassOf. Compare the C8 records in the same extract. | supports | trans,trans-octa-2,4-dienoyl-CoA(4-) has direct parent CHEBI:85111. This C8 product belongs to the 6-saturated trans,trans class. Its two double bonds distinguish it from the 2E monoene. |
| c8-assay-cis-assay | PMID:9837886 https://pubmed.ncbi.nlm.nih.gov/9837886/; Enzyme Assays, p. 33187. Purified protein results, p. 33189, and Table I, p. 33190. | supports | The purified fusion assay used cis-3-octenoyl-CoA. The activity definition specifies trans-2-octenoyl-CoA formation. The reported values were 16 units per mg of Ylr284C for the fusion and zero for MBP alone. The gradient assay used a different chain length. |
| c8-assay-cis-prep | PMID:9837886 https://pubmed.ncbi.nlm.nih.gov/9837886/; Plasmids and Strains, pp. 33184–33185. Purification and antibody preparation, pp. 33186–33187. Table I. | supports | The isomerase comparison used full-length FY86 Ylr284C fused to MBP and expressed in E. coli DH10B. The construct lacking the terminal HRL was used to generate antibodies. |
| c8-assay-trans-prep | PMID:19830908 https://pmc.ncbi.nlm.nih.gov/articles/PMC3005976/; PMC3005976, P10–P11, ECI1 construct and purification. | supports | The complete ECI1 coding sequence from yeast genomic DNA was expressed in E. coli as an MBP fusion. The authors used amylose affinity chromatography for MBP-Eci1, MBP-Yor180c and MBP-Ehd3. They do not specify the ECI1 allele in this experiment. |
| c8-assay-trans-assay | PMID:19830908 https://pmc.ncbi.nlm.nih.gov/articles/PMC3005976/; PMC3005976, P12, enzyme assays. P17, purified Eci1 and Ehd3 results. | supports | The coupled isomerase assay used trans-3-octenoyl-CoA and measured NADH formation at 340 nm. The authors report 21.5 units per mg of protein for MBP-Eci1. The readout does not directly identify the product by chromatography. |
| c8-assay-controls | PMID:19830908 https://pmc.ncbi.nlm.nih.gov/articles/PMC3005976/; PMC3005976, P12 and P17. Compare the separate MBP-Yor180c result in Table 2. | supports | MBP-Eci1 showed monoene isomerase activity but no detectable hydratase or diene isomerase activity. MBP-Ehd3 lacked all three activities. These observations concern the tested fusions. |
| c8-assay-diene-input | PMID:19830908 https://pmc.ncbi.nlm.nih.gov/articles/PMC3005976/; PMC3005976, P5, substrate preparation. Table 2 footnote and Figure 5 legend, substrate I. | supports | The authors describe formation of the C8 diene from a 5-enoyl precursor and HPLC purification. They name substrate I as 3,5-cis-octadienoyl-CoA. The name leaves the geometry at C3 unspecified. |
| c8-assay-diene-table | PMID:19830908 https://pmc.ncbi.nlm.nih.gov/articles/PMC3005976/; PMC3005976, Tables 1 and 2, W3031A, YOR180c deletion and purified fusion. Table 2 detection limit. | supports | The wild-type and dci1::HIS3 soluble extracts gave 9.2 ± 0.2 and 39.1 ± 0.2 milliunits per mg of protein, respectively. The zero entry for purified MBP-Yor180c has a stated detection limit of 0.46 milliunits per mg. |
| c8-assay-diene-spectrum | PMID:19830908 https://pmc.ncbi.nlm.nih.gov/articles/PMC3005976/; PMC3005976, P12 and P16, Figure 4A–C and legend. | supports | The 300 nm signal increased in both yeast extracts. The comparison used purified rat enzyme in panel A and 27 µg of soluble yeast extract in panels B and C. This assay follows the appearance of the conjugated product. |
| c8-assay-diene-hplc | PMID:19830908 https://pmc.ncbi.nlm.nih.gov/articles/PMC3005976/; PMC3005976, P16, Figure 5A–C, and P27, peak assignments. | supports | Peak II corresponds to the trans-2,trans-4 C8 standard. Both soluble extracts yielded this peak. The authors report more product with the deletion extract when the incubation time and amount of extract were matched. |
| c8-assay-spectrum | PMID:19830908 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/75c8/3005976/f75bb9e67c69/nihms229628f4.jpg; PMC3005976, Figure 4A–C, nihms229628f4.jpg. Compare paragraph P26. | context_only | Panel A uses a purified rat preparation. The yeast panels B and C show a lower band near 238 nm and increased absorbance around 300 nm with time. The numbering in the caption is ambiguous. The traces support the direction of spectral change without supplying an independent rate. |
| c8-assay-hplc | PMID:19830908 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/75c8/3005976/bc5e8013e3d9/nihms229628f5.jpg; PMC3005976, Figure 5A–C, nihms229628f5.jpg. Compare paragraph P27. | context_only | The later peak II matches the position of the product standard in A. In both B and C it follows peak I. Peak II is taller relative to I in C than in B. The panels do not give a calibration for product amount or an independent determination of C3 geometry. |
| c8-assay-c8-med-9506993 | PMID:9506993 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A9506993+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Indexed title and abstract, mitochondrial substrate and pathway comparison. See also PMC3005976, P5, reference 8. | context_only | The title specifies a 2E,5Z C8 precursor. The abstract distinguishes alternative routes through the 2,5 and 3,5 intermediates. It cannot establish the C3 configuration of the actual yeast assay reagent. |
| c8-assay-c8-med-14707139 | PMID:14707139 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A14707139+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Indexed title and abstract, first two sentences. See also PMC3005976, P5, reference 6. | context_only | This comparison starts with a 2E,5Z C14 substrate and a bacterial oxidation complex. The chain length and preparation differ from the C8 conversion in the yeast extracts. |
| c8-assay-c8-med-11278886 | PMID:11278886 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A11278886+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Indexed abstract, source tissues. Rhea release 142, rh:45245 citation. | context_only | The mechanistic study cited by the C8 diene equation used rat proteins from mitochondria and peroxisomes. It gives no identification of the yeast enzyme. |
| c8-assay-c8-med-11781327 | PMID:11781327 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A11781327+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Indexed title and abstract. Rhea 142, rh:46045, rh:49853 and rh:49934 citation lists. | context_only | This reference concerns rat liver isomerases. Its description of both monoene shifts and a 2,5 to 3,5 diene reaction cannot assign all three activities to the same yeast protein. |
| c8-assay-c8-med-8300563 | PMID:8300563 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A8300563+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Indexed title and first abstract sentence. See PMC3005976, P12, reference 4. | context_only | The method reference describes purification of an activity from rat liver mitochondria. The rat enzyme provides an assay comparison and does not identify the enzyme in either yeast extract. |
| c8-assay-c8-med-7024730 | PMID:7024730 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A7024730+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Indexed title, compared with PMC3005976, P12, reference 17. | context_only | The cited method concerns a bacterial fatty acid oxidation complex. The yeast article supplies the specific Eci1 fusion result. The method citation cannot identify a yeast coupling partner. |
| ant1-identity | UniProtKB:Q06497 https://rest.uniprot.org/uniprotkb/Q06497.json; UniProtKB 2026_04, Q06497, genes[0], organism, sequence and cross-references 3, 17 and 20, counting from zero. | supports | The 328-residue S288C protein encoded by ANT1 at YPR128C has the identifiers SGD:S000006332, GeneID 856246 and RefSeq NP_015453.1. These link the older open reading frame name to Ant1. |
| ant1-record | UniProtKB:Q06497 https://rest.uniprot.org/uniprotkb/Q06497.json; Q06497, FUNCTION and GO cross-references 33 and 34. Compare the PubMed evidence lists. | supports | The entry assigns Ant1 to the peroxisomal membrane and GO:0000295 on the evidence of PMID:11566870. Its functional summary describes ATP exchange for ADP or AMP with outward proton transport. These annotations reuse the cited studies. |
| ant1-activity | GO:0000295 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0000295; QuickGO GO:0000295, results[0], aspect, isObsolete and definition with PMID:11566870. | supports | The active molecular function covers transfer of ATP, ADP and AMP across a membrane. It does not require all three nucleotides in one turnover or prescribe the orientation of transport. |
| ant1-membrane | PMID:11566870 https://www.embopress.org/doi/pdf/10.1093/emboj/20.18.5049; Figures 2A–C and 3A–B, pp. 5050–5051. Sucrose gradient, salt extraction and protease protection of the oleate-induced organelle fraction. | supports | Ant1 followed the peroxisomal fraction in UTL-7A. It resisted salt extraction and was partly released by carbonate. Proteinase K degraded Ant1 without detergent while the matrix enzyme Fox3 remained protected. This distinguishes membrane association from residence in the matrix. |
| ant1-targeting | PMID:11566870 https://www.embopress.org/doi/pdf/10.1093/emboj/20.18.5049; Figure 4A–B, pp. 5051–5052, fluorescence and total extracts. Compare Aac2 and Pgk1 controls. | supports | In oleate-induced UTL-7A derivatives the Ant1 fusion was punctate in wild type and pex13Δ. In pex3Δ and pex19Δ the signal was diffuse and little fusion protein remained on the blot. The authors caution that degradation products could contribute to diffuse fluorescence. |
| ant1-growth | PMID:11566870 https://www.embopress.org/doi/pdf/10.1093/emboj/20.18.5049; Figure 5B–D and accompanying Results, pp. 5052–5053. FY1679 background and laurate complementation. | supports | The ant1 deletion impaired growth on laurate while growth on oleate and ethanol persisted. Plasmid ANT1 restored laurate utilization. On oleate the pat1 ant1 and pat1 faa2 double deletions both lost the clearing seen with the single pat1 deletion. |
| ant1-protein | PMID:11566870 https://www.embopress.org/doi/pdf/10.1093/emboj/20.18.5049; Figure 6A–B, lane 4, and Results on pp. 5053–5054. Table II and Methods on purification of Ant1p-His6. | supports | The authors isolated His6-tagged Ant1 from yeast YPH499 carrying pHPR178. Mass spectrometry identified the purified protein. Ant1 antibody recognized the affinity eluate and Aac2 antibody did not. The transport assay used reconstituted protein. |
| ant1-exchange | PMID:11566870 https://www.embopress.org/doi/pdf/10.1093/emboj/20.18.5049; Figure 7A–B, pp. 5053–5054. Uptake of labeled ATP in proteoliposomes with separate internal substrates. | supports | Reconstituted Ant1 took up labeled ATP efficiently with ATP, ADP or AMP inside. Internal GTP and adenosine supported little uptake. The comparison measured entry of ATP with a defined preload. It did not follow the exit of labeled AMP or ADP. |
| ant1-specificity | PMID:11566870 https://www.embopress.org/doi/pdf/10.1093/emboj/20.18.5049; Figure 7C and Results, p. 5054, ATP homoexchange controls. | supports | Boiling the protein abolished exchange. Mock preparations and two other reconstituted carriers lacked this activity. Carboxyatractyloside and bongkrekic acid had little effect on Ant1 under the assay conditions. |
| ant1-model | PMID:11566870 https://www.embopress.org/doi/pdf/10.1093/emboj/20.18.5049; Figure 8 and Discussion, p. 5055, proposed connection to peroxisomal Faa2. | context_only | The authors propose that Ant1 brings in ATP for Faa2 and exports the AMP released in activation. They infer the link from transport, reaction stoichiometry and growth phenotypes. The figure depicts a model. |
| ant1-intact | PMID:11390660 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A11390660+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Indexed abstract, comparisons of YPR128c disruption in whole cells and lysates and the peroxisomal luciferase assay. | supports | Medium-chain oxidation and activity of peroxisome-targeted luciferase fell in intact mutant yeast. Activities in lysates were comparable to wild type. The defect in oxidation spared long-chain substrates. This supports a compartment-dependent limitation. |
| ant1-acidic | PMID:15219179 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A15219179+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Indexed abstract, two modes of Ant1 transport and pH-sensitive GFP in living yeast. | supports | The study reports unidirectional transport as well as nucleotide exchange. Proton movement accompanies both modes. The authors describe hetero-exchange as electroneutral and report an acidic peroxisomal interior with the GFP probe. |
| ant1-alkaline | PMID:15316083 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A15316083+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Indexed abstract, targeted yellow fluorescent proteins, wild type and ant1, faa2 and pxa2 deletions. | supports | Two targeted yellow fluorescent probes gave a peroxisomal pH of 8.2 and a cytosolic pH of 7.0 in wild type. Loss of ANT1 abolished the gradient. The reported peroxisomal value exceeded 8.6 in faa2Δ and remained near 8 in pxa2Δ. The gradient has the opposite sign to the GFP report. |
| ant1-oxidation | PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml; PMC8807639, Figure 1A–B and first Results subsection. Compare [1-14C]octanoate oxidation after growth on oleate. | supports | Cells lacking Ant1 retained about 30% of wild-type octanoate oxidation. Removing Pxa1 and Pxa2 as well reduced this to about 10%. The faa2 and fox1 deletions each gave near-background activity. The measured endpoint spans activation and subsequent oxidation. |
| ant1-preload | PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml; Figure 2A–C and Methods, ATP Uptake Measurements in Proteoliposomes. | supports | The authors reconstituted isolated peroxisomal membranes normalized by 3-hydroxyacyl-CoA dehydrogenase activity. They measured radiolabeled ATP uptake after removing external AMP or ADP. These vesicles contain multiple proteins. |
| ant1-no-load | PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml; Figure 2A, ATP uptake without internal nucleotide. Contrast with the single-protein result in PMID:15219179. | supports | Without a counter-substrate, membranes from wild type and ant1Δ had similarly low uptake. Both strains lacking the Pxa1/Pxa2 pair showed negligible uptake. The mixed-membrane experiment leaves open whether isolated Ant1 can mediate uniport. |
| ant1-amp | PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml; Figure 2B, ATP uptake in the AMP-loaded series and associated Results. | supports | With AMP inside, the ant1 deletion retained about 30% of wild-type ATP uptake. The pxa1 pxa2 double deletion retained most activity. The triple deletion left almost none. |
| ant1-adp | PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml; Figure 2C, ADP-loaded proteoliposomes and associated Results. | supports | With ADP inside, the ant1 deletion retained about 45% of wild-type ATP uptake. The triple deletion still retained about 20%. The residual activity depends on the counter-substrate. |
| ant1-sensor | PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml; Figure 3A–B and Methods on ATeam reporters. Compare the peroxisomal and cytosolic series after transfer to glucose buffer. | supports | Loss of Ant1 lowered the peroxisomal ATP reporter signal. Removing Pxa1 and Pxa2 as well lowered it further. The cytosolic comparisons showed little change. The assay compares relative signals after correction with a reporter that does not bind ATP. |
| ant1-optics | PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml; Figure 3 axes, Figure 3 legend and Methods, Measurement of ATP Levels Using FRET-Based ATeam Reporter Proteins. | context_only | The axes and acquisition settings give emissions at 527 and 475 nm. The ratio subtraction text says 572 and 475 nm. The reported comparisons can be read, but the calculation cannot be reconstructed unambiguously. |
| ant1-stats-growth | DOI:10.3389/fcell.2021.788921 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/Table1.XLSX; Table S1, Blad1, A6 and A9:H15, wild type and mutant rows in Figure 1B. | supports | The table marks the wild-type comparisons with ant1Δ, faa2Δ and fox1Δ at p &lt; 0.0001. The faa2Δ and fox1Δ comparison is marked nonsignificant. The ant1Δ and triple deletion groups differed at p &lt; 0.0001. |
| ant1-stats-transport | DOI:10.3389/fcell.2021.788921 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/Table1.XLSX; Blad1, A6 and Figures 2A–C, D20, D27, D34, E27 and E34. | supports | The wild-type comparison with ant1Δ gives p = 0.3739 without a counter-substrate and p &lt; 0.0001 with either AMP or ADP inside. With AMP and ADP, wild type versus the pxa1 pxa2 double deletion gives p = 0.1302 and 0.2746 respectively. |
| ant1-stats-sensor | DOI:10.3389/fcell.2021.788921 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/Table1.XLSX; Blad1, A6 and Figures 3A–B, E43, F43, E50 and F50. | supports | Both the ant1 deletion and the triple deletion differed from wild type in the peroxisomal reporter assay at p &lt; 0.0001. The corresponding comparisons for the cytosolic reporter give p = 0.3723 and 0.4788. The worksheet reports unpaired two-tailed tests. |
| ant1-gem-amp | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; Yeast-GEM v9.0.2 SBML, r_1116. See s_0434, s_0439, s_0426 and s_0423 and the YPR128C rule. | context_only | The model transfers ATP from cytoplasm to peroxisome and AMP in the opposite direction. Both ATP entries point to CHEBI:30616 and both AMP entries to CHEBI:456215. The reaction has a lower flux bound of zero. |
| ant1-gem-adp | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; Yeast-GEM v9.0.2 SBML, r_1111, s_0399, s_0394, s_0434 and s_0439. Compare r_1116 and its gene rule. | context_only | A separate YPR128C reaction exchanges cytoplasmic ATP for peroxisomal ADP. The two ADP entries point to CHEBI:456216. The model keeps ADP and AMP as alternatives. |
| ant1-charge | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; Yeast-GEM v9.0.2, r_1111 and r_1116, species charges and unit coefficients. Both include s_0801 to s_0794, a proton moving outward. | context_only | At the encoded charges, ATP entry contributes −4 to the peroxisomal pool. ADP or AMP exit adds 3 or 2 and proton exit subtracts 1. The net changes are −2 and −3 respectively. These equations do not implement electrically neutral exchange. |
| ant1-figure-1 | PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/fcell-09-788921-g001.jpg; Figure 1A–B, octanoate scheme and whole-cell oxidation after growth on oleate. | context_only | The arrows in A propose ATP and AMP exchange. Panel B shows residual octanoate oxidation in ant1Δ and a lower mean in the triple deletion. The faa2Δ and fox1Δ bars are both near zero. |
| ant1-figure-2 | PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/fcell-09-788921-g002.jpg; Figure 2A–C, initial rates of ATP uptake with no preload, AMP or ADP. | context_only | The wild-type and ant1Δ bars are similar in A and separate in B and C. The triple deletion retains visible uptake with ADP inside. The assay reads ATP entry. It cannot identify which reaction produced the internal nucleotide in a cell. |
| ant1-figure-3 | PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/fcell-09-788921-g003.jpg; Figure 3A–B, reporter readouts and axis labels. Compare Methods and Table S1. | context_only | The ant1Δ peroxisomal bar is below wild type and above the triple deletion. The cytosolic signals overlap. The axes display 527 nm over 475 nm. The calculation text names 572 nm as the numerator. |
| idp3-identity | UniProtKB:P53982 https://rest.uniprot.org/uniprotkb/P53982.json; UniProtKB 2026_04, P53982, genes, organism, sequence and RefSeq, GeneID and SGD cross-references 4, 16 and 19, counting from zero. | supports | IDP3 at YNL009W encodes a 420-residue protein ending in CKL in S288C. The same entry links SGD:S000004954, GeneID 855723 and NP_014389.3. |
| idp3-equation | UniProtKB:P53982 https://rest.uniprot.org/uniprotkb/P53982.json; P53982, catalytic activity, reaction, EC 1.1.1.42 and Rhea master 19629. | supports | The entry specifies D-threo-isocitrate and NADP on one side, with 2-oxoglutarate, carbon dioxide and NADPH on the other. The annotation does not measure transfer of the reductant. |
| idp3-isozyme | PMID:9452501 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A9452501+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Indexed abstract, identification of the peroxisomal isozyme and comparison of growth phenotypes. | supports | The authors assign peroxisomal NADP-dependent isocitrate dehydrogenase to IDP3. The deletion spared growth on saturated acids. The abstract groups unsaturated substrates together and gives no individual rates. |
| idp3-purified | PMID:18275837 https://pmc.ncbi.nlm.nih.gov/articles/PMC2295207/; Results, comparison of yeast and mammalian enzymes, first paragraph and Figure 1, lane 3. | supports | The three yeast isozymes were expressed in yeast lacking the endogenous enzymes. The authors describe amino-terminal histidine tags for affinity purification. Lane 3 is yeast Idp3. The mouse enzymes are separate preparations. |
| idp3-kinetics | PMID:18275837 https://pmc.ncbi.nlm.nih.gov/articles/PMC2295207/; Enzyme assays and Table 2, Yeast IDP3 column and pH footnote. | supports | With D-isocitrate and NADP at pH 8.5, the authors report Vmax of 48 ± 1.3 U/mg and apparent Km values of 15 ± 1.2 µM for isocitrate and 10 ± 1.6 µM for NADP. These are decarboxylation measurements with purified enzyme. |
| idp3-reverse | PMID:18275837 https://pmc.ncbi.nlm.nih.gov/articles/PMC2295207/; Results, paragraph preceding Table 2 and methods on saturation kinetics. | context_only | The authors also assayed reductive carboxylation. They report a lower apparent Km for isocitrate than for 2-oxoglutarate for yeast Idp3, without giving the reverse values. This comparison does not set the net flux in peroxisomes. |
| idp3-reuse | PMID:19854152 https://pmc-oa-opendata.s3.amazonaws.com/PMC2812674.1/PMC2812674.1.xml; Table 1, yeast columns and footnote a, with reference 11. | context_only | The yeast kinetics in this table are taken from Lu et al. (PMID:18275837). The central values for Idp3 agree. The rounded uncertainties do not represent another measurement. |
| idp3-reporter | PMID:9450993 https://www.embopress.org/doi/pdf/10.1093/emboj/17.3.677; Pages 681–682 and 685, Figures 6C–D and 7 and cloning procedures. | supports | In oleate-grown yeast, over 90% of NH-tagged Idp3 was recovered in peroxisomal fractions. Immunogold microscopy placed the label in the matrix. The single-copy construct used the CTA1 promoter. The Idp2 control gave mainly cytosolic and nuclear labeling. |
| idp3-targeting | PMID:9450993 https://www.embopress.org/doi/pdf/10.1093/emboj/17.3.677; Page 682, Figure 8 and Results on import of NH-Idp3. | supports | Deleting PEX5 shifted tagged Idp3 from the pellet to the supernatant. The protein remained predominantly in the pellet in pex7 cells. The PTS1 and thiolase controls distinguish the import pathways. This experiment does not measure receptor binding. |
| idp3-native | PMID:19854152 https://pmc-oa-opendata.s3.amazonaws.com/PMC2812674.1/PMC2812674.1.xml; Cell fractionation, Figure 2B and Table 2, authentic IDP3 row. | supports | The authors report Idp3 levels of 1.1 ± 0.3 and 2.7 ± 0.2 ng per µg of protein with oleate and petroselinate, respectively. The pellet contains both mitochondria and peroxisomes. The amounts reflect immunoblot estimates. |
| idp3-target-rescue | PMID:19854152 https://pmc-oa-opendata.s3.amazonaws.com/PMC2812674.1/PMC2812674.1.xml; Results on IDP2 with a C-terminal CKL signal, Figures 2–4 and Table 2. | supports | Authentic Idp2 failed to restore growth on petroselinate in the idp2 idp3 double deletion. Adding CKL to Idp2 gave partial organelle targeting and restored growth. Cytosolic Idp2 could preserve viability in the triple deletion without restoring petroselinate growth. |
| idp3-dose | PMID:19854152 https://pmc-oa-opendata.s3.amazonaws.com/PMC2812674.1/PMC2812674.1.xml; Figure 11A–B and Table 2, multicopy IDP3 row. | context_only | Overexpression from the multicopy plasmid left about 44% of Idp3 in the soluble fraction with either carbon source. Overexpressed Idp3 also restored growth on oleate to an idp2 zwf1 strain. This rescue does not place ordinary Idp3 in the cytosol. |
| idp3-growth | PMID:9450993 https://www.embopress.org/doi/pdf/10.1093/emboj/17.3.677; Pages 682–683, Figure 9A–C and yeast strains on page 685. | supports | The BJ1991 comparison shows growth of the idp3 deletion on oleate, with a lower final signal than wild type in panel A. The deficit was much greater with linoleic and petroselinic acids. The three curves use different observation periods. |
| idp3-viability | PMID:9920883 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A9920883+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Indexed abstract, viability after transfer to oleate or docosahexaenoate. | supports | The idp2 zwf1 double mutant rapidly lost viability on oleate. The idp3 mutant did not show this loss on docosahexaenoate despite failure to grow. The authors propose separate cytosolic protection against oxidants. |
| idp3-dependence | PMID:9450993 https://www.embopress.org/doi/pdf/10.1093/emboj/17.3.677; Pages 678–679, Figure 2A and cell-free assay conditions on page 686. | supports | In the organelle preparation oleate oxidation proceeded without added NADPH. Docosahexaenoate oxidation increased after NADPH addition. The activity trace follows oxidation of labeled fatty acids and does not isolate a specific reductase. |
| idp3-fraction | PMID:9450993 https://www.embopress.org/doi/pdf/10.1093/emboj/17.3.677; Pages 678–679, Figure 2B–C, 2,4-dienoyl-CoA reductase activity. | supports | Reductase activity followed the peroxisomal marker on a density gradient. Most activity shifted to the supernatant in the pex5 deletion. The fractionation assay does not identify the polypeptide by sequence. |
| idp3-oxidation | PMID:9450993 https://www.embopress.org/doi/pdf/10.1093/emboj/17.3.677; Pages 682–683, Figure 10A, and page 686, intact-cell measurements. | supports | Intact idp3 cells oxidized much less labeled docosahexaenoate than wild type. Expression of NH-tagged Idp3 under the CTA1 promoter restored most activity. The pex6 and fox1 controls showed little activity. |
| idp3-opened | PMID:9450993 https://www.embopress.org/doi/pdf/10.1093/emboj/17.3.677; Pages 682–683, Figure 10B, and page 686, cell-free measurements. | supports | After disruption of the membrane barrier the organelle preparations from wild type and the deletion strain gave similar oxidation rates with NAD and NADPH supplied. The comparison changes both compartment integrity and cofactor availability. |
| idp3-tracer | PMID:9450993 https://www.embopress.org/doi/pdf/10.1093/emboj/17.3.677; Figures 10–11 on pages 683–684. Compare wild type, idp3 and lane M. | supports | With labeled C22:6, the idp3 cells accumulated a band at 30 and 60 minutes that migrated with the C22:7 marker. This band was absent from the corresponding wild-type lanes. A second band in the mutant remained unidentified. |
| idp3-cleavage | PMID:9450993 https://www.embopress.org/doi/pdf/10.1093/emboj/17.3.677; Page 686, identification of accumulating fatty acids and synthesis of the standard. | supports | The authors hydrolyzed CoA esters with alkali before extracting the acids for thin-layer chromatography. An acyl-CoA oxidase introduced the trans-2 bond in the marker preparation. The plate did not directly resolve the intact thioester or independently assign every double bond. |
| idp3-shuttle | PMID:9450993 https://www.embopress.org/doi/pdf/10.1093/emboj/17.3.677; Page 685, Figure 12 and Discussion on the isocitrate and 2-oxoglutarate shuttle. | context_only | The proposed cycle uses peroxisomal isocitrate oxidation to regenerate NADPH. The authors explicitly allow other transported metabolites. They did not identify the transport proteins or trace a cofactor molecule to the reductase. |
| idp3-gem | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; Yeast-GEM 9.0.2, model/yeast-GEM.xml, r_0661, gene YNL009W, species and flux bounds. | context_only | The forward peroxisomal reaction consumes s_0942 and s_1211 and produces s_0184, s_0462 and s_1215. The model links s_0942 to CHEBI:16087. Its label leaves the stereochemistry unspecified. |
| idp3-balance | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; Yeast-GEM 9.0.2, all reactions containing s_1215 or s_1211. Compare r_0661, r_2303 and r_2304 and their gene rules. | context_only | In the model only r_0661 produces peroxisomal NADPH. The two consuming reactions both use YNL202W and return NADP with unit stoichiometry. Steady state requires their combined flux to equal r_0661. This constraint does not measure flux in yeast. |
| idp3-carriers | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; Yeast-GEM 9.0.2, r_1647, r_1688 and their flux bounds and gene associations. | context_only | The model allows reversible 2-oxoglutarate transport and reversible citrate and isocitrate exchange. Neither transport reaction has a gene rule. This is not evidence for a dedicated isocitrate and 2-oxoglutarate antiporter. |
| idp3-idp-rhea | RHEA:19630 https://www.rhea-db.org/rhea/19630; Rhea 142, 19630, sides 19629_L and 19629_R. Compare the master and directional reaction list. | supports | D-threo-isocitrate and NADP give 2-oxoglutarate, carbon dioxide and NADPH. All five coefficients are one. This balanced oxidative direction has no extra free proton. |
| idp3-isomer | CHEBI:15562 http://purl.obolibrary.org/obo/CHEBI_15562; ChEBI 255, CHEBI:15562 and CHEBI:16087, direct parent, formulas, charge and InChIKeys. | supports | D-threo-isocitrate(3-) is a child of isocitrate(3-). Both entries have formula C6H5O7 and charge −3. Their InChIKeys differ. The generic identifier in the model does not specify the isomer. |
| idp3-c22-rhea | RHEA:44921 https://www.rhea-db.org/rhea/44921; Rhea 142, 44921, sides 44920_L and 44920_R, unit coefficients and parent 61893. | supports | The 2E,4Z,7Z,10Z,13Z,16Z,19Z C22 ester consumes NADPH and a proton to give the 3E,7Z,10Z,13Z,16Z,19Z C22 ester and NADP. This reaction is a specific case of the 2E,4Z reduction. |
| idp3-seven | CHEBI:77559 http://purl.obolibrary.org/obo/CHEBI_77559; ChEBI 255, CHEBI:77559, label, formula, charge and direct parent. | supports | The C22:7 thioester carries a 2E bond followed by six Z bonds. The tetraanion has formula C43H60N7O17P3S and belongs to the trans-2-enoyl class CHEBI:58856. |
| idp3-six | CHEBI:84791 http://purl.obolibrary.org/obo/CHEBI_84791; ChEBI 255, CHEBI:84791, label, formula, charge and direct parents. | supports | The C22:6 product has a 3E bond and five distal Z bonds. The tetraanion has formula C43H62N7O17P3S and belongs to both CHEBI:58521 and CHEBI:85493. It differs from the starting 4Z docosahexaenoyl ester. |
| idp3-context-16894907 | PMID:16894907 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A16894907+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Indexed abstract, NAD kinase mutants and controls. | context_only | The abstract names UTR1, POS5 and YEF1 in the disruption study and uses idp3 and fox1 controls. It repeats Utr1p in the introductory list. The authors propose transfer of NADP into the organelle without measuring that transport directly. |
| idp3-context-9175438 | PMID:9175438 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A9175438+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Bibliographic record and link from Yeast-GEM r_0661. | context_only | The model cites a review of yeast tricarboxylic acid cycle isozymes. The indexed record has no abstract. I used the citation to check model provenance only. It supplies no direct assay for Idp3 or Sps19. |
| c8-method-link | PMID:19830908 https://pmc.ncbi.nlm.nih.gov/articles/PMC3005976/; PMC3005976, substrate preparation, P5, citations 6 and 8. Reference 8 and Figure 5 caption, peak I. | supports | The yeast study cites Shoukry and Schulz among the sources for preparing the 3,5 dienes. In the chromatogram caption the authors call the C8 standard 3,5-cis-octadienoyl-CoA. |
| c8-method-minor | PMID:9506993 https://www.jbc.org/article/S002192581863964X/pdf#page=2; Shoukry and Schulz, p. 6893, Synthesis of Substrates, preparation of 2-trans-5-cis-octadienoyl-CoA and removal of its minor product. | supports | The authors identify a minor product as 3-trans-5-cis-octadienoyl-CoA. When describing its separation from the 2,5 diene, they call it 3,5-cis-octadienoyl-CoA. |
| c8-method-stock | PMID:9506993 https://www.jbc.org/article/S002192581863964X/pdf#page=2; Shoukry and Schulz, p. 6892, footnote 1, and p. 6893, Synthesis of Substrates, separate preparation of the 3,5 diene. | supports | The footnote expands the short 3,5 name to 3,5-cis-octadienoyl-CoA. The authors use that name for the product they prepared separately from 5-cis-octenoyl-CoA with an Arthrobacter oxidase preparation and purified by HPLC. |
| ren-c14-method | PMID:14707139 https://www.researchgate.net/publication/5395958_An_Alternative_Pathway_of_Oleate_-Oxidation_in_Escherichia_coli_Involving_the_Hydrolysis_of_a_Dead_End_Intermediate_by_a_Thioesterase; Ren et al. (2004), p. 11043, Syntheses of Substrates and Metabolites, preparation of the 3,5 diene. | context_only | The authors describe a C14 diene and removal of a 2,5 impurity. This procedure addresses a longer chain than the C8 substrate in the yeast chromatogram. |
| npy1-redox-identity | UniProtKB:P53164 https://rest.uniprot.org/uniprotkb/P53164.json; P53164.json, /primaryAccession, /organism/taxonId, /genes/0, /uniProtKBCrossReferences/17 and /references/3–4. | supports | The reviewed S288C entry links NPY1 and YGL067W to SGD:S000003035. It cites both yeast pyrophosphatase studies. The RNA hydrolase name describes a separate substrate. |
| npy1-redox-specific | UniProtKB:P53164 https://rest.uniprot.org/uniprotkb/P53164.json; P53164.json, /comments/1–3/reaction and /comments/3/reaction/reactionCrossReferences/0. | supports | The free NADH reaction maps to RHEA:48868. Separate entries cover NAD⁺ hydrolysis and RNA decapping. Only the reduced free dinucleotide yields reduced nicotinamide mononucleotide in this comparison. |
| npy1-redox-metal | UniProtKB:P53164 https://rest.uniprot.org/uniprotkb/P53164.json; P53164.json, /comments/4/cofactors/0 and /comments/4/note. | context_only | The magnesium annotation and the proposed count of three ions per subunit come from similarity to Q9DCN1. They do not measure occupancy in yeast. |
| npy1-redox-location | UniProtKB:P53164 https://rest.uniprot.org/uniprotkb/P53164.json; P53164.json, /comments/8/subcellularLocations/0 and /sequence/value. | context_only | The sequence ends in SHL. The peroxisome annotation cites PMID:11361135 and therefore does not constitute a second localization experiment. |
| npy1-redox-products | PMID:11361135 https://pubmed.ncbi.nlm.nih.gov/11361135/; Europe PMC MED 11361135, abstract, first two sentences on substrate and product specificity. | supports | The cloned yeast NPY1 gene encodes a diphosphatase that prefers NADH and produces reduced nicotinamide mononucleotide (NMNH) and AMP. Oxidized NAD is another substrate. |
| npy1-redox-kinetics | PMID:11361135 https://pubmed.ncbi.nlm.nih.gov/11361135/; Europe PMC MED 11361135, abstract, ordered list of kinetic parameters. | supports | For NADH and NAD⁺, respectively, the authors give apparent Michaelis constants of 0.17 and 0.5 mM and turnover numbers of 1.5 and 0.6 per second. These parameters describe an enzyme assay. |
| npy1-redox-gfp | PMID:11361135 https://pubmed.ncbi.nlm.nih.gov/11361135/; Europe PMC MED 11361135, abstract, SHL sequence and localization experiments. | supports | Npy1 fused to the C terminus of yeast-enhanced GFP localized to peroxisomes. Indirect immunofluorescence showed colocalization with thiolase. The authors describe the terminal SHL as a candidate targeting signal. |
| npy1-redox-purified | PMID:10873676 https://pubmed.ncbi.nlm.nih.gov/10873676/; Europe PMC MED 10873676, abstract, organism order, expression host and purified enzymes. | supports | The authors expressed yeast and nematode enzymes in E. coli. Magnesium and manganese activated the purified proteins. The reported 30- to 50-fold activity preference for NADH over NAD⁺ covers both enzymes and does not assign either endpoint to yeast. |
| npy1-redox-strain | PMID:27208243 https://pubmed.ncbi.nlm.nih.gov/27208243/; PMC4936582, Materials and Methods, BJ1991 derivatives and assay of fatty acid oxidation in intact yeast. | supports | The study used BJ1991 derivatives and replaced NPY1 in the mdh3 deletion background. The assay measured trapped radiolabeled carbon dioxide from [1-¹⁴C]octanoate in oleate-grown yeast relative to wild type. It did not measure NAD transport. |
| npy1-redox-mdh | PMID:27208243 https://pubmed.ncbi.nlm.nih.gov/27208243/; PMC4936582, Results on complementation and Figure 4B–C, octanoate activity and the separate oleate growth curves. | supports | The mdh3 deletion retained 31% of wild-type octanoate oxidation. Reintroducing yeast MDH3 gave 94% and expressing Arabidopsis PXN gave 73%. The authors report blocked oxidation in the fox1 control. |
| npy1-redox-alone | PMID:27208243 https://pubmed.ncbi.nlm.nih.gov/27208243/; PMC4936582, Figure 5B and accompanying Results on the npy1 single deletion. | supports | The authors give relative octanoate oxidation of 96% for npy1Δ and 97% for npy1Δ expressing PXN. The reference is wild type. Loss of Npy1 alone had little effect under these conditions. |
| npy1-redox-response | PMID:27208243 https://pubmed.ncbi.nlm.nih.gov/27208243/; PMC4936582, Figure 5B, PXN bars joined by the bracket and vector controls. Read against the 0–125% axis. | supports | With PXN, mdh3Δ gave about 74% of wild-type oxidation and mdh3Δ npy1Δ about 44%. The authors mark this contrast P &lt; 0.001 in technical triplicates. The corresponding vector bars are near 31% and 27%. The bracket compares the two PXN strains. |
| npy1-redox-ambiguity | PMID:27208243 https://pubmed.ncbi.nlm.nih.gov/27208243/; PMC4936582, Figure 5A legend compared with Figure 5B and the plasmid description in Methods. | context_only | The immunoblot legend labels both lanes 3 and 7 as npy1Δ expressing PXN. The activity panel labels the double deletion separately. Lane 7 alone cannot verify expression in that strain. |
| npy1-redox-exchange | PMID:27208243 https://pubmed.ncbi.nlm.nih.gov/27208243/; PMC4936582, Figure 3, middle group of bars and legend, initial uptake of labeled AMP. | supports | In liposomes containing yeast membranes with recombinant PXN-His, labeled AMP entered against internal NAD at all three concentrations shown. This tests the reciprocal orientation to the proposed NAD import. The experiment used a plant protein. |
| npy1-redox-model | PMID:27208243 https://pubmed.ncbi.nlm.nih.gov/27208243/; PMC4936582, Results immediately following Figure 5 and Discussion on the proposed AMP counter-substrate. | context_only | The authors propose that Npy1 consumes peroxisomal NADH and supplies AMP for exchange with NAD⁺ through introduced PXN. They infer the difference in internal AMP between mutants. The oxidation assay did not quantify that pool. |
| npy1-redox-dh-host | PMID:37759694 https://pubmed.ncbi.nlm.nih.gov/37759694/; PMC10526880.1, Methods on S. cerevisiae strains, Figure 4B and Table S2, page 7 of the supplementary PDF. | supports | The octanoate series used BJ1991 derivatives. Table S2 lists the mdh3 and npy1 double deletion with and without the D. hansenii PMP47 plasmid. The BY4741 growth test used another strain series. |
| npy1-redox-dh-rate | PMID:37759694 https://pubmed.ncbi.nlm.nih.gov/37759694/; PMC10526880.1, section 3.4 and Figure 4B, top two mdh3Δ npy1Δ bars below fox1Δ on the 0–400 scale. | supports | With [1-¹⁴C]octanoate, oxidation in the double deletion rose from about 46 to 295 pmol per hour per million cells with DhPmp47. The wild-type bar without the carrier is near 320. These are estimates from the plot, which reports means and standard deviations for n = 4. |
| npy1-redox-dh-infer | PMID:37759694 https://pubmed.ncbi.nlm.nih.gov/37759694/; PMC10526880.1, Discussion comparing DhPmp47 with AtPXN. | context_only | The authors infer that DhPmp47 can support oxidation without Npy1 and suggest exchange of NAD⁺ for NADH. The counter-substrate was not identified directly in the yeast oxidation assay. |
| npy1-redox-equation | RHEA:48869 https://www.rhea-db.org/rhea/48869; Rhea 142 RDF, rh:48868 rh:directionalReaction rh:48869, rh:substrates rh:48868_L and rh:products rh:48868_R. | supports | The approved hydrolysis uses NADH and water to form reduced β-nicotinamide D-ribonucleotide, AMP and two hydrons. Rhea specifies the chemical reaction independently of the enzyme and compartment. |
| npy1-redox-role-57945 | RHEA:48869 https://www.rhea-db.org/rhea/48869; Rhea 142 RDF, rh:48868_L / rh:contains1 / rh:Participant_48868_compound_1650 / rh:compound / rh:accession. | supports | The substrates side of RHEA:48869 lists CHEBI:57945 with coefficient 1. Its formula is C21H27N7O14P2 and its charge is -2. |
| npy1-redox-role-15377 | RHEA:48869 https://www.rhea-db.org/rhea/48869; Rhea 142 RDF, rh:48868_L / rh:contains1 / rh:Participant_48868_compound_1283 / rh:compound / rh:accession. | supports | The substrates side of RHEA:48869 lists CHEBI:15377 with coefficient 1. Its formula is H2O and its charge is 0. |
| npy1-redox-role-90832 | RHEA:48869 https://www.rhea-db.org/rhea/48869; Rhea 142 RDF, rh:48868_R / rh:contains1 / rh:Participant_48868_compound_12247 / rh:compound / rh:accession. | supports | The products side of RHEA:48869 lists CHEBI:90832 with coefficient 1. Its formula is C11H15N2O8P and its charge is -2. |
| npy1-redox-role-456215 | RHEA:48869 https://www.rhea-db.org/rhea/48869; Rhea 142 RDF, rh:48868_R / rh:contains1 / rh:Participant_48868_compound_2590 / rh:compound / rh:accession. | supports | The products side of RHEA:48869 lists CHEBI:456215 with coefficient 1. Its formula is C10H12N5O7P and its charge is -2. |
| npy1-redox-role-15378 | RHEA:48869 https://www.rhea-db.org/rhea/48869; Rhea 142 RDF, rh:48868_R / rh:contains2 / rh:Participant_48868_compound_3249 / rh:compound / rh:accession. | supports | The products side of RHEA:48869 lists CHEBI:15378 with coefficient 2. Its formula is H and its charge is 1. |
| npy1-redox-dh-gpd | PMID:37759694 https://pubmed.ncbi.nlm.nih.gov/37759694/; PMC10526880.1, Figure 4B, mdh3Δ gpd1Δ pair immediately below the mdh3Δ npy1Δ pair. Table S2, BJ1991 derivatives on p. 7. | supports | In the mdh3 gpd1 double deletion, the octanoate oxidation bars lie near 40 without and 300 pmol per hour per million cells with DhPmp47. The table identifies this separate double deletion by the gpd1::KanMX marker. |
| npy1-redox-pxn-fig3 | pxn-fig3 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d19d/4936582/8cac0814424c/PP_PP201600540D_f3.jpg; PMC4936582, Figure 3, AMP uptake with PXN-His and internal NAD⁺. | context_only | The radiolabel follows AMP into liposomes. This is the reciprocal direction to the proposed entry of NAD⁺ into yeast peroxisomes. |
| npy1-redox-pxn-fig4 | pxn-fig4 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d19d/4936582/eddbb63f8ce0/PP_PP201600540D_f4.jpg; PMC4936582, Figure 4C, octanoate oxidation. | supports | The vector control in mdh3Δ is near 31% of wild type. The MDH3 and PXN bars are near 95% and 74%, respectively. |
| npy1-redox-pxn-fig5 | pxn-fig5 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d19d/4936582/3c7a0845e697/PP_PP201600540D_f5.jpg; PMC4936582, Figure 5, four lower activity bars and significance bracket. | supports | The two vector controls are near 31% and 27%. The corresponding PXN bars are near 74% and 44%. The bracket compares the PXN strains. The data support attenuation and leave residual activity. |
| npy1-redox-figure4 | figure4 https://pmc-oa-opendata.s3.amazonaws.com/PMC10526880.1/biomolecules-13-01294-g004.jpg; PMC10526880, Figure 4B, double deletion with and without DhPmp47. | supports | The bars for mdh3Δ npy1Δ lie near 46 and 295 on the absolute activity axis. The wild-type bar lies near 322. These values are visual estimates. |
| npy1-redox-strains | strains https://pmc-oa-opendata.s3.amazonaws.com/PMC10526880.1/biomolecules-13-01294-s001.zip; PMC10526880, supplementary archive, Table S2 on page 7. | supports | The table traces the BJ1991 double deletion to the earlier PXN study. The BY4741 background concerns a separate growth comparison. |
| pxa-entry-id1 | UniProtKB:P41909 https://rest.uniprot.org/uniprotkb/P41909.json; UniProtKB P41909, #/genes/0, #/organism/taxonId and #/uniProtKBCrossReferences/27. | supports | The S288C entry for PXA1 gives PAT2 as a synonym, YPL147W as its locus and SGD S000006068 as the corresponding gene. The protein number in the import protein name follows the PAT designation. |
| pxa-entry-site1 | UniProtKB:P41909 https://rest.uniprot.org/uniprotkb/P41909.json; UniProtKB P41909, #/comments/0, #/comments/1, #/comments/3 and #/uniProtKBCrossReferences/52 and 58. | supports | The reviewed entry places Pxa1 in the peroxisomal membrane and pairs it with Pxa2. It links long-chain fatty acid transporter activity to genetic evidence and identifies peroxisomal import as the process. It separately reports a contribution to ATP uptake. |
| pxa-entry-id2 | UniProtKB:P34230 https://rest.uniprot.org/uniprotkb/P34230.json; UniProtKB P34230, #/genes/0, #/organism/taxonId and #/uniProtKBCrossReferences/26. | supports | The S288C entry for PXA2 gives PAT1 as a synonym, YKL188C as its locus and SGD S000001671 as the corresponding gene. The protein number in the import protein name follows the PAT designation. |
| pxa-entry-site2 | UniProtKB:P34230 https://rest.uniprot.org/uniprotkb/P34230.json; UniProtKB P34230, #/comments/0, #/comments/1, #/comments/3 and #/uniProtKBCrossReferences/51 and 57. | supports | The reviewed entry places Pxa2 in the peroxisomal membrane and pairs it with Pxa1. It links long-chain fatty acid transporter activity to genetic evidence and identifies peroxisomal import as the process. It separately reports a contribution to ATP uptake. |
| pxa-entry-partners | PMID:8876235 https://pubmed.ncbi.nlm.nih.gov/8876235/; Abstract, designation of YKL741, disruption phenotypes and coimmunoprecipitation. | supports | The authors called YKL741 PXA2. The two yeast proteins associated with peroxisomes and coimmunoprecipitated. Disrupting both genes gave a nonadditive phenotype. The authors interpret these data as evidence for one heterodimer. |
| pxa-entry-stability | PMID:8876235 https://pubmed.ncbi.nlm.nih.gov/8876235/; Abstract, asymmetric protein stability comparison. | supports | Pxa1 stability dropped when Pxa2 was absent. Loss of Pxa1 did not produce a corresponding drop in Pxa2 stability. The abstract does not distinguish assembly from other causes of altered stability. |
| pxa-entry-pull | PMID:25118695 https://pmc.ncbi.nlm.nih.gov/articles/PMC4132065/; Results on the CT2 deletion and Figure 4, Pxa1 blot, E2 relative to total. | supports | In BJ2168, the normalized recovery of the Pxa1 nucleotide-binding domain was 0.27 with the full Pxa2 domain and tail and 0.32 with tail segments 1 and 2. Recovery fell to 0.05 with segment 1 alone and 0.02 without the tail. The vector gave 0.05. These ratios measure recovery of fragments. |
| pxa-entry-tag | PMID:25118695 https://pmc.ncbi.nlm.nih.gov/articles/PMC4132065/; Results describing the pull-down versus Figure 4 legend and blot header. | context_only | The Results call the Pxa1 tag V5. The legend names HA and an anti-HA blot, and the panel reads Pxa1-HA. The Pxa2 fragments carry a His tag. The Pxa1 tag remains uncertain. |
| pxa-entry-reporter | PMID:25118695 https://pmc.ncbi.nlm.nih.gov/articles/PMC4132065/; Figures 6B and C and Methods on the two-hybrid assay. | supports | In EGY48, Pxa2 fragments bearing Y726L or F731A gave lower β-galactosidase signals than the wild-type fragment with either Pxa1 partner. The authors report three independent experiments and P below 0.001. This assay tested the nucleotide-binding regions without the transmembrane domains. |
| pxa-entry-plates | PMID:25118695 https://pmc.ncbi.nlm.nih.gov/articles/PMC4132065/; Figure 8A and B and Methods on the oleate plate assay. | supports | In W303.1A, loss of both Pxa2 and Faa2 impaired growth on oleate more than either single deletion. Full-length wild-type Pxa2 expressed from pRS414 restored growth in the double mutant. The authors report partial rescue by Y726L or F731A. Growth integrates uptake, activation and oxidation. |
| pxa-entry-intact | PMID:33112423 https://doi.org/10.1002/1873-3468.13974; Figure 1A and B, Results on myristate and Methods on yeast strains. | supports | With labeled myristate, intact BJ1991 derivatives lacking Faa2 or both Pxa proteins retained 21% or 71% of wild-type oxidation, respectively. The triple deletion approached the fox1 control. With myristoyl-CoA in detergent-treated lysates, only the fox1 deletion remained strongly impaired. |
| pxa-entry-atpase | PMID:33112423 https://doi.org/10.1002/1873-3468.13974; Figure 2, ATPase assay in Methods and Results. | supports | Oleoyl-CoA stimulated ATPase activity about 1.5-fold in isolated wild-type and faa2 deletion peroxisomes. The pxa1 pxa2 double and faa2 pxa1 pxa2 triple deletions retained background ATPase activity without stimulation. ATP turnover alone cannot establish uptake of ATP or oleate. |
| pxa-entry-carbon | PMID:33112423 https://doi.org/10.1002/1873-3468.13974; Figure 3 and Results on isolated peroxisomes. | supports | Added ATP increased oxidation of [1-¹⁴C]myristoyl-CoA in isolated wild-type peroxisomes. The increase was absent from the faa2 single, pxa1 pxa2 double and faa2 pxa1 pxa2 triple mutants. This comparison tracks the acyl carbon and includes downstream metabolism. |
| pxa-entry-tritium | PMID:33112423 https://doi.org/10.1002/1873-3468.13974; Figures 4A and S3 and Methods on import into isolated peroxisomes. | supports | The tracer in myristoyl-[³H]CoA marked CoA. After size exclusion, the peroxisomal fraction retained less label in the pxa1 pxa2 double and faa2 pxa1 pxa2 triple mutants than in wild type. The faa2 deletion gave intermediate recovery. Panel A reports the standard error for five experiments. |
| pxa-entry-free | PMID:33112423 https://doi.org/10.1002/1873-3468.13974; Figure 4B, Figure S2 and Discussion on CoASH recovery. | supports | About 90% of the label recovered in wild-type peroxisomes was free CoA. Free label fell sharply without the Pxa pair. The combined acyl-CoA and acetyl-CoA fraction did not differ significantly across strains. Panel B reports standard deviations from two experiments. Fractionation does not locate the cleavage site. |
| pxa-entry-oxygen | PMID:22493507 https://pubmed.ncbi.nlm.nih.gov/22493507/; Figure 4A–C, p. 20149, and Results on oxygen incorporation, p. 20148. | supports | Wild type and the fox3 deletion incorporated two oxygen-18 labels into the hydroxyacyl carnitine reporter derived from oleate. The octanoate comparison lacked this double label. The authors infer hydrolysis and reactivation of the C18 substrate in addition to hydration. |
| pxa-entry-energy | PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml; Figures 1B and 2A–C, octanoate oxidation and ATP uptake in membrane vesicles. | context_only | Removing both Pxa proteins in the ant1 deletion lowered octanoate oxidation from about 30% to about 10% of wild type. Without internal nucleotides, vesicles from the pxa1 pxa2 deletion lacked detectable ATP uptake. With AMP inside, the double mutant retained most uptake. The vesicles contained mixed membrane proteins. |
| pxa-entry-go | GO:0005324 https://amigo.geneontology.org/amigo/term/GO:0005324; GO:0005324 and GO:0015910, definitions and namespaces. | supports | GO distinguishes the molecular function of moving a long-chain fatty acid across a membrane from the process of importing it into a peroxisome. Both definitions cover 13 to 22 carbons. Neither specifies where a thioester bond breaks or whether the proteins transfer an intact ester. |
| pxa-entry-c14 | CHEBI:57385 https://www.ebi.ac.uk/chebi/CHEBI:57385; ChEBI 255, CHEBI:57385, CHEBI:30807 and CHEBI:57287, definitions, formulas and charges. | supports | Myristoyl-CoA(4−) contains a saturated C14 acyl chain. Tetradecanoate is the corresponding free acid anion. Coenzyme A(4−) represents free CoA. The labels distinguish the covalent thioester from the two potential hydrolysis products. |
| pxa-entry-c18 | CHEBI:57385 https://www.ebi.ac.uk/chebi/CHEBI:57385; ChEBI 255, CHEBI:57387 and CHEBI:30823, definitions and charges. | supports | Oleoyl-CoA(4−) carries a monounsaturated C18 chain. Oleate is the corresponding long-chain acid anion. These are distinct from the C14 tracer compounds. |
| tes1-c14-go | GO:0052816 https://amigo.geneontology.org/amigo/term/GO:0052816; GO release 2026-07-26, GO:0052816, name, namespace and definition. | supports | This molecular function hydrolyzes a long-chain fatty acyl-CoA to free fatty acid, CoA and a proton. The definition covers chains with 13 to 22 carbons in the aliphatic tail. |
| tes1-c14-sgd | UniProtKB:P41903 https://rest.uniprot.org/uniprotkb/P41903.json; Reviewed P41903, genes[0] and uniProtKBCrossReferences[22,47]. | supports | The yeast TES1 entry links PTE1 to SGD:S000003780 and lists GO:0052816 with an SGD direct assay annotation citing PMID:10092594. The annotation specifies a substrate class. The C14 comparisons come from a separate experiment. |
| tes1-c14-assay | PMID:19830908 https://pmc.ncbi.nlm.nih.gov/articles/PMC3005976/; PMC3005976, P5, P10–P12 and Figure 3 legend. | supports | The authors tested HPLC-purified acyl-CoAs separately at 30 µM with purified yeast MBP-Pte1 made in E. coli. The thioesterase assay followed thiol release at 412 nm. The diene isomerase assay followed a different signal at 300 nm. |
| tes1-c14-dnames | PMID:19830908 https://pmc.ncbi.nlm.nih.gov/articles/PMC3005976/; PMC3005976, P5 and Figure 3 legend, 2,5C14 and 3,5C14. | supports | The legend specifies 2-trans and 5-cis for the first diene. It calls the other substrate 3,5-cis-tetradecadienoyl-CoA without separately specifying the configuration at C3. The authors describe separate preparations of the two esters. |
| tes1-c14-dplot | DOI:10.1016/j.bbalip.2009.01.026 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/75c8/3005976/1272d8cc2457/nihms229628f3.jpg; Figure 3, adjacent 2,5C14 and 3,5C14 bars, specific activity axis in U/mg. | supports | At the same substrate concentration the 2,5 diene bar is above zero but below 0.5 U/mg. The 3,5 diene bar reaches about 4 U/mg. These are estimates from the plot. The figure gives no rate of conversion between the two dienes. |
| tes1-c14-dchem | CHEBI:87701 https://www.ebi.ac.uk/chebi/CHEBI:87701; ChEBI 255, CHEBI:87701 and CHEBI:71586, labels, formulas and charges. | supports | The 2E,5Z and 3E,5Z C14 thioesters correspond to CHEBI:87701 and CHEBI:71586 respectively. Both tetraanions have formula C35H54N7O17P3S. The formula cannot distinguish the isomers. |
| tes1-c14-mnames | PMID:19830908 https://pmc.ncbi.nlm.nih.gov/articles/PMC3005976/; PMC3005976, P5, P15 and Figure 3 legend, C14, 2C14 and 3C14. | supports | C14 denotes myristoyl-CoA. The authors tested the trans-2 and trans-3 C14 monoenes separately. They report faster hydrolysis of the 3-enoyl substrate and slower hydrolysis of the 2-enoyl substrate relative to the saturated ester. |
| tes1-c14-mplot | DOI:10.1016/j.bbalip.2009.01.026 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/75c8/3005976/1272d8cc2457/nihms229628f3.jpg; Figure 3, C14, 2C14 and 3C14 bars, specific activity axis in U/mg. | supports | The saturated C14 bar lies just above 2 U/mg. The trans-2 monoene bar lies below 1 U/mg and the trans-3 monoene bar near 4 U/mg. These are visual estimates at one concentration. |
| tes1-c14-mchem | CHEBI:87701 https://www.ebi.ac.uk/chebi/CHEBI:87701; ChEBI 255, CHEBI:57385, CHEBI:61405 and CHEBI:87710, labels, formulas and charges. | supports | Myristoyl-CoA maps to CHEBI:57385. The trans-2 and trans-3 C14 monoenes map to CHEBI:61405 and CHEBI:87710. The two monoene tetraanions have identical formulas and different double-bond positions. |
| tes1-c14-coa | CHEBI:87701 https://www.ebi.ac.uk/chebi/CHEBI:87701; ChEBI 255, CHEBI:57287, label, definition and charge. | supports | CHEBI:57287 represents the tetraanion of free coenzyme A. The graph uses this charge convention for the released cofactor. The optical assay does not determine its protonation state. |
| tes1-c14-limit | PMID:19830908 https://pmc.ncbi.nlm.nih.gov/articles/PMC3005976/; PMC3005976, P14–P15, Figures 1–3 and Scheme 1, compounds III, VI and X. | supports | The medium analysis found a candidate methylated diene acid in an impure fraction from oleate-grown wild type. It was absent from the PTE1 mutant on oleate and from wild type on palmitate. The authors did not trace either individual ester from the purified enzyme assay into that fraction. |
| tes1-c14-separate | PMID:19830908 https://pmc.ncbi.nlm.nih.gov/articles/PMC3005976/; PMC3005976, P12, Table 2, Results 3.3 and Figure 3. | supports | The 3,5 diene isomerase test used a C8 substrate and retained activity in the YOR180C deletion extract. The C14 substrate comparison tested thioester cleavage by purified MBP-Pte1. These measurements do not identify the yeast catalyst for rearrangement of a C14 diene. |
| pex-access-PEX11 | UniProtKB:Q12462 https://www.uniprot.org/uniprotkb/Q12462/entry; #/primaryAccession, #/genes/0, #/organism/taxonId and #/comments/2/subcellularLocations/0/location | supports | Q12462 identifies Pex11 (also called Pmp27), the PEX11 product at YOL147C in S288C. The entry assigns it to the peroxisomal membrane (SL-0203) and cites PMID:14517338. The assay strains need separate identification. |
| pex-access-PEX25 | UniProtKB:Q02969 https://www.uniprot.org/uniprotkb/Q02969/entry; #/primaryAccession, #/genes/0, #/organism/taxonId and #/comments/2/subcellularLocations/0/location | supports | Q02969 identifies Pex25, the PEX25 product at YPL112C in S288C. The entry assigns it to the peroxisomal membrane (SL-0203) and cites PMID:14517338. The assay strains need separate identification. |
| pex-access-membrane | PMID:14517338 https://pubmed.ncbi.nlm.nih.gov/14517338/; Indexed abstract, first three sentences on YPL112c, YOR193w and Pex11p. | supports | The authors place Pex11, Pex25 and Pex27 at the peroxisomal membrane. Each single deletion enlarged peroxisomes. These observations establish the compartment without specifying the orientation of any pore. |
| pex-access-oxidation | PMID:10931862 https://pubmed.ncbi.nlm.nih.gov/10931862/; Methods on yeast strains and oxidation assays. Figure 3A–B and Results on octanoate. | supports | In the BJ1991 comparison, intact pex11Δ cells gave only a few percent of wild-type octanoate oxidation. Lysates retained about wild-type activity. The authors summed labeled carbon dioxide and water-soluble products. |
| pex-access-chain | PMID:10931862 https://pubmed.ncbi.nlm.nih.gov/10931862/; Figure 5A–B and associated Results on pex11Δ double mutants. | supports | The pex11 deletion reduced oxidation more severely for C8 than for C18:1. In panel B, loss of PAT1 together with PEX11 strongly reduced both signals. Loss of FAA2 together with PEX11 left appreciable oleate oxidation despite low octanoate oxidation. |
| pex-access-activation | PMID:10931862 https://pubmed.ncbi.nlm.nih.gov/10931862/; Figure 6A–B, bars from left to right and figure legend. Results on C8 synthetase activity. | supports | Relative to fox1Δ in each panel, the octanoyl-CoA synthetase signal in pex11Δ was about 14% in cells and 95% in lysates. The faa2Δ control gave about 12% and 4%, respectively. The small intact-cell signal in pex11Δ is close to the negative control. |
| pex-access-scale | PMID:10931862 https://pubmed.ncbi.nlm.nih.gov/10931862/; Methods on enzyme assays, acyl-CoA synthetase paragraph, compared with Figure 6A–B and its legend. | supports | Methods give wild type as the reference. Figure 6 sets fox1Δ to 100% in each panel. The bar estimates use the plotted reference. The two panels cannot give an absolute ratio of activity in lysates to activity in cells. |
| pex-access-immunogold | PMID:10931862 https://pubmed.ncbi.nlm.nih.gov/10931862/; Results on Faa2p localization and Figure 6C with its legend. | supports | The authors detected NH-tagged Faa2 at the peroxisomal membrane by immunogold microscopy in oleate-grown pex11Δ cells. Loss of Pex11 therefore did not displace the tagged enzyme from the membrane. |
| pex-access-truncation | PMID:10931862 https://pubmed.ncbi.nlm.nih.gov/10931862/; Results on Faa2p localization, paragraph leading to Figure 7, and labels pFAA2cyt in Figure 7A–B. | supports | The authors expressed a cytosolic form of Faa2 lacking its peroxisomal targeting signal in wild type, pex11Δ and the pat1Δ pex11Δ double mutant. The horizontal axis identifies the tested fatty acid as C12. |
| pex-access-rescue | PMID:10931862 https://pubmed.ncbi.nlm.nih.gov/10931862/; Figure 7A–B, C12 oxidation, intact cells and lysates. Results on the cytosolic Faa2 comparison. | supports | Cytosolic Faa2 raised C12 oxidation in intact pex11Δ cells from about 23% to 85% of wild type. Both bars for pat1Δ pex11Δ were near 6%. Lysates of both mutants retained substantial activity with or without the construct. |
| pex-access-measure | PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/; Methods, yeast strains on page 9 and octanoate and oleate assays on page 10. Figure 7A–B legend on page 8. | supports | The study used BJ1991 and BY4742 backgrounds. Oxidation of labeled octanoate was scored as labeled carbon dioxide plus acid-soluble products. Figure 7 reports means and standard deviations from at least three technical replicates for the oxidation assays. |
| pex-access-complement | PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/; Figure 3A–B, page 5, Pex11 immunoblot and C8 oxidation. | supports | The plasmid expressing wild-type Pex11 in pex11Δ restored octanoate oxidation close to the wild-type level. The deletion strain without complementation retained about 30% in this comparison. The blot shows the corresponding Pex11 signal in the complemented strain. |
| pex-access-mutants | PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/; Results on octanoate oxidation on page 7 and Figure 7A–B on page 8, strains without the added constructs. | supports | The authors report 32% and 55% residual octanoate oxidation for pex11Δ and pex25Δ, respectively. The double deletion retained 18%, close to the 16% in mdh3Δ. The two equally low readouts need not reflect the same limitation. |
| pex-access-redox | PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/; Figure 7A, page 8, with and without DhPMP47. Results on the malate shuttle bypass on page 7. | supports | Expression of the foreign NAD carrier restored octanoate oxidation close to wild type in mdh3Δ. In the pex11Δ pex25Δ double mutant it increased activity but left a large deficit. A redox limitation alone may not explain the double mutant. |
| pex-access-cytosol | PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/; Figure 7B, page 8, FAA2cyt pairs. Results on cytosolically localized Faa2 on page 7. | supports | Faa2 lacking its peroxisomal targeting signal raised octanoate oxidation in pex11Δ, pex25Δ and the double deletion. Neither wild type nor mdh3Δ showed this increase. These are whole-cell oxidation measurements. They do not identify which solute traverses either protein. |
| pex-access-cdnfig3 | PMID:10931862 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3a5a/2175187/e22c96e711e8/JCB9912062.f3.jpg; Figure 3A–B | context_only | The pex11 deletion gives a low octanoate oxidation bar in intact cells and a bar near wild type in lysates. The reference here is wild type. |
| pex-access-cdnfig5 | PMID:10931862 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3a5a/2175187/38c29c7782ab/JCB9912062.f5.jpg; Figure 5A–B | context_only | The C8 and C18:1 series differ between panels. In panel B, removing PAT1 together with PEX11 impairs oleate oxidation more severely than removing FAA2 together with PEX11. |
| pex-access-cdnfig6ab | PMID:10931862 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3a5a/2175187/3bd9a7df964c/JCB9912062.f6ab.jpg; Figure 6A–B | context_only | The four estimates for pex11Δ and faa2Δ use the fox1Δ bar in each panel. The enzyme assay methods instead name wild type. The graph shows a low residual signal for both mutants in cells and a large difference in lysates. |
| pex-access-cdnfig6c | PMID:10931862 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3a5a/2175187/6993d3ec4ba3/JCB9912062.f6c.jpg; Figure 6C | context_only | Immunogold particles are visible along the organelle boundary. The Results identify the protein as NH-tagged Faa2 in a pex11 deletion strain. The image alone does not resolve membrane sidedness. |
| pex-access-cdnfig7 | PMID:10931862 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3a5a/2175187/3c831fdf13d0/JCB9912062.f7.jpg; Figure 7A–B | context_only | The plot identifies C12 on both axes. The two double mutant bars in panel A sit near 6% whether or not the cells express cytosolic Faa2. Both lysates retain more than three quarters of the wild-type signal. |
| pex-access-pex11-epmc | PMID:10931862 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=PMCID%3APMC2175187&amp;resultType=core&amp;format=json; Europe PMC MED core, pmid, pmcid, doi and title | context_only | PMID:10931862, PMC2175187 and DOI:10.1083/jcb.150.3.489 identify the same yeast study. The index record and the five images supply context for a single article. |
| eci-pair-history | PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/PMC13230783.1.xml; PMC13230783.1, Supplementary Data 17, row 3851, ECI1 and DCI1, columns E–H. Workbook SHA-256 60d5afd226dad2cc2bba49b9c508f04e7803b915266089a11c9dc8010402e689 | supports | The historical map attributes this pair to Uetz-screen. The Ito-core, CCSB-YI1 and YeRI columns are false. These flags record inclusion in each map. They do not count how often a pair failed an assay. |
| eci-pair-test | DOI:10.1038/s41467-026-70942-x https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM11_ESM.xlsx; Supplementary_Data_10, A3981:H3981 and A9312:H9312, fusion identities, source and result. | supports | The Lit-BM-17 and Uetz-screen rows both score the pair negative. Both list Eci1 as the activation domain fusion (2035) and Dci1 as the DNA binding domain fusion (785). The two labels give neither a reciprocal test nor evidence of independent replication. |
| eci-pair-control | DOI:10.1038/s41467-026-70942-x https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM11_ESM.xlsx; Supplementary_Data_10, A3084:H3084, I3D-exp-17 entry. | supports | The Eci1 self-pair scored negative with clone 2035 on both sides. The same assay can miss an association seen in a structure. |
| eci-pair-sensitivity | PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/PMC13230783.1.xml; Results on experimental assessment of yeast interactions, Fig. 1d and the paragraph on the sensitivity of YeRI. Methods on pairwise tests of biophysical maps. | supports | The authors report that Y2H-v4 recovered 22% of the positive reference pairs. They distinguish assay sensitivity from the additional sampling losses of a screen. A negative result in this assay leaves open whether a pair associates in yeast. |
| eci-pair-hexamer | PMID:40376748 https://doi.org/10.1242/jcs.263890; Figure 4 and Results on Eci1 bound to Pex5. Model building and data availability for PDB 9FGZ. | supports | The cryo-EM reconstruction resolves six Eci1 subunits. This independent observation of Eci1 assembly limits the interpretation of the negative self-pair test. The reconstruction does not establish a mixed Eci1 and Dci1 complex. |
| eci-pair-import | PMID:40376748 https://doi.org/10.1242/jcs.263890; Figure 1C and Discussion on targeting of Eci1 with its terminal signal masked. | supports | Residual targeting in the absence of Dci1 argues against an obligatory route through Dci1 for this reporter. A change in total reporter signal accompanies the change in overlap. The experiment does not measure transport of a complex. |
| eci-pair-clones | PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/PMC13230783.1.xml; PMC13230783.1, Supplementary Data 15, rows 1094 and 2449, columns A–E. Workbook SHA-256 785e05c53b1efb7f8912a103f5d6d58ab759fae8db14e933e2b28784cc0799e0 | supports | The FLEXGene entries for YLR284C and YOR180C are DQ333011 and AY558432, respectively. Both have flags for screening in each role. These flags do not specify the orientation used for this pair. |
| eci-pair-eci | UniProtKB:Q05871 https://rest.uniprot.org/uniprotkb/Q05871.json; #/sequence/value and #/genes/0. Compare ENA DQ333011.1, gene 1..843, clone FLH114306.01X. Record SHA-256 8bb50c7118d3b61df712fe3ad3ccb5d9f49998aec2dfa3ad3148e3fb87afeece | supports | I translated the annotated ECI1 interval of the synthetic entry clone. All 280 residues before the stop match the reviewed YLR284C protein. The entry has a gene feature without a separate CDS translation. The match concerns the insert, leaving fusion expression untested. |
| eci-pair-dci | UniProtKB:Q08558 https://rest.uniprot.org/uniprotkb/Q08558.json; #/sequence/value and #/genes/0. Compare ENA AY558432.1, CDS 1..816, clone FLH111491.01X, AAS56758.1. Record SHA-256 87b5ab41401140069d4f9bb2b242d8c3d8555d71bf87290beb99be5dabaabf2e | supports | The 271 residues of the deposited YOR180C translation match the reviewed Dci1 sequence. This identifies the entry clone independently of the alias ECI2. It does not show how the DNA binding domain fusion folded in the assay. |
| eci-pair-SD11 | PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM12_ESM.xlsx; Supplementary_Data_11, pair columns C and D | context_only | The worksheet has entries involving the individual proteins but no score for YLR284C paired with YOR180C in either mammalian assay. I treated that as missing coverage. |
| eci-pair-SD14 | PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM15_ESM.xlsx; Supplementary_Data_14, rows 3139 and 10567 | context_only | The Eci1 self-pair appears in the structural set. The Eci1 and Dci1 pair appears in the earlier two-hybrid union. Membership here does not constitute a new positive retest. |
| eci-pair-SD15 | PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM16_ESM.xlsx; Supplementary_Data_15, rows 1094 and 2449 | context_only | Both clones have screening flags in both roles. The listed accessions identify the entry clones and cannot establish expression in individual wells. |
| eci-pair-SD16 | PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM17_ESM.xlsx; Supplementary_Data_16, columns A and B | context_only | The manual growth table has no score for this pair in either orientation. I used the separate pairwise workbook for the negative call. |
| eci-pair-SD17 | PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM18_ESM.xlsx; Supplementary_Data_17, row 3851 | context_only | The Eci1 and Dci1 row marks Uetz-screen alone among the four systematic maps. This explains one source label in the retest workbook. |
| eci-pair-DQ333011 | ENA https://www.ebi.ac.uk/ena/browser/api/embl/DQ333011; DQ333011.1, ECI1 gene feature and sequence | context_only | Translation of the deposited 843-base interval gives the 280 residues of Q05871 followed by a stop. The record describes a synthetic clone. |
| eci-pair-AY558432 | ENA https://www.ebi.ac.uk/ena/browser/api/embl/AY558432; AY558432.1, YOR180C CDS and translation AAS56758.1 | context_only | The deposited 816-base interval and the stated translation agree with all 271 residues of Q08558. |
| eci-matrix-design | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; Figure 1G–J, Appendix Table S1 p. 9, proteomics methods and data availability. PXD057245, txt/summary.txt, lines 14–25 and 38–49. | supports | The matrix and intermembrane space probes each had four wild-type samples per background, with four controls lacking APEX. S1_WT denotes W303 and S2_WT denotes MR6. The investigators digested captured proteins. A recovered peptide need not contain the labeling site. |
| eci-matrix-method | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; Proteomics data processing and analysis. Compare PXD057245, txt/parameters.txt and txt/evidence.txt, MS/MS count and PEP. | supports | The authors applied a 1% false discovery rate and allowed matching between runs. For a separate sensitivity check, I required a positive spectrum count and a posterior error probability of at most 0.01 in an individual evidence row for that peptide and sample. I counted each sequence once per sample. |
| eci-matrix-eciseq | DOI:10.1016/j.celrep.2017.06.014 https://doi.org/10.1016/j.celrep.2017.06.014; Table S1, Results - Summary of Study, column H, especially rows 4573 and 6100. Compare PXD057245, txt/peptides.txt lines 1542 and 1694. | supports | Among 6,851 protein sequences, the two peptides match only Eci1, at residues 247–257 and 78–92 respectively. This holds even when treating leucine and isoleucine as indistinguishable. Neither sequence occurs in Dci1. The survey lists neither protein in its high-confidence mitochondrial set. |
| eci-matrix-eci | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; Data availability, PXD057245, txt.zip, txt/evidence.txt, lines 29929–29932, 29938–29941, 33523 and 33526. Compare peptides.txt lines 1542 and 1694. | supports | All eight wild-type matrix samples had a counted spectrum for Eci1 residues 247–257. Six passed the additional probability cutoff. The exceptions were W303 replicate 1 and MR6 replicate 4. Residues 78–92 gave a spectrum in MR6 intermembrane space replicate 3 and a match without a counted spectrum in replicate 2. |
| eci-matrix-ecilfq | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; Data availability, PXD057245, txt.zip, txt/proteinGroups.txt, line 1867, Identification type and LFQ intensity. Compare S1_WT and S2_WT with S2_atp6. | supports | The two Eci1 peptides yielded no identification in any wild-type control without a probe. All wild-type LFQ values for Eci1 are zero. Only two mutant intermembrane space samples have nonzero values. An identification alone does not measure enrichment. |
| eci-matrix-ev1 | DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, Normalized signal sum, columns A–D and the eight comparison sheets. | supports | The workbook includes Tes1 and Idp3 at rows 881 and 1098 of the normalized signal table. Eci1 and Dci1 have no entry there or in any comparison sheet. Their omission gives no estimate of mitochondrial abundance. |
| eci-matrix-idpseq | DOI:10.1016/j.celrep.2017.06.014 https://doi.org/10.1016/j.celrep.2017.06.014; Table S1, Results - Summary of Study, column H, rows 1013, 4458 and 5297. Compare PXD057245, txt/peptides.txt lines 14894 and 24387. | supports | Idp3 residues 250–260 also occur in Idp2. The corresponding Idp1 sequence differs only by an isoleucine in place of leucine. In contrast, residues 387–402 match only Idp3 among 6,851 sequences even with leucine and isoleucine treated alike. |
| eci-matrix-idp | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; Data availability, PXD057245, txt.zip, txt/peptides.txt, group 1626, Proteins, Unique (Proteins) and Identification type. Compare lines 14894 and 24387. | supports | Seven sequences in the Idp3 group have at least one wild-type matrix MS/MS call. Only one distinguishes Idp3 in the reference comparison. Line 14894 lists P53982 alone but marks the peptide as nonunique. Line 24387 lists the distinguishing sequence. |
| eci-matrix-idpcalls | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; Data availability, PXD057245, txt.zip, txt/evidence.txt, lines 451394–451398, 451404–451407 and 451410. Compare peptides.txt line 24387. | supports | The distinguishing Idp3 peptide passed the individual cutoff in all four W303 matrix samples, three MR6 matrix samples and MR6 controls 1 and 2 without a probe. The remaining matrix sample, MR6 replicate 3, had a match without a counted spectrum. |
| eci-matrix-idpquant | DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, MR6 IMS - MR6 Su9, rows 10 and 406, and MR6 Matrix - MR6 mock, row 258, column E. | supports | The MR6 log2 differences for intermembrane space minus matrix are −1.891 for Idp3 and −5.002 for Tes1. For Idp3 the matrix minus control difference is +1.567. These values describe protein groups. They do not measure the contribution of the single distinguishing Idp3 peptide. |
| eci-matrix-tesseq | DOI:10.1016/j.celrep.2017.06.014 https://doi.org/10.1016/j.celrep.2017.06.014; Table S1, Results - Summary of Study, column H, row 3697 and the remaining protein sequences. Compare PXD057245, txt/peptides.txt group 1296. | supports | Each of the 25 peptide sequences assigned to Tes1 matches only the Tes1 row among 6,851 protein sequences. Treating isoleucine and leucine as indistinguishable gives the same result. |
| eci-matrix-tespairs | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; Data availability, PXD057245, txt.zip, txt/evidence.txt, lines 66643, 107396, 107400, 383790–383791, 383796–383797 and 560147–560148. Compare peptides.txt lines 3484, 5759, 20719 and 30136. | supports | Seven wild-type matrix assignments labeled By MS/MS in the peptide table have zero counted spectra in the corresponding evidence rows. They span four sequences. Each of the seven sample and sequence pairs includes a MULTI-MATCH-MSMS row. |
| eci-matrix-tescounts | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; Data availability, PXD057245, txt.zip, txt/evidence.txt, Peptide IDs linked to group 1296 in peptides.txt. Compare MS/MS count and PEP by experiment with proteinGroups.txt line 1298. | supports | Requiring a positive spectrum count gives 10, 11, 10 and 11 distinct Tes1 sequences in W303 matrix samples and 15, 16, 15 and 19 in MR6. Applying the individual probability cutoff as well leaves 9, 9, 7 and 7 in W303 and 13, 13, 10 and 17 in MR6. |
| eci-matrix-member | PRIDE:PXD057245 https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/05/PXD057245/txt.zip; txt/evidence.txt, 569,519 data rows. The snapshot digest covers the archived member including its local header. The expanded table has SHA-256 384c00e5924a36328cb77ad4dfd2d72be5f579ea1efe6cb75bd067b7fd2ca68f. | context_only | I linked 1,051 entries to 55 peptide rows from the Eci1, Idp3 and Tes1 groups by evidence ID, peptide ID, experiment and raw file. The counts refer to the deposited search. I did not reinterpret the raw spectra. |
| fao-balance-19630 | RHEA:19630 https://www.rhea-db.org/rhea/19630; Rhea 142 RDF, master 19629, direction 19630, substrates 19629_L, products 19629_R. Check rh:contains1, rh:compound, accessions, formulas and charges. | supports | The oxidative direction consumes one isocitrate and one NADP and gives one each of 2-oxoglutarate, carbon dioxide and NADPH. The listed ionic forms balance without a free proton. |
| fao-balance-44921 | RHEA:44921 https://www.rhea-db.org/rhea/44921; Rhea 142 RDF, master 44920, direction 44921, substrates 44920_L, products 44920_R. Check rh:contains1, rh:compound, accessions, formulas and charges. | supports | The C22 reaction reduces the 2E,4Z system to a 3E bond with one NADPH and one proton. It retains the five more distant double bonds. The two nicotinamide forms cancel when this equation is paired with one turnover of RHEA:19630. |
| fao-balance-45245 | RHEA:45245 https://www.rhea-db.org/rhea/45245; Rhea 142 RDF, master 45244, direction 45245, substrates 45244_L, products 45244_R. Check rh:contains1, rh:compound, accessions, formulas and charges. | supports | The C8 diene changes from 3E,5Z to 2E,4E. Both sides carry one octadienoyl thioester. The product is CHEBI:62243 and differs from the monoene in the other two C8 equations. |
| fao-balance-46045 | RHEA:46045 https://www.rhea-db.org/rhea/46045; Rhea 142 RDF, master 46044, direction 46045, substrates 46044_L, products 46044_R. Check rh:contains1, rh:compound, accessions, formulas and charges. | supports | One 3Z octenoyl thioester gives one 2E octenoyl thioester. The product CHEBI:62242 is shared with the trans substrate reaction. |
| fao-balance-47466 | RHEA:47466 https://www.rhea-db.org/rhea/47466; Rhea 142 RDF, master 47464, direction 47466, substrates 47464_R, products 47464_L. Check rh:contains1, rh:compound, accessions, formulas and charges. | supports | The direction runs from the right side of master 47464 to its left. One 2E,5Z C14 ester gives one 3E,5Z ester. The product CHEBI:71586 can enter either modeled exit. |
| fao-balance-47470 | RHEA:47470 https://www.rhea-db.org/rhea/47470; Rhea 142 RDF, master 47468, direction 47470, substrates 47468_R, products 47468_L. Check rh:contains1, rh:compound, accessions, formulas and charges. | supports | The 3E,5Z C14 thioester rearranges to one 2E,4E C14 thioester. This direction uses the same substrate as RHEA:55045 but retains the thioester bond. |
| fao-balance-47473 | RHEA:47473 https://www.rhea-db.org/rhea/47473; Rhea 142 RDF, master 47472, direction 47473, substrates 47472_L, products 47472_R. Check rh:contains1, rh:compound, accessions, formulas and charges. | supports | The C14 reduction consumes one 2E,4E thioester, one NADPH and one proton. It gives one 3E monoene thioester and one NADP. Canceling the two cofactor forms against RHEA:19630 leaves a net proton input. |
| fao-balance-47477 | RHEA:47477 https://www.rhea-db.org/rhea/47477; Rhea 142 RDF, master 47476, direction 47477, substrates 47476_L, products 47476_R. Check rh:contains1, rh:compound, accessions, formulas and charges. | supports | The 3E to 2E return rearranges one C14 monoene. Both chemical forms carry charge −4. Neither a proton nor a second NADPH is needed in this equation. |
| fao-balance-49853 | RHEA:49853 https://www.rhea-db.org/rhea/49853; Rhea 142 RDF, master 49852, direction 49853, substrates 49852_L, products 49852_R. Check rh:contains1, rh:compound, accessions, formulas and charges. | supports | One 3E octenoyl thioester gives one 2E octenoyl thioester. This direction and RHEA:46045 have the same product and differ in substrate geometry. |
| fao-balance-55045 | RHEA:55045 https://www.rhea-db.org/rhea/55045; Rhea 142 RDF, master 55044, direction 55045, substrates 55044_L, products 55044_R. Check rh:contains1, rh:compound, accessions, formulas and charges. | supports | One 3E,5Z C14 ester consumes one water and gives a fatty acid anion, free CoA and a proton. The NADPH requirement of reduction is absent from this route. |
| perox-atp-identity | UniProtKB:P18239 https://rest.uniprot.org/uniprotkb/stream?query=taxonomy_id%3A559292+AND+reviewed%3Atrue&amp;format=json&amp;fields=accession%2Cprotein_name%2Cxref_sgd%2Ccc_cofactor%2Corganism_id%2Ccc_caution; Reviewed S288C proteome 2026_03, results[477], primaryAccession, organism, proteinDescription and uniProtKBCrossReferences[0]. | supports | P18239 is ADP/ATP translocase 2 in S. cerevisiae S288C (taxon 559292). The entry links the protein to PET9 at SGD S000000126. The reference sequence and the BJ1991 assay background have distinct scopes. |
| perox-atp-mode | GO:0005471 https://amigo.geneontology.org/amigo/term/GO:0005471; Gene Ontology release 2026-07-26, GO:0005471, rdfs:label and IAO:0000115. | supports | The ATP:ADP antiporter exchanges one external ATP for one internal ADP. The definition gives the same two nucleotides on opposite sides after transport. It does not specify a membrane or a carrier. |
| perox-atp-general | GO:0000295 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0000295; QuickGO, results[0], definition and aspect. Compare GO:0005471. | supports | The broader transporter activity covers movement of adenine nucleotides across a membrane. Its definition permits ATP transport without specifying the counter-substrate. |
| perox-atp-background | PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml; PMC8807639, Methods, Yeast Strains, s4-1. Compare Figures 1–3. | supports | BJ1991 was the parent for the ANT1 deletion, the PXA1 and PXA2 double deletion and the triple deletion. The two PXA genes were removed together in the ATP uptake comparisons. |
| perox-atp-membrane | PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml; PMC8807639, s4-4, gradient fractions and marker activities. Figure 2 legend, substrate and replicates. | supports | The authors assayed peroxisomal 3-hydroxyacyl-CoA dehydrogenase and mitochondrial fumarase across gradients. They took fractions 2–4 and reconstituted membranes. Three independent experiments measured labeled ATP uptake with different preloads. |
| perox-atp-empty | PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml; PMC8807639, s2-2, first uptake comparison and Figure 2A, no internal adenine nucleotide. | supports | Vesicles from wild type and ant1Δ took up small amounts of ATP without a preloaded nucleotide. The authors report no uptake under this condition after removal of both Pxa proteins, with or without Ant1. |
| perox-atp-emptytest | DOI:10.3389/fcell.2021.788921 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/Table1.XLSX; Blad1, Figure 2A, D20, E20, F21 and their reciprocal cells. Test key in row 6. | supports | Without a preload the wild-type comparison with ant1Δ gave P = 0.3739. Removing the Pxa pair reduced uptake in wild type (P &lt; 0.01) and in ant1Δ (P &lt; 0.001). The authors used two-tailed unpaired tests. |
| perox-atp-preloads | PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml; PMC8807639, s2-2, Figure 2B and C. See also the opening comparison in s2-4. | supports | The triple deletion retained about 20% of wild-type ATP uptake with ADP inside and almost none with AMP inside. With ADP, ant1Δ retained about 45%. Removing the Pxa pair alone left uptake close to wild type with either preload. |
| perox-atp-pretests | DOI:10.3389/fcell.2021.788921 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/Table1.XLSX; Blad1, Figure 2B and C, E27, F28, E34 and F35. Compare rows 29–30 and 36–37. | supports | With AMP or ADP inside, removing the Pxa pair alone gave P = 0.1302 and 0.2746 relative to wild type. Removing the pair in ant1Δ gave P &lt; 0.001 and P &lt; 0.0001 relative to ant1Δ, respectively. |
| perox-atp-pools | PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml; PMC8807639, s2-3, relative ATP levels, Figure 3A and B, peroxisomal and cytosolic reporters. | supports | The peroxisomal ATP signal fell further in the triple deletion than in ant1Δ. The Pxa double deletion resembled wild type. Cytosolic signals were similar. Mutant reporters lacking ATP affinity controlled for background fluorescence. |
| perox-atp-pooltests | DOI:10.3389/fcell.2021.788921 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/Table1.XLSX; Blad1, Figure 3A and B, D43, F45, D50 and F52. See reciprocal comparisons. | supports | The peroxisomal ATP comparison between ant1Δ and the triple deletion gave P &lt; 0.0001. The corresponding cytosolic comparison gave P = 0.6906. For the Pxa double deletion versus wild type the values were 0.2872 and 0.8694. |
| perox-atp-split | PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml; PMC8807639, Results s2-4, Methods s4-7 and Figure 4 legend, reporter and colocalization controls. | supports | The authors report that the C-terminal GFP fragment on Aac2 reconstituted punctate fluorescence with the peroxisomal partner in wild-type yeast. The signal overlapped RFP-PTS1. Ant1 gave puncta. Aac1, Aac3 and Sco2 gave no detectable signal in this assay. |
| perox-atp-shift | PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml; PMC8807639, Results s2-5 and Figure 5 legend, proportion of cells displaying puncta. Methods s4-8, tagged constructs. | supports | Adding an N-terminal mitochondrial targeting signal to tagged Aac2 reduced the fraction of cells with peroxisomal puncta from about 15% to 2–3%. The denominator was cells scored, not molecules of Aac2. |
| perox-atp-genomic | PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml; PMC8807639, Methods s4-8, genomic targeting change. Results s2-5 and Figure 6A legend. | supports | The genomic construct combined an N-terminal targeting signal with the NOP1 promoter. The authors compared each modified strain with its own parent. They could not recover a viable AAC2 deletion in the strain lacking Ant1 and both Pxa proteins. |
| perox-atp-rates | PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml; PMC8807639, Results s2-5, genomic targeting comparison and Figure 6A legend. | supports | The authors report lower mean oxidation of labeled octanoate after the targeting change in wild type, ant1Δ and the triple deletion. The oxidation panel used oleate-grown cells and 5–14 independent experiments. |
| perox-atp-ratetest | DOI:10.3389/fcell.2021.788921 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/Table1.XLSX; Blad1, Figure 6A. Compare D58 with C59, F60 with E61 and H62 with G63. See the test key in row 6. | supports | For octanoate oxidation, the within-background comparisons with the targeting construct gave P &lt; 0.01 in wild type, P = 0.1074 in ant1Δ and P &lt; 0.05 in the triple deletion. The direction of the means alone overstates the evidence in ant1Δ. |
| perox-atp-reporter | PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml; PMC8807639, last paragraph of s2-5, Figure 6B and C legend. Compare the oxidation assay in Figure 6A. | supports | Peroxisomal ATP decreased significantly with targeted Aac2 in ant1Δ. The decrease in wild type did not reach significance. The authors omitted the triple deletion from this ATP comparison because the peroxisomal reporter was near its detection limit. |
| perox-atp-reporttest | DOI:10.3389/fcell.2021.788921 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/Table1.XLSX; Blad1, Figure 6B and C, E68, F69, E74 and F75 and their reciprocal cells. | supports | The targeting change gave P = 0.0887 in wild type and P &lt; 0.05 in ant1Δ for the peroxisomal signal. The cytosolic comparisons gave P = 0.6237 and P = 0.4864, respectively. |
| perox-atp-substrate | PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml; PMC8807639, s2-1, Figure 1A and B, comparison with faa2Δ and fox1Δ. | supports | The authors place ATP-dependent activation of free octanoate inside peroxisomes. Cells lacking Faa2 or the first oxidase lost detectable octanoate oxidation. This assay follows fatty acid oxidation rather than transport of ATP itself. |
| perox-atp-condition | PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml; PMC8807639, Discussion, Aac2 localization and the residual activity with ADP. Compare s2-4 and s2-5. | supports | The authors propose that some Aac2, a mitochondrial ATP/ADP carrier, reaches peroxisomes and accounts for residual exchange. The uptake experiment used a membrane fraction. The localization experiment used a split reporter. |

## Limits And Additional Notes

- The upstream assay used yeast lysate plus a rat reporter and did not resolve the individual endogenous isomerase.
- The 3,5 intermediate was inferred through the coupled assay. The A300 measurement is a conjugated-diene readout and does not independently identify all five double-bond geometries.
- The rumenic-acid PHA reporter samples a differently configured C12 branch and does not quantify C20 native flux.
- The historical Sps19 product-geometry and Eci1 preparation limitations remain in force.
- The 1994 mitochondrial experiment did not measure the location of full-length wild-type Faa2 in intact cells. The 1996 full-length localization experiment used an N-terminal tag under an oleate-inducible promoter.
- The LoQAtE Faa2 fusion places GFP after the protein’s native C terminus. The 1996 extra-lysine control establishes sensitivity to one specific C-terminal extension. A matched comparison is needed to establish the effect of GFP on Faa2 targeting.
- The fluorescence baseline was below threshold, so the stress calls do not establish redistribution. Localization of the untagged protein or its catalytic activity under those conditions was not measured.
- The 1999 Gurvitz publisher PDF was inspected directly. The Geisbrecht, Yang, Dmochowska and Karpichev comparisons in the earlier review use their indexed abstracts. The latter do not support a complete comparison of reporter designs or strain backgrounds.
- The BJ1991 Table III percentages describe one colony count comparison. They do not measure metabolic flux or identify the native diene isomerase.
- The yeast trans/trans reductase assay distinguishes double-bond position. It does not determine product geometry or directly test the 2E,4Z substrate. Tag placement and sequence differences also constrain comparison of Eci1 and Sps19 preparations.
- The cofactor survey, receptor assays and homology model do not establish the number of FAD molecules bound to Pox1. A Fat1 topology study examined the plasma membrane. Hydrolysis during long-chain entry does not identify Tes1 as the import hydrolase.
- The mitochondrial Pot1 screen lacked a separate biochemical confirmation for that row. Fractionation, tagged reporters and enzyme assays have different spatial resolution. The corrected Table S1 and the LoQAtE workbook represent one screen.
- The thiolase substrate proposal is supported at indexed abstract scope and by inspection of the unliganded structure. The construct descriptions for Fox2 and Fat1 and the Faa1 kinetic summaries contain internal differences recorded at the affected edges.
- The Pex3 comparison reports whole-cell responses to organelle loss. It does not show direct binding of Pex3 to these proteins. The FOX2 response met a nominal P value criterion but fell below the enrichment fold-change threshold. The Pex3 deletion blot and the software caveat control interpretation of the apparent residual Pex3 ratio.
- The three technical repeats in each Eci1 reporter comparison in PMID 40376748 represent one experiment. The two conditions in the absolute proteome study differ from the acetate deletion series. Neither the total copy numbers nor the relative abundance ratios measure import rates or physical stoichiometry.
- The PAS10 comparison is stated in the paper. The displayed Faa2 protection assay tests a terminal extension instead. The older reports of Eci1 receptor dependence remain at abstract scope.
- The W303 and UTL-7A comparisons differ in strain, culture conditions and fractionation. They agree on loss of thiolase import in the absence of both co-receptors. The individual contributions in unperturbed cells remain unknown.
- One Pex21 annotation reverses the end of the cargo signal. The coordinates identify the N terminus of Pot1 and the C-terminal segment of Pex21. The peptide, deleted receptor and co-receptor fragment do not establish intact protein import or native subunit counts.
- The Pex39 comparisons distinguish whole-cell ratios, band distributions and tagged cargo images. Pex18 lacks a summary test in Supplementary Table 3. A decrease in Pex7 does not demonstrate that abundance alone explains the Pot1 phenotype.
- The soluble and sedimented fractions can mix during cell disruption. Pex5, Tes1 and Faa3 served as compartment markers. Pex7 has no complete organelle map in that survey.
- The earlier fractionation study grouped matrix and inner membrane proteins. Its separate import assay localized radiolabeled Tes1 in isolated wild-type mitochondria of uncertain strain origin. The new cellular labeling provides separate evidence for a matrix pool. None of these observations locates diene hydrolysis.
- The Tes1 pure-to-crude summary labels the dispersion SEM. The reported value matches the sample standard deviation of the four replicate log2 ratios. No significance test or fraction of total cellular protein is inferred.
- The evidence for PMID 1447211, PMID 7628449 and PMID 8196651 in this revision comes from indexed abstracts. The reference identifiers map to S288C. The genetic backgrounds in the experiments differ. Numerical estimates read from plots are approximate.
- The 2017 Results and Figure 2E disagree about the fluorescent tag on the oxidation rescue construct. The record retains the mCh label for that panel. The GFP growth and localization experiments have separate evidence. Octanoate turnover after growth on oleate measures a different substrate from the 2026 oleate assay.
- Technical replicates do not measure variation across independent cultures. The ratio of C16 carnitine derivatives and the amount of hydroxy-C18:1 carnitine are indirect readouts. Rescue with a foreign carrier cannot establish native cofactor transport, direct transfer between enzymes or the fraction of flux through either shuttle.
- The reporter workbook, article and deposited search data describe the same measurements. The MaxQuant versions differ between the article and archive. The raw spectra were not reprocessed and the transformation of LFQ intensities to workbook values was not reconstructed. Missing intensities do not establish protein absence.
- Chapter III of the dissertation is a submitted manuscript. Its Methods and Figure 2 legend give BJ1991 and its Results give BJ1999. The H11:1 percentages in the text exceed the plotted values. Both comparisons indicate the same direction. The discrepancy precludes a single quantitative estimate.
- The journal article credits earlier work by the dissertation group. The two accounts cannot be assumed to be independent replications. The article shows a rescue with plant AtDCI1. The dissertation describes a separate yeast DCI1 rescue without a figure.
- A small residual saturated peak in the double mutant differs from the reported loss of detectable signal in the single mutant. Poor incorporation of the 4E hydroxy product limits comparison of the branches. Polymer amount and composition cannot establish native metabolic flux.
- The reported C20 positional shift in the eci1 deletion has no displayed trace. The figure starting with the 3,5 substrate uses another strain and addresses the next step. Negative results for shorter substrates and tagged proteins have limited scope.
- Yeast-GEM has no hydrolysis exit for the modeled 3E,5Z C14 diene and no direct hydration exit for its 2E,4E product. Equal steady-state flux in the modeled sequence cannot quantify these alternatives in cells.
- The C12 product name conflicts with CHEBI:28002. In the C14 hydration branch, s_2913 is named as R but points to a 3S structure. The downstream monoene hydration product s_0054 is named as S. These assignments cannot support the yeast 3R product.
- The C14 precursor s_2901 has a name and formula with no direct ChEBI link. The model changes the ionization state of the thioester at r_2300. Its four protons do not occur in the equation written with both acyl-CoA species at charge −4.
- The thioesterase assay measured released CoA. The medium fraction contained impurities. The data support a C14 hydrolysis route without resolving the exact geometry of the physiological acid or the preceding positional shift.
- Yeast Dci1 has no assigned rearrangement edge. The review and the two model versions share evidence. The Rhea citations for the positional shifts and hydrolysis describe work in other organisms.
- Both Northern panels compare wild type and a double deletion. Similar controls across the two papers do not establish separate biological replicates. The DCI1 probe sequence served as a competitor. The ECI1 sequence carried the label.
- The report for the two open reading frames states that the induction data are not shown. Neither the promoter motif nor a shift in crude extract proves in vivo promoter occupancy or a change in enzyme concentration.
- The Oulu text was inspected as selected PDF passages. Its C20 method and the C6 substrate named in the 1998 results disagree. No independent C20 exclusion follows. The comparison with Y148A is described as unpublished.
- The structural papers were assessed from their abstracts and the relevant 4ZDB deposit. The bound analogue, the Glu158 substitution and the ScECI2 name do not establish Dci1 activity. The 4ZDB construct differs from the yeast reference.
- The 2001 result was available as an indexed abstract. The 2005 paper discusses the earlier clearing assay and reports its own plate comparison in Figure 3. The mechanism underlying the difference between colony clearing and polymer production remains uncertain.
- Figure 5 shows H12:1 near 9 mol% for eci1Δ sps19Δ while section 3.2 gives 5.0 mol%. Both indicate detection. The interpretation uses no exact percentage for this mutant.
- The eci1Δ dci1Δ strain received a different reporter vector from the single mutants. The residual polymer could contain carbon from endogenous lipids. Total polymer abundance and monomer mole fractions answer different questions.
- A double bond at position 4 makes a hydroxy intermediate a poor substrate for the reporter. The polymer can underrepresent the direct hydration branch. H12:1 alone cannot assign the position or geometry of the double bond.
- The second proposed Eci1 reaction depends on survival of a 5E bond until chain cleavage. No experiment here directly traced transfer of a 3E C10 product from Pot1 to Eci1. The C10 assay comes from the BRENDA extraction. The accessible article abstract describes the structural study. I could not verify the original kinetic table or the exact sequence of the assay preparation. The displayed units in BRENDA require clarification.
- The wild type label in BRENDA does not resolve the sequence of the C10 assay preparation. The deposited F268A and helix-10 deletion proteins both carry Ile25. In the deletion construct the sequence includes Phe268 even though coordinates stop at 267.
- In 4ZDC the acyl chain is modeled at partial occupancy in two of three sites. Chain B lacks the atoms needed for the comparison. The remote acetoacetyl group in 4ZDB illustrates a different pose. The structures cannot reveal a proton trajectory.
- M-CSA entry 499 depicts a cis C12 monoene and a proposed enolate. Neither the intermediate nor the identity of the proton delivered to C4 was directly established for the trans-3 substrate series.
- The isomerase and Fox2 assays used separate preparations. Matching the C10 product and substrate leaves the in vivo flux, transfer between enzymes and the contribution of Pot1 unresolved.
- Rhea 142 links 46045 to 45902, whose equation runs in the opposite direction. The explicit 46045 sides, ChEBI identities and the cis-3 assay agree on the forward shift. Do not infer its direction from that parent link.
- The two activity values refer to separately prepared MBP fusions. One report uses the mass of Ylr284C and the other gives units per mg of protein. The measurements do not rank cis and trans substrates.
- The substrate name in the C8 diene assay does not supply an explicit configuration at C3. The reported zero for the Yor180c fusion has a detection limit. The deletion comparison cannot exclude a contribution from Dci1 on other chain lengths.
- The C8 reduction equation 84584 is preliminary in Rhea 142. The link to the approved generic Sps19 reaction remains conditional. Neither transfer to Fox2 nor the relative use of hydration and reduction was measured here.
- The isolated His6-tagged carrier and mixed membranes represent different preparations. The residual uptake without a counter-substrate in the deletion series cannot exclude unidirectional transport by purified Ant1.
- The GFP and yellow fluorescent reporters gave opposite signs for the pH gradient. The two Yeast-GEM reactions each export one proton. Using the encoded species charges gives a net peroxisomal change of −2 with ADP and −3 with AMP, inconsistent with electrically neutral hetero-exchange. The graph does not assign a proton coefficient or direction.
- Three papers were checked through their indexed abstracts for the intact-cell and lysate comparison, proton coupling and opposing pH measurements. Construct details outside the abstracts remain unverified here.
- The ATP reporter axes and emission settings give 527/475 nm, whereas the subtraction text gives 572/475 nm. The supplementary worksheet records two-tailed comparisons. It does not supply the underlying ratios or raw rates.
- The two membrane preloads are alternative conditions. The reported 30% residual ATP uptake with AMP inside and 30% residual cellular octanoate oxidation have different denominators. The similarity does not establish a transfer yield.
- Alkaline hydrolysis preceded chromatography. The mobility of the C22:7 acid cannot identify the original CoA ester, prove all double bond geometries or establish which protein reduced it.
- The reference sequence belongs to S288C. The BJ1991 deletion series, NH-tagged reporter, purified histidine-tagged enzyme, targeting constructs and multicopy rescue have different genetic and expression contexts. The mixed organelle pellet alone cannot localize the protein to the matrix.
- The later complementation paper reuses the yeast kinetic values from the purified enzyme study. These tables count as one series of measurements. The reverse assay does not establish the net direction in living cells.
- Yeast-GEM uses generic isocitrate in r_0661. Its peroxisomal NADPH balance constrains model flux through two reductase reactions. The model supplies no direct measurement of C22 reduction, a dedicated carrier or a transfer from Idp3 to Sps19.
- The independent isozyme assignment and the comparison of viability and growth were checked against the indexed abstracts of PMID:9452501 and PMID:9920883. Experimental detail beyond those abstracts remains unverified.
- The explicit 3-trans-5-cis name in the C8 synthesis refers to a minor product during preparation of the 2,5 diene. The separate preparation and the yeast experiment use a shorter name. The inference concerns nomenclature. Neither chromatographic comparison establishes the stereochemical purity of the yeast assay stock.
- The two method comparisons used the text of the original articles available through the web index. The new checksums identify selected passages. The earlier abstract records remain separate.
- I used the indexed abstracts for the two early enzyme papers. The Npy1 localization experiment used a fluorescent fusion. The reviewed protein entry cites that study, so the annotation adds no independent localization experiment.
- The 2016 PXN figure reports technical triplicates. Its legend assigns lanes 3 and 7 the same genotype and construct. I did not infer equal carrier expression or complete loss of rescue. I treated bar heights as estimates.
- The two studies introduced carriers from Arabidopsis and Debaryomyces into Saccharomyces. They leave the native NAD⁺ import route and the counter-substrate in living yeast unresolved. The liposome assay follows labeled AMP in the reciprocal direction.
- The genetic comparisons cannot assign the hydrolyzed NADH specifically to Fox2. The support for in vivo turnover in the peroxisome is indirect. The proposed magnesium stoichiometry in UniProt comes from similarity.
- The Shani and Valle assertions use the indexed abstract. Coimmunoprecipitation and asymmetric stability support association. They do not establish transport by either protein alone.
- The Pxa1 fragment tag is V5 in the Results and HA in Figure 4. The yeast two-hybrid and pull-down assays tested fragments, whereas the W303.1A comparison used full-length Pxa2. Defects in growth do not measure substrate translocation.
- The C14 CoA tracer showed free label in an organellar fraction. Figure 4A reports five experiments with standard errors and Figure 4B two with standard deviations. Neither panel localizes the cleavage event or assigns intrinsic thioesterase activity.
- The C18 oxygen pattern supports hydrolysis and reactivation. The C14 and C18 inputs describe alternative experiments. The proposed free acids are intermediates inferred from the data. The identity of the ligase supplying Pox1 and direct transfer between the proteins remain unresolved.
- I read approximate activities from Figure 3. A small positive bar does not establish a statistically significant difference from background. The plot at one concentration cannot determine kinetic constants or cellular flux.
- The 3,5 substrate name leaves C3 geometry unspecified. Neither thiol release nor the candidate methyl ester in the medium distinguishes a 3E assignment from other possibilities.
- The trans-2 and trans-3 monoenes were supplied separately. The comparisons do not measure competition with Eci1 or identify the hydrolase responsible for peroxisomal import.
- The native enzyme question spans different chain lengths, preparations and strain backgrounds. An assay of one fusion protein cannot exclude all activities of untagged Dci1.
- The methods and Figure 6 legend disagree on the synthetase reference. I used only within-panel estimates relative to fox1Δ. I cannot infer an absolute activity change across the two preparations.
- The C12 comparison tests dependence on Pat1. The separate C8 experiment lacks that same double-mutant control. It cannot assign the route taken by each activated molecule.
- The 2026 figure gives technical replicates. The two studies differ in strain and assay context. The residual activities should remain separate.
- Cytosolic Faa2 changes the site of activation. The oxidation assays leave direct channel permeability, Pex11 effects on cofactor availability and contributions from peroxisome morphology unresolved.
- The older two-hybrid report and the early HRL targeting study were available as indexed abstracts. Matching the fusion geometry between studies was not possible.
- The two negative source rows use the same pair and orientation. Their source labels do not establish separate experiments. The missing reciprocal and mammalian values carry no negative weight.
- The clone intervals agree with the reviewed proteins. They cannot establish the identity, expression or folding of the products in the tested wells.
- The Eci1 self-pair illustrates a detection limit. Resolving six Eci1 subunits in another preparation cannot establish Dci1 binding or transport in cells.
- The peptide comparison covers 6,851 sequences in the 2017 workbook. It cannot exclude every strain variant or prove that each experimental protein has the full reference sequence.
- The 0.01 posterior error cutoff is an additional sample-level check. It differs from a false discovery rate across a search. The raw spectra were not rescored.
- The earlier redox-matrix-search counts describe the peptide table. Seven Tes1 sample assignments have no counted spectrum in the corresponding evidence rows. The import result remains independent.
- The Idp3 contrasts describe a protein group with shared peptides. One distinguishing sequence occurs in controls as well. Eci1 lacks a quantitative comparison. Neither observation measures mitochondrial fatty acid oxidation.
- The equations count generic acyl groups symbolically. The chain-specific balances cover the stated structures only.
- The C14 hydrolysis and reduction sums are alternatives. They do not measure competition with direct hydration of the 2E,4E intermediate or hydrolysis before the first shift.
- NADPH cancellation assumes a shared pool. It establishes neither a physical complex nor an obligatory source of reducing equivalents.
- I used the retained article XML, the figure legends and the statistical workbook for the targeting comparisons. The shared client did not return separate images for Figures 4–6. I did not estimate bar heights. CBORG was unavailable.
- The ATP experiment measured uptake into reconstituted membranes. It cannot exclude mitochondrial carryover, measure simultaneous ADP release or establish ATP transport by an isolated Pxa subunit.
- The genomic targeting construct changed the promoter context. The split reporter counts cells scoring positive. A mitochondrial effect on octanoate oxidation remains possible.
- Table S1 gives four stars in I60 and I61 and three in the reciprocal E64 and F64 cells for comparisons with faa2Δ. I did not assign an exact threshold to those contrasts. The within-background comparisons used here agree in both directions.
- The orientation shown for ATP:ADP exchange is the direction supplying the peroxisome. Faa2 releases AMP. An ADP supply and access to a common ATP pool are separate conditions for coupling the reactions.
- This was a self-review. The graph counts the ATP:ADP exchange as one mode of adenine nucleotide transport. The Aac2 assignment, direct ATP transport through the Pxa pair and the link from exchange to Faa2 remain predictions. Both earlier findings and their actions retain their status.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20270101T193258Z-yeast-peroxisomal-atp
kind: record
repository: CultureBotAI/PathwayMech
title: How does ATP reach yeast peroxisomes during fatty acid oxidation?
started_at: '2027-01-01T19:32:51.544454Z'
finished_at: '2027-01-01T19:32:58.920732Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent performed curation and scientific assessment.
    This is a self-review.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: Without a nucleotide preload, ATP uptake by isolated membranes depended on
  Pxa1 and Pxa2. With ADP inside, membranes from cells lacking Ant1 and both Pxa proteins
  retained about one fifth of wild-type uptake. Aac2 could contribute to this residual
  exchange. The targeting change affected peroxisomal ATP and octanoate oxidation
  differently across strains. The diene isomerase assignment remains open.
source:
  git_revision: 5aadec4b5f5c3d8ecfb090513960da386858c708
  state: working_tree
  inputs:
  - path: conf/identifier_policy.yaml
    sha256: f57137cbec6ee2ffb4abc1c2e448dd93766e37edac9b07c43cab24c5809d27f7
    role: context
  - path: conf/identifier_sources.json
    sha256: bb9607c03e4eb42a588a63366545411300e61b5caaad23e07f94569aa4803760
    role: context
  - path: conf/rhea_directions.json
    sha256: 457116b982e566cefdf7f9e57822325c23591bbfabbfa5aac56f5a0503ecf8bb
    role: context
  - path: conf/rhea_identifier_updates.json
    sha256: c44e57fe0332b4a5747c735b8a912c66dc014846305b01383faa603f0160fe22
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: a7c9e1644098fe8d6949a2ee8e7d9378409c6c91e0bda7ecd7218db964a4be07
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 280983bdeb240ff643eab166118371b9ef1e52d3af59f3521005e8b6d1ec883d
    role: context
  - path: data/pathways/fatty-acid-oxidation-pathway.yaml
    sha256: 1ce304a052f54cc9166017a1ab0a59f4a03d97d73b444f0dd2581432a5b855cb
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 19831eb19e9e0c2395ab643bdd43e7e9af2dc151e3fc8c1529b84612b8d73a6b
    role: context
  - path: docs/CURATION.md
    sha256: 2a90c445177b52a179df6b4ee237dbff61e6bcf0e7918a798764dcb0e9292e0b
    role: context
  - path: docs/HARMONIZATION.md
    sha256: 2d2c7d0a069f58fb74a9d44f5ccb8ecb61fee89360f9f0bca20798c801a02d16
    role: context
  - path: history/records/fatty-acid-oxidation-pathway/2027-01-01T191412Z-codex-3dcbfb.yaml
    sha256: c98c02211ca4ca9b06d5fbf228b0b93ef712dcdc6fe191688eef04da529a0b95
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-peroxisomal-atp-0101-application.json
    sha256: 008eab56c54fb43f69e86b7286e311caa77ad905cf0cde80854ca29b792c9b8d
    role: context
  - path: reviews/structured/20270101T171334Z-yeast-diene-balance/review.yaml
    sha256: 3836a681dae9f5737232ede9431d3630ad659bb593f2b776a9e4aa12293d9856
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 33fc7487c9dea35c6a1f21756b62448aee095290249e8184b6263b1e5baaddc2
    role: context
  - path: src/pathwaymech/reaction_mechanisms.py
    sha256: 748979be71255ada5809d3db83a3c19c66e07c016a61436b237833ba71096d62
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 6bb972fb00127699599edb26c21c5b5115dc5bbb8e20597e218c0e34fa5fba17
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 980eddfaa00b3a5a19a7e90ae3e7f35d9e538ff8e5a99fb47787fbe0593035e3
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
  selection: Review the maintained yeast fatty acid oxidation pathway, the Eci1 mechanism
    and all twelve protein mappings. Check ATP uptake against substrate preloads,
    fraction markers, targeting constructs and matched genetic backgrounds. Reassess
    the two Dci1 findings.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
checks:
- check_id: render-pages
  name: just render-pages
  command: just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: Rendered all 330 records.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: sssom-export
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All source mappings agree with the earlier export.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: kgx-export
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/m5-peroxisomal-atp-0101/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/m5-peroxisomal-atp-0101/kgx
  status: passed
  required: true
  exit_code: 0
  summary: The independently exported 21,099 edges and 6,874 nodes match the page
    downloads.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: lint
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Ruff checks passed.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: validate-strict
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: The closed schema validated 330 records.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: check-identifiers
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: All identifier and label policies passed for 330 records.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: validate-history
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: History checks passed for all record events.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: check-pages
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 330 records agree with the generated pages.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: validate
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Project validation passed for all 330 records.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: test
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8527 passed, 3 skipped, 22 warnings.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: The curation commit passed whitespace checks.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/fatty-acid-oxidation-pathway.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2027-01-01T19:32:58.380072Z'
  support: supports
  snapshot_sha256: 1ce304a052f54cc9166017a1ab0a59f4a03d97d73b444f0dd2581432a5b855cb
  summary: The current graph has 108 participants, 34 reactions, 364 edges, 71 predictions
    and 195 references. I verified all twelve protein mappings and the three links
    in the unchanged Eci1 proton transfer step.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20270101T171334Z-yeast-diene-balance/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2027-01-01T19:32:58.380072Z'
  support: context_only
  snapshot_sha256: 3836a681dae9f5737232ede9431d3630ad659bb593f2b776a9e4aa12293d9856
  summary: The preceding review confirmed the distinct C8 and C14 balances and preserved
    the C20 reporter sequence. It left the native diene isomerase unresolved.
- evidence_id: projection
  kind: record_content
  reference: pages/records/gomodel_YeastPathways_YEAST-FAO-PWY.html
  locator: Record page, history, index, map, graph export, Eci1 mechanism and mappings.
  accessed_at: '2027-01-01T19:32:58.380072Z'
  support: supports
  summary: All 364 pathway links and three detailed Eci1 links resolve. The export
    preserves 2,827 direct evidence entries and 252 endpoint entries. The 20,735 edges
    for other pathways are unchanged.
  snapshot_sha256: 6ae821e9c63b5c060d62c6724f7b30a7a089209dfb9ef2fb5acb107fd0015aa7
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/yeast-peroxisomal-atp-0101-application.json
  locator: Record hash, changed sections, history and edge counts.
  accessed_at: '2027-01-01T19:32:58.380072Z'
  support: supports
  snapshot_sha256: 008eab56c54fb43f69e86b7286e311caa77ad905cf0cde80854ca29b792c9b8d
  summary: The update adds one carrier, one exchange activity and thirteen links.
    Four older edges received additional support. Two source descriptions now specify
    the added scope of the reading. The exact authority terms came from the existing
    S288C and GO releases.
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
- evidence_id: thiolase-import-fox2-pool
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, A3168–G3168 and M3168
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: Q02207 (FOX2) has a mean cytosolic fraction of 0.6809 with standard deviation
    0.3340 across six measurements. The complementary fraction of 0.3191 combines
    all other fractions.
  accessed_at: '2026-12-28T08:46:06.250983Z'
- evidence_id: thiolase-import-design
  kind: primary_source
  reference: PMID:41330938
  locator: Results, steady-state maps, Figure 1a–b and Methods, Yeast strains and
    Cytosolic pool analysis
  snapshot_sha256: 40e548d5bca26c46d3fb4facf256c81a840314e065823a2c62e6334fab8c28bd
  support: supports
  summary: Unperturbed W303-derived yeast was mapped in three biological replicates
    with two technical replicates each. The authors estimated the cytosolic fraction
    using intensities weighted by protein recovery across all seven fractions.
  accessed_at: '2026-12-28T08:46:06.251554Z'
- evidence_id: thiolase-import-loss
  kind: primary_source
  reference: PMID:41330938
  locator: Results, recovery in the cytosol fraction, Figure 1 and Supplementary Figure
    1 callout
  snapshot_sha256: 40e548d5bca26c46d3fb4facf256c81a840314e065823a2c62e6334fab8c28bd
  support: supports
  summary: Some organelle contents entered the supernatant. The authors specifically
    caution that damaged nuclei can release proteins into this fraction. Conversely,
    cytosolic complexes may sediment with organelles. A recovery estimate need not
    equal the fraction in the cytosol of intact cells.
  accessed_at: '2026-12-28T08:46:06.251683Z'
- evidence_id: thiolase-import-native-receptor
  kind: primary_source
  reference: PMID:15545321
  locator: Figure 1A–B, W303 and Δpex7, Pex7p, thiolase and AOx rows. Results on native
    Pex7p.
  snapshot_sha256: e91bf271a978bce869f0f4ba59fbb5aefbd80875ec3755bfa89f475b3b25d473
  support: supports
  summary: The receptor band in W303 is absent from the deletion control. Thiolase
    is predominantly in the organelle pellet in W303 and moves to the supernatant
    without Pex7. Acyl-CoA oxidase remains predominantly in the pellet in both strains.
    The differential response supports selective loss of thiolase import.
  accessed_at: '2026-12-28T08:46:06.251898Z'
- evidence_id: thiolase-import-w303-single
  kind: primary_source
  reference: PMID:9864360
  locator: Figure 4C, W303 and single deletions, anti-thiolase panels and supernatant/pellet
    lanes. Results on thiolase packaging.
  snapshot_sha256: d8bffefe1fd3fc6f3c43e073e703849b89843bf8c38e933aa1e5e3cb600466f4
  support: supports
  summary: In W303, loss of Pex18 distributed approximately half the thiolase to the
    cytosol. Signal remained in the pellet. Loss of Pex21 alone gave a predominantly
    pellet distribution and punctate staining resembling wild type. The authors do
    not assign a fraction of wild-type import to either co-receptor.
  accessed_at: '2026-12-28T08:46:06.252186Z'
- evidence_id: thiolase-import-w303-double
  kind: primary_source
  reference: PMID:9864360
  locator: Figure 4C, single and double deletions, thiolase and multifunctional protein
    blots, catalase A images.
  snapshot_sha256: d8bffefe1fd3fc6f3c43e073e703849b89843bf8c38e933aa1e5e3cb600466f4
  support: supports
  summary: Thiolase remained partly in the pellet without Pex18 but shifted completely
    to the supernatant when Pex21 was also lost. The multifunctional protein remained
    enriched in the pellet and catalase A retained punctate staining. Both co-receptors
    together account for the selective import phenotype.
  accessed_at: '2026-12-28T08:46:06.252292Z'
- evidence_id: thiolase-import-gradient
  kind: primary_source
  reference: PMID:26276932
  locator: Table 1 and Figure 2A, left, Fox3 and Pcs60 rows in all four gradients.
    Results on the residual import of Fox3.
  snapshot_sha256: 283799288e3d9b7fa30ab7ba11ed5bb2b038d8836c457c2cec694b849859577c
  support: supports
  summary: In the UTL-7A series under osmotic stress with oleate, Fox3 was present
    in peroxisome-enriched fractions 3 and 4 in wild type and both single deletions.
    Loss of both co-receptors displaced it to the light end of the gradient while
    the Pcs60 marker remained in the dense fractions.
  accessed_at: '2026-12-28T08:46:06.252576Z'
- evidence_id: thiolase-import-stress
  kind: primary_source
  reference: PMID:26276932
  locator: Results preceding Figure 2 and Figure 2A–B, left-hand Fox3 blots compared
    with the quantified Gpd1 data.
  snapshot_sha256: 283799288e3d9b7fa30ab7ba11ed5bb2b038d8836c457c2cec694b849859577c
  support: supports
  summary: The authors describe partial Fox3 import defects in both single deletions.
    The Pex21 result differs from the W303 study. The strain background, conditions
    and fractionation differ. Panel B measures Gpd1, so it provides no numerical estimate
    of the thiolase defect.
  accessed_at: '2026-12-28T08:46:06.252684Z'
- evidence_id: thiolase-import-pellet
  kind: primary_source
  reference: PMID:40739340
  locator: Figure 2b–c, Pot1 blots and Source Data Fig. 2, MOESM4, Fig. 2c plotted
    data A1:K3 and C22:G23.
  snapshot_sha256: 85a34eb7b4c89c64ebb40de8238822e419b2494dea47afd48fa2e27e15516e03
  support: supports
  summary: Across three fractionations, mean Pot1 recovery in the organelle pellet
    fell from 79.3% in wild type to 21.9% without Pex39. The workbook reports a two-sided
    P value of 0.00247. The denominator is the sum of the supernatant and pellet signals,
    not total cellular thiolase activity.
  accessed_at: '2026-12-28T08:46:06.253053Z'
- evidence_id: thiolase-import-raw-pellet
  kind: primary_source
  reference: PMID:40739340
  locator: Source Data Fig. 2, Fig. 2c raw intensities A39:H50, A123:H134 and A207:H218.
    Compare Fig. 2c plotted data, D2:J3.
  snapshot_sha256: 85a34eb7b4c89c64ebb40de8238822e419b2494dea47afd48fa2e27e15516e03
  support: supports
  summary: After background subtraction, pellet intensity divided by the sum of pellet
    and supernatant reproduces all six Pot1 fractions. Every wild-type value exceeds
    every value in the Pex39-deficient group. Residual pellet signal precludes a claim
    of complete displacement.
  accessed_at: '2026-12-28T08:46:06.253250Z'
- evidence_id: thiolase-import-controls
  kind: primary_source
  reference: PMID:40739340
  locator: Figure 2b–c and Source Data Fig. 2, Fig. 2c plotted data A6:K9. Compare
    the raw intensities tab for Cta1 and Pex3.
  snapshot_sha256: 85a34eb7b4c89c64ebb40de8238822e419b2494dea47afd48fa2e27e15516e03
  support: supports
  summary: The organelle fraction contained 93.9% and 95.4% of Cta1 in wild-type and
    Pex39-deficient yeast, respectively. Pex3 recovery was 88.7% and 87.6%. Cta1 had
    three replicates and Pex3 had two. Retention of both markers argues against general
    loss of the organelle fraction.
  accessed_at: '2026-12-28T08:46:06.253404Z'
- evidence_id: thiolase-import-total-pot1
  kind: primary_source
  reference: DOI:10.1038/s41556-025-01711-z
  locator: Supplementary Table 3, B3170:M3170 and S3170, AE3170, AQ3170, BC3170
  snapshot_sha256: 79cc5941437575c7a73721b5f6ceec639d604a4a15751f714d839f9037cacbee
  support: supports
  summary: YIL160C is the sole member of the Pot1 group. Its four normalized log2
    ratios give a mean of −0.041 for loss of Pex39 versus wild type. The adjusted
    P value is 0.975. The whole-cell data show no significant decline in Pot1 and
    cannot locate the protein.
  accessed_at: '2026-12-28T08:46:06.255077Z'
- evidence_id: thiolase-import-faa3-pool
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, A1880–G1880 and M1880
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: P39002 (FAA3) has a mean cytosolic fraction of 0.0118 with standard deviation
    0.0183 across six measurements. The complementary fraction of 0.9882 combines
    all other fractions.
  accessed_at: '2026-12-28T08:46:06.255686Z'
- evidence_id: thiolase-import-faa3-marker
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (C) SVM predictions, A2355–F2355. Compare Supplementary
    Data 2, (B) row 1609 and Supplementary Data 3, SVM predictions row 2355.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: The plasma membrane call for Faa3 has high confidence and a score of 0.8303.
    Faa3 was a plasma membrane marker for the classifier. The call does not test other
    culture conditions.
  accessed_at: '2026-12-28T08:46:06.256186Z'
- evidence_id: thiolase-import-classifier
  kind: primary_source
  reference: PMID:41330938
  locator: Figure 1 and Methods on organelle maps, Support Vector Machine classification
    and cytosolic pool analysis.
  snapshot_sha256: 40e548d5bca26c46d3fb4facf256c81a840314e065823a2c62e6334fab8c28bd
  support: supports
  summary: The organelle classifier uses six sedimented fractions. Cytosolic recovery
    is estimated separately. A protein used to define a compartment for training does
    not supply an independent test of that compartment label.
  accessed_at: '2026-12-28T08:46:06.256308Z'
- evidence_id: thiolase-import-tes1-pool
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, A2304–G2304 and M2304
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: P41903 (TES1) has a mean cytosolic fraction of 0.0000 with standard deviation
    0.0000 across six measurements. The complementary fraction of 1.0000 combines
    all other fractions.
  accessed_at: '2026-12-28T08:46:06.256805Z'
- evidence_id: thiolase-import-tes1-marker
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (C) SVM predictions, A2198–F2198. Compare Supplementary
    Data 2, (B) row 1547 and Supplementary Data 3, SVM predictions row 2198.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: The classifier assigned Tes1 to peroxisomes with low confidence and a score
    of 0.6430. The protein was a peroxisome marker. The call is not independent of
    the reference annotation.
  accessed_at: '2026-12-28T08:46:06.257290Z'
- evidence_id: thiolase-import-pex5-pool
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, A1299–G1299 and M1299
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: P35056 (PEX5) has a mean cytosolic fraction of 0.4324 with standard deviation
    0.2402 across six measurements. The complementary fraction of 0.5676 combines
    all other fractions.
  accessed_at: '2026-12-28T08:46:06.257773Z'
- evidence_id: thiolase-import-pex5-marker
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (C) SVM predictions, A2193–F2193. Compare Supplementary
    Data 2, (B) row 1545 and Supplementary Data 3, SVM predictions row 2193.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: The classifier assigned Pex5 to peroxisomes with medium confidence and
    a score of 0.7494. Pex5 was itself a peroxisome marker. The score does not measure
    the fraction of receptor inside the organelle.
  accessed_at: '2026-12-28T08:46:06.258263Z'
- evidence_id: thiolase-import-pex3-pool
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, A891–G891 and M891
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: P28795 (PEX3) has a mean cytosolic fraction of 0.0000 with standard deviation
    0.0000 across six measurements. The complementary fraction of 1.0000 combines
    all other fractions.
  accessed_at: '2026-12-28T08:46:06.258752Z'
- evidence_id: thiolase-import-pex39-id
  kind: authority
  reference: UniProtKB:P47087
  locator: '#/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value,
    #/uniProtKBCrossReferences/19'
  snapshot_sha256: c669287f382770da3f6a9e2cb45e6091868ccf6400b00f7cddf9be5d82913363
  support: supports
  summary: The reviewed S288C entry identifies PEX39 at YJR012C, SGD S000003773. The
    reference sequence is 132 residues long.
  accessed_at: '2026-12-28T08:46:06.258929Z'
- evidence_id: thiolase-import-pex7-id
  kind: authority
  reference: UniProtKB:P39108
  locator: '#/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value,
    #/uniProtKBCrossReferences/26'
  snapshot_sha256: c4c209010e0800703ab4b88b545172c93307b899d41f20b3c4ecb5f1b6757b3c
  support: supports
  summary: The reviewed S288C entry identifies PEX7 at YDR142C, SGD S000002549. The
    reference sequence is 375 residues long.
  accessed_at: '2026-12-28T08:46:06.259155Z'
- evidence_id: thiolase-import-pex39-function
  kind: authority
  reference: UniProtKB:P47087
  locator: '#/comments/0/texts/0, #/comments/1/texts/0'
  snapshot_sha256: c669287f382770da3f6a9e2cb45e6091868ccf6400b00f7cddf9be5d82913363
  support: supports
  summary: The function annotation links Pex39 to Pex7 and to PTS2 cargo import. It
    cites the two 2025 papers. The entry summarizes their evidence and does not independently
    measure protein abundance.
  accessed_at: '2026-12-28T08:46:06.259205Z'
- evidence_id: thiolase-import-strains
  kind: primary_source
  reference: DOI:10.1038/s41556-025-01711-z
  locator: Supplementary Table 4, A3:B13 and A33:B38
  snapshot_sha256: 79cc5941437575c7a73721b5f6ceec639d604a4a15751f714d839f9037cacbee
  support: supports
  summary: The strain list names the BY4741 pair SC174 and SC601 with the same lysine
    and arginine auxotrophies. SC601 also lacks YJR012C. The microscopy strains yMS6884,
    yMS7051 and yMS7067 carry Pot1-mNeonGreen and Pex3-mScarlet and differ at PEX39
    or PEX7.
  accessed_at: '2026-12-28T08:46:06.260517Z'
- evidence_id: thiolase-import-silac
  kind: primary_source
  reference: PMID:40739340
  locator: Figure 2e and Methods, whole-cell SILAC analysis and protein quantification.
  snapshot_sha256: 85a34eb7b4c89c64ebb40de8238822e419b2494dea47afd48fa2e27e15516e03
  support: supports
  summary: The authors compared oleate-induced yeast in four replicates. They used
    unique peptides, imputation and cyclic loess normalization, then moderated tests
    with Benjamini–Hochberg adjustment. The figure generally required quantification
    in three replicates. Pex39 itself was an exception, detected in one.
  accessed_at: '2026-12-28T08:46:06.260720Z'
- evidence_id: thiolase-import-pex7-drop
  kind: primary_source
  reference: DOI:10.1038/s41556-025-01711-z
  locator: Supplementary Table 3, A1:M5 and row 5, columns P, AB, AN, AZ and S, AE,
    AQ, BC
  snapshot_sha256: 79cc5941437575c7a73721b5f6ceec639d604a4a15751f714d839f9037cacbee
  support: supports
  summary: YDR142C forms a single-protein group. Four, four, three and two unique
    peptides support the respective measurements. All four normalized log2 ratios
    are negative. Their mean is −1.549 for loss of Pex39 versus wild type, or about
    34% of wild-type Pex7. The adjusted P value is 0.0157.
  accessed_at: '2026-12-28T08:46:06.261927Z'
- evidence_id: thiolase-import-weak-measurements
  kind: primary_source
  reference: DOI:10.1038/s41556-025-01711-z
  locator: Supplementary Table 3, B–M and replicate columns in rows 2133, 3154, 3167
    and 4139
  snapshot_sha256: 79cc5941437575c7a73721b5f6ceec639d604a4a15751f714d839f9037cacbee
  support: supports
  summary: The Pex3, Pex5 and Cta1 whole-cell comparisons have adjusted P values above
    0.95. Pex18 has ratios only in replicates three and four, and its summary cells
    K4139 and L4139 are blank. The statement about Pex18 in the paper cannot be read
    as a four-replicate test in this table.
  accessed_at: '2026-12-28T08:46:06.263143Z'
- evidence_id: thiolase-import-response
  kind: primary_source
  reference: PMID:40739340
  locator: Results accompanying Figure 2b–e, including the paragraph on Pex7 abundance
    and Extended Data Figure 3e.
  snapshot_sha256: 85a34eb7b4c89c64ebb40de8238822e419b2494dea47afd48fa2e27e15516e03
  support: supports
  summary: The authors report a fall in Pex7 in yeast lacking Pex39 and confirmation
    by immunoblot. They interpret the abundance change as one contributor to defective
    import. The measurement does not establish why Pex7 falls or whether this alone
    accounts for the import phenotype.
  accessed_at: '2026-12-28T08:46:06.263309Z'
- evidence_id: thiolase-import-pex7-location
  kind: authority
  reference: UniProtKB:P39108
  locator: '#/comments/3/subcellularLocations, #/uniProtKBCrossReferences/42, #/uniProtKBCrossReferences/45'
  snapshot_sha256: c4c209010e0800703ab4b88b545172c93307b899d41f20b3c4ecb5f1b6757b3c
  support: supports
  summary: The curated receptor locations include cytosol and peroxisome. The peroxisome
    cross-reference cites the W303 study alongside earlier studies. It is not an additional
    fractionation experiment.
  accessed_at: '2026-12-28T08:46:06.263354Z'
- evidence_id: thiolase-import-tag-shift
  kind: primary_source
  reference: PMID:15545321
  locator: Figure 1B–C and Results comparing native Pex7p and Pex7p–GFP.
  snapshot_sha256: e91bf271a978bce869f0f4ba59fbb5aefbd80875ec3755bfa89f475b3b25d473
  support: supports
  summary: Most native Pex7 appears in the W303 supernatant, with a weaker pellet
    signal. In the side-by-side comparison, the C-terminal GFP fusion has a stronger
    pellet signal than the native protein. The distribution of the fusion cannot quantify
    the endogenous peroxisomal pool.
  accessed_at: '2026-12-28T08:46:06.263403Z'
- evidence_id: thiolase-import-pex7-pool
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, A1908–G1908 and M1908
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: P39108 (PEX7) has a mean cytosolic fraction of 0.9292 with standard deviation
    0.0640 across six measurements. The complementary fraction of 0.0708 combines
    all other fractions.
  accessed_at: '2026-12-28T08:46:06.263943Z'
- evidence_id: thiolase-import-synonyms
  kind: authority
  reference: UniProtKB:P39108
  locator: '#/genes/0/synonyms, #/comments/0/texts/0'
  snapshot_sha256: c4c209010e0800703ab4b88b545172c93307b899d41f20b3c4ecb5f1b6757b3c
  support: supports
  summary: The entry links PAS7 and PEB1 to PEX7 and identifies thiolase as a cargo
    with an N-terminal PTS2. It cites the receptor complex study for recognition and
    earlier yeast work for import.
  accessed_at: '2026-12-28T08:46:06.263995Z'
- evidence_id: thiolase-import-pot1-id
  kind: authority
  reference: UniProtKB:P27796
  locator: '#/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value,
    #/uniProtKBCrossReferences/24'
  snapshot_sha256: 257d30294768cae0eb0df4d05c5e277ad7bf2a07b59cdc14c6f1f7b5f21bb712
  support: supports
  summary: The reviewed S288C entry identifies POT1 at YIL160C, SGD S000001422. The
    reference sequence is 417 residues long.
  accessed_at: '2026-12-28T08:46:06.264217Z'
- evidence_id: thiolase-import-signal
  kind: authority
  reference: UniProtKB:P27796
  locator: '#/genes/0, #/features/2, #/uniProtKBCrossReferences/9'
  snapshot_sha256: 257d30294768cae0eb0df4d05c5e277ad7bf2a07b59cdc14c6f1f7b5f21bb712
  support: supports
  summary: The POT1 entry also names FOX3. It maps the PTS2 region to residues 1–15
    and links the signal peptide structure to 3W15. The peptide location and the structure
    annotation rely on the same study.
  accessed_at: '2026-12-28T08:46:06.264266Z'
- evidence_id: thiolase-import-pas7
  kind: primary_source
  reference: PMID:7957058
  locator: MED abstract, complementation group 7 and comparison of thiolase with SKL
    proteins.
  snapshot_sha256: 8aa4c91c183a6d383bfe65a9fe2763e046a67f4e073c63a834ec93d18155552c
  support: supports
  summary: The authors identified two mutants in one group and assigned PAS7 to thiolase
    import. Targeting of proteins bearing SKL was retained. The predicted gene product
    has 375 residues. The later receptor localization experiment described in the
    abstract used a Myc tag.
  accessed_at: '2026-12-28T08:46:06.264403Z'
- evidence_id: thiolase-import-pex18-id
  kind: authority
  reference: UniProtKB:P38855
  locator: '#/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value,
    #/uniProtKBCrossReferences/20'
  snapshot_sha256: 13ffdb0aad4fe84936c0f9f8325b5393a7641ae5fd55934862ca4cc4b918b8b1
  support: supports
  summary: The reviewed S288C entry identifies PEX18 at YHR160C, SGD S000001203. The
    reference sequence is 283 residues long.
  accessed_at: '2026-12-28T08:46:06.264549Z'
- evidence_id: thiolase-import-pex18-location
  kind: authority
  reference: UniProtKB:P38855
  locator: '#/comments/3/subcellularLocations, #/uniProtKBCrossReferences/33'
  snapshot_sha256: 13ffdb0aad4fe84936c0f9f8325b5393a7641ae5fd55934862ca4cc4b918b8b1
  support: supports
  summary: The reviewed annotation includes cytoplasm and the cytoplasmic face of
    the peroxisomal membrane. The SGD cross-reference lists cytosol with direct assay
    evidence. These assignments allow a soluble pool and a membrane-associated pool.
  accessed_at: '2026-12-28T08:46:06.264590Z'
- evidence_id: thiolase-import-coreceptor
  kind: authority
  reference: UniProtKB:P38855
  locator: '#/comments/1/texts/0'
  snapshot_sha256: 13ffdb0aad4fe84936c0f9f8325b5393a7641ae5fd55934862ca4cc4b918b8b1
  support: supports
  summary: The reviewed subunit annotation places Fox3, Pex7 and Pex18 in a cytosolic
    complex before import. It distinguishes the cargo complex from other partners
    of Pex18.
  accessed_at: '2026-12-28T08:46:06.264620Z'
- evidence_id: thiolase-import-cytosolic-recovery
  kind: primary_source
  reference: PMID:19183303
  locator: Table 1, page 458 and Figure 2A, page 453, untagged control and Fox3–TEV–ProtA
    lane. See Results on the cytosolic complex, pages 452–453.
  snapshot_sha256: 40c6984dba7f9a7604b12223b38f53945a8324a51da6ce362aa85702c6a09ff0
  support: supports
  summary: In the UTL7-A series, affinity isolation from the cytosolic fraction with
    tagged Fox3 recovered endogenous Pex18 and Pex7. The untagged control lacked corresponding
    bands. The tag was on Fox3 in this comparison. The experiment does not distinguish
    cargo in transit from Fox3 released during fractionation.
  accessed_at: '2026-12-28T08:46:06.264992Z'
- evidence_id: thiolase-import-pex21-id
  kind: authority
  reference: UniProtKB:P50091
  locator: '#/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value,
    #/uniProtKBCrossReferences/24'
  snapshot_sha256: 9abd42f6bee0c3aa14e650f27d25fd53d92d3ceed86a90921a7d53799d218737
  support: supports
  summary: The reviewed S288C entry identifies PEX21 at YGR239C, SGD S000003471. The
    reference sequence is 288 residues long.
  accessed_at: '2026-12-28T08:46:06.265172Z'
- evidence_id: thiolase-import-annotation
  kind: authority
  reference: UniProtKB:P50091
  locator: '#/comments/0/texts/0, #/uniProtKBCrossReferences/7'
  snapshot_sha256: 9abd42f6bee0c3aa14e650f27d25fd53d92d3ceed86a90921a7d53799d218737
  support: supports
  summary: The entry links Pex21 to Pex7 and 3W15 but calls the cargo signal C-terminal.
    This conflicts with the N-terminal Pot1 signal in the cargo record and in chain
    C. The C-terminal yeast fragment in chain B belongs to Pex21.
  accessed_at: '2026-12-28T08:46:06.265207Z'
- evidence_id: thiolase-import-chains
  kind: primary_source
  reference: DOI:10.2210/pdb3w15/pdb
  locator: _struct_ref_seq alignments 1–3, _entity_poly and _struct_ref_seq_dif rows
    1–15
  snapshot_sha256: 4b762d325682a6ae7805f8799fb9361165ab43a6f4a49a0639a903eec5296891
  support: supports
  summary: Chain A represents Pex7 with residues 257–265 deleted. Chain B contains
    Pex21 residues 190–288. Chain C carries Pot1 residues 1–15 in a fusion. All three
    chains have extra expression residues. The deposited yeast segments match their
    S288C references after accounting for these differences.
  accessed_at: '2026-12-28T08:46:06.265747Z'
- evidence_id: thiolase-import-training-markers
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM5_ESM.xlsx
  locator: Supplementary Data 2, (B) Compartment markers, rows 1545, 1547 and 1609.
    Compare (A) row 634.
  snapshot_sha256: d78659c95201f2e44f4ddf2003b78908d410e9c4c19519cedc799fa82c84bead
  support: supports
  summary: Pex5 and Tes1 were peroxisome markers and Faa3 was a plasma membrane marker.
    Pex7 had an ambiguous reference label. None of those database labels gives the
    amount recovered from cytosol.
  accessed_at: '2026-12-28T08:46:06.266218Z'
- evidence_id: thiolase-import-pools
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM6_ESM.xlsx
  locator: Supplementary Data 3, MC split rows 329, 3826, 3827, 3830, 3831 and 3908.
    SVM predictions, rows 2193, 2198 and 2355.
  snapshot_sha256: 95f0a55f7e759e5f0ab46c3e99b8eb2c1f72bf9081db6542177c54b139a2bc0b
  support: supports
  summary: The cytosolic fractions agree with Supplementary Data 1. Classification
    gives medium confidence for Pex5, low for Tes1 and high for Faa3. Pex7 lacks a
    full steady-state map and classifier assignment.
  accessed_at: '2026-12-28T08:46:06.269888Z'
- evidence_id: thiolase-import-profiles
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM17_ESM.zip
  locator: Supplementary Data 14, Steady State Maps, ProteinGroups_Yeast_Steady_State_Maps.txt
    rows 992, 1018, 1406, 1697, 1994, 2022, 2029, 2425, 2701, 3311 and 3749. Compare
    AnalysedDatasets_Yeast_Steady_State_Maps.json.
  snapshot_sha256: f54c1f5f519732a75b35e86a7a9aa6f32e769968ac9671644f33ec3b1b020945
  support: supports
  summary: Each of the eleven majority accessions identifies a single-protein group.
    Normalizing intensities within the six sedimented fractions reproduces 49 complete
    profiles. Pex7 had three unique peptides and signal in all six cytosolic samples,
    with no complete organelle profile.
  accessed_at: '2026-12-28T08:46:06.276967Z'
- evidence_id: thiolase-import-receptor-abstract
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A15545321+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  locator: Europe PMC MED indexed abstract, receptor export experiment.
  snapshot_sha256: 2984c5fb1d4365b22e62475d75e99963af71483414e90c65d95f0c623df0dd54
  support: supports
  summary: The re-export comparison uses Pex7 released from a fusion. It concerns
    receptor recycling. The native W303 band distribution comes from a separate experiment
    in the paper.
  accessed_at: '2026-12-28T08:46:06.277218Z'
- evidence_id: thiolase-import-w303-blots
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC2172567.1/200407119f1.jpg
  locator: Figure 1, panels A–C. Native and tagged receptor lanes and import controls.
  snapshot_sha256: 040d73b184e8bf1dbb0fb2188be43f6d2e0f64843d0e25b0b9bf063c4992ee55
  support: supports
  summary: The native receptor is predominantly soluble and thiolase predominantly
    pellet-associated in W303. In the absence of Pex7 the thiolase distribution changes
    while that of oxidase does not. The fusion is more pellet-associated than endogenous
    Pex7.
  accessed_at: '2026-12-28T08:46:06.277414Z'
- evidence_id: thiolase-import-distribution-image
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12339391.1/41556_2025_1711_Fig2_HTML.jpg
  locator: Figure 2b–e. Yeast blot, distribution, fluorescence and whole-cell protein
    panels.
  snapshot_sha256: cf8e80282d3c3cd19006631074ad84b030854c7182a5cf25ce6f9037dbfe3ebf
  support: supports
  summary: Pot1 shifts out of the pellet after Pex39 loss while Cta1 remains enriched
    there. The Pot1 fusion appears more diffuse. The protein abundance plot separates
    Pex7 from Pot1. The fluorescence reporter does not supply the numerical fractions.
  accessed_at: '2026-12-28T08:46:06.277722Z'
- evidence_id: thiolase-import-distribution-data
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12339391.1/41556_2025_1711_MOESM4_ESM.xlsx
  locator: Source Data Figure 2, Fig. 2c raw intensities, rows 39–50, 123–134 and
    207–218. Compare Fig. 2c plotted data, rows 2–3 and 22–23.
  snapshot_sha256: 83f4571a8cc957f52fd72c25b6ef15c050c41c80656f975805e00891d7914f07
  support: supports
  summary: Background subtraction and normalization to the sum of both fractions give
    mean organelle recoveries of 0.79266 and 0.21942. A two-sided Welch test reproduces
    the listed P value of 0.00247. The equal-variance calculation gives 0.00198. The
    published legend specifies an unpaired two-sided test.
  accessed_at: '2026-12-28T08:46:06.277906Z'
- evidence_id: thiolase-import-w303-coreceptors
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC2175223.1/JCB9809010.f4c.jpg
  locator: Figure 4C. Anti-thiolase and anti-catalase staining and bottom two immunoblots.
  snapshot_sha256: 20fd9f962a94fc5de0fa839f230cdc5af3a0df25b48a28bd72b6d71438bf5ae2
  support: supports
  summary: The thiolase signal is split between pellet and supernatant without Pex18
    and disappears from the pellet after loss of both co-receptors. Catalase remains
    punctate, and multifunctional protein is still detectable in the pellet.
  accessed_at: '2026-12-28T08:46:06.278272Z'
- evidence_id: thiolase-import-gradient-coreceptors
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/7312/4646183/3b0d40c40d87/zbc0441527500002.jpg
  locator: Figure 2A, left panels for Fox3 and Pcs60 and fraction labels above wild
    type. Compare the label of Figure 2B.
  snapshot_sha256: 5e17fb199577b8a3a530f0c811bc56466a68a7f8533f6997e2e70923c5806abe
  support: supports
  summary: Both single deletions retain dense-fraction Fox3 signal. In the double
    deletion the prominent Fox3 bands are at the light end, while Pcs60 remains at
    the dense end. The bar chart is for Gpd1.
  accessed_at: '2026-12-28T08:46:06.278517Z'
- evidence_id: thiolase-import-recycling
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12173945.1/PMC12173945.1.xml
  locator: PMC12173945.1, Figures 4–7 and Extended Data Figure 7. Yeast protein comparisons
    only.
  snapshot_sha256: 7aff3b2c7bdcdb5d7aa14e4b3582a7dfa76a2934749feb5d690fb96be2fc1f99
  support: supports
  summary: The authors distinguish recycling of the Pex7 receptor from initial cargo
    binding. The comparisons include tagged Pex7, a Pot1 reporter, isolated peptides
    and models. Their recycling interpretation cannot quantify native thiolase import
    or explain the entire change in Pex7 abundance.
  accessed_at: '2026-12-28T08:46:06.278780Z'
- evidence_id: thiolase-import-docking
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC134009/
  locator: Figures 9C and 11A,C and associated Results.
  snapshot_sha256: 7789220ea7a3bc3b9f0171de699af1693763fe0c44010488cc6324e779eb1064
  support: supports
  summary: Tagged Pex18 recovered Fox3 in the absence of Pex21 but not Pex7. In a
    separate comparison, deleting both co-receptors prevented accumulation of Fox3
    with tagged Pex7 in the docking mutant. These data address formation of the cargo
    complex before docking, without excluding peptide binding by Pex7.
  accessed_at: '2026-12-28T08:46:06.279048Z'
- evidence_id: thiolase-import-docking-summary
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A12167700+AND+SRC%3AMED&format=json&resultType=core
  locator: Europe PMC MED indexed abstract, paragraph on Pex7 and docking.
  snapshot_sha256: f574116faf6aaa9da59fc2f89e3da30ec9c98574b204523cf0ee1044193a3d59
  support: supports
  summary: The authors place the requirement for the co-receptors before docking.
    This is the indexed account of the same work, not a separate experiment.
  accessed_at: '2026-12-28T08:46:06.279201Z'
- evidence_id: thiolase-import-pre-import-summary
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A19183303+AND+SRC%3AMED&format=json&resultType=core
  locator: Europe PMC MED indexed abstract, cytosolic complex and membrane docking.
  snapshot_sha256: b2a5536c7e1f9f29d7f30680fbd85f6e6cd8aa95d49aa74d7f28ce53ca212ed0
  support: supports
  summary: The authors propose assembly of a ternary complex preceding docking. Apparent
    molecular mass does not count subunits.
  accessed_at: '2026-12-28T08:46:06.279293Z'
- evidence_id: thiolase-import-structure-abstract
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A23812376+AND+SRC%3AMED&format=json&resultType=core
  locator: Europe PMC MED indexed abstract, crystal structure and hydrophobic interface.
  snapshot_sha256: 2e1b580a8ec13c39157d0dc494ae1dcfc4c4f79f270a88084912c5a7c2a5dd01
  support: supports
  summary: The authors describe the targeting signal on thiolase, the Pex7 platform
    and the C-terminal region of Pex21. The structural study did not determine the
    distribution of full-length thiolase in native W303 cells.
  accessed_at: '2026-12-28T08:46:06.279423Z'
- evidence_id: thiolase-import-cargo-differences
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A26276932+AND+SRC%3AMED&format=json&resultType=core
  locator: Europe PMC MED indexed abstract, cargo preference of the two co-receptors.
  snapshot_sha256: 0bdf37dd1d37c6b39fd25c7691ae4c00dac8c188df295f732a9b16e52fdf1c23
  support: supports
  summary: The authors emphasize the role of Pex18 in oleate-induced thiolase import.
    The Pex21 requirement for another cargo cannot be applied as an absolute requirement
    for Fox3.
  accessed_at: '2026-12-28T08:46:06.279519Z'
- evidence_id: thiolase-import-redundancy
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A9864360+AND+SRC%3AMED&format=json&resultType=core
  locator: Europe PMC MED indexed abstract, comparison lacking both peroxins.
  snapshot_sha256: 24e5b9ff9a616514f007cc79801756048e6a9b7d5444e7a5d2c950761dcbefc2
  support: supports
  summary: The abstract identifies the partial redundancy and joint loss phenotype.
    The comparison of individual thiolase distributions requires the separate Figure
    4C reading.
  accessed_at: '2026-12-28T08:46:06.279645Z'
- evidence_id: thiolase-import-recognition
  kind: primary_source
  reference: DOI:10.2210/pdb3w15/pdb
  locator: _atom_site, model 1, assembly operator 1. Cross-check against the polymer
    sequence and both residue-numbering systems.
  snapshot_sha256: 4b762d325682a6ae7805f8799fb9361165ab43a6f4a49a0639a903eec5296891
  support: supports
  summary: All 15 Pot1 residues in the fusion have modeled atoms. At a 4 Å cutoff,
    ten touch Pex7 and eight touch Pex21. Four touch both and one touches neither.
    The counts use non-hydrogen atoms with positive occupancy and alternate location
    A or blank. The geometry does not demonstrate import of intact protein.
  accessed_at: '2026-12-28T08:46:06.280002Z'
- evidence_id: thiolase-import-coverage
  kind: primary_source
  reference: DOI:10.2210/pdb3w15/pdb
  locator: _atom_site author chains A–B and _struct_ref_seq_dif.
  snapshot_sha256: 4b762d325682a6ae7805f8799fb9361165ab43a6f4a49a0639a903eec5296891
  support: supports
  summary: The coordinates cover 336 Pex7 positions and 72 Pex21 positions. Missing
    density extends beyond the deleted Pex7 residues. Pex21 begins at residue 190
    in the sequence and 197 in the modeled coordinates.
  accessed_at: '2026-12-28T08:46:06.280297Z'
- evidence_id: thiolase-import-cargo-binding
  kind: primary_source
  reference: PMID:19183303
  locator: Figures 3–4 and Results, p. 454.
  snapshot_sha256: 40c6984dba7f9a7604b12223b38f53945a8324a51da6ce362aa85702c6a09ff0
  support: supports
  summary: Tagged Fox3 co-isolated Pex7 even in the absence of Pex18 and Pex21. Pex18
    was not recovered with tagged Fox3 when Pex7 was absent. Peptide recognition and
    the later requirement for co-receptors are compatible. The apparent mass near
    150 kDa does not establish the proposed subunit ratio.
  accessed_at: '2026-12-28T08:46:06.280492Z'
- evidence_id: thiolase-import-cargo-selectivity
  kind: primary_source
  reference: PMID:26276932
  locator: Results for Figure 1B and the Fox3 comparison in Figure 2A.
  snapshot_sha256: 283799288e3d9b7fa30ab7ba11ed5bb2b038d8836c457c2cec694b849859577c
  support: supports
  summary: The authors did not detect Fox3 with tagged Pex21 in a cytosolic preparation
    under salt stress. This does not exclude a Pex21 contribution to thiolase import
    in the separate oleate comparison.
  accessed_at: '2026-12-28T08:46:06.280602Z'
- evidence_id: tes1-mito-identity
  kind: database
  reference: UniProtKB:P41903
  locator: Entry 195, primaryAccession, genes[0], organism.taxonId, SGD cross-reference
    and sequence.value.
  snapshot_sha256: 565e67ba18329848dda258da48883a7e03ccb0f0f7b90dca0d2a080ef2d2608e
  support: supports
  summary: The S288C reference P41903 identifies TES1, also called PTE1, as YJR019C
    and links it to SGD:S000003780. The 349 residues match the reference sequence
    in Table S1. This comparison does not identify every residue in the preparations.
  accessed_at: '2026-12-28T08:46:06.280820Z'
- evidence_id: tes1-mito-study
  kind: primary_source
  reference: DOI:10.1016/j.celrep.2017.06.014
  locator: Table S1, Results - Summary of Study, A3697–H3697 and K3697–M3697.
  snapshot_sha256: 6ba5e58d420dccfa4369e75ce1c33796197fb236ac579bf43088004443da64e7
  support: supports
  summary: Row 3697 identifies YJR019C, P41903 and TES1. The authors include the protein
    in the high-confidence mitochondrial set and report membrane-potential-dependent
    import. List B denotes an earlier mitochondrial assignment from high-throughput
    work.
  accessed_at: '2026-12-28T08:46:06.283353Z'
- evidence_id: tes1-mito-protein
  kind: primary_source
  reference: DOI:10.1016/j.celrep.2017.06.014
  locator: Table S1, Results - Summary of Study, AO3697–AX3697.
  snapshot_sha256: 6ba5e58d420dccfa4369e75ce1c33796197fb236ac579bf43088004443da64e7
  support: supports
  summary: Group 1986 shows Tes1 in both the postmitochondrial supernatant and the
    purified mitochondrial fraction. In the separate mitochondrial comparison, group
    2089 was quantified in all four replicates. Its mean log2 ratio of purified to
    crude mitochondria was 0.119248. The mean alone does not establish localization.
  accessed_at: '2026-12-28T08:46:06.285565Z'
- evidence_id: tes1-mito-resolution
  kind: primary_source
  reference: DOI:10.1016/j.celrep.2017.06.014
  locator: Table S1, Results - Summary of Study, BE3697–BJ3697.
  snapshot_sha256: 6ba5e58d420dccfa4369e75ce1c33796197fb236ac579bf43088004443da64e7
  support: supports
  summary: The authors classified Tes1 group 806 in the combined matrix and inner
    membrane category. This profile cannot distinguish those two locations.
  accessed_at: '2026-12-28T08:46:06.287662Z'
- evidence_id: tes1-mito-dual
  kind: primary_source
  reference: PMID:28658629
  locator: PMC5494306.1, Results, Mitochondrial Proteins with Dual Localization, and
    Figure 6C.
  snapshot_sha256: ab2f9743a73c577a37e97da77ae21c372cd5b53414c489ea59706cc807c493f2
  support: supports
  summary: The authors report both a peroxisomal and a mitochondrial location for
    Tes1. The earlier peroxisomal assignment came from single-protein studies. The
    mitochondrial result does not localize the diene hydrolysis reaction.
  accessed_at: '2026-12-28T08:46:06.288000Z'
- evidence_id: tes1-mito-assay
  kind: primary_source
  reference: PMID:28658629
  locator: PMC5494306.1, Results, Mitochondrial Proteins with Dual Localization, and
    Figure 6B legend.
  snapshot_sha256: ab2f9743a73c577a37e97da77ae21c372cd5b53414c489ea59706cc807c493f2
  support: supports
  summary: The authors synthesized seven proteins in a cell-free system with radiolabeled
    methionine and tested import into isolated wild-type mitochondria. They report
    membrane-potential-dependent import without processing. This experiment differs
    from the protein A fractionation in panel A.
  accessed_at: '2026-12-28T08:46:06.288079Z'
- evidence_id: tes1-mito-matrix
  kind: primary_source
  reference: PMID:28658629
  locator: PMC5494306.1, Results, Mitochondrial Proteins with Dual Localization, final
    paragraph and Figure 6B.
  snapshot_sha256: ab2f9743a73c577a37e97da77ae21c372cd5b53414c489ea59706cc807c493f2
  support: supports
  summary: The authors interpret protection after swelling and protease treatment
    as translocation of the seven labeled proteins into the matrix. Tes1 is the protein
    in lanes 25–30 of panel B. The matrix assignment here applies to the import assay.
  accessed_at: '2026-12-28T08:46:06.288150Z'
- evidence_id: tes1-mito-figure
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/gr6.jpg
  locator: Figure 6, panels A–C. Panel B, lanes 25–30.
  snapshot_sha256: 2122d759fc133d19f703d3d938186fc9da363cfd3ca3c30383a898d9de82f2b3
  support: supports
  summary: Panel B identifies Tes1 among the radiolabeled proteins. The band persists
    after protease treatment and swelling with membrane potential. Without potential,
    the protease-treated lanes lack comparable protection. Tes1 does not appear among
    the nine protein A panels in A. Panel C shows both peroxisomal and mitochondrial
    locations.
  accessed_at: '2026-12-28T08:46:06.288564Z'
- evidence_id: tes1-mito-scope
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc1.pdf
  locator: Document S1, Tables S4B, S6 and S7, YJR019C rows, and yeast strains section,
    PDF pages 18–21.
  snapshot_sha256: df6965a750e713388342d3af9b948647ad22b6f56b9e39c4fd3b8746dd1ad7e3
  support: supports
  summary: The authors list Tes1 among prior high-throughput assignments, report import,
    retain a combined matrix and inner membrane category for mass spectrometry, and
    list the prior peroxisome assignment. The strain section lists BY4741, BY4742
    and YPH499 backgrounds. Figure 6B alone cannot specify one of them.
  accessed_at: '2026-12-28T08:46:06.302902Z'
- evidence_id: tes1-mito-groups
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc3.xlsx
  locator: Table S2, sheets A row 1935, B row 671, C row 1884, G row 695 and H row
    698.
  snapshot_sha256: 1792892f06a12d4e1c80644720d8f6fd9ec0c87be044224a914186946cdc60b5
  support: supports
  summary: The YJR019C rows identify groups 1986, 2089 and 806 in different assays.
    Group 2089 contains one protein with 67 unique peptides across replicates. Group
    806 has one protein and matches the three profile ratios in Table S1. Its sequence
    adds a terminal stop symbol after the same 349 residues.
  accessed_at: '2026-12-28T08:46:06.317193Z'
- evidence_id: tes1-mito-dispersion
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc3.xlsx
  locator: Table S2B, K671–L671 and Table S2C, H1884–K1884.
  snapshot_sha256: 1792892f06a12d4e1c80644720d8f6fd9ec0c87be044224a914186946cdc60b5
  support: context_only
  summary: The four log2 ratios are −0.05053, 0.27088, −0.12918 and 0.38582. Their
    mean is 0.1192475. The column labeled SEM gives 0.248055, matching the sample
    standard deviation. The standard error calculated from the four values is 0.124028.
  accessed_at: '2026-12-28T08:46:06.329386Z'
- evidence_id: tes1-mito-classification
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc4.xlsx
  locator: Table S3, High-confidence mito. proteome, A466–J466.
  snapshot_sha256: c2dc382128a4338e01153f530b0544b9d0e0e16b20bc02039f114a97a44e6f1a
  support: supports
  summary: The single TES1 row identifies YJR019C and P41903. It retains the combined
    matrix and inner membrane assignment. This is a summary from the same study.
  accessed_at: '2026-12-28T08:46:06.329800Z'
- evidence_id: redox-lysate
  kind: primary_source
  reference: PMID:7628449 Europe PMC indexed abstract
  locator: 'MED record, #/resultList/result/0/abstractText, MDH3 disruption.'
  summary: Disrupting MDH3 impaired fatty acid oxidation in intact yeast. Lysates
    retained normal activity. The mutant failed to grow on oleate and grew normally
    on the other nonfermentable carbon sources tested.
  snapshot_sha256: ad63e85678dce1d6ad2055a80e271db308632db0139a31e239ed2cacc944c8b3
  support: supports
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-backgrounds
  kind: primary_source
  reference: DOI:10.1038/s41598-017-11942-2 Supplementary Information, 41598_2017_11942_MOESM1_ESM.pdf
  locator: Supplementary Table 1, page 2, parental strains and MDH3 and GPD1 deletions.
  summary: The strain table includes both BY4741 and BY4742. It assigns the single
    mdh3 and gpd1 deletions and their combination to BY4741.
  snapshot_sha256: 39b9594bafeff56faf5c11744da7c28a058d87890142535026dff6b23ae606a2
  support: supports
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-oleate-growth
  kind: primary_source
  reference: PMID:28928432
  locator: Figure 2A and Results on redox balance during growth on oleate.
  summary: The gpd1 deletion grew much like wild type on oleate. Growth was poor without
    MDH3 and slightly poorer in the double deletion. The authors compared both plates
    and liquid cultures.
  snapshot_sha256: e7abf4105cdbb396e1dcc8162ea7b383a4c6f7fbb17b92f89f71fe97fa8ccdbc
  support: supports
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-c8
  kind: primary_source
  reference: PMID:28928432 PMC5605654, 41598_2017_11942_Fig2_HTML.jpg
  locator: Figure 2E, first five bars and the double deletion with empty vector. Caption
    and Methods, β-oxidation assays.
  summary: In oleate-grown cells, labeled octanoate oxidation was about 85% of wild
    type for gpd1Δ, 19% for mdh3Δ and 12% for the double deletion. These estimates
    come from bar heights. The caption reports three independent experiments and standard
    errors.
  snapshot_sha256: 1c17c7926a523fb67382ab99e20b680c98c4aff61b03e7cefd1c64261eab877b
  support: supports
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-growth-rescue
  kind: primary_source
  reference: PMID:28928432 PMC5605654, 41598_2017_11942_Fig2_HTML.jpg
  locator: Figure 2D, liquid oleate growth and plate comparisons.
  summary: The double mutant carrying Gpd1-GFP-PTS1 grew better on oleate than the
    vector control and remained below wild type. The ordinary Gpd1-GFP fusion gave
    little improvement in liquid oleate medium.
  snapshot_sha256: 1c17c7926a523fb67382ab99e20b680c98c4aff61b03e7cefd1c64261eab877b
  support: supports
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-rescue-plot
  kind: primary_source
  reference: PMID:28928432 PMC5605654, 41598_2017_11942_Fig2_HTML.jpg
  locator: Figure 2E, 41598_2017_11942_Fig2_HTML.jpg. Compare the last five bars.
  summary: In the double deletion the bar labeled GPD1-mCh-PTS1 reaches about 34%
    of wild-type octanoate oxidation. The vector, ordinary mCh fusion, PTS2 deletion
    and GFP bars lie near 9–13%. The plot reports activity relative to wild type.
  snapshot_sha256: 1c17c7926a523fb67382ab99e20b680c98c4aff61b03e7cefd1c64261eab877b
  support: supports
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-rescue-text
  kind: primary_source
  reference: PMID:28928432
  locator: Results paragraph citing Figure 2D–E and Methods on plasmid construction.
    Compare the panel labels.
  summary: The Results call the rescuing fusion Gpd1-GFP-PTS1 for growth and oxidation.
    The Methods describe Gpd1-mCherry-PTS1. Panel D labels the growth construct GFP-PTS1
    and panel E labels the oxidation construct mCh-PTS1.
  snapshot_sha256: e7abf4105cdbb396e1dcc8162ea7b383a4c6f7fbb17b92f89f71fe97fa8ccdbc
  support: context_only
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-c18
  kind: primary_source
  reference: PMID:43182557
  locator: Figure 5A, page 6, and Results on Mdh3 and Gpd1.
  summary: Loss of MDH3 lowered oleate oxidation by about 75%. The authors describe
    gpd1Δ as retaining normal activity. The double deletion retained about 10% of
    wild type. The legend specifies four technical replicates.
  snapshot_sha256: 3c5963baefc626870bbd19979948cb45eb43f7488b3f7d80db0b892b2db3e017
  support: supports
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-readout
  kind: primary_source
  reference: PMID:43182557
  locator: Materials and methods, yeast strains and fatty acid oxidation activity.
    Figure 5A–B.
  summary: The authors list BY4742 derivatives lacking MDH3, GPD1 or both. They summed
    labeled carbon dioxide and acid-soluble products from labeled fatty acid. This
    is a whole-cell oxidation readout.
  snapshot_sha256: 3c5963baefc626870bbd19979948cb45eb43f7488b3f7d80db0b892b2db3e017
  support: supports
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-carrier
  kind: primary_source
  reference: PMID:43182557
  locator: Figure 5B, first two bars from the bottom for wild type and the next two
    for mdh3Δ.
  summary: The oleate oxidation rate in mdh3Δ increased from approximately 12 to 47
    pmol per hour per million cells with Pmp47 from Debaryomyces hansenii. Wild type
    without that carrier gave about 52 in the same panel. Values are estimates from
    the bars.
  snapshot_sha256: 3c5963baefc626870bbd19979948cb45eb43f7488b3f7d80db0b892b2db3e017
  support: supports
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-proxy
  kind: primary_source
  reference: PMID:43182557
  locator: Figure 5C, page 6, lowest four bars. Results on CPT2-PTS1 and mass spectrometric
    metabolite analyses.
  summary: After palmitate exposure, cells expressing peroxisome-targeted CPT2 gave
    a hydroxy to keto C16 carnitine ratio near 38 in mdh3Δ and 3 in wild type. The
    ratio fell to about 10 with Pmp47 in mdh3Δ. The plot reports carnitine derivatives.
  snapshot_sha256: 3c5963baefc626870bbd19979948cb45eb43f7488b3f7d80db0b892b2db3e017
  support: supports
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-scheme
  kind: primary_source
  reference: PMID:43182557
  locator: Introduction, paragraph on the third step of the oxidation cycle, and Figure
    1A.
  summary: The authors link NADH formation at the hydroxyacyl-CoA dehydrogenase step
    to the malate and glycerol phosphate shuttles. They identify Fox2 as the bifunctional
    protein. Their introduction describes an L intermediate.
  snapshot_sha256: 3c5963baefc626870bbd19979948cb45eb43f7488b3f7d80db0b892b2db3e017
  support: context_only
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-matrix-method
  kind: primary_source
  reference: PMID:40524011 https://doi.org/10.1038/s44318-025-00486-1
  locator: PMC12317151.1, Figure 1B–C, G–J, Figure EV1 and Appendix Table S1, page
    9.
  summary: The reporters label the mitochondrial matrix or intermembrane space. Split
    GFP and protease protection tested reporter location. The reporter strains include
    MR6 and W303 derivatives. The FLAG tag belongs to the reporter.
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-matrix-contrast
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 Dataset EV1, 44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, MR6 IMS - MR6 Su9, row 10 and Normalized signal sum, row 881,
    YJR019C and P41903.
  summary: Tes1 has a reported log₂ difference of −5.002 for intermembrane space minus
    matrix in MR6. All four matrix signals exceed every available intermembrane space
    value in each wild-type background. One MR6 intermembrane space value and all
    eight control values are NA.
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-matrix-search
  kind: primary_source
  reference: PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245
    txt.zip
  locator: Data availability, PRIDE PXD057245, txt.zip, txt/proteinGroups.txt line
    1298 and txt/peptides.txt group 1296. Compare txt/summary.txt.
  summary: The search assigns 25 unique peptides to Tes1. The eight wild-type matrix
    runs have 10–20 peptides each identified by MS/MS. The corresponding intermembrane
    space runs have zero to four. One MR6 control has an MS/MS identification and
    another a match despite zero LFQ intensities.
  snapshot_sha256: c7259cf8cba97866fe0c0514c9d0f6a174025360a40b274a73879cf21b015c75
  support: supports
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-mdh3-identity
  kind: database
  reference: UniProtKB:P32419
  locator: '#/primaryAccession, #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/22
    and #/sequence/length'
  summary: The reviewed S288C entry for Mdh3 links YDL078C to SGD:S000002236. Its
    reference protein contains 343 residues.
  snapshot_sha256: 188495637343b0c0c7665e9a52f483057ab70f9d45d526560ab1382f9c1c92bd
  support: supports
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-mdh3-reaction
  kind: database
  reference: UniProtKB:P32419
  locator: '#/comments/0/reaction, including reactionCrossReferences and evidences'
  summary: The Mdh3 entry links EC 1.1.1.37 to the undirected Rhea reaction 21432.
    It writes oxidation of (S)-malate by NAD on the left-to-right reading. The proposed
    shuttle uses the reverse direction. The reaction annotation uses the PROSITE rule
    PRU10004. The separate SGD activity annotation cites an experiment.
  snapshot_sha256: 188495637343b0c0c7665e9a52f483057ab70f9d45d526560ab1382f9c1c92bd
  support: supports
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-mdh3-chemistry
  kind: database
  reference: RHEA:21434
  locator: Rhea release 142, rh:21432 rh:directionalReaction rh:21434, rh:21434 rh:substrates
    rh:21432_R and rh:products rh:21432_L.
  summary: The approved reductive direction is oxaloacetate + NADH + H(+) => (S)-malate
    + NAD(+). Charge and element counts balance. Rhea identifies the chemistry independently
    of its role in yeast.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-mdh3-activity
  kind: primary_source
  reference: PMID:1447211 Europe PMC indexed abstract
  locator: 'MED #/resultList/result/0/abstractText, purification, gene identification
    and immunochemical analysis.'
  summary: Mdh3 was purified from a haploid yeast strain lacking functional MDH1 and
    MDH2. The cloned sequence encodes 343 residues and ends in SKL. Immunochemical
    evidence supported organelle localization. This description does not identify
    the assay strain as S288C.
  snapshot_sha256: 0bce1547ce7faaf112a4b19a843f793c929652cc759cd9e7e58df24192044a3a
  support: supports
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-gpd1-identity
  kind: database
  reference: UniProtKB:Q00055
  locator: '#/primaryAccession, #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/30
    and #/sequence/length'
  summary: The reviewed S288C entry for Gpd1 links YDL022W to SGD:S000002180. Its
    reference protein contains 391 residues.
  snapshot_sha256: a87da4ce0188584719d216b3899bb491d398bd2c3ff11ff0462f72954c447834
  support: supports
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-gpd1-reaction
  kind: database
  reference: UniProtKB:Q00055
  locator: '#/comments/1/reaction, including reactionCrossReferences and evidences'
  summary: The Gpd1 entry links EC 1.1.1.8 to the undirected Rhea reaction 11092.
    It writes oxidation of sn-glycerol 3-phosphate by NAD on the left-to-right reading.
    The proposed shuttle uses the reverse direction. The entry cites PMID 8196651
    for this assignment.
  snapshot_sha256: a87da4ce0188584719d216b3899bb491d398bd2c3ff11ff0462f72954c447834
  support: supports
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-gpd1-chemistry
  kind: database
  reference: RHEA:11094
  locator: Rhea release 142, rh:11092 rh:directionalReaction rh:11094, rh:11094 rh:substrates
    rh:11092_R and rh:products rh:11092_L.
  summary: The approved reductive direction is dihydroxyacetone phosphate + NADH +
    H(+) => sn-glycerol 3-phosphate + NAD(+). Charge and element counts balance. Rhea
    identifies the chemistry independently of its role in yeast.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-gpd1-activity
  kind: primary_source
  reference: PMID:8196651 Europe PMC indexed abstract
  locator: 'MED #/resultList/result/0/abstractText, assignment of GPD1 and glycerol
    response to osmotic stress.'
  summary: The authors identified GPD1 as encoding a cytosolic NADH-dependent glycerol
    phosphate dehydrogenase. Loss of GPD1 strongly decreased glycerol production.
    This work does not address a second protein pool in peroxisomes.
  snapshot_sha256: 1b8652bb21a97a707036d7db83b8334cbf239e7bea9e7806534b68770bc5d45f
  support: supports
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-mdh3-marker
  kind: primary_source
  reference: PMID:36122347
  locator: Methods, Yeast library preparation and automated fluorescence microscopy.
    Figure 4A legend.
  summary: The screen compared GFP reporters with a Pex3-mCherry marker in cells expressing
    wild-type Pex5 or receptor variants. The PTS1 cargo library placed GFP at the
    N terminus. Images represent a single focal plane.
  snapshot_sha256: bd1fa2735e570da2205d22c420199da9eab3f4e6c202ccf54122de229e0a8790
  support: supports
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-mdh3-variant
  kind: primary_source
  reference: PMID:36122347
  locator: Results on PTS1 import, Figure 4A, category 3, and text describing Supplementary
    Figure 4C.
  summary: The authors detected no clear reduction of peroxisomal targeting for Lys1,
    Mdh3 or Cat2 with Pex5 S507D/S523D. Other reporters lost targeting in the same
    comparison. The cells retained the variant receptor.
  snapshot_sha256: bd1fa2735e570da2205d22c420199da9eab3f4e6c202ccf54122de229e0a8790
  support: supports
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-mdh3-loss
  kind: primary_source
  reference: PMID:36122347
  locator: Results following Figure 4A and Methods, Yeast library preparation, separate
    GFP-Mdh3 comparison in Supplementary Figure 4D.
  summary: GFP-Mdh3 was cytosolic when PEX5 or PEX8 was deleted. This comparison used
    separate control and deletion strains. The receptor variant that retained targeting
    differs from loss of Pex5.
  snapshot_sha256: bd1fa2735e570da2205d22c420199da9eab3f4e6c202ccf54122de229e0a8790
  support: supports
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-gpd1-puncta
  kind: primary_source
  reference: PMID:28928432
  locator: Figure 2B and caption, Results on the Gpd1 reporter in oleate-grown cells.
  summary: Some Gpd1-GFP puncta overlapped HcRed-PTS1 against a diffuse background.
    The pex3 comparison showed diffuse signal. The display enhanced the ordinary fusion
    relative to the version with an added targeting signal.
  snapshot_sha256: e7abf4105cdbb396e1dcc8162ea7b383a4c6f7fbb17b92f89f71fe97fa8ccdbc
  support: supports
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-gpd1-fractions
  kind: primary_source
  reference: PMID:28928432
  locator: Figure 2C, fractionation Results and Methods, oleate-grown cells.
  summary: Most Gpd1-GFP was in the supernatant. The version with an added C-terminal
    PTS1 sedimented mainly with the organelle pellet. Both reporters shifted to the
    supernatant in cells lacking Pex3. Sedimentation alone cannot identify the soluble
    pool.
  snapshot_sha256: e7abf4105cdbb396e1dcc8162ea7b383a4c6f7fbb17b92f89f71fe97fa8ccdbc
  support: supports
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-gpd1-blot
  kind: primary_source
  reference: DOI:10.1038/s41598-017-11942-2
  locator: Supplementary Figure 1, p. 3, full blots for Figure 2C. Compare pellet
    and supernatant within each lane group.
  summary: The anti-GFP blot shows a stronger pellet band for the added-PTS1 reporter
    than for Gpd1-GFP in the gpd1 background. Neither reporter shows comparable pellet
    enrichment in the gpd1 pex3 comparison. The Fox3 and Pgk1 blots show different
    fractionation patterns.
  snapshot_sha256: 39b9594bafeff56faf5c11744da7c28a058d87890142535026dff6b23ae606a2
  support: supports
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-shuttles
  kind: primary_source
  reference: PMID:28928432
  locator: Figure 1A–B and Discussion comparing glucose and oleate.
  summary: The authors propose two alternative reactions for oxidizing peroxisomal
    NADH. Mdh3 reduces oxaloacetate and Gpd1 reduces dihydroxyacetone phosphate. The
    cytosolic enzyme in the glycerol phosphate cycle could be Gpd1 or Gpd2.
  snapshot_sha256: e7abf4105cdbb396e1dcc8162ea7b383a4c6f7fbb17b92f89f71fe97fa8ccdbc
  support: supports
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-strain-series
  kind: primary_source
  reference: PMID:40524011 https://doi.org/10.1038/s44318-025-00486-1 Appendix, 44318_2025_486_MOESM1_ESM.pdf
  locator: Appendix Table S1, page 9. MR6 and W303 strains and reporter constructs.
  summary: The wild-type series include matrix and intermembrane space reporters in
    each of two genetic backgrounds. The reporters distinguish the labeled neighborhoods
    of endogenous proteins. Tes1 itself did not carry the reporter tag.
  snapshot_sha256: 915b7db897e781d93cf01c4b0d613660093195b33c8f3aa454b7d065bd0ba2ce
  support: supports
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-runs
  kind: primary_source
  reference: PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245
  locator: txt.zip, txt/summary.txt. Experiment and Raw file for the 24 wild-type
    runs.
  summary: S2 designates the MR6 series and S1 the W303 series. Each has four matrix,
    four intermembrane space and four control runs. The control files for S2_WT_2
    and S2_WT_4 map to MR6_2 and MR6_4.
  snapshot_sha256: 2f4eb5f748b158348196b530f6040a9ac4148a45b470cfbb80cef933fbff1563
  support: supports
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-peptides
  kind: primary_source
  reference: PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245
  locator: txt.zip, txt/peptides.txt. Sequence, uniqueness and positions for protein
    group 1296.
  summary: All 25 peptide IDs from group 1296 map to P41903 only in the deposited
    search. Each sequence matches the indicated interval of the Tes1 reference protein.
  snapshot_sha256: 1c9a90530e0e5352da4f976f4a7ed9936eb3aa89f25c41e8ec58baa03fbf5d21
  support: supports
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-lfq
  kind: primary_source
  reference: PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245
  locator: txt.zip, txt/proteinGroups.txt, line 1298. Compare LFQ intensity, identification
    type and MS/MS counts by run.
  summary: Matrix LFQ intensities exceed the intermembrane space intensities within
    each background, in agreement with the direction in Dataset EV1. S2_WT_2 has one
    peptide identified by MS/MS and S2_WT_4 has a match. Both controls have zero LFQ
    intensity. The workbook marks both entries NA.
  snapshot_sha256: c7259cf8cba97866fe0c0514c9d0f6a174025360a40b274a73879cf21b015c75
  support: context_only
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-methods
  kind: primary_source
  reference: PMID:40524011 https://doi.org/10.1038/s44318-025-00486-1
  locator: Methods, Analysis of mass spectrometry data. Data availability, Dataset
    1.
  summary: The authors describe MaxQuant 2.0.1.0 and matching between runs. They link
    the measurements to PXD057245.
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: context_only
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-parameters
  kind: primary_source
  reference: PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245
  locator: txt.zip, txt/parameters.txt, lines 2, 28 and 39.
  summary: The parameter table lists MaxQuant 2.6.4.0 and enables matching between
    runs and second peptides. The reason for the version difference is unresolved.
  snapshot_sha256: 2af280327bf287109488cd2ea531b62e0e13d55b996175c0cc92bf71a6143b0f
  support: context_only
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-carrier-design
  kind: primary_source
  reference: PMID:37759694 PMC10526880
  locator: Methods, yeast strains. Results section 3.4 and Figure 4 legend.
  summary: The 2023 authors used BJ1991 derivatives for labeled octanoate oxidation,
    BY4741 derivatives for spot growth and BY4742 derivatives for acylcarnitine measurements.
    They expressed the Debaryomyces hansenii carrier in Saccharomyces cerevisiae.
    The experiments test an alternative source of peroxisomal NAD⁺.
  snapshot_sha256: 46abb534ad0116b43f5c7edde94584b27326680b6e2c3abf914011604012f0ed
  support: context_only
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-carrier-genotypes
  kind: primary_source
  reference: PMID:37759694 PMC10526880, biomolecules-13-01294-s001.zip
  locator: biomolecules-2542382-supplementary.pdf, Table S2, pages 7–9. Compare the
    BJ1991, BY4741 and BY4742 entries.
  summary: Table S2 lists the BJ1991 double deletion with mdh3::LEU2 and gpd1::KanMX.
    The BY4742 series includes mdh3::KanMX. These comparisons use distinct strains
    and constructs.
  snapshot_sha256: a88510e33c228e42e43c9bbf13c53c9439226438b4b0bdac4e0323a89b73f377
  support: context_only
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-carrier-c8
  kind: primary_source
  reference: PMID:37759694 PMC10526880, biomolecules-13-01294-g004.jpg
  locator: Figure 4A–C. Compare the S. cerevisiae strains with and without DhPmp47.
  summary: The GFP fusion overlaps the peroxisomal marker. The octanoate bars rise
    from about 80 to 350 pmol per hour per million cells in mdh3Δ and from about 40
    to 300 in the double deletion with DhPmp47. Wild type without the carrier reaches
    about 320. Panel C separately shows better spot growth on oleate in both mutants.
  snapshot_sha256: 54559afa8c1f919b5c3635661a8eaa2613c4dedb96aa4faed06a3bc4da074c15
  support: context_only
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: redox-carrier-c18-proxy
  kind: primary_source
  reference: PMID:37759694 PMC10526880, biomolecules-13-01294-g004.jpg
  locator: Figure 4D–E. Compare the upper two bars and the cytosolic CPT2 control.
    See the Figure 4 legend for replicate type.
  summary: Panel D diagrams a model. Panel E uses peroxisome-targeted human CPT2.
    With DhPmp47, the hydroxy-C18:1 carnitine signal in mdh3Δ falls from about 9.6
    to 6 pmol per hour per million cells. The plot reports three technical replicates.
    The 2026 C16 ratio uses a different substrate and denominator.
  snapshot_sha256: 54559afa8c1f919b5c3635661a8eaa2613c4dedb96aa4faed06a3bc4da074c15
  support: context_only
  accessed_at: '2026-12-28T10:40:39.671062Z'
- evidence_id: odd-chain-status
  kind: primary_source
  reference: hdl:10183/7451 https://www.lume.ufrgs.br/bitstream/handle/10183/7451/000544699.pdf
  locator: Chapter III title and introduction, PDF pp. 90–95.
  summary: The dissertation labels Chapter III as a submitted manuscript. The authors
    used a bacterial polymer synthase targeted to yeast peroxisomes. Hydroxyacyl units
    recovered from polyhydroxyalkanoate (PHA) report a subset of the intermediates
    produced during oxidation.
  snapshot_sha256: 4e135d25b8816d131542fa8b3f959eff1de8fa360e9d9160bc74d38c5400f9ac
  support: context_only
  accessed_at: '2026-12-28T21:59:06.686655Z'
- evidence_id: odd-chain-strain
  kind: primary_source
  reference: hdl:10183/7451 https://www.lume.ufrgs.br/bitstream/handle/10183/7451/000544699.pdf
  locator: Chapter III, Methods §2.1, Results §3 and Figure 2 legend, PDF pp. 96,
    100 and 108.
  summary: Methods and the Figure 2 legend identify BJ1991 and its dci1 derivative.
    The Results paragraph calls the wild type BJ1999. The authors report a similar
    BY4742 comparison without a separate panel.
  snapshot_sha256: 4e135d25b8816d131542fa8b3f959eff1de8fa360e9d9160bc74d38c5400f9ac
  support: context_only
  accessed_at: '2026-12-28T21:59:06.686655Z'
- evidence_id: odd-chain-chain
  kind: primary_source
  reference: hdl:10183/7451 https://www.lume.ufrgs.br/bitstream/handle/10183/7451/000544699.pdf
  locator: Chapter III, Results §3 and Figure 1, PDF pp. 99 and 110.
  summary: The proposed pathway from 10Z,13Z-C19:2 involves Eci1 and Sps19 during
    shortening to 5Z-C11:1. The model then assigns oxidation to Pox1, yielding 2E,5Z-C11:2.
    These C11 thioesters were not isolated in the reporter comparison.
  snapshot_sha256: 4e135d25b8816d131542fa8b3f959eff1de8fa360e9d9160bc74d38c5400f9ac
  support: supports
  accessed_at: '2026-12-28T21:59:06.686655Z'
- evidence_id: odd-chain-marker
  kind: primary_source
  reference: hdl:10183/7451 https://www.lume.ufrgs.br/bitstream/handle/10183/7451/000544699.pdf
  locator: Chapter III, Results §3 and Figure 2A and B, PDF pp. 100 and 111.
  summary: Wild-type polymer contained a small saturated C11 signal (H11:0). The authors
    report it below detection after loss of DCI1. Unsaturated H11:1 remained the dominant
    odd-chain signal. Total PHA increased from 9.55 ± 0.48 to 11.8 ± 0.66 in the plotted
    dry-weight units.
  snapshot_sha256: 4e135d25b8816d131542fa8b3f959eff1de8fa360e9d9160bc74d38c5400f9ac
  support: supports
  accessed_at: '2026-12-28T21:59:06.686655Z'
- evidence_id: odd-chain-discord
  kind: primary_source
  reference: hdl:10183/7451 https://www.lume.ufrgs.br/bitstream/handle/10183/7451/000544699.pdf
  locator: Chapter III, Results §3, Figure 2 legend and graph, PDF pp. 100, 108 and
    111.
  summary: The text gives H11:1 as 68 and 74 mol% in wild type and dci1. The bars
    are closer to 45 and 51 on the displayed scale. Both indicate an increase. The
    basis for the numerical discrepancy is unclear.
  snapshot_sha256: 4e135d25b8816d131542fa8b3f959eff1de8fa360e9d9160bc74d38c5400f9ac
  support: context_only
  accessed_at: '2026-12-28T21:59:06.686655Z'
- evidence_id: odd-chain-controls
  kind: primary_source
  reference: hdl:10183/7451 https://www.lume.ufrgs.br/bitstream/handle/10183/7451/000544699.pdf
  locator: Chapter III, Results §3, PDF p. 100, comparisons without panels.
  summary: The authors report no substantial change in polymer amount or composition
    for cta1 or cit2 mutants. They report no polymer from the C19 substrate for eci1
    or sps19 mutants. The latter losses can block metabolism before the C11 branch.
  snapshot_sha256: 4e135d25b8816d131542fa8b3f959eff1de8fa360e9d9160bc74d38c5400f9ac
  support: supports
  accessed_at: '2026-12-28T21:59:06.686655Z'
- evidence_id: odd-chain-yeast
  kind: primary_source
  reference: hdl:10183/7451 https://www.lume.ufrgs.br/bitstream/handle/10183/7451/000544699.pdf
  locator: Chapter III, Results §3, PDF p. 101, multicopy complementation paragraph.
  summary: The authors report that a yeast DCI1 plasmid restored detectable H11:0
    in the dci1 mutant on the C19 substrate. This result is described without a figure.
    It cannot identify the immediate enzyme or quantify restoration.
  snapshot_sha256: 4e135d25b8816d131542fa8b3f959eff1de8fa360e9d9160bc74d38c5400f9ac
  support: supports
  accessed_at: '2026-12-28T21:59:06.686655Z'
- evidence_id: odd-chain-multicopy
  kind: primary_source
  reference: hdl:10183/7451 https://www.lume.ufrgs.br/bitstream/handle/10183/7451/000544699.pdf
  locator: Chapter III, Figure 3 and Figure 4, legends and Results, PDF pp. 101, 108–109
    and 112–113.
  summary: In BY4742, extra copies of DCI1, ECI1 or SPS19 increased the respective
    RNA signals on oleate. In the separate C19 comparison, the authors found no significant
    shift in polymer composition after overexpression in wild type. The RNA experiment
    does not measure catalytic activity.
  snapshot_sha256: 4e135d25b8816d131542fa8b3f959eff1de8fa360e9d9160bc74d38c5400f9ac
  support: context_only
  accessed_at: '2026-12-28T21:59:06.686655Z'
- evidence_id: odd-chain-capture
  kind: primary_source
  reference: hdl:10183/7451 https://www.lume.ufrgs.br/bitstream/handle/10183/7451/000544699.pdf
  locator: Chapter III, Results and Discussion, PDF pp. 99–100 and 102, and Figure
    1 on PDF p. 110.
  summary: The proposed direct Fox2 hydration product retains the 4E bond. The reporter
    poorly incorporates 3-hydroxyacyl species with a double bond at carbon 4. A small
    or missing polymer peak cannot exclude the direct hydration route.
  snapshot_sha256: 4e135d25b8816d131542fa8b3f959eff1de8fa360e9d9160bc74d38c5400f9ac
  support: supports
  accessed_at: '2026-12-28T21:59:06.686655Z'
- evidence_id: odd-chain-reporter
  kind: primary_source
  reference: PMID:16040662 https://pmc.ncbi.nlm.nih.gov/articles/PMC1183386/
  locator: Yeast methods and Results on complementation of dci1Δ.
  summary: BY4742 and its YOR180C deletion derivative carried a peroxisome-targeted
    bacterial PHA synthase. The rescue strain expressed the Arabidopsis At5g43280
    product. The authors credit earlier unpublished reporter work by Bogdawa and colleagues.
  snapshot_sha256: 088d2f7cba59cedb6dc695b315405b226b167ada3bdcb2794e0c5613707d1824
  support: context_only
  accessed_at: '2026-12-28T21:59:06.686655Z'
- evidence_id: odd-chain-model
  kind: primary_source
  reference: PMID:16040662 https://pmc.ncbi.nlm.nih.gov/articles/PMC1183386/ https://cdn.ncbi.nlm.nih.gov/pmc/blobs/52fc/1183386/c61101e85569/pp1381947f04.jpg
  locator: Figure 4, central C11 interconversions and Figure 4 legend.
  summary: The yeast pathway diagram names Eci1 for the reversible shift between 2E,5Z
    and 3E,5Z C11 thioesters. It assigns the next shift to Dci1. The diagram proposes
    the enzymes. The chromatograms show downstream monomers.
  snapshot_sha256: a7874c2260e8cda035ab192bbdb7e3e57ac9452572282ce83101219e863d39f0
  support: supports
  accessed_at: '2026-12-28T21:59:06.686655Z'
- evidence_id: odd-chain-reduction
  kind: primary_source
  reference: PMID:16040662 https://pmc.ncbi.nlm.nih.gov/articles/PMC1183386/ https://cdn.ncbi.nlm.nih.gov/pmc/blobs/52fc/1183386/c61101e85569/pp1381947f04.jpg
  locator: Figure 4, branches downstream of the 2E,4E C11 diene, and Results on complementation.
  summary: The scheme places Sps19 before Eci1 and Fox2 on the route to 3-hydroxyundecanoyl-CoA.
    Direct hydration of the 2E,4E diene would yield the poorly captured 4E hydroxy
    intermediate instead.
  snapshot_sha256: a7874c2260e8cda035ab192bbdb7e3e57ac9452572282ce83101219e863d39f0
  support: supports
  accessed_at: '2026-12-28T21:59:06.686655Z'
- evidence_id: odd-chain-chrom
  kind: primary_source
  reference: PMID:16040662 https://pmc.ncbi.nlm.nih.gov/articles/PMC1183386/ https://cdn.ncbi.nlm.nih.gov/pmc/blobs/52fc/1183386/959624596a2d/pp1381947f05.jpg
  locator: Figure 5A and B, GC/MS traces at m/z 103 and associated Results.
  summary: Both C11 monomers are marked in BY4742 after oxidation of 10Z,13Z-nonadecadienoic
    acid. Only H11:1 is detectable in the dci1 strain. These peaks report the polymer
    composition and do not measure conversion of the 3,5 diene directly.
  snapshot_sha256: d1ab4caccc0ea7ee7aaad7c7be429e296a2349015f36a84e8f917da5fbd49f35
  support: supports
  accessed_at: '2026-12-28T21:59:06.686655Z'
- evidence_id: odd-chain-plant
  kind: primary_source
  reference: PMID:16040662 https://pmc.ncbi.nlm.nih.gov/articles/PMC1183386/
  locator: Figure 5C, Figure 3C and Results on biochemical activity and complementation.
  summary: The H11:0 peak reappeared with plant AtDCI1 in the yeast mutant. The biochemical
    diene assay in Figure 3C also concerns the plant enzyme. It cannot establish the
    activity of purified yeast Dci1.
  snapshot_sha256: 088d2f7cba59cedb6dc695b315405b226b167ada3bdcb2794e0c5613707d1824
  support: supports
  accessed_at: '2026-12-28T21:59:06.686655Z'
- evidence_id: odd-chain-select
  kind: primary_source
  reference: PMID:16040662 https://pmc.ncbi.nlm.nih.gov/articles/PMC1183386/
  locator: Results, Figure 4 and Figure 5 legend, H11:1 assignment.
  summary: The authors identify H11:1 as 3-hydroxy-5-cis-undecenoic acid. In the proposed
    route Fox2 hydrates 2E,5Z-C11:2 before any 3,5 intermediate is required. H11:1
    can therefore persist without the diene rearrangement.
  snapshot_sha256: 088d2f7cba59cedb6dc695b315405b226b167ada3bdcb2794e0c5613707d1824
  support: supports
  accessed_at: '2026-12-28T21:59:06.686655Z'
- evidence_id: odd-chain-double
  kind: primary_source
  reference: PMID:18657232 https://doi.org/10.1111/j.1365-313x.2008.03635.x
  locator: Experimental procedures, p. 739, Yeast strains and plasmid construction.
    Figures 8 and 9.
  summary: The authors used an eci1 dci1 double mutant in the BY4742 series with a
    peroxisomal PHA reporter. The yeast ScECI1 insert came from p423GPD-ScECI1 and
    was expressed from p413GPD. The plant genes were tested separately.
  snapshot_sha256: 9076275fe28bf8c35c99af82896b1e256844a8bc20f21d8d83fa8a5dc420af7b
  support: context_only
  accessed_at: '2026-12-28T21:59:06.686655Z'
- evidence_id: odd-chain-c17
  kind: primary_source
  reference: PMID:18657232 https://doi.org/10.1111/j.1365-313x.2008.03635.x
  locator: Figure 8a, p. 735 and associated Results on p. 734.
  summary: With 10Z-heptadecenoic acid, the odd-chain monomer total was 12 ± 3 µg
    per g dry weight for the double mutant with empty vector, 439 ± 10 with yeast
    ECI1 and 402 ± 78 for wild type. The authors report a significant increase over
    vector with ECI1.
  snapshot_sha256: 9076275fe28bf8c35c99af82896b1e256844a8bc20f21d8d83fa8a5dc420af7b
  support: supports
  accessed_at: '2026-12-28T21:59:06.686655Z'
- evidence_id: odd-chain-c13
  kind: primary_source
  reference: PMID:18657232 https://doi.org/10.1111/j.1365-313x.2008.03635.x
  locator: Figure 7a and Figure 8b and legend, pp. 734–735.
  summary: With saturated tridecanoic acid, the double mutant produced substantial
    polymer even with empty vector. The authors report a significant increase over
    vector only in the unsaturated C17 comparison. The saturated control demonstrates
    reporter capacity despite the two deletions.
  snapshot_sha256: 9076275fe28bf8c35c99af82896b1e256844a8bc20f21d8d83fa8a5dc420af7b
  support: supports
  accessed_at: '2026-12-28T21:59:06.686655Z'
- evidence_id: odd-chain-c19
  kind: primary_source
  reference: PMID:18657232 https://doi.org/10.1111/j.1365-313x.2008.03635.x
  locator: Figure 9 and associated Results, pp. 735–736.
  summary: With 10Z,13Z-nonadecadienoic acid, yeast ECI1 in the double mutant increased
    H11:1. The authors report no significant H11:0 increase. The small residual signal
    is distinct from the large wild-type H11:0 peak.
  snapshot_sha256: 9076275fe28bf8c35c99af82896b1e256844a8bc20f21d8d83fa8a5dc420af7b
  support: supports
  accessed_at: '2026-12-28T21:59:06.686655Z'
- evidence_id: odd-chain-early
  kind: primary_source
  reference: PMID:18657232 https://doi.org/10.1111/j.1365-313x.2008.03635.x
  locator: Figure 7b and c, p. 734, steps before the C11 branch.
  summary: The C17 model places Sps19 and then Eci1 at the 2E,4Z C11 intermediate.
    The C19 model draws an earlier Sps19 and Eci1 sequence at C13. An upstream defect
    can prevent the formation of either C11 marker from C19.
  snapshot_sha256: 9076275fe28bf8c35c99af82896b1e256844a8bc20f21d8d83fa8a5dc420af7b
  support: supports
  accessed_at: '2026-12-28T21:59:06.686655Z'
- evidence_id: odd-chain-late
  kind: primary_source
  reference: PMID:18657232 https://doi.org/10.1111/j.1365-313x.2008.03635.x
  locator: Figure 7c, p. 734, left and right branches.
  summary: The authors label the first C11 positional shift only as an isomerization.
    Their proposed left branch runs through the 3E,5Z and 2E,4E dienes, then Sps19,
    Eci1 and Fox2 to H11:0. Direct hydration of the 2E,5Z precursor yields H11:1 on
    the right.
  snapshot_sha256: 9076275fe28bf8c35c99af82896b1e256844a8bc20f21d8d83fa8a5dc420af7b
  support: supports
  accessed_at: '2026-12-28T21:59:06.686655Z'
- evidence_id: odd-chain-table
  kind: primary_source
  reference: PMID:18657232 https://doi.org/10.1111/j.1365-313x.2008.03635.x
  locator: Table 1 and Results on in vitro activity, p. 736.
  summary: In bacterial extracts expressing yeast Eci1, the coupled 3E-hexenoyl-CoA
    assay gave 0.91 ± 0.28 µmol per minute per mg (n = 3). The plant AtDCI1 control
    was below detection. This assay measures the trans-3 to trans-2 direction with
    downstream coupling enzymes.
  snapshot_sha256: 9076275fe28bf8c35c99af82896b1e256844a8bc20f21d8d83fa8a5dc420af7b
  support: supports
  accessed_at: '2026-12-28T21:59:06.686655Z'
- evidence_id: odd-chain-construct
  kind: primary_source
  reference: PMID:10455114 https://doi.org/10.1074/jbc.274.35.24514
  locator: Table I, p. 24515, yAG922 and yAG958, and Experimental Procedures on the
    same page.
  summary: The positional isomerization assay compared a BJ1991 eci1 deletion carrying
    vector with material overexpressing Dci1 from pAG774 in the same deletion background.
    Endogenous Pox1 and added rat di-isomerase supplied the flanking reactions.
  snapshot_sha256: 072ce8a0693c6d1d8502f60a515efa412618a5563a7a09a1f7573a836eb036d8
  support: context_only
  accessed_at: '2026-12-28T21:59:06.686655Z'
- evidence_id: odd-chain-reverse
  kind: primary_source
  reference: PMID:10455114 https://doi.org/10.1074/jbc.274.35.24514
  locator: Results, p. 24519, Dci1-enriched extracts, yAG922 and yAG958.
  summary: The authors report generation of a C20 3,5 intermediate from a 2,5 precursor
    in the Dci1-enriched eci1 deletion preparation. They give no trace for this comparison.
    Activity with trans-3-hexenoyl-CoA in the opposite direction was below detection.
  snapshot_sha256: 072ce8a0693c6d1d8502f60a515efa412618a5563a7a09a1f7573a836eb036d8
  support: supports
  accessed_at: '2026-12-28T21:59:06.686655Z'
- evidence_id: odd-chain-distinction
  kind: primary_source
  reference: PMID:10455114 https://doi.org/10.1074/jbc.274.35.24514
  locator: Figures 5 and 6 and corresponding Results, pp. 24519–24520.
  summary: Figure 5 starts with the 3,5 substrate and uses a dci1 deletion with added
    DCI1 copies. Figure 6 tests growth on petroselinate. Neither is the eci1 deletion
    extract comparison for the earlier 2,5 to 3,5 shift.
  snapshot_sha256: 072ce8a0693c6d1d8502f60a515efa412618a5563a7a09a1f7573a836eb036d8
  support: context_only
  accessed_at: '2026-12-28T21:59:06.686655Z'
- evidence_id: c14-47466
  kind: database
  reference: RHEA:47466 https://www.rhea-db.org/rhea/47466
  locator: Rhea 142 RDF, rh:47464 rh:directionalReaction rh:47466. Substrates 47464_R,
    products 47464_L, rh:contains1 and rh:compound for each participant.
  summary: (2E,5Z)-tetradecadienoyl-CoA => (3E,5Z)-tetradecadienoyl-CoA. The reaction
    runs from 47464_R to 47464_L with coefficient one for each participant. Rhea places
    this direction under RHEA:45230.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T09:15:02.372163Z'
- evidence_id: c14-47470
  kind: database
  reference: RHEA:47470 https://www.rhea-db.org/rhea/47470
  locator: Rhea 142 RDF, rh:47468 rh:directionalReaction rh:47470. Substrates 47468_R,
    products 47468_L, rh:contains1 and rh:compound for each participant.
  summary: (3E,5Z)-tetradecadienoyl-CoA => (2E,4E)-tetradecadienoyl-CoA. The reaction
    runs from 47468_R to 47468_L with coefficient one for each participant. Rhea places
    this direction under RHEA:45241.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T09:15:02.372163Z'
- evidence_id: c14-47473
  kind: database
  reference: RHEA:47473 https://www.rhea-db.org/rhea/47473
  locator: Rhea 142 RDF, rh:47472 rh:directionalReaction rh:47473. Substrates 47472_L,
    products 47472_R, rh:contains1 and rh:compound for each participant.
  summary: (2E,4E)-tetradecadienoyl-CoA + NADPH + H(+) => (3E)-tetradecenoyl-CoA +
    NADP(+). The reaction runs from 47472_L to 47472_R with coefficient one for each
    participant. Rhea places this direction under RHEA:45913.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T09:15:02.372163Z'
- evidence_id: c14-47477
  kind: database
  reference: RHEA:47477 https://www.rhea-db.org/rhea/47477
  locator: Rhea 142 RDF, rh:47476 rh:directionalReaction rh:47477. Substrates 47476_L,
    products 47476_R, rh:contains1 and rh:compound for each participant.
  summary: (3E)-tetradecenoyl-CoA => (2E)-tetradecenoyl-CoA. The reaction runs from
    47476_L to 47476_R with coefficient one for each participant. Rhea places this
    direction under RHEA:45229.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T09:15:02.372163Z'
- evidence_id: c14-55045
  kind: database
  reference: RHEA:55045 https://www.rhea-db.org/rhea/55045
  locator: Rhea 142 RDF, rh:55044 rh:directionalReaction rh:55045. Substrates 55044_L,
    products 55044_R, rh:contains1 and rh:compound for each participant.
  summary: (3E,5Z)-tetradecadienoyl-CoA + H2O => (3E,5Z)-tetradecadienoate + CoA +
    H(+). The reaction runs from 55044_L to 55044_R with coefficient one for each
    participant. Rhea places this direction under RHEA:67681.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T09:15:02.372163Z'
- evidence_id: c14-entry
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: SBML compartment p, r_2247, r_2265 and r_2299. Species s_2900, s_2901,
    s_2913 and s_2930.
  summary: The model assigns YGL205W to oxidize the 5Z C14 ester with oxygen and release
    peroxide. Its 2E,5Z product s_2901 can enter hydration or isomerization. The neutral
    product has a chemical name and formula but lacks a ChEBI link.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-29T09:15:02.372163Z'
- evidence_id: c14-shift
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: SBML r_2299, YLR284C, reactant s_2901 and product s_2930 in p.
  summary: The model assigns the 2E,5Z to 3E,5Z shift on C14 to Eci1. Its product
    maps to CHEBI:72001. This direction differs from the 3E to 2E shift assigned to
    the same gene after reduction.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-29T09:15:02.372163Z'
- evidence_id: c14-diene
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: SBML r_2302, s_2930, s_2933, geneProductAssociation and PubMed annotation.
  summary: The model assigns YOR180C to conversion of the 3E,5Z C14 diene to the 2E,4E
    diene. The product maps to CHEBI:88084. The reaction cites PMID 12697341, a review.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-29T09:15:02.372163Z'
- evidence_id: c14-reduce
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: SBML r_2304, YNL202W, substrates s_2933, s_1215 and s_0801, products s_2931
    and s_1211.
  summary: The model consumes the 2E,4E C14 ester, NADPH and a proton. It assigns
    Sps19 to production of the 3E monoene and NADP. The acyl species are neutral,
    and the nicotinamide cofactors carry charges of −4 and −3.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-29T09:15:02.372163Z'
- evidence_id: c14-return
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: SBML r_2300, r_0125 and r_2250. Species s_2931, s_0801 and s_1519.
  summary: The model assigns YLR284C to convert a neutral 3E C14 ester to a 2E ester
    of charge −4 and four protons. The latter ester also arises from oxidation of
    a saturated substrate. YKR009C uses this shared product for hydration.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-29T09:15:02.372163Z'
- evidence_id: c14-coupling
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: SBML listOfReactions, all entries containing s_2930, s_2933 or s_2931,
    and listOfSpecies boundaryCondition.
  summary: Each of these internal species has one producer and one consumer at unit
    stoichiometry. The four forward reactions r_2299, r_2302, r_2304 and r_2300 therefore
    carry equal flux at steady state in this model. Their lower bounds allow zero
    flux.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-29T09:15:02.372163Z'
- evidence_id: c14-dodeca
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: SBML s_2932 name and ChEBI annotation, r_2301 and r_2303.
  summary: The C12 intermediate between isomerization and reduction carries the name
    trans-2,trans-4-dodecadienoyl-CoA and the identifier CHEBI:28002.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: context_only
  accessed_at: '2026-12-29T09:15:02.372163Z'
- evidence_id: c14-dodecaid
  kind: authority
  reference: CHEBI:28002 http://purl.obolibrary.org/obo/CHEBI_28002
  locator: ChEBI 255, CHEBI:28002 rdfs:label and chemrof:generalized_empirical_formula.
  summary: CHEBI:28002 denotes the 3Z,6Z dodecadienoyl ester. Its formula agrees with
    s_2932 but both double-bond positions and configurations differ from the model
    name.
  snapshot_sha256: 0ba17c92a523417159ddd4347d4f515b241247a6d97597b6364c77594ab7cb11
  support: context_only
  accessed_at: '2026-12-29T09:15:02.372163Z'
- evidence_id: c14-stereo
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: SBML r_2265, gene YKR009C and product s_2913, name and ChEBI annotation.
  summary: The model calls the product of C14 diene hydration an R hydroxy ester and
    links it to CHEBI:88072.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: context_only
  accessed_at: '2026-12-29T09:15:02.372163Z'
- evidence_id: c14-stereoid
  kind: authority
  reference: CHEBI:88072 http://purl.obolibrary.org/obo/CHEBI_88072
  locator: ChEBI 255, rdfs:label for CHEBI:88072 and CHEBI:87705 and RO:0018034 from
    CHEBI:88072.
  summary: The neutral compound CHEBI:88072 and its conjugate base CHEBI:87705 both
    have 3S,5Z configuration. Normalizing charge cannot change the stereocenter to
    3R.
  snapshot_sha256: 0ba17c92a523417159ddd4347d4f515b241247a6d97597b6364c77594ab7cb11
  support: context_only
  accessed_at: '2026-12-29T09:15:02.372163Z'
- evidence_id: c14-acids
  kind: authority
  reference: CHEBI:71586 http://purl.obolibrary.org/obo/CHEBI_71586
  locator: ChEBI 255, RO:0018034 restrictions on CHEBI:72001, CHEBI:88084 and CHEBI:88083.
    Direct parents of the conjugate bases.
  summary: The conjugate bases of the neutral C14 species are CHEBI:71586, CHEBI:87712
    and CHEBI:87710 respectively. These belong to the 3E,5Z diene, 2E,4E diene and
    3E monoene classes CHEBI:85110, CHEBI:85111 and CHEBI:58521.
  snapshot_sha256: 0ba17c92a523417159ddd4347d4f515b241247a6d97597b6364c77594ab7cb11
  support: supports
  accessed_at: '2026-12-29T09:15:02.372163Z'
- evidence_id: c14-precursor
  kind: authority
  reference: CHEBI:71586 http://purl.obolibrary.org/obo/CHEBI_71586
  locator: ChEBI 255, CHEBI:87701 and CHEBI:71586 labels, charges, formulas and rdfs:subClassOf.
  summary: CHEBI:87701 and CHEBI:71586 are distinct C14 dienes of charge −4. The first
    belongs to CHEBI:85097 and CHEBI:58856. The second belongs to CHEBI:85110. Both
    retain the 5Z bond.
  snapshot_sha256: 0ba17c92a523417159ddd4347d4f515b241247a6d97597b6364c77594ab7cb11
  support: supports
  accessed_at: '2026-12-29T09:15:02.372163Z'
- evidence_id: c14-product
  kind: authority
  reference: CHEBI:61405 http://purl.obolibrary.org/obo/CHEBI_61405
  locator: ChEBI 255, CHEBI:61405, CHEBI:85097 and CHEBI:58856, labels and rdfs:subClassOf.
  summary: CHEBI:61405 is the 2E C14 monoene of charge −4. It belongs to CHEBI:85097,
    a subclass of the trans-2 substrate class CHEBI:58856.
  snapshot_sha256: 0ba17c92a523417159ddd4347d4f515b241247a6d97597b6364c77594ab7cb11
  support: supports
  accessed_at: '2026-12-29T09:15:02.372163Z'
- evidence_id: c14-routes
  kind: prior_review
  reference: PMID:12697341 https://academic.oup.com/femsre/article/27/1/35/500066
  locator: Section 4.3, paragraph comparing trans,trans and trans,cis 2,4 intermediates.
  summary: The review describes direct use of the trans,trans diene by Fox2 and a
    sequence through Sps19 and Eci1 for the trans,cis form. The model assigns reduction
    to the trans,trans C14 diene as well.
  snapshot_sha256: 38ab0ad73b87b838187dd24272c17034931388b5f579d00f3cc5ca15a7ad726b
  support: context_only
  accessed_at: '2026-12-29T09:15:02.372163Z'
- evidence_id: c14-enzyme
  kind: prior_review
  reference: PMID:12697341 https://academic.oup.com/femsre/article/27/1/35/500066
  locator: Section 4.3, discussion of Dci1 and Eci1, overproduction and purification.
    References 149–150.
  summary: The review reports activity in soluble extracts after overproduction and
    difficulty obtaining active purified yeast Dci1. It cites the earlier Geisbrecht
    and Gurvitz studies. The review and the model citation do not supply independent
    enzyme assays.
  snapshot_sha256: 38ab0ad73b87b838187dd24272c17034931388b5f579d00f3cc5ca15a7ad726b
  support: context_only
  accessed_at: '2026-12-29T09:15:02.372163Z'
- evidence_id: c14-pte
  kind: primary_source
  reference: PMID:19830908 https://pmc.ncbi.nlm.nih.gov/articles/PMC3005976/
  locator: PMC3005976, P5, P12, P14–P16, Scheme 1 and Figure 3.
  summary: The authors prepared and purified C14 thioesters, measured free thiol at
    412 nm with the MBP fusion and proposed release of the acid from compound VI.
    The separate 300 nm diene rearrangement experiment used C8. It did not follow
    the fate of the C14 substrate.
  snapshot_sha256: 9d28c1e89180fbb25b096340b1928f7f54bf82dc650b10ed32653ed67487e3e1
  support: supports
  accessed_at: '2026-12-29T09:15:02.372163Z'
- evidence_id: c14-deletion
  kind: primary_source
  reference: PMID:19830908 https://pmc.ncbi.nlm.nih.gov/articles/PMC3005976/
  locator: PMC3005976, P16, Table 2, Figures 4 and 5.
  summary: The YOR180C deletion extract retained conversion of the 3,5 C8 diene and
    showed higher activity than the parent. The purified MBP fusion lacked detectable
    activity. The result does not identify the catalyst for the C14 substrate.
  snapshot_sha256: 9d28c1e89180fbb25b096340b1928f7f54bf82dc650b10ed32653ed67487e3e1
  support: supports
  accessed_at: '2026-12-29T09:15:02.372163Z'
- evidence_id: c14-reentry
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: SBML r_2250, YKR009C, s_1519, s_0809 and s_0054, species name.
  summary: The C14 monoene enters a hydration reaction in the model. Its product s_0054
    is explicitly named as the S hydroxy ester. This product conflicts with the stereochemistry
    supported by the yeast Fox2 study.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: context_only
  accessed_at: '2026-12-29T09:15:02.372163Z'
- evidence_id: c14-release
  kind: database
  reference: v9.1.2 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.1.2/model/yeast-GEM.xml
  locator: Yeast-GEM v9.1.2, peroxisomal reactions 2247, 2250, 2265, 2293, 2299, 2300–2304
    and their species, compared with v9.0.2.
  summary: Both releases agree on the ten reaction balances, bounds and gene rules.
    They share the C12 name conflict, the 3S identifier on the product of C14 diene
    hydration and the S label on s_0054. The two versions share model history.
  snapshot_sha256: 1d107f1d5508324ff82b05bb4c974b41711cdf1599733aabe92ace150ea4808f
  support: context_only
  accessed_at: '2026-12-29T09:15:02.372163Z'
- evidence_id: c14-scope-35951481
  kind: database
  reference: med-35951481 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A35951481+AND+SRC%3AMED&resultType=core&format=json
  locator: Europe PMC MED record 35951481, article title and organism scope of the
    associated Rhea citation.
  summary: The linked review concerns human peroxisomes. The oxidation and hydration
    entries 86592 and 86596 are preliminary in Rhea 142.
  snapshot_sha256: 689ecd81f254218c56100b0337613cb5198afefec0939a29b0874c8afb00e7b5
  support: context_only
  accessed_at: '2026-12-29T09:15:02.372163Z'
- evidence_id: c14-scope-11781327
  kind: database
  reference: med-11781327 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A11781327+AND+SRC%3AMED&resultType=core&format=json
  locator: Europe PMC MED record 11781327, article title and organism scope of the
    associated Rhea citation.
  summary: The isomerase study used rat liver. The 47466 and 47477 equations describe
    chemical directions without identifying the yeast catalyst.
  snapshot_sha256: b52da3e5e2ac716dfbe76c66a67ee2684d86be078b0fc7eb70d34874f83e725b
  support: context_only
  accessed_at: '2026-12-29T09:15:02.372163Z'
- evidence_id: c14-scope-18576672
  kind: database
  reference: med-18576672 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A18576672+AND+SRC%3AMED&resultType=core&format=json
  locator: Europe PMC MED record 18576672, article title and organism scope of the
    associated Rhea citation.
  summary: The study concerns an Escherichia coli thioesterase. The yeast Tes1 proposal
    uses the separate yeast fusion and deletion study.
  snapshot_sha256: d5b28bf5151074786b4ca97da0366d46245d39d0fe188caf4f3cce7ffcf9f6a9
  support: context_only
  accessed_at: '2026-12-29T09:15:02.372163Z'
- evidence_id: eci-control-oaf
  kind: database
  reference: UniProtKB:P39720 https://rest.uniprot.org/uniprotkb/P39720.json
  locator: P39720, genes[0], organism, comments[0–1] and SGD cross-reference 18.
  summary: OAF1 at YAL051W encodes the S288C transcription factor P39720. The entry
    describes its association with Pip2 in transcriptional activation of fatty acid
    oxidation genes.
  snapshot_sha256: 6ce8a06b600464dd7eae1a2c972262162e33c0ebf36e1dbcb2132937508a7809
  support: supports
  accessed_at: '2026-12-29T12:57:26.317803Z'
- evidence_id: eci-control-pip
  kind: database
  reference: UniProtKB:P52960 https://rest.uniprot.org/uniprotkb/P52960.json
  locator: P52960, genes[0], organism, comments[0–1] and SGD cross-reference 20.
  summary: The S288C PIP2 gene at YOR363C also has the name OAF2. Its product P52960
    associates with Oaf1 in transcriptional activation of fatty acid oxidation genes.
  snapshot_sha256: b8c58a92c830efd1e3679543d644b2edfd1b38201deec2ccf619bdda8afd5a04
  support: supports
  accessed_at: '2026-12-29T12:57:26.317803Z'
- evidence_id: eci-control-eci
  kind: database
  reference: Entrez:850990 https://www.ncbi.nlm.nih.gov/gene/850990
  locator: Gene-track_geneid, BioSource, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db
    and Gene-commentary_accession with version.
  summary: S288C gene 850990 is ECI1 at YLR284C. The record links SGD S000004274 and
    protein NP_013386.1. The XML omits the optional status field.
  snapshot_sha256: 36561ff898bc75fae9b11fb79120ae61b2d7ed602f3f27edb32441216074a216
  support: supports
  accessed_at: '2026-12-29T12:57:26.317803Z'
- evidence_id: eci-control-dci
  kind: database
  reference: Entrez:854352 https://www.ncbi.nlm.nih.gov/gene/854352
  locator: Gene-track_geneid, BioSource, Gene-ref, Gene-ref_db and Gene-commentary_accession
    with version.
  summary: S288C gene 854352 is DCI1 at YOR180C, with the synonym ECI2. The record
    links SGD S000005706 and protein NP_014823.3. The XML omits the optional status
    field.
  snapshot_sha256: 2b08986ed8d2410a117dfa64484e4a8e3e6c4954fd653334fc7edfe0a52b662d
  support: supports
  accessed_at: '2026-12-29T12:57:26.317803Z'
- evidence_id: eci-control-ueci
  kind: database
  reference: UniProtKB:Q05871 https://rest.uniprot.org/uniprotkb/Q05871.json
  locator: Q05871, genes[0], organism, sequence and cross-references 4, 28 and 31.
  summary: The 280-residue S288C protein Q05871 links ECI1, YLR284C, GeneID 850990,
    SGD S000004274 and NP_013386.1.
  snapshot_sha256: 3157384c346155196d4e22e1c858ff9879a196ae27f91e6b5bf26d4c54a798b2
  support: supports
  accessed_at: '2026-12-29T12:57:26.317803Z'
- evidence_id: eci-control-udci
  kind: database
  reference: UniProtKB:Q08558 https://rest.uniprot.org/uniprotkb/Q08558.json
  locator: Q08558, genes[0], organism, sequence and cross-references 4, 15 and 18.
  summary: The 271-residue S288C protein Q08558 links DCI1, YOR180C, GeneID 854352,
    SGD S000005706 and NP_014823.3. Its synonyms include ECI2.
  snapshot_sha256: 74c9db45c5d7860e86f1a176809eb07b7f0b1e90b682b1fa409f3e1b0ea89dad
  support: supports
  accessed_at: '2026-12-29T12:57:26.317803Z'
- evidence_id: eci-control-transcripts
  kind: primary_source
  reference: PMID:9774671 https://pmc.ncbi.nlm.nih.gov/articles/PMC109241/
  locator: Results, subsection (i) YLR284c and YOR180c, immediately after Table 4.
  summary: The authors report that induction of both transcripts by oleate requires
    Oaf1 and Pip2. They state that the data for this comparison are not shown.
  snapshot_sha256: 08af2874565fe7f31b9a09db06b76a2cb0e181846ac2ddf26db2cde73aa72c33
  support: supports
  accessed_at: '2026-12-29T12:57:26.317803Z'
- evidence_id: eci-control-blot
  kind: primary_source
  reference: PMID:9813046 https://pubmed.ncbi.nlm.nih.gov/9813046/
  locator: Figure 3A, p. 31370, legend and Results on oleate induction.
  summary: In BJ1991 the oleate lane shows a strong ECI1 RNA signal. That induction
    is lost in the pip2 oaf1 double deletion. ACT1 served as a control. The exposure
    did not resolve the weak signal expected on derepression.
  snapshot_sha256: 5cd5067e3e3831c0c2457e84b3a224fcd82a565883f9f05da31eb5389c669d17
  support: supports
  accessed_at: '2026-12-29T12:57:26.317803Z'
- evidence_id: eci-control-probe
  kind: primary_source
  reference: PMID:9813046 https://pubmed.ncbi.nlm.nih.gov/9813046/
  locator: Figure 3B, p. 31370, arrow and lanes 1–9. Results on the other shifted
    bands.
  summary: With the labeled ECI1 response element, the arrowed complex appears in
    wild-type extracts and is lost with either single deletion. Excess unlabeled ECI1
    element competes for this band. Other shifted bands persisted in mutant extracts.
  snapshot_sha256: 5cd5067e3e3831c0c2457e84b3a224fcd82a565883f9f05da31eb5389c669d17
  support: supports
  accessed_at: '2026-12-29T12:57:26.317803Z'
- evidence_id: eci-control-dbl
  kind: primary_source
  reference: PMID:10455114 https://doi.org/10.1074/jbc.274.35.24514
  locator: Results on YOR180c transcription, p. 24517, and Figure 2A, p. 24518.
  summary: After growth on oleate, the authors found very little DCI1 transcript in
    the pip2 oaf1 double deletion compared with BJ1991. The blot also shows ECI1,
    SPS19, POX1 and ACT1. The comparison does not quantify each factor separately.
  snapshot_sha256: 072ce8a0693c6d1d8502f60a515efa412618a5563a7a09a1f7573a836eb036d8
  support: supports
  accessed_at: '2026-12-29T12:57:26.317803Z'
- evidence_id: eci-control-competition
  kind: primary_source
  reference: PMID:10455114 https://doi.org/10.1074/jbc.274.35.24514
  locator: Figure 2B, p. 24518, labeled probe and rightmost competitor lane.
  summary: The labeled probe was the ECI1 element. A 25-fold excess of the unlabeled
    DCI1 element competed for the Oaf1- and Pip2-dependent complex. The mutant CTA1
    competitor retained the arrowed band. This assay does not measure occupancy of
    the DCI1 promoter in cells.
  snapshot_sha256: 072ce8a0693c6d1d8502f60a515efa412618a5563a7a09a1f7573a836eb036d8
  support: supports
  accessed_at: '2026-12-29T12:57:26.317803Z'
- evidence_id: eci-control-site
  kind: primary_source
  reference: PMID:11399063 https://pubmed.ncbi.nlm.nih.gov/11399063/
  locator: Author abstract, first two sentences on yeast enzyme geometry and mutagenesis.
  summary: The authors propose that Glu158 transfers a proton between C2 and C4 during
    the shift from a 3-enoyl to a 2-enoyl thioester. Mutagenesis supports the requirement
    for Glu158. The abstract does not identify a diene substrate for this result.
  snapshot_sha256: cc4fe844573fec9a30435256fef93ec5ebe3aeb9782908f0e77dd9b743ffcdde
  support: supports
  accessed_at: '2026-12-29T12:57:26.317803Z'
- evidence_id: eci-control-mutation
  kind: database
  reference: UniProtKB:Q05871 https://rest.uniprot.org/uniprotkb/Q05871.json
  locator: Q05871, sequence residue 158 and features[5], Mutagenesis, PubMed 11399063.
  summary: The reference has Glu at position 158. The curated entry identifies the
    alanine substitution and reports loss of activity, citing the structural study.
    This annotation and its cited experiment are one line of evidence.
  snapshot_sha256: 3157384c346155196d4e22e1c858ff9879a196ae27f91e6b5bf26d4c54a798b2
  support: supports
  accessed_at: '2026-12-29T12:57:26.317803Z'
- evidence_id: eci-control-identity
  kind: database
  reference: DOI:10.2210/pdb4zdb/pdb https://www.rcsb.org/structure/4ZDB
  locator: _struct.title, _entity_src_gen, _entity_poly, _struct_ref_seq, _struct_ref_seq_dif
    and _atom_site, chains A–C.
  summary: The title uses ScECI2, but the source gene is ECI1 at YLR284C. Each chain
    maps residues 21–300 to Q05871 positions 1–280. The sequence after the extension
    differs only by M25I. Each chain models Glu158. The gene and sequence distinguish
    this protein from YOR180C.
  snapshot_sha256: 9a8f2f3a6417c33fefab019af45816c2bcfd0894dcb351719e080b3a9505f1aa
  support: supports
  accessed_at: '2026-12-29T12:57:26.317803Z'
- evidence_id: eci-control-analogue
  kind: database
  reference: DOI:10.2210/pdb4zdb/pdb https://www.rcsb.org/structure/4ZDB
  locator: _citation.pdbx_database_id_PubMed, _refine.ls_d_res_high, _chem_comp and
    _atom_site for CAA.
  summary: The 2.14 Å structure cites PMID 26527136. The ligand is acetoacetyl-CoA,
    with modeled occupancy 0.80 at A305, B303 and C303. These coordinates do not show
    turnover of an enoyl or dienoyl substrate.
  snapshot_sha256: 9a8f2f3a6417c33fefab019af45816c2bcfd0894dcb351719e080b3a9505f1aa
  support: context_only
  accessed_at: '2026-12-29T12:57:26.317803Z'
- evidence_id: eci-control-direction
  kind: primary_source
  reference: PMID:26527136 https://pubmed.ncbi.nlm.nih.gov/26527136/
  locator: Author abstract, opening reaction, substrate analogues and Glu158.
  summary: The authors describe the 3Z or 3E to 2E shift and study binding of analogues
    to the yeast protein they call ScECI2. They distinguish the well-defined nucleotide
    portion from the less well defined pantetheine and identify Glu158 as the catalytic
    base.
  snapshot_sha256: b81dfcb4a29a9cfe3f57df5d523042f631df8e5ecb385ead0e35fd408b1e130e
  support: supports
  accessed_at: '2026-12-29T12:57:26.317803Z'
- evidence_id: eci-control-specificity
  kind: primary_source
  reference: PMID:9813046 https://pubmed.ncbi.nlm.nih.gov/9813046/
  locator: Results beside Figure 6, p. 31371, final sentence before the localization
    section.
  summary: The authors explicitly name trans-3,5-hexadienoyl-CoA in the negative diene
    assay with purified Eci1. This six-carbon substrate differs from the 20-carbon
    material used in the separate yeast extract experiments.
  snapshot_sha256: 5cd5067e3e3831c0c2457e84b3a224fcd82a565883f9f05da31eb5389c669d17
  support: context_only
  accessed_at: '2026-12-29T12:57:26.317803Z'
- evidence_id: eci-control-assay
  kind: primary_source
  reference: ISBN:9514266579 https://oulurepo.oulu.fi/server/api/core/bitstreams/dc5e7db0-426f-480d-96dc-07c626349449/content
  locator: Mursula, University of Oulu (2002), section 4.9, p. 45 and section 5.1,
    pp. 51–52, study I.
  summary: The methods name an arachidonoyl-derived C20 substrate for the diene test.
    The results describe a negative test without restating the chain length. The same
    section reports the C6 monoene kinetics from the 1998 paper. The C20 description
    cannot be counted as an independent negative assay.
  snapshot_sha256: be017dc3799080bf48d4610923f44a1e2944c414063a362ca266713c0b3a5148
  support: context_only
  accessed_at: '2026-12-29T12:57:26.317803Z'
- evidence_id: eci-control-mutants
  kind: primary_source
  reference: ISBN:9514266579 https://oulurepo.oulu.fi/server/api/core/bitstreams/dc5e7db0-426f-480d-96dc-07c626349449/content
  locator: Mursula, section 5.1, p. 52, comparison of the two alanine substitutions.
  summary: The thesis reports loss of enoyl isomerase activity with E158A. It identifies
    the comparison with Y148A as unpublished. The cited yeast study and this account
    overlap. The comparison does not resolve the diene catalyst.
  snapshot_sha256: be017dc3799080bf48d4610923f44a1e2944c414063a362ca266713c0b3a5148
  support: context_only
  accessed_at: '2026-12-29T12:57:26.317803Z'
- evidence_id: eci-control-range
  kind: primary_source
  reference: ISBN:9514266579 https://oulurepo.oulu.fi/server/api/core/bitstreams/dc5e7db0-426f-480d-96dc-07c626349449/content
  locator: Mursula, discussion, p. 59, substrate comparison and Table 2 on p. 60.
  summary: The C6 trans and C8 cis results came from separate studies. The author
    states that neither group determined a chain-length series. Those rates cannot
    establish relative preference for a C14 or C20 substrate.
  snapshot_sha256: be017dc3799080bf48d4610923f44a1e2944c414063a362ca266713c0b3a5148
  support: context_only
  accessed_at: '2026-12-29T12:57:26.317803Z'
- evidence_id: eci-control-assembly
  kind: primary_source
  reference: PMID:14741345 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A14741345+AND+SRC%3AMED&resultType=core&format=json
  locator: Author abstract, crystal forms and intertrimer contacts.
  summary: The authors report a tight hexamer at 2.1 Å and compare the two trimeric
    disks in different structures. They propose a role for variable packing in substrate
    specificity. Packing does not identify an enzyme for the yeast diene conversion.
  snapshot_sha256: c85d0cf4fa2f86a1e5009c81a2dc7a1693df2ed5bc46a55f7ee4260f329d2fd0
  support: context_only
  accessed_at: '2026-12-29T12:57:26.317803Z'
- evidence_id: eci-control-occupancy
  kind: primary_source
  reference: PMID:18285336 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A18285336+AND+SRC%3AMED&resultType=core&format=json
  locator: Author abstract, binding under different carbon conditions.
  summary: The study found binding even at some genes without detectable regulation.
    A binding signal alone would be weak evidence of transcriptional activation. The
    ECI1 and DCI1 assignments also rely on transcript comparisons.
  snapshot_sha256: 7108138273b8aa3ac404226b6b67c4f0ed061cbe8aaeeaafbd3d8ba4848e578d
  support: context_only
  accessed_at: '2026-12-29T12:57:26.317803Z'
- evidence_id: eci-control-exception
  kind: primary_source
  reference: PMID:18671944 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A18671944+AND+SRC%3AMED&resultType=core&format=json
  locator: Author abstract, nine genes and coimmunoprecipitation.
  summary: The authors report some oleate responses without Pip2 and possible Oaf1
    homodimers. The abstract does not identify ECI1 or DCI1 among the exceptions.
    No universal requirement for this pair follows from the response element alone.
  snapshot_sha256: ea23aab9cab221c11f8560863f4c3ad16575efc671e49c0ea39db7ea35160f84
  support: context_only
  accessed_at: '2026-12-29T12:57:26.317803Z'
- evidence_id: rumenic-earlier
  kind: primary_source
  reference: PMID:11566445 https://pubmed.ncbi.nlm.nih.gov/11566445/
  locator: Gurvitz et al. (2001), indexed abstract, resultList.result[0].abstractText,
    comparison of the two isomers.
  summary: The abstract reports efficient utilization of the 10E,12Z isomer and poor
    utilization of 9Z,11E rumenic acid. The authors propose difficulty processing
    a 3Z,5E intermediate. Their abstract gives no direct measurement of that thioester
    or its turnover by an isolated enzyme.
  snapshot_sha256: 07ceca03643abac912f50f532ce3683779f6ba07e3dddf85f99c9b293e73fbbf
  support: context_only
  accessed_at: '2026-12-29T17:14:02.388419Z'
- evidence_id: rumenic-plate
  kind: primary_source
  reference: PMID:16040271 https://doi.org/10.1016/j.bbalip.2005.06.003
  locator: Bogdawa et al., pp. 206 and 208, clearing assay and Figure 3, and p. 210,
    Discussion.
  summary: On rumenic acid plates, dense BJ1991 cells produced clearing while individual
    colonies did not. The authors found no difference in clearing between cells with
    and without the polymer reporter. Uptake, storage and growth can affect this endpoint.
  snapshot_sha256: 4e135d25b8816d131542fa8b3f959eff1de8fa360e9d9160bc74d38c5400f9ac
  support: context_only
  accessed_at: '2026-12-29T17:14:02.388419Z'
- evidence_id: rumenic-reporter-design
  kind: primary_source
  reference: PMID:16040271 https://doi.org/10.1016/j.bbalip.2005.06.003
  locator: Bogdawa et al., pp. 205–206, sections 2.1 and 2.2, reporter and monomer
    analysis.
  summary: A bacterial PhaC1 synthase with a C-terminal peroxisomal targeting signal
    trapped hydroxyacyl intermediates in BJ1991 derivatives. The authors washed away
    free lipids and acyl-CoAs, then analyzed methyl esters from the polymer by GC/MS.
    H12:1 denotes a 12-carbon hydroxyacid with one double bond.
  snapshot_sha256: 4e135d25b8816d131542fa8b3f959eff1de8fa360e9d9160bc74d38c5400f9ac
  support: supports
  accessed_at: '2026-12-29T17:14:02.388419Z'
- evidence_id: rumenic-vectors
  kind: primary_source
  reference: PMID:16040271 https://doi.org/10.1016/j.bbalip.2005.06.003
  locator: Bogdawa et al., pp. 205–206, section 2.1, BJ1991 mutants and plasmid assignments.
  summary: The eci1 and dci1 single mutants and both double mutants lacking SPS19
    received pYE352-PHA. The eci1 dci1 double mutant received pYIplac111-PHA. The
    difference in reporter vector limits attribution of the double mutant phenotype
    solely to loss of the second enzyme.
  snapshot_sha256: 4e135d25b8816d131542fa8b3f959eff1de8fa360e9d9160bc74d38c5400f9ac
  support: context_only
  accessed_at: '2026-12-29T17:14:02.388419Z'
- evidence_id: rumenic-controls
  kind: primary_source
  reference: PMID:16040271 https://doi.org/10.1016/j.bbalip.2005.06.003
  locator: Bogdawa et al., p. 207, section 3.1 and Figure 2, and p. 210, Discussion.
  summary: Wild-type cells yielded H12:1 with either conjugated C18 isomer. The oleate
    comparison had no detectable H12:1. The proposed routes produce different unsaturated
    C12 intermediates from the two isomers. H12:1 alone therefore cannot assign the
    double bond position.
  snapshot_sha256: 4e135d25b8816d131542fa8b3f959eff1de8fa360e9d9160bc74d38c5400f9ac
  support: supports
  accessed_at: '2026-12-29T17:14:02.388419Z'
- evidence_id: rumenic-totals
  kind: primary_source
  reference: PMID:16040271 https://doi.org/10.1016/j.bbalip.2005.06.003
  locator: Bogdawa et al., pp. 208–209, section 3.2 and Figure 5, polymer amounts
    below the bars.
  summary: With rumenic acid, wild type yielded 16.1 ± 2.4 units of polymer per dry
    cell mass, compared with 8.2 ± 1.1 for dci1Δ, 2.0 ± 0.7 for eci1Δ and 1.1 ± 0.2
    for eci1Δ dci1Δ. Values are means with standard deviations in units of 10⁻⁴ by
    weight. These totals are distinct from the monomer percentages.
  snapshot_sha256: 4e135d25b8816d131542fa8b3f959eff1de8fa360e9d9160bc74d38c5400f9ac
  support: supports
  accessed_at: '2026-12-29T17:14:02.388419Z'
- evidence_id: rumenic-marker
  kind: primary_source
  reference: PMID:16040271 https://doi.org/10.1016/j.bbalip.2005.06.003
  locator: Bogdawa et al., Figure 5 and section 3.2, p. 209, and Discussion, pp. 210–211.
  summary: H12:1 persisted in dci1Δ and at a lower fraction in eci1Δ. It was undetectable
    in eci1Δ dci1Δ even though some polymer remained. Endogenous fatty acids can contribute
    to this residual polymer. The comparison supports a role for Eci1 without identifying
    the catalyst of a 3,5 to 2,4 rearrangement.
  snapshot_sha256: 4e135d25b8816d131542fa8b3f959eff1de8fa360e9d9160bc74d38c5400f9ac
  support: supports
  accessed_at: '2026-12-29T17:14:02.388419Z'
- evidence_id: rumenic-mismatch
  kind: primary_source
  reference: PMID:16040271 https://doi.org/10.1016/j.bbalip.2005.06.003
  locator: Bogdawa et al., p. 209, Figure 5 lower panel and section 3.2, eci1Δ sps19Δ.
  summary: The Results report H12:1 at 5.0 mol% in eci1Δ sps19Δ. The bar labeled H12:1
    lies closer to 9 mol%, while the H12:0 bar is near 5 mol%. Both presentations
    support detection of H12:1 in this mutant. The exact fraction remains uncertain.
  snapshot_sha256: 4e135d25b8816d131542fa8b3f959eff1de8fa360e9d9160bc74d38c5400f9ac
  support: context_only
  accessed_at: '2026-12-29T17:14:02.388419Z'
- evidence_id: rumenic-sizes
  kind: primary_source
  reference: PMID:16040271 https://doi.org/10.1016/j.bbalip.2005.06.003
  locator: Bogdawa et al., pp. 208–209, Figure 5 and section 3.2, mutants retaining
    ECI1.
  summary: The dci1Δ, sps19Δ and dci1Δ sps19Δ strains had a larger H12:1 mole fraction
    and a smaller H12:0 fraction than wild type. Each produced less total polymer.
    A larger mole fraction alone cannot establish increased flux through the isomerase
    branch.
  snapshot_sha256: 4e135d25b8816d131542fa8b3f959eff1de8fa360e9d9160bc74d38c5400f9ac
  support: supports
  accessed_at: '2026-12-29T17:14:02.388419Z'
- evidence_id: rumenic-cis
  kind: primary_source
  reference: PMID:16040271 https://doi.org/10.1016/j.bbalip.2005.06.003
  locator: Bogdawa et al., p. 206, Figure 1, pathway 1 through the C14 intermediate,
    and pp. 210–211, Discussion.
  summary: The proposed route shortens the 9Z,11E C18 chain through a 5Z,7E C14 intermediate.
    After oxidation, hydration and hydroxyacyl oxidation, thiolysis would yield a
    3Z,5E C12 thioester. This has the opposite geometry at both sites from the 3E,5Z
    substrate specified by RHEA:45241.
  snapshot_sha256: 4e135d25b8816d131542fa8b3f959eff1de8fa360e9d9160bc74d38c5400f9ac
  support: supports
  accessed_at: '2026-12-29T17:14:02.388419Z'
- evidence_id: rumenic-hydrate
  kind: primary_source
  reference: PMID:16040271 https://doi.org/10.1016/j.bbalip.2005.06.003
  locator: Bogdawa et al., pp. 206–207, Figure 1, pathway 1 and section 3.1.
  summary: The scheme places Eci1 before Fox2. Isomerization shifts 3Z to 2E in a
    C12 thioester and leaves 5E intact. Hydration would give a 3-hydroxy intermediate
    retaining 5E. The authors used its expected recovery as H12:1 to test this branch
    indirectly.
  snapshot_sha256: 4e135d25b8816d131542fa8b3f959eff1de8fa360e9d9160bc74d38c5400f9ac
  support: supports
  accessed_at: '2026-12-29T17:14:02.388419Z'
- evidence_id: rumenic-blind
  kind: primary_source
  reference: PMID:16040271 https://doi.org/10.1016/j.bbalip.2005.06.003
  locator: Bogdawa et al., pp. 206–207, Figure 1, pathways 1–3, and section 3.1.
  summary: Direct hydration of the alternative 2E,4E C12 diene would yield a 3-hydroxy
    product retaining 4E. The authors report poor capture of such substrates by the
    polymer synthase. The saturated C12 monomer can also come from endogenous fatty
    acids. Neither marker measures the split between hydration and reduction.
  snapshot_sha256: 4e135d25b8816d131542fa8b3f959eff1de8fa360e9d9160bc74d38c5400f9ac
  support: context_only
  accessed_at: '2026-12-29T17:14:02.388419Z'
- evidence_id: rumenic-trans
  kind: primary_source
  reference: PMID:16040271 https://doi.org/10.1016/j.bbalip.2005.06.003
  locator: Bogdawa et al., p. 206, Figure 1 and legend, pathway 1, 3h,5t-C12 through
    3t-C10.
  summary: In the proposed branch, Fox2 oxidizes the C12 hydroxy intermediate retaining
    5E. Fox3 then removes two carbons, leaving the double bond at 3E in decenoyl-CoA.
    The polymer reporter intercepts the hydroxy precursor before those steps. It does
    not directly detect the shortened thioester.
  snapshot_sha256: 4e135d25b8816d131542fa8b3f959eff1de8fa360e9d9160bc74d38c5400f9ac
  support: supports
  accessed_at: '2026-12-29T17:14:02.388419Z'
- evidence_id: rumenic-return
  kind: primary_source
  reference: PMID:16040271 https://doi.org/10.1016/j.bbalip.2005.06.003
  locator: Bogdawa et al., p. 206, Figure 1, C10 products of pathways 1–3, and p.
    211, Discussion.
  summary: The scheme returns the 3E C10 product to Eci1 for isomerization to 2E before
    Fox2 hydration. Several branches converge on the saturated C10 hydroxy intermediate.
    Recovery of H10:0 cannot identify how the C10 chain reached the hydration step.
  snapshot_sha256: 4e135d25b8816d131542fa8b3f959eff1de8fa360e9d9160bc74d38c5400f9ac
  support: supports
  accessed_at: '2026-12-29T17:14:02.388419Z'
- evidence_id: rumenic-class
  kind: database
  reference: CHEBI:58521 https://www.ebi.ac.uk/chebi/searchId.do?chebiId=CHEBI:58521
  locator: ChEBI 255, selected_rows for CHEBI:58521 and CHEBI:58342, rdfs:label and
    rdfs:subClassOf.
  summary: ChEBI places trans-3-enoyl-CoA(4-) under acyl-CoA(4-). The trans-3 class
    is a possible subset of the products of thiolysis. An acyl-CoA product by itself
    specifies neither chain length nor unsaturation.
  snapshot_sha256: f3f68bb96ffdb08305e195257465001538f82f3dcb24e04d655963101ab2ce46
  support: supports
  accessed_at: '2026-12-29T17:14:02.388419Z'
- evidence_id: rumenic-decenoyl
  kind: database
  reference: BRENDA:746625 https://www.brenda-enzymes.org/literature.php?e=5.3.3.8&r=746625
  locator: BRENDA 2026.1, EC 5.3.3.8, reference 746625 for PMID 26527136, Substrates
    and Products and Specific Activity, S. cerevisiae rows.
  summary: BRENDA assigns conversion of trans-3-decenoyl-CoA to trans-2-decenoyl-CoA
    to the yeast enzyme in Onwukwe et al. It lists activity for the reference preparation
    and separately for F268A, R100A and N101A. This supports acceptance of the proposed
    C10 substrate at the enzyme level. It does not identify the source of that substrate
    in yeast.
  snapshot_sha256: ee636e36e351a0aadb94ea35dec9d9b5d3d64d52b4336ad4ef789257032753ad
  support: context_only
  accessed_at: '2026-12-29T17:14:02.388419Z'
- evidence_id: rumenic-kinetic-units
  kind: database
  reference: BRENDA:746625 https://www.brenda-enzymes.org/literature.php?e=5.3.3.8&r=746625
  locator: BRENDA 2026.1, EC 5.3.3.8, reference 746625, wild type trans-3-decenoyl-CoA
    rows under KM Value, Turnover Number and kcat/KM.
  summary: Dividing the displayed turnover number by the displayed Michaelis constant
    gives 88 per millimolar per second. The efficiency table gives 90,000 in the same
    displayed units. The discrepancy is about a factor of a thousand. A quantitative
    comparison would require the original table.
  snapshot_sha256: ee636e36e351a0aadb94ea35dec9d9b5d3d64d52b4336ad4ef789257032753ad
  support: context_only
  accessed_at: '2026-12-29T17:14:02.388419Z'
- evidence_id: trans3-substrates
  kind: database
  reference: DOI:10.1107/S139900471501559X https://www.brenda-enzymes.org/literature.php?e=5.3.3.8&r=746625
  locator: BRENDA 2026.1, EC 5.3.3.8, literature 746625, Substrates and Products,
    both S. cerevisiae rows.
  summary: BRENDA lists trans-3-decenoyl-CoA with trans-2-decenoyl-CoA and trans-3-hexenoyl-CoA
    with trans-2-hexenoyl-CoA. The two pairs preserve chain length. The table does
    not identify the source of either substrate in a cell.
  snapshot_sha256: ee636e36e351a0aadb94ea35dec9d9b5d3d64d52b4336ad4ef789257032753ad
  support: supports
  accessed_at: '2026-12-29T17:45:52.407355Z'
- evidence_id: trans3-control
  kind: database
  reference: DOI:10.1107/S139900471501559X https://www.brenda-enzymes.org/literature.php?e=5.3.3.8&r=746625
  locator: BRENDA literature 746625, Cloned, Purification and Specific Activity, S.
    cerevisiae rows labeled wild type.
  summary: The database describes bacterial expression and chromatography. It lists
    activity with the trans-3 C6 and C10 substrates for the preparation labeled wild
    type. That label does not specify the residue at position 25 or establish the
    exact sequence used in the assay.
  snapshot_sha256: ee636e36e351a0aadb94ea35dec9d9b5d3d64d52b4336ad4ef789257032753ad
  support: supports
  accessed_at: '2026-12-29T17:45:52.407355Z'
- evidence_id: trans3-variants
  kind: database
  reference: DOI:10.1107/S139900471501559X https://www.brenda-enzymes.org/literature.php?e=5.3.3.8&r=746625
  locator: BRENDA literature 746625, Protein Variants and Specific Activity rows for
    F268A, N101A, R100A, N101S and DELTAH10.
  summary: BRENDA reports lower activity for F268A, N101A and R100A than for the reference
    preparation on each of the two trans-3 substrates. The variant table lists N101S
    and the helix-10 deletion as inactive. It does not specify a substrate or detection
    limit for those two entries.
  snapshot_sha256: ee636e36e351a0aadb94ea35dec9d9b5d3d64d52b4336ad4ef789257032753ad
  support: supports
  accessed_at: '2026-12-29T17:45:52.407355Z'
- evidence_id: trans3-ala
  kind: database
  reference: DOI:10.2210/pdb4zde/pdb https://files.rcsb.org/download/4ZDE.cif.gz
  locator: 4ZDE, entity_src_gen, entity_poly, struct_ref_seq, struct_ref_seq_dif and
    atom_site for author residue 268 in A, B and C.
  summary: The source gene is ECI1, YLR284C. After a 20-residue extension, the deposited
    sequence differs from Q05871 at M25I and F268A. All three chains model Ala268.
    The deposit cites PMID 26527136. It describes a structural preparation and does
    not establish the full sequence used for kinetics.
  snapshot_sha256: ba5cc35786d4e4983c97c38f586b4e5e0be9c9feda25c2c777bf3baee7e32cd7
  support: supports
  accessed_at: '2026-12-29T17:45:52.407355Z'
- evidence_id: trans3-tail
  kind: database
  reference: DOI:10.2210/pdb4zdf/pdb https://files.rcsb.org/download/4ZDF.cif.gz
  locator: 4ZDF, struct.title, entity_poly, struct_ref_seq, struct_ref_seq_dif and
    atom_site, author chains A and B.
  summary: The helix-10 deletion construct retains residues 1–268 of Eci1 with M25I
    after a 20-residue extension. The sequence ends at Phe268 and omits 269–280. Both
    chains have coordinates only through residue 267. The absence of coordinates for
    residue 268 does not mean the construct lacks it.
  snapshot_sha256: 1f3fb170876606fd42035d6a2b2eb0c206a3288433b66e17cb216c39c83b9168
  support: supports
  accessed_at: '2026-12-29T17:45:52.407355Z'
- evidence_id: trans3-hole
  kind: primary_source
  reference: PMID:26527136 https://pubmed.ncbi.nlm.nih.gov/26527136/
  locator: Onwukwe et al., indexed author abstract, catalytic base and oxyanion hole.
  summary: The authors identify Glu158 as the catalytic base in yeast ScECI2. They
    describe its contact with Asn101 and an additional interaction involving Arg100
    in the apo structure. The backbone NH groups of Ala70 and Leu126 form the oxyanion
    hole.
  snapshot_sha256: b81dfcb4a29a9cfe3f57df5d523042f631df8e5ecb385ead0e35fd408b1e130e
  support: supports
  accessed_at: '2026-12-29T17:45:52.407355Z'
- evidence_id: trans3-oxy
  kind: database
  reference: DOI:10.2210/pdb4zdc/pdb https://www.rcsb.org/structure/4ZDC
  locator: 4ZDC, chem_comp_bond and atom_site. Same-chain distances from CO8 thioester
    O1′ to the backbone N atoms of Ala70 and Leu126, in that order.
  summary: Distances calculated from the deposited coordinates are 2.60 and 3.19 Å
    at A304 and 2.82 and 3.14 Å at C305. The acyl oxygen has occupancy 0.60 at each
    site. The B304 model lacks the thioester group. These are heavy-atom distances
    for a saturated analogue.
  snapshot_sha256: 55cca6b2cfcf751cc17699f9528b7d291209097db853f7b46072a2ca241c844d
  support: supports
  accessed_at: '2026-12-29T17:45:52.407355Z'
- evidence_id: trans3-base
  kind: database
  reference: DOI:10.2210/pdb4zdc/pdb https://www.rcsb.org/structure/4ZDC
  locator: 4ZDC, atom_site, author chains A and C. Minimum distance from each octanoyl
    carbon C2′ and C4′ to Glu158 OE1 or OE2 in the same chain.
  summary: For C2 and C4 respectively, the nearest modeled Glu158 carboxyl oxygen
    is 2.98 and 3.33 Å away in A and 3.51 and 2.90 Å away in C. Octanoyl-CoA has no
    double bond. These coordinates place the side chain near both positions without
    showing proton transfer.
  snapshot_sha256: 55cca6b2cfcf751cc17699f9528b7d291209097db853f7b46072a2ca241c844d
  support: supports
  accessed_at: '2026-12-29T17:45:52.407355Z'
- evidence_id: trans3-contrast
  kind: database
  reference: DOI:10.2210/pdb4zdb/pdb https://www.rcsb.org/structure/4ZDB
  locator: 4ZDB, chem_comp_bond and atom_site. Acetoacetyl-CoA S1P–C1 and C1=O1, author
    sites A305, B303 and C303.
  summary: The six distances calculated from acetoacetyl-CoA O1 to the backbone N
    atoms of Ala70 and Leu126 in the corresponding author chain range from 11.58 to
    12.58 Å. The thioester oxygen has occupancy 0.80. These ligand positions do not
    show the close contacts seen with octanoyl-CoA.
  snapshot_sha256: 9a8f2f3a6417c33fefab019af45816c2bcfd0894dcb351719e080b3a9505f1aa
  support: supports
  accessed_at: '2026-12-29T17:45:52.407355Z'
- evidence_id: trans3-shuttle
  kind: primary_source
  reference: PMID:11399063 https://pubmed.ncbi.nlm.nih.gov/11399063/
  locator: Mursula et al., indexed author abstract, first two sentences on the yeast
    structure and mutagenesis.
  summary: The authors propose that a single glutamate, Glu158, takes a proton from
    substrate C2 and supplies a proton to C4. Their mutagenesis supports a requirement
    for this residue. The abstract describes a 3-enoyl substrate without assigning
    this mechanism to a particular chain length.
  snapshot_sha256: cc4fe844573fec9a30435256fef93ec5ebe3aeb9782908f0e77dd9b743ffcdde
  support: supports
  accessed_at: '2026-12-29T17:45:52.407355Z'
- evidence_id: trans3-cis
  kind: database
  reference: M-CSA:499 https://www.ebi.ac.uk/thornton-srv/m-csa/entry/499/
  locator: Entry 499, reactants, products, proposed mechanism and catalytic residues
    for Q05871.
  summary: The scheme shows the cis C12 monoene CHEBI:58543 and the trans-2 product
    CHEBI:57330. It illustrates an enolate and Glu158 acid and base roles. Its substrate
    differs from the trans-3 C10 monoene and the 3Z,5E C12 diene.
  snapshot_sha256: 9eed068632190f9365d185a986acc4d7bd85c112198e4607cc7c0a1d18b9aee6
  support: context_only
  accessed_at: '2026-12-29T17:45:52.407355Z'
- evidence_id: trans3-anchor
  kind: database
  reference: DOI:10.2210/pdb1pjh/pdb https://files.rcsb.org/download/1PJH.cif.gz
  locator: 1PJH, entity_poly, struct_ref_seq, struct_ref_seq_dif and atom_site, chains
    A to C.
  summary: The structure linked by M-CSA maps to Q05871 positions 1–280 with Ile25
    in place of Met25. Glycerol and sulfate appear in the model. There is no acyl-CoA
    substrate in the coordinates.
  snapshot_sha256: afdc08820af057116d1bbe821c0fe4457fa6c16707b82e149fd4ba3e8d725d96
  support: context_only
  accessed_at: '2026-12-29T17:45:52.407355Z'
- evidence_id: trans3-sulfate
  kind: database
  reference: DOI:10.2210/pdb4zdd/pdb https://files.rcsb.org/download/4ZDD.cif.gz
  locator: 4ZDD, entity_src_gen, entity_poly, struct_ref_seq, struct_ref_seq_dif and
    atom_site.
  summary: The source taxon is 559292. The deposited chain includes a 20-residue extension
    and Ile25 in the segment corresponding to Eci1 residues 1–280. The structure contains
    sulfate and lacks an acyl-CoA ligand. It cannot establish the sequence of the
    kinetic preparation.
  snapshot_sha256: d6f4c4f8b0a4168eab2907374a98c8c9bec1ec8b96ba6bfafdbeaeeb04822d04
  support: context_only
  accessed_at: '2026-12-29T17:45:52.407355Z'
- evidence_id: c8-assay-46045
  kind: database
  reference: RHEA:46045 https://www.rhea-db.org/rhea/46045
  locator: Rhea 142 RDF, rh:46044 rh:directionalReaction rh:46045, rh:equation, rh:substrates,
    rh:products and rh:contains1.
  summary: (3Z)-octenoyl-CoA => (2E)-octenoyl-CoA. Side 46044_L supplies CHEBI:85640
    and side 46044_R contains CHEBI:62242. Each coefficient is one.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T19:02:39.571052Z'
- evidence_id: c8-assay-49853
  kind: database
  reference: RHEA:49853 https://www.rhea-db.org/rhea/49853
  locator: Rhea 142 RDF, rh:49852 rh:directionalReaction rh:49853, rh:equation, rh:substrates,
    rh:products and rh:contains1.
  summary: (3E)-octenoyl-CoA => (2E)-octenoyl-CoA. Side 49852_L supplies CHEBI:131962
    and side 49852_R contains CHEBI:62242. Each coefficient is one.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T19:02:39.571052Z'
- evidence_id: c8-assay-45245
  kind: database
  reference: RHEA:45245 https://www.rhea-db.org/rhea/45245
  locator: Rhea 142 RDF, rh:45244 rh:directionalReaction rh:45245, rh:equation, rh:substrates,
    rh:products and rh:contains1.
  summary: (3E,5Z)-octadienoyl-CoA => (2E,4E)-octadienoyl-CoA. Side 45244_L supplies
    CHEBI:85108 and side 45244_R contains CHEBI:62243. Each coefficient is one.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T19:02:39.571052Z'
- evidence_id: c8-assay-orient
  kind: database
  reference: RHEA:46045 https://www.rhea-db.org/rhea/46045
  locator: Rhea 142 RDF, rdfs:subClassOf and rh:equation at 46045 and 46046. Compare
    rh:substrates and rh:products at 45901 and 45902.
  summary: The explicit 46045 equation converts 3Z to 2E but lists 45902 as a parent.
    The latter consumes the 2E form. Conversely, 46046 lists 45901 as a parent. The
    equation and side assignments of 46045 agree with the direction of 45901.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T19:02:39.571052Z'
- evidence_id: c8-assay-term-85640
  kind: database
  reference: CHEBI:85640 http://purl.obolibrary.org/obo/CHEBI_85640
  locator: ChEBI 255, CHEBI:85640, rdfs:label, chemrof:inchi_key_string and rdfs:subClassOf.
    Compare the C8 records in the same extract.
  summary: cis-3-octenoyl-CoA(4-) has direct parent CHEBI:85489. The 3Z thioester
    belongs to the cis-3 substrate class.
  snapshot_sha256: c9b99a74ce4b354ec6492c56cd230263a49dc68b132d677f96eaaaf3867c6e1c
  support: supports
  accessed_at: '2026-12-29T19:02:39.571052Z'
- evidence_id: c8-assay-term-131962
  kind: database
  reference: CHEBI:131962 http://purl.obolibrary.org/obo/CHEBI_131962
  locator: ChEBI 255, CHEBI:131962, rdfs:label, chemrof:inchi_key_string and rdfs:subClassOf.
    Compare the C8 records in the same extract.
  summary: (3E)-octenoyl-CoA(4-) has direct parent CHEBI:58521. The 3E thioester belongs
    to the trans-3 substrate class. Its InChIKey differs from that of the 3Z isomer.
  snapshot_sha256: c9b99a74ce4b354ec6492c56cd230263a49dc68b132d677f96eaaaf3867c6e1c
  support: supports
  accessed_at: '2026-12-29T19:02:39.571052Z'
- evidence_id: c8-assay-term-62242
  kind: database
  reference: CHEBI:62242 http://purl.obolibrary.org/obo/CHEBI_62242
  locator: ChEBI 255, CHEBI:62242, rdfs:label, chemrof:inchi_key_string and rdfs:subClassOf.
    Compare the C8 records in the same extract.
  summary: trans-oct-2-enoyl-CoA(4-) has direct parents CHEBI:85097 and CHEBI:58856.
    The product common to both monoene equations belongs to both the 4-saturated trans-2
    and the broader 2,3-trans classes.
  snapshot_sha256: c9b99a74ce4b354ec6492c56cd230263a49dc68b132d677f96eaaaf3867c6e1c
  support: supports
  accessed_at: '2026-12-29T19:02:39.571052Z'
- evidence_id: c8-assay-term-85108
  kind: database
  reference: CHEBI:85108 http://purl.obolibrary.org/obo/CHEBI_85108
  locator: ChEBI 255, CHEBI:85108, rdfs:label, chemrof:inchi_key_string and rdfs:subClassOf.
    Compare the C8 records in the same extract.
  summary: trans-3-cis-5-octadienoyl-CoA(4-) has direct parent CHEBI:85110. The specified
    C8 diene has trans geometry at C3 and cis geometry at C5.
  snapshot_sha256: c9b99a74ce4b354ec6492c56cd230263a49dc68b132d677f96eaaaf3867c6e1c
  support: supports
  accessed_at: '2026-12-29T19:02:39.571052Z'
- evidence_id: c8-assay-term-62243
  kind: database
  reference: CHEBI:62243 http://purl.obolibrary.org/obo/CHEBI_62243
  locator: ChEBI 255, CHEBI:62243, rdfs:label, chemrof:inchi_key_string and rdfs:subClassOf.
    Compare the C8 records in the same extract.
  summary: trans,trans-octa-2,4-dienoyl-CoA(4-) has direct parent CHEBI:85111. This
    C8 product belongs to the 6-saturated trans,trans class. Its two double bonds
    distinguish it from the 2E monoene.
  snapshot_sha256: c9b99a74ce4b354ec6492c56cd230263a49dc68b132d677f96eaaaf3867c6e1c
  support: supports
  accessed_at: '2026-12-29T19:02:39.571052Z'
- evidence_id: c8-assay-cis-assay
  kind: primary_source
  reference: PMID:9837886 https://pubmed.ncbi.nlm.nih.gov/9837886/
  locator: Enzyme Assays, p. 33187. Purified protein results, p. 33189, and Table
    I, p. 33190.
  summary: The purified fusion assay used cis-3-octenoyl-CoA. The activity definition
    specifies trans-2-octenoyl-CoA formation. The reported values were 16 units per
    mg of Ylr284C for the fusion and zero for MBP alone. The gradient assay used a
    different chain length.
  snapshot_sha256: a46ac4ef9ef02c00cb45b34e320ab3543ee2d57703854b40d8acc5cf6d6a8d85
  support: supports
  accessed_at: '2026-12-29T19:02:39.571052Z'
- evidence_id: c8-assay-cis-prep
  kind: primary_source
  reference: PMID:9837886 https://pubmed.ncbi.nlm.nih.gov/9837886/
  locator: Plasmids and Strains, pp. 33184–33185. Purification and antibody preparation,
    pp. 33186–33187. Table I.
  summary: The isomerase comparison used full-length FY86 Ylr284C fused to MBP and
    expressed in E. coli DH10B. The construct lacking the terminal HRL was used to
    generate antibodies.
  snapshot_sha256: a46ac4ef9ef02c00cb45b34e320ab3543ee2d57703854b40d8acc5cf6d6a8d85
  support: supports
  accessed_at: '2026-12-29T19:02:39.571052Z'
- evidence_id: c8-assay-trans-prep
  kind: primary_source
  reference: PMID:19830908 https://pmc.ncbi.nlm.nih.gov/articles/PMC3005976/
  locator: PMC3005976, P10–P11, ECI1 construct and purification.
  summary: The complete ECI1 coding sequence from yeast genomic DNA was expressed
    in E. coli as an MBP fusion. The authors used amylose affinity chromatography
    for MBP-Eci1, MBP-Yor180c and MBP-Ehd3. They do not specify the ECI1 allele in
    this experiment.
  snapshot_sha256: 9d28c1e89180fbb25b096340b1928f7f54bf82dc650b10ed32653ed67487e3e1
  support: supports
  accessed_at: '2026-12-29T19:02:39.571052Z'
- evidence_id: c8-assay-trans-assay
  kind: primary_source
  reference: PMID:19830908 https://pmc.ncbi.nlm.nih.gov/articles/PMC3005976/
  locator: PMC3005976, P12, enzyme assays. P17, purified Eci1 and Ehd3 results.
  summary: The coupled isomerase assay used trans-3-octenoyl-CoA and measured NADH
    formation at 340 nm. The authors report 21.5 units per mg of protein for MBP-Eci1.
    The readout does not directly identify the product by chromatography.
  snapshot_sha256: 9d28c1e89180fbb25b096340b1928f7f54bf82dc650b10ed32653ed67487e3e1
  support: supports
  accessed_at: '2026-12-29T19:02:39.571052Z'
- evidence_id: c8-assay-controls
  kind: primary_source
  reference: PMID:19830908 https://pmc.ncbi.nlm.nih.gov/articles/PMC3005976/
  locator: PMC3005976, P12 and P17. Compare the separate MBP-Yor180c result in Table
    2.
  summary: MBP-Eci1 showed monoene isomerase activity but no detectable hydratase
    or diene isomerase activity. MBP-Ehd3 lacked all three activities. These observations
    concern the tested fusions.
  snapshot_sha256: 9d28c1e89180fbb25b096340b1928f7f54bf82dc650b10ed32653ed67487e3e1
  support: supports
  accessed_at: '2026-12-29T19:02:39.571052Z'
- evidence_id: c8-assay-diene-input
  kind: primary_source
  reference: PMID:19830908 https://pmc.ncbi.nlm.nih.gov/articles/PMC3005976/
  locator: PMC3005976, P5, substrate preparation. Table 2 footnote and Figure 5 legend,
    substrate I.
  summary: The authors describe formation of the C8 diene from a 5-enoyl precursor
    and HPLC purification. They name substrate I as 3,5-cis-octadienoyl-CoA. The name
    leaves the geometry at C3 unspecified.
  snapshot_sha256: 9d28c1e89180fbb25b096340b1928f7f54bf82dc650b10ed32653ed67487e3e1
  support: supports
  accessed_at: '2026-12-29T19:02:39.571052Z'
- evidence_id: c8-assay-diene-table
  kind: primary_source
  reference: PMID:19830908 https://pmc.ncbi.nlm.nih.gov/articles/PMC3005976/
  locator: PMC3005976, Tables 1 and 2, W3031A, YOR180c deletion and purified fusion.
    Table 2 detection limit.
  summary: The wild-type and dci1::HIS3 soluble extracts gave 9.2 ± 0.2 and 39.1 ±
    0.2 milliunits per mg of protein, respectively. The zero entry for purified MBP-Yor180c
    has a stated detection limit of 0.46 milliunits per mg.
  snapshot_sha256: 9d28c1e89180fbb25b096340b1928f7f54bf82dc650b10ed32653ed67487e3e1
  support: supports
  accessed_at: '2026-12-29T19:02:39.571052Z'
- evidence_id: c8-assay-diene-spectrum
  kind: primary_source
  reference: PMID:19830908 https://pmc.ncbi.nlm.nih.gov/articles/PMC3005976/
  locator: PMC3005976, P12 and P16, Figure 4A–C and legend.
  summary: The 300 nm signal increased in both yeast extracts. The comparison used
    purified rat enzyme in panel A and 27 µg of soluble yeast extract in panels B
    and C. This assay follows the appearance of the conjugated product.
  snapshot_sha256: 9d28c1e89180fbb25b096340b1928f7f54bf82dc650b10ed32653ed67487e3e1
  support: supports
  accessed_at: '2026-12-29T19:02:39.571052Z'
- evidence_id: c8-assay-diene-hplc
  kind: primary_source
  reference: PMID:19830908 https://pmc.ncbi.nlm.nih.gov/articles/PMC3005976/
  locator: PMC3005976, P16, Figure 5A–C, and P27, peak assignments.
  summary: Peak II corresponds to the trans-2,trans-4 C8 standard. Both soluble extracts
    yielded this peak. The authors report more product with the deletion extract when
    the incubation time and amount of extract were matched.
  snapshot_sha256: 9d28c1e89180fbb25b096340b1928f7f54bf82dc650b10ed32653ed67487e3e1
  support: supports
  accessed_at: '2026-12-29T19:02:39.571052Z'
- evidence_id: c8-assay-spectrum
  kind: primary_source
  reference: PMID:19830908 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/75c8/3005976/f75bb9e67c69/nihms229628f4.jpg
  locator: PMC3005976, Figure 4A–C, nihms229628f4.jpg. Compare paragraph P26.
  summary: Panel A uses a purified rat preparation. The yeast panels B and C show
    a lower band near 238 nm and increased absorbance around 300 nm with time. The
    numbering in the caption is ambiguous. The traces support the direction of spectral
    change without supplying an independent rate.
  snapshot_sha256: e755d389a30f7c82b262f31200b9f7425e6f20011af738a5e16f96c9ae123363
  support: context_only
  accessed_at: '2026-12-29T19:02:39.571052Z'
- evidence_id: c8-assay-hplc
  kind: primary_source
  reference: PMID:19830908 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/75c8/3005976/bc5e8013e3d9/nihms229628f5.jpg
  locator: PMC3005976, Figure 5A–C, nihms229628f5.jpg. Compare paragraph P27.
  summary: The later peak II matches the position of the product standard in A. In
    both B and C it follows peak I. Peak II is taller relative to I in C than in B.
    The panels do not give a calibration for product amount or an independent determination
    of C3 geometry.
  snapshot_sha256: 04bcacc94d50ab4e4bdfa16d899e4c50a00b32e5f421efa72e5a118dc976a99d
  support: context_only
  accessed_at: '2026-12-29T19:02:39.571052Z'
- evidence_id: c8-assay-c8-med-9506993
  kind: database
  reference: PMID:9506993 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A9506993+AND+SRC%3AMED&resultType=core&format=json
  locator: Indexed title and abstract, mitochondrial substrate and pathway comparison.
    See also PMC3005976, P5, reference 8.
  summary: The title specifies a 2E,5Z C8 precursor. The abstract distinguishes alternative
    routes through the 2,5 and 3,5 intermediates. It cannot establish the C3 configuration
    of the actual yeast assay reagent.
  snapshot_sha256: 27cf8e0437d928558ad0745987b11755cdfbc77f5d14e5041f6eb76127630329
  support: context_only
  accessed_at: '2026-12-29T19:02:39.571052Z'
- evidence_id: c8-assay-c8-med-14707139
  kind: database
  reference: PMID:14707139 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A14707139+AND+SRC%3AMED&resultType=core&format=json
  locator: Indexed title and abstract, first two sentences. See also PMC3005976, P5,
    reference 6.
  summary: This comparison starts with a 2E,5Z C14 substrate and a bacterial oxidation
    complex. The chain length and preparation differ from the C8 conversion in the
    yeast extracts.
  snapshot_sha256: b5e06b215047425ec20a5b0b886d00eb13f4f35fd3dc2afd486c5af338a2c138
  support: context_only
  accessed_at: '2026-12-29T19:02:39.571052Z'
- evidence_id: c8-assay-c8-med-11278886
  kind: database
  reference: PMID:11278886 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A11278886+AND+SRC%3AMED&resultType=core&format=json
  locator: Indexed abstract, source tissues. Rhea release 142, rh:45245 citation.
  summary: The mechanistic study cited by the C8 diene equation used rat proteins
    from mitochondria and peroxisomes. It gives no identification of the yeast enzyme.
  snapshot_sha256: 359246cbe18b37bf81e6fca3ec7731e2be2bef2b76d1b0aa12be41533e29ba7b
  support: context_only
  accessed_at: '2026-12-29T19:02:39.571052Z'
- evidence_id: c8-assay-c8-med-11781327
  kind: database
  reference: PMID:11781327 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A11781327+AND+SRC%3AMED&resultType=core&format=json
  locator: Indexed title and abstract. Rhea 142, rh:46045, rh:49853 and rh:49934 citation
    lists.
  summary: This reference concerns rat liver isomerases. Its description of both monoene
    shifts and a 2,5 to 3,5 diene reaction cannot assign all three activities to the
    same yeast protein.
  snapshot_sha256: 9c5d97accefe51b4d4fd31b616301c703cb5cbee444bc9c10511af7a439fda99
  support: context_only
  accessed_at: '2026-12-29T19:02:39.571052Z'
- evidence_id: c8-assay-c8-med-8300563
  kind: database
  reference: PMID:8300563 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A8300563+AND+SRC%3AMED&resultType=core&format=json
  locator: Indexed title and first abstract sentence. See PMC3005976, P12, reference
    4.
  summary: The method reference describes purification of an activity from rat liver
    mitochondria. The rat enzyme provides an assay comparison and does not identify
    the enzyme in either yeast extract.
  snapshot_sha256: 5ecb70e86bcf457289153f48ba210f790c776aeaabb0e7b8bf322b0527c017d2
  support: context_only
  accessed_at: '2026-12-29T19:02:39.571052Z'
- evidence_id: c8-assay-c8-med-7024730
  kind: database
  reference: PMID:7024730 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A7024730+AND+SRC%3AMED&resultType=core&format=json
  locator: Indexed title, compared with PMC3005976, P12, reference 17.
  summary: The cited method concerns a bacterial fatty acid oxidation complex. The
    yeast article supplies the specific Eci1 fusion result. The method citation cannot
    identify a yeast coupling partner.
  snapshot_sha256: 7fbe986dafe5a83b18e736c26eddb0ed419246c7d7a3dc5e0195865098115046
  support: context_only
  accessed_at: '2026-12-29T19:02:39.571052Z'
- evidence_id: ant1-identity
  kind: database
  reference: UniProtKB:Q06497 https://rest.uniprot.org/uniprotkb/Q06497.json
  locator: UniProtKB 2026_04, Q06497, genes[0], organism, sequence and cross-references
    3, 17 and 20, counting from zero.
  summary: The 328-residue S288C protein encoded by ANT1 at YPR128C has the identifiers
    SGD:S000006332, GeneID 856246 and RefSeq NP_015453.1. These link the older open
    reading frame name to Ant1.
  snapshot_sha256: 77576e3b811880717f1b9ea280c1894a41071ab80e8bd26a9621fa41104b4029
  support: supports
  accessed_at: '2026-12-29T20:01:55.140764Z'
- evidence_id: ant1-record
  kind: database
  reference: UniProtKB:Q06497 https://rest.uniprot.org/uniprotkb/Q06497.json
  locator: Q06497, FUNCTION and GO cross-references 33 and 34. Compare the PubMed
    evidence lists.
  summary: The entry assigns Ant1 to the peroxisomal membrane and GO:0000295 on the
    evidence of PMID:11566870. Its functional summary describes ATP exchange for ADP
    or AMP with outward proton transport. These annotations reuse the cited studies.
  snapshot_sha256: 77576e3b811880717f1b9ea280c1894a41071ab80e8bd26a9621fa41104b4029
  support: supports
  accessed_at: '2026-12-29T20:01:55.140764Z'
- evidence_id: ant1-activity
  kind: database
  reference: GO:0000295 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0000295
  locator: QuickGO GO:0000295, results[0], aspect, isObsolete and definition with
    PMID:11566870.
  summary: The active molecular function covers transfer of ATP, ADP and AMP across
    a membrane. It does not require all three nucleotides in one turnover or prescribe
    the orientation of transport.
  snapshot_sha256: 81ce85bf2fb11cb401bf0edfac6e5a69dc08b79ab5740ff07f921e37a5ece0b6
  support: supports
  accessed_at: '2026-12-29T20:01:55.140764Z'
- evidence_id: ant1-membrane
  kind: primary_source
  reference: PMID:11566870 https://www.embopress.org/doi/pdf/10.1093/emboj/20.18.5049
  locator: Figures 2A–C and 3A–B, pp. 5050–5051. Sucrose gradient, salt extraction
    and protease protection of the oleate-induced organelle fraction.
  summary: Ant1 followed the peroxisomal fraction in UTL-7A. It resisted salt extraction
    and was partly released by carbonate. Proteinase K degraded Ant1 without detergent
    while the matrix enzyme Fox3 remained protected. This distinguishes membrane association
    from residence in the matrix.
  snapshot_sha256: 833d4c44b77bf8c4c84ef46460ab72e57c6bd81b3bad5d7ecd53201bec3e1eae
  support: supports
  accessed_at: '2026-12-29T20:01:55.140764Z'
- evidence_id: ant1-targeting
  kind: primary_source
  reference: PMID:11566870 https://www.embopress.org/doi/pdf/10.1093/emboj/20.18.5049
  locator: Figure 4A–B, pp. 5051–5052, fluorescence and total extracts. Compare Aac2
    and Pgk1 controls.
  summary: In oleate-induced UTL-7A derivatives the Ant1 fusion was punctate in wild
    type and pex13Δ. In pex3Δ and pex19Δ the signal was diffuse and little fusion
    protein remained on the blot. The authors caution that degradation products could
    contribute to diffuse fluorescence.
  snapshot_sha256: 833d4c44b77bf8c4c84ef46460ab72e57c6bd81b3bad5d7ecd53201bec3e1eae
  support: supports
  accessed_at: '2026-12-29T20:01:55.140764Z'
- evidence_id: ant1-growth
  kind: primary_source
  reference: PMID:11566870 https://www.embopress.org/doi/pdf/10.1093/emboj/20.18.5049
  locator: Figure 5B–D and accompanying Results, pp. 5052–5053. FY1679 background
    and laurate complementation.
  summary: The ant1 deletion impaired growth on laurate while growth on oleate and
    ethanol persisted. Plasmid ANT1 restored laurate utilization. On oleate the pat1
    ant1 and pat1 faa2 double deletions both lost the clearing seen with the single
    pat1 deletion.
  snapshot_sha256: 833d4c44b77bf8c4c84ef46460ab72e57c6bd81b3bad5d7ecd53201bec3e1eae
  support: supports
  accessed_at: '2026-12-29T20:01:55.140764Z'
- evidence_id: ant1-protein
  kind: primary_source
  reference: PMID:11566870 https://www.embopress.org/doi/pdf/10.1093/emboj/20.18.5049
  locator: Figure 6A–B, lane 4, and Results on pp. 5053–5054. Table II and Methods
    on purification of Ant1p-His6.
  summary: The authors isolated His6-tagged Ant1 from yeast YPH499 carrying pHPR178.
    Mass spectrometry identified the purified protein. Ant1 antibody recognized the
    affinity eluate and Aac2 antibody did not. The transport assay used reconstituted
    protein.
  snapshot_sha256: 833d4c44b77bf8c4c84ef46460ab72e57c6bd81b3bad5d7ecd53201bec3e1eae
  support: supports
  accessed_at: '2026-12-29T20:01:55.140764Z'
- evidence_id: ant1-exchange
  kind: primary_source
  reference: PMID:11566870 https://www.embopress.org/doi/pdf/10.1093/emboj/20.18.5049
  locator: Figure 7A–B, pp. 5053–5054. Uptake of labeled ATP in proteoliposomes with
    separate internal substrates.
  summary: Reconstituted Ant1 took up labeled ATP efficiently with ATP, ADP or AMP
    inside. Internal GTP and adenosine supported little uptake. The comparison measured
    entry of ATP with a defined preload. It did not follow the exit of labeled AMP
    or ADP.
  snapshot_sha256: 833d4c44b77bf8c4c84ef46460ab72e57c6bd81b3bad5d7ecd53201bec3e1eae
  support: supports
  accessed_at: '2026-12-29T20:01:55.140764Z'
- evidence_id: ant1-specificity
  kind: primary_source
  reference: PMID:11566870 https://www.embopress.org/doi/pdf/10.1093/emboj/20.18.5049
  locator: Figure 7C and Results, p. 5054, ATP homoexchange controls.
  summary: Boiling the protein abolished exchange. Mock preparations and two other
    reconstituted carriers lacked this activity. Carboxyatractyloside and bongkrekic
    acid had little effect on Ant1 under the assay conditions.
  snapshot_sha256: 833d4c44b77bf8c4c84ef46460ab72e57c6bd81b3bad5d7ecd53201bec3e1eae
  support: supports
  accessed_at: '2026-12-29T20:01:55.140764Z'
- evidence_id: ant1-model
  kind: primary_source
  reference: PMID:11566870 https://www.embopress.org/doi/pdf/10.1093/emboj/20.18.5049
  locator: Figure 8 and Discussion, p. 5055, proposed connection to peroxisomal Faa2.
  summary: The authors propose that Ant1 brings in ATP for Faa2 and exports the AMP
    released in activation. They infer the link from transport, reaction stoichiometry
    and growth phenotypes. The figure depicts a model.
  snapshot_sha256: 833d4c44b77bf8c4c84ef46460ab72e57c6bd81b3bad5d7ecd53201bec3e1eae
  support: context_only
  accessed_at: '2026-12-29T20:01:55.140764Z'
- evidence_id: ant1-intact
  kind: primary_source
  reference: PMID:11390660 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A11390660+AND+SRC%3AMED&resultType=core&format=json
  locator: Indexed abstract, comparisons of YPR128c disruption in whole cells and
    lysates and the peroxisomal luciferase assay.
  summary: Medium-chain oxidation and activity of peroxisome-targeted luciferase fell
    in intact mutant yeast. Activities in lysates were comparable to wild type. The
    defect in oxidation spared long-chain substrates. This supports a compartment-dependent
    limitation.
  snapshot_sha256: e584e876082bcc02bc3a8c1279aaeab45b8b8034c38094d9e16c17471db99988
  support: supports
  accessed_at: '2026-12-29T20:01:55.140764Z'
- evidence_id: ant1-acidic
  kind: primary_source
  reference: PMID:15219179 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A15219179+AND+SRC%3AMED&resultType=core&format=json
  locator: Indexed abstract, two modes of Ant1 transport and pH-sensitive GFP in living
    yeast.
  summary: The study reports unidirectional transport as well as nucleotide exchange.
    Proton movement accompanies both modes. The authors describe hetero-exchange as
    electroneutral and report an acidic peroxisomal interior with the GFP probe.
  snapshot_sha256: 3eef269581dc6d3b3be50e59071fec7a812bd5f1466f7c34fd076844f8c2182d
  support: supports
  accessed_at: '2026-12-29T20:01:55.140764Z'
- evidence_id: ant1-alkaline
  kind: primary_source
  reference: PMID:15316083 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A15316083+AND+SRC%3AMED&resultType=core&format=json
  locator: Indexed abstract, targeted yellow fluorescent proteins, wild type and ant1,
    faa2 and pxa2 deletions.
  summary: Two targeted yellow fluorescent probes gave a peroxisomal pH of 8.2 and
    a cytosolic pH of 7.0 in wild type. Loss of ANT1 abolished the gradient. The reported
    peroxisomal value exceeded 8.6 in faa2Δ and remained near 8 in pxa2Δ. The gradient
    has the opposite sign to the GFP report.
  snapshot_sha256: d99451a444e3bd2c435b6a663d99d6417a3e98f4ba173888438b4435f39d6804
  support: supports
  accessed_at: '2026-12-29T20:01:55.140764Z'
- evidence_id: ant1-oxidation
  kind: primary_source
  reference: PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml
  locator: PMC8807639, Figure 1A–B and first Results subsection. Compare [1-14C]octanoate
    oxidation after growth on oleate.
  summary: Cells lacking Ant1 retained about 30% of wild-type octanoate oxidation.
    Removing Pxa1 and Pxa2 as well reduced this to about 10%. The faa2 and fox1 deletions
    each gave near-background activity. The measured endpoint spans activation and
    subsequent oxidation.
  snapshot_sha256: 45469b747705bbaaf824c2015f1d88ad9c83ec6a93afc8e155b805a2911b30dc
  support: supports
  accessed_at: '2026-12-29T20:01:55.140764Z'
- evidence_id: ant1-preload
  kind: primary_source
  reference: PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml
  locator: Figure 2A–C and Methods, ATP Uptake Measurements in Proteoliposomes.
  summary: The authors reconstituted isolated peroxisomal membranes normalized by
    3-hydroxyacyl-CoA dehydrogenase activity. They measured radiolabeled ATP uptake
    after removing external AMP or ADP. These vesicles contain multiple proteins.
  snapshot_sha256: 45469b747705bbaaf824c2015f1d88ad9c83ec6a93afc8e155b805a2911b30dc
  support: supports
  accessed_at: '2026-12-29T20:01:55.140764Z'
- evidence_id: ant1-no-load
  kind: primary_source
  reference: PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml
  locator: Figure 2A, ATP uptake without internal nucleotide. Contrast with the single-protein
    result in PMID:15219179.
  summary: Without a counter-substrate, membranes from wild type and ant1Δ had similarly
    low uptake. Both strains lacking the Pxa1/Pxa2 pair showed negligible uptake.
    The mixed-membrane experiment leaves open whether isolated Ant1 can mediate uniport.
  snapshot_sha256: 45469b747705bbaaf824c2015f1d88ad9c83ec6a93afc8e155b805a2911b30dc
  support: supports
  accessed_at: '2026-12-29T20:01:55.140764Z'
- evidence_id: ant1-amp
  kind: primary_source
  reference: PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml
  locator: Figure 2B, ATP uptake in the AMP-loaded series and associated Results.
  summary: With AMP inside, the ant1 deletion retained about 30% of wild-type ATP
    uptake. The pxa1 pxa2 double deletion retained most activity. The triple deletion
    left almost none.
  snapshot_sha256: 45469b747705bbaaf824c2015f1d88ad9c83ec6a93afc8e155b805a2911b30dc
  support: supports
  accessed_at: '2026-12-29T20:01:55.140764Z'
- evidence_id: ant1-adp
  kind: primary_source
  reference: PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml
  locator: Figure 2C, ADP-loaded proteoliposomes and associated Results.
  summary: With ADP inside, the ant1 deletion retained about 45% of wild-type ATP
    uptake. The triple deletion still retained about 20%. The residual activity depends
    on the counter-substrate.
  snapshot_sha256: 45469b747705bbaaf824c2015f1d88ad9c83ec6a93afc8e155b805a2911b30dc
  support: supports
  accessed_at: '2026-12-29T20:01:55.140764Z'
- evidence_id: ant1-sensor
  kind: primary_source
  reference: PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml
  locator: Figure 3A–B and Methods on ATeam reporters. Compare the peroxisomal and
    cytosolic series after transfer to glucose buffer.
  summary: Loss of Ant1 lowered the peroxisomal ATP reporter signal. Removing Pxa1
    and Pxa2 as well lowered it further. The cytosolic comparisons showed little change.
    The assay compares relative signals after correction with a reporter that does
    not bind ATP.
  snapshot_sha256: 45469b747705bbaaf824c2015f1d88ad9c83ec6a93afc8e155b805a2911b30dc
  support: supports
  accessed_at: '2026-12-29T20:01:55.140764Z'
- evidence_id: ant1-optics
  kind: primary_source
  reference: PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml
  locator: Figure 3 axes, Figure 3 legend and Methods, Measurement of ATP Levels Using
    FRET-Based ATeam Reporter Proteins.
  summary: The axes and acquisition settings give emissions at 527 and 475 nm. The
    ratio subtraction text says 572 and 475 nm. The reported comparisons can be read,
    but the calculation cannot be reconstructed unambiguously.
  snapshot_sha256: 45469b747705bbaaf824c2015f1d88ad9c83ec6a93afc8e155b805a2911b30dc
  support: context_only
  accessed_at: '2026-12-29T20:01:55.140764Z'
- evidence_id: ant1-stats-growth
  kind: primary_source
  reference: DOI:10.3389/fcell.2021.788921 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/Table1.XLSX
  locator: Table S1, Blad1, A6 and A9:H15, wild type and mutant rows in Figure 1B.
  summary: The table marks the wild-type comparisons with ant1Δ, faa2Δ and fox1Δ at
    p < 0.0001. The faa2Δ and fox1Δ comparison is marked nonsignificant. The ant1Δ
    and triple deletion groups differed at p < 0.0001.
  snapshot_sha256: 18360becc0bc5e81a98a521434baf0a3543db03db85d923bc1691efd1ff75177
  support: supports
  accessed_at: '2026-12-29T20:01:55.140764Z'
- evidence_id: ant1-stats-transport
  kind: primary_source
  reference: DOI:10.3389/fcell.2021.788921 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/Table1.XLSX
  locator: Blad1, A6 and Figures 2A–C, D20, D27, D34, E27 and E34.
  summary: The wild-type comparison with ant1Δ gives p = 0.3739 without a counter-substrate
    and p < 0.0001 with either AMP or ADP inside. With AMP and ADP, wild type versus
    the pxa1 pxa2 double deletion gives p = 0.1302 and 0.2746 respectively.
  snapshot_sha256: 18360becc0bc5e81a98a521434baf0a3543db03db85d923bc1691efd1ff75177
  support: supports
  accessed_at: '2026-12-29T20:01:55.140764Z'
- evidence_id: ant1-stats-sensor
  kind: primary_source
  reference: DOI:10.3389/fcell.2021.788921 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/Table1.XLSX
  locator: Blad1, A6 and Figures 3A–B, E43, F43, E50 and F50.
  summary: Both the ant1 deletion and the triple deletion differed from wild type
    in the peroxisomal reporter assay at p < 0.0001. The corresponding comparisons
    for the cytosolic reporter give p = 0.3723 and 0.4788. The worksheet reports unpaired
    two-tailed tests.
  snapshot_sha256: 18360becc0bc5e81a98a521434baf0a3543db03db85d923bc1691efd1ff75177
  support: supports
  accessed_at: '2026-12-29T20:01:55.140764Z'
- evidence_id: ant1-gem-amp
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: Yeast-GEM v9.0.2 SBML, r_1116. See s_0434, s_0439, s_0426 and s_0423 and
    the YPR128C rule.
  summary: The model transfers ATP from cytoplasm to peroxisome and AMP in the opposite
    direction. Both ATP entries point to CHEBI:30616 and both AMP entries to CHEBI:456215.
    The reaction has a lower flux bound of zero.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: context_only
  accessed_at: '2026-12-29T20:01:55.140764Z'
- evidence_id: ant1-gem-adp
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: Yeast-GEM v9.0.2 SBML, r_1111, s_0399, s_0394, s_0434 and s_0439. Compare
    r_1116 and its gene rule.
  summary: A separate YPR128C reaction exchanges cytoplasmic ATP for peroxisomal ADP.
    The two ADP entries point to CHEBI:456216. The model keeps ADP and AMP as alternatives.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: context_only
  accessed_at: '2026-12-29T20:01:55.140764Z'
- evidence_id: ant1-charge
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: Yeast-GEM v9.0.2, r_1111 and r_1116, species charges and unit coefficients.
    Both include s_0801 to s_0794, a proton moving outward.
  summary: At the encoded charges, ATP entry contributes −4 to the peroxisomal pool.
    ADP or AMP exit adds 3 or 2 and proton exit subtracts 1. The net changes are −2
    and −3 respectively. These equations do not implement electrically neutral exchange.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: context_only
  accessed_at: '2026-12-29T20:01:55.140764Z'
- evidence_id: ant1-figure-1
  kind: primary_source
  reference: PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/fcell-09-788921-g001.jpg
  locator: Figure 1A–B, octanoate scheme and whole-cell oxidation after growth on
    oleate.
  summary: The arrows in A propose ATP and AMP exchange. Panel B shows residual octanoate
    oxidation in ant1Δ and a lower mean in the triple deletion. The faa2Δ and fox1Δ
    bars are both near zero.
  snapshot_sha256: db544abb9eb19f2e2e0d66e6e1b3a8c00c05caef797fc6123bb6f3ac94511c46
  support: context_only
  accessed_at: '2026-12-29T20:01:55.140764Z'
- evidence_id: ant1-figure-2
  kind: primary_source
  reference: PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/fcell-09-788921-g002.jpg
  locator: Figure 2A–C, initial rates of ATP uptake with no preload, AMP or ADP.
  summary: The wild-type and ant1Δ bars are similar in A and separate in B and C.
    The triple deletion retains visible uptake with ADP inside. The assay reads ATP
    entry. It cannot identify which reaction produced the internal nucleotide in a
    cell.
  snapshot_sha256: 8c65b93d693dbf0418707f8b0d9fed8fd498bbdda259b487d52035f3cdb53356
  support: context_only
  accessed_at: '2026-12-29T20:01:55.140764Z'
- evidence_id: ant1-figure-3
  kind: primary_source
  reference: PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/fcell-09-788921-g003.jpg
  locator: Figure 3A–B, reporter readouts and axis labels. Compare Methods and Table
    S1.
  summary: The ant1Δ peroxisomal bar is below wild type and above the triple deletion.
    The cytosolic signals overlap. The axes display 527 nm over 475 nm. The calculation
    text names 572 nm as the numerator.
  snapshot_sha256: 6f8c04a60ab5d332fef16df552bab61b270201dca55101ae9f2a8297e4cc6282
  support: context_only
  accessed_at: '2026-12-29T20:01:55.140764Z'
- evidence_id: idp3-identity
  kind: database
  reference: UniProtKB:P53982 https://rest.uniprot.org/uniprotkb/P53982.json
  locator: UniProtKB 2026_04, P53982, genes, organism, sequence and RefSeq, GeneID
    and SGD cross-references 4, 16 and 19, counting from zero.
  summary: IDP3 at YNL009W encodes a 420-residue protein ending in CKL in S288C. The
    same entry links SGD:S000004954, GeneID 855723 and NP_014389.3.
  snapshot_sha256: 4c6fe70fd51abc4480f79ec0dcef55f361cab895c3164c6d644d0c3502423ddd
  support: supports
  accessed_at: '2026-12-29T20:37:00.882798Z'
- evidence_id: idp3-equation
  kind: database
  reference: UniProtKB:P53982 https://rest.uniprot.org/uniprotkb/P53982.json
  locator: P53982, catalytic activity, reaction, EC 1.1.1.42 and Rhea master 19629.
  summary: The entry specifies D-threo-isocitrate and NADP on one side, with 2-oxoglutarate,
    carbon dioxide and NADPH on the other. The annotation does not measure transfer
    of the reductant.
  snapshot_sha256: 4c6fe70fd51abc4480f79ec0dcef55f361cab895c3164c6d644d0c3502423ddd
  support: supports
  accessed_at: '2026-12-29T20:37:00.882798Z'
- evidence_id: idp3-isozyme
  kind: primary_source
  reference: PMID:9452501 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A9452501+AND+SRC%3AMED&resultType=core&format=json
  locator: Indexed abstract, identification of the peroxisomal isozyme and comparison
    of growth phenotypes.
  summary: The authors assign peroxisomal NADP-dependent isocitrate dehydrogenase
    to IDP3. The deletion spared growth on saturated acids. The abstract groups unsaturated
    substrates together and gives no individual rates.
  snapshot_sha256: 9cdddd71ffb1420fd7c48f48df3b5a40c9dfa09267a725e33b5b41ec33ba90ca
  support: supports
  accessed_at: '2026-12-29T20:37:00.882798Z'
- evidence_id: idp3-purified
  kind: primary_source
  reference: PMID:18275837 https://pmc.ncbi.nlm.nih.gov/articles/PMC2295207/
  locator: Results, comparison of yeast and mammalian enzymes, first paragraph and
    Figure 1, lane 3.
  summary: The three yeast isozymes were expressed in yeast lacking the endogenous
    enzymes. The authors describe amino-terminal histidine tags for affinity purification.
    Lane 3 is yeast Idp3. The mouse enzymes are separate preparations.
  snapshot_sha256: 630257a34a9b0d594db6b74f9ea129c5bc33b12cd0635a98a7e747e23a990161
  support: supports
  accessed_at: '2026-12-29T20:37:00.882798Z'
- evidence_id: idp3-kinetics
  kind: primary_source
  reference: PMID:18275837 https://pmc.ncbi.nlm.nih.gov/articles/PMC2295207/
  locator: Enzyme assays and Table 2, Yeast IDP3 column and pH footnote.
  summary: With D-isocitrate and NADP at pH 8.5, the authors report Vmax of 48 ± 1.3
    U/mg and apparent Km values of 15 ± 1.2 µM for isocitrate and 10 ± 1.6 µM for
    NADP. These are decarboxylation measurements with purified enzyme.
  snapshot_sha256: 630257a34a9b0d594db6b74f9ea129c5bc33b12cd0635a98a7e747e23a990161
  support: supports
  accessed_at: '2026-12-29T20:37:00.882798Z'
- evidence_id: idp3-reverse
  kind: primary_source
  reference: PMID:18275837 https://pmc.ncbi.nlm.nih.gov/articles/PMC2295207/
  locator: Results, paragraph preceding Table 2 and methods on saturation kinetics.
  summary: The authors also assayed reductive carboxylation. They report a lower apparent
    Km for isocitrate than for 2-oxoglutarate for yeast Idp3, without giving the reverse
    values. This comparison does not set the net flux in peroxisomes.
  snapshot_sha256: 630257a34a9b0d594db6b74f9ea129c5bc33b12cd0635a98a7e747e23a990161
  support: context_only
  accessed_at: '2026-12-29T20:37:00.882798Z'
- evidence_id: idp3-reuse
  kind: primary_source
  reference: PMID:19854152 https://pmc-oa-opendata.s3.amazonaws.com/PMC2812674.1/PMC2812674.1.xml
  locator: Table 1, yeast columns and footnote a, with reference 11.
  summary: The yeast kinetics in this table are taken from Lu et al. (PMID:18275837).
    The central values for Idp3 agree. The rounded uncertainties do not represent
    another measurement.
  snapshot_sha256: e866dfe468e9634739196e29721dce928cbcc052a8025a82e5a4558ecdb36736
  support: context_only
  accessed_at: '2026-12-29T20:37:00.882798Z'
- evidence_id: idp3-reporter
  kind: primary_source
  reference: PMID:9450993 https://www.embopress.org/doi/pdf/10.1093/emboj/17.3.677
  locator: Pages 681–682 and 685, Figures 6C–D and 7 and cloning procedures.
  summary: In oleate-grown yeast, over 90% of NH-tagged Idp3 was recovered in peroxisomal
    fractions. Immunogold microscopy placed the label in the matrix. The single-copy
    construct used the CTA1 promoter. The Idp2 control gave mainly cytosolic and nuclear
    labeling.
  snapshot_sha256: 49d54feefae4de3adfaa555477919f2abc736ba35dde2f5e076f3eccbd82e292
  support: supports
  accessed_at: '2026-12-29T20:37:00.882798Z'
- evidence_id: idp3-targeting
  kind: primary_source
  reference: PMID:9450993 https://www.embopress.org/doi/pdf/10.1093/emboj/17.3.677
  locator: Page 682, Figure 8 and Results on import of NH-Idp3.
  summary: Deleting PEX5 shifted tagged Idp3 from the pellet to the supernatant. The
    protein remained predominantly in the pellet in pex7 cells. The PTS1 and thiolase
    controls distinguish the import pathways. This experiment does not measure receptor
    binding.
  snapshot_sha256: 49d54feefae4de3adfaa555477919f2abc736ba35dde2f5e076f3eccbd82e292
  support: supports
  accessed_at: '2026-12-29T20:37:00.882798Z'
- evidence_id: idp3-native
  kind: primary_source
  reference: PMID:19854152 https://pmc-oa-opendata.s3.amazonaws.com/PMC2812674.1/PMC2812674.1.xml
  locator: Cell fractionation, Figure 2B and Table 2, authentic IDP3 row.
  summary: The authors report Idp3 levels of 1.1 ± 0.3 and 2.7 ± 0.2 ng per µg of
    protein with oleate and petroselinate, respectively. The pellet contains both
    mitochondria and peroxisomes. The amounts reflect immunoblot estimates.
  snapshot_sha256: e866dfe468e9634739196e29721dce928cbcc052a8025a82e5a4558ecdb36736
  support: supports
  accessed_at: '2026-12-29T20:37:00.882798Z'
- evidence_id: idp3-target-rescue
  kind: primary_source
  reference: PMID:19854152 https://pmc-oa-opendata.s3.amazonaws.com/PMC2812674.1/PMC2812674.1.xml
  locator: Results on IDP2 with a C-terminal CKL signal, Figures 2–4 and Table 2.
  summary: Authentic Idp2 failed to restore growth on petroselinate in the idp2 idp3
    double deletion. Adding CKL to Idp2 gave partial organelle targeting and restored
    growth. Cytosolic Idp2 could preserve viability in the triple deletion without
    restoring petroselinate growth.
  snapshot_sha256: e866dfe468e9634739196e29721dce928cbcc052a8025a82e5a4558ecdb36736
  support: supports
  accessed_at: '2026-12-29T20:37:00.882798Z'
- evidence_id: idp3-dose
  kind: primary_source
  reference: PMID:19854152 https://pmc-oa-opendata.s3.amazonaws.com/PMC2812674.1/PMC2812674.1.xml
  locator: Figure 11A–B and Table 2, multicopy IDP3 row.
  summary: Overexpression from the multicopy plasmid left about 44% of Idp3 in the
    soluble fraction with either carbon source. Overexpressed Idp3 also restored growth
    on oleate to an idp2 zwf1 strain. This rescue does not place ordinary Idp3 in
    the cytosol.
  snapshot_sha256: e866dfe468e9634739196e29721dce928cbcc052a8025a82e5a4558ecdb36736
  support: context_only
  accessed_at: '2026-12-29T20:37:00.882798Z'
- evidence_id: idp3-growth
  kind: primary_source
  reference: PMID:9450993 https://www.embopress.org/doi/pdf/10.1093/emboj/17.3.677
  locator: Pages 682–683, Figure 9A–C and yeast strains on page 685.
  summary: The BJ1991 comparison shows growth of the idp3 deletion on oleate, with
    a lower final signal than wild type in panel A. The deficit was much greater with
    linoleic and petroselinic acids. The three curves use different observation periods.
  snapshot_sha256: 49d54feefae4de3adfaa555477919f2abc736ba35dde2f5e076f3eccbd82e292
  support: supports
  accessed_at: '2026-12-29T20:37:00.882798Z'
- evidence_id: idp3-viability
  kind: primary_source
  reference: PMID:9920883 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A9920883+AND+SRC%3AMED&resultType=core&format=json
  locator: Indexed abstract, viability after transfer to oleate or docosahexaenoate.
  summary: The idp2 zwf1 double mutant rapidly lost viability on oleate. The idp3
    mutant did not show this loss on docosahexaenoate despite failure to grow. The
    authors propose separate cytosolic protection against oxidants.
  snapshot_sha256: d16a892b5c72edc2a302d5584aa8cf88f21d85a7053a4ffcea14fb67f7c17e2e
  support: supports
  accessed_at: '2026-12-29T20:37:00.882798Z'
- evidence_id: idp3-dependence
  kind: primary_source
  reference: PMID:9450993 https://www.embopress.org/doi/pdf/10.1093/emboj/17.3.677
  locator: Pages 678–679, Figure 2A and cell-free assay conditions on page 686.
  summary: In the organelle preparation oleate oxidation proceeded without added NADPH.
    Docosahexaenoate oxidation increased after NADPH addition. The activity trace
    follows oxidation of labeled fatty acids and does not isolate a specific reductase.
  snapshot_sha256: 49d54feefae4de3adfaa555477919f2abc736ba35dde2f5e076f3eccbd82e292
  support: supports
  accessed_at: '2026-12-29T20:37:00.882798Z'
- evidence_id: idp3-fraction
  kind: primary_source
  reference: PMID:9450993 https://www.embopress.org/doi/pdf/10.1093/emboj/17.3.677
  locator: Pages 678–679, Figure 2B–C, 2,4-dienoyl-CoA reductase activity.
  summary: Reductase activity followed the peroxisomal marker on a density gradient.
    Most activity shifted to the supernatant in the pex5 deletion. The fractionation
    assay does not identify the polypeptide by sequence.
  snapshot_sha256: 49d54feefae4de3adfaa555477919f2abc736ba35dde2f5e076f3eccbd82e292
  support: supports
  accessed_at: '2026-12-29T20:37:00.882798Z'
- evidence_id: idp3-oxidation
  kind: primary_source
  reference: PMID:9450993 https://www.embopress.org/doi/pdf/10.1093/emboj/17.3.677
  locator: Pages 682–683, Figure 10A, and page 686, intact-cell measurements.
  summary: Intact idp3 cells oxidized much less labeled docosahexaenoate than wild
    type. Expression of NH-tagged Idp3 under the CTA1 promoter restored most activity.
    The pex6 and fox1 controls showed little activity.
  snapshot_sha256: 49d54feefae4de3adfaa555477919f2abc736ba35dde2f5e076f3eccbd82e292
  support: supports
  accessed_at: '2026-12-29T20:37:00.882798Z'
- evidence_id: idp3-opened
  kind: primary_source
  reference: PMID:9450993 https://www.embopress.org/doi/pdf/10.1093/emboj/17.3.677
  locator: Pages 682–683, Figure 10B, and page 686, cell-free measurements.
  summary: After disruption of the membrane barrier the organelle preparations from
    wild type and the deletion strain gave similar oxidation rates with NAD and NADPH
    supplied. The comparison changes both compartment integrity and cofactor availability.
  snapshot_sha256: 49d54feefae4de3adfaa555477919f2abc736ba35dde2f5e076f3eccbd82e292
  support: supports
  accessed_at: '2026-12-29T20:37:00.882798Z'
- evidence_id: idp3-tracer
  kind: primary_source
  reference: PMID:9450993 https://www.embopress.org/doi/pdf/10.1093/emboj/17.3.677
  locator: Figures 10–11 on pages 683–684. Compare wild type, idp3 and lane M.
  summary: With labeled C22:6, the idp3 cells accumulated a band at 30 and 60 minutes
    that migrated with the C22:7 marker. This band was absent from the corresponding
    wild-type lanes. A second band in the mutant remained unidentified.
  snapshot_sha256: 49d54feefae4de3adfaa555477919f2abc736ba35dde2f5e076f3eccbd82e292
  support: supports
  accessed_at: '2026-12-29T20:37:00.882798Z'
- evidence_id: idp3-cleavage
  kind: primary_source
  reference: PMID:9450993 https://www.embopress.org/doi/pdf/10.1093/emboj/17.3.677
  locator: Page 686, identification of accumulating fatty acids and synthesis of the
    standard.
  summary: The authors hydrolyzed CoA esters with alkali before extracting the acids
    for thin-layer chromatography. An acyl-CoA oxidase introduced the trans-2 bond
    in the marker preparation. The plate did not directly resolve the intact thioester
    or independently assign every double bond.
  snapshot_sha256: 49d54feefae4de3adfaa555477919f2abc736ba35dde2f5e076f3eccbd82e292
  support: supports
  accessed_at: '2026-12-29T20:37:00.882798Z'
- evidence_id: idp3-shuttle
  kind: primary_source
  reference: PMID:9450993 https://www.embopress.org/doi/pdf/10.1093/emboj/17.3.677
  locator: Page 685, Figure 12 and Discussion on the isocitrate and 2-oxoglutarate
    shuttle.
  summary: The proposed cycle uses peroxisomal isocitrate oxidation to regenerate
    NADPH. The authors explicitly allow other transported metabolites. They did not
    identify the transport proteins or trace a cofactor molecule to the reductase.
  snapshot_sha256: 49d54feefae4de3adfaa555477919f2abc736ba35dde2f5e076f3eccbd82e292
  support: context_only
  accessed_at: '2026-12-29T20:37:00.882798Z'
- evidence_id: idp3-gem
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: Yeast-GEM 9.0.2, model/yeast-GEM.xml, r_0661, gene YNL009W, species and
    flux bounds.
  summary: The forward peroxisomal reaction consumes s_0942 and s_1211 and produces
    s_0184, s_0462 and s_1215. The model links s_0942 to CHEBI:16087. Its label leaves
    the stereochemistry unspecified.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: context_only
  accessed_at: '2026-12-29T20:37:00.882798Z'
- evidence_id: idp3-balance
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: Yeast-GEM 9.0.2, all reactions containing s_1215 or s_1211. Compare r_0661,
    r_2303 and r_2304 and their gene rules.
  summary: In the model only r_0661 produces peroxisomal NADPH. The two consuming
    reactions both use YNL202W and return NADP with unit stoichiometry. Steady state
    requires their combined flux to equal r_0661. This constraint does not measure
    flux in yeast.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: context_only
  accessed_at: '2026-12-29T20:37:00.882798Z'
- evidence_id: idp3-carriers
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: Yeast-GEM 9.0.2, r_1647, r_1688 and their flux bounds and gene associations.
  summary: The model allows reversible 2-oxoglutarate transport and reversible citrate
    and isocitrate exchange. Neither transport reaction has a gene rule. This is not
    evidence for a dedicated isocitrate and 2-oxoglutarate antiporter.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: context_only
  accessed_at: '2026-12-29T20:37:00.882798Z'
- evidence_id: idp3-idp-rhea
  kind: database
  reference: RHEA:19630 https://www.rhea-db.org/rhea/19630
  locator: Rhea 142, 19630, sides 19629_L and 19629_R. Compare the master and directional
    reaction list.
  summary: D-threo-isocitrate and NADP give 2-oxoglutarate, carbon dioxide and NADPH.
    All five coefficients are one. This balanced oxidative direction has no extra
    free proton.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T20:37:00.882798Z'
- evidence_id: idp3-isomer
  kind: database
  reference: CHEBI:15562 http://purl.obolibrary.org/obo/CHEBI_15562
  locator: ChEBI 255, CHEBI:15562 and CHEBI:16087, direct parent, formulas, charge
    and InChIKeys.
  summary: D-threo-isocitrate(3-) is a child of isocitrate(3-). Both entries have
    formula C6H5O7 and charge −3. Their InChIKeys differ. The generic identifier in
    the model does not specify the isomer.
  snapshot_sha256: 64a662d98e2857cffad813b2fffee23d0b3c5846128ab666ce5db46cfb95c9aa
  support: supports
  accessed_at: '2026-12-29T20:37:00.882798Z'
- evidence_id: idp3-c22-rhea
  kind: database
  reference: RHEA:44921 https://www.rhea-db.org/rhea/44921
  locator: Rhea 142, 44921, sides 44920_L and 44920_R, unit coefficients and parent
    61893.
  summary: The 2E,4Z,7Z,10Z,13Z,16Z,19Z C22 ester consumes NADPH and a proton to give
    the 3E,7Z,10Z,13Z,16Z,19Z C22 ester and NADP. This reaction is a specific case
    of the 2E,4Z reduction.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T20:37:00.882798Z'
- evidence_id: idp3-seven
  kind: database
  reference: CHEBI:77559 http://purl.obolibrary.org/obo/CHEBI_77559
  locator: ChEBI 255, CHEBI:77559, label, formula, charge and direct parent.
  summary: The C22:7 thioester carries a 2E bond followed by six Z bonds. The tetraanion
    has formula C43H60N7O17P3S and belongs to the trans-2-enoyl class CHEBI:58856.
  snapshot_sha256: 64a662d98e2857cffad813b2fffee23d0b3c5846128ab666ce5db46cfb95c9aa
  support: supports
  accessed_at: '2026-12-29T20:37:00.882798Z'
- evidence_id: idp3-six
  kind: database
  reference: CHEBI:84791 http://purl.obolibrary.org/obo/CHEBI_84791
  locator: ChEBI 255, CHEBI:84791, label, formula, charge and direct parents.
  summary: The C22:6 product has a 3E bond and five distal Z bonds. The tetraanion
    has formula C43H62N7O17P3S and belongs to both CHEBI:58521 and CHEBI:85493. It
    differs from the starting 4Z docosahexaenoyl ester.
  snapshot_sha256: 64a662d98e2857cffad813b2fffee23d0b3c5846128ab666ce5db46cfb95c9aa
  support: supports
  accessed_at: '2026-12-29T20:37:00.882798Z'
- evidence_id: idp3-context-16894907
  kind: primary_source
  reference: PMID:16894907 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A16894907+AND+SRC%3AMED&resultType=core&format=json
  locator: Indexed abstract, NAD kinase mutants and controls.
  summary: The abstract names UTR1, POS5 and YEF1 in the disruption study and uses
    idp3 and fox1 controls. It repeats Utr1p in the introductory list. The authors
    propose transfer of NADP into the organelle without measuring that transport directly.
  snapshot_sha256: df78ef55a635a7814c566993add21d7f8082f2bea795e9ac63e6c1cb21881dad
  support: context_only
  accessed_at: '2026-12-29T20:37:00.882798Z'
- evidence_id: idp3-context-9175438
  kind: primary_source
  reference: PMID:9175438 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A9175438+AND+SRC%3AMED&resultType=core&format=json
  locator: Bibliographic record and link from Yeast-GEM r_0661.
  summary: The model cites a review of yeast tricarboxylic acid cycle isozymes. The
    indexed record has no abstract. I used the citation to check model provenance
    only. It supplies no direct assay for Idp3 or Sps19.
  snapshot_sha256: ff1b4a0ae2af7dd42b961c1460b2c22e3a4eae23961f9ea0b6712dde5d2963aa
  support: context_only
  accessed_at: '2026-12-29T20:37:00.882798Z'
- evidence_id: c8-method-link
  kind: primary_source
  reference: PMID:19830908 https://pmc.ncbi.nlm.nih.gov/articles/PMC3005976/
  locator: PMC3005976, substrate preparation, P5, citations 6 and 8. Reference 8 and
    Figure 5 caption, peak I.
  summary: The yeast study cites Shoukry and Schulz among the sources for preparing
    the 3,5 dienes. In the chromatogram caption the authors call the C8 standard 3,5-cis-octadienoyl-CoA.
  snapshot_sha256: 9d28c1e89180fbb25b096340b1928f7f54bf82dc650b10ed32653ed67487e3e1
  support: supports
  accessed_at: '2026-12-29T23:03:18.609174Z'
- evidence_id: c8-method-minor
  kind: primary_source
  reference: PMID:9506993 https://www.jbc.org/article/S002192581863964X/pdf#page=2
  locator: Shoukry and Schulz, p. 6893, Synthesis of Substrates, preparation of 2-trans-5-cis-octadienoyl-CoA
    and removal of its minor product.
  summary: The authors identify a minor product as 3-trans-5-cis-octadienoyl-CoA.
    When describing its separation from the 2,5 diene, they call it 3,5-cis-octadienoyl-CoA.
  snapshot_sha256: d687b4d56ab0a437383e8cc6be7bd049af64a2b9bebb4486bd45382022c552da
  support: supports
  accessed_at: '2026-12-29T23:03:18.609174Z'
- evidence_id: c8-method-stock
  kind: primary_source
  reference: PMID:9506993 https://www.jbc.org/article/S002192581863964X/pdf#page=2
  locator: Shoukry and Schulz, p. 6892, footnote 1, and p. 6893, Synthesis of Substrates,
    separate preparation of the 3,5 diene.
  summary: The footnote expands the short 3,5 name to 3,5-cis-octadienoyl-CoA. The
    authors use that name for the product they prepared separately from 5-cis-octenoyl-CoA
    with an Arthrobacter oxidase preparation and purified by HPLC.
  snapshot_sha256: d687b4d56ab0a437383e8cc6be7bd049af64a2b9bebb4486bd45382022c552da
  support: supports
  accessed_at: '2026-12-29T23:03:18.609174Z'
- evidence_id: ren-c14-method
  kind: primary_source
  reference: PMID:14707139 https://www.researchgate.net/publication/5395958_An_Alternative_Pathway_of_Oleate_-Oxidation_in_Escherichia_coli_Involving_the_Hydrolysis_of_a_Dead_End_Intermediate_by_a_Thioesterase
  locator: Ren et al. (2004), p. 11043, Syntheses of Substrates and Metabolites, preparation
    of the 3,5 diene.
  summary: The authors describe a C14 diene and removal of a 2,5 impurity. This procedure
    addresses a longer chain than the C8 substrate in the yeast chromatogram.
  snapshot_sha256: f8d9ed011cd8a814f0439d7b71155268975e8972881cd468f1a696fe1b21e054
  support: context_only
  accessed_at: '2026-12-29T23:03:18.609174Z'
- evidence_id: npy1-redox-identity
  kind: database
  reference: UniProtKB:P53164 https://rest.uniprot.org/uniprotkb/P53164.json
  locator: P53164.json, /primaryAccession, /organism/taxonId, /genes/0, /uniProtKBCrossReferences/17
    and /references/3–4.
  summary: The reviewed S288C entry links NPY1 and YGL067W to SGD:S000003035. It cites
    both yeast pyrophosphatase studies. The RNA hydrolase name describes a separate
    substrate.
  snapshot_sha256: a7f261efd8cc6639106dfdb66d548a4519aa8719a5966dfb650ec41505b03353
  support: supports
  accessed_at: '2026-12-30T02:05:10.594422Z'
- evidence_id: npy1-redox-specific
  kind: database
  reference: UniProtKB:P53164 https://rest.uniprot.org/uniprotkb/P53164.json
  locator: P53164.json, /comments/1–3/reaction and /comments/3/reaction/reactionCrossReferences/0.
  summary: The free NADH reaction maps to RHEA:48868. Separate entries cover NAD⁺
    hydrolysis and RNA decapping. Only the reduced free dinucleotide yields reduced
    nicotinamide mononucleotide in this comparison.
  snapshot_sha256: a7f261efd8cc6639106dfdb66d548a4519aa8719a5966dfb650ec41505b03353
  support: supports
  accessed_at: '2026-12-30T02:05:10.594422Z'
- evidence_id: npy1-redox-metal
  kind: database
  reference: UniProtKB:P53164 https://rest.uniprot.org/uniprotkb/P53164.json
  locator: P53164.json, /comments/4/cofactors/0 and /comments/4/note.
  summary: The magnesium annotation and the proposed count of three ions per subunit
    come from similarity to Q9DCN1. They do not measure occupancy in yeast.
  snapshot_sha256: a7f261efd8cc6639106dfdb66d548a4519aa8719a5966dfb650ec41505b03353
  support: context_only
  accessed_at: '2026-12-30T02:05:10.594422Z'
- evidence_id: npy1-redox-location
  kind: database
  reference: UniProtKB:P53164 https://rest.uniprot.org/uniprotkb/P53164.json
  locator: P53164.json, /comments/8/subcellularLocations/0 and /sequence/value.
  summary: The sequence ends in SHL. The peroxisome annotation cites PMID:11361135
    and therefore does not constitute a second localization experiment.
  snapshot_sha256: a7f261efd8cc6639106dfdb66d548a4519aa8719a5966dfb650ec41505b03353
  support: context_only
  accessed_at: '2026-12-30T02:05:10.594422Z'
- evidence_id: npy1-redox-products
  kind: primary_source
  reference: PMID:11361135 https://pubmed.ncbi.nlm.nih.gov/11361135/
  locator: Europe PMC MED 11361135, abstract, first two sentences on substrate and
    product specificity.
  summary: The cloned yeast NPY1 gene encodes a diphosphatase that prefers NADH and
    produces reduced nicotinamide mononucleotide (NMNH) and AMP. Oxidized NAD is another
    substrate.
  snapshot_sha256: 45e0c67da6475fc9fe8483408eb471e9e7e78c42db46f7a52e947fd26e709ccd
  support: supports
  accessed_at: '2026-12-30T02:05:10.594422Z'
- evidence_id: npy1-redox-kinetics
  kind: primary_source
  reference: PMID:11361135 https://pubmed.ncbi.nlm.nih.gov/11361135/
  locator: Europe PMC MED 11361135, abstract, ordered list of kinetic parameters.
  summary: For NADH and NAD⁺, respectively, the authors give apparent Michaelis constants
    of 0.17 and 0.5 mM and turnover numbers of 1.5 and 0.6 per second. These parameters
    describe an enzyme assay.
  snapshot_sha256: 45e0c67da6475fc9fe8483408eb471e9e7e78c42db46f7a52e947fd26e709ccd
  support: supports
  accessed_at: '2026-12-30T02:05:10.594422Z'
- evidence_id: npy1-redox-gfp
  kind: primary_source
  reference: PMID:11361135 https://pubmed.ncbi.nlm.nih.gov/11361135/
  locator: Europe PMC MED 11361135, abstract, SHL sequence and localization experiments.
  summary: Npy1 fused to the C terminus of yeast-enhanced GFP localized to peroxisomes.
    Indirect immunofluorescence showed colocalization with thiolase. The authors describe
    the terminal SHL as a candidate targeting signal.
  snapshot_sha256: 45e0c67da6475fc9fe8483408eb471e9e7e78c42db46f7a52e947fd26e709ccd
  support: supports
  accessed_at: '2026-12-30T02:05:10.594422Z'
- evidence_id: npy1-redox-purified
  kind: primary_source
  reference: PMID:10873676 https://pubmed.ncbi.nlm.nih.gov/10873676/
  locator: Europe PMC MED 10873676, abstract, organism order, expression host and
    purified enzymes.
  summary: The authors expressed yeast and nematode enzymes in E. coli. Magnesium
    and manganese activated the purified proteins. The reported 30- to 50-fold activity
    preference for NADH over NAD⁺ covers both enzymes and does not assign either endpoint
    to yeast.
  snapshot_sha256: 3289d6f346d1dbae243147d7751788e187ccc685a1e264601e0d6590fcfecd32
  support: supports
  accessed_at: '2026-12-30T02:05:10.594422Z'
- evidence_id: npy1-redox-strain
  kind: primary_source
  reference: PMID:27208243 https://pubmed.ncbi.nlm.nih.gov/27208243/
  locator: PMC4936582, Materials and Methods, BJ1991 derivatives and assay of fatty
    acid oxidation in intact yeast.
  summary: The study used BJ1991 derivatives and replaced NPY1 in the mdh3 deletion
    background. The assay measured trapped radiolabeled carbon dioxide from [1-¹⁴C]octanoate
    in oleate-grown yeast relative to wild type. It did not measure NAD transport.
  snapshot_sha256: adca23ec0338967cb4bc5da0e63420a87d498bf473994a06967db568dc84a511
  support: supports
  accessed_at: '2026-12-30T02:05:10.594422Z'
- evidence_id: npy1-redox-mdh
  kind: primary_source
  reference: PMID:27208243 https://pubmed.ncbi.nlm.nih.gov/27208243/
  locator: PMC4936582, Results on complementation and Figure 4B–C, octanoate activity
    and the separate oleate growth curves.
  summary: The mdh3 deletion retained 31% of wild-type octanoate oxidation. Reintroducing
    yeast MDH3 gave 94% and expressing Arabidopsis PXN gave 73%. The authors report
    blocked oxidation in the fox1 control.
  snapshot_sha256: adca23ec0338967cb4bc5da0e63420a87d498bf473994a06967db568dc84a511
  support: supports
  accessed_at: '2026-12-30T02:05:10.594422Z'
- evidence_id: npy1-redox-alone
  kind: primary_source
  reference: PMID:27208243 https://pubmed.ncbi.nlm.nih.gov/27208243/
  locator: PMC4936582, Figure 5B and accompanying Results on the npy1 single deletion.
  summary: The authors give relative octanoate oxidation of 96% for npy1Δ and 97%
    for npy1Δ expressing PXN. The reference is wild type. Loss of Npy1 alone had little
    effect under these conditions.
  snapshot_sha256: adca23ec0338967cb4bc5da0e63420a87d498bf473994a06967db568dc84a511
  support: supports
  accessed_at: '2026-12-30T02:05:10.594422Z'
- evidence_id: npy1-redox-response
  kind: primary_source
  reference: PMID:27208243 https://pubmed.ncbi.nlm.nih.gov/27208243/
  locator: PMC4936582, Figure 5B, PXN bars joined by the bracket and vector controls.
    Read against the 0–125% axis.
  summary: With PXN, mdh3Δ gave about 74% of wild-type oxidation and mdh3Δ npy1Δ about
    44%. The authors mark this contrast P < 0.001 in technical triplicates. The corresponding
    vector bars are near 31% and 27%. The bracket compares the two PXN strains.
  snapshot_sha256: adca23ec0338967cb4bc5da0e63420a87d498bf473994a06967db568dc84a511
  support: supports
  accessed_at: '2026-12-30T02:05:10.594422Z'
- evidence_id: npy1-redox-ambiguity
  kind: primary_source
  reference: PMID:27208243 https://pubmed.ncbi.nlm.nih.gov/27208243/
  locator: PMC4936582, Figure 5A legend compared with Figure 5B and the plasmid description
    in Methods.
  summary: The immunoblot legend labels both lanes 3 and 7 as npy1Δ expressing PXN.
    The activity panel labels the double deletion separately. Lane 7 alone cannot
    verify expression in that strain.
  snapshot_sha256: adca23ec0338967cb4bc5da0e63420a87d498bf473994a06967db568dc84a511
  support: context_only
  accessed_at: '2026-12-30T02:05:10.594422Z'
- evidence_id: npy1-redox-exchange
  kind: primary_source
  reference: PMID:27208243 https://pubmed.ncbi.nlm.nih.gov/27208243/
  locator: PMC4936582, Figure 3, middle group of bars and legend, initial uptake of
    labeled AMP.
  summary: In liposomes containing yeast membranes with recombinant PXN-His, labeled
    AMP entered against internal NAD at all three concentrations shown. This tests
    the reciprocal orientation to the proposed NAD import. The experiment used a plant
    protein.
  snapshot_sha256: adca23ec0338967cb4bc5da0e63420a87d498bf473994a06967db568dc84a511
  support: supports
  accessed_at: '2026-12-30T02:05:10.594422Z'
- evidence_id: npy1-redox-model
  kind: primary_source
  reference: PMID:27208243 https://pubmed.ncbi.nlm.nih.gov/27208243/
  locator: PMC4936582, Results immediately following Figure 5 and Discussion on the
    proposed AMP counter-substrate.
  summary: The authors propose that Npy1 consumes peroxisomal NADH and supplies AMP
    for exchange with NAD⁺ through introduced PXN. They infer the difference in internal
    AMP between mutants. The oxidation assay did not quantify that pool.
  snapshot_sha256: adca23ec0338967cb4bc5da0e63420a87d498bf473994a06967db568dc84a511
  support: context_only
  accessed_at: '2026-12-30T02:05:10.594422Z'
- evidence_id: npy1-redox-dh-host
  kind: primary_source
  reference: PMID:37759694 https://pubmed.ncbi.nlm.nih.gov/37759694/
  locator: PMC10526880.1, Methods on S. cerevisiae strains, Figure 4B and Table S2,
    page 7 of the supplementary PDF.
  summary: The octanoate series used BJ1991 derivatives. Table S2 lists the mdh3 and
    npy1 double deletion with and without the D. hansenii PMP47 plasmid. The BY4741
    growth test used another strain series.
  snapshot_sha256: 46abb534ad0116b43f5c7edde94584b27326680b6e2c3abf914011604012f0ed
  support: supports
  accessed_at: '2026-12-30T02:05:10.594422Z'
- evidence_id: npy1-redox-dh-rate
  kind: primary_source
  reference: PMID:37759694 https://pubmed.ncbi.nlm.nih.gov/37759694/
  locator: PMC10526880.1, section 3.4 and Figure 4B, top two mdh3Δ npy1Δ bars below
    fox1Δ on the 0–400 scale.
  summary: With [1-¹⁴C]octanoate, oxidation in the double deletion rose from about
    46 to 295 pmol per hour per million cells with DhPmp47. The wild-type bar without
    the carrier is near 320. These are estimates from the plot, which reports means
    and standard deviations for n = 4.
  snapshot_sha256: 46abb534ad0116b43f5c7edde94584b27326680b6e2c3abf914011604012f0ed
  support: supports
  accessed_at: '2026-12-30T02:05:10.594422Z'
- evidence_id: npy1-redox-dh-infer
  kind: primary_source
  reference: PMID:37759694 https://pubmed.ncbi.nlm.nih.gov/37759694/
  locator: PMC10526880.1, Discussion comparing DhPmp47 with AtPXN.
  summary: The authors infer that DhPmp47 can support oxidation without Npy1 and suggest
    exchange of NAD⁺ for NADH. The counter-substrate was not identified directly in
    the yeast oxidation assay.
  snapshot_sha256: 46abb534ad0116b43f5c7edde94584b27326680b6e2c3abf914011604012f0ed
  support: context_only
  accessed_at: '2026-12-30T02:05:10.594422Z'
- evidence_id: npy1-redox-equation
  kind: database
  reference: RHEA:48869 https://www.rhea-db.org/rhea/48869
  locator: Rhea 142 RDF, rh:48868 rh:directionalReaction rh:48869, rh:substrates rh:48868_L
    and rh:products rh:48868_R.
  summary: The approved hydrolysis uses NADH and water to form reduced β-nicotinamide
    D-ribonucleotide, AMP and two hydrons. Rhea specifies the chemical reaction independently
    of the enzyme and compartment.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-30T02:05:10.594422Z'
- evidence_id: npy1-redox-role-57945
  kind: database
  reference: RHEA:48869 https://www.rhea-db.org/rhea/48869
  locator: Rhea 142 RDF, rh:48868_L / rh:contains1 / rh:Participant_48868_compound_1650
    / rh:compound / rh:accession.
  summary: The substrates side of RHEA:48869 lists CHEBI:57945 with coefficient 1.
    Its formula is C21H27N7O14P2 and its charge is -2.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-30T02:05:10.594422Z'
- evidence_id: npy1-redox-role-15377
  kind: database
  reference: RHEA:48869 https://www.rhea-db.org/rhea/48869
  locator: Rhea 142 RDF, rh:48868_L / rh:contains1 / rh:Participant_48868_compound_1283
    / rh:compound / rh:accession.
  summary: The substrates side of RHEA:48869 lists CHEBI:15377 with coefficient 1.
    Its formula is H2O and its charge is 0.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-30T02:05:10.594422Z'
- evidence_id: npy1-redox-role-90832
  kind: database
  reference: RHEA:48869 https://www.rhea-db.org/rhea/48869
  locator: Rhea 142 RDF, rh:48868_R / rh:contains1 / rh:Participant_48868_compound_12247
    / rh:compound / rh:accession.
  summary: The products side of RHEA:48869 lists CHEBI:90832 with coefficient 1. Its
    formula is C11H15N2O8P and its charge is -2.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-30T02:05:10.594422Z'
- evidence_id: npy1-redox-role-456215
  kind: database
  reference: RHEA:48869 https://www.rhea-db.org/rhea/48869
  locator: Rhea 142 RDF, rh:48868_R / rh:contains1 / rh:Participant_48868_compound_2590
    / rh:compound / rh:accession.
  summary: The products side of RHEA:48869 lists CHEBI:456215 with coefficient 1.
    Its formula is C10H12N5O7P and its charge is -2.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-30T02:05:10.594422Z'
- evidence_id: npy1-redox-role-15378
  kind: database
  reference: RHEA:48869 https://www.rhea-db.org/rhea/48869
  locator: Rhea 142 RDF, rh:48868_R / rh:contains2 / rh:Participant_48868_compound_3249
    / rh:compound / rh:accession.
  summary: The products side of RHEA:48869 lists CHEBI:15378 with coefficient 2. Its
    formula is H and its charge is 1.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-30T02:05:10.594422Z'
- evidence_id: npy1-redox-dh-gpd
  kind: primary_source
  reference: PMID:37759694 https://pubmed.ncbi.nlm.nih.gov/37759694/
  locator: PMC10526880.1, Figure 4B, mdh3Δ gpd1Δ pair immediately below the mdh3Δ
    npy1Δ pair. Table S2, BJ1991 derivatives on p. 7.
  summary: In the mdh3 gpd1 double deletion, the octanoate oxidation bars lie near
    40 without and 300 pmol per hour per million cells with DhPmp47. The table identifies
    this separate double deletion by the gpd1::KanMX marker.
  snapshot_sha256: 46abb534ad0116b43f5c7edde94584b27326680b6e2c3abf914011604012f0ed
  support: supports
  accessed_at: '2026-12-30T02:05:10.594422Z'
- evidence_id: npy1-redox-pxn-fig3
  kind: primary_source
  reference: pxn-fig3 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d19d/4936582/8cac0814424c/PP_PP201600540D_f3.jpg
  locator: PMC4936582, Figure 3, AMP uptake with PXN-His and internal NAD⁺.
  summary: The radiolabel follows AMP into liposomes. This is the reciprocal direction
    to the proposed entry of NAD⁺ into yeast peroxisomes.
  snapshot_sha256: e7815c7c70c13c02ac3d52031d0b3669afbeaafd78b7cf6753042769ebc8cdf2
  support: context_only
  accessed_at: '2026-12-30T02:05:10.594422Z'
- evidence_id: npy1-redox-pxn-fig4
  kind: primary_source
  reference: pxn-fig4 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d19d/4936582/eddbb63f8ce0/PP_PP201600540D_f4.jpg
  locator: PMC4936582, Figure 4C, octanoate oxidation.
  summary: The vector control in mdh3Δ is near 31% of wild type. The MDH3 and PXN
    bars are near 95% and 74%, respectively.
  snapshot_sha256: 8b1994d2b305397c73d9b3961fb292ff978df695fc6c9e44837d3c988309ed32
  support: supports
  accessed_at: '2026-12-30T02:05:10.594422Z'
- evidence_id: npy1-redox-pxn-fig5
  kind: primary_source
  reference: pxn-fig5 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d19d/4936582/3c7a0845e697/PP_PP201600540D_f5.jpg
  locator: PMC4936582, Figure 5, four lower activity bars and significance bracket.
  summary: The two vector controls are near 31% and 27%. The corresponding PXN bars
    are near 74% and 44%. The bracket compares the PXN strains. The data support attenuation
    and leave residual activity.
  snapshot_sha256: cad4f2f17c894178fb41c219f788db114643bd238aee4c763ffae9499fab488f
  support: supports
  accessed_at: '2026-12-30T02:05:10.594422Z'
- evidence_id: npy1-redox-figure4
  kind: primary_source
  reference: figure4 https://pmc-oa-opendata.s3.amazonaws.com/PMC10526880.1/biomolecules-13-01294-g004.jpg
  locator: PMC10526880, Figure 4B, double deletion with and without DhPmp47.
  summary: The bars for mdh3Δ npy1Δ lie near 46 and 295 on the absolute activity axis.
    The wild-type bar lies near 322. These values are visual estimates.
  snapshot_sha256: 54559afa8c1f919b5c3635661a8eaa2613c4dedb96aa4faed06a3bc4da074c15
  support: supports
  accessed_at: '2026-12-30T02:05:10.594422Z'
- evidence_id: npy1-redox-strains
  kind: primary_source
  reference: strains https://pmc-oa-opendata.s3.amazonaws.com/PMC10526880.1/biomolecules-13-01294-s001.zip
  locator: PMC10526880, supplementary archive, Table S2 on page 7.
  summary: The table traces the BJ1991 double deletion to the earlier PXN study. The
    BY4741 background concerns a separate growth comparison.
  snapshot_sha256: a88510e33c228e42e43c9bbf13c53c9439226438b4b0bdac4e0323a89b73f377
  support: supports
  accessed_at: '2026-12-30T02:05:10.594422Z'
- evidence_id: pxa-entry-id1
  kind: authority
  reference: UniProtKB:P41909 https://rest.uniprot.org/uniprotkb/P41909.json
  locator: 'UniProtKB P41909, #/genes/0, #/organism/taxonId and #/uniProtKBCrossReferences/27.'
  summary: The S288C entry for PXA1 gives PAT2 as a synonym, YPL147W as its locus
    and SGD S000006068 as the corresponding gene. The protein number in the import
    protein name follows the PAT designation.
  accessed_at: '2026-12-31T03:14:17.742852Z'
  snapshot_sha256: 90c24cfd2d74f981ba13487bff936de5a6986d43de1d340de30c622fb051fa2a
  support: supports
- evidence_id: pxa-entry-site1
  kind: authority
  reference: UniProtKB:P41909 https://rest.uniprot.org/uniprotkb/P41909.json
  locator: 'UniProtKB P41909, #/comments/0, #/comments/1, #/comments/3 and #/uniProtKBCrossReferences/52
    and 58.'
  summary: The reviewed entry places Pxa1 in the peroxisomal membrane and pairs it
    with Pxa2. It links long-chain fatty acid transporter activity to genetic evidence
    and identifies peroxisomal import as the process. It separately reports a contribution
    to ATP uptake.
  accessed_at: '2026-12-31T03:14:17.742852Z'
  snapshot_sha256: 90c24cfd2d74f981ba13487bff936de5a6986d43de1d340de30c622fb051fa2a
  support: supports
- evidence_id: pxa-entry-id2
  kind: authority
  reference: UniProtKB:P34230 https://rest.uniprot.org/uniprotkb/P34230.json
  locator: 'UniProtKB P34230, #/genes/0, #/organism/taxonId and #/uniProtKBCrossReferences/26.'
  summary: The S288C entry for PXA2 gives PAT1 as a synonym, YKL188C as its locus
    and SGD S000001671 as the corresponding gene. The protein number in the import
    protein name follows the PAT designation.
  accessed_at: '2026-12-31T03:14:17.742852Z'
  snapshot_sha256: ef93b9a04a88175742d88f91f84a813b4b2788e48b73bd811b61e966ca05ca51
  support: supports
- evidence_id: pxa-entry-site2
  kind: authority
  reference: UniProtKB:P34230 https://rest.uniprot.org/uniprotkb/P34230.json
  locator: 'UniProtKB P34230, #/comments/0, #/comments/1, #/comments/3 and #/uniProtKBCrossReferences/51
    and 57.'
  summary: The reviewed entry places Pxa2 in the peroxisomal membrane and pairs it
    with Pxa1. It links long-chain fatty acid transporter activity to genetic evidence
    and identifies peroxisomal import as the process. It separately reports a contribution
    to ATP uptake.
  accessed_at: '2026-12-31T03:14:17.742852Z'
  snapshot_sha256: ef93b9a04a88175742d88f91f84a813b4b2788e48b73bd811b61e966ca05ca51
  support: supports
- evidence_id: pxa-entry-partners
  kind: primary_source
  reference: PMID:8876235 https://pubmed.ncbi.nlm.nih.gov/8876235/
  locator: Abstract, designation of YKL741, disruption phenotypes and coimmunoprecipitation.
  summary: The authors called YKL741 PXA2. The two yeast proteins associated with
    peroxisomes and coimmunoprecipitated. Disrupting both genes gave a nonadditive
    phenotype. The authors interpret these data as evidence for one heterodimer.
  accessed_at: '2026-12-31T03:14:17.742852Z'
  snapshot_sha256: 79a917742f2230791d3a3663ccd9d8e5e78dee726eeb1ca1de1c0afc964d5949
  support: supports
- evidence_id: pxa-entry-stability
  kind: primary_source
  reference: PMID:8876235 https://pubmed.ncbi.nlm.nih.gov/8876235/
  locator: Abstract, asymmetric protein stability comparison.
  summary: Pxa1 stability dropped when Pxa2 was absent. Loss of Pxa1 did not produce
    a corresponding drop in Pxa2 stability. The abstract does not distinguish assembly
    from other causes of altered stability.
  accessed_at: '2026-12-31T03:14:17.742852Z'
  snapshot_sha256: 79a917742f2230791d3a3663ccd9d8e5e78dee726eeb1ca1de1c0afc964d5949
  support: supports
- evidence_id: pxa-entry-pull
  kind: primary_source
  reference: PMID:25118695 https://pmc.ncbi.nlm.nih.gov/articles/PMC4132065/
  locator: Results on the CT2 deletion and Figure 4, Pxa1 blot, E2 relative to total.
  summary: In BJ2168, the normalized recovery of the Pxa1 nucleotide-binding domain
    was 0.27 with the full Pxa2 domain and tail and 0.32 with tail segments 1 and
    2. Recovery fell to 0.05 with segment 1 alone and 0.02 without the tail. The vector
    gave 0.05. These ratios measure recovery of fragments.
  accessed_at: '2026-12-31T03:14:17.742852Z'
  snapshot_sha256: c7c0d55d380adf65605aa8f4be7556de521fa9845fb77198942b585d8cb3d010
  support: supports
- evidence_id: pxa-entry-tag
  kind: primary_source
  reference: PMID:25118695 https://pmc.ncbi.nlm.nih.gov/articles/PMC4132065/
  locator: Results describing the pull-down versus Figure 4 legend and blot header.
  summary: The Results call the Pxa1 tag V5. The legend names HA and an anti-HA blot,
    and the panel reads Pxa1-HA. The Pxa2 fragments carry a His tag. The Pxa1 tag
    remains uncertain.
  accessed_at: '2026-12-31T03:14:17.742852Z'
  snapshot_sha256: c7c0d55d380adf65605aa8f4be7556de521fa9845fb77198942b585d8cb3d010
  support: context_only
- evidence_id: pxa-entry-reporter
  kind: primary_source
  reference: PMID:25118695 https://pmc.ncbi.nlm.nih.gov/articles/PMC4132065/
  locator: Figures 6B and C and Methods on the two-hybrid assay.
  summary: In EGY48, Pxa2 fragments bearing Y726L or F731A gave lower β-galactosidase
    signals than the wild-type fragment with either Pxa1 partner. The authors report
    three independent experiments and P below 0.001. This assay tested the nucleotide-binding
    regions without the transmembrane domains.
  accessed_at: '2026-12-31T03:14:17.742852Z'
  snapshot_sha256: c7c0d55d380adf65605aa8f4be7556de521fa9845fb77198942b585d8cb3d010
  support: supports
- evidence_id: pxa-entry-plates
  kind: primary_source
  reference: PMID:25118695 https://pmc.ncbi.nlm.nih.gov/articles/PMC4132065/
  locator: Figure 8A and B and Methods on the oleate plate assay.
  summary: In W303.1A, loss of both Pxa2 and Faa2 impaired growth on oleate more than
    either single deletion. Full-length wild-type Pxa2 expressed from pRS414 restored
    growth in the double mutant. The authors report partial rescue by Y726L or F731A.
    Growth integrates uptake, activation and oxidation.
  accessed_at: '2026-12-31T03:14:17.742852Z'
  snapshot_sha256: c7c0d55d380adf65605aa8f4be7556de521fa9845fb77198942b585d8cb3d010
  support: supports
- evidence_id: pxa-entry-intact
  kind: primary_source
  reference: PMID:33112423 https://doi.org/10.1002/1873-3468.13974
  locator: Figure 1A and B, Results on myristate and Methods on yeast strains.
  summary: With labeled myristate, intact BJ1991 derivatives lacking Faa2 or both
    Pxa proteins retained 21% or 71% of wild-type oxidation, respectively. The triple
    deletion approached the fox1 control. With myristoyl-CoA in detergent-treated
    lysates, only the fox1 deletion remained strongly impaired.
  accessed_at: '2026-12-31T03:14:17.742852Z'
  snapshot_sha256: 8323b1b4d97b9f73f2fb2680e55f95afa71dd2de24dd63aaba5efe7312f72d48
  support: supports
- evidence_id: pxa-entry-atpase
  kind: primary_source
  reference: PMID:33112423 https://doi.org/10.1002/1873-3468.13974
  locator: Figure 2, ATPase assay in Methods and Results.
  summary: Oleoyl-CoA stimulated ATPase activity about 1.5-fold in isolated wild-type
    and faa2 deletion peroxisomes. The pxa1 pxa2 double and faa2 pxa1 pxa2 triple
    deletions retained background ATPase activity without stimulation. ATP turnover
    alone cannot establish uptake of ATP or oleate.
  accessed_at: '2026-12-31T03:14:17.742852Z'
  snapshot_sha256: 8323b1b4d97b9f73f2fb2680e55f95afa71dd2de24dd63aaba5efe7312f72d48
  support: supports
- evidence_id: pxa-entry-carbon
  kind: primary_source
  reference: PMID:33112423 https://doi.org/10.1002/1873-3468.13974
  locator: Figure 3 and Results on isolated peroxisomes.
  summary: Added ATP increased oxidation of [1-¹⁴C]myristoyl-CoA in isolated wild-type
    peroxisomes. The increase was absent from the faa2 single, pxa1 pxa2 double and
    faa2 pxa1 pxa2 triple mutants. This comparison tracks the acyl carbon and includes
    downstream metabolism.
  accessed_at: '2026-12-31T03:14:17.742852Z'
  snapshot_sha256: 8323b1b4d97b9f73f2fb2680e55f95afa71dd2de24dd63aaba5efe7312f72d48
  support: supports
- evidence_id: pxa-entry-tritium
  kind: primary_source
  reference: PMID:33112423 https://doi.org/10.1002/1873-3468.13974
  locator: Figures 4A and S3 and Methods on import into isolated peroxisomes.
  summary: The tracer in myristoyl-[³H]CoA marked CoA. After size exclusion, the peroxisomal
    fraction retained less label in the pxa1 pxa2 double and faa2 pxa1 pxa2 triple
    mutants than in wild type. The faa2 deletion gave intermediate recovery. Panel
    A reports the standard error for five experiments.
  accessed_at: '2026-12-31T03:14:17.742852Z'
  snapshot_sha256: 8323b1b4d97b9f73f2fb2680e55f95afa71dd2de24dd63aaba5efe7312f72d48
  support: supports
- evidence_id: pxa-entry-free
  kind: primary_source
  reference: PMID:33112423 https://doi.org/10.1002/1873-3468.13974
  locator: Figure 4B, Figure S2 and Discussion on CoASH recovery.
  summary: About 90% of the label recovered in wild-type peroxisomes was free CoA.
    Free label fell sharply without the Pxa pair. The combined acyl-CoA and acetyl-CoA
    fraction did not differ significantly across strains. Panel B reports standard
    deviations from two experiments. Fractionation does not locate the cleavage site.
  accessed_at: '2026-12-31T03:14:17.742852Z'
  snapshot_sha256: 8323b1b4d97b9f73f2fb2680e55f95afa71dd2de24dd63aaba5efe7312f72d48
  support: supports
- evidence_id: pxa-entry-oxygen
  kind: primary_source
  reference: PMID:22493507 https://pubmed.ncbi.nlm.nih.gov/22493507/
  locator: Figure 4A–C, p. 20149, and Results on oxygen incorporation, p. 20148.
  summary: Wild type and the fox3 deletion incorporated two oxygen-18 labels into
    the hydroxyacyl carnitine reporter derived from oleate. The octanoate comparison
    lacked this double label. The authors infer hydrolysis and reactivation of the
    C18 substrate in addition to hydration.
  accessed_at: '2026-12-31T03:14:17.742852Z'
  snapshot_sha256: 542a48bfd04b9b3d84912733f5632c86ecffabe2f9ea57b37c861fb5099cb8f7
  support: supports
- evidence_id: pxa-entry-energy
  kind: primary_source
  reference: PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml
  locator: Figures 1B and 2A–C, octanoate oxidation and ATP uptake in membrane vesicles.
  summary: Removing both Pxa proteins in the ant1 deletion lowered octanoate oxidation
    from about 30% to about 10% of wild type. Without internal nucleotides, vesicles
    from the pxa1 pxa2 deletion lacked detectable ATP uptake. With AMP inside, the
    double mutant retained most uptake. The vesicles contained mixed membrane proteins.
  accessed_at: '2026-12-31T03:14:17.742852Z'
  snapshot_sha256: 45469b747705bbaaf824c2015f1d88ad9c83ec6a93afc8e155b805a2911b30dc
  support: context_only
- evidence_id: pxa-entry-go
  kind: authority
  reference: GO:0005324 https://amigo.geneontology.org/amigo/term/GO:0005324
  locator: GO:0005324 and GO:0015910, definitions and namespaces.
  summary: GO distinguishes the molecular function of moving a long-chain fatty acid
    across a membrane from the process of importing it into a peroxisome. Both definitions
    cover 13 to 22 carbons. Neither specifies where a thioester bond breaks or whether
    the proteins transfer an intact ester.
  accessed_at: '2026-12-31T03:14:17.742852Z'
  snapshot_sha256: 598ceaf796bc78da6163b238cfc6ed9726eb4c869af0b13c5fc5d6b980deb621
  support: supports
- evidence_id: pxa-entry-c14
  kind: authority
  reference: CHEBI:57385 https://www.ebi.ac.uk/chebi/CHEBI:57385
  locator: ChEBI 255, CHEBI:57385, CHEBI:30807 and CHEBI:57287, definitions, formulas
    and charges.
  summary: Myristoyl-CoA(4−) contains a saturated C14 acyl chain. Tetradecanoate is
    the corresponding free acid anion. Coenzyme A(4−) represents free CoA. The labels
    distinguish the covalent thioester from the two potential hydrolysis products.
  accessed_at: '2026-12-31T03:14:17.742852Z'
  snapshot_sha256: 598ceaf796bc78da6163b238cfc6ed9726eb4c869af0b13c5fc5d6b980deb621
  support: supports
- evidence_id: pxa-entry-c18
  kind: authority
  reference: CHEBI:57385 https://www.ebi.ac.uk/chebi/CHEBI:57385
  locator: ChEBI 255, CHEBI:57387 and CHEBI:30823, definitions and charges.
  summary: Oleoyl-CoA(4−) carries a monounsaturated C18 chain. Oleate is the corresponding
    long-chain acid anion. These are distinct from the C14 tracer compounds.
  accessed_at: '2026-12-31T03:14:17.742852Z'
  snapshot_sha256: 598ceaf796bc78da6163b238cfc6ed9726eb4c869af0b13c5fc5d6b980deb621
  support: supports
- evidence_id: tes1-c14-go
  kind: authority
  reference: GO:0052816 https://amigo.geneontology.org/amigo/term/GO:0052816
  locator: GO release 2026-07-26, GO:0052816, name, namespace and definition.
  summary: This molecular function hydrolyzes a long-chain fatty acyl-CoA to free
    fatty acid, CoA and a proton. The definition covers chains with 13 to 22 carbons
    in the aliphatic tail.
  accessed_at: '2026-12-31T11:21:58.392938Z'
  snapshot_sha256: baace1bf409a2fdf8497f81e7539853de906d36e870dcf45f6e68c950c1b6c0a
  support: supports
- evidence_id: tes1-c14-sgd
  kind: database
  reference: UniProtKB:P41903 https://rest.uniprot.org/uniprotkb/P41903.json
  locator: Reviewed P41903, genes[0] and uniProtKBCrossReferences[22,47].
  summary: The yeast TES1 entry links PTE1 to SGD:S000003780 and lists GO:0052816
    with an SGD direct assay annotation citing PMID:10092594. The annotation specifies
    a substrate class. The C14 comparisons come from a separate experiment.
  accessed_at: '2026-12-31T11:21:58.392938Z'
  snapshot_sha256: 565e67ba18329848dda258da48883a7e03ccb0f0f7b90dca0d2a080ef2d2608e
  support: supports
- evidence_id: tes1-c14-assay
  kind: primary_source
  reference: PMID:19830908 https://pmc.ncbi.nlm.nih.gov/articles/PMC3005976/
  locator: PMC3005976, P5, P10–P12 and Figure 3 legend.
  summary: The authors tested HPLC-purified acyl-CoAs separately at 30 µM with purified
    yeast MBP-Pte1 made in E. coli. The thioesterase assay followed thiol release
    at 412 nm. The diene isomerase assay followed a different signal at 300 nm.
  accessed_at: '2026-12-31T11:21:58.392938Z'
  snapshot_sha256: 9d28c1e89180fbb25b096340b1928f7f54bf82dc650b10ed32653ed67487e3e1
  support: supports
- evidence_id: tes1-c14-dnames
  kind: primary_source
  reference: PMID:19830908 https://pmc.ncbi.nlm.nih.gov/articles/PMC3005976/
  locator: PMC3005976, P5 and Figure 3 legend, 2,5C14 and 3,5C14.
  summary: The legend specifies 2-trans and 5-cis for the first diene. It calls the
    other substrate 3,5-cis-tetradecadienoyl-CoA without separately specifying the
    configuration at C3. The authors describe separate preparations of the two esters.
  accessed_at: '2026-12-31T11:21:58.392938Z'
  snapshot_sha256: 9d28c1e89180fbb25b096340b1928f7f54bf82dc650b10ed32653ed67487e3e1
  support: supports
- evidence_id: tes1-c14-dplot
  kind: primary_source
  reference: DOI:10.1016/j.bbalip.2009.01.026 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/75c8/3005976/1272d8cc2457/nihms229628f3.jpg
  locator: Figure 3, adjacent 2,5C14 and 3,5C14 bars, specific activity axis in U/mg.
  summary: At the same substrate concentration the 2,5 diene bar is above zero but
    below 0.5 U/mg. The 3,5 diene bar reaches about 4 U/mg. These are estimates from
    the plot. The figure gives no rate of conversion between the two dienes.
  accessed_at: '2026-12-31T11:21:58.392938Z'
  snapshot_sha256: 87ccb24b9a57449797cd30f551b090cffc6fa958871a492a51aff8172de12b2e
  support: supports
- evidence_id: tes1-c14-dchem
  kind: authority
  reference: CHEBI:87701 https://www.ebi.ac.uk/chebi/CHEBI:87701
  locator: ChEBI 255, CHEBI:87701 and CHEBI:71586, labels, formulas and charges.
  summary: The 2E,5Z and 3E,5Z C14 thioesters correspond to CHEBI:87701 and CHEBI:71586
    respectively. Both tetraanions have formula C35H54N7O17P3S. The formula cannot
    distinguish the isomers.
  accessed_at: '2026-12-31T11:21:58.392938Z'
  snapshot_sha256: 700113ac024891fef5b045c450b0506735edb62d9c541eb4e488f2ac4064dbc8
  support: supports
- evidence_id: tes1-c14-mnames
  kind: primary_source
  reference: PMID:19830908 https://pmc.ncbi.nlm.nih.gov/articles/PMC3005976/
  locator: PMC3005976, P5, P15 and Figure 3 legend, C14, 2C14 and 3C14.
  summary: C14 denotes myristoyl-CoA. The authors tested the trans-2 and trans-3 C14
    monoenes separately. They report faster hydrolysis of the 3-enoyl substrate and
    slower hydrolysis of the 2-enoyl substrate relative to the saturated ester.
  accessed_at: '2026-12-31T11:21:58.392938Z'
  snapshot_sha256: 9d28c1e89180fbb25b096340b1928f7f54bf82dc650b10ed32653ed67487e3e1
  support: supports
- evidence_id: tes1-c14-mplot
  kind: primary_source
  reference: DOI:10.1016/j.bbalip.2009.01.026 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/75c8/3005976/1272d8cc2457/nihms229628f3.jpg
  locator: Figure 3, C14, 2C14 and 3C14 bars, specific activity axis in U/mg.
  summary: The saturated C14 bar lies just above 2 U/mg. The trans-2 monoene bar lies
    below 1 U/mg and the trans-3 monoene bar near 4 U/mg. These are visual estimates
    at one concentration.
  accessed_at: '2026-12-31T11:21:58.392938Z'
  snapshot_sha256: 87ccb24b9a57449797cd30f551b090cffc6fa958871a492a51aff8172de12b2e
  support: supports
- evidence_id: tes1-c14-mchem
  kind: authority
  reference: CHEBI:87701 https://www.ebi.ac.uk/chebi/CHEBI:87701
  locator: ChEBI 255, CHEBI:57385, CHEBI:61405 and CHEBI:87710, labels, formulas and
    charges.
  summary: Myristoyl-CoA maps to CHEBI:57385. The trans-2 and trans-3 C14 monoenes
    map to CHEBI:61405 and CHEBI:87710. The two monoene tetraanions have identical
    formulas and different double-bond positions.
  accessed_at: '2026-12-31T11:21:58.392938Z'
  snapshot_sha256: 700113ac024891fef5b045c450b0506735edb62d9c541eb4e488f2ac4064dbc8
  support: supports
- evidence_id: tes1-c14-coa
  kind: authority
  reference: CHEBI:87701 https://www.ebi.ac.uk/chebi/CHEBI:87701
  locator: ChEBI 255, CHEBI:57287, label, definition and charge.
  summary: CHEBI:57287 represents the tetraanion of free coenzyme A. The graph uses
    this charge convention for the released cofactor. The optical assay does not determine
    its protonation state.
  accessed_at: '2026-12-31T11:21:58.392938Z'
  snapshot_sha256: 700113ac024891fef5b045c450b0506735edb62d9c541eb4e488f2ac4064dbc8
  support: supports
- evidence_id: tes1-c14-limit
  kind: primary_source
  reference: PMID:19830908 https://pmc.ncbi.nlm.nih.gov/articles/PMC3005976/
  locator: PMC3005976, P14–P15, Figures 1–3 and Scheme 1, compounds III, VI and X.
  summary: The medium analysis found a candidate methylated diene acid in an impure
    fraction from oleate-grown wild type. It was absent from the PTE1 mutant on oleate
    and from wild type on palmitate. The authors did not trace either individual ester
    from the purified enzyme assay into that fraction.
  accessed_at: '2026-12-31T11:21:58.392938Z'
  snapshot_sha256: 9d28c1e89180fbb25b096340b1928f7f54bf82dc650b10ed32653ed67487e3e1
  support: supports
- evidence_id: tes1-c14-separate
  kind: primary_source
  reference: PMID:19830908 https://pmc.ncbi.nlm.nih.gov/articles/PMC3005976/
  locator: PMC3005976, P12, Table 2, Results 3.3 and Figure 3.
  summary: The 3,5 diene isomerase test used a C8 substrate and retained activity
    in the YOR180C deletion extract. The C14 substrate comparison tested thioester
    cleavage by purified MBP-Pte1. These measurements do not identify the yeast catalyst
    for rearrangement of a C14 diene.
  accessed_at: '2026-12-31T11:21:58.392938Z'
  snapshot_sha256: 9d28c1e89180fbb25b096340b1928f7f54bf82dc650b10ed32653ed67487e3e1
  support: supports
- evidence_id: pex-access-PEX11
  kind: database
  reference: UniProtKB:Q12462 https://www.uniprot.org/uniprotkb/Q12462/entry
  locator: '#/primaryAccession, #/genes/0, #/organism/taxonId and #/comments/2/subcellularLocations/0/location'
  summary: Q12462 identifies Pex11 (also called Pmp27), the PEX11 product at YOL147C
    in S288C. The entry assigns it to the peroxisomal membrane (SL-0203) and cites
    PMID:14517338. The assay strains need separate identification.
  accessed_at: '2026-12-31T19:12:11.295601Z'
  snapshot_sha256: 54b87d9c2719a72698163ce15fb1ccaa4c6d816b857d052f91227709ed78a0ac
  support: supports
- evidence_id: pex-access-PEX25
  kind: database
  reference: UniProtKB:Q02969 https://www.uniprot.org/uniprotkb/Q02969/entry
  locator: '#/primaryAccession, #/genes/0, #/organism/taxonId and #/comments/2/subcellularLocations/0/location'
  summary: Q02969 identifies Pex25, the PEX25 product at YPL112C in S288C. The entry
    assigns it to the peroxisomal membrane (SL-0203) and cites PMID:14517338. The
    assay strains need separate identification.
  accessed_at: '2026-12-31T19:12:11.295601Z'
  snapshot_sha256: 958eb31e1b4d106557b0825ba976ea2410bfcd856fbe449b330f536198d17d0d
  support: supports
- evidence_id: pex-access-membrane
  kind: primary_source
  reference: PMID:14517338 https://pubmed.ncbi.nlm.nih.gov/14517338/
  locator: Indexed abstract, first three sentences on YPL112c, YOR193w and Pex11p.
  summary: The authors place Pex11, Pex25 and Pex27 at the peroxisomal membrane. Each
    single deletion enlarged peroxisomes. These observations establish the compartment
    without specifying the orientation of any pore.
  accessed_at: '2026-12-31T19:12:11.295601Z'
  snapshot_sha256: e467b62d644ee983d2c23cf3cc86129ce3247e41c7e8b44a8dd107704f78d705
  support: supports
- evidence_id: pex-access-oxidation
  kind: primary_source
  reference: PMID:10931862 https://pubmed.ncbi.nlm.nih.gov/10931862/
  locator: Methods on yeast strains and oxidation assays. Figure 3A–B and Results
    on octanoate.
  summary: In the BJ1991 comparison, intact pex11Δ cells gave only a few percent of
    wild-type octanoate oxidation. Lysates retained about wild-type activity. The
    authors summed labeled carbon dioxide and water-soluble products.
  accessed_at: '2026-12-31T19:12:11.295601Z'
  snapshot_sha256: 44064f8caa5233fdac0f1b2dd42c47e4bc00f0edd7b74b4cec14dc6a099e3743
  support: supports
- evidence_id: pex-access-chain
  kind: primary_source
  reference: PMID:10931862 https://pubmed.ncbi.nlm.nih.gov/10931862/
  locator: Figure 5A–B and associated Results on pex11Δ double mutants.
  summary: The pex11 deletion reduced oxidation more severely for C8 than for C18:1.
    In panel B, loss of PAT1 together with PEX11 strongly reduced both signals. Loss
    of FAA2 together with PEX11 left appreciable oleate oxidation despite low octanoate
    oxidation.
  accessed_at: '2026-12-31T19:12:11.295601Z'
  snapshot_sha256: 44064f8caa5233fdac0f1b2dd42c47e4bc00f0edd7b74b4cec14dc6a099e3743
  support: supports
- evidence_id: pex-access-activation
  kind: primary_source
  reference: PMID:10931862 https://pubmed.ncbi.nlm.nih.gov/10931862/
  locator: Figure 6A–B, bars from left to right and figure legend. Results on C8 synthetase
    activity.
  summary: Relative to fox1Δ in each panel, the octanoyl-CoA synthetase signal in
    pex11Δ was about 14% in cells and 95% in lysates. The faa2Δ control gave about
    12% and 4%, respectively. The small intact-cell signal in pex11Δ is close to the
    negative control.
  accessed_at: '2026-12-31T19:12:11.295601Z'
  snapshot_sha256: 44064f8caa5233fdac0f1b2dd42c47e4bc00f0edd7b74b4cec14dc6a099e3743
  support: supports
- evidence_id: pex-access-scale
  kind: primary_source
  reference: PMID:10931862 https://pubmed.ncbi.nlm.nih.gov/10931862/
  locator: Methods on enzyme assays, acyl-CoA synthetase paragraph, compared with
    Figure 6A–B and its legend.
  summary: Methods give wild type as the reference. Figure 6 sets fox1Δ to 100% in
    each panel. The bar estimates use the plotted reference. The two panels cannot
    give an absolute ratio of activity in lysates to activity in cells.
  accessed_at: '2026-12-31T19:12:11.295601Z'
  snapshot_sha256: 44064f8caa5233fdac0f1b2dd42c47e4bc00f0edd7b74b4cec14dc6a099e3743
  support: supports
- evidence_id: pex-access-immunogold
  kind: primary_source
  reference: PMID:10931862 https://pubmed.ncbi.nlm.nih.gov/10931862/
  locator: Results on Faa2p localization and Figure 6C with its legend.
  summary: The authors detected NH-tagged Faa2 at the peroxisomal membrane by immunogold
    microscopy in oleate-grown pex11Δ cells. Loss of Pex11 therefore did not displace
    the tagged enzyme from the membrane.
  accessed_at: '2026-12-31T19:12:11.295601Z'
  snapshot_sha256: 44064f8caa5233fdac0f1b2dd42c47e4bc00f0edd7b74b4cec14dc6a099e3743
  support: supports
- evidence_id: pex-access-truncation
  kind: primary_source
  reference: PMID:10931862 https://pubmed.ncbi.nlm.nih.gov/10931862/
  locator: Results on Faa2p localization, paragraph leading to Figure 7, and labels
    pFAA2cyt in Figure 7A–B.
  summary: The authors expressed a cytosolic form of Faa2 lacking its peroxisomal
    targeting signal in wild type, pex11Δ and the pat1Δ pex11Δ double mutant. The
    horizontal axis identifies the tested fatty acid as C12.
  accessed_at: '2026-12-31T19:12:11.295601Z'
  snapshot_sha256: 44064f8caa5233fdac0f1b2dd42c47e4bc00f0edd7b74b4cec14dc6a099e3743
  support: supports
- evidence_id: pex-access-rescue
  kind: primary_source
  reference: PMID:10931862 https://pubmed.ncbi.nlm.nih.gov/10931862/
  locator: Figure 7A–B, C12 oxidation, intact cells and lysates. Results on the cytosolic
    Faa2 comparison.
  summary: Cytosolic Faa2 raised C12 oxidation in intact pex11Δ cells from about 23%
    to 85% of wild type. Both bars for pat1Δ pex11Δ were near 6%. Lysates of both
    mutants retained substantial activity with or without the construct.
  accessed_at: '2026-12-31T19:12:11.295601Z'
  snapshot_sha256: 44064f8caa5233fdac0f1b2dd42c47e4bc00f0edd7b74b4cec14dc6a099e3743
  support: supports
- evidence_id: pex-access-measure
  kind: primary_source
  reference: PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/
  locator: Methods, yeast strains on page 9 and octanoate and oleate assays on page
    10. Figure 7A–B legend on page 8.
  summary: The study used BJ1991 and BY4742 backgrounds. Oxidation of labeled octanoate
    was scored as labeled carbon dioxide plus acid-soluble products. Figure 7 reports
    means and standard deviations from at least three technical replicates for the
    oxidation assays.
  accessed_at: '2026-12-31T19:12:11.295601Z'
  snapshot_sha256: 3c5963baefc626870bbd19979948cb45eb43f7488b3f7d80db0b892b2db3e017
  support: supports
- evidence_id: pex-access-complement
  kind: primary_source
  reference: PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/
  locator: Figure 3A–B, page 5, Pex11 immunoblot and C8 oxidation.
  summary: The plasmid expressing wild-type Pex11 in pex11Δ restored octanoate oxidation
    close to the wild-type level. The deletion strain without complementation retained
    about 30% in this comparison. The blot shows the corresponding Pex11 signal in
    the complemented strain.
  accessed_at: '2026-12-31T19:12:11.295601Z'
  snapshot_sha256: 3c5963baefc626870bbd19979948cb45eb43f7488b3f7d80db0b892b2db3e017
  support: supports
- evidence_id: pex-access-mutants
  kind: primary_source
  reference: PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/
  locator: Results on octanoate oxidation on page 7 and Figure 7A–B on page 8, strains
    without the added constructs.
  summary: The authors report 32% and 55% residual octanoate oxidation for pex11Δ
    and pex25Δ, respectively. The double deletion retained 18%, close to the 16% in
    mdh3Δ. The two equally low readouts need not reflect the same limitation.
  accessed_at: '2026-12-31T19:12:11.295601Z'
  snapshot_sha256: 3c5963baefc626870bbd19979948cb45eb43f7488b3f7d80db0b892b2db3e017
  support: supports
- evidence_id: pex-access-redox
  kind: primary_source
  reference: PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/
  locator: Figure 7A, page 8, with and without DhPMP47. Results on the malate shuttle
    bypass on page 7.
  summary: Expression of the foreign NAD carrier restored octanoate oxidation close
    to wild type in mdh3Δ. In the pex11Δ pex25Δ double mutant it increased activity
    but left a large deficit. A redox limitation alone may not explain the double
    mutant.
  accessed_at: '2026-12-31T19:12:11.295601Z'
  snapshot_sha256: 3c5963baefc626870bbd19979948cb45eb43f7488b3f7d80db0b892b2db3e017
  support: supports
- evidence_id: pex-access-cytosol
  kind: primary_source
  reference: PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/
  locator: Figure 7B, page 8, FAA2cyt pairs. Results on cytosolically localized Faa2
    on page 7.
  summary: Faa2 lacking its peroxisomal targeting signal raised octanoate oxidation
    in pex11Δ, pex25Δ and the double deletion. Neither wild type nor mdh3Δ showed
    this increase. These are whole-cell oxidation measurements. They do not identify
    which solute traverses either protein.
  accessed_at: '2026-12-31T19:12:11.295601Z'
  snapshot_sha256: 3c5963baefc626870bbd19979948cb45eb43f7488b3f7d80db0b892b2db3e017
  support: supports
- evidence_id: pex-access-cdnfig3
  kind: primary_source
  reference: PMID:10931862 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3a5a/2175187/e22c96e711e8/JCB9912062.f3.jpg
  locator: Figure 3A–B
  summary: The pex11 deletion gives a low octanoate oxidation bar in intact cells
    and a bar near wild type in lysates. The reference here is wild type.
  accessed_at: '2026-12-31T19:12:11.295601Z'
  snapshot_sha256: 0d5a5ed203dce0304643e1ff5e09d2f945bc1186e4d946ae67e1804730dcdb0b
  support: context_only
- evidence_id: pex-access-cdnfig5
  kind: primary_source
  reference: PMID:10931862 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3a5a/2175187/38c29c7782ab/JCB9912062.f5.jpg
  locator: Figure 5A–B
  summary: The C8 and C18:1 series differ between panels. In panel B, removing PAT1
    together with PEX11 impairs oleate oxidation more severely than removing FAA2
    together with PEX11.
  accessed_at: '2026-12-31T19:12:11.295601Z'
  snapshot_sha256: 016d460b3e64c3a1a101cfcbf6c0a0a359647662c03d9a9baaa8b38be91398fc
  support: context_only
- evidence_id: pex-access-cdnfig6ab
  kind: primary_source
  reference: PMID:10931862 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3a5a/2175187/3bd9a7df964c/JCB9912062.f6ab.jpg
  locator: Figure 6A–B
  summary: The four estimates for pex11Δ and faa2Δ use the fox1Δ bar in each panel.
    The enzyme assay methods instead name wild type. The graph shows a low residual
    signal for both mutants in cells and a large difference in lysates.
  accessed_at: '2026-12-31T19:12:11.295601Z'
  snapshot_sha256: 21b9220ae5e7eb00901163711fdcf5e0669a337449726cc93c51705d45f88412
  support: context_only
- evidence_id: pex-access-cdnfig6c
  kind: primary_source
  reference: PMID:10931862 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3a5a/2175187/6993d3ec4ba3/JCB9912062.f6c.jpg
  locator: Figure 6C
  summary: Immunogold particles are visible along the organelle boundary. The Results
    identify the protein as NH-tagged Faa2 in a pex11 deletion strain. The image alone
    does not resolve membrane sidedness.
  accessed_at: '2026-12-31T19:12:11.295601Z'
  snapshot_sha256: 08d936a47a1111795e6fc922c994212de1e6ebab3e891ff7d78ebe49259b8204
  support: context_only
- evidence_id: pex-access-cdnfig7
  kind: primary_source
  reference: PMID:10931862 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3a5a/2175187/3c831fdf13d0/JCB9912062.f7.jpg
  locator: Figure 7A–B
  summary: The plot identifies C12 on both axes. The two double mutant bars in panel
    A sit near 6% whether or not the cells express cytosolic Faa2. Both lysates retain
    more than three quarters of the wild-type signal.
  accessed_at: '2026-12-31T19:12:11.295601Z'
  snapshot_sha256: acb224bb06f0be46271e64f81cc64e299fc231c988a423fbb6deb27d81857e1c
  support: context_only
- evidence_id: pex-access-pex11-epmc
  kind: database
  reference: PMID:10931862 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=PMCID%3APMC2175187&resultType=core&format=json
  locator: Europe PMC MED core, pmid, pmcid, doi and title
  summary: PMID:10931862, PMC2175187 and DOI:10.1083/jcb.150.3.489 identify the same
    yeast study. The index record and the five images supply context for a single
    article.
  accessed_at: '2026-12-31T19:12:11.295601Z'
  snapshot_sha256: 415f31808e5788df41d0b3fabf66b13cab9cecab19da5bd5c7880f6148bb8755
  support: context_only
- evidence_id: eci-pair-history
  kind: primary_source
  reference: PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/PMC13230783.1.xml
  locator: PMC13230783.1, Supplementary Data 17, row 3851, ECI1 and DCI1, columns
    E–H. Workbook SHA-256 60d5afd226dad2cc2bba49b9c508f04e7803b915266089a11c9dc8010402e689
  summary: The historical map attributes this pair to Uetz-screen. The Ito-core, CCSB-YI1
    and YeRI columns are false. These flags record inclusion in each map. They do
    not count how often a pair failed an assay.
  accessed_at: '2027-01-01T00:30:06.858680Z'
  snapshot_sha256: 4a70b54d208ad1c9d290b86f160f0bdec8fd361af6231e2e5588363d30295a7d
  support: supports
- evidence_id: eci-pair-test
  kind: primary_source
  reference: DOI:10.1038/s41467-026-70942-x https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM11_ESM.xlsx
  locator: Supplementary_Data_10, A3981:H3981 and A9312:H9312, fusion identities,
    source and result.
  summary: The Lit-BM-17 and Uetz-screen rows both score the pair negative. Both list
    Eci1 as the activation domain fusion (2035) and Dci1 as the DNA binding domain
    fusion (785). The two labels give neither a reciprocal test nor evidence of independent
    replication.
  accessed_at: '2027-01-01T00:30:06.858680Z'
  snapshot_sha256: 252f4349d479ad3674a7266e9ec6c37f772f539f55f0ef4885f94e6f5d7d975c
  support: supports
- evidence_id: eci-pair-control
  kind: primary_source
  reference: DOI:10.1038/s41467-026-70942-x https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM11_ESM.xlsx
  locator: Supplementary_Data_10, A3084:H3084, I3D-exp-17 entry.
  summary: The Eci1 self-pair scored negative with clone 2035 on both sides. The same
    assay can miss an association seen in a structure.
  accessed_at: '2027-01-01T00:30:06.858680Z'
  snapshot_sha256: 252f4349d479ad3674a7266e9ec6c37f772f539f55f0ef4885f94e6f5d7d975c
  support: supports
- evidence_id: eci-pair-sensitivity
  kind: primary_source
  reference: PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/PMC13230783.1.xml
  locator: Results on experimental assessment of yeast interactions, Fig. 1d and the
    paragraph on the sensitivity of YeRI. Methods on pairwise tests of biophysical
    maps.
  summary: The authors report that Y2H-v4 recovered 22% of the positive reference
    pairs. They distinguish assay sensitivity from the additional sampling losses
    of a screen. A negative result in this assay leaves open whether a pair associates
    in yeast.
  accessed_at: '2027-01-01T00:30:06.858680Z'
  snapshot_sha256: 4a70b54d208ad1c9d290b86f160f0bdec8fd361af6231e2e5588363d30295a7d
  support: supports
- evidence_id: eci-pair-hexamer
  kind: primary_source
  reference: PMID:40376748 https://doi.org/10.1242/jcs.263890
  locator: Figure 4 and Results on Eci1 bound to Pex5. Model building and data availability
    for PDB 9FGZ.
  summary: The cryo-EM reconstruction resolves six Eci1 subunits. This independent
    observation of Eci1 assembly limits the interpretation of the negative self-pair
    test. The reconstruction does not establish a mixed Eci1 and Dci1 complex.
  accessed_at: '2027-01-01T00:30:06.858680Z'
  snapshot_sha256: 9ee92c466e151eac34e3424ed341aa3396c5383d4d880421f2df354f0f7b3575
  support: supports
- evidence_id: eci-pair-import
  kind: primary_source
  reference: PMID:40376748 https://doi.org/10.1242/jcs.263890
  locator: Figure 1C and Discussion on targeting of Eci1 with its terminal signal
    masked.
  summary: Residual targeting in the absence of Dci1 argues against an obligatory
    route through Dci1 for this reporter. A change in total reporter signal accompanies
    the change in overlap. The experiment does not measure transport of a complex.
  accessed_at: '2027-01-01T00:30:06.858680Z'
  snapshot_sha256: 9ee92c466e151eac34e3424ed341aa3396c5383d4d880421f2df354f0f7b3575
  support: supports
- evidence_id: eci-pair-clones
  kind: primary_source
  reference: PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/PMC13230783.1.xml
  locator: PMC13230783.1, Supplementary Data 15, rows 1094 and 2449, columns A–E.
    Workbook SHA-256 785e05c53b1efb7f8912a103f5d6d58ab759fae8db14e933e2b28784cc0799e0
  summary: The FLEXGene entries for YLR284C and YOR180C are DQ333011 and AY558432,
    respectively. Both have flags for screening in each role. These flags do not specify
    the orientation used for this pair.
  accessed_at: '2027-01-01T00:30:06.858680Z'
  snapshot_sha256: 4a70b54d208ad1c9d290b86f160f0bdec8fd361af6231e2e5588363d30295a7d
  support: supports
- evidence_id: eci-pair-eci
  kind: database
  reference: UniProtKB:Q05871 https://rest.uniprot.org/uniprotkb/Q05871.json
  locator: '#/sequence/value and #/genes/0. Compare ENA DQ333011.1, gene 1..843, clone
    FLH114306.01X. Record SHA-256 8bb50c7118d3b61df712fe3ad3ccb5d9f49998aec2dfa3ad3148e3fb87afeece'
  summary: I translated the annotated ECI1 interval of the synthetic entry clone.
    All 280 residues before the stop match the reviewed YLR284C protein. The entry
    has a gene feature without a separate CDS translation. The match concerns the
    insert, leaving fusion expression untested.
  accessed_at: '2027-01-01T00:30:06.858680Z'
  snapshot_sha256: 3157384c346155196d4e22e1c858ff9879a196ae27f91e6b5bf26d4c54a798b2
  support: supports
- evidence_id: eci-pair-dci
  kind: database
  reference: UniProtKB:Q08558 https://rest.uniprot.org/uniprotkb/Q08558.json
  locator: '#/sequence/value and #/genes/0. Compare ENA AY558432.1, CDS 1..816, clone
    FLH111491.01X, AAS56758.1. Record SHA-256 87b5ab41401140069d4f9bb2b242d8c3d8555d71bf87290beb99be5dabaabf2e'
  summary: The 271 residues of the deposited YOR180C translation match the reviewed
    Dci1 sequence. This identifies the entry clone independently of the alias ECI2.
    It does not show how the DNA binding domain fusion folded in the assay.
  accessed_at: '2027-01-01T00:30:06.858680Z'
  snapshot_sha256: 74c9db45c5d7860e86f1a176809eb07b7f0b1e90b682b1fa409f3e1b0ea89dad
  support: supports
- evidence_id: eci-pair-SD11
  kind: primary_source
  reference: PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM12_ESM.xlsx
  locator: Supplementary_Data_11, pair columns C and D
  summary: The worksheet has entries involving the individual proteins but no score
    for YLR284C paired with YOR180C in either mammalian assay. I treated that as missing
    coverage.
  accessed_at: '2027-01-01T00:30:06.858680Z'
  snapshot_sha256: c844b5d22449f0033a8f0a5897373de6c2e4bb0fb1c3e7125bd6e0e5060cfd57
  support: context_only
- evidence_id: eci-pair-SD14
  kind: primary_source
  reference: PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM15_ESM.xlsx
  locator: Supplementary_Data_14, rows 3139 and 10567
  summary: The Eci1 self-pair appears in the structural set. The Eci1 and Dci1 pair
    appears in the earlier two-hybrid union. Membership here does not constitute a
    new positive retest.
  accessed_at: '2027-01-01T00:30:06.858680Z'
  snapshot_sha256: cc6fdb559a0b79d4f99b3ce92da163d9cd2cd7b302687328303fe084960433a2
  support: context_only
- evidence_id: eci-pair-SD15
  kind: primary_source
  reference: PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM16_ESM.xlsx
  locator: Supplementary_Data_15, rows 1094 and 2449
  summary: Both clones have screening flags in both roles. The listed accessions identify
    the entry clones and cannot establish expression in individual wells.
  accessed_at: '2027-01-01T00:30:06.858680Z'
  snapshot_sha256: 785e05c53b1efb7f8912a103f5d6d58ab759fae8db14e933e2b28784cc0799e0
  support: context_only
- evidence_id: eci-pair-SD16
  kind: primary_source
  reference: PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM17_ESM.xlsx
  locator: Supplementary_Data_16, columns A and B
  summary: The manual growth table has no score for this pair in either orientation.
    I used the separate pairwise workbook for the negative call.
  accessed_at: '2027-01-01T00:30:06.858680Z'
  snapshot_sha256: 46d6c775c3203e5bf74c6f882438c3b976a5a1b5100ba60bcf7d43067a1e609c
  support: context_only
- evidence_id: eci-pair-SD17
  kind: primary_source
  reference: PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM18_ESM.xlsx
  locator: Supplementary_Data_17, row 3851
  summary: The Eci1 and Dci1 row marks Uetz-screen alone among the four systematic
    maps. This explains one source label in the retest workbook.
  accessed_at: '2027-01-01T00:30:06.858680Z'
  snapshot_sha256: 60d5afd226dad2cc2bba49b9c508f04e7803b915266089a11c9dc8010402e689
  support: context_only
- evidence_id: eci-pair-DQ333011
  kind: database
  reference: ENA https://www.ebi.ac.uk/ena/browser/api/embl/DQ333011
  locator: DQ333011.1, ECI1 gene feature and sequence
  summary: Translation of the deposited 843-base interval gives the 280 residues of
    Q05871 followed by a stop. The record describes a synthetic clone.
  accessed_at: '2027-01-01T00:30:06.858680Z'
  snapshot_sha256: 8bb50c7118d3b61df712fe3ad3ccb5d9f49998aec2dfa3ad3148e3fb87afeece
  support: context_only
- evidence_id: eci-pair-AY558432
  kind: database
  reference: ENA https://www.ebi.ac.uk/ena/browser/api/embl/AY558432
  locator: AY558432.1, YOR180C CDS and translation AAS56758.1
  summary: The deposited 816-base interval and the stated translation agree with all
    271 residues of Q08558.
  accessed_at: '2027-01-01T00:30:06.858680Z'
  snapshot_sha256: 87b5ab41401140069d4f9bb2b242d8c3d8555d71bf87290beb99be5dabaabf2e
  support: context_only
- evidence_id: eci-matrix-design
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: Figure 1G–J, Appendix Table S1 p. 9, proteomics methods and data availability.
    PXD057245, txt/summary.txt, lines 14–25 and 38–49.
  summary: The matrix and intermembrane space probes each had four wild-type samples
    per background, with four controls lacking APEX. S1_WT denotes W303 and S2_WT
    denotes MR6. The investigators digested captured proteins. A recovered peptide
    need not contain the labeling site.
  accessed_at: '2027-01-01T10:02:46.453805Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: eci-matrix-method
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: Proteomics data processing and analysis. Compare PXD057245, txt/parameters.txt
    and txt/evidence.txt, MS/MS count and PEP.
  summary: The authors applied a 1% false discovery rate and allowed matching between
    runs. For a separate sensitivity check, I required a positive spectrum count and
    a posterior error probability of at most 0.01 in an individual evidence row for
    that peptide and sample. I counted each sequence once per sample.
  accessed_at: '2027-01-01T10:02:46.453805Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: eci-matrix-eciseq
  kind: primary_source
  reference: DOI:10.1016/j.celrep.2017.06.014 https://doi.org/10.1016/j.celrep.2017.06.014
  locator: Table S1, Results - Summary of Study, column H, especially rows 4573 and
    6100. Compare PXD057245, txt/peptides.txt lines 1542 and 1694.
  summary: Among 6,851 protein sequences, the two peptides match only Eci1, at residues
    247–257 and 78–92 respectively. This holds even when treating leucine and isoleucine
    as indistinguishable. Neither sequence occurs in Dci1. The survey lists neither
    protein in its high-confidence mitochondrial set.
  accessed_at: '2027-01-01T10:02:46.453805Z'
  snapshot_sha256: 6ba5e58d420dccfa4369e75ce1c33796197fb236ac579bf43088004443da64e7
  support: supports
- evidence_id: eci-matrix-eci
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: Data availability, PXD057245, txt.zip, txt/evidence.txt, lines 29929–29932,
    29938–29941, 33523 and 33526. Compare peptides.txt lines 1542 and 1694.
  summary: All eight wild-type matrix samples had a counted spectrum for Eci1 residues
    247–257. Six passed the additional probability cutoff. The exceptions were W303
    replicate 1 and MR6 replicate 4. Residues 78–92 gave a spectrum in MR6 intermembrane
    space replicate 3 and a match without a counted spectrum in replicate 2.
  accessed_at: '2027-01-01T10:02:46.453805Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: eci-matrix-ecilfq
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: Data availability, PXD057245, txt.zip, txt/proteinGroups.txt, line 1867,
    Identification type and LFQ intensity. Compare S1_WT and S2_WT with S2_atp6.
  summary: The two Eci1 peptides yielded no identification in any wild-type control
    without a probe. All wild-type LFQ values for Eci1 are zero. Only two mutant intermembrane
    space samples have nonzero values. An identification alone does not measure enrichment.
  accessed_at: '2027-01-01T10:02:46.453805Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: eci-matrix-ev1
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, Normalized signal sum, columns A–D and the eight comparison
    sheets.
  summary: The workbook includes Tes1 and Idp3 at rows 881 and 1098 of the normalized
    signal table. Eci1 and Dci1 have no entry there or in any comparison sheet. Their
    omission gives no estimate of mitochondrial abundance.
  accessed_at: '2027-01-01T10:02:46.453805Z'
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
- evidence_id: eci-matrix-idpseq
  kind: primary_source
  reference: DOI:10.1016/j.celrep.2017.06.014 https://doi.org/10.1016/j.celrep.2017.06.014
  locator: Table S1, Results - Summary of Study, column H, rows 1013, 4458 and 5297.
    Compare PXD057245, txt/peptides.txt lines 14894 and 24387.
  summary: Idp3 residues 250–260 also occur in Idp2. The corresponding Idp1 sequence
    differs only by an isoleucine in place of leucine. In contrast, residues 387–402
    match only Idp3 among 6,851 sequences even with leucine and isoleucine treated
    alike.
  accessed_at: '2027-01-01T10:02:46.453805Z'
  snapshot_sha256: 6ba5e58d420dccfa4369e75ce1c33796197fb236ac579bf43088004443da64e7
  support: supports
- evidence_id: eci-matrix-idp
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: Data availability, PXD057245, txt.zip, txt/peptides.txt, group 1626, Proteins,
    Unique (Proteins) and Identification type. Compare lines 14894 and 24387.
  summary: Seven sequences in the Idp3 group have at least one wild-type matrix MS/MS
    call. Only one distinguishes Idp3 in the reference comparison. Line 14894 lists
    P53982 alone but marks the peptide as nonunique. Line 24387 lists the distinguishing
    sequence.
  accessed_at: '2027-01-01T10:02:46.453805Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: eci-matrix-idpcalls
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: Data availability, PXD057245, txt.zip, txt/evidence.txt, lines 451394–451398,
    451404–451407 and 451410. Compare peptides.txt line 24387.
  summary: The distinguishing Idp3 peptide passed the individual cutoff in all four
    W303 matrix samples, three MR6 matrix samples and MR6 controls 1 and 2 without
    a probe. The remaining matrix sample, MR6 replicate 3, had a match without a counted
    spectrum.
  accessed_at: '2027-01-01T10:02:46.453805Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: eci-matrix-idpquant
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, MR6 IMS - MR6 Su9, rows 10 and 406, and MR6 Matrix - MR6 mock,
    row 258, column E.
  summary: The MR6 log2 differences for intermembrane space minus matrix are −1.891
    for Idp3 and −5.002 for Tes1. For Idp3 the matrix minus control difference is
    +1.567. These values describe protein groups. They do not measure the contribution
    of the single distinguishing Idp3 peptide.
  accessed_at: '2027-01-01T10:02:46.453805Z'
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
- evidence_id: eci-matrix-tesseq
  kind: primary_source
  reference: DOI:10.1016/j.celrep.2017.06.014 https://doi.org/10.1016/j.celrep.2017.06.014
  locator: Table S1, Results - Summary of Study, column H, row 3697 and the remaining
    protein sequences. Compare PXD057245, txt/peptides.txt group 1296.
  summary: Each of the 25 peptide sequences assigned to Tes1 matches only the Tes1
    row among 6,851 protein sequences. Treating isoleucine and leucine as indistinguishable
    gives the same result.
  accessed_at: '2027-01-01T10:02:46.453805Z'
  snapshot_sha256: 6ba5e58d420dccfa4369e75ce1c33796197fb236ac579bf43088004443da64e7
  support: supports
- evidence_id: eci-matrix-tespairs
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: Data availability, PXD057245, txt.zip, txt/evidence.txt, lines 66643, 107396,
    107400, 383790–383791, 383796–383797 and 560147–560148. Compare peptides.txt lines
    3484, 5759, 20719 and 30136.
  summary: Seven wild-type matrix assignments labeled By MS/MS in the peptide table
    have zero counted spectra in the corresponding evidence rows. They span four sequences.
    Each of the seven sample and sequence pairs includes a MULTI-MATCH-MSMS row.
  accessed_at: '2027-01-01T10:02:46.453805Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: eci-matrix-tescounts
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: Data availability, PXD057245, txt.zip, txt/evidence.txt, Peptide IDs linked
    to group 1296 in peptides.txt. Compare MS/MS count and PEP by experiment with
    proteinGroups.txt line 1298.
  summary: Requiring a positive spectrum count gives 10, 11, 10 and 11 distinct Tes1
    sequences in W303 matrix samples and 15, 16, 15 and 19 in MR6. Applying the individual
    probability cutoff as well leaves 9, 9, 7 and 7 in W303 and 13, 13, 10 and 17
    in MR6.
  accessed_at: '2027-01-01T10:02:46.453805Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: eci-matrix-member
  kind: primary_source
  reference: PRIDE:PXD057245 https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/05/PXD057245/txt.zip
  locator: txt/evidence.txt, 569,519 data rows. The snapshot digest covers the archived
    member including its local header. The expanded table has SHA-256 384c00e5924a36328cb77ad4dfd2d72be5f579ea1efe6cb75bd067b7fd2ca68f.
  summary: I linked 1,051 entries to 55 peptide rows from the Eci1, Idp3 and Tes1
    groups by evidence ID, peptide ID, experiment and raw file. The counts refer to
    the deposited search. I did not reinterpret the raw spectra.
  accessed_at: '2027-01-01T10:02:46.453805Z'
  snapshot_sha256: 128af2af91346a64aacc1b8d97f94a4f859069fdfed8cb68440a2dda2a009113
  support: context_only
- evidence_id: fao-balance-19630
  kind: database
  reference: RHEA:19630 https://www.rhea-db.org/rhea/19630
  locator: Rhea 142 RDF, master 19629, direction 19630, substrates 19629_L, products
    19629_R. Check rh:contains1, rh:compound, accessions, formulas and charges.
  summary: The oxidative direction consumes one isocitrate and one NADP and gives
    one each of 2-oxoglutarate, carbon dioxide and NADPH. The listed ionic forms balance
    without a free proton.
  accessed_at: '2027-01-01T17:13:33.999165Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: fao-balance-44921
  kind: database
  reference: RHEA:44921 https://www.rhea-db.org/rhea/44921
  locator: Rhea 142 RDF, master 44920, direction 44921, substrates 44920_L, products
    44920_R. Check rh:contains1, rh:compound, accessions, formulas and charges.
  summary: The C22 reaction reduces the 2E,4Z system to a 3E bond with one NADPH and
    one proton. It retains the five more distant double bonds. The two nicotinamide
    forms cancel when this equation is paired with one turnover of RHEA:19630.
  accessed_at: '2027-01-01T17:13:33.999165Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: fao-balance-45245
  kind: database
  reference: RHEA:45245 https://www.rhea-db.org/rhea/45245
  locator: Rhea 142 RDF, master 45244, direction 45245, substrates 45244_L, products
    45244_R. Check rh:contains1, rh:compound, accessions, formulas and charges.
  summary: The C8 diene changes from 3E,5Z to 2E,4E. Both sides carry one octadienoyl
    thioester. The product is CHEBI:62243 and differs from the monoene in the other
    two C8 equations.
  accessed_at: '2027-01-01T17:13:33.999165Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: fao-balance-46045
  kind: database
  reference: RHEA:46045 https://www.rhea-db.org/rhea/46045
  locator: Rhea 142 RDF, master 46044, direction 46045, substrates 46044_L, products
    46044_R. Check rh:contains1, rh:compound, accessions, formulas and charges.
  summary: One 3Z octenoyl thioester gives one 2E octenoyl thioester. The product
    CHEBI:62242 is shared with the trans substrate reaction.
  accessed_at: '2027-01-01T17:13:33.999165Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: fao-balance-47466
  kind: database
  reference: RHEA:47466 https://www.rhea-db.org/rhea/47466
  locator: Rhea 142 RDF, master 47464, direction 47466, substrates 47464_R, products
    47464_L. Check rh:contains1, rh:compound, accessions, formulas and charges.
  summary: The direction runs from the right side of master 47464 to its left. One
    2E,5Z C14 ester gives one 3E,5Z ester. The product CHEBI:71586 can enter either
    modeled exit.
  accessed_at: '2027-01-01T17:13:33.999165Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: fao-balance-47470
  kind: database
  reference: RHEA:47470 https://www.rhea-db.org/rhea/47470
  locator: Rhea 142 RDF, master 47468, direction 47470, substrates 47468_R, products
    47468_L. Check rh:contains1, rh:compound, accessions, formulas and charges.
  summary: The 3E,5Z C14 thioester rearranges to one 2E,4E C14 thioester. This direction
    uses the same substrate as RHEA:55045 but retains the thioester bond.
  accessed_at: '2027-01-01T17:13:33.999165Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: fao-balance-47473
  kind: database
  reference: RHEA:47473 https://www.rhea-db.org/rhea/47473
  locator: Rhea 142 RDF, master 47472, direction 47473, substrates 47472_L, products
    47472_R. Check rh:contains1, rh:compound, accessions, formulas and charges.
  summary: The C14 reduction consumes one 2E,4E thioester, one NADPH and one proton.
    It gives one 3E monoene thioester and one NADP. Canceling the two cofactor forms
    against RHEA:19630 leaves a net proton input.
  accessed_at: '2027-01-01T17:13:33.999165Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: fao-balance-47477
  kind: database
  reference: RHEA:47477 https://www.rhea-db.org/rhea/47477
  locator: Rhea 142 RDF, master 47476, direction 47477, substrates 47476_L, products
    47476_R. Check rh:contains1, rh:compound, accessions, formulas and charges.
  summary: The 3E to 2E return rearranges one C14 monoene. Both chemical forms carry
    charge −4. Neither a proton nor a second NADPH is needed in this equation.
  accessed_at: '2027-01-01T17:13:33.999165Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: fao-balance-49853
  kind: database
  reference: RHEA:49853 https://www.rhea-db.org/rhea/49853
  locator: Rhea 142 RDF, master 49852, direction 49853, substrates 49852_L, products
    49852_R. Check rh:contains1, rh:compound, accessions, formulas and charges.
  summary: One 3E octenoyl thioester gives one 2E octenoyl thioester. This direction
    and RHEA:46045 have the same product and differ in substrate geometry.
  accessed_at: '2027-01-01T17:13:33.999165Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: fao-balance-55045
  kind: database
  reference: RHEA:55045 https://www.rhea-db.org/rhea/55045
  locator: Rhea 142 RDF, master 55044, direction 55045, substrates 55044_L, products
    55044_R. Check rh:contains1, rh:compound, accessions, formulas and charges.
  summary: One 3E,5Z C14 ester consumes one water and gives a fatty acid anion, free
    CoA and a proton. The NADPH requirement of reduction is absent from this route.
  accessed_at: '2027-01-01T17:13:33.999165Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: perox-atp-identity
  kind: database
  reference: UniProtKB:P18239 https://rest.uniprot.org/uniprotkb/stream?query=taxonomy_id%3A559292+AND+reviewed%3Atrue&format=json&fields=accession%2Cprotein_name%2Cxref_sgd%2Ccc_cofactor%2Corganism_id%2Ccc_caution
  locator: Reviewed S288C proteome 2026_03, results[477], primaryAccession, organism,
    proteinDescription and uniProtKBCrossReferences[0].
  summary: P18239 is ADP/ATP translocase 2 in S. cerevisiae S288C (taxon 559292).
    The entry links the protein to PET9 at SGD S000000126. The reference sequence
    and the BJ1991 assay background have distinct scopes.
  accessed_at: '2027-01-01T19:32:58.380072Z'
  snapshot_sha256: 1378282d22c5518215707964664b55946f468ba74a227a6ea1bbf27db69ddbc4
  support: supports
- evidence_id: perox-atp-mode
  kind: database
  reference: GO:0005471 https://amigo.geneontology.org/amigo/term/GO:0005471
  locator: Gene Ontology release 2026-07-26, GO:0005471, rdfs:label and IAO:0000115.
  summary: The ATP:ADP antiporter exchanges one external ATP for one internal ADP.
    The definition gives the same two nucleotides on opposite sides after transport.
    It does not specify a membrane or a carrier.
  accessed_at: '2027-01-01T19:32:58.380072Z'
  snapshot_sha256: 89eb2810bf06430fbb59cb4df2a1c7745e832307cf7b863aaee51fecfd73ea90
  support: supports
- evidence_id: perox-atp-general
  kind: database
  reference: GO:0000295 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0000295
  locator: QuickGO, results[0], definition and aspect. Compare GO:0005471.
  summary: The broader transporter activity covers movement of adenine nucleotides
    across a membrane. Its definition permits ATP transport without specifying the
    counter-substrate.
  accessed_at: '2027-01-01T19:32:58.380072Z'
  snapshot_sha256: 81ce85bf2fb11cb401bf0edfac6e5a69dc08b79ab5740ff07f921e37a5ece0b6
  support: supports
- evidence_id: perox-atp-background
  kind: primary_source
  reference: PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml
  locator: PMC8807639, Methods, Yeast Strains, s4-1. Compare Figures 1–3.
  summary: BJ1991 was the parent for the ANT1 deletion, the PXA1 and PXA2 double deletion
    and the triple deletion. The two PXA genes were removed together in the ATP uptake
    comparisons.
  accessed_at: '2027-01-01T19:32:58.380072Z'
  snapshot_sha256: 45469b747705bbaaf824c2015f1d88ad9c83ec6a93afc8e155b805a2911b30dc
  support: supports
- evidence_id: perox-atp-membrane
  kind: primary_source
  reference: PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml
  locator: PMC8807639, s4-4, gradient fractions and marker activities. Figure 2 legend,
    substrate and replicates.
  summary: The authors assayed peroxisomal 3-hydroxyacyl-CoA dehydrogenase and mitochondrial
    fumarase across gradients. They took fractions 2–4 and reconstituted membranes.
    Three independent experiments measured labeled ATP uptake with different preloads.
  accessed_at: '2027-01-01T19:32:58.380072Z'
  snapshot_sha256: 45469b747705bbaaf824c2015f1d88ad9c83ec6a93afc8e155b805a2911b30dc
  support: supports
- evidence_id: perox-atp-empty
  kind: primary_source
  reference: PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml
  locator: PMC8807639, s2-2, first uptake comparison and Figure 2A, no internal adenine
    nucleotide.
  summary: Vesicles from wild type and ant1Δ took up small amounts of ATP without
    a preloaded nucleotide. The authors report no uptake under this condition after
    removal of both Pxa proteins, with or without Ant1.
  accessed_at: '2027-01-01T19:32:58.380072Z'
  snapshot_sha256: 45469b747705bbaaf824c2015f1d88ad9c83ec6a93afc8e155b805a2911b30dc
  support: supports
- evidence_id: perox-atp-emptytest
  kind: primary_source
  reference: DOI:10.3389/fcell.2021.788921 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/Table1.XLSX
  locator: Blad1, Figure 2A, D20, E20, F21 and their reciprocal cells. Test key in
    row 6.
  summary: Without a preload the wild-type comparison with ant1Δ gave P = 0.3739.
    Removing the Pxa pair reduced uptake in wild type (P < 0.01) and in ant1Δ (P <
    0.001). The authors used two-tailed unpaired tests.
  accessed_at: '2027-01-01T19:32:58.380072Z'
  snapshot_sha256: 18360becc0bc5e81a98a521434baf0a3543db03db85d923bc1691efd1ff75177
  support: supports
- evidence_id: perox-atp-preloads
  kind: primary_source
  reference: PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml
  locator: PMC8807639, s2-2, Figure 2B and C. See also the opening comparison in s2-4.
  summary: The triple deletion retained about 20% of wild-type ATP uptake with ADP
    inside and almost none with AMP inside. With ADP, ant1Δ retained about 45%. Removing
    the Pxa pair alone left uptake close to wild type with either preload.
  accessed_at: '2027-01-01T19:32:58.380072Z'
  snapshot_sha256: 45469b747705bbaaf824c2015f1d88ad9c83ec6a93afc8e155b805a2911b30dc
  support: supports
- evidence_id: perox-atp-pretests
  kind: primary_source
  reference: DOI:10.3389/fcell.2021.788921 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/Table1.XLSX
  locator: Blad1, Figure 2B and C, E27, F28, E34 and F35. Compare rows 29–30 and 36–37.
  summary: With AMP or ADP inside, removing the Pxa pair alone gave P = 0.1302 and
    0.2746 relative to wild type. Removing the pair in ant1Δ gave P < 0.001 and P
    < 0.0001 relative to ant1Δ, respectively.
  accessed_at: '2027-01-01T19:32:58.380072Z'
  snapshot_sha256: 18360becc0bc5e81a98a521434baf0a3543db03db85d923bc1691efd1ff75177
  support: supports
- evidence_id: perox-atp-pools
  kind: primary_source
  reference: PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml
  locator: PMC8807639, s2-3, relative ATP levels, Figure 3A and B, peroxisomal and
    cytosolic reporters.
  summary: The peroxisomal ATP signal fell further in the triple deletion than in
    ant1Δ. The Pxa double deletion resembled wild type. Cytosolic signals were similar.
    Mutant reporters lacking ATP affinity controlled for background fluorescence.
  accessed_at: '2027-01-01T19:32:58.380072Z'
  snapshot_sha256: 45469b747705bbaaf824c2015f1d88ad9c83ec6a93afc8e155b805a2911b30dc
  support: supports
- evidence_id: perox-atp-pooltests
  kind: primary_source
  reference: DOI:10.3389/fcell.2021.788921 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/Table1.XLSX
  locator: Blad1, Figure 3A and B, D43, F45, D50 and F52. See reciprocal comparisons.
  summary: The peroxisomal ATP comparison between ant1Δ and the triple deletion gave
    P < 0.0001. The corresponding cytosolic comparison gave P = 0.6906. For the Pxa
    double deletion versus wild type the values were 0.2872 and 0.8694.
  accessed_at: '2027-01-01T19:32:58.380072Z'
  snapshot_sha256: 18360becc0bc5e81a98a521434baf0a3543db03db85d923bc1691efd1ff75177
  support: supports
- evidence_id: perox-atp-split
  kind: primary_source
  reference: PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml
  locator: PMC8807639, Results s2-4, Methods s4-7 and Figure 4 legend, reporter and
    colocalization controls.
  summary: The authors report that the C-terminal GFP fragment on Aac2 reconstituted
    punctate fluorescence with the peroxisomal partner in wild-type yeast. The signal
    overlapped RFP-PTS1. Ant1 gave puncta. Aac1, Aac3 and Sco2 gave no detectable
    signal in this assay.
  accessed_at: '2027-01-01T19:32:58.380072Z'
  snapshot_sha256: 45469b747705bbaaf824c2015f1d88ad9c83ec6a93afc8e155b805a2911b30dc
  support: supports
- evidence_id: perox-atp-shift
  kind: primary_source
  reference: PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml
  locator: PMC8807639, Results s2-5 and Figure 5 legend, proportion of cells displaying
    puncta. Methods s4-8, tagged constructs.
  summary: Adding an N-terminal mitochondrial targeting signal to tagged Aac2 reduced
    the fraction of cells with peroxisomal puncta from about 15% to 2–3%. The denominator
    was cells scored, not molecules of Aac2.
  accessed_at: '2027-01-01T19:32:58.380072Z'
  snapshot_sha256: 45469b747705bbaaf824c2015f1d88ad9c83ec6a93afc8e155b805a2911b30dc
  support: supports
- evidence_id: perox-atp-genomic
  kind: primary_source
  reference: PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml
  locator: PMC8807639, Methods s4-8, genomic targeting change. Results s2-5 and Figure
    6A legend.
  summary: The genomic construct combined an N-terminal targeting signal with the
    NOP1 promoter. The authors compared each modified strain with its own parent.
    They could not recover a viable AAC2 deletion in the strain lacking Ant1 and both
    Pxa proteins.
  accessed_at: '2027-01-01T19:32:58.380072Z'
  snapshot_sha256: 45469b747705bbaaf824c2015f1d88ad9c83ec6a93afc8e155b805a2911b30dc
  support: supports
- evidence_id: perox-atp-rates
  kind: primary_source
  reference: PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml
  locator: PMC8807639, Results s2-5, genomic targeting comparison and Figure 6A legend.
  summary: The authors report lower mean oxidation of labeled octanoate after the
    targeting change in wild type, ant1Δ and the triple deletion. The oxidation panel
    used oleate-grown cells and 5–14 independent experiments.
  accessed_at: '2027-01-01T19:32:58.380072Z'
  snapshot_sha256: 45469b747705bbaaf824c2015f1d88ad9c83ec6a93afc8e155b805a2911b30dc
  support: supports
- evidence_id: perox-atp-ratetest
  kind: primary_source
  reference: DOI:10.3389/fcell.2021.788921 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/Table1.XLSX
  locator: Blad1, Figure 6A. Compare D58 with C59, F60 with E61 and H62 with G63.
    See the test key in row 6.
  summary: For octanoate oxidation, the within-background comparisons with the targeting
    construct gave P < 0.01 in wild type, P = 0.1074 in ant1Δ and P < 0.05 in the
    triple deletion. The direction of the means alone overstates the evidence in ant1Δ.
  accessed_at: '2027-01-01T19:32:58.380072Z'
  snapshot_sha256: 18360becc0bc5e81a98a521434baf0a3543db03db85d923bc1691efd1ff75177
  support: supports
- evidence_id: perox-atp-reporter
  kind: primary_source
  reference: PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml
  locator: PMC8807639, last paragraph of s2-5, Figure 6B and C legend. Compare the
    oxidation assay in Figure 6A.
  summary: Peroxisomal ATP decreased significantly with targeted Aac2 in ant1Δ. The
    decrease in wild type did not reach significance. The authors omitted the triple
    deletion from this ATP comparison because the peroxisomal reporter was near its
    detection limit.
  accessed_at: '2027-01-01T19:32:58.380072Z'
  snapshot_sha256: 45469b747705bbaaf824c2015f1d88ad9c83ec6a93afc8e155b805a2911b30dc
  support: supports
- evidence_id: perox-atp-reporttest
  kind: primary_source
  reference: DOI:10.3389/fcell.2021.788921 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/Table1.XLSX
  locator: Blad1, Figure 6B and C, E68, F69, E74 and F75 and their reciprocal cells.
  summary: The targeting change gave P = 0.0887 in wild type and P < 0.05 in ant1Δ
    for the peroxisomal signal. The cytosolic comparisons gave P = 0.6237 and P =
    0.4864, respectively.
  accessed_at: '2027-01-01T19:32:58.380072Z'
  snapshot_sha256: 18360becc0bc5e81a98a521434baf0a3543db03db85d923bc1691efd1ff75177
  support: supports
- evidence_id: perox-atp-substrate
  kind: primary_source
  reference: PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml
  locator: PMC8807639, s2-1, Figure 1A and B, comparison with faa2Δ and fox1Δ.
  summary: The authors place ATP-dependent activation of free octanoate inside peroxisomes.
    Cells lacking Faa2 or the first oxidase lost detectable octanoate oxidation. This
    assay follows fatty acid oxidation rather than transport of ATP itself.
  accessed_at: '2027-01-01T19:32:58.380072Z'
  snapshot_sha256: 45469b747705bbaaf824c2015f1d88ad9c83ec6a93afc8e155b805a2911b30dc
  support: supports
- evidence_id: perox-atp-condition
  kind: primary_source
  reference: PMID:35127709 https://pmc-oa-opendata.s3.amazonaws.com/PMC8807639.1/PMC8807639.1.xml
  locator: PMC8807639, Discussion, Aac2 localization and the residual activity with
    ADP. Compare s2-4 and s2-5.
  summary: The authors propose that some Aac2, a mitochondrial ATP/ADP carrier, reaches
    peroxisomes and accounts for residual exchange. The uptake experiment used a membrane
    fraction. The localization experiment used a split reporter.
  accessed_at: '2027-01-01T19:32:58.380072Z'
  snapshot_sha256: 45469b747705bbaaf824c2015f1d88ad9c83ec6a93afc8e155b805a2911b30dc
  support: supports
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The current graph has 108 participants, 34 reactions, 364 edges, 71 predictions
    and 195 references. I verified all twelve protein mappings and the three links
    in the unchanged Eci1 proton transfer step.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
  evidence_ids:
  - native
  - thiolase-import-fox2-pool
  - thiolase-import-design
  - thiolase-import-loss
  - thiolase-import-native-receptor
  - thiolase-import-w303-single
  - thiolase-import-w303-double
  - thiolase-import-gradient
  - thiolase-import-stress
  - thiolase-import-pellet
  - thiolase-import-raw-pellet
  - thiolase-import-controls
  - thiolase-import-total-pot1
  - thiolase-import-faa3-pool
  - thiolase-import-faa3-marker
  - thiolase-import-classifier
  - thiolase-import-tes1-pool
  - thiolase-import-tes1-marker
  - thiolase-import-pex5-pool
  - thiolase-import-pex5-marker
  - thiolase-import-pex3-pool
  - thiolase-import-pex39-id
  - thiolase-import-pex7-id
  - thiolase-import-pex39-function
  - thiolase-import-strains
  - thiolase-import-silac
  - thiolase-import-pex7-drop
  - thiolase-import-weak-measurements
  - thiolase-import-response
  - thiolase-import-pex7-location
  - thiolase-import-tag-shift
  - thiolase-import-pex7-pool
  - thiolase-import-synonyms
  - thiolase-import-pot1-id
  - thiolase-import-signal
  - thiolase-import-pas7
  - thiolase-import-pex18-id
  - thiolase-import-pex18-location
  - thiolase-import-coreceptor
  - thiolase-import-cytosolic-recovery
  - thiolase-import-pex21-id
  - thiolase-import-annotation
  - thiolase-import-chains
  - thiolase-import-training-markers
  - thiolase-import-pools
  - thiolase-import-profiles
  - thiolase-import-receptor-abstract
  - thiolase-import-w303-blots
  - thiolase-import-distribution-image
  - thiolase-import-distribution-data
  - thiolase-import-w303-coreceptors
  - thiolase-import-gradient-coreceptors
  - thiolase-import-recycling
  - thiolase-import-docking
  - thiolase-import-docking-summary
  - thiolase-import-pre-import-summary
  - thiolase-import-structure-abstract
  - thiolase-import-cargo-differences
  - thiolase-import-redundancy
  - thiolase-import-recognition
  - thiolase-import-coverage
  - thiolase-import-cargo-binding
  - thiolase-import-cargo-selectivity
  - tes1-mito-identity
  - tes1-mito-study
  - tes1-mito-protein
  - tes1-mito-resolution
  - tes1-mito-dual
  - tes1-mito-assay
  - tes1-mito-matrix
  - tes1-mito-figure
  - tes1-mito-scope
  - tes1-mito-groups
  - tes1-mito-dispersion
  - tes1-mito-classification
  - redox-lysate
  - redox-backgrounds
  - redox-oleate-growth
  - redox-c8
  - redox-growth-rescue
  - redox-rescue-plot
  - redox-rescue-text
  - redox-c18
  - redox-readout
  - redox-carrier
  - redox-proxy
  - redox-scheme
  - redox-matrix-method
  - redox-matrix-contrast
  - redox-matrix-search
  - redox-mdh3-identity
  - redox-mdh3-reaction
  - redox-mdh3-chemistry
  - redox-mdh3-activity
  - redox-gpd1-identity
  - redox-gpd1-reaction
  - redox-gpd1-chemistry
  - redox-gpd1-activity
  - redox-mdh3-marker
  - redox-mdh3-variant
  - redox-mdh3-loss
  - redox-gpd1-puncta
  - redox-gpd1-fractions
  - redox-gpd1-blot
  - redox-shuttles
  - redox-strain-series
  - redox-runs
  - redox-peptides
  - redox-lfq
  - redox-methods
  - redox-parameters
  - redox-carrier-design
  - redox-carrier-genotypes
  - redox-carrier-c8
  - redox-carrier-c18-proxy
  - odd-chain-status
  - odd-chain-strain
  - odd-chain-chain
  - odd-chain-marker
  - odd-chain-discord
  - odd-chain-controls
  - odd-chain-yeast
  - odd-chain-multicopy
  - odd-chain-capture
  - odd-chain-reporter
  - odd-chain-model
  - odd-chain-reduction
  - odd-chain-chrom
  - odd-chain-plant
  - odd-chain-select
  - odd-chain-double
  - odd-chain-c17
  - odd-chain-c13
  - odd-chain-c19
  - odd-chain-early
  - odd-chain-late
  - odd-chain-table
  - odd-chain-construct
  - odd-chain-reverse
  - odd-chain-distinction
  - c14-47466
  - c14-47470
  - c14-47473
  - c14-47477
  - c14-55045
  - c14-entry
  - c14-shift
  - c14-diene
  - c14-reduce
  - c14-return
  - c14-coupling
  - c14-dodeca
  - c14-dodecaid
  - c14-stereo
  - c14-stereoid
  - c14-acids
  - c14-precursor
  - c14-product
  - c14-routes
  - c14-enzyme
  - c14-pte
  - c14-deletion
  - c14-reentry
  - c14-release
  - c14-scope-35951481
  - c14-scope-11781327
  - c14-scope-18576672
  - eci-control-oaf
  - eci-control-pip
  - eci-control-eci
  - eci-control-dci
  - eci-control-ueci
  - eci-control-udci
  - eci-control-transcripts
  - eci-control-blot
  - eci-control-probe
  - eci-control-dbl
  - eci-control-competition
  - eci-control-site
  - eci-control-mutation
  - eci-control-identity
  - eci-control-analogue
  - eci-control-direction
  - eci-control-specificity
  - eci-control-assay
  - eci-control-mutants
  - eci-control-range
  - eci-control-assembly
  - eci-control-occupancy
  - eci-control-exception
  - rumenic-earlier
  - rumenic-plate
  - rumenic-reporter-design
  - rumenic-vectors
  - rumenic-controls
  - rumenic-totals
  - rumenic-marker
  - rumenic-mismatch
  - rumenic-sizes
  - rumenic-cis
  - rumenic-hydrate
  - rumenic-blind
  - rumenic-trans
  - rumenic-return
  - rumenic-class
  - rumenic-decenoyl
  - rumenic-kinetic-units
  - trans3-substrates
  - trans3-control
  - trans3-variants
  - trans3-ala
  - trans3-tail
  - trans3-hole
  - trans3-oxy
  - trans3-base
  - trans3-contrast
  - trans3-shuttle
  - trans3-cis
  - trans3-anchor
  - trans3-sulfate
  - c8-assay-46045
  - c8-assay-49853
  - c8-assay-45245
  - c8-assay-orient
  - c8-assay-term-85640
  - c8-assay-term-131962
  - c8-assay-term-62242
  - c8-assay-term-85108
  - c8-assay-term-62243
  - c8-assay-cis-assay
  - c8-assay-cis-prep
  - c8-assay-trans-prep
  - c8-assay-trans-assay
  - c8-assay-controls
  - c8-assay-diene-input
  - c8-assay-diene-table
  - c8-assay-diene-spectrum
  - c8-assay-diene-hplc
  - c8-assay-spectrum
  - c8-assay-hplc
  - c8-assay-c8-med-9506993
  - c8-assay-c8-med-14707139
  - c8-assay-c8-med-11278886
  - c8-assay-c8-med-11781327
  - c8-assay-c8-med-8300563
  - c8-assay-c8-med-7024730
  - ant1-identity
  - ant1-record
  - ant1-activity
  - ant1-membrane
  - ant1-targeting
  - ant1-growth
  - ant1-protein
  - ant1-exchange
  - ant1-specificity
  - ant1-model
  - ant1-intact
  - ant1-acidic
  - ant1-alkaline
  - ant1-oxidation
  - ant1-preload
  - ant1-no-load
  - ant1-amp
  - ant1-adp
  - ant1-sensor
  - ant1-optics
  - ant1-stats-growth
  - ant1-stats-transport
  - ant1-stats-sensor
  - ant1-gem-amp
  - ant1-gem-adp
  - ant1-charge
  - ant1-figure-1
  - ant1-figure-2
  - ant1-figure-3
  - idp3-identity
  - idp3-equation
  - idp3-isozyme
  - idp3-purified
  - idp3-kinetics
  - idp3-reverse
  - idp3-reuse
  - idp3-reporter
  - idp3-targeting
  - idp3-native
  - idp3-target-rescue
  - idp3-dose
  - idp3-growth
  - idp3-viability
  - idp3-dependence
  - idp3-fraction
  - idp3-oxidation
  - idp3-opened
  - idp3-tracer
  - idp3-cleavage
  - idp3-shuttle
  - idp3-gem
  - idp3-balance
  - idp3-carriers
  - idp3-idp-rhea
  - idp3-isomer
  - idp3-c22-rhea
  - idp3-seven
  - idp3-six
  - idp3-context-16894907
  - idp3-context-9175438
  - c8-method-link
  - c8-method-minor
  - c8-method-stock
  - ren-c14-method
  - npy1-redox-identity
  - npy1-redox-specific
  - npy1-redox-metal
  - npy1-redox-location
  - npy1-redox-products
  - npy1-redox-kinetics
  - npy1-redox-gfp
  - npy1-redox-purified
  - npy1-redox-strain
  - npy1-redox-mdh
  - npy1-redox-alone
  - npy1-redox-response
  - npy1-redox-ambiguity
  - npy1-redox-exchange
  - npy1-redox-model
  - npy1-redox-dh-host
  - npy1-redox-dh-rate
  - npy1-redox-dh-infer
  - npy1-redox-equation
  - npy1-redox-role-57945
  - npy1-redox-role-15377
  - npy1-redox-role-90832
  - npy1-redox-role-456215
  - npy1-redox-role-15378
  - npy1-redox-dh-gpd
  - npy1-redox-pxn-fig3
  - npy1-redox-pxn-fig4
  - npy1-redox-pxn-fig5
  - npy1-redox-figure4
  - npy1-redox-strains
  - pxa-entry-id1
  - pxa-entry-site1
  - pxa-entry-id2
  - pxa-entry-site2
  - pxa-entry-partners
  - pxa-entry-stability
  - pxa-entry-pull
  - pxa-entry-tag
  - pxa-entry-reporter
  - pxa-entry-plates
  - pxa-entry-intact
  - pxa-entry-atpase
  - pxa-entry-carbon
  - pxa-entry-tritium
  - pxa-entry-free
  - pxa-entry-oxygen
  - pxa-entry-energy
  - pxa-entry-go
  - pxa-entry-c14
  - pxa-entry-c18
  - tes1-c14-go
  - tes1-c14-sgd
  - tes1-c14-dchem
  - tes1-c14-mchem
  - tes1-c14-coa
  - pex-access-PEX11
  - pex-access-PEX25
  - pex-access-membrane
  - pex-access-pex11-epmc
  - eci-pair-clones
  - eci-pair-eci
  - eci-pair-dci
  - eci-pair-SD15
  - eci-pair-AY558432
  - eci-pair-DQ333011
  - eci-matrix-eciseq
  - eci-matrix-idpseq
  - eci-matrix-tesseq
  - fao-balance-46045
  - fao-balance-49853
  - fao-balance-45245
  - fao-balance-47466
  - fao-balance-47470
  - fao-balance-55045
  - fao-balance-47473
  - fao-balance-47477
  - fao-balance-19630
  - fao-balance-44921
  - perox-atp-identity
  - perox-atp-mode
  - perox-atp-general
  - perox-atp-background
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Purified Ant1 supports ATP entry with ADP inside. In mixed membranes, loss
    of the Pxa pair eliminated uptake without a preload. Residual uptake with ADP
    in the triple deletion suggests another route. The localization and retargeting
    results support Aac2 as a candidate. They do not isolate its activity in the peroxisomal
    membrane.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
  evidence_ids:
  - native
  - thiolase-import-fox2-pool
  - thiolase-import-design
  - thiolase-import-loss
  - thiolase-import-native-receptor
  - thiolase-import-w303-single
  - thiolase-import-w303-double
  - thiolase-import-gradient
  - thiolase-import-stress
  - thiolase-import-pellet
  - thiolase-import-raw-pellet
  - thiolase-import-controls
  - thiolase-import-total-pot1
  - thiolase-import-faa3-pool
  - thiolase-import-faa3-marker
  - thiolase-import-classifier
  - thiolase-import-tes1-pool
  - thiolase-import-tes1-marker
  - thiolase-import-pex5-pool
  - thiolase-import-pex5-marker
  - thiolase-import-pex3-pool
  - thiolase-import-pex39-id
  - thiolase-import-pex7-id
  - thiolase-import-pex39-function
  - thiolase-import-strains
  - thiolase-import-silac
  - thiolase-import-pex7-drop
  - thiolase-import-weak-measurements
  - thiolase-import-response
  - thiolase-import-pex7-location
  - thiolase-import-tag-shift
  - thiolase-import-pex7-pool
  - thiolase-import-synonyms
  - thiolase-import-pot1-id
  - thiolase-import-signal
  - thiolase-import-pas7
  - thiolase-import-pex18-id
  - thiolase-import-pex18-location
  - thiolase-import-coreceptor
  - thiolase-import-cytosolic-recovery
  - thiolase-import-pex21-id
  - thiolase-import-annotation
  - thiolase-import-chains
  - thiolase-import-training-markers
  - thiolase-import-pools
  - thiolase-import-profiles
  - thiolase-import-receptor-abstract
  - thiolase-import-w303-blots
  - thiolase-import-distribution-image
  - thiolase-import-distribution-data
  - thiolase-import-w303-coreceptors
  - thiolase-import-gradient-coreceptors
  - thiolase-import-recycling
  - thiolase-import-docking
  - thiolase-import-docking-summary
  - thiolase-import-pre-import-summary
  - thiolase-import-structure-abstract
  - thiolase-import-cargo-differences
  - thiolase-import-redundancy
  - thiolase-import-recognition
  - thiolase-import-coverage
  - thiolase-import-cargo-binding
  - thiolase-import-cargo-selectivity
  - tes1-mito-identity
  - tes1-mito-study
  - tes1-mito-protein
  - tes1-mito-resolution
  - tes1-mito-dual
  - tes1-mito-assay
  - tes1-mito-matrix
  - tes1-mito-figure
  - tes1-mito-scope
  - tes1-mito-groups
  - tes1-mito-dispersion
  - tes1-mito-classification
  - redox-lysate
  - redox-backgrounds
  - redox-oleate-growth
  - redox-c8
  - redox-growth-rescue
  - redox-rescue-plot
  - redox-rescue-text
  - redox-c18
  - redox-readout
  - redox-carrier
  - redox-proxy
  - redox-scheme
  - redox-matrix-method
  - redox-matrix-contrast
  - redox-matrix-search
  - redox-mdh3-identity
  - redox-mdh3-reaction
  - redox-mdh3-chemistry
  - redox-mdh3-activity
  - redox-gpd1-identity
  - redox-gpd1-reaction
  - redox-gpd1-chemistry
  - redox-gpd1-activity
  - redox-mdh3-marker
  - redox-mdh3-variant
  - redox-mdh3-loss
  - redox-gpd1-puncta
  - redox-gpd1-fractions
  - redox-gpd1-blot
  - redox-shuttles
  - redox-strain-series
  - redox-runs
  - redox-peptides
  - redox-lfq
  - redox-methods
  - redox-parameters
  - redox-carrier-design
  - redox-carrier-genotypes
  - redox-carrier-c8
  - redox-carrier-c18-proxy
  - yeast-rhea-32712
  - fox2-specificity
  - odd-chain-status
  - odd-chain-strain
  - odd-chain-chain
  - odd-chain-marker
  - odd-chain-discord
  - odd-chain-controls
  - odd-chain-yeast
  - odd-chain-multicopy
  - odd-chain-capture
  - odd-chain-reporter
  - odd-chain-model
  - odd-chain-reduction
  - odd-chain-chrom
  - odd-chain-plant
  - odd-chain-select
  - odd-chain-double
  - odd-chain-c17
  - odd-chain-c13
  - odd-chain-c19
  - odd-chain-early
  - odd-chain-late
  - odd-chain-table
  - odd-chain-construct
  - odd-chain-reverse
  - odd-chain-distinction
  - coupled-c20-entry
  - c20-extract-traces
  - c14-47466
  - c14-47470
  - c14-47473
  - c14-47477
  - c14-55045
  - c14-entry
  - c14-shift
  - c14-diene
  - c14-reduce
  - c14-return
  - c14-coupling
  - c14-dodeca
  - c14-dodecaid
  - c14-stereo
  - c14-stereoid
  - c14-acids
  - c14-precursor
  - c14-product
  - c14-routes
  - c14-enzyme
  - c14-pte
  - c14-deletion
  - c14-reentry
  - c14-release
  - c14-scope-35951481
  - c14-scope-11781327
  - c14-scope-18576672
  - eci-control-oaf
  - eci-control-pip
  - eci-control-eci
  - eci-control-dci
  - eci-control-ueci
  - eci-control-udci
  - eci-control-transcripts
  - eci-control-blot
  - eci-control-probe
  - eci-control-dbl
  - eci-control-competition
  - eci-control-site
  - eci-control-mutation
  - eci-control-identity
  - eci-control-analogue
  - eci-control-direction
  - eci-control-specificity
  - eci-control-assay
  - eci-control-mutants
  - eci-control-range
  - eci-control-assembly
  - eci-control-occupancy
  - eci-control-exception
  - rumenic-earlier
  - rumenic-plate
  - rumenic-reporter-design
  - rumenic-vectors
  - rumenic-controls
  - rumenic-totals
  - rumenic-marker
  - rumenic-mismatch
  - rumenic-sizes
  - rumenic-cis
  - rumenic-hydrate
  - rumenic-blind
  - rumenic-trans
  - rumenic-return
  - rumenic-class
  - rumenic-decenoyl
  - rumenic-kinetic-units
  - trans3-substrates
  - trans3-control
  - trans3-variants
  - trans3-ala
  - trans3-tail
  - trans3-hole
  - trans3-oxy
  - trans3-base
  - trans3-contrast
  - trans3-shuttle
  - trans3-cis
  - trans3-anchor
  - trans3-sulfate
  - c8-assay-46045
  - c8-assay-49853
  - c8-assay-45245
  - c8-assay-orient
  - c8-assay-term-85640
  - c8-assay-term-131962
  - c8-assay-term-62242
  - c8-assay-term-85108
  - c8-assay-term-62243
  - c8-assay-cis-assay
  - c8-assay-cis-prep
  - c8-assay-trans-prep
  - c8-assay-trans-assay
  - c8-assay-controls
  - c8-assay-diene-input
  - c8-assay-diene-table
  - c8-assay-diene-spectrum
  - c8-assay-diene-hplc
  - c8-assay-spectrum
  - c8-assay-hplc
  - c8-assay-c8-med-9506993
  - c8-assay-c8-med-14707139
  - c8-assay-c8-med-11278886
  - c8-assay-c8-med-11781327
  - c8-assay-c8-med-8300563
  - c8-assay-c8-med-7024730
  - ant1-identity
  - ant1-record
  - ant1-activity
  - ant1-membrane
  - ant1-targeting
  - ant1-growth
  - ant1-protein
  - ant1-exchange
  - ant1-specificity
  - ant1-model
  - ant1-intact
  - ant1-acidic
  - ant1-alkaline
  - ant1-oxidation
  - ant1-preload
  - ant1-no-load
  - ant1-amp
  - ant1-adp
  - ant1-sensor
  - ant1-optics
  - ant1-stats-growth
  - ant1-stats-transport
  - ant1-stats-sensor
  - ant1-gem-amp
  - ant1-gem-adp
  - ant1-charge
  - ant1-figure-1
  - ant1-figure-2
  - ant1-figure-3
  - idp3-identity
  - idp3-equation
  - idp3-isozyme
  - idp3-purified
  - idp3-kinetics
  - idp3-reverse
  - idp3-reuse
  - idp3-reporter
  - idp3-targeting
  - idp3-native
  - idp3-target-rescue
  - idp3-dose
  - idp3-growth
  - idp3-viability
  - idp3-dependence
  - idp3-fraction
  - idp3-oxidation
  - idp3-opened
  - idp3-tracer
  - idp3-cleavage
  - idp3-shuttle
  - idp3-gem
  - idp3-balance
  - idp3-carriers
  - idp3-idp-rhea
  - idp3-isomer
  - idp3-c22-rhea
  - idp3-seven
  - idp3-six
  - idp3-context-16894907
  - idp3-context-9175438
  - c8-method-link
  - c8-method-minor
  - c8-method-stock
  - ren-c14-method
  - npy1-redox-identity
  - npy1-redox-specific
  - npy1-redox-metal
  - npy1-redox-location
  - npy1-redox-products
  - npy1-redox-kinetics
  - npy1-redox-gfp
  - npy1-redox-purified
  - npy1-redox-strain
  - npy1-redox-mdh
  - npy1-redox-alone
  - npy1-redox-response
  - npy1-redox-ambiguity
  - npy1-redox-exchange
  - npy1-redox-model
  - npy1-redox-dh-host
  - npy1-redox-dh-rate
  - npy1-redox-dh-infer
  - npy1-redox-equation
  - npy1-redox-role-57945
  - npy1-redox-role-15377
  - npy1-redox-role-90832
  - npy1-redox-role-456215
  - npy1-redox-role-15378
  - npy1-redox-dh-gpd
  - npy1-redox-pxn-fig3
  - npy1-redox-pxn-fig4
  - npy1-redox-pxn-fig5
  - npy1-redox-figure4
  - npy1-redox-strains
  - pxa-entry-id1
  - pxa-entry-site1
  - pxa-entry-id2
  - pxa-entry-site2
  - pxa-entry-partners
  - pxa-entry-stability
  - pxa-entry-pull
  - pxa-entry-tag
  - pxa-entry-reporter
  - pxa-entry-plates
  - pxa-entry-intact
  - pxa-entry-atpase
  - pxa-entry-carbon
  - pxa-entry-tritium
  - pxa-entry-free
  - pxa-entry-oxygen
  - pxa-entry-energy
  - pxa-entry-go
  - pxa-entry-c14
  - pxa-entry-c18
  - tes1-c14-go
  - tes1-c14-sgd
  - tes1-c14-dchem
  - tes1-c14-mchem
  - tes1-c14-coa
  - tes1-c14-assay
  - tes1-c14-dnames
  - tes1-c14-dplot
  - tes1-c14-mnames
  - tes1-c14-mplot
  - tes1-c14-limit
  - tes1-c14-separate
  - dci-assay-contrast
  - dci-counterexample
  - dci-comparisons
  - dci-eci-location
  - tes1-protein
  - tes1-substrates
  - pex-access-PEX11
  - pex-access-PEX25
  - pex-access-membrane
  - pex-access-pex11-epmc
  - pex-access-oxidation
  - pex-access-chain
  - pex-access-activation
  - pex-access-scale
  - pex-access-immunogold
  - pex-access-truncation
  - pex-access-rescue
  - pex-access-cdnfig3
  - pex-access-cdnfig5
  - pex-access-cdnfig6ab
  - pex-access-cdnfig6c
  - pex-access-cdnfig7
  - pex-access-measure
  - pex-access-complement
  - pex-access-mutants
  - pex-access-redox
  - pex-access-cytosol
  - eci-pair-clones
  - eci-pair-eci
  - eci-pair-dci
  - eci-pair-SD15
  - eci-pair-AY558432
  - eci-pair-DQ333011
  - eci-pair-test
  - eci-pair-history
  - eci-pair-control
  - eci-pair-sensitivity
  - eci-pair-hexamer
  - eci-pair-SD11
  - eci-pair-SD14
  - eci-pair-SD16
  - eci-pair-SD17
  - fao-import-two-hybrid
  - fao-import-hrl
  - eci-pair-import
  - eci-matrix-eciseq
  - eci-matrix-idpseq
  - eci-matrix-tesseq
  - eci-matrix-design
  - eci-matrix-method
  - eci-matrix-eci
  - eci-matrix-ecilfq
  - eci-matrix-ev1
  - eci-matrix-idp
  - eci-matrix-idpcalls
  - eci-matrix-idpquant
  - eci-matrix-tespairs
  - eci-matrix-tescounts
  - eci-matrix-member
  - eci1-correction
  - fao-balance-46045
  - fao-balance-49853
  - fao-balance-45245
  - fao-balance-47466
  - fao-balance-47470
  - fao-balance-55045
  - fao-balance-47473
  - fao-balance-47477
  - fao-balance-19630
  - fao-balance-44921
  - sps19-diene
  - perox-atp-identity
  - perox-atp-mode
  - perox-atp-general
  - perox-atp-background
  - perox-atp-membrane
  - perox-atp-empty
  - perox-atp-emptytest
  - perox-atp-preloads
  - perox-atp-pretests
  - perox-atp-pools
  - perox-atp-pooltests
  - perox-atp-split
  - perox-atp-shift
  - perox-atp-genomic
  - perox-atp-rates
  - perox-atp-ratetest
  - perox-atp-reporter
  - perox-atp-reporttest
  - perox-atp-substrate
  - perox-atp-condition
  details: The paired entries in Table S1 agree on the key within-background comparisons.
    In ant1Δ, Aac2 retargeting lowered the peroxisomal ATP signal significantly while
    the oxidation comparison gave P = 0.1074. In wild type, oxidation fell significantly
    while the peroxisomal ATP comparison gave P = 0.0887. In the triple deletion,
    oxidation fell but the authors could not evaluate the reporter response near its
    detection limit. The data do not establish a fixed relation between ATP concentration
    and oxidation rate.
  dimensions:
  - name: evidence_tier
    value: Uptake, ATP pool and oxidation
    definition: Radiolabeled ATP entered vesicles prepared with different internal
      nucleotides. ATeam reported relative ATP in intact cells. Labeled octanoate
      measured oxidation. The three measurements can change independently.
    evidence_ids:
    - perox-atp-membrane
    - perox-atp-empty
    - perox-atp-emptytest
    - perox-atp-preloads
    - perox-atp-pretests
    - perox-atp-rates
    - perox-atp-ratetest
    - perox-atp-reporter
    - perox-atp-reporttest
    - perox-atp-substrate
    - perox-atp-condition
    - ant1-protein
    - ant1-exchange
    - ant1-specificity
    - ant1-optics
    - ant1-figure-2
    - ant1-figure-3
  - name: taxon_condition
    value: Reporter versus genomic targeting change
    definition: The deletion comparisons used the BJ1991 background. Split fluorescence
      used a tagged construct. The genomic targeting change also placed AAC2 under
      the NOP1 promoter, leaving a possible effect on abundance.
    evidence_ids:
    - perox-atp-identity
    - perox-atp-mode
    - perox-atp-general
    - perox-atp-background
    - perox-atp-pools
    - perox-atp-pooltests
    - perox-atp-split
    - perox-atp-shift
    - perox-atp-genomic
    - perox-atp-rates
    - perox-atp-ratetest
    - perox-atp-reporter
    - perox-atp-reporttest
    - perox-atp-substrate
    - perox-atp-condition
  - name: source_object
    value: Counter-substrate and membrane compartment
    definition: The one-for-one reaction describes ATP entry and ADP exit. The broader
      transport activity also permits other modes. Fractions selected using peroxisomal
      and mitochondrial markers can still contain other transporters.
    evidence_ids:
    - perox-atp-identity
    - perox-atp-mode
    - perox-atp-general
    - perox-atp-background
    - perox-atp-membrane
    - perox-atp-empty
    - perox-atp-emptytest
    - perox-atp-preloads
    - perox-atp-pretests
    - ant1-protein
    - ant1-exchange
    - ant1-specificity
    - ant1-optics
    - ant1-figure-2
    - ant1-figure-3
  - name: component_role
    value: Ant1, Aac2 and paired Pxa subunits
    definition: The study tested both Pxa subunits together. The ATP experiment with
      purified Ant1 established a separate route. Aac2 targeting changed the fraction
      of cells displaying peroxisomal puncta, which cannot give the amount of protein
      available for exchange.
    evidence_ids:
    - perox-atp-identity
    - perox-atp-mode
    - perox-atp-general
    - perox-atp-background
    - perox-atp-membrane
    - perox-atp-empty
    - perox-atp-emptytest
    - perox-atp-preloads
    - perox-atp-pretests
    - perox-atp-pools
    - perox-atp-pooltests
    - perox-atp-split
    - perox-atp-shift
    - perox-atp-genomic
    - ant1-protein
    - ant1-exchange
    - ant1-specificity
    - ant1-optics
    - ant1-figure-2
    - ant1-figure-3
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: The labeled octanoate assay depends on activation and downstream oxidation
    of a saturated chain. It cannot establish which yeast protein converts a 3,5-diene
    to a 2,4-diene. The earlier evidence for the C20 reporter sequence remains intact.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
  evidence_ids:
  - native
  - thiolase-import-fox2-pool
  - thiolase-import-design
  - thiolase-import-loss
  - thiolase-import-native-receptor
  - thiolase-import-w303-single
  - thiolase-import-w303-double
  - thiolase-import-gradient
  - thiolase-import-stress
  - thiolase-import-pellet
  - thiolase-import-raw-pellet
  - thiolase-import-controls
  - thiolase-import-total-pot1
  - thiolase-import-faa3-pool
  - thiolase-import-faa3-marker
  - thiolase-import-classifier
  - thiolase-import-tes1-pool
  - thiolase-import-tes1-marker
  - thiolase-import-pex5-pool
  - thiolase-import-pex5-marker
  - thiolase-import-pex3-pool
  - thiolase-import-pex39-id
  - thiolase-import-pex7-id
  - thiolase-import-pex39-function
  - thiolase-import-strains
  - thiolase-import-silac
  - thiolase-import-pex7-drop
  - thiolase-import-weak-measurements
  - thiolase-import-response
  - thiolase-import-pex7-location
  - thiolase-import-tag-shift
  - thiolase-import-pex7-pool
  - thiolase-import-synonyms
  - thiolase-import-pot1-id
  - thiolase-import-signal
  - thiolase-import-pas7
  - thiolase-import-pex18-id
  - thiolase-import-pex18-location
  - thiolase-import-coreceptor
  - thiolase-import-cytosolic-recovery
  - thiolase-import-pex21-id
  - thiolase-import-annotation
  - thiolase-import-chains
  - thiolase-import-training-markers
  - thiolase-import-pools
  - thiolase-import-profiles
  - thiolase-import-receptor-abstract
  - thiolase-import-w303-blots
  - thiolase-import-distribution-image
  - thiolase-import-distribution-data
  - thiolase-import-w303-coreceptors
  - thiolase-import-gradient-coreceptors
  - thiolase-import-recycling
  - thiolase-import-docking
  - thiolase-import-docking-summary
  - thiolase-import-pre-import-summary
  - thiolase-import-structure-abstract
  - thiolase-import-cargo-differences
  - thiolase-import-redundancy
  - thiolase-import-recognition
  - thiolase-import-coverage
  - thiolase-import-cargo-binding
  - thiolase-import-cargo-selectivity
  - tes1-mito-identity
  - tes1-mito-study
  - tes1-mito-protein
  - tes1-mito-resolution
  - tes1-mito-dual
  - tes1-mito-assay
  - tes1-mito-matrix
  - tes1-mito-figure
  - tes1-mito-scope
  - tes1-mito-groups
  - tes1-mito-dispersion
  - tes1-mito-classification
  - predecessor
  - redox-c8
  - redox-c18
  - redox-readout
  - redox-proxy
  - redox-matrix-contrast
  - redox-matrix-search
  - redox-carrier-c8
  - redox-carrier-c18-proxy
  - fao-import-c20
  - fao-import-c8
  - fao-import-specificity
  - odd-chain-strain
  - odd-chain-chain
  - odd-chain-marker
  - odd-chain-discord
  - odd-chain-controls
  - odd-chain-yeast
  - odd-chain-capture
  - odd-chain-reporter
  - odd-chain-model
  - odd-chain-reduction
  - odd-chain-chrom
  - odd-chain-plant
  - odd-chain-select
  - odd-chain-double
  - odd-chain-c17
  - odd-chain-c19
  - odd-chain-early
  - odd-chain-late
  - odd-chain-table
  - odd-chain-construct
  - odd-chain-reverse
  - odd-chain-distinction
  - c14-47466
  - c14-47470
  - c14-47473
  - c14-47477
  - c14-55045
  - c14-entry
  - c14-shift
  - c14-diene
  - c14-reduce
  - c14-return
  - c14-coupling
  - c14-dodeca
  - c14-dodecaid
  - c14-stereo
  - c14-stereoid
  - c14-acids
  - c14-precursor
  - c14-product
  - c14-routes
  - c14-enzyme
  - c14-pte
  - c14-deletion
  - c14-reentry
  - c14-release
  - c14-scope-35951481
  - c14-scope-11781327
  - c14-scope-18576672
  - eci-control-oaf
  - eci-control-pip
  - eci-control-eci
  - eci-control-dci
  - eci-control-ueci
  - eci-control-udci
  - eci-control-transcripts
  - eci-control-blot
  - eci-control-probe
  - eci-control-dbl
  - eci-control-competition
  - eci-control-site
  - eci-control-mutation
  - eci-control-identity
  - eci-control-analogue
  - eci-control-direction
  - eci-control-specificity
  - eci-control-assay
  - eci-control-mutants
  - eci-control-range
  - eci-control-assembly
  - eci-control-occupancy
  - eci-control-exception
  - rumenic-reporter-design
  - rumenic-vectors
  - rumenic-marker
  - rumenic-mismatch
  - rumenic-sizes
  - rumenic-cis
  - rumenic-blind
  - rumenic-trans
  - rumenic-return
  - rumenic-decenoyl
  - rumenic-kinetic-units
  - trans3-substrates
  - trans3-control
  - trans3-variants
  - trans3-ala
  - trans3-tail
  - trans3-base
  - trans3-cis
  - trans3-anchor
  - trans3-sulfate
  - c8-assay-45245
  - c8-assay-term-85108
  - c8-assay-term-62243
  - c8-assay-trans-prep
  - c8-assay-trans-assay
  - c8-assay-controls
  - c8-assay-diene-input
  - c8-assay-diene-table
  - c8-assay-diene-spectrum
  - c8-assay-diene-hplc
  - c8-assay-spectrum
  - c8-assay-hplc
  - c8-assay-c8-med-11278886
  - ant1-oxidation
  - ant1-stats-growth
  - ant1-figure-1
  - ant1-model
  - ant1-amp
  - ant1-adp
  - ant1-charge
  - idp3-tracer
  - idp3-cleavage
  - idp3-c22-rhea
  - idp3-balance
  - idp3-shuttle
  - idp3-reuse
  - idp3-dose
  - c8-method-link
  - c8-method-minor
  - c8-method-stock
  - ren-c14-method
  - npy1-redox-identity
  - npy1-redox-specific
  - npy1-redox-metal
  - npy1-redox-location
  - npy1-redox-products
  - npy1-redox-kinetics
  - npy1-redox-gfp
  - npy1-redox-purified
  - npy1-redox-strain
  - npy1-redox-mdh
  - npy1-redox-alone
  - npy1-redox-response
  - npy1-redox-ambiguity
  - npy1-redox-exchange
  - npy1-redox-model
  - npy1-redox-dh-host
  - npy1-redox-dh-rate
  - npy1-redox-dh-infer
  - npy1-redox-equation
  - npy1-redox-role-57945
  - npy1-redox-role-15377
  - npy1-redox-role-90832
  - npy1-redox-role-456215
  - npy1-redox-role-15378
  - npy1-redox-dh-gpd
  - npy1-redox-pxn-fig3
  - npy1-redox-pxn-fig4
  - npy1-redox-pxn-fig5
  - npy1-redox-figure4
  - npy1-redox-strains
  - pxa-entry-intact
  - pxa-entry-carbon
  - pxa-entry-energy
  - pxa-entry-plates
  - pxa-entry-oxygen
  - pxa-entry-tritium
  - pxa-entry-free
  - dci-assay-contrast
  - dci-counterexample
  - dci-comparisons
  - dci-eci-location
  - tes1-protein
  - tes1-substrates
  - tes1-c14-limit
  - tes1-c14-separate
  - tes1-c14-assay
  - tes1-c14-dplot
  - tes1-c14-dnames
  - coupled-c20-entry
  - c20-extract-traces
  - pex-access-activation
  - pex-access-rescue
  - pex-access-cytosol
  - pex-access-measure
  - fao-import-two-hybrid
  - fao-import-hrl
  - eci-pair-import
  - eci-pair-test
  - eci-pair-sensitivity
  - eci-pair-hexamer
  - eci-matrix-eci
  - eci-matrix-ecilfq
  - eci-matrix-ev1
  - fao-balance-46045
  - fao-balance-49853
  - fao-balance-45245
  - fao-balance-47466
  - fao-balance-47470
  - fao-balance-55045
  - fao-balance-47473
  - fao-balance-47477
  - sps19-diene
  - idp3-growth
  - idp3-oxidation
  - perox-atp-rates
  - perox-atp-substrate
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: All 364 pathway links and three detailed Eci1 links resolve. The export
    preserves 2,827 direct evidence entries and 252 endpoint entries. The 20,735 edges
    for other pathways are unchanged.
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
  - odd-chain-construct
  - odd-chain-reverse
  - odd-chain-distinction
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261220T103054Z-yeast-fatty-acid-import-and-diene-specificity
    finding_id: dci1-branch-continuity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T084606Z-yeast-thiolase-import-and-receptor-abundance
    finding_id: dci1-branch-continuity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T104039Z-yeast-fox2-redox
    finding_id: dci1-branch-continuity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T215906Z-yeast-dci1-odd-chain-oxidation
    finding_id: dci1-branch-continuity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T091502Z-yeast-c14-oxidation
    finding_id: dci1-branch-continuity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T125726Z-yeast-eci1-substrates
    finding_id: dci1-branch-continuity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T171402Z-yeast-rumenic-eci1
    finding_id: dci1-branch-continuity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T174552Z-yeast-eci1-c10
    finding_id: dci1-branch-continuity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T190239Z-yeast-eci1-c8
    finding_id: dci1-branch-continuity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T200155Z-yeast-ant1-transport
    finding_id: dci1-branch-continuity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T203700Z-yeast-idp3-nadph
    finding_id: dci1-branch-continuity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T230318Z-yeast-c8-diene-identity
    finding_id: dci1-branch-continuity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T020510Z-yeast-npy1-redox
    finding_id: dci1-branch-continuity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T031418Z-yeast-pxa-oleate
    finding_id: dci1-branch-continuity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T112158Z-yeast-tes1-c14-dienes
    finding_id: dci1-branch-continuity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T191211Z-yeast-pex11-octanoate
    finding_id: dci1-branch-continuity
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T003007Z-yeast-dci1-eci1-targeting
    finding_id: dci1-branch-continuity
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T100247Z-yeast-eci1-matrix
    finding_id: dci1-branch-continuity
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T171334Z-yeast-diene-balance
    finding_id: dci1-branch-continuity
  disposition_reason: The C20 assay still distinguishes the positional change from
    the conversion by the rat reporter. The new transport evidence changes neither
    the order nor the substrate of these reactions.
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
  - mechanistic_edges[id=tes1-matrix-pool]
  - mechanistic_edges[id=tes1-hydrolysis-location]
  - mechanistic_edges[id=mdh3-supports-oxidation]
  - mechanistic_edges[id=gpd1-conditional-oxidation]
  - mechanistic_edges[id=dci1-c19-oxidation-branch]
  - mechanistic_edges[id=eci1-odd-chain-oxidation]
  - mechanistic_edges[id=sps19-unsaturated-oxidation]
  - mechanistic_edges[id=eci1-c11-positional-shift]
  - mechanistic_edges[id=dci1-c20-positional-shift]
  - reactions[id=RHEA:47466]
  - reactions[id=RHEA:47470]
  - reactions[id=RHEA:47473]
  - reactions[id=RHEA:47477]
  - reactions[id=RHEA:55045]
  - participants[id=CHEBI:87701]
  - participants[id=CHEBI:71586]
  - participants[id=CHEBI:87712]
  - participants[id=CHEBI:87710]
  - participants[id=CHEBI:61405]
  - participants[id=CHEBI:71590]
  - mechanistic_edges[id=edge-043]
  - mechanistic_edges[id=eci1-trans-product-to-fox2]
  - mechanistic_edges[id=c14-shift-has-input-87701]
  - mechanistic_edges[id=c14-shift-has-output-71586]
  - mechanistic_edges[id=c14-diene-has-input-71586]
  - mechanistic_edges[id=c14-diene-has-output-87712]
  - mechanistic_edges[id=c14-reduction-has-input-87712]
  - mechanistic_edges[id=c14-reduction-has-input-57783]
  - mechanistic_edges[id=c14-reduction-has-input-15378]
  - mechanistic_edges[id=c14-reduction-has-output-87710]
  - mechanistic_edges[id=c14-reduction-has-output-58349]
  - mechanistic_edges[id=c14-return-has-input-87710]
  - mechanistic_edges[id=c14-return-has-output-61405]
  - mechanistic_edges[id=c14-hydrolysis-has-input-71586]
  - mechanistic_edges[id=c14-hydrolysis-has-input-15377]
  - mechanistic_edges[id=c14-hydrolysis-has-output-71590]
  - mechanistic_edges[id=c14-hydrolysis-has-output-57287]
  - mechanistic_edges[id=c14-hydrolysis-has-output-15378]
  - mechanistic_edges[id=c14-pox1-to-shift]
  - mechanistic_edges[id=c14-eci1-upstream-shift]
  - mechanistic_edges[id=c14-shift-to-diene]
  - mechanistic_edges[id=c14-diene-in-oxidation]
  - mechanistic_edges[id=c14-shift-to-tes1]
  - mechanistic_edges[id=c14-tes1-hydrolysis]
  - mechanistic_edges[id=c14-hydrolysis-to-thiolysis]
  - mechanistic_edges[id=c14-diene-to-reduction]
  - mechanistic_edges[id=c14-diene-to-fox2]
  - mechanistic_edges[id=c14-sps19-reduction]
  - mechanistic_edges[id=c14-reduction-to-return]
  - mechanistic_edges[id=c14-eci1-return]
  - mechanistic_edges[id=c14-return-to-fox2]
  - references[id=RHEA:47466]
  - references[id=RHEA:47470]
  - references[id=RHEA:47473]
  - references[id=RHEA:47477]
  - references[id=RHEA:55045]
  - references[id=DOI:10.5281/zenodo.14210050]
  - references[id=PMID:12697341]
  - references[id=CHEBI:71586]
  - references[id=CHEBI:28002]
  - references[id=CHEBI:88072]
  - references[id=CHEBI:61405]
  - participants[id=Entrez:850990]
  - participants[id=Entrez:854352]
  - participants[id=UniProtKB:P39720]
  - participants[id=UniProtKB:P52960]
  - mechanistic_edges[id=edge-035]
  - mechanistic_edges[id=eci1-enables-trans-3-isomerization]
  - mechanistic_edges[id=c20-delta2-delta3-to-specific-diene]
  - mechanistic_edges[id=eci1-gene-product]
  - mechanistic_edges[id=dci1-gene-product]
  - mechanistic_edges[id=oaf1-eci1-transcription]
  - mechanistic_edges[id=oaf1-dci1-transcription]
  - mechanistic_edges[id=pip2-eci1-transcription]
  - mechanistic_edges[id=pip2-dci1-transcription]
  - references[id=Entrez:850990]
  - references[id=Entrez:854352]
  - references[id=UniProtKB:P39720]
  - references[id=UniProtKB:P52960]
  - references[id=PMID:11399063]
  - references[id=PMID:26527136]
  - references[id=PMID:9774671]
  - references[id=DOI:10.2210/pdb4zdb/pdb]
  - mechanistic_edges[id=edge-023]
  - references[id=PMID:16040271]
  - references[id=PMID:11566445]
  - references[id=DOI:10.1107/S139900471501559X]
  - references[id=DOI:10.2210/pdb4zde/pdb]
  - reactions[id=RHEA:45245]
  - mechanistic_edges[id=c8-diene-in-oxidation]
  - mechanistic_edges[id=c8-eci1-trans]
  - mechanistic_edges[id=c8-diene-has-input-85108]
  - mechanistic_edges[id=c8-diene-has-output-62243]
  - references[id=PMID:9506993]
  - mechanistic_edges[id=tes1-long-chain-activity]
  - mechanistic_edges[id=tes1-c14-2e5z-input]
  - mechanistic_edges[id=tes1-c14-3e5z-input]
  - mechanistic_edges[id=tes1-c14-myristoyl-input]
  - mechanistic_edges[id=tes1-c14-2e-input]
  - mechanistic_edges[id=tes1-c14-3e-input]
  - mechanistic_edges[id=tes1-long-chain-coa-release]
  - participants[id=GO:0052816]
  - references[id=GO:0052816]
  - references[id=CHEBI:87701]
  - references[id=DOI:10.1016/j.bbalip.2009.01.026]
  - mechanistic_edges[id=location-8ab225a58881]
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
  - thiolase-import-distribution-data
  - thiolase-import-total-pot1
  - thiolase-import-pex7-drop
  - tes1-mito-dual
  - tes1-mito-matrix
  - redox-c8
  - redox-c18
  - redox-readout
  - redox-proxy
  - redox-matrix-contrast
  - redox-matrix-search
  - redox-carrier-c8
  - redox-carrier-c18-proxy
  - odd-chain-strain
  - odd-chain-chain
  - odd-chain-marker
  - odd-chain-discord
  - odd-chain-controls
  - odd-chain-yeast
  - odd-chain-capture
  - odd-chain-reporter
  - odd-chain-model
  - odd-chain-reduction
  - odd-chain-chrom
  - odd-chain-plant
  - odd-chain-select
  - odd-chain-double
  - odd-chain-c17
  - odd-chain-c19
  - odd-chain-early
  - odd-chain-late
  - odd-chain-table
  - odd-chain-construct
  - odd-chain-reverse
  - odd-chain-distinction
  - c14-47466
  - c14-47470
  - c14-47473
  - c14-47477
  - c14-55045
  - c14-entry
  - c14-shift
  - c14-diene
  - c14-reduce
  - c14-return
  - c14-coupling
  - c14-dodeca
  - c14-dodecaid
  - c14-stereo
  - c14-stereoid
  - c14-acids
  - c14-precursor
  - c14-product
  - c14-routes
  - c14-enzyme
  - c14-pte
  - c14-deletion
  - c14-reentry
  - c14-release
  - c14-scope-35951481
  - c14-scope-11781327
  - c14-scope-18576672
  - eci-control-oaf
  - eci-control-pip
  - eci-control-eci
  - eci-control-dci
  - eci-control-ueci
  - eci-control-udci
  - eci-control-transcripts
  - eci-control-blot
  - eci-control-probe
  - eci-control-dbl
  - eci-control-competition
  - eci-control-site
  - eci-control-mutation
  - eci-control-identity
  - eci-control-analogue
  - eci-control-direction
  - eci-control-specificity
  - eci-control-assay
  - eci-control-mutants
  - eci-control-range
  - eci-control-assembly
  - eci-control-occupancy
  - eci-control-exception
  - rumenic-earlier
  - rumenic-reporter-design
  - rumenic-vectors
  - rumenic-totals
  - rumenic-marker
  - rumenic-mismatch
  - rumenic-sizes
  - rumenic-cis
  - rumenic-blind
  - trans3-substrates
  - trans3-control
  - trans3-variants
  - trans3-ala
  - trans3-tail
  - trans3-base
  - trans3-cis
  - c8-assay-45245
  - c8-assay-term-85108
  - c8-assay-term-62243
  - c8-assay-trans-prep
  - c8-assay-trans-assay
  - c8-assay-controls
  - c8-assay-diene-input
  - c8-assay-diene-table
  - c8-assay-diene-spectrum
  - c8-assay-diene-hplc
  - c8-assay-spectrum
  - c8-assay-hplc
  - c8-assay-c8-med-11278886
  - ant1-oxidation
  - ant1-stats-growth
  - ant1-figure-1
  - idp3-tracer
  - idp3-cleavage
  - idp3-c22-rhea
  - c8-method-link
  - c8-method-minor
  - c8-method-stock
  - ren-c14-method
  - pxa-entry-intact
  - pxa-entry-carbon
  - pxa-entry-energy
  - pxa-entry-plates
  - pxa-entry-oxygen
  - pxa-entry-tritium
  - pxa-entry-free
  - tes1-c14-go
  - tes1-c14-sgd
  - tes1-c14-dchem
  - tes1-c14-mchem
  - tes1-c14-coa
  - tes1-c14-assay
  - tes1-c14-dnames
  - tes1-c14-dplot
  - tes1-c14-mnames
  - tes1-c14-mplot
  - tes1-c14-limit
  - tes1-c14-separate
  - tes1-protein
  - coupled-c20-entry
  - pex-access-oxidation
  - pex-access-activation
  - pex-access-measure
  - pex-access-cytosol
  - eci-pair-clones
  - eci-pair-eci
  - eci-pair-dci
  - eci-pair-SD15
  - eci-pair-AY558432
  - eci-pair-DQ333011
  - eci-pair-test
  - eci-pair-history
  - eci-pair-control
  - eci-pair-sensitivity
  - eci-pair-hexamer
  - eci-pair-SD11
  - eci-pair-SD14
  - eci-pair-SD16
  - eci-pair-SD17
  - eci-pair-import
  - eci-matrix-design
  - eci-matrix-method
  - eci-matrix-eci
  - eci-matrix-eciseq
  - eci-matrix-ecilfq
  - eci-matrix-ev1
  - eci-matrix-member
  - fao-balance-46045
  - fao-balance-49853
  - fao-balance-45245
  - fao-balance-47466
  - fao-balance-47470
  - fao-balance-55045
  - fao-balance-47473
  - fao-balance-47477
  - perox-atp-substrate
  - perox-atp-rates
  - perox-atp-ratetest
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261220T103054Z-yeast-fatty-acid-import-and-diene-specificity
    finding_id: dci1-catalyst-assignment
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T084606Z-yeast-thiolase-import-and-receptor-abundance
    finding_id: dci1-catalyst-assignment
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T104039Z-yeast-fox2-redox
    finding_id: dci1-catalyst-assignment
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T215906Z-yeast-dci1-odd-chain-oxidation
    finding_id: dci1-catalyst-assignment
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T091502Z-yeast-c14-oxidation
    finding_id: dci1-catalyst-assignment
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T125726Z-yeast-eci1-substrates
    finding_id: dci1-catalyst-assignment
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T171402Z-yeast-rumenic-eci1
    finding_id: dci1-catalyst-assignment
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T174552Z-yeast-eci1-c10
    finding_id: dci1-catalyst-assignment
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T190239Z-yeast-eci1-c8
    finding_id: dci1-catalyst-assignment
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T200155Z-yeast-ant1-transport
    finding_id: dci1-catalyst-assignment
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T203700Z-yeast-idp3-nadph
    finding_id: dci1-catalyst-assignment
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T230318Z-yeast-c8-diene-identity
    finding_id: dci1-catalyst-assignment
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T020510Z-yeast-npy1-redox
    finding_id: dci1-catalyst-assignment
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T031418Z-yeast-pxa-oleate
    finding_id: dci1-catalyst-assignment
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T112158Z-yeast-tes1-c14-dienes
    finding_id: dci1-catalyst-assignment
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T191211Z-yeast-pex11-octanoate
    finding_id: dci1-catalyst-assignment
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T003007Z-yeast-dci1-eci1-targeting
    finding_id: dci1-catalyst-assignment
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T100247Z-yeast-eci1-matrix
    finding_id: dci1-catalyst-assignment
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T171334Z-yeast-diene-balance
    finding_id: dci1-catalyst-assignment
  disposition_reason: The new experiments measured ATP uptake and oxidation of saturated
    octanoate. Both processes can affect substrate supply, but neither tests the immediate
    conversion of a 3,5-diene to a 2,4-diene. The deletion extract retained diene
    conversion. The identity of the native catalyst remains open.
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
  and Karpichev comparisons in the earlier review use their indexed abstracts. The
  latter do not support a complete comparison of reporter designs or strain backgrounds.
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
- The three technical repeats in each Eci1 reporter comparison in PMID 40376748 represent
  one experiment. The two conditions in the absolute proteome study differ from the
  acetate deletion series. Neither the total copy numbers nor the relative abundance
  ratios measure import rates or physical stoichiometry.
- The PAS10 comparison is stated in the paper. The displayed Faa2 protection assay
  tests a terminal extension instead. The older reports of Eci1 receptor dependence
  remain at abstract scope.
- The W303 and UTL-7A comparisons differ in strain, culture conditions and fractionation.
  They agree on loss of thiolase import in the absence of both co-receptors. The individual
  contributions in unperturbed cells remain unknown.
- One Pex21 annotation reverses the end of the cargo signal. The coordinates identify
  the N terminus of Pot1 and the C-terminal segment of Pex21. The peptide, deleted
  receptor and co-receptor fragment do not establish intact protein import or native
  subunit counts.
- The Pex39 comparisons distinguish whole-cell ratios, band distributions and tagged
  cargo images. Pex18 lacks a summary test in Supplementary Table 3. A decrease in
  Pex7 does not demonstrate that abundance alone explains the Pot1 phenotype.
- The soluble and sedimented fractions can mix during cell disruption. Pex5, Tes1
  and Faa3 served as compartment markers. Pex7 has no complete organelle map in that
  survey.
- The earlier fractionation study grouped matrix and inner membrane proteins. Its
  separate import assay localized radiolabeled Tes1 in isolated wild-type mitochondria
  of uncertain strain origin. The new cellular labeling provides separate evidence
  for a matrix pool. None of these observations locates diene hydrolysis.
- The Tes1 pure-to-crude summary labels the dispersion SEM. The reported value matches
  the sample standard deviation of the four replicate log2 ratios. No significance
  test or fraction of total cellular protein is inferred.
- The evidence for PMID 1447211, PMID 7628449 and PMID 8196651 in this revision comes
  from indexed abstracts. The reference identifiers map to S288C. The genetic backgrounds
  in the experiments differ. Numerical estimates read from plots are approximate.
- The 2017 Results and Figure 2E disagree about the fluorescent tag on the oxidation
  rescue construct. The record retains the mCh label for that panel. The GFP growth
  and localization experiments have separate evidence. Octanoate turnover after growth
  on oleate measures a different substrate from the 2026 oleate assay.
- Technical replicates do not measure variation across independent cultures. The ratio
  of C16 carnitine derivatives and the amount of hydroxy-C18:1 carnitine are indirect
  readouts. Rescue with a foreign carrier cannot establish native cofactor transport,
  direct transfer between enzymes or the fraction of flux through either shuttle.
- The reporter workbook, article and deposited search data describe the same measurements.
  The MaxQuant versions differ between the article and archive. The raw spectra were
  not reprocessed and the transformation of LFQ intensities to workbook values was
  not reconstructed. Missing intensities do not establish protein absence.
- Chapter III of the dissertation is a submitted manuscript. Its Methods and Figure
  2 legend give BJ1991 and its Results give BJ1999. The H11:1 percentages in the text
  exceed the plotted values. Both comparisons indicate the same direction. The discrepancy
  precludes a single quantitative estimate.
- The journal article credits earlier work by the dissertation group. The two accounts
  cannot be assumed to be independent replications. The article shows a rescue with
  plant AtDCI1. The dissertation describes a separate yeast DCI1 rescue without a
  figure.
- A small residual saturated peak in the double mutant differs from the reported loss
  of detectable signal in the single mutant. Poor incorporation of the 4E hydroxy
  product limits comparison of the branches. Polymer amount and composition cannot
  establish native metabolic flux.
- The reported C20 positional shift in the eci1 deletion has no displayed trace. The
  figure starting with the 3,5 substrate uses another strain and addresses the next
  step. Negative results for shorter substrates and tagged proteins have limited scope.
- Yeast-GEM has no hydrolysis exit for the modeled 3E,5Z C14 diene and no direct hydration
  exit for its 2E,4E product. Equal steady-state flux in the modeled sequence cannot
  quantify these alternatives in cells.
- The C12 product name conflicts with CHEBI:28002. In the C14 hydration branch, s_2913
  is named as R but points to a 3S structure. The downstream monoene hydration product
  s_0054 is named as S. These assignments cannot support the yeast 3R product.
- The C14 precursor s_2901 has a name and formula with no direct ChEBI link. The model
  changes the ionization state of the thioester at r_2300. Its four protons do not
  occur in the equation written with both acyl-CoA species at charge −4.
- The thioesterase assay measured released CoA. The medium fraction contained impurities.
  The data support a C14 hydrolysis route without resolving the exact geometry of
  the physiological acid or the preceding positional shift.
- Yeast Dci1 has no assigned rearrangement edge. The review and the two model versions
  share evidence. The Rhea citations for the positional shifts and hydrolysis describe
  work in other organisms.
- Both Northern panels compare wild type and a double deletion. Similar controls across
  the two papers do not establish separate biological replicates. The DCI1 probe sequence
  served as a competitor. The ECI1 sequence carried the label.
- The report for the two open reading frames states that the induction data are not
  shown. Neither the promoter motif nor a shift in crude extract proves in vivo promoter
  occupancy or a change in enzyme concentration.
- The Oulu text was inspected as selected PDF passages. Its C20 method and the C6
  substrate named in the 1998 results disagree. No independent C20 exclusion follows.
  The comparison with Y148A is described as unpublished.
- The structural papers were assessed from their abstracts and the relevant 4ZDB deposit.
  The bound analogue, the Glu158 substitution and the ScECI2 name do not establish
  Dci1 activity. The 4ZDB construct differs from the yeast reference.
- The 2001 result was available as an indexed abstract. The 2005 paper discusses the
  earlier clearing assay and reports its own plate comparison in Figure 3. The mechanism
  underlying the difference between colony clearing and polymer production remains
  uncertain.
- Figure 5 shows H12:1 near 9 mol% for eci1Δ sps19Δ while section 3.2 gives 5.0 mol%.
  Both indicate detection. The interpretation uses no exact percentage for this mutant.
- The eci1Δ dci1Δ strain received a different reporter vector from the single mutants.
  The residual polymer could contain carbon from endogenous lipids. Total polymer
  abundance and monomer mole fractions answer different questions.
- A double bond at position 4 makes a hydroxy intermediate a poor substrate for the
  reporter. The polymer can underrepresent the direct hydration branch. H12:1 alone
  cannot assign the position or geometry of the double bond.
- The second proposed Eci1 reaction depends on survival of a 5E bond until chain cleavage.
  No experiment here directly traced transfer of a 3E C10 product from Pot1 to Eci1.
  The C10 assay comes from the BRENDA extraction. The accessible article abstract
  describes the structural study. I could not verify the original kinetic table or
  the exact sequence of the assay preparation. The displayed units in BRENDA require
  clarification.
- The wild type label in BRENDA does not resolve the sequence of the C10 assay preparation.
  The deposited F268A and helix-10 deletion proteins both carry Ile25. In the deletion
  construct the sequence includes Phe268 even though coordinates stop at 267.
- In 4ZDC the acyl chain is modeled at partial occupancy in two of three sites. Chain
  B lacks the atoms needed for the comparison. The remote acetoacetyl group in 4ZDB
  illustrates a different pose. The structures cannot reveal a proton trajectory.
- M-CSA entry 499 depicts a cis C12 monoene and a proposed enolate. Neither the intermediate
  nor the identity of the proton delivered to C4 was directly established for the
  trans-3 substrate series.
- The isomerase and Fox2 assays used separate preparations. Matching the C10 product
  and substrate leaves the in vivo flux, transfer between enzymes and the contribution
  of Pot1 unresolved.
- Rhea 142 links 46045 to 45902, whose equation runs in the opposite direction. The
  explicit 46045 sides, ChEBI identities and the cis-3 assay agree on the forward
  shift. Do not infer its direction from that parent link.
- The two activity values refer to separately prepared MBP fusions. One report uses
  the mass of Ylr284C and the other gives units per mg of protein. The measurements
  do not rank cis and trans substrates.
- The substrate name in the C8 diene assay does not supply an explicit configuration
  at C3. The reported zero for the Yor180c fusion has a detection limit. The deletion
  comparison cannot exclude a contribution from Dci1 on other chain lengths.
- The C8 reduction equation 84584 is preliminary in Rhea 142. The link to the approved
  generic Sps19 reaction remains conditional. Neither transfer to Fox2 nor the relative
  use of hydration and reduction was measured here.
- The isolated His6-tagged carrier and mixed membranes represent different preparations.
  The residual uptake without a counter-substrate in the deletion series cannot exclude
  unidirectional transport by purified Ant1.
- The GFP and yellow fluorescent reporters gave opposite signs for the pH gradient.
  The two Yeast-GEM reactions each export one proton. Using the encoded species charges
  gives a net peroxisomal change of −2 with ADP and −3 with AMP, inconsistent with
  electrically neutral hetero-exchange. The graph does not assign a proton coefficient
  or direction.
- Three papers were checked through their indexed abstracts for the intact-cell and
  lysate comparison, proton coupling and opposing pH measurements. Construct details
  outside the abstracts remain unverified here.
- The ATP reporter axes and emission settings give 527/475 nm, whereas the subtraction
  text gives 572/475 nm. The supplementary worksheet records two-tailed comparisons.
  It does not supply the underlying ratios or raw rates.
- The two membrane preloads are alternative conditions. The reported 30% residual
  ATP uptake with AMP inside and 30% residual cellular octanoate oxidation have different
  denominators. The similarity does not establish a transfer yield.
- Alkaline hydrolysis preceded chromatography. The mobility of the C22:7 acid cannot
  identify the original CoA ester, prove all double bond geometries or establish which
  protein reduced it.
- The reference sequence belongs to S288C. The BJ1991 deletion series, NH-tagged reporter,
  purified histidine-tagged enzyme, targeting constructs and multicopy rescue have
  different genetic and expression contexts. The mixed organelle pellet alone cannot
  localize the protein to the matrix.
- The later complementation paper reuses the yeast kinetic values from the purified
  enzyme study. These tables count as one series of measurements. The reverse assay
  does not establish the net direction in living cells.
- Yeast-GEM uses generic isocitrate in r_0661. Its peroxisomal NADPH balance constrains
  model flux through two reductase reactions. The model supplies no direct measurement
  of C22 reduction, a dedicated carrier or a transfer from Idp3 to Sps19.
- The independent isozyme assignment and the comparison of viability and growth were
  checked against the indexed abstracts of PMID:9452501 and PMID:9920883. Experimental
  detail beyond those abstracts remains unverified.
- The explicit 3-trans-5-cis name in the C8 synthesis refers to a minor product during
  preparation of the 2,5 diene. The separate preparation and the yeast experiment
  use a shorter name. The inference concerns nomenclature. Neither chromatographic
  comparison establishes the stereochemical purity of the yeast assay stock.
- The two method comparisons used the text of the original articles available through
  the web index. The new checksums identify selected passages. The earlier abstract
  records remain separate.
- I used the indexed abstracts for the two early enzyme papers. The Npy1 localization
  experiment used a fluorescent fusion. The reviewed protein entry cites that study,
  so the annotation adds no independent localization experiment.
- The 2016 PXN figure reports technical triplicates. Its legend assigns lanes 3 and
  7 the same genotype and construct. I did not infer equal carrier expression or complete
  loss of rescue. I treated bar heights as estimates.
- The two studies introduced carriers from Arabidopsis and Debaryomyces into Saccharomyces.
  They leave the native NAD⁺ import route and the counter-substrate in living yeast
  unresolved. The liposome assay follows labeled AMP in the reciprocal direction.
- The genetic comparisons cannot assign the hydrolyzed NADH specifically to Fox2.
  The support for in vivo turnover in the peroxisome is indirect. The proposed magnesium
  stoichiometry in UniProt comes from similarity.
- The Shani and Valle assertions use the indexed abstract. Coimmunoprecipitation and
  asymmetric stability support association. They do not establish transport by either
  protein alone.
- The Pxa1 fragment tag is V5 in the Results and HA in Figure 4. The yeast two-hybrid
  and pull-down assays tested fragments, whereas the W303.1A comparison used full-length
  Pxa2. Defects in growth do not measure substrate translocation.
- The C14 CoA tracer showed free label in an organellar fraction. Figure 4A reports
  five experiments with standard errors and Figure 4B two with standard deviations.
  Neither panel localizes the cleavage event or assigns intrinsic thioesterase activity.
- The C18 oxygen pattern supports hydrolysis and reactivation. The C14 and C18 inputs
  describe alternative experiments. The proposed free acids are intermediates inferred
  from the data. The identity of the ligase supplying Pox1 and direct transfer between
  the proteins remain unresolved.
- I read approximate activities from Figure 3. A small positive bar does not establish
  a statistically significant difference from background. The plot at one concentration
  cannot determine kinetic constants or cellular flux.
- The 3,5 substrate name leaves C3 geometry unspecified. Neither thiol release nor
  the candidate methyl ester in the medium distinguishes a 3E assignment from other
  possibilities.
- The trans-2 and trans-3 monoenes were supplied separately. The comparisons do not
  measure competition with Eci1 or identify the hydrolase responsible for peroxisomal
  import.
- The native enzyme question spans different chain lengths, preparations and strain
  backgrounds. An assay of one fusion protein cannot exclude all activities of untagged
  Dci1.
- The methods and Figure 6 legend disagree on the synthetase reference. I used only
  within-panel estimates relative to fox1Δ. I cannot infer an absolute activity change
  across the two preparations.
- The C12 comparison tests dependence on Pat1. The separate C8 experiment lacks that
  same double-mutant control. It cannot assign the route taken by each activated molecule.
- The 2026 figure gives technical replicates. The two studies differ in strain and
  assay context. The residual activities should remain separate.
- Cytosolic Faa2 changes the site of activation. The oxidation assays leave direct
  channel permeability, Pex11 effects on cofactor availability and contributions from
  peroxisome morphology unresolved.
- The older two-hybrid report and the early HRL targeting study were available as
  indexed abstracts. Matching the fusion geometry between studies was not possible.
- The two negative source rows use the same pair and orientation. Their source labels
  do not establish separate experiments. The missing reciprocal and mammalian values
  carry no negative weight.
- The clone intervals agree with the reviewed proteins. They cannot establish the
  identity, expression or folding of the products in the tested wells.
- The Eci1 self-pair illustrates a detection limit. Resolving six Eci1 subunits in
  another preparation cannot establish Dci1 binding or transport in cells.
- The peptide comparison covers 6,851 sequences in the 2017 workbook. It cannot exclude
  every strain variant or prove that each experimental protein has the full reference
  sequence.
- The 0.01 posterior error cutoff is an additional sample-level check. It differs
  from a false discovery rate across a search. The raw spectra were not rescored.
- The earlier redox-matrix-search counts describe the peptide table. Seven Tes1 sample
  assignments have no counted spectrum in the corresponding evidence rows. The import
  result remains independent.
- The Idp3 contrasts describe a protein group with shared peptides. One distinguishing
  sequence occurs in controls as well. Eci1 lacks a quantitative comparison. Neither
  observation measures mitochondrial fatty acid oxidation.
- The equations count generic acyl groups symbolically. The chain-specific balances
  cover the stated structures only.
- The C14 hydrolysis and reduction sums are alternatives. They do not measure competition
  with direct hydration of the 2E,4E intermediate or hydrolysis before the first shift.
- NADPH cancellation assumes a shared pool. It establishes neither a physical complex
  nor an obligatory source of reducing equivalents.
- I used the retained article XML, the figure legends and the statistical workbook
  for the targeting comparisons. The shared client did not return separate images
  for Figures 4–6. I did not estimate bar heights. CBORG was unavailable.
- The ATP experiment measured uptake into reconstituted membranes. It cannot exclude
  mitochondrial carryover, measure simultaneous ADP release or establish ATP transport
  by an isolated Pxa subunit.
- The genomic targeting construct changed the promoter context. The split reporter
  counts cells scoring positive. A mitochondrial effect on octanoate oxidation remains
  possible.
- Table S1 gives four stars in I60 and I61 and three in the reciprocal E64 and F64
  cells for comparisons with faa2Δ. I did not assign an exact threshold to those contrasts.
  The within-background comparisons used here agree in both directions.
- The orientation shown for ATP:ADP exchange is the direction supplying the peroxisome.
  Faa2 releases AMP. An ADP supply and access to a common ATP pool are separate conditions
  for coupling the reactions.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20270101T171334Z-yeast-diene-balance
  relationship: The preceding review tested the balances of the acyl reactions. This
    review follows the supply of ATP for fatty acid activation and distinguishes the
    octanoate readout from the earlier diene measurements.
notes:
- This was a self-review. The graph counts the ATP:ADP exchange as one mode of adenine
  nucleotide transport. The Aac2 assignment, direct ATP transport through the Pxa
  pair and the link from exchange to Faa2 remain predictions. Both earlier findings
  and their actions retain their status.
```
