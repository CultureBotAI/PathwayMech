# Gpd1 targeting and activity during yeast lysine synthesis

- Review: 20261231T075543Z-yeast-lys1-gpd1
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-31T07:55:31.337512Z
- Finished UTC: 2026-12-31T07:55:43.048145Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Pex21 helps Gpd1 reach peroxisomes. In a separate assay, phosphorylation by Ypk1 at Ser24 roughly halved the activity of purified Gpd1. The localization study changed two residues at once. These results leave open whether Ypk1 controls Gpd1 import or how much NAD Gpd1 regenerates for Lys1 in yeast.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: The complete Saccharomyces cerevisiae lysine record with its Aro8 mechanism and all 20 mappings. Check where Gpd1 acts, which protein forms the assays compare and what the lysine growth and metabolite measurements establish.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base c9641e8316cfbeb0fcba803d6f2c33bec6ae985d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | data/pathways/l-lysine-biosynthesis-iv.yaml | maintained | L-lysine biosynthesis IV |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Rendered all 330 records. |
| just sssom-export | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | All source mappings agree with the earlier export. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/m5-lys1-gpd1-1230/kgx | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | The independently exported 20,774 edges and 6,820 nodes match the page downloads. |
| just lint | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Ruff checks passed. |
| just validate-strict | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | The closed schema validated 330 records. |
| just check-identifiers | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | All identifier and label policies passed for 330 records. |
| just validate-history | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | History checks passed for all record events. |
| just check-pages | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | All 330 records agree with the generated pages. |
| just validate | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Project validation passed for all 330 records. |
| just test | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | 8527 passed, 3 skipped, 22 warnings. |
| git diff --check | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | The curation commit passed whitespace checks. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2.

The record contains 89 participants, 25 reactions, 339 pathway edges including 80 predictions, 212 references and 20 mappings. The detailed Aro8 mechanism retains 11 edges and 52 evidence entries.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2.

The PEX21 deletion shifted Gpd1 toward soluble fractions even though other peroxisomal markers remained. The S24A/S27A reporter retained weak puncta. In the enzyme assay, Ypk1 lowered the activity of wild-type Gpd1, while S24A alone prevented inhibition. The assays tested different protein variants and different outcomes.

The ratio of saccharopine to lysine in extracts rose about 81-fold in the double deletion compared with wild type (51.4 divided by 0.633, both in units of 10⁻³). One turnover of Lys1 in the biosynthetic direction produces NADH and a proton. One turnover of Gpd1 can consume both and regenerate NAD. If the enzymes use the same pool, their combined reaction consumes saccharopinate, water and dihydroxyacetone phosphate and yields lysinium, 2-oxoglutarate and sn-glycerol 3-phosphate. This balance leaves the rates and compartments undetermined. Both proposed cofactor transfers and both assignments of catalysis to peroxisomes remain predictions.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2.

Gpd1 targeting and activity both matter for growth without lysine in the double deletion. The whole-cell metabolite ratio gives indirect evidence about redox balance. Neither that ratio nor the carrier growth panel identifies the NAD pool used by Lys1. The earlier gaps in precursor transport and the sites of catalysis remain open.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2.

All 339 pathway links and the 11 Aro8 links point to their evidence. The exported pathway edges retain 3,291 direct evidence entries and 392 entries on endpoint qualifiers. The 20,435 edges outside this pathway and all source mappings are unchanged.

## Findings

### compartment-transport-gaps: Yeast transaminase assays distinguish the two directions while metabolite transfers remain unresolved

major / open / confirmed; issue key: lysine-yeast-20261213-compartment-transport.

The source of homocitrate for mitochondrial aconitase remains unresolved. Neither the physiological direction and partner of 2-oxoadipate exchange nor the site of forward transamination has been established. It also remains unclear where Lys9 produces saccharopine and how saccharopine and NAD reach Lys1.

Disposition: The targeting and kinase data establish separate controls on Gpd1. They do not trace NAD to Lys1. The carrier plasmids clarify which constructs existed but leave the glucose rescue strain uncertain. Delivery of homocitrate and saccharopine, the exchange partner and direction for 2-oxoadipate and the site of forward transamination also remain unresolved.

## Recommended Actions And Acceptance Checks

### resolve-compartment-transfers

Look for direct yeast measurements of homocitrate delivery, 2-oxoadipate exchange and the compartment of forward transamination. For the terminal step, determine whether evidence follows saccharopine into peroxisomes or links a particular dehydrogenase to the NAD used by Lys1. Preserve the ambiguity in the DhPMP47 strain assignment unless the authors document the actual genotype.

- Preserve tag, promoter, strain, assay direction and inferred annotation scope.
- Support each new transfer with an inspected primary or traceable structured assertion; shared chemical identity alone is insufficient.
- Save supported changes through native history, run required gates, inspect generated projections and persist a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/l-lysine-biosynthesis-iv.yaml; Complete maintained record, participants, reactions, evidence, endpoint qualifiers, predictions and source mappings. | supports | The record contains 89 participants, 25 reactions, 339 pathway edges including 80 predictions, 212 references and 20 mappings. The detailed Aro8 mechanism retains 11 edges and 52 evidence entries. |
| predecessor | reviews/structured/20261231T000923Z-yeast-lys1-dinucleotide/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The previous review distinguished NADP use in vitro from cofactor supply to Lys1 in vivo. It left the sites of catalysis and transport of pathway intermediates unresolved. |
| projection | pages/records/gomodel_YeastPathways_LYSINE-AMINOAD-PWY-2.html; Rendered lysine record, Aro8 mechanism, history, graph exports, browser, map, index and source mappings. | supports | All 339 pathway links and the 11 Aro8 links point to their evidence. The exported pathway edges retain 3,291 direct evidence entries and 392 entries on endpoint qualifiers. The 20,435 edges outside this pathway and all source mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-lys1-gpd1-1230-application.json; Native changes, source digests, graph counts and history. | supports | The curation adds two proteins, two regulatory edges and five references. Five existing edges gain evidence. The changes preserve the reaction identities and all prior predictions. The two newly linked proteins already have authority entries. |
| odc-reconstitution | PMID:11013234 https://doi.org/10.1074/jbc.M004332200; Methods pp. 1916–1917, Fig. 3 and Table I p. 1918, Fig. 4 and Table II p. 1919, Table IV p. 1920. | supports | Separate His6-tagged carriers purified from yeast mitochondria each supported uptake of labeled oxoglutarate when oxoadipate was inside. The two preparations gave 85.0 and 22.1 mmol/min/g protein, versus 0.4 and 0.2 without internal organic substrate. Inhibition constants specifically describe competition with external oxoglutarate. |
| odc-compartment | PMID:11013234 https://doi.org/10.1074/jbc.M004332200; Native mitochondrial immunoblot, Fig. 1 and Fig. 2 with Aac2p and mitochondrial Hsp70 fractionation controls, pp. 1917–1918. | supports | Antibody detection and fractionation establish native inner-membrane localization in YPH499. The same study distinguishes the proteins purified from individual expression plasmids. |
| yeast-growth-rescue | PMID:28784321 https://pubmed.ncbi.nlm.nih.gov/28784321/; NCBI PubMed XML, author abstract, conditional growth on 2% glucose in lysine-prototroph YPH499 derivatives. | supports | Combined loss of YHM2, ODC1 and ODC2 caused a lysine growth defect, whereas the single yhm2 and double odc1 odc2 genotypes retained growth. Lysine rescued the triple mutant and 2-aminoadipate was partially effective. |
| s288c-odc1 | UniProtKB:Q03028; Reviewed full-length entry, proteinDescription, gene/locus, organism, sequence and FUNCTION/SUBCELLULAR LOCATION. | supports | ODC1 maps to YPL134C and the S288C reference protein is 310 residues. |
| s288c-odc2 | UniProtKB:Q99297; Reviewed full-length entry, proteinDescription, gene/locus, organism, sequence and FUNCTION/SUBCELLULAR LOCATION. | supports | ODC2 maps to YOR222W and the S288C reference protein is 307 residues. |
| transport-process | GO:1990551 https://www.ebi.ac.uk/QuickGO/term/GO:1990551; Original QuickGO definition and PMID:11013234 definition xref. | supports | The process term includes movement into or out of a mitochondrion. The term alone does not determine net flux. |
| transport-function | GO:0005310 https://www.ebi.ac.uk/QuickGO/term/GO:0005310; Original QuickGO name, definition and term status. | supports | Dicarboxylic acid transmembrane transporter activity specifies movement across a membrane. Vesicle measurements identify the particular substrates in this record. |
| hcs-native-fractions | PMID:9099739; Primary publisher PDF, pp. 10840–10845. Figures 1 and 3–8. Nuclear lanes, expression clones 9 and 20, DAPI and membrane/nuclear fractions. | supports | The 47- and 49-kDa bands corresponding to Lys20 and Lys21 were predominantly nuclear. Antibodies had differing selectivities, and the high-density membrane fraction could contain nuclear fragments. |
| lys20-targeting-rescue | PMID:20810648; Primary publisher PDF, pp. 1907–1908, Figures 4C and 5A/B. Microscopy and plasmid methods on pp. 1910–1911. | supports | Cytoplasm-enriched ΔC10 and NES Lys20 constructs supported lysine-independent growth, as did wild-type Lys20. The separate R31A and E155A variants and empty-vector control did not rescue growth. |
| lys20-genotypes | PMID:20810648, Supplemental Table S1; Publisher Word document. Strain LPY11411, complementing transformants LPY13837, LPY15138 and LPY15227, and pRS202 derivative rows. | supports | The W303 double-deletion strain received distinct plasmids carrying the wild-type, ΔC10 or NES Lys20 constructs. The two active-site variants are separately cataloged. |
| hcs-mito-purification | DOI:10.1016/j.celrep.2017.06.014; Original Table S1, Results - Summary of Study, rows 1082 and 1137, columns AT, AV, AW and independent profiling in AO–AR. | supports | Mean log2 purified/crude mitochondrial ratios were −1.83045 for Lys21 and −1.71312 for Lys20 across four replicates. Both were Class 3, with no high-confidence mitochondrial assignment. |
| hcs-gfp-conditions | DOI:10.1093/nar/gkt933; LoQAtE laboratory Proteome Summary workbook, Sheet1, rows 240 and 3729, including the six localization columns. | supports | The Lys20 reporter was nuclear in all six conditions. The Lys21 reporter was cytosolic after DTT, peroxide or starvation and below threshold in the other three conditions. |
| lys21-issuer-inference | UniProtKB:Q12122; Version 205, SUBCELLULAR LOCATION /comments/5/subcellularLocations/0, and GO cross-references for nucleus and mitochondrion. | supports | The reviewed mitochondrial annotation uses curator inference ECO:0000305. The GO mitochondrion IEA is derived from UniProtKB-SubCell. The quantitative mitochondrial fractionation and nuclear data have separate provenance. |
| aconitase-substitutions | PMID:23106124; Results, sections 6 and 7 of the publisher XML, Table 1, Figure 3 and the paragraph following the figure. See also Experimental procedures, section 26. | supports | Yeast Lys12 served as the reporter for homoisocitrate. The authors report conversion from homocitrate with yeast aconitases and Lys4. The plotted example uses other upstream proteins. |
| aconitase-deletions | PMID:23106124; Results, section 8 of the publisher XML, Figure 4 and the single and double deletion comparisons. | supports | With glutamate supplied, both single mutants grew more slowly without lysine. The effect was greater for aco2. The double mutant required lysine. |
| lys1-redox | PMID:28928432; Results, Role of peroxisomal redox shuttles in lysine biosynthesis, Figure 4B–F and the amino acid analysis methods. | supports | The double mutant lacking MDH3 and GPD1 had a much higher whole-cell saccharopine-to-lysine ratio than either single mutant or wild type. Blocking PTS1 import or tagging the C terminus of Lys1 restored growth without added lysine. Blocking PTS2 import did not restore growth. |
| saccharopine-ii | PMID:14304864; Jones and Broquist (1965), pp. 2533–2535, Tables III–VII, Figure 2 and reactions a and b. | supports | With labeled aminoadipate, ly-1 gave 98% in saccharopine and 0% in lysine under the authors’ L-isomer assumption. Table IV and its accompanying text differ on the label position. The ly-1 and ly-9X extracts had reciprocal activity losses in reverse-direction assays. In a separate experiment, labeled semialdehyde gave a product matching authentic saccharopine by chromatography, electrophoresis and cocrystallization. |
| saccharopine-iii | PMID:4380448; Jones and Broquist (1966), p. 3430, Summary and equation 1, pp. 3432–3433, Figure 2 and Tables II–III. | supports | The yeast reductase used the semialdehyde and glutamate to form saccharopine. Replacing NADPH with NADH reduced the absorbance change from 0.460 to 0.044 per minute. Glutamate label appeared in saccharopine. The text and the Table III legend differ on the enzyme fraction. The Summary links the two reactions through saccharopine, while the reported reductase assays measure one reaction at a time. |
| saccharopine-iv | PMID:4287986; Saunders and Broquist (1966), pp. 3435–3438, equations 1–2, Figure 2, Tables II and IV, and Coenzyme Specificity. | supports | Figure 2 shows lysine formation from saccharopine and a separate reverse reaction. Table II measures reverse consumption of lysine, 2-oxoglutarate and NADH. In Table IV the relative rates of reduction are 100 for NAD and 5 for NADP, although the text says NADP could not substitute. The results establish a preference and leave the small signal unresolved. |
| saccharopine-xu | PMID:17002315; Xu, West and Cook (2006), indexed abstract, first two sentences and inhibition analysis. | supports | The authors infer that the histidine-tagged yeast dehydrogenase binds NAD before saccharopine in the lysine-forming direction. Their discussion of NADH, lysine and 2-oxoglutarate binding concerns the opposite direction. |
| saccharopine-vashishtha | PMID:18416559; Vashishtha, West and Cook (2008), indexed abstract, opening sentences and product inhibition results. | supports | For the histidine-tagged yeast reductase at pH 7, the authors infer that NADPH binds before aminoadipate semialdehyde and then glutamate. Binding of NADP before saccharopine describes the reverse reaction. |
| aminoadipate-tagged-preparations | PMID:19342587; Table 1, rows 5, 15 and 18. Figure 2, caption on p. 7 and plots on p. 10 of the author manuscript. | supports | YGL202W, YJL060W and YER152C each gave signals above the YDL168W and no-protein controls with aminoadipate, 2-oxoglutarate and pyridoxal phosphate. |
| aminoadipate-reverse-equation | RHEA:12602; Rhea release 142, reaction 12602, directional relation to 12603 and participants on each side. | supports | Rhea specifies glutamate and 2-oxoadipate as products in this direction. The coupled yeast assay followed only glutamate production. |
| aro8-identity | UniProtKB:P53090; UniProtKB P53090, genes/0, organism and cross-references 23 and 48. | supports | The S288C entry connects YGL202W to the existing SGD S000003170 participant. It does not establish an exact match to the sequence of the expressed preparation. |
| bna3-identity | UniProtKB:P47039; UniProtKB P47039, entry 203, genes/0, organism, sequence and cross-references 19 and 40. | supports | The S288C entry associates Bna3 with YJL060W and SGD S000003596. Its recommended protein name concerns another substrate. |
| lys2-adenylation | PMID:10320345; Indexed abstract, aminoadipate-dependent pyrophosphate exchange and carrier loading and discharge experiments. | supports | A Lys2 fragment supported aminoadipate-dependent ATP exchange. The separate NADPH discharge assay used a carrier loaded with a substrate analogue. |
| aminoadipate-king | DOI:10.1126/science.1165620; King et al. (2009), supporting online material, Procedure for manual experiments, Protein expression and 2-aminoadipate aminotransferase activity. | supports | The university supplement identifies polyhistidine-tagged YGL202W, YJL060W and YER152C preparations. The assay followed glutamate formation through a coupled NADPH signal. Neither tag position nor host strain is given. |
| aminoadipate-matsuda1 | PMID:5792664; Matsuda and Ogur (June 1969), pp. 3352–3353, 3355–3358, Transaminase Assay, Figures 1 and 5–7, Table I and Transaminases of Isolated Mitochondria. | supports | The two transaminase fractions from the F₂ baker’s yeast isolate produced 0.106 and 0.080 µmol of aminoadipate from ketoadipate and glutamate. The mitochondrial preparation showed activity in the first fraction. These separations do not identify either fraction with a modern yeast gene. |
| aminoadipate-larson | DOI:10.1016/S0021-9258(19)83991-1; Larson, Sandine and Broquist (1963), pp. 275–276, 278–282, Figures 4–6, Tables III–IV and Discussion. | supports | The dialyzed yeast extract required aminoadipate, ATP and a reduced pyridine nucleotide for the adduct signal. Both DPNH and TPNH supported color formation. Labeled substrate in the separate resting-cell experiment yielded a labeled derivative consistent with a cyclic product. The authors explicitly describe indirect detection. |
| aminoadipate-yer | UniProtKB:P10356; UniProtKB P10356, entry 170, primaryAccession, secondaryAccessions, genes/0, organism, sequence and cross-references 4, 18, 21 and 35. | supports | The reviewed S288C entry identifies YER152C, SGD S000000954 and RefSeq NP_011079.3. D3DM59 is secondary. The recommended name remains Uncharacterized protein YER152C, while the SGD GO cross-reference reports direct-assay evidence for aminoadipate transamination. |
| lys-rhea-12930 | RHEA:12930; Rhea 142 RDF, rh:12930 rh:substrates rh:12929_L and rh:products rh:12929_R. Master rh:12929 rh:directionalReaction rh:12930. | supports | The approved reaction uses master 12929 from side L to side R. Its equation is acetyl-CoA + 2-oxoglutarate + H2O =&gt; (2R)-homocitrate + CoA + H(+). |
| lys-rhea-26102 | RHEA:26102; Rhea 142 RDF, rh:26102 rh:substrates rh:26101_L and rh:products rh:26101_R. Master rh:26101 rh:directionalReaction rh:26102. | supports | The approved reaction uses master 26101 from side L to side R. Its equation is (2R)-homocitrate =&gt; cis-homoaconitate + H2O. |
| lys-rhea-15487 | RHEA:15487; Rhea 142 RDF, rh:15487 rh:substrates rh:15485_R and rh:products rh:15485_L. Master rh:15485 rh:directionalReaction rh:15487. | supports | The approved reaction uses master 15485 from side R to side L. Its equation is cis-homoaconitate + H2O =&gt; (2R,3S)-homoisocitrate. |
| lys-rhea-11901 | RHEA:11901; Rhea 142 RDF, rh:11901 rh:substrates rh:11900_L and rh:products rh:11900_R. Master rh:11900 rh:directionalReaction rh:11901. | supports | The approved reaction uses master 11900 from side L to side R. Its equation is (2R,3S)-homoisocitrate + NAD(+) =&gt; 2-oxoadipate + CO2 + NADH. |
| lys-rhea-12603 | RHEA:12603; Rhea 142 RDF, rh:12603 rh:substrates rh:12601_R and rh:products rh:12601_L. Master rh:12601 rh:directionalReaction rh:12603. | supports | The approved reaction uses master 12601 from side R to side L. Its equation is 2-oxoadipate + L-glutamate =&gt; L-2-aminoadipate + 2-oxoglutarate. |
| lys-rhea-12602 | RHEA:12602; Rhea 142 RDF, rh:12602 rh:substrates rh:12601_L and rh:products rh:12601_R. Master rh:12601 rh:directionalReaction rh:12602. | supports | The approved reaction uses master 12601 from side L to side R. Its equation is L-2-aminoadipate + 2-oxoglutarate =&gt; 2-oxoadipate + L-glutamate. |
| lys-rhea-46938 | RHEA:46938; Rhea 142 RDF, rh:46938 rh:substrates rh:46936_R and rh:products rh:46936_L. Master rh:46936 rh:directionalReaction rh:46938. | supports | The approved reaction uses master 46936 from side R to side L. Its equation is L-2-aminoadipate + ATP + NADPH + H(+) =&gt; (S)-2-amino-6-oxohexanoate + AMP + diphosphate + NADP(+). |
| lys-rhea-10022 | RHEA:10022; Rhea 142 RDF, rh:10022 rh:substrates rh:10020_R and rh:products rh:10020_L. Master rh:10020 rh:directionalReaction rh:10022. | supports | The approved reaction uses master 10020 from side R to side L. Its equation is (S)-2-amino-6-oxohexanoate + L-glutamate + NADPH + H(+) =&gt; L-saccharopine + NADP(+) + H2O. |
| lys-rhea-12441 | RHEA:12441; Rhea 142 RDF, rh:12441 rh:substrates rh:12440_L and rh:products rh:12440_R. Master rh:12440 rh:directionalReaction rh:12441. | supports | The approved reaction uses master 12440 from side L to side R. Its equation is L-saccharopine + NAD(+) + H2O =&gt; L-lysine + 2-oxoglutarate + NADH + H(+). |
| lys20-disruption | PMID:8923736; #/resultList/result/0/abstractText, D1298 disruption and overexpression | supports | The study assigns homocitrate synthase activity to D1298, named LYS20. Disrupted segregants still grew on minimal medium and retained less synthase activity. The residual activity supports a second source but does not identify it by itself. |
| lys21-carbon-source | PMID:18524920; #/resultList/result/0/abstractText, first three sentences on paralogs and carbon source | supports | The authors report overlapping contributions of the two yeast synthases during fermentative metabolism. Lys21 provided most homocitrate during growth on ethanol. The abstract gives no intracellular localization measurement. |
| hcs-pool-comparison | PMID:21895798; Quezada et al., pp. 580–581, Tables 1 and 2, BY4741 plasmid comparison without added lysine | supports | For WT/pRS426, WT/pMUL20 and WT/pMUL21, mean synthase activities were 29, 63 and 170 nmol/min/mg. Total free lysine was 20, 158 and 20 nmol per 10⁸ cells, respectively. The strain with the highest extract activity had the same mean pool as the vector control. |
| hcs-binding-order | PMID:15362863; #/resultList/result/0/abstractText, substrate addition, product release and final fluorescence comparison | supports | Kinetics of the histidine-tagged yeast enzyme favor 2-oxoglutarate binding before acetyl-CoA and CoA release before homocitrate. Fluorescence data leave alternative binding orders possible. The abstract does not assign this preparation to a particular paralog. |
| hcs-coa-assay | PMID:14984204; #/resultList/result/0/abstractText, enzyme assay and kinetic parameters | supports | The tagged yeast synthase assay followed oxidation of released CoASH with a dye. One equivalent of dye reacted per CoASH. The authors report apparent Michaelis constants of 24 µM for acetyl-CoA and 1.3 mM for 2-oxoglutarate at pH 7.5. The dye belongs to the detection system. |
| hcs-substitutions | PMID:18533686; #/resultList/result/0/abstractText, Glu155, His309 and Tyr320 substitutions | supports | The yeast study reports no detectable activity for H309A and H309N in the standard comparison and a thousandfold loss for E155A and E155Q. A proposed catalytic role for Glu155 and His309 follows from the measurements and modeling. The paper abstract gives no protein accession. |
| hcs-salt-comparison | PMID:15897192; Andi et al., part I, pp. 31627–31628, Effect of Monovalent and Divalent Cations, p. 31630, Figure 7 inset, and p. 31631, Discussion | supports | The authors compared magnesium, manganese and calcium salts. Inhibition depended on the assay conditions. The inset plots magnesium at two acetyl-CoA concentrations. The study did not identify a bound catalytic metal in an individual yeast paralog. |
| acetate-labeling | PMID:12796305; CEN.PK113-7D, p. 600, Table 2 on p. 602, discussion on pp. 604 and 606, feed acetate fraction 0.04 | supports | The authors estimate 29.7% labeling of the lysine carbon derived from acetyl-CoA using Lys minus Pro. They contrast this with about 4% for a mitochondrial proxy from glutamate. They infer separate precursor pools. Nuclear synthesis is part of their interpretation. Homocitrate transport was not measured. |
| lys21-screen | DOI:10.1093/nar/gkt933; Proteome Summary, Sheet1, row 3729, columns A, B, F, K, P, U, V and AA, with headers in row 1 | supports | LYS21 (YDL131W) was reported as below threshold (control, Pup2-DAmP, MA3), and as cytosol (DTT, peroxide, starvation). |
| lys4-fraction | DOI:10.1016/j.celrep.2017.06.014; Table S1, Results - Summary of Study, row 1461, columns A, B, H, M and AT–AW and BH with footnote 5 | supports | LYS4 (P49367, YDR234W) has a mean log₂ purified/crude mitochondrial ratio of 0.348018 across four replicates, Class 1. The high-confidence mitochondrial set includes this protein. The submitochondrial call is Matrix/IM, which combines two locations. |
| aco1-fraction | PMID:15975908; Results, sec11 and Figure 1B, rows 1–6, fractions T, C and M | supports | Chromosomal and plasmid Aco1 partitioned mainly with mitochondrial Hsp60 and mtHsp70, opposite the Bmh1 marker. Leakage of the mitochondrial markers into the cytosolic fraction complicates interpretation of the weak Aco1 signal there. |
| aco1-loading | PMID:27738674; Methods, S11, and Results, S21, Figure 10A, lanes 1–6, and 10B, lanes 1–9 | supports | Native gels detected sulfur-35 incorporation into endogenous Aco1 in isolated yeast mitochondria with either scaffold. Nfs1 depletion nearly eliminated the signal. The authors identify aconitase as a [4Fe–4S] protein. The readout reports cluster loading without counting its iron atoms. |
| ketoacid-balance | PMID:4284830; Strassman and Ceci, pp. 4360–4361, Table II, Figure 7 and Table III | supports | In the partially purified preparation the paired amounts of 2-oxoadipate and reduced DPN were 0.27 and 0.26, 0.32 and 0.29, and 0.16 and 0.15 µmol. The near-equimolar products support the redox balance. The extract does not identify a particular yeast gene. |
| lys12-turnover | PMID:19530703; PMC2760458, Enzymes S3, Enzyme Assay S4 and Results S11, Table 1 and following paragraph | supports | The authors monitored NAD reduction with Mg–homoisocitrate. Table 1 gives wild-type turnover of 13 ± 1 per second and 0.019 ± 0.001 for Y150F. The second variant heading reads K260M, whereas the methods and results text specify K206M. The comparison does not assign an effect to residue 260. S288C Lys12 has Lys206 and Val260. |
| aro8-forward-extracts | PMID:9491082; Urrestarazu et al., pp. 231–232, extract assay, p. 234 and Table 5B on p. 236. | supports | Desalted yeast extracts formed labeled 2-oxoglutarate from labeled glutamate with 2-oxoadipate. Changing from ARO8 to aro8-2 across matched tetrad members gave 158 versus 65 in the aro9-1 pair and 164 versus 80 in the ARO9 pair, in nmol/min/mg protein. This supports an Aro8 contribution in the biosynthetic direction. Both aro8 extracts retained activity. |
| aro8-substrates | PMID:21982920; #/resultList/result/0/abstractText, substrate screen and absorbance changes | supports | The authors report both 2-oxoadipate and L-aminoadipate as substrates and a spectral change on adding 2-oxoadipate to free enzyme. The abstract names tyrosine in the pH-rate comparisons. It does not measure the share of cellular lysine flux. |
| aro8-cofactor-model | DOI:10.2210/pdb4je5/pdb; 4JE5 mmCIF, _entity_poly and _atom_site, A PLP601, B and C PMP1000 and D LLP305 | supports | All four chains match P53090 after an N-terminal GHM extension. Chain D models LLP at 305 with its OP1 2.57 Å from Tyr105 OH in chain C. Chains B and C model PMP. Chain A models PLP, although the paper describes ambiguity in the density. |
| bna3-specificity | PMID:18205391; #/resultList/result/0/abstractText, Bna3p versus Bna7 assignment | supports | The authors distinguish the probable kynurenine aminotransferase Bna3 from the formamidase Bna7. This study does not establish the direction of aminoadipate metabolism. |
| bna3-plp-model | DOI:10.2210/pdb3b46/pdb; 3B46 mmCIF, _struct_ref, _entity_poly, _refine and _atom_site, LLP271 in A and B, Tyr88 in the partner chain | supports | The 2.00 Å model contains a pyridoxal phosphate adduct at Lys271 in both chains. After an N-terminal AGH extension both polymer sequences match P47039 residues 1–444. LLP271 OP2 lies 2.58 and 2.40 Å from the opposite chain’s Tyr88 OH in chains A and B, respectively. |
| lys9-apo | DOI:10.2210/pdb2axq/pdb; 2AXQ mmCIF, _entity_poly, _struct_ref, _struct_ref_seq_dif, _pdbx_struct_assembly and _atom_site, chain A, SO4 501–504 | supports | After the 21-residue extension, chain A matches P38999 residues 1–446. The 1.70 Å model contains residues 2–446 and four sulfate ions. The assembly uses two copies of chain A. This structure identifies the tagged reductase but does not establish substrate order. |
| lys1-reverse-rates | PMID:22243403; Methods S3 and S5, Results S17, Table 2, row V₂/Eₜ and footnote a | supports | The assay monitored NADH oxidation during saccharopine formation. The listed rates per enzyme are 106 s⁻¹ for the C205S comparator, 0.73 for K77M, 3.83 for H96Q and 0.16 for both substitutions. Each variant retains C205S. These rates describe the reverse of lysine synthesis. |
| lys1-closed-model | DOI:10.2210/pdb3uh1/pdb; 3UH1 mmCIF, _struct_ref, _entity_poly, _struct_ref_seq_dif and _atom_site, chain A, SER205, NAI374, SHR375 | supports | The polymer matches P38998 residues 1–373 except for C205S. The model spans residues 3–369. The Asp227 OD1 to NAI O2B distance is 2.56 Å. SHR atom N lies within 3.7 Å of both Lys77 NZ and His96 NE2. Distances were calculated from the deposited coordinates. |
| swat-conditions | PMID:26928762; PMC4869835, Results S8, Discovering new peroxisomal proteins, Figure 4a–b discussion and link to Supplementary Table 7 | supports | The authors compared N-terminal reporter colocalization with Pex3-mCherry in glucose with earlier C-terminal calls. A C-terminal tag can mask a targeting signal. The authors caution that microscopy alone can confuse close apposition with colocalization. |
| swat-lys1-row | DOI:10.1038/nmeth.3795; NIHMS67076-supplement-Table_S7.xlsx, Table S7, A1:E2 and A35:D35 | supports | Row 35 identifies YIR034C as LYS1. The N-terminal tag column reads + and the C-terminal comparison reads − for colocalization with Pex3. Row 1 attributes the C-terminal calls to Huh et al. (2003). |
| pex3-lysine | PMID:41612055; Košir et al., pp. 3–4 and 6–7, Data analysis, Results and Figures 1e and 2a | supports | The acetate-grown pex3 to wild-type lysine ratio was 1.21 with p = 0.067 across three biological replicates. This exceeds the study’s p-value cutoff of 0.05. The study did not detect lysine pathway intermediates. The whole-cell result cannot establish peroxisomal transport. |
| sym1-pools | DOI:10.3390/cells12050692; BioC document 10000845, offsets 11093, 11722, 26637 and 27032, Results and Figures 3–4 | supports | The BY4741 comparison reports higher cytoplasmic 2-aminoadipate and saccharopine and lower lysine in sym1Δ cells. Figure 4 reports normalized intensities with n = 3. The study permits a defect at multiple steps. It does not directly measure transport of any of these metabolites. |
| yhm2-citrate | PMID:20371607; PMC2878499, Results sec15, substrate specificity, and Figure 1A, internal oxoglutarate and oxoadipate | supports | Internal 2-oxoglutarate supported labeled citrate uptake by reconstituted Yhm2. The authors report no exchange with internal 2-oxoadipate under these conditions. This experiment used a different external tracer from the Odc study. |
| lys-rhea-directions | https://ftp.expasy.org/databases/rhea/tsv/rhea-directions.tsv; Master rows 10020, 11900, 12440, 12601, 12929, 15485, 26101 and 46936, columns 1–4. | supports | The forward biosynthetic transamination uses 12603, the right-to-left form of master 12601. The tagged-protein assay follows 12602 in the opposite direction. Both records have the same four participants with unit coefficients. |
| aco1-complementation | https://pmc.ncbi.nlm.nih.gov/articles/PMC1196327/; PMC1196327, zmk0090572740003.jpg, Figure 3A–B, cytosolic ω partner. | supports | The Aco1 fusion gave a cytosolic complementation signal above Cyb2 and below the cytosolic control. The reporter ratio cannot be read as the fraction of native homocitrate undergoing dehydration in the cytosol. |
| aco1-autoradiograph | https://pmc.ncbi.nlm.nih.gov/articles/PMC5540154/; PMC5540154, nihms823192f10.jpg, Figure 10A–B, loading and time series. | supports | The Aco1 autoradiographic band is apparent in both scaffold comparisons and nearly absent on Nfs1 depletion. The assay traces sulfur incorporation in isolated yeast mitochondria. |
| lys1-binding-sites | https://pmc.ncbi.nlm.nih.gov/articles/PMC3297426/; PMC3297426, nihms351912f2.jpg, Figure 2A–B. | supports | The figure identifies NADH and saccharopine together and places Lys77 and His96 near the modeled substrate. The figure and the deposited coordinates describe the same complex. |
| yhm2-substrate-panel | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0d98/2878499/63f3ad2bd003/zbc0271019310001.jpg; PMC2878499, zbc0271019310001.jpg, Figure 1A, oxoadipate, oxoglutarate and citrate bars. | supports | The oxoadipate bar is near background compared with the distinct oxoglutarate and citrate signals. Panel B is a separate inhibition comparison. |
| lys12-contact-signal | PMID:38377076; PMC10906886, Figure 4E–G legend and Results, paragraph immediately following Figure 4 | supports | The endogenous C-terminal 9×Myc tag masked the Lys12 signal and suppressed the rise in organelle proximity on lysine withdrawal. Restoring the terminal signal rescued the response. The authors did not observe a growth defect from masking the signal. |
| lys12-contact-means | DOI:10.1371/journal.pbio.3002508; Figure 4F and S1 Data, s027.xlsx, 4F!A2:D121 and 4G!A2:C91, Figure 4F–G and S7 Figure. | supports | With and without supplied lysine, the mean contact fractions were 0.544 and 0.637 in controls and 0.549 and 0.556 with Lys12-9×Myc. The plotted control comparison has p = 0.0033. The masked pair shows little change. In panel G the means were 0.673, 0.567 and 0.651 for the control, masked and restored forms. The six replicate labels per group differ from the legend’s three experiments. |
| lysine-protein-abundance | PMID:41686312; PMC12904895, Table 1, YDR234W, and Results, Par24 | supports | Lys4 abundance was higher on glucose. The mean estimates were 10,911 copies per cell on glucose and 2,565 on oleate. The whole-cell measurement does not establish peroxisomal residence. |
| organelle-contact-definition | GO:0160189; #/results/0/definition/text and #/results/0/aspect | supports | The peroxisomal–mitochondrial contact site is defined at the peroxisomal and outer mitochondrial membranes. The assay uses organelle markers and does not resolve the membrane gap. |
| tether-binding-definition | GO:0160190; #/results/0/definition/text and #/results/0/aspect | supports | This molecular function requires binding that brings the two membranes together. A change in the fraction of neighboring peroxisomes does not alone establish that function. |
| lys-redox-ratio | PMID:28928432; Results on lysine synthesis, Figure 4B, and Methods on metabolite analysis. / Figure 4B, bottom complemented group, and Discussion on expression of Gpd1-GFP in glucose-grown cells. / Results Sec2, Figure 4B, comparison with the mdh3 gpd1 double deletion | supports | The double mutant had about 81 times the wild-type ratio of saccharopine to lysine in cell extracts. This difference cannot reveal which metabolite moved across the peroxisome membrane. Gpd1-GFP returned the cellular saccharopine to lysine ratio toward the wild-type value in cells lacking both dehydrogenases. The ratio compares a substrate and product of Lys1. It does not quantify the local NAD pool. The reported saccharopine to lysine ratio rose from 0.633 to 51.4 in units of 10⁻³ in the double deletion. The two single deletions gave 1.07 and 1.51 in the same units. These are cellular metabolite ratios, not a direct assay of peroxisomal NAD. |
| lys-redox-tag | PMID:28928432; Figure 4D–F and Methods, chromosomal Lys1-mCherry. Compare the lys1 control in panel D. | supports | The C-terminal fusion in the mdh3 gpd1 background gave diffuse fluorescence and restored growth without supplied lysine. Deleting LYS1 did not support comparable growth. Loss of the targeting signal and loss of the enzyme have different consequences. |
| lys-redox-boundaries | PMID:28928432; Figure 1A, nuclear, mitochondrial and peroxisomal boundaries, and Figure 1B, red and black arrows. / Figure 1A, mitochondrial segment, and caption. Compare the purified yeast enzymes and coupled assay reported in PMID 23106124. | supports | The diagram places homocitrate, oxoadipate and saccharopine on paths across organelle boundaries. It identifies no transporter for these arrows. Panel B proposes exchange of small metabolites to move reducing equivalents. The schematic labels both homocitrate dehydration and the subsequent hydration with Lys4. The authors compiled this panel from localization annotations. Their redox experiments did not test either catalyst assignment. |
| lys-redox-aconitases | PMID:23106124; Results, XML sec5 and Table 1 (tbl1), ScAco1p and ScAco2p rows, including the n.d. footnote / Results, XML sec8, Figure 4 comparison, paragraphs 2–3 / Results, XML sec5, paragraph 3 and Table 1 (tbl1), Lys4p row | supports | The direct assay gave 0.9 U/mg for Aco1 and 4.76 U/mg for Aco2 with homoaconitate, versus 23.7 and 0.005 with aconitate. Neither enzyme gave a detectable rate with homocitrate alone. Absorbance at 240 nm cannot distinguish the alternative hydration products. With glutamate supplied and lysine omitted, either single deletion slowed yeast growth. The defect was stronger for aco2. The double deletion required lysine. Reintroducing ACO2 relieved lysine dependence more effectively than reintroducing ACO1 under the comparison conditions. Lys4 gave 0.29 U/mg with homoaconitate and 0.5 with homoisocitrate. The isolated assay detected no conversion starting from homocitrate. These data support reversible hydration of homoaconitate, with product identity further constrained by the coupled experiment. |
| lys-redox-strains | DOI:10.1038/s41598-017-11942-2; Supplementary Table 1, p. 2, BY4741 rows for gpd1, mdh3 and the last five strains. | supports | The single and double deletions of the two dehydrogenase genes are in BY4741. The strains with additional loss of PEX3, PEX5 or PEX7 and the strain with chromosomal LYS1-mCherry also derive from BY4741. |
| lys-redox-growth | PMID:28928432; Results on lysine synthesis, Figure 3A and C. The doubling times in panel C come from three replicates per group. | supports | On glucose without added lysine the mdh3 and gpd1 single mutants grew about as fast as wild type. The double mutant took more than twice as long to double. Added lysine restored growth. |
| lys-redox-acetate | PMID:40012703; Figure 2a–d and caption, p. 13, and Methods, pp. 23–26, on yeast cultures and MS analysis. | supports | The authors compared acetate-grown BY4741 cells with and without PEX3. The RNA and protein data come from the same samples, with three biological replicates. The 0.05 threshold in Table S1 is nominal. |
| lys-redox-lysine-responses | DOI:10.15698/mic2025.02.842; Table S1c, A2992:N2992, and Table S1d, row 2991. Compare S1a, B2959:E2959 and M2959:V2959, with S1b, B861:I861. / Table S1c, A3964:N3964, and Table S1d, row 3963. Compare S1a, B3919:E3919 and M3919:V3919, with S1b, B4927:I4927. / Table S1c, A4458:N4458 and S1b, B3283:I3283, YGL154C. Compare Table S1c, YIR034C and YNR050C. | supports | For YIR034C the pex3 to wild-type Lys1 protein ratio was 0.974 (P = 0.676). The LYS1 RNA ratio was 1.080 (P = 0.119). All three log₂ values for the protein group P38998 match between the normalized and imputed columns to six decimal places. For YNR050C the pex3 to wild-type Lys9 protein ratio was 1.000 (P = 0.999). The LYS9 RNA ratio was 1.009 (P = 0.894). All three log₂ values for the protein group P38999 match between the normalized and imputed columns to six decimal places. The row for LYS5 contains a transcript comparison but lacks a protein ratio. The statement about stable pathway protein abundance applies only to quantified proteins. |
| lys-redox-complementation | PMID:28928432; Figure 3B and E, growth without lysine, and Methods on the Gpd1 constructs. / Results on lysine synthesis and Figure 3D–E. Compare the backgrounds specified in the legend. | supports | In the double mutant the Gpd1 reporter restored growth on glucose. The version lacking the first 21 residues, including the targeting signal, failed to restore it. A version with an added C-terminal targeting signal supported growth. Gpd1-GFP and the activity-impaired K245A fusion gave punctate signals in gpd1 cells. Only the wild-type fusion restored growth without lysine in the double mutant. The images and growth test used different backgrounds. |
| lys-redox-import | PMID:28928432; Figure 4C, last three rows, and Results comparing import mutants. | supports | A further deletion of PEX5 or PEX3 restored growth without supplied lysine to the mdh3 gpd1 strain. A further deletion of PEX7 did not. This experiment measures growth and cannot establish physical binding. |
| lys-redox-signal | PMID:28209961; Results for Figure 2A–B, Gpd1-GFP complementation and immunoblot. / Results on Figure 1D–F and Methods on plasmid constructs. | supports | The wild-type fusion supported growth during osmotic stress but the K245A fusion failed despite detectable expression. The assay measures a different phenotype from the lysine requirement and gives no catalytic rate. A reporter lacking the first 21 residues could enter peroxisomes in cells with endogenous Gpd1. The authors infer co-import with a partner. This possibility limits what the truncation alone can establish about targeting. |
| lys-redox-partner | DOI:10.1038/srep42579; Figure S1D on p. 6 and the legend on p. 2. Panel E is a summary diagram. | supports | In gpd1 cells the Gpd1 reporter missing its N-terminal signal showed puncta with plasmid-borne wild-type Gpd1. Without a partner or with the R270E partner the signal was diffuse. |
| lys-redox-inference | PMID:28928432; Figure 1A–B and Discussion comparing glucose and oleate. / Discussion, interpretation of Figure 4B–F. Compare the proposed cycles in Figure 1B. | supports | The authors propose two alternative reactions for oxidizing peroxisomal NADH. Mdh3 reduces oxaloacetate and Gpd1 reduces dihydroxyacetone phosphate. The cytosolic enzyme in the glycerol phosphate cycle could be Gpd1 or Gpd2. The authors infer that peroxisomal NAD availability limits Lys1 in the double mutant. The metabolite ratios and localization experiments do not trace individual NAD molecules between enzymes. |
| lys-redox-pex7 | PMID:28209961; Results, opening paragraph on Gpd1 import and Figure S1A. | supports | The authors report partial overlap between Gpd1-GFP and the peroxisome marker in control cells. This overlap was lost in pex7 and pex21 cells. In pex5 cells Gpd1 still formed puncta but the type 1 marker failed to target. |
| lys-redox-pex7-control | DOI:10.1038/srep42579; Figure S1A, p. 6, WT, pex7, pex21 and pex5 rows, legend on p. 2. | supports | In the pex7 and pex21 rows the green fusion had a diffuse distribution while HcRed-PTS1 remained punctate. In the pex5 row the red marker was diffuse. The images distinguish failure to target the reporter from failure to target the marker. |
| lys-redox-lys12 | DOI:10.15698/mic2025.02.842; Table S1c, A3068:N3068, and Table S1d, row 3067. Compare S1a, B3034:E3034 and M3034:V3034, with S1b, B1290:I1290. | supports | For YIL094C the pex3 to wild-type Lys12 protein ratio was 1.021 (P = 0.697). The LYS12 RNA ratio was 1.132 (P = 0.192). All three log₂ values for the protein group P40495 match between the normalized and imputed columns to six decimal places. |
| lys-redox-contact | PMID:41612055; Košir et al., pp. 4–7, Figure 2c and e, and p. 9, Discussion | supports | The authors report unchanged abundance of lysine biosynthetic proteins and transcripts in the pex3 comparison and did not detect Pls1 in the proteomics dataset. The pathway schematic and the discussion of available NAD do not measure saccharopine movement or a compartment-specific rate. |
| lys-redox-lys1-terminal | UniProtKB:P38998; #/sequence/value, last nine residues / #/sequence/value, final ten residues | supports | The last nine residues of S288C Lys1 are ARVKRSSRL. They match the yeast segment in the binding experiment. Lys1 and Lys12 both end in SRL, which alone cannot establish that the two proteins are imported alike. The canonical Lys1 sequence ends in CARVKRSSRL. The first residue of this native decapeptide is cysteine, whereas the first residue of the fluorescent binding probe is tyrosine. |
| lys-redox-lys12-terminal | UniProtKB:P40495; #/sequence/value, C terminus | supports | The S288C Lys12 sequence ends in VVDDVLSRL. Its terminal nine residues differ from the Lys1 peptide used in the Pex5-binding experiment. |
| lys-redox-pex3-lys1 | PMID:28928432; Figure 4A, second and third rows, and Methods for the N-terminal fusions. | supports | The GFP-Lys1 signal in glucose-grown wild-type cells formed puncta that overlapped the matrix marker. In cells lacking Pex3 the green signal was diffuse. The pex3 row shows the fusion and bright field alone. |
| lys-redox-variant | PMID:36122347; Methods, Yeast library preparation and automated fluorescence microscopy. Figure 4A legend. / Results on PTS1 import, Figure 4A, category 3, and text describing Supplementary Figure 4C. | supports | The screen compared GFP reporters with a Pex3-mCherry marker in cells expressing wild-type Pex5 or receptor variants. The PTS1 cargo library placed GFP at the N terminus. Images represent a single focal plane. The authors detected no clear reduction of peroxisomal targeting for Lys1, Mdh3 or Cat2 with Pex5 S507D/S523D. Other reporters lost targeting in the same comparison. The cells retained the variant receptor. |
| lys-redox-affinity | PMID:36122347; Figure 5C, Results reporting dissociation constants and Methods on fluorescence anisotropy. / Fluorescence anisotropy methods and Figure 5A–D legend. / Figure 5C, blue and red curves for ARVKRSSRL. Compare the rounded micromolar value in the Results. | supports | For the fluorescent Lys1 terminal peptide the fitted dissociation constant was 88.81 ± 7.38 nM with wild-type Pex5 and 3.69 µM with the S507D/S523D receptor. Reporter targeting persisted despite the weaker peptide interaction. The Lys1 probe comprised the last nine residues plus an added N-terminal tyrosine and fluorophore. The authors fitted a one-site model and reported three independent experiments for this peptide. They did not measure the affinity of full-length Lys1 here. The plotted fit for the S507D/S523D receptor is 3,686 ± 1,585 nM. The difference from 88.81 ± 7.38 nM in the wild-type comparison is specific to the labeled peptide. |
| lys-redox-variant-images | DOI:10.1515/hsz-2022-0168; Supplementary Figure 4C, p. 7, Mdh3 and Lys1 columns and adjacent Pex3 channels, and legend on p. 8. / Supplementary Table 5, p. 15, rows SC368, SWAT-GFP library and yMS4585. | supports | Both GFP reporters showed puncta overlapping Pex3 in the wild-type, double alanine and double aspartate receptor backgrounds. The representative fields do not measure how much of each protein entered the matrix. The variant screen used a Pex3-mCherry query and a library of N-terminal GFP fusions. The table separately identifies a query carrying GFP-Mdh3 for the deletion comparison. |
| lys-redox-competition | PMID:32817524; Figure 2A–C and Results on competition in glucose. Compare the Results introducing Figure 4. / Results on subcellular fractionation and Figure 2D–F, especially the Lys1 comparison in E and F. | supports | The screen compared N-terminal GFP fusions at two amounts of the mCherry-SKL competitor. Lys1, Mdh3 and Cat2 retained peroxisomal targeting under high competition. The authors also report priority on oleate. GFP-Lys1 remained in the organelle pellet under high competition. The authors compared supernatant to pellet ratios from three independent experiments. The pellet retained several organelles, so this comparison alone cannot identify peroxisomes. |
| lys-redox-signal-fusion | PMID:32817524; Figure 4A–B, Results on the ten-residue fusions and Methods on genomic integration of GFP-PTS1. | supports | GFP bearing the ten C-terminal residues of Lys1 retained targeting when mCherry-SKL was abundant. The Mdh3 terminus did not confer that advantage, even though GFP-Mdh3 retained targeting in the screen. |
| lys-redox-competition-probe | PMID:32817524; Figure 4C legend and Methods, Protein Purification and Fluorescence Anisotropy. / Fluorescence Anisotropy, explicit peptide composition. Compare the description of Figure 4C in the Results. | supports | The fitted dissociation constant for the Lys1 peptide with full-length yeast Pex5 was 29.3 ± 3.65 nM. The mCherry-SKL peptide gave 9,844 ± 1,177 nM. These values apply only to the labeled peptides. The Results refer to ten C-terminal residues. The Methods specify FITC-YARVKRSSRL for Lys1, including an added tyrosine and nine native residues. The native ten-residue sequence was used in the separate GFP reporter experiment. |
| lys-redox-pls1 | PMID:35563734; Methods on the mCherry library and Figure 3A–B, Pex3-GFP and Pex11-GFP comparisons. / Results 3.5 and Figure 5A–D. Compare the LYS1 deletion in A–B with C-terminal tagging in C–D. / Results 3.5, Figure 5E–F and text describing the two separate measurements in Supplementary Figure S2. | supports | N-terminal mCherry-Pls1 overlapped Pex3-GFP in the control and pex7 strains. This pattern was lost in pex5 cells. In a separate comparison the red signal filled the interior of peroxisomes outlined by Pex11-GFP. During lysine deprivation, loss of Lys1 or masking its C terminus with GFP prevented peroxisomal targeting of mCherry-Pls1. With lysine present, Pls1 remained cytosolic in the control and in both comparisons. Overexpressed N-terminal GFP-Lys1 promoted Pls1 puncta in the presence of lysine. Without added lysine it increased peroxisomal mCherry-Pls1 signal without a corresponding increase in total reporter abundance. |
| lys-redox-coimport | PMID:35563734; Results 3.5, hypothesis before Figure 5 and interpretation of panels A–F. / PMC9104712, Results 3.6, Figure 6A–C and captions | supports | The authors considered transport of Pls1 together with Lys1 because Pls1 lacks a recognized type 1 signal. The experiments measured dependence on Lys1 localization. They did not follow the two proteins through the membrane as a complex. Removing YNL097C-B lowered mean GFP-Lys1 fluorescence under lysine deprivation. The authors compared means from three experimental repeats and confirmed the decrease by anti-GFP immunoblotting with histone H3 as loading control. These readouts concern abundance. |
| lys-redox-lys1-localization | PMID:28928432; Results Sec2, Role of peroxisomal redox shuttles in lysine biosynthesis, Figure 4A | supports | The N-terminal GFP-Lys1 fusion colocalized with HcRed-PTS1 in glucose-grown cells. The corresponding GFP-Lys12 construct did not. The authors attribute its cytosolic signal to interference with the N-terminal mitochondrial targeting sequence. |
| lys-redox-gpd-reaction | RHEA:11094; Rhea release 142, rh:11092 rh:directionalReaction rh:11094, rh:11094 rh:substrates rh:11092_R and rh:products rh:11092_L. | supports | The approved reductive direction is dihydroxyacetone phosphate + NADH + H(+) =&gt; sn-glycerol 3-phosphate + NAD(+). Charge and element counts balance. Rhea identifies the chemistry independently of its role in yeast. |
| lys-redox-gpd-annotation | UniProtKB:Q00055; #/comments/1/reaction, including reactionCrossReferences and evidences | supports | The Gpd1 entry links EC 1.1.1.8 to the undirected Rhea reaction 11092. It writes oxidation of sn-glycerol 3-phosphate by NAD on the left-to-right reading. The proposed shuttle uses the reverse direction. The entry cites PMID 8196651 for this assignment. |
| lys-redox-mdh-reaction | RHEA:21434; Rhea release 142, rh:21432 rh:directionalReaction rh:21434, rh:21434 rh:substrates rh:21432_R and rh:products rh:21432_L. | supports | The approved reductive direction is oxaloacetate + NADH + H(+) =&gt; (S)-malate + NAD(+). Charge and element counts balance. Rhea identifies the chemistry independently of its role in yeast. |
| lys-redox-mdh-annotation | UniProtKB:P32419; #/comments/0/reaction, including reactionCrossReferences and evidences | supports | The Mdh3 entry links EC 1.1.1.37 to the undirected Rhea reaction 21432. It writes oxidation of (S)-malate by NAD on the left-to-right reading. The proposed shuttle uses the reverse direction. The reaction annotation uses the PROSITE rule PRU10004. The separate SGD activity annotation cites an experiment. |
| lys-redox-gpd1 | UniProtKB:Q00055; #/primaryAccession, #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/30 and #/sequence/length / #/comments/2, #/uniProtKBCrossReferences/47 and /50, and #/comments/6 / #/features/2 and #/sequence/value | supports | The reviewed S288C entry for Gpd1 links YDL022W to SGD:S000002180. Its reference protein contains 391 residues. The Gpd1 entry reports cytoplasmic and peroxisomal pools. SGD cites a direct assay for both cytosol and peroxisome. The curator cautions against confusion with the FAD-dependent Gut2 enzyme. Residue 245 in the 391-residue S288C sequence is lysine. The entry infers its catalytic role by similarity. The yeast growth and localization comparisons tested the K245A variant separately. |
| lys-redox-fractionation | PMID:28928432; Figure 2B and caption, Results on the Gpd1 reporter in oleate-grown cells. / Figure 2C, fractionation Results and Methods, oleate-grown cells. | supports | Some Gpd1-GFP puncta overlapped HcRed-PTS1 against a diffuse background. The pex3 comparison showed diffuse signal. The display enhanced the ordinary fusion relative to the version with an added targeting signal. Most Gpd1-GFP was in the supernatant. The version with an added C-terminal PTS1 sedimented mainly with the organelle pellet. Both reporters shifted to the supernatant in cells lacking Pex3. Sedimentation alone cannot identify the soluble pool. |
| lys-redox-blot | DOI:10.1038/s41598-017-11942-2; Supplementary Figure 1, p. 3, full blots for Figure 2C. Compare pellet and supernatant within each lane group. | supports | The anti-GFP blot shows a stronger pellet band for the added-PTS1 reporter than for Gpd1-GFP in the gpd1 background. Neither reporter shows comparable pellet enrichment in the gpd1 pex3 comparison. The Fox3 and Pgk1 blots show different fractionation patterns. |
| lys-redox-gpd-response | DOI:10.15698/mic2025.02.842; Table S1c, A3249:N3249, and Table S1d, row 3248. Compare S1a, B3212:E3212 and M3212:V3212, with S1b, B111:I111. | supports | For YDL022W the pex3 to wild-type Gpd1 protein ratio was 1.014 (P = 0.756). The GPD1 RNA ratio was 0.732 (P = 0.00299). All three log₂ values for the protein group Q00055 match between the normalized and imputed columns to six decimal places. |
| lys-redox-protein-context | PMID:41686312; PMC12904895, Methods, Sec3, Sec4 and Sec8, and Results, Par13 / Table 1, YDL022W row for Gpd1, oleate and glucose columns for mean and standard deviation. / Table 1, YDL078C row for Mdh3, oleate and glucose columns for mean and standard deviation. | supports | BY4741 whole-cell lysates from four independent cultures per carbon source were analyzed by LC–MS. The proteomic ruler estimates protein copies per cell. Neither the organelle fraction nor the fraction of active protein was measured. The authors estimated 52,856 ± 7,947 copies of Gpd1 per cell on oleate and 67,723 ± 9,355 on glucose. These whole-cell estimates do not resolve the peroxisomal fraction. The authors estimated 70,443 ± 6,810 copies of Mdh3 per cell on oleate and 32,205 ± 6,860 on glucose. These whole-cell estimates do not resolve the peroxisomal fraction. |
| lys-redox-control | PMID:36122347; Results following Figure 4 and text describing Supplementary Figure 4E. | supports | Gpd1, a cargo of the type 2 import pathway, showed no change in localization in the Pex5 variant comparison. This control does not establish the identity of its own receptor. |
| lys-redox-control-image | DOI:10.1515/hsz-2022-0168; Supplementary Figure 4E, Gpd1 and Pex3 columns on p. 7, and legend on p. 8. | supports | The authors included Gpd1 in the Pex5-independent group. Diffuse fluorescence accompanied the punctate signal. The panel compares receptor alleles and contains no PEX7 deletion. |
| lys-redox-background | DOI:10.1038/srep42579; Table 1 on p. 3, BY4741 and BY4742 rows. Compare Figure S1A and its legend. | supports | Table 1 lists BY4741 derivatives lacking GPD1 in combination with PEX5, PEX7 or PEX21. The figure uses short genotype labels. Several other strains in this table carry a PNC1 reporter. No strain number is assigned to each panel. |
| lys-redox-activity | PMID:8196651; MED #/resultList/result/0/abstractText, assignment of GPD1 and glycerol response to osmotic stress. | supports | The authors identified GPD1 as encoding a cytosolic NADH-dependent glycerol phosphate dehydrogenase. Loss of GPD1 strongly decreased glycerol production. This work does not address a second protein pool in peroxisomes. |
| lys-redox-pex3 | UniProtKB:P28795; #/primaryAccession, #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/21 and #/sequence/length / #/comments/0/texts/0 and #/comments/3/subcellularLocations/0 | supports | The reviewed S288C entry for Pex3 links YDR329C to SGD:S000002737. Its reference protein contains 441 residues. The reviewed entry places Pex3 at the peroxisomal membrane and links it to peroxisome formation and membrane protein insertion. Loss of this protein can affect matrix enzymes indirectly. |
| lys-redox-loss | DOI:10.15698/mic2025.02.842; Supplemental PDF, Figure S1a–b, p. 2, and Table S3, p. 8. | supports | The BY4741 control and pex3 strain both grew on acetate. In the deletion strain the authors found no Pex3 band by immunoblot. Plasmid complementation restored the band and growth on oleate. |
| lys-redox-lysine | PMID:41612055; Košir et al., pp. 3–4 and 6–7, Data analysis, Results and Figures 1e and 2a | supports | The acetate-grown pex3 to wild-type lysine ratio was 1.21 with p = 0.067 across three biological replicates. This exceeds the study’s p-value cutoff of 0.05. The study did not detect lysine pathway intermediates. The whole-cell result cannot establish peroxisomal transport. |
| lys-redox-pex5 | UniProtKB:P35056; #/primaryAccession, #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/25 and #/sequence/length / #/comments/0/texts/0 and #/sequence/value | supports | The reviewed S288C entry for Pex5 links YDR244W to SGD:S000002652. Its reference protein contains 612 residues. Pex5 is a receptor for proteins with a C-terminal type 1 targeting signal. The S288C sequence has serine at positions 507 and 523. This annotation does not identify which possible cargoes bind directly. |
| lys-redox-mdh3 | UniProtKB:P32419; #/primaryAccession, #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/22 and #/sequence/length / #/comments/2, #/uniProtKBCrossReferences/36–37 and #/sequence/value / #/sequence/value, final ten residues. Compare PMID 36122347, Figure 4A. / #/uniProtKBCrossReferences/38 and #/comments/3 | supports | The reviewed S288C entry for Mdh3 links YDL078C to SGD:S000002236. Its reference protein contains 343 residues. The 343-residue S288C Mdh3 ends in SKL. SGD records direct assay evidence for a peroxisomal location and specifically for the matrix. This annotation distinguishes Mdh3 from the mitochondrial and cytosolic isozymes. S288C Mdh3 ends in KSFILDSSKL. The last nine residues match the Mdh3 row in the Pex5 receptor comparison. SGD attributes NAD-dependent L-malate dehydrogenase activity to Mdh3 on the basis of PMID 1447211. The annotation identifies an activity, without specifying a flux direction during lysine synthesis. |
| lys-redox-mdh3-loss | PMID:36122347; Results following Figure 4A and Methods, Yeast library preparation, separate GFP-Mdh3 comparison in Supplementary Figure 4D. | supports | GFP-Mdh3 was cytosolic when PEX5 or PEX8 was deleted. This comparison used separate control and deletion strains. The receptor variant that retained targeting differs from loss of Pex5. |
| lys-redox-mdh3-response | DOI:10.15698/mic2025.02.842; Table S1c, A3230:N3230, and Table S1d, row 3229. Compare S1a, B3194:E3194 and M3194:V3194, with S1b, B891:I891. | supports | For YDL078C the pex3 to wild-type Mdh3 protein ratio was 0.979 (P = 0.752). The MDH3 RNA ratio was 1.088 (P = 0.126). All three log₂ values for the protein group P32419 match between the normalized and imputed columns to six decimal places. |
| lys-redox-purified | PMID:1447211; MED #/resultList/result/0/abstractText, purification, gene identification and immunochemical analysis. / MED #/resultList/result/0/abstractText, acetate growth and triple disruption. | supports | Mdh3 was purified from a haploid yeast strain lacking functional MDH1 and MDH2. The cloned sequence encodes 343 residues and ends in SKL. Immunochemical evidence supported organelle localization. This description does not identify the assay strain as S288C. In acetate-grown yeast Mdh3 contributed about one tenth of cellular malate dehydrogenase activity. Disrupting all three MDH genes removed detectable activity. This is a whole-cell comparison and does not measure reduction of oxaloacetate during lysine synthesis. |
| lys-redox-deletion-image | DOI:10.1515/hsz-2022-0168; Supplementary Figure 4D, p. 7, and Supplementary Table 5, p. 15, rows for yMS4585, pex5, pex8 and yMS116. | supports | GFP-Mdh3 overlapped Pex3 in control cells. Diffuse green signal replaced the puncta after loss of Pex5 or Pex8, while the red marker remained punctate. The deletion comparisons used a GFP-Mdh3 query strain and the mini peroxisome deletion library. |
| lys-redox-carbon | PMID:28928432; Figures 2D–E and 3A–C and Discussion on the effect of carbon source. | supports | Gpd1-GFP restored lysine-independent growth on glucose. On oleate the loss of Mdh3 alone impaired growth. The authors assigned a larger role to Mdh3 under the latter condition. |
| lys-redox-model | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2; ./YeastPathways_LYSINE-AMINOAD-PWY-2.json#/facts/44; endpoint types: /individuals/111/type; /individuals/46/type | supports | The model asserts gomodel:1.5.1.7-RXN RO:0002333 gomodel:YIR034C-MONOMER_1.5.1.7-RXN_controller. |
| lys-redox-lys1-reaction | RHEA:12441; Rhea 142 RDF, rh:12441 rh:substrates rh:12440_L and rh:products rh:12440_R. Master rh:12440 rh:directionalReaction rh:12441. | supports | The approved reaction uses master 12440 from side L to side R. Its equation is L-saccharopine + NAD(+) + H2O =&gt; L-lysine + 2-oxoglutarate + NADH + H(+). |
| lys-redox-receptors | DOI:10.15698/mic2025.02.842; Table S1c, A8:N8, and Table S1d, row 7. Compare S1a, B7:E7 and M7:V7, with S1b, B217:I217. / Table S1a, B166:E166 and M166:V166, S1b, B1926:I1926, and S1c, A169:N169. | supports | For YDR244W the pex3 to wild-type Pex5 protein ratio was 2.735 (P = 3.75e-05). The PEX5 RNA ratio was 1.184 (P = 0.0143). All three log₂ values for the protein group P35056 match between the normalized and imputed columns to six decimal places. The estimated Pex7 ratio is 1.52 with nominal P = 0.017, but one of three pre-imputation protein values is missing. The PEX7 transcript comparison has P = 0.302. This comparison does not measure Pex7 activity. |
| lys-redox-receptor-copies | PMID:41686312; Table 1, YDR244W row for Pex5, oleate and glucose columns for mean and standard deviation. / Table 1, YDR142C row for Pex7, oleate and glucose columns for mean and standard deviation. | supports | The authors estimated 274 ± 54 copies of Pex5 per cell on oleate and 49 ± 18 on glucose. These whole-cell estimates do not resolve the peroxisomal fraction. The authors estimated 407 ± 156 copies of Pex7 per cell on oleate and 395 ± 76 on glucose. These whole-cell estimates do not resolve the peroxisomal fraction. |
| lys-redox-pex7-identity | UniProtKB:P39108; #/primaryAccession, #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/26 and #/sequence/length / #/comments/0/texts/0 and #/comments/3/subcellularLocations | supports | The reviewed S288C entry for Pex7 links YDR142C to SGD:S000002549. Its reference protein contains 375 residues. Pex7 recognizes an N-terminal type 2 targeting signal. The entry places the receptor in the cytosol and peroxisome matrix. It describes a route distinct from Pex5 recognition of a C-terminal signal. |
| lys-redox-collection | https://rest.uniprot.org/uniprotkb/stream?query=taxonomy_id%3A559292+AND+reviewed%3Atrue&amp;format=json&amp;fields=accession%2Cprotein_name%2Cxref_sgd%2Ccc_cofactor%2Corganism_id%2Ccc_caution; Reviewed S288C collection, UniProtKB 2026_03, #/results/901, 2362, 1555, 802 and 1143. Compare the individual entries in 2026_04. | supports | Mdh3, Gpd1, Pex7, Pex3 and Pex5 each have a unique match among 6,733 reviewed entries. The SGD identifiers and gene names agree with the individual records. The reference strain supplies identities and sequences. The experimental strains are recorded separately. |
| lys-redox-directions | https://ftp.expasy.org/databases/rhea/tsv/rhea-directions.tsv; Rhea release 142, master rows 11092, 21432 and 12440, columns RHEA_ID_RL and RHEA_ID_LR. | supports | The first two reverse directions are 11094 and 21434. They consume NADH and a proton. Direction 12441 of the third master consumes NAD and produces NADH and a proton. Cancellation in a summed equation is compatible with cofactor recycling but cannot demonstrate transfer in a cell. |
| lys-redox-scheme | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/35e4/5605654/c136cb06145e/41598_2017_11942_Fig1_HTML.jpg; Panels A and B, compartment outlines and arrows. | supports | The diagram places homocitrate, oxoadipate and saccharopine on paths across organelle boundaries. It identifies no transporter for these arrows. Panel B proposes exchange of small metabolites to move reducing equivalents. The authors propose two alternative reactions for oxidizing peroxisomal NADH. Mdh3 reduces oxaloacetate and Gpd1 reduces dihydroxyacetone phosphate. The cytosolic enzyme in the glycerol phosphate cycle could be Gpd1 or Gpd2. |
| lys-redox-gpd-image | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/35e4/5605654/3b35327ac782/41598_2017_11942_Fig2_HTML.jpg; Panels B and C, fluorescence and pellet to supernatant comparisons. | supports | Some Gpd1-GFP puncta overlapped HcRed-PTS1 against a diffuse background. The pex3 comparison showed diffuse signal. The display enhanced the ordinary fusion relative to the version with an added targeting signal. Most Gpd1-GFP was in the supernatant. The version with an added C-terminal PTS1 sedimented mainly with the organelle pellet. Both reporters shifted to the supernatant in cells lacking Pex3. Sedimentation alone cannot identify the soluble pool. |
| lys-redox-rescue-image | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/35e4/5605654/6ec820b9891f/41598_2017_11942_Fig3_HTML.jpg; Panels A through E, growth and microscopy. | supports | On glucose without added lysine the mdh3 and gpd1 single mutants grew about as fast as wild type. The double mutant took more than twice as long to double. Added lysine restored growth. In the double mutant the Gpd1 reporter restored growth on glucose. The version lacking the first 21 residues, including the targeting signal, failed to restore it. A version with an added C-terminal targeting signal supported growth. Gpd1-GFP and the activity-impaired K245A fusion gave punctate signals in gpd1 cells. Only the wild-type fusion restored growth without lysine in the double mutant. The images and growth test used different backgrounds. |
| lys-redox-mislocalization | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/35e4/5605654/7edeed1d2f83/41598_2017_11942_Fig4_HTML.jpg; Panels A through F, reporters, metabolite ratio and growth. | supports | The GFP-Lys1 signal in glucose-grown wild-type cells formed puncta that overlapped the matrix marker. In cells lacking Pex3 the green signal was diffuse. The pex3 row shows the fusion and bright field alone. A further deletion of PEX5 or PEX3 restored growth without supplied lysine to the mdh3 gpd1 strain. A further deletion of PEX7 did not. This experiment measures growth and cannot establish physical binding. The C-terminal fusion in the mdh3 gpd1 background gave diffuse fluorescence and restored growth without supplied lysine. Deleting LYS1 did not support comparable growth. Loss of the targeting signal and loss of the enzyme have different consequences. |
| lys-redox-cargo | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/80ea/9929924/795af3625a89/j_hsz-2022-0168_fig_004.jpg; Panel A, category 3, Lys1, Mdh3 and Cat2. | supports | The authors detected no clear reduction of peroxisomal targeting for Lys1, Mdh3 or Cat2 with Pex5 S507D/S523D. Other reporters lost targeting in the same comparison. The cells retained the variant receptor. |
| lys-redox-curve | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/80ea/9929924/6519216b01f0/j_hsz-2022-0168_fig_005.jpg; Panel C, fitted constants and the sequence of the Lys1 terminus. | supports | The plotted fit for the S507D/S523D receptor is 3,686 ± 1,585 nM. The difference from 88.81 ± 7.38 nM in the wild-type comparison is specific to the labeled peptide. |
| lysine-fractions-aro8-recovery | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, A2732–G2732 and M2732 | supports | P53090 (ARO8) has a mean cytosolic fraction of 0.9463 with standard deviation 0.0025 across six measurements. The complementary fraction of 0.0537 combines all other fractions. |
| lysine-fractions-bna3-recovery | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, A2475–G2475 and M2475 | supports | P47039 (BNA3) has a mean cytosolic fraction of 0.6093 with standard deviation 0.0282 across six measurements. The complementary fraction of 0.3907 combines all other fractions. |
| lysine-fractions-design | PMID:41330938; Results, steady-state maps, Figure 1a–b and Methods, Yeast strains and Cytosolic pool analysis | supports | Unperturbed W303-derived yeast was mapped in three biological replicates with two technical replicates each. The authors estimated the cytosolic fraction using intensities weighted by protein recovery across all seven fractions. |
| lysine-fractions-release | PMID:41330938; Results, recovery in the cytosol fraction, Figure 1 and Supplementary Figure 1 callout | supports | Some organelle contents entered the supernatant. The authors specifically caution that damaged nuclei can release proteins into this fraction. Conversely, cytosolic complexes may sediment with organelles. A recovery estimate need not equal the fraction in the cytosol of intact cells. |
| lysine-fractions-bna3-matrix | DOI:10.1038/s41467-017-00359-0; Supplementary Data 5, row 104, A–B, D–F, G–Q and U. Headings in row 2 | supports | BNA3 (YJL060W) has mean supernatant-to-pellet ratios of 11.3813 after sonication and 19.9173 after carbonate treatment. The class and compartment flags indicate soluble protein and matrix. The soluble score is 0.9843. The whole-cell to mitochondrial abundance ratio is 0.8305. |
| lysine-fractions-integration | PMID:28819139; Results, Integrating a map of submitochondrial protein distribution, Figure 4f and Methods on reference proteomes | supports | The study combined fractionation with reference sets for the outer membrane and intermembrane space. A matrix assignment uses more information than solubility. The class score does not give the proportion of a protein present in the matrix. |
| lysine-fractions-lys9-recovery | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, A1878–G1878 and M1878 | supports | P38999 (LYS9) has a mean cytosolic fraction of 0.9543 with standard deviation 0.0044 across six measurements. The complementary fraction of 0.0457 combines all other fractions. |
| lysine-fractions-lys2-recovery | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, A217–G217 and M217 | supports | P07702 (LYS2) has a mean cytosolic fraction of 0.9524 with standard deviation 0.0024 across six measurements. The complementary fraction of 0.0476 combines all other fractions. |
| lysine-fractions-lys1-caution | UniProtKB:P38998; #/comments/7/subcellularLocations/0/location, #/comments/11/texts/0 | supports | The reference entry cites PMID 26928762 and PMID 28928432 for peroxisomal Lys1. It flags PMID 10077615 as retracted, citing the notice indexed under PMID 15696628. The retracted report is excluded here. |
| lysine-fractions-lys1-recovery | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, A1877–G1877 and M1877 | supports | P38998 (LYS1) has a mean cytosolic fraction of 0.3908 with standard deviation 0.0237 across six measurements. The complementary fraction of 0.6092 combines all other fractions. |
| lysine-fractions-aco1-matrix | DOI:10.1038/s41467-017-00359-0; Supplementary Data 5, row 8, A–B, D–F, G–Q and U. Headings in row 2 | supports | ACO1 (YLR304C) has mean supernatant-to-pellet ratios of 16.2036 after sonication and 20.9901 after carbonate treatment. The class and compartment flags indicate soluble protein and matrix. The soluble score is 0.9817. The whole-cell to mitochondrial abundance ratio is 0.4908. |
| lysine-fractions-aco2-matrix | DOI:10.1038/s41467-017-00359-0; Supplementary Data 5, row 9, A–B, D–F, G–Q and U. Headings in row 2 | supports | ACO2 (YJL200C) has mean supernatant-to-pellet ratios of 10.1740 after sonication and 17.8836 after carbonate treatment. The class and compartment flags indicate soluble protein and matrix. The soluble score is 0.9843. The whole-cell to mitochondrial abundance ratio is 0.3735. |
| lysine-fractions-lys4-matrix | DOI:10.1038/s41467-017-00359-0; Supplementary Data 5, row 395, A–B, D–F, G–Q and U. Headings in row 2 | supports | LYS4 (YDR234W) has mean supernatant-to-pellet ratios of 8.1484 after sonication and 11.1398 after carbonate treatment. The class and compartment flags indicate soluble protein and matrix. The soluble score is 0.9684. The whole-cell to mitochondrial abundance ratio is 0.3845. |
| lysine-fractions-classes | PMID:28819139; Results on mitochondrial protein classes, Figures 1 and 2, Methods on reference sets and the statistical model | supports | Supernatant-to-pellet ratios after two treatments separate soluble, peripheral and integral proteins in YPH499-derived mitochondria. The authors distinguished their original assignments from model results. The model reproduced 200 of 214 original soluble calls. |
| lysine-fractions-lys12-conflict | DOI:10.1038/s41467-017-00359-0; Supplementary Data 5, row 394, A–B, D–F, G–Q and U. Headings in row 2 | supports | LYS12 (YIL094C) has mean supernatant-to-pellet ratios of 2.7502 after sonication and 24.6201 after carbonate treatment. The class and compartment flags indicate soluble protein and matrix. The soluble score is 0.1348, below the peripheral score of 0.8162. The integral score is zero. The whole-cell to mitochondrial abundance ratio is 0.3571. |
| lysine-fractions-class-rule | PMID:28819139; Methods, Statistical model and prediction, final paragraph on agreement with the original assignments | supports | In the statistical model a class with a probability above 0.5 was assigned directly. The authors report incomplete agreement with the original assignments. The table and the model score therefore require separate interpretation. |
| lysine-fractions-lys12-membership | DOI:10.1016/j.celrep.2017.06.014; Table S1, Results - Summary of Study, row 3294, A–B, F, H, M, AT–AW and BH | supports | P40495 matches the Lys12 reference protein. The high-confidence mitochondrial set includes it. The experimental submitochondrial field BH3294 is empty. Enrichment alone cannot distinguish the soluble and peripheral classes. |
| lysine-fractions-odc1-membrane | DOI:10.1038/s41467-017-00359-0; Supplementary Data 5, row 584, A–B, D–F, G–Q and U. Headings in row 2 | supports | ODC1 (YPL134C) has mean supernatant-to-pellet ratios of 0.1885 after sonication and 0.1540 after carbonate treatment. The class and compartment flags indicate integral protein and inner membrane. The integral score is 0.9457. The whole-cell to mitochondrial abundance ratio is 0.2712. |
| lysine-fractions-separation | PMID:28819139; Results on integral proteins, Figure 4a–b and Methods, Identification of integral inner and outer membrane proteins | supports | The authors compared the abundance of integral proteins in outer membrane vesicles and total mitochondrial membranes to distinguish the two membranes. |
| lysine-fractions-odc1-consensus | DOI:10.1038/s41467-026-72525-2; Supplementary Data 1, 740 yeast mt proteins, row 462, A–F, I–J and M | supports | The ODC1 consensus indicates the inner membrane. It incorporates the assignment from the earlier distribution map. The literature field cites the carrier study, PMID 11013234. |
| lysine-fractions-core-selection | PMID:42086547; Results on the initial mitochondrial protein set, Figure 1b and Supplementary Data 1 callout | supports | The 740 core proteins had prior mitochondrial assignments. The compartment labels used to analyze associations incorporate earlier data. An association in this network cannot independently confirm a compartment or establish substrate transfer. |
| lysine-fractions-odc1-recovery | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, A3243–G3243 and M3243 | supports | Q03028 (ODC1) has a mean cytosolic fraction of 0.0000 with standard deviation 0.0000 across six measurements. The complementary fraction of 1.0000 combines all other fractions. |
| lysine-fractions-odc2-membrane | DOI:10.1038/s41467-017-00359-0; Supplementary Data 5, row 585, A–B, D–F, G–Q and U. Headings in row 2 | supports | ODC2 (YOR222W) has mean supernatant-to-pellet ratios of 0.1968 after sonication and 0.1783 after carbonate treatment. The class and compartment flags indicate integral protein and inner membrane. The integral score is 0.9514. The whole-cell to mitochondrial abundance ratio is 0.2130. |
| lysine-fractions-odc2-consensus | DOI:10.1038/s41467-026-72525-2; Supplementary Data 1, 740 yeast mt proteins, row 463, A–F, I–J and M | supports | The ODC2 consensus indicates the inner membrane. It incorporates the assignment from the earlier distribution map. The literature field cites the carrier study, PMID 11013234. |
| lysine-fractions-odc2-recovery | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, A4354–G4354 and M4354 | supports | Q99297 (ODC2) has a mean cytosolic fraction of 0.0000 with standard deviation 0.0000 across six measurements. The complementary fraction of 1.0000 combines all other fractions. |
| lysine-fractions-lys1-label | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (C) SVM predictions, A512–F512 | supports | For LYS1 the reference column reads cytosol. The classifier reports cytosol (best guess). The separate cytosolic estimate exceeds 30%. |
| lysine-fractions-markers | PMID:41330938; Results on marker selection, Figure 1b–c and Methods, SVM compartment classification and Cytosolic pool analysis | supports | The authors used the six organelle fractions for classification and included markers in model training. They calculated cytosolic recovery separately. A matching classifier call for a marker is not an independent localization experiment. |
| lysine-fractions-lys20-recovery | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, A2604–G2604 and M2604 | supports | P48570 (LYS20) has a mean cytosolic fraction of 0.8108 with standard deviation 0.0159 across six measurements. The complementary fraction of 0.1892 combines all other fractions. |
| lysine-fractions-lys20-ims | DOI:10.1038/s41467-026-72525-2; Supplementary Data 1, Additional 77 mt proteins, row 13, A–E and K–U | supports | For Lys20 (YDL182W) the extended set lists the intermembrane space with low confidence. Both earlier survey fields are empty and all four vote counts are zero. The call comes solely from DeepMito. Inclusion in the interaction network does not localize the protein. |
| lysine-fractions-lys21-recovery | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, A4030–G4030 and M4030 | supports | Q12122 (LYS21) has a mean cytosolic fraction of 0.8926 with standard deviation 0.0064 across six measurements. The complementary fraction of 0.1074 combines all other fractions. |
| lysine-fractions-mdh3-recovery | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, A1004–G1004 and M1004 | supports | P32419 (MDH3) has a mean cytosolic fraction of 0.0141 with standard deviation 0.0119 across six measurements. The complementary fraction of 0.9859 combines all other fractions. |
| lysine-fractions-mdh3-label | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (C) SVM predictions, A2199–F2199 | supports | For MDH3 the reference column reads peroxisomes. The classifier reports peroxisomes (low confidence). The separate cytosolic estimate does not exceed 30%. |
| lysine-fractions-mdh3-matrix | DOI:10.1038/s41467-017-00359-0; Supplementary Data 5, row 410, A–B, D–F, G–Q and U. Headings in row 2 | supports | MDH3 (YDL078C) has mean supernatant-to-pellet ratios of 8.4211 after sonication and 11.5393 after carbonate treatment. The class and compartment flags indicate soluble protein and matrix. The soluble score is 0.9719. The whole-cell to mitochondrial abundance ratio is 3.7527. |
| lysine-fractions-contamination | PMID:28819139; Results on potential contaminants and relative abundance, Figure 3a | supports | The authors compared abundances in yeast and purified mitochondria because other compartments can contribute to a mitochondrial preparation. A high yeast-to-mitochondria ratio can also occur for proteins that occupy several compartments. |
| lysine-fractions-mdh3-depletion | DOI:10.1016/j.celrep.2017.06.014; Table S1, Results - Summary of Study, row 1025, A–B, F, H, M and AT–AW | supports | The YDL078C sequence matches Mdh3 (P32419). Across four replicates the mean log₂ ratio of purified to crude mitochondrial signal is −1.6068. Mdh3 is in Class 3, outside the high-confidence mitochondrial set. |
| lysine-fractions-gpd1-recovery | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, A3112–G3112 and M3112 | supports | Q00055 (GPD1) has a mean cytosolic fraction of 0.8647 with standard deviation 0.0051 across six measurements. The complementary fraction of 0.1353 combines all other fractions. |
| lysine-fractions-gpd1-label | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (C) SVM predictions, A476–F476 | supports | For GPD1 the reference column reads ambiguous. The classifier reports cytosol (low confidence). The separate cytosolic estimate exceeds 30%. |
| lysine-fractions-aco1-identity | UniProtKB:P19414; #/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/uniProtKBCrossReferences/22 | supports | The S288C entry P19414 links ACO1 (YLR304C) to SGD:S000004295. This identifies the reference gene product. The distribution experiments used separate yeast preparations. |
| lysine-fractions-aco1-recovery | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, A528–G528 and M528 | supports | P19414 (ACO1) has a mean cytosolic fraction of 0.0070 with standard deviation 0.0026 across six measurements. The complementary fraction of 0.9930 combines all other fractions. |
| lysine-fractions-aco1-consensus | DOI:10.1038/s41467-026-72525-2; Supplementary Data 1, 740 yeast mt proteins, row 11, A–F, I–J and M | supports | The ACO1 consensus indicates the matrix. It incorporates the assignment from the earlier distribution map. The specific literature and DeepMito columns also indicate the matrix. |
| lysine-fractions-aco2-identity | UniProtKB:P39533; #/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/uniProtKBCrossReferences/21 | supports | The S288C entry P39533 links ACO2 (YJL200C) to SGD:S000003736. This identifies the reference gene product. The distribution experiments used separate yeast preparations. |
| lysine-fractions-aco2-recovery | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, A1925–G1925 and M1925 | supports | P39533 (ACO2) has a mean cytosolic fraction of 0.0000 with standard deviation 0.0000 across six measurements. The complementary fraction of 1.0000 combines all other fractions. |
| lysine-fractions-aco2-consensus | DOI:10.1038/s41467-026-72525-2; Supplementary Data 1, 740 yeast mt proteins, row 12, A–F, I–J and M | supports | The ACO2 consensus indicates the matrix. It incorporates the assignment from the earlier distribution map. The rule includes targeting and topology features. The specific literature field is unfilled. |
| lysine-fractions-lys4-identity | UniProtKB:P49367; #/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/uniProtKBCrossReferences/21 | supports | The S288C entry P49367 links LYS4 (YDR234W) to SGD:S000002642. This identifies the reference gene product. The distribution experiments used separate yeast preparations. |
| lysine-fractions-lys4-recovery | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, A2621–G2621 and M2621 | supports | P49367 (LYS4) has a mean cytosolic fraction of 0.0000 with standard deviation 0.0000 across six measurements. The complementary fraction of 1.0000 combines all other fractions. |
| lysine-fractions-lys12-identity | UniProtKB:P40495; #/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/uniProtKBCrossReferences/20 | supports | The S288C entry P40495 links LYS12 (YIL094C) to SGD:S000001356. This identifies the reference gene product. The distribution experiments used separate yeast preparations. |
| lysine-fractions-lys12-recovery | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, A2185–G2185 and M2185 | supports | P40495 (LYS12) has a mean cytosolic fraction of 0.0031 with standard deviation 0.0026 across six measurements. The complementary fraction of 0.9969 combines all other fractions. |
| lysine-fractions-lys12-consensus | DOI:10.1038/s41467-026-72525-2; Supplementary Data 1, 740 yeast mt proteins, row 303, A–F, I–J and M | supports | The LYS12 consensus indicates the matrix. It incorporates the assignment from the earlier distribution map. The literature field cites PMID 4284830, an enzyme assay in a commercial yeast preparation. |
| lysine-fractions-bna3-identity | UniProtKB:P47039; #/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/uniProtKBCrossReferences/19 | supports | The S288C entry P47039 links BNA3 (YJL060W) to SGD:S000003596. This identifies the reference gene product. The distribution experiments used separate yeast preparations. |
| lysine-fractions-bna3-consensus | DOI:10.1038/s41467-026-72525-2; Supplementary Data 1, 740 yeast mt proteins, row 97, A–F, I–J and M | supports | The BNA3 consensus indicates the matrix. It incorporates the assignment from the earlier distribution map. The DeepMito prediction favors the inner membrane instead. |
| lysine-fractions-bna3-label | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (C) SVM predictions, A1085–F1085 | supports | For BNA3 the reference column reads ambiguous. The classifier reports mitochondria (very high confidence). The separate cytosolic estimate exceeds 30%. |
| lysine-fractions-lys20-identity | UniProtKB:P48570; #/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/uniProtKBCrossReferences/21 | supports | The S288C entry P48570 links LYS20 (YDL182W) to SGD:S000002341. This identifies the reference gene product. The distribution experiments used separate yeast preparations. |
| lysine-fractions-lys20-label | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (C) SVM predictions, A378–F378 | supports | For LYS20 the reference column reads ambiguous. The classifier reports cytosol (high confidence). The separate cytosolic estimate exceeds 30%. |
| lysine-fractions-lys21-identity | UniProtKB:Q12122; #/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/uniProtKBCrossReferences/20 | supports | The S288C entry Q12122 links LYS21 (YDL131W) to SGD:S000002289. This identifies the reference gene product. The distribution experiments used separate yeast preparations. |
| lysine-fractions-lys21-label | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (C) SVM predictions, A305–F305 | supports | For LYS21 the reference column reads nucleus. The classifier reports cytosol (very high confidence). The separate cytosolic estimate exceeds 30%. |
| lysine-fractions-aro8-identity | UniProtKB:P53090; #/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/uniProtKBCrossReferences/23 | supports | The S288C entry P53090 links ARO8 (YGL202W) to SGD:S000003170. This identifies the reference gene product. The distribution experiments used separate yeast preparations. |
| lysine-fractions-aro8-label | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (C) SVM predictions, A76–F76 | supports | For ARO8 the reference column reads cytosol. The classifier reports cytosol (very high confidence). The separate cytosolic estimate exceeds 30%. |
| lysine-fractions-lys2-identity | UniProtKB:P07702; #/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/uniProtKBCrossReferences/24 | supports | The S288C entry P07702 links LYS2 (YBR115C) to SGD:S000000319. This identifies the reference gene product. The distribution experiments used separate yeast preparations. |
| lysine-fractions-lys2-label | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (C) SVM predictions, A54–F54 | supports | For LYS2 the reference column reads cytosol. The classifier reports cytosol (very high confidence). The separate cytosolic estimate exceeds 30%. |
| lysine-fractions-lys9-identity | UniProtKB:P38999; #/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/uniProtKBCrossReferences/21 | supports | The S288C entry P38999 links LYS9 (YNR050C) to SGD:S000005333. This identifies the reference gene product. The distribution experiments used separate yeast preparations. |
| lysine-fractions-lys9-label | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (C) SVM predictions, A27–F27 | supports | For LYS9 the reference column reads cytosol. The classifier reports cytosol (very high confidence). The separate cytosolic estimate exceeds 30%. |
| lysine-fractions-yer152c-identity | UniProtKB:P10356; #/organism/taxonId, #/genes/0/orderedLocusNames/0/value, #/uniProtKBCrossReferences/21 | supports | The S288C entry P10356 links YER152C to SGD:S000000954. This identifies the reference gene product. The distribution experiments used separate yeast preparations. |
| lysine-fractions-yer152c-recovery | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, A304–G304 and M304 | supports | P10356 (YER152C) has a mean cytosolic fraction of 0.9796 with standard deviation 0.0186 across six measurements. The complementary fraction of 0.0204 combines all other fractions. |
| lysine-fractions-gpd1-identity | UniProtKB:Q00055; #/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/uniProtKBCrossReferences/30 | supports | The S288C entry Q00055 links GPD1 (YDL022W) to SGD:S000002180. This identifies the reference gene product. The distribution experiments used separate yeast preparations. |
| lysine-fractions-lys1-identity | UniProtKB:P38998; #/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/uniProtKBCrossReferences/29 | supports | The S288C entry P38998 links LYS1 (YIR034C) to SGD:S000001473. This identifies the reference gene product. The distribution experiments used separate yeast preparations. |
| lysine-fractions-pex7-identity | UniProtKB:P39108; #/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/uniProtKBCrossReferences/26 | supports | The S288C entry P39108 links PEX7 (YDR142C) to SGD:S000002549. This identifies the reference gene product. The distribution experiments used separate yeast preparations. |
| lysine-fractions-pex7-fractions | PMID:15545321; Figure 1A–B and Results on endogenous Pex7p in S. cerevisiae | supports | The endogenous W303 receptor partitioned mainly into the supernatant. A small amount was in the organelle pellet. Thiolase and acyl-CoA oxidase were recovered in the pellet, supporting peroxisome integrity. |
| lysine-fractions-pex7-tag | PMID:15545321; Figure 1C and Results comparing endogenous Pex7p and Pex7p–GFP in the same cells | supports | Native Pex7 was predominantly cytosolic even in cells also expressing Pex7 with a C-terminal GFP tag. The fusion accumulated in peroxisomes. The distribution of the fusion cannot quantify native receptor localization. |
| lysine-fractions-pex7-recovery | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, A1908–G1908 and M1908 | supports | P39108 (PEX7) has a mean cytosolic fraction of 0.9292 with standard deviation 0.0640 across six measurements. The complementary fraction of 0.0708 combines all other fractions. |
| lysine-fractions-pex7-location | UniProtKB:P39108; #/comments/3/subcellularLocations/0/location, #/comments/3/subcellularLocations/1/location | supports | The reviewed receptor entry lists both cytosol and peroxisomal matrix. The presence of receptor in an organelle pellet alone does not identify its intraperoxisomal location. |
| lysine-fractions-raw-ratios | https://pmc-oa-opendata.s3.amazonaws.com/PMC5561175.1/41467_2017_359_MOESM4_ESM.xlsx; Supplementary Data 2, rows 17, 66, 69, 87, 218, 380, 381 and 914. Compare D–E with S, AF, AS, BF, BS, CF, CS and DF. | supports | Four published ratios per treatment reproduce the means for eight proteins. Lys12 differs markedly between treatments. Odc1 and Odc2 favor the pellet under both conditions. |
| lysine-fractions-outer-fraction | https://pmc-oa-opendata.s3.amazonaws.com/PMC5561175.1/41467_2017_359_MOESM6_ESM.xlsx; Supplementary Data 4, rows 100 and 140, A–D. Individual datasets MQ, rows 101 and 141. | supports | The relative outer membrane signals were 3.262 for Odc1 and 0.366 for Odc2 on the published scale. This comparison informs membrane assignment but cannot indicate the direction of exchange. |
| lysine-fractions-reference-list | https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM5_ESM.xlsx; Supplementary Data 2, marker rows 53, 214, 277 and 1544. Reference rows 87, 863, 892, 1013 and 3308. | supports | Lys2, Lys9 and Aro8 are cytosol markers. Mdh3 is a peroxisome marker. Lys1 is in the reference list but was not a training marker. Its reference label and the classifier output have different origins. |
| lysine-fractions-prediction | https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM6_ESM.xlsx; Supplementary Data 3, MC split Q597 and Q1203. SVM predictions E, F, I and O in rows 512 and 27. ReferenceMaps_normalized_data I–AR, rows 1400 and 1401. | supports | Lys1 has a cytosolic estimate of 0.39076 and a classifier score of 0.39280 for cytosol. The latter is the lowest confidence category. For Lys9 the values are 0.95434 and 0.99535. The six organelle fractions in each map exclude the cytosolic fraction. |
| lysine-fractions-classifier-threshold | PMID:41330938; Methods, Organellar mapping data analysis in DOM-ABC, SVM compartment classification. | supports | The highest score determines the classification. A score below 0.4 falls in the lowest category, called best guess. This score does not quantify the amount of protein in the cytosol. |
| lysine-fractions-raw-maps | https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM17_ESM.zip; Supplementary Data 14, Steady State Maps, ProteinGroups_Yeast_Steady_State_Maps.txt, rows 1991, 1992, 2022, 2734 and 4208. AnalysedDatasets_Yeast_Steady_State_Maps.json, 0/1 normalized data, keys 1618 and 1619. | supports | The single-accession groups for Lys1, Lys9, Pex7, Lys20 and Lys21 have 22, 28, 3, 11 and 11 unique peptides. Normalizing the six organelle signals within each complete map reproduces the published profiles. That calculation does not reconstruct the separately weighted cytosolic estimate. |
| lysine-fractions-bait | https://pmc-oa-opendata.s3.amazonaws.com/PMC13350749.1/41467_2026_72525_MOESM4_ESM.xlsx; Supplementary Data 2, A–C, rows 159, 429 and 454. Compare Supplementary Data 1, BC–BD, rows 11, 12 and 303. | supports | Two purification attempts are listed for Aco1 and one each for Lys12 and Aco2. Aco1 and Lys12 carry the success flag. Bait recovery does not establish direct binding or transfer between enzymes. |
| lysine-fractions-pair-scores | https://pmc-oa-opendata.s3.amazonaws.com/PMC13350749.1/41467_2026_72525_MOESM5_ESM.xlsx; Supplementary Data 3, 13716 HC PPI, rows 9919 and 12116, B–H and P. | supports | The Lys12–Aco1 and Aco2–Aco1 co-fractionation scores are 3.67 and 3.87. The corresponding affinity score is 3.26 for the first pair and blank or dashed for the second. Both pairs are marked validated. |
| lysine-fractions-cutoffs | PMID:42086547; Results, Defining high-quality mtPPIs, Figure 2a. | supports | The respiratory comparison uses cutoffs of 3.12 for co-fractionation and 5.34 for affinity purification. Only the co-fractionation scores pass these criteria for the two pairs. |
| lysine-fractions-validation | https://pmc-oa-opendata.s3.amazonaws.com/PMC13350749.1/41467_2026_72525_MOESM6_ESM.xlsx; Supplementary Data 4, second sheet L2093, fourth sheet F–N rows 9446 and 10164, fifth sheet P4217 and P4500. | supports | The Lys12–Aco1 affinity result is below threshold. Both pairs have a STRING flag. The other validation columns in the fourth sheet show dashes. These annotations do not provide a second direct measurement of binding. |
| lysine-fractions-compartment-list | https://pmc-oa-opendata.s3.amazonaws.com/PMC13350749.1/41467_2026_72525_MOESM9_ESM.xlsx; Supplementary Data 7, Final from previous sheet, A–J, rows 613, 3447, 3448, 5163, 5751 and 5752. | supports | The list assigns Lys20 and Lys21 to the nucleus, Lys9 to the cytoplasm and Lys12 to mitochondria. The final peroxisome label for Lys4 differs from its mitochondrial entry in column C. This list does not establish peroxisomal import of native Lys4. |
| lysine-fractions-pex7-image | https://pmc-oa-opendata.s3.amazonaws.com/PMC2172567.1/200407119f1.jpg; Figure 1A–C, endogenous receptor, peroxisomal controls and tagged receptor lanes. | supports | The endogenous receptor band favors the supernatant. A separate upper band is nonspecific. The two peroxisomal controls favor the pellet, as does the fusion in the same-cell comparison. |
| lysine-fractions-pex7-abstract | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A15545321+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1; Europe PMC, MED 15545321, #/resultList/result/0/abstractText. | supports | The authors report different distributions for native and C-terminally tagged Pex7. Recovery of the fusion cannot be used to estimate the native peroxisomal fraction. |
| matrix-method | PMID:40524011 https://doi.org/10.1038/s44318-025-00486-1; PMC12317151.1, Results on APEX localization, Figures 1B–C, 1G–J and EV1. | supports | Split GFP and protease protection verified the two reporters. In isolated yeast mitochondria the matrix reporter preferentially labeled matrix proteins. Inner membrane proteins gave mixed profiles. The four-replicate comparisons included a control lacking the reporter. |
| matrix-strain | PMID:40524011 https://doi.org/10.1038/s44318-025-00486-1 Appendix, 44318_2025_486_MOESM1_ESM.pdf; Appendix Table S1, PDF page 9, HHY0084, HHY3713–3714, HHY0621 and HHY3886–3887. See Dataset EV1, Description. | supports | W303 and the D273-10B derivative MR6 had separate Su9 and intermembrane space APEX2–FLAG strains. Su9 targets the reporter to the matrix. The FLAG tag was on the APEX2 reporters. Lys12 was detected in the pulldowns. |
| matrix-lys12 | DOI:10.1038/s44318-025-00486-1 Dataset EV1, 44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, MR6 IMS - MR6 Su9, row 232 and MR6 Matrix - MR6 mock, row 48. Columns A–G, P40495. | supports | For Lys12, the reported log₂ difference for intermembrane space minus matrix was −3.948. Matrix minus the control without APEX was +5.968. The corresponding P values were 2.89 × 10⁻¹¹ and 1.34 × 10⁻¹⁶. |
| matrix-replicates | DOI:10.1038/s44318-025-00486-1 Dataset EV1, 44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, Normalized signal sum, row 848, YIL094C, and column labels in row 1. Compare the MR6 and WT blocks separately. | supports | In both wild-type backgrounds, all four matrix values exceeded every intermembrane space and mock value in the same background. All 24 entries were numerical. In the WT block the mean log₂ signal was about 2.72 higher for matrix than for intermembrane space. |
| matrix-ms | PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245 txt.zip; Data availability, PXD057245, txt/proteinGroups.txt line 1247, ID 1245. Compare txt/summary.txt and txt/peptides.txt, protein group 1245. | supports | The search assigns 49 unique peptides to the P40495 group. Across the eight wild-type matrix runs, 31 to 41 unique peptides per run have MS/MS identifications. The eight intermembrane space runs have 8 to 26. Two W303 controls rely on matching. These are identifications in the same experiment. |
| matrix-aco1 | DOI:10.1038/s44318-025-00486-1 Dataset EV1, 44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, MR6 IMS - MR6 Su9, row 134, columns A–G. Normalized signal sum, row 289, P19414. | supports | The reported log₂ difference for Aco1 was −4.292 for intermembrane space minus matrix in MR6. In the second wild-type block the matrix reporter also gave the higher mean log₂ signal. All four values were available for each reporter in both backgrounds. |
| matrix-aco2 | DOI:10.1038/s44318-025-00486-1 Dataset EV1, 44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, MR6 IMS - MR6 Su9, row 145, columns A–G. Normalized signal sum, row 764, P39533. | supports | The reported log₂ difference for Aco2 was −4.210 for intermembrane space minus matrix in MR6. In the second wild-type block the matrix reporter also gave the higher mean log₂ signal. All four values were available for each reporter in both backgrounds. |
| matrix-lys4 | DOI:10.1038/s44318-025-00486-1 Dataset EV1, 44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, MR6 IMS - MR6 Su9, row 228, columns A–G. Normalized signal sum, row 981, P49367. | supports | The reported log₂ difference for Lys4 was −4.600 for intermembrane space minus matrix in MR6. In the second wild-type block the matrix reporter also gave the higher mean log₂ signal. All four values were available for each reporter in both backgrounds. |
| matrix-odc1 | DOI:10.1038/s44318-025-00486-1 Dataset EV1, 44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, MR6 IMS - MR6 Su9, row 393, columns A–G. Normalized signal sum, row 1172, Q03028. | supports | The reported log₂ difference for Odc1 was +2.234 for intermembrane space minus matrix in MR6. In the second wild-type block the intermembrane space reporter also gave the higher mean log₂ signal. All four values were available for each reporter in both backgrounds. |
| matrix-odc2 | DOI:10.1038/s44318-025-00486-1 Dataset EV1, 44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, MR6 IMS - MR6 Su9, row 443, columns A–G. Normalized signal sum, row 1474, Q99297. | supports | The reported log₂ difference for Odc2 was +2.354 for intermembrane space minus matrix in MR6. In the second wild-type block the intermembrane space reporter also gave the higher mean log₂ signal. All four values were available for each reporter in both backgrounds. |
| matrix-bna3 | DOI:10.1038/s44318-025-00486-1 Dataset EV1, 44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, MR6 IMS - MR6 Su9, row 245 and Normalized signal sum, row 929, P47039. | supports | The reported intermembrane space minus matrix log₂ difference for Bna3 was −7.417. All four matrix values were present in each wild-type series. Only one MR6 intermembrane space value was numerical. The other wild-type series lacked numerical values in that group. |
| matrix-lys4mock | PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245 txt.zip; PXD057245, txt/proteinGroups.txt line 1449, S2_WT_3, and txt/summary.txt. Compare Dataset EV1, Normalized signal sum, row 981, MR6 replicate 3. | context_only | The deposit lists an LFQ intensity of 92936 for Lys4 in the third MR6 mock run. The supplement marks that entry NA. The comparison between matrix and intermembrane space uses separate reporter columns. |
| matrix-odc2mock | PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245 txt.zip; PXD057245, txt/proteinGroups.txt line 2189, S1_WT_3, and txt/summary.txt. Compare Dataset EV1, Normalized signal sum, row 1474, WT replicate 3. | context_only | The search reports an LFQ intensity of 327710 for Odc2 in the third WT mock run. The corresponding entry is NA in the supplement. Both reporter series have numerical values for all four replicates. |
| matrix-runs | PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245; txt.zip, txt/summary.txt. Raw file and Experiment columns for 24 wild-type preparations. | supports | S2_WT_3 maps to the MR6_3 control and S1_WT_3 to WT_3. The matrix and intermembrane space files use M_WT for S2 and W_WT for S1. Four runs per reporter and control belong to each background. |
| matrix-peptides | PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245; txt.zip, txt/peptides.txt. Protein group 1245, sequence, start and end positions, uniqueness and identification type by experiment. | supports | All 49 Lys12 peptide rows are unique to P40495 in this search and agree with the reference sequence at the indicated positions. The group has MS/MS identifications in 22 of the 24 wild-type runs. The two exceptions, S1_WT_1 and S1_WT_2, are controls assigned by matching. |
| matrix-lys1 | DOI:10.1038/s44318-025-00486-1 Dataset EV1, 44318_2025_486_MOESM3_ESM.xlsx; MR6 IMS - MR6 Su9, row 467. MR6 Matrix - MR6 mock, row 364. Normalized signal sum, row 745, P38998. | context_only | The Lys1 log₂ difference is +3.975 for intermembrane space minus matrix (P = 0.0016) and −1.738 for matrix minus mock (P = 0.1373). These measurements cannot locate saccharopine cleavage or identify how substrate reaches Lys1. |
| matrix-synthases | DOI:10.1038/s44318-025-00486-1 Dataset EV1, 44318_2025_486_MOESM3_ESM.xlsx; Normalized signal sum, Lys20 and Lys21, rows 971 and 1372. The two MR6 comparison sheets. | context_only | Both synthases have intermembrane space signals. Neither has numerical wild-type matrix signals or a fitted contrast in either MR6 table. The missing entries do not identify the compartment where homocitrate synthesis occurs. |
| matrix-synthase-search | PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245; txt.zip, txt/proteinGroups.txt, lines 1436 and 2036. S1_WT_MATRIX identification type, WTIMS and MR6 control LFQ entries. Compare Dataset EV1, rows 971 and 1372. | context_only | The search identifies Lys21 by MS/MS in W303 matrix runs 1, 2 and 4. It assigns Lys20 by matching in all four. The supplement gives signals for Lys20 in WT IMS runs 3 and 4 and Lys21 in MR6 control 1 where the corresponding search LFQ values are zero. Identification and quantitative coverage differ. |
| matrix-redox | DOI:10.1038/s44318-025-00486-1 Dataset EV1, 44318_2025_486_MOESM3_ESM.xlsx; Normalized signal sum, Mdh3 and Gpd1, rows 462 and 1121. Both MR6 comparison sheets. | context_only | Both dehydrogenases have intermembrane space signals and lack numerical wild-type matrix entries. Neither has a fitted MR6 comparison in these tables. The assay did not measure peroxisomal NAD turnover or transfer to Lys1. |
| matrix-redox-search | PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245; txt.zip, txt/proteinGroups.txt, lines 686 and 1659. Compare S2_WT_2 and the matrix identification fields with Dataset EV1, rows 462 and 1121. | context_only | The MR6 control 2 LFQ value for Mdh3 is nonzero where the workbook has NA. Both Mdh3 and Gpd1 have MS/MS identifications in at least one wild-type matrix run despite missing quantitative values in the workbook. These observations do not establish matrix activity. |
| matrix-methods-version | PMID:40524011 https://doi.org/10.1038/s44318-025-00486-1; Methods, Analysis of mass spectrometry data, paragraphs 1, 2 and 4. Data availability. | context_only | The paper names MaxQuant 2.0.1.0, describes matching within replicate groups and reports limma contrasts and Benjamini–Hochberg adjustment. It associates Dataset 1 with PXD057245 and offers analysis scripts on request. The analysis used log₂ LFQ intensities. |
| matrix-workbook-labels | DOI:10.1038/s44318-025-00486-1 Dataset EV1, 44318_2025_486_MOESM3_ESM.xlsx; Description, rows 12–14, sample definitions in rows 18–29, and the header of each MR6 contrast. | context_only | The workbook calls the fields logFC and pvalue and identifies the limma comparison. The tables do not distinguish adjusted from unadjusted values in separate columns. The review reports the values as labeled. |
| matrix-search-version | PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245; txt.zip, txt/parameters.txt, lines 2, 28 and 39. | context_only | The archived parameter file reports version 2.6.4.0 with matching between runs and second peptides enabled. Its version differs from the Methods. The available files do not identify the cause of the discrepancy. |
| matrix-search-intensities | PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245; txt.zip, txt/proteinGroups.txt, line 1247. Four LFQ intensities per reporter and control in each wild-type series. Compare Dataset EV1, Normalized signal sum, row 848. | context_only | Each Lys12 matrix intensity exceeds every intermembrane space and control intensity within its background. The differences between mean log₂ intensities for intermembrane space and matrix are −2.478 in S2 and −1.891 in S1. The processed workbook gives −3.948 and −2.715 respectively. These calculations agree on direction and differ in magnitude. |
| lys1-shuttle-growth | PMID:28928432 PMC5605654, 41598_2017_11942_Fig3_HTML.jpg; Figure 3A and C, single and double deletions on glucose. Panel C, doubling times estimated from the bars. | supports | Without added lysine, the doubling times were about 105 minutes for wild type, 110 for gpd1Δ, 105 for mdh3Δ and 245 for the double deletion. Adding lysine brought the double deletion to about 95 minutes. The caption reports three measurements and standard errors. |
| lys1-shuttle-ratios | PMID:28928432; Results, paragraph reporting Figure 4B, starting with changes in redox state. Compare the first four bars. | supports | The cellular saccharopine to lysine ratios were 0.633 ± 0.03 for wild type, 1.07 ± 0.05 for mdh3Δ, 1.51 ± 0.02 for gpd1Δ and 51.4 ± 1.98 for the double deletion, all in units of 10⁻³. The authors used this substrate to product ratio as an indirect measure of redox balance. |
| lys1-shuttle-rescue | PMID:28928432 PMC5605654, 41598_2017_11942_Fig4_HTML.jpg; Figure 4B, C and E. Compare the bottom bar in B, the GPD1-GFP row in C and the two lower bars in E. | supports | With Gpd1-GFP the double deletion grew without added lysine and its saccharopine to lysine ratio fell to about 2–3 × 10⁻³. The last two bars in panel E concern loss of Pex3 or a C-terminal Lys1 tag. That panel has no Gpd1-GFP bar. |
| lys1-shuttle-tag | PMID:28928432; Figure 3B, D and E and legend. CP denotes control plasmid. Compare Figure 4B–C. | supports | The legend specifies GFP tags on the plasmid-encoded Gpd1 proteins. Gpd1-GFP supported growth of the double mutant without supplied lysine. The control plasmid and K245A fusion gave poor growth. The localization images used the gpd1 single deletion. |
| lys1-shuttle-background | PMID:37759694; Methods, S. cerevisiae strains, and Figure 5B legend. Compare the complements listed for the spot test. | supports | The authors assign the growth spot tests to BY4741 derivatives. They list DhPmp47, DhMdh3, DhGpd1-GFP and ScGpd1-GFP among the plasmid products. The oxidation and acylcarnitine measurements used other strain series. |
| lys1-shuttle-homologs | PMID:37759694 PMC10526880.1, biomolecules-13-01294-g005.jpg; Section 3.5 and Figure 5B, right-hand panels on glucose with and without lysine. Compare the legend for the GFP tags. | supports | The rows labeled with D. hansenii MDH3 or GPD1 showed improved growth without lysine in the S. cerevisiae double deletion. The S. cerevisiae GPD1 control also grew. Added lysine supported growth of the uncomplemented double deletion. |
| lys1-shuttle-genotypes | DOI:10.3390/biom13091294 biomolecules-13-01294-s001.zip; Table S2, pages 7–8 of biomolecules-2542382-supplementary.pdf, BY4741 rows for DhMDH3 and DhGPD1-GFP. | supports | The genotype column lists both gpd1 and mdh3 disruptions for the BY4741 derivatives with DhMDH3 or DhGPD1-GFP. The latter is a GFP fusion. These proteins come from D. hansenii. |
| lys1-shuttle-carrier | PMID:37759694 PMC10526880.1, biomolecules-13-01294-g005.jpg; Section 3.5 and Figure 5B, left-hand panels. Compare the third and fourth rows without lysine and the corresponding rows with lysine. | context_only | The row labeled as the double deletion with DhPMP47 grew better without lysine than the row labeled as the double deletion alone. The first and fifth rows both carry the label WT + DhPMP47. The panel reports growth. |
| lys1-shuttle-ambiguity | DOI:10.3390/biom13091294 biomolecules-13-01294-s001.zip; Table S2, pages 7–8, two BY4741 rows labeled as the gpd1 mdh3 double deletion with DhPMP47. Compare the strain and genotype columns. | context_only | The CTA1 promoter row lists both disruptions. The Tpi1 promoter row lists the gpd1 disruption and omits mdh3 from the genotype column despite the double-deletion label. The table does not resolve the precise strain used for the glucose panel. |
| lys1-shuttle-direction | PMID:37759694; Section 3.5, first paragraph, and Figure 5A, Lys1 and cofactor arrows. | context_only | The text calls the conversion of saccharopine to lysine a reduction. The diagram shows NAD⁺ entering the Lys1 step and NADH leaving it. It places Mdh3 and Gpd1 on a proposed return path and depicts saccharopine entering the peroxisome without naming a carrier. |
| lys1-shuttle-whole-cell | PMID:28928432; Methods on saccharopine and lysine analysis. Figure 4B and Results comparing the four strains. | supports | The study used HPLC-MS/MS on cell extracts. Dividing the reported double-deletion value 51.4 by 0.633 for wild type gives about 81.2. The reported ratios use the same units. The ratio cannot distinguish a rise in saccharopine from a fall in lysine or a combination of changes. |
| lys1-shuttle-signal-control | PMID:28928432 PMC5605654, Figure 3; Panels B, D and E. Compare the labels on the images with the legend. | supports | Growth without lysine was poor with the targeting-signal deletion in B and with K245A in E. The two GFP reporters in D both show puncta in cells lacking Gpd1. Growth in the double deletion and protein localization in the single deletion were measured separately. |
| lys1-shuttle-cleavage | PMID:17002315 Europe PMC indexed abstract; MED record, #/resultList/result/0/abstractText, opening kinetic comparison. | supports | The tagged yeast enzyme binds NAD before saccharopine in the biosynthetic direction. NADH binds first in the opposite direction. Together with RHEA:12441 this supports oxidative cleavage in the lysine pathway. The word reduction in section 3.5 of the 2023 paper is inconsistent with that cofactor direction. |
| lys1-shuttle-diagram | PMID:37759694 PMC10526880.1, biomolecules-13-01294-g005.jpg; Figure 5A. Follow the arrows at Lys1 and the membrane boundary. | context_only | The drawing places saccharopine on both sides of the peroxisomal membrane and connects the Lys1 step to NAD regeneration. The arrows are a model. The spot assay in B does not trace transport of saccharopine or the route followed by a nicotinamide cofactor. |
| lys1-shuttle-design | PMID:37759694; Methods on yeast backgrounds, sections 3.4–3.5 and the separate legends of Figures 4 and 5. | context_only | The Figure 4 legend specifies the CTA1 promoter for its complementation measurements. Figure 5 describes a glucose spot assay and lists the plasmid products. It does not identify which of the two DhPMP47 entries in Table S2 corresponds to its double-deletion row. |
| lys1-shuttle-panel | PMID:41683871 PMC12897880; Results on the organic acid and labeled metabolite mixtures, Figures 2 and 3. Discussion of Odc1 and Odc2 and reference 22. | context_only | The study tested Crc1, Ctp1, Oac1, Pet9 and Yhm2 in frog oocytes. The reference to Odc1 and Odc2 cites the earlier reconstitution study. Yhm2 uptake of several amino acids in this system does not identify an exchange partner for 2-oxoadipate in yeast. |
| lys1-shuttle-panel-substrates | PMID:41683871 PMC12897880 ijms-27-01450-s001.zip; ijms-4113875-supplementary.pdf, Table S1 on page 4 and Table S4 on page 6. | context_only | The defined mixture contains adipic acid and citric acid. The table lists neither 2-oxoadipate nor homocitrate. Adipate lacks the oxo group at carbon 2. The docking scores in Table S4 cannot supply a transport measurement for either missing substrate. |
| lys14-lys14gene | Entrez:851598; Entrezgene, Gene-track, Gene-ref locus and locus-tag, SGD database cross-reference and source organism. | supports | The S288C Gene record 851598 identifies LYS14 at YDR034C and links it to SGD:S000002441. |
| lys14-lys14protein | UniProtKB:P40971; #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/18 and #/uniProtKBCrossReferences/21. | supports | Reviewed entry P40971 version 187 names LYS14 (YDR034C) in S288C and links GeneID 851598 and SGD:S000002441. |
| lys14-lys1gene | Entrez:854852; Entrezgene, Gene-track, Gene-ref locus and locus-tag, SGD database cross-reference and source organism. | supports | The S288C Gene record 854852 identifies LYS1 at YIR034C and links it to SGD:S000001473. |
| lys14-lys1protein | UniProtKB:P38998; #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/26 and #/uniProtKBCrossReferences/29. | supports | Reviewed entry P38998 version 208 names LYS1 (YIR034C) in S288C and links GeneID 854852 and SGD:S000001473. |
| lys14-lys9gene | Entrez:855786; Entrezgene, Gene-track, Gene-ref locus and locus-tag, SGD database cross-reference and source organism. | supports | The S288C Gene record 855786 identifies LYS9 at YNR050C and links it to SGD:S000005333. |
| lys14-lys9protein | UniProtKB:P38999; #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/18 and #/uniProtKBCrossReferences/21. | supports | Reviewed entry P38999 version 195 names LYS9 (YNR050C) in S288C and links GeneID 855786 and SGD:S000005333. |
| lys14-lys2gene | Entrez:852412; Entrezgene, Gene-track, Gene-ref locus and locus-tag, SGD database cross-reference and source organism. | supports | The S288C Gene record 852412 identifies LYS2 at YBR115C and links it to SGD:S000000319. |
| lys14-lys2protein | UniProtKB:P07702; #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/21 and #/uniProtKBCrossReferences/24. | supports | Reviewed entry P07702 version 222 names LYS2 (YBR115C) in S288C and links GeneID 852412 and SGD:S000000319. |
| lys14-lys4gene | Entrez:851820; Entrezgene, Gene-track, Gene-ref locus and locus-tag, SGD database cross-reference and source organism. | supports | The S288C Gene record 851820 identifies LYS4 at YDR234W and links it to SGD:S000002642. |
| lys14-lys4protein | UniProtKB:P49367; #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/18 and #/uniProtKBCrossReferences/21. | supports | Reviewed entry P49367 version 199 names LYS4 (YDR234W) in S288C and links GeneID 851820 and SGD:S000002642. |
| lys14-lys20gene | Entrez:851346; Entrezgene, Gene-track, Gene-ref locus and locus-tag, SGD database cross-reference and source organism. | supports | The S288C Gene record 851346 identifies LYS20 at YDL182W and links it to SGD:S000002341. |
| lys14-lys20protein | UniProtKB:P48570; #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/18 and #/uniProtKBCrossReferences/21. | supports | Reviewed entry P48570 version 201 names LYS20 (YDL182W) in S288C and links GeneID 851346 and SGD:S000002341. |
| lys14-lys21gene | Entrez:851425; Entrezgene, Gene-track, Gene-ref locus and locus-tag, SGD database cross-reference and source organism. | supports | The S288C Gene record 851425 identifies LYS21 at YDL131W and links it to SGD:S000002289. |
| lys14-lys21protein | UniProtKB:Q12122; #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/17 and #/uniProtKBCrossReferences/20. | supports | Reviewed entry Q12122 version 205 names LYS21 (YDL131W) in S288C and links GeneID 851425 and SGD:S000002289. |
| lys14-lys12gene | Entrez:854714; Entrezgene, Gene-track, Gene-ref locus and locus-tag, SGD database cross-reference and source organism. | supports | The S288C Gene record 854714 identifies LYS12 at YIL094C and links it to SGD:S000001356. |
| lys14-lys12protein | UniProtKB:P40495; #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/17 and #/uniProtKBCrossReferences/20. | supports | Reviewed entry P40495 version 198 names LYS12 (YIL094C) in S288C and links GeneID 854714 and SGD:S000001356. |
| lys14-pex12gene | Entrez:855041; Entrezgene, Gene-track, Gene-ref locus and locus-tag, SGD database cross-reference and source organism. | supports | The S288C Gene record 855041 identifies PEX12 at YMR026C and links it to SGD:S000004628. |
| lys14-pex12protein | UniProtKB:Q04370; #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/18 and #/uniProtKBCrossReferences/21. | supports | Reviewed entry Q04370 version 186 names PEX12 (YMR026C) in S288C and links GeneID 855041 and SGD:S000004628. |
| lys14-segregation | PMID:6429126; Abstract, complementation, tetrad analysis and biochemical phenotypes of AU363, 7305d and 8201-7A. | supports | Three leaky auxotrophs formed a lys14 complementation group distinct from lys9. Both classes accumulated aminoadipate semialdehyde and showed little saccharopine reductase activity. The shared phenotype alone does not identify the structural gene. |
| lys14-rescue | PMID:3123231; Page 173, Table 2, entries 4–6 and the paragraph on reciprocal complementation. | supports | In the lys14 strain 12T2a, multicopy LYS9 restored glutamate-forming activity and improved growth. LYS14 on pFR3 also restored activity. The authors report that pFR3 failed to complement a lys9 mutation. The untransformed 12T2a comparison included uracil. |
| lys14-northern | PMID:3123231; Page 173, Figure 2A–D, lanes a, c, d and f, and interpretation of the LYS9 hybridization signal. | supports | The LYS9 transcript was much less abundant in lys14 strain 8903c than in wild type on minimal medium. LYS1 retained a strong signal in that mutant. The LYS1 signal was strong in lys9 cells grown with lysine and faint in lys9 lys14 cells under the same supplementation. |
| lys14-pool | PMID:3123231; Pages 172 and 174, semialdehyde pool assay and Table 3, rows 2, 4 and 8. Units are nmol per mg dry cells for the pool. | supports | After subtracting the supernatant signal, the estimated intracellular semialdehyde pool was 11 in lys9 strain 8964a but below 2 in wild type and in lys2 lys9 strain 8981a, all grown with lysine. This whole-cell assay does not locate the intermediate. |
| lys14-contrast | PMID:3123231; Page 174, Table 3, rows 4, 7 and 8. Last column, lysine-forming specific activity in µmol per hour per mg protein. | supports | With lysine present, lys9 cells gave 80 units of lysine-forming activity. The lys9 lys14 and lys2 lys9 double mutants each gave 2. The comparison connects the response to both LYS14 and the capacity to form the semialdehyde. |
| lys14-general | PMID:3123231; Page 174, Table 3, rows 1, 5 and 6, and discussion of general amino acid control below the table. | supports | Unsupplemented lys14 cells accumulated 68 nmol semialdehyde per mg dry cells and retained little glutamate-forming activity. Their lysine-forming activity exceeded wild type. The authors attribute the latter response to general amino acid control. |
| lys14-hybrid | PMID:7935367; Abstract, sequence of LYS14, N-terminal deletion and heterologous operator assay. | supports | The authors inferred a 790-residue activator. Deleting its N-terminal DNA-binding region abolished function. Fusing the remaining portion to a LexA DNA-binding domain supported activation at a LexA operator. The hybrid assay tests activation separately from native promoter recognition. |
| lys14-nuclear | PMID:10975256; Abstract, localization of the Lys14–GFP fusion under conditions with and without LYS expression. | supports | Lys14 fused to GFP localized to the nucleus even under conditions without LYS gene expression. Nuclear localization alone therefore does not establish transcriptional activation. |
| lys14-signal | PMID:10975256; Abstract, effects of substitutions in the three basic motifs downstream of the zinc cluster. | supports | Individual substitutions in each basic region partially impaired nuclear entry. Combined changes in all three regions excluded the reporter from the nucleus and impaired Lys14 function. |
| lys14-lys9sites | PMID:9701810; Pages 153–154, Figure 1B, experiments 1–6, and text on LYS9 promoter deletions. | supports | Removing either upstream region lowered expression measured as saccharopine dehydrogenase activity. Removing both caused a marked loss on all three media. The two individual deletions differed in their effects on minimal medium. |
| lys14-pbb53 | PMID:9701810; Page 154, Figure 2, experiment 1, LYS9 promoter fragment in pBB53 and the legend for the strains and media. | supports | In the hybrid CYC1–lacZ reporter with both LYS9 elements, the same high-lysine condition gave activities of 24 in the ura3 control, 4 in ura3 lys14 and 2890 in ura3 lys9. The lys2 comparison used less lysine. The readout is reporter activity. |
| lys14-lys1site | PMID:9701810; Page 155, Figure 3A–B, experiments 1–5, LYS1 promoter insert and variants. | supports | The LYS1 fragment in pBB58 gave reporter activities of 2990 on minimal medium and 142 with added lysine. Substitutions in the upstream element strongly impaired activation. The lys14 strain retained some expression, and altering the downstream motif left substantial activity. |
| lys14-gst | PMID:9701810; Pages 156–157, Figure 4A–C, lanes 1–6 and gel-shift methods for pLAF61, pME113 and pME114. | supports | Extracts containing GST fused to full-length Lys14 or its zinc-cluster region shifted the LYS1 and LYS9 probes. The short fusion lost detectable binding after C169Y or removal of residues 156–186. The initial text says 148–247 for the short fragment. The figure and construct list say 149–247. |
| lys14-gel | PMID:9701810; Pages 157–159, Figure 5, lanes 1–10 and Discussion on coinducer dependence. | supports | Added lysine did not abolish binding of the short GST fusion to either LYS9 element. Disrupting either of two core doublets in the second LYS9 element eliminated the shift. A change in the LYS1 element affected activation more strongly than binding. The authors leave direct coinducer binding unresolved. |
| lys14-lys2motif | PMID:12477798; Results on the promoter comparison in Figure 7 and Table 1, YBR115C. | context_only | The promoter analysis reports no predicted Lys14 site at LYS2. The microarray comparison gives a 1.57-fold increase in LYS2 RNA after PEX12 disruption. A motif search and a test of isolated promoter fragments have different scopes. |
| lys14-lysfbr20 | PMID:10103047; Page 167, Table 2, strains 02858a-2 and 02895a-2. Compare Figure 2 and the description of the feedback-resistant alleles. | supports | In strains lacking Lys21, adding lysine reduced glutamate-forming activity from 1.5 to 0.2 and lysine-forming activity from 5.3 to 1.4 with wild-type Lys20. With Lys20fbr2 the activities changed from 2.4 to 2.6 and from 14.3 to 13.6, respectively. |
| lys14-lysfbr21 | PMID:10103047; Page 167, Table 2, strains 02858a-1 and 02858d-3, with and without added lysine. | supports | In strains lacking Lys20, adding lysine reduced glutamate-forming activity from 1.3 to 0.1 and lysine-forming activity from 3.5 to 0.7 with wild-type Lys21. With Lys21fbr the activities changed from 1.3 to 1.8 and from 7.7 to 10.0. The lys20 disruption markers differ. |
| lys14-inference | PMID:10103047; Pages 168–169, interpretation of downstream enzyme activities and the sensitivity of the semialdehyde assay. | context_only | The authors propose that feedback inhibition limits the coinducer available to Lys14. Their assay was insufficiently sensitive to relate semialdehyde concentration directly to expression across the feedback-resistant strains. |
| lys14-peroxmodel | PMID:12477798; Data set 1, PEX12 disruption, and Discussion after the comparison of predicted promoter sites. | context_only | The authors propose that disrupted peroxisomal targeting raises the cytosolic availability of aminoadipate semialdehyde to Lys14 in the presence of lysine. The microarray analysis did not measure a compartment-specific pool or show movement of the intermediate. |
| lys14-peroxgrowth | PMID:12477798; Results on growth in lysine-deficient medium after the comparison of candidate targeting signals. | supports | Growth in lysine-deficient medium slowed by at most 10% after disruption of PEX5 or PEX12. The PEX7 mutant grew like wild type. This comparison constrains dependency on intact peroxisomes without identifying the location of individual reactions. |
| lys14-pex3paper | PMID:41612055; Pages 6–7 and 9, Figure 2c and e and discussion of PEX12 and PEX3 disruption. | context_only | The report includes Lys14 in its description of unchanged transcript and protein levels in acetate-grown pex3 cells. The authors distinguish this result from the proposed induction after PEX12 disruption. The underlying tables require separate checks of RNA and protein coverage. |
| lys14-pex3data | DOI:10.15698/mic2025.02.842; Supplementary Table S1, S1b row 3661, S1c row 4216 and S1d row 4215. Compare YDR034C and P40971 with the protein identifiers in S1a. | supports | For LYS14 the pex3 to wild-type RNA log₂ ratio is 0.0506221 with p = 0.648695. The corresponding protein value is blank. S1a row 2523 includes YDR034C-D, a different locus. These tables do not support a claim of unchanged Lys14 protein abundance. |
| lys14-pex3targets | DOI:10.15698/mic2025.02.842; Supplementary Table S1, S1b rows 861, 1290, 2467, 3921, 4235, 4714 and 4927. S1a rows 2549, 2936, 2959, 3034, 3626, 3715 and 3919. | supports | In acetate-grown BY4741 and its pex3 derivative, the reported p values for LYS1, LYS2, LYS4, LYS9, LYS12, LYS20 and LYS21 exceed 0.05 at both RNA and protein levels. The comparison differs from the glucose-grown PEX12 disruption experiment in genotype and medium. |
| lys14-reporters | PMID:9701810; Page 156, Table 1, column headers and footnotes a–c. Experimental procedures for pLAF91–93 and pLAF96–103. | supports | Synthetic upstream elements replaced the CYC1 element in a lacZ reporter. The three columns give activity for 12T7c on minimal medium, 12T7c with high lysine and 12T2a (lys14) with less lysine. The supplemented strains cannot isolate a genotype effect at fixed lysine. Units are nmol substrate hydrolyzed per minute per mg protein. |
| lys14-uaslys20 | PMID:9701810; Page 156, Table 1, LYS20 promoter rows and footnotes a–c. | supports | The LYS20 element in pLAF91 gave reporter activities of 2060, 104 and 35 in the three columns, respectively. The second element in pLAF92 gave 132, 29 and 24. |
| lys14-uaslys21 | PMID:9701810; Page 156, Table 1, LYS21 promoter rows and footnotes a–c. | supports | The LYS21 element in pLAF93 gave reporter activities of 1600, 71 and 10 in the three columns, respectively. The study tested one candidate element from this promoter. |
| lys14-uaslys2 | PMID:9701810; Page 156, Table 1, LYS2 promoter rows and footnotes a–c. | supports | The LYS2 element in pLAF97 gave reporter activities of 569, 60 and 24 in the three columns, respectively. The first and third elements in pLAF96 and pLAF98 gave 161 and 21 on unsupplemented medium. |
| lys14-uaslys4 | PMID:9701810; Page 156, Table 1, LYS4 promoter rows and footnotes a–c. | supports | The LYS4 element in pLAF101 gave reporter activities of 558, 68 and 30 in the three columns, respectively. None of the other four inserts in pLAF99, pLAF100, pLAF102 and pLAF103 exceeded 22 on unsupplemented medium. |
| lys14-pexseries | PMID:12477798; Methods, data set 1, and Results describing Figure 1 and Table 1. See the three comparison rows at the foot of Table 1. | supports | The reanalysis compared a PEX12 disruption strain with BY4743 during growth in synthetic complete medium containing lysine and glucose. Five named LYS transcripts rose more than twofold. The changes for LYS21, LYS2 and LYS5 were 1.64-, 1.57- and 1.17-fold, respectively. |
| lys14-pexlys9 | PMID:12477798; Table 1, YNR050C row, and Table 2, LYS9 row in the PEX12 column. | supports | In the glucose-grown PEX12 disruption strain, Table 1 reports 5.06 times as much LYS9 RNA as in the control. Table 2 gives 5.04 for the same comparison. |
| lys14-pexlys20 | PMID:12477798; Table 1, YDL182W row, and Table 2, LYS20 row in the PEX12 column. | supports | In the glucose-grown PEX12 disruption strain, Table 1 reports 3.96 times as much LYS20 RNA as in the control. Table 2 reports the same factor. |
| lys14-pexlys4 | PMID:12477798; Table 1, YDR234W row, and Table 2, LYS4 row in the PEX12 column. | supports | In the glucose-grown PEX12 disruption strain, Table 1 reports 2.99 times as much LYS4 RNA as in the control. Table 2 reports the same factor. |
| lys14-pexlys1 | PMID:12477798; Table 1, YIR034C row, and Table 2, LYS1 row in the PEX12 column. | supports | In the glucose-grown PEX12 disruption strain, Table 1 reports 2.56 times as much LYS1 RNA as in the control. Table 2 reports the same factor. |
| lys14-pexlys12 | PMID:12477798; Table 1, YIL094C row, and Table 2, LYS12 row in the PEX12 column. | supports | In the glucose-grown PEX12 disruption strain, Table 1 reports 2.47 times as much LYS12 RNA as in the control. Table 2 reports the same factor. |
| lys14-time-basis | PMID:3123231; Pages 173–174, Table 2 and Table 3, headings over the enzyme activity columns. Compare the wild-type rows on minimal medium. | context_only | The activity units use minutes in Table 2 and hours in Table 3. Both tables give 17 for the wild-type lysine-forming activity on minimal medium. The tabulated values support comparisons within each table. Their absolute scales should be kept separate. |
| lys14-strain | DOI:10.15698/mic2025.02.842; Supplementary PDF, Table S3, first three rows. Compare the PEX3 deletion with the separate plasmid complement. | supports | The study lists BY4741 as the wild type and a kanMX4 replacement of YDR329c in that background as the pex3 strain. The PEX3 complement is a separate entry. |
| lys14-series | PMID:40012703; Methods, strains and growth conditions, whole-cell proteome and transcriptome harvest and dimethyl labeling. | supports | The authors shifted glucose-grown cells twice into mineral medium with acetate and collected cells for both assays at an optical density of 0.5. They reversed the proteome labels for the second and third biological replicates. |
| lys14-other-locus | PMID:12477798; Table 2, YJL200C row and PEX12 column. Compare the five LYS genes enumerated in the Results for Figure 1. | context_only | The PEX12 column also reports a 2.74-fold change for YJL200C. The count of five concerns the LYS genes identified as a group in the Results. The additional RNA signal alone cannot locate a reaction or demonstrate activation by Lys14. |
| lys14-recessive | PMID:3131025; Europe PMC MED abstract, lys9 auxotrophs, diploid comparison and effect of increasing lysine. | context_only | The authors report higher levels of five biosynthetic enzymes in lys9 mutants than in isogenic controls. The effect was recessive and weakened at higher lysine. They proposed a possible repressor role. The phenotype alone cannot separate this hypothesis from regulation through an accumulating substrate. |
| lys14-joint-supplement | PMID:30102515; Results section 3.1 and Figure 1a–b legend. Dimethyl labeling experiment on glucose, three biological replicates per comparison. | context_only | The study compared BY4741 and W303 with and without arginine and lysine together. It reports lower abundance of seven proteins including Aco2 in both strains. The figure requires both the t test and Significance B to give p below 0.05. |
| lys14-by4741 | PMID:30102515 Table S-1; ac8b02557_si_002.xlsx, BY4741, rows 3, 7, 9–12 and 14, columns B–D and K–Q. | context_only | With arginine and lysine added, the protein ratios were 0.166 for Lys9 and 0.331 for Lys1. Aco2, Lys20, Lys12, Lys4 and Lys2 also decreased. Each of these seven single-protein groups met both significance criteria. |
| lys14-lys21-threshold | PMID:30102515 Table S-1; ac8b02557_si_002.xlsx, BY4741, row 159, YDL131W, columns K–Q. | context_only | The Lys21 group had a ratio of 0.612. Only Significance B met the threshold. The t test gave p = 0.157, so this row fails the joint criterion for the protein response. |
| lys14-w303 | PMID:30102515 Table S-2; ac8b02557_si_003.xlsx, W303, rows 3–8, columns B–D and K–Q. Identity check over rows 3–504. | context_only | Lys9 and Lys1 ratios were 0.139 and 0.278. Both passed the two thresholds, as did Lys20, Lys12, Lys4 and Lys2. No YJL200C or ACO2 entry was identifiable in the supplied W303 rows, so the Aco2 result in the text could not be verified from this table. |
| lys-carbon-glucose | PMID:11157958; Table 3, Lys156, Pro142, Leu158 and Val127. Results, section iii on acetyl-CoA compartmentation | supports | In CEN.PK113-7D on [1-¹³C]glucose, subtracting Pro142 from Lys156 gave 38.6% in batch and 31.7% in continuous culture for the acetyl-CoA C2 label. The corresponding Leu158 minus Val127 estimates were 39.9% and 33.0%. The authors reported no significant separation between the two estimates. |
| lys-carbon-carbon | PMID:11157958; Table 3, carbon assignments for Lys156 and Pro142 | supports | The authors assign carbons 2–5 of 2-oxoglutarate to both fragments. Lys156 also contains the carbon from acetyl-CoA C2. The subtraction depends on this shared precursor assignment and cannot distinguish Lys20 from Lys21. |
| lys-carbon-location | PMID:11157958; Table 3, Lys156, Pro142, Leu158 and Val127. Results, section iii on acetyl-CoA compartmentation | context_only | The authors tentatively assigned the lysine estimate to the nucleus on the basis of earlier protein localization. They grouped it with cytosolic acetyl-CoA in the flux model. This convention does not locate homocitrate formation or track its movement. |
| lys-carbon-acetate | PMID:12796305; Table 2, Lys156 and Pro142, footnotes b and c, reference 15 and p. 604 | supports | In CEN.PK113-7D the zero-acetate column reuses the glucose data of Gombert et al. With acetate carbon fractions of 0.04 and 0.46, the differences are 48.5 − 18.8 = 29.7% and 75.6 − 58.3 = 17.3%. Only 20% of the acetate was labeled in the latter comparison. Neither percentage quantifies the contribution of an isoenzyme. |
| lys-carbon-proxy | PMID:12796305; Table 2, Glu143 and Glu230 at an acetate carbon fraction of 0.04, and pp. 604 and 606 | supports | The mitochondrial comparison uses an average for glutamate carbons 3–5. Page 604 gives 4.3%, whereas the printed rows give (23.7 − 10.5) / 3 = 4.4%. This indirect estimate cannot resolve carbon 4 alone. Page 606 treats the lysine estimate as a joint cytoplasmic and nuclear signal. |
| lys-carbon-map | DOI:10.1016/j.meteno.2017.07.001; S. cerevisiae sheets in mmc6.xlsx, Sf, Sd and Sdmin, A131:C132, R130 and R131 | context_only | Both overall carbon maps assign acetyl-CoA carbons 1 and 2 to lysine carbons 1 and 2 and 2-oxoglutarate carbons 2–5 to lysine carbons 3–6. The model places 2-oxoglutarate in mitochondria in both alternatives. It combines multiple steps into one equation. |
| lys-carbon-loss | DOI:10.1016/j.meteno.2017.07.001; S. cerevisiae sheets in mmc6.xlsx, Sf, Sd and Sdmin, A131:C132, carbon transition column | context_only | The overall model assigns the first carbon of 2-oxoglutarate to CO₂ and the remaining four to lysine. This is a carbon balance across the pathway. The model does not isolate the Lys12 reaction or measure its gas release. |
| lys-carbon-lysine | DOI:10.1016/j.meteno.2017.07.001; mmc6.xlsx, all three S. cerevisiae sheets, B211, B289:D301 and J250:L262 | supports | The measured distributions for lysine carbons 2–6 and 1–6 are identical inputs to all three fits. The unlabeled fractions are 0.11123 and 0.10919, respectively. Column J contains separate simulations. These are whole-pathway readouts and do not locate the Lys1 reaction. |
| lys-carbon-fit | PMID:29188182; Localization constraints following Table 2 and the S. cerevisiae analysis of Figures 3 and 5 | context_only | The authors fixed the acetyl contribution to lysine as cytosolic in Sd, citing Gombert et al. They found similar simulated labeling of mitochondrial and cytosolic precursors under the glucose conditions tested. This comparison cannot identify a homocitrate transport step. |
| lys-carbon-fixed | DOI:10.1016/j.meteno.2017.07.001; mmc6.xlsx, S. cerevisiae sheets, A131:F132, substrate labels and basis column | context_only | The Sd sheet sets the cytosolic and mitochondrial acetyl-CoA contributions to 1 and 0. Sf and Sdmin leave the split variable. Neither equation represents a nuclear pool or a transfer to aconitase. |
| lys-carbon-split | DOI:10.1016/j.meteno.2017.07.001; Companion mmc5.xlsx, New yeast model, D1:F2 and A135:F136, R132 and R133. Compare Figure 3 | context_only | The paired lysine equations draw 72.1% of their acetyl-CoA from the cytosolic pool in Sf, 100% in Sd and 51.3% in Sdmin. The two entries sum to one within each solution. The values depend on the constraints and do not partition activity between Lys20 and Lys21. |
| lys-carbon-LYS20 | PMID:29188182; Table 2, lysine biosynthesis, LYS20 row and following model constraints | context_only | For LYS20, the curated S. cerevisiae column lists a cytosolic location. Both programs predict cytosolic localization. The authors constrain the acetyl-CoA source for lysine as a whole. They did not measure the location of this protein. |
| lys-carbon-LYS21 | PMID:29188182; Table 2, lysine biosynthesis, LYS21 row and following model constraints | context_only | For LYS21, the curated S. cerevisiae column marks the location as uncertain. Both programs predict cytosolic localization. The authors constrain the acetyl-CoA source for lysine as a whole. They did not measure the location of this protein. |
| lys-carbon-fluxes | PMID:29188182; Figure 3, S. cerevisiae, upper right and the ethanol and pentose phosphate branches. Compare mmc5.xlsx, D2:F2, I56:K56 and I22:K22. | supports | The three sums of squared residuals are 26.9, 33.6 and 38.5. The ethanol fluxes are 1.199, 1.237 and 1.265. The pentose phosphate values are 0.050, 0.089 and 0.122. All three sets match the same supplement. |
| lys-carbon-figure | PMID:29188182; Figure 5, top panel, acetyl-CoA, all three solutions. | context_only | The mitochondrial and cytosolic bars show similar simulated distributions for Sd and Sdmin. These are forward calculations of precursor labeling. The measured lysine distributions appear separately in the workbook. |
| lys-carbon-matching | PMID:12796305; Table 2, 0.04 acetate, Leu158 and Val127. Discussion on p. 606. | context_only | Applying the glucose paper’s subtraction to the acetate column gives 15.6 − 6.3 = 9.3%. The acetate paper reports about 9.2% using a pyruvate comparison and treats the leucine result as intermediate. Its mitochondrial estimate uses glutamate. |
| lys-mdh2-identity | UniProtKB:P22133; #/primaryAccession, #/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/21 and #/sequence | supports | The reviewed S288C entry identifies MDH2 as YOL126C, cross-referenced to SGD:S000005486. The protein has 377 residues. Its name describes a cytoplasmic isozyme without restricting every copy to the cytosol. |
| lys-mdh2-enzyme | UniProtKB:P22133; #/comments/1/reaction and #/uniProtKBCrossReferences/41 | context_only | The catalytic annotation links Mdh2 to RHEA:21432 through PROSITE rule PRU10004. The SGD cross-reference records a direct assay for NAD-dependent L-malate dehydrogenase activity. Neither annotation specifies the direction of flux in a peroxisome. |
| lys-mdh2-early | PMID:1986231; MED #/resultList/result/0/abstractText, purification and double disruption. | context_only | The authors purified a major nonmitochondrial malate dehydrogenase from acetate-grown yeast and identified MDH2 by mutant complementation. Some activity persisted without MDH1 and MDH2. Whole-cell activity cannot identify the peroxisomal catalyst. |
| lys-mdh2-skl | PMID:7673155; MED #/resultList/result/0/abstractText, terminal deletion and activity. | supports | Fractionation placed Mdh3 in peroxisomes. Removal of its terminal Ser-Lys-Leu sequence shifted the enzyme to the cytosol. The mislocalized forms retained catalytic activity. Thus localization and activity can change independently. |
| lys-mdh2-peptide | PMID:29568493; Methods on antibody design and Figure 4. Compare PMID 33177075, immunodetection. | supports | Antibody 3 targets the first 14 residues of Mdh2. The terminal cysteine of the immunogen was added for conjugation. In oleate-grown cells the band persisted after deletion of MDH1 or MDH3 and disappeared after deletion of MDH2. |
| lys-mdh2-tagshift | PMID:29568493; Figures 3 and 4, antibody 3, anti-mCherry and anti-GFP panels. | supports | The Mdh2 signal shifted with a fluorescent tag on Mdh2. GFP fusions to Mdh1 and Mdh3 retained the lower Mdh2 band. These comparisons support detection of Mdh2 in cells that also contain the other isozymes. |
| lys-mdh2-epitope | UniProtKB:P22133; #/sequence/value, residues 1–15 | supports | The first 14 residues match the Mdh2 portion of the antibody 3 immunogen. Residue 15 of the reference sequence is lysine. |
| lys-mdh2-gradient | PMID:33177075; Figure 3E, native Mdh2, Fox3 and Por1 rows. Methods on fractionation. | supports | After oleate induction, untagged Mdh2 was detectable with Fox3 in dense fractions 3–5 of the control gradient. This Mdh2 signal was lost in the mdh3 deletion, although Fox3 still marked the fractions. The result supports dependence on Mdh3. |
| lys-mdh2-light | PMID:33177075; Figure 3E, light fractions. Compare the marker and reporter profiles in Figure 1C–D. | supports | Most native Mdh2 signal remained in light fractions in control and mdh3 deletion cells. The separate Mdh2–GFP experiment recovered protein in the supernatant and in light fractions near the cytosolic marker Pgk1. |
| lys-mdh2-dual | PMID:33177075; Figure 1A–B and legend, promoter and exposure controls. | supports | N-terminal GFP–Mdh2 under the MDH2 promoter gave diffuse signal and puncta overlapping Pex3–mCherry in glucose and oleate. The glucose images used longer exposure. With a C-terminal tag the puncta disappeared in cells lacking Pex19. |
| lys-mdh2-protection | PMID:33177075; Figure 2A–B and legend, Mdh2–GFP, Fox3 and Por1. | supports | A fraction of C-terminally tagged Mdh2 resisted protease until detergent was added. Carbonate extracted the reporter from the pellet. The data support an internal pool and allow association with the membrane on its matrix side. |
| lys-mdh2-screen | PMID:33177075; Figure 3B, control, pex3, pex7, pex5 and mdh3 deletion rows. | supports | Loss of Pex5 or Mdh3 dispersed GFP–Mdh2 while Pnc1–mCherry retained puncta. Loss of Pex7 dispersed the Pnc1 marker but spared GFP–Mdh2 puncta. Loss of Pex3 dispersed both reporters. |
| lys-mdh2-pellet | PMID:33177075; Figure 3C–D, organelle pellet and density gradients. | supports | In cells lacking Pex5 or Mdh3, less GFP–Mdh2 was recovered with the organelles and the Fox3 peak. The protein remained detectable in the soluble fraction. These comparisons used the NOP1 promoter. |
| lys-mdh2-screen-tag | DOI:10.1242/jcs.244376; Table S2, rows 5 and 7–9, linked on supplement p. 5. | supports | YMS2868 carries NOP1-driven GFP–Mdh2. YMS2873 and YMS2876 carry the reporter with a PEX5 or MDH3 deletion, respectively. YMS2928 lists the Pnc1–mCherry marker with the N-terminal Mdh2 fusion. |
| lys-mdh2-induction | PMID:33177075; Figure 4A, 0, 140 and 330 minutes after galactose addition. | supports | Mdh2–mCherry formed puncta as GAL1-driven GFP–Mdh3 accumulated. The change supports targeting by Mdh3. The carbon source also changed in this experiment. |
| lys-mdh2-switch | PMID:33177075; Figure 4B–C, Mdh3 tag placement and enhanced targeting signal. | supports | Puncta were lost with GFP at the Mdh3 C terminus and reappeared when Mdh2–mCherry carried an enhanced type 1 targeting signal. The N-terminal and C-terminal Mdh3 constructs in panel B also differ in promoter. |
| lys-mdh2-pair | PMID:33177075; Figure 4D–E and Methods on the PJ69-4A two-hybrid assay. | supports | The Mdh3 binding-domain fusion gave a stronger reporter signal with the Mdh2 activation-domain fusion than the reverse pairing. The assay supports association. The modeled dimer does not determine the stoichiometry of the imported assembly. |
| lys-mdh2-site | UniProtKB:P32419; #/features, active site at position 187, and #/sequence/value | context_only | The S288C reference sequence has histidine at the annotated active site at position 187 and ends in Ser-Lys-Leu. This comparison checks the two distinct regions altered in the targeting experiments. |
| lys-mdh2-variant | DOI:10.1242/jcs.244376; Figure S2A–B on p. 3 and legend on p. 4. Compare Methods on colocalization in PMID 33177075. | supports | Over 90% of scored mCherry–Mdh3 puncta overlapped the Mdh2 reporter for both full-length Mdh3 and H187A. With the type 2 signal and deletion of the terminal SKL the bar was below 20%. The denominator was 200 Mdh3 puncta per strain over two repeats. |
| lys-mdh2-variant-id | DOI:10.1242/jcs.244376; Table S3, rows 14–16, linked on supplement p. 5. | supports | Plasmids pLDC36, pLDC39 and pLDC53 encode the full-length, targeting-signal replacement and H187A forms of mCherry–Mdh3. The table describes H187A as inactive. The colocalization assay did not measure turnover. |
| lys-mdh2-orientation | DOI:10.1242/jcs.244376; Figure S2A labels, S2B axis and legend, pp. 3–4. Compare PMID 33177075, colocalization methods. | context_only | The panel labels and Methods specify Mdh2–GFP. The opening of the S2A legend instead names GFP–Mdh2. The comparison supports targeting of a GFP fusion without resolving the tagged terminus. |
| lys-mdh2-direction | PMID:33177075; Discussion on Mdh2 and NAD recycling after Figure 5. Compare Figure 5B. | context_only | The authors propose that peroxisomal Mdh2 could reduce oxaloacetate to regenerate NAD during fatty acid oxidation. Figure 5B shows malate oxidation for the glyoxylate cycle. The two proposals use opposite directions. Neither establishes flux during lysine synthesis. |
| lys-mdh2-link | PMID:33177075; Figure 3E, native Mdh2 in mdh3 deletion cells, and Discussion on NAD recycling. | context_only | Deleting MDH3 also displaced the peroxisomal pool of Mdh2 after oleate induction. A phenotype after loss of MDH3 need not reflect the loss of Mdh3 catalysis alone. The localization experiment did not test the glucose-grown lysine mutants. |
| lys-mdh2-chem | RHEA:21434; Rhea release 142, rh:21432 rh:directionalReaction rh:21434 and the substrate and product sides of rh:21434. | context_only | The reductive direction of the malate dehydrogenase reaction consumes oxaloacetate, NADH and a proton and produces (S)-malate and NAD. The chemical direction alone does not specify an isozyme. |
| lys-mdh2-dense | PMID:33177075; Figure 3E, untagged Mdh2 and Fox3 blots, fractions 3–5 and 21–26, both gradients. | supports | The strongest dense Mdh2 band in the control is near fraction 3. Fox3 still peaks in the dense region after MDH3 deletion. Both gradients show strong Mdh2 signal across light fractions 21–26. The loss of the dense band is selective. |
| lys-mdh2-ab-deletion | PMID:29568493; Figure 3, antibody 3 blot and actin loading control. Compare the oleate and glucose controls with the mdh2 deletion. | supports | The marked Mdh2 band appears in the oleate control. It is undetectable in the mdh2 deletion and the glucose control under these conditions. A negative signal in glucose does not exclude a smaller pool. |
| lys-mdh2-ab-gfp | PMID:29568493; Figure 4, antibody 3 and anti-GFP blots. Compare the three deletions and the three fluorescent fusions. | supports | Only the Mdh2 fusion shifts the antibody 3 band. The unshifted band is retained with MDH1 or MDH3 deleted. This distinguishes Mdh2 from the other two isozymes that could enter the organelle fractions. |
| lys-mdh2-backgrounds | DOI:10.1242/jcs.244376; Table S2, TableS2.xlsx, rows 3, 5–8, 16, 21 and 22. Compare the strain description in Methods. | context_only | Row 3 labels a control S288C. The list distinguishes YMS3161 lacking MDH3 from YMS2876 with the deletion and a fusion. YMS3991 uses the MDH2 promoter. The two-hybrid strain is PJ69-4A. The general BY4741 description does not assign every experiment to a single background. |
| lys-mdh2-plasmids | DOI:10.1242/jcs.244376; Table S3, TableS3.xlsx, rows 10–16, plasmid names, fusion descriptions and uses. | supports | Rows 10–13 assign the two activation-domain and two binding-domain fusions. Rows 14–16 assign the mCherry constructs. In row 16 pLDC53 retains the type 1 targeting signal despite the H187A change. Its entry describes intended use in an import test. |
| lys-mdh2-reciprocal | PMID:33177075; Figure 4E, reciprocal combinations and the empty-domain controls. | supports | The Mdh3 binding-domain and Mdh2 activation-domain combination stands out above the control signal. The reciprocal combination is weak and some background is visible. The two orientations do not give equally strong evidence for association. |
| lys-mdh2-schematic | PMID:33177075; Figure 5B, peroxisomal malate and oxaloacetate in the proposed glyoxylate cycle. | context_only | The diagram routes malate toward oxaloacetate. Using Mdh2 to oxidize NADH would require the reverse reaction. The drawing supplies no measurement of either flux during lysine synthesis. |
| lys-mdh2-sequence | DOI:10.2210/pdb5zi4/pdb; PDB 5ZI4, SOURCE, DBREF1, DBREF2, SEQADV and SEQRES, chains A and B. Compare UniProtKB:P32419. | context_only | The structure deposit names MDH3 and SCKG_0552, expression in Escherichia coli and accession A0A250W9L1. After removal of the expression-tag Gly and Ser, all 343 residues of each chain match P32419. Sequence agreement allows the His187 comparison without establishing strain identity. |
| lys-mdh2-contacts | DOI:10.2210/pdb5zi4/pdb; PDB 5ZI4, REMARK 2 and coordinates for His187 NE2, oxaloacetate 401 O3 and NAD 402 O7N, chains A and B. | context_only | In the 2.10 Å model the distances from His187 NE2 to oxaloacetate O3 are 2.882 and 2.576 Å in A and B. The corresponding distances to NAD O7N are 2.787 and 3.172 Å. The deposited histidine lies near both ligands. These distances do not quantify residual activity of H187A. |
| lys-mdh2-glucose | PMID:28928432; Results on glucose growth and saccharopine, Figures 3 and 4B. Compare the Gpd1 K245A localization and growth controls with the double deletion. | context_only | The cellular saccharopine to lysine ratio rose about 81.2-fold in the double deletion (51.4 divided by 0.633). Gpd1 K245A–GFP produced puncta in the single deletion but failed to restore growth in the double deletion. These outcomes cannot establish Mdh2 localization or its contribution to NAD regeneration in those cells. |
| lys14-response-design | PMID:32181581; Results, description of the IDEA experiments and Table EV1. Methods, strain construction and microarray analysis. | context_only | The investigators inserted a synthetic promoter upstream of the coding sequence. They measured RNA after induction with β-estradiol. The processed dataset removes the common response to the induction system and sets time courses that fail the noise filter to zero. RNA changes can include indirect effects. |
| lys14-response-driver | DOI:10.15252/msb.20199174; Dataset EV1, row 2112, AAA–AAH. LYS14_SMY2083, P_ZEV series. | supports | In SMY2083 the processed LYS14 log2 change was 0 at baseline, 4.46 at 5 minutes and 6.66 at 10 minutes. It remained above 6 at the later observations through 90 minutes. The series measures induction of LYS14 RNA. It does not measure promoter occupancy by the protein. |
| lys14-response-deletion | PMID:24766815; GSE42526, final matrix, M and p-value for lys14-del-1-a and lys14-del-1-b, SCAB001039. Compare GPL11232 and GSM1106472–73. | context_only | The BY4742 deletion series used two cultures with the dye labels swapped against a common reference. The final lys14 deletion contrast gives M = −1.861 for LYS14. It belongs to the group with at most three significant expression changes under the study criteria. The matrix reports individual probe statistics. |
| lys14-response-background | PMID:24034837; Table 1 on page 5740. Experimental procedures, strains and culture conditions on page 5745. | context_only | The comparison used BY4741 and isogenic single deletions. The reference and the lys14, lys20 and lys21 deletion strains in Table 1 carry pRS426. The authors assayed cells growing exponentially in glucose minimal medium. |
| lys14-response-hcs | PMID:24034837; Page 5741, Table 2, Lys20 + Lys21 row and column labels. | supports | Mean combined homocitrate synthase activity was 10 ± 1 in wild type, 7 ± 1 in the lys21 deletion and 5 ± 0.4 in the lys14 deletion, in nmol/min/mg protein. The table reports standard deviations and has no lys20 deletion column. The combined assay does not assign the response to either promoter. |
| lys14-response-pools | PMID:24034837; Page 5741, Table 3, Lysfree, Lysprot and total lysine flux columns. Results on page 5742. | supports | Free lysine averaged 29, 10 and 20 nmol per 10⁸ cells in wild type, the lys20 deletion and the lys21 deletion, respectively. Protein lysine and growth rates did not differ significantly from wild type in these mutants. Total lysine flux estimates were 250, 242 and 248 nmol per 10⁸ cells per hour. |
| lys14-response-lys9 | PMID:24034837; Page 5741, Table 2, WT and lys14 deletion, Lys9 row and footnote a. | supports | Mean saccharopine reductase activity was 49 ± 3 in wild type and 6 ± 0.5 in the lys14 deletion, in nmol/min/mg protein. The table reports standard deviations and P &lt; 0.005 for this difference. This assay measures extract activity. |
| lys14-response-lys1 | PMID:24034837; Page 5741, Table 2, WT and lys14 deletion, Lys1 row. | supports | The Lys1 activities were 93 ± 8 in wild type and 94 ± 18 in the lys14 deletion, in nmol/min/mg protein. These are means and standard deviations. The table marks no significant difference for this comparison. |
| lys14-response-lys2 | PMID:24034837; Page 5741, Table 2, WT and lys14 deletion, Lys2 row and footnote d. | supports | Mean Lys2 activity fell from 2.7 ± 0.3 to 2.1 ± 0.4 nmol/min/mg protein in the lys14 deletion. The table gives standard deviations and P &lt; 0.01. The activity difference cannot establish which promoter sequence mediates regulation. |
| lys14-response-homocitrate | PMID:24034837; Figure 1 on page 5738 and the definition of the Lys branch on page 5739. | context_only | The diagram places Lys20 and Lys21 in the nucleus and shows homocitrate entering mitochondria through an unnamed carrier. The analysis assumes that nuclear and cytosolic concentrations are equal. It does not measure homocitrate movement or resolve the separate aconitase step. |
| lys14-response-transport | PMID:24034837; Page 5738, Figure 1, Odc1 and α-AAAT arrows. Page 5739, definition of the 2-oxoglutarate supply branch. | context_only | The diagram shows Odc1 exchanging mitochondrial 2-oxoadipate for cytosolic 2-oxoglutarate, followed by cytosolic transamination. The authors assume rapid equilibration of 2-oxoglutarate across compartments and use a whole-cell pool. The model does not test the exchange partner or locate transamination. |
| lys14-response-supply | PMID:24034837; Table 3 and Figure 4A, including the exclusion stated on page 5743. Table 4 and Discussion on page 5744. | context_only | The authors estimate a flux control coefficient of 1.1 for the entire 2-oxoglutarate supply branch and 0.41 for the lysine branch. They excluded the lys20 deletion from the supply elasticity fit. The analysis groups enzymes and transporters and cannot assign control to an individual carrier or synthase. |
| lys14-response-supply-pools | PMID:24034837; Page 5741, Table 3, WT and lys14 deletion, 2-OG and Lysfree columns. | context_only | The lys14 deletion had more intracellular 2-oxoglutarate than wild type (1.97 versus 0.89 nmol per 10⁸ cells) and less free lysine (4 versus 29 nmol per 10⁸ cells). These whole-cell pools do not measure substrate availability at either synthase. |
| lys14-response-lys1-induction | DOI:10.15252/msb.20199174; Dataset EV1, row 2110, columns AAA–AAH, LYS14_SMY2083, P_ZEV series. Compare LYS14 in row 2112. | supports | After LYS14 induction the processed log2 changes for LYS1 were 0.17, 3.80, 4.80 and 4.52 at 5, 15, 20 and 30 minutes, respectively. By 90 minutes the value was 1.70. Each value is relative to the start of this series. |
| lys14-response-lys1-loss | PMID:24766815; GSE42526, final matrix, row 2997 including the header. Columns 1084 and 1085, lys14-del-1-a and lys14-del-1-b. GPL11232 probe SCAB003073. | supports | The LYS1 probe for YIR034C has M = 0.387 in the lys14 deletion contrast. The reported p-value is 1.19552e-09. The reported contrast is relative to wild type in BY4742. This comparison uses a different strain and experimental design from the induction series. |
| lys14-response-lys9-induction | DOI:10.15252/msb.20199174; Dataset EV1, row 2118, columns AAA–AAH, LYS14_SMY2083, P_ZEV series. Compare LYS14 in row 2112. | supports | After LYS14 induction the processed log2 changes for LYS9 were 0.05, 4.52, 5.95 and 7.11 at 5, 15, 20 and 30 minutes, respectively. By 90 minutes the value was 3.67. Each value is relative to the start of this series. |
| lys14-response-lys9-loss | PMID:24766815; GSE42526, final matrix, row 5104 including the header. Columns 1084 and 1085, lys14-del-1-a and lys14-del-1-b. GPL11232 probe SCAB005250. | supports | The LYS9 probe for YNR050C has M = -0.942 in the lys14 deletion contrast. The p-value field reads 0 at the reported precision. The reported contrast is relative to wild type in BY4742. This comparison uses a different strain and experimental design from the induction series. |
| lys14-response-lys2-induction | DOI:10.15252/msb.20199174; Dataset EV1, row 2113, columns AAA–AAH, LYS14_SMY2083, P_ZEV series. Compare LYS14 in row 2112. | supports | After LYS14 induction the processed log2 changes for LYS2 were 0.00, 2.79, 3.86 and 3.84 at 5, 15, 20 and 30 minutes, respectively. By 90 minutes the value was 1.27. Each value is relative to the start of this series. |
| lys14-response-lys4-induction | DOI:10.15252/msb.20199174; Dataset EV1, row 2116, columns AAA–AAH, LYS14_SMY2083, P_ZEV series. Compare LYS14 in row 2112. | supports | After LYS14 induction the processed log2 changes for LYS4 were 0.00, 3.17, 4.00 and 3.94 at 5, 15, 20 and 30 minutes, respectively. By 90 minutes the value was 2.20. Each value is relative to the start of this series. |
| lys14-response-lys4-loss | PMID:24766815; GSE42526, final matrix, row 1230 including the header. Columns 1084 and 1085, lys14-del-1-a and lys14-del-1-b. GPL11232 probe SCAB001252. | supports | The LYS4 probe for YDR234W has M = -0.260 in the lys14 deletion contrast. The reported p-value is 0.000316579. The reported contrast is relative to wild type in BY4742. This comparison uses a different strain and experimental design from the induction series. |
| lys14-response-lys12-induction | DOI:10.15252/msb.20199174; Dataset EV1, row 2111, columns AAA–AAH, LYS14_SMY2083, P_ZEV series. Compare LYS14 in row 2112. | supports | After LYS14 induction the processed log2 changes for LYS12 were 0.11, 3.22, 4.78 and 4.84 at 5, 15, 20 and 30 minutes, respectively. By 90 minutes the value was 1.71. Each value is relative to the start of this series. |
| lys14-response-lys12-loss | PMID:24766815; GSE42526, final matrix, row 2879 including the header. Columns 1084 and 1085, lys14-del-1-a and lys14-del-1-b. GPL11232 probe SCAB002955. | supports | The LYS12 probe for YIL094C has M = 0.404 in the lys14 deletion contrast. The reported p-value is 8.86308e-09. The reported contrast is relative to wild type in BY4742. This comparison uses a different strain and experimental design from the induction series. |
| lys14-response-lys20-induction | DOI:10.15252/msb.20199174; Dataset EV1, row 2114, columns AAA–AAH, LYS14_SMY2083, P_ZEV series. Compare LYS14 in row 2112. | supports | After LYS14 induction the processed log2 changes for LYS20 were 0.00, 2.58, 3.12 and 3.10 at 5, 15, 20 and 30 minutes, respectively. By 90 minutes the value was 1.06. Each value is relative to the start of this series. |
| lys14-response-lys20-loss | PMID:24766815; GSE42526, final matrix, row 922 including the header. Columns 1084 and 1085, lys14-del-1-a and lys14-del-1-b. GPL11232 probe SCAB000936. | supports | The LYS20 probe for YDL182W has M = 0.950 in the lys14 deletion contrast. The reported p-value is 2.11608e-34. The reported contrast is relative to wild type in BY4742. This comparison uses a different strain and experimental design from the induction series. |
| lys14-response-lys21-induction | DOI:10.15252/msb.20199174; Dataset EV1, row 2115, columns AAA–AAH, LYS14_SMY2083, P_ZEV series. Compare LYS14 in row 2112. | supports | After LYS14 induction the processed log2 changes for LYS21 were 0.00, 1.41, 2.00 and 1.91 at 5, 15, 20 and 30 minutes, respectively. By 90 minutes the value was 1.11. Each value is relative to the start of this series. |
| lys14-response-lys21-loss | PMID:24766815; GSE42526, final matrix, row 869 including the header. Columns 1084 and 1085, lys14-del-1-a and lys14-del-1-b. GPL11232 probe SCAB000883. | supports | The LYS21 probe for YDL131W has M = 0.092 in the lys14 deletion contrast. The reported p-value is 0.437623. The reported contrast is relative to wild type in BY4742. This comparison uses a different strain and experimental design from the induction series. |
| lys14-check-genotype | https://pmc-oa-opendata.s3.amazonaws.com/PMC7076914.1/MSB-16-e9174-s002.xls; Table EV1, TableS1.txt, row 159, strain, genotype and class. | context_only | The row identifies SMY2083 as the strain with the inducible promoter at LYS14. The genotype places the inducible system upstream of the gene. The experiment changes expression and gives no measurement of the concentration or binding activity of Lys14 protein. |
| lys14-check-design | https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE142864&amp;targ=self&amp;form=text&amp;view=brief; GSE142864, title, series design, PubMed ID and platform identifiers. | context_only | The deposition links the time series to PMID 32181581 and describes sampling after induction. Two platforms contributed to this series. The eight samples named SMY2083_LYS14 are on GPL16244. Repeated time points in a single series do not establish biological replication. |
| lys14-check-platform | https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL16244&amp;targ=self&amp;form=text&amp;view=full; GPL16244, ID, ORF and GENE_SYMBOL, probes A_06_P2019, P4011, P1367, P2223, P6163, P3893, P1916 and P1863. | context_only | Each of the eight probes maps to the same systematic name as the corresponding S288C gene. The array distinguishes YDL182W (LYS20) from YDL131W (LYS21). The signal called LYS14 belongs to YDR034C. |
| lys14-check-zero | https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM4245391&amp;targ=self&amp;form=text&amp;view=full; SMY2083_LYS14_t0, channel sources, VALUE definition, A_06_P2019, A_06_P6163 and A_06_P1916. | context_only | At baseline the deposited sample/reference log2 ratios are −2.982 for LYS14, −2.252 for LYS9 and −0.071 for LYS20. The processed workbook starts all three at zero. The absolute values from the two representations are not interchangeable. |
| lys14-check-five | https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM4245392&amp;targ=self&amp;form=text&amp;view=full; SMY2083_LYS14_t5, A_06_P2019, A_06_P6163 and A_06_P1916. | context_only | At 5 minutes the ratios are 1.539 for LYS14, −2.027 for LYS9 and −0.074 for LYS20. Subtracting the respective starting values gives a large early increase in the regulator and much smaller changes in the two other transcripts. |
| lys14-check-ten | https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM4245393&amp;targ=self&amp;form=text&amp;view=full; SMY2083_LYS14_t10, A_06_P2019 and A_06_P1367. | context_only | The deposited LYS14 ratio reached 3.716 at 10 minutes. LYS2 remained at −0.414, close to its starting ratio of −0.326. These are sample/reference ratios at each time point. |
| lys14-check-fifteen | https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM4245394&amp;targ=self&amp;form=text&amp;view=full; SMY2083_LYS14_t15, A_06_P1367, A_06_P2223 and A_06_P3893. | context_only | At 15 minutes the ratios for LYS2, LYS4 and LYS12 are 2.303, 1.221 and 2.357. Each rose above its own baseline. LYS12 RNA gives no information about where the protein acts or which metabolite crosses the membrane. |
| lys14-check-twenty | https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM4245395&amp;targ=self&amp;form=text&amp;view=full; SMY2083_LYS14_t20, the seven downstream GPL16244 probes, compared with GSM4245391. | context_only | For all seven targets the change in log2 ratio at 20 minutes relative to zero exceeds 1.9. The smallest is about 2.02 for LYS21. These sample measurements and the filtered workbook represent the same experiments. |
| lys14-check-thirty | https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM4245396&amp;targ=self&amp;form=text&amp;view=full; SMY2083_LYS14_t30, A_06_P6163 and A_06_P3109. | context_only | LYS9 reached a sample/reference log2 ratio of 4.712, compared with −2.252 at baseline. The LYS5 probe instead gave 0.017 at 30 minutes. No LYS5 regulatory assignment follows from the filtered zeros. |
| lys14-check-late | https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM4245398&amp;targ=self&amp;form=text&amp;view=full; SMY2083_LYS14_t90, VALUE and data processing, A_06_P6163, A_06_P1916 and A_06_P1863. | context_only | At 90 minutes, the LYS9, LYS20 and LYS21 ratios were 1.329, 0.862 and 0.571. All three were below their 30-minute values. The response is time dependent. |
| lys14-check-knockout | https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE42526&amp;targ=self&amp;form=text&amp;view=brief; GSE42526, Summary and Overall design. Compare the common reference and biological replication with the M columns. | context_only | The series groups mutants by the number of significant expression changes. Its designation as nonresponsive permits as many as three. The deposited final contrast combines the two cultures. Individual small p-values alone are insufficient to reproduce that classification. |
| lys14-check-del-platform | https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL11232&amp;targ=self&amp;form=text&amp;view=full; GPL11232, SCAB001039, SCAB005250, SCAB000936, SCAB000883, SCAB003073, SCAB001252 and SCAB002955. | context_only | The platform links each probe to a single systematic name and SGD ID across duplicate features. SCAB005250 corresponds to YNR050C, SCAB000936 to YDL182W and SCAB000883 to YDL131W. Spots on one array are technical observations. |
| lys14-check-del-a | https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM1106472&amp;targ=self&amp;form=text&amp;view=full; lys14-del-1-a, channel annotations, VALUE and INV_VALUE definitions. Features 3615, 3746, 10502 and 10668. | context_only | The deletion sample is Cy3. VALUE reports log2(Cy3/Cy5). The LYS9 features are about −1.12 and −1.20, and the LYS20 features about 0.70 and 0.64. Using the inverse column would reverse both signs. |
| lys14-check-del-b | https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM1106473&amp;targ=self&amp;form=text&amp;view=full; lys14-del-1-b, channel annotations, VALUE definition. Features 3615, 3746, 10502 and 10668. | context_only | The second deletion sample is Cy5 and VALUE reports log2(Cy5/Cy3). Both LYS9 spots remain negative and both LYS20 spots positive. The dye swap preserves the direction of both contrasts. |
| lys14-check-medium | https://ftp.ncbi.nlm.nih.gov/geo/series/GSE42nnn/GSE42526/suppl/GSE42526_protocols.txt.gz; GSE42526 protocols, Yeast growth for expression profiling in Tecan platereader and yeast-deleteome growth entries. | context_only | The deletion samples use the plate-reader protocol. Both this and the growth protocol for the reference describe synthetic complete medium. Neither reproduces the inducible SMY2083 comparison or the glucose minimal medium used for the BY4741 activity measurements. |
| lys14-check-lys2-genotype | https://genomes.atcc.org/genomes/425b836b9aa34d41; ATCC 201389, Strain Alias and Genotype rows. Compare the BY4742 annotation in both deletion samples. | context_only | The BY4742 reference genotype includes lys2delta0. The deposition does not document restoration of LYS2 in these samples. A value for SCAB000379 cannot establish the regulation of an intact LYS2 locus here. The separate SMY2083 time series and BY4741 activity assay remain informative. |
| lys14-check-ctp1 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10855732/fullTextXML; PMC10855732, sections 2.1–2.5 and 4.1–4.2. | context_only | The CTP1 and YHM2 study followed growth, carbon use and carrier RNA levels in glucose or ethanol. It does not measure Odc-mediated 2-oxoadipate transport, homocitrate delivery or a counter-substrate for lysine biosynthesis. |
| lys4-iron-IBA57 | UniProtKB:P47158 https://rest.uniprot.org/uniprotkb/P47158.json; #/genes/0, #/organism/taxonId and #/uniProtKBCrossReferences/19 | supports | The reviewed S288C entry UniProtKB:P47158 identifies IBA57 at YJR122W and links it to SGD:S000003883 in taxon 559292. The entry also names CAF17. The reference sequence does not identify the strain used in the depletion experiment. |
| lys4-iron-ISA1 | UniProtKB:Q07821 https://rest.uniprot.org/uniprotkb/Q07821.json; #/genes/0, #/organism/taxonId and #/uniProtKBCrossReferences/18 | supports | The reviewed S288C entry UniProtKB:Q07821 identifies ISA1 at YLL027W and links it to SGD:S000003950 in taxon 559292. The reference sequence does not identify the strain used in the depletion experiment. |
| lys4-iron-ISA2 | UniProtKB:Q12425 https://rest.uniprot.org/uniprotkb/Q12425.json; #/genes/0, #/organism/taxonId and #/uniProtKBCrossReferences/19 | supports | The reviewed S288C entry UniProtKB:Q12425 identifies ISA2 at YPR067W and links it to SGD:S000006271 in taxon 559292. The reference sequence does not identify the strain used in the depletion experiment. |
| lys4-iron-lys | UniProtKB:P49367 https://rest.uniprot.org/uniprotkb/P49367.json; #/genes/0 and #/uniProtKBCrossReferences/21 | supports | The S288C entry maps LYS4 at YDR234W to SGD:S000002642. This reference identifier represents the protein to which the yeast reporter is assigned. |
| lys4-iron-aco | UniProtKB:P19414 https://rest.uniprot.org/uniprotkb/P19414.json; #/genes/0 and #/uniProtKBCrossReferences/22 | supports | The S288C entry maps ACO1 at YLR304C to SGD:S000004295. Aco2 is a separate protein. |
| lys4-iron-rescue | PMID:18086897 https://pmc.ncbi.nlm.nih.gov/articles/PMC2258791/; Results on lysine and glutamate prototrophy, Table 2 and Figure 1A | supports | The authors identify CAF17 at YJR122W as IBA57. The deletion strain required both lysine and glutamate. Plasmid expression of IBA57 restored growth when either supplement was omitted in air. This phenotype cannot distinguish the affected enzymes. |
| lys4-iron-myc | PMID:18086897 https://pmc.ncbi.nlm.nih.gov/articles/PMC2258791/; Figure 1C–D and Results on Iba57 localization | supports | The W303-1A derivative expressing C-terminally Myc-tagged Iba57 under galactose control grew without added lysine and glutamate. Iba57-Myc appeared with Mge1 in mitochondria. Pgk1 marked the postmitochondrial fraction. |
| lys4-iron-protect | PMID:18086897 https://pmc.ncbi.nlm.nih.gov/articles/PMC2258791/; Figure 1E–F, protease protection and separation of the mitochondrial extract | supports | Iba57-Myc resisted protease after swelling exposed Cyb2. Detergent made it accessible. Iba57-Myc partitioned with soluble Mge1 in the supernatant, while the membrane marker Tim44 remained in the pellet. |
| lys4-iron-depletion | PMID:18086897 https://pmc.ncbi.nlm.nih.gov/articles/PMC2258791/; Results on aconitase maturation, Figure 2A–B and accompanying text | supports | Glucose repressed the replacement promoter. The Myc signal fell below detection. The authors report mitochondrial DNA retention during depletion and loss in the deletion strain. Aconitase activity in both depleted extracts was below one third of wild type. |
| lys4-iron-aco55 | PMID:18086897 https://pmc.ncbi.nlm.nih.gov/articles/PMC2258791/; Figure 2C, immunoprecipitation of Aco1 in W303-1A and derivatives | supports | The Aco1 precipitate from depleted Gal-IBA57 cells contained less iron-55 than wild type. The Aco1 blot remained comparable and the aco1 deletion control gave little signal. The measurement follows incorporation of iron into Aco1 without distinguishing its metabolic substrates. |
| lys4-iron-epr | PMID:18086897 https://pmc.ncbi.nlm.nih.gov/articles/PMC2258791/; Figure 2F and Results, mitochondrial EPR after oxidation | supports | The authors assign the oxidation signal near g = 2.03 to the [3Fe–4S]⁺ species of aconitase. The signal was much smaller after Iba57 depletion and absent from the aco1 deletion control. Oxidation changes the cluster before measurement. |
| lys4-iron-pellet | PMID:18086897 https://pmc.ncbi.nlm.nih.gov/articles/PMC2258791/; Figure 2C–E, total extracts, isolated mitochondria and sedimentation | supports | Aco1 accumulated in mitochondria isolated from the iba57 deletion strain even though the whole-cell blot showed no increase. Much of the mitochondrial protein sedimented after lysis. Abundance in that fraction is an unreliable measure of active enzyme. |
| lys4-iron-lysHA | PMID:18086897 https://pmc.ncbi.nlm.nih.gov/articles/PMC2258791/; Plasmids and Figure 3 legend, p426LYS4-HA | supports | The plasmid expressed a C-terminally HA-tagged Lys4 reporter in yeast. Anti-HA beads recovered the reporter for iron-55 counting. The blot compares Lys4-HA with Por1 in the same series. |
| lys4-iron-lys55 | PMID:18086897 https://pmc.ncbi.nlm.nih.gov/articles/PMC2258791/; Figure 3, glucose bars for wild type, Gal-IBA57 and Gal-IBA57-Myc | supports | The wild-type glucose bar is near 21 pmol iron-55 per gram of cells. Both conditional strains lie near 2 or below on glucose. The authors report little change in reporter abundance during depletion. The near-background deletion signal accompanies a much weaker Lys4-HA band. |
| lys4-iron-noContact | PMID:18086897 https://pmc.ncbi.nlm.nih.gov/articles/PMC2258791/; Results on interaction with the Isa proteins, paragraph preceding Figure 7C | context_only | The authors report that anti-aconitase antibodies did not recover Iba57-Myc in their tests. They do not show the underlying data. The maturation phenotype does not by itself show direct contact with Aco1. |
| lys4-iron-activity | PMID:21987576 https://doi.org/10.1074/jbc.M111.296152; Figure 3A and legend, Lys4 activity divided by malate dehydrogenase activity | supports | The mitochondrial assay used yeast overproducing C-terminally tagged Lys4-HA. Activity relative to malate dehydrogenase was about 0.33 in wild type, 0.08 after Isa1 depletion and 0.05 after Isa2 depletion. It does not measure forward flux through intact cells. |
| lys4-iron-growth | PMID:21987576 https://doi.org/10.1074/jbc.M111.296152; Figure 3B, SD lacking lysine, both oxygen conditions | context_only | Extra Lys4 did not restore the growth of the isa1 isa2 double deletion strain without lysine in either oxygen condition. The growth test cannot assign the defect to Lys4 alone. |
| lys4-iron-isa1lys | PMID:21987576 https://doi.org/10.1074/jbc.M111.296152; Figure 3C, WT, G-ISA1 and empty-vector WT controls | supports | Iron-55 recovered with Lys4-HA fell from approximately 15 to 3–4 pmol per gram of cells between galactose and glucose in Gal-ISA1. Wild type rose from about 20 to 34. The glucose control lacking the reporter was near background. |
| lys4-iron-isa2lys | PMID:21987576 https://doi.org/10.1074/jbc.M111.296152; Figure 3C, G-ISA2, WT and empty-vector WT controls | supports | Iron-55 associated with Lys4-HA fell from approximately 37 to 4–5 pmol per gram of cells between galactose and glucose in Gal-ISA2. The wild-type glucose bar was about 34 and the empty-vector bar was below 1. |
| lys4-iron-isa1aco | PMID:21987576 https://doi.org/10.1074/jbc.M111.296152; Figure 3D, WT, G-ISA1 and aco1 deletion control | supports | Iron-55 incorporation into Aco1 in Gal-ISA1 fell from about 14 to 4 pmol per gram of cells between galactose and glucose. The wild-type glucose bar was near 17, compared with about 2 in the aco1 deletion. |
| lys4-iron-isa2aco | PMID:21987576 https://doi.org/10.1074/jbc.M111.296152; Figure 3D, WT, G-ISA2 and aco1 deletion control | supports | Iron-55 incorporation into Aco1 in Gal-ISA2 fell from about 10–11 to 3–4 pmol per gram of cells between galactose and glucose. The wild-type glucose bar was near 17. The aco1 deletion gave a residual signal near 2. |
| lys4-iron-correction | PMID:29079644 https://pmc.ncbi.nlm.nih.gov/articles/PMC5663896/; Correction text, errors in Figure 3E and replacement panel marked Fig. 3E | supports | The authors replaced mixed-up Lys4-HA blots and the wrong Isa2 blot for Gal-ISA2. They identify separate errors in Figures 2E and 7B. This correction belongs to the original experiment. |
| lys4-iron-ctl1 | PMID:29079644 https://pmc.ncbi.nlm.nih.gov/articles/PMC5663896/; Replacement Figure 3E, G-ISA1 pair, Gal and Glc columns | supports | The Isa1 signal declined on glucose. Aco1, Lys4-HA and Por1 remained visible. The image does not provide normalized concentrations for these proteins. |
| lys4-iron-ctl2 | PMID:29079644 https://pmc.ncbi.nlm.nih.gov/articles/PMC5663896/; Replacement Figure 3E, G-ISA2 pair, Gal and Glc columns | supports | The Isa2 signal declined on glucose. The corrected panel retains bands for Aco1, Lys4-HA and Por1 in both lanes. The blot alone cannot quantify cluster occupancy. |
| lys4-iron-matrix | PMID:15166213 https://pubmed.ncbi.nlm.nih.gov/15166213/; Abstract, localization of Lys4 relative to Sod1 | supports | The authors report Lys4 in the mitochondrial matrix and distinguish it from the cytosolic and intermembrane space pools of Sod1. The abstract does not trace homocitrate across either mitochondrial membrane. |
| lys4-iron-matrix-fraction | PMID:18086897 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b45b/2258791/dae54f4ba78c/zmb0050873450001.jpg; Figure 1D–F, fractionation and protease protection. | context_only | The Iba57-Myc band survives swelling with protease and partitions with Mge1 after lysis. This locates a tagged factor without tracing homocitrate. |
| lys4-iron-oxidation | PMID:18086897 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b45b/2258791/73ed5163158d/zmb0050873450002.jpg; Figure 2C–F, labeling, pellet and oxidation controls. | context_only | The Aco1 signal in the pellet is strong in mitochondria from the deletion strain. The oxidized cluster signal drops. The amount of protein in a mitochondrial preparation does not measure catalytic competence. |
| lys4-iron-contrast | PMID:18086897 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b45b/2258791/088850049669/zmb0050873450003.jpg; Figure 3, glucose and galactose series. | context_only | The Results describe a fivefold decrease. The glucose bars for the two conditional strains are near 2 or below against about 21 in wild type. The within-strain galactose baselines differ. Report the comparison directly without assigning the same fold change to every contrast. |
| lys4-iron-replaced | PMID:29079644 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3519/5663896/c8df2495d0be/zbc0431777510002.jpg; Replacement Figure 3E, Isa1 and Isa2 pairs. | context_only | The corrected panel shows Lys4-HA, Aco1 and Por1 bands in both glucose lanes. The Isa1 and Isa2 bands become weak or undetectable. The replacement controls belong to the same experiment as the activity and iron plots. |
| lysine-malate-model | PMID:28928432 https://pubmed.ncbi.nlm.nih.gov/28928432/; Figure 1A and B, compartment boundary and upper malate pair. | supports | The proposed cycle uses Mdh3 to reduce peroxisomal oxaloacetate. Malate leaves the peroxisome. In the cytosol Mdh2 oxidizes malate with NAD, and oxaloacetate returns. The figure connects Lys1 to a generic redox pair and depicts exchange of metabolites across the membrane. |
| lysine-malate-condition | PMID:28928432 https://pubmed.ncbi.nlm.nih.gov/28928432/; Figure 3A and C, Figure 4B and Discussion comparing glucose and oleate. | context_only | On glucose without added lysine, loss of both Mdh3 and Gpd1 slowed growth and raised the saccharopine to lysine ratio. The authors discuss Mdh2 induction on oleate. The glucose comparison does not measure flux through cytosolic Mdh2. |
| lysine-malate-redox | RHEA:21433 https://www.rhea-db.org/rhea/21433; Rhea 142, rh:21432 rh:directionalReaction rh:21433, rh:substrates rh:21432_L and rh:products rh:21432_R. | supports | Direction 21433 oxidizes (S)-malate with NAD to oxaloacetate, NADH and a hydron. It reverses all five terms of 21434. The two equations balance separately. In the proposed cycle the cofactors are in different compartments. |
| lysine-malate-15589 | RHEA:21433 https://www.rhea-db.org/rhea/21433; Rhea 142 RDF, rh:21433 rh:substrates rh:21432_L, rh:contains1 rh:Participant_21432_compound_3953, rh:compound rh:Compound_3953, rh:chebi CHEBI:15589. | supports | The substrates side contains one (S)-malate(2-) (CHEBI:15589). Its formula is C4H4O5 and its charge is -2. |
| lysine-malate-57540 | RHEA:21433 https://www.rhea-db.org/rhea/21433; Rhea 142 RDF, rh:21433 rh:substrates rh:21432_L, rh:contains1 rh:Participant_21432_compound_3484, rh:compound rh:Compound_3484, rh:chebi CHEBI:57540. | supports | The substrates side contains one NAD(1-) (CHEBI:57540). Its formula is C21H26N7O14P2 and its charge is -1. |
| lysine-malate-16452 | RHEA:21433 https://www.rhea-db.org/rhea/21433; Rhea 142 RDF, rh:21433 rh:products rh:21432_R, rh:contains1 rh:Participant_21432_compound_5219, rh:compound rh:Compound_5219, rh:chebi CHEBI:16452. | supports | The products side contains one oxaloacetate(2-) (CHEBI:16452). Its formula is C4H2O5 and its charge is -2. |
| lysine-malate-57945 | RHEA:21433 https://www.rhea-db.org/rhea/21433; Rhea 142 RDF, rh:21433 rh:products rh:21432_R, rh:contains1 rh:Participant_21432_compound_1650, rh:compound rh:Compound_1650, rh:chebi CHEBI:57945. | supports | The products side contains one NADH(2-) (CHEBI:57945). Its formula is C21H27N7O14P2 and its charge is -2. |
| lysine-malate-15378 | RHEA:21433 https://www.rhea-db.org/rhea/21433; Rhea 142 RDF, rh:21433 rh:products rh:21432_R, rh:contains1 rh:Participant_21432_compound_3249, rh:compound rh:Compound_3249, rh:chebi CHEBI:15378. | supports | The products side contains one hydron (CHEBI:15378). Its formula is H and its charge is +1. |
| lysine-malate-enzyme | UniProtKB:P22133 https://rest.uniprot.org/uniprotkb/P22133.json; #/comments/1/reaction and #/uniProtKBCrossReferences/21 and /41. | supports | The S288C entry links MDH2 to SGD:S000005486 and the reversible malate reaction 21432. The catalytic annotation uses rule PRU10004. The separate SGD annotation of NAD-dependent malate dehydrogenase activity cites a direct assay in PMID 1986231. |
| lysine-malate-activity | PMID:1986231 https://europepmc.org/article/MED/1986231; MED abstract, purification, complementation and disruptions. | supports | The authors isolated a major nonmitochondrial malate dehydrogenase from acetate-grown yeast and identified MDH2 through complementation. This establishes enzyme identity without measuring malate oxidation during lysine synthesis. |
| lysine-malate-pool | PMID:33177075 https://pmc.ncbi.nlm.nih.gov/articles/PMC7758625/; Figure 3E and Figure 1C–D, fractionation and the Pgk1 control. | supports | Native Mdh2 persisted in light fractions when loss of Mdh3 eliminated its peroxisomal peak. Mdh2–GFP also appeared in the soluble fraction. These measurements support a cytosolic pool alongside the peroxisomal pool. |
| lysine-malate-channels | PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/; Page 6, Figure 5A–B and Results on the malate and oxaloacetate shuttle. | context_only | Removing Pex11 lowered oleate oxidation in the absence of Gpd1 but made little difference in the absence of Mdh3. Expression of D. hansenii Pmp47 restored oxidation in the pex11 pex25 double deletion. The assay reports fatty acid oxidation and does not trace either dicarboxylate. |
| lysine-malate-isoform | PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/; Figure 1A legend, introduction on the two NAD shuttles and repeated Figure 1A text on p. 9. | context_only | The Figure 1A legend on p. 2 pairs Mdh3 with Mdh1. The introduction and the repeated Figure 1A text on p. 9 pair Mdh3 with Mdh2. The deletion and rescue experiments in Figure 5 do not identify the cytosolic isozyme. |
| lysine-malate-degrade | PMID:1324938 https://pubmed.ncbi.nlm.nih.gov/1324938/; MED abstract, transfer from acetate to glucose and the deletion of residues 1–12. | supports | The authors report a 25-fold increase in Mdh2 turnover after a shift from acetate to glucose. Removal of the first 12 residues reduced susceptibility to degradation. The turnover comparison concerns protein stability. |
| lysine-malate-phosphorylation | PMID:7986072 https://pubmed.ncbi.nlm.nih.gov/7986072/; MED abstract, comparison of S12A and S12D. | supports | The S12D protein underwent phosphorylation and inactivation without rapid degradation. S12A had little effect on glucose-induced phosphorylation and degradation. Loss of catalytic activity and removal of protein are separable responses. |
| lysine-malate-kinetics | PMID:12730240 https://pubmed.ncbi.nlm.nih.gov/12730240/; MED abstract, minimal medium complementation and comparison of purified enzymes. | supports | Purified Mdh2 and the variant lacking 12 N-terminal residues had similar kinetic properties. The truncated form failed to restore growth on minimal ethanol or acetate medium in the deletion strain. The study does not measure NAD supply to Lys1. |
| lysine-malate-proline | PMID:29122887 https://pmc.ncbi.nlm.nih.gov/articles/PMC5766948/; Figure 2A–B, lanes 2–9 and 10–17 and legend for the reference normalization. | supports | During the ethanol to glucose shift, the tagged protein beginning with proline declined rapidly in wild type and more slowly in the gid2 deletion. The serine replacement was more stable. The common reference for the plot was the initial serine variant in the deletion strain. |
| lysine-malate-tag | PMID:29122887 https://pmc.ncbi.nlm.nih.gov/articles/PMC5766948/; Results on Mdh2 chases and Figures 2 and 4, test protein labels and legends. | supports | The test proteins carry a C-terminal triple FLAG tag. The mature N-terminal proline was retained or replaced with serine. The reference reporter and the tagged Mdh2 species were followed separately. |
| lysine-malate-chase | PMID:29122887 https://pmc.ncbi.nlm.nih.gov/articles/PMC5766948/; Figure 4A–B, panels comparing tetracycline and cycloheximide chases. | supports | The proline form declined more slowly with global translation inhibition than with selective repression of reporter synthesis. The serine form remained relatively stable. The chases follow tagged proteins in whole cells. |
| lysine-malate-report | PMID:33288721 https://pmc-oa-opendata.s3.amazonaws.com/PMC7768684.1/PMC7768684.1.xml; Table 1, yeast growth methods and Figure 4C with accompanying Results. | supports | In BY4741 derivatives shifted to glucose after 19 hours on ethanol, the authors report about a 5.7-fold decrease in Mdh2 protein over two hours. Loss of Gid4 or the Gid2 K365A substitution attenuated the decline. The assay measured whole-cell abundance. |
| lysine-malate-recount | PMID:33288721 https://pmc-oa-opendata.s3.amazonaws.com/PMC7768684.1/PMC7768684.1.xml; Dataset S2, Supp Table 2, MDH2 row 556, protein group P22133. Compare E/O/S, H/V/AD, L/Z/AH and B/P/AG. | supports | Wild-type mean log₂ intensities were 21.259 on ethanol, 19.864 at 30 minutes and 18.779 at two hours after return to glucose. The separate glucose control averaged 17.580. The ethanol to two-hour ratio from the triplicate means is 5.58. The two-hour signal remained above the glucose control. |
| lysine-malate-compare | PMID:33288721 https://pmc-oa-opendata.s3.amazonaws.com/PMC7768684.1/PMC7768684.1.xml; Dataset S2, Supp Table 2, rows 556, 890 and 1632. Wild-type ethanol columns E/O/S and two-hour recovery columns L/Z/AH. | context_only | Exponentiating the difference in mean log₂ intensities gives ethanol to recovery ratios of 5.58 for Mdh2, 1.32 for Mdh3 and 1.13 for Lys1. These within-protein comparisons do not quantify compartmental pools or enzyme activity. |
| lysine-malate-other | PMID:33288721 https://pmc-oa-opendata.s3.amazonaws.com/PMC7768684.1/PMC7768684.1.xml; Dataset S2, Supp Table 2, rows 1632, 1633 and 2636, E/O/S and L/Z/AH. | context_only | The wild-type ethanol to two-hour recovery ratios from the mean log₂ signals were 1.13 for Lys1, 1.07 for Lys9 and 1.02 for Gpd1. The study did not test how much NAD either shuttle supplied to Lys1. |
| lysine-malate-limits | PMID:33288721 https://pmc-oa-opendata.s3.amazonaws.com/PMC7768684.1/PMC7768684.1.xml; Methods for yeast growth, sample preparation and analysis of proteomic data. Compare Figure 3A with Figure 4C. | context_only | The recovery experiment used whole cells returned to rich glucose medium. The authors report cross-run normalization and replacement of missing values in the analysis. A recovery time point and a culture never starved of glucose represent different conditions. |
| lysine-malate-steady | https://pmc-oa-opendata.s3.amazonaws.com/PMC7768684.1/pnas.2020197117.sd01.xlsx; Dataset S1, Supp Table 1, row 547 and header row. | context_only | The broad stress panel includes P22133, but its ethanol columns refer to 24 hours and do not contain the two recovery groups. The 19-hour contrast comes from Dataset S2. |
| lysine-malate-inputs | https://pmc-oa-opendata.s3.amazonaws.com/PMC7768684.1/pnas.2020197117.sd02.xlsx; Dataset S2, Supp Table 2, row 1 and row 556, columns AL to AQ and the four WT groups. | context_only | P22133 alone identifies the Mdh2 group. The three WT columns per condition are nonadjacent. The log₂ means follow B/P/AG, E/O/S, H/V/AD and L/Z/AH in the order glucose, ethanol, 30 minutes and two hours. |
| lysine-malate-ratios | https://pmc-oa-opendata.s3.amazonaws.com/PMC7768684.1/pnas.2020197117.sd02.xlsx; Dataset S2, Supp Table 2, rows 556, 890, 1632, 1633 and 2636. | context_only | All five groups carry one accession each. Using two raised to the difference between the ethanol and two-hour mean log₂ values gives ratios of 5.58, 1.32, 1.13, 1.07 and 1.02 in that row order. The recovered WT Mdh2 signal was 2.30 times its glucose control. |
| lysine-malate-plot | https://pmc-oa-opendata.s3.amazonaws.com/PMC7768684.1/pnas.2020197117fig04.jpg; Figure 4C, Mdh2 bars after growth on ethanol and return to glucose. | context_only | The WT bar falls between ethanol and the two-hour sample and remains above the original glucose group. At two hours both GID backgrounds have taller bars than WT. The labeled comparison is a whole-cell protein measurement. |
| lysine-malate-initial | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e492/5766948/0296e40f21d8/zbc0011879490002.jpg; Figure 2A and B, lanes 2–5 compared with 6–9 and the serine controls. | context_only | The proline reporter starts near 40 on the common scale in wild type and falls to about 3 after two hours. The reference scale fixes the initial serine reporter in the gid2 deletion at 100. The fall does not start at 100 for every trace. |
| lysine-malate-method | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e492/5766948/4e28ad358a88/zbc0011879490004.jpg; Figure 4A and B, proline reporter under the two chase methods. | context_only | The proline traces start near 15 on the common scale. Cycloheximide gives a shallower decrease and a higher late signal. The tag and the method of repressing synthesis matter for this stability comparison. |
| gkat-mitochondria | PMID:5792664 https://doi.org/10.1016/S0021-9258(18)93133-9; Matsuda and Ogur, June 1969, p. 3357, Transaminases of Isolated Mitochondria, first two paragraphs. | supports | The authors describe preparations from F₂ and MO-11-48A. Some mitochondrial samples showed respiratory control. For the enzyme assay they disrupted the washed sediment and separated proteins from the supernatant. This experiment did not measure transport into intact mitochondria. |
| gkat-peaks | PMID:5792664 https://doi.org/10.1016/S0021-9258(18)93133-9; June 1969, pp. 3355–3357, Figures 5 and 7, open circles for GKAT, and the mitochondrial results. | supports | The whole yeast preparation gave two peaks of glutamate–ketoadipate transaminase activity. The mitochondrial preparation gave the early peak only. Both assays measured aminoadipate formation from glutamate and ketoadipate. The profiles do not identify the active protein. |
| gkat-interpretation | PMID:5792664 https://doi.org/10.1016/S0021-9258(18)93133-9; June 1969, pp. 3352 and 3358, Summary and end of Discussion. Compare October 1969, p. 5157, Discussion. | supports | The authors proposed a mitochondrial contribution to aminoadipate synthesis because they recovered transaminase I with yeast mitochondria. They allowed other roles for this activity. Its recovery does not establish the site of forward flux in S288C. |
| gkat-method | PMID:5344128 https://www.researchgate.net/publication/17825308_Enzymatic_and_Physiological_Properties_of_the_Yeast_Glutamate-a-Ketoadipate_Transaminase; October 1969, p. 5153, Experimental Methods, Transaminase Assay. | supports | In the forward assay the authors separated aminoadipate by paper chromatography and measured its ninhydrin signal. In the reverse assay with aminoadipate and 2-oxoglutarate they measured glutamate. The two directions therefore have distinct readouts. |
| gkat-donor | PMID:5344128 https://www.researchgate.net/publication/17825308_Enzymatic_and_Physiological_Properties_of_the_Yeast_Glutamate-a-Ketoadipate_Transaminase; October 1969, pp. 5154–5155, Table I and Results, Substrate Specificity. | supports | Both yeast fractions used glutamate as donor with 2-oxoadipate. Only fraction I also gave activity with aspartate. Neither fraction showed activity with alanine. Each comparison used the glutamate reaction of the same preparation as its reference. |
| gkat-separation | PMID:5344128 https://www.researchgate.net/publication/17825308_Enzymatic_and_Physiological_Properties_of_the_Yeast_Glutamate-a-Ketoadipate_Transaminase; October 1969, pp. 5154–5155, Preparation of Glutamate-α-Ketoadipate Transaminase I and II. | context_only | The first fraction retained some glutamate–oxaloacetate transaminase activity after separation. The second was free of that activity. The donor comparison does not establish the substrate range of an individual gene product. |
| gkat-reverse | PMID:5344128 https://www.researchgate.net/publication/17825308_Enzymatic_and_Physiological_Properties_of_the_Yeast_Glutamate-a-Ketoadipate_Transaminase; October 1969, pp. 5154–5156, Table I, Figures 4 and 5 and text on the reverse reaction. | supports | With aminoadipate and 2-oxoglutarate, fraction II readily formed glutamate. Fraction I gave only about 11% of its reference forward activity. Neither preparation showed appreciable activity when pyruvate or oxaloacetate replaced 2-oxoglutarate. |
| gkat-acceptor | PMID:5344128 https://www.researchgate.net/publication/17825308_Enzymatic_and_Physiological_Properties_of_the_Yeast_Glutamate-a-Ketoadipate_Transaminase; October 1969, pp. 5154 and 5156, Figure 3 and Results on 2-oxoadipate dependence. | supports | At fixed glutamate and pyridoxal phosphate, the authors varied 2-oxoadipate and measured aminoadipate formation. At high concentrations this substrate inhibited the forward reaction in fraction II. They did not observe this effect in fraction I. |
| gkat-glutamate | PMID:5344128 https://www.researchgate.net/publication/17825308_Enzymatic_and_Physiological_Properties_of_the_Yeast_Glutamate-a-Ketoadipate_Transaminase; October 1969, pp. 5154–5156, Figure 2 and the two paragraphs on glutamate dependence. | supports | The glutamate response was hyperbolic in fraction I and sigmoidal in fraction II. At low glutamate the first fraction was more effective in forming aminoadipate. These comparisons concern separated activities from baker’s yeast. |
| gkat-product | PMID:5344128 https://www.researchgate.net/publication/17825308_Enzymatic_and_Physiological_Properties_of_the_Yeast_Glutamate-a-Ketoadipate_Transaminase; October 1969, p. 5156, Figure 6 and Results on inhibition by the reaction products. | supports | Added 2-oxoglutarate at 5 mM inhibited aminoadipate formation by 80% in fraction I. The authors describe a small effect of aminoadipate and no significant inhibition by lysine in that assay. |
| gkat-comparison | PMID:5344128 https://www.researchgate.net/publication/17825308_Enzymatic_and_Physiological_Properties_of_the_Yeast_Glutamate-a-Ketoadipate_Transaminase; October 1969, p. 5157, Discussion of the forward assay, followed by the comparison of local concentrations on pp. 5157–5158. | supports | At 3.5 mM added 2-oxoglutarate the authors reported 50% inhibition of fraction I and no effect on fraction II. They lacked measurements of local 2-oxoglutarate concentrations in yeast cytoplasm and mitochondria. |
| gkat-kinetics | PMID:5344128 https://www.researchgate.net/publication/17825308_Enzymatic_and_Physiological_Properties_of_the_Yeast_Glutamate-a-Ketoadipate_Transaminase; October 1969, p. 5156, Figure 7a–b and preceding inhibition analysis. | supports | With added 2-oxoglutarate, the authors varied glutamate and 2-oxoadipate separately. They interpreted the inhibition of fraction I as approximately noncompetitive with respect to both substrates. They did not identify a binding site. |
| gkat-identity | PMID:5344128 https://www.researchgate.net/publication/17825308_Enzymatic_and_Physiological_Properties_of_the_Yeast_Glutamate-a-Ketoadipate_Transaminase; October 1969, p. 5158, last paragraph before References. | context_only | The authors distinguished the two activities by their properties and regulation. They withheld an isozyme assignment because they lacked sequence or subunit evidence. Neither fraction has a demonstrated correspondence to Aro8, Bna3 or YER152C in this study. |
| gkat-growth | PMID:5344128 https://www.researchgate.net/publication/17825308_Enzymatic_and_Physiological_Properties_of_the_Yeast_Glutamate-a-Ketoadipate_Transaminase; October 1969, pp. 5156–5158, Induction of Transaminase Activity, Figure 8 and Discussion. | context_only | In F₂, the second fraction had higher activity after growth with more aminoadipate or less glucose. The first changed little. The authors measured aminoadipate formation in separated extracts after growth. These data do not distinguish induction of a particular gene from other causes of an activity change. |
| gkat-proposal | PMID:5344128 https://www.researchgate.net/publication/17825308_Enzymatic_and_Physiological_Properties_of_the_Yeast_Glutamate-a-Ketoadipate_Transaminase; October 1969, pp. 5157–5158, Figure 9 and Discussion. | context_only | The authors proposed that the high concentration of 2-oxoglutarate used as acceptor could account for weak reverse activity in fraction I. The direct intervention was addition of 2-oxoglutarate to the forward reaction. A feedback loop in living yeast remains a hypothesis. |
| gkat-coelution | PMID:5792664 https://doi.org/10.1016/S0021-9258(18)93133-9; June 1969, pp. 3355–3357, Figures 5–7 and Table I. | context_only | Three activities overlap in the early mitochondrial fractions. The separate comparison of the threonine auxotroph with the F₂ isolate shows that glutamate–ketoadipate transaminase activity persisted when glutamate–oxaloacetate transaminase activity was nearly absent. Coelution does not establish a shared protein. |
| gkat-units | PMID:5792664 https://doi.org/10.1016/S0021-9258(18)93133-9; June 1969, pp. 3355–3356, Figures 5 and 7 and Table I. Compare October 1969, p. 5153, Transaminase Assay. | context_only | The June chromatograms used different column dimensions and fraction volumes. The two peaks in Figure 5 and single peak in Figure 7 support a qualitative comparison. Raw fraction numbers and amounts of product cannot establish relative recovery or a rate in intact organelles. |
| lys-matrix-alpha | PMID:37296670 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/PMC10252432.1.xml; Results 2.1, first paragraph and Figure 1C–D. | supports | The authors fused the alpha fragment of beta-galactosidase to protein C termini at the native loci. A blue colony on X-gal indicated complementation with the omega fragment targeted to the mitochondrial matrix. |
| lys-matrix-mating | PMID:37296670 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/PMC10252432.1.xml; Methods 4.5, C-SWAT Library. | supports | The donor strain yMS2085 carried the pMS859 alpha cassette. The authors mated the resulting tagged collection with BY4742 carrying the mitochondrial omega plasmid. They scored the colonies after 72 hours. |
| lys-matrix-gfp | PMID:41400464 https://pmc-oa-opendata.s3.amazonaws.com/PMC12707816.1/PMC12707816.1.xml; Figure 1 and Results on the haploid and diploid BiG Mito-Split collections. | supports | The nuclear genes carried a C-terminal triple GFP11 tag under the native promoter. Mitochondrial DNA encoded GFP1–10. Fluorescence reports access of the tagged end to the mitochondrial matrix. |
| lys-matrix-diploid | PMID:41400464 https://pmc-oa-opendata.s3.amazonaws.com/PMC12707816.1/PMC12707816.1.xml; Materials and methods, construction of RKY250 and of the diploid BiG Mito-Split library. | supports | The authors mated the mitochondrial DNA-depleted tagged collection with RKY250. The negative controls carried the mitochondrial GFP fragment without the GFP11 tag. |
| lys-matrix-score | PMID:41400464 https://pmc-oa-opendata.s3.amazonaws.com/PMC12707816.1/PMC12707816.1.xml; Materials and methods, secondary screen of 543 selected strains, 123 controls and additional strains. Figure 2, figure supplement 1. | supports | The authors used the red mitochondrial marker to segment the images. They expressed median mitochondrial GFP intensity relative to the control mean and standard deviation. Scores above five standard deviations counted as confident signals. |
| lys-matrix-sensitivity | PMID:41400464 https://pmc-oa-opendata.s3.amazonaws.com/PMC12707816.1/PMC12707816.1.xml; Discussion, paragraphs on assay sensitivity and inner membrane proteins. | context_only | Incomplete tagging, tag effects and failure of the fragments to interact can limit detection. The authors also consider transient matrix exposure during import. The assay alone does not establish steady-state membrane attachment. |
| lys-matrix-preimport | PMID:41400464 https://pmc-oa-opendata.s3.amazonaws.com/PMC12707816.1/PMC12707816.1.xml; Introduction, final paragraph on expression of the two reporter fragments. | context_only | When both reporter genes reside in the nucleus, their products can interact in the cytosol before import. Encoding GFP1–10 in mitochondrial DNA avoids this ambiguity in the split-GFP screen. |
| lys-matrix-deletion | PMID:25628362 https://pmc-oa-opendata.s3.amazonaws.com/PMC4330366.1/PMC4330366.1.xml; Results, first section and Figure 1C–D, lower growth panel. | supports | Lys20 lacking residues V399 through I418 retained the adjacent nuclear localization signal. Wild-type Lys20 and this deletion variant restored growth of lys20Δ lys21Δ cells without lysine. Empty vector and E155A failed this test despite growth with lysine. |
| lys-matrix-nuclear | DOI:10.1093/nar/gku1405 https://pmc-oa-opendata.s3.amazonaws.com/PMC4330366.1/supp_gku1405_nar-02575-d-2014-File008.pdf; Table S2, pLP2365, pLP2558 and pLP2581. Figure S1A–B, p. 5, Lys20 and DAPI panels. | supports | The V399–I418 deletion and E155A gave predominantly nuclear staining, as did wild-type Lys20. The K422N targeting control differed. The blots show similar expression and faster migration of the deletion variant. |
| lys-matrix-positions | UniProtKB:P48570 https://rest.uniprot.org/uniprotkb/P48570.json; #/sequence/value, S288C Lys20, one-based positions 155 and 399–428. | context_only | The 428-residue reference has glutamate at 155. The interval from Val399 through Ile418 ends immediately before the segment from Pro419 through Pro426 that contains Lys422. Removing the final ten residues would remove that segment instead. |
| lys-matrix-LYS12-blue | DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip; Table S8, S. cerevisiae Data, B332:J332 and N332:Q332. Compare Table S2, p. 7 of the supplementary PDF. | supports | YIL094C (LYS12) has a blue colony score (B) with mitochondrial omega in column G. Both validation cells in columns I and J are blank, as are the targeting and full-length follow-up cells in columns N through Q. |
| lys-matrix-LYS21-blue | DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip; Table S8, S. cerevisiae Data, B2496:J2496 and N2496:Q2496. Compare Table S2, p. 11 of the supplementary PDF. | supports | YDL131W (LYS21) has a blue colony score (B) with mitochondrial omega in column G. Both validation cells in columns I and J are blank, as are the targeting and full-length follow-up cells in columns N through Q. |
| lys-matrix-LYS20-blue | DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip; Table S8, S. cerevisiae Data, B3606:J3606 and N3606:Q3606. Compare Table S2, p. 12 of the supplementary PDF. | supports | YDL182W (LYS20) has a blue colony score (B) with mitochondrial omega in column G. Both validation cells in columns I and J are blank, as are the targeting and full-length follow-up cells in columns N through Q. |
| lys-matrix-ARO8-blue | DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip; Table S8, S. cerevisiae Data, B1257:J1257 and N1257:Q1257. Compare Table S2, p. 9 of the supplementary PDF. | supports | YGL202W (ARO8) has a blue colony score (B) with mitochondrial omega in column G. Both validation cells in columns I and J are blank, as are the targeting and full-length follow-up cells in columns N through Q. |
| lys-matrix-ACO2-blue | DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip; Table S8, S. cerevisiae Data, B1220:J1220 and N1220:Q1220. Compare Table S2, p. 9 of the supplementary PDF. | supports | YJL200C (ACO2) has a blue colony score (B) with mitochondrial omega in column G. Both validation cells in columns I and J are blank, as are the targeting and full-length follow-up cells in columns N through Q. |
| lys-matrix-ACO1-blue | DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip; Table S8, S. cerevisiae Data, B350:J350 and N350:Q350. Compare Table S2, p. 7 of the supplementary PDF. | supports | YLR304C (ACO1) has a blue colony score (B) with mitochondrial omega in column G. Both validation cells in columns I and J are blank, as are the targeting and full-length follow-up cells in columns N through Q. |
| lys-matrix-LYS9-blue | DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip; Table S8, S. cerevisiae Data, B950:J950 and N950:Q950. Compare Table S2, p. 9 of the supplementary PDF. | supports | YNR050C (LYS9) has a blue colony score (B) with mitochondrial omega in column G. Both validation cells in columns I and J are blank, as are the targeting and full-length follow-up cells in columns N through Q. |
| lys-matrix-BNA3-blue | DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip; Table S8, S. cerevisiae Data, B1553:J1553 and N1553:Q1553. Compare Table S2, p. 9 of the supplementary PDF. | supports | YJL060W (BNA3) has a blue colony score (B) with mitochondrial omega in column G. Both validation cells in columns I and J are blank, as are the targeting and full-length follow-up cells in columns N through Q. |
| lys-matrix-LYS12-score | DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx; Data, A2:R2, plate 1, well C02. See Legend, rows 9–19. | supports | For YIL094C (LYS12), normalized fluorescence scores in glucose log phase, stationary phase, low phosphate, DTT, nitrogen starvation and oleate were 92.45, 84.70, 35.26, 49.68, 29.95, 75.10, respectively. The authors classified the fusion as observed. 6 of the six scores exceeded five standard deviations. |
| lys-matrix-ACO2-score | DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx; Data, A52:R52, plate 1, well M14. See Legend, rows 9–19. | supports | For YJL200C (ACO2), normalized fluorescence scores in glucose log phase, stationary phase, low phosphate, DTT, nitrogen starvation and oleate were 41.42, 54.62, 31.47, 26.19, 28.09, 30.46, respectively. The authors classified the fusion as observed. 6 of the six scores exceeded five standard deviations. |
| lys-matrix-ACO1-score | DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx; Data, A11:R11, plate 1, well D06. See Legend, rows 9–19. | supports | For YLR304C (ACO1), normalized fluorescence scores in glucose log phase, stationary phase, low phosphate, DTT, nitrogen starvation and oleate were 67.68, 125.56, 28.64, 31.16, 20.63, 68.57, respectively. The authors classified the fusion as observed. 6 of the six scores exceeded five standard deviations. |
| lys-matrix-ODC1-score | DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx; Data, A515:R515, plate 1, well K04. See Legend, rows 9–19. | context_only | For YPL134C (ODC1), normalized fluorescence scores in glucose log phase, stationary phase, low phosphate, DTT, nitrogen starvation and oleate were 0.56, −2.15, 0.50, 1.02, 0.52, 2.82, respectively. The authors classified the fusion as not observed. 0 of the six scores exceeded five standard deviations. |
| lys-matrix-BNA3-score | DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx; Data, A77:R77, plate 1, well F05. See Legend, rows 9–19. | supports | For YJL060W (BNA3), normalized fluorescence scores in glucose log phase, stationary phase, low phosphate, DTT, nitrogen starvation and oleate were 36.24, 64.45, 22.02, 26.31, 28.09, 34.75, respectively. The authors classified the fusion as observed. 6 of the six scores exceeded five standard deviations. |
| lys-matrix-IBA57-score | DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx; Data, A269:R269, plate 2, well D14. See Legend, rows 9–19. | supports | For YJR122W (IBA57), normalized fluorescence scores in glucose log phase, stationary phase, low phosphate, DTT, nitrogen starvation and oleate were 8.09, 13.20, 8.34, 3.18, 5.90, 5.81, respectively. The authors classified the fusion as observed. 5 of the six scores exceeded five standard deviations. |
| lys-matrix-ISA1-score | DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx; Data, A95:R95, plate 1, well P10. See Legend, rows 9–19. | supports | For YLL027W (ISA1), normalized fluorescence scores in glucose log phase, stationary phase, low phosphate, DTT, nitrogen starvation and oleate were 31.44, 24.84, 34.16, 15.81, 14.19, 29.60, respectively. The authors classified the fusion as observed. 6 of the six scores exceeded five standard deviations. |
| lys-matrix-ISA2-score | DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx; Data, A150:R150, plate 1, well L09. See Legend, rows 9–19. | supports | For YPR067W (ISA2), normalized fluorescence scores in glucose log phase, stationary phase, low phosphate, DTT, nitrogen starvation and oleate were 16.64, 25.14, 17.88, 17.16, 18.14, 30.11, respectively. The authors classified the fusion as observed. 6 of the six scores exceeded five standard deviations. |
| lys-matrix-retest | DOI:10.1093/nar/gku1405 https://pmc-oa-opendata.s3.amazonaws.com/PMC4330366.1/supp_gku1405_nar-02575-d-2014-File008.pdf; Figure S1C, p. 5, left pair of growth panels. Table S2, pLP2581. | context_only | The V399–I418 deletion again supported growth without lysine in the double deletion strain. The growth comparison does not assay product concentration or the compartment of synthesis. |
| lys-matrix-separation | PMID:25628362 https://pmc-oa-opendata.s3.amazonaws.com/PMC4330366.1/PMC4330366.1.xml; Results, first section and Figure 1D–E. | context_only | The lysine growth test used the strain lacking both homocitrate synthases. The separate drug sensitivity comparison used esa1–414. The latter assay does not measure lysine synthesis. |
| lys-matrix-GPD1-blue | DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip; Table S8, S. cerevisiae Data, B1964:J1964 and N1964:Q1964. Compare Table S2, p. 10 of the supplementary PDF. | context_only | YDL022W (GPD1) has a blue colony score (B) with mitochondrial omega in column G. Both validation cells in columns I and J are blank, as are the targeting and full-length follow-up cells in columns N through Q. |
| lys-matrix-MDH3-score | DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx; Data, A744:R744, plate 2, well L17. See Legend, rows 9–19. | context_only | For YDL078C (MDH3), normalized fluorescence scores in glucose log phase, stationary phase, low phosphate, DTT, nitrogen starvation and oleate were −1.32, 2.32, −0.87, −0.45, 0.22, −0.23, respectively. The authors classified the fusion as not observed. 0 of the six scores exceeded five standard deviations. |
| lys-matrix-counts | DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip; Table S8, G5:G5168 and I5:J5168. Compare the supplementary PDF, Tables S1 and S2, pp. 6–15. | context_only | Table S2 lists 396 distinct ORFs. The workbook assigns blue to 386 and white to ten of these. Only the explicit mitochondrial score in column G counts as a genomic screen result. The adjacent GFP intensity comes from a different assay. |
| lys-matrix-blank | DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip; Table S8, B936:J936, B996:J996, B2823:J2823, B3299:J3299 and B3826:J3826. | context_only | The genomic screen score is blank for YJR122W (CAF17), LYS2, LYS4, LYS1 and YER152C. Blank cells differ from recorded white colonies. The CAF17 name corresponds to IBA57. |
| lys-matrix-alias | UniProtKB:P47158 https://rest.uniprot.org/uniprotkb/P47158.json; #/genes/0, geneName, synonyms and orderedLocusNames. | context_only | In the reference strain, IBA57 has the synonym CAF17 and systematic name YJR122W. The two reporter tables use different names for that same gene. |
| lys-matrix-subset | DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx; Data, A2:C769, Q2:S769. Compare Legend and strain selection in the Results. | context_only | The 768 rows include 543 primary selections, 123 controls, 100 additional strains and two empty wells. Lys20, Lys21, Aro8, Lys9 and Gpd1 lack a quantitative row under either identifier. Their absence supplies no negative test of matrix access. |
| lys-matrix-overlap | DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx; Data, rows 2, 11, 52 and 77, columns A, B and S. | context_only | The four rows for Lys12, Aco1, Aco2 and Bna3 mark the earlier screen as found. This annotation points to the Mark results. Only the six fluorescence scores represent an additional localization measurement. |
| lys-shuttle-identity11 | UniProtKB:Q12462 https://www.uniprot.org/uniprotkb/Q12462/entry; Reviewed Q12462, genes[0], organism, sequence and uniProtKBCrossReferences[24]. | supports | The 236-residue S288C protein PMP27 is encoded by PEX11 (YOL147C). The entry also lists PMP24 and maps the protein to SGD S000005507. |
| lys-shuttle-identity25 | UniProtKB:Q02969 https://www.uniprot.org/uniprotkb/Q02969/entry; Reviewed Q02969, genes[0], organism, sequence and uniProtKBCrossReferences[20]. | supports | The reviewed S288C entry assigns the 394-residue Pex25 protein to YPL112C and SGD S000006033. This distinguishes Pex25 from the related Pex27. |
| lys-shuttle-membrane | PMID:14517338 https://pubmed.ncbi.nlm.nih.gov/14517338/; Europe PMC MED 14517338, resultList.result[0].abstractText, opening localization and deletion comparisons. | supports | The authors localized Pex11, Pex25 and Pex27 to the peroxisomal membrane. Loss of any one enlarged peroxisomes. An effect on organelle structure could contribute to a metabolic phenotype. |
| lys-shuttle-spots | PMID:12135984 https://pubmed.ncbi.nlm.nih.gov/12135984/; Smith et al., p. 265, Figure 5B, Pex11-pA and Pex25-pA rows and legend. | supports | In oleate-induced haploid yeast, the punctate patterns of the Pex11 and Pex25 protein A fusions overlapped the peroxisomal marker DsRed-PTS1. The authors detected the protein A tags by immunofluorescence. |
| lys-shuttle-fraction | PMID:12135984 https://pubmed.ncbi.nlm.nih.gov/12135984/; Smith et al., p. 265, Figure 6A, lanes 20kgP, Ti8S, Ti8P, CO₃S and CO₃P. | supports | Both Pex11-pA and Pex25-pA sedimented with membranes after lysis and were released by carbonate. The integral membrane control Pex13-pA remained in the pellet. The extraction supports peripheral association under these conditions. |
| lys-shuttle-gradient | PMID:12135984 https://pubmed.ncbi.nlm.nih.gov/12135984/; Smith et al., p. 265, Figure 6B, fractions 1–11, Fox2p and Sdh2 controls. | supports | Pex25-pA peaked in fraction 3 with the peroxisomal marker Fox2p. The mitochondrial marker Sdh2 peaked later in the gradient. Only Pex25 of the two candidate transport proteins was shown in this panel. |
| lys-shuttle-pore | PMID:26597702 https://pubmed.ncbi.nlm.nih.gov/26597702/; Europe PMC MED 26597702, resultList.result[0].abstractText, Pex11 conductance and selectivity. | supports | Mindthoff and colleagues report a yeast Pex11 channel conductance of 4.1 nS in 1 M KCl and a potassium to chloride permeability ratio of 1.85. Neither value specifies the permeability of a dicarboxylate. |
| lys-shuttle-radius | PMID:26597702 https://pubmed.ncbi.nlm.nih.gov/26597702/; Europe PMC MED 26597702, resultList.result[0].abstractText, pore size estimate. | context_only | The estimated pore radius of about 0.6 nm led the authors to propose passage of small solutes. The size estimate does not identify the substrate or its direction of movement. |
| lys-shuttle-malate | GO:0015140 https://www.ebi.ac.uk/QuickGO/term/GO:0015140; QuickGO GO:0015140, results[0], name, aspect and definition.text. | context_only | The molecular function describes transfer of malate across a membrane. The definition specifies neither the membrane nor a coupling partner or physiological direction. |
| lys-shuttle-oxaloacetate | GO:0015131 https://www.ebi.ac.uk/QuickGO/term/GO:0015131; QuickGO GO:0015131, results[0], name, aspect and definition.text. | context_only | This molecular function covers oxaloacetate passage across a membrane. The term alone cannot establish the source compartment, mechanism or protein. |
| lys-shuttle-diagram | PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/; Van Roermund et al., p. 2, Figure 1A, right side of the peroxisome and legend. | context_only | The proposed cycle sends malate from the peroxisome to the cytosol and returns oxaloacetate to the peroxisome. The drawing marks the membrane protein with a question mark. It supplies no exchange stoichiometry. |
| lys-shuttle-isozyme | PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/; Van Roermund et al., Figure 1A on p. 2 and Discussion on p. 9, malate shuttle. | context_only | Figure 1A labels the enzyme on the cytosolic side Mdh1p. The Discussion pairs Mdh3p with Mdh2p. The figure cannot settle the isozyme assignment. |
| lys-shuttle-indirect | PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/; Van Roermund et al., p. 6, Results, rationale preceding Figure 5A. | context_only | The authors used cellular readouts because isolated peroxisomes were permeable to small solutes. The experiments do not measure transit of labeled malate or oxaloacetate through an individual protein. |
| lys-shuttle-background | PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/; Van Roermund et al., p. 6, Figure 5A, gpd1 and mdh3 backgrounds and Results. | supports | Removing Pex11 further reduced oleate oxidation in cells lacking Gpd1. Cells lacking Mdh3 showed little additional change on loss of Pex11. The authors infer a contribution to the Mdh3 shuttle. |
| lys-shuttle-residual | PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/; Van Roermund et al., p. 6, Figure 5A–B and right column, residual oleate oxidation. | supports | Cells lacking Pex11 and Gpd1 retained more activity than cells lacking Mdh3 and Gpd1. The authors report 45%, 76% and 29% of wild-type oleate oxidation for loss of Pex11, Pex25 and both proteins, respectively. |
| lys-shuttle-bypass | PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/; Van Roermund et al., p. 6, Figure 5B, mutant rows with and without PMP47. | supports | The Debaryomyces hansenii redox carrier Pmp47 restored oleate oxidation in each single deletion and the pex11 pex25 double deletion. This bypass supports a redox defect without identifying which solute each native protein carries. |
| lys-shuttle-reporter | PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/; Van Roermund et al., pp. 6–7, Figure 5C, palmitate experiment and corresponding Results. | supports | The authors used a peroxisome-targeted human CPT2 reporter to compare hydroxy and keto C16 carnitine esters. The ratio rose after loss of Mdh3 or Pex11 and rose further in the pex11 pex25 double deletion relative to pex11 alone. This readout does not measure NAD directly. |
| lys-shuttle-contrast | PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/; Van Roermund et al., p. 6, Figure 5C, pex25, pex11 and WT rows without PMP47, and p. 7 Results. | context_only | The pex25 single deletion did not show the increased reporter ratio seen with loss of Pex11. The authors infer a smaller role for Pex25 from the double deletion and the redox bypass. The figure reports four technical replicates. |
| gpdcycle-id | UniProtKB:P41911 https://rest.uniprot.org/uniprotkb/P41911.json; #/organism/taxonId, /genes/0, /sequence, /entryAudit and /uniProtKBCrossReferences/6, /19, /22. | supports | The reviewed 440-residue S288C protein Gpd2 maps to YOL059W on chromosome XV, SGD S000005420, GeneID 854095 and NP_014582.1. |
| gpdcycle-caution | UniProtKB:P41911 https://rest.uniprot.org/uniprotkb/P41911.json; #/comments/8–9, /features/0 and /uniProtKBCrossReferences/0. | context_only | The entry flags a frameshift in CAA84532.1 and uncertainty between Met-1 and Met-49 as the initiator. The transit peptide at residues 1–16 is predicted. The sequence record cannot establish which start a particular construct used. |
| gpdcycle-clone | PMID:7476212 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A7476212+AND+SRC%3AMED&amp;resultType=core&amp;format=json; MED 7476212, abstract, clone length, mapping and dosage tests. | context_only | The report describes a 384-residue protein and assigns GPD2 to chromosome VII. It also describes hybridization on chromosome XV and a small increase in dehydrogenase activity on overexpression. These historical coordinates differ from the current S288C assignment. |
| gpdcycle-annot | UniProtKB:P41911 https://rest.uniprot.org/uniprotkb/P41911.json; #/comments/1/reaction and /comments/2/kineticParameters. | supports | The reviewed Gpd2 entry links EC 1.1.1.8 to the undirected Rhea reaction 11092. The cited study is PMID 9171333. Its kinetic constants concern NADH and dihydroxyacetone phosphate. |
| gpdcycle-comp | UniProtKB:P41911 https://rest.uniprot.org/uniprotkb/P41911.json; #/comments/3/subcellularLocations. | supports | UniProt lists cytoplasm and mitochondrion for Gpd2. These annotations neither quantify the two pools nor specify the direction of the reaction in either compartment. |
| gpdcycle-profile | DOI:10.1016/j.celrep.2017.06.014 https://doi.org/10.1016/j.celrep.2017.06.014; Results - Summary of Study, row 5790, columns A, B, F, H and BH–BJ. | supports | YOL059W, P41911 and GPD2 occur together. The sequence matches all 440 residues of the reviewed protein. The submitochondrial group is 1237 and the confidence field is true, but the adjacent location field is empty. |
| gpdcycle-purify | PMID:1499720 https://doi.org/10.1016/0014-5793(92)81259-O; Printed pp. 130–131, sections 2.1–2.3 and 3.2, Table I and Figure 1. | supports | The authors fractionated a salt-stressed H44-3D yeast extract and report 178-fold purification. The preparation gave one band near 42 kDa under denaturing conditions. This experiment did not distinguish the two genes. |
| gpdcycle-rate | PMID:1499720 https://doi.org/10.1016/0014-5793(92)81259-O; Printed p. 131, section 3.3, comparison of the two directions at pH 7.0. | supports | At pH 7 the purified yeast enzyme oxidized glycerol 3-phosphate at 3% of the rate of dihydroxyacetone phosphate reduction. The comparison measures activity in vitro. |
| gpdcycle-coenzyme | PMID:1499720 https://doi.org/10.1016/0014-5793(92)81259-O; Printed p. 131, section 3.3 and Table II. | supports | Reduction of dihydroxyacetone phosphate was fastest at pH 7.6. NADPH failed to replace NADH. The reported apparent Km values were 0.023 mM for NADH and 0.54 mM for dihydroxyacetone phosphate. |
| gpdcycle-dosage | DOI:10.1128/mcb.14.6.4135-4144.1994 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b464/358779/1a905ca4cd50/molcellb00006-0619.png; Printed p. 4137, Results, predicted sequence and comparison of multicopy GPD1 and deletion strains, referring to Tables 1–2. | supports | The predicted 391-residue protein agreed in mass with the purified enzyme. Multicopy GPD1 increased NADH-dependent activity about fivefold to sevenfold. Deletion left low but detectable activity. The authors distinguished the mitochondrial FAD-dependent enzyme. |
| gpdcycle-antibody | DOI:10.1128/mcb.14.6.4135-4144.1994 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b464/358779/1a905ca4cd50/molcellb00006-0619.png; Printed p. 4137, antibody methods and Results paragraph referring to Figure 3 and reference 3. | supports | Antiserum raised against the previously purified enzyme detected more protein with multicopy GPD1. The signal became undetectable in the deletion strain even though some activity remained. |
| gpdcycle-kinetics | PMID:9171333 https://doi.org/10.1093/emboj/16.9.2179; Printed p. 2181, kinetic comparison of Gpd2 and previously purified Gpd1. | supports | The authors report apparent Km values for Gpd2 of 0.018 mM for NADH and 0.86 mM for dihydroxyacetone phosphate. They attribute the earlier purified enzyme measurements, including those of Albertyn and colleagues in 1992, to Gpd1. |
| gpdcycle-extract | PMID:9171333 https://doi.org/10.1093/emboj/16.9.2179; Printed p. 2186, enzyme activity methods, paragraph on the Gpd2 kinetic measurements. | supports | The authors desalted a crude extract from yeast lacking GPD1 and varied dihydroxyacetone phosphate and NADH at pH 6.5. This experiment tests the reductive direction in a mixed preparation. |
| gpdcycle-rescue | PMID:15210723 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A15210723+AND+SRC%3AMED&amp;format=json&amp;resultType=core; MED 15210723, abstract, respiratory deficiency and nutrient supplementation. | context_only | The authors report growth rescue by acetoin, lysine or glutamic acid/glutamine in respiratory-deficient yeast lacking Cox18 and Gpd2. The authors relate rescue to the burden of mitochondrial NADH production during biosynthesis. |
| gpdcycle-preseq | PMID:15210723 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A15210723+AND+SRC%3AMED&amp;format=json&amp;resultType=core; MED 15210723, abstract, targeting and distribution of Gpd2 and Gpd1. | supports | The authors found the Gpd2 presequence sufficient for mitochondrial targeting. They report a shift of Gpd1 toward peroxisomes in respiratory-deficient yeast and propose that the two enzymes differ in access to mitochondrial NADH. |
| gpdcycle-cyto | DOI:10.1038/s41467-025-66946-8 https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM4_ESM.xlsx; Supplementary Data 1, (A) rows 2122 and 2830, (B) rows 2306 and 3112, columns A–G and M, (C) rows 467 and 476. | supports | Across six maps the mean cytosolic recovery was 0.8804 for Gpd2 (SD 0.0060) and 0.8647 for Gpd1 (SD 0.0051). Both classifier calls for cytosol had low confidence. The fraction estimates and classifier calls are distinct results. |
| gpdcycle-membrane | DOI:10.1038/s41467-017-00359-0 https://pmc-oa-opendata.s3.amazonaws.com/PMC5561175.1/41467_2017_359_MOESM7_ESM.xlsx; Supplementary Data 5, GPD2 row 296, columns A–B, D–E, H, L and O. | supports | For YOL059W, the sonication and carbonate ratios are 0.3787 and 6.5813. The peripheral class has a score of 0.9309 and a matching flag. A separate column assigns the protein to the inner membrane. |
| gpdcycle-apex | DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, MR6 IMS - MR6 Su9 row 273 and MR6 Matrix - MR6 mock row 97, columns A–G. | supports | The Gpd2 log fold change was −3.3961 for intermembrane space versus matrix labeling and +4.2866 for matrix labeling versus mock. The respective reported P values were 4.08 × 10⁻⁹ and 6.61 × 10⁻¹⁰. |
| gpdcycle-signal | DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, Normalized signal sum, row 882, identifiers A–D and all MR6 and WT replicate columns. | supports | For P41911, each of four Su9 matrix signals exceeded every intermembrane space signal in the same strain in both MR6 and W303. Only two MR6 mock values were numeric. All W303 mock values were missing. |
| gpdcycle-split | DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip; Table S8. S. cerevisiae Data, rows 487 and 1964, columns B–J. | supports | The earlier studies column lists Gpd2 as dual with inner membrane localization. Its C-SWAT field is blank. Gpd1 has a blue C-SWAT call despite an earlier nonmitochondrial classification. The validation fields do not confirm this Gpd1 result. |
| gpdcycle-equation | RHEA:11093 https://www.rhea-db.org/rhea/11093; Rhea 142 RDF, 11093, equation, status, substrates, products and isChemicallyBalanced. | supports | The approved oxidation consumes sn-glycerol 3-phosphate and NAD(+) and produces dihydroxyacetone phosphate, NADH and H(+). The coefficients are one. The ionic forms balance in charge and elements. |
| gpdcycle-pair | RHEA:11093 https://www.rhea-db.org/rhea/11093; Rhea 142 RDF, 11092 directional forms, citations of 11093 and 11094, and sides 11092_L and 11092_R. | context_only | The oxidative and reductive directions share master 11092 and both cite PMID 1499720. Opposite orientations of the same chemistry do not determine the net direction in yeast. |
| gpdcycle-57597 | RHEA:11093 https://www.rhea-db.org/rhea/11093; Rhea 142 RDF, 11093 substrates, 11092_L, participant and compound link to CHEBI:57597. | supports | The input side of the oxidation contains one sn-glycerol 3-phosphate(2-) (CHEBI:57597). |
| gpdcycle-57540 | RHEA:11093 https://www.rhea-db.org/rhea/11093; Rhea 142 RDF, 11093 substrates, 11092_L, participant and compound link to CHEBI:57540. | supports | The input side of the oxidation contains one NAD(1-) (CHEBI:57540). |
| gpdcycle-57642 | RHEA:11093 https://www.rhea-db.org/rhea/11093; Rhea 142 RDF, 11093 products, 11092_R, participant and compound link to CHEBI:57642. | supports | The output side of the oxidation contains one glycerone phosphate(2-) (CHEBI:57642). |
| gpdcycle-57945 | RHEA:11093 https://www.rhea-db.org/rhea/11093; Rhea 142 RDF, 11093 products, 11092_R, participant and compound link to CHEBI:57945. | supports | The output side of the oxidation contains one NADH(2-) (CHEBI:57945). |
| gpdcycle-15378 | RHEA:11093 https://www.rhea-db.org/rhea/11093; Rhea 142 RDF, 11093 products, 11092_R, participant and compound link to CHEBI:15378. | supports | The output side of the oxidation contains one hydron (CHEBI:15378). |
| gpdcycle-gterm | GO:0015169 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0015169; QuickGO GO:0015169, results[0], name, aspect and definition.text. | supports | This molecular function describes movement of glycerol 3-phosphate across a membrane. It does not determine which membrane the substrate crosses or which protein mediates movement. |
| gpdcycle-dterm | GO:0071917 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0071917; QuickGO GO:0071917, results[0], name, aspect and definition.text. | supports | The activity transfers a triose phosphate across a membrane. It covers a class of substrates. The proposed yeast cycle identifies the particular triose phosphate. |
| gpdcycle-perox | PMID:28928432 https://pubmed.ncbi.nlm.nih.gov/28928432/; Figure 1B, lower cycle, left of the peroxisomal membrane. | supports | The peroxisomal arm of the model couples reduction of dihydroxyacetone phosphate by Gpd1 to oxidation of NADH. Figure 1A places this recycling beside the NAD-dependent Lys1 step. |
| gpdcycle-oxid | PMID:28928432 https://pubmed.ncbi.nlm.nih.gov/28928432/; Figure 1B, lower cycle, cytosolic enzyme and cofactor arrows. | supports | The authors place Gpd1 or Gpd2 on the cytosolic side and draw oxidation of glycerol 3-phosphate to dihydroxyacetone phosphate with reduction of NAD. The diagram proposes the reaction without assigning a contribution to each protein. |
| gpdcycle-exit | PMID:28928432 https://pubmed.ncbi.nlm.nih.gov/28928432/; Figure 1B, lower cycle, arrow crossing the membrane at glycerol 3-P. | supports | The proposed cycle moves glycerol 3-phosphate from the peroxisome to the cytosol. The crossing in the diagram has no protein name. |
| gpdcycle-entry | PMID:28928432 https://pubmed.ncbi.nlm.nih.gov/28928432/; Figure 1B, lower cycle, arrow crossing the membrane at DHAP. | supports | The proposed return step brings dihydroxyacetone phosphate from the cytosol into the peroxisome. The diagram specifies neither the transport protein nor coupling to the outward step. |
| gpdcycle-index | MED-1499720 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A1499720+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Europe PMC MED 1499720, abstract and DOI. | context_only | The indexed abstract agrees with the publisher copy on the strain, the 178-fold purification and the relative oxidation rate at pH 7. These are two versions of one study. |
| gpdcycle-table | clone-table https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b464/358779/4ffff5b4ed7d/molcellb00006-0621.png; PMC358779, printed p. 4139, Table 1, zero-hour column, and Table 2. | supports | Specific activities at zero hours were 65 in wild type, 2 in the deletion and 430 in the multicopy strain, in nmol NADH oxidized per minute per mg. Table 2 uses a separate mitochondrial FAD-dependent assay. |
| gpdcycle-blot | clone-blot https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b464/358779/206f875a84be/molcellb00006-0622.png; PMC358779, printed p. 4140, Figure 3 legend, lanes 1–5. | supports | The blot compares wild type, the deletion and the multicopy transformant. The deletion lane is from stressed cells. The authors used antibody to purified NAD-dependent enzyme and monitored hexokinase as a loading control. |
| gpdcycle-citation | clone-ref https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b464/358779/906a532690d2/molcellb00006-0625.png; PMC358779, printed p. 4143, reference 3. | context_only | The 1994 paper cites the 1992 Albertyn, van Tonder and Prior purification in FEBS Letters 308, pages 130–132. This identifies the earlier preparation cited in the antibody experiment. |
| gpdcycle-acetoin | PMID:8979347 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A8979347+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Europe PMC MED 8979347, abstract, anaerobic shift and HPLC. | context_only | The authors measured acetoin reduction to butanediol and increased carbon dioxide evolution in the double deletion strain. Rescue by an alternative electron acceptor can occur without the proposed peroxisomal cycle. |
| gpdcycle-ratios | https://pmc-oa-opendata.s3.amazonaws.com/PMC5561175.1/41467_2017_359_MOESM4_ESM.xlsx; Supplementary Data 2, sheet Supplementaryl Data 2, row 204, columns A–B and D–E. | context_only | The mean sonication and carbonate ratios for Gpd2 match row 296 of Supplementary Data 5. These tables describe the same fractionation study. Some individual experiment fields are missing. |
| lys-yhm2-protein | UniProtKB:Q04013 https://www.uniprot.org/uniprotkb/Q04013/entry; Q04013, genes[0], organism, sequence and UniProtKB cross-references 20, 32 and 35. | supports | The 314-residue S288C protein is encoded by YHM2 (YMR241W, SGD S000004854). The entry links it to the inner mitochondrial membrane and to citrate exchange with 2-oxoglutarate. |
| lys-yhm2-term | GO:0180056 https://www.ebi.ac.uk/QuickGO/term/GO:0180056; QuickGO result 0, preferred name, molecular function aspect, definition and PMID cross-reference. | supports | GO:0180056 represents citrate moving in one direction and 2-oxoglutarate moving in the other. The definition misspells the latter on both sides. The preferred name and the cited yeast experiment identify the substrate. |
| lys-yhm2-inner | PMID:9742088 https://pubmed.ncbi.nlm.nih.gov/9742088/; Abstract, localization and DNA association of the 314-residue Yhm2 protein. | supports | The authors located yeast Yhm2 in the mitochondrial inner membrane and reported association with mitochondrial DNA. The localization result provides no measurement of metabolite transport. |
| lys-yhm2-fraction | PMID:20371607 https://pubmed.ncbi.nlm.nih.gov/20371607/; Results on subcellular distribution, sucrose gradient and supplemental Figure S2. | supports | In oleate-induced yeast the authors report that Yhm2 followed the mitochondrial marker Mir1. The mitochondrial and peroxisomal markers overlapped in some fractions. They found no separate Yhm2 peak with the peroxisomal marker Fox3. |
| lys-yhm2-tag | PMID:20371607 https://pubmed.ncbi.nlm.nih.gov/20371607/; Experimental Procedures, expression and purification of Yhm2p. | supports | The reverse primer placed six histidines immediately before the stop codon. The authors expressed the pYES2 construct in yeast and purified the tagged protein from solubilized mitochondria by nickel affinity chromatography. |
| lys-yhm2-panel | PMID:20371607 https://pubmed.ncbi.nlm.nih.gov/20371607/; Figure 1A, Results on internal substrates and Experimental Procedures, transport assays. | supports | After one minute with 0.15 mM external labeled citrate and 20 mM internal substrate, citrate uptake with 2-oxoglutarate was about 3.7 mmol per minute per gram of protein. The small 2-oxoadipate signal was near background. The authors reported no exchange with this substrate. |
| lys-yhm2-efflux | PMID:20371607 https://pubmed.ncbi.nlm.nih.gov/20371607/; Figure 2B, compound additions, and Results on efflux of internal label. | supports | External 2-oxoglutarate or citrate drove loss of internal radiolabeled citrate. Buffer alone left most label inside for 30 minutes. The inhibitor control in the legend uses external citrate. It does not specify an inhibited 2-oxoglutarate challenge. |
| lys-yhm2-uni | PMID:20371607 https://pubmed.ncbi.nlm.nih.gov/20371607/; Figure 2A, filled versus open symbols and the uptake time courses. | supports | Labeled citrate and labeled 2-oxoglutarate each accumulated in vesicles preloaded with the same substrate. Uptake without an internal substrate was negligible. These time courses measure self-exchange. |
| lys-yhm2-kin | PMID:20371607 https://pubmed.ncbi.nlm.nih.gov/20371607/; Results on kinetic constants, paragraph between Figures 2 and 3. | supports | The authors measured labeled citrate uptake against internal 2-oxoglutarate and labeled 2-oxoglutarate uptake against internal citrate. Apparent Km values were 0.16 ± 0.05 mM for citrate and 1.2 ± 0.15 mM for 2-oxoglutarate. The reported maximal rates group both internal substrates for each tracer. |
| lys-yhm2-extract | PMID:20371607 https://pubmed.ncbi.nlm.nih.gov/20371607/; Figure 3, hatched bars and adjoining text on reconstituted mitochondrial extracts. | supports | With internal 2-oxoglutarate, citrate uptake over 15 minutes was greatest in the YHM2-pYES2 preparation, intermediate in parental yeast and lowest in the deletion strain. This assay used total mitochondrial extracts. It is distinct from the one-minute assay with purified protein. |
| lys-yhm2-pools | PMID:20371607 https://pubmed.ncbi.nlm.nih.gov/20371607/; Figure 9A–B, cytosolic 2-oxoglutarate, acetate-grown yeast. | supports | Without peroxide the mean cytosolic 2-oxoglutarate level was higher in the YHM2 deletion than in wild type. The legend assigns significance only to the double deletion in this comparison. With peroxide the single deletion had significantly less 2-oxoglutarate than wild type. |
| lys-yhm2-shuttle | PMID:20371607 https://pubmed.ncbi.nlm.nih.gov/20371607/; Discussion on the NADPH shuttle and Figure 12, matrix and cytosol arrows. | context_only | The proposed shuttle sends citrate from the matrix to the cytosol and 2-oxoglutarate into mitochondria. It couples the movement to isocitrate dehydrogenases in different compartments. This direction would draw from the cytosolic 2-oxoglutarate pool. |
| lys-yhm2-genetics | PMID:28784321 https://pubmed.ncbi.nlm.nih.gov/28784321/; PubMed abstract, separate nitrogen and lysine growth comparisons. | supports | On glucose the authors report individual carrier complementation of the nitrogen growth defect. In the lysine-prototrophic derivatives, lysine rescued the triple deletion and 2-aminoadipate did so less effectively. The abstract reports neither respiratory deficiency nor unstable mitochondrial DNA in the triple mutant. |
| lys-yhm2-export | PMID:28784321 https://pubmed.ncbi.nlm.nih.gov/28784321/; PubMed abstract, authors’ interpretation of the triple deletion. | context_only | The authors infer reduced matrix export of 2-oxoglutarate for glutamate production and of 2-oxoadipate for lysine production. The abstract does not report a labeled exchange experiment assigning both substrates to Yhm2. |
| lys-yhm2-rna | PMID:41401048 https://pmc.ncbi.nlm.nih.gov/articles/PMC12751075/; Figure 7A and Results, CTP1, ODC1 and ODC2 measurements in wild type and the YHM2 deletion. | context_only | In the YHM2 deletion, the ODC1 and ODC2 transcript signals were higher after five hours with NaCl than without it. The figure uses different vertical scales for the two genes. These measurements concern RNA abundance in rich medium. |
| lys-yhm2-alternative | PMID:41401048 https://pmc.ncbi.nlm.nih.gov/articles/PMC12751075/; Figure 8A–B and Discussion on compensation in the absence of Yhm2. | context_only | The proposed stress model imports 2-oxoglutarate in exchange for citrate via Yhm2. In its absence the authors propose Odc2-mediated exchange with malate. Neither panel measures flux from 2-oxoadipate to lysine. |
| lys-yhm2-figure2 | PMID:20371607 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0d98/2878499/d77f553dbcdb/zbc0271019310002.jpg; Figure 2A and B, uptake and efflux traces. | context_only | In A the open symbols stay near zero. In B the counts fall from about 37,000 to about 10,000 after external 2-oxoglutarate. Despite the efflux label, the plotted values fall as label leaves. Buffer and the inhibited citrate condition stay near the initial value. |
| lys-yhm2-pool3 | PMID:20371607 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0d98/2878499/34aa34eb4b21/zbc0271019310003.jpg; Figure 3, internal 2-oxoglutarate bars and vertical axis. | context_only | The approximate uptake values are 0.60, 0.16 and 0.04 mmol per gram of protein in 15 minutes for YHM2-pYES2, parental and deletion extracts, respectively. The vertical axis measures accumulated label over a different interval from Figure 1. |
| lys-yhm2-pool9 | PMID:20371607 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0d98/2878499/ceed050088bc/zbc0271019310009.jpg; Figure 9, bottom panels, single and double deletions. | context_only | In the untreated group only the double deletion carries a significance mark for increased cytosolic 2-oxoglutarate. The stressed YHM2 deletion is below wild type. Panels A and B use different scales. |
| lys-yhm2-figure12 | PMID:20371607 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0d98/2878499/d68ec61982c2/zbc0271019310012.jpg; Figure 12, matrix and cytosol arrows. | context_only | The diagram sends citrate toward cytosolic Aco1 and 2-oxoglutarate toward matrix Idp1. The placement of cytosolic Idp2 and mitochondrial Idp1 describes a proposed redox shuttle. It cannot establish precursor delivery during lysine synthesis. |
| lys-yhm2-osmo7 | PMID:41401048 https://pmc-oa-opendata.s3.amazonaws.com/PMC12751075.1/bcj-482-24-BCJ20253414-g007.jpg; Figure 7A and Methods on W303-1B derivatives. | context_only | In the YHM2 deletion the ODC1 means are approximately 0.03 and 0.22 without and with salt. The ODC2 pair is about 0.25 and 1.65. The ODC1 stress bar exceeds the wild-type stress bar despite the general description of recovery to comparable levels. These are relative transcript measurements. |
| lys-yhm2-osmo8 | PMID:41401048 https://pmc-oa-opendata.s3.amazonaws.com/PMC12751075.1/bcj-482-24-BCJ20253414-g008.jpg; Figure 8A and B, proposed stress response. | context_only | Both panels draw 2-oxoglutarate entering mitochondria. The outward arrow represents citrate through Yhm2 in A and malate through Odc2 in B. Neither panel places 2-oxoadipate on the outward arrow. |
| lys-yhm2-carbon | DOI:10.1007/s12210-018-0687-6 https://ricerca.uniba.it/handle/11586/213458; Repository abstract, lines 9–10, carbon source comparison. | context_only | In medium lacking glutamate, the triple deletion showed a growth defect with glucose but grew like wild type on nonfermentable carbon sources. This comparison concerns glutamate synthesis. |
| lys-yhm2-exchange | DOI:10.1007/s12210-018-0687-6 https://ricerca.uniba.it/handle/11586/213458; Repository abstract, lines 10–11, reconstitution of mitochondrial extracts. | context_only | The authors measured 2-oxoglutarate self-exchange in vesicles reconstituted with mitochondrial extracts. They report no activity with the triple deletion and activity with wild type. This test neither isolates Yhm2 nor uses 2-oxoadipate as a counter-substrate. |
| lys-yhm2-gdh | DOI:10.1007/s12210-018-0687-6 https://ricerca.uniba.it/handle/11586/213458; Repository abstract, lines 11–12, transcript measurements and interpretation. | context_only | In both backgrounds GDH1 expression was higher on glucose and GDH3 expression higher on lactate. The authors propose different sites of glutamate synthesis. Transcript levels do not identify the compartment of synthesis directly. |
| lys-aro8-form | CHEBI:58451 https://www.ebi.ac.uk/chebi/CHEBI%3A58451; ChEBI 255, CHEBI:58451 and CHEBI:597326, labels, formulas and charges. | supports | Pyridoxamine phosphate (PMP) is represented by C8H12N2O5P with charge −1 and pyridoxal phosphate (PLP) by C8H8NO6P with charge −2. These formal species distinguish the amino and aldehyde forms. The crystal structure cannot establish their protonation states. |
| lys-aro8-first | CHEBI:58451 https://www.ebi.ac.uk/chebi/CHEBI%3A58451; ChEBI 255, formula and charge for 29985, 597326, 16810 and 58451. | supports | Glutamate plus PLP and 2-oxoglutarate plus PMP each give C13H16N2O10P with total charge −3. This balance counts the bound cofactor by its formal composition and omits the individual covalent intermediates. |
| lys-aro8-last | CHEBI:58451 https://www.ebi.ac.uk/chebi/CHEBI%3A58451; ChEBI 255, formula and charge for 58451, 57499, 597326 and 58672. | supports | PMP plus 2-oxoadipate and PLP plus L-2-aminoadipate each give C14H18N2O10P with charge −3. Both cofactor forms cancel when the two proposed reactions are added. |
| lys-aro8-sum | RHEA:12603 https://www.rhea-db.org/rhea/12603; Rhea 12603, substrates on 12601_R and products on 12601_L, contains1 links and ChEBI identities. | supports | One L-glutamate and one 2-oxoadipate yield one 2-oxoglutarate and one L-2-aminoadipate. The directional entry specifies the overall reaction without assigning a cofactor intermediate or a yeast enzyme. |
| lys-aro8-plp | PMID:5344128 https://www.researchgate.net/publication/17825308_Enzymatic_and_Physiological_Properties_of_the_Yeast_Glutamate-a-Ketoadipate_Transaminase; Matsuda et al., Figure 1 and accompanying text on PLP dependence, lines 331–343 and 506–514. | supports | The authors varied pyridoxal phosphate at fixed glutamate and 2-oxoadipate concentrations and followed aminoadipate formation with each yeast transaminase fraction. This measures the complete reaction. The fractions lack gene assignments. |
| lys-aro8-donors | PMID:5344128 https://www.researchgate.net/publication/17825308_Enzymatic_and_Physiological_Properties_of_the_Yeast_Glutamate-a-Ketoadipate_Transaminase; Matsuda et al., substrate specificity, Table I and lines 467–493. | supports | Both yeast fractions used glutamate with 2-oxoadipate. The first also used aspartate. With aminoadipate as donor, 2-oxoglutarate served as acceptor much more effectively in the second fraction relative to its forward activity. |
| lys-aro8-geometry | PMID:23893908 https://pubmed.ncbi.nlm.nih.gov/23893908/; PMC3795499, Cofactor binding, Figure 2 and discussion of Supporting Figure S3B. | supports | The authors compare PMP in chain C with the Lys305 adduct in chain D. The phosphates occupy similar positions, but the ring turns about 16° away from Lys305 and the PMP amine points toward the proposed 2-oxo acid site. The comparison is between subunits of a crystal. |
| lys-aro8-state | PMID:23893908 https://pubmed.ncbi.nlm.nih.gov/23893908/; PMC3795499, Cofactor binding, Figure 2 and Supporting Figure S3A. | supports | The density beyond the ring in B and C led the authors to model PMP. Only D clearly showed the internal aldimine with Lys305. In A the density did not distinguish the terminal oxygen or nitrogen. Crystal packing could contribute to the asymmetry. |
| lys-aro8-buffer | PMID:23893908 https://pubmed.ncbi.nlm.nih.gov/23893908/; PMC3795499, substrate recognition, Figure 2B and Supporting Figure S4. | supports | A partially ordered HEPES molecule lies beside PMP in the substrate cleft. Its sulfonate contacts Asn220, Arg470 and the backbone of Gly43 from the other subunit. The authors infer carboxylate recognition by comparison with homologs. The bound molecule is buffer. |
| lys-aro8-donor | PMID:23893908 https://pubmed.ncbi.nlm.nih.gov/23893908/; PMC3795499, Introduction and discussion of Lys26 and amino donor specificity. | context_only | The authors describe the glutamate-dependent biosynthetic reaction but report higher catalytic efficiencies for phenylalanine and tyrosine than for glutamate in the earlier kinetic study. Their structural results leave the donor used in the cell open. |
| lys-aro8-spectrum | PMID:21982920 https://pubmed.ncbi.nlm.nih.gov/21982920/; Europe PMC MED 21982920, abstract, spectral response to α-ketoadipate at pH 7.1. | context_only | Adding 2-oxoadipate to free enzyme replaced the 343 nm absorption maximum with maxima at 328 and 424 nm. This perturbation alone cannot identify the PMP complex or demonstrate aminoadipate production. The pH profiles include a tyrosine series. |
| lys-aro8-dist | DOI:10.2210/pdb4je5/pdb https://www.rcsb.org/structure/4JE5; 4JE5, model 1, author residue 305 and PMP 1000, Cartesian distances from C4A or LLP C4′ to NZ. | supports | The C4′ to NZ distance in LLP305 of chain D is 1.35 Å. The corresponding distances from PMP C4A to Lys305 NZ are 3.27 and 3.70 Å for the two half-occupancy conformers in B and 2.96 Å in C. These are distances calculated from the deposited model. |
| lys-aro8-anchor | DOI:10.2210/pdb4je5/pdb https://www.rcsb.org/structure/4JE5; 4JE5, model 1, PMP 1000 O1P in B and C, LLP305 OP1 in D and adjacent Tyr105 OH. | supports | The modeled cofactor phosphate lies near Tyr105 of the other subunit. Oxygen separations are 2.72 Å for B to A, 2.73 Å for C to D and 2.57 Å for D to C. This contact persists across the different modeled cofactor forms. |
| lys-aro8-tag | DOI:10.2210/pdb4je5/pdb https://www.rcsb.org/structure/4JE5; 4JE5, struct_ref_seq_dif, entries 1–12 and atom_site, model 1. | supports | The four polymer sequences include Gly, His and Met before the P53090 sequence. The tag remnant identifies the structural construct. The modeled PMP residues in B and C are separate from Lys305, whereas D contains the modified residue LLP305. |
| lys-aro8-tracer | PMID:9491082 https://pubmed.ncbi.nlm.nih.gov/9491082/; Urrestarazu et al., pp. 231–232, Determination of aminotransferase activities, glutamate and 2-oxoadipate assay | supports | With 2-oxoadipate as acceptor, the authors measured chromatographically separated carbon-14 labeled 2-oxoglutarate formed from uniformly labeled L-glutamate in desalted yeast extracts. They report means of at least two experiments. This assay followed the keto acid product. |
| lys-aro8-tetrad | PMID:9491082 https://pubmed.ncbi.nlm.nih.gov/9491082/; Urrestarazu et al., Table 1 on p. 231, Results on p. 234 and Table 5B on p. 236, L-glutamate plus 2-oxoadipate | supports | In the aro9-1 pair the specific activity was 158 for 30151a (ARO8) and 65 for 30151b (aro8-2). In the ARO9 pair it was 164 for 30151d (ARO8) and 80 for 30151c (aro8-2), in nmol/min/mg protein. Activity persisted in both aro8 extracts. These are not measurements in S288C. |
| lys-aro8-reverse | PMID:19342587 https://pubmed.ncbi.nlm.nih.gov/19342587/; King et al., Figure 2 and caption, manuscript pp. 7 and 10, and Table 1 rows 5, 15 and 18 on p. 12 | context_only | The red YGL202W, green YJL060W and blue YER152C traces rose above the YDL168W and no-protein controls. The red trace was highest. These absorbance traces do not measure relative lysine synthesis rates in cells. |
| lys-aro8-plane | DOI:10.2210/pdb4je5/pdb https://www.rcsb.org/structure/4JE5; 4JE5 model 1, chains C and D, common Cα coordinates and ring atoms N1, C2, C3, C4, C5 and C6 of PMP1000 and LLP305. | context_only | After least-squares alignment of 490 corresponding alpha carbons, the acute angle between the two fitted cofactor ring planes is 18.9°. The phosphorus atoms are 0.33 Å apart in the superposition. This independent measurement compares the deposited states and does not track motion. |
| lys-sym1-lys | PMID:36899826 https://pmc-oa-opendata.s3.amazonaws.com/PMC10000845.1/cells-12-00692-s001.zip; Supplementary Table S1, for metabo, H70:M70, and Table S3, anova_posthoc, row 2. Group labels in S1, rows 1–3. | context_only | The mean normalized lysine signal in the cytoplasmic fraction was 40.92 in BY4741 and 24.73 in sym1Δ, calculated from three values per strain. The Tukey comparisons include this pair. |
| lys-sym1-growth | DOI:10.3390/cells12050692 https://doi.org/10.3390/cells12050692; BioC document 10000845, offsets 5244, 5497, 11093 and 27346. Results 3.2 and Figure 5. | context_only | After five days on galactose plates without lysine, the authors report no growth of sym1Δ at 19, 23 or 30 °C. The mutant grew on complete medium and on medium lacking arginine. |
| lys-sym1-control | PMID:36899826 https://pmc-oa-opendata.s3.amazonaws.com/PMC10000845.1/cells-12-00692-s001.zip; Supplementary Figure S1, right panel. Compare SCGal, SCGal minus lysine and the four rows with added lysine. | context_only | Mutant spots are visible on complete medium and with additional lysine. The mutant dilution series remains shorter than that of BY4741 even at the highest lysine supplement shown. |
| lys-sym1-aaa | PMID:36899826 https://pmc-oa-opendata.s3.amazonaws.com/PMC10000845.1/cells-12-00692-s001.zip; Supplementary Table S1, for metabo, B6:M6, and Table S3, anova_posthoc, row 65. Group labels in S1, rows 1–3. | context_only | For 2-aminoadipate, the table records three zeros in the BY4741 cytoplasmic fraction and three positive values in sym1Δ. The Tukey comparisons include this cytoplasmic pair. All six mitochondrial entries read NA. |
| lys-sym1-intermediates | PMID:36899826 https://pmc-oa-opendata.s3.amazonaws.com/PMC10000845.1/cells-12-00692-s001.zip; Supplementary Figure S1, left panel, rows below SCGal minus lysine. | context_only | Adding homocitrate, homoaconitate, 2-ketoadipate or 2-aminoadipate to medium lacking lysine did not restore the BY4741 growth pattern in sym1Δ. The panel does not include a saccharopine supplement. |
| lys-sym1-sac | PMID:36899826 https://pmc-oa-opendata.s3.amazonaws.com/PMC10000845.1/cells-12-00692-s001.zip; Supplementary Table S1, for metabo, B94:M94, and Table S3, anova_posthoc, row 61. Group labels in S1, rows 1–3. | context_only | The mean normalized cytoplasmic saccharopine signal was 0.0103 in BY4741 and 0.1071 in sym1Δ, calculated from three entries per strain including one BY4741 zero. The Tukey comparisons include this pair. All six mitochondrial entries read NA. |
| lys-sym1-method-link | PMID:36899826 https://pmc-oa-opendata.s3.amazonaws.com/PMC10000845.1/PMC10000845.1.xml; PMC10000845.1, section 2.1, body paragraph 5 and references 2 and 3. | context_only | The authors name BY4741 and its sym1 deletion derivative. They refer to two earlier papers for culture conditions and mitochondrial isolation. |
| lys-sym1-method-mixture | PMID:29628813 https://pmc-oa-opendata.s3.amazonaws.com/PMC5878833.1/PMC5878833.1.xml; PMC5878833.1, body paragraphs 5 and 10. Isolation of mitochondria and the cytoplasm, and Results on inner membrane integrity. | context_only | The authors collected the supernatant after pelleting mitochondria. They describe this fraction as cytosol together with the organelles that remained in the supernatant. |
| lys-sym1-method-supernatant | PMID:31694329 https://pmc-oa-opendata.s3.amazonaws.com/PMC6918159.1/PMC6918159.1.xml; PMC6918159.1, section 4.3, Mitochondria Isolation, body paragraph 15. | context_only | The heat stress study also defines cytoplasm operationally as the supernatant recovered after pelleting mitochondria. It tested different conditions from the Sym1 comparison. |
| lys1-fusion-model | PMID:28928432 https://pubmed.ncbi.nlm.nih.gov/28928432/; PMC5605654, Results Sec2, paragraph introducing Figure 4C–F, cytosolic NAD hypothesis and chromosomal tag. | supports | The authors propose that cytosolic NAD⁺ supports Lys1 when its targeting signal is masked. In mdh3Δ gpd1Δ cells the chromosomal C-terminal mCherry fusion gave a cytosolic signal and restored growth without added lysine. The experiment did not trace the cofactor. |
| lys1-fusion-localization | PMID:35563734 https://doi.org/10.3390/cells11091426; PMC9104712, Results 3.5 and Figure 5C–D, Lys1 with GFP at the C terminus. | supports | During lysine deprivation, Lys1 with a C-terminal GFP tag and the Pls1 reporter both showed cytosolic localization. The authors cite earlier work for lysine synthesis after mistargeting. These images address localization. |
| lys1-fusion-rescue | PMID:37729018 https://pubmed.ncbi.nlm.nih.gov/37729018/; PMC10848938, Results on Lys1 mutants, opening paragraph citing Figures S8 and S9. | supports | The authors report that Lys1 with a C-terminal GFP tag restores growth without lysine in cells lacking LYS1. They attribute the cytosolic location to masking the targeting signal and cite the earlier localization study. |
| lys1-fusion-background | PMID:37729018 https://pubmed.ncbi.nlm.nih.gov/37729018/; PMC10848938, Materials and Methods, yeast strains, opening sentences and Table S8 citation. | context_only | The authors distinguish the RHY2863 screen background derived from S288C from the other strains derived from BY4741. The complementation controls can be identified separately in Table S8. |
| lys1-fusion-integration | DOI:10.1091/mbc.E23-06-0248 https://pmc-oa-opendata.s3.amazonaws.com/PMC10848938.1/mbc-34-ar125-s001.pdf; Supplemental Figure S9A, PDF pp. 14–15, first two patches of the upper row on the −Leu and −Lys plates. | supports | In the single-copy integration series, the Lys1-GFP and empty-vector patches both grew with lysine supplied. Without lysine the Lys1-GFP patch was dense and the empty-vector patch faint. The assay reports outgrowth after two days, without a rate measurement. |
| lys1-fusion-cen | DOI:10.1091/mbc.E23-06-0248 https://pmc-oa-opendata.s3.amazonaws.com/PMC10848938.1/mbc-34-ar125-s001.pdf; Supplemental Figure S9B, PDF pp. 14–15, Lys1-GFP and empty-vector controls in the CEN series. | supports | With the CEN plasmid, the wild-type Lys1-GFP fusion again supported visible outgrowth without lysine. The empty-vector patch was faint. Both controls grew on the plate supplied with lysine. The comparison does not measure plasmid copy number. |
| lys1-fusion-constructs | DOI:10.1091/mbc.E23-06-0248 https://pmc-oa-opendata.s3.amazonaws.com/PMC10848938.1/mbc-34-ar125-s001.pdf; Supplemental Table S7, PDF p. 39, pRH2961 and pRH2896. | supports | The integrating plasmid pRH2961 and centromeric plasmid pRH2896 both place LYS1-GFP under the TDH3 promoter. The tag follows Lys1. Neither construct tests expression from the native LYS1 promoter. |
| lys1-fusion-strains | DOI:10.1091/mbc.E23-06-0248 https://pmc-oa-opendata.s3.amazonaws.com/PMC10848938.1/mbc-34-ar125-s001.pdf; Supplemental Table S8, PDF p. 41, RHY10528, RHY10938, RHY11208 and RHY11322. | supports | RHY10528 is BY4741 with LYS1 replaced by KanMX. RHY10938 and RHY11208 carry pRH2961 and pRH2896 in that background. The separate screen strain RHY11322 also carries hrd2-1 and lacks PDR5. |
| lys1-fusion-stability | DOI:10.1091/mbc.E23-06-0248 https://pmc-oa-opendata.s3.amazonaws.com/PMC10848938.1/mbc-34-ar125-s001.pdf; Figure S8, supplementary PDF p. 13, fluorescence at 0 and 3 hours. | context_only | The signal remained near 90% or higher with either vehicle or MG132 in a pdr5Δ strain. The experiment does not establish the protein amount or catalytic rate in the Figure S9 patches. |
| lys1-fusion-prose | PMID:37729018 https://pubmed.ncbi.nlm.nih.gov/37729018/; Results on Lys1, paragraph introducing Figure 3, Figure 3 caption and FoldX methods. | context_only | The prose names I254N and PDB 2Q99. The caption and FoldX methods refer to 2QRL. The wild-type growth comparison requires neither a substitution nor a structural calculation. |
| lys1-fusion-key | DOI:10.1091/mbc.E23-06-0248 https://pmc-oa-opendata.s3.amazonaws.com/PMC10848938.1/mbc-34-ar125-s001.pdf; Figure S9A and Tables S4, S7 and S8, PDF pp. 14, 36, 39 and 43. | context_only | The plate key, the model table, pRH3135 and RHY11712 use I245N. Table S4 identifies 2Q99. The variant designation differs from the text and the structure designation differs from the methods. |
| lys1-fusion-sequence | UniProtKB:P38998 https://rest.uniprot.org/uniprotkb/P38998.json; Reviewed P38998, sequence.value, positions 245 and 254 and terminal residues, plus PDB cross-references. | context_only | The S288C protein has Ile245, Lys254 and terminal SRL. Both 2Q99 and 2QRL map to Lys1. The sequence supports the plate label over the prose but cannot verify a plasmid insert or establish which structure the calculation used. |
| lys-apex-matrix | PMID:31323700 https://doi.org/10.1111/febs.15007; Figure 3A–D, pp. 330–331, Table 2, RJY5156 and RJY5158, and Methods, p. 340. | supports | In semipermeabilized yeast, heavy labeling used matrix-targeted APEX2, medium labeling used cytosolic APEX2 and the light control lacked peroxide. The analysis compared matrix with control (H/L) and matrix with cytosol (H/M). The strains carry lys2 and received labeled lysine. |
| lys-apex-filter | DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip; Table S2, ColumnExplanation, rows 15–17, and proteinGroups_R16_APEX_mito, columns H–M and AC. | context_only | The spreadsheet lists raw ratios and log₂ ratios normalized using the FP-A reference set. H/L and H/M use different comparators. Column AC reports whether a protein group passed the matrix filter. A missing ratio carries the text NA. |
| lys-apex-missed | DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip; Table S2, proteinGroups_R16_APEX_mito, columns C–D, H–J and AC, including rows 74, 76, 79, 85, 86, 88 and 96. | supports | Of 813 groups with all three ratios, 78 passed. Seven of the 83 quantified positive controls failed the matrix filter, including Aat1, Pdb1, Yhm2 and Mas2. An individual failure cannot exclude a matrix pool. |
| lys-apex-chrom | PMID:31323700 https://doi.org/10.1111/febs.15007; Figure 4A–E, pp. 331–333, Table 2, RJY5156 and RJY5157, and Methods, p. 340. | supports | For chromatin proximity the heavy sample used APEX2 fused to histone Htb1. Cytosolic APEX2 and the control without peroxide served as comparators. The study retained 218 proteins. The assay measured proximity and did not follow homocitrate synthesis or movement. |
| lys-apex-nuc | DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip; Table S2, proteinGroups_R18_APEX_chrom, rows 172 and 211, columns A–J and Z. | supports | The Lys20 and Lys21 groups both passed the Htb1 filter. The spreadsheet’s log₂ H/L and H/M values were 7.783 and 0.328 for Lys20, and 2.193 and 0.293 for Lys21. The study classified both as positive controls before applying the filter. |
| lys-apex-series | DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip; Table S1, proteins_R11R12R13R14, rows 1539 and 2284, columns A–I. | context_only | Lys20 had 33, 22, 3 and 0 distinct peptides in R11–R14. Lys21 had 32, 22, 4 and 0. R11 used the Htb1 fusion, R13 used the matrix probe and R12 and R14 used cytosolic APEX2. The two cytosolic runs differ. Counts from this series are separate from the R16 ratios. |
| lys-apex-synth | DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip; Table S2, proteinGroups_R16_APEX_mito, rows 737 and 804, columns A–F, H–M and AC. | supports | The raw matrix-to-cytosol ratios were 0.0299 for Lys20 and 0.0687 for Lys21. The normalized log₂ H/L and H/M values were 1.958 and −3.896 for Lys20, and −0.179 and −2.698 for Lys21. Neither protein passed the matrix filter. |
| lys-apex-aco | DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip; Table S2, proteinGroups_R16_APEX_mito, rows 22 and 65, columns A–F, H–M and AC. | supports | Aco1 and Aco2 passed the matrix filter. Their groups contained 24 and nine peptides, respectively. The normalized log₂ H/L and H/M values were 5.543 and 5.220 for Aco1 and 3.368 and 3.278 for Aco2. The groups list P19414 and P39533 separately. |
| lys-apex-lys12 | DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip; Table S2, proteinGroups_R16_APEX_mito, row 24, columns A–F, H–M and AC. | supports | The P40495 group identifies Lys12 with six peptides. Its normalized log₂ H/L and H/M values were 5.260 and 5.067. It passed the matrix filter. |
| lys-apex-lys4 | DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip; Table S2, proteinGroups_R16_APEX_mito, row 906, columns A–F, H–M and AC. | context_only | Lys4 (P49367) appears as a matrix reference protein with seven peptides. All three ratios are NA. The FAIL label therefore supplies no quantitative comparison between the matrix and cytosolic probes. |
| lys-apex-aro8 | DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip; Table S2, proteinGroups_R16_APEX_mito, row 612, columns A–F, H–M and AC. | supports | Aro8 (P53090) had 11 peptides and a matrix-to-cytosol ratio of 0.126. The normalized log₂ H/L and H/M values were 0.030 and −1.820. The protein did not pass the matrix filter. |
| lys-apex-lys9 | DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip; Table S2, proteinGroups_R16_APEX_mito, row 381, columns A–F, H–M and AC. | supports | Lys9 (P38999) had six peptides and a matrix-to-cytosol ratio of 0.244. The normalized log₂ H/L and H/M values were 0.434 and −0.868. The protein did not pass the matrix filter. |
| lys-apex-pair | DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip; Table S1, proteins_R11R12R13R14, rows 1164 and 1610, columns A–I. | context_only | The cytosolic R12 run recovered eight Lys9 and 15 Aro8 peptides. Neither protein yielded a peptide in the matrix R13 run or in the second cytosolic run R14. These counts alone cannot assign a compartment. |
| lys-apex-lys1 | DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip; Table S2, proteinGroups_R16_APEX_mito, row 141, columns A–F, H–M and AC. | context_only | The group for Lys1 (P38998) had two peptides. Its normalized log₂ H/L was −0.273 and H/M was 0.557. It failed the matrix filter. These comparisons do not measure substrate delivery to peroxisomes. |
| lys-apex-denominators | PMID:31323700 https://doi.org/10.1111/febs.15007; Figure 4D–E and caption, p. 333. | context_only | The figure reports 1,153 quantified proteins, a comparison set of 191 known chromatin proteins and 218 proteins in the final cluster. |
| lys-apex-gal11 | DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip; Table S2, proteinGroups_R18_APEX_chrom, columns C–G and Z, including row 599. | context_only | Requiring all three ratios gives 1,153 groups and 190 TP entries. Requiring H/L and H/M gives 1,154 groups and 191 TP entries. GAL11 has both ratios but lacks M/L. I retained the workbook calls. |
| lys-apex-controls | DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip; Table S2, proteinGroups_R18_APEX_chrom, columns C, D and Z, including rows 61 and 234. | context_only | Among 218 groups passing the Htb1 filter were 124 TP, 81 Others, five FP-A and eight FP-B entries. The last two classes include Om45 and Pdi1. The filter alone cannot establish stable chromatin residence. |
| lys-apex-lys1-lys2 | DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip; Table S2, proteinGroups_R18_APEX_chrom, rows 73 and 210, columns A–J and Z. | context_only | The P07702 and P38998 groups for Lys2 and Lys1 passed the Htb1 filter in the Others class. Their H/M ratios were 2.4711 and 2.1543. Neither result identifies a nuclear reaction. Detection of Lys2 peptides in a lys2 background cannot establish a functional reductase. |
| lys-citrate-protein | PMID:20371607 https://pubmed.ncbi.nlm.nih.gov/20371607/; Experimental Procedures, expression and purification of Yhm2p. Results, purification preceding the transport measurements. | supports | The authors expressed yeast Yhm2 with six histidines at the C terminus, purified it from mitochondria on a nickel column and confirmed its identity by MALDI-TOF mass spectrometry. The purified protein migrated near 34 kDa. |
| lys-citrate-blot | DOI:10.1074/jbc.M109.097188 https://sgd-prod-upload.s3.amazonaws.com:443/S000259398/20371607.zip; Supplement, p. 1 caption and p. 3, Figure S1A and B, lanes 1–4. | supports | The anti-Yhm2 blot shows a faint band near 34 kDa in parental mitochondria, no corresponding band in the deletion lane and a strong band in mitochondria from cells expressing YHM2 on pYES2. The purified preparation in lane 4 gives a band at the same position. |
| lys-citrate-tracer | PMID:20371607 https://pubmed.ncbi.nlm.nih.gov/20371607/; Experimental Procedures, reconstitution and transport assays. Results, citrate self-exchange controls before Figure 1. | supports | The investigators added labeled substrate to reconstituted vesicles at 25 °C and used the first minute of uptake to estimate the initial rate. The control received the stopping inhibitors with the tracer. Boiling Yhm2 before reconstitution abolished detectable citrate self-exchange. |
| lys-citrate-competition | PMID:20371607 https://pubmed.ncbi.nlm.nih.gov/20371607/; Results, kinetic constants of purified reconstituted Yhm2p, final two sentences of the paragraph reporting the double-reciprocal plots. | supports | 2-Oxoglutarate competitively inhibited uptake of labeled citrate in exchange for citrate. The reported inhibition constant was 1.2 ± 0.12 mM, with four experiments per inhibitor. The readout was citrate self-exchange. |
| lys-citrate-rates | PMID:20371607 https://pubmed.ncbi.nlm.nih.gov/20371607/; Results, kinetic constants of purified reconstituted Yhm2p, initial uptake and half-saturation measurements. | supports | Either internal citrate or internal 2-oxoglutarate supported uptake of each tracer. Grouping both internal substrates, maximal rates in mmol per minute per gram of protein were 9.8 ± 1.2 for citrate and 10.3 ± 2.1 for 2-oxoglutarate. The apparent Km for 2-oxoglutarate uptake was 1.2 ± 0.15 mM. |
| lys-citrate-sucrose | DOI:10.1074/jbc.M109.097188 https://sgd-prod-upload.s3.amazonaws.com:443/S000259398/20371607.zip; Supplement, p. 1 caption and p. 4, Figure S2A, activity profiles and immunoblots of odd-numbered fractions. | supports | In oleate-induced UTL-7A cells the main Yhm2 and Mir1 bands coincided in sucrose fractions 15 and 17. The strongest Fox3 signal was in earlier fractions. The catalase and fumarase profiles overlapped near the mitochondrial peak. |
| lys-citrate-second | DOI:10.1074/jbc.M109.097188 https://sgd-prod-upload.s3.amazonaws.com:443/S000259398/20371607.zip; Supplement, p. 1 caption and p. 4, Figure S2B, Accudenz fractions 3–16. | supports | After a second separation, Fox3 and Pex11 were strongest in fractions 8 and 9. The main Yhm2 signal fell in fractions 13–15 with the mitochondrial marker Mir1. The blot shows no separate Yhm2 peak at the peroxisomal markers. |
| lys-citrate-background | PMID:20371607 https://pubmed.ncbi.nlm.nih.gov/20371607/; Results, subcellular distribution of Yhm2p, paragraph describing the two density gradients. | supports | The authors noted overlap with the peroxisomal fraction at fraction 15 in the first gradient. For the second experiment they used oleate-induced BJ1991 lacking POX1, enriched peroxisomes on sucrose and fractionated the enriched material on Accudenz. |
| lys-citrate-yph | DOI:10.1074/jbc.M109.097188 https://sgd-prod-upload.s3.amazonaws.com:443/S000259398/20371607.zip; Supplement, p. 1, Table S1, YPH499 and the YHM2 and CTP1 deletion rows. | supports | The YPH499 parent carried lys2-801. The strain list places the YHM2 and CTP1 double deletion in this background, with HIS3 replacing YHM2 and KanMX3 replacing CTP1. This strain cannot establish the need for these carriers during lysine synthesis in a LYS2 strain. |
| lys-citrate-plate | PMID:20371607 https://pubmed.ncbi.nlm.nih.gov/20371607/; Experimental Procedures, yeast strains and growth conditions. Results and Figures 4 and 5A, acetate plates. | supports | The authors supplied nutrients required by each strain. On minimal medium with acetate the YHM2 and CTP1 double deletion grew better than the YHM2 and ZWF1 double deletion. On complete acetate medium without peroxide all grew. These plates tested carbon source and stress responses. |
| lys-citrate-w303 | PMID:30737343 https://pmc.ncbi.nlm.nih.gov/articles/PMC6450015/; Discussion, final paragraph before Materials and Methods, comparison with the lys2-801 strain. | supports | The authors deleted CTP1 and YHM2 in W303-1A carrying LYS2 to test for a lysine requirement. They report a phenotype similar to that of the earlier lys2-801 double mutant. They do not show the data or give growth measurements for this comparison. |
| lys-citrate-strains | DOI:10.1128/AEM.03136-18 https://sgd-prod-upload.s3.amazonaws.com:443/S000298182/30737343.zip; Supplement, p. 10, Table S2, Saccharomyces cerevisiae section. | supports | The table lists W303-1A, the vector control and three yhm2 deletion strains carrying the empty vector, yeast YHM2 or fungal yhmA. It does not list a strain lacking both CTP1 and YHM2. |
| lys-citrate-rescue | PMID:30737343 https://pmc.ncbi.nlm.nih.gov/articles/PMC6450015/; Results, complementation in S. cerevisiae, Figure 6. Materials and Methods, strains and media. | supports | The yhm2 single deletion grew poorly on 1% sodium acetate. Yeast YHM2 and the Aspergillus homolog yhmA each restored growth. All four rows grew on 2% glucose. The plate compares carbon sources and does not show a lysine supplementation series. |
| lys-citrate-identity | DOI:10.1128/AEM.03136-18 https://sgd-prod-upload.s3.amazonaws.com:443/S000298182/30737343.zip; Supplement, p. 1, Figure S1B, five ScYhm2 alignment segments. Compare UniProtKB Q04013. | supports | Removing the alignment gaps from ScYhm2 gives all 314 residues of the Q04013 reference sequence. The alignment identifies the yeast comparator. It does not establish the sequence of the W303-1A clone. |
| lys-citrate-minimal | PMID:20371607 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0d98/2878499/cc744595620e/zbc0271019310004.jpg; Figure 4, fourfold dilution series on minimal medium with acetate, rows 1, 2, 4 and 7. | context_only | The YHM2 and CTP1 double mutant has colonies in the third dilution position. The YHM2 and ZWF1 double mutant has little growth beyond the first two positions. Both strains share the lys2-801 background. |
| lys-citrate-complete | PMID:20371607 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0d98/2878499/26531d97e1a5/zbc0271019310005.jpg; Figure 5A, paired plates with acetate in complete medium, with and without peroxide. | context_only | All seven rows show growth across the untreated plate. Peroxide particularly reduces growth of the YHM2 and ZWF1 double mutant. This comparison measures sensitivity to oxidant in supplemented medium. |
| lys-citrate-complement | PMID:30737343 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/605c/6450015/66801faf9a84/AEM.03136-18-f0006.jpg; Figure 6, tenfold dilution series, columns SD and SA, four yeast strains. | context_only | The vector control and both complemented strains retain colonies at higher dilution on acetate than the yhm2 deletion with empty vector. The rows test YHM2 or yhmA complementation. None is labeled as a double deletion. |
| lys-citrate-dissertation | Kadooka-2020 https://ir.kagoshima-u.ac.jp/record/15152/files/Diss_%E9%96%80%E5%B2%A1_%E5%8D%83%E5%B0%8B_RNK960_2020.pdf?download=1; Kagoshima University dissertation, record 15152, PDF pp. 23, 51 and 60, Table 3.1, Figure 3.12 and the last paragraph on yeast in the chapter discussion. | context_only | The thesis lists the W303-1A parent and reports complementation of the single deletion. The discussion also describes the LYS2 double mutant and marks the comparison as data not shown. This is the same research group and comparison. |
| lys-citrate-by4742 | PMID:38339147 https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10855732/fullTextXML; Materials and Methods, BY4742 and YBR291c and YMR241w disruption strains. | context_only | The BY4742 parent and both single deletion strains carry lys2Δ0. The experiment compares glucose with ethanol. It cannot establish whether the carriers are required in a strain able to synthesize lysine. |
| lys-storage-yid | UniProtKB:Q12010 https://rest.uniprot.org/uniprotkb/Q12010.json; Q12010, genes[0], organism and uniProtKBCrossReferences[22, 37, 39, 42, 43]. | supports | The reviewed S288C entry identifies YPQ1 at YOL092W as SGD S000005452. It assigns vacuolar membrane localization and lysine transport. The SGD export annotation cites PMID 42114997. The import annotation refers to a different experiment. |
| lys-storage-vid | UniProtKB:P53273 https://rest.uniprot.org/uniprotkb/P53273.json; P53273, genes[0], organism and uniProtKBCrossReferences[20, 34, 38]. | supports | The reviewed S288C entry identifies VSB1 at YGR125W as SGD S000003357 and places the protein in the vacuolar membrane. The SGD lysine import annotation uses the mutant phenotype in PMID 42114997. |
| lys-storage-membrane | GO:0005774 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0005774; QuickGO GO:0005774, definition. | supports | This membrane separates the vacuolar contents from the cytoplasm. |
| lys-storage-transport | GO:0015189 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0015189; QuickGO GO:0015189, name and definition. | supports | This activity moves L-lysine across a membrane. The term does not specify an organelle or direction. |
| lys-storage-import | GO:0090517 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0090517; QuickGO GO:0090517, definition. | supports | The destination for this transmembrane movement of L-lysine is the vacuole. |
| lys-storage-export | GO:0089707 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0089707; QuickGO GO:0089707, definition. | supports | In this process L-lysine crosses the vacuolar membrane toward the outside of the vacuole. |
| lys-storage-strain | PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/PMC13160679.1.xml; Methods, yeast strains and growth conditions. Results, opening analysis of lysine accumulation. | supports | The deletion and withdrawal series used derivatives of Σ1278b, which carries a premature stop in AVT4. The isotope switch used a separate BY4742 background. The study does not establish exact sequence identity with S288C. |
| lys-storage-pool | PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/PMC13160679.1.xml; Figure 1A and Results, single deletions, overexpression and double mutant. | supports | Soluble lysine decreased in vsb1Δ and increased in ypq1Δ cells. The double deletion resembled vsb1Δ. Overexpressing the corresponding genes from the TDH3 promoter produced opposite changes to the single deletions. |
| lys-storage-fraction | PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/PMC13160679.1.xml; Figure 1B and Results, CuCl2 permeabilization, UPLC and glutamate control. | supports | The authors report more than 85% of soluble lysine in the vacuolar fraction across the tested strains. These strain averages concern the tested growth conditions. They do not give a general conversion from whole-cell lysine to free cytosolic lysine. |
| lys-storage-label | PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/PMC13160679.1.xml; Figure 2B–C and E–F, cytochrome C permeabilization. | supports | Initial uptake gave no significant difference in panel C. In the rsp5 background, over 60% of recovered label from supplied 14C-lysine was vacuolar, compared with about 20% after VSB1 deletion. The signal includes derivatives. Panel E shows different total signals despite dose adjustment. |
| lys-storage-acid | PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/PMC13160679.1.xml; Figure 2E–F, bafilomycin A arm. | supports | After bafilomycin A treatment more label from lysine appeared in the cytosolic fraction of rsp5 cells. This implicates vacuolar acidification in accumulation without measuring proton coupling by Vsb1. |
| lys-storage-vtag | PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/PMC13160679.1.xml; Figure S3A–C and Results, Vsb1 truncations and substitutions. | supports | In vsb1Δ cells, plasmid-encoded Vsb1 with C-terminal GFP under the native promoter showed vacuolar rim staining with FM4-64. The authors report that the GFP tag interferes with activity and used untagged proteins for the functional tests. |
| lys-storage-rescue | PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/PMC13160679.1.xml; Figure S3D–E and Results, Vsb1 variants. | supports | Untagged full-length Vsb1 restored the lysine pool in vsb1Δ cells. D223A, Y227A and E278A gave low levels despite membrane targeting of the corresponding GFP fusions. E275A gave levels near the wild-type control. This assay measures accumulation, without identifying a binding site. |
| lys-storage-ytag | PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/PMC13160679.1.xml; Figure S5A–E and Results, Ypq1 turnover. | supports | Chromosomal C-terminal Ypq1-GFP gave a soluble lysine pool similar to the control. With lysine present, the fusion marked the vacuolar membrane in both the parent and lys2Δ cells. During starvation some lys2Δ cells showed luminal signal and the immunoblot showed free GFP. |
| lys-storage-rna | PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/PMC13160679.1.xml; Figure 4A and Methods, quantitative RT-PCR. | supports | LYS9 RNA normalized to TBP1 was similar with lysine present. After withdrawal, ypq1Δ cells showed an earlier and larger transient rise than the parent. The authors sampled every 20 minutes in four biological replicates. RNA levels fell after lysine resupply. |
| lys-storage-stock | PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/PMC13160679.1.xml; Figure 4B–D and Results, lysine starvation. | supports | Cells started with similar soluble lysine pools. Six hours after withdrawal, lys2Δ ypq1Δ cells retained about 65% of their initial pool, whereas lys2Δ cells retained little. Additional loss of Ypq2 and Ypq3 did not significantly change retention in this test. |
| lys-storage-growth | PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/PMC13160679.1.xml; Figure 4E, optical density after withdrawal. | supports | After growth with 416 µM lysine, lys2Δ cells grew less upon withdrawal if they also lacked Ypq1 or Vsb1. This experiment tested use of reserves in cells unable to synthesize lysine. |
| lys-storage-switch | PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/PMC13160679.1.xml; Methods, dynamic labeling. Results, Figure 5A–C and Table S2, FV1633 and FV1636. | supports | Both BY4742 derivatives lacked LYS2 and ARG4. FV1636 also lacked YPQ1. The medium switch replaced light lysine with [13C6,15N2]lysine. The control called WT in this experiment cannot make lysine de novo. |
| lys-storage-proxy | PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/PMC13160679.1.xml; Results, dynamic labeling, and Figure S7A. | supports | In the auxotrophic background the authors estimated that over 95% of soluble lysine was vacuolar by copper permeabilization with phenylalanine as a cytosolic marker. They therefore used soluble lysine turnover to approximate vacuolar turnover. |
| lys-storage-data | DOI:10.26508/lsa.202503520 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/LSA-2025-03520_Supplemental_Data_1.xlsx; Supplemental Data 1, renewal and growth (source), rows 7, 11, 15 and 79, 83, 87, columns A–G. Fig 5E renewal_fract_Tukey_HSD, rows 28 and 34. | supports | At 120 minutes, the three soluble lysine measurements per group give mean light fractions of 0.129 in the control and 0.265 in ypq1Δ. Growth dilution averaged 0.485 and 0.484. The soluble fractions differed in the Tukey comparison. The total lysine comparison gave adjusted P = 0.185. |
| lys-storage-model | DOI:10.26508/lsa.202503520 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/LSA-2025-03520_Supplemental_Data_1.xlsx; Supplemental Data 1, Fig 6 transport rates, rows 4, 7, 9 and 12, columns A–D. Fig 6 transport_rates_Tukey_HSD, rows 34 and 52. | supports | Estimated lysine export fell from 0.185 to 0.099 protein pools per hour with YPQ1 deletion in the simple model and from 0.708 to 0.204 in the detailed model. Both adjusted P values are below 0.001. The models fit the same labeling experiment. |
| lys-storage-reverse | PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/PMC13160679.1.xml; Figure 7A–B and Results, Ypq1 in acidification-deficient cells. | supports | The rsp5 vph1Δ strain retained most label from supplied lysine in the vacuolar fraction. With YPQ1 also deleted, about 60% was cytosolic. Total uptake was comparable at the adjusted doses. The label includes derivatives, and the assay used cells with defective vacuolar acidification. |
| lys-storage-fig1 | PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/LSA-2025-03520_Fig1.jpg; Figure 1A–B. | context_only | The low pool in the double deletion resembles that in vsb1Δ. The vacuolar shares cluster high, although individual points can fall below the reported 85% summary. |
| lys-storage-fig2 | PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/LSA-2025-03520_Fig2.jpg; Figure 2C, E and F. | context_only | Unequal total signals remain in E despite dose adjustment. F shows different intracellular distributions. The wording of the significance threshold in E does not warrant treating totals as equal. |
| lys-storage-fig3 | PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/LSA-2025-03520_Fig3.jpg; Figure 3C–F. | context_only | The growth plates test canavanine sensitivity. The main metabolite panels show arginine. The separate supplemental panels give the lysine comparison. |
| lys-storage-fig4 | PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/LSA-2025-03520_Fig4.jpg; Figure 4A–E. | context_only | The RNA curves differ at the 80 and 100 minute sampling points and converge later. The retention and residual growth panels use a separate lys2Δ comparison. |
| lys-storage-fig5 | PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/LSA-2025-03520_Fig5.jpg; Figure 5C–E. | context_only | The soluble light lysine fraction declines faster than expected from growth alone in the control. The separation with YPQ1 deletion is clearer in the soluble fraction than in total lysine. |
| lys-storage-fig6 | PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/LSA-2025-03520_Fig6.jpg; Figure 6B and E. | context_only | Both models place lysine export below the corresponding control in cells lacking Ypq1. The two scales reflect different assumptions about recycling. |
| lys-storage-fig7 | PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/LSA-2025-03520_Fig7.jpg; Figure 7A–B. | context_only | The triple mutant retains less label in the vacuolar fraction than rsp5 vph1Δ cells. The assay includes lysine derivatives. |
| lys-storage-figs3 | PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/LSA-2025-03520_FigS3.jpg; Figure S3A–E. | context_only | Panel D shows that untagged D223A, Y227A and E278A proteins fail to restore the lysine pool. Panel E measures histidine. The microscopy uses tagged variants. |
| lys-storage-figs5 | PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/LSA-2025-03520_FigS5.jpg; Figure S5A–E. | context_only | Ypq1-GFP appears at the vacuolar rim before withdrawal. Some signal enters the lumen in lys2Δ cells during starvation. |
| lys-storage-figs7 | PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/LSA-2025-03520_FigS7.jpg; Figure S7A. | context_only | In the labeling background most soluble lysine partitioned with the vacuolar fraction. Fractionation tests the proxy used to interpret the soluble pool. |
| lys-storage-strains | PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/LSA-2025-03520_TableS2.docx; Table S2, FV1633, FV1636, FV1638 and FV1639. | context_only | All four strains lack LYS2 and ARG4. FV1636 also lacks YPQ1 and FV1638 lacks YPQ2. FV1639 lacks both transporters. The reference FV1633 cannot make lysine. |
| lys-homocitrate-cleavage | PMID:10066 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A10066+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Abstract, substrate dependence and absorbance assay. | supports | An X2180 preparation cleaved acetyl-CoA in the presence of 2-oxoglutarate. The assay followed a dye at 600 nm and required enzyme and both substrates. The authors also detected activity in a glu3 mutant deficient in citrate synthase. |
| lys-homocitrate-product | PMID:10066 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A10066+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Abstract, radioactive product and acetyl donor. | supports | The authors recovered radioactive homocitric acid from a reaction containing [1-¹⁴C]acetyl-CoA. The reported experiment does not separate the two synthases or identify a cellular compartment. |
| lys-homocitrate-inhibition | PMID:10066 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A10066+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Abstract, inhibition comparisons. | supports | The yeast activity was sensitive to 5 mM L-lysine, metal chelators and sulfhydryl reagents. The abstract does not identify a metal or assign inhibition to a particular paralog. |
| lys-homocitrate-metal | PMID:17002313 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A17002313+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Abstract, metal analysis and analogues of 2-oxoglutarate. | supports | Inductively coupled plasma mass spectrometry detected zinc in yeast homocitrate synthase. Analogue studies implicated the α-carboxylate and α-oxo groups in substrate binding. The abstract gives no gene assignment or metal occupancy for each isozyme. |
| lys-homocitrate-isotope | PMID:17002313 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A17002313+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Abstract, solvent and primary kinetic isotope effects. | supports | The solvent deuterium isotope effect was 1. With deuterated acetyl-CoA the primary effect was about 1.3 and varied little with pH. The authors favor a rate limitation during condensation. |
| lys-homocitrate-hydrolysis | PMID:17002313 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A17002313+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Abstract, proposed acid–base sequence and hydrolysis of homocitryl-CoA. | supports | The proposed sequence places 2-oxoglutarate at zinc before acetyl-CoA binding. After condensation, a base would activate zinc-bound water to hydrolyze homocitryl-CoA and release homocitrate and CoA. This is a mechanistic interpretation. |
| lys-homocitrate-binding | PMID:17002313 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A17002313+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Abstract, pH profiles of V and the specificity constants. | supports | The maximum rate gave apparent pKa values of 6.7 and 8.0. The acidic limbs for acetyl-CoA and 2-oxoglutarate differed in slope. These profiles do not count protons in the net equation. |
| lys-homocitrate-culture | DOI:10.18154/RWTH-2018-229042 https://d-nb.info/1189332507/34; Chapter 2.5, p. 116, section 2.5.4.3 and Figure 55 on p. 117. | supports | CEN.PK113-7D received a mixture of [1-¹³C]glucose and uniformly labeled glucose in an 80 to 20 molar ratio. The tandem mass spectra came from material harvested during mid-exponential growth. |
| lys-homocitrate-channels | DOI:10.18154/RWTH-2018-229042 https://d-nb.info/1189332507/34; Chapter 2.5, Table 13 and the text after Figure 55, pp. 116–117. | supports | For fully labeled biomass the measured shifts of the lysine 434 → 243 and leucine 302 → 200 transitions matched the predictions. The selected daughter ions lack C1. A different lysine transition, 434 → 230, missed its predicted daughter mass by one unit. |
| lys-homocitrate-parents | DOI:10.18154/RWTH-2018-229042 https://d-nb.info/1189332507/34; Chapter 2.5, pp. 118–119, Tables 14 and 15, M+2 and M+3 rows. | supports | Within the M+2 parent, the share with label at C1 was 0.262 for lysine and 0.165 for leucine. Within M+3 the shares were 0.393 and 0.316. Daughter abundances sum to one separately for each parent mass. |
| lys-homocitrate-pools | DOI:10.18154/RWTH-2018-229042 https://d-nb.info/1189332507/34; Chapter 2.5, pp. 117 and 119–120, interpretation of carbon 1. | supports | The authors treat lysine C1 as a reporter of cytosolic acetyl-CoA and leucine C1 as a reporter of mitochondrial acetyl-CoA. This interpretation assumes the biosynthetic sites. Neither acetyl-CoA pool was isolated in the comparison. |
| lys-homocitrate-nucleus | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; SBML r_0543, geneProductAssociation, compartment n and products s_0533, s_0800 and s_0835. | supports | The nuclear reaction joins acetyl-CoA, 2-oxoglutarate and water to form CoA, a proton and homocitrate. Either YDL131W (LYS21) or YDL182W (LYS20) satisfies its gene rule. The confidence level is 2. |
| lys-homocitrate-balance | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; SBML s_0835, boundaryCondition and all speciesReference entries across 4,131 reactions. | supports | Nuclear homocitrate is internal. Its sole coefficient is +1 in r_0543. Although the reaction bounds are 0 and 1000, balancing this species at steady state requires zero flux through r_0543. This constraint applies to the model. |
| lys-homocitrate-exchange | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; SBML r_1587 and r_1637, compartments c and n, bounds and notes. | supports | The model allows 2-oxoglutarate and acetyl-CoA to move in either direction between cytoplasm and nucleus. Both rows have confidence zero and no assigned gene. Neither carries homocitrate. |
| lys-homocitrate-mito | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; SBML r_1838, compartment m, products and geneProductAssociation. | supports | The mitochondrial synthase reaction has the same substrate stoichiometry, LYS21 or LYS20 rule and confidence level 2 as the nuclear one. Its product s_0834 is distinct from nuclear s_0835. |
| lys-homocitrate-dehydration | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; SBML r_0027, name, species s_0834, s_0454 and s_0807 and gene YDR234W. | supports | The name says 2-methylcitrate dehydratase. The reactant is mitochondrial homocitrate and the products are a butenetricarboxylate and water. The reversible row assigns this reaction to LYS4. The name and gene rule need separate checks against the chemistry and enzyme assays. |
| lys-homocitrate-hydration | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; SBML r_0542, species s_0454, s_0807 and s_0836 and geneProductAssociation. | supports | The next reversible mitochondrial row adds water to the unsaturated tricarboxylate to form homoisocitrate. It permits YJL200C (ACO2) or YDR234W (LYS4). The gene rule does not distinguish the two enzyme activities measured in yeast. |
| lys-homocitrate-oxidation | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; SBML r_0545, mitochondrial reactants and products, YIL094C and bounds. | supports | The model assigns LYS12 to oxidation of mitochondrial homoisocitrate with NAD. The forward row yields 2-oxoadipate, carbon dioxide and NADH. The lower bound is zero. |
| lys-homocitrate-carrier | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; SBML r_1099, geneProductAssociation, bounds and compartments m and c. | supports | The ODC2 or ODC1 rule permits exchange of mitochondrial 2-oxoadipate for cytoplasmic 2-oxoglutarate. The bounds also permit the reverse direction. The model therefore does not select a physiological direction. |
| lys-homocitrate-catalog | DNB 1189332507 https://services.dnb.de/sru/dnb?version=1.1&amp;operation=searchRetrieve&amp;query=tit%3D%22High+Quality+13C+metabolic+flux+analysis+using+GC-MS%22&amp;recordSchema=MARC21-xml; German National Library, MARC 1189332507, identifiers and electronic locations. | context_only | The catalog connects the Schmitz dissertation, DOI 10.18154/RWTH-2018-229042, RWTH record 745777 and the archived document. The catalog and the PDF describe one work. |
| lys-homocitrate-m1 | DOI:10.18154/RWTH-2018-229042 https://d-nb.info/1189332507/34; Chapter 2.5, Tables 14 and 15 and discussion on p. 119. | context_only | For singly labeled lysine the prose gives 7.9% and the 435 → 243 row gives 0.078. The 435 → 244 row gives 0.922. The corresponding C1 fraction for leucine is 0.050. These conditional values alone cannot yield total enrichment or exclude transport. |
| lys-homocitrate-attribution | DOI:10.18154/RWTH-2018-229042 https://d-nb.info/1189332507/34; Chapter 2.5, p. 99, contributions. | context_only | The chapter credits Isabella Albert with the experiments and analysis for her 2014 master’s thesis. Andreas Schmitz and Birgitta Ebert prepared the manuscript. These accounts cannot count as independent experiments. |
| lys-homocitrate-version | Yeast-GEM v9.1.2 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.1.2/model/yeast-GEM.xml; model/yeast-GEM.xml, 4,105 reactions and species s_0835. | context_only | The eight reaction rows examined in v9.0.2 retain their stoichiometry, gene rules, bounds and confidence levels in v9.1.2. Only r_0543 produces nuclear homocitrate and no row consumes it. The releases share this constraint. |
| lysine-nmr-nmr | PMID:11298766 https://pubmed.ncbi.nlm.nih.gov/11298766/; Page 2465, cultivation, spectral analysis and fragment definitions. | supports | Maaheimo et al. used CEN.PK 113-7D with glucose as the sole carbon source. Uniformly labeled glucose made up 10% of the glucose by mass. The NMR analysis separated the overlapping lysine and arginine α-carbon signals in hydrolyzed biomass. |
| lysine-nmr-carbon | PMID:11298766 https://pubmed.ncbi.nlm.nih.gov/11298766/; Figure 2B on p. 2468, Lys and Leu, and the acetyl-CoA equations on p. 2470. | supports | The map places acetyl-CoA carbons 1 and 2 at the carboxyl and α carbons of lysine. The remaining four lysine carbons come from 2-oxoglutarate carbons 2–5. The model assigns the acetyl pair in lysine to the cytosol and that in leucine to mitochondria. |
| lysine-nmr-ambiguity | PMID:11298766 https://pubmed.ncbi.nlm.nih.gov/11298766/; Page 2467, Biosynthesis of proteinogenic amino acids, left and right columns. Compare Figure 2B. | context_only | The left column assigns cytosolic acetyl-CoA to lysine synthesis. The right column names mitochondrial acetyl-CoA alongside cytosolic homocitrate synthase. Figure 2B draws the lysine acetyl pair in the cytosolic box. |
| lysine-nmr-paired | PMID:11298766 https://pubmed.ncbi.nlm.nih.gov/11298766/; Table 1 on p. 2471, Lys-Cα and Leu-Cα rows, f(2*) columns. Definitions on p. 2465. | supports | For the lysine α carbon, the fraction assigned to an intact pair with the carboxyl carbon was 0.96 aerobically and 0.97 anaerobically. Leucine gave 0.96 in both cultures. These fractions describe carbon connectivity rather than the fraction of all molecules labeled. |
| lysine-nmr-boundary | PMID:11298766 https://pubmed.ncbi.nlm.nih.gov/11298766/; Table 1 on p. 2471, Lys-Cα and Lys-Cβ, and interpretation on p. 2472. | supports | The lysine α-carbon entries for f(2) and f(3) are both 0.00 in both cultures. The authors use this pattern in assigning lysine synthesis to the aminoadipate route. It places a break between the two precursor fragments at the α–β bond. |
| lysine-nmr-exchange | PMID:11298766 https://pubmed.ncbi.nlm.nih.gov/11298766/; Equations 12 and 13 on p. 2470, Table 2 on p. 2474, and intercompartmental fluxes on p. 2475. | supports | The authors could not calculate either acetyl-CoA supply ratio because the labeling patterns did not distinguish the sources. Both ratios are listed as unavailable in both cultures. The authors considered equilibration and derivation of one pool from the other. |
| lysine-nmr-ref | PMID:12796305 https://pubmed.ncbi.nlm.nih.gov/12796305/; Table 2 on p. 602, CEN.PK113-7D, acetate carbon fraction 0.04, Lys156, Pro142, Glu230 and Glu143. | supports | The four sums of fractional labeling were 48.5, 18.8, 23.7 and 10.5 percent. Lys156 minus Pro142 gives 29.7% for the acetyl contribution under the stated carbon map. Glu230 minus Glu143 gives 13.2% across glutamate C3–C5 together. |
| lysine-nmr-mut | PMID:12796305 https://pubmed.ncbi.nlm.nih.gov/12796305/; Strains on p. 600 and Table 3 on p. 603, isogenic mae1 deletion, acetate carbon fraction 0.05. | supports | In the deletion strain the sums for Lys156, Pro142, Glu230 and Glu143 were 65.4, 15.6, 19.7 and 8.5 percent. The corresponding differences are 49.8% for the acetyl carbon and 11.2% for glutamate C3–C5 together. The reference culture had a different acetate fraction. |
| lysine-nmr-map | PMID:12796305 https://pubmed.ncbi.nlm.nih.gov/12796305/; Tables 2 and 3, precursor columns and footnotes, and acetate metabolism on p. 604. | supports | Lys156 and Pro142 share 2-oxoglutarate carbons 2–5 in the map. Lys156 adds acetyl-CoA C2. Glu230 covers all five carbons and Glu143 covers C1 and C2. The authors use 2-oxoglutarate C4 as a mitochondrial marker and caution that precursor assignments may change on acetate. |
| lysine-nmr-high | PMID:12796305 https://pubmed.ncbi.nlm.nih.gov/12796305/; Table 2 on p. 602, acetate carbon fraction 0.46 and footnote c. | supports | With 20% of the acetate labeled, the Lys156 and Pro142 values give 75.6 − 58.3 = 17.3%. The Glu230 and Glu143 values give 72.1 − 28.4 = 43.7% over three carbons. These sums do not establish whether carbon 4 alone was more or less labeled than the lysine estimate. |
| lysine-nmr-leu | PMID:12796305 https://pubmed.ncbi.nlm.nih.gov/12796305/; Table 2 at acetate fraction 0.04 and p. 606, amino acid biosynthesis. | supports | The authors estimate 9.2% labeling for the acetyl carbon in leucine. Leu158 minus twice Ala99 gives 15.6 − 2 × 3.2 = 9.2%. Subtracting Val144 or Val127 instead gives 9.1% or 9.3%. The authors consider contributions from two forms of isopropylmalate synthase. |
| lysine-nmr-fusion | PMID:3275644 https://pubmed.ncbi.nlm.nih.gov/3275644/; Indexed abstract, LEU4–lacZ comparisons and expression of the short form. | context_only | Only the larger fusion product targeted mitochondria in the fractionation experiment. In a separate test, a strong promoter drove expression of the native short form. This protein formed a cytoplasmic dimer and supported leucine synthesis. |
| lysine-nmr-image | PMID:25841022 https://pubmed.ncbi.nlm.nih.gov/25841022/; Table 1, BY4741-701 and BY4741-702, microscopy methods and Figure 5, rows 1 and 2. | context_only | Leu4 and Leu9 tagged separately with yECitrine both showed overlap with the mitochondrial marker in glucose-grown yeast. These strains and constructs differ from the tracer cultures. The images do not partition leucine synthesis between compartments. |
| lysine-nmr-bound | PMID:12796305 https://pubmed.ncbi.nlm.nih.gov/12796305/; Tables 2 and 3, low acetate columns, Lys156, Glu230 and Glu143. | context_only | As a sensitivity check, assume a common 2-oxoglutarate pool and bound its contribution to Lys156 by all five glutamate carbons. Without using proline, the minimum differences are 48.5 − 23.7 − 13.2 = 11.6 points in the reference and 65.4 − 19.7 − 11.2 = 34.5 points in the deletion strain. |
| lysine-nmr-rounding | PMID:12796305 https://pubmed.ncbi.nlm.nih.gov/12796305/; Tables 2 and 3, differences between Lys156 − Pro142 and Glu230 − Glu143 in column order. | context_only | The seven differences are −28.5, 16.5, −26.4 and −3.6 points in the reference and −32.8, 38.6 and −2.7 in the mutant. Only the two positive values separate the signals by this test. Rounding each of four entries to the nearest tenth could change a difference by up to 0.2 points. |
| lysine-nmr-notation | PMID:11298766 https://pubmed.ncbi.nlm.nih.gov/11298766/; Page 2465, definitions of fragment fractions, Table 1 on p. 2471 and text on p. 2475 near Eq. 13. | context_only | The discussion uses f(2) to compare the two α carbons. Table 1 puts the large fractions for these carbons under f(2*) and prints 0.00 under f(2). I used the table headings for the numerical comparison and retained the authors’ conclusion that the exchange ratios could not be calculated. |
| lysine-nmr-inhibition | PMID:3275644 https://pubmed.ncbi.nlm.nih.gov/3275644/; Indexed abstract, final sentence on expression of the native short protein. | context_only | Leucine inhibited the short form with an apparent inhibitor constant near 0.4 mM. The expression experiment demonstrates activity outside mitochondria but does not estimate its contribution in either tracer culture. |
| lysine-nmr-controls | PMID:25841022 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0dec/4452578/bb2e12dad968/zek9990944320005.jpg; Figure 5, rows 1–6, interpreted with the article caption. | context_only | The first two rows show the individual yellow fluorescent fusions alongside the mitochondrial marker. The third and fourth rows use reciprocal complementation constructs. The last two rows are controls. The complementation signal cannot give the fraction of leucine produced in mitochondria. |
| lys1-dinucleotide-oxidant | PMID:17542618 https://pubmed.ncbi.nlm.nih.gov/17542618/; Europe PMC MED 17542618, title and abstractText, survey of NAD analogues in oxidative deamination. | supports | The authors include NADP among the oxidized cofactors that support oxidative deamination by S. cerevisiae saccharopine dehydrogenase. They also tested analogues of lysine and 2-oxoglutarate. The abstract gives no strain or construct identity. |
| lys1-dinucleotide-reduced | PMID:17542618 https://pubmed.ncbi.nlm.nih.gov/17542618/; Europe PMC MED 17542618, abstractText, comparison with the 2′-phosphorylated reduced dinucleotide. | context_only | The authors report little effect of the extra phosphate in NADPH on coenzyme binding or catalysis but poorer binding of substrates that bind next. This comparison concerns the reduced cofactor. It gives no rate for oxidation with NADP. |
| lys1-dinucleotide-locus | UniProtKB:P38998 https://rest.uniprot.org/uniprotkb/P38998.json; Entry 208, organism.taxonId, genes[0], SGD cross-reference and proteinDescription.recommendedName. | context_only | The reviewed S288C protein is the NAD-dependent, lysine-forming saccharopine dehydrogenase. LYS1 at YIR034C maps to SGD S000001473. This identifies the candidate for the yeast assay without establishing NADP use by that strain. |
| lys1-dinucleotide-amine | PMID:17223709 https://pubmed.ncbi.nlm.nih.gov/17223709/; Europe PMC MED 17223709, abstractText, pH dependence in the direction of lysine formation. | supports | After NAD and saccharopine bind, the authors propose that a group with apparent pKa 6.2 accepts a proton from the secondary amine during oxidation and later protonates the amine of lysine. These are proposed internal transfers. |
| lys1-dinucleotide-water | PMID:17223709 https://pubmed.ncbi.nlm.nih.gov/17223709/; Europe PMC MED 17223709, abstractText, imine hydrolysis and formation of the carbinolamine. | supports | In the proposed mechanism a group with apparent pKa 7.2 accepts a proton from water as water attacks the imine. Further proton transfers accompany breakdown of the intermediate to 2-oxoglutarate and lysine. The model does not measure the net water coefficient. |
| lys1-dinucleotide-isotopes | PMID:17223709 https://pubmed.ncbi.nlm.nih.gov/17223709/; Europe PMC MED 17223709, abstractText, reverse reaction and multiple isotope effects. | context_only | In the direction of saccharopine synthesis the authors observed primary deuterium effects except on V2/K(NADH). They infer a contribution from hydride transfer to rate limitation. The solvent effect also implicates proton transfer. |
| lys1-dinucleotide-construct | PMID:21819960 https://pubmed.ncbi.nlm.nih.gov/21819960/; PMC3174770, final paragraph of the Introduction, sections 2.2–2.4 and Table 2 footnote a. | supports | The authors tested K99M/C205S and D319A/C205S separately in yeast Lys1 expressed in E. coli. C205S was the reference enzyme. The assay followed the loss of NADH during saccharopine formation. |
| lys1-dinucleotide-rate | PMID:21819960 https://pubmed.ncbi.nlm.nih.gov/21819960/; PMC3174770, section 2.4 and Table 2, V2/Et row and footnotes a and b. | supports | For saccharopine formation at pH 7.2, the reported turnover values were 106 per second for the C205S reference, 68 ± 4 for K99M/C205S and 35 ± 5 for D319A/C205S. These measurements address the reverse reaction. |
| lys1-dinucleotide-nadh | PMID:21819960 https://pubmed.ncbi.nlm.nih.gov/21819960/; PMC3174770, Table 2, K(NADH) row and footnote a. | supports | During saccharopine formation the apparent Michaelis constants for NADH were 0.01, 0.20 ± 0.01 and 0.23 ± 0.01 mM for C205S, K99M/C205S and D319A/C205S, respectively. These are kinetic parameters for a substrate in the reverse direction. |
| lys1-dinucleotide-lys | PMID:21819960 https://pubmed.ncbi.nlm.nih.gov/21819960/; PMC3174770, Table 2, K(Lys) row and footnote a. | supports | During saccharopine formation the apparent Michaelis constants for lysine were 0.89, 99 ± 4 and 1.2 ± 0.2 mM for C205S, K99M/C205S and D319A/C205S, respectively. These are kinetic parameters for a substrate in the reverse direction. |
| lys1-dinucleotide-kg | PMID:21819960 https://pubmed.ncbi.nlm.nih.gov/21819960/; PMC3174770, Table 2, K(α-Kg) row and footnote a. | supports | During saccharopine formation the apparent Michaelis constants for 2-oxoglutarate were 0.11, 8.8 ± 0.4 and 0.21 ± 0.02 mM for C205S, K99M/C205S and D319A/C205S, respectively. These are kinetic parameters for a substrate in the reverse direction. |
| lys1-dinucleotide-57951 | RHEA:19374 https://www.rhea-db.org/rhea/19374; Rhea 142 RDF, 19374, 19373_L, rh:contains1, Participant_19373_compound_4421, rh:compound and rh:accession. | supports | The substrate side of the lysine-forming NADP reaction lists one Compound_4421 (CHEBI:57951, formula C11H19N2O6, charge -1). |
| lys1-dinucleotide-58349 | RHEA:19374 https://www.rhea-db.org/rhea/19374; Rhea 142 RDF, 19374, 19373_L, rh:contains1, Participant_19373_compound_5188, rh:compound and rh:accession. | supports | The substrate side of the lysine-forming NADP reaction lists one Compound_5188 (CHEBI:58349, formula C21H25N7O17P3, charge -3). |
| lys1-dinucleotide-15377 | RHEA:19374 https://www.rhea-db.org/rhea/19374; Rhea 142 RDF, 19374, 19373_L, rh:contains1, Participant_19373_compound_1283, rh:compound and rh:accession. | supports | The substrate side of the lysine-forming NADP reaction lists one Compound_1283 (CHEBI:15377, formula H2O, charge 0). |
| lys1-dinucleotide-32551 | RHEA:19374 https://www.rhea-db.org/rhea/19374; Rhea 142 RDF, 19374, 19373_R, rh:contains1, Participant_19373_compound_3235, rh:compound and rh:accession. | supports | The product side of the lysine-forming NADP reaction lists one Compound_3235 (CHEBI:32551, formula C6H15N2O2, charge 1). |
| lys1-dinucleotide-16810 | RHEA:19374 https://www.rhea-db.org/rhea/19374; Rhea 142 RDF, 19374, 19373_R, rh:contains1, Participant_19373_compound_2975, rh:compound and rh:accession. | supports | The product side of the lysine-forming NADP reaction lists one Compound_2975 (CHEBI:16810, formula C5H4O5, charge -2). |
| lys1-dinucleotide-57783 | RHEA:19374 https://www.rhea-db.org/rhea/19374; Rhea 142 RDF, 19374, 19373_R, rh:contains1, Participant_19373_compound_3438, rh:compound and rh:accession. | supports | The product side of the lysine-forming NADP reaction lists one Compound_3438 (CHEBI:57783, formula C21H26N7O17P3, charge -4). |
| lys1-dinucleotide-15378 | RHEA:19374 https://www.rhea-db.org/rhea/19374; Rhea 142 RDF, 19374, 19373_R, rh:contains1, Participant_19373_compound_3249, rh:compound and rh:accession. | supports | The product side of the lysine-forming NADP reaction lists one Compound_3249 (CHEBI:15378, formula H, charge 1). |
| lys1-dinucleotide-old | PMID:4287986 https://doi.org/10.1016/S0021-9258(18)96483-5; Page 3438, Table IV, experiment 1, and Coenzyme Specificity. | context_only | Relative reduction rates with saccharopine were 100 for NAD and 5 for NADP. The prose says that NADP could not replace NAD. The separate comparison of NADPH with NADH concerns the opposite direction. |
| lys1-dinucleotide-specificity | PMID:21819960 https://pubmed.ncbi.nlm.nih.gov/21819960/; PMC3174770, abstract, section 3.2 and Table 2, V2/K(NADH) per unit enzyme. | context_only | The abstract reports a 33-fold decrease for D319A. Section 3.2 gives 72-fold. The table lists 1.1 × 10⁷ and 1.5 × 10⁵ M⁻¹ s⁻¹ for C205S and D319A/C205S, respectively. Rounded tabular values support the larger decrease. The record uses individual rate and Michaelis parameters. |
| lys1-dinucleotide-comparison | RHEA:19374 https://www.rhea-db.org/rhea/19374; Rhea 142 RDF, equations for entries 19374, 12441 and 10021, and reaction sides 19373_L and 19373_R. | supports | The lysine-forming equations use NADP or NAD. The other NADP cleavage produces glutamate and aminoadipate semialdehyde. Both sides of 19374 contain C32H46N9O24P3 in total and have charge −4. These equations do not assign a yeast compartment. |
| gpd-control-coid | UniProtKB:P50091 https://rest.uniprot.org/uniprotkb/P50091.json; Reviewed P50091, #/organism/taxonId, #/genes/0 and #/uniProtKBCrossReferences/24. | supports | The S288C gene PEX21 at YGR239C encodes P50091 and maps to SGD S000003471. |
| gpd-control-kid | UniProtKB:P12688 https://rest.uniprot.org/uniprotkb/P12688.json; Reviewed P12688, #/organism/taxonId, #/genes/0 and #/uniProtKBCrossReferences/19. | supports | The S288C gene YPK1 at YKL126W encodes P12688 and maps to SGD S000001609. |
| gpd-control-sites | UniProtKB:Q00055 https://rest.uniprot.org/uniprotkb/Q00055.json; Reviewed Q00055, #/genes/0, #/uniProtKBCrossReferences/30, #/sequence/value and modified residues at 24 and 27. | supports | GPD1 at YDL022W maps to SGD S000002180. The S288C reference sequence contains serines at positions 24 and 27. Both positions carry phosphoserine annotations. These do not identify the kinase in any particular experiment. |
| gpd-control-series | PMID:26276932 https://pmc.ncbi.nlm.nih.gov/articles/PMC4646183/; Table 1, UTL-7A derivatives. Figure 2A, left and right panels and legend. | supports | The strain series includes single deletions of PEX18 and PEX21 and a double deletion. The authors separated organelles from cells grown with oleate and salt and compared a plasmid Gpd1-GFP reporter with the red peroxisomal marker DsRed-SKL. |
| gpd-control-fraction | PMID:26276932 https://pmc.ncbi.nlm.nih.gov/articles/PMC4646183/; Results on PTS2 co-receptors, Figure 2A, left. Compare Gpd1, Fox3 and Pcs60 in fractions 3–4 and 25–27. | supports | Gpd1 cofractionated with the peroxisome marker Pcs60 in wild type and cells lacking Pex18. Loss of Pex21 shifted Gpd1 to the soluble fractions. The thiolase Fox3 retained a peroxisomal signal in each single deletion. |
| gpd-control-puncta | PMID:26276932 https://pmc.ncbi.nlm.nih.gov/articles/PMC4646183/; Figure 2A, right, Gpd1-GFP, DsRed-SKL and merge columns. | supports | Gpd1-GFP puncta overlapped the red marker in wild type and cells lacking Pex18. In both strains lacking Pex21, the green signal was diffuse while the red marker retained puncta. |
| gpd-control-relative | PMID:26276932 https://pmc.ncbi.nlm.nih.gov/articles/PMC4646183/; Figure 2B, YNBGO at two salt concentrations and YPD with salt, bars and blots. Image zbc0441527500002.jpg, SHA-256 5e17fb199577b8a3a530f0c811bc56466a68a7f8533f6997e2e70923c5806abe. | supports | The authors set the wild-type Gpd1 signal in pooled peroxisome-enriched fractions to 100% for each comparison. By visual estimate, the PEX18 deletion retained about 70–90% and the PEX21 deletion less than 5% in all three panels. These values do not measure the fraction of total Gpd1 imported. |
| gpd-control-complex | PMID:26276932 https://pmc.ncbi.nlm.nih.gov/articles/PMC4646183/; Figure 1B and accompanying Results, soluble and membrane fractions of the Pex21 affinity preparation. Table 1, Pex21 fusion. | supports | Under salt stress, affinity purification of tagged Pex21 recovered Gpd1 and Pex7 in the cytosolic fraction. Fox3 was detectable in the cells but absent from that preparation. Copurification does not establish direct contact between every pair. |
| gpd-control-hybrid | PMID:28209961 https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5314374/fullTextXML; Figure 5A, yeast two-hybrid comparisons and accompanying Results. Compare Figure S1A. | supports | The two-hybrid assay detected interactions of Gpd1 with Pex7 and Pex21. The localization assay independently showed loss of Gpd1-GFP overlap with the peroxisome marker in each corresponding deletion. |
| gpd-control-receptor | PMID:20026609 https://pmc.ncbi.nlm.nih.gov/articles/PMC2825468/; Figure 2B–C and accompanying Results, genomic Gpd1-GFP and the reporter lacking its N-terminal signal. | supports | In BY4742 derivatives the genomic reporter lost puncta after deletion of PEX7 and retained them after deletion of PEX5. Removing the N-terminal targeting signal from a separate reporter impaired targeting in cells lacking endogenous Gpd1. |
| gpd-control-double | PMID:20026609 https://pmc.ncbi.nlm.nih.gov/articles/PMC2825468/; Results on control of import and Figure 3A, confocal comparison in glucose-grown cells lacking GPD1. | supports | Gpd1-GFP with alanine at both positions 24 and 27 retained some small puncta. It concentrated less efficiently in peroxisomes than wild type or the double aspartate variant. This comparison cannot assign the effect to either residue alone. |
| gpd-control-loading | PMID:20026609 https://pmc.ncbi.nlm.nih.gov/articles/PMC2825468/; Figure 3B and legend, postnuclear supernatant, 20KgS and 20KgP. | supports | The double alanine reporter gave less signal in the pellet than either comparison protein. The pellet included mitochondria and peroxisomes. The authors loaded ten cell equivalents of pellet and one of supernatant. Comparing raw band intensities across these fractions would misstate the distribution. |
| gpd-control-salt | PMID:20026609 https://pmc.ncbi.nlm.nih.gov/articles/PMC2825468/; Figure 5C–E and corresponding Results on growth under osmotic stress. | supports | Reporters with added peroxisomal or nuclear targeting showed more cytosolic fluorescence after salt stress. The strains grew at similar rates under salt stress. This comparison cannot establish equivalent access to peroxisomal NADH during lysine synthesis. |
| gpd-control-purify | PMID:22988299 https://pmc.ncbi.nlm.nih.gov/articles/PMC3486180/; Methods, protein expression and purification. Table 2, pBG1805 entries. Figure 4A, Gpd1 preparations. | supports | The investigators expressed Ypk1 and Gpd1 in yeast strain YSC3880 using pBG1805. The preparation involved affinity capture and release with 3C protease. The Gpd1 comparison included wild type, S24A and S24E/S27E. |
| gpd-control-phosphate | PMID:22988299 https://pmc.ncbi.nlm.nih.gov/articles/PMC3486180/; Figure 3A–C and Results on the Gpd1 kinase. Compare radiolabel, phosphospecific antibody and mobility shift. | supports | Purified Ypk1 phosphorylated Gpd1. Replacing Ser24 with alanine abolished the signal. Neither Sch9 nor Ypk2 gave comparable phosphorylation in the purified assay. |
| gpd-control-activity | PMID:22988299 https://pmc.ncbi.nlm.nih.gov/articles/PMC3486180/; Figure 4A and Results on Gpd1 activity. Methods, spectrophotometric assay at 340 nm. | supports | After phosphorylation by Ypk1, purified Gpd1 consumed NADH with dihydroxyacetone phosphate at about half the original rate. Ypk1 treatment did not lower activity of the S24A protein. The S24E/S27E double substitution also lowered activity. |
| gpd-control-cell | PMID:22988299 https://pmc.ncbi.nlm.nih.gov/articles/PMC3486180/; Figure 3D–E and Results on Ypk1 and Ypk2 in yeast. | supports | In cells lacking Ypk2, conditional inactivation of Ypk1 reduced Gpd1 phosphorylation. The authors report that deleting YPK1 alone did not prevent phosphorylation and do not show that comparison. The result leaves room for another kinase in cells. |
| gpd-control-lys | PMID:28928432 https://pubmed.ncbi.nlm.nih.gov/28928432/; Figure 3B, D and E, targeting and K245A controls. Figure 4B–C, ratio and growth after complementation. | supports | The lysine study compared Gpd1 targeting and catalytic variants. Gpd1-GFP improved growth without lysine and lowered the saccharopine to lysine ratio in cells lacking Mdh3 and Gpd1. The experiment did not test the Ser24 and Ser27 substitutions. |
| gpd-control-plasmids | DOI:10.3390/biom13091294 https://pmc-oa-opendata.s3.amazonaws.com/PMC10526880.1/biomolecules-13-01294-s001.zip; Supplement, Table S3, p. 11. Compare pEH117 and pSLV24 with pEW324 and pSLV39, and the separate pSC120 and pSC132 rows. | supports | The authors list two ways to express the D. hansenii carrier under TPI1 control. Plasmid pSLV24 encodes the GFP fusion and pSLV39 encodes an untagged protein. The untagged constructs pSC120 and pSC132 use the CTA1 promoter. |
| gpd-control-rows | DOI:10.3390/biom13091294 https://pmc-oa-opendata.s3.amazonaws.com/PMC10526880.1/biomolecules-13-01294-s001.zip; Supplement, Table S2, p. 8. BY4741 rows for Tpi1pr-DhPMP47, Tpi1pr-DhPMP47-GFP and CTA1pr-DhPMP47. Compare Figure 5B. | supports | The TPI1 strain labeled as the double mutant lists only the gpd1 disruption and omits GFP from the carrier name. A separate GFP-tagged strain has a red Pex11 reporter. The growth panel names the carrier without identifying the plasmid or resolving the genotype. |
| gpd-control-panel | PMID:26276932 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/7312/4646183/3b0d40c40d87/zbc0441527500002.jpg; Effelsberg et al., Figure 2A and B. Compare each single deletion with wild type in the same medium. The digest covers the figure image. | supports | Without Pex21, Gpd1-GFP became diffuse while DsRed-SKL retained puncta. Fox3 still appeared in peroxisomal fractions in each single deletion. Relative to matched wild type, the Gpd1 bars for the PEX18 deletion are about 70–90% and those for the PEX21 deletion are below 5% by visual estimate. |
| gpd-control-thesis | Selva Turkolmez (2022), Characterization of the fatty acid beta-oxidation system in Debaryomyces hansenii. https://etheses.whiterose.ac.uk/id/eprint/32028/; Thesis, Figure 3.8 on p. 59 and discussion on p. 83 (PDF pages 70 and 94). The digest identifies dated reading notes. | context_only | DhGpd1-GFP rescued growth without lysine in the double deletion, while DhGpd2-GFP failed. The thesis distinguishes a TPI1-driven Pmp47 fusion from an untagged construct under an oleate-inducible promoter. It reports that the carrier could not be tested for lysine rescue in that study. It predates the published growth panel. |

## Limits And Additional Notes

- The historical fractions lack sequence assignments. The three preparations assayed with aminoadipate have named yeast open reading frames but their exact sequences, tag positions and expression host strains remain unspecified.
- The tagged-protein assay measures glutamate production. The SGD direct-assay annotations refer to that study. The separate forward comparison follows labeled 2-oxoglutarate formation in desalted extracts. Neither assay quantifies Aro8 flux in S288C.
- The trapping study detected a derivative indirectly. The separate Lys2 fragment study was inspected through its indexed abstract. Neither result establishes donor exclusivity for full-length Lys2.
- The tagged synthase abstracts do not establish the isoform for every preparation. Metal sensitivity and inferred cofactor annotations cannot establish a physiological metal requirement. The Lys12 paper disagrees internally on the position of a substitution.
- An apo Lys9 model provides no substrate pose. The Lys1 C205S complex contains NADH and saccharopine, and its variant rates measure saccharopine synthesis. These observations do not measure peroxisomal lysine production.
- Reporter targeting varies with tag position and growth condition. A change in a pool or a redox rescue cannot identify the membrane crossed by a metabolite. The triple carrier phenotype, mitochondrial fractions and proteoliposome assays each cover different questions.
- The contact study reports three experiments in the Figure 4 legend. The 4F and 4G sheets have six replicate labels. The means use all 30 values per group. The number of independent cultures is uncertain. The binding partners and any metabolites crossing this interface remain unidentified.
- The two dehydrogenases can each balance the NAD, NADH and proton terms of Lys1 cleavage. This calculation and the cellular rescue phenotypes do not establish rates, a shared cofactor pool or transfer between enzyme molecules.
- The binding measurements use fluorescent probes with nine native residues. GFP with a native ten-residue tail, a full-length tagged protein and a peptide are distinct constructs. The competition and receptor substitution studies give separate affinity estimates.
- The acetate deletion comparisons and the glucose and oleate copy estimates have different baselines. The Pex7 protein comparison includes an imputed value. The Mdh3 purification and Gpd1 enzyme reports are used at indexed abstract scope.
- The mapping study measured recovery after disruption. Nuclear release can inflate a cytosolic fraction. Sedimenting complexes can reduce it. The fraction, classifier score and reference label answer different questions. Some proteins were training markers.
- The mitochondrial network reused earlier compartment assignments and predictions. The two Aco1 pairs pass the co-fractionation threshold. Their validation flags reflect STRING annotations. The data do not trace a substrate or demonstrate direct contact.
- The soluble matrix flag for Mdh3 is difficult to interpret given depletion during mitochondrial purification and its peroxisomal evidence. The retracted report flagged by the Lys1 reference entry was excluded.
- The reporter experiments used MR6 and W303 derivatives. The S288C mappings establish reference identities. Neither series measures pathway flux in S288C. Only the MR6 contrasts are reported here as fitted estimates. The second wild-type comparison is descriptive.
- The submitted MaxQuant tables were checked without reprocessing spectra. The software versions differ between the article and archive. The transformation from search intensities to workbook values was not reconstructed. Matching, peptide identifications, LFQ intensities and normalized signals convey different information. NA does not establish absence. Only one MR6 intermembrane space value is available for Bna3. Its reported estimate cannot be reconstructed by simply subtracting the available log means.
- CBORG services were unavailable. This self-review used the previously checked evidence, archived primary figures, article and supplement files, and a separate carrier study. No independent scientific review or author contact occurred.
- Doubling times and the complemented metabolite ratio are approximate readings from the original plots. The published values for the four genotypes come from the Results. The doubling-time caption gives a sample size of three. The ratio panel has a separate legend without this sample size.
- The 2023 growth assay used S. cerevisiae hosts. The D. hansenii proteins are experimental complements. Two rows in the left panel carry the same wild-type label. The strain table gives different genotype detail for two plasmids. The picture cannot identify which of those entries corresponds to the spot test.
- The oocyte screen included Yhm2 and omitted both Odc carriers. Its substrate mixture differed from those used in reconstitution. A compound omitted from the defined mixture has no positive or negative result from that comparison.
- The cellular pool estimate does not distinguish cytosol, nucleus and peroxisome. The two activity tables in the 1988 report use different time units. The within-table effects do not require converting one table to the other.
- The GFP localization, LexA activation and GST binding experiments tested different constructs. The 1998 article gives two adjacent starting residues for the short GST fusion. The binding assay does not show that Lys14 directly binds aminoadipate semialdehyde.
- The reporter comparison for LYS20, LYS21, LYS2 and LYS4 used different lysine supplements for the two genotypes. The LYS2 reporter signal and a later negative motif search leave native regulation provisional.
- The glucose results come from a reanalysis of a PEX12 disruption experiment. The reported LYS9 ratios are 5.06 and 5.04 in Tables 1 and 2. The PEX3 comparison used a different strain background and carbon source. Nonsignificant results do not establish equivalent expression.
- The 2026 report includes Lys14 in a general statement about RNA and protein levels. The underlying 2025 tables have LYS14 RNA data only. The protein group containing YDR034C-D is a distinct genomic feature.
- The lys9 derepression phenotype prompted an early repressor hypothesis. Loss of the structural enzyme can also change its substrate pool. The activity measurements cannot establish a second direct regulatory function for Lys9.
- The 2018 proteome comparison varied arginine and lysine together. Its W303 table supports six named protein decreases. Aco2 could be confirmed only in the BY4741 table. None of these abundance measurements assigns a native Lys14 binding site.
- The 1984 mutant grouping, 1987 lys9 comparisons, 1994 LexA experiment and 2000 GFP study use indexed abstracts. The 2002 source digest covers selected publisher passages and table rows. Only the statements available in those sources were assessed.
- The 2001 digest identifies four extracted rows of publisher Table 3. The authors interpret the lysine estimate in light of earlier localization results. A compartment label in a model does not establish a transport route.
- The 2003 zero-acetate column reuses the earlier glucose data. The reported 4.3% mitochondrial comparison and the 4.4% obtained from the displayed glutamate values both average three carbons.
- The 2017 model omits a separate nuclear pool and combines multiple reactions. Its Table 2 distinguishes a cytosolic annotation for Lys20 from uncertainty for Lys21. The two computational predictions for each protein are separate from the curated column.
- Match R130 and R131 in mmc6.xlsx with R132 and R133 in mmc5.xlsx by the chemical equations. Neither the fitted fractions nor the lysine distributions quantify isoform use or homocitrate transfer.
- The gradient with untagged Mdh2 used oleate induction. The lysine growth and metabolite comparisons used glucose. Detecting a reporter in glucose does not quantify native Mdh2 in those mutants.
- The Mdh3 tag comparison also changes promoter, and induction changes the carbon source. The two-hybrid controls support association without establishing the stoichiometry of an imported complex.
- Figure S2 and Methods label Mdh2–GFP. The opening legend names GFP–Mdh2. Keep the terminus uncertain. Panel B counts Mdh3 puncta with Mdh2 signal, with 100 puncta per repeat and two repeats per strain. Some overlap remains with the redirected construct.
- Table S3 describes H187A as inactive. Neither the targeting assay nor the structure containing histidine measures the turnover of this variant. No activity value can be assigned from either source.
- The two early studies on Mdh2 purification and Mdh3 targeting were checked at abstract level. The later antibody, fractionation and reporter controls carry the localization assignments.
- The Rhea entry specifies a chemical direction. The proposal for NAD recycling during fatty acid oxidation does not establish the direction or rate of Mdh2 flux during lysine synthesis.
- SMY2083 is an inducible strain. The measured quantity is RNA. The time course does not establish Lys14 abundance, binding to a particular site or the absence of intermediate regulators. The earlier reporter comparisons remain informative at construct scope.
- The signal in the workbook for LYS5 is zero at every point. The authors set filtered series to zero. The individual sample/reference ratios vary. Neither representation warrants a conclusion that Lys14 cannot affect LYS5.
- The BY4742 reference genotype includes lys2delta0. The LYS2 probe in that experiment was excluded as evidence for native LYS2 regulation. The independent induction comparison in SMY2083 and the Lys2 activity measurement in BY4741 were retained.
- The final deletion contrasts and the deposited sample ratios are different quantities. The two arrays support direction checks after the dye swap. They are not additional experiments beyond the final matrix. The deletion study was checked through its abstract, original GEO data, platform and protocols.
- The inducer time series, the BY4742 deletion study and the BY4741 enzyme assays used different strains and media. The positive LYS20 contrasts in both expression studies do not establish a constitutive sign of regulation.
- The lys20 deletion was excluded from the fit for the elasticity of 2-oxoglutarate supply. The control coefficient is for a group of reactions. Assigning it to Odc1 or to Lys20 would overstate the experiment.
- Iron-55 incorporation indicates iron loading. It cannot count the iron atoms in each Lys4 cluster or show a direct transfer from Iba57, Isa1 or Isa2. Oxidation changes the aconitase species detected by spectroscopy.
- The Iba57 depletion and deletion phenotypes differ in protein abundance and mitochondrial DNA maintenance. The two glucose contrasts have different baselines. Bar heights are approximate.
- The 2017 correction replaces the Lys4-HA and Isa2 controls in Figure 3E. Visible bands do not establish identical protein amounts. The 2004 abstract supports a matrix assignment without resolving transport.
- Figure 1A on page 2 of PMID 43182557 pairs Mdh3 with Mdh1. Both the introduction and the repeated description on page 9 name Mdh2. The paired reaction here follows Figure 1B of PMID 28928432. Oleate oxidation in deletion strains cannot resolve the isozyme or demonstrate dicarboxylate movement during lysine synthesis.
- Dataset S2 contains processed intensities. The methods describe replacement of missing values. The workbook does not indicate which of the selected values, if any, were replaced. The three-value log₂ means yield 5.58-fold for Mdh2. The authors report approximately 5.7-fold.
- The recovery cultures received rich glucose medium. The separate lysine comparison used glucose without added lysine. Relative changes within proteins do not compare absolute enzyme amounts or measure compartment-specific catalysis.
- The 1992, 1994 and 2003 studies were assessed from their abstracts. The tagged reporters in the 2017 chase and the endogenous protein groups in the 2020 proteome require separate interpretation. The S12D result distinguishes inactivation from loss of protein.
- Whole yeast and disrupted mitochondrial preparations used different chromatographic conditions. Peak position supports a qualitative comparison. Neither the amount recovered nor the coeluting activities identify the protein or measure mitochondrial flux.
- The commercial yeast preparation and the F₂ growth experiments are distinct from the aro8-2 and tagged protein studies. The evidence does not assign fraction I or II to Aro8, Bna3 or YER152C.
- Several exponents in the October article are damaged in the text extraction. The record reports the high 2-oxoadipate effect qualitatively. The 2-oxoglutarate concentrations are explicit in the text. Neither assay establishes physiological inhibition in yeast.
- The authors interpreted the inhibition as approximately noncompetitive. Their suggestion that 2-oxoglutarate contributes to weak reverse activity in fraction I remains a hypothesis. No binding site or intracellular feedback loop was established.
- The institutional lookup provided metadata for the October paper. The public article text supplied the evidence. The June chromatograms were checked separately. Metadata alone for other transaminase papers was insufficient to assign a yeast protein to either fraction.
- The Lys20 internal deletion preserves the adjacent nuclear targeting sequence. The earlier deletion of the last ten residues and the export signal fusion altered targeting. Growth rescue under these conditions cannot assign flux to a compartment or quantify residual enzyme activity.
- The study used separate strains for lysine prototrophy and DNA damage sensitivity. The reference sequence confirms the residue coordinates only. The growth and immunofluorescence panels do not verify the full plasmid sequence.
- The mitochondrial omega screen has no individual validation result for the eight enzyme fusions discussed here. Table S2 includes white as well as blue colonies. Neither the older GFP intensity nor a blank score provides a complementation result.
- The split-GFP table covers a selection of strains. The additional comparison column points back to the earlier study. The fluorescence scores are normalized measurements from the workbook. No raw image intensities were reconstructed.
- Matrix exposure of a tagged end can be transient. The Odc1 and Mdh3 measurements below threshold do not exclude mitochondrial protein or establish orientation. The Iba57 score under DTT alone cannot establish a change in import.
- The separate positive Gpd1 result in the earlier screen has no paired validation or quantitative row in the second screen. It gives no evidence for a mitochondrial supply of NAD to Lys1. The record retains the conditional evidence for peroxisomal and cytosolic roles.
- Carbonate released the two protein A fusions from the membrane fraction. Neither this extraction nor colocalization determines how a conducting pore assembles. The conductance report gives ionic measurements for Pex11 only.
- The diagrams show malate export and oxaloacetate return. They do not identify a transporter, prove obligatory antiport or measure transport during lysine synthesis. The two summary links describe the same flux proposed in the explicit steps.
- Figure 1A of van Roermund et al. labels the external enzyme Mdh1p. The Discussion names Mdh2p, consistent with the earlier cycle. Direction in the graph follows the proposed NAD regeneration cycle.
- The oxidation experiment used oleate. The targeted reporter experiment used palmitate and measured carnitine esters. Four technical replicates do not establish biological variability or every pairwise difference. Peroxisome morphology could influence both readouts.
- Rescue of fatty acid oxidation by the D. hansenii carrier is a bypass. It leaves the native solutes and the role of Pex25 uncertain. It cannot resolve the strain discrepancy in the separate lysine growth study.
- The 1992 enzyme came from salt-stressed H44-3D yeast. GPD1 dosage and antibody recognition support the later Gpd1 attribution. An unresolved contribution from another enzyme limits interpretation of the weak oxidation activity.
- The historical GPD2 clone differs in stated length and chromosome from YOL059W. The current 440-residue reference matches the profiling workbook, but the initiator is uncertain. A sufficient targeting sequence does not establish the start used in every native molecule.
- The Gpd2 kinetics describe reduction in a desalted extract. Cytosolic recovery, matrix proximity and membrane fractionation do not identify the direction of the reaction in either cellular pool.
- The Gpd1 alpha fusion gave a blue colony with matrix-targeted omega. The fragments could meet before import. This is a reporter-specific prediction. The blank Gpd2 field cannot exclude a mitochondrial pool.
- The Valadi evidence used here is the author abstract. Respiratory growth rescue and the anaerobic acetoin experiment address redox demand in different genetic backgrounds. Neither experiment traced movement of the two phosphorylated metabolites.
- The transport terms describe a glycerol phosphate activity and a broader triose phosphate activity. The shuttle diagram supplies dihydroxyacetone phosphate and the directions. It cannot identify a pore, demonstrate coupled exchange or assign a rate to either crossing.
- The GO definition spells 2-oxoglutarate inconsistently. Its preferred name, the yeast entry and the primary experiment agree on the substrate. The assay orientation follows citrate uptake in Figure 1.
- The C-terminal hexahistidine construct was purified from yeast. The separate mitochondrial extract comparison includes other carriers. Neither preparation fixes the net direction in a cell.
- The two growth studies and the early inner membrane study were assessed at abstract scope. Individual carrier complementation in the nitrogen comparison cannot be transferred to the lysine-prototrophic comparison.
- The low 2-oxoadipate signal with external citrate limits a specific pairing. It cannot exclude another partner, different gradients or different conditions. No homocitrate flux was measured.
- The peroxide, salt and glucose experiments use different media, backgrounds and endpoints. The proposed redox shuttle imports 2-oxoglutarate, opposite to the supply predictions for Lys20 and Lys21.
- The 2018 abstract describes 2-oxoglutarate self-exchange, growth without glutamate and GDH expression. Its nonfermentable carbon comparison cannot settle which metabolite crosses the membrane for lysine synthesis on glucose.
- The 4JE5 model retains an N-terminal GHM extension. Both Lys305 conformers in chain B were included. Distances describe the deposited model and cannot establish a catalytic time sequence or alternating activity in the dimer.
- HEPES occupies the proposed acceptor pocket. Aro8 bound to 2-oxoadipate was not observed in this structure. The authors could not assign a unique cofactor state to chain A.
- Only the indexed abstract of PMID 21982920 was used. The spectral change with 2-oxoadipate does not identify the amino donor or demonstrate formation of a particular cofactor intermediate.
- The formal ChEBI species balance the two steps. They do not resolve active-site protonation, imply cofactor release or represent the complete protein adduct.
- The forward carbon tracer cannot quantify nitrogen delivery by individual donors. The fraction assays lack gene assignments and the tagged reverse assay does not establish the physiological direction.
- The cytoplasmic means use all three reported entries per strain, including the single zero for wild-type saccharopine. The three zeros for wild-type 2-aminoadipate correspond to a nondetection in Figure 4. The mitochondrial NA entries have no numerical interpretation here.
- The four intermediate supplements did not restore the parental dilution series. Their uptake was unmeasured. Mutant growth is visible with added lysine in Figure S1, although it remains weaker than parental growth. The statement about failure to rescue in Results 3.2 cannot establish an absence of growth with lysine.
- The cited methods establish how the authors defined cytoplasm. They do not quantify peroxisome recovery, confirm fraction purity in the Sym1 samples or place either enzyme at the site of turnover.
- The single-copy fusion used the TDH3 promoter. Integration excludes a need for a centromeric plasmid in the wild-type control. It does not show the activity or expression level of unmodified Lys1.
- I read the plate controls qualitatively. The figure gives construct names. Tables S7 and S8 support their identities, but the plates do not show strain numbers, specific activity or metabolite concentrations.
- The Figure S8 fluorescence control used pdr5Δ cells. I did not use it to compare expression across the complementation plates. The mutation and PDB discrepancies concern separate analyses. I limited the inference to the wild-type coding sequence fused to GFP.
- The 2023 paper cites earlier work for cytosolic localization. The GFP images and mCherry rescue come from other studies. No experiment here directly measured compartment-specific saccharopine cleavage or traced its transfer from Lys9.
- The RJY5156, RJY5157 and RJY5158 strains carry lys2 and received lysine for isotope labeling. They cannot establish unperturbed lysine synthesis in S288C. The probes targeted compartments. They did not tag each pathway enzyme.
- The R16 matrix filter missed seven quantified positive controls. Lys4 has no quantitative ratios. Neither a failed cutoff nor an unavailable value excludes a matrix pool. The split reporter and APEX2 results concern different constructs and backgrounds.
- R11–R14 peptide counts and R16 and R18 isotope ratios are separate observations. The two cytosolic runs differed in peptide recovery. I did not convert counts or normalized ratios into compartment fractions or relative catalytic rates.
- The R18 control count depends on ratio availability. GAL11 lacks M/L. Thirteen FP-A or FP-B groups passed, and the two synthases already belonged to the positive set. I retained the reported calls and used Htb1 proximity alongside independent localization data.
- The W303-1A article and dissertation report a comparison without showing the double-mutant data. The displayed plate and strain lists concern single-deletion complementation. I cannot infer a quantitative growth bound or the exact lysine content of the unshown comparison.
- The yeast alignment matches 314 residues of Q04013. That agreement does not sequence the W303-1A clone. The purified transport assays on the Aspergillus homologs are separate from the yeast complementation experiment.
- The organelle gradients used different yeast strains. UTL-7A showed some marker overlap. The BJ1991 pox1 deletion preparation showed separation on Accudenz. These experiments do not identify the orientation of the carrier or rule out a small second pool.
- The reported maximal rates group two internal substrates for each tracer. Competition for citrate self-exchange gives no estimate of net lysine-pathway flux. The lys2-801 and lys2Δ0 experiments cannot establish lysine independence.
- The Σ1278b series and the BY4742 labeling series use different strains and media. The vacuolar percentages belong to their respective experiments. They cannot correct metabolite ratios measured in redox or peroxisome mutants from other studies.
- Radiolabel partition includes derivatives. Figure 2E shows different total signals after dose adjustment. Bafilomycin and the vph1 deletion perturb vacuolar function. These comparisons cannot determine proton stoichiometry or assign a single physiological direction to Ypq1.
- The GFP tag interferes with Vsb1 function. The variant pool measurements used untagged proteins. Partial redistribution of Ypq1-GFP in starving lys2Δ cells limits extrapolation of its location across time.
- The isotope control lacks LYS2 and ARG4. This strain uses supplied lysine throughout. The measured light fractions are distinct from fitted export rates. The simple and detailed estimates come from the same experiment. Neither follows lysine synthesized by Lys1.
- The earlier LYS9 RNA response does not establish direct transcriptional control by Ypq1, local Lys9 activity or passage of saccharopine across a membrane.
- The X2180 product and inhibition results and the zinc and isotope experiments were available as indexed abstracts. They give no isozyme-specific metal occupancy in living yeast. The proposed hydrolysis sequence remains an interpretation.
- The CEN.PK113-7D experiment measured amino acid fragments. Assigning each C1 signal to a particular acetyl-CoA pool assumes a synthesis site. The two pools were not isolated.
- The table and prose disagree slightly on singly labeled lysine. Daughter fractions are normalized within each parent mass. Overall enrichment requires additional weights for those masses.
- The nuclear product balance applies to a steady-state model with no outlet for s_0835. A missing transport or consumption reaction could change it. No conclusion about absence of nuclear activity in cells follows.
- The model name for r_0027 conflicts with its substrate. The r_0027 and r_0542 gene rules cannot replace the yeast assays that distinguish aconitase from Lys4. The two releases share the same assignments.
- The reversible Odc1 or Odc2 row cannot select a physiological direction. It does not establish transport by Yhm2, the site of forward transamination or access of Lys1 to saccharopine and NAD.
- The NMR fragment fractions measure intact carbon bonds. The acetyl assignments in Figure 2B and the text on p. 2467 differ. The ratio equations cannot resolve transfer between pools with indistinguishable labeling.
- The bounds assume the published atom map, a common 2-oxoglutarate source for the subtractions and retention of the assigned carbons. Carbon rearrangement or selective use of different precursor pools could change the comparison.
- The rounding calculation covers only the printed precision. It gives no experimental confidence interval. A nonpositive lower bound does not establish equal labeling.
- Acetate supplied 4% of feed carbon in the reference and 5% in the deletion experiment. The different feeds prevent attributing the larger gap to loss of Mae1 alone. Glucose-only NMR and acetate labeling also measure different quantities.
- Only the indexed abstract was available for the short Leu4 protein. Expression from a strong promoter and imaging of tagged proteins in other strains cannot apportion native leucine synthesis in the tracer cultures.
- Only the indexed abstracts were available for PMID 17542618 and PMID 17223709. They support the reported alternative substrate and proposed proton transfers. I could not verify the constructs or compare forward rates in those papers.
- The cofactor in a particular organelle cannot be identified from an in vitro activity, a whole-cell metabolite ratio or a balanced equation. The NADP activity has no asserted compartment, cofactor supply route or physiological pathway membership.
- The 2011 reverse assays used two separate variants on a C205S background. Fold changes in the abstract differ from the results. Table 2 reports kinetic parameters, which do not by themselves measure binding equilibria.
- Figure 2B compares pooled fractions to matched wild type. The percentages are approximate readings from the image. They cannot quantify the proportion of cellular Gpd1 inside peroxisomes.
- The targeting experiment changed two serines and used a mixed organelle pellet. The pellet lane represented ten times as many cells as the soluble lane. Neither the images nor the blots isolate a Ser24 effect.
- The purified kinase experiment cannot establish how strongly Ypk1 inhibits Gpd1 inside peroxisomes. The authors report residual phosphorylation after deleting YPK1 alone without showing those data.
- The earlier thesis cannot identify the strain used in the 2023 growth panel. The promoter and plasmid lists still allow more than one construct. That panel does not measure cofactor transfer.
- I rechecked the 20 mappings, preserved the prior observations and their access dates, and compared the full native graph with its public projections. The detailed Aro8 mechanism is unchanged.
- The shared catalog lookup was inconclusive for the 2010 localization paper and the thesis. For these two sources the digests identify observations taken from the public text and figure legends. The Pex21 image and the published carrier supplement have separate file digests.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261231T075543Z-yeast-lys1-gpd1
kind: record
repository: CultureBotAI/PathwayMech
title: Gpd1 targeting and activity during yeast lysine synthesis
started_at: '2026-12-31T07:55:31.337512Z'
finished_at: '2026-12-31T07:55:43.048145Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and assessed this record. This is a self-review.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: Pex21 helps Gpd1 reach peroxisomes. In a separate assay, phosphorylation
  by Ypk1 at Ser24 roughly halved the activity of purified Gpd1. The localization
  study changed two residues at once. These results leave open whether Ypk1 controls
  Gpd1 import or how much NAD Gpd1 regenerates for Lys1 in yeast.
source:
  git_revision: c9641e8316cfbeb0fcba803d6f2c33bec6ae985d
  state: working_tree
  inputs:
  - path: conf/identifier_policy.yaml
    sha256: f57137cbec6ee2ffb4abc1c2e448dd93766e37edac9b07c43cab24c5809d27f7
    role: context
  - path: conf/identifier_sources.json
    sha256: 8671b6a96447001014d6184fa7059eea5710cdbbd0d3f896c461475700beb080
    role: context
  - path: conf/rhea_directions.json
    sha256: 457116b982e566cefdf7f9e57822325c23591bbfabbfa5aac56f5a0503ecf8bb
    role: context
  - path: conf/rhea_identifier_updates.json
    sha256: cf960cdd64920622cd2cb13c88ed560cda42595b25c7bac7f89cca584b267255
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: cdd251f01a082cf458bac6c11787b61295237b7a0d044970dec4c6660217c98a
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 864596a595aa84980864253fb1f0edce393d04ce73d2a6baffcafa8768891c85
    role: context
  - path: data/pathways/l-lysine-biosynthesis-iv.yaml
    sha256: 23cd7655ecd1464b691aa5a8fc13bbecedd60f1a3117d23dec4cc5022d7b51a5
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
  - path: history/records/l-lysine-biosynthesis-iv/2026-12-31T073529Z-codex-175e4f.yaml
    sha256: 0a3d670fe66d30caceca6f30536204e1a3e4cae430be165595e7dd8954e22838
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-lys1-gpd1-1230-application.json
    sha256: 3c3e81376d1b12c9fdc0f381cbff6cc04437ca5cda307fa53a32dadbc75ab948
    role: context
  - path: reviews/structured/20261231T000923Z-yeast-lys1-dinucleotide/review.yaml
    sha256: d178698deb5bdb53839748b10ca8feaf5cf3c54b34b1a7b1b4242947ee2a7d8f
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
- target_id: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  path: data/pathways/l-lysine-biosynthesis-iv.yaml
  label: L-lysine biosynthesis IV
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-lysine-biosynthesis-iv.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: The complete Saccharomyces cerevisiae lysine record with its Aro8 mechanism
    and all 20 mappings. Check where Gpd1 acts, which protein forms the assays compare
    and what the lysine growth and metabolite measurements establish.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
checks:
- check_id: render-pages
  name: just render-pages
  command: just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: Rendered all 330 records.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: sssom-export
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All source mappings agree with the earlier export.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: kgx-export
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/m5-lys1-gpd1-1230/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/m5-lys1-gpd1-1230/kgx
  status: passed
  required: true
  exit_code: 0
  summary: The independently exported 20,774 edges and 6,820 nodes match the page
    downloads.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: lint
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Ruff checks passed.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: validate-strict
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: The closed schema validated 330 records.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: check-identifiers
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: All identifier and label policies passed for 330 records.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: validate-history
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: History checks passed for all record events.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: check-pages
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 330 records agree with the generated pages.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: validate
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Project validation passed for all 330 records.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: test
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8527 passed, 3 skipped, 22 warnings.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: The curation commit passed whitespace checks.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/l-lysine-biosynthesis-iv.yaml
  locator: Complete maintained record, participants, reactions, evidence, endpoint
    qualifiers, predictions and source mappings.
  accessed_at: '2026-12-31T07:55:41.873076Z'
  support: supports
  snapshot_sha256: 23cd7655ecd1464b691aa5a8fc13bbecedd60f1a3117d23dec4cc5022d7b51a5
  summary: The record contains 89 participants, 25 reactions, 339 pathway edges including
    80 predictions, 212 references and 20 mappings. The detailed Aro8 mechanism retains
    11 edges and 52 evidence entries.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261231T000923Z-yeast-lys1-dinucleotide/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-31T07:55:41.873076Z'
  support: context_only
  snapshot_sha256: d178698deb5bdb53839748b10ca8feaf5cf3c54b34b1a7b1b4242947ee2a7d8f
  summary: The previous review distinguished NADP use in vitro from cofactor supply
    to Lys1 in vivo. It left the sites of catalysis and transport of pathway intermediates
    unresolved.
- evidence_id: projection
  kind: record_content
  reference: pages/records/gomodel_YeastPathways_LYSINE-AMINOAD-PWY-2.html
  locator: Rendered lysine record, Aro8 mechanism, history, graph exports, browser,
    map, index and source mappings.
  accessed_at: '2026-12-31T07:55:41.873076Z'
  support: supports
  summary: All 339 pathway links and the 11 Aro8 links point to their evidence. The
    exported pathway edges retain 3,291 direct evidence entries and 392 entries on
    endpoint qualifiers. The 20,435 edges outside this pathway and all source mappings
    are unchanged.
  snapshot_sha256: 03d75594faa1ddb019d956860b3411a725ea771a865bc370d71a8b8e04a832c3
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/yeast-lys1-gpd1-1230-application.json
  locator: Native changes, source digests, graph counts and history.
  accessed_at: '2026-12-31T07:55:41.873076Z'
  support: supports
  snapshot_sha256: 3c3e81376d1b12c9fdc0f381cbff6cc04437ca5cda307fa53a32dadbc75ab948
  summary: The curation adds two proteins, two regulatory edges and five references.
    Five existing edges gain evidence. The changes preserve the reaction identities
    and all prior predictions. The two newly linked proteins already have authority
    entries.
- evidence_id: odc-reconstitution
  kind: primary_source
  reference: PMID:11013234 https://doi.org/10.1074/jbc.M004332200
  locator: Methods pp. 1916–1917, Fig. 3 and Table I p. 1918, Fig. 4 and Table II
    p. 1919, Table IV p. 1920.
  snapshot_sha256: 21b98239de95cf3bdee686f74c3fb354292f69b5bd9d1f940e1fdf4de291ef0c
  support: supports
  summary: Separate His6-tagged carriers purified from yeast mitochondria each supported
    uptake of labeled oxoglutarate when oxoadipate was inside. The two preparations
    gave 85.0 and 22.1 mmol/min/g protein, versus 0.4 and 0.2 without internal organic
    substrate. Inhibition constants specifically describe competition with external
    oxoglutarate.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: odc-compartment
  kind: primary_source
  reference: PMID:11013234 https://doi.org/10.1074/jbc.M004332200
  locator: Native mitochondrial immunoblot, Fig. 1 and Fig. 2 with Aac2p and mitochondrial
    Hsp70 fractionation controls, pp. 1917–1918.
  snapshot_sha256: 21b98239de95cf3bdee686f74c3fb354292f69b5bd9d1f940e1fdf4de291ef0c
  support: supports
  summary: Antibody detection and fractionation establish native inner-membrane localization
    in YPH499. The same study distinguishes the proteins purified from individual
    expression plasmids.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yeast-growth-rescue
  kind: primary_source
  reference: PMID:28784321 https://pubmed.ncbi.nlm.nih.gov/28784321/
  locator: NCBI PubMed XML, author abstract, conditional growth on 2% glucose in lysine-prototroph
    YPH499 derivatives.
  snapshot_sha256: 342f24b113739acdb27c3947012a2f799f5dd6124b471734ced56188afcbcddf
  support: supports
  summary: Combined loss of YHM2, ODC1 and ODC2 caused a lysine growth defect, whereas
    the single yhm2 and double odc1 odc2 genotypes retained growth. Lysine rescued
    the triple mutant and 2-aminoadipate was partially effective.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: s288c-odc1
  kind: database
  reference: UniProtKB:Q03028
  locator: Reviewed full-length entry, proteinDescription, gene/locus, organism, sequence
    and FUNCTION/SUBCELLULAR LOCATION.
  snapshot_sha256: e892f65eed92d690f0fc62e3fe4f4e14947103297e0fc227df4a55cc3a7e592b
  support: supports
  summary: ODC1 maps to YPL134C and the S288C reference protein is 310 residues.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: s288c-odc2
  kind: database
  reference: UniProtKB:Q99297
  locator: Reviewed full-length entry, proteinDescription, gene/locus, organism, sequence
    and FUNCTION/SUBCELLULAR LOCATION.
  snapshot_sha256: 50737edfac5b74ae8016befbf238894434810ac6355220c20e9b24ec0bc275d6
  support: supports
  summary: ODC2 maps to YOR222W and the S288C reference protein is 307 residues.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: transport-process
  kind: database
  reference: GO:1990551 https://www.ebi.ac.uk/QuickGO/term/GO:1990551
  locator: Original QuickGO definition and PMID:11013234 definition xref.
  snapshot_sha256: 86e3b2e97962f332df8968d8857f12e78b62b86f436abf9b727b8e0fe95544d3
  support: supports
  summary: The process term includes movement into or out of a mitochondrion. The
    term alone does not determine net flux.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: transport-function
  kind: database
  reference: GO:0005310 https://www.ebi.ac.uk/QuickGO/term/GO:0005310
  locator: Original QuickGO name, definition and term status.
  snapshot_sha256: 946d81ea4192e8f34aa840cfbb8066d0524582ba2244309ce1dfe8115fcb78cc
  support: supports
  summary: Dicarboxylic acid transmembrane transporter activity specifies movement
    across a membrane. Vesicle measurements identify the particular substrates in
    this record.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: hcs-native-fractions
  kind: primary_source
  reference: PMID:9099739
  locator: Primary publisher PDF, pp. 10840–10845. Figures 1 and 3–8. Nuclear lanes,
    expression clones 9 and 20, DAPI and membrane/nuclear fractions.
  support: supports
  snapshot_sha256: 65be38dbe9d2b8a71579e1183af806c5d9e44d44f3d382767e5167629035e270
  summary: The 47- and 49-kDa bands corresponding to Lys20 and Lys21 were predominantly
    nuclear. Antibodies had differing selectivities, and the high-density membrane
    fraction could contain nuclear fragments.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: lys20-targeting-rescue
  kind: primary_source
  reference: PMID:20810648
  locator: Primary publisher PDF, pp. 1907–1908, Figures 4C and 5A/B. Microscopy and
    plasmid methods on pp. 1910–1911.
  support: supports
  snapshot_sha256: 133f349f3d6263951cca048c3fb08b980c53e4eddc0c2bf4a22badbe7d884049
  summary: Cytoplasm-enriched ΔC10 and NES Lys20 constructs supported lysine-independent
    growth, as did wild-type Lys20. The separate R31A and E155A variants and empty-vector
    control did not rescue growth.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: lys20-genotypes
  kind: primary_source
  reference: PMID:20810648, Supplemental Table S1
  locator: Publisher Word document. Strain LPY11411, complementing transformants LPY13837,
    LPY15138 and LPY15227, and pRS202 derivative rows.
  support: supports
  snapshot_sha256: a12d9e0a3d5a7ddf745bf175278c632adfa35f6f4e2b5312baf6f53e20d09b18
  summary: The W303 double-deletion strain received distinct plasmids carrying the
    wild-type, ΔC10 or NES Lys20 constructs. The two active-site variants are separately
    cataloged.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: hcs-mito-purification
  kind: primary_source
  reference: DOI:10.1016/j.celrep.2017.06.014
  locator: Original Table S1, Results - Summary of Study, rows 1082 and 1137, columns
    AT, AV, AW and independent profiling in AO–AR.
  support: supports
  snapshot_sha256: 6ba5e58d420dccfa4369e75ce1c33796197fb236ac579bf43088004443da64e7
  summary: Mean log2 purified/crude mitochondrial ratios were −1.83045 for Lys21 and
    −1.71312 for Lys20 across four replicates. Both were Class 3, with no high-confidence
    mitochondrial assignment.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: hcs-gfp-conditions
  kind: primary_source
  reference: DOI:10.1093/nar/gkt933
  locator: LoQAtE laboratory Proteome Summary workbook, Sheet1, rows 240 and 3729,
    including the six localization columns.
  support: supports
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  summary: The Lys20 reporter was nuclear in all six conditions. The Lys21 reporter
    was cytosolic after DTT, peroxide or starvation and below threshold in the other
    three conditions.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: lys21-issuer-inference
  kind: database
  reference: UniProtKB:Q12122
  locator: Version 205, SUBCELLULAR LOCATION /comments/5/subcellularLocations/0, and
    GO cross-references for nucleus and mitochondrion.
  support: supports
  snapshot_sha256: 113b7d1a4351ecc8b4e054f4ce99a2a83101fa3088b9f7cca631f4c20e5aae5b
  summary: The reviewed mitochondrial annotation uses curator inference ECO:0000305.
    The GO mitochondrion IEA is derived from UniProtKB-SubCell. The quantitative mitochondrial
    fractionation and nuclear data have separate provenance.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: aconitase-substitutions
  kind: primary_source
  reference: PMID:23106124
  locator: Results, sections 6 and 7 of the publisher XML, Table 1, Figure 3 and the
    paragraph following the figure. See also Experimental procedures, section 26.
  snapshot_sha256: e94acef71d3565c9573458d08d460e98af470a29bd69e63f57d7a716d0f77649
  support: supports
  summary: Yeast Lys12 served as the reporter for homoisocitrate. The authors report
    conversion from homocitrate with yeast aconitases and Lys4. The plotted example
    uses other upstream proteins.
  accessed_at: '2026-12-17T21:41:19.069950Z'
- evidence_id: aconitase-deletions
  kind: primary_source
  reference: PMID:23106124
  locator: Results, section 8 of the publisher XML, Figure 4 and the single and double
    deletion comparisons.
  snapshot_sha256: e94acef71d3565c9573458d08d460e98af470a29bd69e63f57d7a716d0f77649
  support: supports
  summary: With glutamate supplied, both single mutants grew more slowly without lysine.
    The effect was greater for aco2. The double mutant required lysine.
  accessed_at: '2026-12-17T21:41:19.069950Z'
- evidence_id: lys1-redox
  kind: primary_source
  reference: PMID:28928432
  locator: Results, Role of peroxisomal redox shuttles in lysine biosynthesis, Figure
    4B–F and the amino acid analysis methods.
  snapshot_sha256: e7abf4105cdbb396e1dcc8162ea7b383a4c6f7fbb17b92f89f71fe97fa8ccdbc
  support: supports
  summary: The double mutant lacking MDH3 and GPD1 had a much higher whole-cell saccharopine-to-lysine
    ratio than either single mutant or wild type. Blocking PTS1 import or tagging
    the C terminus of Lys1 restored growth without added lysine. Blocking PTS2 import
    did not restore growth.
  accessed_at: '2026-12-17T21:41:19.069950Z'
- evidence_id: saccharopine-ii
  kind: primary_source
  reference: PMID:14304864
  locator: Jones and Broquist (1965), pp. 2533–2535, Tables III–VII, Figure 2 and
    reactions a and b.
  snapshot_sha256: 26ec81b429fa292ba38c5f6e8ad9464e3313aa62fee69bd54e49a705a2d79759
  support: supports
  summary: With labeled aminoadipate, ly-1 gave 98% in saccharopine and 0% in lysine
    under the authors’ L-isomer assumption. Table IV and its accompanying text differ
    on the label position. The ly-1 and ly-9X extracts had reciprocal activity losses
    in reverse-direction assays. In a separate experiment, labeled semialdehyde gave
    a product matching authentic saccharopine by chromatography, electrophoresis and
    cocrystallization.
  accessed_at: '2026-12-17T21:41:19.069950Z'
- evidence_id: saccharopine-iii
  kind: primary_source
  reference: PMID:4380448
  locator: Jones and Broquist (1966), p. 3430, Summary and equation 1, pp. 3432–3433,
    Figure 2 and Tables II–III.
  snapshot_sha256: f0ddfba55388b4306b972057779c9ae6066844d37ab236b1a4cb50293b354a20
  support: supports
  summary: The yeast reductase used the semialdehyde and glutamate to form saccharopine.
    Replacing NADPH with NADH reduced the absorbance change from 0.460 to 0.044 per
    minute. Glutamate label appeared in saccharopine. The text and the Table III legend
    differ on the enzyme fraction. The Summary links the two reactions through saccharopine,
    while the reported reductase assays measure one reaction at a time.
  accessed_at: '2026-12-17T21:41:19.069950Z'
- evidence_id: saccharopine-iv
  kind: primary_source
  reference: PMID:4287986
  locator: Saunders and Broquist (1966), pp. 3435–3438, equations 1–2, Figure 2, Tables
    II and IV, and Coenzyme Specificity.
  snapshot_sha256: 89546d36bd66ddbf28a7bb9dc89e27965c86f5f176ce8bd56213d68d15df6423
  support: supports
  summary: Figure 2 shows lysine formation from saccharopine and a separate reverse
    reaction. Table II measures reverse consumption of lysine, 2-oxoglutarate and
    NADH. In Table IV the relative rates of reduction are 100 for NAD and 5 for NADP,
    although the text says NADP could not substitute. The results establish a preference
    and leave the small signal unresolved.
  accessed_at: '2026-12-17T21:41:19.069950Z'
- evidence_id: saccharopine-xu
  kind: primary_source
  reference: PMID:17002315
  locator: Xu, West and Cook (2006), indexed abstract, first two sentences and inhibition
    analysis.
  snapshot_sha256: a840b279cd8f13c62151384d0a2c4cca63bf8fa29d044071f1027c8af0877d50
  support: supports
  summary: The authors infer that the histidine-tagged yeast dehydrogenase binds NAD
    before saccharopine in the lysine-forming direction. Their discussion of NADH,
    lysine and 2-oxoglutarate binding concerns the opposite direction.
  accessed_at: '2026-12-17T21:41:19.069950Z'
- evidence_id: saccharopine-vashishtha
  kind: primary_source
  reference: PMID:18416559
  locator: Vashishtha, West and Cook (2008), indexed abstract, opening sentences and
    product inhibition results.
  snapshot_sha256: 5cf8697f60aa9f87bea7ee21502744669fe9c68349f59c67cb0b53b86a1352e5
  support: supports
  summary: For the histidine-tagged yeast reductase at pH 7, the authors infer that
    NADPH binds before aminoadipate semialdehyde and then glutamate. Binding of NADP
    before saccharopine describes the reverse reaction.
  accessed_at: '2026-12-17T21:41:19.069950Z'
- evidence_id: aminoadipate-tagged-preparations
  kind: primary_source
  reference: PMID:19342587
  locator: Table 1, rows 5, 15 and 18. Figure 2, caption on p. 7 and plots on p. 10
    of the author manuscript.
  snapshot_sha256: a19a4d9210da834bad2c54957eedd97a786b7ca041092713d57169297c957abc
  support: supports
  summary: YGL202W, YJL060W and YER152C each gave signals above the YDL168W and no-protein
    controls with aminoadipate, 2-oxoglutarate and pyridoxal phosphate.
  accessed_at: '2026-12-18T01:21:38.445706Z'
- evidence_id: aminoadipate-reverse-equation
  kind: database
  reference: RHEA:12602
  locator: Rhea release 142, reaction 12602, directional relation to 12603 and participants
    on each side.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Rhea specifies glutamate and 2-oxoadipate as products in this direction.
    The coupled yeast assay followed only glutamate production.
  accessed_at: '2026-12-18T01:21:38.445706Z'
- evidence_id: aro8-identity
  kind: database
  reference: UniProtKB:P53090
  locator: UniProtKB P53090, genes/0, organism and cross-references 23 and 48.
  snapshot_sha256: 891761af8ccc6b7221edbfc2c68c14f57d1da70eac968b8a192a30e0677c9ac7
  support: supports
  summary: The S288C entry connects YGL202W to the existing SGD S000003170 participant.
    It does not establish an exact match to the sequence of the expressed preparation.
  accessed_at: '2026-12-18T01:21:38.445706Z'
- evidence_id: bna3-identity
  kind: database
  reference: UniProtKB:P47039
  locator: UniProtKB P47039, entry 203, genes/0, organism, sequence and cross-references
    19 and 40.
  snapshot_sha256: 497e21fe5ab119afb3023c8b59ada8080c23b8beb57393c1ff918375e87feb57
  support: supports
  summary: The S288C entry associates Bna3 with YJL060W and SGD S000003596. Its recommended
    protein name concerns another substrate.
  accessed_at: '2026-12-18T01:21:38.445706Z'
- evidence_id: lys2-adenylation
  kind: primary_source
  reference: PMID:10320345
  locator: Indexed abstract, aminoadipate-dependent pyrophosphate exchange and carrier
    loading and discharge experiments.
  snapshot_sha256: 53a8be7e60c522920a02d56130aee57dc61154a6e68ab5bee26ad49f169c7544
  support: supports
  summary: A Lys2 fragment supported aminoadipate-dependent ATP exchange. The separate
    NADPH discharge assay used a carrier loaded with a substrate analogue.
  accessed_at: '2026-12-18T01:21:38.445706Z'
- evidence_id: aminoadipate-king
  kind: primary_source
  reference: DOI:10.1126/science.1165620
  locator: King et al. (2009), supporting online material, Procedure for manual experiments,
    Protein expression and 2-aminoadipate aminotransferase activity.
  snapshot_sha256: 107b8cd9815a05c8f0887ab655e38d9a1361c55dbb88612caf843e7fb016aebc
  support: supports
  summary: The university supplement identifies polyhistidine-tagged YGL202W, YJL060W
    and YER152C preparations. The assay followed glutamate formation through a coupled
    NADPH signal. Neither tag position nor host strain is given.
  accessed_at: '2026-12-18T01:21:38.445706Z'
- evidence_id: aminoadipate-matsuda1
  kind: primary_source
  reference: PMID:5792664
  locator: Matsuda and Ogur (June 1969), pp. 3352–3353, 3355–3358, Transaminase Assay,
    Figures 1 and 5–7, Table I and Transaminases of Isolated Mitochondria.
  snapshot_sha256: ed35a7a2b4bb199b5a95b26d0b6c67038f35bf917677ba0a898ae1eae6e4ad53
  support: supports
  summary: The two transaminase fractions from the F₂ baker’s yeast isolate produced
    0.106 and 0.080 µmol of aminoadipate from ketoadipate and glutamate. The mitochondrial
    preparation showed activity in the first fraction. These separations do not identify
    either fraction with a modern yeast gene.
  accessed_at: '2026-12-18T01:21:38.445706Z'
- evidence_id: aminoadipate-larson
  kind: primary_source
  reference: DOI:10.1016/S0021-9258(19)83991-1
  locator: Larson, Sandine and Broquist (1963), pp. 275–276, 278–282, Figures 4–6,
    Tables III–IV and Discussion.
  snapshot_sha256: fee451fecd8c9a87a02cee87c802243e88f4a153d59e0eecedf0a25fc40d6b5f
  support: supports
  summary: The dialyzed yeast extract required aminoadipate, ATP and a reduced pyridine
    nucleotide for the adduct signal. Both DPNH and TPNH supported color formation.
    Labeled substrate in the separate resting-cell experiment yielded a labeled derivative
    consistent with a cyclic product. The authors explicitly describe indirect detection.
  accessed_at: '2026-12-18T01:21:38.445706Z'
- evidence_id: aminoadipate-yer
  kind: database
  reference: UniProtKB:P10356
  locator: UniProtKB P10356, entry 170, primaryAccession, secondaryAccessions, genes/0,
    organism, sequence and cross-references 4, 18, 21 and 35.
  snapshot_sha256: 7918632dc3a5d7b98b4f2a7ac74cb842fb8fc88b0377fb0665a13ed1089a9ef3
  support: supports
  summary: The reviewed S288C entry identifies YER152C, SGD S000000954 and RefSeq
    NP_011079.3. D3DM59 is secondary. The recommended name remains Uncharacterized
    protein YER152C, while the SGD GO cross-reference reports direct-assay evidence
    for aminoadipate transamination.
  accessed_at: '2026-12-18T01:21:38.445706Z'
- evidence_id: lys-rhea-12930
  kind: database
  reference: RHEA:12930
  locator: Rhea 142 RDF, rh:12930 rh:substrates rh:12929_L and rh:products rh:12929_R.
    Master rh:12929 rh:directionalReaction rh:12930.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved reaction uses master 12929 from side L to side R. Its equation
    is acetyl-CoA + 2-oxoglutarate + H2O => (2R)-homocitrate + CoA + H(+).
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: lys-rhea-26102
  kind: database
  reference: RHEA:26102
  locator: Rhea 142 RDF, rh:26102 rh:substrates rh:26101_L and rh:products rh:26101_R.
    Master rh:26101 rh:directionalReaction rh:26102.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved reaction uses master 26101 from side L to side R. Its equation
    is (2R)-homocitrate => cis-homoaconitate + H2O.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: lys-rhea-15487
  kind: database
  reference: RHEA:15487
  locator: Rhea 142 RDF, rh:15487 rh:substrates rh:15485_R and rh:products rh:15485_L.
    Master rh:15485 rh:directionalReaction rh:15487.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved reaction uses master 15485 from side R to side L. Its equation
    is cis-homoaconitate + H2O => (2R,3S)-homoisocitrate.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: lys-rhea-11901
  kind: database
  reference: RHEA:11901
  locator: Rhea 142 RDF, rh:11901 rh:substrates rh:11900_L and rh:products rh:11900_R.
    Master rh:11900 rh:directionalReaction rh:11901.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved reaction uses master 11900 from side L to side R. Its equation
    is (2R,3S)-homoisocitrate + NAD(+) => 2-oxoadipate + CO2 + NADH.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: lys-rhea-12603
  kind: database
  reference: RHEA:12603
  locator: Rhea 142 RDF, rh:12603 rh:substrates rh:12601_R and rh:products rh:12601_L.
    Master rh:12601 rh:directionalReaction rh:12603.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved reaction uses master 12601 from side R to side L. Its equation
    is 2-oxoadipate + L-glutamate => L-2-aminoadipate + 2-oxoglutarate.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: lys-rhea-12602
  kind: database
  reference: RHEA:12602
  locator: Rhea 142 RDF, rh:12602 rh:substrates rh:12601_L and rh:products rh:12601_R.
    Master rh:12601 rh:directionalReaction rh:12602.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved reaction uses master 12601 from side L to side R. Its equation
    is L-2-aminoadipate + 2-oxoglutarate => 2-oxoadipate + L-glutamate.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: lys-rhea-46938
  kind: database
  reference: RHEA:46938
  locator: Rhea 142 RDF, rh:46938 rh:substrates rh:46936_R and rh:products rh:46936_L.
    Master rh:46936 rh:directionalReaction rh:46938.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved reaction uses master 46936 from side R to side L. Its equation
    is L-2-aminoadipate + ATP + NADPH + H(+) => (S)-2-amino-6-oxohexanoate + AMP +
    diphosphate + NADP(+).
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: lys-rhea-10022
  kind: database
  reference: RHEA:10022
  locator: Rhea 142 RDF, rh:10022 rh:substrates rh:10020_R and rh:products rh:10020_L.
    Master rh:10020 rh:directionalReaction rh:10022.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved reaction uses master 10020 from side R to side L. Its equation
    is (S)-2-amino-6-oxohexanoate + L-glutamate + NADPH + H(+) => L-saccharopine +
    NADP(+) + H2O.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: lys-rhea-12441
  kind: database
  reference: RHEA:12441
  locator: Rhea 142 RDF, rh:12441 rh:substrates rh:12440_L and rh:products rh:12440_R.
    Master rh:12440 rh:directionalReaction rh:12441.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved reaction uses master 12440 from side L to side R. Its equation
    is L-saccharopine + NAD(+) + H2O => L-lysine + 2-oxoglutarate + NADH + H(+).
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: lys20-disruption
  kind: primary_source
  reference: PMID:8923736
  locator: '#/resultList/result/0/abstractText, D1298 disruption and overexpression'
  snapshot_sha256: 885ddf152cf5045e6dc36a7c1efc6abc121cc7eb6a4f8eb7a3a590c71e65edac
  support: supports
  summary: The study assigns homocitrate synthase activity to D1298, named LYS20.
    Disrupted segregants still grew on minimal medium and retained less synthase activity.
    The residual activity supports a second source but does not identify it by itself.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: lys21-carbon-source
  kind: primary_source
  reference: PMID:18524920
  locator: '#/resultList/result/0/abstractText, first three sentences on paralogs
    and carbon source'
  snapshot_sha256: bf4bb94cd16e13adc5299b9bc61f26e435dfd87e63fc9031d250e006e386b7a8
  support: supports
  summary: The authors report overlapping contributions of the two yeast synthases
    during fermentative metabolism. Lys21 provided most homocitrate during growth
    on ethanol. The abstract gives no intracellular localization measurement.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: hcs-pool-comparison
  kind: primary_source
  reference: PMID:21895798
  locator: Quezada et al., pp. 580–581, Tables 1 and 2, BY4741 plasmid comparison
    without added lysine
  snapshot_sha256: 6e358c39d953a35125c2784cb0ce131219e4420900392fdf8a68b2c784ef7270
  support: supports
  summary: For WT/pRS426, WT/pMUL20 and WT/pMUL21, mean synthase activities were 29,
    63 and 170 nmol/min/mg. Total free lysine was 20, 158 and 20 nmol per 10⁸ cells,
    respectively. The strain with the highest extract activity had the same mean pool
    as the vector control.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: hcs-binding-order
  kind: primary_source
  reference: PMID:15362863
  locator: '#/resultList/result/0/abstractText, substrate addition, product release
    and final fluorescence comparison'
  snapshot_sha256: 3522e771cb59e44df1082ac906c5bb8b9f3e2fe473c130d1fa7f0c771f3f73ef
  support: supports
  summary: Kinetics of the histidine-tagged yeast enzyme favor 2-oxoglutarate binding
    before acetyl-CoA and CoA release before homocitrate. Fluorescence data leave
    alternative binding orders possible. The abstract does not assign this preparation
    to a particular paralog.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: hcs-coa-assay
  kind: primary_source
  reference: PMID:14984204
  locator: '#/resultList/result/0/abstractText, enzyme assay and kinetic parameters'
  snapshot_sha256: 15df03e17d772970be30ee5b08be0d857e549b381c3425ef8b746faef61fad1a
  support: supports
  summary: The tagged yeast synthase assay followed oxidation of released CoASH with
    a dye. One equivalent of dye reacted per CoASH. The authors report apparent Michaelis
    constants of 24 µM for acetyl-CoA and 1.3 mM for 2-oxoglutarate at pH 7.5. The
    dye belongs to the detection system.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: hcs-substitutions
  kind: primary_source
  reference: PMID:18533686
  locator: '#/resultList/result/0/abstractText, Glu155, His309 and Tyr320 substitutions'
  snapshot_sha256: 679d74a8d7f2c5168cc0dd3f828a123b9eb963dfbd41a253daa07899de80b339
  support: supports
  summary: The yeast study reports no detectable activity for H309A and H309N in the
    standard comparison and a thousandfold loss for E155A and E155Q. A proposed catalytic
    role for Glu155 and His309 follows from the measurements and modeling. The paper
    abstract gives no protein accession.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: hcs-salt-comparison
  kind: primary_source
  reference: PMID:15897192
  locator: Andi et al., part I, pp. 31627–31628, Effect of Monovalent and Divalent
    Cations, p. 31630, Figure 7 inset, and p. 31631, Discussion
  snapshot_sha256: 89d49d0ccc7e41165172f2787b1888d30874df2970f61f82ed73cdf2ac1c5df1
  support: supports
  summary: The authors compared magnesium, manganese and calcium salts. Inhibition
    depended on the assay conditions. The inset plots magnesium at two acetyl-CoA
    concentrations. The study did not identify a bound catalytic metal in an individual
    yeast paralog.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: acetate-labeling
  kind: primary_source
  reference: PMID:12796305
  locator: CEN.PK113-7D, p. 600, Table 2 on p. 602, discussion on pp. 604 and 606,
    feed acetate fraction 0.04
  snapshot_sha256: 1f5eedb28a9357abe389aade6d9051df109653077c4e5fb0e4379af62973fd85
  support: supports
  summary: The authors estimate 29.7% labeling of the lysine carbon derived from acetyl-CoA
    using Lys minus Pro. They contrast this with about 4% for a mitochondrial proxy
    from glutamate. They infer separate precursor pools. Nuclear synthesis is part
    of their interpretation. Homocitrate transport was not measured.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: lys21-screen
  kind: primary_source
  reference: DOI:10.1093/nar/gkt933
  locator: Proteome Summary, Sheet1, row 3729, columns A, B, F, K, P, U, V and AA,
    with headers in row 1
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: LYS21 (YDL131W) was reported as below threshold (control, Pup2-DAmP, MA3),
    and as cytosol (DTT, peroxide, starvation).
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: lys4-fraction
  kind: primary_source
  reference: DOI:10.1016/j.celrep.2017.06.014
  locator: Table S1, Results - Summary of Study, row 1461, columns A, B, H, M and
    AT–AW and BH with footnote 5
  snapshot_sha256: 6ba5e58d420dccfa4369e75ce1c33796197fb236ac579bf43088004443da64e7
  support: supports
  summary: LYS4 (P49367, YDR234W) has a mean log₂ purified/crude mitochondrial ratio
    of 0.348018 across four replicates, Class 1. The high-confidence mitochondrial
    set includes this protein. The submitochondrial call is Matrix/IM, which combines
    two locations.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: aco1-fraction
  kind: primary_source
  reference: PMID:15975908
  locator: Results, sec11 and Figure 1B, rows 1–6, fractions T, C and M
  snapshot_sha256: f85fe9f8f41763047d4c6560f4388de1f87bddebd01dd488eab56d51f2529c3d
  support: supports
  summary: Chromosomal and plasmid Aco1 partitioned mainly with mitochondrial Hsp60
    and mtHsp70, opposite the Bmh1 marker. Leakage of the mitochondrial markers into
    the cytosolic fraction complicates interpretation of the weak Aco1 signal there.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: aco1-loading
  kind: primary_source
  reference: PMID:27738674
  locator: Methods, S11, and Results, S21, Figure 10A, lanes 1–6, and 10B, lanes 1–9
  snapshot_sha256: f2bf708857ff371b20749a0ebd3be043ce3c3ed2700985d528217de79214d1e3
  support: supports
  summary: Native gels detected sulfur-35 incorporation into endogenous Aco1 in isolated
    yeast mitochondria with either scaffold. Nfs1 depletion nearly eliminated the
    signal. The authors identify aconitase as a [4Fe–4S] protein. The readout reports
    cluster loading without counting its iron atoms.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: ketoacid-balance
  kind: primary_source
  reference: PMID:4284830
  locator: Strassman and Ceci, pp. 4360–4361, Table II, Figure 7 and Table III
  snapshot_sha256: 192a52a3475506fcd0174e60d63be70a2a27d5ac3b2cbaff4cf863a00d980144
  support: supports
  summary: In the partially purified preparation the paired amounts of 2-oxoadipate
    and reduced DPN were 0.27 and 0.26, 0.32 and 0.29, and 0.16 and 0.15 µmol. The
    near-equimolar products support the redox balance. The extract does not identify
    a particular yeast gene.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: lys12-turnover
  kind: primary_source
  reference: PMID:19530703
  locator: PMC2760458, Enzymes S3, Enzyme Assay S4 and Results S11, Table 1 and following
    paragraph
  snapshot_sha256: fa6b38f32b0738914232692b22851503e84b3eea8f3cbf42d67b25e74c096157
  support: supports
  summary: The authors monitored NAD reduction with Mg–homoisocitrate. Table 1 gives
    wild-type turnover of 13 ± 1 per second and 0.019 ± 0.001 for Y150F. The second
    variant heading reads K260M, whereas the methods and results text specify K206M.
    The comparison does not assign an effect to residue 260. S288C Lys12 has Lys206
    and Val260.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: aro8-forward-extracts
  kind: primary_source
  reference: PMID:9491082
  locator: Urrestarazu et al., pp. 231–232, extract assay, p. 234 and Table 5B on
    p. 236.
  snapshot_sha256: 6d45544f16cd9e2317c52944b870fd6e8617bffd0dd255373247b5f438c3976d
  support: supports
  summary: Desalted yeast extracts formed labeled 2-oxoglutarate from labeled glutamate
    with 2-oxoadipate. Changing from ARO8 to aro8-2 across matched tetrad members
    gave 158 versus 65 in the aro9-1 pair and 164 versus 80 in the ARO9 pair, in nmol/min/mg
    protein. This supports an Aro8 contribution in the biosynthetic direction. Both
    aro8 extracts retained activity.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: aro8-substrates
  kind: primary_source
  reference: PMID:21982920
  locator: '#/resultList/result/0/abstractText, substrate screen and absorbance changes'
  snapshot_sha256: 228feb07f3f4d5945315c02a093d1cba0ffe580dfabe6461e4eb4bd8cf4c2b16
  support: supports
  summary: The authors report both 2-oxoadipate and L-aminoadipate as substrates and
    a spectral change on adding 2-oxoadipate to free enzyme. The abstract names tyrosine
    in the pH-rate comparisons. It does not measure the share of cellular lysine flux.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: aro8-cofactor-model
  kind: database
  reference: DOI:10.2210/pdb4je5/pdb
  locator: 4JE5 mmCIF, _entity_poly and _atom_site, A PLP601, B and C PMP1000 and
    D LLP305
  snapshot_sha256: 5014dc570887452c1863e52659689e4acd3c86f644598cac68d7cc92faf55b6e
  support: supports
  summary: All four chains match P53090 after an N-terminal GHM extension. Chain D
    models LLP at 305 with its OP1 2.57 Å from Tyr105 OH in chain C. Chains B and
    C model PMP. Chain A models PLP, although the paper describes ambiguity in the
    density.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: bna3-specificity
  kind: primary_source
  reference: PMID:18205391
  locator: '#/resultList/result/0/abstractText, Bna3p versus Bna7 assignment'
  snapshot_sha256: 3002dd9a76ddf1735dd61a517b0283a552ed2a81aceeb83b432faf8c8706c7df
  support: supports
  summary: The authors distinguish the probable kynurenine aminotransferase Bna3 from
    the formamidase Bna7. This study does not establish the direction of aminoadipate
    metabolism.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: bna3-plp-model
  kind: database
  reference: DOI:10.2210/pdb3b46/pdb
  locator: 3B46 mmCIF, _struct_ref, _entity_poly, _refine and _atom_site, LLP271 in
    A and B, Tyr88 in the partner chain
  snapshot_sha256: 0b16fa1875fd3ed2f25c90b5ec980cbe0a5badc9a219bb6532cf87b2da7c6405
  support: supports
  summary: The 2.00 Å model contains a pyridoxal phosphate adduct at Lys271 in both
    chains. After an N-terminal AGH extension both polymer sequences match P47039
    residues 1–444. LLP271 OP2 lies 2.58 and 2.40 Å from the opposite chain’s Tyr88
    OH in chains A and B, respectively.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: lys9-apo
  kind: database
  reference: DOI:10.2210/pdb2axq/pdb
  locator: 2AXQ mmCIF, _entity_poly, _struct_ref, _struct_ref_seq_dif, _pdbx_struct_assembly
    and _atom_site, chain A, SO4 501–504
  snapshot_sha256: e0d55906d34376b1244fc48ab0fa51f6d06b6edaba25751f4815dbf50a15304a
  support: supports
  summary: After the 21-residue extension, chain A matches P38999 residues 1–446.
    The 1.70 Å model contains residues 2–446 and four sulfate ions. The assembly uses
    two copies of chain A. This structure identifies the tagged reductase but does
    not establish substrate order.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: lys1-reverse-rates
  kind: primary_source
  reference: PMID:22243403
  locator: Methods S3 and S5, Results S17, Table 2, row V₂/Eₜ and footnote a
  snapshot_sha256: 0ee83a071f7c4401877bd0f2643a9c769b6e506e355d9e591ad28f303a943550
  support: supports
  summary: The assay monitored NADH oxidation during saccharopine formation. The listed
    rates per enzyme are 106 s⁻¹ for the C205S comparator, 0.73 for K77M, 3.83 for
    H96Q and 0.16 for both substitutions. Each variant retains C205S. These rates
    describe the reverse of lysine synthesis.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: lys1-closed-model
  kind: database
  reference: DOI:10.2210/pdb3uh1/pdb
  locator: 3UH1 mmCIF, _struct_ref, _entity_poly, _struct_ref_seq_dif and _atom_site,
    chain A, SER205, NAI374, SHR375
  snapshot_sha256: 0543c0e50736187c9e1cca71e64c6a8851ac78bb40cbe0844271ca2b37dea6b2
  support: supports
  summary: The polymer matches P38998 residues 1–373 except for C205S. The model spans
    residues 3–369. The Asp227 OD1 to NAI O2B distance is 2.56 Å. SHR atom N lies
    within 3.7 Å of both Lys77 NZ and His96 NE2. Distances were calculated from the
    deposited coordinates.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: swat-conditions
  kind: primary_source
  reference: PMID:26928762
  locator: PMC4869835, Results S8, Discovering new peroxisomal proteins, Figure 4a–b
    discussion and link to Supplementary Table 7
  snapshot_sha256: 8e09fc5e074f14fa1ac74bc9ad3093e3781dadc5c22439bf61a13e4f1794d395
  support: supports
  summary: The authors compared N-terminal reporter colocalization with Pex3-mCherry
    in glucose with earlier C-terminal calls. A C-terminal tag can mask a targeting
    signal. The authors caution that microscopy alone can confuse close apposition
    with colocalization.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: swat-lys1-row
  kind: primary_source
  reference: DOI:10.1038/nmeth.3795
  locator: NIHMS67076-supplement-Table_S7.xlsx, Table S7, A1:E2 and A35:D35
  snapshot_sha256: a389ab0d20de05021aed841985870ff6ab8de0017017de36915cb5b966521569
  support: supports
  summary: Row 35 identifies YIR034C as LYS1. The N-terminal tag column reads + and
    the C-terminal comparison reads − for colocalization with Pex3. Row 1 attributes
    the C-terminal calls to Huh et al. (2003).
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: pex3-lysine
  kind: primary_source
  reference: PMID:41612055
  locator: Košir et al., pp. 3–4 and 6–7, Data analysis, Results and Figures 1e and
    2a
  snapshot_sha256: c2407e25a3d41a610aab914663833ef903a0201cf757299911f40777a4fd9ee1
  support: supports
  summary: The acetate-grown pex3 to wild-type lysine ratio was 1.21 with p = 0.067
    across three biological replicates. This exceeds the study’s p-value cutoff of
    0.05. The study did not detect lysine pathway intermediates. The whole-cell result
    cannot establish peroxisomal transport.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: sym1-pools
  kind: primary_source
  reference: DOI:10.3390/cells12050692
  locator: BioC document 10000845, offsets 11093, 11722, 26637 and 27032, Results
    and Figures 3–4
  snapshot_sha256: 28f8f9de0eb0234576a51c55371401db7b78c3b30d600332920bc945d36a2e2a
  support: supports
  summary: The BY4741 comparison reports higher cytoplasmic 2-aminoadipate and saccharopine
    and lower lysine in sym1Δ cells. Figure 4 reports normalized intensities with
    n = 3. The study permits a defect at multiple steps. It does not directly measure
    transport of any of these metabolites.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: yhm2-citrate
  kind: primary_source
  reference: PMID:20371607
  locator: PMC2878499, Results sec15, substrate specificity, and Figure 1A, internal
    oxoglutarate and oxoadipate
  snapshot_sha256: fb7ab614695687f986928510e7ce78c4532022ae30db634bf93669b0b93ca018
  support: supports
  summary: Internal 2-oxoglutarate supported labeled citrate uptake by reconstituted
    Yhm2. The authors report no exchange with internal 2-oxoadipate under these conditions.
    This experiment used a different external tracer from the Odc study.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: lys-rhea-directions
  kind: database
  reference: https://ftp.expasy.org/databases/rhea/tsv/rhea-directions.tsv
  locator: Master rows 10020, 11900, 12440, 12601, 12929, 15485, 26101 and 46936,
    columns 1–4.
  snapshot_sha256: deae1911da372c70ee8fc97992809c7923e63b288a8702fc4396edcb2633fb04
  support: supports
  summary: The forward biosynthetic transamination uses 12603, the right-to-left form
    of master 12601. The tagged-protein assay follows 12602 in the opposite direction.
    Both records have the same four participants with unit coefficients.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: aco1-complementation
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC1196327/
  locator: PMC1196327, zmk0090572740003.jpg, Figure 3A–B, cytosolic ω partner.
  snapshot_sha256: a1e3cfd6618670416c3d47347df40a99d29284910709bcc5aceae944beac8ce5
  support: supports
  summary: The Aco1 fusion gave a cytosolic complementation signal above Cyb2 and
    below the cytosolic control. The reporter ratio cannot be read as the fraction
    of native homocitrate undergoing dehydration in the cytosol.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: aco1-autoradiograph
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC5540154/
  locator: PMC5540154, nihms823192f10.jpg, Figure 10A–B, loading and time series.
  snapshot_sha256: 9a28faa607d0865f8b0148414ebd61629884bb314e41eae7bbedf729329ccd30
  support: supports
  summary: The Aco1 autoradiographic band is apparent in both scaffold comparisons
    and nearly absent on Nfs1 depletion. The assay traces sulfur incorporation in
    isolated yeast mitochondria.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: lys1-binding-sites
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC3297426/
  locator: PMC3297426, nihms351912f2.jpg, Figure 2A–B.
  snapshot_sha256: 00a6363567a1e4b01b0ad95e9e8b2b32dba24bd9366cbaab52f4168d97a27ff1
  support: supports
  summary: The figure identifies NADH and saccharopine together and places Lys77 and
    His96 near the modeled substrate. The figure and the deposited coordinates describe
    the same complex.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: yhm2-substrate-panel
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0d98/2878499/63f3ad2bd003/zbc0271019310001.jpg
  locator: PMC2878499, zbc0271019310001.jpg, Figure 1A, oxoadipate, oxoglutarate and
    citrate bars.
  snapshot_sha256: 6659160c3e568f60b684e6004c1549b75f217c9933e4f6c7ac77e9edb634deac
  support: supports
  summary: The oxoadipate bar is near background compared with the distinct oxoglutarate
    and citrate signals. Panel B is a separate inhibition comparison.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: lys12-contact-signal
  kind: primary_source
  reference: PMID:38377076
  locator: PMC10906886, Figure 4E–G legend and Results, paragraph immediately following
    Figure 4
  snapshot_sha256: 664c3939108390004216ee4ad741468e4c02b52204b935057acf2a8619260abf
  support: supports
  summary: The endogenous C-terminal 9×Myc tag masked the Lys12 signal and suppressed
    the rise in organelle proximity on lysine withdrawal. Restoring the terminal signal
    rescued the response. The authors did not observe a growth defect from masking
    the signal.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: lys12-contact-means
  kind: primary_source
  reference: DOI:10.1371/journal.pbio.3002508
  locator: Figure 4F and S1 Data, s027.xlsx, 4F!A2:D121 and 4G!A2:C91, Figure 4F–G
    and S7 Figure.
  snapshot_sha256: a57a5d2c4e305ada94d303584270ddcb992c1ab60135808c387854cedc4dc262
  support: supports
  summary: With and without supplied lysine, the mean contact fractions were 0.544
    and 0.637 in controls and 0.549 and 0.556 with Lys12-9×Myc. The plotted control
    comparison has p = 0.0033. The masked pair shows little change. In panel G the
    means were 0.673, 0.567 and 0.651 for the control, masked and restored forms.
    The six replicate labels per group differ from the legend’s three experiments.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: lysine-protein-abundance
  kind: primary_source
  reference: PMID:41686312
  locator: PMC12904895, Table 1, YDR234W, and Results, Par24
  snapshot_sha256: 34528871c1d47cb9f5e7a96f1a85e86f2739046c3d9a742c739e1c5dc9c804a5
  support: supports
  summary: Lys4 abundance was higher on glucose. The mean estimates were 10,911 copies
    per cell on glucose and 2,565 on oleate. The whole-cell measurement does not establish
    peroxisomal residence.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: organelle-contact-definition
  kind: database
  reference: GO:0160189
  locator: '#/results/0/definition/text and #/results/0/aspect'
  snapshot_sha256: 93b9bb8ec553f6ecd91cab387f16ce3b593a25f4c264b371b0ad478adcb3f66e
  support: supports
  summary: The peroxisomal–mitochondrial contact site is defined at the peroxisomal
    and outer mitochondrial membranes. The assay uses organelle markers and does not
    resolve the membrane gap.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: tether-binding-definition
  kind: database
  reference: GO:0160190
  locator: '#/results/0/definition/text and #/results/0/aspect'
  snapshot_sha256: 7382fd57d7e491699ae621567d85d261ee67ffe5f25aad603aa9efe1096cb0b0
  support: supports
  summary: This molecular function requires binding that brings the two membranes
    together. A change in the fraction of neighboring peroxisomes does not alone establish
    that function.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: lys-redox-ratio
  kind: primary_source
  reference: PMID:28928432
  locator: Results on lysine synthesis, Figure 4B, and Methods on metabolite analysis.
    / Figure 4B, bottom complemented group, and Discussion on expression of Gpd1-GFP
    in glucose-grown cells. / Results Sec2, Figure 4B, comparison with the mdh3 gpd1
    double deletion
  snapshot_sha256: e7abf4105cdbb396e1dcc8162ea7b383a4c6f7fbb17b92f89f71fe97fa8ccdbc
  support: supports
  summary: The double mutant had about 81 times the wild-type ratio of saccharopine
    to lysine in cell extracts. This difference cannot reveal which metabolite moved
    across the peroxisome membrane. Gpd1-GFP returned the cellular saccharopine to
    lysine ratio toward the wild-type value in cells lacking both dehydrogenases.
    The ratio compares a substrate and product of Lys1. It does not quantify the local
    NAD pool. The reported saccharopine to lysine ratio rose from 0.633 to 51.4 in
    units of 10⁻³ in the double deletion. The two single deletions gave 1.07 and 1.51
    in the same units. These are cellular metabolite ratios, not a direct assay of
    peroxisomal NAD.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-tag
  kind: primary_source
  reference: PMID:28928432
  locator: Figure 4D–F and Methods, chromosomal Lys1-mCherry. Compare the lys1 control
    in panel D.
  snapshot_sha256: e7abf4105cdbb396e1dcc8162ea7b383a4c6f7fbb17b92f89f71fe97fa8ccdbc
  support: supports
  summary: The C-terminal fusion in the mdh3 gpd1 background gave diffuse fluorescence
    and restored growth without supplied lysine. Deleting LYS1 did not support comparable
    growth. Loss of the targeting signal and loss of the enzyme have different consequences.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-boundaries
  kind: primary_source
  reference: PMID:28928432
  locator: Figure 1A, nuclear, mitochondrial and peroxisomal boundaries, and Figure
    1B, red and black arrows. / Figure 1A, mitochondrial segment, and caption. Compare
    the purified yeast enzymes and coupled assay reported in PMID 23106124.
  snapshot_sha256: e7abf4105cdbb396e1dcc8162ea7b383a4c6f7fbb17b92f89f71fe97fa8ccdbc
  support: supports
  summary: The diagram places homocitrate, oxoadipate and saccharopine on paths across
    organelle boundaries. It identifies no transporter for these arrows. Panel B proposes
    exchange of small metabolites to move reducing equivalents. The schematic labels
    both homocitrate dehydration and the subsequent hydration with Lys4. The authors
    compiled this panel from localization annotations. Their redox experiments did
    not test either catalyst assignment.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-aconitases
  kind: primary_source
  reference: PMID:23106124
  locator: Results, XML sec5 and Table 1 (tbl1), ScAco1p and ScAco2p rows, including
    the n.d. footnote / Results, XML sec8, Figure 4 comparison, paragraphs 2–3 / Results,
    XML sec5, paragraph 3 and Table 1 (tbl1), Lys4p row
  snapshot_sha256: e94acef71d3565c9573458d08d460e98af470a29bd69e63f57d7a716d0f77649
  support: supports
  summary: The direct assay gave 0.9 U/mg for Aco1 and 4.76 U/mg for Aco2 with homoaconitate,
    versus 23.7 and 0.005 with aconitate. Neither enzyme gave a detectable rate with
    homocitrate alone. Absorbance at 240 nm cannot distinguish the alternative hydration
    products. With glutamate supplied and lysine omitted, either single deletion slowed
    yeast growth. The defect was stronger for aco2. The double deletion required lysine.
    Reintroducing ACO2 relieved lysine dependence more effectively than reintroducing
    ACO1 under the comparison conditions. Lys4 gave 0.29 U/mg with homoaconitate and
    0.5 with homoisocitrate. The isolated assay detected no conversion starting from
    homocitrate. These data support reversible hydration of homoaconitate, with product
    identity further constrained by the coupled experiment.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-strains
  kind: primary_source
  reference: DOI:10.1038/s41598-017-11942-2
  locator: Supplementary Table 1, p. 2, BY4741 rows for gpd1, mdh3 and the last five
    strains.
  snapshot_sha256: 39b9594bafeff56faf5c11744da7c28a058d87890142535026dff6b23ae606a2
  support: supports
  summary: The single and double deletions of the two dehydrogenase genes are in BY4741.
    The strains with additional loss of PEX3, PEX5 or PEX7 and the strain with chromosomal
    LYS1-mCherry also derive from BY4741.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-growth
  kind: primary_source
  reference: PMID:28928432
  locator: Results on lysine synthesis, Figure 3A and C. The doubling times in panel
    C come from three replicates per group.
  snapshot_sha256: e7abf4105cdbb396e1dcc8162ea7b383a4c6f7fbb17b92f89f71fe97fa8ccdbc
  support: supports
  summary: On glucose without added lysine the mdh3 and gpd1 single mutants grew about
    as fast as wild type. The double mutant took more than twice as long to double.
    Added lysine restored growth.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-acetate
  kind: primary_source
  reference: PMID:40012703
  locator: Figure 2a–d and caption, p. 13, and Methods, pp. 23–26, on yeast cultures
    and MS analysis.
  snapshot_sha256: 66713a79a455653711d7725f222224599cd4d359e6aa5f744ce485ed15c17b47
  support: supports
  summary: The authors compared acetate-grown BY4741 cells with and without PEX3.
    The RNA and protein data come from the same samples, with three biological replicates.
    The 0.05 threshold in Table S1 is nominal.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-lysine-responses
  kind: primary_source
  reference: DOI:10.15698/mic2025.02.842
  locator: Table S1c, A2992:N2992, and Table S1d, row 2991. Compare S1a, B2959:E2959
    and M2959:V2959, with S1b, B861:I861. / Table S1c, A3964:N3964, and Table S1d,
    row 3963. Compare S1a, B3919:E3919 and M3919:V3919, with S1b, B4927:I4927. / Table
    S1c, A4458:N4458 and S1b, B3283:I3283, YGL154C. Compare Table S1c, YIR034C and
    YNR050C.
  snapshot_sha256: c30cde9ad3e2307a0686a3614d26f9ad7d35b8bdfcadcd33d9a93282c5f7908d
  support: supports
  summary: For YIR034C the pex3 to wild-type Lys1 protein ratio was 0.974 (P = 0.676).
    The LYS1 RNA ratio was 1.080 (P = 0.119). All three log₂ values for the protein
    group P38998 match between the normalized and imputed columns to six decimal places.
    For YNR050C the pex3 to wild-type Lys9 protein ratio was 1.000 (P = 0.999). The
    LYS9 RNA ratio was 1.009 (P = 0.894). All three log₂ values for the protein group
    P38999 match between the normalized and imputed columns to six decimal places.
    The row for LYS5 contains a transcript comparison but lacks a protein ratio. The
    statement about stable pathway protein abundance applies only to quantified proteins.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-complementation
  kind: primary_source
  reference: PMID:28928432
  locator: Figure 3B and E, growth without lysine, and Methods on the Gpd1 constructs.
    / Results on lysine synthesis and Figure 3D–E. Compare the backgrounds specified
    in the legend.
  snapshot_sha256: e7abf4105cdbb396e1dcc8162ea7b383a4c6f7fbb17b92f89f71fe97fa8ccdbc
  support: supports
  summary: In the double mutant the Gpd1 reporter restored growth on glucose. The
    version lacking the first 21 residues, including the targeting signal, failed
    to restore it. A version with an added C-terminal targeting signal supported growth.
    Gpd1-GFP and the activity-impaired K245A fusion gave punctate signals in gpd1
    cells. Only the wild-type fusion restored growth without lysine in the double
    mutant. The images and growth test used different backgrounds.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-import
  kind: primary_source
  reference: PMID:28928432
  locator: Figure 4C, last three rows, and Results comparing import mutants.
  snapshot_sha256: e7abf4105cdbb396e1dcc8162ea7b383a4c6f7fbb17b92f89f71fe97fa8ccdbc
  support: supports
  summary: A further deletion of PEX5 or PEX3 restored growth without supplied lysine
    to the mdh3 gpd1 strain. A further deletion of PEX7 did not. This experiment measures
    growth and cannot establish physical binding.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-signal
  kind: primary_source
  reference: PMID:28209961
  locator: Results for Figure 2A–B, Gpd1-GFP complementation and immunoblot. / Results
    on Figure 1D–F and Methods on plasmid constructs.
  snapshot_sha256: 6f65a2f25b0490cafa28544d211e96b31723f01e2a44e86b59784da5cf7f1dbb
  support: supports
  summary: The wild-type fusion supported growth during osmotic stress but the K245A
    fusion failed despite detectable expression. The assay measures a different phenotype
    from the lysine requirement and gives no catalytic rate. A reporter lacking the
    first 21 residues could enter peroxisomes in cells with endogenous Gpd1. The authors
    infer co-import with a partner. This possibility limits what the truncation alone
    can establish about targeting.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-partner
  kind: primary_source
  reference: DOI:10.1038/srep42579
  locator: Figure S1D on p. 6 and the legend on p. 2. Panel E is a summary diagram.
  snapshot_sha256: 2f000763b4f081335458c842ae3c82a4c1c2dfc1c78d683952db9cfe735cb881
  support: supports
  summary: In gpd1 cells the Gpd1 reporter missing its N-terminal signal showed puncta
    with plasmid-borne wild-type Gpd1. Without a partner or with the R270E partner
    the signal was diffuse.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-inference
  kind: primary_source
  reference: PMID:28928432
  locator: Figure 1A–B and Discussion comparing glucose and oleate. / Discussion,
    interpretation of Figure 4B–F. Compare the proposed cycles in Figure 1B.
  snapshot_sha256: e7abf4105cdbb396e1dcc8162ea7b383a4c6f7fbb17b92f89f71fe97fa8ccdbc
  support: supports
  summary: The authors propose two alternative reactions for oxidizing peroxisomal
    NADH. Mdh3 reduces oxaloacetate and Gpd1 reduces dihydroxyacetone phosphate. The
    cytosolic enzyme in the glycerol phosphate cycle could be Gpd1 or Gpd2. The authors
    infer that peroxisomal NAD availability limits Lys1 in the double mutant. The
    metabolite ratios and localization experiments do not trace individual NAD molecules
    between enzymes.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-pex7
  kind: primary_source
  reference: PMID:28209961
  locator: Results, opening paragraph on Gpd1 import and Figure S1A.
  snapshot_sha256: 6f65a2f25b0490cafa28544d211e96b31723f01e2a44e86b59784da5cf7f1dbb
  support: supports
  summary: The authors report partial overlap between Gpd1-GFP and the peroxisome
    marker in control cells. This overlap was lost in pex7 and pex21 cells. In pex5
    cells Gpd1 still formed puncta but the type 1 marker failed to target.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-pex7-control
  kind: primary_source
  reference: DOI:10.1038/srep42579
  locator: Figure S1A, p. 6, WT, pex7, pex21 and pex5 rows, legend on p. 2.
  snapshot_sha256: 2f000763b4f081335458c842ae3c82a4c1c2dfc1c78d683952db9cfe735cb881
  support: supports
  summary: In the pex7 and pex21 rows the green fusion had a diffuse distribution
    while HcRed-PTS1 remained punctate. In the pex5 row the red marker was diffuse.
    The images distinguish failure to target the reporter from failure to target the
    marker.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-lys12
  kind: primary_source
  reference: DOI:10.15698/mic2025.02.842
  locator: Table S1c, A3068:N3068, and Table S1d, row 3067. Compare S1a, B3034:E3034
    and M3034:V3034, with S1b, B1290:I1290.
  snapshot_sha256: c30cde9ad3e2307a0686a3614d26f9ad7d35b8bdfcadcd33d9a93282c5f7908d
  support: supports
  summary: For YIL094C the pex3 to wild-type Lys12 protein ratio was 1.021 (P = 0.697).
    The LYS12 RNA ratio was 1.132 (P = 0.192). All three log₂ values for the protein
    group P40495 match between the normalized and imputed columns to six decimal places.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-contact
  kind: primary_source
  reference: PMID:41612055
  locator: Košir et al., pp. 4–7, Figure 2c and e, and p. 9, Discussion
  snapshot_sha256: c2407e25a3d41a610aab914663833ef903a0201cf757299911f40777a4fd9ee1
  support: supports
  summary: The authors report unchanged abundance of lysine biosynthetic proteins
    and transcripts in the pex3 comparison and did not detect Pls1 in the proteomics
    dataset. The pathway schematic and the discussion of available NAD do not measure
    saccharopine movement or a compartment-specific rate.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-lys1-terminal
  kind: database
  reference: UniProtKB:P38998
  locator: '#/sequence/value, last nine residues / #/sequence/value, final ten residues'
  snapshot_sha256: 6d986b1b222116fbceb8cee0064c33972f99283d9a782433442a44537e272c3b
  support: supports
  summary: The last nine residues of S288C Lys1 are ARVKRSSRL. They match the yeast
    segment in the binding experiment. Lys1 and Lys12 both end in SRL, which alone
    cannot establish that the two proteins are imported alike. The canonical Lys1
    sequence ends in CARVKRSSRL. The first residue of this native decapeptide is cysteine,
    whereas the first residue of the fluorescent binding probe is tyrosine.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-lys12-terminal
  kind: database
  reference: UniProtKB:P40495
  locator: '#/sequence/value, C terminus'
  snapshot_sha256: c8a1977c365723c0848cd4a650bbf7b9939c600312bdb293db57608e93a51348
  support: supports
  summary: The S288C Lys12 sequence ends in VVDDVLSRL. Its terminal nine residues
    differ from the Lys1 peptide used in the Pex5-binding experiment.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-pex3-lys1
  kind: primary_source
  reference: PMID:28928432
  locator: Figure 4A, second and third rows, and Methods for the N-terminal fusions.
  snapshot_sha256: e7abf4105cdbb396e1dcc8162ea7b383a4c6f7fbb17b92f89f71fe97fa8ccdbc
  support: supports
  summary: The GFP-Lys1 signal in glucose-grown wild-type cells formed puncta that
    overlapped the matrix marker. In cells lacking Pex3 the green signal was diffuse.
    The pex3 row shows the fusion and bright field alone.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-variant
  kind: primary_source
  reference: PMID:36122347
  locator: Methods, Yeast library preparation and automated fluorescence microscopy.
    Figure 4A legend. / Results on PTS1 import, Figure 4A, category 3, and text describing
    Supplementary Figure 4C.
  snapshot_sha256: bd1fa2735e570da2205d22c420199da9eab3f4e6c202ccf54122de229e0a8790
  support: supports
  summary: The screen compared GFP reporters with a Pex3-mCherry marker in cells expressing
    wild-type Pex5 or receptor variants. The PTS1 cargo library placed GFP at the
    N terminus. Images represent a single focal plane. The authors detected no clear
    reduction of peroxisomal targeting for Lys1, Mdh3 or Cat2 with Pex5 S507D/S523D.
    Other reporters lost targeting in the same comparison. The cells retained the
    variant receptor.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-affinity
  kind: primary_source
  reference: PMID:36122347
  locator: Figure 5C, Results reporting dissociation constants and Methods on fluorescence
    anisotropy. / Fluorescence anisotropy methods and Figure 5A–D legend. / Figure
    5C, blue and red curves for ARVKRSSRL. Compare the rounded micromolar value in
    the Results.
  snapshot_sha256: bd1fa2735e570da2205d22c420199da9eab3f4e6c202ccf54122de229e0a8790
  support: supports
  summary: For the fluorescent Lys1 terminal peptide the fitted dissociation constant
    was 88.81 ± 7.38 nM with wild-type Pex5 and 3.69 µM with the S507D/S523D receptor.
    Reporter targeting persisted despite the weaker peptide interaction. The Lys1
    probe comprised the last nine residues plus an added N-terminal tyrosine and fluorophore.
    The authors fitted a one-site model and reported three independent experiments
    for this peptide. They did not measure the affinity of full-length Lys1 here.
    The plotted fit for the S507D/S523D receptor is 3,686 ± 1,585 nM. The difference
    from 88.81 ± 7.38 nM in the wild-type comparison is specific to the labeled peptide.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-variant-images
  kind: primary_source
  reference: DOI:10.1515/hsz-2022-0168
  locator: Supplementary Figure 4C, p. 7, Mdh3 and Lys1 columns and adjacent Pex3
    channels, and legend on p. 8. / Supplementary Table 5, p. 15, rows SC368, SWAT-GFP
    library and yMS4585.
  snapshot_sha256: fa7978a845a481c8411fcb5be17fe7403583412fb44aec0d3c3b5a0a8885b4f5
  support: supports
  summary: Both GFP reporters showed puncta overlapping Pex3 in the wild-type, double
    alanine and double aspartate receptor backgrounds. The representative fields do
    not measure how much of each protein entered the matrix. The variant screen used
    a Pex3-mCherry query and a library of N-terminal GFP fusions. The table separately
    identifies a query carrying GFP-Mdh3 for the deletion comparison.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-competition
  kind: primary_source
  reference: PMID:32817524
  locator: Figure 2A–C and Results on competition in glucose. Compare the Results
    introducing Figure 4. / Results on subcellular fractionation and Figure 2D–F,
    especially the Lys1 comparison in E and F.
  snapshot_sha256: 127d525711e0b010ed8f5616d055789dedfb4d39a183027c8b8aede9d9a63c6d
  support: supports
  summary: The screen compared N-terminal GFP fusions at two amounts of the mCherry-SKL
    competitor. Lys1, Mdh3 and Cat2 retained peroxisomal targeting under high competition.
    The authors also report priority on oleate. GFP-Lys1 remained in the organelle
    pellet under high competition. The authors compared supernatant to pellet ratios
    from three independent experiments. The pellet retained several organelles, so
    this comparison alone cannot identify peroxisomes.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-signal-fusion
  kind: primary_source
  reference: PMID:32817524
  locator: Figure 4A–B, Results on the ten-residue fusions and Methods on genomic
    integration of GFP-PTS1.
  snapshot_sha256: 127d525711e0b010ed8f5616d055789dedfb4d39a183027c8b8aede9d9a63c6d
  support: supports
  summary: GFP bearing the ten C-terminal residues of Lys1 retained targeting when
    mCherry-SKL was abundant. The Mdh3 terminus did not confer that advantage, even
    though GFP-Mdh3 retained targeting in the screen.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-competition-probe
  kind: primary_source
  reference: PMID:32817524
  locator: Figure 4C legend and Methods, Protein Purification and Fluorescence Anisotropy.
    / Fluorescence Anisotropy, explicit peptide composition. Compare the description
    of Figure 4C in the Results.
  snapshot_sha256: 127d525711e0b010ed8f5616d055789dedfb4d39a183027c8b8aede9d9a63c6d
  support: supports
  summary: The fitted dissociation constant for the Lys1 peptide with full-length
    yeast Pex5 was 29.3 ± 3.65 nM. The mCherry-SKL peptide gave 9,844 ± 1,177 nM.
    These values apply only to the labeled peptides. The Results refer to ten C-terminal
    residues. The Methods specify FITC-YARVKRSSRL for Lys1, including an added tyrosine
    and nine native residues. The native ten-residue sequence was used in the separate
    GFP reporter experiment.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-pls1
  kind: primary_source
  reference: PMID:35563734
  locator: Methods on the mCherry library and Figure 3A–B, Pex3-GFP and Pex11-GFP
    comparisons. / Results 3.5 and Figure 5A–D. Compare the LYS1 deletion in A–B with
    C-terminal tagging in C–D. / Results 3.5, Figure 5E–F and text describing the
    two separate measurements in Supplementary Figure S2.
  snapshot_sha256: 674ebd36b17851911b04f3dc15ce388e2763cb1fd56bc4f8bcdd65c227b59066
  support: supports
  summary: N-terminal mCherry-Pls1 overlapped Pex3-GFP in the control and pex7 strains.
    This pattern was lost in pex5 cells. In a separate comparison the red signal filled
    the interior of peroxisomes outlined by Pex11-GFP. During lysine deprivation,
    loss of Lys1 or masking its C terminus with GFP prevented peroxisomal targeting
    of mCherry-Pls1. With lysine present, Pls1 remained cytosolic in the control and
    in both comparisons. Overexpressed N-terminal GFP-Lys1 promoted Pls1 puncta in
    the presence of lysine. Without added lysine it increased peroxisomal mCherry-Pls1
    signal without a corresponding increase in total reporter abundance.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-coimport
  kind: primary_source
  reference: PMID:35563734
  locator: Results 3.5, hypothesis before Figure 5 and interpretation of panels A–F.
    / PMC9104712, Results 3.6, Figure 6A–C and captions
  snapshot_sha256: 674ebd36b17851911b04f3dc15ce388e2763cb1fd56bc4f8bcdd65c227b59066
  support: supports
  summary: The authors considered transport of Pls1 together with Lys1 because Pls1
    lacks a recognized type 1 signal. The experiments measured dependence on Lys1
    localization. They did not follow the two proteins through the membrane as a complex.
    Removing YNL097C-B lowered mean GFP-Lys1 fluorescence under lysine deprivation.
    The authors compared means from three experimental repeats and confirmed the decrease
    by anti-GFP immunoblotting with histone H3 as loading control. These readouts
    concern abundance.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-lys1-localization
  kind: primary_source
  reference: PMID:28928432
  locator: Results Sec2, Role of peroxisomal redox shuttles in lysine biosynthesis,
    Figure 4A
  snapshot_sha256: e7abf4105cdbb396e1dcc8162ea7b383a4c6f7fbb17b92f89f71fe97fa8ccdbc
  support: supports
  summary: The N-terminal GFP-Lys1 fusion colocalized with HcRed-PTS1 in glucose-grown
    cells. The corresponding GFP-Lys12 construct did not. The authors attribute its
    cytosolic signal to interference with the N-terminal mitochondrial targeting sequence.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-gpd-reaction
  kind: database
  reference: RHEA:11094
  locator: Rhea release 142, rh:11092 rh:directionalReaction rh:11094, rh:11094 rh:substrates
    rh:11092_R and rh:products rh:11092_L.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved reductive direction is dihydroxyacetone phosphate + NADH +
    H(+) => sn-glycerol 3-phosphate + NAD(+). Charge and element counts balance. Rhea
    identifies the chemistry independently of its role in yeast.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-gpd-annotation
  kind: database
  reference: UniProtKB:Q00055
  locator: '#/comments/1/reaction, including reactionCrossReferences and evidences'
  snapshot_sha256: a87da4ce0188584719d216b3899bb491d398bd2c3ff11ff0462f72954c447834
  support: supports
  summary: The Gpd1 entry links EC 1.1.1.8 to the undirected Rhea reaction 11092.
    It writes oxidation of sn-glycerol 3-phosphate by NAD on the left-to-right reading.
    The proposed shuttle uses the reverse direction. The entry cites PMID 8196651
    for this assignment.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-mdh-reaction
  kind: database
  reference: RHEA:21434
  locator: Rhea release 142, rh:21432 rh:directionalReaction rh:21434, rh:21434 rh:substrates
    rh:21432_R and rh:products rh:21432_L.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved reductive direction is oxaloacetate + NADH + H(+) => (S)-malate
    + NAD(+). Charge and element counts balance. Rhea identifies the chemistry independently
    of its role in yeast.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-mdh-annotation
  kind: database
  reference: UniProtKB:P32419
  locator: '#/comments/0/reaction, including reactionCrossReferences and evidences'
  snapshot_sha256: 188495637343b0c0c7665e9a52f483057ab70f9d45d526560ab1382f9c1c92bd
  support: supports
  summary: The Mdh3 entry links EC 1.1.1.37 to the undirected Rhea reaction 21432.
    It writes oxidation of (S)-malate by NAD on the left-to-right reading. The proposed
    shuttle uses the reverse direction. The reaction annotation uses the PROSITE rule
    PRU10004. The separate SGD activity annotation cites an experiment.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-gpd1
  kind: database
  reference: UniProtKB:Q00055
  locator: '#/primaryAccession, #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/30
    and #/sequence/length / #/comments/2, #/uniProtKBCrossReferences/47 and /50, and
    #/comments/6 / #/features/2 and #/sequence/value'
  snapshot_sha256: a87da4ce0188584719d216b3899bb491d398bd2c3ff11ff0462f72954c447834
  support: supports
  summary: The reviewed S288C entry for Gpd1 links YDL022W to SGD:S000002180. Its
    reference protein contains 391 residues. The Gpd1 entry reports cytoplasmic and
    peroxisomal pools. SGD cites a direct assay for both cytosol and peroxisome. The
    curator cautions against confusion with the FAD-dependent Gut2 enzyme. Residue
    245 in the 391-residue S288C sequence is lysine. The entry infers its catalytic
    role by similarity. The yeast growth and localization comparisons tested the K245A
    variant separately.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-fractionation
  kind: primary_source
  reference: PMID:28928432
  locator: Figure 2B and caption, Results on the Gpd1 reporter in oleate-grown cells.
    / Figure 2C, fractionation Results and Methods, oleate-grown cells.
  snapshot_sha256: e7abf4105cdbb396e1dcc8162ea7b383a4c6f7fbb17b92f89f71fe97fa8ccdbc
  support: supports
  summary: Some Gpd1-GFP puncta overlapped HcRed-PTS1 against a diffuse background.
    The pex3 comparison showed diffuse signal. The display enhanced the ordinary fusion
    relative to the version with an added targeting signal. Most Gpd1-GFP was in the
    supernatant. The version with an added C-terminal PTS1 sedimented mainly with
    the organelle pellet. Both reporters shifted to the supernatant in cells lacking
    Pex3. Sedimentation alone cannot identify the soluble pool.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-blot
  kind: primary_source
  reference: DOI:10.1038/s41598-017-11942-2
  locator: Supplementary Figure 1, p. 3, full blots for Figure 2C. Compare pellet
    and supernatant within each lane group.
  snapshot_sha256: 39b9594bafeff56faf5c11744da7c28a058d87890142535026dff6b23ae606a2
  support: supports
  summary: The anti-GFP blot shows a stronger pellet band for the added-PTS1 reporter
    than for Gpd1-GFP in the gpd1 background. Neither reporter shows comparable pellet
    enrichment in the gpd1 pex3 comparison. The Fox3 and Pgk1 blots show different
    fractionation patterns.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-gpd-response
  kind: primary_source
  reference: DOI:10.15698/mic2025.02.842
  locator: Table S1c, A3249:N3249, and Table S1d, row 3248. Compare S1a, B3212:E3212
    and M3212:V3212, with S1b, B111:I111.
  snapshot_sha256: c30cde9ad3e2307a0686a3614d26f9ad7d35b8bdfcadcd33d9a93282c5f7908d
  support: supports
  summary: For YDL022W the pex3 to wild-type Gpd1 protein ratio was 1.014 (P = 0.756).
    The GPD1 RNA ratio was 0.732 (P = 0.00299). All three log₂ values for the protein
    group Q00055 match between the normalized and imputed columns to six decimal places.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-protein-context
  kind: primary_source
  reference: PMID:41686312
  locator: PMC12904895, Methods, Sec3, Sec4 and Sec8, and Results, Par13 / Table 1,
    YDL022W row for Gpd1, oleate and glucose columns for mean and standard deviation.
    / Table 1, YDL078C row for Mdh3, oleate and glucose columns for mean and standard
    deviation.
  snapshot_sha256: 34528871c1d47cb9f5e7a96f1a85e86f2739046c3d9a742c739e1c5dc9c804a5
  support: supports
  summary: BY4741 whole-cell lysates from four independent cultures per carbon source
    were analyzed by LC–MS. The proteomic ruler estimates protein copies per cell.
    Neither the organelle fraction nor the fraction of active protein was measured.
    The authors estimated 52,856 ± 7,947 copies of Gpd1 per cell on oleate and 67,723
    ± 9,355 on glucose. These whole-cell estimates do not resolve the peroxisomal
    fraction. The authors estimated 70,443 ± 6,810 copies of Mdh3 per cell on oleate
    and 32,205 ± 6,860 on glucose. These whole-cell estimates do not resolve the peroxisomal
    fraction.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-control
  kind: primary_source
  reference: PMID:36122347
  locator: Results following Figure 4 and text describing Supplementary Figure 4E.
  snapshot_sha256: bd1fa2735e570da2205d22c420199da9eab3f4e6c202ccf54122de229e0a8790
  support: supports
  summary: Gpd1, a cargo of the type 2 import pathway, showed no change in localization
    in the Pex5 variant comparison. This control does not establish the identity of
    its own receptor.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-control-image
  kind: primary_source
  reference: DOI:10.1515/hsz-2022-0168
  locator: Supplementary Figure 4E, Gpd1 and Pex3 columns on p. 7, and legend on p.
    8.
  snapshot_sha256: fa7978a845a481c8411fcb5be17fe7403583412fb44aec0d3c3b5a0a8885b4f5
  support: supports
  summary: The authors included Gpd1 in the Pex5-independent group. Diffuse fluorescence
    accompanied the punctate signal. The panel compares receptor alleles and contains
    no PEX7 deletion.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-background
  kind: primary_source
  reference: DOI:10.1038/srep42579
  locator: Table 1 on p. 3, BY4741 and BY4742 rows. Compare Figure S1A and its legend.
  snapshot_sha256: 2f000763b4f081335458c842ae3c82a4c1c2dfc1c78d683952db9cfe735cb881
  support: supports
  summary: Table 1 lists BY4741 derivatives lacking GPD1 in combination with PEX5,
    PEX7 or PEX21. The figure uses short genotype labels. Several other strains in
    this table carry a PNC1 reporter. No strain number is assigned to each panel.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-activity
  kind: primary_source
  reference: PMID:8196651
  locator: 'MED #/resultList/result/0/abstractText, assignment of GPD1 and glycerol
    response to osmotic stress.'
  snapshot_sha256: 1b8652bb21a97a707036d7db83b8334cbf239e7bea9e7806534b68770bc5d45f
  support: supports
  summary: The authors identified GPD1 as encoding a cytosolic NADH-dependent glycerol
    phosphate dehydrogenase. Loss of GPD1 strongly decreased glycerol production.
    This work does not address a second protein pool in peroxisomes.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-pex3
  kind: database
  reference: UniProtKB:P28795
  locator: '#/primaryAccession, #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/21
    and #/sequence/length / #/comments/0/texts/0 and #/comments/3/subcellularLocations/0'
  snapshot_sha256: f19764d0045debf2608c16020e666d5b15b59855246d369d9f9eeafedb7ff1ae
  support: supports
  summary: The reviewed S288C entry for Pex3 links YDR329C to SGD:S000002737. Its
    reference protein contains 441 residues. The reviewed entry places Pex3 at the
    peroxisomal membrane and links it to peroxisome formation and membrane protein
    insertion. Loss of this protein can affect matrix enzymes indirectly.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-loss
  kind: primary_source
  reference: DOI:10.15698/mic2025.02.842
  locator: Supplemental PDF, Figure S1a–b, p. 2, and Table S3, p. 8.
  snapshot_sha256: c30cde9ad3e2307a0686a3614d26f9ad7d35b8bdfcadcd33d9a93282c5f7908d
  support: supports
  summary: The BY4741 control and pex3 strain both grew on acetate. In the deletion
    strain the authors found no Pex3 band by immunoblot. Plasmid complementation restored
    the band and growth on oleate.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-lysine
  kind: primary_source
  reference: PMID:41612055
  locator: Košir et al., pp. 3–4 and 6–7, Data analysis, Results and Figures 1e and
    2a
  snapshot_sha256: c2407e25a3d41a610aab914663833ef903a0201cf757299911f40777a4fd9ee1
  support: supports
  summary: The acetate-grown pex3 to wild-type lysine ratio was 1.21 with p = 0.067
    across three biological replicates. This exceeds the study’s p-value cutoff of
    0.05. The study did not detect lysine pathway intermediates. The whole-cell result
    cannot establish peroxisomal transport.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-pex5
  kind: database
  reference: UniProtKB:P35056
  locator: '#/primaryAccession, #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/25
    and #/sequence/length / #/comments/0/texts/0 and #/sequence/value'
  snapshot_sha256: 7aa6d30f5f32e55b27ed8dd8ecc136e9cc9959386abaf3947ea55b12a839ed70
  support: supports
  summary: The reviewed S288C entry for Pex5 links YDR244W to SGD:S000002652. Its
    reference protein contains 612 residues. Pex5 is a receptor for proteins with
    a C-terminal type 1 targeting signal. The S288C sequence has serine at positions
    507 and 523. This annotation does not identify which possible cargoes bind directly.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-mdh3
  kind: database
  reference: UniProtKB:P32419
  locator: '#/primaryAccession, #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/22
    and #/sequence/length / #/comments/2, #/uniProtKBCrossReferences/36–37 and #/sequence/value
    / #/sequence/value, final ten residues. Compare PMID 36122347, Figure 4A. / #/uniProtKBCrossReferences/38
    and #/comments/3'
  snapshot_sha256: 188495637343b0c0c7665e9a52f483057ab70f9d45d526560ab1382f9c1c92bd
  support: supports
  summary: The reviewed S288C entry for Mdh3 links YDL078C to SGD:S000002236. Its
    reference protein contains 343 residues. The 343-residue S288C Mdh3 ends in SKL.
    SGD records direct assay evidence for a peroxisomal location and specifically
    for the matrix. This annotation distinguishes Mdh3 from the mitochondrial and
    cytosolic isozymes. S288C Mdh3 ends in KSFILDSSKL. The last nine residues match
    the Mdh3 row in the Pex5 receptor comparison. SGD attributes NAD-dependent L-malate
    dehydrogenase activity to Mdh3 on the basis of PMID 1447211. The annotation identifies
    an activity, without specifying a flux direction during lysine synthesis.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-mdh3-loss
  kind: primary_source
  reference: PMID:36122347
  locator: Results following Figure 4A and Methods, Yeast library preparation, separate
    GFP-Mdh3 comparison in Supplementary Figure 4D.
  snapshot_sha256: bd1fa2735e570da2205d22c420199da9eab3f4e6c202ccf54122de229e0a8790
  support: supports
  summary: GFP-Mdh3 was cytosolic when PEX5 or PEX8 was deleted. This comparison used
    separate control and deletion strains. The receptor variant that retained targeting
    differs from loss of Pex5.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-mdh3-response
  kind: primary_source
  reference: DOI:10.15698/mic2025.02.842
  locator: Table S1c, A3230:N3230, and Table S1d, row 3229. Compare S1a, B3194:E3194
    and M3194:V3194, with S1b, B891:I891.
  snapshot_sha256: c30cde9ad3e2307a0686a3614d26f9ad7d35b8bdfcadcd33d9a93282c5f7908d
  support: supports
  summary: For YDL078C the pex3 to wild-type Mdh3 protein ratio was 0.979 (P = 0.752).
    The MDH3 RNA ratio was 1.088 (P = 0.126). All three log₂ values for the protein
    group P32419 match between the normalized and imputed columns to six decimal places.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-purified
  kind: primary_source
  reference: PMID:1447211
  locator: 'MED #/resultList/result/0/abstractText, purification, gene identification
    and immunochemical analysis. / MED #/resultList/result/0/abstractText, acetate
    growth and triple disruption.'
  snapshot_sha256: 0bce1547ce7faaf112a4b19a843f793c929652cc759cd9e7e58df24192044a3a
  support: supports
  summary: Mdh3 was purified from a haploid yeast strain lacking functional MDH1 and
    MDH2. The cloned sequence encodes 343 residues and ends in SKL. Immunochemical
    evidence supported organelle localization. This description does not identify
    the assay strain as S288C. In acetate-grown yeast Mdh3 contributed about one tenth
    of cellular malate dehydrogenase activity. Disrupting all three MDH genes removed
    detectable activity. This is a whole-cell comparison and does not measure reduction
    of oxaloacetate during lysine synthesis.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-deletion-image
  kind: primary_source
  reference: DOI:10.1515/hsz-2022-0168
  locator: Supplementary Figure 4D, p. 7, and Supplementary Table 5, p. 15, rows for
    yMS4585, pex5, pex8 and yMS116.
  snapshot_sha256: fa7978a845a481c8411fcb5be17fe7403583412fb44aec0d3c3b5a0a8885b4f5
  support: supports
  summary: GFP-Mdh3 overlapped Pex3 in control cells. Diffuse green signal replaced
    the puncta after loss of Pex5 or Pex8, while the red marker remained punctate.
    The deletion comparisons used a GFP-Mdh3 query strain and the mini peroxisome
    deletion library.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-carbon
  kind: primary_source
  reference: PMID:28928432
  locator: Figures 2D–E and 3A–C and Discussion on the effect of carbon source.
  snapshot_sha256: e7abf4105cdbb396e1dcc8162ea7b383a4c6f7fbb17b92f89f71fe97fa8ccdbc
  support: supports
  summary: Gpd1-GFP restored lysine-independent growth on glucose. On oleate the loss
    of Mdh3 alone impaired growth. The authors assigned a larger role to Mdh3 under
    the latter condition.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-model
  kind: database
  reference: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  locator: './YeastPathways_LYSINE-AMINOAD-PWY-2.json#/facts/44; endpoint types: /individuals/111/type;
    /individuals/46/type'
  snapshot_sha256: 7a6999245e9265f2167d6e47c7565adb17433ad26611f1a877dc79564279523b
  support: supports
  summary: The model asserts gomodel:1.5.1.7-RXN RO:0002333 gomodel:YIR034C-MONOMER_1.5.1.7-RXN_controller.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-lys1-reaction
  kind: database
  reference: RHEA:12441
  locator: Rhea 142 RDF, rh:12441 rh:substrates rh:12440_L and rh:products rh:12440_R.
    Master rh:12440 rh:directionalReaction rh:12441.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved reaction uses master 12440 from side L to side R. Its equation
    is L-saccharopine + NAD(+) + H2O => L-lysine + 2-oxoglutarate + NADH + H(+).
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-receptors
  kind: primary_source
  reference: DOI:10.15698/mic2025.02.842
  locator: Table S1c, A8:N8, and Table S1d, row 7. Compare S1a, B7:E7 and M7:V7, with
    S1b, B217:I217. / Table S1a, B166:E166 and M166:V166, S1b, B1926:I1926, and S1c,
    A169:N169.
  snapshot_sha256: c30cde9ad3e2307a0686a3614d26f9ad7d35b8bdfcadcd33d9a93282c5f7908d
  support: supports
  summary: For YDR244W the pex3 to wild-type Pex5 protein ratio was 2.735 (P = 3.75e-05).
    The PEX5 RNA ratio was 1.184 (P = 0.0143). All three log₂ values for the protein
    group P35056 match between the normalized and imputed columns to six decimal places.
    The estimated Pex7 ratio is 1.52 with nominal P = 0.017, but one of three pre-imputation
    protein values is missing. The PEX7 transcript comparison has P = 0.302. This
    comparison does not measure Pex7 activity.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-receptor-copies
  kind: primary_source
  reference: PMID:41686312
  locator: Table 1, YDR244W row for Pex5, oleate and glucose columns for mean and
    standard deviation. / Table 1, YDR142C row for Pex7, oleate and glucose columns
    for mean and standard deviation.
  snapshot_sha256: 34528871c1d47cb9f5e7a96f1a85e86f2739046c3d9a742c739e1c5dc9c804a5
  support: supports
  summary: The authors estimated 274 ± 54 copies of Pex5 per cell on oleate and 49
    ± 18 on glucose. These whole-cell estimates do not resolve the peroxisomal fraction.
    The authors estimated 407 ± 156 copies of Pex7 per cell on oleate and 395 ± 76
    on glucose. These whole-cell estimates do not resolve the peroxisomal fraction.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-pex7-identity
  kind: database
  reference: UniProtKB:P39108
  locator: '#/primaryAccession, #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/26
    and #/sequence/length / #/comments/0/texts/0 and #/comments/3/subcellularLocations'
  snapshot_sha256: c4c209010e0800703ab4b88b545172c93307b899d41f20b3c4ecb5f1b6757b3c
  support: supports
  summary: The reviewed S288C entry for Pex7 links YDR142C to SGD:S000002549. Its
    reference protein contains 375 residues. Pex7 recognizes an N-terminal type 2
    targeting signal. The entry places the receptor in the cytosol and peroxisome
    matrix. It describes a route distinct from Pex5 recognition of a C-terminal signal.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-collection
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/stream?query=taxonomy_id%3A559292+AND+reviewed%3Atrue&format=json&fields=accession%2Cprotein_name%2Cxref_sgd%2Ccc_cofactor%2Corganism_id%2Ccc_caution
  locator: 'Reviewed S288C collection, UniProtKB 2026_03, #/results/901, 2362, 1555,
    802 and 1143. Compare the individual entries in 2026_04.'
  snapshot_sha256: 1378282d22c5518215707964664b55946f468ba74a227a6ea1bbf27db69ddbc4
  support: supports
  summary: Mdh3, Gpd1, Pex7, Pex3 and Pex5 each have a unique match among 6,733 reviewed
    entries. The SGD identifiers and gene names agree with the individual records.
    The reference strain supplies identities and sequences. The experimental strains
    are recorded separately.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-directions
  kind: database
  reference: https://ftp.expasy.org/databases/rhea/tsv/rhea-directions.tsv
  locator: Rhea release 142, master rows 11092, 21432 and 12440, columns RHEA_ID_RL
    and RHEA_ID_LR.
  snapshot_sha256: deae1911da372c70ee8fc97992809c7923e63b288a8702fc4396edcb2633fb04
  support: supports
  summary: The first two reverse directions are 11094 and 21434. They consume NADH
    and a proton. Direction 12441 of the third master consumes NAD and produces NADH
    and a proton. Cancellation in a summed equation is compatible with cofactor recycling
    but cannot demonstrate transfer in a cell.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-scheme
  kind: database
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/35e4/5605654/c136cb06145e/41598_2017_11942_Fig1_HTML.jpg
  locator: Panels A and B, compartment outlines and arrows.
  snapshot_sha256: 3cfcb3aea6ed5a0bba8976c676f049b2d68cc11f55779ab36f21c71fc58d6c62
  support: supports
  summary: The diagram places homocitrate, oxoadipate and saccharopine on paths across
    organelle boundaries. It identifies no transporter for these arrows. Panel B proposes
    exchange of small metabolites to move reducing equivalents. The authors propose
    two alternative reactions for oxidizing peroxisomal NADH. Mdh3 reduces oxaloacetate
    and Gpd1 reduces dihydroxyacetone phosphate. The cytosolic enzyme in the glycerol
    phosphate cycle could be Gpd1 or Gpd2.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-gpd-image
  kind: database
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/35e4/5605654/3b35327ac782/41598_2017_11942_Fig2_HTML.jpg
  locator: Panels B and C, fluorescence and pellet to supernatant comparisons.
  snapshot_sha256: 1c17c7926a523fb67382ab99e20b680c98c4aff61b03e7cefd1c64261eab877b
  support: supports
  summary: Some Gpd1-GFP puncta overlapped HcRed-PTS1 against a diffuse background.
    The pex3 comparison showed diffuse signal. The display enhanced the ordinary fusion
    relative to the version with an added targeting signal. Most Gpd1-GFP was in the
    supernatant. The version with an added C-terminal PTS1 sedimented mainly with
    the organelle pellet. Both reporters shifted to the supernatant in cells lacking
    Pex3. Sedimentation alone cannot identify the soluble pool.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-rescue-image
  kind: database
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/35e4/5605654/6ec820b9891f/41598_2017_11942_Fig3_HTML.jpg
  locator: Panels A through E, growth and microscopy.
  snapshot_sha256: 85f02395fc6d132f6c4350171e597ab3cf110cb1876e5d24ff19f33131dcf930
  support: supports
  summary: On glucose without added lysine the mdh3 and gpd1 single mutants grew about
    as fast as wild type. The double mutant took more than twice as long to double.
    Added lysine restored growth. In the double mutant the Gpd1 reporter restored
    growth on glucose. The version lacking the first 21 residues, including the targeting
    signal, failed to restore it. A version with an added C-terminal targeting signal
    supported growth. Gpd1-GFP and the activity-impaired K245A fusion gave punctate
    signals in gpd1 cells. Only the wild-type fusion restored growth without lysine
    in the double mutant. The images and growth test used different backgrounds.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-mislocalization
  kind: database
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/35e4/5605654/7edeed1d2f83/41598_2017_11942_Fig4_HTML.jpg
  locator: Panels A through F, reporters, metabolite ratio and growth.
  snapshot_sha256: 89db62033a7bb5f4950093263d7dfe78c177eafcbfdf3bc65cfc32c4cd96e581
  support: supports
  summary: The GFP-Lys1 signal in glucose-grown wild-type cells formed puncta that
    overlapped the matrix marker. In cells lacking Pex3 the green signal was diffuse.
    The pex3 row shows the fusion and bright field alone. A further deletion of PEX5
    or PEX3 restored growth without supplied lysine to the mdh3 gpd1 strain. A further
    deletion of PEX7 did not. This experiment measures growth and cannot establish
    physical binding. The C-terminal fusion in the mdh3 gpd1 background gave diffuse
    fluorescence and restored growth without supplied lysine. Deleting LYS1 did not
    support comparable growth. Loss of the targeting signal and loss of the enzyme
    have different consequences.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-cargo
  kind: database
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/80ea/9929924/795af3625a89/j_hsz-2022-0168_fig_004.jpg
  locator: Panel A, category 3, Lys1, Mdh3 and Cat2.
  snapshot_sha256: 4a8ca71fc00f2c7e60e741826e4b2ccea623d827766e08615b32b4605fd0dc95
  support: supports
  summary: The authors detected no clear reduction of peroxisomal targeting for Lys1,
    Mdh3 or Cat2 with Pex5 S507D/S523D. Other reporters lost targeting in the same
    comparison. The cells retained the variant receptor.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lys-redox-curve
  kind: database
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/80ea/9929924/6519216b01f0/j_hsz-2022-0168_fig_005.jpg
  locator: Panel C, fitted constants and the sequence of the Lys1 terminus.
  snapshot_sha256: 17a9dff95c62a6f8c1f1d8db7d16bebafdc61ada659b260e40d2c09ad9f10752
  support: supports
  summary: The plotted fit for the S507D/S523D receptor is 3,686 ± 1,585 nM. The difference
    from 88.81 ± 7.38 nM in the wild-type comparison is specific to the labeled peptide.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: lysine-fractions-aro8-recovery
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, A2732–G2732 and M2732
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: P53090 (ARO8) has a mean cytosolic fraction of 0.9463 with standard deviation
    0.0025 across six measurements. The complementary fraction of 0.0537 combines
    all other fractions.
  accessed_at: '2026-12-28T08:23:46.738104Z'
- evidence_id: lysine-fractions-bna3-recovery
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, A2475–G2475 and M2475
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: P47039 (BNA3) has a mean cytosolic fraction of 0.6093 with standard deviation
    0.0282 across six measurements. The complementary fraction of 0.3907 combines
    all other fractions.
  accessed_at: '2026-12-28T08:23:46.738671Z'
- evidence_id: lysine-fractions-design
  kind: primary_source
  reference: PMID:41330938
  locator: Results, steady-state maps, Figure 1a–b and Methods, Yeast strains and
    Cytosolic pool analysis
  snapshot_sha256: 40e548d5bca26c46d3fb4facf256c81a840314e065823a2c62e6334fab8c28bd
  support: supports
  summary: Unperturbed W303-derived yeast was mapped in three biological replicates
    with two technical replicates each. The authors estimated the cytosolic fraction
    using intensities weighted by protein recovery across all seven fractions.
  accessed_at: '2026-12-28T08:23:46.739119Z'
- evidence_id: lysine-fractions-release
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
  accessed_at: '2026-12-28T08:23:46.739248Z'
- evidence_id: lysine-fractions-bna3-matrix
  kind: primary_source
  reference: DOI:10.1038/s41467-017-00359-0
  locator: Supplementary Data 5, row 104, A–B, D–F, G–Q and U. Headings in row 2
  snapshot_sha256: b31619df13a0b0b321f9f0e38b425e83f87534ad8ca1c7d454a356eb78f1d1f7
  support: supports
  summary: BNA3 (YJL060W) has mean supernatant-to-pellet ratios of 11.3813 after sonication
    and 19.9173 after carbonate treatment. The class and compartment flags indicate
    soluble protein and matrix. The soluble score is 0.9843. The whole-cell to mitochondrial
    abundance ratio is 0.8305.
  accessed_at: '2026-12-28T08:23:46.739981Z'
- evidence_id: lysine-fractions-integration
  kind: primary_source
  reference: PMID:28819139
  locator: Results, Integrating a map of submitochondrial protein distribution, Figure
    4f and Methods on reference proteomes
  snapshot_sha256: 25bbbde34f60fcc7a047ba8fcdd8971f4ea9c76acaf3827007613aad3d21b2df
  support: supports
  summary: The study combined fractionation with reference sets for the outer membrane
    and intermembrane space. A matrix assignment uses more information than solubility.
    The class score does not give the proportion of a protein present in the matrix.
  accessed_at: '2026-12-28T08:23:46.740358Z'
- evidence_id: lysine-fractions-lys9-recovery
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, A1878–G1878 and M1878
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: P38999 (LYS9) has a mean cytosolic fraction of 0.9543 with standard deviation
    0.0044 across six measurements. The complementary fraction of 0.0457 combines
    all other fractions.
  accessed_at: '2026-12-28T08:23:46.740920Z'
- evidence_id: lysine-fractions-lys2-recovery
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, A217–G217 and M217
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: P07702 (LYS2) has a mean cytosolic fraction of 0.9524 with standard deviation
    0.0024 across six measurements. The complementary fraction of 0.0476 combines
    all other fractions.
  accessed_at: '2026-12-28T08:23:46.741403Z'
- evidence_id: lysine-fractions-lys1-caution
  kind: authority
  reference: UniProtKB:P38998
  locator: '#/comments/7/subcellularLocations/0/location, #/comments/11/texts/0'
  snapshot_sha256: 6d986b1b222116fbceb8cee0064c33972f99283d9a782433442a44537e272c3b
  support: supports
  summary: The reference entry cites PMID 26928762 and PMID 28928432 for peroxisomal
    Lys1. It flags PMID 10077615 as retracted, citing the notice indexed under PMID
    15696628. The retracted report is excluded here.
  accessed_at: '2026-12-28T08:23:46.741842Z'
- evidence_id: lysine-fractions-lys1-recovery
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, A1877–G1877 and M1877
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: P38998 (LYS1) has a mean cytosolic fraction of 0.3908 with standard deviation
    0.0237 across six measurements. The complementary fraction of 0.6092 combines
    all other fractions.
  accessed_at: '2026-12-28T08:23:46.742335Z'
- evidence_id: lysine-fractions-aco1-matrix
  kind: primary_source
  reference: DOI:10.1038/s41467-017-00359-0
  locator: Supplementary Data 5, row 8, A–B, D–F, G–Q and U. Headings in row 2
  snapshot_sha256: b31619df13a0b0b321f9f0e38b425e83f87534ad8ca1c7d454a356eb78f1d1f7
  support: supports
  summary: ACO1 (YLR304C) has mean supernatant-to-pellet ratios of 16.2036 after sonication
    and 20.9901 after carbonate treatment. The class and compartment flags indicate
    soluble protein and matrix. The soluble score is 0.9817. The whole-cell to mitochondrial
    abundance ratio is 0.4908.
  accessed_at: '2026-12-28T08:23:46.742474Z'
- evidence_id: lysine-fractions-aco2-matrix
  kind: primary_source
  reference: DOI:10.1038/s41467-017-00359-0
  locator: Supplementary Data 5, row 9, A–B, D–F, G–Q and U. Headings in row 2
  snapshot_sha256: b31619df13a0b0b321f9f0e38b425e83f87534ad8ca1c7d454a356eb78f1d1f7
  support: supports
  summary: ACO2 (YJL200C) has mean supernatant-to-pellet ratios of 10.1740 after sonication
    and 17.8836 after carbonate treatment. The class and compartment flags indicate
    soluble protein and matrix. The soluble score is 0.9843. The whole-cell to mitochondrial
    abundance ratio is 0.3735.
  accessed_at: '2026-12-28T08:23:46.742582Z'
- evidence_id: lysine-fractions-lys4-matrix
  kind: primary_source
  reference: DOI:10.1038/s41467-017-00359-0
  locator: Supplementary Data 5, row 395, A–B, D–F, G–Q and U. Headings in row 2
  snapshot_sha256: b31619df13a0b0b321f9f0e38b425e83f87534ad8ca1c7d454a356eb78f1d1f7
  support: supports
  summary: LYS4 (YDR234W) has mean supernatant-to-pellet ratios of 8.1484 after sonication
    and 11.1398 after carbonate treatment. The class and compartment flags indicate
    soluble protein and matrix. The soluble score is 0.9684. The whole-cell to mitochondrial
    abundance ratio is 0.3845.
  accessed_at: '2026-12-28T08:23:46.742686Z'
- evidence_id: lysine-fractions-classes
  kind: primary_source
  reference: PMID:28819139
  locator: Results on mitochondrial protein classes, Figures 1 and 2, Methods on reference
    sets and the statistical model
  snapshot_sha256: 25bbbde34f60fcc7a047ba8fcdd8971f4ea9c76acaf3827007613aad3d21b2df
  support: supports
  summary: Supernatant-to-pellet ratios after two treatments separate soluble, peripheral
    and integral proteins in YPH499-derived mitochondria. The authors distinguished
    their original assignments from model results. The model reproduced 200 of 214
    original soluble calls.
  accessed_at: '2026-12-28T08:23:46.742758Z'
- evidence_id: lysine-fractions-lys12-conflict
  kind: primary_source
  reference: DOI:10.1038/s41467-017-00359-0
  locator: Supplementary Data 5, row 394, A–B, D–F, G–Q and U. Headings in row 2
  snapshot_sha256: b31619df13a0b0b321f9f0e38b425e83f87534ad8ca1c7d454a356eb78f1d1f7
  support: supports
  summary: LYS12 (YIL094C) has mean supernatant-to-pellet ratios of 2.7502 after sonication
    and 24.6201 after carbonate treatment. The class and compartment flags indicate
    soluble protein and matrix. The soluble score is 0.1348, below the peripheral
    score of 0.8162. The integral score is zero. The whole-cell to mitochondrial abundance
    ratio is 0.3571.
  accessed_at: '2026-12-28T08:23:46.742863Z'
- evidence_id: lysine-fractions-class-rule
  kind: primary_source
  reference: PMID:28819139
  locator: Methods, Statistical model and prediction, final paragraph on agreement
    with the original assignments
  snapshot_sha256: 25bbbde34f60fcc7a047ba8fcdd8971f4ea9c76acaf3827007613aad3d21b2df
  support: supports
  summary: In the statistical model a class with a probability above 0.5 was assigned
    directly. The authors report incomplete agreement with the original assignments.
    The table and the model score therefore require separate interpretation.
  accessed_at: '2026-12-28T08:23:46.742930Z'
- evidence_id: lysine-fractions-lys12-membership
  kind: primary_source
  reference: DOI:10.1016/j.celrep.2017.06.014
  locator: Table S1, Results - Summary of Study, row 3294, A–B, F, H, M, AT–AW and
    BH
  snapshot_sha256: 6ba5e58d420dccfa4369e75ce1c33796197fb236ac579bf43088004443da64e7
  support: supports
  summary: P40495 matches the Lys12 reference protein. The high-confidence mitochondrial
    set includes it. The experimental submitochondrial field BH3294 is empty. Enrichment
    alone cannot distinguish the soluble and peripheral classes.
  accessed_at: '2026-12-28T08:23:46.745863Z'
- evidence_id: lysine-fractions-odc1-membrane
  kind: primary_source
  reference: DOI:10.1038/s41467-017-00359-0
  locator: Supplementary Data 5, row 584, A–B, D–F, G–Q and U. Headings in row 2
  snapshot_sha256: b31619df13a0b0b321f9f0e38b425e83f87534ad8ca1c7d454a356eb78f1d1f7
  support: supports
  summary: ODC1 (YPL134C) has mean supernatant-to-pellet ratios of 0.1885 after sonication
    and 0.1540 after carbonate treatment. The class and compartment flags indicate
    integral protein and inner membrane. The integral score is 0.9457. The whole-cell
    to mitochondrial abundance ratio is 0.2712.
  accessed_at: '2026-12-28T08:23:46.746040Z'
- evidence_id: lysine-fractions-separation
  kind: primary_source
  reference: PMID:28819139
  locator: Results on integral proteins, Figure 4a–b and Methods, Identification of
    integral inner and outer membrane proteins
  snapshot_sha256: 25bbbde34f60fcc7a047ba8fcdd8971f4ea9c76acaf3827007613aad3d21b2df
  support: supports
  summary: The authors compared the abundance of integral proteins in outer membrane
    vesicles and total mitochondrial membranes to distinguish the two membranes.
  accessed_at: '2026-12-28T08:23:46.746121Z'
- evidence_id: lysine-fractions-odc1-consensus
  kind: primary_source
  reference: DOI:10.1038/s41467-026-72525-2
  locator: Supplementary Data 1, 740 yeast mt proteins, row 462, A–F, I–J and M
  snapshot_sha256: db3dc2e60a57b4cd83b49abefb6ab330f518f0cb06950a7d5cdfae2798d4a5a9
  support: supports
  summary: The ODC1 consensus indicates the inner membrane. It incorporates the assignment
    from the earlier distribution map. The literature field cites the carrier study,
    PMID 11013234.
  accessed_at: '2026-12-28T08:23:46.746541Z'
- evidence_id: lysine-fractions-core-selection
  kind: primary_source
  reference: PMID:42086547
  locator: Results on the initial mitochondrial protein set, Figure 1b and Supplementary
    Data 1 callout
  snapshot_sha256: 0676077f1719a62f1fca70f1b730fe46c652fe9a18c4b1e1c27fb09a98bcf54f
  support: supports
  summary: The 740 core proteins had prior mitochondrial assignments. The compartment
    labels used to analyze associations incorporate earlier data. An association in
    this network cannot independently confirm a compartment or establish substrate
    transfer.
  accessed_at: '2026-12-28T08:23:46.746830Z'
- evidence_id: lysine-fractions-odc1-recovery
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, A3243–G3243 and M3243
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: Q03028 (ODC1) has a mean cytosolic fraction of 0.0000 with standard deviation
    0.0000 across six measurements. The complementary fraction of 1.0000 combines
    all other fractions.
  accessed_at: '2026-12-28T08:23:46.747339Z'
- evidence_id: lysine-fractions-odc2-membrane
  kind: primary_source
  reference: DOI:10.1038/s41467-017-00359-0
  locator: Supplementary Data 5, row 585, A–B, D–F, G–Q and U. Headings in row 2
  snapshot_sha256: b31619df13a0b0b321f9f0e38b425e83f87534ad8ca1c7d454a356eb78f1d1f7
  support: supports
  summary: ODC2 (YOR222W) has mean supernatant-to-pellet ratios of 0.1968 after sonication
    and 0.1783 after carbonate treatment. The class and compartment flags indicate
    integral protein and inner membrane. The integral score is 0.9514. The whole-cell
    to mitochondrial abundance ratio is 0.2130.
  accessed_at: '2026-12-28T08:23:46.747459Z'
- evidence_id: lysine-fractions-odc2-consensus
  kind: primary_source
  reference: DOI:10.1038/s41467-026-72525-2
  locator: Supplementary Data 1, 740 yeast mt proteins, row 463, A–F, I–J and M
  snapshot_sha256: db3dc2e60a57b4cd83b49abefb6ab330f518f0cb06950a7d5cdfae2798d4a5a9
  support: supports
  summary: The ODC2 consensus indicates the inner membrane. It incorporates the assignment
    from the earlier distribution map. The literature field cites the carrier study,
    PMID 11013234.
  accessed_at: '2026-12-28T08:23:46.747561Z'
- evidence_id: lysine-fractions-odc2-recovery
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, A4354–G4354 and M4354
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: Q99297 (ODC2) has a mean cytosolic fraction of 0.0000 with standard deviation
    0.0000 across six measurements. The complementary fraction of 1.0000 combines
    all other fractions.
  accessed_at: '2026-12-28T08:23:46.748046Z'
- evidence_id: lysine-fractions-lys1-label
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (C) SVM predictions, A512–F512
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: For LYS1 the reference column reads cytosol. The classifier reports cytosol
    (best guess). The separate cytosolic estimate exceeds 30%.
  accessed_at: '2026-12-28T08:23:46.748515Z'
- evidence_id: lysine-fractions-markers
  kind: primary_source
  reference: PMID:41330938
  locator: Results on marker selection, Figure 1b–c and Methods, SVM compartment classification
    and Cytosolic pool analysis
  snapshot_sha256: 40e548d5bca26c46d3fb4facf256c81a840314e065823a2c62e6334fab8c28bd
  support: supports
  summary: The authors used the six organelle fractions for classification and included
    markers in model training. They calculated cytosolic recovery separately. A matching
    classifier call for a marker is not an independent localization experiment.
  accessed_at: '2026-12-28T08:23:46.748659Z'
- evidence_id: lysine-fractions-lys20-recovery
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, A2604–G2604 and M2604
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: P48570 (LYS20) has a mean cytosolic fraction of 0.8108 with standard deviation
    0.0159 across six measurements. The complementary fraction of 0.1892 combines
    all other fractions.
  accessed_at: '2026-12-28T08:23:46.749161Z'
- evidence_id: lysine-fractions-lys20-ims
  kind: primary_source
  reference: DOI:10.1038/s41467-026-72525-2
  locator: Supplementary Data 1, Additional 77 mt proteins, row 13, A–E and K–U
  snapshot_sha256: db3dc2e60a57b4cd83b49abefb6ab330f518f0cb06950a7d5cdfae2798d4a5a9
  support: supports
  summary: For Lys20 (YDL182W) the extended set lists the intermembrane space with
    low confidence. Both earlier survey fields are empty and all four vote counts
    are zero. The call comes solely from DeepMito. Inclusion in the interaction network
    does not localize the protein.
  accessed_at: '2026-12-28T08:23:46.749263Z'
- evidence_id: lysine-fractions-lys21-recovery
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, A4030–G4030 and M4030
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: Q12122 (LYS21) has a mean cytosolic fraction of 0.8926 with standard deviation
    0.0064 across six measurements. The complementary fraction of 0.1074 combines
    all other fractions.
  accessed_at: '2026-12-28T08:23:46.749732Z'
- evidence_id: lysine-fractions-mdh3-recovery
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, A1004–G1004 and M1004
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: P32419 (MDH3) has a mean cytosolic fraction of 0.0141 with standard deviation
    0.0119 across six measurements. The complementary fraction of 0.9859 combines
    all other fractions.
  accessed_at: '2026-12-28T08:23:46.750201Z'
- evidence_id: lysine-fractions-mdh3-label
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (C) SVM predictions, A2199–F2199
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: For MDH3 the reference column reads peroxisomes. The classifier reports
    peroxisomes (low confidence). The separate cytosolic estimate does not exceed
    30%.
  accessed_at: '2026-12-28T08:23:46.750668Z'
- evidence_id: lysine-fractions-mdh3-matrix
  kind: primary_source
  reference: DOI:10.1038/s41467-017-00359-0
  locator: Supplementary Data 5, row 410, A–B, D–F, G–Q and U. Headings in row 2
  snapshot_sha256: b31619df13a0b0b321f9f0e38b425e83f87534ad8ca1c7d454a356eb78f1d1f7
  support: supports
  summary: MDH3 (YDL078C) has mean supernatant-to-pellet ratios of 8.4211 after sonication
    and 11.5393 after carbonate treatment. The class and compartment flags indicate
    soluble protein and matrix. The soluble score is 0.9719. The whole-cell to mitochondrial
    abundance ratio is 3.7527.
  accessed_at: '2026-12-28T08:23:46.750793Z'
- evidence_id: lysine-fractions-contamination
  kind: primary_source
  reference: PMID:28819139
  locator: Results on potential contaminants and relative abundance, Figure 3a
  snapshot_sha256: 25bbbde34f60fcc7a047ba8fcdd8971f4ea9c76acaf3827007613aad3d21b2df
  support: supports
  summary: The authors compared abundances in yeast and purified mitochondria because
    other compartments can contribute to a mitochondrial preparation. A high yeast-to-mitochondria
    ratio can also occur for proteins that occupy several compartments.
  accessed_at: '2026-12-28T08:23:46.750889Z'
- evidence_id: lysine-fractions-mdh3-depletion
  kind: primary_source
  reference: DOI:10.1016/j.celrep.2017.06.014
  locator: Table S1, Results - Summary of Study, row 1025, A–B, F, H, M and AT–AW
  snapshot_sha256: 6ba5e58d420dccfa4369e75ce1c33796197fb236ac579bf43088004443da64e7
  support: supports
  summary: The YDL078C sequence matches Mdh3 (P32419). Across four replicates the
    mean log₂ ratio of purified to crude mitochondrial signal is −1.6068. Mdh3 is
    in Class 3, outside the high-confidence mitochondrial set.
  accessed_at: '2026-12-28T08:23:46.753093Z'
- evidence_id: lysine-fractions-gpd1-recovery
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, A3112–G3112 and M3112
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: Q00055 (GPD1) has a mean cytosolic fraction of 0.8647 with standard deviation
    0.0051 across six measurements. The complementary fraction of 0.1353 combines
    all other fractions.
  accessed_at: '2026-12-28T08:23:46.753682Z'
- evidence_id: lysine-fractions-gpd1-label
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (C) SVM predictions, A476–F476
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: For GPD1 the reference column reads ambiguous. The classifier reports cytosol
    (low confidence). The separate cytosolic estimate exceeds 30%.
  accessed_at: '2026-12-28T08:23:46.754158Z'
- evidence_id: lysine-fractions-aco1-identity
  kind: authority
  reference: UniProtKB:P19414
  locator: '#/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value,
    #/uniProtKBCrossReferences/22'
  snapshot_sha256: bf832527b0e3b2481024b891a6cb00b1a61d18611499169a6b3b480c73c2bcde
  support: supports
  summary: The S288C entry P19414 links ACO1 (YLR304C) to SGD:S000004295. This identifies
    the reference gene product. The distribution experiments used separate yeast preparations.
  accessed_at: '2026-12-28T08:23:46.754329Z'
- evidence_id: lysine-fractions-aco1-recovery
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, A528–G528 and M528
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: P19414 (ACO1) has a mean cytosolic fraction of 0.0070 with standard deviation
    0.0026 across six measurements. The complementary fraction of 0.9930 combines
    all other fractions.
  accessed_at: '2026-12-28T08:23:46.754801Z'
- evidence_id: lysine-fractions-aco1-consensus
  kind: primary_source
  reference: DOI:10.1038/s41467-026-72525-2
  locator: Supplementary Data 1, 740 yeast mt proteins, row 11, A–F, I–J and M
  snapshot_sha256: db3dc2e60a57b4cd83b49abefb6ab330f518f0cb06950a7d5cdfae2798d4a5a9
  support: supports
  summary: The ACO1 consensus indicates the matrix. It incorporates the assignment
    from the earlier distribution map. The specific literature and DeepMito columns
    also indicate the matrix.
  accessed_at: '2026-12-28T08:23:46.754912Z'
- evidence_id: lysine-fractions-aco2-identity
  kind: authority
  reference: UniProtKB:P39533
  locator: '#/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value,
    #/uniProtKBCrossReferences/21'
  snapshot_sha256: 29bf4814a6c267ea487708e6c558b10c68cc024d040cad72d74d60c3ebf2877e
  support: supports
  summary: The S288C entry P39533 links ACO2 (YJL200C) to SGD:S000003736. This identifies
    the reference gene product. The distribution experiments used separate yeast preparations.
  accessed_at: '2026-12-28T08:23:46.755184Z'
- evidence_id: lysine-fractions-aco2-recovery
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, A1925–G1925 and M1925
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: P39533 (ACO2) has a mean cytosolic fraction of 0.0000 with standard deviation
    0.0000 across six measurements. The complementary fraction of 1.0000 combines
    all other fractions.
  accessed_at: '2026-12-28T08:23:46.755761Z'
- evidence_id: lysine-fractions-aco2-consensus
  kind: primary_source
  reference: DOI:10.1038/s41467-026-72525-2
  locator: Supplementary Data 1, 740 yeast mt proteins, row 12, A–F, I–J and M
  snapshot_sha256: db3dc2e60a57b4cd83b49abefb6ab330f518f0cb06950a7d5cdfae2798d4a5a9
  support: supports
  summary: The ACO2 consensus indicates the matrix. It incorporates the assignment
    from the earlier distribution map. The rule includes targeting and topology features.
    The specific literature field is unfilled.
  accessed_at: '2026-12-28T08:23:46.755866Z'
- evidence_id: lysine-fractions-lys4-identity
  kind: authority
  reference: UniProtKB:P49367
  locator: '#/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value,
    #/uniProtKBCrossReferences/21'
  snapshot_sha256: 87edf4bc1d5db361cd4b1d66599e88a03aa89da35124715788482f1d37a99b73
  support: supports
  summary: The S288C entry P49367 links LYS4 (YDR234W) to SGD:S000002642. This identifies
    the reference gene product. The distribution experiments used separate yeast preparations.
  accessed_at: '2026-12-28T08:23:46.756251Z'
- evidence_id: lysine-fractions-lys4-recovery
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, A2621–G2621 and M2621
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: P49367 (LYS4) has a mean cytosolic fraction of 0.0000 with standard deviation
    0.0000 across six measurements. The complementary fraction of 1.0000 combines
    all other fractions.
  accessed_at: '2026-12-28T08:23:46.756726Z'
- evidence_id: lysine-fractions-lys12-identity
  kind: authority
  reference: UniProtKB:P40495
  locator: '#/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value,
    #/uniProtKBCrossReferences/20'
  snapshot_sha256: c8a1977c365723c0848cd4a650bbf7b9939c600312bdb293db57608e93a51348
  support: supports
  summary: The S288C entry P40495 links LYS12 (YIL094C) to SGD:S000001356. This identifies
    the reference gene product. The distribution experiments used separate yeast preparations.
  accessed_at: '2026-12-28T08:23:46.757032Z'
- evidence_id: lysine-fractions-lys12-recovery
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, A2185–G2185 and M2185
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: P40495 (LYS12) has a mean cytosolic fraction of 0.0031 with standard deviation
    0.0026 across six measurements. The complementary fraction of 0.9969 combines
    all other fractions.
  accessed_at: '2026-12-28T08:23:46.757578Z'
- evidence_id: lysine-fractions-lys12-consensus
  kind: primary_source
  reference: DOI:10.1038/s41467-026-72525-2
  locator: Supplementary Data 1, 740 yeast mt proteins, row 303, A–F, I–J and M
  snapshot_sha256: db3dc2e60a57b4cd83b49abefb6ab330f518f0cb06950a7d5cdfae2798d4a5a9
  support: supports
  summary: The LYS12 consensus indicates the matrix. It incorporates the assignment
    from the earlier distribution map. The literature field cites PMID 4284830, an
    enzyme assay in a commercial yeast preparation.
  accessed_at: '2026-12-28T08:23:46.757681Z'
- evidence_id: lysine-fractions-bna3-identity
  kind: authority
  reference: UniProtKB:P47039
  locator: '#/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value,
    #/uniProtKBCrossReferences/19'
  snapshot_sha256: 497e21fe5ab119afb3023c8b59ada8080c23b8beb57393c1ff918375e87feb57
  support: supports
  summary: The S288C entry P47039 links BNA3 (YJL060W) to SGD:S000003596. This identifies
    the reference gene product. The distribution experiments used separate yeast preparations.
  accessed_at: '2026-12-28T08:23:46.758187Z'
- evidence_id: lysine-fractions-bna3-consensus
  kind: primary_source
  reference: DOI:10.1038/s41467-026-72525-2
  locator: Supplementary Data 1, 740 yeast mt proteins, row 97, A–F, I–J and M
  snapshot_sha256: db3dc2e60a57b4cd83b49abefb6ab330f518f0cb06950a7d5cdfae2798d4a5a9
  support: supports
  summary: The BNA3 consensus indicates the matrix. It incorporates the assignment
    from the earlier distribution map. The DeepMito prediction favors the inner membrane
    instead.
  accessed_at: '2026-12-28T08:23:46.758302Z'
- evidence_id: lysine-fractions-bna3-label
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (C) SVM predictions, A1085–F1085
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: For BNA3 the reference column reads ambiguous. The classifier reports mitochondria
    (very high confidence). The separate cytosolic estimate exceeds 30%.
  accessed_at: '2026-12-28T08:23:46.758811Z'
- evidence_id: lysine-fractions-lys20-identity
  kind: authority
  reference: UniProtKB:P48570
  locator: '#/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value,
    #/uniProtKBCrossReferences/21'
  snapshot_sha256: 4b44fe027de3924b968d6af1ddf7d8072be96f60926607ea83ee6855a1ad3069
  support: supports
  summary: The S288C entry P48570 links LYS20 (YDL182W) to SGD:S000002341. This identifies
    the reference gene product. The distribution experiments used separate yeast preparations.
  accessed_at: '2026-12-28T08:23:46.759018Z'
- evidence_id: lysine-fractions-lys20-label
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (C) SVM predictions, A378–F378
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: For LYS20 the reference column reads ambiguous. The classifier reports
    cytosol (high confidence). The separate cytosolic estimate exceeds 30%.
  accessed_at: '2026-12-28T08:23:46.759556Z'
- evidence_id: lysine-fractions-lys21-identity
  kind: authority
  reference: UniProtKB:Q12122
  locator: '#/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value,
    #/uniProtKBCrossReferences/20'
  snapshot_sha256: 113b7d1a4351ecc8b4e054f4ce99a2a83101fa3088b9f7cca631f4c20e5aae5b
  support: supports
  summary: The S288C entry Q12122 links LYS21 (YDL131W) to SGD:S000002289. This identifies
    the reference gene product. The distribution experiments used separate yeast preparations.
  accessed_at: '2026-12-28T08:23:46.759861Z'
- evidence_id: lysine-fractions-lys21-label
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (C) SVM predictions, A305–F305
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: For LYS21 the reference column reads nucleus. The classifier reports cytosol
    (very high confidence). The separate cytosolic estimate exceeds 30%.
  accessed_at: '2026-12-28T08:23:46.760337Z'
- evidence_id: lysine-fractions-aro8-identity
  kind: authority
  reference: UniProtKB:P53090
  locator: '#/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value,
    #/uniProtKBCrossReferences/23'
  snapshot_sha256: 891761af8ccc6b7221edbfc2c68c14f57d1da70eac968b8a192a30e0677c9ac7
  support: supports
  summary: The S288C entry P53090 links ARO8 (YGL202W) to SGD:S000003170. This identifies
    the reference gene product. The distribution experiments used separate yeast preparations.
  accessed_at: '2026-12-28T08:23:46.760551Z'
- evidence_id: lysine-fractions-aro8-label
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (C) SVM predictions, A76–F76
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: For ARO8 the reference column reads cytosol. The classifier reports cytosol
    (very high confidence). The separate cytosolic estimate exceeds 30%.
  accessed_at: '2026-12-28T08:23:46.761024Z'
- evidence_id: lysine-fractions-lys2-identity
  kind: authority
  reference: UniProtKB:P07702
  locator: '#/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value,
    #/uniProtKBCrossReferences/24'
  snapshot_sha256: 7bfa523196f08077badcbe567b350eac1e5b314b4f04fc77dc51f6d9600241a9
  support: supports
  summary: The S288C entry P07702 links LYS2 (YBR115C) to SGD:S000000319. This identifies
    the reference gene product. The distribution experiments used separate yeast preparations.
  accessed_at: '2026-12-28T08:23:46.761227Z'
- evidence_id: lysine-fractions-lys2-label
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (C) SVM predictions, A54–F54
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: For LYS2 the reference column reads cytosol. The classifier reports cytosol
    (very high confidence). The separate cytosolic estimate exceeds 30%.
  accessed_at: '2026-12-28T08:23:46.761714Z'
- evidence_id: lysine-fractions-lys9-identity
  kind: authority
  reference: UniProtKB:P38999
  locator: '#/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value,
    #/uniProtKBCrossReferences/21'
  snapshot_sha256: b735fd9c1ff9469fece125a920b3b2a39777c4c4316de7416f624e9972c7e30a
  support: supports
  summary: The S288C entry P38999 links LYS9 (YNR050C) to SGD:S000005333. This identifies
    the reference gene product. The distribution experiments used separate yeast preparations.
  accessed_at: '2026-12-28T08:23:46.761930Z'
- evidence_id: lysine-fractions-lys9-label
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (C) SVM predictions, A27–F27
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: For LYS9 the reference column reads cytosol. The classifier reports cytosol
    (very high confidence). The separate cytosolic estimate exceeds 30%.
  accessed_at: '2026-12-28T08:23:46.762406Z'
- evidence_id: lysine-fractions-yer152c-identity
  kind: authority
  reference: UniProtKB:P10356
  locator: '#/organism/taxonId, #/genes/0/orderedLocusNames/0/value, #/uniProtKBCrossReferences/21'
  snapshot_sha256: 7918632dc3a5d7b98b4f2a7ac74cb842fb8fc88b0377fb0665a13ed1089a9ef3
  support: supports
  summary: The S288C entry P10356 links YER152C to SGD:S000000954. This identifies
    the reference gene product. The distribution experiments used separate yeast preparations.
  accessed_at: '2026-12-28T08:23:46.762817Z'
- evidence_id: lysine-fractions-yer152c-recovery
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, A304–G304 and M304
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: P10356 (YER152C) has a mean cytosolic fraction of 0.9796 with standard
    deviation 0.0186 across six measurements. The complementary fraction of 0.0204
    combines all other fractions.
  accessed_at: '2026-12-28T08:23:46.763295Z'
- evidence_id: lysine-fractions-gpd1-identity
  kind: authority
  reference: UniProtKB:Q00055
  locator: '#/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value,
    #/uniProtKBCrossReferences/30'
  snapshot_sha256: a87da4ce0188584719d216b3899bb491d398bd2c3ff11ff0462f72954c447834
  support: supports
  summary: The S288C entry Q00055 links GPD1 (YDL022W) to SGD:S000002180. This identifies
    the reference gene product. The distribution experiments used separate yeast preparations.
  accessed_at: '2026-12-28T08:23:46.763938Z'
- evidence_id: lysine-fractions-lys1-identity
  kind: authority
  reference: UniProtKB:P38998
  locator: '#/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value,
    #/uniProtKBCrossReferences/29'
  snapshot_sha256: 6d986b1b222116fbceb8cee0064c33972f99283d9a782433442a44537e272c3b
  support: supports
  summary: The S288C entry P38998 links LYS1 (YIR034C) to SGD:S000001473. This identifies
    the reference gene product. The distribution experiments used separate yeast preparations.
  accessed_at: '2026-12-28T08:23:46.763994Z'
- evidence_id: lysine-fractions-pex7-identity
  kind: authority
  reference: UniProtKB:P39108
  locator: '#/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value,
    #/uniProtKBCrossReferences/26'
  snapshot_sha256: c4c209010e0800703ab4b88b545172c93307b899d41f20b3c4ecb5f1b6757b3c
  support: supports
  summary: The S288C entry P39108 links PEX7 (YDR142C) to SGD:S000002549. This identifies
    the reference gene product. The distribution experiments used separate yeast preparations.
  accessed_at: '2026-12-28T08:23:46.764249Z'
- evidence_id: lysine-fractions-pex7-fractions
  kind: primary_source
  reference: PMID:15545321
  locator: Figure 1A–B and Results on endogenous Pex7p in S. cerevisiae
  snapshot_sha256: e91bf271a978bce869f0f4ba59fbb5aefbd80875ec3755bfa89f475b3b25d473
  support: supports
  summary: The endogenous W303 receptor partitioned mainly into the supernatant. A
    small amount was in the organelle pellet. Thiolase and acyl-CoA oxidase were recovered
    in the pellet, supporting peroxisome integrity.
  accessed_at: '2026-12-28T08:23:46.764566Z'
- evidence_id: lysine-fractions-pex7-tag
  kind: primary_source
  reference: PMID:15545321
  locator: Figure 1C and Results comparing endogenous Pex7p and Pex7p–GFP in the same
    cells
  snapshot_sha256: e91bf271a978bce869f0f4ba59fbb5aefbd80875ec3755bfa89f475b3b25d473
  support: supports
  summary: Native Pex7 was predominantly cytosolic even in cells also expressing Pex7
    with a C-terminal GFP tag. The fusion accumulated in peroxisomes. The distribution
    of the fusion cannot quantify native receptor localization.
  accessed_at: '2026-12-28T08:23:46.764610Z'
- evidence_id: lysine-fractions-pex7-recovery
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, A1908–G1908 and M1908
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: P39108 (PEX7) has a mean cytosolic fraction of 0.9292 with standard deviation
    0.0640 across six measurements. The complementary fraction of 0.0708 combines
    all other fractions.
  accessed_at: '2026-12-28T08:23:46.765129Z'
- evidence_id: lysine-fractions-pex7-location
  kind: authority
  reference: UniProtKB:P39108
  locator: '#/comments/3/subcellularLocations/0/location, #/comments/3/subcellularLocations/1/location'
  snapshot_sha256: c4c209010e0800703ab4b88b545172c93307b899d41f20b3c4ecb5f1b6757b3c
  support: supports
  summary: The reviewed receptor entry lists both cytosol and peroxisomal matrix.
    The presence of receptor in an organelle pellet alone does not identify its intraperoxisomal
    location.
  accessed_at: '2026-12-28T08:23:46.765166Z'
- evidence_id: lysine-fractions-raw-ratios
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5561175.1/41467_2017_359_MOESM4_ESM.xlsx
  locator: Supplementary Data 2, rows 17, 66, 69, 87, 218, 380, 381 and 914. Compare
    D–E with S, AF, AS, BF, BS, CF, CS and DF.
  snapshot_sha256: 92817f80b8f41954a4379cd073a50efe3e829756663eedf792f718545d518a6b
  support: supports
  summary: Four published ratios per treatment reproduce the means for eight proteins.
    Lys12 differs markedly between treatments. Odc1 and Odc2 favor the pellet under
    both conditions.
  accessed_at: '2026-12-28T08:23:46.766015Z'
- evidence_id: lysine-fractions-outer-fraction
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5561175.1/41467_2017_359_MOESM6_ESM.xlsx
  locator: Supplementary Data 4, rows 100 and 140, A–D. Individual datasets MQ, rows
    101 and 141.
  snapshot_sha256: bd00afb977bd5ce92b9fcc09f8d79fe0b18d7d6735c4343ca54c9131819b3000
  support: supports
  summary: The relative outer membrane signals were 3.262 for Odc1 and 0.366 for Odc2
    on the published scale. This comparison informs membrane assignment but cannot
    indicate the direction of exchange.
  accessed_at: '2026-12-28T08:23:46.766312Z'
- evidence_id: lysine-fractions-reference-list
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM5_ESM.xlsx
  locator: Supplementary Data 2, marker rows 53, 214, 277 and 1544. Reference rows
    87, 863, 892, 1013 and 3308.
  snapshot_sha256: d78659c95201f2e44f4ddf2003b78908d410e9c4c19519cedc799fa82c84bead
  support: supports
  summary: Lys2, Lys9 and Aro8 are cytosol markers. Mdh3 is a peroxisome marker. Lys1
    is in the reference list but was not a training marker. Its reference label and
    the classifier output have different origins.
  accessed_at: '2026-12-28T08:23:46.766711Z'
- evidence_id: lysine-fractions-prediction
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM6_ESM.xlsx
  locator: Supplementary Data 3, MC split Q597 and Q1203. SVM predictions E, F, I
    and O in rows 512 and 27. ReferenceMaps_normalized_data I–AR, rows 1400 and 1401.
  snapshot_sha256: 95f0a55f7e759e5f0ab46c3e99b8eb2c1f72bf9081db6542177c54b139a2bc0b
  support: supports
  summary: Lys1 has a cytosolic estimate of 0.39076 and a classifier score of 0.39280
    for cytosol. The latter is the lowest confidence category. For Lys9 the values
    are 0.95434 and 0.99535. The six organelle fractions in each map exclude the cytosolic
    fraction.
  accessed_at: '2026-12-28T08:23:46.770372Z'
- evidence_id: lysine-fractions-classifier-threshold
  kind: primary_source
  reference: PMID:41330938
  locator: Methods, Organellar mapping data analysis in DOM-ABC, SVM compartment classification.
  snapshot_sha256: 40e548d5bca26c46d3fb4facf256c81a840314e065823a2c62e6334fab8c28bd
  support: supports
  summary: The highest score determines the classification. A score below 0.4 falls
    in the lowest category, called best guess. This score does not quantify the amount
    of protein in the cytosol.
  accessed_at: '2026-12-28T08:23:46.770535Z'
- evidence_id: lysine-fractions-raw-maps
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM17_ESM.zip
  locator: Supplementary Data 14, Steady State Maps, ProteinGroups_Yeast_Steady_State_Maps.txt,
    rows 1991, 1992, 2022, 2734 and 4208. AnalysedDatasets_Yeast_Steady_State_Maps.json,
    0/1 normalized data, keys 1618 and 1619.
  snapshot_sha256: f54c1f5f519732a75b35e86a7a9aa6f32e769968ac9671644f33ec3b1b020945
  support: supports
  summary: The single-accession groups for Lys1, Lys9, Pex7, Lys20 and Lys21 have
    22, 28, 3, 11 and 11 unique peptides. Normalizing the six organelle signals within
    each complete map reproduces the published profiles. That calculation does not
    reconstruct the separately weighted cytosolic estimate.
  accessed_at: '2026-12-28T08:23:46.776476Z'
- evidence_id: lysine-fractions-bait
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC13350749.1/41467_2026_72525_MOESM4_ESM.xlsx
  locator: Supplementary Data 2, A–C, rows 159, 429 and 454. Compare Supplementary
    Data 1, BC–BD, rows 11, 12 and 303.
  snapshot_sha256: 68201bdcf2f1fac7a6d7e38573c52f4940521bbf8b444003fc80cbda3a05e760
  support: supports
  summary: Two purification attempts are listed for Aco1 and one each for Lys12 and
    Aco2. Aco1 and Lys12 carry the success flag. Bait recovery does not establish
    direct binding or transfer between enzymes.
  accessed_at: '2026-12-28T08:23:46.776802Z'
- evidence_id: lysine-fractions-pair-scores
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC13350749.1/41467_2026_72525_MOESM5_ESM.xlsx
  locator: Supplementary Data 3, 13716 HC PPI, rows 9919 and 12116, B–H and P.
  snapshot_sha256: 8b3b6bd2d57316de20ff1dd45490955b2e52e165e01b398fc3da066efe890ee0
  support: supports
  summary: The Lys12–Aco1 and Aco2–Aco1 co-fractionation scores are 3.67 and 3.87.
    The corresponding affinity score is 3.26 for the first pair and blank or dashed
    for the second. Both pairs are marked validated.
  accessed_at: '2026-12-28T08:23:46.778340Z'
- evidence_id: lysine-fractions-cutoffs
  kind: primary_source
  reference: PMID:42086547
  locator: Results, Defining high-quality mtPPIs, Figure 2a.
  snapshot_sha256: 0676077f1719a62f1fca70f1b730fe46c652fe9a18c4b1e1c27fb09a98bcf54f
  support: supports
  summary: The respiratory comparison uses cutoffs of 3.12 for co-fractionation and
    5.34 for affinity purification. Only the co-fractionation scores pass these criteria
    for the two pairs.
  accessed_at: '2026-12-28T08:23:46.778468Z'
- evidence_id: lysine-fractions-validation
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC13350749.1/41467_2026_72525_MOESM6_ESM.xlsx
  locator: Supplementary Data 4, second sheet L2093, fourth sheet F–N rows 9446 and
    10164, fifth sheet P4217 and P4500.
  snapshot_sha256: bba051c828d349fa1232a7b68b371a469f23b8655cdf96d333365090338cd132
  support: supports
  summary: The Lys12–Aco1 affinity result is below threshold. Both pairs have a STRING
    flag. The other validation columns in the fourth sheet show dashes. These annotations
    do not provide a second direct measurement of binding.
  accessed_at: '2026-12-28T08:23:46.779696Z'
- evidence_id: lysine-fractions-compartment-list
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC13350749.1/41467_2026_72525_MOESM9_ESM.xlsx
  locator: Supplementary Data 7, Final from previous sheet, A–J, rows 613, 3447, 3448,
    5163, 5751 and 5752.
  snapshot_sha256: 8d3733c5e7eb5c35a0afdf56bd980f93ea41187648adf201bd5f47cdf9429549
  support: supports
  summary: The list assigns Lys20 and Lys21 to the nucleus, Lys9 to the cytoplasm
    and Lys12 to mitochondria. The final peroxisome label for Lys4 differs from its
    mitochondrial entry in column C. This list does not establish peroxisomal import
    of native Lys4.
  accessed_at: '2026-12-28T08:23:46.781463Z'
- evidence_id: lysine-fractions-pex7-image
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC2172567.1/200407119f1.jpg
  locator: Figure 1A–C, endogenous receptor, peroxisomal controls and tagged receptor
    lanes.
  snapshot_sha256: 040d73b184e8bf1dbb0fb2188be43f6d2e0f64843d0e25b0b9bf063c4992ee55
  support: supports
  summary: The endogenous receptor band favors the supernatant. A separate upper band
    is nonspecific. The two peroxisomal controls favor the pellet, as does the fusion
    in the same-cell comparison.
  accessed_at: '2026-12-28T08:23:46.781735Z'
- evidence_id: lysine-fractions-pex7-abstract
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A15545321+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  locator: 'Europe PMC, MED 15545321, #/resultList/result/0/abstractText.'
  snapshot_sha256: 2984c5fb1d4365b22e62475d75e99963af71483414e90c65d95f0c623df0dd54
  support: supports
  summary: The authors report different distributions for native and C-terminally
    tagged Pex7. Recovery of the fusion cannot be used to estimate the native peroxisomal
    fraction.
  accessed_at: '2026-12-28T08:23:46.781884Z'
- evidence_id: matrix-method
  kind: primary_source
  reference: PMID:40524011 https://doi.org/10.1038/s44318-025-00486-1
  locator: PMC12317151.1, Results on APEX localization, Figures 1B–C, 1G–J and EV1.
  summary: Split GFP and protease protection verified the two reporters. In isolated
    yeast mitochondria the matrix reporter preferentially labeled matrix proteins.
    Inner membrane proteins gave mixed profiles. The four-replicate comparisons included
    a control lacking the reporter.
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
  accessed_at: '2026-12-28T10:10:38.439428Z'
- evidence_id: matrix-strain
  kind: primary_source
  reference: PMID:40524011 https://doi.org/10.1038/s44318-025-00486-1 Appendix, 44318_2025_486_MOESM1_ESM.pdf
  locator: Appendix Table S1, PDF page 9, HHY0084, HHY3713–3714, HHY0621 and HHY3886–3887.
    See Dataset EV1, Description.
  summary: W303 and the D273-10B derivative MR6 had separate Su9 and intermembrane
    space APEX2–FLAG strains. Su9 targets the reporter to the matrix. The FLAG tag
    was on the APEX2 reporters. Lys12 was detected in the pulldowns.
  snapshot_sha256: 915b7db897e781d93cf01c4b0d613660093195b33c8f3aa454b7d065bd0ba2ce
  support: supports
  accessed_at: '2026-12-28T10:10:38.439428Z'
- evidence_id: matrix-lys12
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 Dataset EV1, 44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, MR6 IMS - MR6 Su9, row 232 and MR6 Matrix - MR6 mock, row
    48. Columns A–G, P40495.
  summary: For Lys12, the reported log₂ difference for intermembrane space minus matrix
    was −3.948. Matrix minus the control without APEX was +5.968. The corresponding
    P values were 2.89 × 10⁻¹¹ and 1.34 × 10⁻¹⁶.
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
  accessed_at: '2026-12-28T10:10:38.439428Z'
- evidence_id: matrix-replicates
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 Dataset EV1, 44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, Normalized signal sum, row 848, YIL094C, and column labels
    in row 1. Compare the MR6 and WT blocks separately.
  summary: In both wild-type backgrounds, all four matrix values exceeded every intermembrane
    space and mock value in the same background. All 24 entries were numerical. In
    the WT block the mean log₂ signal was about 2.72 higher for matrix than for intermembrane
    space.
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
  accessed_at: '2026-12-28T10:10:38.439428Z'
- evidence_id: matrix-ms
  kind: primary_source
  reference: PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245
    txt.zip
  locator: Data availability, PXD057245, txt/proteinGroups.txt line 1247, ID 1245.
    Compare txt/summary.txt and txt/peptides.txt, protein group 1245.
  summary: The search assigns 49 unique peptides to the P40495 group. Across the eight
    wild-type matrix runs, 31 to 41 unique peptides per run have MS/MS identifications.
    The eight intermembrane space runs have 8 to 26. Two W303 controls rely on matching.
    These are identifications in the same experiment.
  snapshot_sha256: c7259cf8cba97866fe0c0514c9d0f6a174025360a40b274a73879cf21b015c75
  support: supports
  accessed_at: '2026-12-28T10:10:38.439428Z'
- evidence_id: matrix-aco1
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 Dataset EV1, 44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, MR6 IMS - MR6 Su9, row 134, columns A–G. Normalized signal
    sum, row 289, P19414.
  summary: The reported log₂ difference for Aco1 was −4.292 for intermembrane space
    minus matrix in MR6. In the second wild-type block the matrix reporter also gave
    the higher mean log₂ signal. All four values were available for each reporter
    in both backgrounds.
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
  accessed_at: '2026-12-28T10:10:38.439428Z'
- evidence_id: matrix-aco2
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 Dataset EV1, 44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, MR6 IMS - MR6 Su9, row 145, columns A–G. Normalized signal
    sum, row 764, P39533.
  summary: The reported log₂ difference for Aco2 was −4.210 for intermembrane space
    minus matrix in MR6. In the second wild-type block the matrix reporter also gave
    the higher mean log₂ signal. All four values were available for each reporter
    in both backgrounds.
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
  accessed_at: '2026-12-28T10:10:38.439428Z'
- evidence_id: matrix-lys4
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 Dataset EV1, 44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, MR6 IMS - MR6 Su9, row 228, columns A–G. Normalized signal
    sum, row 981, P49367.
  summary: The reported log₂ difference for Lys4 was −4.600 for intermembrane space
    minus matrix in MR6. In the second wild-type block the matrix reporter also gave
    the higher mean log₂ signal. All four values were available for each reporter
    in both backgrounds.
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
  accessed_at: '2026-12-28T10:10:38.439428Z'
- evidence_id: matrix-odc1
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 Dataset EV1, 44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, MR6 IMS - MR6 Su9, row 393, columns A–G. Normalized signal
    sum, row 1172, Q03028.
  summary: The reported log₂ difference for Odc1 was +2.234 for intermembrane space
    minus matrix in MR6. In the second wild-type block the intermembrane space reporter
    also gave the higher mean log₂ signal. All four values were available for each
    reporter in both backgrounds.
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
  accessed_at: '2026-12-28T10:10:38.439428Z'
- evidence_id: matrix-odc2
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 Dataset EV1, 44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, MR6 IMS - MR6 Su9, row 443, columns A–G. Normalized signal
    sum, row 1474, Q99297.
  summary: The reported log₂ difference for Odc2 was +2.354 for intermembrane space
    minus matrix in MR6. In the second wild-type block the intermembrane space reporter
    also gave the higher mean log₂ signal. All four values were available for each
    reporter in both backgrounds.
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
  accessed_at: '2026-12-28T10:10:38.439428Z'
- evidence_id: matrix-bna3
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 Dataset EV1, 44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, MR6 IMS - MR6 Su9, row 245 and Normalized signal sum, row
    929, P47039.
  summary: The reported intermembrane space minus matrix log₂ difference for Bna3
    was −7.417. All four matrix values were present in each wild-type series. Only
    one MR6 intermembrane space value was numerical. The other wild-type series lacked
    numerical values in that group.
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
  accessed_at: '2026-12-28T10:10:38.439428Z'
- evidence_id: matrix-lys4mock
  kind: primary_source
  reference: PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245
    txt.zip
  locator: PXD057245, txt/proteinGroups.txt line 1449, S2_WT_3, and txt/summary.txt.
    Compare Dataset EV1, Normalized signal sum, row 981, MR6 replicate 3.
  summary: The deposit lists an LFQ intensity of 92936 for Lys4 in the third MR6 mock
    run. The supplement marks that entry NA. The comparison between matrix and intermembrane
    space uses separate reporter columns.
  snapshot_sha256: c7259cf8cba97866fe0c0514c9d0f6a174025360a40b274a73879cf21b015c75
  support: context_only
  accessed_at: '2026-12-28T10:10:38.439428Z'
- evidence_id: matrix-odc2mock
  kind: primary_source
  reference: PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245
    txt.zip
  locator: PXD057245, txt/proteinGroups.txt line 2189, S1_WT_3, and txt/summary.txt.
    Compare Dataset EV1, Normalized signal sum, row 1474, WT replicate 3.
  summary: The search reports an LFQ intensity of 327710 for Odc2 in the third WT
    mock run. The corresponding entry is NA in the supplement. Both reporter series
    have numerical values for all four replicates.
  snapshot_sha256: c7259cf8cba97866fe0c0514c9d0f6a174025360a40b274a73879cf21b015c75
  support: context_only
  accessed_at: '2026-12-28T10:10:38.439428Z'
- evidence_id: matrix-runs
  kind: primary_source
  reference: PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245
  locator: txt.zip, txt/summary.txt. Raw file and Experiment columns for 24 wild-type
    preparations.
  summary: S2_WT_3 maps to the MR6_3 control and S1_WT_3 to WT_3. The matrix and intermembrane
    space files use M_WT for S2 and W_WT for S1. Four runs per reporter and control
    belong to each background.
  snapshot_sha256: 2f4eb5f748b158348196b530f6040a9ac4148a45b470cfbb80cef933fbff1563
  support: supports
  accessed_at: '2026-12-28T10:10:38.439428Z'
- evidence_id: matrix-peptides
  kind: primary_source
  reference: PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245
  locator: txt.zip, txt/peptides.txt. Protein group 1245, sequence, start and end
    positions, uniqueness and identification type by experiment.
  summary: All 49 Lys12 peptide rows are unique to P40495 in this search and agree
    with the reference sequence at the indicated positions. The group has MS/MS identifications
    in 22 of the 24 wild-type runs. The two exceptions, S1_WT_1 and S1_WT_2, are controls
    assigned by matching.
  snapshot_sha256: 1c9a90530e0e5352da4f976f4a7ed9936eb3aa89f25c41e8ec58baa03fbf5d21
  support: supports
  accessed_at: '2026-12-28T10:10:38.439428Z'
- evidence_id: matrix-lys1
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 Dataset EV1, 44318_2025_486_MOESM3_ESM.xlsx
  locator: MR6 IMS - MR6 Su9, row 467. MR6 Matrix - MR6 mock, row 364. Normalized
    signal sum, row 745, P38998.
  summary: The Lys1 log₂ difference is +3.975 for intermembrane space minus matrix
    (P = 0.0016) and −1.738 for matrix minus mock (P = 0.1373). These measurements
    cannot locate saccharopine cleavage or identify how substrate reaches Lys1.
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: context_only
  accessed_at: '2026-12-28T10:10:38.439428Z'
- evidence_id: matrix-synthases
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 Dataset EV1, 44318_2025_486_MOESM3_ESM.xlsx
  locator: Normalized signal sum, Lys20 and Lys21, rows 971 and 1372. The two MR6
    comparison sheets.
  summary: Both synthases have intermembrane space signals. Neither has numerical
    wild-type matrix signals or a fitted contrast in either MR6 table. The missing
    entries do not identify the compartment where homocitrate synthesis occurs.
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: context_only
  accessed_at: '2026-12-28T10:10:38.439428Z'
- evidence_id: matrix-synthase-search
  kind: primary_source
  reference: PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245
  locator: txt.zip, txt/proteinGroups.txt, lines 1436 and 2036. S1_WT_MATRIX identification
    type, WTIMS and MR6 control LFQ entries. Compare Dataset EV1, rows 971 and 1372.
  summary: The search identifies Lys21 by MS/MS in W303 matrix runs 1, 2 and 4. It
    assigns Lys20 by matching in all four. The supplement gives signals for Lys20
    in WT IMS runs 3 and 4 and Lys21 in MR6 control 1 where the corresponding search
    LFQ values are zero. Identification and quantitative coverage differ.
  snapshot_sha256: c7259cf8cba97866fe0c0514c9d0f6a174025360a40b274a73879cf21b015c75
  support: context_only
  accessed_at: '2026-12-28T10:10:38.439428Z'
- evidence_id: matrix-redox
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 Dataset EV1, 44318_2025_486_MOESM3_ESM.xlsx
  locator: Normalized signal sum, Mdh3 and Gpd1, rows 462 and 1121. Both MR6 comparison
    sheets.
  summary: Both dehydrogenases have intermembrane space signals and lack numerical
    wild-type matrix entries. Neither has a fitted MR6 comparison in these tables.
    The assay did not measure peroxisomal NAD turnover or transfer to Lys1.
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: context_only
  accessed_at: '2026-12-28T10:10:38.439428Z'
- evidence_id: matrix-redox-search
  kind: primary_source
  reference: PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245
  locator: txt.zip, txt/proteinGroups.txt, lines 686 and 1659. Compare S2_WT_2 and
    the matrix identification fields with Dataset EV1, rows 462 and 1121.
  summary: The MR6 control 2 LFQ value for Mdh3 is nonzero where the workbook has
    NA. Both Mdh3 and Gpd1 have MS/MS identifications in at least one wild-type matrix
    run despite missing quantitative values in the workbook. These observations do
    not establish matrix activity.
  snapshot_sha256: c7259cf8cba97866fe0c0514c9d0f6a174025360a40b274a73879cf21b015c75
  support: context_only
  accessed_at: '2026-12-28T10:10:38.439428Z'
- evidence_id: matrix-methods-version
  kind: primary_source
  reference: PMID:40524011 https://doi.org/10.1038/s44318-025-00486-1
  locator: Methods, Analysis of mass spectrometry data, paragraphs 1, 2 and 4. Data
    availability.
  summary: The paper names MaxQuant 2.0.1.0, describes matching within replicate groups
    and reports limma contrasts and Benjamini–Hochberg adjustment. It associates Dataset
    1 with PXD057245 and offers analysis scripts on request. The analysis used log₂
    LFQ intensities.
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: context_only
  accessed_at: '2026-12-28T10:10:38.439428Z'
- evidence_id: matrix-workbook-labels
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 Dataset EV1, 44318_2025_486_MOESM3_ESM.xlsx
  locator: Description, rows 12–14, sample definitions in rows 18–29, and the header
    of each MR6 contrast.
  summary: The workbook calls the fields logFC and pvalue and identifies the limma
    comparison. The tables do not distinguish adjusted from unadjusted values in separate
    columns. The review reports the values as labeled.
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: context_only
  accessed_at: '2026-12-28T10:10:38.439428Z'
- evidence_id: matrix-search-version
  kind: primary_source
  reference: PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245
  locator: txt.zip, txt/parameters.txt, lines 2, 28 and 39.
  summary: The archived parameter file reports version 2.6.4.0 with matching between
    runs and second peptides enabled. Its version differs from the Methods. The available
    files do not identify the cause of the discrepancy.
  snapshot_sha256: 2af280327bf287109488cd2ea531b62e0e13d55b996175c0cc92bf71a6143b0f
  support: context_only
  accessed_at: '2026-12-28T10:10:38.439428Z'
- evidence_id: matrix-search-intensities
  kind: primary_source
  reference: PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245
  locator: txt.zip, txt/proteinGroups.txt, line 1247. Four LFQ intensities per reporter
    and control in each wild-type series. Compare Dataset EV1, Normalized signal sum,
    row 848.
  summary: Each Lys12 matrix intensity exceeds every intermembrane space and control
    intensity within its background. The differences between mean log₂ intensities
    for intermembrane space and matrix are −2.478 in S2 and −1.891 in S1. The processed
    workbook gives −3.948 and −2.715 respectively. These calculations agree on direction
    and differ in magnitude.
  snapshot_sha256: c7259cf8cba97866fe0c0514c9d0f6a174025360a40b274a73879cf21b015c75
  support: context_only
  accessed_at: '2026-12-28T10:10:38.439428Z'
- evidence_id: lys1-shuttle-growth
  kind: primary_source
  reference: PMID:28928432 PMC5605654, 41598_2017_11942_Fig3_HTML.jpg
  locator: Figure 3A and C, single and double deletions on glucose. Panel C, doubling
    times estimated from the bars.
  summary: Without added lysine, the doubling times were about 105 minutes for wild
    type, 110 for gpd1Δ, 105 for mdh3Δ and 245 for the double deletion. Adding lysine
    brought the double deletion to about 95 minutes. The caption reports three measurements
    and standard errors.
  snapshot_sha256: 85f02395fc6d132f6c4350171e597ab3cf110cb1876e5d24ff19f33131dcf930
  support: supports
  accessed_at: '2026-12-28T11:04:49.900866Z'
- evidence_id: lys1-shuttle-ratios
  kind: primary_source
  reference: PMID:28928432
  locator: Results, paragraph reporting Figure 4B, starting with changes in redox
    state. Compare the first four bars.
  summary: The cellular saccharopine to lysine ratios were 0.633 ± 0.03 for wild type,
    1.07 ± 0.05 for mdh3Δ, 1.51 ± 0.02 for gpd1Δ and 51.4 ± 1.98 for the double deletion,
    all in units of 10⁻³. The authors used this substrate to product ratio as an indirect
    measure of redox balance.
  snapshot_sha256: e7abf4105cdbb396e1dcc8162ea7b383a4c6f7fbb17b92f89f71fe97fa8ccdbc
  support: supports
  accessed_at: '2026-12-28T11:04:49.900866Z'
- evidence_id: lys1-shuttle-rescue
  kind: primary_source
  reference: PMID:28928432 PMC5605654, 41598_2017_11942_Fig4_HTML.jpg
  locator: Figure 4B, C and E. Compare the bottom bar in B, the GPD1-GFP row in C
    and the two lower bars in E.
  summary: With Gpd1-GFP the double deletion grew without added lysine and its saccharopine
    to lysine ratio fell to about 2–3 × 10⁻³. The last two bars in panel E concern
    loss of Pex3 or a C-terminal Lys1 tag. That panel has no Gpd1-GFP bar.
  snapshot_sha256: 89db62033a7bb5f4950093263d7dfe78c177eafcbfdf3bc65cfc32c4cd96e581
  support: supports
  accessed_at: '2026-12-28T11:04:49.900866Z'
- evidence_id: lys1-shuttle-tag
  kind: primary_source
  reference: PMID:28928432
  locator: Figure 3B, D and E and legend. CP denotes control plasmid. Compare Figure
    4B–C.
  summary: The legend specifies GFP tags on the plasmid-encoded Gpd1 proteins. Gpd1-GFP
    supported growth of the double mutant without supplied lysine. The control plasmid
    and K245A fusion gave poor growth. The localization images used the gpd1 single
    deletion.
  snapshot_sha256: e7abf4105cdbb396e1dcc8162ea7b383a4c6f7fbb17b92f89f71fe97fa8ccdbc
  support: supports
  accessed_at: '2026-12-28T11:04:49.900866Z'
- evidence_id: lys1-shuttle-background
  kind: primary_source
  reference: PMID:37759694
  locator: Methods, S. cerevisiae strains, and Figure 5B legend. Compare the complements
    listed for the spot test.
  summary: The authors assign the growth spot tests to BY4741 derivatives. They list
    DhPmp47, DhMdh3, DhGpd1-GFP and ScGpd1-GFP among the plasmid products. The oxidation
    and acylcarnitine measurements used other strain series.
  snapshot_sha256: 46abb534ad0116b43f5c7edde94584b27326680b6e2c3abf914011604012f0ed
  support: supports
  accessed_at: '2026-12-28T11:04:49.900866Z'
- evidence_id: lys1-shuttle-homologs
  kind: primary_source
  reference: PMID:37759694 PMC10526880.1, biomolecules-13-01294-g005.jpg
  locator: Section 3.5 and Figure 5B, right-hand panels on glucose with and without
    lysine. Compare the legend for the GFP tags.
  summary: The rows labeled with D. hansenii MDH3 or GPD1 showed improved growth without
    lysine in the S. cerevisiae double deletion. The S. cerevisiae GPD1 control also
    grew. Added lysine supported growth of the uncomplemented double deletion.
  snapshot_sha256: 2152e965b27338de569955172368ef60a9b5b54ad07406f736955336705dd775
  support: supports
  accessed_at: '2026-12-28T11:04:49.900866Z'
- evidence_id: lys1-shuttle-genotypes
  kind: primary_source
  reference: DOI:10.3390/biom13091294 biomolecules-13-01294-s001.zip
  locator: Table S2, pages 7–8 of biomolecules-2542382-supplementary.pdf, BY4741 rows
    for DhMDH3 and DhGPD1-GFP.
  summary: The genotype column lists both gpd1 and mdh3 disruptions for the BY4741
    derivatives with DhMDH3 or DhGPD1-GFP. The latter is a GFP fusion. These proteins
    come from D. hansenii.
  snapshot_sha256: a88510e33c228e42e43c9bbf13c53c9439226438b4b0bdac4e0323a89b73f377
  support: supports
  accessed_at: '2026-12-28T11:04:49.900866Z'
- evidence_id: lys1-shuttle-carrier
  kind: primary_source
  reference: PMID:37759694 PMC10526880.1, biomolecules-13-01294-g005.jpg
  locator: Section 3.5 and Figure 5B, left-hand panels. Compare the third and fourth
    rows without lysine and the corresponding rows with lysine.
  summary: The row labeled as the double deletion with DhPMP47 grew better without
    lysine than the row labeled as the double deletion alone. The first and fifth
    rows both carry the label WT + DhPMP47. The panel reports growth.
  snapshot_sha256: 2152e965b27338de569955172368ef60a9b5b54ad07406f736955336705dd775
  support: context_only
  accessed_at: '2026-12-28T11:04:49.900866Z'
- evidence_id: lys1-shuttle-ambiguity
  kind: primary_source
  reference: DOI:10.3390/biom13091294 biomolecules-13-01294-s001.zip
  locator: Table S2, pages 7–8, two BY4741 rows labeled as the gpd1 mdh3 double deletion
    with DhPMP47. Compare the strain and genotype columns.
  summary: The CTA1 promoter row lists both disruptions. The Tpi1 promoter row lists
    the gpd1 disruption and omits mdh3 from the genotype column despite the double-deletion
    label. The table does not resolve the precise strain used for the glucose panel.
  snapshot_sha256: a88510e33c228e42e43c9bbf13c53c9439226438b4b0bdac4e0323a89b73f377
  support: context_only
  accessed_at: '2026-12-28T11:04:49.900866Z'
- evidence_id: lys1-shuttle-direction
  kind: primary_source
  reference: PMID:37759694
  locator: Section 3.5, first paragraph, and Figure 5A, Lys1 and cofactor arrows.
  summary: The text calls the conversion of saccharopine to lysine a reduction. The
    diagram shows NAD⁺ entering the Lys1 step and NADH leaving it. It places Mdh3
    and Gpd1 on a proposed return path and depicts saccharopine entering the peroxisome
    without naming a carrier.
  snapshot_sha256: 46abb534ad0116b43f5c7edde94584b27326680b6e2c3abf914011604012f0ed
  support: context_only
  accessed_at: '2026-12-28T11:04:49.900866Z'
- evidence_id: lys1-shuttle-whole-cell
  kind: primary_source
  reference: PMID:28928432
  locator: Methods on saccharopine and lysine analysis. Figure 4B and Results comparing
    the four strains.
  summary: The study used HPLC-MS/MS on cell extracts. Dividing the reported double-deletion
    value 51.4 by 0.633 for wild type gives about 81.2. The reported ratios use the
    same units. The ratio cannot distinguish a rise in saccharopine from a fall in
    lysine or a combination of changes.
  snapshot_sha256: e7abf4105cdbb396e1dcc8162ea7b383a4c6f7fbb17b92f89f71fe97fa8ccdbc
  support: supports
  accessed_at: '2026-12-28T11:04:49.900866Z'
- evidence_id: lys1-shuttle-signal-control
  kind: primary_source
  reference: PMID:28928432 PMC5605654, Figure 3
  locator: Panels B, D and E. Compare the labels on the images with the legend.
  summary: Growth without lysine was poor with the targeting-signal deletion in B
    and with K245A in E. The two GFP reporters in D both show puncta in cells lacking
    Gpd1. Growth in the double deletion and protein localization in the single deletion
    were measured separately.
  snapshot_sha256: 85f02395fc6d132f6c4350171e597ab3cf110cb1876e5d24ff19f33131dcf930
  support: supports
  accessed_at: '2026-12-28T11:04:49.900866Z'
- evidence_id: lys1-shuttle-cleavage
  kind: primary_source
  reference: PMID:17002315 Europe PMC indexed abstract
  locator: 'MED record, #/resultList/result/0/abstractText, opening kinetic comparison.'
  summary: The tagged yeast enzyme binds NAD before saccharopine in the biosynthetic
    direction. NADH binds first in the opposite direction. Together with RHEA:12441
    this supports oxidative cleavage in the lysine pathway. The word reduction in
    section 3.5 of the 2023 paper is inconsistent with that cofactor direction.
  snapshot_sha256: a840b279cd8f13c62151384d0a2c4cca63bf8fa29d044071f1027c8af0877d50
  support: supports
  accessed_at: '2026-12-28T11:04:49.900866Z'
- evidence_id: lys1-shuttle-diagram
  kind: primary_source
  reference: PMID:37759694 PMC10526880.1, biomolecules-13-01294-g005.jpg
  locator: Figure 5A. Follow the arrows at Lys1 and the membrane boundary.
  summary: The drawing places saccharopine on both sides of the peroxisomal membrane
    and connects the Lys1 step to NAD regeneration. The arrows are a model. The spot
    assay in B does not trace transport of saccharopine or the route followed by a
    nicotinamide cofactor.
  snapshot_sha256: 2152e965b27338de569955172368ef60a9b5b54ad07406f736955336705dd775
  support: context_only
  accessed_at: '2026-12-28T11:04:49.900866Z'
- evidence_id: lys1-shuttle-design
  kind: primary_source
  reference: PMID:37759694
  locator: Methods on yeast backgrounds, sections 3.4–3.5 and the separate legends
    of Figures 4 and 5.
  summary: The Figure 4 legend specifies the CTA1 promoter for its complementation
    measurements. Figure 5 describes a glucose spot assay and lists the plasmid products.
    It does not identify which of the two DhPMP47 entries in Table S2 corresponds
    to its double-deletion row.
  snapshot_sha256: 46abb534ad0116b43f5c7edde94584b27326680b6e2c3abf914011604012f0ed
  support: context_only
  accessed_at: '2026-12-28T11:04:49.900866Z'
- evidence_id: lys1-shuttle-panel
  kind: primary_source
  reference: PMID:41683871 PMC12897880
  locator: Results on the organic acid and labeled metabolite mixtures, Figures 2
    and 3. Discussion of Odc1 and Odc2 and reference 22.
  summary: The study tested Crc1, Ctp1, Oac1, Pet9 and Yhm2 in frog oocytes. The reference
    to Odc1 and Odc2 cites the earlier reconstitution study. Yhm2 uptake of several
    amino acids in this system does not identify an exchange partner for 2-oxoadipate
    in yeast.
  snapshot_sha256: 788403f75e69ebccb665153e57481211fdf6d676c0e45f208bf5bed11d3e36f5
  support: context_only
  accessed_at: '2026-12-28T11:04:49.900866Z'
- evidence_id: lys1-shuttle-panel-substrates
  kind: primary_source
  reference: PMID:41683871 PMC12897880 ijms-27-01450-s001.zip
  locator: ijms-4113875-supplementary.pdf, Table S1 on page 4 and Table S4 on page
    6.
  summary: The defined mixture contains adipic acid and citric acid. The table lists
    neither 2-oxoadipate nor homocitrate. Adipate lacks the oxo group at carbon 2.
    The docking scores in Table S4 cannot supply a transport measurement for either
    missing substrate.
  snapshot_sha256: f17c6508f00be8118852f626990b2c5b70b8281a62fd60d34e52c2fe1541f401
  support: context_only
  accessed_at: '2026-12-28T11:04:49.900866Z'
- evidence_id: lys14-lys14gene
  kind: authority
  reference: Entrez:851598
  locator: Entrezgene, Gene-track, Gene-ref locus and locus-tag, SGD database cross-reference
    and source organism.
  summary: The S288C Gene record 851598 identifies LYS14 at YDR034C and links it to
    SGD:S000002441.
  snapshot_sha256: 884cb1fcb046e73536b65d48cb7100124a423e8b62d6627d13e8d50ecf2a135b
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-lys14protein
  kind: authority
  reference: UniProtKB:P40971
  locator: '#/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/18 and #/uniProtKBCrossReferences/21.'
  summary: Reviewed entry P40971 version 187 names LYS14 (YDR034C) in S288C and links
    GeneID 851598 and SGD:S000002441.
  snapshot_sha256: 282ef971148d39bdbd2c469ccdf711e69daad440b595da8a7c953564d9bbe248
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-lys1gene
  kind: authority
  reference: Entrez:854852
  locator: Entrezgene, Gene-track, Gene-ref locus and locus-tag, SGD database cross-reference
    and source organism.
  summary: The S288C Gene record 854852 identifies LYS1 at YIR034C and links it to
    SGD:S000001473.
  snapshot_sha256: a1855ddb079d0223762f01c19932abd2deb74e3c3144a1986c9f5af4faa4d02d
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-lys1protein
  kind: authority
  reference: UniProtKB:P38998
  locator: '#/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/26 and #/uniProtKBCrossReferences/29.'
  summary: Reviewed entry P38998 version 208 names LYS1 (YIR034C) in S288C and links
    GeneID 854852 and SGD:S000001473.
  snapshot_sha256: 6d986b1b222116fbceb8cee0064c33972f99283d9a782433442a44537e272c3b
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-lys9gene
  kind: authority
  reference: Entrez:855786
  locator: Entrezgene, Gene-track, Gene-ref locus and locus-tag, SGD database cross-reference
    and source organism.
  summary: The S288C Gene record 855786 identifies LYS9 at YNR050C and links it to
    SGD:S000005333.
  snapshot_sha256: 6fee140c1e781948f762f0f03d9d5c4a20d48ba6763e8436c916d01bc1836d26
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-lys9protein
  kind: authority
  reference: UniProtKB:P38999
  locator: '#/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/18 and #/uniProtKBCrossReferences/21.'
  summary: Reviewed entry P38999 version 195 names LYS9 (YNR050C) in S288C and links
    GeneID 855786 and SGD:S000005333.
  snapshot_sha256: b735fd9c1ff9469fece125a920b3b2a39777c4c4316de7416f624e9972c7e30a
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-lys2gene
  kind: authority
  reference: Entrez:852412
  locator: Entrezgene, Gene-track, Gene-ref locus and locus-tag, SGD database cross-reference
    and source organism.
  summary: The S288C Gene record 852412 identifies LYS2 at YBR115C and links it to
    SGD:S000000319.
  snapshot_sha256: 8187c1e8f2c1766af4a120288b0e3b4d2875a1702c159f4719c0d32181836435
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-lys2protein
  kind: authority
  reference: UniProtKB:P07702
  locator: '#/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/21 and #/uniProtKBCrossReferences/24.'
  summary: Reviewed entry P07702 version 222 names LYS2 (YBR115C) in S288C and links
    GeneID 852412 and SGD:S000000319.
  snapshot_sha256: 7bfa523196f08077badcbe567b350eac1e5b314b4f04fc77dc51f6d9600241a9
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-lys4gene
  kind: authority
  reference: Entrez:851820
  locator: Entrezgene, Gene-track, Gene-ref locus and locus-tag, SGD database cross-reference
    and source organism.
  summary: The S288C Gene record 851820 identifies LYS4 at YDR234W and links it to
    SGD:S000002642.
  snapshot_sha256: cc64b20bc791681da761e417640ad6fb0842420d85498f9aa7dc003e0dab6431
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-lys4protein
  kind: authority
  reference: UniProtKB:P49367
  locator: '#/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/18 and #/uniProtKBCrossReferences/21.'
  summary: Reviewed entry P49367 version 199 names LYS4 (YDR234W) in S288C and links
    GeneID 851820 and SGD:S000002642.
  snapshot_sha256: 87edf4bc1d5db361cd4b1d66599e88a03aa89da35124715788482f1d37a99b73
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-lys20gene
  kind: authority
  reference: Entrez:851346
  locator: Entrezgene, Gene-track, Gene-ref locus and locus-tag, SGD database cross-reference
    and source organism.
  summary: The S288C Gene record 851346 identifies LYS20 at YDL182W and links it to
    SGD:S000002341.
  snapshot_sha256: 0ab775a172bffce3c184a9ef77931acb87930aa3dd737dc2a53d298ad816974f
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-lys20protein
  kind: authority
  reference: UniProtKB:P48570
  locator: '#/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/18 and #/uniProtKBCrossReferences/21.'
  summary: Reviewed entry P48570 version 201 names LYS20 (YDL182W) in S288C and links
    GeneID 851346 and SGD:S000002341.
  snapshot_sha256: 4b44fe027de3924b968d6af1ddf7d8072be96f60926607ea83ee6855a1ad3069
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-lys21gene
  kind: authority
  reference: Entrez:851425
  locator: Entrezgene, Gene-track, Gene-ref locus and locus-tag, SGD database cross-reference
    and source organism.
  summary: The S288C Gene record 851425 identifies LYS21 at YDL131W and links it to
    SGD:S000002289.
  snapshot_sha256: 107d05b276bb1790d58a89eea88e5f2da36266f106ddf05d4081d69fcd5f40f1
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-lys21protein
  kind: authority
  reference: UniProtKB:Q12122
  locator: '#/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/17 and #/uniProtKBCrossReferences/20.'
  summary: Reviewed entry Q12122 version 205 names LYS21 (YDL131W) in S288C and links
    GeneID 851425 and SGD:S000002289.
  snapshot_sha256: 113b7d1a4351ecc8b4e054f4ce99a2a83101fa3088b9f7cca631f4c20e5aae5b
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-lys12gene
  kind: authority
  reference: Entrez:854714
  locator: Entrezgene, Gene-track, Gene-ref locus and locus-tag, SGD database cross-reference
    and source organism.
  summary: The S288C Gene record 854714 identifies LYS12 at YIL094C and links it to
    SGD:S000001356.
  snapshot_sha256: 44cd3af64b37ee40a6a7803b5a205ff862ac5775cbba69e2b8cad96fb7a67b2f
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-lys12protein
  kind: authority
  reference: UniProtKB:P40495
  locator: '#/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/17 and #/uniProtKBCrossReferences/20.'
  summary: Reviewed entry P40495 version 198 names LYS12 (YIL094C) in S288C and links
    GeneID 854714 and SGD:S000001356.
  snapshot_sha256: c8a1977c365723c0848cd4a650bbf7b9939c600312bdb293db57608e93a51348
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-pex12gene
  kind: authority
  reference: Entrez:855041
  locator: Entrezgene, Gene-track, Gene-ref locus and locus-tag, SGD database cross-reference
    and source organism.
  summary: The S288C Gene record 855041 identifies PEX12 at YMR026C and links it to
    SGD:S000004628.
  snapshot_sha256: 7681c576bce4f0451c9f8be29120acc04f1ad237bf5fa1da9f8bc035c7df39ec
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-pex12protein
  kind: authority
  reference: UniProtKB:Q04370
  locator: '#/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/18 and #/uniProtKBCrossReferences/21.'
  summary: Reviewed entry Q04370 version 186 names PEX12 (YMR026C) in S288C and links
    GeneID 855041 and SGD:S000004628.
  snapshot_sha256: ab557bcf0785c9d3f72a5affd6f84f2f58f50c37ff23c40f1d0ad2eefc0b0c77
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-segregation
  kind: primary_source
  reference: PMID:6429126
  locator: Abstract, complementation, tetrad analysis and biochemical phenotypes of
    AU363, 7305d and 8201-7A.
  summary: Three leaky auxotrophs formed a lys14 complementation group distinct from
    lys9. Both classes accumulated aminoadipate semialdehyde and showed little saccharopine
    reductase activity. The shared phenotype alone does not identify the structural
    gene.
  snapshot_sha256: 679f40796b482f21e3584ff1c1ddddd9d9603f41d39c02665e41e43159e0ba10
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-rescue
  kind: primary_source
  reference: PMID:3123231
  locator: Page 173, Table 2, entries 4–6 and the paragraph on reciprocal complementation.
  summary: In the lys14 strain 12T2a, multicopy LYS9 restored glutamate-forming activity
    and improved growth. LYS14 on pFR3 also restored activity. The authors report
    that pFR3 failed to complement a lys9 mutation. The untransformed 12T2a comparison
    included uracil.
  snapshot_sha256: 328efdeeb385aca4769e0e906a00ca2648b01516d6200b83745bc9f971a35519
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-northern
  kind: primary_source
  reference: PMID:3123231
  locator: Page 173, Figure 2A–D, lanes a, c, d and f, and interpretation of the LYS9
    hybridization signal.
  summary: The LYS9 transcript was much less abundant in lys14 strain 8903c than in
    wild type on minimal medium. LYS1 retained a strong signal in that mutant. The
    LYS1 signal was strong in lys9 cells grown with lysine and faint in lys9 lys14
    cells under the same supplementation.
  snapshot_sha256: 328efdeeb385aca4769e0e906a00ca2648b01516d6200b83745bc9f971a35519
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-pool
  kind: primary_source
  reference: PMID:3123231
  locator: Pages 172 and 174, semialdehyde pool assay and Table 3, rows 2, 4 and 8.
    Units are nmol per mg dry cells for the pool.
  summary: After subtracting the supernatant signal, the estimated intracellular semialdehyde
    pool was 11 in lys9 strain 8964a but below 2 in wild type and in lys2 lys9 strain
    8981a, all grown with lysine. This whole-cell assay does not locate the intermediate.
  snapshot_sha256: 328efdeeb385aca4769e0e906a00ca2648b01516d6200b83745bc9f971a35519
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-contrast
  kind: primary_source
  reference: PMID:3123231
  locator: Page 174, Table 3, rows 4, 7 and 8. Last column, lysine-forming specific
    activity in µmol per hour per mg protein.
  summary: With lysine present, lys9 cells gave 80 units of lysine-forming activity.
    The lys9 lys14 and lys2 lys9 double mutants each gave 2. The comparison connects
    the response to both LYS14 and the capacity to form the semialdehyde.
  snapshot_sha256: 328efdeeb385aca4769e0e906a00ca2648b01516d6200b83745bc9f971a35519
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-general
  kind: primary_source
  reference: PMID:3123231
  locator: Page 174, Table 3, rows 1, 5 and 6, and discussion of general amino acid
    control below the table.
  summary: Unsupplemented lys14 cells accumulated 68 nmol semialdehyde per mg dry
    cells and retained little glutamate-forming activity. Their lysine-forming activity
    exceeded wild type. The authors attribute the latter response to general amino
    acid control.
  snapshot_sha256: 328efdeeb385aca4769e0e906a00ca2648b01516d6200b83745bc9f971a35519
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-hybrid
  kind: primary_source
  reference: PMID:7935367
  locator: Abstract, sequence of LYS14, N-terminal deletion and heterologous operator
    assay.
  summary: The authors inferred a 790-residue activator. Deleting its N-terminal DNA-binding
    region abolished function. Fusing the remaining portion to a LexA DNA-binding
    domain supported activation at a LexA operator. The hybrid assay tests activation
    separately from native promoter recognition.
  snapshot_sha256: bdee1aea801cbe250601e748186a13069ac1f9003f7d74b88bb276bc4d96d66e
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-nuclear
  kind: primary_source
  reference: PMID:10975256
  locator: Abstract, localization of the Lys14–GFP fusion under conditions with and
    without LYS expression.
  summary: Lys14 fused to GFP localized to the nucleus even under conditions without
    LYS gene expression. Nuclear localization alone therefore does not establish transcriptional
    activation.
  snapshot_sha256: 9a852faa8dcde2fb348b1882bb9f6830b7638c61fb06ae97594b6aa25b1f2c7d
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-signal
  kind: primary_source
  reference: PMID:10975256
  locator: Abstract, effects of substitutions in the three basic motifs downstream
    of the zinc cluster.
  summary: Individual substitutions in each basic region partially impaired nuclear
    entry. Combined changes in all three regions excluded the reporter from the nucleus
    and impaired Lys14 function.
  snapshot_sha256: 9a852faa8dcde2fb348b1882bb9f6830b7638c61fb06ae97594b6aa25b1f2c7d
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-lys9sites
  kind: primary_source
  reference: PMID:9701810
  locator: Pages 153–154, Figure 1B, experiments 1–6, and text on LYS9 promoter deletions.
  summary: Removing either upstream region lowered expression measured as saccharopine
    dehydrogenase activity. Removing both caused a marked loss on all three media.
    The two individual deletions differed in their effects on minimal medium.
  snapshot_sha256: 1b3968c4f0035f2d425d80d69322321b735759eec2a65ecccc84902896e08692
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-pbb53
  kind: primary_source
  reference: PMID:9701810
  locator: Page 154, Figure 2, experiment 1, LYS9 promoter fragment in pBB53 and the
    legend for the strains and media.
  summary: In the hybrid CYC1–lacZ reporter with both LYS9 elements, the same high-lysine
    condition gave activities of 24 in the ura3 control, 4 in ura3 lys14 and 2890
    in ura3 lys9. The lys2 comparison used less lysine. The readout is reporter activity.
  snapshot_sha256: 1b3968c4f0035f2d425d80d69322321b735759eec2a65ecccc84902896e08692
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-lys1site
  kind: primary_source
  reference: PMID:9701810
  locator: Page 155, Figure 3A–B, experiments 1–5, LYS1 promoter insert and variants.
  summary: The LYS1 fragment in pBB58 gave reporter activities of 2990 on minimal
    medium and 142 with added lysine. Substitutions in the upstream element strongly
    impaired activation. The lys14 strain retained some expression, and altering the
    downstream motif left substantial activity.
  snapshot_sha256: 1b3968c4f0035f2d425d80d69322321b735759eec2a65ecccc84902896e08692
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-gst
  kind: primary_source
  reference: PMID:9701810
  locator: Pages 156–157, Figure 4A–C, lanes 1–6 and gel-shift methods for pLAF61,
    pME113 and pME114.
  summary: Extracts containing GST fused to full-length Lys14 or its zinc-cluster
    region shifted the LYS1 and LYS9 probes. The short fusion lost detectable binding
    after C169Y or removal of residues 156–186. The initial text says 148–247 for
    the short fragment. The figure and construct list say 149–247.
  snapshot_sha256: 1b3968c4f0035f2d425d80d69322321b735759eec2a65ecccc84902896e08692
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-gel
  kind: primary_source
  reference: PMID:9701810
  locator: Pages 157–159, Figure 5, lanes 1–10 and Discussion on coinducer dependence.
  summary: Added lysine did not abolish binding of the short GST fusion to either
    LYS9 element. Disrupting either of two core doublets in the second LYS9 element
    eliminated the shift. A change in the LYS1 element affected activation more strongly
    than binding. The authors leave direct coinducer binding unresolved.
  snapshot_sha256: 1b3968c4f0035f2d425d80d69322321b735759eec2a65ecccc84902896e08692
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-lys2motif
  kind: primary_source
  reference: PMID:12477798
  locator: Results on the promoter comparison in Figure 7 and Table 1, YBR115C.
  summary: The promoter analysis reports no predicted Lys14 site at LYS2. The microarray
    comparison gives a 1.57-fold increase in LYS2 RNA after PEX12 disruption. A motif
    search and a test of isolated promoter fragments have different scopes.
  snapshot_sha256: 7cc463ffad46102e1803f4b6521f22ae954664c03283ccf5afd60bf9afa92fbf
  support: context_only
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-lysfbr20
  kind: primary_source
  reference: PMID:10103047
  locator: Page 167, Table 2, strains 02858a-2 and 02895a-2. Compare Figure 2 and
    the description of the feedback-resistant alleles.
  summary: In strains lacking Lys21, adding lysine reduced glutamate-forming activity
    from 1.5 to 0.2 and lysine-forming activity from 5.3 to 1.4 with wild-type Lys20.
    With Lys20fbr2 the activities changed from 2.4 to 2.6 and from 14.3 to 13.6, respectively.
  snapshot_sha256: 5bbfe4b3b00e662b729312f4387ee59894824d80b6387f41700d12a9c7d8ef34
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-lysfbr21
  kind: primary_source
  reference: PMID:10103047
  locator: Page 167, Table 2, strains 02858a-1 and 02858d-3, with and without added
    lysine.
  summary: In strains lacking Lys20, adding lysine reduced glutamate-forming activity
    from 1.3 to 0.1 and lysine-forming activity from 3.5 to 0.7 with wild-type Lys21.
    With Lys21fbr the activities changed from 1.3 to 1.8 and from 7.7 to 10.0. The
    lys20 disruption markers differ.
  snapshot_sha256: 5bbfe4b3b00e662b729312f4387ee59894824d80b6387f41700d12a9c7d8ef34
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-inference
  kind: primary_source
  reference: PMID:10103047
  locator: Pages 168–169, interpretation of downstream enzyme activities and the sensitivity
    of the semialdehyde assay.
  summary: The authors propose that feedback inhibition limits the coinducer available
    to Lys14. Their assay was insufficiently sensitive to relate semialdehyde concentration
    directly to expression across the feedback-resistant strains.
  snapshot_sha256: 5bbfe4b3b00e662b729312f4387ee59894824d80b6387f41700d12a9c7d8ef34
  support: context_only
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-peroxmodel
  kind: primary_source
  reference: PMID:12477798
  locator: Data set 1, PEX12 disruption, and Discussion after the comparison of predicted
    promoter sites.
  summary: The authors propose that disrupted peroxisomal targeting raises the cytosolic
    availability of aminoadipate semialdehyde to Lys14 in the presence of lysine.
    The microarray analysis did not measure a compartment-specific pool or show movement
    of the intermediate.
  snapshot_sha256: 7cc463ffad46102e1803f4b6521f22ae954664c03283ccf5afd60bf9afa92fbf
  support: context_only
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-peroxgrowth
  kind: primary_source
  reference: PMID:12477798
  locator: Results on growth in lysine-deficient medium after the comparison of candidate
    targeting signals.
  summary: Growth in lysine-deficient medium slowed by at most 10% after disruption
    of PEX5 or PEX12. The PEX7 mutant grew like wild type. This comparison constrains
    dependency on intact peroxisomes without identifying the location of individual
    reactions.
  snapshot_sha256: 7cc463ffad46102e1803f4b6521f22ae954664c03283ccf5afd60bf9afa92fbf
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-pex3paper
  kind: primary_source
  reference: PMID:41612055
  locator: Pages 6–7 and 9, Figure 2c and e and discussion of PEX12 and PEX3 disruption.
  summary: The report includes Lys14 in its description of unchanged transcript and
    protein levels in acetate-grown pex3 cells. The authors distinguish this result
    from the proposed induction after PEX12 disruption. The underlying tables require
    separate checks of RNA and protein coverage.
  snapshot_sha256: c2407e25a3d41a610aab914663833ef903a0201cf757299911f40777a4fd9ee1
  support: context_only
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-pex3data
  kind: primary_source
  reference: DOI:10.15698/mic2025.02.842
  locator: Supplementary Table S1, S1b row 3661, S1c row 4216 and S1d row 4215. Compare
    YDR034C and P40971 with the protein identifiers in S1a.
  summary: For LYS14 the pex3 to wild-type RNA log₂ ratio is 0.0506221 with p = 0.648695.
    The corresponding protein value is blank. S1a row 2523 includes YDR034C-D, a different
    locus. These tables do not support a claim of unchanged Lys14 protein abundance.
  snapshot_sha256: c30cde9ad3e2307a0686a3614d26f9ad7d35b8bdfcadcd33d9a93282c5f7908d
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-pex3targets
  kind: primary_source
  reference: DOI:10.15698/mic2025.02.842
  locator: Supplementary Table S1, S1b rows 861, 1290, 2467, 3921, 4235, 4714 and
    4927. S1a rows 2549, 2936, 2959, 3034, 3626, 3715 and 3919.
  summary: In acetate-grown BY4741 and its pex3 derivative, the reported p values
    for LYS1, LYS2, LYS4, LYS9, LYS12, LYS20 and LYS21 exceed 0.05 at both RNA and
    protein levels. The comparison differs from the glucose-grown PEX12 disruption
    experiment in genotype and medium.
  snapshot_sha256: c30cde9ad3e2307a0686a3614d26f9ad7d35b8bdfcadcd33d9a93282c5f7908d
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-reporters
  kind: primary_source
  reference: PMID:9701810
  locator: Page 156, Table 1, column headers and footnotes a–c. Experimental procedures
    for pLAF91–93 and pLAF96–103.
  summary: Synthetic upstream elements replaced the CYC1 element in a lacZ reporter.
    The three columns give activity for 12T7c on minimal medium, 12T7c with high lysine
    and 12T2a (lys14) with less lysine. The supplemented strains cannot isolate a
    genotype effect at fixed lysine. Units are nmol substrate hydrolyzed per minute
    per mg protein.
  snapshot_sha256: 1b3968c4f0035f2d425d80d69322321b735759eec2a65ecccc84902896e08692
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-uaslys20
  kind: primary_source
  reference: PMID:9701810
  locator: Page 156, Table 1, LYS20 promoter rows and footnotes a–c.
  summary: The LYS20 element in pLAF91 gave reporter activities of 2060, 104 and 35
    in the three columns, respectively. The second element in pLAF92 gave 132, 29
    and 24.
  snapshot_sha256: 1b3968c4f0035f2d425d80d69322321b735759eec2a65ecccc84902896e08692
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-uaslys21
  kind: primary_source
  reference: PMID:9701810
  locator: Page 156, Table 1, LYS21 promoter rows and footnotes a–c.
  summary: The LYS21 element in pLAF93 gave reporter activities of 1600, 71 and 10
    in the three columns, respectively. The study tested one candidate element from
    this promoter.
  snapshot_sha256: 1b3968c4f0035f2d425d80d69322321b735759eec2a65ecccc84902896e08692
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-uaslys2
  kind: primary_source
  reference: PMID:9701810
  locator: Page 156, Table 1, LYS2 promoter rows and footnotes a–c.
  summary: The LYS2 element in pLAF97 gave reporter activities of 569, 60 and 24 in
    the three columns, respectively. The first and third elements in pLAF96 and pLAF98
    gave 161 and 21 on unsupplemented medium.
  snapshot_sha256: 1b3968c4f0035f2d425d80d69322321b735759eec2a65ecccc84902896e08692
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-uaslys4
  kind: primary_source
  reference: PMID:9701810
  locator: Page 156, Table 1, LYS4 promoter rows and footnotes a–c.
  summary: The LYS4 element in pLAF101 gave reporter activities of 558, 68 and 30
    in the three columns, respectively. None of the other four inserts in pLAF99,
    pLAF100, pLAF102 and pLAF103 exceeded 22 on unsupplemented medium.
  snapshot_sha256: 1b3968c4f0035f2d425d80d69322321b735759eec2a65ecccc84902896e08692
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-pexseries
  kind: primary_source
  reference: PMID:12477798
  locator: Methods, data set 1, and Results describing Figure 1 and Table 1. See the
    three comparison rows at the foot of Table 1.
  summary: The reanalysis compared a PEX12 disruption strain with BY4743 during growth
    in synthetic complete medium containing lysine and glucose. Five named LYS transcripts
    rose more than twofold. The changes for LYS21, LYS2 and LYS5 were 1.64-, 1.57-
    and 1.17-fold, respectively.
  snapshot_sha256: 7cc463ffad46102e1803f4b6521f22ae954664c03283ccf5afd60bf9afa92fbf
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-pexlys9
  kind: primary_source
  reference: PMID:12477798
  locator: Table 1, YNR050C row, and Table 2, LYS9 row in the PEX12 column.
  summary: In the glucose-grown PEX12 disruption strain, Table 1 reports 5.06 times
    as much LYS9 RNA as in the control. Table 2 gives 5.04 for the same comparison.
  snapshot_sha256: 7cc463ffad46102e1803f4b6521f22ae954664c03283ccf5afd60bf9afa92fbf
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-pexlys20
  kind: primary_source
  reference: PMID:12477798
  locator: Table 1, YDL182W row, and Table 2, LYS20 row in the PEX12 column.
  summary: In the glucose-grown PEX12 disruption strain, Table 1 reports 3.96 times
    as much LYS20 RNA as in the control. Table 2 reports the same factor.
  snapshot_sha256: 7cc463ffad46102e1803f4b6521f22ae954664c03283ccf5afd60bf9afa92fbf
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-pexlys4
  kind: primary_source
  reference: PMID:12477798
  locator: Table 1, YDR234W row, and Table 2, LYS4 row in the PEX12 column.
  summary: In the glucose-grown PEX12 disruption strain, Table 1 reports 2.99 times
    as much LYS4 RNA as in the control. Table 2 reports the same factor.
  snapshot_sha256: 7cc463ffad46102e1803f4b6521f22ae954664c03283ccf5afd60bf9afa92fbf
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-pexlys1
  kind: primary_source
  reference: PMID:12477798
  locator: Table 1, YIR034C row, and Table 2, LYS1 row in the PEX12 column.
  summary: In the glucose-grown PEX12 disruption strain, Table 1 reports 2.56 times
    as much LYS1 RNA as in the control. Table 2 reports the same factor.
  snapshot_sha256: 7cc463ffad46102e1803f4b6521f22ae954664c03283ccf5afd60bf9afa92fbf
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-pexlys12
  kind: primary_source
  reference: PMID:12477798
  locator: Table 1, YIL094C row, and Table 2, LYS12 row in the PEX12 column.
  summary: In the glucose-grown PEX12 disruption strain, Table 1 reports 2.47 times
    as much LYS12 RNA as in the control. Table 2 reports the same factor.
  snapshot_sha256: 7cc463ffad46102e1803f4b6521f22ae954664c03283ccf5afd60bf9afa92fbf
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-time-basis
  kind: primary_source
  reference: PMID:3123231
  locator: Pages 173–174, Table 2 and Table 3, headings over the enzyme activity columns.
    Compare the wild-type rows on minimal medium.
  summary: The activity units use minutes in Table 2 and hours in Table 3. Both tables
    give 17 for the wild-type lysine-forming activity on minimal medium. The tabulated
    values support comparisons within each table. Their absolute scales should be
    kept separate.
  snapshot_sha256: 328efdeeb385aca4769e0e906a00ca2648b01516d6200b83745bc9f971a35519
  support: context_only
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-strain
  kind: primary_source
  reference: DOI:10.15698/mic2025.02.842
  locator: Supplementary PDF, Table S3, first three rows. Compare the PEX3 deletion
    with the separate plasmid complement.
  summary: The study lists BY4741 as the wild type and a kanMX4 replacement of YDR329c
    in that background as the pex3 strain. The PEX3 complement is a separate entry.
  snapshot_sha256: c30cde9ad3e2307a0686a3614d26f9ad7d35b8bdfcadcd33d9a93282c5f7908d
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-series
  kind: primary_source
  reference: PMID:40012703
  locator: Methods, strains and growth conditions, whole-cell proteome and transcriptome
    harvest and dimethyl labeling.
  summary: The authors shifted glucose-grown cells twice into mineral medium with
    acetate and collected cells for both assays at an optical density of 0.5. They
    reversed the proteome labels for the second and third biological replicates.
  snapshot_sha256: 66713a79a455653711d7725f222224599cd4d359e6aa5f744ce485ed15c17b47
  support: supports
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-other-locus
  kind: primary_source
  reference: PMID:12477798
  locator: Table 2, YJL200C row and PEX12 column. Compare the five LYS genes enumerated
    in the Results for Figure 1.
  summary: The PEX12 column also reports a 2.74-fold change for YJL200C. The count
    of five concerns the LYS genes identified as a group in the Results. The additional
    RNA signal alone cannot locate a reaction or demonstrate activation by Lys14.
  snapshot_sha256: 7cc463ffad46102e1803f4b6521f22ae954664c03283ccf5afd60bf9afa92fbf
  support: context_only
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-recessive
  kind: primary_source
  reference: PMID:3131025
  locator: Europe PMC MED abstract, lys9 auxotrophs, diploid comparison and effect
    of increasing lysine.
  summary: The authors report higher levels of five biosynthetic enzymes in lys9 mutants
    than in isogenic controls. The effect was recessive and weakened at higher lysine.
    They proposed a possible repressor role. The phenotype alone cannot separate this
    hypothesis from regulation through an accumulating substrate.
  snapshot_sha256: ebda88d4b1e12a68b230fbb3df53efe12c4b06eff8ec1a4627387b3b3118bc48
  support: context_only
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-joint-supplement
  kind: primary_source
  reference: PMID:30102515
  locator: Results section 3.1 and Figure 1a–b legend. Dimethyl labeling experiment
    on glucose, three biological replicates per comparison.
  summary: The study compared BY4741 and W303 with and without arginine and lysine
    together. It reports lower abundance of seven proteins including Aco2 in both
    strains. The figure requires both the t test and Significance B to give p below
    0.05.
  snapshot_sha256: 13e47c4fe5cac4ba3bc57644950ef2170d181d7ff9ee2ef4bc5dc3d5da678adf
  support: context_only
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-by4741
  kind: primary_source
  reference: PMID:30102515 Table S-1
  locator: ac8b02557_si_002.xlsx, BY4741, rows 3, 7, 9–12 and 14, columns B–D and
    K–Q.
  summary: With arginine and lysine added, the protein ratios were 0.166 for Lys9
    and 0.331 for Lys1. Aco2, Lys20, Lys12, Lys4 and Lys2 also decreased. Each of
    these seven single-protein groups met both significance criteria.
  snapshot_sha256: 4f04ff56c3579ab03987819aa570390b218aa318b3cced1bf837a648c1bac83f
  support: context_only
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-lys21-threshold
  kind: primary_source
  reference: PMID:30102515 Table S-1
  locator: ac8b02557_si_002.xlsx, BY4741, row 159, YDL131W, columns K–Q.
  summary: The Lys21 group had a ratio of 0.612. Only Significance B met the threshold.
    The t test gave p = 0.157, so this row fails the joint criterion for the protein
    response.
  snapshot_sha256: 4f04ff56c3579ab03987819aa570390b218aa318b3cced1bf837a648c1bac83f
  support: context_only
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys14-w303
  kind: primary_source
  reference: PMID:30102515 Table S-2
  locator: ac8b02557_si_003.xlsx, W303, rows 3–8, columns B–D and K–Q. Identity check
    over rows 3–504.
  summary: Lys9 and Lys1 ratios were 0.139 and 0.278. Both passed the two thresholds,
    as did Lys20, Lys12, Lys4 and Lys2. No YJL200C or ACO2 entry was identifiable
    in the supplied W303 rows, so the Aco2 result in the text could not be verified
    from this table.
  snapshot_sha256: c39b6213c06b852cc0e1fb1c16b44f47ba6fceed6e2da6b3b6697e0c2d346f32
  support: context_only
  accessed_at: '2026-12-28T12:38:31.947377Z'
- evidence_id: lys-carbon-glucose
  kind: primary_source
  reference: PMID:11157958
  locator: Table 3, Lys156, Pro142, Leu158 and Val127. Results, section iii on acetyl-CoA
    compartmentation
  summary: In CEN.PK113-7D on [1-¹³C]glucose, subtracting Pro142 from Lys156 gave
    38.6% in batch and 31.7% in continuous culture for the acetyl-CoA C2 label. The
    corresponding Leu158 minus Val127 estimates were 39.9% and 33.0%. The authors
    reported no significant separation between the two estimates.
  snapshot_sha256: 899e64badf73562e0739cb9b8e349427bba85f314278a426ea6942fcfffd5041
  support: supports
  accessed_at: '2026-12-28T14:10:30.857248Z'
- evidence_id: lys-carbon-carbon
  kind: primary_source
  reference: PMID:11157958
  locator: Table 3, carbon assignments for Lys156 and Pro142
  summary: The authors assign carbons 2–5 of 2-oxoglutarate to both fragments. Lys156
    also contains the carbon from acetyl-CoA C2. The subtraction depends on this shared
    precursor assignment and cannot distinguish Lys20 from Lys21.
  snapshot_sha256: 899e64badf73562e0739cb9b8e349427bba85f314278a426ea6942fcfffd5041
  support: supports
  accessed_at: '2026-12-28T14:10:30.857248Z'
- evidence_id: lys-carbon-location
  kind: primary_source
  reference: PMID:11157958
  locator: Table 3, Lys156, Pro142, Leu158 and Val127. Results, section iii on acetyl-CoA
    compartmentation
  summary: The authors tentatively assigned the lysine estimate to the nucleus on
    the basis of earlier protein localization. They grouped it with cytosolic acetyl-CoA
    in the flux model. This convention does not locate homocitrate formation or track
    its movement.
  snapshot_sha256: 899e64badf73562e0739cb9b8e349427bba85f314278a426ea6942fcfffd5041
  support: context_only
  accessed_at: '2026-12-28T14:10:30.857248Z'
- evidence_id: lys-carbon-acetate
  kind: primary_source
  reference: PMID:12796305
  locator: Table 2, Lys156 and Pro142, footnotes b and c, reference 15 and p. 604
  summary: In CEN.PK113-7D the zero-acetate column reuses the glucose data of Gombert
    et al. With acetate carbon fractions of 0.04 and 0.46, the differences are 48.5
    − 18.8 = 29.7% and 75.6 − 58.3 = 17.3%. Only 20% of the acetate was labeled in
    the latter comparison. Neither percentage quantifies the contribution of an isoenzyme.
  snapshot_sha256: 1f5eedb28a9357abe389aade6d9051df109653077c4e5fb0e4379af62973fd85
  support: supports
  accessed_at: '2026-12-28T14:10:30.857248Z'
- evidence_id: lys-carbon-proxy
  kind: primary_source
  reference: PMID:12796305
  locator: Table 2, Glu143 and Glu230 at an acetate carbon fraction of 0.04, and pp.
    604 and 606
  summary: The mitochondrial comparison uses an average for glutamate carbons 3–5.
    Page 604 gives 4.3%, whereas the printed rows give (23.7 − 10.5) / 3 = 4.4%. This
    indirect estimate cannot resolve carbon 4 alone. Page 606 treats the lysine estimate
    as a joint cytoplasmic and nuclear signal.
  snapshot_sha256: 1f5eedb28a9357abe389aade6d9051df109653077c4e5fb0e4379af62973fd85
  support: supports
  accessed_at: '2026-12-28T14:10:30.857248Z'
- evidence_id: lys-carbon-map
  kind: primary_source
  reference: DOI:10.1016/j.meteno.2017.07.001
  locator: S. cerevisiae sheets in mmc6.xlsx, Sf, Sd and Sdmin, A131:C132, R130 and
    R131
  summary: Both overall carbon maps assign acetyl-CoA carbons 1 and 2 to lysine carbons
    1 and 2 and 2-oxoglutarate carbons 2–5 to lysine carbons 3–6. The model places
    2-oxoglutarate in mitochondria in both alternatives. It combines multiple steps
    into one equation.
  snapshot_sha256: 19adcae7143184f2d824ab9534f9c09f56a683194e39208f8392221d26fa70a6
  support: context_only
  accessed_at: '2026-12-28T14:10:30.857248Z'
- evidence_id: lys-carbon-loss
  kind: primary_source
  reference: DOI:10.1016/j.meteno.2017.07.001
  locator: S. cerevisiae sheets in mmc6.xlsx, Sf, Sd and Sdmin, A131:C132, carbon
    transition column
  summary: The overall model assigns the first carbon of 2-oxoglutarate to CO₂ and
    the remaining four to lysine. This is a carbon balance across the pathway. The
    model does not isolate the Lys12 reaction or measure its gas release.
  snapshot_sha256: 19adcae7143184f2d824ab9534f9c09f56a683194e39208f8392221d26fa70a6
  support: context_only
  accessed_at: '2026-12-28T14:10:30.857248Z'
- evidence_id: lys-carbon-lysine
  kind: primary_source
  reference: DOI:10.1016/j.meteno.2017.07.001
  locator: mmc6.xlsx, all three S. cerevisiae sheets, B211, B289:D301 and J250:L262
  summary: The measured distributions for lysine carbons 2–6 and 1–6 are identical
    inputs to all three fits. The unlabeled fractions are 0.11123 and 0.10919, respectively.
    Column J contains separate simulations. These are whole-pathway readouts and do
    not locate the Lys1 reaction.
  snapshot_sha256: 19adcae7143184f2d824ab9534f9c09f56a683194e39208f8392221d26fa70a6
  support: supports
  accessed_at: '2026-12-28T14:10:30.857248Z'
- evidence_id: lys-carbon-fit
  kind: primary_source
  reference: PMID:29188182
  locator: Localization constraints following Table 2 and the S. cerevisiae analysis
    of Figures 3 and 5
  summary: The authors fixed the acetyl contribution to lysine as cytosolic in Sd,
    citing Gombert et al. They found similar simulated labeling of mitochondrial and
    cytosolic precursors under the glucose conditions tested. This comparison cannot
    identify a homocitrate transport step.
  snapshot_sha256: 3c1fde379899919c395619023fbdf6400010c6b70203e95ef6fe5c52d0a49d4a
  support: context_only
  accessed_at: '2026-12-28T14:10:30.857248Z'
- evidence_id: lys-carbon-fixed
  kind: primary_source
  reference: DOI:10.1016/j.meteno.2017.07.001
  locator: mmc6.xlsx, S. cerevisiae sheets, A131:F132, substrate labels and basis
    column
  summary: The Sd sheet sets the cytosolic and mitochondrial acetyl-CoA contributions
    to 1 and 0. Sf and Sdmin leave the split variable. Neither equation represents
    a nuclear pool or a transfer to aconitase.
  snapshot_sha256: 19adcae7143184f2d824ab9534f9c09f56a683194e39208f8392221d26fa70a6
  support: context_only
  accessed_at: '2026-12-28T14:10:30.857248Z'
- evidence_id: lys-carbon-split
  kind: primary_source
  reference: DOI:10.1016/j.meteno.2017.07.001
  locator: Companion mmc5.xlsx, New yeast model, D1:F2 and A135:F136, R132 and R133.
    Compare Figure 3
  summary: The paired lysine equations draw 72.1% of their acetyl-CoA from the cytosolic
    pool in Sf, 100% in Sd and 51.3% in Sdmin. The two entries sum to one within each
    solution. The values depend on the constraints and do not partition activity between
    Lys20 and Lys21.
  snapshot_sha256: 2a00b3899d0ff9f3d1d573bb5e7003de0644fd9dab9f08168f492266ce77b031
  support: context_only
  accessed_at: '2026-12-28T14:10:30.857248Z'
- evidence_id: lys-carbon-LYS20
  kind: primary_source
  reference: PMID:29188182
  locator: Table 2, lysine biosynthesis, LYS20 row and following model constraints
  summary: For LYS20, the curated S. cerevisiae column lists a cytosolic location.
    Both programs predict cytosolic localization. The authors constrain the acetyl-CoA
    source for lysine as a whole. They did not measure the location of this protein.
  snapshot_sha256: 3c1fde379899919c395619023fbdf6400010c6b70203e95ef6fe5c52d0a49d4a
  support: context_only
  accessed_at: '2026-12-28T14:10:30.857248Z'
- evidence_id: lys-carbon-LYS21
  kind: primary_source
  reference: PMID:29188182
  locator: Table 2, lysine biosynthesis, LYS21 row and following model constraints
  summary: For LYS21, the curated S. cerevisiae column marks the location as uncertain.
    Both programs predict cytosolic localization. The authors constrain the acetyl-CoA
    source for lysine as a whole. They did not measure the location of this protein.
  snapshot_sha256: 3c1fde379899919c395619023fbdf6400010c6b70203e95ef6fe5c52d0a49d4a
  support: context_only
  accessed_at: '2026-12-28T14:10:30.857248Z'
- evidence_id: lys-carbon-fluxes
  kind: primary_source
  reference: PMID:29188182
  locator: Figure 3, S. cerevisiae, upper right and the ethanol and pentose phosphate
    branches. Compare mmc5.xlsx, D2:F2, I56:K56 and I22:K22.
  summary: The three sums of squared residuals are 26.9, 33.6 and 38.5. The ethanol
    fluxes are 1.199, 1.237 and 1.265. The pentose phosphate values are 0.050, 0.089
    and 0.122. All three sets match the same supplement.
  snapshot_sha256: 1ecebc733146dbf436944c83a04c2a6ade905cca83cad5e7bee3c956d925acf6
  support: supports
  accessed_at: '2026-12-28T14:10:30.857248Z'
- evidence_id: lys-carbon-figure
  kind: primary_source
  reference: PMID:29188182
  locator: Figure 5, top panel, acetyl-CoA, all three solutions.
  summary: The mitochondrial and cytosolic bars show similar simulated distributions
    for Sd and Sdmin. These are forward calculations of precursor labeling. The measured
    lysine distributions appear separately in the workbook.
  snapshot_sha256: 861b52b13e1b8bbf6b8c552b7b52b080dddc6c919d8ec08c00f5c1771ccbb8d6
  support: context_only
  accessed_at: '2026-12-28T14:10:30.857248Z'
- evidence_id: lys-carbon-matching
  kind: primary_source
  reference: PMID:12796305
  locator: Table 2, 0.04 acetate, Leu158 and Val127. Discussion on p. 606.
  summary: Applying the glucose paper’s subtraction to the acetate column gives 15.6
    − 6.3 = 9.3%. The acetate paper reports about 9.2% using a pyruvate comparison
    and treats the leucine result as intermediate. Its mitochondrial estimate uses
    glutamate.
  snapshot_sha256: 1f5eedb28a9357abe389aade6d9051df109653077c4e5fb0e4379af62973fd85
  support: context_only
  accessed_at: '2026-12-28T14:10:30.857248Z'
- evidence_id: lys-mdh2-identity
  kind: database
  reference: UniProtKB:P22133
  locator: '#/primaryAccession, #/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/21
    and #/sequence'
  summary: The reviewed S288C entry identifies MDH2 as YOL126C, cross-referenced to
    SGD:S000005486. The protein has 377 residues. Its name describes a cytoplasmic
    isozyme without restricting every copy to the cytosol.
  snapshot_sha256: 5a74f12ef880d59e3357b39e4f7ccdbd439e6bf8209d15dad79583799eda6ddd
  support: supports
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys-mdh2-enzyme
  kind: database
  reference: UniProtKB:P22133
  locator: '#/comments/1/reaction and #/uniProtKBCrossReferences/41'
  summary: The catalytic annotation links Mdh2 to RHEA:21432 through PROSITE rule
    PRU10004. The SGD cross-reference records a direct assay for NAD-dependent L-malate
    dehydrogenase activity. Neither annotation specifies the direction of flux in
    a peroxisome.
  snapshot_sha256: 5a74f12ef880d59e3357b39e4f7ccdbd439e6bf8209d15dad79583799eda6ddd
  support: context_only
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys-mdh2-early
  kind: primary_source
  reference: PMID:1986231
  locator: 'MED #/resultList/result/0/abstractText, purification and double disruption.'
  summary: The authors purified a major nonmitochondrial malate dehydrogenase from
    acetate-grown yeast and identified MDH2 by mutant complementation. Some activity
    persisted without MDH1 and MDH2. Whole-cell activity cannot identify the peroxisomal
    catalyst.
  snapshot_sha256: 3a84211122e749c751272bb6df489ef512dd5597e60b8bfa228ee4a6f13511cb
  support: context_only
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys-mdh2-skl
  kind: primary_source
  reference: PMID:7673155
  locator: 'MED #/resultList/result/0/abstractText, terminal deletion and activity.'
  summary: Fractionation placed Mdh3 in peroxisomes. Removal of its terminal Ser-Lys-Leu
    sequence shifted the enzyme to the cytosol. The mislocalized forms retained catalytic
    activity. Thus localization and activity can change independently.
  snapshot_sha256: 270077b4e2aa9d59adf9d4507476d3c8830843284901d71a387a3386565de513
  support: supports
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys-mdh2-peptide
  kind: primary_source
  reference: PMID:29568493
  locator: Methods on antibody design and Figure 4. Compare PMID 33177075, immunodetection.
  summary: Antibody 3 targets the first 14 residues of Mdh2. The terminal cysteine
    of the immunogen was added for conjugation. In oleate-grown cells the band persisted
    after deletion of MDH1 or MDH3 and disappeared after deletion of MDH2.
  snapshot_sha256: 9970355939bec241027fb58e9d3a47c9646cf303c80a9a5496b89066d2a09eb6
  support: supports
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys-mdh2-tagshift
  kind: primary_source
  reference: PMID:29568493
  locator: Figures 3 and 4, antibody 3, anti-mCherry and anti-GFP panels.
  summary: The Mdh2 signal shifted with a fluorescent tag on Mdh2. GFP fusions to
    Mdh1 and Mdh3 retained the lower Mdh2 band. These comparisons support detection
    of Mdh2 in cells that also contain the other isozymes.
  snapshot_sha256: 9970355939bec241027fb58e9d3a47c9646cf303c80a9a5496b89066d2a09eb6
  support: supports
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys-mdh2-epitope
  kind: database
  reference: UniProtKB:P22133
  locator: '#/sequence/value, residues 1–15'
  summary: The first 14 residues match the Mdh2 portion of the antibody 3 immunogen.
    Residue 15 of the reference sequence is lysine.
  snapshot_sha256: 5a74f12ef880d59e3357b39e4f7ccdbd439e6bf8209d15dad79583799eda6ddd
  support: supports
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys-mdh2-gradient
  kind: primary_source
  reference: PMID:33177075
  locator: Figure 3E, native Mdh2, Fox3 and Por1 rows. Methods on fractionation.
  summary: After oleate induction, untagged Mdh2 was detectable with Fox3 in dense
    fractions 3–5 of the control gradient. This Mdh2 signal was lost in the mdh3 deletion,
    although Fox3 still marked the fractions. The result supports dependence on Mdh3.
  snapshot_sha256: 6fae0417074abbb851d5ffc8cc74fbc3ebecf7e634469a2e06e8324e49a90853
  support: supports
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys-mdh2-light
  kind: primary_source
  reference: PMID:33177075
  locator: Figure 3E, light fractions. Compare the marker and reporter profiles in
    Figure 1C–D.
  summary: Most native Mdh2 signal remained in light fractions in control and mdh3
    deletion cells. The separate Mdh2–GFP experiment recovered protein in the supernatant
    and in light fractions near the cytosolic marker Pgk1.
  snapshot_sha256: 6fae0417074abbb851d5ffc8cc74fbc3ebecf7e634469a2e06e8324e49a90853
  support: supports
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys-mdh2-dual
  kind: primary_source
  reference: PMID:33177075
  locator: Figure 1A–B and legend, promoter and exposure controls.
  summary: N-terminal GFP–Mdh2 under the MDH2 promoter gave diffuse signal and puncta
    overlapping Pex3–mCherry in glucose and oleate. The glucose images used longer
    exposure. With a C-terminal tag the puncta disappeared in cells lacking Pex19.
  snapshot_sha256: 6fae0417074abbb851d5ffc8cc74fbc3ebecf7e634469a2e06e8324e49a90853
  support: supports
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys-mdh2-protection
  kind: primary_source
  reference: PMID:33177075
  locator: Figure 2A–B and legend, Mdh2–GFP, Fox3 and Por1.
  summary: A fraction of C-terminally tagged Mdh2 resisted protease until detergent
    was added. Carbonate extracted the reporter from the pellet. The data support
    an internal pool and allow association with the membrane on its matrix side.
  snapshot_sha256: 6fae0417074abbb851d5ffc8cc74fbc3ebecf7e634469a2e06e8324e49a90853
  support: supports
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys-mdh2-screen
  kind: primary_source
  reference: PMID:33177075
  locator: Figure 3B, control, pex3, pex7, pex5 and mdh3 deletion rows.
  summary: Loss of Pex5 or Mdh3 dispersed GFP–Mdh2 while Pnc1–mCherry retained puncta.
    Loss of Pex7 dispersed the Pnc1 marker but spared GFP–Mdh2 puncta. Loss of Pex3
    dispersed both reporters.
  snapshot_sha256: 6fae0417074abbb851d5ffc8cc74fbc3ebecf7e634469a2e06e8324e49a90853
  support: supports
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys-mdh2-pellet
  kind: primary_source
  reference: PMID:33177075
  locator: Figure 3C–D, organelle pellet and density gradients.
  summary: In cells lacking Pex5 or Mdh3, less GFP–Mdh2 was recovered with the organelles
    and the Fox3 peak. The protein remained detectable in the soluble fraction. These
    comparisons used the NOP1 promoter.
  snapshot_sha256: 6fae0417074abbb851d5ffc8cc74fbc3ebecf7e634469a2e06e8324e49a90853
  support: supports
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys-mdh2-screen-tag
  kind: primary_source
  reference: DOI:10.1242/jcs.244376
  locator: Table S2, rows 5 and 7–9, linked on supplement p. 5.
  summary: YMS2868 carries NOP1-driven GFP–Mdh2. YMS2873 and YMS2876 carry the reporter
    with a PEX5 or MDH3 deletion, respectively. YMS2928 lists the Pnc1–mCherry marker
    with the N-terminal Mdh2 fusion.
  snapshot_sha256: 8f0e34f9477d7b2fb9e797dcced4feeb91275c65d5cf2b648caab5e28ff2f281
  support: supports
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys-mdh2-induction
  kind: primary_source
  reference: PMID:33177075
  locator: Figure 4A, 0, 140 and 330 minutes after galactose addition.
  summary: Mdh2–mCherry formed puncta as GAL1-driven GFP–Mdh3 accumulated. The change
    supports targeting by Mdh3. The carbon source also changed in this experiment.
  snapshot_sha256: 6fae0417074abbb851d5ffc8cc74fbc3ebecf7e634469a2e06e8324e49a90853
  support: supports
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys-mdh2-switch
  kind: primary_source
  reference: PMID:33177075
  locator: Figure 4B–C, Mdh3 tag placement and enhanced targeting signal.
  summary: Puncta were lost with GFP at the Mdh3 C terminus and reappeared when Mdh2–mCherry
    carried an enhanced type 1 targeting signal. The N-terminal and C-terminal Mdh3
    constructs in panel B also differ in promoter.
  snapshot_sha256: 6fae0417074abbb851d5ffc8cc74fbc3ebecf7e634469a2e06e8324e49a90853
  support: supports
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys-mdh2-pair
  kind: primary_source
  reference: PMID:33177075
  locator: Figure 4D–E and Methods on the PJ69-4A two-hybrid assay.
  summary: The Mdh3 binding-domain fusion gave a stronger reporter signal with the
    Mdh2 activation-domain fusion than the reverse pairing. The assay supports association.
    The modeled dimer does not determine the stoichiometry of the imported assembly.
  snapshot_sha256: 6fae0417074abbb851d5ffc8cc74fbc3ebecf7e634469a2e06e8324e49a90853
  support: supports
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys-mdh2-site
  kind: database
  reference: UniProtKB:P32419
  locator: '#/features, active site at position 187, and #/sequence/value'
  summary: The S288C reference sequence has histidine at the annotated active site
    at position 187 and ends in Ser-Lys-Leu. This comparison checks the two distinct
    regions altered in the targeting experiments.
  snapshot_sha256: 188495637343b0c0c7665e9a52f483057ab70f9d45d526560ab1382f9c1c92bd
  support: context_only
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys-mdh2-variant
  kind: primary_source
  reference: DOI:10.1242/jcs.244376
  locator: Figure S2A–B on p. 3 and legend on p. 4. Compare Methods on colocalization
    in PMID 33177075.
  summary: Over 90% of scored mCherry–Mdh3 puncta overlapped the Mdh2 reporter for
    both full-length Mdh3 and H187A. With the type 2 signal and deletion of the terminal
    SKL the bar was below 20%. The denominator was 200 Mdh3 puncta per strain over
    two repeats.
  snapshot_sha256: 8f0e34f9477d7b2fb9e797dcced4feeb91275c65d5cf2b648caab5e28ff2f281
  support: supports
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys-mdh2-variant-id
  kind: primary_source
  reference: DOI:10.1242/jcs.244376
  locator: Table S3, rows 14–16, linked on supplement p. 5.
  summary: Plasmids pLDC36, pLDC39 and pLDC53 encode the full-length, targeting-signal
    replacement and H187A forms of mCherry–Mdh3. The table describes H187A as inactive.
    The colocalization assay did not measure turnover.
  snapshot_sha256: 8f0e34f9477d7b2fb9e797dcced4feeb91275c65d5cf2b648caab5e28ff2f281
  support: supports
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys-mdh2-orientation
  kind: primary_source
  reference: DOI:10.1242/jcs.244376
  locator: Figure S2A labels, S2B axis and legend, pp. 3–4. Compare PMID 33177075,
    colocalization methods.
  summary: The panel labels and Methods specify Mdh2–GFP. The opening of the S2A legend
    instead names GFP–Mdh2. The comparison supports targeting of a GFP fusion without
    resolving the tagged terminus.
  snapshot_sha256: 8f0e34f9477d7b2fb9e797dcced4feeb91275c65d5cf2b648caab5e28ff2f281
  support: context_only
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys-mdh2-direction
  kind: primary_source
  reference: PMID:33177075
  locator: Discussion on Mdh2 and NAD recycling after Figure 5. Compare Figure 5B.
  summary: The authors propose that peroxisomal Mdh2 could reduce oxaloacetate to
    regenerate NAD during fatty acid oxidation. Figure 5B shows malate oxidation for
    the glyoxylate cycle. The two proposals use opposite directions. Neither establishes
    flux during lysine synthesis.
  snapshot_sha256: 6fae0417074abbb851d5ffc8cc74fbc3ebecf7e634469a2e06e8324e49a90853
  support: context_only
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys-mdh2-link
  kind: primary_source
  reference: PMID:33177075
  locator: Figure 3E, native Mdh2 in mdh3 deletion cells, and Discussion on NAD recycling.
  summary: Deleting MDH3 also displaced the peroxisomal pool of Mdh2 after oleate
    induction. A phenotype after loss of MDH3 need not reflect the loss of Mdh3 catalysis
    alone. The localization experiment did not test the glucose-grown lysine mutants.
  snapshot_sha256: 6fae0417074abbb851d5ffc8cc74fbc3ebecf7e634469a2e06e8324e49a90853
  support: context_only
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys-mdh2-chem
  kind: database
  reference: RHEA:21434
  locator: Rhea release 142, rh:21432 rh:directionalReaction rh:21434 and the substrate
    and product sides of rh:21434.
  summary: The reductive direction of the malate dehydrogenase reaction consumes oxaloacetate,
    NADH and a proton and produces (S)-malate and NAD. The chemical direction alone
    does not specify an isozyme.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: context_only
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys-mdh2-dense
  kind: primary_source
  reference: PMID:33177075
  locator: Figure 3E, untagged Mdh2 and Fox3 blots, fractions 3–5 and 21–26, both
    gradients.
  summary: The strongest dense Mdh2 band in the control is near fraction 3. Fox3 still
    peaks in the dense region after MDH3 deletion. Both gradients show strong Mdh2
    signal across light fractions 21–26. The loss of the dense band is selective.
  snapshot_sha256: 10d702a839626af8acffa140f55d6e86844bcc20ad319f2bac08b5dd11e58145
  support: supports
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys-mdh2-ab-deletion
  kind: primary_source
  reference: PMID:29568493
  locator: Figure 3, antibody 3 blot and actin loading control. Compare the oleate
    and glucose controls with the mdh2 deletion.
  summary: The marked Mdh2 band appears in the oleate control. It is undetectable
    in the mdh2 deletion and the glucose control under these conditions. A negative
    signal in glucose does not exclude a smaller pool.
  snapshot_sha256: 1e0a399b3f9aab112bebebc6e93ae7ea6a9372ba9302a87d5ba2a6bc95ac1dc4
  support: supports
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys-mdh2-ab-gfp
  kind: primary_source
  reference: PMID:29568493
  locator: Figure 4, antibody 3 and anti-GFP blots. Compare the three deletions and
    the three fluorescent fusions.
  summary: Only the Mdh2 fusion shifts the antibody 3 band. The unshifted band is
    retained with MDH1 or MDH3 deleted. This distinguishes Mdh2 from the other two
    isozymes that could enter the organelle fractions.
  snapshot_sha256: f3c9582ca0109ba7d7f7785e621728d75dd0bf397ff9cba1efee147553031918
  support: supports
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys-mdh2-backgrounds
  kind: primary_source
  reference: DOI:10.1242/jcs.244376
  locator: Table S2, TableS2.xlsx, rows 3, 5–8, 16, 21 and 22. Compare the strain
    description in Methods.
  summary: Row 3 labels a control S288C. The list distinguishes YMS3161 lacking MDH3
    from YMS2876 with the deletion and a fusion. YMS3991 uses the MDH2 promoter. The
    two-hybrid strain is PJ69-4A. The general BY4741 description does not assign every
    experiment to a single background.
  snapshot_sha256: fae57be35b845338ee373fd871c06280e206ec50bdde240cb43b5cadf10e85b0
  support: context_only
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys-mdh2-plasmids
  kind: primary_source
  reference: DOI:10.1242/jcs.244376
  locator: Table S3, TableS3.xlsx, rows 10–16, plasmid names, fusion descriptions
    and uses.
  summary: Rows 10–13 assign the two activation-domain and two binding-domain fusions.
    Rows 14–16 assign the mCherry constructs. In row 16 pLDC53 retains the type 1
    targeting signal despite the H187A change. Its entry describes intended use in
    an import test.
  snapshot_sha256: aaaffa71a8efac31d4fcd271fc52c9f961dbc7eb27b7344feecccfff1edb87ea
  support: supports
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys-mdh2-reciprocal
  kind: primary_source
  reference: PMID:33177075
  locator: Figure 4E, reciprocal combinations and the empty-domain controls.
  summary: The Mdh3 binding-domain and Mdh2 activation-domain combination stands out
    above the control signal. The reciprocal combination is weak and some background
    is visible. The two orientations do not give equally strong evidence for association.
  snapshot_sha256: 873f4b7d871dc00d1d74ee03a2a1a83195782e18bbf2db61ddd13c397a5036aa
  support: supports
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys-mdh2-schematic
  kind: primary_source
  reference: PMID:33177075
  locator: Figure 5B, peroxisomal malate and oxaloacetate in the proposed glyoxylate
    cycle.
  summary: The diagram routes malate toward oxaloacetate. Using Mdh2 to oxidize NADH
    would require the reverse reaction. The drawing supplies no measurement of either
    flux during lysine synthesis.
  snapshot_sha256: dea9e2904daf5a64ed1379bc099ead35f3d7ccde32bb7b2707bed8bec20bdd57
  support: context_only
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys-mdh2-sequence
  kind: database
  reference: DOI:10.2210/pdb5zi4/pdb
  locator: PDB 5ZI4, SOURCE, DBREF1, DBREF2, SEQADV and SEQRES, chains A and B. Compare
    UniProtKB:P32419.
  summary: The structure deposit names MDH3 and SCKG_0552, expression in Escherichia
    coli and accession A0A250W9L1. After removal of the expression-tag Gly and Ser,
    all 343 residues of each chain match P32419. Sequence agreement allows the His187
    comparison without establishing strain identity.
  snapshot_sha256: d772d29432f92f5fa3aee2112c05e6ba48da8094e9fc1d7dcfd771b7f063eb15
  support: context_only
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys-mdh2-contacts
  kind: database
  reference: DOI:10.2210/pdb5zi4/pdb
  locator: PDB 5ZI4, REMARK 2 and coordinates for His187 NE2, oxaloacetate 401 O3
    and NAD 402 O7N, chains A and B.
  summary: In the 2.10 Å model the distances from His187 NE2 to oxaloacetate O3 are
    2.882 and 2.576 Å in A and B. The corresponding distances to NAD O7N are 2.787
    and 3.172 Å. The deposited histidine lies near both ligands. These distances do
    not quantify residual activity of H187A.
  snapshot_sha256: d772d29432f92f5fa3aee2112c05e6ba48da8094e9fc1d7dcfd771b7f063eb15
  support: context_only
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys-mdh2-glucose
  kind: primary_source
  reference: PMID:28928432
  locator: Results on glucose growth and saccharopine, Figures 3 and 4B. Compare the
    Gpd1 K245A localization and growth controls with the double deletion.
  summary: The cellular saccharopine to lysine ratio rose about 81.2-fold in the double
    deletion (51.4 divided by 0.633). Gpd1 K245A–GFP produced puncta in the single
    deletion but failed to restore growth in the double deletion. These outcomes cannot
    establish Mdh2 localization or its contribution to NAD regeneration in those cells.
  snapshot_sha256: e7abf4105cdbb396e1dcc8162ea7b383a4c6f7fbb17b92f89f71fe97fa8ccdbc
  support: context_only
  accessed_at: '2026-12-28T15:29:49.215166Z'
- evidence_id: lys14-response-design
  reference: PMID:32181581
  kind: primary_source
  locator: Results, description of the IDEA experiments and Table EV1. Methods, strain
    construction and microarray analysis.
  summary: The investigators inserted a synthetic promoter upstream of the coding
    sequence. They measured RNA after induction with β-estradiol. The processed dataset
    removes the common response to the induction system and sets time courses that
    fail the noise filter to zero. RNA changes can include indirect effects.
  snapshot_sha256: 89963f19d846157db7f3146d4a91ea47666e03c912c824d6804703928602259f
  accessed_at: '2026-12-28T18:39:22.522082Z'
  support: context_only
- evidence_id: lys14-response-driver
  reference: DOI:10.15252/msb.20199174
  kind: primary_source
  locator: Dataset EV1, row 2112, AAA–AAH. LYS14_SMY2083, P_ZEV series.
  summary: In SMY2083 the processed LYS14 log2 change was 0 at baseline, 4.46 at 5
    minutes and 6.66 at 10 minutes. It remained above 6 at the later observations
    through 90 minutes. The series measures induction of LYS14 RNA. It does not measure
    promoter occupancy by the protein.
  snapshot_sha256: 3e24a7dd82dda3c0d2e71312619584225dc6af1d622dacfa9451d0f082db3ec6
  accessed_at: '2026-12-28T18:39:22.522082Z'
  support: supports
- evidence_id: lys14-response-deletion
  reference: PMID:24766815
  kind: primary_source
  locator: GSE42526, final matrix, M and p-value for lys14-del-1-a and lys14-del-1-b,
    SCAB001039. Compare GPL11232 and GSM1106472–73.
  summary: The BY4742 deletion series used two cultures with the dye labels swapped
    against a common reference. The final lys14 deletion contrast gives M = −1.861
    for LYS14. It belongs to the group with at most three significant expression changes
    under the study criteria. The matrix reports individual probe statistics.
  snapshot_sha256: a8a94f4e637bce1843ccade63a7a9c7ac44bd23853ba282f61061dcd5b8f22fe
  accessed_at: '2026-12-28T18:39:22.522082Z'
  support: context_only
- evidence_id: lys14-response-background
  reference: PMID:24034837
  kind: primary_source
  locator: Table 1 on page 5740. Experimental procedures, strains and culture conditions
    on page 5745.
  summary: The comparison used BY4741 and isogenic single deletions. The reference
    and the lys14, lys20 and lys21 deletion strains in Table 1 carry pRS426. The authors
    assayed cells growing exponentially in glucose minimal medium.
  snapshot_sha256: c4218f6faf9c150f81c211d405b3beda483639c72520c71ecd8ca4840309d8ee
  accessed_at: '2026-12-28T18:39:22.522082Z'
  support: context_only
- evidence_id: lys14-response-hcs
  reference: PMID:24034837
  kind: primary_source
  locator: Page 5741, Table 2, Lys20 + Lys21 row and column labels.
  summary: Mean combined homocitrate synthase activity was 10 ± 1 in wild type, 7
    ± 1 in the lys21 deletion and 5 ± 0.4 in the lys14 deletion, in nmol/min/mg protein.
    The table reports standard deviations and has no lys20 deletion column. The combined
    assay does not assign the response to either promoter.
  snapshot_sha256: c4218f6faf9c150f81c211d405b3beda483639c72520c71ecd8ca4840309d8ee
  accessed_at: '2026-12-28T18:39:22.522082Z'
  support: supports
- evidence_id: lys14-response-pools
  reference: PMID:24034837
  kind: primary_source
  locator: Page 5741, Table 3, Lysfree, Lysprot and total lysine flux columns. Results
    on page 5742.
  summary: Free lysine averaged 29, 10 and 20 nmol per 10⁸ cells in wild type, the
    lys20 deletion and the lys21 deletion, respectively. Protein lysine and growth
    rates did not differ significantly from wild type in these mutants. Total lysine
    flux estimates were 250, 242 and 248 nmol per 10⁸ cells per hour.
  snapshot_sha256: c4218f6faf9c150f81c211d405b3beda483639c72520c71ecd8ca4840309d8ee
  accessed_at: '2026-12-28T18:39:22.522082Z'
  support: supports
- evidence_id: lys14-response-lys9
  reference: PMID:24034837
  kind: primary_source
  locator: Page 5741, Table 2, WT and lys14 deletion, Lys9 row and footnote a.
  summary: Mean saccharopine reductase activity was 49 ± 3 in wild type and 6 ± 0.5
    in the lys14 deletion, in nmol/min/mg protein. The table reports standard deviations
    and P < 0.005 for this difference. This assay measures extract activity.
  snapshot_sha256: c4218f6faf9c150f81c211d405b3beda483639c72520c71ecd8ca4840309d8ee
  accessed_at: '2026-12-28T18:39:22.522082Z'
  support: supports
- evidence_id: lys14-response-lys1
  reference: PMID:24034837
  kind: primary_source
  locator: Page 5741, Table 2, WT and lys14 deletion, Lys1 row.
  summary: The Lys1 activities were 93 ± 8 in wild type and 94 ± 18 in the lys14 deletion,
    in nmol/min/mg protein. These are means and standard deviations. The table marks
    no significant difference for this comparison.
  snapshot_sha256: c4218f6faf9c150f81c211d405b3beda483639c72520c71ecd8ca4840309d8ee
  accessed_at: '2026-12-28T18:39:22.522082Z'
  support: supports
- evidence_id: lys14-response-lys2
  reference: PMID:24034837
  kind: primary_source
  locator: Page 5741, Table 2, WT and lys14 deletion, Lys2 row and footnote d.
  summary: Mean Lys2 activity fell from 2.7 ± 0.3 to 2.1 ± 0.4 nmol/min/mg protein
    in the lys14 deletion. The table gives standard deviations and P < 0.01. The activity
    difference cannot establish which promoter sequence mediates regulation.
  snapshot_sha256: c4218f6faf9c150f81c211d405b3beda483639c72520c71ecd8ca4840309d8ee
  accessed_at: '2026-12-28T18:39:22.522082Z'
  support: supports
- evidence_id: lys14-response-homocitrate
  reference: PMID:24034837
  kind: primary_source
  locator: Figure 1 on page 5738 and the definition of the Lys branch on page 5739.
  summary: The diagram places Lys20 and Lys21 in the nucleus and shows homocitrate
    entering mitochondria through an unnamed carrier. The analysis assumes that nuclear
    and cytosolic concentrations are equal. It does not measure homocitrate movement
    or resolve the separate aconitase step.
  snapshot_sha256: c4218f6faf9c150f81c211d405b3beda483639c72520c71ecd8ca4840309d8ee
  accessed_at: '2026-12-28T18:39:22.522082Z'
  support: context_only
- evidence_id: lys14-response-transport
  reference: PMID:24034837
  kind: primary_source
  locator: Page 5738, Figure 1, Odc1 and α-AAAT arrows. Page 5739, definition of the
    2-oxoglutarate supply branch.
  summary: The diagram shows Odc1 exchanging mitochondrial 2-oxoadipate for cytosolic
    2-oxoglutarate, followed by cytosolic transamination. The authors assume rapid
    equilibration of 2-oxoglutarate across compartments and use a whole-cell pool.
    The model does not test the exchange partner or locate transamination.
  snapshot_sha256: c4218f6faf9c150f81c211d405b3beda483639c72520c71ecd8ca4840309d8ee
  accessed_at: '2026-12-28T18:39:22.522082Z'
  support: context_only
- evidence_id: lys14-response-supply
  reference: PMID:24034837
  kind: primary_source
  locator: Table 3 and Figure 4A, including the exclusion stated on page 5743. Table
    4 and Discussion on page 5744.
  summary: The authors estimate a flux control coefficient of 1.1 for the entire 2-oxoglutarate
    supply branch and 0.41 for the lysine branch. They excluded the lys20 deletion
    from the supply elasticity fit. The analysis groups enzymes and transporters and
    cannot assign control to an individual carrier or synthase.
  snapshot_sha256: c4218f6faf9c150f81c211d405b3beda483639c72520c71ecd8ca4840309d8ee
  accessed_at: '2026-12-28T18:39:22.522082Z'
  support: context_only
- evidence_id: lys14-response-supply-pools
  reference: PMID:24034837
  kind: primary_source
  locator: Page 5741, Table 3, WT and lys14 deletion, 2-OG and Lysfree columns.
  summary: The lys14 deletion had more intracellular 2-oxoglutarate than wild type
    (1.97 versus 0.89 nmol per 10⁸ cells) and less free lysine (4 versus 29 nmol per
    10⁸ cells). These whole-cell pools do not measure substrate availability at either
    synthase.
  snapshot_sha256: c4218f6faf9c150f81c211d405b3beda483639c72520c71ecd8ca4840309d8ee
  accessed_at: '2026-12-28T18:39:22.522082Z'
  support: context_only
- evidence_id: lys14-response-lys1-induction
  reference: DOI:10.15252/msb.20199174
  kind: primary_source
  locator: Dataset EV1, row 2110, columns AAA–AAH, LYS14_SMY2083, P_ZEV series. Compare
    LYS14 in row 2112.
  summary: After LYS14 induction the processed log2 changes for LYS1 were 0.17, 3.80,
    4.80 and 4.52 at 5, 15, 20 and 30 minutes, respectively. By 90 minutes the value
    was 1.70. Each value is relative to the start of this series.
  snapshot_sha256: 3e24a7dd82dda3c0d2e71312619584225dc6af1d622dacfa9451d0f082db3ec6
  accessed_at: '2026-12-28T18:39:22.522082Z'
  support: supports
- evidence_id: lys14-response-lys1-loss
  reference: PMID:24766815
  kind: primary_source
  locator: GSE42526, final matrix, row 2997 including the header. Columns 1084 and
    1085, lys14-del-1-a and lys14-del-1-b. GPL11232 probe SCAB003073.
  summary: The LYS1 probe for YIR034C has M = 0.387 in the lys14 deletion contrast.
    The reported p-value is 1.19552e-09. The reported contrast is relative to wild
    type in BY4742. This comparison uses a different strain and experimental design
    from the induction series.
  snapshot_sha256: a8a94f4e637bce1843ccade63a7a9c7ac44bd23853ba282f61061dcd5b8f22fe
  accessed_at: '2026-12-28T18:39:22.522082Z'
  support: supports
- evidence_id: lys14-response-lys9-induction
  reference: DOI:10.15252/msb.20199174
  kind: primary_source
  locator: Dataset EV1, row 2118, columns AAA–AAH, LYS14_SMY2083, P_ZEV series. Compare
    LYS14 in row 2112.
  summary: After LYS14 induction the processed log2 changes for LYS9 were 0.05, 4.52,
    5.95 and 7.11 at 5, 15, 20 and 30 minutes, respectively. By 90 minutes the value
    was 3.67. Each value is relative to the start of this series.
  snapshot_sha256: 3e24a7dd82dda3c0d2e71312619584225dc6af1d622dacfa9451d0f082db3ec6
  accessed_at: '2026-12-28T18:39:22.522082Z'
  support: supports
- evidence_id: lys14-response-lys9-loss
  reference: PMID:24766815
  kind: primary_source
  locator: GSE42526, final matrix, row 5104 including the header. Columns 1084 and
    1085, lys14-del-1-a and lys14-del-1-b. GPL11232 probe SCAB005250.
  summary: The LYS9 probe for YNR050C has M = -0.942 in the lys14 deletion contrast.
    The p-value field reads 0 at the reported precision. The reported contrast is
    relative to wild type in BY4742. This comparison uses a different strain and experimental
    design from the induction series.
  snapshot_sha256: a8a94f4e637bce1843ccade63a7a9c7ac44bd23853ba282f61061dcd5b8f22fe
  accessed_at: '2026-12-28T18:39:22.522082Z'
  support: supports
- evidence_id: lys14-response-lys2-induction
  reference: DOI:10.15252/msb.20199174
  kind: primary_source
  locator: Dataset EV1, row 2113, columns AAA–AAH, LYS14_SMY2083, P_ZEV series. Compare
    LYS14 in row 2112.
  summary: After LYS14 induction the processed log2 changes for LYS2 were 0.00, 2.79,
    3.86 and 3.84 at 5, 15, 20 and 30 minutes, respectively. By 90 minutes the value
    was 1.27. Each value is relative to the start of this series.
  snapshot_sha256: 3e24a7dd82dda3c0d2e71312619584225dc6af1d622dacfa9451d0f082db3ec6
  accessed_at: '2026-12-28T18:39:22.522082Z'
  support: supports
- evidence_id: lys14-response-lys4-induction
  reference: DOI:10.15252/msb.20199174
  kind: primary_source
  locator: Dataset EV1, row 2116, columns AAA–AAH, LYS14_SMY2083, P_ZEV series. Compare
    LYS14 in row 2112.
  summary: After LYS14 induction the processed log2 changes for LYS4 were 0.00, 3.17,
    4.00 and 3.94 at 5, 15, 20 and 30 minutes, respectively. By 90 minutes the value
    was 2.20. Each value is relative to the start of this series.
  snapshot_sha256: 3e24a7dd82dda3c0d2e71312619584225dc6af1d622dacfa9451d0f082db3ec6
  accessed_at: '2026-12-28T18:39:22.522082Z'
  support: supports
- evidence_id: lys14-response-lys4-loss
  reference: PMID:24766815
  kind: primary_source
  locator: GSE42526, final matrix, row 1230 including the header. Columns 1084 and
    1085, lys14-del-1-a and lys14-del-1-b. GPL11232 probe SCAB001252.
  summary: The LYS4 probe for YDR234W has M = -0.260 in the lys14 deletion contrast.
    The reported p-value is 0.000316579. The reported contrast is relative to wild
    type in BY4742. This comparison uses a different strain and experimental design
    from the induction series.
  snapshot_sha256: a8a94f4e637bce1843ccade63a7a9c7ac44bd23853ba282f61061dcd5b8f22fe
  accessed_at: '2026-12-28T18:39:22.522082Z'
  support: supports
- evidence_id: lys14-response-lys12-induction
  reference: DOI:10.15252/msb.20199174
  kind: primary_source
  locator: Dataset EV1, row 2111, columns AAA–AAH, LYS14_SMY2083, P_ZEV series. Compare
    LYS14 in row 2112.
  summary: After LYS14 induction the processed log2 changes for LYS12 were 0.11, 3.22,
    4.78 and 4.84 at 5, 15, 20 and 30 minutes, respectively. By 90 minutes the value
    was 1.71. Each value is relative to the start of this series.
  snapshot_sha256: 3e24a7dd82dda3c0d2e71312619584225dc6af1d622dacfa9451d0f082db3ec6
  accessed_at: '2026-12-28T18:39:22.522082Z'
  support: supports
- evidence_id: lys14-response-lys12-loss
  reference: PMID:24766815
  kind: primary_source
  locator: GSE42526, final matrix, row 2879 including the header. Columns 1084 and
    1085, lys14-del-1-a and lys14-del-1-b. GPL11232 probe SCAB002955.
  summary: The LYS12 probe for YIL094C has M = 0.404 in the lys14 deletion contrast.
    The reported p-value is 8.86308e-09. The reported contrast is relative to wild
    type in BY4742. This comparison uses a different strain and experimental design
    from the induction series.
  snapshot_sha256: a8a94f4e637bce1843ccade63a7a9c7ac44bd23853ba282f61061dcd5b8f22fe
  accessed_at: '2026-12-28T18:39:22.522082Z'
  support: supports
- evidence_id: lys14-response-lys20-induction
  reference: DOI:10.15252/msb.20199174
  kind: primary_source
  locator: Dataset EV1, row 2114, columns AAA–AAH, LYS14_SMY2083, P_ZEV series. Compare
    LYS14 in row 2112.
  summary: After LYS14 induction the processed log2 changes for LYS20 were 0.00, 2.58,
    3.12 and 3.10 at 5, 15, 20 and 30 minutes, respectively. By 90 minutes the value
    was 1.06. Each value is relative to the start of this series.
  snapshot_sha256: 3e24a7dd82dda3c0d2e71312619584225dc6af1d622dacfa9451d0f082db3ec6
  accessed_at: '2026-12-28T18:39:22.522082Z'
  support: supports
- evidence_id: lys14-response-lys20-loss
  reference: PMID:24766815
  kind: primary_source
  locator: GSE42526, final matrix, row 922 including the header. Columns 1084 and
    1085, lys14-del-1-a and lys14-del-1-b. GPL11232 probe SCAB000936.
  summary: The LYS20 probe for YDL182W has M = 0.950 in the lys14 deletion contrast.
    The reported p-value is 2.11608e-34. The reported contrast is relative to wild
    type in BY4742. This comparison uses a different strain and experimental design
    from the induction series.
  snapshot_sha256: a8a94f4e637bce1843ccade63a7a9c7ac44bd23853ba282f61061dcd5b8f22fe
  accessed_at: '2026-12-28T18:39:22.522082Z'
  support: supports
- evidence_id: lys14-response-lys21-induction
  reference: DOI:10.15252/msb.20199174
  kind: primary_source
  locator: Dataset EV1, row 2115, columns AAA–AAH, LYS14_SMY2083, P_ZEV series. Compare
    LYS14 in row 2112.
  summary: After LYS14 induction the processed log2 changes for LYS21 were 0.00, 1.41,
    2.00 and 1.91 at 5, 15, 20 and 30 minutes, respectively. By 90 minutes the value
    was 1.11. Each value is relative to the start of this series.
  snapshot_sha256: 3e24a7dd82dda3c0d2e71312619584225dc6af1d622dacfa9451d0f082db3ec6
  accessed_at: '2026-12-28T18:39:22.522082Z'
  support: supports
- evidence_id: lys14-response-lys21-loss
  reference: PMID:24766815
  kind: primary_source
  locator: GSE42526, final matrix, row 869 including the header. Columns 1084 and
    1085, lys14-del-1-a and lys14-del-1-b. GPL11232 probe SCAB000883.
  summary: The LYS21 probe for YDL131W has M = 0.092 in the lys14 deletion contrast.
    The reported p-value is 0.437623. The reported contrast is relative to wild type
    in BY4742. This comparison uses a different strain and experimental design from
    the induction series.
  snapshot_sha256: a8a94f4e637bce1843ccade63a7a9c7ac44bd23853ba282f61061dcd5b8f22fe
  accessed_at: '2026-12-28T18:39:22.522082Z'
  support: supports
- reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC7076914.1/MSB-16-e9174-s002.xls
  locator: Table EV1, TableS1.txt, row 159, strain, genotype and class.
  snapshot_sha256: 22b665e6c40cc36d0f6fdcf9ee51bc18548b72e450745aebba6de8abdfe9e2dc
  summary: The row identifies SMY2083 as the strain with the inducible promoter at
    LYS14. The genotype places the inducible system upstream of the gene. The experiment
    changes expression and gives no measurement of the concentration or binding activity
    of Lys14 protein.
  kind: primary_source
  evidence_id: lys14-check-genotype
  support: context_only
  accessed_at: '2026-12-28T18:39:22.522082Z'
- reference: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE142864&targ=self&form=text&view=brief
  locator: GSE142864, title, series design, PubMed ID and platform identifiers.
  snapshot_sha256: 16cfb44c5b28abb6cd669b14e552b70c6b3f6788c4a69e4d769c8a06e87a650a
  summary: The deposition links the time series to PMID 32181581 and describes sampling
    after induction. Two platforms contributed to this series. The eight samples named
    SMY2083_LYS14 are on GPL16244. Repeated time points in a single series do not
    establish biological replication.
  kind: database
  evidence_id: lys14-check-design
  support: context_only
  accessed_at: '2026-12-28T18:39:22.522082Z'
- reference: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL16244&targ=self&form=text&view=full
  locator: GPL16244, ID, ORF and GENE_SYMBOL, probes A_06_P2019, P4011, P1367, P2223,
    P6163, P3893, P1916 and P1863.
  snapshot_sha256: 3d99aef8807ec681eb6147545e7797bb40a15bbf2db00d3d1bacc50ad8bd5771
  summary: Each of the eight probes maps to the same systematic name as the corresponding
    S288C gene. The array distinguishes YDL182W (LYS20) from YDL131W (LYS21). The
    signal called LYS14 belongs to YDR034C.
  kind: database
  evidence_id: lys14-check-platform
  support: context_only
  accessed_at: '2026-12-28T18:39:22.522082Z'
- reference: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM4245391&targ=self&form=text&view=full
  locator: SMY2083_LYS14_t0, channel sources, VALUE definition, A_06_P2019, A_06_P6163
    and A_06_P1916.
  snapshot_sha256: 1b3e048cb8e13bc6a7aa89c2227ea43833d181e77c7b5a6e739d3b288d7b9a85
  summary: At baseline the deposited sample/reference log2 ratios are −2.982 for LYS14,
    −2.252 for LYS9 and −0.071 for LYS20. The processed workbook starts all three
    at zero. The absolute values from the two representations are not interchangeable.
  kind: primary_source
  evidence_id: lys14-check-zero
  support: context_only
  accessed_at: '2026-12-28T18:39:22.522082Z'
- reference: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM4245392&targ=self&form=text&view=full
  locator: SMY2083_LYS14_t5, A_06_P2019, A_06_P6163 and A_06_P1916.
  snapshot_sha256: 9889edc4a6b02c6dd03a6d2837493d7cb174886ec17ed9e2f986db423d998b7f
  summary: At 5 minutes the ratios are 1.539 for LYS14, −2.027 for LYS9 and −0.074
    for LYS20. Subtracting the respective starting values gives a large early increase
    in the regulator and much smaller changes in the two other transcripts.
  kind: primary_source
  evidence_id: lys14-check-five
  support: context_only
  accessed_at: '2026-12-28T18:39:22.522082Z'
- reference: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM4245393&targ=self&form=text&view=full
  locator: SMY2083_LYS14_t10, A_06_P2019 and A_06_P1367.
  snapshot_sha256: 78c315a5a38db1df514cc39a1553139f5081b257276a856e214e680c93f946ff
  summary: The deposited LYS14 ratio reached 3.716 at 10 minutes. LYS2 remained at
    −0.414, close to its starting ratio of −0.326. These are sample/reference ratios
    at each time point.
  kind: primary_source
  evidence_id: lys14-check-ten
  support: context_only
  accessed_at: '2026-12-28T18:39:22.522082Z'
- reference: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM4245394&targ=self&form=text&view=full
  locator: SMY2083_LYS14_t15, A_06_P1367, A_06_P2223 and A_06_P3893.
  snapshot_sha256: ae9ec861d5de1593e2ab903d1f7e51f174426dc09bbac303316a1ea295ba12bc
  summary: At 15 minutes the ratios for LYS2, LYS4 and LYS12 are 2.303, 1.221 and
    2.357. Each rose above its own baseline. LYS12 RNA gives no information about
    where the protein acts or which metabolite crosses the membrane.
  kind: primary_source
  evidence_id: lys14-check-fifteen
  support: context_only
  accessed_at: '2026-12-28T18:39:22.522082Z'
- reference: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM4245395&targ=self&form=text&view=full
  locator: SMY2083_LYS14_t20, the seven downstream GPL16244 probes, compared with
    GSM4245391.
  snapshot_sha256: de045f91ecadbe673d81e83f0230503e6486fb84e7423d75b09ec4dc0c6f259e
  summary: For all seven targets the change in log2 ratio at 20 minutes relative to
    zero exceeds 1.9. The smallest is about 2.02 for LYS21. These sample measurements
    and the filtered workbook represent the same experiments.
  kind: primary_source
  evidence_id: lys14-check-twenty
  support: context_only
  accessed_at: '2026-12-28T18:39:22.522082Z'
- reference: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM4245396&targ=self&form=text&view=full
  locator: SMY2083_LYS14_t30, A_06_P6163 and A_06_P3109.
  snapshot_sha256: 6b1878ea434ca551fe723d5a84dbd6265d9aec7921f8754976822319c36a42ab
  summary: LYS9 reached a sample/reference log2 ratio of 4.712, compared with −2.252
    at baseline. The LYS5 probe instead gave 0.017 at 30 minutes. No LYS5 regulatory
    assignment follows from the filtered zeros.
  kind: primary_source
  evidence_id: lys14-check-thirty
  support: context_only
  accessed_at: '2026-12-28T18:39:22.522082Z'
- reference: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM4245398&targ=self&form=text&view=full
  locator: SMY2083_LYS14_t90, VALUE and data processing, A_06_P6163, A_06_P1916 and
    A_06_P1863.
  snapshot_sha256: 39885aea0a9585ba21c55c3189b902581e45752fb7c967041c00f33167b5ef9f
  summary: At 90 minutes, the LYS9, LYS20 and LYS21 ratios were 1.329, 0.862 and 0.571.
    All three were below their 30-minute values. The response is time dependent.
  kind: primary_source
  evidence_id: lys14-check-late
  support: context_only
  accessed_at: '2026-12-28T18:39:22.522082Z'
- reference: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE42526&targ=self&form=text&view=brief
  locator: GSE42526, Summary and Overall design. Compare the common reference and
    biological replication with the M columns.
  snapshot_sha256: cec71fa350c540e09d8228b111ca3aa787140b76c69e9d5f1435f7ffbf8e30c0
  summary: The series groups mutants by the number of significant expression changes.
    Its designation as nonresponsive permits as many as three. The deposited final
    contrast combines the two cultures. Individual small p-values alone are insufficient
    to reproduce that classification.
  kind: database
  evidence_id: lys14-check-knockout
  support: context_only
  accessed_at: '2026-12-28T18:39:22.522082Z'
- reference: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL11232&targ=self&form=text&view=full
  locator: GPL11232, SCAB001039, SCAB005250, SCAB000936, SCAB000883, SCAB003073, SCAB001252
    and SCAB002955.
  snapshot_sha256: d4f737cbd9c67aa346e8b39d5f289b46f3352b2ec16e7c3963a3f387e0e56fa7
  summary: The platform links each probe to a single systematic name and SGD ID across
    duplicate features. SCAB005250 corresponds to YNR050C, SCAB000936 to YDL182W and
    SCAB000883 to YDL131W. Spots on one array are technical observations.
  kind: database
  evidence_id: lys14-check-del-platform
  support: context_only
  accessed_at: '2026-12-28T18:39:22.522082Z'
- reference: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM1106472&targ=self&form=text&view=full
  locator: lys14-del-1-a, channel annotations, VALUE and INV_VALUE definitions. Features
    3615, 3746, 10502 and 10668.
  snapshot_sha256: 94b1ac1783d7f9d866eca19e4aabcdd099a3e8f12aed8ae848a5cf272be0ac06
  summary: The deletion sample is Cy3. VALUE reports log2(Cy3/Cy5). The LYS9 features
    are about −1.12 and −1.20, and the LYS20 features about 0.70 and 0.64. Using the
    inverse column would reverse both signs.
  kind: primary_source
  evidence_id: lys14-check-del-a
  support: context_only
  accessed_at: '2026-12-28T18:39:22.522082Z'
- reference: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM1106473&targ=self&form=text&view=full
  locator: lys14-del-1-b, channel annotations, VALUE definition. Features 3615, 3746,
    10502 and 10668.
  snapshot_sha256: 9f7deeb7857804c6fbdf02d489d52e666e4be8ead47db948923d7e0dc7608afd
  summary: The second deletion sample is Cy5 and VALUE reports log2(Cy5/Cy3). Both
    LYS9 spots remain negative and both LYS20 spots positive. The dye swap preserves
    the direction of both contrasts.
  kind: primary_source
  evidence_id: lys14-check-del-b
  support: context_only
  accessed_at: '2026-12-28T18:39:22.522082Z'
- reference: https://ftp.ncbi.nlm.nih.gov/geo/series/GSE42nnn/GSE42526/suppl/GSE42526_protocols.txt.gz
  locator: GSE42526 protocols, Yeast growth for expression profiling in Tecan platereader
    and yeast-deleteome growth entries.
  snapshot_sha256: b85b472125de045a1bff802218986d5431c53dd80709cb08fef5296b68e0e9da
  summary: The deletion samples use the plate-reader protocol. Both this and the growth
    protocol for the reference describe synthetic complete medium. Neither reproduces
    the inducible SMY2083 comparison or the glucose minimal medium used for the BY4741
    activity measurements.
  kind: primary_source
  evidence_id: lys14-check-medium
  support: context_only
  accessed_at: '2026-12-28T18:39:22.522082Z'
- reference: https://genomes.atcc.org/genomes/425b836b9aa34d41
  locator: ATCC 201389, Strain Alias and Genotype rows. Compare the BY4742 annotation
    in both deletion samples.
  snapshot_sha256: 9a4d1d9af8a57e58a8287c9398ccf5f8bb4109fbaeef90dfd56f4bec27c29a59
  summary: The BY4742 reference genotype includes lys2delta0. The deposition does
    not document restoration of LYS2 in these samples. A value for SCAB000379 cannot
    establish the regulation of an intact LYS2 locus here. The separate SMY2083 time
    series and BY4741 activity assay remain informative.
  kind: database
  evidence_id: lys14-check-lys2-genotype
  support: context_only
  accessed_at: '2026-12-28T18:39:22.522082Z'
- reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10855732/fullTextXML
  locator: PMC10855732, sections 2.1–2.5 and 4.1–4.2.
  snapshot_sha256: 9e6490831f31df05ad861cc117b8ca39209495e82588a0831d3866d771f001ae
  summary: The CTP1 and YHM2 study followed growth, carbon use and carrier RNA levels
    in glucose or ethanol. It does not measure Odc-mediated 2-oxoadipate transport,
    homocitrate delivery or a counter-substrate for lysine biosynthesis.
  kind: primary_source
  evidence_id: lys14-check-ctp1
  support: context_only
  accessed_at: '2026-12-28T18:39:22.522082Z'
- evidence_id: lys4-iron-IBA57
  kind: database
  reference: UniProtKB:P47158 https://rest.uniprot.org/uniprotkb/P47158.json
  locator: '#/genes/0, #/organism/taxonId and #/uniProtKBCrossReferences/19'
  summary: The reviewed S288C entry UniProtKB:P47158 identifies IBA57 at YJR122W and
    links it to SGD:S000003883 in taxon 559292. The entry also names CAF17. The reference
    sequence does not identify the strain used in the depletion experiment.
  snapshot_sha256: af2f67b099c1946afb5cad5244f88276db30f669f10903677a3d0be8b713e8ab
  support: supports
  accessed_at: '2026-12-28T22:57:36.988880Z'
- evidence_id: lys4-iron-ISA1
  kind: database
  reference: UniProtKB:Q07821 https://rest.uniprot.org/uniprotkb/Q07821.json
  locator: '#/genes/0, #/organism/taxonId and #/uniProtKBCrossReferences/18'
  summary: The reviewed S288C entry UniProtKB:Q07821 identifies ISA1 at YLL027W and
    links it to SGD:S000003950 in taxon 559292. The reference sequence does not identify
    the strain used in the depletion experiment.
  snapshot_sha256: 12d20318c388e3449d8c0f6475d3fef9c9aa348ea8d7c797b6b25f09d5fef504
  support: supports
  accessed_at: '2026-12-28T22:57:36.988880Z'
- evidence_id: lys4-iron-ISA2
  kind: database
  reference: UniProtKB:Q12425 https://rest.uniprot.org/uniprotkb/Q12425.json
  locator: '#/genes/0, #/organism/taxonId and #/uniProtKBCrossReferences/19'
  summary: The reviewed S288C entry UniProtKB:Q12425 identifies ISA2 at YPR067W and
    links it to SGD:S000006271 in taxon 559292. The reference sequence does not identify
    the strain used in the depletion experiment.
  snapshot_sha256: 5a77512446ed745770a55a225d20ae5a3947e4ac2831cb255525ff4ab733e364
  support: supports
  accessed_at: '2026-12-28T22:57:36.988880Z'
- evidence_id: lys4-iron-lys
  kind: database
  reference: UniProtKB:P49367 https://rest.uniprot.org/uniprotkb/P49367.json
  locator: '#/genes/0 and #/uniProtKBCrossReferences/21'
  summary: The S288C entry maps LYS4 at YDR234W to SGD:S000002642. This reference
    identifier represents the protein to which the yeast reporter is assigned.
  snapshot_sha256: 87edf4bc1d5db361cd4b1d66599e88a03aa89da35124715788482f1d37a99b73
  support: supports
  accessed_at: '2026-12-28T22:57:36.988880Z'
- evidence_id: lys4-iron-aco
  kind: database
  reference: UniProtKB:P19414 https://rest.uniprot.org/uniprotkb/P19414.json
  locator: '#/genes/0 and #/uniProtKBCrossReferences/22'
  summary: The S288C entry maps ACO1 at YLR304C to SGD:S000004295. Aco2 is a separate
    protein.
  snapshot_sha256: bf832527b0e3b2481024b891a6cb00b1a61d18611499169a6b3b480c73c2bcde
  support: supports
  accessed_at: '2026-12-28T22:57:36.988880Z'
- evidence_id: lys4-iron-rescue
  kind: primary_source
  reference: PMID:18086897 https://pmc.ncbi.nlm.nih.gov/articles/PMC2258791/
  locator: Results on lysine and glutamate prototrophy, Table 2 and Figure 1A
  summary: The authors identify CAF17 at YJR122W as IBA57. The deletion strain required
    both lysine and glutamate. Plasmid expression of IBA57 restored growth when either
    supplement was omitted in air. This phenotype cannot distinguish the affected
    enzymes.
  snapshot_sha256: 6ac66f2eb8d813ba30cabea45fd3d347a6fd9402a540a4443bcb1bd6dd189e02
  support: supports
  accessed_at: '2026-12-28T22:57:36.988880Z'
- evidence_id: lys4-iron-myc
  kind: primary_source
  reference: PMID:18086897 https://pmc.ncbi.nlm.nih.gov/articles/PMC2258791/
  locator: Figure 1C–D and Results on Iba57 localization
  summary: The W303-1A derivative expressing C-terminally Myc-tagged Iba57 under galactose
    control grew without added lysine and glutamate. Iba57-Myc appeared with Mge1
    in mitochondria. Pgk1 marked the postmitochondrial fraction.
  snapshot_sha256: 6ac66f2eb8d813ba30cabea45fd3d347a6fd9402a540a4443bcb1bd6dd189e02
  support: supports
  accessed_at: '2026-12-28T22:57:36.988880Z'
- evidence_id: lys4-iron-protect
  kind: primary_source
  reference: PMID:18086897 https://pmc.ncbi.nlm.nih.gov/articles/PMC2258791/
  locator: Figure 1E–F, protease protection and separation of the mitochondrial extract
  summary: Iba57-Myc resisted protease after swelling exposed Cyb2. Detergent made
    it accessible. Iba57-Myc partitioned with soluble Mge1 in the supernatant, while
    the membrane marker Tim44 remained in the pellet.
  snapshot_sha256: 6ac66f2eb8d813ba30cabea45fd3d347a6fd9402a540a4443bcb1bd6dd189e02
  support: supports
  accessed_at: '2026-12-28T22:57:36.988880Z'
- evidence_id: lys4-iron-depletion
  kind: primary_source
  reference: PMID:18086897 https://pmc.ncbi.nlm.nih.gov/articles/PMC2258791/
  locator: Results on aconitase maturation, Figure 2A–B and accompanying text
  summary: Glucose repressed the replacement promoter. The Myc signal fell below detection.
    The authors report mitochondrial DNA retention during depletion and loss in the
    deletion strain. Aconitase activity in both depleted extracts was below one third
    of wild type.
  snapshot_sha256: 6ac66f2eb8d813ba30cabea45fd3d347a6fd9402a540a4443bcb1bd6dd189e02
  support: supports
  accessed_at: '2026-12-28T22:57:36.988880Z'
- evidence_id: lys4-iron-aco55
  kind: primary_source
  reference: PMID:18086897 https://pmc.ncbi.nlm.nih.gov/articles/PMC2258791/
  locator: Figure 2C, immunoprecipitation of Aco1 in W303-1A and derivatives
  summary: The Aco1 precipitate from depleted Gal-IBA57 cells contained less iron-55
    than wild type. The Aco1 blot remained comparable and the aco1 deletion control
    gave little signal. The measurement follows incorporation of iron into Aco1 without
    distinguishing its metabolic substrates.
  snapshot_sha256: 6ac66f2eb8d813ba30cabea45fd3d347a6fd9402a540a4443bcb1bd6dd189e02
  support: supports
  accessed_at: '2026-12-28T22:57:36.988880Z'
- evidence_id: lys4-iron-epr
  kind: primary_source
  reference: PMID:18086897 https://pmc.ncbi.nlm.nih.gov/articles/PMC2258791/
  locator: Figure 2F and Results, mitochondrial EPR after oxidation
  summary: The authors assign the oxidation signal near g = 2.03 to the [3Fe–4S]⁺
    species of aconitase. The signal was much smaller after Iba57 depletion and absent
    from the aco1 deletion control. Oxidation changes the cluster before measurement.
  snapshot_sha256: 6ac66f2eb8d813ba30cabea45fd3d347a6fd9402a540a4443bcb1bd6dd189e02
  support: supports
  accessed_at: '2026-12-28T22:57:36.988880Z'
- evidence_id: lys4-iron-pellet
  kind: primary_source
  reference: PMID:18086897 https://pmc.ncbi.nlm.nih.gov/articles/PMC2258791/
  locator: Figure 2C–E, total extracts, isolated mitochondria and sedimentation
  summary: Aco1 accumulated in mitochondria isolated from the iba57 deletion strain
    even though the whole-cell blot showed no increase. Much of the mitochondrial
    protein sedimented after lysis. Abundance in that fraction is an unreliable measure
    of active enzyme.
  snapshot_sha256: 6ac66f2eb8d813ba30cabea45fd3d347a6fd9402a540a4443bcb1bd6dd189e02
  support: supports
  accessed_at: '2026-12-28T22:57:36.988880Z'
- evidence_id: lys4-iron-lysHA
  kind: primary_source
  reference: PMID:18086897 https://pmc.ncbi.nlm.nih.gov/articles/PMC2258791/
  locator: Plasmids and Figure 3 legend, p426LYS4-HA
  summary: The plasmid expressed a C-terminally HA-tagged Lys4 reporter in yeast.
    Anti-HA beads recovered the reporter for iron-55 counting. The blot compares Lys4-HA
    with Por1 in the same series.
  snapshot_sha256: 6ac66f2eb8d813ba30cabea45fd3d347a6fd9402a540a4443bcb1bd6dd189e02
  support: supports
  accessed_at: '2026-12-28T22:57:36.988880Z'
- evidence_id: lys4-iron-lys55
  kind: primary_source
  reference: PMID:18086897 https://pmc.ncbi.nlm.nih.gov/articles/PMC2258791/
  locator: Figure 3, glucose bars for wild type, Gal-IBA57 and Gal-IBA57-Myc
  summary: The wild-type glucose bar is near 21 pmol iron-55 per gram of cells. Both
    conditional strains lie near 2 or below on glucose. The authors report little
    change in reporter abundance during depletion. The near-background deletion signal
    accompanies a much weaker Lys4-HA band.
  snapshot_sha256: 6ac66f2eb8d813ba30cabea45fd3d347a6fd9402a540a4443bcb1bd6dd189e02
  support: supports
  accessed_at: '2026-12-28T22:57:36.988880Z'
- evidence_id: lys4-iron-noContact
  kind: primary_source
  reference: PMID:18086897 https://pmc.ncbi.nlm.nih.gov/articles/PMC2258791/
  locator: Results on interaction with the Isa proteins, paragraph preceding Figure
    7C
  summary: The authors report that anti-aconitase antibodies did not recover Iba57-Myc
    in their tests. They do not show the underlying data. The maturation phenotype
    does not by itself show direct contact with Aco1.
  snapshot_sha256: 6ac66f2eb8d813ba30cabea45fd3d347a6fd9402a540a4443bcb1bd6dd189e02
  support: context_only
  accessed_at: '2026-12-28T22:57:36.988880Z'
- evidence_id: lys4-iron-activity
  kind: primary_source
  reference: PMID:21987576 https://doi.org/10.1074/jbc.M111.296152
  locator: Figure 3A and legend, Lys4 activity divided by malate dehydrogenase activity
  summary: The mitochondrial assay used yeast overproducing C-terminally tagged Lys4-HA.
    Activity relative to malate dehydrogenase was about 0.33 in wild type, 0.08 after
    Isa1 depletion and 0.05 after Isa2 depletion. It does not measure forward flux
    through intact cells.
  snapshot_sha256: 6ed40c47aaaf4fee068123018ca388a494eee9e1d055b7fe708baffad1d6672d
  support: supports
  accessed_at: '2026-12-28T22:57:36.988880Z'
- evidence_id: lys4-iron-growth
  kind: primary_source
  reference: PMID:21987576 https://doi.org/10.1074/jbc.M111.296152
  locator: Figure 3B, SD lacking lysine, both oxygen conditions
  summary: Extra Lys4 did not restore the growth of the isa1 isa2 double deletion
    strain without lysine in either oxygen condition. The growth test cannot assign
    the defect to Lys4 alone.
  snapshot_sha256: 6ed40c47aaaf4fee068123018ca388a494eee9e1d055b7fe708baffad1d6672d
  support: context_only
  accessed_at: '2026-12-28T22:57:36.988880Z'
- evidence_id: lys4-iron-isa1lys
  kind: primary_source
  reference: PMID:21987576 https://doi.org/10.1074/jbc.M111.296152
  locator: Figure 3C, WT, G-ISA1 and empty-vector WT controls
  summary: Iron-55 recovered with Lys4-HA fell from approximately 15 to 3–4 pmol per
    gram of cells between galactose and glucose in Gal-ISA1. Wild type rose from about
    20 to 34. The glucose control lacking the reporter was near background.
  snapshot_sha256: 6ed40c47aaaf4fee068123018ca388a494eee9e1d055b7fe708baffad1d6672d
  support: supports
  accessed_at: '2026-12-28T22:57:36.988880Z'
- evidence_id: lys4-iron-isa2lys
  kind: primary_source
  reference: PMID:21987576 https://doi.org/10.1074/jbc.M111.296152
  locator: Figure 3C, G-ISA2, WT and empty-vector WT controls
  summary: Iron-55 associated with Lys4-HA fell from approximately 37 to 4–5 pmol
    per gram of cells between galactose and glucose in Gal-ISA2. The wild-type glucose
    bar was about 34 and the empty-vector bar was below 1.
  snapshot_sha256: 6ed40c47aaaf4fee068123018ca388a494eee9e1d055b7fe708baffad1d6672d
  support: supports
  accessed_at: '2026-12-28T22:57:36.988880Z'
- evidence_id: lys4-iron-isa1aco
  kind: primary_source
  reference: PMID:21987576 https://doi.org/10.1074/jbc.M111.296152
  locator: Figure 3D, WT, G-ISA1 and aco1 deletion control
  summary: Iron-55 incorporation into Aco1 in Gal-ISA1 fell from about 14 to 4 pmol
    per gram of cells between galactose and glucose. The wild-type glucose bar was
    near 17, compared with about 2 in the aco1 deletion.
  snapshot_sha256: 6ed40c47aaaf4fee068123018ca388a494eee9e1d055b7fe708baffad1d6672d
  support: supports
  accessed_at: '2026-12-28T22:57:36.988880Z'
- evidence_id: lys4-iron-isa2aco
  kind: primary_source
  reference: PMID:21987576 https://doi.org/10.1074/jbc.M111.296152
  locator: Figure 3D, WT, G-ISA2 and aco1 deletion control
  summary: Iron-55 incorporation into Aco1 in Gal-ISA2 fell from about 10–11 to 3–4
    pmol per gram of cells between galactose and glucose. The wild-type glucose bar
    was near 17. The aco1 deletion gave a residual signal near 2.
  snapshot_sha256: 6ed40c47aaaf4fee068123018ca388a494eee9e1d055b7fe708baffad1d6672d
  support: supports
  accessed_at: '2026-12-28T22:57:36.988880Z'
- evidence_id: lys4-iron-correction
  kind: primary_source
  reference: PMID:29079644 https://pmc.ncbi.nlm.nih.gov/articles/PMC5663896/
  locator: Correction text, errors in Figure 3E and replacement panel marked Fig.
    3E
  summary: The authors replaced mixed-up Lys4-HA blots and the wrong Isa2 blot for
    Gal-ISA2. They identify separate errors in Figures 2E and 7B. This correction
    belongs to the original experiment.
  snapshot_sha256: 1edf6cf420025d31675eedea04eb96389bbd6ca1daa5263e3f17d1da6f231e73
  support: supports
  accessed_at: '2026-12-28T22:57:36.988880Z'
- evidence_id: lys4-iron-ctl1
  kind: primary_source
  reference: PMID:29079644 https://pmc.ncbi.nlm.nih.gov/articles/PMC5663896/
  locator: Replacement Figure 3E, G-ISA1 pair, Gal and Glc columns
  summary: The Isa1 signal declined on glucose. Aco1, Lys4-HA and Por1 remained visible.
    The image does not provide normalized concentrations for these proteins.
  snapshot_sha256: 1edf6cf420025d31675eedea04eb96389bbd6ca1daa5263e3f17d1da6f231e73
  support: supports
  accessed_at: '2026-12-28T22:57:36.988880Z'
- evidence_id: lys4-iron-ctl2
  kind: primary_source
  reference: PMID:29079644 https://pmc.ncbi.nlm.nih.gov/articles/PMC5663896/
  locator: Replacement Figure 3E, G-ISA2 pair, Gal and Glc columns
  summary: The Isa2 signal declined on glucose. The corrected panel retains bands
    for Aco1, Lys4-HA and Por1 in both lanes. The blot alone cannot quantify cluster
    occupancy.
  snapshot_sha256: 1edf6cf420025d31675eedea04eb96389bbd6ca1daa5263e3f17d1da6f231e73
  support: supports
  accessed_at: '2026-12-28T22:57:36.988880Z'
- evidence_id: lys4-iron-matrix
  kind: primary_source
  reference: PMID:15166213 https://pubmed.ncbi.nlm.nih.gov/15166213/
  locator: Abstract, localization of Lys4 relative to Sod1
  summary: The authors report Lys4 in the mitochondrial matrix and distinguish it
    from the cytosolic and intermembrane space pools of Sod1. The abstract does not
    trace homocitrate across either mitochondrial membrane.
  snapshot_sha256: aaa99901ec0af9aeb0f769cc2672cc7c3b3a0bdbbe58aa9b1f421f464dc98d93
  support: supports
  accessed_at: '2026-12-28T22:57:36.988880Z'
- evidence_id: lys4-iron-matrix-fraction
  kind: primary_source
  reference: PMID:18086897 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b45b/2258791/dae54f4ba78c/zmb0050873450001.jpg
  locator: Figure 1D–F, fractionation and protease protection.
  summary: The Iba57-Myc band survives swelling with protease and partitions with
    Mge1 after lysis. This locates a tagged factor without tracing homocitrate.
  snapshot_sha256: f7ff1580e2addb99477f6277fe4e1087554cf2e3425276863436d41b2181f9b2
  support: context_only
  accessed_at: '2026-12-28T22:57:36.988880Z'
- evidence_id: lys4-iron-oxidation
  kind: primary_source
  reference: PMID:18086897 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b45b/2258791/73ed5163158d/zmb0050873450002.jpg
  locator: Figure 2C–F, labeling, pellet and oxidation controls.
  summary: The Aco1 signal in the pellet is strong in mitochondria from the deletion
    strain. The oxidized cluster signal drops. The amount of protein in a mitochondrial
    preparation does not measure catalytic competence.
  snapshot_sha256: 303cfec4517ea12f3669b5080c3a255bc323c62470888e7ff7e80030dd1138e8
  support: context_only
  accessed_at: '2026-12-28T22:57:36.988880Z'
- evidence_id: lys4-iron-contrast
  kind: primary_source
  reference: PMID:18086897 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b45b/2258791/088850049669/zmb0050873450003.jpg
  locator: Figure 3, glucose and galactose series.
  summary: The Results describe a fivefold decrease. The glucose bars for the two
    conditional strains are near 2 or below against about 21 in wild type. The within-strain
    galactose baselines differ. Report the comparison directly without assigning the
    same fold change to every contrast.
  snapshot_sha256: cba7a9936e4b2e735c500dab85753eccaa4fccc7fb2d695f52bfbd86f603776e
  support: context_only
  accessed_at: '2026-12-28T22:57:36.988880Z'
- evidence_id: lys4-iron-replaced
  kind: primary_source
  reference: PMID:29079644 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3519/5663896/c8df2495d0be/zbc0431777510002.jpg
  locator: Replacement Figure 3E, Isa1 and Isa2 pairs.
  summary: The corrected panel shows Lys4-HA, Aco1 and Por1 bands in both glucose
    lanes. The Isa1 and Isa2 bands become weak or undetectable. The replacement controls
    belong to the same experiment as the activity and iron plots.
  snapshot_sha256: b55546d2cfccfda50d484700850de102f716c542aafd7e6df606b0364011c5bf
  support: context_only
  accessed_at: '2026-12-28T22:57:36.988880Z'
- evidence_id: lysine-malate-model
  kind: primary_source
  reference: PMID:28928432 https://pubmed.ncbi.nlm.nih.gov/28928432/
  locator: Figure 1A and B, compartment boundary and upper malate pair.
  summary: The proposed cycle uses Mdh3 to reduce peroxisomal oxaloacetate. Malate
    leaves the peroxisome. In the cytosol Mdh2 oxidizes malate with NAD, and oxaloacetate
    returns. The figure connects Lys1 to a generic redox pair and depicts exchange
    of metabolites across the membrane.
  snapshot_sha256: e7abf4105cdbb396e1dcc8162ea7b383a4c6f7fbb17b92f89f71fe97fa8ccdbc
  support: supports
  accessed_at: '2026-12-29T01:15:42.832438Z'
- evidence_id: lysine-malate-condition
  kind: primary_source
  reference: PMID:28928432 https://pubmed.ncbi.nlm.nih.gov/28928432/
  locator: Figure 3A and C, Figure 4B and Discussion comparing glucose and oleate.
  summary: On glucose without added lysine, loss of both Mdh3 and Gpd1 slowed growth
    and raised the saccharopine to lysine ratio. The authors discuss Mdh2 induction
    on oleate. The glucose comparison does not measure flux through cytosolic Mdh2.
  snapshot_sha256: e7abf4105cdbb396e1dcc8162ea7b383a4c6f7fbb17b92f89f71fe97fa8ccdbc
  support: context_only
  accessed_at: '2026-12-29T01:15:42.832438Z'
- evidence_id: lysine-malate-redox
  kind: database
  reference: RHEA:21433 https://www.rhea-db.org/rhea/21433
  locator: Rhea 142, rh:21432 rh:directionalReaction rh:21433, rh:substrates rh:21432_L
    and rh:products rh:21432_R.
  summary: Direction 21433 oxidizes (S)-malate with NAD to oxaloacetate, NADH and
    a hydron. It reverses all five terms of 21434. The two equations balance separately.
    In the proposed cycle the cofactors are in different compartments.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T01:15:42.832438Z'
- evidence_id: lysine-malate-15589
  kind: database
  reference: RHEA:21433 https://www.rhea-db.org/rhea/21433
  locator: Rhea 142 RDF, rh:21433 rh:substrates rh:21432_L, rh:contains1 rh:Participant_21432_compound_3953,
    rh:compound rh:Compound_3953, rh:chebi CHEBI:15589.
  summary: The substrates side contains one (S)-malate(2-) (CHEBI:15589). Its formula
    is C4H4O5 and its charge is -2.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T01:15:42.832438Z'
- evidence_id: lysine-malate-57540
  kind: database
  reference: RHEA:21433 https://www.rhea-db.org/rhea/21433
  locator: Rhea 142 RDF, rh:21433 rh:substrates rh:21432_L, rh:contains1 rh:Participant_21432_compound_3484,
    rh:compound rh:Compound_3484, rh:chebi CHEBI:57540.
  summary: The substrates side contains one NAD(1-) (CHEBI:57540). Its formula is
    C21H26N7O14P2 and its charge is -1.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T01:15:42.832438Z'
- evidence_id: lysine-malate-16452
  kind: database
  reference: RHEA:21433 https://www.rhea-db.org/rhea/21433
  locator: Rhea 142 RDF, rh:21433 rh:products rh:21432_R, rh:contains1 rh:Participant_21432_compound_5219,
    rh:compound rh:Compound_5219, rh:chebi CHEBI:16452.
  summary: The products side contains one oxaloacetate(2-) (CHEBI:16452). Its formula
    is C4H2O5 and its charge is -2.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T01:15:42.832438Z'
- evidence_id: lysine-malate-57945
  kind: database
  reference: RHEA:21433 https://www.rhea-db.org/rhea/21433
  locator: Rhea 142 RDF, rh:21433 rh:products rh:21432_R, rh:contains1 rh:Participant_21432_compound_1650,
    rh:compound rh:Compound_1650, rh:chebi CHEBI:57945.
  summary: The products side contains one NADH(2-) (CHEBI:57945). Its formula is C21H27N7O14P2
    and its charge is -2.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T01:15:42.832438Z'
- evidence_id: lysine-malate-15378
  kind: database
  reference: RHEA:21433 https://www.rhea-db.org/rhea/21433
  locator: Rhea 142 RDF, rh:21433 rh:products rh:21432_R, rh:contains1 rh:Participant_21432_compound_3249,
    rh:compound rh:Compound_3249, rh:chebi CHEBI:15378.
  summary: The products side contains one hydron (CHEBI:15378). Its formula is H and
    its charge is +1.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T01:15:42.832438Z'
- evidence_id: lysine-malate-enzyme
  kind: database
  reference: UniProtKB:P22133 https://rest.uniprot.org/uniprotkb/P22133.json
  locator: '#/comments/1/reaction and #/uniProtKBCrossReferences/21 and /41.'
  summary: The S288C entry links MDH2 to SGD:S000005486 and the reversible malate
    reaction 21432. The catalytic annotation uses rule PRU10004. The separate SGD
    annotation of NAD-dependent malate dehydrogenase activity cites a direct assay
    in PMID 1986231.
  snapshot_sha256: 5a74f12ef880d59e3357b39e4f7ccdbd439e6bf8209d15dad79583799eda6ddd
  support: supports
  accessed_at: '2026-12-29T01:15:42.832438Z'
- evidence_id: lysine-malate-activity
  kind: primary_source
  reference: PMID:1986231 https://europepmc.org/article/MED/1986231
  locator: MED abstract, purification, complementation and disruptions.
  summary: The authors isolated a major nonmitochondrial malate dehydrogenase from
    acetate-grown yeast and identified MDH2 through complementation. This establishes
    enzyme identity without measuring malate oxidation during lysine synthesis.
  snapshot_sha256: 3a84211122e749c751272bb6df489ef512dd5597e60b8bfa228ee4a6f13511cb
  support: supports
  accessed_at: '2026-12-29T01:15:42.832438Z'
- evidence_id: lysine-malate-pool
  kind: primary_source
  reference: PMID:33177075 https://pmc.ncbi.nlm.nih.gov/articles/PMC7758625/
  locator: Figure 3E and Figure 1C–D, fractionation and the Pgk1 control.
  summary: Native Mdh2 persisted in light fractions when loss of Mdh3 eliminated its
    peroxisomal peak. Mdh2–GFP also appeared in the soluble fraction. These measurements
    support a cytosolic pool alongside the peroxisomal pool.
  snapshot_sha256: 6fae0417074abbb851d5ffc8cc74fbc3ebecf7e634469a2e06e8324e49a90853
  support: supports
  accessed_at: '2026-12-29T01:15:42.832438Z'
- evidence_id: lysine-malate-channels
  kind: primary_source
  reference: PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/
  locator: Page 6, Figure 5A–B and Results on the malate and oxaloacetate shuttle.
  summary: Removing Pex11 lowered oleate oxidation in the absence of Gpd1 but made
    little difference in the absence of Mdh3. Expression of D. hansenii Pmp47 restored
    oxidation in the pex11 pex25 double deletion. The assay reports fatty acid oxidation
    and does not trace either dicarboxylate.
  snapshot_sha256: 3c5963baefc626870bbd19979948cb45eb43f7488b3f7d80db0b892b2db3e017
  support: context_only
  accessed_at: '2026-12-29T01:15:42.832438Z'
- evidence_id: lysine-malate-isoform
  kind: primary_source
  reference: PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/
  locator: Figure 1A legend, introduction on the two NAD shuttles and repeated Figure
    1A text on p. 9.
  summary: The Figure 1A legend on p. 2 pairs Mdh3 with Mdh1. The introduction and
    the repeated Figure 1A text on p. 9 pair Mdh3 with Mdh2. The deletion and rescue
    experiments in Figure 5 do not identify the cytosolic isozyme.
  snapshot_sha256: 3c5963baefc626870bbd19979948cb45eb43f7488b3f7d80db0b892b2db3e017
  support: context_only
  accessed_at: '2026-12-29T01:15:42.832438Z'
- evidence_id: lysine-malate-degrade
  kind: primary_source
  reference: PMID:1324938 https://pubmed.ncbi.nlm.nih.gov/1324938/
  locator: MED abstract, transfer from acetate to glucose and the deletion of residues
    1–12.
  summary: The authors report a 25-fold increase in Mdh2 turnover after a shift from
    acetate to glucose. Removal of the first 12 residues reduced susceptibility to
    degradation. The turnover comparison concerns protein stability.
  snapshot_sha256: fbb7b69a0a568ac80aeaaf83937b6f6089af8e3b1ed2d660dfb47cb823a08cbd
  support: supports
  accessed_at: '2026-12-29T01:15:42.832438Z'
- evidence_id: lysine-malate-phosphorylation
  kind: primary_source
  reference: PMID:7986072 https://pubmed.ncbi.nlm.nih.gov/7986072/
  locator: MED abstract, comparison of S12A and S12D.
  summary: The S12D protein underwent phosphorylation and inactivation without rapid
    degradation. S12A had little effect on glucose-induced phosphorylation and degradation.
    Loss of catalytic activity and removal of protein are separable responses.
  snapshot_sha256: 4341bde06073408fb7be4b0d06d3fb9a13b36d1308b0ff8aa86b1c1e1e6eacaa
  support: supports
  accessed_at: '2026-12-29T01:15:42.832438Z'
- evidence_id: lysine-malate-kinetics
  kind: primary_source
  reference: PMID:12730240 https://pubmed.ncbi.nlm.nih.gov/12730240/
  locator: MED abstract, minimal medium complementation and comparison of purified
    enzymes.
  summary: Purified Mdh2 and the variant lacking 12 N-terminal residues had similar
    kinetic properties. The truncated form failed to restore growth on minimal ethanol
    or acetate medium in the deletion strain. The study does not measure NAD supply
    to Lys1.
  snapshot_sha256: 96a1fc64deda70097b242dfc9c038b18f99df78baa416795eb0bdcb74cfb44e9
  support: supports
  accessed_at: '2026-12-29T01:15:42.832438Z'
- evidence_id: lysine-malate-proline
  kind: primary_source
  reference: PMID:29122887 https://pmc.ncbi.nlm.nih.gov/articles/PMC5766948/
  locator: Figure 2A–B, lanes 2–9 and 10–17 and legend for the reference normalization.
  summary: During the ethanol to glucose shift, the tagged protein beginning with
    proline declined rapidly in wild type and more slowly in the gid2 deletion. The
    serine replacement was more stable. The common reference for the plot was the
    initial serine variant in the deletion strain.
  snapshot_sha256: 6d8365dd03b01a30f20faef32686dcce7bd0a2d659aba90645cffe8a8a7f4676
  support: supports
  accessed_at: '2026-12-29T01:15:42.832438Z'
- evidence_id: lysine-malate-tag
  kind: primary_source
  reference: PMID:29122887 https://pmc.ncbi.nlm.nih.gov/articles/PMC5766948/
  locator: Results on Mdh2 chases and Figures 2 and 4, test protein labels and legends.
  summary: The test proteins carry a C-terminal triple FLAG tag. The mature N-terminal
    proline was retained or replaced with serine. The reference reporter and the tagged
    Mdh2 species were followed separately.
  snapshot_sha256: 6d8365dd03b01a30f20faef32686dcce7bd0a2d659aba90645cffe8a8a7f4676
  support: supports
  accessed_at: '2026-12-29T01:15:42.832438Z'
- evidence_id: lysine-malate-chase
  kind: primary_source
  reference: PMID:29122887 https://pmc.ncbi.nlm.nih.gov/articles/PMC5766948/
  locator: Figure 4A–B, panels comparing tetracycline and cycloheximide chases.
  summary: The proline form declined more slowly with global translation inhibition
    than with selective repression of reporter synthesis. The serine form remained
    relatively stable. The chases follow tagged proteins in whole cells.
  snapshot_sha256: 6d8365dd03b01a30f20faef32686dcce7bd0a2d659aba90645cffe8a8a7f4676
  support: supports
  accessed_at: '2026-12-29T01:15:42.832438Z'
- evidence_id: lysine-malate-report
  kind: primary_source
  reference: PMID:33288721 https://pmc-oa-opendata.s3.amazonaws.com/PMC7768684.1/PMC7768684.1.xml
  locator: Table 1, yeast growth methods and Figure 4C with accompanying Results.
  summary: In BY4741 derivatives shifted to glucose after 19 hours on ethanol, the
    authors report about a 5.7-fold decrease in Mdh2 protein over two hours. Loss
    of Gid4 or the Gid2 K365A substitution attenuated the decline. The assay measured
    whole-cell abundance.
  snapshot_sha256: 195325a84c538d3fce50ff749bbb4dc9b2ce785ffc7489d7511a41ef0c75763b
  support: supports
  accessed_at: '2026-12-29T01:15:42.832438Z'
- evidence_id: lysine-malate-recount
  kind: primary_source
  reference: PMID:33288721 https://pmc-oa-opendata.s3.amazonaws.com/PMC7768684.1/PMC7768684.1.xml
  locator: Dataset S2, Supp Table 2, MDH2 row 556, protein group P22133. Compare E/O/S,
    H/V/AD, L/Z/AH and B/P/AG.
  summary: Wild-type mean log₂ intensities were 21.259 on ethanol, 19.864 at 30 minutes
    and 18.779 at two hours after return to glucose. The separate glucose control
    averaged 17.580. The ethanol to two-hour ratio from the triplicate means is 5.58.
    The two-hour signal remained above the glucose control.
  snapshot_sha256: 195325a84c538d3fce50ff749bbb4dc9b2ce785ffc7489d7511a41ef0c75763b
  support: supports
  accessed_at: '2026-12-29T01:15:42.832438Z'
- evidence_id: lysine-malate-compare
  kind: primary_source
  reference: PMID:33288721 https://pmc-oa-opendata.s3.amazonaws.com/PMC7768684.1/PMC7768684.1.xml
  locator: Dataset S2, Supp Table 2, rows 556, 890 and 1632. Wild-type ethanol columns
    E/O/S and two-hour recovery columns L/Z/AH.
  summary: Exponentiating the difference in mean log₂ intensities gives ethanol to
    recovery ratios of 5.58 for Mdh2, 1.32 for Mdh3 and 1.13 for Lys1. These within-protein
    comparisons do not quantify compartmental pools or enzyme activity.
  snapshot_sha256: 195325a84c538d3fce50ff749bbb4dc9b2ce785ffc7489d7511a41ef0c75763b
  support: context_only
  accessed_at: '2026-12-29T01:15:42.832438Z'
- evidence_id: lysine-malate-other
  kind: primary_source
  reference: PMID:33288721 https://pmc-oa-opendata.s3.amazonaws.com/PMC7768684.1/PMC7768684.1.xml
  locator: Dataset S2, Supp Table 2, rows 1632, 1633 and 2636, E/O/S and L/Z/AH.
  summary: The wild-type ethanol to two-hour recovery ratios from the mean log₂ signals
    were 1.13 for Lys1, 1.07 for Lys9 and 1.02 for Gpd1. The study did not test how
    much NAD either shuttle supplied to Lys1.
  snapshot_sha256: 195325a84c538d3fce50ff749bbb4dc9b2ce785ffc7489d7511a41ef0c75763b
  support: context_only
  accessed_at: '2026-12-29T01:15:42.832438Z'
- evidence_id: lysine-malate-limits
  kind: primary_source
  reference: PMID:33288721 https://pmc-oa-opendata.s3.amazonaws.com/PMC7768684.1/PMC7768684.1.xml
  locator: Methods for yeast growth, sample preparation and analysis of proteomic
    data. Compare Figure 3A with Figure 4C.
  summary: The recovery experiment used whole cells returned to rich glucose medium.
    The authors report cross-run normalization and replacement of missing values in
    the analysis. A recovery time point and a culture never starved of glucose represent
    different conditions.
  snapshot_sha256: 195325a84c538d3fce50ff749bbb4dc9b2ce785ffc7489d7511a41ef0c75763b
  support: context_only
  accessed_at: '2026-12-29T01:15:42.832438Z'
- evidence_id: lysine-malate-steady
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC7768684.1/pnas.2020197117.sd01.xlsx
  locator: Dataset S1, Supp Table 1, row 547 and header row.
  summary: The broad stress panel includes P22133, but its ethanol columns refer to
    24 hours and do not contain the two recovery groups. The 19-hour contrast comes
    from Dataset S2.
  snapshot_sha256: 88adc80d279b79fa2d2554a79209ae8416021955b3a5a981772fe8a93f12dd54
  support: context_only
  accessed_at: '2026-12-29T01:15:42.832438Z'
- evidence_id: lysine-malate-inputs
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC7768684.1/pnas.2020197117.sd02.xlsx
  locator: Dataset S2, Supp Table 2, row 1 and row 556, columns AL to AQ and the four
    WT groups.
  summary: P22133 alone identifies the Mdh2 group. The three WT columns per condition
    are nonadjacent. The log₂ means follow B/P/AG, E/O/S, H/V/AD and L/Z/AH in the
    order glucose, ethanol, 30 minutes and two hours.
  snapshot_sha256: a76c9e6098461fc28c1d3ac8a08290d17fc9fecb2238d0dd850670f87831be33
  support: context_only
  accessed_at: '2026-12-29T01:15:42.832438Z'
- evidence_id: lysine-malate-ratios
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC7768684.1/pnas.2020197117.sd02.xlsx
  locator: Dataset S2, Supp Table 2, rows 556, 890, 1632, 1633 and 2636.
  summary: All five groups carry one accession each. Using two raised to the difference
    between the ethanol and two-hour mean log₂ values gives ratios of 5.58, 1.32,
    1.13, 1.07 and 1.02 in that row order. The recovered WT Mdh2 signal was 2.30 times
    its glucose control.
  snapshot_sha256: a76c9e6098461fc28c1d3ac8a08290d17fc9fecb2238d0dd850670f87831be33
  support: context_only
  accessed_at: '2026-12-29T01:15:42.832438Z'
- evidence_id: lysine-malate-plot
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC7768684.1/pnas.2020197117fig04.jpg
  locator: Figure 4C, Mdh2 bars after growth on ethanol and return to glucose.
  summary: The WT bar falls between ethanol and the two-hour sample and remains above
    the original glucose group. At two hours both GID backgrounds have taller bars
    than WT. The labeled comparison is a whole-cell protein measurement.
  snapshot_sha256: 7603bf545342dfd7426c13e40481a03bc87c8412c59ef5438f48f5b648b8846c
  support: context_only
  accessed_at: '2026-12-29T01:15:42.832438Z'
- evidence_id: lysine-malate-initial
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e492/5766948/0296e40f21d8/zbc0011879490002.jpg
  locator: Figure 2A and B, lanes 2–5 compared with 6–9 and the serine controls.
  summary: The proline reporter starts near 40 on the common scale in wild type and
    falls to about 3 after two hours. The reference scale fixes the initial serine
    reporter in the gid2 deletion at 100. The fall does not start at 100 for every
    trace.
  snapshot_sha256: c0534614f8a12ba79248ca64c73d5513ed553b137679cdd18ca8fdec3142f2b4
  support: context_only
  accessed_at: '2026-12-29T01:15:42.832438Z'
- evidence_id: lysine-malate-method
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e492/5766948/4e28ad358a88/zbc0011879490004.jpg
  locator: Figure 4A and B, proline reporter under the two chase methods.
  summary: The proline traces start near 15 on the common scale. Cycloheximide gives
    a shallower decrease and a higher late signal. The tag and the method of repressing
    synthesis matter for this stability comparison.
  snapshot_sha256: dcaec19a4bceb57c7645002458e29fb3a7e58ed40cb88861608e869b4546433c
  support: context_only
  accessed_at: '2026-12-29T01:15:42.832438Z'
- evidence_id: gkat-mitochondria
  kind: primary_source
  reference: PMID:5792664 https://doi.org/10.1016/S0021-9258(18)93133-9
  locator: Matsuda and Ogur, June 1969, p. 3357, Transaminases of Isolated Mitochondria,
    first two paragraphs.
  summary: The authors describe preparations from F₂ and MO-11-48A. Some mitochondrial
    samples showed respiratory control. For the enzyme assay they disrupted the washed
    sediment and separated proteins from the supernatant. This experiment did not
    measure transport into intact mitochondria.
  snapshot_sha256: ed35a7a2b4bb199b5a95b26d0b6c67038f35bf917677ba0a898ae1eae6e4ad53
  support: supports
  accessed_at: '2026-12-29T03:46:34.893780Z'
- evidence_id: gkat-peaks
  kind: primary_source
  reference: PMID:5792664 https://doi.org/10.1016/S0021-9258(18)93133-9
  locator: June 1969, pp. 3355–3357, Figures 5 and 7, open circles for GKAT, and the
    mitochondrial results.
  summary: The whole yeast preparation gave two peaks of glutamate–ketoadipate transaminase
    activity. The mitochondrial preparation gave the early peak only. Both assays
    measured aminoadipate formation from glutamate and ketoadipate. The profiles do
    not identify the active protein.
  snapshot_sha256: ed35a7a2b4bb199b5a95b26d0b6c67038f35bf917677ba0a898ae1eae6e4ad53
  support: supports
  accessed_at: '2026-12-29T03:46:34.893780Z'
- evidence_id: gkat-interpretation
  kind: primary_source
  reference: PMID:5792664 https://doi.org/10.1016/S0021-9258(18)93133-9
  locator: June 1969, pp. 3352 and 3358, Summary and end of Discussion. Compare October
    1969, p. 5157, Discussion.
  summary: The authors proposed a mitochondrial contribution to aminoadipate synthesis
    because they recovered transaminase I with yeast mitochondria. They allowed other
    roles for this activity. Its recovery does not establish the site of forward flux
    in S288C.
  snapshot_sha256: ed35a7a2b4bb199b5a95b26d0b6c67038f35bf917677ba0a898ae1eae6e4ad53
  support: supports
  accessed_at: '2026-12-29T03:46:34.893780Z'
- evidence_id: gkat-method
  kind: primary_source
  reference: PMID:5344128 https://www.researchgate.net/publication/17825308_Enzymatic_and_Physiological_Properties_of_the_Yeast_Glutamate-a-Ketoadipate_Transaminase
  locator: October 1969, p. 5153, Experimental Methods, Transaminase Assay.
  summary: In the forward assay the authors separated aminoadipate by paper chromatography
    and measured its ninhydrin signal. In the reverse assay with aminoadipate and
    2-oxoglutarate they measured glutamate. The two directions therefore have distinct
    readouts.
  snapshot_sha256: b196d0c3737c1aa19b6fbdc2140c395151befeaa0bfd7a4dd8dd45871af367f5
  support: supports
  accessed_at: '2026-12-29T03:46:34.893780Z'
- evidence_id: gkat-donor
  kind: primary_source
  reference: PMID:5344128 https://www.researchgate.net/publication/17825308_Enzymatic_and_Physiological_Properties_of_the_Yeast_Glutamate-a-Ketoadipate_Transaminase
  locator: October 1969, pp. 5154–5155, Table I and Results, Substrate Specificity.
  summary: Both yeast fractions used glutamate as donor with 2-oxoadipate. Only fraction
    I also gave activity with aspartate. Neither fraction showed activity with alanine.
    Each comparison used the glutamate reaction of the same preparation as its reference.
  snapshot_sha256: b196d0c3737c1aa19b6fbdc2140c395151befeaa0bfd7a4dd8dd45871af367f5
  support: supports
  accessed_at: '2026-12-29T03:46:34.893780Z'
- evidence_id: gkat-separation
  kind: primary_source
  reference: PMID:5344128 https://www.researchgate.net/publication/17825308_Enzymatic_and_Physiological_Properties_of_the_Yeast_Glutamate-a-Ketoadipate_Transaminase
  locator: October 1969, pp. 5154–5155, Preparation of Glutamate-α-Ketoadipate Transaminase
    I and II.
  summary: The first fraction retained some glutamate–oxaloacetate transaminase activity
    after separation. The second was free of that activity. The donor comparison does
    not establish the substrate range of an individual gene product.
  snapshot_sha256: b196d0c3737c1aa19b6fbdc2140c395151befeaa0bfd7a4dd8dd45871af367f5
  support: context_only
  accessed_at: '2026-12-29T03:46:34.893780Z'
- evidence_id: gkat-reverse
  kind: primary_source
  reference: PMID:5344128 https://www.researchgate.net/publication/17825308_Enzymatic_and_Physiological_Properties_of_the_Yeast_Glutamate-a-Ketoadipate_Transaminase
  locator: October 1969, pp. 5154–5156, Table I, Figures 4 and 5 and text on the reverse
    reaction.
  summary: With aminoadipate and 2-oxoglutarate, fraction II readily formed glutamate.
    Fraction I gave only about 11% of its reference forward activity. Neither preparation
    showed appreciable activity when pyruvate or oxaloacetate replaced 2-oxoglutarate.
  snapshot_sha256: b196d0c3737c1aa19b6fbdc2140c395151befeaa0bfd7a4dd8dd45871af367f5
  support: supports
  accessed_at: '2026-12-29T03:46:34.893780Z'
- evidence_id: gkat-acceptor
  kind: primary_source
  reference: PMID:5344128 https://www.researchgate.net/publication/17825308_Enzymatic_and_Physiological_Properties_of_the_Yeast_Glutamate-a-Ketoadipate_Transaminase
  locator: October 1969, pp. 5154 and 5156, Figure 3 and Results on 2-oxoadipate dependence.
  summary: At fixed glutamate and pyridoxal phosphate, the authors varied 2-oxoadipate
    and measured aminoadipate formation. At high concentrations this substrate inhibited
    the forward reaction in fraction II. They did not observe this effect in fraction
    I.
  snapshot_sha256: b196d0c3737c1aa19b6fbdc2140c395151befeaa0bfd7a4dd8dd45871af367f5
  support: supports
  accessed_at: '2026-12-29T03:46:34.893780Z'
- evidence_id: gkat-glutamate
  kind: primary_source
  reference: PMID:5344128 https://www.researchgate.net/publication/17825308_Enzymatic_and_Physiological_Properties_of_the_Yeast_Glutamate-a-Ketoadipate_Transaminase
  locator: October 1969, pp. 5154–5156, Figure 2 and the two paragraphs on glutamate
    dependence.
  summary: The glutamate response was hyperbolic in fraction I and sigmoidal in fraction
    II. At low glutamate the first fraction was more effective in forming aminoadipate.
    These comparisons concern separated activities from baker’s yeast.
  snapshot_sha256: b196d0c3737c1aa19b6fbdc2140c395151befeaa0bfd7a4dd8dd45871af367f5
  support: supports
  accessed_at: '2026-12-29T03:46:34.893780Z'
- evidence_id: gkat-product
  kind: primary_source
  reference: PMID:5344128 https://www.researchgate.net/publication/17825308_Enzymatic_and_Physiological_Properties_of_the_Yeast_Glutamate-a-Ketoadipate_Transaminase
  locator: October 1969, p. 5156, Figure 6 and Results on inhibition by the reaction
    products.
  summary: Added 2-oxoglutarate at 5 mM inhibited aminoadipate formation by 80% in
    fraction I. The authors describe a small effect of aminoadipate and no significant
    inhibition by lysine in that assay.
  snapshot_sha256: b196d0c3737c1aa19b6fbdc2140c395151befeaa0bfd7a4dd8dd45871af367f5
  support: supports
  accessed_at: '2026-12-29T03:46:34.893780Z'
- evidence_id: gkat-comparison
  kind: primary_source
  reference: PMID:5344128 https://www.researchgate.net/publication/17825308_Enzymatic_and_Physiological_Properties_of_the_Yeast_Glutamate-a-Ketoadipate_Transaminase
  locator: October 1969, p. 5157, Discussion of the forward assay, followed by the
    comparison of local concentrations on pp. 5157–5158.
  summary: At 3.5 mM added 2-oxoglutarate the authors reported 50% inhibition of fraction
    I and no effect on fraction II. They lacked measurements of local 2-oxoglutarate
    concentrations in yeast cytoplasm and mitochondria.
  snapshot_sha256: b196d0c3737c1aa19b6fbdc2140c395151befeaa0bfd7a4dd8dd45871af367f5
  support: supports
  accessed_at: '2026-12-29T03:46:34.893780Z'
- evidence_id: gkat-kinetics
  kind: primary_source
  reference: PMID:5344128 https://www.researchgate.net/publication/17825308_Enzymatic_and_Physiological_Properties_of_the_Yeast_Glutamate-a-Ketoadipate_Transaminase
  locator: October 1969, p. 5156, Figure 7a–b and preceding inhibition analysis.
  summary: With added 2-oxoglutarate, the authors varied glutamate and 2-oxoadipate
    separately. They interpreted the inhibition of fraction I as approximately noncompetitive
    with respect to both substrates. They did not identify a binding site.
  snapshot_sha256: b196d0c3737c1aa19b6fbdc2140c395151befeaa0bfd7a4dd8dd45871af367f5
  support: supports
  accessed_at: '2026-12-29T03:46:34.893780Z'
- evidence_id: gkat-identity
  kind: primary_source
  reference: PMID:5344128 https://www.researchgate.net/publication/17825308_Enzymatic_and_Physiological_Properties_of_the_Yeast_Glutamate-a-Ketoadipate_Transaminase
  locator: October 1969, p. 5158, last paragraph before References.
  summary: The authors distinguished the two activities by their properties and regulation.
    They withheld an isozyme assignment because they lacked sequence or subunit evidence.
    Neither fraction has a demonstrated correspondence to Aro8, Bna3 or YER152C in
    this study.
  snapshot_sha256: b196d0c3737c1aa19b6fbdc2140c395151befeaa0bfd7a4dd8dd45871af367f5
  support: context_only
  accessed_at: '2026-12-29T03:46:34.893780Z'
- evidence_id: gkat-growth
  kind: primary_source
  reference: PMID:5344128 https://www.researchgate.net/publication/17825308_Enzymatic_and_Physiological_Properties_of_the_Yeast_Glutamate-a-Ketoadipate_Transaminase
  locator: October 1969, pp. 5156–5158, Induction of Transaminase Activity, Figure
    8 and Discussion.
  summary: In F₂, the second fraction had higher activity after growth with more aminoadipate
    or less glucose. The first changed little. The authors measured aminoadipate formation
    in separated extracts after growth. These data do not distinguish induction of
    a particular gene from other causes of an activity change.
  snapshot_sha256: b196d0c3737c1aa19b6fbdc2140c395151befeaa0bfd7a4dd8dd45871af367f5
  support: context_only
  accessed_at: '2026-12-29T03:46:34.893780Z'
- evidence_id: gkat-proposal
  kind: primary_source
  reference: PMID:5344128 https://www.researchgate.net/publication/17825308_Enzymatic_and_Physiological_Properties_of_the_Yeast_Glutamate-a-Ketoadipate_Transaminase
  locator: October 1969, pp. 5157–5158, Figure 9 and Discussion.
  summary: The authors proposed that the high concentration of 2-oxoglutarate used
    as acceptor could account for weak reverse activity in fraction I. The direct
    intervention was addition of 2-oxoglutarate to the forward reaction. A feedback
    loop in living yeast remains a hypothesis.
  snapshot_sha256: b196d0c3737c1aa19b6fbdc2140c395151befeaa0bfd7a4dd8dd45871af367f5
  support: context_only
  accessed_at: '2026-12-29T03:46:34.893780Z'
- evidence_id: gkat-coelution
  kind: primary_source
  reference: PMID:5792664 https://doi.org/10.1016/S0021-9258(18)93133-9
  locator: June 1969, pp. 3355–3357, Figures 5–7 and Table I.
  summary: Three activities overlap in the early mitochondrial fractions. The separate
    comparison of the threonine auxotroph with the F₂ isolate shows that glutamate–ketoadipate
    transaminase activity persisted when glutamate–oxaloacetate transaminase activity
    was nearly absent. Coelution does not establish a shared protein.
  snapshot_sha256: ed35a7a2b4bb199b5a95b26d0b6c67038f35bf917677ba0a898ae1eae6e4ad53
  support: context_only
  accessed_at: '2026-12-29T03:46:34.893780Z'
- evidence_id: gkat-units
  kind: primary_source
  reference: PMID:5792664 https://doi.org/10.1016/S0021-9258(18)93133-9
  locator: June 1969, pp. 3355–3356, Figures 5 and 7 and Table I. Compare October
    1969, p. 5153, Transaminase Assay.
  summary: The June chromatograms used different column dimensions and fraction volumes.
    The two peaks in Figure 5 and single peak in Figure 7 support a qualitative comparison.
    Raw fraction numbers and amounts of product cannot establish relative recovery
    or a rate in intact organelles.
  snapshot_sha256: ed35a7a2b4bb199b5a95b26d0b6c67038f35bf917677ba0a898ae1eae6e4ad53
  support: context_only
  accessed_at: '2026-12-29T03:46:34.893780Z'
- evidence_id: lys-matrix-alpha
  kind: primary_source
  reference: PMID:37296670 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/PMC10252432.1.xml
  locator: Results 2.1, first paragraph and Figure 1C–D.
  summary: The authors fused the alpha fragment of beta-galactosidase to protein C
    termini at the native loci. A blue colony on X-gal indicated complementation with
    the omega fragment targeted to the mitochondrial matrix.
  snapshot_sha256: 2dbbadd77aee47e6bad3f445e974578d88b630a95f15ae01d7b77f11e601504e
  support: supports
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-mating
  kind: primary_source
  reference: PMID:37296670 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/PMC10252432.1.xml
  locator: Methods 4.5, C-SWAT Library.
  summary: The donor strain yMS2085 carried the pMS859 alpha cassette. The authors
    mated the resulting tagged collection with BY4742 carrying the mitochondrial omega
    plasmid. They scored the colonies after 72 hours.
  snapshot_sha256: 2dbbadd77aee47e6bad3f445e974578d88b630a95f15ae01d7b77f11e601504e
  support: supports
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-gfp
  kind: primary_source
  reference: PMID:41400464 https://pmc-oa-opendata.s3.amazonaws.com/PMC12707816.1/PMC12707816.1.xml
  locator: Figure 1 and Results on the haploid and diploid BiG Mito-Split collections.
  summary: The nuclear genes carried a C-terminal triple GFP11 tag under the native
    promoter. Mitochondrial DNA encoded GFP1–10. Fluorescence reports access of the
    tagged end to the mitochondrial matrix.
  snapshot_sha256: 05a93a4f1a1e85eafba0153bf2b76d93db18a2650b057bf635dd50a846bd68ca
  support: supports
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-diploid
  kind: primary_source
  reference: PMID:41400464 https://pmc-oa-opendata.s3.amazonaws.com/PMC12707816.1/PMC12707816.1.xml
  locator: Materials and methods, construction of RKY250 and of the diploid BiG Mito-Split
    library.
  summary: The authors mated the mitochondrial DNA-depleted tagged collection with
    RKY250. The negative controls carried the mitochondrial GFP fragment without the
    GFP11 tag.
  snapshot_sha256: 05a93a4f1a1e85eafba0153bf2b76d93db18a2650b057bf635dd50a846bd68ca
  support: supports
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-score
  kind: primary_source
  reference: PMID:41400464 https://pmc-oa-opendata.s3.amazonaws.com/PMC12707816.1/PMC12707816.1.xml
  locator: Materials and methods, secondary screen of 543 selected strains, 123 controls
    and additional strains. Figure 2, figure supplement 1.
  summary: The authors used the red mitochondrial marker to segment the images. They
    expressed median mitochondrial GFP intensity relative to the control mean and
    standard deviation. Scores above five standard deviations counted as confident
    signals.
  snapshot_sha256: 05a93a4f1a1e85eafba0153bf2b76d93db18a2650b057bf635dd50a846bd68ca
  support: supports
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-sensitivity
  kind: primary_source
  reference: PMID:41400464 https://pmc-oa-opendata.s3.amazonaws.com/PMC12707816.1/PMC12707816.1.xml
  locator: Discussion, paragraphs on assay sensitivity and inner membrane proteins.
  summary: Incomplete tagging, tag effects and failure of the fragments to interact
    can limit detection. The authors also consider transient matrix exposure during
    import. The assay alone does not establish steady-state membrane attachment.
  snapshot_sha256: 05a93a4f1a1e85eafba0153bf2b76d93db18a2650b057bf635dd50a846bd68ca
  support: context_only
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-preimport
  kind: primary_source
  reference: PMID:41400464 https://pmc-oa-opendata.s3.amazonaws.com/PMC12707816.1/PMC12707816.1.xml
  locator: Introduction, final paragraph on expression of the two reporter fragments.
  summary: When both reporter genes reside in the nucleus, their products can interact
    in the cytosol before import. Encoding GFP1–10 in mitochondrial DNA avoids this
    ambiguity in the split-GFP screen.
  snapshot_sha256: 05a93a4f1a1e85eafba0153bf2b76d93db18a2650b057bf635dd50a846bd68ca
  support: context_only
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-deletion
  kind: primary_source
  reference: PMID:25628362 https://pmc-oa-opendata.s3.amazonaws.com/PMC4330366.1/PMC4330366.1.xml
  locator: Results, first section and Figure 1C–D, lower growth panel.
  summary: Lys20 lacking residues V399 through I418 retained the adjacent nuclear
    localization signal. Wild-type Lys20 and this deletion variant restored growth
    of lys20Δ lys21Δ cells without lysine. Empty vector and E155A failed this test
    despite growth with lysine.
  snapshot_sha256: 86d79fb57b36641c55ca850d57ac19e08091b24fcaf9fb799dfe019cc1b9d1dd
  support: supports
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-nuclear
  kind: primary_source
  reference: DOI:10.1093/nar/gku1405 https://pmc-oa-opendata.s3.amazonaws.com/PMC4330366.1/supp_gku1405_nar-02575-d-2014-File008.pdf
  locator: Table S2, pLP2365, pLP2558 and pLP2581. Figure S1A–B, p. 5, Lys20 and DAPI
    panels.
  summary: The V399–I418 deletion and E155A gave predominantly nuclear staining, as
    did wild-type Lys20. The K422N targeting control differed. The blots show similar
    expression and faster migration of the deletion variant.
  snapshot_sha256: 3fbb4692cdf5ad78ab89a9af18ca5bdfc11a9fcf7df63fdfa09917662e36a6df
  support: supports
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-positions
  kind: database
  reference: UniProtKB:P48570 https://rest.uniprot.org/uniprotkb/P48570.json
  locator: '#/sequence/value, S288C Lys20, one-based positions 155 and 399–428.'
  summary: The 428-residue reference has glutamate at 155. The interval from Val399
    through Ile418 ends immediately before the segment from Pro419 through Pro426
    that contains Lys422. Removing the final ten residues would remove that segment
    instead.
  snapshot_sha256: 4b44fe027de3924b968d6af1ddf7d8072be96f60926607ea83ee6855a1ad3069
  support: context_only
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-LYS12-blue
  kind: primary_source
  reference: DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip
  locator: Table S8, S. cerevisiae Data, B332:J332 and N332:Q332. Compare Table S2,
    p. 7 of the supplementary PDF.
  summary: YIL094C (LYS12) has a blue colony score (B) with mitochondrial omega in
    column G. Both validation cells in columns I and J are blank, as are the targeting
    and full-length follow-up cells in columns N through Q.
  snapshot_sha256: 37bd180671ba15e99b08e3855bcdaf74580fcd2e54266a616aff7c1d295063a7
  support: supports
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-LYS21-blue
  kind: primary_source
  reference: DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip
  locator: Table S8, S. cerevisiae Data, B2496:J2496 and N2496:Q2496. Compare Table
    S2, p. 11 of the supplementary PDF.
  summary: YDL131W (LYS21) has a blue colony score (B) with mitochondrial omega in
    column G. Both validation cells in columns I and J are blank, as are the targeting
    and full-length follow-up cells in columns N through Q.
  snapshot_sha256: 37bd180671ba15e99b08e3855bcdaf74580fcd2e54266a616aff7c1d295063a7
  support: supports
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-LYS20-blue
  kind: primary_source
  reference: DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip
  locator: Table S8, S. cerevisiae Data, B3606:J3606 and N3606:Q3606. Compare Table
    S2, p. 12 of the supplementary PDF.
  summary: YDL182W (LYS20) has a blue colony score (B) with mitochondrial omega in
    column G. Both validation cells in columns I and J are blank, as are the targeting
    and full-length follow-up cells in columns N through Q.
  snapshot_sha256: 37bd180671ba15e99b08e3855bcdaf74580fcd2e54266a616aff7c1d295063a7
  support: supports
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-ARO8-blue
  kind: primary_source
  reference: DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip
  locator: Table S8, S. cerevisiae Data, B1257:J1257 and N1257:Q1257. Compare Table
    S2, p. 9 of the supplementary PDF.
  summary: YGL202W (ARO8) has a blue colony score (B) with mitochondrial omega in
    column G. Both validation cells in columns I and J are blank, as are the targeting
    and full-length follow-up cells in columns N through Q.
  snapshot_sha256: 37bd180671ba15e99b08e3855bcdaf74580fcd2e54266a616aff7c1d295063a7
  support: supports
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-ACO2-blue
  kind: primary_source
  reference: DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip
  locator: Table S8, S. cerevisiae Data, B1220:J1220 and N1220:Q1220. Compare Table
    S2, p. 9 of the supplementary PDF.
  summary: YJL200C (ACO2) has a blue colony score (B) with mitochondrial omega in
    column G. Both validation cells in columns I and J are blank, as are the targeting
    and full-length follow-up cells in columns N through Q.
  snapshot_sha256: 37bd180671ba15e99b08e3855bcdaf74580fcd2e54266a616aff7c1d295063a7
  support: supports
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-ACO1-blue
  kind: primary_source
  reference: DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip
  locator: Table S8, S. cerevisiae Data, B350:J350 and N350:Q350. Compare Table S2,
    p. 7 of the supplementary PDF.
  summary: YLR304C (ACO1) has a blue colony score (B) with mitochondrial omega in
    column G. Both validation cells in columns I and J are blank, as are the targeting
    and full-length follow-up cells in columns N through Q.
  snapshot_sha256: 37bd180671ba15e99b08e3855bcdaf74580fcd2e54266a616aff7c1d295063a7
  support: supports
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-LYS9-blue
  kind: primary_source
  reference: DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip
  locator: Table S8, S. cerevisiae Data, B950:J950 and N950:Q950. Compare Table S2,
    p. 9 of the supplementary PDF.
  summary: YNR050C (LYS9) has a blue colony score (B) with mitochondrial omega in
    column G. Both validation cells in columns I and J are blank, as are the targeting
    and full-length follow-up cells in columns N through Q.
  snapshot_sha256: 37bd180671ba15e99b08e3855bcdaf74580fcd2e54266a616aff7c1d295063a7
  support: supports
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-BNA3-blue
  kind: primary_source
  reference: DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip
  locator: Table S8, S. cerevisiae Data, B1553:J1553 and N1553:Q1553. Compare Table
    S2, p. 9 of the supplementary PDF.
  summary: YJL060W (BNA3) has a blue colony score (B) with mitochondrial omega in
    column G. Both validation cells in columns I and J are blank, as are the targeting
    and full-length follow-up cells in columns N through Q.
  snapshot_sha256: 37bd180671ba15e99b08e3855bcdaf74580fcd2e54266a616aff7c1d295063a7
  support: supports
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-LYS12-score
  kind: primary_source
  reference: DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx
  locator: Data, A2:R2, plate 1, well C02. See Legend, rows 9–19.
  summary: For YIL094C (LYS12), normalized fluorescence scores in glucose log phase,
    stationary phase, low phosphate, DTT, nitrogen starvation and oleate were 92.45,
    84.70, 35.26, 49.68, 29.95, 75.10, respectively. The authors classified the fusion
    as observed. 6 of the six scores exceeded five standard deviations.
  snapshot_sha256: 79c44e69d3c172ee54ce22648c2d4309633a23c16a6911234c4f14837a4ef6e8
  support: supports
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-ACO2-score
  kind: primary_source
  reference: DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx
  locator: Data, A52:R52, plate 1, well M14. See Legend, rows 9–19.
  summary: For YJL200C (ACO2), normalized fluorescence scores in glucose log phase,
    stationary phase, low phosphate, DTT, nitrogen starvation and oleate were 41.42,
    54.62, 31.47, 26.19, 28.09, 30.46, respectively. The authors classified the fusion
    as observed. 6 of the six scores exceeded five standard deviations.
  snapshot_sha256: 79c44e69d3c172ee54ce22648c2d4309633a23c16a6911234c4f14837a4ef6e8
  support: supports
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-ACO1-score
  kind: primary_source
  reference: DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx
  locator: Data, A11:R11, plate 1, well D06. See Legend, rows 9–19.
  summary: For YLR304C (ACO1), normalized fluorescence scores in glucose log phase,
    stationary phase, low phosphate, DTT, nitrogen starvation and oleate were 67.68,
    125.56, 28.64, 31.16, 20.63, 68.57, respectively. The authors classified the fusion
    as observed. 6 of the six scores exceeded five standard deviations.
  snapshot_sha256: 79c44e69d3c172ee54ce22648c2d4309633a23c16a6911234c4f14837a4ef6e8
  support: supports
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-ODC1-score
  kind: primary_source
  reference: DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx
  locator: Data, A515:R515, plate 1, well K04. See Legend, rows 9–19.
  summary: For YPL134C (ODC1), normalized fluorescence scores in glucose log phase,
    stationary phase, low phosphate, DTT, nitrogen starvation and oleate were 0.56,
    −2.15, 0.50, 1.02, 0.52, 2.82, respectively. The authors classified the fusion
    as not observed. 0 of the six scores exceeded five standard deviations.
  snapshot_sha256: 79c44e69d3c172ee54ce22648c2d4309633a23c16a6911234c4f14837a4ef6e8
  support: context_only
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-BNA3-score
  kind: primary_source
  reference: DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx
  locator: Data, A77:R77, plate 1, well F05. See Legend, rows 9–19.
  summary: For YJL060W (BNA3), normalized fluorescence scores in glucose log phase,
    stationary phase, low phosphate, DTT, nitrogen starvation and oleate were 36.24,
    64.45, 22.02, 26.31, 28.09, 34.75, respectively. The authors classified the fusion
    as observed. 6 of the six scores exceeded five standard deviations.
  snapshot_sha256: 79c44e69d3c172ee54ce22648c2d4309633a23c16a6911234c4f14837a4ef6e8
  support: supports
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-IBA57-score
  kind: primary_source
  reference: DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx
  locator: Data, A269:R269, plate 2, well D14. See Legend, rows 9–19.
  summary: For YJR122W (IBA57), normalized fluorescence scores in glucose log phase,
    stationary phase, low phosphate, DTT, nitrogen starvation and oleate were 8.09,
    13.20, 8.34, 3.18, 5.90, 5.81, respectively. The authors classified the fusion
    as observed. 5 of the six scores exceeded five standard deviations.
  snapshot_sha256: 79c44e69d3c172ee54ce22648c2d4309633a23c16a6911234c4f14837a4ef6e8
  support: supports
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-ISA1-score
  kind: primary_source
  reference: DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx
  locator: Data, A95:R95, plate 1, well P10. See Legend, rows 9–19.
  summary: For YLL027W (ISA1), normalized fluorescence scores in glucose log phase,
    stationary phase, low phosphate, DTT, nitrogen starvation and oleate were 31.44,
    24.84, 34.16, 15.81, 14.19, 29.60, respectively. The authors classified the fusion
    as observed. 6 of the six scores exceeded five standard deviations.
  snapshot_sha256: 79c44e69d3c172ee54ce22648c2d4309633a23c16a6911234c4f14837a4ef6e8
  support: supports
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-ISA2-score
  kind: primary_source
  reference: DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx
  locator: Data, A150:R150, plate 1, well L09. See Legend, rows 9–19.
  summary: For YPR067W (ISA2), normalized fluorescence scores in glucose log phase,
    stationary phase, low phosphate, DTT, nitrogen starvation and oleate were 16.64,
    25.14, 17.88, 17.16, 18.14, 30.11, respectively. The authors classified the fusion
    as observed. 6 of the six scores exceeded five standard deviations.
  snapshot_sha256: 79c44e69d3c172ee54ce22648c2d4309633a23c16a6911234c4f14837a4ef6e8
  support: supports
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-retest
  kind: primary_source
  reference: DOI:10.1093/nar/gku1405 https://pmc-oa-opendata.s3.amazonaws.com/PMC4330366.1/supp_gku1405_nar-02575-d-2014-File008.pdf
  locator: Figure S1C, p. 5, left pair of growth panels. Table S2, pLP2581.
  summary: The V399–I418 deletion again supported growth without lysine in the double
    deletion strain. The growth comparison does not assay product concentration or
    the compartment of synthesis.
  snapshot_sha256: 3fbb4692cdf5ad78ab89a9af18ca5bdfc11a9fcf7df63fdfa09917662e36a6df
  support: context_only
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-separation
  kind: primary_source
  reference: PMID:25628362 https://pmc-oa-opendata.s3.amazonaws.com/PMC4330366.1/PMC4330366.1.xml
  locator: Results, first section and Figure 1D–E.
  summary: The lysine growth test used the strain lacking both homocitrate synthases.
    The separate drug sensitivity comparison used esa1–414. The latter assay does
    not measure lysine synthesis.
  snapshot_sha256: 86d79fb57b36641c55ca850d57ac19e08091b24fcaf9fb799dfe019cc1b9d1dd
  support: context_only
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-GPD1-blue
  kind: primary_source
  reference: DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip
  locator: Table S8, S. cerevisiae Data, B1964:J1964 and N1964:Q1964. Compare Table
    S2, p. 10 of the supplementary PDF.
  summary: YDL022W (GPD1) has a blue colony score (B) with mitochondrial omega in
    column G. Both validation cells in columns I and J are blank, as are the targeting
    and full-length follow-up cells in columns N through Q.
  snapshot_sha256: 37bd180671ba15e99b08e3855bcdaf74580fcd2e54266a616aff7c1d295063a7
  support: context_only
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-MDH3-score
  kind: primary_source
  reference: DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx
  locator: Data, A744:R744, plate 2, well L17. See Legend, rows 9–19.
  summary: For YDL078C (MDH3), normalized fluorescence scores in glucose log phase,
    stationary phase, low phosphate, DTT, nitrogen starvation and oleate were −1.32,
    2.32, −0.87, −0.45, 0.22, −0.23, respectively. The authors classified the fusion
    as not observed. 0 of the six scores exceeded five standard deviations.
  snapshot_sha256: 79c44e69d3c172ee54ce22648c2d4309633a23c16a6911234c4f14837a4ef6e8
  support: context_only
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-counts
  kind: primary_source
  reference: DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip
  locator: Table S8, G5:G5168 and I5:J5168. Compare the supplementary PDF, Tables
    S1 and S2, pp. 6–15.
  summary: Table S2 lists 396 distinct ORFs. The workbook assigns blue to 386 and
    white to ten of these. Only the explicit mitochondrial score in column G counts
    as a genomic screen result. The adjacent GFP intensity comes from a different
    assay.
  snapshot_sha256: 37bd180671ba15e99b08e3855bcdaf74580fcd2e54266a616aff7c1d295063a7
  support: context_only
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-blank
  kind: primary_source
  reference: DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip
  locator: Table S8, B936:J936, B996:J996, B2823:J2823, B3299:J3299 and B3826:J3826.
  summary: The genomic screen score is blank for YJR122W (CAF17), LYS2, LYS4, LYS1
    and YER152C. Blank cells differ from recorded white colonies. The CAF17 name corresponds
    to IBA57.
  snapshot_sha256: 37bd180671ba15e99b08e3855bcdaf74580fcd2e54266a616aff7c1d295063a7
  support: context_only
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-alias
  kind: database
  reference: UniProtKB:P47158 https://rest.uniprot.org/uniprotkb/P47158.json
  locator: '#/genes/0, geneName, synonyms and orderedLocusNames.'
  summary: In the reference strain, IBA57 has the synonym CAF17 and systematic name
    YJR122W. The two reporter tables use different names for that same gene.
  snapshot_sha256: af2f67b099c1946afb5cad5244f88276db30f669f10903677a3d0be8b713e8ab
  support: context_only
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-subset
  kind: primary_source
  reference: DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx
  locator: Data, A2:C769, Q2:S769. Compare Legend and strain selection in the Results.
  summary: The 768 rows include 543 primary selections, 123 controls, 100 additional
    strains and two empty wells. Lys20, Lys21, Aro8, Lys9 and Gpd1 lack a quantitative
    row under either identifier. Their absence supplies no negative test of matrix
    access.
  snapshot_sha256: 79c44e69d3c172ee54ce22648c2d4309633a23c16a6911234c4f14837a4ef6e8
  support: context_only
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-matrix-overlap
  kind: primary_source
  reference: DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx
  locator: Data, rows 2, 11, 52 and 77, columns A, B and S.
  summary: The four rows for Lys12, Aco1, Aco2 and Bna3 mark the earlier screen as
    found. This annotation points to the Mark results. Only the six fluorescence scores
    represent an additional localization measurement.
  snapshot_sha256: 79c44e69d3c172ee54ce22648c2d4309633a23c16a6911234c4f14837a4ef6e8
  support: context_only
  accessed_at: '2026-12-29T04:48:20.163611Z'
- evidence_id: lys-shuttle-identity11
  kind: database
  reference: UniProtKB:Q12462 https://www.uniprot.org/uniprotkb/Q12462/entry
  locator: Reviewed Q12462, genes[0], organism, sequence and uniProtKBCrossReferences[24].
  summary: The 236-residue S288C protein PMP27 is encoded by PEX11 (YOL147C). The
    entry also lists PMP24 and maps the protein to SGD S000005507.
  snapshot_sha256: 54b87d9c2719a72698163ce15fb1ccaa4c6d816b857d052f91227709ed78a0ac
  support: supports
  accessed_at: '2026-12-29T07:32:20.403527Z'
- evidence_id: lys-shuttle-identity25
  kind: database
  reference: UniProtKB:Q02969 https://www.uniprot.org/uniprotkb/Q02969/entry
  locator: Reviewed Q02969, genes[0], organism, sequence and uniProtKBCrossReferences[20].
  summary: The reviewed S288C entry assigns the 394-residue Pex25 protein to YPL112C
    and SGD S000006033. This distinguishes Pex25 from the related Pex27.
  snapshot_sha256: 958eb31e1b4d106557b0825ba976ea2410bfcd856fbe449b330f536198d17d0d
  support: supports
  accessed_at: '2026-12-29T07:32:20.403527Z'
- evidence_id: lys-shuttle-membrane
  kind: primary_source
  reference: PMID:14517338 https://pubmed.ncbi.nlm.nih.gov/14517338/
  locator: Europe PMC MED 14517338, resultList.result[0].abstractText, opening localization
    and deletion comparisons.
  summary: The authors localized Pex11, Pex25 and Pex27 to the peroxisomal membrane.
    Loss of any one enlarged peroxisomes. An effect on organelle structure could contribute
    to a metabolic phenotype.
  snapshot_sha256: e467b62d644ee983d2c23cf3cc86129ce3247e41c7e8b44a8dd107704f78d705
  support: supports
  accessed_at: '2026-12-29T07:32:20.403527Z'
- evidence_id: lys-shuttle-spots
  kind: primary_source
  reference: PMID:12135984 https://pubmed.ncbi.nlm.nih.gov/12135984/
  locator: Smith et al., p. 265, Figure 5B, Pex11-pA and Pex25-pA rows and legend.
  summary: In oleate-induced haploid yeast, the punctate patterns of the Pex11 and
    Pex25 protein A fusions overlapped the peroxisomal marker DsRed-PTS1. The authors
    detected the protein A tags by immunofluorescence.
  snapshot_sha256: 1675a5e187bd855cd4f7b40f07f66ff4c94f2925406a0159b020272905800c33
  support: supports
  accessed_at: '2026-12-29T07:32:20.403527Z'
- evidence_id: lys-shuttle-fraction
  kind: primary_source
  reference: PMID:12135984 https://pubmed.ncbi.nlm.nih.gov/12135984/
  locator: Smith et al., p. 265, Figure 6A, lanes 20kgP, Ti8S, Ti8P, CO₃S and CO₃P.
  summary: Both Pex11-pA and Pex25-pA sedimented with membranes after lysis and were
    released by carbonate. The integral membrane control Pex13-pA remained in the
    pellet. The extraction supports peripheral association under these conditions.
  snapshot_sha256: 1675a5e187bd855cd4f7b40f07f66ff4c94f2925406a0159b020272905800c33
  support: supports
  accessed_at: '2026-12-29T07:32:20.403527Z'
- evidence_id: lys-shuttle-gradient
  kind: primary_source
  reference: PMID:12135984 https://pubmed.ncbi.nlm.nih.gov/12135984/
  locator: Smith et al., p. 265, Figure 6B, fractions 1–11, Fox2p and Sdh2 controls.
  summary: Pex25-pA peaked in fraction 3 with the peroxisomal marker Fox2p. The mitochondrial
    marker Sdh2 peaked later in the gradient. Only Pex25 of the two candidate transport
    proteins was shown in this panel.
  snapshot_sha256: 1675a5e187bd855cd4f7b40f07f66ff4c94f2925406a0159b020272905800c33
  support: supports
  accessed_at: '2026-12-29T07:32:20.403527Z'
- evidence_id: lys-shuttle-pore
  kind: primary_source
  reference: PMID:26597702 https://pubmed.ncbi.nlm.nih.gov/26597702/
  locator: Europe PMC MED 26597702, resultList.result[0].abstractText, Pex11 conductance
    and selectivity.
  summary: Mindthoff and colleagues report a yeast Pex11 channel conductance of 4.1
    nS in 1 M KCl and a potassium to chloride permeability ratio of 1.85. Neither
    value specifies the permeability of a dicarboxylate.
  snapshot_sha256: 204eedaf38361fd3a8f55b59d58164324c46f9c1206ca08f22c1f6fa8e281073
  support: supports
  accessed_at: '2026-12-29T07:32:20.403527Z'
- evidence_id: lys-shuttle-radius
  kind: primary_source
  reference: PMID:26597702 https://pubmed.ncbi.nlm.nih.gov/26597702/
  locator: Europe PMC MED 26597702, resultList.result[0].abstractText, pore size estimate.
  summary: The estimated pore radius of about 0.6 nm led the authors to propose passage
    of small solutes. The size estimate does not identify the substrate or its direction
    of movement.
  snapshot_sha256: 204eedaf38361fd3a8f55b59d58164324c46f9c1206ca08f22c1f6fa8e281073
  support: context_only
  accessed_at: '2026-12-29T07:32:20.403527Z'
- evidence_id: lys-shuttle-malate
  kind: authority
  reference: GO:0015140 https://www.ebi.ac.uk/QuickGO/term/GO:0015140
  locator: QuickGO GO:0015140, results[0], name, aspect and definition.text.
  summary: The molecular function describes transfer of malate across a membrane.
    The definition specifies neither the membrane nor a coupling partner or physiological
    direction.
  snapshot_sha256: 94ccffce28b0440a7231fe2a17581cd52c2b292f2d649edd0e5e43ed06be2c6d
  support: context_only
  accessed_at: '2026-12-29T07:32:20.403527Z'
- evidence_id: lys-shuttle-oxaloacetate
  kind: authority
  reference: GO:0015131 https://www.ebi.ac.uk/QuickGO/term/GO:0015131
  locator: QuickGO GO:0015131, results[0], name, aspect and definition.text.
  summary: This molecular function covers oxaloacetate passage across a membrane.
    The term alone cannot establish the source compartment, mechanism or protein.
  snapshot_sha256: a6474b3a4ba42ac434ba502ebb22365a8548b4c0df7ce21207762b216f60d304
  support: context_only
  accessed_at: '2026-12-29T07:32:20.403527Z'
- evidence_id: lys-shuttle-diagram
  kind: primary_source
  reference: PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/
  locator: Van Roermund et al., p. 2, Figure 1A, right side of the peroxisome and
    legend.
  summary: The proposed cycle sends malate from the peroxisome to the cytosol and
    returns oxaloacetate to the peroxisome. The drawing marks the membrane protein
    with a question mark. It supplies no exchange stoichiometry.
  snapshot_sha256: 3c5963baefc626870bbd19979948cb45eb43f7488b3f7d80db0b892b2db3e017
  support: context_only
  accessed_at: '2026-12-29T07:32:20.403527Z'
- evidence_id: lys-shuttle-isozyme
  kind: primary_source
  reference: PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/
  locator: Van Roermund et al., Figure 1A on p. 2 and Discussion on p. 9, malate shuttle.
  summary: Figure 1A labels the enzyme on the cytosolic side Mdh1p. The Discussion
    pairs Mdh3p with Mdh2p. The figure cannot settle the isozyme assignment.
  snapshot_sha256: 3c5963baefc626870bbd19979948cb45eb43f7488b3f7d80db0b892b2db3e017
  support: context_only
  accessed_at: '2026-12-29T07:32:20.403527Z'
- evidence_id: lys-shuttle-indirect
  kind: primary_source
  reference: PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/
  locator: Van Roermund et al., p. 6, Results, rationale preceding Figure 5A.
  summary: The authors used cellular readouts because isolated peroxisomes were permeable
    to small solutes. The experiments do not measure transit of labeled malate or
    oxaloacetate through an individual protein.
  snapshot_sha256: 3c5963baefc626870bbd19979948cb45eb43f7488b3f7d80db0b892b2db3e017
  support: context_only
  accessed_at: '2026-12-29T07:32:20.403527Z'
- evidence_id: lys-shuttle-background
  kind: primary_source
  reference: PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/
  locator: Van Roermund et al., p. 6, Figure 5A, gpd1 and mdh3 backgrounds and Results.
  summary: Removing Pex11 further reduced oleate oxidation in cells lacking Gpd1.
    Cells lacking Mdh3 showed little additional change on loss of Pex11. The authors
    infer a contribution to the Mdh3 shuttle.
  snapshot_sha256: 3c5963baefc626870bbd19979948cb45eb43f7488b3f7d80db0b892b2db3e017
  support: supports
  accessed_at: '2026-12-29T07:32:20.403527Z'
- evidence_id: lys-shuttle-residual
  kind: primary_source
  reference: PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/
  locator: Van Roermund et al., p. 6, Figure 5A–B and right column, residual oleate
    oxidation.
  summary: Cells lacking Pex11 and Gpd1 retained more activity than cells lacking
    Mdh3 and Gpd1. The authors report 45%, 76% and 29% of wild-type oleate oxidation
    for loss of Pex11, Pex25 and both proteins, respectively.
  snapshot_sha256: 3c5963baefc626870bbd19979948cb45eb43f7488b3f7d80db0b892b2db3e017
  support: supports
  accessed_at: '2026-12-29T07:32:20.403527Z'
- evidence_id: lys-shuttle-bypass
  kind: primary_source
  reference: PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/
  locator: Van Roermund et al., p. 6, Figure 5B, mutant rows with and without PMP47.
  summary: The Debaryomyces hansenii redox carrier Pmp47 restored oleate oxidation
    in each single deletion and the pex11 pex25 double deletion. This bypass supports
    a redox defect without identifying which solute each native protein carries.
  snapshot_sha256: 3c5963baefc626870bbd19979948cb45eb43f7488b3f7d80db0b892b2db3e017
  support: supports
  accessed_at: '2026-12-29T07:32:20.403527Z'
- evidence_id: lys-shuttle-reporter
  kind: primary_source
  reference: PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/
  locator: Van Roermund et al., pp. 6–7, Figure 5C, palmitate experiment and corresponding
    Results.
  summary: The authors used a peroxisome-targeted human CPT2 reporter to compare hydroxy
    and keto C16 carnitine esters. The ratio rose after loss of Mdh3 or Pex11 and
    rose further in the pex11 pex25 double deletion relative to pex11 alone. This
    readout does not measure NAD directly.
  snapshot_sha256: 3c5963baefc626870bbd19979948cb45eb43f7488b3f7d80db0b892b2db3e017
  support: supports
  accessed_at: '2026-12-29T07:32:20.403527Z'
- evidence_id: lys-shuttle-contrast
  kind: primary_source
  reference: PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/
  locator: Van Roermund et al., p. 6, Figure 5C, pex25, pex11 and WT rows without
    PMP47, and p. 7 Results.
  summary: The pex25 single deletion did not show the increased reporter ratio seen
    with loss of Pex11. The authors infer a smaller role for Pex25 from the double
    deletion and the redox bypass. The figure reports four technical replicates.
  snapshot_sha256: 3c5963baefc626870bbd19979948cb45eb43f7488b3f7d80db0b892b2db3e017
  support: context_only
  accessed_at: '2026-12-29T07:32:20.403527Z'
- evidence_id: gpdcycle-id
  kind: database
  reference: UniProtKB:P41911 https://rest.uniprot.org/uniprotkb/P41911.json
  locator: '#/organism/taxonId, /genes/0, /sequence, /entryAudit and /uniProtKBCrossReferences/6,
    /19, /22.'
  summary: The reviewed 440-residue S288C protein Gpd2 maps to YOL059W on chromosome
    XV, SGD S000005420, GeneID 854095 and NP_014582.1.
  snapshot_sha256: 510113d3a25009ec01ec3e7f4783e632116e9ddfdfd98efcae65cfad3f878331
  support: supports
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-caution
  kind: database
  reference: UniProtKB:P41911 https://rest.uniprot.org/uniprotkb/P41911.json
  locator: '#/comments/8–9, /features/0 and /uniProtKBCrossReferences/0.'
  summary: The entry flags a frameshift in CAA84532.1 and uncertainty between Met-1
    and Met-49 as the initiator. The transit peptide at residues 1–16 is predicted.
    The sequence record cannot establish which start a particular construct used.
  snapshot_sha256: 510113d3a25009ec01ec3e7f4783e632116e9ddfdfd98efcae65cfad3f878331
  support: context_only
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-clone
  kind: primary_source
  reference: PMID:7476212 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A7476212+AND+SRC%3AMED&resultType=core&format=json
  locator: MED 7476212, abstract, clone length, mapping and dosage tests.
  summary: The report describes a 384-residue protein and assigns GPD2 to chromosome
    VII. It also describes hybridization on chromosome XV and a small increase in
    dehydrogenase activity on overexpression. These historical coordinates differ
    from the current S288C assignment.
  snapshot_sha256: bdcd70257e90a4844489223fa7fa74aede97e0a5b268b71dc95cffa3e6b9ba29
  support: context_only
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-annot
  kind: database
  reference: UniProtKB:P41911 https://rest.uniprot.org/uniprotkb/P41911.json
  locator: '#/comments/1/reaction and /comments/2/kineticParameters.'
  summary: The reviewed Gpd2 entry links EC 1.1.1.8 to the undirected Rhea reaction
    11092. The cited study is PMID 9171333. Its kinetic constants concern NADH and
    dihydroxyacetone phosphate.
  snapshot_sha256: 510113d3a25009ec01ec3e7f4783e632116e9ddfdfd98efcae65cfad3f878331
  support: supports
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-comp
  kind: database
  reference: UniProtKB:P41911 https://rest.uniprot.org/uniprotkb/P41911.json
  locator: '#/comments/3/subcellularLocations.'
  summary: UniProt lists cytoplasm and mitochondrion for Gpd2. These annotations neither
    quantify the two pools nor specify the direction of the reaction in either compartment.
  snapshot_sha256: 510113d3a25009ec01ec3e7f4783e632116e9ddfdfd98efcae65cfad3f878331
  support: supports
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-profile
  kind: primary_source
  reference: DOI:10.1016/j.celrep.2017.06.014 https://doi.org/10.1016/j.celrep.2017.06.014
  locator: Results - Summary of Study, row 5790, columns A, B, F, H and BH–BJ.
  summary: YOL059W, P41911 and GPD2 occur together. The sequence matches all 440 residues
    of the reviewed protein. The submitochondrial group is 1237 and the confidence
    field is true, but the adjacent location field is empty.
  snapshot_sha256: 6ba5e58d420dccfa4369e75ce1c33796197fb236ac579bf43088004443da64e7
  support: supports
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-purify
  kind: primary_source
  reference: PMID:1499720 https://doi.org/10.1016/0014-5793(92)81259-O
  locator: Printed pp. 130–131, sections 2.1–2.3 and 3.2, Table I and Figure 1.
  summary: The authors fractionated a salt-stressed H44-3D yeast extract and report
    178-fold purification. The preparation gave one band near 42 kDa under denaturing
    conditions. This experiment did not distinguish the two genes.
  snapshot_sha256: 81b5333d510b67ed64fba498812d98d638d4dc876055d001a05b7c3b05c0fde7
  support: supports
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-rate
  kind: primary_source
  reference: PMID:1499720 https://doi.org/10.1016/0014-5793(92)81259-O
  locator: Printed p. 131, section 3.3, comparison of the two directions at pH 7.0.
  summary: At pH 7 the purified yeast enzyme oxidized glycerol 3-phosphate at 3% of
    the rate of dihydroxyacetone phosphate reduction. The comparison measures activity
    in vitro.
  snapshot_sha256: 81b5333d510b67ed64fba498812d98d638d4dc876055d001a05b7c3b05c0fde7
  support: supports
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-coenzyme
  kind: primary_source
  reference: PMID:1499720 https://doi.org/10.1016/0014-5793(92)81259-O
  locator: Printed p. 131, section 3.3 and Table II.
  summary: Reduction of dihydroxyacetone phosphate was fastest at pH 7.6. NADPH failed
    to replace NADH. The reported apparent Km values were 0.023 mM for NADH and 0.54
    mM for dihydroxyacetone phosphate.
  snapshot_sha256: 81b5333d510b67ed64fba498812d98d638d4dc876055d001a05b7c3b05c0fde7
  support: supports
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-dosage
  kind: primary_source
  reference: DOI:10.1128/mcb.14.6.4135-4144.1994 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b464/358779/1a905ca4cd50/molcellb00006-0619.png
  locator: Printed p. 4137, Results, predicted sequence and comparison of multicopy
    GPD1 and deletion strains, referring to Tables 1–2.
  summary: The predicted 391-residue protein agreed in mass with the purified enzyme.
    Multicopy GPD1 increased NADH-dependent activity about fivefold to sevenfold.
    Deletion left low but detectable activity. The authors distinguished the mitochondrial
    FAD-dependent enzyme.
  snapshot_sha256: 70d27111ada205c453ef530931deaa2c693d670da8cc647f6da2e72a4d966556
  support: supports
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-antibody
  kind: primary_source
  reference: DOI:10.1128/mcb.14.6.4135-4144.1994 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b464/358779/1a905ca4cd50/molcellb00006-0619.png
  locator: Printed p. 4137, antibody methods and Results paragraph referring to Figure
    3 and reference 3.
  summary: Antiserum raised against the previously purified enzyme detected more protein
    with multicopy GPD1. The signal became undetectable in the deletion strain even
    though some activity remained.
  snapshot_sha256: 70d27111ada205c453ef530931deaa2c693d670da8cc647f6da2e72a4d966556
  support: supports
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-kinetics
  kind: primary_source
  reference: PMID:9171333 https://doi.org/10.1093/emboj/16.9.2179
  locator: Printed p. 2181, kinetic comparison of Gpd2 and previously purified Gpd1.
  summary: The authors report apparent Km values for Gpd2 of 0.018 mM for NADH and
    0.86 mM for dihydroxyacetone phosphate. They attribute the earlier purified enzyme
    measurements, including those of Albertyn and colleagues in 1992, to Gpd1.
  snapshot_sha256: 0bcd7b98ba2d21be08f12d2986cd8e4355ccf4cf0974ae01288ac5305b2b8c0a
  support: supports
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-extract
  kind: primary_source
  reference: PMID:9171333 https://doi.org/10.1093/emboj/16.9.2179
  locator: Printed p. 2186, enzyme activity methods, paragraph on the Gpd2 kinetic
    measurements.
  summary: The authors desalted a crude extract from yeast lacking GPD1 and varied
    dihydroxyacetone phosphate and NADH at pH 6.5. This experiment tests the reductive
    direction in a mixed preparation.
  snapshot_sha256: 0bcd7b98ba2d21be08f12d2986cd8e4355ccf4cf0974ae01288ac5305b2b8c0a
  support: supports
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-rescue
  kind: primary_source
  reference: PMID:15210723 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A15210723+AND+SRC%3AMED&format=json&resultType=core
  locator: MED 15210723, abstract, respiratory deficiency and nutrient supplementation.
  summary: The authors report growth rescue by acetoin, lysine or glutamic acid/glutamine
    in respiratory-deficient yeast lacking Cox18 and Gpd2. The authors relate rescue
    to the burden of mitochondrial NADH production during biosynthesis.
  snapshot_sha256: da8c26dc3bfaacebfe7241405e29f7273803ee28b931aa36d112334b759f2468
  support: context_only
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-preseq
  kind: primary_source
  reference: PMID:15210723 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A15210723+AND+SRC%3AMED&format=json&resultType=core
  locator: MED 15210723, abstract, targeting and distribution of Gpd2 and Gpd1.
  summary: The authors found the Gpd2 presequence sufficient for mitochondrial targeting.
    They report a shift of Gpd1 toward peroxisomes in respiratory-deficient yeast
    and propose that the two enzymes differ in access to mitochondrial NADH.
  snapshot_sha256: da8c26dc3bfaacebfe7241405e29f7273803ee28b931aa36d112334b759f2468
  support: supports
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-cyto
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8 https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM4_ESM.xlsx
  locator: Supplementary Data 1, (A) rows 2122 and 2830, (B) rows 2306 and 3112, columns
    A–G and M, (C) rows 467 and 476.
  summary: Across six maps the mean cytosolic recovery was 0.8804 for Gpd2 (SD 0.0060)
    and 0.8647 for Gpd1 (SD 0.0051). Both classifier calls for cytosol had low confidence.
    The fraction estimates and classifier calls are distinct results.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-membrane
  kind: primary_source
  reference: DOI:10.1038/s41467-017-00359-0 https://pmc-oa-opendata.s3.amazonaws.com/PMC5561175.1/41467_2017_359_MOESM7_ESM.xlsx
  locator: Supplementary Data 5, GPD2 row 296, columns A–B, D–E, H, L and O.
  summary: For YOL059W, the sonication and carbonate ratios are 0.3787 and 6.5813.
    The peripheral class has a score of 0.9309 and a matching flag. A separate column
    assigns the protein to the inner membrane.
  snapshot_sha256: b31619df13a0b0b321f9f0e38b425e83f87534ad8ca1c7d454a356eb78f1d1f7
  support: supports
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-apex
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, MR6 IMS - MR6 Su9 row 273 and MR6 Matrix - MR6 mock row 97,
    columns A–G.
  summary: The Gpd2 log fold change was −3.3961 for intermembrane space versus matrix
    labeling and +4.2866 for matrix labeling versus mock. The respective reported
    P values were 4.08 × 10⁻⁹ and 6.61 × 10⁻¹⁰.
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-signal
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, Normalized signal sum, row 882, identifiers A–D and all MR6
    and WT replicate columns.
  summary: For P41911, each of four Su9 matrix signals exceeded every intermembrane
    space signal in the same strain in both MR6 and W303. Only two MR6 mock values
    were numeric. All W303 mock values were missing.
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-split
  kind: primary_source
  reference: DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip
  locator: Table S8. S. cerevisiae Data, rows 487 and 1964, columns B–J.
  summary: The earlier studies column lists Gpd2 as dual with inner membrane localization.
    Its C-SWAT field is blank. Gpd1 has a blue C-SWAT call despite an earlier nonmitochondrial
    classification. The validation fields do not confirm this Gpd1 result.
  snapshot_sha256: 37bd180671ba15e99b08e3855bcdaf74580fcd2e54266a616aff7c1d295063a7
  support: supports
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-equation
  kind: database
  reference: RHEA:11093 https://www.rhea-db.org/rhea/11093
  locator: Rhea 142 RDF, 11093, equation, status, substrates, products and isChemicallyBalanced.
  summary: The approved oxidation consumes sn-glycerol 3-phosphate and NAD(+) and
    produces dihydroxyacetone phosphate, NADH and H(+). The coefficients are one.
    The ionic forms balance in charge and elements.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-pair
  kind: database
  reference: RHEA:11093 https://www.rhea-db.org/rhea/11093
  locator: Rhea 142 RDF, 11092 directional forms, citations of 11093 and 11094, and
    sides 11092_L and 11092_R.
  summary: The oxidative and reductive directions share master 11092 and both cite
    PMID 1499720. Opposite orientations of the same chemistry do not determine the
    net direction in yeast.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: context_only
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-57597
  kind: database
  reference: RHEA:11093 https://www.rhea-db.org/rhea/11093
  locator: Rhea 142 RDF, 11093 substrates, 11092_L, participant and compound link
    to CHEBI:57597.
  summary: The input side of the oxidation contains one sn-glycerol 3-phosphate(2-)
    (CHEBI:57597).
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-57540
  kind: database
  reference: RHEA:11093 https://www.rhea-db.org/rhea/11093
  locator: Rhea 142 RDF, 11093 substrates, 11092_L, participant and compound link
    to CHEBI:57540.
  summary: The input side of the oxidation contains one NAD(1-) (CHEBI:57540).
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-57642
  kind: database
  reference: RHEA:11093 https://www.rhea-db.org/rhea/11093
  locator: Rhea 142 RDF, 11093 products, 11092_R, participant and compound link to
    CHEBI:57642.
  summary: The output side of the oxidation contains one glycerone phosphate(2-) (CHEBI:57642).
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-57945
  kind: database
  reference: RHEA:11093 https://www.rhea-db.org/rhea/11093
  locator: Rhea 142 RDF, 11093 products, 11092_R, participant and compound link to
    CHEBI:57945.
  summary: The output side of the oxidation contains one NADH(2-) (CHEBI:57945).
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-15378
  kind: database
  reference: RHEA:11093 https://www.rhea-db.org/rhea/11093
  locator: Rhea 142 RDF, 11093 products, 11092_R, participant and compound link to
    CHEBI:15378.
  summary: The output side of the oxidation contains one hydron (CHEBI:15378).
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-gterm
  kind: database
  reference: GO:0015169 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0015169
  locator: QuickGO GO:0015169, results[0], name, aspect and definition.text.
  summary: This molecular function describes movement of glycerol 3-phosphate across
    a membrane. It does not determine which membrane the substrate crosses or which
    protein mediates movement.
  snapshot_sha256: fcab5d334e20b6e06a590bcc5081a080d0ae7c2bf3479515992268cc2a2d6041
  support: supports
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-dterm
  kind: database
  reference: GO:0071917 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0071917
  locator: QuickGO GO:0071917, results[0], name, aspect and definition.text.
  summary: The activity transfers a triose phosphate across a membrane. It covers
    a class of substrates. The proposed yeast cycle identifies the particular triose
    phosphate.
  snapshot_sha256: 3071d7a214384f3839442ef5280c12abab5f7bc147791fb93d0d090f44cb21a9
  support: supports
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-perox
  kind: primary_source
  reference: PMID:28928432 https://pubmed.ncbi.nlm.nih.gov/28928432/
  locator: Figure 1B, lower cycle, left of the peroxisomal membrane.
  summary: The peroxisomal arm of the model couples reduction of dihydroxyacetone
    phosphate by Gpd1 to oxidation of NADH. Figure 1A places this recycling beside
    the NAD-dependent Lys1 step.
  snapshot_sha256: e7abf4105cdbb396e1dcc8162ea7b383a4c6f7fbb17b92f89f71fe97fa8ccdbc
  support: supports
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-oxid
  kind: primary_source
  reference: PMID:28928432 https://pubmed.ncbi.nlm.nih.gov/28928432/
  locator: Figure 1B, lower cycle, cytosolic enzyme and cofactor arrows.
  summary: The authors place Gpd1 or Gpd2 on the cytosolic side and draw oxidation
    of glycerol 3-phosphate to dihydroxyacetone phosphate with reduction of NAD. The
    diagram proposes the reaction without assigning a contribution to each protein.
  snapshot_sha256: e7abf4105cdbb396e1dcc8162ea7b383a4c6f7fbb17b92f89f71fe97fa8ccdbc
  support: supports
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-exit
  kind: primary_source
  reference: PMID:28928432 https://pubmed.ncbi.nlm.nih.gov/28928432/
  locator: Figure 1B, lower cycle, arrow crossing the membrane at glycerol 3-P.
  summary: The proposed cycle moves glycerol 3-phosphate from the peroxisome to the
    cytosol. The crossing in the diagram has no protein name.
  snapshot_sha256: e7abf4105cdbb396e1dcc8162ea7b383a4c6f7fbb17b92f89f71fe97fa8ccdbc
  support: supports
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-entry
  kind: primary_source
  reference: PMID:28928432 https://pubmed.ncbi.nlm.nih.gov/28928432/
  locator: Figure 1B, lower cycle, arrow crossing the membrane at DHAP.
  summary: The proposed return step brings dihydroxyacetone phosphate from the cytosol
    into the peroxisome. The diagram specifies neither the transport protein nor coupling
    to the outward step.
  snapshot_sha256: e7abf4105cdbb396e1dcc8162ea7b383a4c6f7fbb17b92f89f71fe97fa8ccdbc
  support: supports
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-index
  kind: primary_source
  reference: MED-1499720 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A1499720+AND+SRC%3AMED&resultType=core&format=json
  locator: Europe PMC MED 1499720, abstract and DOI.
  summary: The indexed abstract agrees with the publisher copy on the strain, the
    178-fold purification and the relative oxidation rate at pH 7. These are two versions
    of one study.
  snapshot_sha256: aae1befd56ed63c66a778ef83df48e92c64133ec1dea3297fb70f5cfb904613f
  support: context_only
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-table
  kind: primary_source
  reference: clone-table https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b464/358779/4ffff5b4ed7d/molcellb00006-0621.png
  locator: PMC358779, printed p. 4139, Table 1, zero-hour column, and Table 2.
  summary: Specific activities at zero hours were 65 in wild type, 2 in the deletion
    and 430 in the multicopy strain, in nmol NADH oxidized per minute per mg. Table
    2 uses a separate mitochondrial FAD-dependent assay.
  snapshot_sha256: 3dcc541786d1b250b9d8008882e0d7d2b435c5097c44fa0d71d9e3df0527708f
  support: supports
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-blot
  kind: primary_source
  reference: clone-blot https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b464/358779/206f875a84be/molcellb00006-0622.png
  locator: PMC358779, printed p. 4140, Figure 3 legend, lanes 1–5.
  summary: The blot compares wild type, the deletion and the multicopy transformant.
    The deletion lane is from stressed cells. The authors used antibody to purified
    NAD-dependent enzyme and monitored hexokinase as a loading control.
  snapshot_sha256: 2a16607174b9fc6c0fd9bdc610168659db6e8fdb6013c54ebd6873f7ffce30e9
  support: supports
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-citation
  kind: primary_source
  reference: clone-ref https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b464/358779/906a532690d2/molcellb00006-0625.png
  locator: PMC358779, printed p. 4143, reference 3.
  summary: The 1994 paper cites the 1992 Albertyn, van Tonder and Prior purification
    in FEBS Letters 308, pages 130–132. This identifies the earlier preparation cited
    in the antibody experiment.
  snapshot_sha256: dad933cb447e19b5246050fa3f38e541f0f07cf5615fe296b9fc1055904a456d
  support: context_only
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-acetoin
  kind: primary_source
  reference: PMID:8979347 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A8979347+AND+SRC%3AMED&resultType=core&format=json
  locator: Europe PMC MED 8979347, abstract, anaerobic shift and HPLC.
  summary: The authors measured acetoin reduction to butanediol and increased carbon
    dioxide evolution in the double deletion strain. Rescue by an alternative electron
    acceptor can occur without the proposed peroxisomal cycle.
  snapshot_sha256: 6dcc0f0f26759855c8c36d84283840dd19149e8bcd8f9a7da487b08457cd133e
  support: context_only
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: gpdcycle-ratios
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5561175.1/41467_2017_359_MOESM4_ESM.xlsx
  locator: Supplementary Data 2, sheet Supplementaryl Data 2, row 204, columns A–B
    and D–E.
  summary: The mean sonication and carbonate ratios for Gpd2 match row 296 of Supplementary
    Data 5. These tables describe the same fractionation study. Some individual experiment
    fields are missing.
  snapshot_sha256: 92817f80b8f41954a4379cd073a50efe3e829756663eedf792f718545d518a6b
  support: context_only
  accessed_at: '2026-12-29T10:32:00.233344Z'
- evidence_id: lys-yhm2-protein
  kind: database
  reference: UniProtKB:Q04013 https://www.uniprot.org/uniprotkb/Q04013/entry
  locator: Q04013, genes[0], organism, sequence and UniProtKB cross-references 20,
    32 and 35.
  summary: The 314-residue S288C protein is encoded by YHM2 (YMR241W, SGD S000004854).
    The entry links it to the inner mitochondrial membrane and to citrate exchange
    with 2-oxoglutarate.
  snapshot_sha256: c7bebe3c9a5d22be200f1016f6a92475641b2b5724a0040a0b4a7410e436417e
  support: supports
  accessed_at: '2026-12-29T12:27:05.171788Z'
- evidence_id: lys-yhm2-term
  kind: database
  reference: GO:0180056 https://www.ebi.ac.uk/QuickGO/term/GO:0180056
  locator: QuickGO result 0, preferred name, molecular function aspect, definition
    and PMID cross-reference.
  summary: GO:0180056 represents citrate moving in one direction and 2-oxoglutarate
    moving in the other. The definition misspells the latter on both sides. The preferred
    name and the cited yeast experiment identify the substrate.
  snapshot_sha256: 9d7717a4afa4e1d8aaaa86ee16b12b30411f5ebf531420aa5f02f6bdfe73dbb9
  support: supports
  accessed_at: '2026-12-29T12:27:05.171788Z'
- evidence_id: lys-yhm2-inner
  kind: primary_source
  reference: PMID:9742088 https://pubmed.ncbi.nlm.nih.gov/9742088/
  locator: Abstract, localization and DNA association of the 314-residue Yhm2 protein.
  summary: The authors located yeast Yhm2 in the mitochondrial inner membrane and
    reported association with mitochondrial DNA. The localization result provides
    no measurement of metabolite transport.
  snapshot_sha256: bd923c6312fa9548cc17b70c63c9e40943eba6cba26c0f5f635553a73a120ebd
  support: supports
  accessed_at: '2026-12-29T12:27:05.171788Z'
- evidence_id: lys-yhm2-fraction
  kind: primary_source
  reference: PMID:20371607 https://pubmed.ncbi.nlm.nih.gov/20371607/
  locator: Results on subcellular distribution, sucrose gradient and supplemental
    Figure S2.
  summary: In oleate-induced yeast the authors report that Yhm2 followed the mitochondrial
    marker Mir1. The mitochondrial and peroxisomal markers overlapped in some fractions.
    They found no separate Yhm2 peak with the peroxisomal marker Fox3.
  snapshot_sha256: fb7ab614695687f986928510e7ce78c4532022ae30db634bf93669b0b93ca018
  support: supports
  accessed_at: '2026-12-29T12:27:05.171788Z'
- evidence_id: lys-yhm2-tag
  kind: primary_source
  reference: PMID:20371607 https://pubmed.ncbi.nlm.nih.gov/20371607/
  locator: Experimental Procedures, expression and purification of Yhm2p.
  summary: The reverse primer placed six histidines immediately before the stop codon.
    The authors expressed the pYES2 construct in yeast and purified the tagged protein
    from solubilized mitochondria by nickel affinity chromatography.
  snapshot_sha256: fb7ab614695687f986928510e7ce78c4532022ae30db634bf93669b0b93ca018
  support: supports
  accessed_at: '2026-12-29T12:27:05.171788Z'
- evidence_id: lys-yhm2-panel
  kind: primary_source
  reference: PMID:20371607 https://pubmed.ncbi.nlm.nih.gov/20371607/
  locator: Figure 1A, Results on internal substrates and Experimental Procedures,
    transport assays.
  summary: After one minute with 0.15 mM external labeled citrate and 20 mM internal
    substrate, citrate uptake with 2-oxoglutarate was about 3.7 mmol per minute per
    gram of protein. The small 2-oxoadipate signal was near background. The authors
    reported no exchange with this substrate.
  snapshot_sha256: fb7ab614695687f986928510e7ce78c4532022ae30db634bf93669b0b93ca018
  support: supports
  accessed_at: '2026-12-29T12:27:05.171788Z'
- evidence_id: lys-yhm2-efflux
  kind: primary_source
  reference: PMID:20371607 https://pubmed.ncbi.nlm.nih.gov/20371607/
  locator: Figure 2B, compound additions, and Results on efflux of internal label.
  summary: External 2-oxoglutarate or citrate drove loss of internal radiolabeled
    citrate. Buffer alone left most label inside for 30 minutes. The inhibitor control
    in the legend uses external citrate. It does not specify an inhibited 2-oxoglutarate
    challenge.
  snapshot_sha256: fb7ab614695687f986928510e7ce78c4532022ae30db634bf93669b0b93ca018
  support: supports
  accessed_at: '2026-12-29T12:27:05.171788Z'
- evidence_id: lys-yhm2-uni
  kind: primary_source
  reference: PMID:20371607 https://pubmed.ncbi.nlm.nih.gov/20371607/
  locator: Figure 2A, filled versus open symbols and the uptake time courses.
  summary: Labeled citrate and labeled 2-oxoglutarate each accumulated in vesicles
    preloaded with the same substrate. Uptake without an internal substrate was negligible.
    These time courses measure self-exchange.
  snapshot_sha256: fb7ab614695687f986928510e7ce78c4532022ae30db634bf93669b0b93ca018
  support: supports
  accessed_at: '2026-12-29T12:27:05.171788Z'
- evidence_id: lys-yhm2-kin
  kind: primary_source
  reference: PMID:20371607 https://pubmed.ncbi.nlm.nih.gov/20371607/
  locator: Results on kinetic constants, paragraph between Figures 2 and 3.
  summary: The authors measured labeled citrate uptake against internal 2-oxoglutarate
    and labeled 2-oxoglutarate uptake against internal citrate. Apparent Km values
    were 0.16 ± 0.05 mM for citrate and 1.2 ± 0.15 mM for 2-oxoglutarate. The reported
    maximal rates group both internal substrates for each tracer.
  snapshot_sha256: fb7ab614695687f986928510e7ce78c4532022ae30db634bf93669b0b93ca018
  support: supports
  accessed_at: '2026-12-29T12:27:05.171788Z'
- evidence_id: lys-yhm2-extract
  kind: primary_source
  reference: PMID:20371607 https://pubmed.ncbi.nlm.nih.gov/20371607/
  locator: Figure 3, hatched bars and adjoining text on reconstituted mitochondrial
    extracts.
  summary: With internal 2-oxoglutarate, citrate uptake over 15 minutes was greatest
    in the YHM2-pYES2 preparation, intermediate in parental yeast and lowest in the
    deletion strain. This assay used total mitochondrial extracts. It is distinct
    from the one-minute assay with purified protein.
  snapshot_sha256: fb7ab614695687f986928510e7ce78c4532022ae30db634bf93669b0b93ca018
  support: supports
  accessed_at: '2026-12-29T12:27:05.171788Z'
- evidence_id: lys-yhm2-pools
  kind: primary_source
  reference: PMID:20371607 https://pubmed.ncbi.nlm.nih.gov/20371607/
  locator: Figure 9A–B, cytosolic 2-oxoglutarate, acetate-grown yeast.
  summary: Without peroxide the mean cytosolic 2-oxoglutarate level was higher in
    the YHM2 deletion than in wild type. The legend assigns significance only to the
    double deletion in this comparison. With peroxide the single deletion had significantly
    less 2-oxoglutarate than wild type.
  snapshot_sha256: fb7ab614695687f986928510e7ce78c4532022ae30db634bf93669b0b93ca018
  support: supports
  accessed_at: '2026-12-29T12:27:05.171788Z'
- evidence_id: lys-yhm2-shuttle
  kind: primary_source
  reference: PMID:20371607 https://pubmed.ncbi.nlm.nih.gov/20371607/
  locator: Discussion on the NADPH shuttle and Figure 12, matrix and cytosol arrows.
  summary: The proposed shuttle sends citrate from the matrix to the cytosol and 2-oxoglutarate
    into mitochondria. It couples the movement to isocitrate dehydrogenases in different
    compartments. This direction would draw from the cytosolic 2-oxoglutarate pool.
  snapshot_sha256: fb7ab614695687f986928510e7ce78c4532022ae30db634bf93669b0b93ca018
  support: context_only
  accessed_at: '2026-12-29T12:27:05.171788Z'
- evidence_id: lys-yhm2-genetics
  kind: primary_source
  reference: PMID:28784321 https://pubmed.ncbi.nlm.nih.gov/28784321/
  locator: PubMed abstract, separate nitrogen and lysine growth comparisons.
  summary: On glucose the authors report individual carrier complementation of the
    nitrogen growth defect. In the lysine-prototrophic derivatives, lysine rescued
    the triple deletion and 2-aminoadipate did so less effectively. The abstract reports
    neither respiratory deficiency nor unstable mitochondrial DNA in the triple mutant.
  snapshot_sha256: 342f24b113739acdb27c3947012a2f799f5dd6124b471734ced56188afcbcddf
  support: supports
  accessed_at: '2026-12-29T12:27:05.171788Z'
- evidence_id: lys-yhm2-export
  kind: primary_source
  reference: PMID:28784321 https://pubmed.ncbi.nlm.nih.gov/28784321/
  locator: PubMed abstract, authors’ interpretation of the triple deletion.
  summary: The authors infer reduced matrix export of 2-oxoglutarate for glutamate
    production and of 2-oxoadipate for lysine production. The abstract does not report
    a labeled exchange experiment assigning both substrates to Yhm2.
  snapshot_sha256: 342f24b113739acdb27c3947012a2f799f5dd6124b471734ced56188afcbcddf
  support: context_only
  accessed_at: '2026-12-29T12:27:05.171788Z'
- evidence_id: lys-yhm2-rna
  kind: primary_source
  reference: PMID:41401048 https://pmc.ncbi.nlm.nih.gov/articles/PMC12751075/
  locator: Figure 7A and Results, CTP1, ODC1 and ODC2 measurements in wild type and
    the YHM2 deletion.
  summary: In the YHM2 deletion, the ODC1 and ODC2 transcript signals were higher
    after five hours with NaCl than without it. The figure uses different vertical
    scales for the two genes. These measurements concern RNA abundance in rich medium.
  snapshot_sha256: 127edb8edf5458a47238a0ace53f31585de33df983f11ad4154ed2dedd303878
  support: context_only
  accessed_at: '2026-12-29T12:27:05.171788Z'
- evidence_id: lys-yhm2-alternative
  kind: primary_source
  reference: PMID:41401048 https://pmc.ncbi.nlm.nih.gov/articles/PMC12751075/
  locator: Figure 8A–B and Discussion on compensation in the absence of Yhm2.
  summary: The proposed stress model imports 2-oxoglutarate in exchange for citrate
    via Yhm2. In its absence the authors propose Odc2-mediated exchange with malate.
    Neither panel measures flux from 2-oxoadipate to lysine.
  snapshot_sha256: 127edb8edf5458a47238a0ace53f31585de33df983f11ad4154ed2dedd303878
  support: context_only
  accessed_at: '2026-12-29T12:27:05.171788Z'
- evidence_id: lys-yhm2-figure2
  kind: primary_source
  reference: PMID:20371607 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0d98/2878499/d77f553dbcdb/zbc0271019310002.jpg
  locator: Figure 2A and B, uptake and efflux traces.
  summary: In A the open symbols stay near zero. In B the counts fall from about 37,000
    to about 10,000 after external 2-oxoglutarate. Despite the efflux label, the plotted
    values fall as label leaves. Buffer and the inhibited citrate condition stay near
    the initial value.
  snapshot_sha256: 975d4da841d3e057693c0ca99aa259709515f72eee70b2198a1b2c758d6b39ba
  support: context_only
  accessed_at: '2026-12-29T12:27:05.171788Z'
- evidence_id: lys-yhm2-pool3
  kind: primary_source
  reference: PMID:20371607 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0d98/2878499/34aa34eb4b21/zbc0271019310003.jpg
  locator: Figure 3, internal 2-oxoglutarate bars and vertical axis.
  summary: The approximate uptake values are 0.60, 0.16 and 0.04 mmol per gram of
    protein in 15 minutes for YHM2-pYES2, parental and deletion extracts, respectively.
    The vertical axis measures accumulated label over a different interval from Figure
    1.
  snapshot_sha256: 536f58903cfa55b944e4fe0b61cab1b42fca815919727b7638c5ec2f53af8787
  support: context_only
  accessed_at: '2026-12-29T12:27:05.171788Z'
- evidence_id: lys-yhm2-pool9
  kind: primary_source
  reference: PMID:20371607 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0d98/2878499/ceed050088bc/zbc0271019310009.jpg
  locator: Figure 9, bottom panels, single and double deletions.
  summary: In the untreated group only the double deletion carries a significance
    mark for increased cytosolic 2-oxoglutarate. The stressed YHM2 deletion is below
    wild type. Panels A and B use different scales.
  snapshot_sha256: 5f0fa05af2d116c4839065bf14b78338ff42861f581d59b95529d5f151f0222d
  support: context_only
  accessed_at: '2026-12-29T12:27:05.171788Z'
- evidence_id: lys-yhm2-figure12
  kind: primary_source
  reference: PMID:20371607 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0d98/2878499/d68ec61982c2/zbc0271019310012.jpg
  locator: Figure 12, matrix and cytosol arrows.
  summary: The diagram sends citrate toward cytosolic Aco1 and 2-oxoglutarate toward
    matrix Idp1. The placement of cytosolic Idp2 and mitochondrial Idp1 describes
    a proposed redox shuttle. It cannot establish precursor delivery during lysine
    synthesis.
  snapshot_sha256: bc7375902efcfca0a5efa8f6a8229fe7a73581d52a64972f324a0abae076e7f9
  support: context_only
  accessed_at: '2026-12-29T12:27:05.171788Z'
- evidence_id: lys-yhm2-osmo7
  kind: primary_source
  reference: PMID:41401048 https://pmc-oa-opendata.s3.amazonaws.com/PMC12751075.1/bcj-482-24-BCJ20253414-g007.jpg
  locator: Figure 7A and Methods on W303-1B derivatives.
  summary: In the YHM2 deletion the ODC1 means are approximately 0.03 and 0.22 without
    and with salt. The ODC2 pair is about 0.25 and 1.65. The ODC1 stress bar exceeds
    the wild-type stress bar despite the general description of recovery to comparable
    levels. These are relative transcript measurements.
  snapshot_sha256: 5783f77e0878c984e7d88251577bb7ff498cfb90338bd8883bba35d6185f1372
  support: context_only
  accessed_at: '2026-12-29T12:27:05.171788Z'
- evidence_id: lys-yhm2-osmo8
  kind: primary_source
  reference: PMID:41401048 https://pmc-oa-opendata.s3.amazonaws.com/PMC12751075.1/bcj-482-24-BCJ20253414-g008.jpg
  locator: Figure 8A and B, proposed stress response.
  summary: Both panels draw 2-oxoglutarate entering mitochondria. The outward arrow
    represents citrate through Yhm2 in A and malate through Odc2 in B. Neither panel
    places 2-oxoadipate on the outward arrow.
  snapshot_sha256: bfaf11db5f65ec77312a7c67ce7a97201d8a67dee96e21a0929609918f13b1e4
  support: context_only
  accessed_at: '2026-12-29T12:27:05.171788Z'
- evidence_id: lys-yhm2-carbon
  kind: primary_source
  reference: DOI:10.1007/s12210-018-0687-6 https://ricerca.uniba.it/handle/11586/213458
  locator: Repository abstract, lines 9–10, carbon source comparison.
  summary: In medium lacking glutamate, the triple deletion showed a growth defect
    with glucose but grew like wild type on nonfermentable carbon sources. This comparison
    concerns glutamate synthesis.
  snapshot_sha256: 747110449e721313035724256a8ed4329aeb873b04e723d60bbe483d150435b1
  support: context_only
  accessed_at: '2026-12-29T12:27:05.171788Z'
- evidence_id: lys-yhm2-exchange
  kind: primary_source
  reference: DOI:10.1007/s12210-018-0687-6 https://ricerca.uniba.it/handle/11586/213458
  locator: Repository abstract, lines 10–11, reconstitution of mitochondrial extracts.
  summary: The authors measured 2-oxoglutarate self-exchange in vesicles reconstituted
    with mitochondrial extracts. They report no activity with the triple deletion
    and activity with wild type. This test neither isolates Yhm2 nor uses 2-oxoadipate
    as a counter-substrate.
  snapshot_sha256: 747110449e721313035724256a8ed4329aeb873b04e723d60bbe483d150435b1
  support: context_only
  accessed_at: '2026-12-29T12:27:05.171788Z'
- evidence_id: lys-yhm2-gdh
  kind: primary_source
  reference: DOI:10.1007/s12210-018-0687-6 https://ricerca.uniba.it/handle/11586/213458
  locator: Repository abstract, lines 11–12, transcript measurements and interpretation.
  summary: In both backgrounds GDH1 expression was higher on glucose and GDH3 expression
    higher on lactate. The authors propose different sites of glutamate synthesis.
    Transcript levels do not identify the compartment of synthesis directly.
  snapshot_sha256: 747110449e721313035724256a8ed4329aeb873b04e723d60bbe483d150435b1
  support: context_only
  accessed_at: '2026-12-29T12:27:05.171788Z'
- evidence_id: lys-aro8-form
  kind: authority
  reference: CHEBI:58451 https://www.ebi.ac.uk/chebi/CHEBI%3A58451
  locator: ChEBI 255, CHEBI:58451 and CHEBI:597326, labels, formulas and charges.
  summary: Pyridoxamine phosphate (PMP) is represented by C8H12N2O5P with charge −1
    and pyridoxal phosphate (PLP) by C8H8NO6P with charge −2. These formal species
    distinguish the amino and aldehyde forms. The crystal structure cannot establish
    their protonation states.
  snapshot_sha256: f0656be6145929936ed92785f3adbb7defcf3b1d6f0007031d5f2777a74afd39
  support: supports
  accessed_at: '2026-12-29T15:58:38.250288Z'
- evidence_id: lys-aro8-first
  kind: authority
  reference: CHEBI:58451 https://www.ebi.ac.uk/chebi/CHEBI%3A58451
  locator: ChEBI 255, formula and charge for 29985, 597326, 16810 and 58451.
  summary: Glutamate plus PLP and 2-oxoglutarate plus PMP each give C13H16N2O10P with
    total charge −3. This balance counts the bound cofactor by its formal composition
    and omits the individual covalent intermediates.
  snapshot_sha256: f0656be6145929936ed92785f3adbb7defcf3b1d6f0007031d5f2777a74afd39
  support: supports
  accessed_at: '2026-12-29T15:58:38.250288Z'
- evidence_id: lys-aro8-last
  kind: authority
  reference: CHEBI:58451 https://www.ebi.ac.uk/chebi/CHEBI%3A58451
  locator: ChEBI 255, formula and charge for 58451, 57499, 597326 and 58672.
  summary: PMP plus 2-oxoadipate and PLP plus L-2-aminoadipate each give C14H18N2O10P
    with charge −3. Both cofactor forms cancel when the two proposed reactions are
    added.
  snapshot_sha256: f0656be6145929936ed92785f3adbb7defcf3b1d6f0007031d5f2777a74afd39
  support: supports
  accessed_at: '2026-12-29T15:58:38.250288Z'
- evidence_id: lys-aro8-sum
  kind: database
  reference: RHEA:12603 https://www.rhea-db.org/rhea/12603
  locator: Rhea 12603, substrates on 12601_R and products on 12601_L, contains1 links
    and ChEBI identities.
  summary: One L-glutamate and one 2-oxoadipate yield one 2-oxoglutarate and one L-2-aminoadipate.
    The directional entry specifies the overall reaction without assigning a cofactor
    intermediate or a yeast enzyme.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T15:58:38.250288Z'
- evidence_id: lys-aro8-plp
  kind: primary_source
  reference: PMID:5344128 https://www.researchgate.net/publication/17825308_Enzymatic_and_Physiological_Properties_of_the_Yeast_Glutamate-a-Ketoadipate_Transaminase
  locator: Matsuda et al., Figure 1 and accompanying text on PLP dependence, lines
    331–343 and 506–514.
  summary: The authors varied pyridoxal phosphate at fixed glutamate and 2-oxoadipate
    concentrations and followed aminoadipate formation with each yeast transaminase
    fraction. This measures the complete reaction. The fractions lack gene assignments.
  snapshot_sha256: b196d0c3737c1aa19b6fbdc2140c395151befeaa0bfd7a4dd8dd45871af367f5
  support: supports
  accessed_at: '2026-12-29T15:58:38.250288Z'
- evidence_id: lys-aro8-donors
  kind: primary_source
  reference: PMID:5344128 https://www.researchgate.net/publication/17825308_Enzymatic_and_Physiological_Properties_of_the_Yeast_Glutamate-a-Ketoadipate_Transaminase
  locator: Matsuda et al., substrate specificity, Table I and lines 467–493.
  summary: Both yeast fractions used glutamate with 2-oxoadipate. The first also used
    aspartate. With aminoadipate as donor, 2-oxoglutarate served as acceptor much
    more effectively in the second fraction relative to its forward activity.
  snapshot_sha256: b196d0c3737c1aa19b6fbdc2140c395151befeaa0bfd7a4dd8dd45871af367f5
  support: supports
  accessed_at: '2026-12-29T15:58:38.250288Z'
- evidence_id: lys-aro8-geometry
  kind: primary_source
  reference: PMID:23893908 https://pubmed.ncbi.nlm.nih.gov/23893908/
  locator: PMC3795499, Cofactor binding, Figure 2 and discussion of Supporting Figure
    S3B.
  summary: The authors compare PMP in chain C with the Lys305 adduct in chain D. The
    phosphates occupy similar positions, but the ring turns about 16° away from Lys305
    and the PMP amine points toward the proposed 2-oxo acid site. The comparison is
    between subunits of a crystal.
  snapshot_sha256: 740a0cc72836d458fc79ee967d28b1c722d5a2dec53ead23b58ec7eed50f778a
  support: supports
  accessed_at: '2026-12-29T15:58:38.250288Z'
- evidence_id: lys-aro8-state
  kind: primary_source
  reference: PMID:23893908 https://pubmed.ncbi.nlm.nih.gov/23893908/
  locator: PMC3795499, Cofactor binding, Figure 2 and Supporting Figure S3A.
  summary: The density beyond the ring in B and C led the authors to model PMP. Only
    D clearly showed the internal aldimine with Lys305. In A the density did not distinguish
    the terminal oxygen or nitrogen. Crystal packing could contribute to the asymmetry.
  snapshot_sha256: 740a0cc72836d458fc79ee967d28b1c722d5a2dec53ead23b58ec7eed50f778a
  support: supports
  accessed_at: '2026-12-29T15:58:38.250288Z'
- evidence_id: lys-aro8-buffer
  kind: primary_source
  reference: PMID:23893908 https://pubmed.ncbi.nlm.nih.gov/23893908/
  locator: PMC3795499, substrate recognition, Figure 2B and Supporting Figure S4.
  summary: A partially ordered HEPES molecule lies beside PMP in the substrate cleft.
    Its sulfonate contacts Asn220, Arg470 and the backbone of Gly43 from the other
    subunit. The authors infer carboxylate recognition by comparison with homologs.
    The bound molecule is buffer.
  snapshot_sha256: 740a0cc72836d458fc79ee967d28b1c722d5a2dec53ead23b58ec7eed50f778a
  support: supports
  accessed_at: '2026-12-29T15:58:38.250288Z'
- evidence_id: lys-aro8-donor
  kind: primary_source
  reference: PMID:23893908 https://pubmed.ncbi.nlm.nih.gov/23893908/
  locator: PMC3795499, Introduction and discussion of Lys26 and amino donor specificity.
  summary: The authors describe the glutamate-dependent biosynthetic reaction but
    report higher catalytic efficiencies for phenylalanine and tyrosine than for glutamate
    in the earlier kinetic study. Their structural results leave the donor used in
    the cell open.
  snapshot_sha256: 740a0cc72836d458fc79ee967d28b1c722d5a2dec53ead23b58ec7eed50f778a
  support: context_only
  accessed_at: '2026-12-29T15:58:38.250288Z'
- evidence_id: lys-aro8-spectrum
  kind: primary_source
  reference: PMID:21982920 https://pubmed.ncbi.nlm.nih.gov/21982920/
  locator: Europe PMC MED 21982920, abstract, spectral response to α-ketoadipate at
    pH 7.1.
  summary: Adding 2-oxoadipate to free enzyme replaced the 343 nm absorption maximum
    with maxima at 328 and 424 nm. This perturbation alone cannot identify the PMP
    complex or demonstrate aminoadipate production. The pH profiles include a tyrosine
    series.
  snapshot_sha256: 228feb07f3f4d5945315c02a093d1cba0ffe580dfabe6461e4eb4bd8cf4c2b16
  support: context_only
  accessed_at: '2026-12-29T15:58:38.250288Z'
- evidence_id: lys-aro8-dist
  kind: database
  reference: DOI:10.2210/pdb4je5/pdb https://www.rcsb.org/structure/4JE5
  locator: 4JE5, model 1, author residue 305 and PMP 1000, Cartesian distances from
    C4A or LLP C4′ to NZ.
  summary: The C4′ to NZ distance in LLP305 of chain D is 1.35 Å. The corresponding
    distances from PMP C4A to Lys305 NZ are 3.27 and 3.70 Å for the two half-occupancy
    conformers in B and 2.96 Å in C. These are distances calculated from the deposited
    model.
  snapshot_sha256: 5014dc570887452c1863e52659689e4acd3c86f644598cac68d7cc92faf55b6e
  support: supports
  accessed_at: '2026-12-29T15:58:38.250288Z'
- evidence_id: lys-aro8-anchor
  kind: database
  reference: DOI:10.2210/pdb4je5/pdb https://www.rcsb.org/structure/4JE5
  locator: 4JE5, model 1, PMP 1000 O1P in B and C, LLP305 OP1 in D and adjacent Tyr105
    OH.
  summary: The modeled cofactor phosphate lies near Tyr105 of the other subunit. Oxygen
    separations are 2.72 Å for B to A, 2.73 Å for C to D and 2.57 Å for D to C. This
    contact persists across the different modeled cofactor forms.
  snapshot_sha256: 5014dc570887452c1863e52659689e4acd3c86f644598cac68d7cc92faf55b6e
  support: supports
  accessed_at: '2026-12-29T15:58:38.250288Z'
- evidence_id: lys-aro8-tag
  kind: database
  reference: DOI:10.2210/pdb4je5/pdb https://www.rcsb.org/structure/4JE5
  locator: 4JE5, struct_ref_seq_dif, entries 1–12 and atom_site, model 1.
  summary: The four polymer sequences include Gly, His and Met before the P53090 sequence.
    The tag remnant identifies the structural construct. The modeled PMP residues
    in B and C are separate from Lys305, whereas D contains the modified residue LLP305.
  snapshot_sha256: 5014dc570887452c1863e52659689e4acd3c86f644598cac68d7cc92faf55b6e
  support: supports
  accessed_at: '2026-12-29T15:58:38.250288Z'
- evidence_id: lys-aro8-tracer
  kind: primary_source
  reference: PMID:9491082 https://pubmed.ncbi.nlm.nih.gov/9491082/
  locator: Urrestarazu et al., pp. 231–232, Determination of aminotransferase activities,
    glutamate and 2-oxoadipate assay
  summary: With 2-oxoadipate as acceptor, the authors measured chromatographically
    separated carbon-14 labeled 2-oxoglutarate formed from uniformly labeled L-glutamate
    in desalted yeast extracts. They report means of at least two experiments. This
    assay followed the keto acid product.
  snapshot_sha256: 6d45544f16cd9e2317c52944b870fd6e8617bffd0dd255373247b5f438c3976d
  support: supports
  accessed_at: '2026-12-29T15:58:38.250288Z'
- evidence_id: lys-aro8-tetrad
  kind: primary_source
  reference: PMID:9491082 https://pubmed.ncbi.nlm.nih.gov/9491082/
  locator: Urrestarazu et al., Table 1 on p. 231, Results on p. 234 and Table 5B on
    p. 236, L-glutamate plus 2-oxoadipate
  summary: In the aro9-1 pair the specific activity was 158 for 30151a (ARO8) and
    65 for 30151b (aro8-2). In the ARO9 pair it was 164 for 30151d (ARO8) and 80 for
    30151c (aro8-2), in nmol/min/mg protein. Activity persisted in both aro8 extracts.
    These are not measurements in S288C.
  snapshot_sha256: 6d45544f16cd9e2317c52944b870fd6e8617bffd0dd255373247b5f438c3976d
  support: supports
  accessed_at: '2026-12-29T15:58:38.250288Z'
- evidence_id: lys-aro8-reverse
  kind: primary_source
  reference: PMID:19342587 https://pubmed.ncbi.nlm.nih.gov/19342587/
  locator: King et al., Figure 2 and caption, manuscript pp. 7 and 10, and Table 1
    rows 5, 15 and 18 on p. 12
  summary: The red YGL202W, green YJL060W and blue YER152C traces rose above the YDL168W
    and no-protein controls. The red trace was highest. These absorbance traces do
    not measure relative lysine synthesis rates in cells.
  snapshot_sha256: a19a4d9210da834bad2c54957eedd97a786b7ca041092713d57169297c957abc
  support: context_only
  accessed_at: '2026-12-29T15:58:38.250288Z'
- evidence_id: lys-aro8-plane
  kind: database
  reference: DOI:10.2210/pdb4je5/pdb https://www.rcsb.org/structure/4JE5
  locator: 4JE5 model 1, chains C and D, common Cα coordinates and ring atoms N1,
    C2, C3, C4, C5 and C6 of PMP1000 and LLP305.
  summary: After least-squares alignment of 490 corresponding alpha carbons, the acute
    angle between the two fitted cofactor ring planes is 18.9°. The phosphorus atoms
    are 0.33 Å apart in the superposition. This independent measurement compares the
    deposited states and does not track motion.
  snapshot_sha256: 5014dc570887452c1863e52659689e4acd3c86f644598cac68d7cc92faf55b6e
  support: context_only
  accessed_at: '2026-12-29T15:58:38.250288Z'
- evidence_id: lys-sym1-lys
  kind: primary_source
  reference: PMID:36899826 https://pmc-oa-opendata.s3.amazonaws.com/PMC10000845.1/cells-12-00692-s001.zip
  locator: Supplementary Table S1, for metabo, H70:M70, and Table S3, anova_posthoc,
    row 2. Group labels in S1, rows 1–3.
  summary: The mean normalized lysine signal in the cytoplasmic fraction was 40.92
    in BY4741 and 24.73 in sym1Δ, calculated from three values per strain. The Tukey
    comparisons include this pair.
  snapshot_sha256: 231f9d49158b847ba3785633e56b9581ec48952d038bb3da79cbceaed4dccd87
  support: context_only
  accessed_at: '2026-12-29T23:32:22.622741Z'
- evidence_id: lys-sym1-growth
  kind: primary_source
  reference: DOI:10.3390/cells12050692 https://doi.org/10.3390/cells12050692
  locator: BioC document 10000845, offsets 5244, 5497, 11093 and 27346. Results 3.2
    and Figure 5.
  summary: After five days on galactose plates without lysine, the authors report
    no growth of sym1Δ at 19, 23 or 30 °C. The mutant grew on complete medium and
    on medium lacking arginine.
  snapshot_sha256: 28f8f9de0eb0234576a51c55371401db7b78c3b30d600332920bc945d36a2e2a
  support: context_only
  accessed_at: '2026-12-29T23:32:22.622741Z'
- evidence_id: lys-sym1-control
  kind: primary_source
  reference: PMID:36899826 https://pmc-oa-opendata.s3.amazonaws.com/PMC10000845.1/cells-12-00692-s001.zip
  locator: Supplementary Figure S1, right panel. Compare SCGal, SCGal minus lysine
    and the four rows with added lysine.
  summary: Mutant spots are visible on complete medium and with additional lysine.
    The mutant dilution series remains shorter than that of BY4741 even at the highest
    lysine supplement shown.
  snapshot_sha256: 231f9d49158b847ba3785633e56b9581ec48952d038bb3da79cbceaed4dccd87
  support: context_only
  accessed_at: '2026-12-29T23:32:22.622741Z'
- evidence_id: lys-sym1-aaa
  kind: primary_source
  reference: PMID:36899826 https://pmc-oa-opendata.s3.amazonaws.com/PMC10000845.1/cells-12-00692-s001.zip
  locator: Supplementary Table S1, for metabo, B6:M6, and Table S3, anova_posthoc,
    row 65. Group labels in S1, rows 1–3.
  summary: For 2-aminoadipate, the table records three zeros in the BY4741 cytoplasmic
    fraction and three positive values in sym1Δ. The Tukey comparisons include this
    cytoplasmic pair. All six mitochondrial entries read NA.
  snapshot_sha256: 231f9d49158b847ba3785633e56b9581ec48952d038bb3da79cbceaed4dccd87
  support: context_only
  accessed_at: '2026-12-29T23:32:22.622741Z'
- evidence_id: lys-sym1-intermediates
  kind: primary_source
  reference: PMID:36899826 https://pmc-oa-opendata.s3.amazonaws.com/PMC10000845.1/cells-12-00692-s001.zip
  locator: Supplementary Figure S1, left panel, rows below SCGal minus lysine.
  summary: Adding homocitrate, homoaconitate, 2-ketoadipate or 2-aminoadipate to medium
    lacking lysine did not restore the BY4741 growth pattern in sym1Δ. The panel does
    not include a saccharopine supplement.
  snapshot_sha256: 231f9d49158b847ba3785633e56b9581ec48952d038bb3da79cbceaed4dccd87
  support: context_only
  accessed_at: '2026-12-29T23:32:22.622741Z'
- evidence_id: lys-sym1-sac
  kind: primary_source
  reference: PMID:36899826 https://pmc-oa-opendata.s3.amazonaws.com/PMC10000845.1/cells-12-00692-s001.zip
  locator: Supplementary Table S1, for metabo, B94:M94, and Table S3, anova_posthoc,
    row 61. Group labels in S1, rows 1–3.
  summary: The mean normalized cytoplasmic saccharopine signal was 0.0103 in BY4741
    and 0.1071 in sym1Δ, calculated from three entries per strain including one BY4741
    zero. The Tukey comparisons include this pair. All six mitochondrial entries read
    NA.
  snapshot_sha256: 231f9d49158b847ba3785633e56b9581ec48952d038bb3da79cbceaed4dccd87
  support: context_only
  accessed_at: '2026-12-29T23:32:22.622741Z'
- evidence_id: lys-sym1-method-link
  kind: primary_source
  reference: PMID:36899826 https://pmc-oa-opendata.s3.amazonaws.com/PMC10000845.1/PMC10000845.1.xml
  locator: PMC10000845.1, section 2.1, body paragraph 5 and references 2 and 3.
  summary: The authors name BY4741 and its sym1 deletion derivative. They refer to
    two earlier papers for culture conditions and mitochondrial isolation.
  snapshot_sha256: 5eff72f41b9153f6d70f2db6a78fedef49b30a4a7c7bae29b0a411112f1abe55
  support: context_only
  accessed_at: '2026-12-29T23:32:22.622741Z'
- evidence_id: lys-sym1-method-mixture
  kind: primary_source
  reference: PMID:29628813 https://pmc-oa-opendata.s3.amazonaws.com/PMC5878833.1/PMC5878833.1.xml
  locator: PMC5878833.1, body paragraphs 5 and 10. Isolation of mitochondria and the
    cytoplasm, and Results on inner membrane integrity.
  summary: The authors collected the supernatant after pelleting mitochondria. They
    describe this fraction as cytosol together with the organelles that remained in
    the supernatant.
  snapshot_sha256: 3ca03ec08d33539c2013461cbc9cf5fe6bd50bd9e6faa97582a500de1c7cdd51
  support: context_only
  accessed_at: '2026-12-29T23:32:22.622741Z'
- evidence_id: lys-sym1-method-supernatant
  kind: primary_source
  reference: PMID:31694329 https://pmc-oa-opendata.s3.amazonaws.com/PMC6918159.1/PMC6918159.1.xml
  locator: PMC6918159.1, section 4.3, Mitochondria Isolation, body paragraph 15.
  summary: The heat stress study also defines cytoplasm operationally as the supernatant
    recovered after pelleting mitochondria. It tested different conditions from the
    Sym1 comparison.
  snapshot_sha256: 272ec3d92f8ba5880e5cd12c8a099c17d506d79797a1b717c865d505f247faab
  support: context_only
  accessed_at: '2026-12-29T23:32:22.622741Z'
- evidence_id: lys1-fusion-model
  kind: primary_source
  reference: PMID:28928432 https://pubmed.ncbi.nlm.nih.gov/28928432/
  locator: PMC5605654, Results Sec2, paragraph introducing Figure 4C–F, cytosolic
    NAD hypothesis and chromosomal tag.
  summary: The authors propose that cytosolic NAD⁺ supports Lys1 when its targeting
    signal is masked. In mdh3Δ gpd1Δ cells the chromosomal C-terminal mCherry fusion
    gave a cytosolic signal and restored growth without added lysine. The experiment
    did not trace the cofactor.
  snapshot_sha256: e7abf4105cdbb396e1dcc8162ea7b383a4c6f7fbb17b92f89f71fe97fa8ccdbc
  support: supports
  accessed_at: '2026-12-30T02:34:14.295525Z'
- evidence_id: lys1-fusion-localization
  kind: primary_source
  reference: PMID:35563734 https://doi.org/10.3390/cells11091426
  locator: PMC9104712, Results 3.5 and Figure 5C–D, Lys1 with GFP at the C terminus.
  summary: During lysine deprivation, Lys1 with a C-terminal GFP tag and the Pls1
    reporter both showed cytosolic localization. The authors cite earlier work for
    lysine synthesis after mistargeting. These images address localization.
  snapshot_sha256: 674ebd36b17851911b04f3dc15ce388e2763cb1fd56bc4f8bcdd65c227b59066
  support: supports
  accessed_at: '2026-12-30T02:34:14.295525Z'
- evidence_id: lys1-fusion-rescue
  kind: primary_source
  reference: PMID:37729018 https://pubmed.ncbi.nlm.nih.gov/37729018/
  locator: PMC10848938, Results on Lys1 mutants, opening paragraph citing Figures
    S8 and S9.
  summary: The authors report that Lys1 with a C-terminal GFP tag restores growth
    without lysine in cells lacking LYS1. They attribute the cytosolic location to
    masking the targeting signal and cite the earlier localization study.
  snapshot_sha256: cb71dd08614d5b7b6c0d50fd4b07144ca4d56c413f6d2b18cbbfe72eaf3d69df
  support: supports
  accessed_at: '2026-12-30T02:34:14.295525Z'
- evidence_id: lys1-fusion-background
  kind: primary_source
  reference: PMID:37729018 https://pubmed.ncbi.nlm.nih.gov/37729018/
  locator: PMC10848938, Materials and Methods, yeast strains, opening sentences and
    Table S8 citation.
  summary: The authors distinguish the RHY2863 screen background derived from S288C
    from the other strains derived from BY4741. The complementation controls can be
    identified separately in Table S8.
  snapshot_sha256: cb71dd08614d5b7b6c0d50fd4b07144ca4d56c413f6d2b18cbbfe72eaf3d69df
  support: context_only
  accessed_at: '2026-12-30T02:34:14.295525Z'
- evidence_id: lys1-fusion-integration
  kind: primary_source
  reference: DOI:10.1091/mbc.E23-06-0248 https://pmc-oa-opendata.s3.amazonaws.com/PMC10848938.1/mbc-34-ar125-s001.pdf
  locator: Supplemental Figure S9A, PDF pp. 14–15, first two patches of the upper
    row on the −Leu and −Lys plates.
  summary: In the single-copy integration series, the Lys1-GFP and empty-vector patches
    both grew with lysine supplied. Without lysine the Lys1-GFP patch was dense and
    the empty-vector patch faint. The assay reports outgrowth after two days, without
    a rate measurement.
  snapshot_sha256: 846161b89178b0779692764283fd57016ea79e3221b7df77fefa646cbbb4b775
  support: supports
  accessed_at: '2026-12-30T02:34:14.295525Z'
- evidence_id: lys1-fusion-cen
  kind: primary_source
  reference: DOI:10.1091/mbc.E23-06-0248 https://pmc-oa-opendata.s3.amazonaws.com/PMC10848938.1/mbc-34-ar125-s001.pdf
  locator: Supplemental Figure S9B, PDF pp. 14–15, Lys1-GFP and empty-vector controls
    in the CEN series.
  summary: With the CEN plasmid, the wild-type Lys1-GFP fusion again supported visible
    outgrowth without lysine. The empty-vector patch was faint. Both controls grew
    on the plate supplied with lysine. The comparison does not measure plasmid copy
    number.
  snapshot_sha256: 846161b89178b0779692764283fd57016ea79e3221b7df77fefa646cbbb4b775
  support: supports
  accessed_at: '2026-12-30T02:34:14.295525Z'
- evidence_id: lys1-fusion-constructs
  kind: primary_source
  reference: DOI:10.1091/mbc.E23-06-0248 https://pmc-oa-opendata.s3.amazonaws.com/PMC10848938.1/mbc-34-ar125-s001.pdf
  locator: Supplemental Table S7, PDF p. 39, pRH2961 and pRH2896.
  summary: The integrating plasmid pRH2961 and centromeric plasmid pRH2896 both place
    LYS1-GFP under the TDH3 promoter. The tag follows Lys1. Neither construct tests
    expression from the native LYS1 promoter.
  snapshot_sha256: 846161b89178b0779692764283fd57016ea79e3221b7df77fefa646cbbb4b775
  support: supports
  accessed_at: '2026-12-30T02:34:14.295525Z'
- evidence_id: lys1-fusion-strains
  kind: primary_source
  reference: DOI:10.1091/mbc.E23-06-0248 https://pmc-oa-opendata.s3.amazonaws.com/PMC10848938.1/mbc-34-ar125-s001.pdf
  locator: Supplemental Table S8, PDF p. 41, RHY10528, RHY10938, RHY11208 and RHY11322.
  summary: RHY10528 is BY4741 with LYS1 replaced by KanMX. RHY10938 and RHY11208 carry
    pRH2961 and pRH2896 in that background. The separate screen strain RHY11322 also
    carries hrd2-1 and lacks PDR5.
  snapshot_sha256: 846161b89178b0779692764283fd57016ea79e3221b7df77fefa646cbbb4b775
  support: supports
  accessed_at: '2026-12-30T02:34:14.295525Z'
- evidence_id: lys1-fusion-stability
  kind: primary_source
  reference: DOI:10.1091/mbc.E23-06-0248 https://pmc-oa-opendata.s3.amazonaws.com/PMC10848938.1/mbc-34-ar125-s001.pdf
  locator: Figure S8, supplementary PDF p. 13, fluorescence at 0 and 3 hours.
  summary: The signal remained near 90% or higher with either vehicle or MG132 in
    a pdr5Δ strain. The experiment does not establish the protein amount or catalytic
    rate in the Figure S9 patches.
  snapshot_sha256: 846161b89178b0779692764283fd57016ea79e3221b7df77fefa646cbbb4b775
  support: context_only
  accessed_at: '2026-12-30T02:34:14.295525Z'
- evidence_id: lys1-fusion-prose
  kind: primary_source
  reference: PMID:37729018 https://pubmed.ncbi.nlm.nih.gov/37729018/
  locator: Results on Lys1, paragraph introducing Figure 3, Figure 3 caption and FoldX
    methods.
  summary: The prose names I254N and PDB 2Q99. The caption and FoldX methods refer
    to 2QRL. The wild-type growth comparison requires neither a substitution nor a
    structural calculation.
  snapshot_sha256: cb71dd08614d5b7b6c0d50fd4b07144ca4d56c413f6d2b18cbbfe72eaf3d69df
  support: context_only
  accessed_at: '2026-12-30T02:34:14.295525Z'
- evidence_id: lys1-fusion-key
  kind: primary_source
  reference: DOI:10.1091/mbc.E23-06-0248 https://pmc-oa-opendata.s3.amazonaws.com/PMC10848938.1/mbc-34-ar125-s001.pdf
  locator: Figure S9A and Tables S4, S7 and S8, PDF pp. 14, 36, 39 and 43.
  summary: The plate key, the model table, pRH3135 and RHY11712 use I245N. Table S4
    identifies 2Q99. The variant designation differs from the text and the structure
    designation differs from the methods.
  snapshot_sha256: 846161b89178b0779692764283fd57016ea79e3221b7df77fefa646cbbb4b775
  support: context_only
  accessed_at: '2026-12-30T02:34:14.295525Z'
- evidence_id: lys1-fusion-sequence
  kind: database
  reference: UniProtKB:P38998 https://rest.uniprot.org/uniprotkb/P38998.json
  locator: Reviewed P38998, sequence.value, positions 245 and 254 and terminal residues,
    plus PDB cross-references.
  summary: The S288C protein has Ile245, Lys254 and terminal SRL. Both 2Q99 and 2QRL
    map to Lys1. The sequence supports the plate label over the prose but cannot verify
    a plasmid insert or establish which structure the calculation used.
  snapshot_sha256: 6d986b1b222116fbceb8cee0064c33972f99283d9a782433442a44537e272c3b
  support: context_only
  accessed_at: '2026-12-30T02:34:14.295525Z'
- evidence_id: lys-apex-matrix
  kind: primary_source
  reference: PMID:31323700 https://doi.org/10.1111/febs.15007
  locator: Figure 3A–D, pp. 330–331, Table 2, RJY5156 and RJY5158, and Methods, p.
    340.
  summary: In semipermeabilized yeast, heavy labeling used matrix-targeted APEX2,
    medium labeling used cytosolic APEX2 and the light control lacked peroxide. The
    analysis compared matrix with control (H/L) and matrix with cytosol (H/M). The
    strains carry lys2 and received labeled lysine.
  snapshot_sha256: df859b4f6405ebcfe6a2a72472129cd116f7ef4d44f334465e201f78bd0187a6
  support: supports
  accessed_at: '2026-12-30T04:02:52.527498Z'
- evidence_id: lys-apex-filter
  kind: primary_source
  reference: DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip
  locator: Table S2, ColumnExplanation, rows 15–17, and proteinGroups_R16_APEX_mito,
    columns H–M and AC.
  summary: The spreadsheet lists raw ratios and log₂ ratios normalized using the FP-A
    reference set. H/L and H/M use different comparators. Column AC reports whether
    a protein group passed the matrix filter. A missing ratio carries the text NA.
  snapshot_sha256: 4bd7bbfdc2826c0e0fae3c34f54afce420ae6516a8e59792e1668de14baae132
  support: context_only
  accessed_at: '2026-12-30T04:02:52.527498Z'
- evidence_id: lys-apex-missed
  kind: primary_source
  reference: DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip
  locator: Table S2, proteinGroups_R16_APEX_mito, columns C–D, H–J and AC, including
    rows 74, 76, 79, 85, 86, 88 and 96.
  summary: Of 813 groups with all three ratios, 78 passed. Seven of the 83 quantified
    positive controls failed the matrix filter, including Aat1, Pdb1, Yhm2 and Mas2.
    An individual failure cannot exclude a matrix pool.
  snapshot_sha256: 4bd7bbfdc2826c0e0fae3c34f54afce420ae6516a8e59792e1668de14baae132
  support: supports
  accessed_at: '2026-12-30T04:02:52.527498Z'
- evidence_id: lys-apex-chrom
  kind: primary_source
  reference: PMID:31323700 https://doi.org/10.1111/febs.15007
  locator: Figure 4A–E, pp. 331–333, Table 2, RJY5156 and RJY5157, and Methods, p.
    340.
  summary: For chromatin proximity the heavy sample used APEX2 fused to histone Htb1.
    Cytosolic APEX2 and the control without peroxide served as comparators. The study
    retained 218 proteins. The assay measured proximity and did not follow homocitrate
    synthesis or movement.
  snapshot_sha256: df859b4f6405ebcfe6a2a72472129cd116f7ef4d44f334465e201f78bd0187a6
  support: supports
  accessed_at: '2026-12-30T04:02:52.527498Z'
- evidence_id: lys-apex-nuc
  kind: primary_source
  reference: DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip
  locator: Table S2, proteinGroups_R18_APEX_chrom, rows 172 and 211, columns A–J and
    Z.
  summary: The Lys20 and Lys21 groups both passed the Htb1 filter. The spreadsheet’s
    log₂ H/L and H/M values were 7.783 and 0.328 for Lys20, and 2.193 and 0.293 for
    Lys21. The study classified both as positive controls before applying the filter.
  snapshot_sha256: 4bd7bbfdc2826c0e0fae3c34f54afce420ae6516a8e59792e1668de14baae132
  support: supports
  accessed_at: '2026-12-30T04:02:52.527498Z'
- evidence_id: lys-apex-series
  kind: primary_source
  reference: DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip
  locator: Table S1, proteins_R11R12R13R14, rows 1539 and 2284, columns A–I.
  summary: Lys20 had 33, 22, 3 and 0 distinct peptides in R11–R14. Lys21 had 32, 22,
    4 and 0. R11 used the Htb1 fusion, R13 used the matrix probe and R12 and R14 used
    cytosolic APEX2. The two cytosolic runs differ. Counts from this series are separate
    from the R16 ratios.
  snapshot_sha256: 4bd7bbfdc2826c0e0fae3c34f54afce420ae6516a8e59792e1668de14baae132
  support: context_only
  accessed_at: '2026-12-30T04:02:52.527498Z'
- evidence_id: lys-apex-synth
  kind: primary_source
  reference: DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip
  locator: Table S2, proteinGroups_R16_APEX_mito, rows 737 and 804, columns A–F, H–M
    and AC.
  summary: The raw matrix-to-cytosol ratios were 0.0299 for Lys20 and 0.0687 for Lys21.
    The normalized log₂ H/L and H/M values were 1.958 and −3.896 for Lys20, and −0.179
    and −2.698 for Lys21. Neither protein passed the matrix filter.
  snapshot_sha256: 4bd7bbfdc2826c0e0fae3c34f54afce420ae6516a8e59792e1668de14baae132
  support: supports
  accessed_at: '2026-12-30T04:02:52.527498Z'
- evidence_id: lys-apex-aco
  kind: primary_source
  reference: DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip
  locator: Table S2, proteinGroups_R16_APEX_mito, rows 22 and 65, columns A–F, H–M
    and AC.
  summary: Aco1 and Aco2 passed the matrix filter. Their groups contained 24 and nine
    peptides, respectively. The normalized log₂ H/L and H/M values were 5.543 and
    5.220 for Aco1 and 3.368 and 3.278 for Aco2. The groups list P19414 and P39533
    separately.
  snapshot_sha256: 4bd7bbfdc2826c0e0fae3c34f54afce420ae6516a8e59792e1668de14baae132
  support: supports
  accessed_at: '2026-12-30T04:02:52.527498Z'
- evidence_id: lys-apex-lys12
  kind: primary_source
  reference: DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip
  locator: Table S2, proteinGroups_R16_APEX_mito, row 24, columns A–F, H–M and AC.
  summary: The P40495 group identifies Lys12 with six peptides. Its normalized log₂
    H/L and H/M values were 5.260 and 5.067. It passed the matrix filter.
  snapshot_sha256: 4bd7bbfdc2826c0e0fae3c34f54afce420ae6516a8e59792e1668de14baae132
  support: supports
  accessed_at: '2026-12-30T04:02:52.527498Z'
- evidence_id: lys-apex-lys4
  kind: primary_source
  reference: DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip
  locator: Table S2, proteinGroups_R16_APEX_mito, row 906, columns A–F, H–M and AC.
  summary: Lys4 (P49367) appears as a matrix reference protein with seven peptides.
    All three ratios are NA. The FAIL label therefore supplies no quantitative comparison
    between the matrix and cytosolic probes.
  snapshot_sha256: 4bd7bbfdc2826c0e0fae3c34f54afce420ae6516a8e59792e1668de14baae132
  support: context_only
  accessed_at: '2026-12-30T04:02:52.527498Z'
- evidence_id: lys-apex-aro8
  kind: primary_source
  reference: DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip
  locator: Table S2, proteinGroups_R16_APEX_mito, row 612, columns A–F, H–M and AC.
  summary: Aro8 (P53090) had 11 peptides and a matrix-to-cytosol ratio of 0.126. The
    normalized log₂ H/L and H/M values were 0.030 and −1.820. The protein did not
    pass the matrix filter.
  snapshot_sha256: 4bd7bbfdc2826c0e0fae3c34f54afce420ae6516a8e59792e1668de14baae132
  support: supports
  accessed_at: '2026-12-30T04:02:52.527498Z'
- evidence_id: lys-apex-lys9
  kind: primary_source
  reference: DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip
  locator: Table S2, proteinGroups_R16_APEX_mito, row 381, columns A–F, H–M and AC.
  summary: Lys9 (P38999) had six peptides and a matrix-to-cytosol ratio of 0.244.
    The normalized log₂ H/L and H/M values were 0.434 and −0.868. The protein did
    not pass the matrix filter.
  snapshot_sha256: 4bd7bbfdc2826c0e0fae3c34f54afce420ae6516a8e59792e1668de14baae132
  support: supports
  accessed_at: '2026-12-30T04:02:52.527498Z'
- evidence_id: lys-apex-pair
  kind: primary_source
  reference: DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip
  locator: Table S1, proteins_R11R12R13R14, rows 1164 and 1610, columns A–I.
  summary: The cytosolic R12 run recovered eight Lys9 and 15 Aro8 peptides. Neither
    protein yielded a peptide in the matrix R13 run or in the second cytosolic run
    R14. These counts alone cannot assign a compartment.
  snapshot_sha256: 4bd7bbfdc2826c0e0fae3c34f54afce420ae6516a8e59792e1668de14baae132
  support: context_only
  accessed_at: '2026-12-30T04:02:52.527498Z'
- evidence_id: lys-apex-lys1
  kind: primary_source
  reference: DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip
  locator: Table S2, proteinGroups_R16_APEX_mito, row 141, columns A–F, H–M and AC.
  summary: The group for Lys1 (P38998) had two peptides. Its normalized log₂ H/L was
    −0.273 and H/M was 0.557. It failed the matrix filter. These comparisons do not
    measure substrate delivery to peroxisomes.
  snapshot_sha256: 4bd7bbfdc2826c0e0fae3c34f54afce420ae6516a8e59792e1668de14baae132
  support: context_only
  accessed_at: '2026-12-30T04:02:52.527498Z'
- evidence_id: lys-apex-denominators
  kind: primary_source
  reference: PMID:31323700 https://doi.org/10.1111/febs.15007
  locator: Figure 4D–E and caption, p. 333.
  summary: The figure reports 1,153 quantified proteins, a comparison set of 191 known
    chromatin proteins and 218 proteins in the final cluster.
  snapshot_sha256: df859b4f6405ebcfe6a2a72472129cd116f7ef4d44f334465e201f78bd0187a6
  support: context_only
  accessed_at: '2026-12-30T04:02:52.527498Z'
- evidence_id: lys-apex-gal11
  kind: primary_source
  reference: DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip
  locator: Table S2, proteinGroups_R18_APEX_chrom, columns C–G and Z, including row
    599.
  summary: Requiring all three ratios gives 1,153 groups and 190 TP entries. Requiring
    H/L and H/M gives 1,154 groups and 191 TP entries. GAL11 has both ratios but lacks
    M/L. I retained the workbook calls.
  snapshot_sha256: 4bd7bbfdc2826c0e0fae3c34f54afce420ae6516a8e59792e1668de14baae132
  support: context_only
  accessed_at: '2026-12-30T04:02:52.527498Z'
- evidence_id: lys-apex-controls
  kind: primary_source
  reference: DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip
  locator: Table S2, proteinGroups_R18_APEX_chrom, columns C, D and Z, including rows
    61 and 234.
  summary: Among 218 groups passing the Htb1 filter were 124 TP, 81 Others, five FP-A
    and eight FP-B entries. The last two classes include Om45 and Pdi1. The filter
    alone cannot establish stable chromatin residence.
  snapshot_sha256: 4bd7bbfdc2826c0e0fae3c34f54afce420ae6516a8e59792e1668de14baae132
  support: context_only
  accessed_at: '2026-12-30T04:02:52.527498Z'
- evidence_id: lys-apex-lys1-lys2
  kind: primary_source
  reference: DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip
  locator: Table S2, proteinGroups_R18_APEX_chrom, rows 73 and 210, columns A–J and
    Z.
  summary: The P07702 and P38998 groups for Lys2 and Lys1 passed the Htb1 filter in
    the Others class. Their H/M ratios were 2.4711 and 2.1543. Neither result identifies
    a nuclear reaction. Detection of Lys2 peptides in a lys2 background cannot establish
    a functional reductase.
  snapshot_sha256: 4bd7bbfdc2826c0e0fae3c34f54afce420ae6516a8e59792e1668de14baae132
  support: context_only
  accessed_at: '2026-12-30T04:02:52.527498Z'
- evidence_id: lys-citrate-protein
  kind: primary_source
  reference: PMID:20371607 https://pubmed.ncbi.nlm.nih.gov/20371607/
  locator: Experimental Procedures, expression and purification of Yhm2p. Results,
    purification preceding the transport measurements.
  summary: The authors expressed yeast Yhm2 with six histidines at the C terminus,
    purified it from mitochondria on a nickel column and confirmed its identity by
    MALDI-TOF mass spectrometry. The purified protein migrated near 34 kDa.
  snapshot_sha256: fb7ab614695687f986928510e7ce78c4532022ae30db634bf93669b0b93ca018
  support: supports
  accessed_at: '2026-12-30T05:11:58.663852Z'
- evidence_id: lys-citrate-blot
  kind: primary_source
  reference: DOI:10.1074/jbc.M109.097188 https://sgd-prod-upload.s3.amazonaws.com:443/S000259398/20371607.zip
  locator: Supplement, p. 1 caption and p. 3, Figure S1A and B, lanes 1–4.
  summary: The anti-Yhm2 blot shows a faint band near 34 kDa in parental mitochondria,
    no corresponding band in the deletion lane and a strong band in mitochondria from
    cells expressing YHM2 on pYES2. The purified preparation in lane 4 gives a band
    at the same position.
  snapshot_sha256: e4b1d2f07d1d9189c0de4dec5b1cc8596d242026641c87544ddfb4b73735ee88
  support: supports
  accessed_at: '2026-12-30T05:11:58.663852Z'
- evidence_id: lys-citrate-tracer
  kind: primary_source
  reference: PMID:20371607 https://pubmed.ncbi.nlm.nih.gov/20371607/
  locator: Experimental Procedures, reconstitution and transport assays. Results,
    citrate self-exchange controls before Figure 1.
  summary: The investigators added labeled substrate to reconstituted vesicles at
    25 °C and used the first minute of uptake to estimate the initial rate. The control
    received the stopping inhibitors with the tracer. Boiling Yhm2 before reconstitution
    abolished detectable citrate self-exchange.
  snapshot_sha256: fb7ab614695687f986928510e7ce78c4532022ae30db634bf93669b0b93ca018
  support: supports
  accessed_at: '2026-12-30T05:11:58.663852Z'
- evidence_id: lys-citrate-competition
  kind: primary_source
  reference: PMID:20371607 https://pubmed.ncbi.nlm.nih.gov/20371607/
  locator: Results, kinetic constants of purified reconstituted Yhm2p, final two sentences
    of the paragraph reporting the double-reciprocal plots.
  summary: 2-Oxoglutarate competitively inhibited uptake of labeled citrate in exchange
    for citrate. The reported inhibition constant was 1.2 ± 0.12 mM, with four experiments
    per inhibitor. The readout was citrate self-exchange.
  snapshot_sha256: fb7ab614695687f986928510e7ce78c4532022ae30db634bf93669b0b93ca018
  support: supports
  accessed_at: '2026-12-30T05:11:58.663852Z'
- evidence_id: lys-citrate-rates
  kind: primary_source
  reference: PMID:20371607 https://pubmed.ncbi.nlm.nih.gov/20371607/
  locator: Results, kinetic constants of purified reconstituted Yhm2p, initial uptake
    and half-saturation measurements.
  summary: Either internal citrate or internal 2-oxoglutarate supported uptake of
    each tracer. Grouping both internal substrates, maximal rates in mmol per minute
    per gram of protein were 9.8 ± 1.2 for citrate and 10.3 ± 2.1 for 2-oxoglutarate.
    The apparent Km for 2-oxoglutarate uptake was 1.2 ± 0.15 mM.
  snapshot_sha256: fb7ab614695687f986928510e7ce78c4532022ae30db634bf93669b0b93ca018
  support: supports
  accessed_at: '2026-12-30T05:11:58.663852Z'
- evidence_id: lys-citrate-sucrose
  kind: primary_source
  reference: DOI:10.1074/jbc.M109.097188 https://sgd-prod-upload.s3.amazonaws.com:443/S000259398/20371607.zip
  locator: Supplement, p. 1 caption and p. 4, Figure S2A, activity profiles and immunoblots
    of odd-numbered fractions.
  summary: In oleate-induced UTL-7A cells the main Yhm2 and Mir1 bands coincided in
    sucrose fractions 15 and 17. The strongest Fox3 signal was in earlier fractions.
    The catalase and fumarase profiles overlapped near the mitochondrial peak.
  snapshot_sha256: e4b1d2f07d1d9189c0de4dec5b1cc8596d242026641c87544ddfb4b73735ee88
  support: supports
  accessed_at: '2026-12-30T05:11:58.663852Z'
- evidence_id: lys-citrate-second
  kind: primary_source
  reference: DOI:10.1074/jbc.M109.097188 https://sgd-prod-upload.s3.amazonaws.com:443/S000259398/20371607.zip
  locator: Supplement, p. 1 caption and p. 4, Figure S2B, Accudenz fractions 3–16.
  summary: After a second separation, Fox3 and Pex11 were strongest in fractions 8
    and 9. The main Yhm2 signal fell in fractions 13–15 with the mitochondrial marker
    Mir1. The blot shows no separate Yhm2 peak at the peroxisomal markers.
  snapshot_sha256: e4b1d2f07d1d9189c0de4dec5b1cc8596d242026641c87544ddfb4b73735ee88
  support: supports
  accessed_at: '2026-12-30T05:11:58.663852Z'
- evidence_id: lys-citrate-background
  kind: primary_source
  reference: PMID:20371607 https://pubmed.ncbi.nlm.nih.gov/20371607/
  locator: Results, subcellular distribution of Yhm2p, paragraph describing the two
    density gradients.
  summary: The authors noted overlap with the peroxisomal fraction at fraction 15
    in the first gradient. For the second experiment they used oleate-induced BJ1991
    lacking POX1, enriched peroxisomes on sucrose and fractionated the enriched material
    on Accudenz.
  snapshot_sha256: fb7ab614695687f986928510e7ce78c4532022ae30db634bf93669b0b93ca018
  support: supports
  accessed_at: '2026-12-30T05:11:58.663852Z'
- evidence_id: lys-citrate-yph
  kind: primary_source
  reference: DOI:10.1074/jbc.M109.097188 https://sgd-prod-upload.s3.amazonaws.com:443/S000259398/20371607.zip
  locator: Supplement, p. 1, Table S1, YPH499 and the YHM2 and CTP1 deletion rows.
  summary: The YPH499 parent carried lys2-801. The strain list places the YHM2 and
    CTP1 double deletion in this background, with HIS3 replacing YHM2 and KanMX3 replacing
    CTP1. This strain cannot establish the need for these carriers during lysine synthesis
    in a LYS2 strain.
  snapshot_sha256: e4b1d2f07d1d9189c0de4dec5b1cc8596d242026641c87544ddfb4b73735ee88
  support: supports
  accessed_at: '2026-12-30T05:11:58.663852Z'
- evidence_id: lys-citrate-plate
  kind: primary_source
  reference: PMID:20371607 https://pubmed.ncbi.nlm.nih.gov/20371607/
  locator: Experimental Procedures, yeast strains and growth conditions. Results and
    Figures 4 and 5A, acetate plates.
  summary: The authors supplied nutrients required by each strain. On minimal medium
    with acetate the YHM2 and CTP1 double deletion grew better than the YHM2 and ZWF1
    double deletion. On complete acetate medium without peroxide all grew. These plates
    tested carbon source and stress responses.
  snapshot_sha256: fb7ab614695687f986928510e7ce78c4532022ae30db634bf93669b0b93ca018
  support: supports
  accessed_at: '2026-12-30T05:11:58.663852Z'
- evidence_id: lys-citrate-w303
  kind: primary_source
  reference: PMID:30737343 https://pmc.ncbi.nlm.nih.gov/articles/PMC6450015/
  locator: Discussion, final paragraph before Materials and Methods, comparison with
    the lys2-801 strain.
  summary: The authors deleted CTP1 and YHM2 in W303-1A carrying LYS2 to test for
    a lysine requirement. They report a phenotype similar to that of the earlier lys2-801
    double mutant. They do not show the data or give growth measurements for this
    comparison.
  snapshot_sha256: 6da2e051945866cddff20ad80e312eb056760f74f5fdf2f6667a1ac8aee6bec8
  support: supports
  accessed_at: '2026-12-30T05:11:58.663852Z'
- evidence_id: lys-citrate-strains
  kind: primary_source
  reference: DOI:10.1128/AEM.03136-18 https://sgd-prod-upload.s3.amazonaws.com:443/S000298182/30737343.zip
  locator: Supplement, p. 10, Table S2, Saccharomyces cerevisiae section.
  summary: The table lists W303-1A, the vector control and three yhm2 deletion strains
    carrying the empty vector, yeast YHM2 or fungal yhmA. It does not list a strain
    lacking both CTP1 and YHM2.
  snapshot_sha256: 087a38bd0d7aeb3b4026c853a42cb32b92e1cc44921d51275676a5ad99202b87
  support: supports
  accessed_at: '2026-12-30T05:11:58.663852Z'
- evidence_id: lys-citrate-rescue
  kind: primary_source
  reference: PMID:30737343 https://pmc.ncbi.nlm.nih.gov/articles/PMC6450015/
  locator: Results, complementation in S. cerevisiae, Figure 6. Materials and Methods,
    strains and media.
  summary: The yhm2 single deletion grew poorly on 1% sodium acetate. Yeast YHM2 and
    the Aspergillus homolog yhmA each restored growth. All four rows grew on 2% glucose.
    The plate compares carbon sources and does not show a lysine supplementation series.
  snapshot_sha256: 6da2e051945866cddff20ad80e312eb056760f74f5fdf2f6667a1ac8aee6bec8
  support: supports
  accessed_at: '2026-12-30T05:11:58.663852Z'
- evidence_id: lys-citrate-identity
  kind: primary_source
  reference: DOI:10.1128/AEM.03136-18 https://sgd-prod-upload.s3.amazonaws.com:443/S000298182/30737343.zip
  locator: Supplement, p. 1, Figure S1B, five ScYhm2 alignment segments. Compare UniProtKB
    Q04013.
  summary: Removing the alignment gaps from ScYhm2 gives all 314 residues of the Q04013
    reference sequence. The alignment identifies the yeast comparator. It does not
    establish the sequence of the W303-1A clone.
  snapshot_sha256: 087a38bd0d7aeb3b4026c853a42cb32b92e1cc44921d51275676a5ad99202b87
  support: supports
  accessed_at: '2026-12-30T05:11:58.663852Z'
- evidence_id: lys-citrate-minimal
  kind: primary_source
  reference: PMID:20371607 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0d98/2878499/cc744595620e/zbc0271019310004.jpg
  locator: Figure 4, fourfold dilution series on minimal medium with acetate, rows
    1, 2, 4 and 7.
  summary: The YHM2 and CTP1 double mutant has colonies in the third dilution position.
    The YHM2 and ZWF1 double mutant has little growth beyond the first two positions.
    Both strains share the lys2-801 background.
  snapshot_sha256: b646d5a09893997e4f8d707d8253a139ac08f10bff7d93f0a27b553801b86e00
  support: context_only
  accessed_at: '2026-12-30T05:11:58.663852Z'
- evidence_id: lys-citrate-complete
  kind: primary_source
  reference: PMID:20371607 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0d98/2878499/26531d97e1a5/zbc0271019310005.jpg
  locator: Figure 5A, paired plates with acetate in complete medium, with and without
    peroxide.
  summary: All seven rows show growth across the untreated plate. Peroxide particularly
    reduces growth of the YHM2 and ZWF1 double mutant. This comparison measures sensitivity
    to oxidant in supplemented medium.
  snapshot_sha256: cc36f4db0832965afe7120d6e66f3c26705e86bbb3d991a530d813cddeee33df
  support: context_only
  accessed_at: '2026-12-30T05:11:58.663852Z'
- evidence_id: lys-citrate-complement
  kind: primary_source
  reference: PMID:30737343 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/605c/6450015/66801faf9a84/AEM.03136-18-f0006.jpg
  locator: Figure 6, tenfold dilution series, columns SD and SA, four yeast strains.
  summary: The vector control and both complemented strains retain colonies at higher
    dilution on acetate than the yhm2 deletion with empty vector. The rows test YHM2
    or yhmA complementation. None is labeled as a double deletion.
  snapshot_sha256: 5c1a67ef54e0b353a00c01ee2d52b8410d4f7122b53a50ca5af6b52879e489f4
  support: context_only
  accessed_at: '2026-12-30T05:11:58.663852Z'
- evidence_id: lys-citrate-dissertation
  kind: primary_source
  reference: Kadooka-2020 https://ir.kagoshima-u.ac.jp/record/15152/files/Diss_%E9%96%80%E5%B2%A1_%E5%8D%83%E5%B0%8B_RNK960_2020.pdf?download=1
  locator: Kagoshima University dissertation, record 15152, PDF pp. 23, 51 and 60,
    Table 3.1, Figure 3.12 and the last paragraph on yeast in the chapter discussion.
  summary: The thesis lists the W303-1A parent and reports complementation of the
    single deletion. The discussion also describes the LYS2 double mutant and marks
    the comparison as data not shown. This is the same research group and comparison.
  snapshot_sha256: 3c9af8a27d891c6cbf9deef3ab6aa18bfff019b7fe37362ed08b57e5d4f7f753
  support: context_only
  accessed_at: '2026-12-30T05:11:58.663852Z'
- evidence_id: lys-citrate-by4742
  kind: primary_source
  reference: PMID:38339147 https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10855732/fullTextXML
  locator: Materials and Methods, BY4742 and YBR291c and YMR241w disruption strains.
  summary: The BY4742 parent and both single deletion strains carry lys2Δ0. The experiment
    compares glucose with ethanol. It cannot establish whether the carriers are required
    in a strain able to synthesize lysine.
  snapshot_sha256: 9e6490831f31df05ad861cc117b8ca39209495e82588a0831d3866d771f001ae
  support: context_only
  accessed_at: '2026-12-30T05:11:58.663852Z'
- evidence_id: lys-storage-yid
  kind: primary_source
  reference: UniProtKB:Q12010 https://rest.uniprot.org/uniprotkb/Q12010.json
  locator: Q12010, genes[0], organism and uniProtKBCrossReferences[22, 37, 39, 42,
    43].
  summary: The reviewed S288C entry identifies YPQ1 at YOL092W as SGD S000005452.
    It assigns vacuolar membrane localization and lysine transport. The SGD export
    annotation cites PMID 42114997. The import annotation refers to a different experiment.
  snapshot_sha256: cb234282adf9d4415bd1c0cc799f9af176e7b7081d4cefda6e22c79811d2b49f
  support: supports
  accessed_at: '2026-12-30T13:27:03.555538Z'
- evidence_id: lys-storage-vid
  kind: primary_source
  reference: UniProtKB:P53273 https://rest.uniprot.org/uniprotkb/P53273.json
  locator: P53273, genes[0], organism and uniProtKBCrossReferences[20, 34, 38].
  summary: The reviewed S288C entry identifies VSB1 at YGR125W as SGD S000003357 and
    places the protein in the vacuolar membrane. The SGD lysine import annotation
    uses the mutant phenotype in PMID 42114997.
  snapshot_sha256: efe0788692358c3c6ad17ab3a547794474c3b98e28fd6ee42c1d6c118b05ea7b
  support: supports
  accessed_at: '2026-12-30T13:27:03.555538Z'
- evidence_id: lys-storage-membrane
  kind: primary_source
  reference: GO:0005774 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0005774
  locator: QuickGO GO:0005774, definition.
  summary: This membrane separates the vacuolar contents from the cytoplasm.
  snapshot_sha256: 3610085cbebe9d2f5ed50e7b4ec085bbbf836cc41085759f2b82f97cff6104f8
  support: supports
  accessed_at: '2026-12-30T13:27:03.555538Z'
- evidence_id: lys-storage-transport
  kind: primary_source
  reference: GO:0015189 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0015189
  locator: QuickGO GO:0015189, name and definition.
  summary: This activity moves L-lysine across a membrane. The term does not specify
    an organelle or direction.
  snapshot_sha256: 6c3fae0930abc983e88c5e121b576f802c23c34564024c4817c8c9fcd2ee4a12
  support: supports
  accessed_at: '2026-12-30T13:27:03.555538Z'
- evidence_id: lys-storage-import
  kind: primary_source
  reference: GO:0090517 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0090517
  locator: QuickGO GO:0090517, definition.
  summary: The destination for this transmembrane movement of L-lysine is the vacuole.
  snapshot_sha256: ca03a09ee9f5d3cc3fe00e739f63cded3e4cc0c827257829ba8d056c8170e940
  support: supports
  accessed_at: '2026-12-30T13:27:03.555538Z'
- evidence_id: lys-storage-export
  kind: primary_source
  reference: GO:0089707 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0089707
  locator: QuickGO GO:0089707, definition.
  summary: In this process L-lysine crosses the vacuolar membrane toward the outside
    of the vacuole.
  snapshot_sha256: e74f52c3ac22207c5fb7ce4de27d2d005962c96cf3f4c79a4334df298fe7ce0a
  support: supports
  accessed_at: '2026-12-30T13:27:03.555538Z'
- evidence_id: lys-storage-strain
  kind: primary_source
  reference: PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/PMC13160679.1.xml
  locator: Methods, yeast strains and growth conditions. Results, opening analysis
    of lysine accumulation.
  summary: The deletion and withdrawal series used derivatives of Σ1278b, which carries
    a premature stop in AVT4. The isotope switch used a separate BY4742 background.
    The study does not establish exact sequence identity with S288C.
  snapshot_sha256: 1d6a79a7451d870ad1d6993b0eb55737288a3de3d224662b1270bacb5bf14e48
  support: supports
  accessed_at: '2026-12-30T13:27:03.555538Z'
- evidence_id: lys-storage-pool
  kind: primary_source
  reference: PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/PMC13160679.1.xml
  locator: Figure 1A and Results, single deletions, overexpression and double mutant.
  summary: Soluble lysine decreased in vsb1Δ and increased in ypq1Δ cells. The double
    deletion resembled vsb1Δ. Overexpressing the corresponding genes from the TDH3
    promoter produced opposite changes to the single deletions.
  snapshot_sha256: 1d6a79a7451d870ad1d6993b0eb55737288a3de3d224662b1270bacb5bf14e48
  support: supports
  accessed_at: '2026-12-30T13:27:03.555538Z'
- evidence_id: lys-storage-fraction
  kind: primary_source
  reference: PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/PMC13160679.1.xml
  locator: Figure 1B and Results, CuCl2 permeabilization, UPLC and glutamate control.
  summary: The authors report more than 85% of soluble lysine in the vacuolar fraction
    across the tested strains. These strain averages concern the tested growth conditions.
    They do not give a general conversion from whole-cell lysine to free cytosolic
    lysine.
  snapshot_sha256: 1d6a79a7451d870ad1d6993b0eb55737288a3de3d224662b1270bacb5bf14e48
  support: supports
  accessed_at: '2026-12-30T13:27:03.555538Z'
- evidence_id: lys-storage-label
  kind: primary_source
  reference: PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/PMC13160679.1.xml
  locator: Figure 2B–C and E–F, cytochrome C permeabilization.
  summary: Initial uptake gave no significant difference in panel C. In the rsp5 background,
    over 60% of recovered label from supplied 14C-lysine was vacuolar, compared with
    about 20% after VSB1 deletion. The signal includes derivatives. Panel E shows
    different total signals despite dose adjustment.
  snapshot_sha256: 1d6a79a7451d870ad1d6993b0eb55737288a3de3d224662b1270bacb5bf14e48
  support: supports
  accessed_at: '2026-12-30T13:27:03.555538Z'
- evidence_id: lys-storage-acid
  kind: primary_source
  reference: PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/PMC13160679.1.xml
  locator: Figure 2E–F, bafilomycin A arm.
  summary: After bafilomycin A treatment more label from lysine appeared in the cytosolic
    fraction of rsp5 cells. This implicates vacuolar acidification in accumulation
    without measuring proton coupling by Vsb1.
  snapshot_sha256: 1d6a79a7451d870ad1d6993b0eb55737288a3de3d224662b1270bacb5bf14e48
  support: supports
  accessed_at: '2026-12-30T13:27:03.555538Z'
- evidence_id: lys-storage-vtag
  kind: primary_source
  reference: PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/PMC13160679.1.xml
  locator: Figure S3A–C and Results, Vsb1 truncations and substitutions.
  summary: In vsb1Δ cells, plasmid-encoded Vsb1 with C-terminal GFP under the native
    promoter showed vacuolar rim staining with FM4-64. The authors report that the
    GFP tag interferes with activity and used untagged proteins for the functional
    tests.
  snapshot_sha256: 1d6a79a7451d870ad1d6993b0eb55737288a3de3d224662b1270bacb5bf14e48
  support: supports
  accessed_at: '2026-12-30T13:27:03.555538Z'
- evidence_id: lys-storage-rescue
  kind: primary_source
  reference: PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/PMC13160679.1.xml
  locator: Figure S3D–E and Results, Vsb1 variants.
  summary: Untagged full-length Vsb1 restored the lysine pool in vsb1Δ cells. D223A,
    Y227A and E278A gave low levels despite membrane targeting of the corresponding
    GFP fusions. E275A gave levels near the wild-type control. This assay measures
    accumulation, without identifying a binding site.
  snapshot_sha256: 1d6a79a7451d870ad1d6993b0eb55737288a3de3d224662b1270bacb5bf14e48
  support: supports
  accessed_at: '2026-12-30T13:27:03.555538Z'
- evidence_id: lys-storage-ytag
  kind: primary_source
  reference: PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/PMC13160679.1.xml
  locator: Figure S5A–E and Results, Ypq1 turnover.
  summary: Chromosomal C-terminal Ypq1-GFP gave a soluble lysine pool similar to the
    control. With lysine present, the fusion marked the vacuolar membrane in both
    the parent and lys2Δ cells. During starvation some lys2Δ cells showed luminal
    signal and the immunoblot showed free GFP.
  snapshot_sha256: 1d6a79a7451d870ad1d6993b0eb55737288a3de3d224662b1270bacb5bf14e48
  support: supports
  accessed_at: '2026-12-30T13:27:03.555538Z'
- evidence_id: lys-storage-rna
  kind: primary_source
  reference: PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/PMC13160679.1.xml
  locator: Figure 4A and Methods, quantitative RT-PCR.
  summary: LYS9 RNA normalized to TBP1 was similar with lysine present. After withdrawal,
    ypq1Δ cells showed an earlier and larger transient rise than the parent. The authors
    sampled every 20 minutes in four biological replicates. RNA levels fell after
    lysine resupply.
  snapshot_sha256: 1d6a79a7451d870ad1d6993b0eb55737288a3de3d224662b1270bacb5bf14e48
  support: supports
  accessed_at: '2026-12-30T13:27:03.555538Z'
- evidence_id: lys-storage-stock
  kind: primary_source
  reference: PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/PMC13160679.1.xml
  locator: Figure 4B–D and Results, lysine starvation.
  summary: Cells started with similar soluble lysine pools. Six hours after withdrawal,
    lys2Δ ypq1Δ cells retained about 65% of their initial pool, whereas lys2Δ cells
    retained little. Additional loss of Ypq2 and Ypq3 did not significantly change
    retention in this test.
  snapshot_sha256: 1d6a79a7451d870ad1d6993b0eb55737288a3de3d224662b1270bacb5bf14e48
  support: supports
  accessed_at: '2026-12-30T13:27:03.555538Z'
- evidence_id: lys-storage-growth
  kind: primary_source
  reference: PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/PMC13160679.1.xml
  locator: Figure 4E, optical density after withdrawal.
  summary: After growth with 416 µM lysine, lys2Δ cells grew less upon withdrawal
    if they also lacked Ypq1 or Vsb1. This experiment tested use of reserves in cells
    unable to synthesize lysine.
  snapshot_sha256: 1d6a79a7451d870ad1d6993b0eb55737288a3de3d224662b1270bacb5bf14e48
  support: supports
  accessed_at: '2026-12-30T13:27:03.555538Z'
- evidence_id: lys-storage-switch
  kind: primary_source
  reference: PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/PMC13160679.1.xml
  locator: Methods, dynamic labeling. Results, Figure 5A–C and Table S2, FV1633 and
    FV1636.
  summary: Both BY4742 derivatives lacked LYS2 and ARG4. FV1636 also lacked YPQ1.
    The medium switch replaced light lysine with [13C6,15N2]lysine. The control called
    WT in this experiment cannot make lysine de novo.
  snapshot_sha256: 1d6a79a7451d870ad1d6993b0eb55737288a3de3d224662b1270bacb5bf14e48
  support: supports
  accessed_at: '2026-12-30T13:27:03.555538Z'
- evidence_id: lys-storage-proxy
  kind: primary_source
  reference: PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/PMC13160679.1.xml
  locator: Results, dynamic labeling, and Figure S7A.
  summary: In the auxotrophic background the authors estimated that over 95% of soluble
    lysine was vacuolar by copper permeabilization with phenylalanine as a cytosolic
    marker. They therefore used soluble lysine turnover to approximate vacuolar turnover.
  snapshot_sha256: 1d6a79a7451d870ad1d6993b0eb55737288a3de3d224662b1270bacb5bf14e48
  support: supports
  accessed_at: '2026-12-30T13:27:03.555538Z'
- evidence_id: lys-storage-data
  kind: primary_source
  reference: DOI:10.26508/lsa.202503520 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/LSA-2025-03520_Supplemental_Data_1.xlsx
  locator: Supplemental Data 1, renewal and growth (source), rows 7, 11, 15 and 79,
    83, 87, columns A–G. Fig 5E renewal_fract_Tukey_HSD, rows 28 and 34.
  summary: At 120 minutes, the three soluble lysine measurements per group give mean
    light fractions of 0.129 in the control and 0.265 in ypq1Δ. Growth dilution averaged
    0.485 and 0.484. The soluble fractions differed in the Tukey comparison. The total
    lysine comparison gave adjusted P = 0.185.
  snapshot_sha256: 457427715b1088f1bfc47afab4ca1ac5918d5ac16e4494607d8b969ab2a59cb8
  support: supports
  accessed_at: '2026-12-30T13:27:03.555538Z'
- evidence_id: lys-storage-model
  kind: primary_source
  reference: DOI:10.26508/lsa.202503520 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/LSA-2025-03520_Supplemental_Data_1.xlsx
  locator: Supplemental Data 1, Fig 6 transport rates, rows 4, 7, 9 and 12, columns
    A–D. Fig 6 transport_rates_Tukey_HSD, rows 34 and 52.
  summary: Estimated lysine export fell from 0.185 to 0.099 protein pools per hour
    with YPQ1 deletion in the simple model and from 0.708 to 0.204 in the detailed
    model. Both adjusted P values are below 0.001. The models fit the same labeling
    experiment.
  snapshot_sha256: 457427715b1088f1bfc47afab4ca1ac5918d5ac16e4494607d8b969ab2a59cb8
  support: supports
  accessed_at: '2026-12-30T13:27:03.555538Z'
- evidence_id: lys-storage-reverse
  kind: primary_source
  reference: PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/PMC13160679.1.xml
  locator: Figure 7A–B and Results, Ypq1 in acidification-deficient cells.
  summary: The rsp5 vph1Δ strain retained most label from supplied lysine in the vacuolar
    fraction. With YPQ1 also deleted, about 60% was cytosolic. Total uptake was comparable
    at the adjusted doses. The label includes derivatives, and the assay used cells
    with defective vacuolar acidification.
  snapshot_sha256: 1d6a79a7451d870ad1d6993b0eb55737288a3de3d224662b1270bacb5bf14e48
  support: supports
  accessed_at: '2026-12-30T13:27:03.555538Z'
- evidence_id: lys-storage-fig1
  kind: primary_source
  reference: PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/LSA-2025-03520_Fig1.jpg
  locator: Figure 1A–B.
  summary: The low pool in the double deletion resembles that in vsb1Δ. The vacuolar
    shares cluster high, although individual points can fall below the reported 85%
    summary.
  snapshot_sha256: 403077112ec670afd8a6e754e50cfbf453f55ca28dc582ec9518e7518ec5d992
  support: context_only
  accessed_at: '2026-12-30T13:27:03.555538Z'
- evidence_id: lys-storage-fig2
  kind: primary_source
  reference: PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/LSA-2025-03520_Fig2.jpg
  locator: Figure 2C, E and F.
  summary: Unequal total signals remain in E despite dose adjustment. F shows different
    intracellular distributions. The wording of the significance threshold in E does
    not warrant treating totals as equal.
  snapshot_sha256: d7f94e18c49f1ee84960a3477766226b74760b45adf89e8b037a0f1583920d0b
  support: context_only
  accessed_at: '2026-12-30T13:27:03.555538Z'
- evidence_id: lys-storage-fig3
  kind: primary_source
  reference: PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/LSA-2025-03520_Fig3.jpg
  locator: Figure 3C–F.
  summary: The growth plates test canavanine sensitivity. The main metabolite panels
    show arginine. The separate supplemental panels give the lysine comparison.
  snapshot_sha256: c88698277e33372bb3a7daeab39c0ecd2dbf39fb94d6b71f7132f93654ee73d0
  support: context_only
  accessed_at: '2026-12-30T13:27:03.555538Z'
- evidence_id: lys-storage-fig4
  kind: primary_source
  reference: PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/LSA-2025-03520_Fig4.jpg
  locator: Figure 4A–E.
  summary: The RNA curves differ at the 80 and 100 minute sampling points and converge
    later. The retention and residual growth panels use a separate lys2Δ comparison.
  snapshot_sha256: 96f483aa16fb97ec451d6ae5626d57901dd96cc37f2441b123bfe3f2120ad93f
  support: context_only
  accessed_at: '2026-12-30T13:27:03.555538Z'
- evidence_id: lys-storage-fig5
  kind: primary_source
  reference: PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/LSA-2025-03520_Fig5.jpg
  locator: Figure 5C–E.
  summary: The soluble light lysine fraction declines faster than expected from growth
    alone in the control. The separation with YPQ1 deletion is clearer in the soluble
    fraction than in total lysine.
  snapshot_sha256: 4df6eb769362d36020168e83fe2ce752ea4c66d03cfcacf1fc9909d3fcb07a6a
  support: context_only
  accessed_at: '2026-12-30T13:27:03.555538Z'
- evidence_id: lys-storage-fig6
  kind: primary_source
  reference: PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/LSA-2025-03520_Fig6.jpg
  locator: Figure 6B and E.
  summary: Both models place lysine export below the corresponding control in cells
    lacking Ypq1. The two scales reflect different assumptions about recycling.
  snapshot_sha256: 5599b44e229aa7794fbb277bfeb7ded2a2fc829ea3ae64c90bd8a6125766648f
  support: context_only
  accessed_at: '2026-12-30T13:27:03.555538Z'
- evidence_id: lys-storage-fig7
  kind: primary_source
  reference: PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/LSA-2025-03520_Fig7.jpg
  locator: Figure 7A–B.
  summary: The triple mutant retains less label in the vacuolar fraction than rsp5
    vph1Δ cells. The assay includes lysine derivatives.
  snapshot_sha256: 609c0b9f94b62d6fd23d3bcb7fd42bde9b3407dd432579c2db7a4ebb1f830f04
  support: context_only
  accessed_at: '2026-12-30T13:27:03.555538Z'
- evidence_id: lys-storage-figs3
  kind: primary_source
  reference: PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/LSA-2025-03520_FigS3.jpg
  locator: Figure S3A–E.
  summary: Panel D shows that untagged D223A, Y227A and E278A proteins fail to restore
    the lysine pool. Panel E measures histidine. The microscopy uses tagged variants.
  snapshot_sha256: e82eac8837df0c9f21559182da968d0370f505c20a176b521cf5d5888707b632
  support: context_only
  accessed_at: '2026-12-30T13:27:03.555538Z'
- evidence_id: lys-storage-figs5
  kind: primary_source
  reference: PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/LSA-2025-03520_FigS5.jpg
  locator: Figure S5A–E.
  summary: Ypq1-GFP appears at the vacuolar rim before withdrawal. Some signal enters
    the lumen in lys2Δ cells during starvation.
  snapshot_sha256: 4baa4162b3d06486e53166cb479d4a769ce2161ea3329784e7adbf6753c78ed7
  support: context_only
  accessed_at: '2026-12-30T13:27:03.555538Z'
- evidence_id: lys-storage-figs7
  kind: primary_source
  reference: PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/LSA-2025-03520_FigS7.jpg
  locator: Figure S7A.
  summary: In the labeling background most soluble lysine partitioned with the vacuolar
    fraction. Fractionation tests the proxy used to interpret the soluble pool.
  snapshot_sha256: 1272225eee3cb86f1c101cabcf838dbe85bd2809c0b5ed9e91948f4e0da841f7
  support: context_only
  accessed_at: '2026-12-30T13:27:03.555538Z'
- evidence_id: lys-storage-strains
  kind: primary_source
  reference: PMID:42114997 https://pmc-oa-opendata.s3.amazonaws.com/PMC13160679.1/LSA-2025-03520_TableS2.docx
  locator: Table S2, FV1633, FV1636, FV1638 and FV1639.
  summary: All four strains lack LYS2 and ARG4. FV1636 also lacks YPQ1 and FV1638
    lacks YPQ2. FV1639 lacks both transporters. The reference FV1633 cannot make lysine.
  snapshot_sha256: c129e8cfc96a35e00400037053e6d83012ea05623da1ad7023240d54ce4df503
  support: context_only
  accessed_at: '2026-12-30T13:27:03.555538Z'
- evidence_id: lys-homocitrate-cleavage
  kind: primary_source
  reference: PMID:10066 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A10066+AND+SRC%3AMED&resultType=core&format=json
  locator: Abstract, substrate dependence and absorbance assay.
  summary: An X2180 preparation cleaved acetyl-CoA in the presence of 2-oxoglutarate.
    The assay followed a dye at 600 nm and required enzyme and both substrates. The
    authors also detected activity in a glu3 mutant deficient in citrate synthase.
  snapshot_sha256: ba4fa45b707e0d310439710e075a0a5885f076e752c4eb9047f40f4f88b45c62
  support: supports
  accessed_at: '2026-12-30T15:44:52.768864Z'
- evidence_id: lys-homocitrate-product
  kind: primary_source
  reference: PMID:10066 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A10066+AND+SRC%3AMED&resultType=core&format=json
  locator: Abstract, radioactive product and acetyl donor.
  summary: The authors recovered radioactive homocitric acid from a reaction containing
    [1-¹⁴C]acetyl-CoA. The reported experiment does not separate the two synthases
    or identify a cellular compartment.
  snapshot_sha256: ba4fa45b707e0d310439710e075a0a5885f076e752c4eb9047f40f4f88b45c62
  support: supports
  accessed_at: '2026-12-30T15:44:52.768864Z'
- evidence_id: lys-homocitrate-inhibition
  kind: primary_source
  reference: PMID:10066 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A10066+AND+SRC%3AMED&resultType=core&format=json
  locator: Abstract, inhibition comparisons.
  summary: The yeast activity was sensitive to 5 mM L-lysine, metal chelators and
    sulfhydryl reagents. The abstract does not identify a metal or assign inhibition
    to a particular paralog.
  snapshot_sha256: ba4fa45b707e0d310439710e075a0a5885f076e752c4eb9047f40f4f88b45c62
  support: supports
  accessed_at: '2026-12-30T15:44:52.768864Z'
- evidence_id: lys-homocitrate-metal
  kind: primary_source
  reference: PMID:17002313 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A17002313+AND+SRC%3AMED&resultType=core&format=json
  locator: Abstract, metal analysis and analogues of 2-oxoglutarate.
  summary: Inductively coupled plasma mass spectrometry detected zinc in yeast homocitrate
    synthase. Analogue studies implicated the α-carboxylate and α-oxo groups in substrate
    binding. The abstract gives no gene assignment or metal occupancy for each isozyme.
  snapshot_sha256: 6c987e57a54bf6699a3cfe347f38fafe805e6a231eaa2ea2e3a828b258313b39
  support: supports
  accessed_at: '2026-12-30T15:44:52.768864Z'
- evidence_id: lys-homocitrate-isotope
  kind: primary_source
  reference: PMID:17002313 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A17002313+AND+SRC%3AMED&resultType=core&format=json
  locator: Abstract, solvent and primary kinetic isotope effects.
  summary: The solvent deuterium isotope effect was 1. With deuterated acetyl-CoA
    the primary effect was about 1.3 and varied little with pH. The authors favor
    a rate limitation during condensation.
  snapshot_sha256: 6c987e57a54bf6699a3cfe347f38fafe805e6a231eaa2ea2e3a828b258313b39
  support: supports
  accessed_at: '2026-12-30T15:44:52.768864Z'
- evidence_id: lys-homocitrate-hydrolysis
  kind: primary_source
  reference: PMID:17002313 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A17002313+AND+SRC%3AMED&resultType=core&format=json
  locator: Abstract, proposed acid–base sequence and hydrolysis of homocitryl-CoA.
  summary: The proposed sequence places 2-oxoglutarate at zinc before acetyl-CoA binding.
    After condensation, a base would activate zinc-bound water to hydrolyze homocitryl-CoA
    and release homocitrate and CoA. This is a mechanistic interpretation.
  snapshot_sha256: 6c987e57a54bf6699a3cfe347f38fafe805e6a231eaa2ea2e3a828b258313b39
  support: supports
  accessed_at: '2026-12-30T15:44:52.768864Z'
- evidence_id: lys-homocitrate-binding
  kind: primary_source
  reference: PMID:17002313 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A17002313+AND+SRC%3AMED&resultType=core&format=json
  locator: Abstract, pH profiles of V and the specificity constants.
  summary: The maximum rate gave apparent pKa values of 6.7 and 8.0. The acidic limbs
    for acetyl-CoA and 2-oxoglutarate differed in slope. These profiles do not count
    protons in the net equation.
  snapshot_sha256: 6c987e57a54bf6699a3cfe347f38fafe805e6a231eaa2ea2e3a828b258313b39
  support: supports
  accessed_at: '2026-12-30T15:44:52.768864Z'
- evidence_id: lys-homocitrate-culture
  kind: primary_source
  reference: DOI:10.18154/RWTH-2018-229042 https://d-nb.info/1189332507/34
  locator: Chapter 2.5, p. 116, section 2.5.4.3 and Figure 55 on p. 117.
  summary: CEN.PK113-7D received a mixture of [1-¹³C]glucose and uniformly labeled
    glucose in an 80 to 20 molar ratio. The tandem mass spectra came from material
    harvested during mid-exponential growth.
  snapshot_sha256: 4b4af0b6ebd7150b9d9feaa884e91aae28c0094275b56cf0f9e5a6aec19e9b57
  support: supports
  accessed_at: '2026-12-30T15:44:52.768864Z'
- evidence_id: lys-homocitrate-channels
  kind: primary_source
  reference: DOI:10.18154/RWTH-2018-229042 https://d-nb.info/1189332507/34
  locator: Chapter 2.5, Table 13 and the text after Figure 55, pp. 116–117.
  summary: For fully labeled biomass the measured shifts of the lysine 434 → 243 and
    leucine 302 → 200 transitions matched the predictions. The selected daughter ions
    lack C1. A different lysine transition, 434 → 230, missed its predicted daughter
    mass by one unit.
  snapshot_sha256: 4b4af0b6ebd7150b9d9feaa884e91aae28c0094275b56cf0f9e5a6aec19e9b57
  support: supports
  accessed_at: '2026-12-30T15:44:52.768864Z'
- evidence_id: lys-homocitrate-parents
  kind: primary_source
  reference: DOI:10.18154/RWTH-2018-229042 https://d-nb.info/1189332507/34
  locator: Chapter 2.5, pp. 118–119, Tables 14 and 15, M+2 and M+3 rows.
  summary: Within the M+2 parent, the share with label at C1 was 0.262 for lysine
    and 0.165 for leucine. Within M+3 the shares were 0.393 and 0.316. Daughter abundances
    sum to one separately for each parent mass.
  snapshot_sha256: 4b4af0b6ebd7150b9d9feaa884e91aae28c0094275b56cf0f9e5a6aec19e9b57
  support: supports
  accessed_at: '2026-12-30T15:44:52.768864Z'
- evidence_id: lys-homocitrate-pools
  kind: primary_source
  reference: DOI:10.18154/RWTH-2018-229042 https://d-nb.info/1189332507/34
  locator: Chapter 2.5, pp. 117 and 119–120, interpretation of carbon 1.
  summary: The authors treat lysine C1 as a reporter of cytosolic acetyl-CoA and leucine
    C1 as a reporter of mitochondrial acetyl-CoA. This interpretation assumes the
    biosynthetic sites. Neither acetyl-CoA pool was isolated in the comparison.
  snapshot_sha256: 4b4af0b6ebd7150b9d9feaa884e91aae28c0094275b56cf0f9e5a6aec19e9b57
  support: supports
  accessed_at: '2026-12-30T15:44:52.768864Z'
- evidence_id: lys-homocitrate-nucleus
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: SBML r_0543, geneProductAssociation, compartment n and products s_0533,
    s_0800 and s_0835.
  summary: The nuclear reaction joins acetyl-CoA, 2-oxoglutarate and water to form
    CoA, a proton and homocitrate. Either YDL131W (LYS21) or YDL182W (LYS20) satisfies
    its gene rule. The confidence level is 2.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-30T15:44:52.768864Z'
- evidence_id: lys-homocitrate-balance
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: SBML s_0835, boundaryCondition and all speciesReference entries across
    4,131 reactions.
  summary: Nuclear homocitrate is internal. Its sole coefficient is +1 in r_0543.
    Although the reaction bounds are 0 and 1000, balancing this species at steady
    state requires zero flux through r_0543. This constraint applies to the model.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-30T15:44:52.768864Z'
- evidence_id: lys-homocitrate-exchange
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: SBML r_1587 and r_1637, compartments c and n, bounds and notes.
  summary: The model allows 2-oxoglutarate and acetyl-CoA to move in either direction
    between cytoplasm and nucleus. Both rows have confidence zero and no assigned
    gene. Neither carries homocitrate.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-30T15:44:52.768864Z'
- evidence_id: lys-homocitrate-mito
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: SBML r_1838, compartment m, products and geneProductAssociation.
  summary: The mitochondrial synthase reaction has the same substrate stoichiometry,
    LYS21 or LYS20 rule and confidence level 2 as the nuclear one. Its product s_0834
    is distinct from nuclear s_0835.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-30T15:44:52.768864Z'
- evidence_id: lys-homocitrate-dehydration
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: SBML r_0027, name, species s_0834, s_0454 and s_0807 and gene YDR234W.
  summary: The name says 2-methylcitrate dehydratase. The reactant is mitochondrial
    homocitrate and the products are a butenetricarboxylate and water. The reversible
    row assigns this reaction to LYS4. The name and gene rule need separate checks
    against the chemistry and enzyme assays.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-30T15:44:52.768864Z'
- evidence_id: lys-homocitrate-hydration
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: SBML r_0542, species s_0454, s_0807 and s_0836 and geneProductAssociation.
  summary: The next reversible mitochondrial row adds water to the unsaturated tricarboxylate
    to form homoisocitrate. It permits YJL200C (ACO2) or YDR234W (LYS4). The gene
    rule does not distinguish the two enzyme activities measured in yeast.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-30T15:44:52.768864Z'
- evidence_id: lys-homocitrate-oxidation
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: SBML r_0545, mitochondrial reactants and products, YIL094C and bounds.
  summary: The model assigns LYS12 to oxidation of mitochondrial homoisocitrate with
    NAD. The forward row yields 2-oxoadipate, carbon dioxide and NADH. The lower bound
    is zero.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-30T15:44:52.768864Z'
- evidence_id: lys-homocitrate-carrier
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: SBML r_1099, geneProductAssociation, bounds and compartments m and c.
  summary: The ODC2 or ODC1 rule permits exchange of mitochondrial 2-oxoadipate for
    cytoplasmic 2-oxoglutarate. The bounds also permit the reverse direction. The
    model therefore does not select a physiological direction.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-30T15:44:52.768864Z'
- evidence_id: lys-homocitrate-catalog
  kind: database
  reference: DNB 1189332507 https://services.dnb.de/sru/dnb?version=1.1&operation=searchRetrieve&query=tit%3D%22High+Quality+13C+metabolic+flux+analysis+using+GC-MS%22&recordSchema=MARC21-xml
  locator: German National Library, MARC 1189332507, identifiers and electronic locations.
  summary: The catalog connects the Schmitz dissertation, DOI 10.18154/RWTH-2018-229042,
    RWTH record 745777 and the archived document. The catalog and the PDF describe
    one work.
  snapshot_sha256: 335a5971f8a51b104fdd180a30a752d6e9433bca3b7db54de914d5f097f2dc0b
  support: context_only
  accessed_at: '2026-12-30T15:44:52.768864Z'
- evidence_id: lys-homocitrate-m1
  kind: primary_source
  reference: DOI:10.18154/RWTH-2018-229042 https://d-nb.info/1189332507/34
  locator: Chapter 2.5, Tables 14 and 15 and discussion on p. 119.
  summary: For singly labeled lysine the prose gives 7.9% and the 435 → 243 row gives
    0.078. The 435 → 244 row gives 0.922. The corresponding C1 fraction for leucine
    is 0.050. These conditional values alone cannot yield total enrichment or exclude
    transport.
  snapshot_sha256: 4b4af0b6ebd7150b9d9feaa884e91aae28c0094275b56cf0f9e5a6aec19e9b57
  support: context_only
  accessed_at: '2026-12-30T15:44:52.768864Z'
- evidence_id: lys-homocitrate-attribution
  kind: primary_source
  reference: DOI:10.18154/RWTH-2018-229042 https://d-nb.info/1189332507/34
  locator: Chapter 2.5, p. 99, contributions.
  summary: The chapter credits Isabella Albert with the experiments and analysis for
    her 2014 master’s thesis. Andreas Schmitz and Birgitta Ebert prepared the manuscript.
    These accounts cannot count as independent experiments.
  snapshot_sha256: 4b4af0b6ebd7150b9d9feaa884e91aae28c0094275b56cf0f9e5a6aec19e9b57
  support: context_only
  accessed_at: '2026-12-30T15:44:52.768864Z'
- evidence_id: lys-homocitrate-version
  kind: database
  reference: Yeast-GEM v9.1.2 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.1.2/model/yeast-GEM.xml
  locator: model/yeast-GEM.xml, 4,105 reactions and species s_0835.
  summary: The eight reaction rows examined in v9.0.2 retain their stoichiometry,
    gene rules, bounds and confidence levels in v9.1.2. Only r_0543 produces nuclear
    homocitrate and no row consumes it. The releases share this constraint.
  snapshot_sha256: 1d107f1d5508324ff82b05bb4c974b41711cdf1599733aabe92ace150ea4808f
  support: context_only
  accessed_at: '2026-12-30T15:44:52.768864Z'
- evidence_id: lysine-nmr-nmr
  kind: primary_source
  reference: PMID:11298766 https://pubmed.ncbi.nlm.nih.gov/11298766/
  locator: Page 2465, cultivation, spectral analysis and fragment definitions.
  summary: Maaheimo et al. used CEN.PK 113-7D with glucose as the sole carbon source.
    Uniformly labeled glucose made up 10% of the glucose by mass. The NMR analysis
    separated the overlapping lysine and arginine α-carbon signals in hydrolyzed biomass.
  snapshot_sha256: c3367ca7db74dc32b916eca8899629f3cf56d9116160de2551f592be4d1572b0
  support: supports
  accessed_at: '2026-12-30T17:16:47.850860Z'
- evidence_id: lysine-nmr-carbon
  kind: primary_source
  reference: PMID:11298766 https://pubmed.ncbi.nlm.nih.gov/11298766/
  locator: Figure 2B on p. 2468, Lys and Leu, and the acetyl-CoA equations on p. 2470.
  summary: The map places acetyl-CoA carbons 1 and 2 at the carboxyl and α carbons
    of lysine. The remaining four lysine carbons come from 2-oxoglutarate carbons
    2–5. The model assigns the acetyl pair in lysine to the cytosol and that in leucine
    to mitochondria.
  snapshot_sha256: c3367ca7db74dc32b916eca8899629f3cf56d9116160de2551f592be4d1572b0
  support: supports
  accessed_at: '2026-12-30T17:16:47.850860Z'
- evidence_id: lysine-nmr-ambiguity
  kind: primary_source
  reference: PMID:11298766 https://pubmed.ncbi.nlm.nih.gov/11298766/
  locator: Page 2467, Biosynthesis of proteinogenic amino acids, left and right columns.
    Compare Figure 2B.
  summary: The left column assigns cytosolic acetyl-CoA to lysine synthesis. The right
    column names mitochondrial acetyl-CoA alongside cytosolic homocitrate synthase.
    Figure 2B draws the lysine acetyl pair in the cytosolic box.
  snapshot_sha256: c3367ca7db74dc32b916eca8899629f3cf56d9116160de2551f592be4d1572b0
  support: context_only
  accessed_at: '2026-12-30T17:16:47.850860Z'
- evidence_id: lysine-nmr-paired
  kind: primary_source
  reference: PMID:11298766 https://pubmed.ncbi.nlm.nih.gov/11298766/
  locator: Table 1 on p. 2471, Lys-Cα and Leu-Cα rows, f(2*) columns. Definitions
    on p. 2465.
  summary: For the lysine α carbon, the fraction assigned to an intact pair with the
    carboxyl carbon was 0.96 aerobically and 0.97 anaerobically. Leucine gave 0.96
    in both cultures. These fractions describe carbon connectivity rather than the
    fraction of all molecules labeled.
  snapshot_sha256: c3367ca7db74dc32b916eca8899629f3cf56d9116160de2551f592be4d1572b0
  support: supports
  accessed_at: '2026-12-30T17:16:47.850860Z'
- evidence_id: lysine-nmr-boundary
  kind: primary_source
  reference: PMID:11298766 https://pubmed.ncbi.nlm.nih.gov/11298766/
  locator: Table 1 on p. 2471, Lys-Cα and Lys-Cβ, and interpretation on p. 2472.
  summary: The lysine α-carbon entries for f(2) and f(3) are both 0.00 in both cultures.
    The authors use this pattern in assigning lysine synthesis to the aminoadipate
    route. It places a break between the two precursor fragments at the α–β bond.
  snapshot_sha256: c3367ca7db74dc32b916eca8899629f3cf56d9116160de2551f592be4d1572b0
  support: supports
  accessed_at: '2026-12-30T17:16:47.850860Z'
- evidence_id: lysine-nmr-exchange
  kind: primary_source
  reference: PMID:11298766 https://pubmed.ncbi.nlm.nih.gov/11298766/
  locator: Equations 12 and 13 on p. 2470, Table 2 on p. 2474, and intercompartmental
    fluxes on p. 2475.
  summary: The authors could not calculate either acetyl-CoA supply ratio because
    the labeling patterns did not distinguish the sources. Both ratios are listed
    as unavailable in both cultures. The authors considered equilibration and derivation
    of one pool from the other.
  snapshot_sha256: c3367ca7db74dc32b916eca8899629f3cf56d9116160de2551f592be4d1572b0
  support: supports
  accessed_at: '2026-12-30T17:16:47.850860Z'
- evidence_id: lysine-nmr-ref
  kind: primary_source
  reference: PMID:12796305 https://pubmed.ncbi.nlm.nih.gov/12796305/
  locator: Table 2 on p. 602, CEN.PK113-7D, acetate carbon fraction 0.04, Lys156,
    Pro142, Glu230 and Glu143.
  summary: The four sums of fractional labeling were 48.5, 18.8, 23.7 and 10.5 percent.
    Lys156 minus Pro142 gives 29.7% for the acetyl contribution under the stated carbon
    map. Glu230 minus Glu143 gives 13.2% across glutamate C3–C5 together.
  snapshot_sha256: 1f5eedb28a9357abe389aade6d9051df109653077c4e5fb0e4379af62973fd85
  support: supports
  accessed_at: '2026-12-30T17:16:47.850860Z'
- evidence_id: lysine-nmr-mut
  kind: primary_source
  reference: PMID:12796305 https://pubmed.ncbi.nlm.nih.gov/12796305/
  locator: Strains on p. 600 and Table 3 on p. 603, isogenic mae1 deletion, acetate
    carbon fraction 0.05.
  summary: In the deletion strain the sums for Lys156, Pro142, Glu230 and Glu143 were
    65.4, 15.6, 19.7 and 8.5 percent. The corresponding differences are 49.8% for
    the acetyl carbon and 11.2% for glutamate C3–C5 together. The reference culture
    had a different acetate fraction.
  snapshot_sha256: 1f5eedb28a9357abe389aade6d9051df109653077c4e5fb0e4379af62973fd85
  support: supports
  accessed_at: '2026-12-30T17:16:47.850860Z'
- evidence_id: lysine-nmr-map
  kind: primary_source
  reference: PMID:12796305 https://pubmed.ncbi.nlm.nih.gov/12796305/
  locator: Tables 2 and 3, precursor columns and footnotes, and acetate metabolism
    on p. 604.
  summary: Lys156 and Pro142 share 2-oxoglutarate carbons 2–5 in the map. Lys156 adds
    acetyl-CoA C2. Glu230 covers all five carbons and Glu143 covers C1 and C2. The
    authors use 2-oxoglutarate C4 as a mitochondrial marker and caution that precursor
    assignments may change on acetate.
  snapshot_sha256: 1f5eedb28a9357abe389aade6d9051df109653077c4e5fb0e4379af62973fd85
  support: supports
  accessed_at: '2026-12-30T17:16:47.850860Z'
- evidence_id: lysine-nmr-high
  kind: primary_source
  reference: PMID:12796305 https://pubmed.ncbi.nlm.nih.gov/12796305/
  locator: Table 2 on p. 602, acetate carbon fraction 0.46 and footnote c.
  summary: With 20% of the acetate labeled, the Lys156 and Pro142 values give 75.6
    − 58.3 = 17.3%. The Glu230 and Glu143 values give 72.1 − 28.4 = 43.7% over three
    carbons. These sums do not establish whether carbon 4 alone was more or less labeled
    than the lysine estimate.
  snapshot_sha256: 1f5eedb28a9357abe389aade6d9051df109653077c4e5fb0e4379af62973fd85
  support: supports
  accessed_at: '2026-12-30T17:16:47.850860Z'
- evidence_id: lysine-nmr-leu
  kind: primary_source
  reference: PMID:12796305 https://pubmed.ncbi.nlm.nih.gov/12796305/
  locator: Table 2 at acetate fraction 0.04 and p. 606, amino acid biosynthesis.
  summary: The authors estimate 9.2% labeling for the acetyl carbon in leucine. Leu158
    minus twice Ala99 gives 15.6 − 2 × 3.2 = 9.2%. Subtracting Val144 or Val127 instead
    gives 9.1% or 9.3%. The authors consider contributions from two forms of isopropylmalate
    synthase.
  snapshot_sha256: 1f5eedb28a9357abe389aade6d9051df109653077c4e5fb0e4379af62973fd85
  support: supports
  accessed_at: '2026-12-30T17:16:47.850860Z'
- evidence_id: lysine-nmr-fusion
  kind: primary_source
  reference: PMID:3275644 https://pubmed.ncbi.nlm.nih.gov/3275644/
  locator: Indexed abstract, LEU4–lacZ comparisons and expression of the short form.
  summary: Only the larger fusion product targeted mitochondria in the fractionation
    experiment. In a separate test, a strong promoter drove expression of the native
    short form. This protein formed a cytoplasmic dimer and supported leucine synthesis.
  snapshot_sha256: eb485048b74ed71511cf87b6636e7ecfd2206146deb5d2517b8372fd67228518
  support: context_only
  accessed_at: '2026-12-30T17:16:47.850860Z'
- evidence_id: lysine-nmr-image
  kind: primary_source
  reference: PMID:25841022 https://pubmed.ncbi.nlm.nih.gov/25841022/
  locator: Table 1, BY4741-701 and BY4741-702, microscopy methods and Figure 5, rows
    1 and 2.
  summary: Leu4 and Leu9 tagged separately with yECitrine both showed overlap with
    the mitochondrial marker in glucose-grown yeast. These strains and constructs
    differ from the tracer cultures. The images do not partition leucine synthesis
    between compartments.
  snapshot_sha256: 2371c986e1c291234490a398d47c1f6bfe06a0c6e8d40f7ab9a7e693e26f08dd
  support: context_only
  accessed_at: '2026-12-30T17:16:47.850860Z'
- evidence_id: lysine-nmr-bound
  kind: primary_source
  reference: PMID:12796305 https://pubmed.ncbi.nlm.nih.gov/12796305/
  locator: Tables 2 and 3, low acetate columns, Lys156, Glu230 and Glu143.
  summary: As a sensitivity check, assume a common 2-oxoglutarate pool and bound its
    contribution to Lys156 by all five glutamate carbons. Without using proline, the
    minimum differences are 48.5 − 23.7 − 13.2 = 11.6 points in the reference and
    65.4 − 19.7 − 11.2 = 34.5 points in the deletion strain.
  snapshot_sha256: 1f5eedb28a9357abe389aade6d9051df109653077c4e5fb0e4379af62973fd85
  support: context_only
  accessed_at: '2026-12-30T17:16:47.850860Z'
- evidence_id: lysine-nmr-rounding
  kind: primary_source
  reference: PMID:12796305 https://pubmed.ncbi.nlm.nih.gov/12796305/
  locator: Tables 2 and 3, differences between Lys156 − Pro142 and Glu230 − Glu143
    in column order.
  summary: The seven differences are −28.5, 16.5, −26.4 and −3.6 points in the reference
    and −32.8, 38.6 and −2.7 in the mutant. Only the two positive values separate
    the signals by this test. Rounding each of four entries to the nearest tenth could
    change a difference by up to 0.2 points.
  snapshot_sha256: 1f5eedb28a9357abe389aade6d9051df109653077c4e5fb0e4379af62973fd85
  support: context_only
  accessed_at: '2026-12-30T17:16:47.850860Z'
- evidence_id: lysine-nmr-notation
  kind: primary_source
  reference: PMID:11298766 https://pubmed.ncbi.nlm.nih.gov/11298766/
  locator: Page 2465, definitions of fragment fractions, Table 1 on p. 2471 and text
    on p. 2475 near Eq. 13.
  summary: The discussion uses f(2) to compare the two α carbons. Table 1 puts the
    large fractions for these carbons under f(2*) and prints 0.00 under f(2). I used
    the table headings for the numerical comparison and retained the authors’ conclusion
    that the exchange ratios could not be calculated.
  snapshot_sha256: c3367ca7db74dc32b916eca8899629f3cf56d9116160de2551f592be4d1572b0
  support: context_only
  accessed_at: '2026-12-30T17:16:47.850860Z'
- evidence_id: lysine-nmr-inhibition
  kind: primary_source
  reference: PMID:3275644 https://pubmed.ncbi.nlm.nih.gov/3275644/
  locator: Indexed abstract, final sentence on expression of the native short protein.
  summary: Leucine inhibited the short form with an apparent inhibitor constant near
    0.4 mM. The expression experiment demonstrates activity outside mitochondria but
    does not estimate its contribution in either tracer culture.
  snapshot_sha256: eb485048b74ed71511cf87b6636e7ecfd2206146deb5d2517b8372fd67228518
  support: context_only
  accessed_at: '2026-12-30T17:16:47.850860Z'
- evidence_id: lysine-nmr-controls
  kind: primary_source
  reference: PMID:25841022 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0dec/4452578/bb2e12dad968/zek9990944320005.jpg
  locator: Figure 5, rows 1–6, interpreted with the article caption.
  summary: The first two rows show the individual yellow fluorescent fusions alongside
    the mitochondrial marker. The third and fourth rows use reciprocal complementation
    constructs. The last two rows are controls. The complementation signal cannot
    give the fraction of leucine produced in mitochondria.
  snapshot_sha256: 5cdc81bdea7fe94175d211c63dea6797583220812b42e66772ad12961c0d0bea
  support: context_only
  accessed_at: '2026-12-30T17:16:47.850860Z'
- evidence_id: lys1-dinucleotide-oxidant
  kind: primary_source
  reference: PMID:17542618 https://pubmed.ncbi.nlm.nih.gov/17542618/
  locator: Europe PMC MED 17542618, title and abstractText, survey of NAD analogues
    in oxidative deamination.
  summary: The authors include NADP among the oxidized cofactors that support oxidative
    deamination by S. cerevisiae saccharopine dehydrogenase. They also tested analogues
    of lysine and 2-oxoglutarate. The abstract gives no strain or construct identity.
  accessed_at: '2026-12-31T00:09:23.042552Z'
  snapshot_sha256: b2e80969ffbac5cabd9ff91bd7cfcfedbfd946fcf2777525318ced866a095f39
  support: supports
- evidence_id: lys1-dinucleotide-reduced
  kind: primary_source
  reference: PMID:17542618 https://pubmed.ncbi.nlm.nih.gov/17542618/
  locator: Europe PMC MED 17542618, abstractText, comparison with the 2′-phosphorylated
    reduced dinucleotide.
  summary: The authors report little effect of the extra phosphate in NADPH on coenzyme
    binding or catalysis but poorer binding of substrates that bind next. This comparison
    concerns the reduced cofactor. It gives no rate for oxidation with NADP.
  accessed_at: '2026-12-31T00:09:23.042552Z'
  snapshot_sha256: b2e80969ffbac5cabd9ff91bd7cfcfedbfd946fcf2777525318ced866a095f39
  support: context_only
- evidence_id: lys1-dinucleotide-locus
  kind: database
  reference: UniProtKB:P38998 https://rest.uniprot.org/uniprotkb/P38998.json
  locator: Entry 208, organism.taxonId, genes[0], SGD cross-reference and proteinDescription.recommendedName.
  summary: The reviewed S288C protein is the NAD-dependent, lysine-forming saccharopine
    dehydrogenase. LYS1 at YIR034C maps to SGD S000001473. This identifies the candidate
    for the yeast assay without establishing NADP use by that strain.
  accessed_at: '2026-12-31T00:09:23.042552Z'
  snapshot_sha256: 6d986b1b222116fbceb8cee0064c33972f99283d9a782433442a44537e272c3b
  support: context_only
- evidence_id: lys1-dinucleotide-amine
  kind: primary_source
  reference: PMID:17223709 https://pubmed.ncbi.nlm.nih.gov/17223709/
  locator: Europe PMC MED 17223709, abstractText, pH dependence in the direction of
    lysine formation.
  summary: After NAD and saccharopine bind, the authors propose that a group with
    apparent pKa 6.2 accepts a proton from the secondary amine during oxidation and
    later protonates the amine of lysine. These are proposed internal transfers.
  accessed_at: '2026-12-31T00:09:23.042552Z'
  snapshot_sha256: 198f08879acf305e530c794619ddd0e1a299a0abe1e22640667c747f38ec2b64
  support: supports
- evidence_id: lys1-dinucleotide-water
  kind: primary_source
  reference: PMID:17223709 https://pubmed.ncbi.nlm.nih.gov/17223709/
  locator: Europe PMC MED 17223709, abstractText, imine hydrolysis and formation of
    the carbinolamine.
  summary: In the proposed mechanism a group with apparent pKa 7.2 accepts a proton
    from water as water attacks the imine. Further proton transfers accompany breakdown
    of the intermediate to 2-oxoglutarate and lysine. The model does not measure the
    net water coefficient.
  accessed_at: '2026-12-31T00:09:23.042552Z'
  snapshot_sha256: 198f08879acf305e530c794619ddd0e1a299a0abe1e22640667c747f38ec2b64
  support: supports
- evidence_id: lys1-dinucleotide-isotopes
  kind: primary_source
  reference: PMID:17223709 https://pubmed.ncbi.nlm.nih.gov/17223709/
  locator: Europe PMC MED 17223709, abstractText, reverse reaction and multiple isotope
    effects.
  summary: In the direction of saccharopine synthesis the authors observed primary
    deuterium effects except on V2/K(NADH). They infer a contribution from hydride
    transfer to rate limitation. The solvent effect also implicates proton transfer.
  accessed_at: '2026-12-31T00:09:23.042552Z'
  snapshot_sha256: 198f08879acf305e530c794619ddd0e1a299a0abe1e22640667c747f38ec2b64
  support: context_only
- evidence_id: lys1-dinucleotide-construct
  kind: primary_source
  reference: PMID:21819960 https://pubmed.ncbi.nlm.nih.gov/21819960/
  locator: PMC3174770, final paragraph of the Introduction, sections 2.2–2.4 and Table
    2 footnote a.
  summary: The authors tested K99M/C205S and D319A/C205S separately in yeast Lys1
    expressed in E. coli. C205S was the reference enzyme. The assay followed the loss
    of NADH during saccharopine formation.
  accessed_at: '2026-12-31T00:09:23.042552Z'
  snapshot_sha256: d46d6ab24af880ea8ef8fc8d66e14b04780e84e8f3e70b0a67b84a7f75cc781a
  support: supports
- evidence_id: lys1-dinucleotide-rate
  kind: primary_source
  reference: PMID:21819960 https://pubmed.ncbi.nlm.nih.gov/21819960/
  locator: PMC3174770, section 2.4 and Table 2, V2/Et row and footnotes a and b.
  summary: For saccharopine formation at pH 7.2, the reported turnover values were
    106 per second for the C205S reference, 68 ± 4 for K99M/C205S and 35 ± 5 for D319A/C205S.
    These measurements address the reverse reaction.
  accessed_at: '2026-12-31T00:09:23.042552Z'
  snapshot_sha256: d46d6ab24af880ea8ef8fc8d66e14b04780e84e8f3e70b0a67b84a7f75cc781a
  support: supports
- evidence_id: lys1-dinucleotide-nadh
  kind: primary_source
  reference: PMID:21819960 https://pubmed.ncbi.nlm.nih.gov/21819960/
  locator: PMC3174770, Table 2, K(NADH) row and footnote a.
  summary: During saccharopine formation the apparent Michaelis constants for NADH
    were 0.01, 0.20 ± 0.01 and 0.23 ± 0.01 mM for C205S, K99M/C205S and D319A/C205S,
    respectively. These are kinetic parameters for a substrate in the reverse direction.
  accessed_at: '2026-12-31T00:09:23.042552Z'
  snapshot_sha256: d46d6ab24af880ea8ef8fc8d66e14b04780e84e8f3e70b0a67b84a7f75cc781a
  support: supports
- evidence_id: lys1-dinucleotide-lys
  kind: primary_source
  reference: PMID:21819960 https://pubmed.ncbi.nlm.nih.gov/21819960/
  locator: PMC3174770, Table 2, K(Lys) row and footnote a.
  summary: During saccharopine formation the apparent Michaelis constants for lysine
    were 0.89, 99 ± 4 and 1.2 ± 0.2 mM for C205S, K99M/C205S and D319A/C205S, respectively.
    These are kinetic parameters for a substrate in the reverse direction.
  accessed_at: '2026-12-31T00:09:23.042552Z'
  snapshot_sha256: d46d6ab24af880ea8ef8fc8d66e14b04780e84e8f3e70b0a67b84a7f75cc781a
  support: supports
- evidence_id: lys1-dinucleotide-kg
  kind: primary_source
  reference: PMID:21819960 https://pubmed.ncbi.nlm.nih.gov/21819960/
  locator: PMC3174770, Table 2, K(α-Kg) row and footnote a.
  summary: During saccharopine formation the apparent Michaelis constants for 2-oxoglutarate
    were 0.11, 8.8 ± 0.4 and 0.21 ± 0.02 mM for C205S, K99M/C205S and D319A/C205S,
    respectively. These are kinetic parameters for a substrate in the reverse direction.
  accessed_at: '2026-12-31T00:09:23.042552Z'
  snapshot_sha256: d46d6ab24af880ea8ef8fc8d66e14b04780e84e8f3e70b0a67b84a7f75cc781a
  support: supports
- evidence_id: lys1-dinucleotide-57951
  kind: database
  reference: RHEA:19374 https://www.rhea-db.org/rhea/19374
  locator: Rhea 142 RDF, 19374, 19373_L, rh:contains1, Participant_19373_compound_4421,
    rh:compound and rh:accession.
  summary: The substrate side of the lysine-forming NADP reaction lists one Compound_4421
    (CHEBI:57951, formula C11H19N2O6, charge -1).
  accessed_at: '2026-12-31T00:09:23.042552Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: lys1-dinucleotide-58349
  kind: database
  reference: RHEA:19374 https://www.rhea-db.org/rhea/19374
  locator: Rhea 142 RDF, 19374, 19373_L, rh:contains1, Participant_19373_compound_5188,
    rh:compound and rh:accession.
  summary: The substrate side of the lysine-forming NADP reaction lists one Compound_5188
    (CHEBI:58349, formula C21H25N7O17P3, charge -3).
  accessed_at: '2026-12-31T00:09:23.042552Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: lys1-dinucleotide-15377
  kind: database
  reference: RHEA:19374 https://www.rhea-db.org/rhea/19374
  locator: Rhea 142 RDF, 19374, 19373_L, rh:contains1, Participant_19373_compound_1283,
    rh:compound and rh:accession.
  summary: The substrate side of the lysine-forming NADP reaction lists one Compound_1283
    (CHEBI:15377, formula H2O, charge 0).
  accessed_at: '2026-12-31T00:09:23.042552Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: lys1-dinucleotide-32551
  kind: database
  reference: RHEA:19374 https://www.rhea-db.org/rhea/19374
  locator: Rhea 142 RDF, 19374, 19373_R, rh:contains1, Participant_19373_compound_3235,
    rh:compound and rh:accession.
  summary: The product side of the lysine-forming NADP reaction lists one Compound_3235
    (CHEBI:32551, formula C6H15N2O2, charge 1).
  accessed_at: '2026-12-31T00:09:23.042552Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: lys1-dinucleotide-16810
  kind: database
  reference: RHEA:19374 https://www.rhea-db.org/rhea/19374
  locator: Rhea 142 RDF, 19374, 19373_R, rh:contains1, Participant_19373_compound_2975,
    rh:compound and rh:accession.
  summary: The product side of the lysine-forming NADP reaction lists one Compound_2975
    (CHEBI:16810, formula C5H4O5, charge -2).
  accessed_at: '2026-12-31T00:09:23.042552Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: lys1-dinucleotide-57783
  kind: database
  reference: RHEA:19374 https://www.rhea-db.org/rhea/19374
  locator: Rhea 142 RDF, 19374, 19373_R, rh:contains1, Participant_19373_compound_3438,
    rh:compound and rh:accession.
  summary: The product side of the lysine-forming NADP reaction lists one Compound_3438
    (CHEBI:57783, formula C21H26N7O17P3, charge -4).
  accessed_at: '2026-12-31T00:09:23.042552Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: lys1-dinucleotide-15378
  kind: database
  reference: RHEA:19374 https://www.rhea-db.org/rhea/19374
  locator: Rhea 142 RDF, 19374, 19373_R, rh:contains1, Participant_19373_compound_3249,
    rh:compound and rh:accession.
  summary: The product side of the lysine-forming NADP reaction lists one Compound_3249
    (CHEBI:15378, formula H, charge 1).
  accessed_at: '2026-12-31T00:09:23.042552Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: lys1-dinucleotide-old
  kind: primary_source
  reference: PMID:4287986 https://doi.org/10.1016/S0021-9258(18)96483-5
  locator: Page 3438, Table IV, experiment 1, and Coenzyme Specificity.
  summary: Relative reduction rates with saccharopine were 100 for NAD and 5 for NADP.
    The prose says that NADP could not replace NAD. The separate comparison of NADPH
    with NADH concerns the opposite direction.
  accessed_at: '2026-12-31T00:09:23.042552Z'
  snapshot_sha256: 89546d36bd66ddbf28a7bb9dc89e27965c86f5f176ce8bd56213d68d15df6423
  support: context_only
- evidence_id: lys1-dinucleotide-specificity
  kind: primary_source
  reference: PMID:21819960 https://pubmed.ncbi.nlm.nih.gov/21819960/
  locator: PMC3174770, abstract, section 3.2 and Table 2, V2/K(NADH) per unit enzyme.
  summary: The abstract reports a 33-fold decrease for D319A. Section 3.2 gives 72-fold.
    The table lists 1.1 × 10⁷ and 1.5 × 10⁵ M⁻¹ s⁻¹ for C205S and D319A/C205S, respectively.
    Rounded tabular values support the larger decrease. The record uses individual
    rate and Michaelis parameters.
  accessed_at: '2026-12-31T00:09:23.042552Z'
  snapshot_sha256: d46d6ab24af880ea8ef8fc8d66e14b04780e84e8f3e70b0a67b84a7f75cc781a
  support: context_only
- evidence_id: lys1-dinucleotide-comparison
  kind: database
  reference: RHEA:19374 https://www.rhea-db.org/rhea/19374
  locator: Rhea 142 RDF, equations for entries 19374, 12441 and 10021, and reaction
    sides 19373_L and 19373_R.
  summary: The lysine-forming equations use NADP or NAD. The other NADP cleavage produces
    glutamate and aminoadipate semialdehyde. Both sides of 19374 contain C32H46N9O24P3
    in total and have charge −4. These equations do not assign a yeast compartment.
  accessed_at: '2026-12-31T00:09:23.042552Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: gpd-control-coid
  kind: authority
  reference: UniProtKB:P50091 https://rest.uniprot.org/uniprotkb/P50091.json
  locator: 'Reviewed P50091, #/organism/taxonId, #/genes/0 and #/uniProtKBCrossReferences/24.'
  summary: The S288C gene PEX21 at YGR239C encodes P50091 and maps to SGD S000003471.
  accessed_at: '2026-12-31T07:55:41.873076Z'
  snapshot_sha256: 9abd42f6bee0c3aa14e650f27d25fd53d92d3ceed86a90921a7d53799d218737
  support: supports
- evidence_id: gpd-control-kid
  kind: authority
  reference: UniProtKB:P12688 https://rest.uniprot.org/uniprotkb/P12688.json
  locator: 'Reviewed P12688, #/organism/taxonId, #/genes/0 and #/uniProtKBCrossReferences/19.'
  summary: The S288C gene YPK1 at YKL126W encodes P12688 and maps to SGD S000001609.
  accessed_at: '2026-12-31T07:55:41.873076Z'
  snapshot_sha256: b2ef69bc9d58c952d4513b7d1eada01bc8f082ad6a8aaa6369fb98d5bf8fbe92
  support: supports
- evidence_id: gpd-control-sites
  kind: authority
  reference: UniProtKB:Q00055 https://rest.uniprot.org/uniprotkb/Q00055.json
  locator: 'Reviewed Q00055, #/genes/0, #/uniProtKBCrossReferences/30, #/sequence/value
    and modified residues at 24 and 27.'
  summary: GPD1 at YDL022W maps to SGD S000002180. The S288C reference sequence contains
    serines at positions 24 and 27. Both positions carry phosphoserine annotations.
    These do not identify the kinase in any particular experiment.
  accessed_at: '2026-12-31T07:55:41.873076Z'
  snapshot_sha256: a87da4ce0188584719d216b3899bb491d398bd2c3ff11ff0462f72954c447834
  support: supports
- evidence_id: gpd-control-series
  kind: primary_source
  reference: PMID:26276932 https://pmc.ncbi.nlm.nih.gov/articles/PMC4646183/
  locator: Table 1, UTL-7A derivatives. Figure 2A, left and right panels and legend.
  summary: The strain series includes single deletions of PEX18 and PEX21 and a double
    deletion. The authors separated organelles from cells grown with oleate and salt
    and compared a plasmid Gpd1-GFP reporter with the red peroxisomal marker DsRed-SKL.
  accessed_at: '2026-12-31T07:55:41.873076Z'
  snapshot_sha256: 283799288e3d9b7fa30ab7ba11ed5bb2b038d8836c457c2cec694b849859577c
  support: supports
- evidence_id: gpd-control-fraction
  kind: primary_source
  reference: PMID:26276932 https://pmc.ncbi.nlm.nih.gov/articles/PMC4646183/
  locator: Results on PTS2 co-receptors, Figure 2A, left. Compare Gpd1, Fox3 and Pcs60
    in fractions 3–4 and 25–27.
  summary: Gpd1 cofractionated with the peroxisome marker Pcs60 in wild type and cells
    lacking Pex18. Loss of Pex21 shifted Gpd1 to the soluble fractions. The thiolase
    Fox3 retained a peroxisomal signal in each single deletion.
  accessed_at: '2026-12-31T07:55:41.873076Z'
  snapshot_sha256: 283799288e3d9b7fa30ab7ba11ed5bb2b038d8836c457c2cec694b849859577c
  support: supports
- evidence_id: gpd-control-puncta
  kind: primary_source
  reference: PMID:26276932 https://pmc.ncbi.nlm.nih.gov/articles/PMC4646183/
  locator: Figure 2A, right, Gpd1-GFP, DsRed-SKL and merge columns.
  summary: Gpd1-GFP puncta overlapped the red marker in wild type and cells lacking
    Pex18. In both strains lacking Pex21, the green signal was diffuse while the red
    marker retained puncta.
  accessed_at: '2026-12-31T07:55:41.873076Z'
  snapshot_sha256: 283799288e3d9b7fa30ab7ba11ed5bb2b038d8836c457c2cec694b849859577c
  support: supports
- evidence_id: gpd-control-relative
  kind: primary_source
  reference: PMID:26276932 https://pmc.ncbi.nlm.nih.gov/articles/PMC4646183/
  locator: Figure 2B, YNBGO at two salt concentrations and YPD with salt, bars and
    blots. Image zbc0441527500002.jpg, SHA-256 5e17fb199577b8a3a530f0c811bc56466a68a7f8533f6997e2e70923c5806abe.
  summary: The authors set the wild-type Gpd1 signal in pooled peroxisome-enriched
    fractions to 100% for each comparison. By visual estimate, the PEX18 deletion
    retained about 70–90% and the PEX21 deletion less than 5% in all three panels.
    These values do not measure the fraction of total Gpd1 imported.
  accessed_at: '2026-12-31T07:55:41.873076Z'
  snapshot_sha256: 283799288e3d9b7fa30ab7ba11ed5bb2b038d8836c457c2cec694b849859577c
  support: supports
- evidence_id: gpd-control-complex
  kind: primary_source
  reference: PMID:26276932 https://pmc.ncbi.nlm.nih.gov/articles/PMC4646183/
  locator: Figure 1B and accompanying Results, soluble and membrane fractions of the
    Pex21 affinity preparation. Table 1, Pex21 fusion.
  summary: Under salt stress, affinity purification of tagged Pex21 recovered Gpd1
    and Pex7 in the cytosolic fraction. Fox3 was detectable in the cells but absent
    from that preparation. Copurification does not establish direct contact between
    every pair.
  accessed_at: '2026-12-31T07:55:41.873076Z'
  snapshot_sha256: 283799288e3d9b7fa30ab7ba11ed5bb2b038d8836c457c2cec694b849859577c
  support: supports
- evidence_id: gpd-control-hybrid
  kind: primary_source
  reference: PMID:28209961 https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5314374/fullTextXML
  locator: Figure 5A, yeast two-hybrid comparisons and accompanying Results. Compare
    Figure S1A.
  summary: The two-hybrid assay detected interactions of Gpd1 with Pex7 and Pex21.
    The localization assay independently showed loss of Gpd1-GFP overlap with the
    peroxisome marker in each corresponding deletion.
  accessed_at: '2026-12-31T07:55:41.873076Z'
  snapshot_sha256: 6f65a2f25b0490cafa28544d211e96b31723f01e2a44e86b59784da5cf7f1dbb
  support: supports
- evidence_id: gpd-control-receptor
  kind: primary_source
  reference: PMID:20026609 https://pmc.ncbi.nlm.nih.gov/articles/PMC2825468/
  locator: Figure 2B–C and accompanying Results, genomic Gpd1-GFP and the reporter
    lacking its N-terminal signal.
  summary: In BY4742 derivatives the genomic reporter lost puncta after deletion of
    PEX7 and retained them after deletion of PEX5. Removing the N-terminal targeting
    signal from a separate reporter impaired targeting in cells lacking endogenous
    Gpd1.
  accessed_at: '2026-12-31T07:55:41.873076Z'
  snapshot_sha256: 076961ac7aef9d66aea7569555ae28ab30a02a913f764a493cfb47acb01b4163
  support: supports
- evidence_id: gpd-control-double
  kind: primary_source
  reference: PMID:20026609 https://pmc.ncbi.nlm.nih.gov/articles/PMC2825468/
  locator: Results on control of import and Figure 3A, confocal comparison in glucose-grown
    cells lacking GPD1.
  summary: Gpd1-GFP with alanine at both positions 24 and 27 retained some small puncta.
    It concentrated less efficiently in peroxisomes than wild type or the double aspartate
    variant. This comparison cannot assign the effect to either residue alone.
  accessed_at: '2026-12-31T07:55:41.873076Z'
  snapshot_sha256: 076961ac7aef9d66aea7569555ae28ab30a02a913f764a493cfb47acb01b4163
  support: supports
- evidence_id: gpd-control-loading
  kind: primary_source
  reference: PMID:20026609 https://pmc.ncbi.nlm.nih.gov/articles/PMC2825468/
  locator: Figure 3B and legend, postnuclear supernatant, 20KgS and 20KgP.
  summary: The double alanine reporter gave less signal in the pellet than either
    comparison protein. The pellet included mitochondria and peroxisomes. The authors
    loaded ten cell equivalents of pellet and one of supernatant. Comparing raw band
    intensities across these fractions would misstate the distribution.
  accessed_at: '2026-12-31T07:55:41.873076Z'
  snapshot_sha256: 076961ac7aef9d66aea7569555ae28ab30a02a913f764a493cfb47acb01b4163
  support: supports
- evidence_id: gpd-control-salt
  kind: primary_source
  reference: PMID:20026609 https://pmc.ncbi.nlm.nih.gov/articles/PMC2825468/
  locator: Figure 5C–E and corresponding Results on growth under osmotic stress.
  summary: Reporters with added peroxisomal or nuclear targeting showed more cytosolic
    fluorescence after salt stress. The strains grew at similar rates under salt stress.
    This comparison cannot establish equivalent access to peroxisomal NADH during
    lysine synthesis.
  accessed_at: '2026-12-31T07:55:41.873076Z'
  snapshot_sha256: 076961ac7aef9d66aea7569555ae28ab30a02a913f764a493cfb47acb01b4163
  support: supports
- evidence_id: gpd-control-purify
  kind: primary_source
  reference: PMID:22988299 https://pmc.ncbi.nlm.nih.gov/articles/PMC3486180/
  locator: Methods, protein expression and purification. Table 2, pBG1805 entries.
    Figure 4A, Gpd1 preparations.
  summary: The investigators expressed Ypk1 and Gpd1 in yeast strain YSC3880 using
    pBG1805. The preparation involved affinity capture and release with 3C protease.
    The Gpd1 comparison included wild type, S24A and S24E/S27E.
  accessed_at: '2026-12-31T07:55:41.873076Z'
  snapshot_sha256: e3d2502ed15740e3113f30d277bcdf7c32fe3ed734210c5cd7bf59e652e4916f
  support: supports
- evidence_id: gpd-control-phosphate
  kind: primary_source
  reference: PMID:22988299 https://pmc.ncbi.nlm.nih.gov/articles/PMC3486180/
  locator: Figure 3A–C and Results on the Gpd1 kinase. Compare radiolabel, phosphospecific
    antibody and mobility shift.
  summary: Purified Ypk1 phosphorylated Gpd1. Replacing Ser24 with alanine abolished
    the signal. Neither Sch9 nor Ypk2 gave comparable phosphorylation in the purified
    assay.
  accessed_at: '2026-12-31T07:55:41.873076Z'
  snapshot_sha256: e3d2502ed15740e3113f30d277bcdf7c32fe3ed734210c5cd7bf59e652e4916f
  support: supports
- evidence_id: gpd-control-activity
  kind: primary_source
  reference: PMID:22988299 https://pmc.ncbi.nlm.nih.gov/articles/PMC3486180/
  locator: Figure 4A and Results on Gpd1 activity. Methods, spectrophotometric assay
    at 340 nm.
  summary: After phosphorylation by Ypk1, purified Gpd1 consumed NADH with dihydroxyacetone
    phosphate at about half the original rate. Ypk1 treatment did not lower activity
    of the S24A protein. The S24E/S27E double substitution also lowered activity.
  accessed_at: '2026-12-31T07:55:41.873076Z'
  snapshot_sha256: e3d2502ed15740e3113f30d277bcdf7c32fe3ed734210c5cd7bf59e652e4916f
  support: supports
- evidence_id: gpd-control-cell
  kind: primary_source
  reference: PMID:22988299 https://pmc.ncbi.nlm.nih.gov/articles/PMC3486180/
  locator: Figure 3D–E and Results on Ypk1 and Ypk2 in yeast.
  summary: In cells lacking Ypk2, conditional inactivation of Ypk1 reduced Gpd1 phosphorylation.
    The authors report that deleting YPK1 alone did not prevent phosphorylation and
    do not show that comparison. The result leaves room for another kinase in cells.
  accessed_at: '2026-12-31T07:55:41.873076Z'
  snapshot_sha256: e3d2502ed15740e3113f30d277bcdf7c32fe3ed734210c5cd7bf59e652e4916f
  support: supports
- evidence_id: gpd-control-lys
  kind: primary_source
  reference: PMID:28928432 https://pubmed.ncbi.nlm.nih.gov/28928432/
  locator: Figure 3B, D and E, targeting and K245A controls. Figure 4B–C, ratio and
    growth after complementation.
  summary: The lysine study compared Gpd1 targeting and catalytic variants. Gpd1-GFP
    improved growth without lysine and lowered the saccharopine to lysine ratio in
    cells lacking Mdh3 and Gpd1. The experiment did not test the Ser24 and Ser27 substitutions.
  accessed_at: '2026-12-31T07:55:41.873076Z'
  snapshot_sha256: e7abf4105cdbb396e1dcc8162ea7b383a4c6f7fbb17b92f89f71fe97fa8ccdbc
  support: supports
- evidence_id: gpd-control-plasmids
  kind: primary_source
  reference: DOI:10.3390/biom13091294 https://pmc-oa-opendata.s3.amazonaws.com/PMC10526880.1/biomolecules-13-01294-s001.zip
  locator: Supplement, Table S3, p. 11. Compare pEH117 and pSLV24 with pEW324 and
    pSLV39, and the separate pSC120 and pSC132 rows.
  summary: The authors list two ways to express the D. hansenii carrier under TPI1
    control. Plasmid pSLV24 encodes the GFP fusion and pSLV39 encodes an untagged
    protein. The untagged constructs pSC120 and pSC132 use the CTA1 promoter.
  accessed_at: '2026-12-31T07:55:41.873076Z'
  snapshot_sha256: a88510e33c228e42e43c9bbf13c53c9439226438b4b0bdac4e0323a89b73f377
  support: supports
- evidence_id: gpd-control-rows
  kind: primary_source
  reference: DOI:10.3390/biom13091294 https://pmc-oa-opendata.s3.amazonaws.com/PMC10526880.1/biomolecules-13-01294-s001.zip
  locator: Supplement, Table S2, p. 8. BY4741 rows for Tpi1pr-DhPMP47, Tpi1pr-DhPMP47-GFP
    and CTA1pr-DhPMP47. Compare Figure 5B.
  summary: The TPI1 strain labeled as the double mutant lists only the gpd1 disruption
    and omits GFP from the carrier name. A separate GFP-tagged strain has a red Pex11
    reporter. The growth panel names the carrier without identifying the plasmid or
    resolving the genotype.
  accessed_at: '2026-12-31T07:55:41.873076Z'
  snapshot_sha256: a88510e33c228e42e43c9bbf13c53c9439226438b4b0bdac4e0323a89b73f377
  support: supports
- evidence_id: gpd-control-panel
  kind: primary_source
  reference: PMID:26276932 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/7312/4646183/3b0d40c40d87/zbc0441527500002.jpg
  locator: Effelsberg et al., Figure 2A and B. Compare each single deletion with wild
    type in the same medium. The digest covers the figure image.
  summary: Without Pex21, Gpd1-GFP became diffuse while DsRed-SKL retained puncta.
    Fox3 still appeared in peroxisomal fractions in each single deletion. Relative
    to matched wild type, the Gpd1 bars for the PEX18 deletion are about 70–90% and
    those for the PEX21 deletion are below 5% by visual estimate.
  accessed_at: '2026-12-31T07:55:41.873076Z'
  snapshot_sha256: 5e17fb199577b8a3a530f0c811bc56466a68a7f8533f6997e2e70923c5806abe
  support: supports
- evidence_id: gpd-control-thesis
  kind: primary_source
  reference: Selva Turkolmez (2022), Characterization of the fatty acid beta-oxidation
    system in Debaryomyces hansenii. https://etheses.whiterose.ac.uk/id/eprint/32028/
  locator: Thesis, Figure 3.8 on p. 59 and discussion on p. 83 (PDF pages 70 and 94).
    The digest identifies dated reading notes.
  summary: DhGpd1-GFP rescued growth without lysine in the double deletion, while
    DhGpd2-GFP failed. The thesis distinguishes a TPI1-driven Pmp47 fusion from an
    untagged construct under an oleate-inducible promoter. It reports that the carrier
    could not be tested for lysine rescue in that study. It predates the published
    growth panel.
  accessed_at: '2026-12-31T07:55:41.873076Z'
  snapshot_sha256: 56ff2c72c304114a427884d2042fa1ddca32732f3c1f0f74fed864da18fcf829
  support: context_only
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The record contains 89 participants, 25 reactions, 339 pathway edges including
    80 predictions, 212 references and 20 mappings. The detailed Aro8 mechanism retains
    11 edges and 52 evidence entries.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  evidence_ids:
  - native
  - lysine-fractions-aro8-recovery
  - lysine-fractions-bna3-recovery
  - lysine-fractions-design
  - lysine-fractions-release
  - lysine-fractions-bna3-matrix
  - lysine-fractions-integration
  - lysine-fractions-lys9-recovery
  - lysine-fractions-lys2-recovery
  - lysine-fractions-lys1-caution
  - lysine-fractions-lys1-recovery
  - lysine-fractions-aco1-matrix
  - lysine-fractions-aco2-matrix
  - lysine-fractions-lys4-matrix
  - lysine-fractions-classes
  - lysine-fractions-lys12-conflict
  - lysine-fractions-class-rule
  - lysine-fractions-lys12-membership
  - lysine-fractions-odc1-membrane
  - lysine-fractions-separation
  - lysine-fractions-odc1-consensus
  - lysine-fractions-core-selection
  - lysine-fractions-odc1-recovery
  - lysine-fractions-odc2-membrane
  - lysine-fractions-odc2-consensus
  - lysine-fractions-odc2-recovery
  - lysine-fractions-lys1-label
  - lysine-fractions-markers
  - lysine-fractions-lys20-recovery
  - lysine-fractions-lys20-ims
  - lysine-fractions-lys21-recovery
  - lysine-fractions-mdh3-recovery
  - lysine-fractions-mdh3-label
  - lysine-fractions-mdh3-matrix
  - lysine-fractions-contamination
  - lysine-fractions-mdh3-depletion
  - lysine-fractions-gpd1-recovery
  - lysine-fractions-gpd1-label
  - lysine-fractions-aco1-identity
  - lysine-fractions-aco1-recovery
  - lysine-fractions-aco1-consensus
  - lysine-fractions-aco2-identity
  - lysine-fractions-aco2-recovery
  - lysine-fractions-aco2-consensus
  - lysine-fractions-lys4-identity
  - lysine-fractions-lys4-recovery
  - lysine-fractions-lys12-identity
  - lysine-fractions-lys12-recovery
  - lysine-fractions-lys12-consensus
  - lysine-fractions-bna3-identity
  - lysine-fractions-bna3-consensus
  - lysine-fractions-bna3-label
  - lysine-fractions-lys20-identity
  - lysine-fractions-lys20-label
  - lysine-fractions-lys21-identity
  - lysine-fractions-lys21-label
  - lysine-fractions-aro8-identity
  - lysine-fractions-aro8-label
  - lysine-fractions-lys2-identity
  - lysine-fractions-lys2-label
  - lysine-fractions-lys9-identity
  - lysine-fractions-lys9-label
  - lysine-fractions-yer152c-identity
  - lysine-fractions-yer152c-recovery
  - lysine-fractions-gpd1-identity
  - lysine-fractions-lys1-identity
  - lysine-fractions-pex7-identity
  - lysine-fractions-pex7-fractions
  - lysine-fractions-pex7-tag
  - lysine-fractions-pex7-recovery
  - lysine-fractions-pex7-location
  - lysine-fractions-raw-ratios
  - lysine-fractions-outer-fraction
  - lysine-fractions-reference-list
  - lysine-fractions-prediction
  - lysine-fractions-classifier-threshold
  - lysine-fractions-raw-maps
  - lysine-fractions-bait
  - lysine-fractions-pair-scores
  - lysine-fractions-cutoffs
  - lysine-fractions-validation
  - lysine-fractions-compartment-list
  - lysine-fractions-pex7-image
  - lysine-fractions-pex7-abstract
  - matrix-method
  - matrix-strain
  - matrix-lys12
  - matrix-replicates
  - matrix-ms
  - matrix-aco1
  - matrix-aco2
  - matrix-lys4
  - matrix-odc1
  - matrix-odc2
  - matrix-bna3
  - matrix-lys4mock
  - matrix-odc2mock
  - matrix-runs
  - matrix-peptides
  - matrix-lys1
  - matrix-synthases
  - matrix-synthase-search
  - matrix-redox
  - matrix-redox-search
  - matrix-methods-version
  - matrix-workbook-labels
  - matrix-search-version
  - matrix-search-intensities
  - lys1-shuttle-growth
  - lys1-shuttle-ratios
  - lys1-shuttle-rescue
  - lys1-shuttle-tag
  - lys1-shuttle-background
  - lys1-shuttle-homologs
  - lys1-shuttle-genotypes
  - lys1-shuttle-carrier
  - lys1-shuttle-ambiguity
  - lys1-shuttle-direction
  - lys1-shuttle-whole-cell
  - lys1-shuttle-signal-control
  - lys1-shuttle-cleavage
  - lys1-shuttle-diagram
  - lys1-shuttle-design
  - lys1-shuttle-panel
  - lys1-shuttle-panel-substrates
  - lys-rhea-12441
  - saccharopine-xu
  - lys-redox-strains
  - lys-redox-ratio
  - odc-reconstitution
  - yhm2-citrate
  - lys14-lys14gene
  - lys14-lys14protein
  - lys14-lys1gene
  - lys14-lys1protein
  - lys14-lys9gene
  - lys14-lys9protein
  - lys14-lys2gene
  - lys14-lys2protein
  - lys14-lys4gene
  - lys14-lys4protein
  - lys14-lys20gene
  - lys14-lys20protein
  - lys14-lys21gene
  - lys14-lys21protein
  - lys14-lys12gene
  - lys14-lys12protein
  - lys14-pex12gene
  - lys14-pex12protein
  - lys14-segregation
  - lys14-rescue
  - lys14-northern
  - lys14-pool
  - lys14-contrast
  - lys14-general
  - lys14-hybrid
  - lys14-nuclear
  - lys14-signal
  - lys14-lys9sites
  - lys14-pbb53
  - lys14-lys1site
  - lys14-gst
  - lys14-gel
  - lys14-lys2motif
  - lys14-lysfbr20
  - lys14-lysfbr21
  - lys14-inference
  - lys14-peroxmodel
  - lys14-peroxgrowth
  - lys14-pex3paper
  - lys14-pex3data
  - lys14-pex3targets
  - lys14-reporters
  - lys14-uaslys20
  - lys14-uaslys21
  - lys14-uaslys2
  - lys14-uaslys4
  - lys14-pexseries
  - lys14-pexlys9
  - lys14-pexlys20
  - lys14-pexlys4
  - lys14-pexlys1
  - lys14-pexlys12
  - lys14-time-basis
  - lys14-strain
  - lys14-series
  - lys14-other-locus
  - lys14-recessive
  - lys14-joint-supplement
  - lys14-by4741
  - lys14-lys21-threshold
  - lys14-w303
  - lys-carbon-glucose
  - lys-carbon-carbon
  - lys-carbon-location
  - lys-carbon-acetate
  - lys-carbon-proxy
  - lys-carbon-map
  - lys-carbon-loss
  - lys-carbon-lysine
  - lys-carbon-fit
  - lys-carbon-fixed
  - lys-carbon-split
  - lys-carbon-LYS20
  - lys-carbon-LYS21
  - lys-carbon-fluxes
  - lys-carbon-figure
  - lys-carbon-matching
  - lys-mdh2-identity
  - lys-mdh2-enzyme
  - lys-mdh2-early
  - lys-mdh2-skl
  - lys-mdh2-peptide
  - lys-mdh2-tagshift
  - lys-mdh2-epitope
  - lys-mdh2-gradient
  - lys-mdh2-light
  - lys-mdh2-dual
  - lys-mdh2-protection
  - lys-mdh2-screen
  - lys-mdh2-pellet
  - lys-mdh2-screen-tag
  - lys-mdh2-induction
  - lys-mdh2-switch
  - lys-mdh2-pair
  - lys-mdh2-site
  - lys-mdh2-variant
  - lys-mdh2-variant-id
  - lys-mdh2-orientation
  - lys-mdh2-direction
  - lys-mdh2-link
  - lys-mdh2-chem
  - lys-mdh2-dense
  - lys-mdh2-ab-deletion
  - lys-mdh2-ab-gfp
  - lys-mdh2-backgrounds
  - lys-mdh2-plasmids
  - lys-mdh2-reciprocal
  - lys-mdh2-schematic
  - lys-mdh2-sequence
  - lys-mdh2-contacts
  - lys-mdh2-glucose
  - lys14-response-design
  - lys14-response-driver
  - lys14-response-deletion
  - lys14-response-background
  - lys14-response-hcs
  - lys14-response-pools
  - lys14-response-lys9
  - lys14-response-lys1
  - lys14-response-lys2
  - lys14-response-homocitrate
  - lys14-response-transport
  - lys14-response-supply
  - lys14-response-supply-pools
  - lys14-response-lys1-induction
  - lys14-response-lys1-loss
  - lys14-response-lys9-induction
  - lys14-response-lys9-loss
  - lys14-response-lys2-induction
  - lys14-response-lys4-induction
  - lys14-response-lys4-loss
  - lys14-response-lys12-induction
  - lys14-response-lys12-loss
  - lys14-response-lys20-induction
  - lys14-response-lys20-loss
  - lys14-response-lys21-induction
  - lys14-response-lys21-loss
  - lys14-check-genotype
  - lys14-check-design
  - lys14-check-platform
  - lys14-check-zero
  - lys14-check-five
  - lys14-check-ten
  - lys14-check-fifteen
  - lys14-check-twenty
  - lys14-check-thirty
  - lys14-check-late
  - lys14-check-knockout
  - lys14-check-del-platform
  - lys14-check-del-a
  - lys14-check-del-b
  - lys14-check-medium
  - lys14-check-lys2-genotype
  - lys14-check-ctp1
  - lys4-iron-IBA57
  - lys4-iron-ISA1
  - lys4-iron-ISA2
  - lys4-iron-lys
  - lys4-iron-aco
  - lys4-iron-rescue
  - lys4-iron-myc
  - lys4-iron-protect
  - lys4-iron-depletion
  - lys4-iron-aco55
  - lys4-iron-epr
  - lys4-iron-pellet
  - lys4-iron-lysHA
  - lys4-iron-lys55
  - lys4-iron-noContact
  - lys4-iron-activity
  - lys4-iron-growth
  - lys4-iron-isa1lys
  - lys4-iron-isa2lys
  - lys4-iron-isa1aco
  - lys4-iron-isa2aco
  - lys4-iron-correction
  - lys4-iron-ctl1
  - lys4-iron-ctl2
  - lys4-iron-matrix
  - lys4-iron-matrix-fraction
  - lys4-iron-oxidation
  - lys4-iron-contrast
  - lys4-iron-replaced
  - lysine-malate-model
  - lysine-malate-condition
  - lysine-malate-redox
  - lysine-malate-15589
  - lysine-malate-57540
  - lysine-malate-16452
  - lysine-malate-57945
  - lysine-malate-15378
  - lysine-malate-enzyme
  - lysine-malate-activity
  - lysine-malate-pool
  - lysine-malate-channels
  - lysine-malate-isoform
  - lysine-malate-degrade
  - lysine-malate-phosphorylation
  - lysine-malate-kinetics
  - lysine-malate-proline
  - lysine-malate-tag
  - lysine-malate-chase
  - lysine-malate-report
  - lysine-malate-recount
  - lysine-malate-compare
  - lysine-malate-other
  - lysine-malate-limits
  - lysine-malate-steady
  - lysine-malate-inputs
  - lysine-malate-ratios
  - lysine-malate-plot
  - lysine-malate-initial
  - lysine-malate-method
  - gkat-mitochondria
  - gkat-peaks
  - gkat-interpretation
  - gkat-method
  - gkat-donor
  - gkat-separation
  - gkat-reverse
  - gkat-acceptor
  - gkat-glutamate
  - gkat-product
  - gkat-comparison
  - gkat-kinetics
  - gkat-identity
  - gkat-growth
  - gkat-proposal
  - gkat-coelution
  - gkat-units
  - lys-matrix-alpha
  - lys-matrix-mating
  - lys-matrix-gfp
  - lys-matrix-diploid
  - lys-matrix-score
  - lys-matrix-sensitivity
  - lys-matrix-preimport
  - lys-matrix-deletion
  - lys-matrix-nuclear
  - lys-matrix-positions
  - lys-matrix-LYS12-blue
  - lys-matrix-LYS21-blue
  - lys-matrix-LYS20-blue
  - lys-matrix-ARO8-blue
  - lys-matrix-ACO2-blue
  - lys-matrix-ACO1-blue
  - lys-matrix-LYS9-blue
  - lys-matrix-BNA3-blue
  - lys-matrix-LYS12-score
  - lys-matrix-ACO2-score
  - lys-matrix-ACO1-score
  - lys-matrix-ODC1-score
  - lys-matrix-BNA3-score
  - lys-matrix-IBA57-score
  - lys-matrix-ISA1-score
  - lys-matrix-ISA2-score
  - lys-matrix-retest
  - lys-matrix-separation
  - lys-matrix-GPD1-blue
  - lys-matrix-MDH3-score
  - lys-matrix-counts
  - lys-matrix-blank
  - lys-matrix-alias
  - lys-matrix-subset
  - lys-matrix-overlap
  - lys-shuttle-identity11
  - lys-shuttle-identity25
  - lys-shuttle-membrane
  - lys-shuttle-spots
  - lys-shuttle-fraction
  - lys-shuttle-gradient
  - lys-shuttle-pore
  - lys-shuttle-radius
  - lys-shuttle-malate
  - lys-shuttle-oxaloacetate
  - lys-shuttle-diagram
  - lys-shuttle-isozyme
  - lys-shuttle-indirect
  - lys-shuttle-background
  - lys-shuttle-residual
  - lys-shuttle-bypass
  - lys-shuttle-reporter
  - lys-shuttle-contrast
  - gpdcycle-id
  - gpdcycle-caution
  - gpdcycle-clone
  - gpdcycle-annot
  - gpdcycle-comp
  - gpdcycle-profile
  - gpdcycle-purify
  - gpdcycle-rate
  - gpdcycle-coenzyme
  - gpdcycle-dosage
  - gpdcycle-antibody
  - gpdcycle-kinetics
  - gpdcycle-extract
  - gpdcycle-rescue
  - gpdcycle-preseq
  - gpdcycle-cyto
  - gpdcycle-membrane
  - gpdcycle-apex
  - gpdcycle-signal
  - gpdcycle-split
  - gpdcycle-equation
  - gpdcycle-pair
  - gpdcycle-57597
  - gpdcycle-57540
  - gpdcycle-57642
  - gpdcycle-57945
  - gpdcycle-15378
  - gpdcycle-gterm
  - gpdcycle-dterm
  - gpdcycle-perox
  - gpdcycle-oxid
  - gpdcycle-exit
  - gpdcycle-entry
  - gpdcycle-index
  - gpdcycle-table
  - gpdcycle-blot
  - gpdcycle-citation
  - gpdcycle-acetoin
  - gpdcycle-ratios
  - lys-yhm2-protein
  - lys-yhm2-term
  - lys-yhm2-inner
  - lys-yhm2-fraction
  - lys-yhm2-tag
  - lys-yhm2-panel
  - lys-yhm2-efflux
  - lys-yhm2-uni
  - lys-yhm2-kin
  - lys-yhm2-extract
  - lys-yhm2-pools
  - lys-yhm2-shuttle
  - lys-yhm2-genetics
  - lys-yhm2-export
  - lys-yhm2-rna
  - lys-yhm2-alternative
  - lys-yhm2-figure2
  - lys-yhm2-pool3
  - lys-yhm2-pool9
  - lys-yhm2-figure12
  - lys-yhm2-osmo7
  - lys-yhm2-osmo8
  - lys-yhm2-carbon
  - lys-yhm2-exchange
  - lys-yhm2-gdh
  - lys-aro8-form
  - lys-aro8-first
  - lys-aro8-last
  - lys-aro8-sum
  - lys-aro8-plp
  - lys-aro8-donors
  - lys-aro8-geometry
  - lys-aro8-state
  - lys-aro8-buffer
  - lys-aro8-donor
  - lys-aro8-spectrum
  - lys-aro8-dist
  - lys-aro8-anchor
  - lys-aro8-tag
  - lys-aro8-tracer
  - lys-aro8-tetrad
  - lys-aro8-reverse
  - lys-aro8-plane
  - lys-sym1-lys
  - lys-sym1-growth
  - lys-sym1-control
  - lys-sym1-aaa
  - lys-sym1-intermediates
  - lys-sym1-sac
  - lys-sym1-method-link
  - lys-sym1-method-mixture
  - lys-sym1-method-supernatant
  - lys1-fusion-model
  - lys1-fusion-localization
  - lys1-fusion-rescue
  - lys1-fusion-background
  - lys1-fusion-integration
  - lys1-fusion-cen
  - lys1-fusion-constructs
  - lys1-fusion-strains
  - lys1-fusion-stability
  - lys1-fusion-prose
  - lys1-fusion-key
  - lys1-fusion-sequence
  - lys-apex-matrix
  - lys-apex-filter
  - lys-apex-missed
  - lys-apex-chrom
  - lys-apex-nuc
  - lys-apex-series
  - lys-apex-synth
  - lys-apex-aco
  - lys-apex-lys12
  - lys-apex-lys4
  - lys-apex-aro8
  - lys-apex-lys9
  - lys-apex-pair
  - lys-apex-lys1
  - lys-apex-denominators
  - lys-apex-gal11
  - lys-apex-controls
  - lys-apex-lys1-lys2
  - lys-citrate-protein
  - lys-citrate-blot
  - lys-citrate-tracer
  - lys-citrate-competition
  - lys-citrate-rates
  - lys-citrate-sucrose
  - lys-citrate-second
  - lys-citrate-background
  - lys-citrate-yph
  - lys-citrate-plate
  - lys-citrate-w303
  - lys-citrate-strains
  - lys-citrate-rescue
  - lys-citrate-identity
  - lys-citrate-minimal
  - lys-citrate-complete
  - lys-citrate-complement
  - lys-citrate-dissertation
  - lys-citrate-by4742
  - lys-storage-yid
  - lys-storage-vid
  - lys-storage-membrane
  - lys-storage-transport
  - lys-storage-import
  - lys-storage-export
  - lys-storage-strain
  - lys-storage-pool
  - lys-storage-fraction
  - lys-storage-label
  - lys-storage-acid
  - lys-storage-vtag
  - lys-storage-rescue
  - lys-storage-ytag
  - lys-storage-rna
  - lys-storage-stock
  - lys-storage-growth
  - lys-storage-switch
  - lys-storage-proxy
  - lys-storage-data
  - lys-storage-model
  - lys-storage-reverse
  - lys-storage-fig1
  - lys-storage-fig2
  - lys-storage-fig3
  - lys-storage-fig4
  - lys-storage-fig5
  - lys-storage-fig6
  - lys-storage-fig7
  - lys-storage-figs3
  - lys-storage-figs5
  - lys-storage-figs7
  - lys-storage-strains
  - lys-homocitrate-cleavage
  - lys-homocitrate-product
  - lys-homocitrate-inhibition
  - lys-homocitrate-metal
  - lys-homocitrate-isotope
  - lys-homocitrate-hydrolysis
  - lys-homocitrate-binding
  - lys-homocitrate-culture
  - lys-homocitrate-channels
  - lys-homocitrate-parents
  - lys-homocitrate-pools
  - lys-homocitrate-nucleus
  - lys-homocitrate-balance
  - lys-homocitrate-exchange
  - lys-homocitrate-mito
  - lys-homocitrate-dehydration
  - lys-homocitrate-hydration
  - lys-homocitrate-oxidation
  - lys-homocitrate-carrier
  - lys-homocitrate-catalog
  - lys-homocitrate-m1
  - lys-homocitrate-attribution
  - lys-homocitrate-version
  - lysine-nmr-nmr
  - lysine-nmr-carbon
  - lysine-nmr-ambiguity
  - lysine-nmr-paired
  - lysine-nmr-boundary
  - lysine-nmr-exchange
  - lysine-nmr-ref
  - lysine-nmr-mut
  - lysine-nmr-map
  - lysine-nmr-high
  - lysine-nmr-leu
  - lysine-nmr-fusion
  - lysine-nmr-image
  - lysine-nmr-bound
  - lysine-nmr-rounding
  - lysine-nmr-notation
  - lysine-nmr-inhibition
  - lysine-nmr-controls
  - lys1-dinucleotide-oxidant
  - lys1-dinucleotide-reduced
  - lys1-dinucleotide-locus
  - lys1-dinucleotide-amine
  - lys1-dinucleotide-water
  - lys1-dinucleotide-isotopes
  - lys1-dinucleotide-construct
  - lys1-dinucleotide-rate
  - lys1-dinucleotide-nadh
  - lys1-dinucleotide-lys
  - lys1-dinucleotide-kg
  - lys1-dinucleotide-57951
  - lys1-dinucleotide-58349
  - lys1-dinucleotide-15377
  - lys1-dinucleotide-32551
  - lys1-dinucleotide-16810
  - lys1-dinucleotide-57783
  - lys1-dinucleotide-15378
  - lys1-dinucleotide-old
  - lys1-dinucleotide-specificity
  - lys1-dinucleotide-comparison
  - gpd-control-coid
  - gpd-control-kid
  - gpd-control-sites
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The PEX21 deletion shifted Gpd1 toward soluble fractions even though other
    peroxisomal markers remained. The S24A/S27A reporter retained weak puncta. In
    the enzyme assay, Ypk1 lowered the activity of wild-type Gpd1, while S24A alone
    prevented inhibition. The assays tested different protein variants and different
    outcomes.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  evidence_ids:
  - native
  - lysine-fractions-aro8-recovery
  - lysine-fractions-bna3-recovery
  - lysine-fractions-design
  - lysine-fractions-release
  - lysine-fractions-bna3-matrix
  - lysine-fractions-integration
  - lysine-fractions-lys9-recovery
  - lysine-fractions-lys2-recovery
  - lysine-fractions-lys1-caution
  - lysine-fractions-lys1-recovery
  - lysine-fractions-aco1-matrix
  - lysine-fractions-aco2-matrix
  - lysine-fractions-lys4-matrix
  - lysine-fractions-classes
  - lysine-fractions-lys12-conflict
  - lysine-fractions-class-rule
  - lysine-fractions-lys12-membership
  - lysine-fractions-odc1-membrane
  - lysine-fractions-separation
  - lysine-fractions-odc1-consensus
  - lysine-fractions-core-selection
  - lysine-fractions-odc1-recovery
  - lysine-fractions-odc2-membrane
  - lysine-fractions-odc2-consensus
  - lysine-fractions-odc2-recovery
  - lysine-fractions-lys1-label
  - lysine-fractions-markers
  - lysine-fractions-lys20-recovery
  - lysine-fractions-lys20-ims
  - lysine-fractions-lys21-recovery
  - lysine-fractions-mdh3-recovery
  - lysine-fractions-mdh3-label
  - lysine-fractions-mdh3-matrix
  - lysine-fractions-contamination
  - lysine-fractions-mdh3-depletion
  - lysine-fractions-gpd1-recovery
  - lysine-fractions-gpd1-label
  - lysine-fractions-aco1-identity
  - lysine-fractions-aco1-recovery
  - lysine-fractions-aco1-consensus
  - lysine-fractions-aco2-identity
  - lysine-fractions-aco2-recovery
  - lysine-fractions-aco2-consensus
  - lysine-fractions-lys4-identity
  - lysine-fractions-lys4-recovery
  - lysine-fractions-lys12-identity
  - lysine-fractions-lys12-recovery
  - lysine-fractions-lys12-consensus
  - lysine-fractions-bna3-identity
  - lysine-fractions-bna3-consensus
  - lysine-fractions-bna3-label
  - lysine-fractions-lys20-identity
  - lysine-fractions-lys20-label
  - lysine-fractions-lys21-identity
  - lysine-fractions-lys21-label
  - lysine-fractions-aro8-identity
  - lysine-fractions-aro8-label
  - lysine-fractions-lys2-identity
  - lysine-fractions-lys2-label
  - lysine-fractions-lys9-identity
  - lysine-fractions-lys9-label
  - lysine-fractions-yer152c-identity
  - lysine-fractions-yer152c-recovery
  - lysine-fractions-gpd1-identity
  - lysine-fractions-lys1-identity
  - lysine-fractions-pex7-identity
  - lysine-fractions-pex7-fractions
  - lysine-fractions-pex7-tag
  - lysine-fractions-pex7-recovery
  - lysine-fractions-pex7-location
  - lysine-fractions-raw-ratios
  - lysine-fractions-outer-fraction
  - lysine-fractions-reference-list
  - lysine-fractions-prediction
  - lysine-fractions-classifier-threshold
  - lysine-fractions-raw-maps
  - lysine-fractions-bait
  - lysine-fractions-pair-scores
  - lysine-fractions-cutoffs
  - lysine-fractions-validation
  - lysine-fractions-compartment-list
  - lysine-fractions-pex7-image
  - lysine-fractions-pex7-abstract
  - matrix-method
  - matrix-strain
  - matrix-lys12
  - matrix-replicates
  - matrix-ms
  - matrix-aco1
  - matrix-aco2
  - matrix-lys4
  - matrix-odc1
  - matrix-odc2
  - matrix-bna3
  - matrix-lys4mock
  - matrix-odc2mock
  - matrix-runs
  - matrix-peptides
  - matrix-lys1
  - matrix-synthases
  - matrix-synthase-search
  - matrix-redox
  - matrix-redox-search
  - matrix-methods-version
  - matrix-workbook-labels
  - matrix-search-version
  - matrix-search-intensities
  - lys1-shuttle-growth
  - lys1-shuttle-ratios
  - lys1-shuttle-rescue
  - lys1-shuttle-tag
  - lys1-shuttle-background
  - lys1-shuttle-homologs
  - lys1-shuttle-genotypes
  - lys1-shuttle-carrier
  - lys1-shuttle-ambiguity
  - lys1-shuttle-direction
  - lys1-shuttle-whole-cell
  - lys1-shuttle-signal-control
  - lys1-shuttle-cleavage
  - lys1-shuttle-diagram
  - lys1-shuttle-design
  - lys1-shuttle-panel
  - lys1-shuttle-panel-substrates
  - lys-rhea-12441
  - saccharopine-xu
  - lys-redox-strains
  - lys-redox-ratio
  - odc-reconstitution
  - yhm2-citrate
  - lys14-lys14gene
  - lys14-lys14protein
  - lys14-lys1gene
  - lys14-lys1protein
  - lys14-lys9gene
  - lys14-lys9protein
  - lys14-lys2gene
  - lys14-lys2protein
  - lys14-lys4gene
  - lys14-lys4protein
  - lys14-lys20gene
  - lys14-lys20protein
  - lys14-lys21gene
  - lys14-lys21protein
  - lys14-lys12gene
  - lys14-lys12protein
  - lys14-pex12gene
  - lys14-pex12protein
  - lys14-segregation
  - lys14-rescue
  - lys14-northern
  - lys14-pool
  - lys14-contrast
  - lys14-general
  - lys14-hybrid
  - lys14-nuclear
  - lys14-signal
  - lys14-lys9sites
  - lys14-pbb53
  - lys14-lys1site
  - lys14-gst
  - lys14-gel
  - lys14-lys2motif
  - lys14-lysfbr20
  - lys14-lysfbr21
  - lys14-inference
  - lys14-peroxmodel
  - lys14-peroxgrowth
  - lys14-pex3paper
  - lys14-pex3data
  - lys14-pex3targets
  - lys14-reporters
  - lys14-uaslys20
  - lys14-uaslys21
  - lys14-uaslys2
  - lys14-uaslys4
  - lys14-pexseries
  - lys14-pexlys9
  - lys14-pexlys20
  - lys14-pexlys4
  - lys14-pexlys1
  - lys14-pexlys12
  - lys14-time-basis
  - lys14-strain
  - lys14-series
  - lys14-other-locus
  - lys14-recessive
  - lys14-joint-supplement
  - lys14-by4741
  - lys14-lys21-threshold
  - lys14-w303
  - lys-carbon-glucose
  - lys-carbon-carbon
  - lys-carbon-location
  - lys-carbon-acetate
  - lys-carbon-proxy
  - lys-carbon-map
  - lys-carbon-loss
  - lys-carbon-lysine
  - lys-carbon-fit
  - lys-carbon-fixed
  - lys-carbon-split
  - lys-carbon-LYS20
  - lys-carbon-LYS21
  - lys-carbon-fluxes
  - lys-carbon-figure
  - lys-carbon-matching
  - lys-mdh2-identity
  - lys-mdh2-enzyme
  - lys-mdh2-early
  - lys-mdh2-skl
  - lys-mdh2-peptide
  - lys-mdh2-tagshift
  - lys-mdh2-epitope
  - lys-mdh2-gradient
  - lys-mdh2-light
  - lys-mdh2-dual
  - lys-mdh2-protection
  - lys-mdh2-screen
  - lys-mdh2-pellet
  - lys-mdh2-screen-tag
  - lys-mdh2-induction
  - lys-mdh2-switch
  - lys-mdh2-pair
  - lys-mdh2-site
  - lys-mdh2-variant
  - lys-mdh2-variant-id
  - lys-mdh2-orientation
  - lys-mdh2-direction
  - lys-mdh2-link
  - lys-mdh2-chem
  - lys-mdh2-dense
  - lys-mdh2-ab-deletion
  - lys-mdh2-ab-gfp
  - lys-mdh2-backgrounds
  - lys-mdh2-plasmids
  - lys-mdh2-reciprocal
  - lys-mdh2-schematic
  - lys-mdh2-sequence
  - lys-mdh2-contacts
  - lys-mdh2-glucose
  - lys14-response-design
  - lys14-response-driver
  - lys14-response-deletion
  - lys14-response-background
  - lys14-response-hcs
  - lys14-response-pools
  - lys14-response-lys9
  - lys14-response-lys1
  - lys14-response-lys2
  - lys14-response-homocitrate
  - lys14-response-transport
  - lys14-response-supply
  - lys14-response-supply-pools
  - lys14-response-lys1-induction
  - lys14-response-lys1-loss
  - lys14-response-lys9-induction
  - lys14-response-lys9-loss
  - lys14-response-lys2-induction
  - lys14-response-lys4-induction
  - lys14-response-lys4-loss
  - lys14-response-lys12-induction
  - lys14-response-lys12-loss
  - lys14-response-lys20-induction
  - lys14-response-lys20-loss
  - lys14-response-lys21-induction
  - lys14-response-lys21-loss
  - lys14-check-genotype
  - lys14-check-design
  - lys14-check-platform
  - lys14-check-zero
  - lys14-check-five
  - lys14-check-ten
  - lys14-check-fifteen
  - lys14-check-twenty
  - lys14-check-thirty
  - lys14-check-late
  - lys14-check-knockout
  - lys14-check-del-platform
  - lys14-check-del-a
  - lys14-check-del-b
  - lys14-check-medium
  - lys14-check-lys2-genotype
  - lys14-check-ctp1
  - lys4-iron-IBA57
  - lys4-iron-ISA1
  - lys4-iron-ISA2
  - lys4-iron-lys
  - lys4-iron-aco
  - lys4-iron-rescue
  - lys4-iron-myc
  - lys4-iron-protect
  - lys4-iron-depletion
  - lys4-iron-aco55
  - lys4-iron-epr
  - lys4-iron-pellet
  - lys4-iron-lysHA
  - lys4-iron-lys55
  - lys4-iron-noContact
  - lys4-iron-activity
  - lys4-iron-growth
  - lys4-iron-isa1lys
  - lys4-iron-isa2lys
  - lys4-iron-isa1aco
  - lys4-iron-isa2aco
  - lys4-iron-correction
  - lys4-iron-ctl1
  - lys4-iron-ctl2
  - lys4-iron-matrix
  - lys4-iron-matrix-fraction
  - lys4-iron-oxidation
  - lys4-iron-contrast
  - lys4-iron-replaced
  - lysine-malate-model
  - lysine-malate-condition
  - lysine-malate-redox
  - lysine-malate-15589
  - lysine-malate-57540
  - lysine-malate-16452
  - lysine-malate-57945
  - lysine-malate-15378
  - lysine-malate-enzyme
  - lysine-malate-activity
  - lysine-malate-pool
  - lysine-malate-channels
  - lysine-malate-isoform
  - lysine-malate-degrade
  - lysine-malate-phosphorylation
  - lysine-malate-kinetics
  - lysine-malate-proline
  - lysine-malate-tag
  - lysine-malate-chase
  - lysine-malate-report
  - lysine-malate-recount
  - lysine-malate-compare
  - lysine-malate-other
  - lysine-malate-limits
  - lysine-malate-steady
  - lysine-malate-inputs
  - lysine-malate-ratios
  - lysine-malate-plot
  - lysine-malate-initial
  - lysine-malate-method
  - gkat-mitochondria
  - gkat-peaks
  - gkat-interpretation
  - gkat-method
  - gkat-donor
  - gkat-separation
  - gkat-reverse
  - gkat-acceptor
  - gkat-glutamate
  - gkat-product
  - gkat-comparison
  - gkat-kinetics
  - gkat-identity
  - gkat-growth
  - gkat-proposal
  - gkat-coelution
  - gkat-units
  - lys-matrix-alpha
  - lys-matrix-mating
  - lys-matrix-gfp
  - lys-matrix-diploid
  - lys-matrix-score
  - lys-matrix-sensitivity
  - lys-matrix-preimport
  - lys-matrix-deletion
  - lys-matrix-nuclear
  - lys-matrix-positions
  - lys-matrix-LYS12-blue
  - lys-matrix-LYS21-blue
  - lys-matrix-LYS20-blue
  - lys-matrix-ARO8-blue
  - lys-matrix-ACO2-blue
  - lys-matrix-ACO1-blue
  - lys-matrix-LYS9-blue
  - lys-matrix-BNA3-blue
  - lys-matrix-LYS12-score
  - lys-matrix-ACO2-score
  - lys-matrix-ACO1-score
  - lys-matrix-ODC1-score
  - lys-matrix-BNA3-score
  - lys-matrix-IBA57-score
  - lys-matrix-ISA1-score
  - lys-matrix-ISA2-score
  - lys-matrix-retest
  - lys-matrix-separation
  - lys-matrix-GPD1-blue
  - lys-matrix-MDH3-score
  - lys-matrix-counts
  - lys-matrix-blank
  - lys-matrix-alias
  - lys-matrix-subset
  - lys-matrix-overlap
  - lys-shuttle-identity11
  - lys-shuttle-identity25
  - lys-shuttle-membrane
  - lys-shuttle-spots
  - lys-shuttle-fraction
  - lys-shuttle-gradient
  - lys-shuttle-pore
  - lys-shuttle-radius
  - lys-shuttle-malate
  - lys-shuttle-oxaloacetate
  - lys-shuttle-diagram
  - lys-shuttle-isozyme
  - lys-shuttle-indirect
  - lys-shuttle-background
  - lys-shuttle-residual
  - lys-shuttle-bypass
  - lys-shuttle-reporter
  - lys-shuttle-contrast
  - gpdcycle-id
  - gpdcycle-caution
  - gpdcycle-clone
  - gpdcycle-annot
  - gpdcycle-comp
  - gpdcycle-profile
  - gpdcycle-purify
  - gpdcycle-rate
  - gpdcycle-coenzyme
  - gpdcycle-dosage
  - gpdcycle-antibody
  - gpdcycle-kinetics
  - gpdcycle-extract
  - gpdcycle-rescue
  - gpdcycle-preseq
  - gpdcycle-cyto
  - gpdcycle-membrane
  - gpdcycle-apex
  - gpdcycle-signal
  - gpdcycle-split
  - gpdcycle-equation
  - gpdcycle-pair
  - gpdcycle-57597
  - gpdcycle-57540
  - gpdcycle-57642
  - gpdcycle-57945
  - gpdcycle-15378
  - gpdcycle-gterm
  - gpdcycle-dterm
  - gpdcycle-perox
  - gpdcycle-oxid
  - gpdcycle-exit
  - gpdcycle-entry
  - gpdcycle-index
  - gpdcycle-table
  - gpdcycle-blot
  - gpdcycle-citation
  - gpdcycle-acetoin
  - gpdcycle-ratios
  - lys-yhm2-protein
  - lys-yhm2-term
  - lys-yhm2-inner
  - lys-yhm2-fraction
  - lys-yhm2-tag
  - lys-yhm2-panel
  - lys-yhm2-efflux
  - lys-yhm2-uni
  - lys-yhm2-kin
  - lys-yhm2-extract
  - lys-yhm2-pools
  - lys-yhm2-shuttle
  - lys-yhm2-genetics
  - lys-yhm2-export
  - lys-yhm2-rna
  - lys-yhm2-alternative
  - lys-yhm2-figure2
  - lys-yhm2-pool3
  - lys-yhm2-pool9
  - lys-yhm2-figure12
  - lys-yhm2-osmo7
  - lys-yhm2-osmo8
  - lys-yhm2-carbon
  - lys-yhm2-exchange
  - lys-yhm2-gdh
  - lys-aro8-form
  - lys-aro8-first
  - lys-aro8-last
  - lys-aro8-sum
  - lys-aro8-plp
  - lys-aro8-donors
  - lys-aro8-geometry
  - lys-aro8-state
  - lys-aro8-buffer
  - lys-aro8-donor
  - lys-aro8-spectrum
  - lys-aro8-dist
  - lys-aro8-anchor
  - lys-aro8-tag
  - lys-aro8-tracer
  - lys-aro8-tetrad
  - lys-aro8-reverse
  - lys-aro8-plane
  - lys-sym1-lys
  - lys-sym1-growth
  - lys-sym1-control
  - lys-sym1-aaa
  - lys-sym1-intermediates
  - lys-sym1-sac
  - lys-sym1-method-link
  - lys-sym1-method-mixture
  - lys-sym1-method-supernatant
  - lys1-fusion-model
  - lys1-fusion-localization
  - lys1-fusion-rescue
  - lys1-fusion-background
  - lys1-fusion-integration
  - lys1-fusion-cen
  - lys1-fusion-constructs
  - lys1-fusion-strains
  - lys1-fusion-stability
  - lys1-fusion-prose
  - lys1-fusion-key
  - lys1-fusion-sequence
  - lys-apex-matrix
  - lys-apex-filter
  - lys-apex-missed
  - lys-apex-chrom
  - lys-apex-nuc
  - lys-apex-series
  - lys-apex-synth
  - lys-apex-aco
  - lys-apex-lys12
  - lys-apex-lys4
  - lys-apex-aro8
  - lys-apex-lys9
  - lys-apex-pair
  - lys-apex-lys1
  - lys-apex-denominators
  - lys-apex-gal11
  - lys-apex-controls
  - lys-apex-lys1-lys2
  - lys-citrate-protein
  - lys-citrate-blot
  - lys-citrate-tracer
  - lys-citrate-competition
  - lys-citrate-rates
  - lys-citrate-sucrose
  - lys-citrate-second
  - lys-citrate-background
  - lys-citrate-yph
  - lys-citrate-plate
  - lys-citrate-w303
  - lys-citrate-strains
  - lys-citrate-rescue
  - lys-citrate-identity
  - lys-citrate-minimal
  - lys-citrate-complete
  - lys-citrate-complement
  - lys-citrate-dissertation
  - lys-citrate-by4742
  - lys-storage-yid
  - lys-storage-vid
  - lys-storage-membrane
  - lys-storage-transport
  - lys-storage-import
  - lys-storage-export
  - lys-storage-strain
  - lys-storage-pool
  - lys-storage-fraction
  - lys-storage-label
  - lys-storage-acid
  - lys-storage-vtag
  - lys-storage-rescue
  - lys-storage-ytag
  - lys-storage-rna
  - lys-storage-stock
  - lys-storage-growth
  - lys-storage-switch
  - lys-storage-proxy
  - lys-storage-data
  - lys-storage-model
  - lys-storage-reverse
  - lys-storage-fig1
  - lys-storage-fig2
  - lys-storage-fig3
  - lys-storage-fig4
  - lys-storage-fig5
  - lys-storage-fig6
  - lys-storage-fig7
  - lys-storage-figs3
  - lys-storage-figs5
  - lys-storage-figs7
  - lys-storage-strains
  - lys-homocitrate-cleavage
  - lys-homocitrate-product
  - lys-homocitrate-inhibition
  - lys-homocitrate-metal
  - lys-homocitrate-isotope
  - lys-homocitrate-hydrolysis
  - lys-homocitrate-binding
  - lys-homocitrate-culture
  - lys-homocitrate-channels
  - lys-homocitrate-parents
  - lys-homocitrate-pools
  - lys-homocitrate-nucleus
  - lys-homocitrate-balance
  - lys-homocitrate-exchange
  - lys-homocitrate-mito
  - lys-homocitrate-dehydration
  - lys-homocitrate-hydration
  - lys-homocitrate-oxidation
  - lys-homocitrate-carrier
  - lys-homocitrate-catalog
  - lys-homocitrate-m1
  - lys-homocitrate-attribution
  - lys-homocitrate-version
  - lysine-nmr-nmr
  - lysine-nmr-carbon
  - lysine-nmr-ambiguity
  - lysine-nmr-paired
  - lysine-nmr-boundary
  - lysine-nmr-exchange
  - lysine-nmr-ref
  - lysine-nmr-mut
  - lysine-nmr-map
  - lysine-nmr-high
  - lysine-nmr-leu
  - lysine-nmr-fusion
  - lysine-nmr-image
  - lysine-nmr-bound
  - lysine-nmr-rounding
  - lysine-nmr-notation
  - lysine-nmr-inhibition
  - lysine-nmr-controls
  - lys1-dinucleotide-oxidant
  - lys1-dinucleotide-reduced
  - lys1-dinucleotide-locus
  - lys1-dinucleotide-amine
  - lys1-dinucleotide-water
  - lys1-dinucleotide-isotopes
  - lys1-dinucleotide-construct
  - lys1-dinucleotide-rate
  - lys1-dinucleotide-nadh
  - lys1-dinucleotide-lys
  - lys1-dinucleotide-kg
  - lys1-dinucleotide-57951
  - lys1-dinucleotide-58349
  - lys1-dinucleotide-15377
  - lys1-dinucleotide-32551
  - lys1-dinucleotide-16810
  - lys1-dinucleotide-57783
  - lys1-dinucleotide-15378
  - lys1-dinucleotide-old
  - lys1-dinucleotide-specificity
  - lys1-dinucleotide-comparison
  - gpd-control-coid
  - gpd-control-kid
  - gpd-control-sites
  - gpd-control-series
  - gpd-control-fraction
  - gpd-control-puncta
  - gpd-control-relative
  - gpd-control-complex
  - gpd-control-hybrid
  - gpd-control-receptor
  - gpd-control-double
  - gpd-control-loading
  - gpd-control-salt
  - gpd-control-purify
  - gpd-control-phosphate
  - gpd-control-activity
  - gpd-control-cell
  - gpd-control-lys
  - gpd-control-plasmids
  - gpd-control-rows
  - gpd-control-panel
  - gpd-control-thesis
  - lys-redox-gpd-reaction
  - lys-redox-lys1-reaction
  dimensions:
  - name: evidence_tier
    value: Protein localization, phosphorylation and catalytic rate
    definition: Microscopy and fractionation support a role for Pex21 in targeting.
      Affinity purification and two-hybrid tests support association. The kinase assay
      measures inhibition through Ser24. It gives no location for inhibited Gpd1 in
      a cell.
    evidence_ids:
    - gpd-control-fraction
    - gpd-control-puncta
    - gpd-control-relative
    - gpd-control-complex
    - gpd-control-hybrid
    - gpd-control-phosphate
    - gpd-control-activity
    - gpd-control-cell
    - gpd-control-panel
  - name: taxon_condition
    value: Yeast strain backgrounds and growth conditions
    definition: The Pex21 study used UTL-7A derivatives. The targeting study used
      the BY4742 series. The kinase study purified proteins expressed in YSC3880.
      In the lysine study, the K245A imaging control used cells lacking Gpd1 and the
      growth test used cells lacking both Mdh3 and Gpd1.
    evidence_ids:
    - gpd-control-series
    - gpd-control-receptor
    - gpd-control-purify
    - gpd-control-salt
    - gpd-control-lys
    - lys1-shuttle-growth
    - lys1-shuttle-signal-control
    - lys1-shuttle-rescue
    - lys1-shuttle-ratios
    - lys1-shuttle-whole-cell
  - name: source_object
    value: Carrier plasmids and rescue strains
    definition: The thesis describes limits of earlier experiments. The published
      supplement lists both pSLV24 with GFP and pSLV39 without GFP under the TPI1
      promoter. The strain table omits the mdh3 disruption in one relevant genotype.
      Figure 5B leaves the plasmid unspecified, so the promoter cannot resolve the
      strain or tag.
    evidence_ids:
    - gpd-control-plasmids
    - gpd-control-rows
    - gpd-control-thesis
    - lys1-shuttle-ambiguity
    - lys1-shuttle-carrier
    - lys1-shuttle-design
  - name: component_role
    value: Gpd1 activity and possible regeneration of NAD for Lys1
    definition: The localization series compared double alanine and double aspartate
      substitutions. The activity series used S24A and a double glutamate substitution.
      Loss of puncta, kinase sensitivity and rescue of lysine synthesis are distinct
      measurements. The available controls cannot connect Ser24 alone to import.
    evidence_ids:
    - gpd-control-sites
    - gpd-control-double
    - gpd-control-loading
    - gpd-control-purify
    - gpd-control-phosphate
    - gpd-control-activity
    - gpd-control-lys
    - lys-redox-gpd-reaction
    - lys-redox-lys1-reaction
    - lys1-shuttle-cleavage
    - lys-rhea-12441
  details: The ratio of saccharopine to lysine in extracts rose about 81-fold in the
    double deletion compared with wild type (51.4 divided by 0.633, both in units
    of 10⁻³). One turnover of Lys1 in the biosynthetic direction produces NADH and
    a proton. One turnover of Gpd1 can consume both and regenerate NAD. If the enzymes
    use the same pool, their combined reaction consumes saccharopinate, water and
    dihydroxyacetone phosphate and yields lysinium, 2-oxoglutarate and sn-glycerol
    3-phosphate. This balance leaves the rates and compartments undetermined. Both
    proposed cofactor transfers and both assignments of catalysis to peroxisomes remain
    predictions.
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: Gpd1 targeting and activity both matter for growth without lysine in the
    double deletion. The whole-cell metabolite ratio gives indirect evidence about
    redox balance. Neither that ratio nor the carrier growth panel identifies the
    NAD pool used by Lys1. The earlier gaps in precursor transport and the sites of
    catalysis remain open.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  evidence_ids:
  - native
  - lysine-fractions-aro8-recovery
  - lysine-fractions-bna3-recovery
  - lysine-fractions-design
  - lysine-fractions-release
  - lysine-fractions-bna3-matrix
  - lysine-fractions-integration
  - lysine-fractions-lys9-recovery
  - lysine-fractions-lys2-recovery
  - lysine-fractions-lys1-caution
  - lysine-fractions-lys1-recovery
  - lysine-fractions-aco1-matrix
  - lysine-fractions-aco2-matrix
  - lysine-fractions-lys4-matrix
  - lysine-fractions-classes
  - lysine-fractions-lys12-conflict
  - lysine-fractions-class-rule
  - lysine-fractions-lys12-membership
  - lysine-fractions-odc1-membrane
  - lysine-fractions-separation
  - lysine-fractions-odc1-consensus
  - lysine-fractions-core-selection
  - lysine-fractions-odc1-recovery
  - lysine-fractions-odc2-membrane
  - lysine-fractions-odc2-consensus
  - lysine-fractions-odc2-recovery
  - lysine-fractions-lys1-label
  - lysine-fractions-markers
  - lysine-fractions-lys20-recovery
  - lysine-fractions-lys20-ims
  - lysine-fractions-lys21-recovery
  - lysine-fractions-mdh3-recovery
  - lysine-fractions-mdh3-label
  - lysine-fractions-mdh3-matrix
  - lysine-fractions-contamination
  - lysine-fractions-mdh3-depletion
  - lysine-fractions-gpd1-recovery
  - lysine-fractions-gpd1-label
  - lysine-fractions-aco1-identity
  - lysine-fractions-aco1-recovery
  - lysine-fractions-aco1-consensus
  - lysine-fractions-aco2-identity
  - lysine-fractions-aco2-recovery
  - lysine-fractions-aco2-consensus
  - lysine-fractions-lys4-identity
  - lysine-fractions-lys4-recovery
  - lysine-fractions-lys12-identity
  - lysine-fractions-lys12-recovery
  - lysine-fractions-lys12-consensus
  - lysine-fractions-bna3-identity
  - lysine-fractions-bna3-consensus
  - lysine-fractions-bna3-label
  - lysine-fractions-lys20-identity
  - lysine-fractions-lys20-label
  - lysine-fractions-lys21-identity
  - lysine-fractions-lys21-label
  - lysine-fractions-aro8-identity
  - lysine-fractions-aro8-label
  - lysine-fractions-lys2-identity
  - lysine-fractions-lys2-label
  - lysine-fractions-lys9-identity
  - lysine-fractions-lys9-label
  - lysine-fractions-yer152c-identity
  - lysine-fractions-yer152c-recovery
  - lysine-fractions-gpd1-identity
  - lysine-fractions-lys1-identity
  - lysine-fractions-pex7-identity
  - lysine-fractions-pex7-fractions
  - lysine-fractions-pex7-tag
  - lysine-fractions-pex7-recovery
  - lysine-fractions-pex7-location
  - lysine-fractions-raw-ratios
  - lysine-fractions-outer-fraction
  - lysine-fractions-reference-list
  - lysine-fractions-prediction
  - lysine-fractions-classifier-threshold
  - lysine-fractions-raw-maps
  - lysine-fractions-bait
  - lysine-fractions-pair-scores
  - lysine-fractions-cutoffs
  - lysine-fractions-validation
  - lysine-fractions-compartment-list
  - lysine-fractions-pex7-image
  - lysine-fractions-pex7-abstract
  - predecessor
  - matrix-method
  - matrix-strain
  - matrix-lys12
  - matrix-replicates
  - matrix-ms
  - matrix-aco1
  - matrix-aco2
  - matrix-lys4
  - matrix-odc1
  - matrix-odc2
  - matrix-bna3
  - matrix-lys4mock
  - matrix-odc2mock
  - matrix-runs
  - matrix-peptides
  - matrix-lys1
  - matrix-synthases
  - matrix-synthase-search
  - matrix-redox
  - matrix-redox-search
  - matrix-methods-version
  - matrix-workbook-labels
  - matrix-search-version
  - matrix-search-intensities
  - lys1-shuttle-growth
  - lys1-shuttle-ratios
  - lys1-shuttle-rescue
  - lys1-shuttle-tag
  - lys1-shuttle-background
  - lys1-shuttle-homologs
  - lys1-shuttle-genotypes
  - lys1-shuttle-carrier
  - lys1-shuttle-ambiguity
  - lys1-shuttle-direction
  - lys1-shuttle-whole-cell
  - lys1-shuttle-signal-control
  - lys1-shuttle-cleavage
  - lys1-shuttle-diagram
  - lys1-shuttle-design
  - lys1-shuttle-panel
  - lys1-shuttle-panel-substrates
  - lys-rhea-12441
  - saccharopine-xu
  - lys-redox-strains
  - lys-redox-ratio
  - odc-reconstitution
  - yhm2-citrate
  - lys14-pool
  - lys14-contrast
  - lys14-northern
  - lys14-general
  - lys14-nuclear
  - lys14-signal
  - lys14-gel
  - lys14-lysfbr20
  - lys14-lysfbr21
  - lys14-inference
  - lys14-peroxmodel
  - lys14-peroxgrowth
  - lys14-pex3paper
  - lys14-pex3data
  - lys14-pex3targets
  - lys14-pexseries
  - lys14-pexlys9
  - lys14-pexlys1
  - lys14-pexlys12
  - lys14-pexlys4
  - lys14-pexlys20
  - lys14-strain
  - lys14-series
  - lys14-other-locus
  - lys-carbon-glucose
  - lys-carbon-carbon
  - lys-carbon-location
  - lys-carbon-acetate
  - lys-carbon-proxy
  - lys-carbon-map
  - lys-carbon-fit
  - lys-carbon-fixed
  - lys-carbon-split
  - lys-carbon-LYS20
  - lys-carbon-LYS21
  - lys-carbon-fluxes
  - lys-carbon-figure
  - lys-carbon-matching
  - lys-mdh2-identity
  - lys-mdh2-enzyme
  - lys-mdh2-early
  - lys-mdh2-skl
  - lys-mdh2-peptide
  - lys-mdh2-tagshift
  - lys-mdh2-epitope
  - lys-mdh2-gradient
  - lys-mdh2-light
  - lys-mdh2-dual
  - lys-mdh2-protection
  - lys-mdh2-screen
  - lys-mdh2-pellet
  - lys-mdh2-screen-tag
  - lys-mdh2-induction
  - lys-mdh2-switch
  - lys-mdh2-pair
  - lys-mdh2-site
  - lys-mdh2-variant
  - lys-mdh2-variant-id
  - lys-mdh2-orientation
  - lys-mdh2-direction
  - lys-mdh2-link
  - lys-mdh2-chem
  - lys-mdh2-dense
  - lys-mdh2-ab-deletion
  - lys-mdh2-ab-gfp
  - lys-mdh2-backgrounds
  - lys-mdh2-plasmids
  - lys-mdh2-reciprocal
  - lys-mdh2-schematic
  - lys-mdh2-sequence
  - lys-mdh2-contacts
  - lys-mdh2-glucose
  - lys14-response-homocitrate
  - lys14-response-transport
  - lys14-response-supply
  - lys14-response-supply-pools
  - lys14-response-hcs
  - lys14-response-background
  - lys14-response-pools
  - lys14-response-lys1
  - lys14-response-driver
  - lys14-response-lys12-induction
  - lys14-response-lys1-induction
  - lys14-response-lys12-loss
  - lys14-response-lys1-loss
  - lys14-check-ctp1
  - lys14-check-fifteen
  - lys14-check-twenty
  - lys14-check-genotype
  - odc-compartment
  - yeast-growth-rescue
  - hcs-pool-comparison
  - lys4-iron-matrix
  - lys4-iron-myc
  - lys4-iron-protect
  - lys4-iron-activity
  - lys4-iron-growth
  - lys4-iron-aco55
  - lys4-iron-matrix-fraction
  - lys4-iron-replaced
  - lysine-malate-model
  - lysine-malate-condition
  - lysine-malate-redox
  - lysine-malate-channels
  - lysine-malate-isoform
  - lysine-malate-report
  - lysine-malate-recount
  - lysine-malate-compare
  - lysine-malate-other
  - lysine-malate-limits
  - lysine-malate-inputs
  - lysine-malate-ratios
  - lysine-malate-plot
  - gkat-mitochondria
  - gkat-peaks
  - gkat-interpretation
  - gkat-method
  - gkat-donor
  - gkat-separation
  - gkat-reverse
  - gkat-acceptor
  - gkat-glutamate
  - gkat-product
  - gkat-comparison
  - gkat-kinetics
  - gkat-identity
  - gkat-growth
  - gkat-proposal
  - gkat-coelution
  - gkat-units
  - lys-matrix-alpha
  - lys-matrix-mating
  - lys-matrix-gfp
  - lys-matrix-diploid
  - lys-matrix-score
  - lys-matrix-sensitivity
  - lys-matrix-preimport
  - lys-matrix-deletion
  - lys-matrix-nuclear
  - lys-matrix-positions
  - lys-matrix-LYS12-blue
  - lys-matrix-LYS21-blue
  - lys-matrix-LYS20-blue
  - lys-matrix-ARO8-blue
  - lys-matrix-ACO2-blue
  - lys-matrix-ACO1-blue
  - lys-matrix-LYS9-blue
  - lys-matrix-BNA3-blue
  - lys-matrix-LYS12-score
  - lys-matrix-ACO2-score
  - lys-matrix-ACO1-score
  - lys-matrix-ODC1-score
  - lys-matrix-BNA3-score
  - lys-matrix-IBA57-score
  - lys-matrix-ISA1-score
  - lys-matrix-ISA2-score
  - lys-matrix-retest
  - lys-matrix-separation
  - lys-matrix-GPD1-blue
  - lys-matrix-MDH3-score
  - lys-matrix-counts
  - lys-matrix-blank
  - lys-matrix-alias
  - lys-matrix-subset
  - lys-matrix-overlap
  - lys-shuttle-pore
  - lys-shuttle-radius
  - lys-shuttle-malate
  - lys-shuttle-oxaloacetate
  - lys-shuttle-diagram
  - lys-shuttle-isozyme
  - lys-shuttle-indirect
  - lys-shuttle-background
  - lys-shuttle-residual
  - lys-shuttle-bypass
  - lys-shuttle-reporter
  - lys-shuttle-contrast
  - gpdcycle-id
  - gpdcycle-purify
  - gpdcycle-rate
  - gpdcycle-coenzyme
  - gpdcycle-dosage
  - gpdcycle-antibody
  - gpdcycle-kinetics
  - gpdcycle-extract
  - gpdcycle-rescue
  - gpdcycle-preseq
  - gpdcycle-cyto
  - gpdcycle-membrane
  - gpdcycle-apex
  - gpdcycle-split
  - gpdcycle-equation
  - gpdcycle-gterm
  - gpdcycle-dterm
  - gpdcycle-perox
  - gpdcycle-oxid
  - gpdcycle-exit
  - gpdcycle-entry
  - gpdcycle-table
  - gpdcycle-acetoin
  - lys-yhm2-protein
  - lys-yhm2-term
  - lys-yhm2-inner
  - lys-yhm2-fraction
  - lys-yhm2-tag
  - lys-yhm2-panel
  - lys-yhm2-efflux
  - lys-yhm2-uni
  - lys-yhm2-kin
  - lys-yhm2-extract
  - lys-yhm2-pools
  - lys-yhm2-shuttle
  - lys-yhm2-genetics
  - lys-yhm2-export
  - lys-yhm2-rna
  - lys-yhm2-alternative
  - lys-yhm2-figure2
  - lys-yhm2-pool3
  - lys-yhm2-pool9
  - lys-yhm2-figure12
  - lys-yhm2-osmo7
  - lys-yhm2-osmo8
  - lys-yhm2-carbon
  - lys-yhm2-exchange
  - lys-yhm2-gdh
  - lys-aro8-plp
  - lys-aro8-donors
  - lys-aro8-geometry
  - lys-aro8-state
  - lys-aro8-buffer
  - lys-aro8-donor
  - lys-aro8-spectrum
  - lys-aro8-dist
  - lys-aro8-anchor
  - lys-aro8-tag
  - lys-aro8-tracer
  - lys-aro8-tetrad
  - lys-aro8-reverse
  - lys-aro8-plane
  - lys-sym1-lys
  - lys-sym1-growth
  - lys-sym1-control
  - lys-sym1-aaa
  - lys-sym1-intermediates
  - lys-sym1-sac
  - lys-sym1-method-link
  - lys-sym1-method-mixture
  - lys-sym1-method-supernatant
  - lys1-fusion-model
  - lys1-fusion-localization
  - lys1-fusion-rescue
  - lys1-fusion-background
  - lys1-fusion-integration
  - lys1-fusion-cen
  - lys1-fusion-constructs
  - lys1-fusion-strains
  - lys1-fusion-stability
  - lys1-fusion-prose
  - lys1-fusion-key
  - lys1-fusion-sequence
  - lys-apex-matrix
  - lys-apex-filter
  - lys-apex-missed
  - lys-apex-chrom
  - lys-apex-nuc
  - lys-apex-series
  - lys-apex-synth
  - lys-apex-aco
  - lys-apex-lys12
  - lys-apex-lys4
  - lys-apex-aro8
  - lys-apex-lys9
  - lys-apex-pair
  - lys-apex-lys1
  - lys-apex-denominators
  - lys-apex-gal11
  - lys-apex-controls
  - lys-apex-lys1-lys2
  - lys-citrate-protein
  - lys-citrate-blot
  - lys-citrate-tracer
  - lys-citrate-competition
  - lys-citrate-rates
  - lys-citrate-sucrose
  - lys-citrate-second
  - lys-citrate-background
  - lys-citrate-yph
  - lys-citrate-plate
  - lys-citrate-w303
  - lys-citrate-strains
  - lys-citrate-rescue
  - lys-citrate-identity
  - lys-citrate-minimal
  - lys-citrate-complete
  - lys-citrate-complement
  - lys-citrate-dissertation
  - lys-citrate-by4742
  - lys-storage-yid
  - lys-storage-vid
  - lys-storage-membrane
  - lys-storage-transport
  - lys-storage-import
  - lys-storage-export
  - lys-storage-strain
  - lys-storage-pool
  - lys-storage-fraction
  - lys-storage-label
  - lys-storage-acid
  - lys-storage-vtag
  - lys-storage-rescue
  - lys-storage-ytag
  - lys-storage-rna
  - lys-storage-stock
  - lys-storage-growth
  - lys-storage-switch
  - lys-storage-proxy
  - lys-storage-data
  - lys-storage-model
  - lys-storage-reverse
  - lys-storage-fig1
  - lys-storage-fig2
  - lys-storage-fig3
  - lys-storage-fig4
  - lys-storage-fig5
  - lys-storage-fig6
  - lys-storage-fig7
  - lys-storage-figs3
  - lys-storage-figs5
  - lys-storage-figs7
  - lys-storage-strains
  - lys-homocitrate-cleavage
  - lys-homocitrate-product
  - lys-homocitrate-inhibition
  - lys-homocitrate-metal
  - lys-homocitrate-isotope
  - lys-homocitrate-hydrolysis
  - lys-homocitrate-binding
  - lys-homocitrate-culture
  - lys-homocitrate-channels
  - lys-homocitrate-parents
  - lys-homocitrate-pools
  - lys-homocitrate-nucleus
  - lys-homocitrate-balance
  - lys-homocitrate-exchange
  - lys-homocitrate-mito
  - lys-homocitrate-dehydration
  - lys-homocitrate-hydration
  - lys-homocitrate-oxidation
  - lys-homocitrate-carrier
  - lys-homocitrate-catalog
  - lys-homocitrate-m1
  - lys-homocitrate-attribution
  - lys-homocitrate-version
  - lysine-nmr-nmr
  - lysine-nmr-carbon
  - lysine-nmr-ambiguity
  - lysine-nmr-paired
  - lysine-nmr-boundary
  - lysine-nmr-exchange
  - lysine-nmr-ref
  - lysine-nmr-mut
  - lysine-nmr-map
  - lysine-nmr-high
  - lysine-nmr-leu
  - lysine-nmr-fusion
  - lysine-nmr-image
  - lysine-nmr-bound
  - lysine-nmr-rounding
  - lysine-nmr-notation
  - lysine-nmr-inhibition
  - lysine-nmr-controls
  - lys1-dinucleotide-oxidant
  - lys1-dinucleotide-locus
  - lys1-dinucleotide-old
  - lys1-dinucleotide-comparison
  - lys1-dinucleotide-construct
  - lys1-dinucleotide-rate
  - lys1-dinucleotide-reduced
  - gpd-control-coid
  - gpd-control-kid
  - gpd-control-sites
  - gpd-control-series
  - gpd-control-fraction
  - gpd-control-puncta
  - gpd-control-relative
  - gpd-control-complex
  - gpd-control-hybrid
  - gpd-control-receptor
  - gpd-control-double
  - gpd-control-loading
  - gpd-control-salt
  - gpd-control-purify
  - gpd-control-phosphate
  - gpd-control-activity
  - gpd-control-cell
  - gpd-control-lys
  - gpd-control-plasmids
  - gpd-control-rows
  - gpd-control-panel
  - gpd-control-thesis
  - lys-redox-gpd-reaction
  - lys-redox-lys1-reaction
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: All 339 pathway links and the 11 Aro8 links point to their evidence. The
    exported pathway edges retain 3,291 direct evidence entries and 392 entries on
    endpoint qualifiers. The 20,435 edges outside this pathway and all source mappings
    are unchanged.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  evidence_ids:
  - projection
findings:
- finding_id: compartment-transport-gaps
  issue_key: lysine-yeast-20261213-compartment-transport
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: Yeast transaminase assays distinguish the two directions while metabolite
    transfers remain unresolved
  description: The source of homocitrate for mitochondrial aconitase remains unresolved.
    Neither the physiological direction and partner of 2-oxoadipate exchange nor the
    site of forward transamination has been established. It also remains unclear where
    Lys9 produces saccharopine and how saccharopine and NAD reach Lys1.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-lysine-biosynthesis-iv.yaml
    role: maintained pathway record
  field_paths:
  - mechanistic_edges[id=curated-nuclear-001]
  - mechanistic_edges[id=curated-nuclear-002]
  - mechanistic_edges[id=lys21-stress-cytosol]
  - mechanistic_edges[id=edge-062]
  - references[id=UniProtKB:Q12122]
  - references[id=gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2]
  - mechanistic_edges[id=curated-handoff-001]
  - mechanistic_edges[id=curated-handoff-002]
  - mechanistic_edges[id=lysine-saccharopine-handoff]
  - mechanistic_edges[id=edge-045]
  - mechanistic_edges[id=edge-059]
  - mechanistic_edges[id=location-acaa91a5e755]
  - mechanistic_edges[id=lysine-odc-odc1p-exchange]
  - mechanistic_edges[id=lysine-odc-odc2p-exchange]
  - mechanistic_edges[id=edge-037]
  - mechanistic_edges[id=edge-067]
  - mechanistic_edges[id=curated-handoff-003]
  - mechanistic_edges[id=curated-handoff-004]
  - mechanistic_edges[id=aminoadipate-assay-ygl202w]
  - mechanistic_edges[id=aminoadipate-assay-yjl060w]
  - mechanistic_edges[id=aminoadipate-assay-yer152c]
  - mechanistic_edges[id=lys12-localization-during-lysine-deprivation]
  - mechanistic_edges[id=lys12-overexpression-peroxisome-position]
  - mechanistic_edges[id=aro8-starvation-nucleus]
  - mechanistic_edges[id=bna3-mitochondrion]
  - mechanistic_edges[id=lys2-reporter-cytosol]
  - mechanistic_edges[id=lys9-reporter-cytosol]
  - mechanistic_edges[id=lys20-homocitrate-to-aconitase]
  - mechanistic_edges[id=lys21-homocitrate-to-aconitase]
  - mechanistic_edges[id=lys1-masked-signal-cytosol]
  - mechanistic_edges[id=pls1-overexpression-lys1-reporter]
  - mechanistic_edges[id=odc1-external-oxoadipate-competition]
  - mechanistic_edges[id=odc2-external-oxoadipate-competition]
  - mechanistic_edges[id=odc-oxoglutarate-inside]
  - mechanistic_edges[id=odc-oxoadipate-outside]
  - mechanistic_edges[id=lys12-to-oxoadipate-exchange]
  - mechanistic_edges[id=oxoadipate-exchange-to-transamination]
  - mechanistic_edges[id=yeast-pex3-gpd1-localization]
  - mechanistic_edges[id=yeast-pex3-lys1-localization]
  - mechanistic_edges[id=yeast-pex5-pls1-targeting]
  - mechanistic_edges[id=yeast-lys1-pls1-targeting]
  - mechanistic_edges[id=yeast-pex5-mdh3-targeting]
  - mechanistic_edges[id=yeast-mdh3-peroxisomal-reduction]
  - mechanistic_edges[id=yeast-gpd1-peroxisomal-reduction]
  - mechanistic_edges[id=yeast-lys1-peroxisomal-cleavage]
  - mechanistic_edges[id=yeast-mdh3-nad-for-lys1]
  - mechanistic_edges[id=yeast-lys1-nadh-for-mdh3]
  - mechanistic_edges[id=yeast-gpd1-nad-for-lys1]
  - mechanistic_edges[id=yeast-lys1-nadh-for-gpd1]
  - mechanistic_edges[id=yeast-pex3-pex5-abundance]
  - mechanistic_edges[id=yeast-pex5-lys1-targeting]
  - mechanistic_edges[id=yeast-pex7-gpd1-targeting]
  - mechanistic_edges[id=lysine-odc-odc1p-location]
  - mechanistic_edges[id=lysine-odc-odc2p-location]
  - mechanistic_edges[id=edge-026]
  - mechanistic_edges[id=edge-047]
  - mechanistic_edges[id=edge-069]
  - mechanistic_edges[id=lysine-aco1-matrix-pool]
  - mechanistic_edges[id=lysine-aco2-matrix-pool]
  - mechanistic_edges[id=lysine-lys4-matrix-pool]
  - mechanistic_edges[id=lysine-lys12-matrix-pool]
  - mechanistic_edges[id=lysine-bna3-matrix-pool]
  - mechanistic_edges[id=lysine-lys20-possible-cytosol]
  - mechanistic_edges[id=lysine-lys21-possible-cytosol]
  - mechanistic_edges[id=lysine-aro8-cytosolic-pool]
  - mechanistic_edges[id=lysine-lys2-cytosolic-pool]
  - mechanistic_edges[id=lysine-lys9-cytosolic-pool]
  - mechanistic_edges[id=lysine-yer152c-cytosolic-pool]
  - mechanistic_edges[id=lysine-bna3-cytosolic-pool]
  - mechanistic_edges[id=lysine-gpd1-cytosolic-pool]
  - mechanistic_edges[id=lysine-lys1-possible-cytosol]
  - mechanistic_edges[id=lysine-pex7-cytosolic-pool]
  - mechanistic_edges[id=lysine-mdh3-conditional-support]
  - mechanistic_edges[id=lysine-gpd1-conditional-support]
  - mechanistic_edges[id=lysine-gpd1-reporter-rescue]
  - mechanistic_edges[id=lysine-semialdehyde-coinduction]
  - mechanistic_edges[id=lysine-feedback-on-lys14]
  - mechanistic_edges[id=lysine-pex12-lys14-response]
  - mechanistic_edges[id=lysine-lys14-nucleus]
  - mechanistic_edges[id=lysine-pex12-lys1-rna]
  - mechanistic_edges[id=lysine-pex12-lys9-rna]
  - mechanistic_edges[id=edge-008]
  - mechanistic_edges[id=edge-029]
  - mechanistic_edges[id=edge-010]
  - mechanistic_edges[id=edge-060]
  - mechanistic_edges[id=edge-020]
  - mechanistic_edges[id=edge-063]
  - references[id=PMID:11157958]
  - references[id=PMID:29188182]
  - references[id=DOI:10.1016/j.meteno.2017.07.001]
  - mechanistic_edges[id=yeast-mdh3-peroxisome]
  - mechanistic_edges[id=lysine-mdh2-cytosol]
  - mechanistic_edges[id=lysine-mdh2-peroxisome]
  - mechanistic_edges[id=lysine-mdh3-targets-mdh2]
  - mechanistic_edges[id=lysine-pex5-targets-mdh2]
  - mechanistic_edges[id=lysine-mdh3-h187a-targets-mdh2]
  - mechanistic_edges[id=lysine-mdh2-proposed-reduction]
  - references[id=UniProtKB:P22133]
  - references[id=PMID:33177075]
  - references[id=DOI:10.1242/jcs.244376]
  - references[id=PMID:29568493]
  - references[id=PMID:7673155]
  - references[id=PMID:1986231]
  - mechanistic_edges[id=edge-018]
  - mechanistic_edges[id=edge-043]
  - mechanistic_edges[id=lysine-lys14-lys12-rna]
  - mechanistic_edges[id=lysine-lys14-lys1-rna]
  - mechanistic_edges[id=lysine-lys14-lys1-activation]
  - references[id=PMID:32181581]
  - references[id=DOI:10.15252/msb.20199174]
  - references[id=PMID:24766815]
  - references[id=PMID:24034837]
  - mechanistic_edges[id=lysine-iba57-matrix]
  - mechanistic_edges[id=lysine-iba57-aco1-maturation]
  - mechanistic_edges[id=lysine-isa1-lys4-maturation]
  - mechanistic_edges[id=lysine-isa2-lys4-maturation]
  - mechanistic_edges[id=yeast-mdh3-oxaloacetate]
  - mechanistic_edges[id=yeast-mdh3-malate]
  - mechanistic_edges[id=lysine-malate-oxidation-malate]
  - mechanistic_edges[id=lysine-malate-oxidation-nad]
  - mechanistic_edges[id=lysine-malate-oxidation-oxaloacetate]
  - mechanistic_edges[id=lysine-malate-oxidation-nadh]
  - mechanistic_edges[id=lysine-malate-oxidation-hydron]
  - mechanistic_edges[id=lysine-mdh2-malate-oxidation]
  - mechanistic_edges[id=lysine-malate-oxidation-cytosol]
  - mechanistic_edges[id=lysine-peroxisome-malate-export]
  - mechanistic_edges[id=lysine-oxaloacetate-return]
  - mechanistic_edges[id=lysine-glucose-mdh2-turnover]
  - reactions[id=RHEA:21433]
  - participants[id=CHEBI:17234]
  - references[id=PMID:1324938]
  - references[id=PMID:7986072]
  - references[id=PMID:12730240]
  - references[id=PMID:29122887]
  - references[id=PMID:33288721]
  - references[id=PMID:43182557]
  - references[id=RHEA:21433]
  - mechanistic_edges[id=edge-002]
  - mechanistic_edges[id=edge-006]
  - mechanistic_edges[id=edge-049]
  - mechanistic_edges[id=aminoadipate-assay-oxoglutarate]
  - mechanistic_edges[id=aminoadipate-assay-glutamate]
  - mechanistic_edges[id=lysine-oxoglutarate-inhibits-fraction-i]
  - mechanistic_edges[id=lysine-oxoadipate-inhibits-fraction-ii]
  - mechanistic_edges[id=lysine-mitochondrial-transamination]
  - references[id=PMID:5344128]
  - mechanistic_edges[id=lysine-lys20-internal-deletion-growth]
  - mechanistic_edges[id=lysine-lys20-internal-deletion-nucleus]
  - mechanistic_edges[id=lysine-lys20-matrix-complementation]
  - mechanistic_edges[id=lysine-lys21-matrix-complementation]
  - mechanistic_edges[id=lysine-aro8-matrix-complementation]
  - mechanistic_edges[id=lysine-lys9-matrix-complementation]
  - mechanistic_edges[id=lysine-aco1-matrix-split-gfp]
  - mechanistic_edges[id=lysine-aco2-matrix-split-gfp]
  - mechanistic_edges[id=lysine-lys12-matrix-split-gfp]
  - mechanistic_edges[id=lysine-bna3-matrix-split-gfp]
  - mechanistic_edges[id=lysine-isa1-matrix-split-gfp]
  - mechanistic_edges[id=lysine-isa2-matrix-split-gfp]
  - mechanistic_edges[id=lysine-iba57-matrix-split-gfp]
  - references[id=PMID:37296670]
  - references[id=DOI:10.3390/cells12111550]
  - references[id=PMID:41400464]
  - references[id=DOI:10.7554/eLife.98889]
  - references[id=PMID:25628362]
  - references[id=DOI:10.1093/nar/gku1405]
  - participants[id=UniProtKB:Q12462]
  - participants[id=UniProtKB:Q02969]
  - participants[id=GO:0005778]
  - reactions[id=GO:0015140]
  - reactions[id=GO:0015131]
  - mechanistic_edges[id=pex11-peroxisomal-membrane]
  - mechanistic_edges[id=pex25-peroxisomal-membrane]
  - mechanistic_edges[id=pex11-possible-malate-transport]
  - mechanistic_edges[id=pex25-possible-malate-transport]
  - mechanistic_edges[id=malate-transport-at-peroxisomal-membrane]
  - mechanistic_edges[id=malate-transport-input]
  - mechanistic_edges[id=malate-transport-output]
  - mechanistic_edges[id=supply-for-malate-transport]
  - mechanistic_edges[id=malate-transport-to-dehydrogenase]
  - mechanistic_edges[id=pex11-possible-oxaloacetate-transport]
  - mechanistic_edges[id=pex25-possible-oxaloacetate-transport]
  - mechanistic_edges[id=oxaloacetate-transport-at-peroxisomal-membrane]
  - mechanistic_edges[id=oxaloacetate-transport-input]
  - mechanistic_edges[id=oxaloacetate-transport-output]
  - mechanistic_edges[id=supply-for-oxaloacetate-transport]
  - mechanistic_edges[id=oxaloacetate-transport-to-dehydrogenase]
  - references[id=PMID:26597702]
  - references[id=PMID:12135984]
  - references[id=PMID:14517338]
  - references[id=UniProtKB:Q12462]
  - references[id=UniProtKB:Q02969]
  - references[id=GO:0015140]
  - references[id=GO:0015131]
  - mechanistic_edges[id=lysine-glycerol-phosphate-oxidation-57597]
  - mechanistic_edges[id=lysine-glycerol-phosphate-oxidation-57540]
  - mechanistic_edges[id=lysine-glycerol-phosphate-oxidation-57642]
  - mechanistic_edges[id=lysine-glycerol-phosphate-oxidation-57945]
  - mechanistic_edges[id=lysine-glycerol-phosphate-oxidation-15378]
  - mechanistic_edges[id=lysine-gpd1-oxidation]
  - mechanistic_edges[id=lysine-gpd2-oxidation]
  - mechanistic_edges[id=lysine-glycerol-phosphate-oxidation-cytosol]
  - mechanistic_edges[id=lysine-gpd2-reduction]
  - mechanistic_edges[id=lysine-gpd2-cytosol]
  - mechanistic_edges[id=lysine-gpd2-mitochondrion]
  - mechanistic_edges[id=lysine-gpd2-inner-membrane]
  - mechanistic_edges[id=lysine-gpd1-matrix-complementation]
  - mechanistic_edges[id=lysine-glycerol-phosphate-peroxisomal-membrane]
  - mechanistic_edges[id=lysine-glycerol-phosphate-transport-input]
  - mechanistic_edges[id=lysine-glycerol-phosphate-transport-output]
  - mechanistic_edges[id=lysine-glycerol-phosphate-supply-for-transport]
  - mechanistic_edges[id=lysine-glycerol-phosphate-transport-to-dehydrogenase]
  - mechanistic_edges[id=lysine-dhap-peroxisomal-membrane]
  - mechanistic_edges[id=lysine-dhap-transport-input]
  - mechanistic_edges[id=lysine-dhap-transport-output]
  - mechanistic_edges[id=lysine-dhap-supply-for-transport]
  - mechanistic_edges[id=lysine-dhap-transport-to-dehydrogenase]
  - mechanistic_edges[id=yeast-gpd1-reduction]
  - reactions[id=RHEA:11093]
  - reactions[id=GO:0015169]
  - reactions[id=GO:0071917]
  - participants[id=UniProtKB:P41911]
  - mechanistic_edges[id=yhm2-inner-membrane]
  - mechanistic_edges[id=yhm2-citrate-exchange]
  - mechanistic_edges[id=yhm2-exchange-membrane]
  - mechanistic_edges[id=yhm2-citrate-outside]
  - mechanistic_edges[id=yhm2-oxoglutarate-inside]
  - mechanistic_edges[id=yhm2-citrate-inside]
  - mechanistic_edges[id=yhm2-oxoglutarate-outside]
  - mechanistic_edges[id=yhm2-supply-lys20]
  - mechanistic_edges[id=yhm2-supply-lys21]
  - mechanistic_edges[id=lysine-odc-lysine-pathway]
  - references[id=UniProtKB:Q04013]
  - references[id=GO:0180056]
  - references[id=PMID:9742088]
  - references[id=PMID:41401048]
  - references[id=PMID:20371607]
  - references[id=PMID:28784321]
  - participants[id=UniProtKB:Q04013]
  - reactions[id=GO:0180056]
  - mechanistic_edges[id=cofactor-46a0dec0bfb8]
  - references[id=CHEBI:58451]
  - participants[id=CHEBI:58451]
  - reaction_mechanisms[key=aro8-amino-transfer]
  - references[id=PMID:36899826]
  - references[id=DOI:10.3390/cells12050692]
  - mechanistic_edges[id=edge-036]
  - mechanistic_edges[id=lys1-cleavage-with-masked-targeting]
  - references[id=PMID:37729018]
  - references[id=DOI:10.1091/mbc.E23-06-0248]
  - references[id=PMID:31323700]
  - references[id=DOI:10.1111/febs.15007]
  - mechanistic_edges[id=yhm2-oxoglutarate-competition]
  - references[id=PMID:30737343]
  - references[id=DOI:10.1128/AEM.03136-18]
  - references[id=DOI:10.1074/jbc.M109.097188]
  - mechanistic_edges[id=vsb1-vacuolar-membrane]
  - mechanistic_edges[id=ypq1-vacuolar-membrane]
  - mechanistic_edges[id=vsb1-lysine-transport]
  - mechanistic_edges[id=ypq1-lysine-transport]
  - mechanistic_edges[id=vacuolar-lysine-substrate]
  - mechanistic_edges[id=vacuolar-lysine-cargo]
  - mechanistic_edges[id=lysine-transport-vacuolar-site]
  - mechanistic_edges[id=vacuolar-lysine-import]
  - mechanistic_edges[id=vacuolar-lysine-export]
  - mechanistic_edges[id=ypq1-lys9-withdrawal-response]
  - references[id=UniProtKB:Q12010]
  - references[id=UniProtKB:P53273]
  - references[id=PMID:42114997]
  - references[id=DOI:10.26508/lsa.202503520]
  - references[id=GO:0015189]
  - references[id=GO:0089707]
  - references[id=GO:0090517]
  - references[id=GO:0005774]
  - mechanistic_edges[id=edge-001]
  - mechanistic_edges[id=edge-011]
  - mechanistic_edges[id=edge-021]
  - mechanistic_edges[id=edge-065]
  - mechanistic_edges[id=cofactor-ec0c79b41c00]
  - mechanistic_edges[id=cofactor-f90a9e118814]
  - mechanistic_edges[id=edge-004]
  - mechanistic_edges[id=edge-041]
  - mechanistic_edges[id=edge-031]
  - mechanistic_edges[id=edge-044]
  - mechanistic_edges[id=cofactor-f341161c325f]
  - mechanistic_edges[id=cofactor-223c96521f5d]
  - mechanistic_edges[id=edge-027]
  - mechanistic_edges[id=edge-070]
  - mechanistic_edges[id=lysine-odc-activity-in-transport]
  - mechanistic_edges[id=lys20-nuclear-synthesis]
  - mechanistic_edges[id=lys20-mitochondrial-synthesis]
  - mechanistic_edges[id=lys21-nuclear-synthesis]
  - mechanistic_edges[id=lys21-mitochondrial-synthesis]
  - mechanistic_edges[id=lysine-homocitrate-dehydration-site]
  - mechanistic_edges[id=lysine-homoaconitate-hydration-site]
  - mechanistic_edges[id=lysine-homoisocitrate-oxidation-site]
  - references[id=PMID:10066]
  - references[id=PMID:17002313]
  - references[id=DOI:10.18154/RWTH-2018-229042]
  - references[id=DOI:10.5281/zenodo.14210050]
  - references[id=PMID:11298766]
  - references[id=PMID:3275644]
  - references[id=PMID:25841022]
  - mechanistic_edges[id=edge-014]
  - mechanistic_edges[id=edge-024]
  - mechanistic_edges[id=edge-072]
  - mechanistic_edges[id=edge-054]
  - mechanistic_edges[id=edge-071]
  - mechanistic_edges[id=edge-074]
  - mechanistic_edges[id=lys1-nadp-activity]
  - mechanistic_edges[id=lys1-nadp-saccharopine]
  - mechanistic_edges[id=lys1-nadp-oxidant]
  - mechanistic_edges[id=lys1-nadp-water]
  - mechanistic_edges[id=lys1-nadp-lysine]
  - mechanistic_edges[id=lys1-nadp-oxoglutarate]
  - mechanistic_edges[id=lys1-nadp-reduced-cofactor]
  - mechanistic_edges[id=lys1-nadp-proton]
  - references[id=PMID:17542618]
  - references[id=PMID:17223709]
  - references[id=PMID:21819960]
  - references[id=RHEA:19374]
  - reactions[id=RHEA:19374]
  - mechanistic_edges[id=yeast-gpd1-peroxisome]
  - mechanistic_edges[id=lysine-pex21-gpd1-targeting]
  - mechanistic_edges[id=lysine-ypk1-inhibits-gpd1]
  - participants[id=UniProtKB:P50091]
  - participants[id=UniProtKB:P12688]
  - references[id=UniProtKB:P50091]
  - references[id=UniProtKB:P12688]
  - references[id=PMID:26276932]
  - references[id=PMID:22988299]
  - references[id=PMID:20026609]
  evidence_ids:
  - native
  - predecessor
  - source-bindings
  - odc-reconstitution
  - odc-compartment
  - yeast-growth-rescue
  - hcs-native-fractions
  - lys20-targeting-rescue
  - hcs-gfp-conditions
  - aconitase-deletions
  - lys1-redox
  - aminoadipate-tagged-preparations
  - aminoadipate-matsuda1
  - lys-rhea-12602
  - lys-rhea-12603
  - lys-rhea-directions
  - aro8-forward-extracts
  - aro8-substrates
  - lys21-screen
  - lys4-fraction
  - acetate-labeling
  - hcs-pool-comparison
  - aco1-fraction
  - aco1-complementation
  - swat-conditions
  - swat-lys1-row
  - pex3-lysine
  - sym1-pools
  - yhm2-citrate
  - yhm2-substrate-panel
  - lys12-contact-signal
  - lys12-contact-means
  - lysine-protein-abundance
  - organelle-contact-definition
  - tether-binding-definition
  - lys-redox-boundaries
  - lys-redox-scheme
  - lys-redox-aconitases
  - lys-redox-strains
  - lys-redox-ratio
  - lys-redox-growth
  - lys-redox-import
  - lys-redox-mislocalization
  - lys-redox-complementation
  - lys-redox-signal
  - lys-redox-partner
  - lys-redox-pex7-control
  - lys-redox-contact
  - lys-redox-lys12
  - lys-redox-lys12-terminal
  - lys-redox-inference
  - lys-redox-pls1
  - lys-redox-coimport
  - lys-redox-variant
  - lys-redox-variant-images
  - lys-redox-affinity
  - lys-redox-competition
  - lys-redox-competition-probe
  - lys-redox-signal-fusion
  - lys-redox-gpd-reaction
  - lys-redox-mdh-reaction
  - lys-redox-lys1-reaction
  - lys-redox-directions
  - lys-redox-mdh3-loss
  - lys-redox-purified
  - lys-redox-carbon
  - lys-redox-lysine
  - lys-redox-lysine-responses
  - lysine-fractions-aro8-recovery
  - lysine-fractions-bna3-recovery
  - lysine-fractions-design
  - lysine-fractions-release
  - lysine-fractions-bna3-matrix
  - lysine-fractions-integration
  - lysine-fractions-lys9-recovery
  - lysine-fractions-lys2-recovery
  - lysine-fractions-lys1-caution
  - lysine-fractions-lys1-recovery
  - lysine-fractions-aco1-matrix
  - lysine-fractions-aco2-matrix
  - lysine-fractions-lys4-matrix
  - lysine-fractions-classes
  - lysine-fractions-lys12-conflict
  - lysine-fractions-class-rule
  - lysine-fractions-lys12-membership
  - lysine-fractions-odc1-membrane
  - lysine-fractions-separation
  - lysine-fractions-odc1-consensus
  - lysine-fractions-core-selection
  - lysine-fractions-odc1-recovery
  - lysine-fractions-odc2-membrane
  - lysine-fractions-odc2-consensus
  - lysine-fractions-odc2-recovery
  - lysine-fractions-lys1-label
  - lysine-fractions-markers
  - lysine-fractions-lys20-recovery
  - lysine-fractions-lys20-ims
  - lysine-fractions-lys21-recovery
  - lysine-fractions-mdh3-recovery
  - lysine-fractions-mdh3-label
  - lysine-fractions-mdh3-matrix
  - lysine-fractions-contamination
  - lysine-fractions-mdh3-depletion
  - lysine-fractions-gpd1-recovery
  - lysine-fractions-gpd1-label
  - lysine-fractions-aco1-identity
  - lysine-fractions-aco1-recovery
  - lysine-fractions-aco1-consensus
  - lysine-fractions-aco2-identity
  - lysine-fractions-aco2-recovery
  - lysine-fractions-aco2-consensus
  - lysine-fractions-lys4-identity
  - lysine-fractions-lys4-recovery
  - lysine-fractions-lys12-identity
  - lysine-fractions-lys12-recovery
  - lysine-fractions-lys12-consensus
  - lysine-fractions-bna3-identity
  - lysine-fractions-bna3-consensus
  - lysine-fractions-bna3-label
  - lysine-fractions-lys20-identity
  - lysine-fractions-lys20-label
  - lysine-fractions-lys21-identity
  - lysine-fractions-lys21-label
  - lysine-fractions-aro8-identity
  - lysine-fractions-aro8-label
  - lysine-fractions-lys2-identity
  - lysine-fractions-lys2-label
  - lysine-fractions-lys9-identity
  - lysine-fractions-lys9-label
  - lysine-fractions-yer152c-identity
  - lysine-fractions-yer152c-recovery
  - lysine-fractions-gpd1-identity
  - lysine-fractions-lys1-identity
  - lysine-fractions-pex7-identity
  - lysine-fractions-pex7-fractions
  - lysine-fractions-pex7-tag
  - lysine-fractions-pex7-recovery
  - lysine-fractions-pex7-location
  - lysine-fractions-raw-ratios
  - lysine-fractions-outer-fraction
  - lysine-fractions-reference-list
  - lysine-fractions-prediction
  - lysine-fractions-classifier-threshold
  - lysine-fractions-raw-maps
  - lysine-fractions-bait
  - lysine-fractions-pair-scores
  - lysine-fractions-cutoffs
  - lysine-fractions-validation
  - lysine-fractions-compartment-list
  - lysine-fractions-pex7-image
  - lysine-fractions-pex7-abstract
  - matrix-method
  - matrix-strain
  - matrix-lys12
  - matrix-replicates
  - matrix-ms
  - matrix-aco1
  - matrix-aco2
  - matrix-lys4
  - matrix-odc1
  - matrix-odc2
  - matrix-bna3
  - matrix-lys4mock
  - matrix-odc2mock
  - matrix-runs
  - matrix-peptides
  - matrix-lys1
  - matrix-synthases
  - matrix-synthase-search
  - matrix-redox
  - matrix-redox-search
  - matrix-methods-version
  - matrix-workbook-labels
  - matrix-search-version
  - matrix-search-intensities
  - lys1-shuttle-growth
  - lys1-shuttle-ratios
  - lys1-shuttle-rescue
  - lys1-shuttle-tag
  - lys1-shuttle-background
  - lys1-shuttle-homologs
  - lys1-shuttle-genotypes
  - lys1-shuttle-carrier
  - lys1-shuttle-ambiguity
  - lys1-shuttle-direction
  - lys1-shuttle-whole-cell
  - lys1-shuttle-signal-control
  - lys1-shuttle-cleavage
  - lys1-shuttle-diagram
  - lys1-shuttle-design
  - lys1-shuttle-panel
  - lys1-shuttle-panel-substrates
  - lys-rhea-12441
  - saccharopine-xu
  - lys14-pool
  - lys14-contrast
  - lys14-northern
  - lys14-general
  - lys14-nuclear
  - lys14-signal
  - lys14-gel
  - lys14-lysfbr20
  - lys14-lysfbr21
  - lys14-inference
  - lys14-peroxmodel
  - lys14-peroxgrowth
  - lys14-pex3paper
  - lys14-pex3data
  - lys14-pex3targets
  - lys14-pexseries
  - lys14-pexlys9
  - lys14-pexlys1
  - lys14-pexlys12
  - lys14-pexlys4
  - lys14-pexlys20
  - lys14-strain
  - lys14-series
  - lys14-other-locus
  - lys-carbon-glucose
  - lys-carbon-carbon
  - lys-carbon-location
  - lys-carbon-acetate
  - lys-carbon-proxy
  - lys-carbon-map
  - lys-carbon-fit
  - lys-carbon-fixed
  - lys-carbon-split
  - lys-carbon-LYS20
  - lys-carbon-LYS21
  - lys-carbon-fluxes
  - lys-carbon-figure
  - lys-carbon-matching
  - lys-mdh2-identity
  - lys-mdh2-enzyme
  - lys-mdh2-early
  - lys-mdh2-skl
  - lys-mdh2-peptide
  - lys-mdh2-tagshift
  - lys-mdh2-epitope
  - lys-mdh2-gradient
  - lys-mdh2-light
  - lys-mdh2-dual
  - lys-mdh2-protection
  - lys-mdh2-screen
  - lys-mdh2-pellet
  - lys-mdh2-screen-tag
  - lys-mdh2-induction
  - lys-mdh2-switch
  - lys-mdh2-pair
  - lys-mdh2-site
  - lys-mdh2-variant
  - lys-mdh2-variant-id
  - lys-mdh2-orientation
  - lys-mdh2-direction
  - lys-mdh2-link
  - lys-mdh2-chem
  - lys-mdh2-dense
  - lys-mdh2-ab-deletion
  - lys-mdh2-ab-gfp
  - lys-mdh2-backgrounds
  - lys-mdh2-plasmids
  - lys-mdh2-reciprocal
  - lys-mdh2-schematic
  - lys-mdh2-sequence
  - lys-mdh2-contacts
  - lys-mdh2-glucose
  - lys14-response-homocitrate
  - lys14-response-transport
  - lys14-response-supply
  - lys14-response-supply-pools
  - lys14-response-hcs
  - lys14-response-background
  - lys14-response-pools
  - lys14-response-lys1
  - lys14-response-driver
  - lys14-response-lys12-induction
  - lys14-response-lys1-induction
  - lys14-response-lys12-loss
  - lys14-response-lys1-loss
  - lys14-check-ctp1
  - lys14-check-fifteen
  - lys14-check-twenty
  - lys14-check-genotype
  - lys4-iron-matrix
  - lys4-iron-myc
  - lys4-iron-protect
  - lys4-iron-activity
  - lys4-iron-growth
  - lys4-iron-aco55
  - lys4-iron-matrix-fraction
  - lys4-iron-replaced
  - lysine-malate-model
  - lysine-malate-condition
  - lysine-malate-redox
  - lysine-malate-15589
  - lysine-malate-57540
  - lysine-malate-16452
  - lysine-malate-57945
  - lysine-malate-15378
  - lysine-malate-enzyme
  - lysine-malate-activity
  - lysine-malate-pool
  - lysine-malate-channels
  - lysine-malate-isoform
  - lysine-malate-degrade
  - lysine-malate-phosphorylation
  - lysine-malate-kinetics
  - lysine-malate-proline
  - lysine-malate-tag
  - lysine-malate-chase
  - lysine-malate-report
  - lysine-malate-recount
  - lysine-malate-compare
  - lysine-malate-other
  - lysine-malate-limits
  - lysine-malate-steady
  - lysine-malate-inputs
  - lysine-malate-ratios
  - lysine-malate-plot
  - lysine-malate-initial
  - lysine-malate-method
  - gkat-mitochondria
  - gkat-peaks
  - gkat-interpretation
  - gkat-method
  - gkat-donor
  - gkat-separation
  - gkat-reverse
  - gkat-acceptor
  - gkat-glutamate
  - gkat-product
  - gkat-comparison
  - gkat-kinetics
  - gkat-identity
  - gkat-growth
  - gkat-proposal
  - gkat-coelution
  - gkat-units
  - lys-matrix-alpha
  - lys-matrix-mating
  - lys-matrix-gfp
  - lys-matrix-diploid
  - lys-matrix-score
  - lys-matrix-sensitivity
  - lys-matrix-preimport
  - lys-matrix-deletion
  - lys-matrix-nuclear
  - lys-matrix-positions
  - lys-matrix-LYS12-blue
  - lys-matrix-LYS21-blue
  - lys-matrix-LYS20-blue
  - lys-matrix-ARO8-blue
  - lys-matrix-ACO2-blue
  - lys-matrix-ACO1-blue
  - lys-matrix-LYS9-blue
  - lys-matrix-BNA3-blue
  - lys-matrix-LYS12-score
  - lys-matrix-ACO2-score
  - lys-matrix-ACO1-score
  - lys-matrix-ODC1-score
  - lys-matrix-BNA3-score
  - lys-matrix-IBA57-score
  - lys-matrix-ISA1-score
  - lys-matrix-ISA2-score
  - lys-matrix-retest
  - lys-matrix-separation
  - lys-matrix-GPD1-blue
  - lys-matrix-MDH3-score
  - lys-matrix-counts
  - lys-matrix-blank
  - lys-matrix-alias
  - lys-matrix-subset
  - lys-matrix-overlap
  - lys-shuttle-identity11
  - lys-shuttle-identity25
  - lys-shuttle-membrane
  - lys-shuttle-spots
  - lys-shuttle-fraction
  - lys-shuttle-gradient
  - lys-shuttle-pore
  - lys-shuttle-radius
  - lys-shuttle-malate
  - lys-shuttle-oxaloacetate
  - lys-shuttle-diagram
  - lys-shuttle-isozyme
  - lys-shuttle-indirect
  - lys-shuttle-background
  - lys-shuttle-residual
  - lys-shuttle-bypass
  - lys-shuttle-reporter
  - lys-shuttle-contrast
  - gpdcycle-id
  - gpdcycle-purify
  - gpdcycle-rate
  - gpdcycle-coenzyme
  - gpdcycle-dosage
  - gpdcycle-antibody
  - gpdcycle-kinetics
  - gpdcycle-extract
  - gpdcycle-rescue
  - gpdcycle-preseq
  - gpdcycle-cyto
  - gpdcycle-membrane
  - gpdcycle-apex
  - gpdcycle-split
  - gpdcycle-equation
  - gpdcycle-gterm
  - gpdcycle-dterm
  - gpdcycle-perox
  - gpdcycle-oxid
  - gpdcycle-exit
  - gpdcycle-entry
  - gpdcycle-table
  - gpdcycle-acetoin
  - lys-yhm2-protein
  - lys-yhm2-term
  - lys-yhm2-inner
  - lys-yhm2-fraction
  - lys-yhm2-tag
  - lys-yhm2-panel
  - lys-yhm2-efflux
  - lys-yhm2-uni
  - lys-yhm2-kin
  - lys-yhm2-extract
  - lys-yhm2-pools
  - lys-yhm2-shuttle
  - lys-yhm2-genetics
  - lys-yhm2-export
  - lys-yhm2-rna
  - lys-yhm2-alternative
  - lys-yhm2-figure2
  - lys-yhm2-pool3
  - lys-yhm2-pool9
  - lys-yhm2-figure12
  - lys-yhm2-osmo7
  - lys-yhm2-osmo8
  - lys-yhm2-carbon
  - lys-yhm2-exchange
  - lys-yhm2-gdh
  - lys-aro8-form
  - lys-aro8-first
  - lys-aro8-last
  - lys-aro8-sum
  - lys-aro8-plp
  - lys-aro8-donors
  - lys-aro8-geometry
  - lys-aro8-state
  - lys-aro8-buffer
  - lys-aro8-donor
  - lys-aro8-spectrum
  - lys-aro8-dist
  - lys-aro8-anchor
  - lys-aro8-tag
  - lys-aro8-tracer
  - lys-aro8-tetrad
  - lys-aro8-reverse
  - lys-aro8-plane
  - lys-sym1-lys
  - lys-sym1-growth
  - lys-sym1-control
  - lys-sym1-aaa
  - lys-sym1-intermediates
  - lys-sym1-sac
  - lys-sym1-method-link
  - lys-sym1-method-mixture
  - lys-sym1-method-supernatant
  - lys1-fusion-model
  - lys1-fusion-localization
  - lys1-fusion-rescue
  - lys1-fusion-background
  - lys1-fusion-integration
  - lys1-fusion-cen
  - lys1-fusion-constructs
  - lys1-fusion-strains
  - lys-apex-matrix
  - lys-apex-filter
  - lys-apex-missed
  - lys-apex-chrom
  - lys-apex-nuc
  - lys-apex-series
  - lys-apex-synth
  - lys-apex-aco
  - lys-apex-lys12
  - lys-apex-lys4
  - lys-apex-aro8
  - lys-apex-lys9
  - lys-apex-pair
  - lys-apex-lys1
  - lys-citrate-protein
  - lys-citrate-blot
  - lys-citrate-tracer
  - lys-citrate-competition
  - lys-citrate-rates
  - lys-citrate-sucrose
  - lys-citrate-second
  - lys-citrate-background
  - lys-citrate-yph
  - lys-citrate-plate
  - lys-citrate-w303
  - lys-citrate-strains
  - lys-citrate-rescue
  - lys-citrate-identity
  - lys-storage-yid
  - lys-storage-vid
  - lys-storage-membrane
  - lys-storage-transport
  - lys-storage-import
  - lys-storage-export
  - lys-storage-strain
  - lys-storage-pool
  - lys-storage-fraction
  - lys-storage-label
  - lys-storage-acid
  - lys-storage-vtag
  - lys-storage-rescue
  - lys-storage-ytag
  - lys-storage-rna
  - lys-storage-stock
  - lys-storage-growth
  - lys-storage-switch
  - lys-storage-proxy
  - lys-storage-data
  - lys-storage-model
  - lys-storage-reverse
  - lys-homocitrate-cleavage
  - lys-homocitrate-product
  - lys-homocitrate-inhibition
  - lys-homocitrate-metal
  - lys-homocitrate-isotope
  - lys-homocitrate-hydrolysis
  - lys-homocitrate-binding
  - lys-homocitrate-culture
  - lys-homocitrate-channels
  - lys-homocitrate-parents
  - lys-homocitrate-pools
  - lys-homocitrate-nucleus
  - lys-homocitrate-balance
  - lys-homocitrate-exchange
  - lys-homocitrate-mito
  - lys-homocitrate-dehydration
  - lys-homocitrate-hydration
  - lys-homocitrate-oxidation
  - lys-homocitrate-carrier
  - lysine-nmr-nmr
  - lysine-nmr-carbon
  - lysine-nmr-ambiguity
  - lysine-nmr-paired
  - lysine-nmr-boundary
  - lysine-nmr-exchange
  - lysine-nmr-ref
  - lysine-nmr-mut
  - lysine-nmr-map
  - lysine-nmr-high
  - lysine-nmr-leu
  - lysine-nmr-fusion
  - lysine-nmr-image
  - lys1-dinucleotide-oxidant
  - lys1-dinucleotide-locus
  - lys1-dinucleotide-old
  - lys1-dinucleotide-comparison
  - lys1-dinucleotide-construct
  - lys1-dinucleotide-rate
  - lys1-dinucleotide-reduced
  - gpd-control-coid
  - gpd-control-kid
  - gpd-control-sites
  - gpd-control-series
  - gpd-control-fraction
  - gpd-control-puncta
  - gpd-control-relative
  - gpd-control-complex
  - gpd-control-hybrid
  - gpd-control-receptor
  - gpd-control-double
  - gpd-control-loading
  - gpd-control-salt
  - gpd-control-purify
  - gpd-control-phosphate
  - gpd-control-activity
  - gpd-control-cell
  - gpd-control-lys
  - gpd-control-plasmids
  - gpd-control-rows
  - gpd-control-panel
  - gpd-control-thesis
  normalization_reason: The assays support reaction direction and substrate use. The
    open finding still concerns metabolite movement between compartments in living
    yeast.
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T172753Z-lysine-yeast-causal-graph
    finding_id: compartment-transport-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-lysine-primary-followup
    finding_id: compartment-transport-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-lysine-yeast-odc-counterexchange
    finding_id: compartment-transport-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-yeast-homocitrate-activity-location-scope
    finding_id: compartment-transport-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261217T214119Z-yeast-lysine-saccharopine-coupling
    finding_id: compartment-transport-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261218T012138Z-yeast-aminoadipate-assay-direction
    finding_id: compartment-transport-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261219T152806Z-yeast-lysine-compartments-and-forward-transamination
    finding_id: compartment-transport-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261220T103054Z-yeast-lysine-import-and-peroxisomal-redox
    finding_id: compartment-transport-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T082346Z-yeast-lysine-compartment-evidence-and-transfer-gaps
    finding_id: compartment-transport-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T101038Z-yeast-lys12-matrix-evidence
    finding_id: compartment-transport-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T110501Z-yeast-lys1-redox
    finding_id: compartment-transport-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T123831Z-yeast-lys14-feedback
    finding_id: compartment-transport-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T141030Z-yeast-lysine-carbon
    finding_id: compartment-transport-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T152949Z-yeast-lysine-mdh2
    finding_id: compartment-transport-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T183922Z-yeast-lysine-lys14-response
    finding_id: compartment-transport-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T225736Z-yeast-lys4-iron-and-activity
    finding_id: compartment-transport-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T011542Z-yeast-lysine-malate
    finding_id: compartment-transport-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T034634Z-yeast-aminoadipate-inhibition
    finding_id: compartment-transport-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T044820Z-yeast-lysine-matrix-reporters
    finding_id: compartment-transport-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T073220Z-yeast-lysine-peroxisomal-channels
    finding_id: compartment-transport-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T103200Z-yeast-lysine-gpd
    finding_id: compartment-transport-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T122705Z-yeast-lysine-yhm2
    finding_id: compartment-transport-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T155838Z-yeast-lysine-aro8
    finding_id: compartment-transport-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T233222Z-yeast-sym1-lysine
    finding_id: compartment-transport-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T023414Z-yeast-lys1-cytosolic-function
    finding_id: compartment-transport-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T040252Z-yeast-lysine-matrix-access
    finding_id: compartment-transport-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T051158Z-yeast-lysine-citrate
    finding_id: compartment-transport-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T132703Z-yeast-lysine-saccharopine
    finding_id: compartment-transport-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T154452Z-yeast-lysine-homocitrate
    finding_id: compartment-transport-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T171647Z-yeast-lysine-nmr
    finding_id: compartment-transport-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T000923Z-yeast-lys1-dinucleotide
    finding_id: compartment-transport-gaps
  disposition_reason: The targeting and kinase data establish separate controls on
    Gpd1. They do not trace NAD to Lys1. The carrier plasmids clarify which constructs
    existed but leave the glucose rescue strain uncertain. Delivery of homocitrate
    and saccharopine, the exchange partner and direction for 2-oxoadipate and the
    site of forward transamination also remain unresolved.
actions:
- action_id: resolve-compartment-transfers
  description: Look for direct yeast measurements of homocitrate delivery, 2-oxoadipate
    exchange and the compartment of forward transamination. For the terminal step,
    determine whether evidence follows saccharopine into peroxisomes or links a particular
    dehydrogenase to the NAD used by Lys1. Preserve the ambiguity in the DhPMP47 strain
    assignment unless the authors document the actual genotype.
  finding_ids:
  - compartment-transport-gaps
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-lysine-biosynthesis-iv.yaml
    role: maintained pathway record
  acceptance_checks:
  - Preserve tag, promoter, strain, assay direction and inferred annotation scope.
  - Support each new transfer with an inspected primary or traceable structured assertion;
    shared chemical identity alone is insufficient.
  - Save supported changes through native history, run required gates, inspect generated
    projections and persist a successor scientific assessment.
limitations:
- The historical fractions lack sequence assignments. The three preparations assayed
  with aminoadipate have named yeast open reading frames but their exact sequences,
  tag positions and expression host strains remain unspecified.
- The tagged-protein assay measures glutamate production. The SGD direct-assay annotations
  refer to that study. The separate forward comparison follows labeled 2-oxoglutarate
  formation in desalted extracts. Neither assay quantifies Aro8 flux in S288C.
- The trapping study detected a derivative indirectly. The separate Lys2 fragment
  study was inspected through its indexed abstract. Neither result establishes donor
  exclusivity for full-length Lys2.
- The tagged synthase abstracts do not establish the isoform for every preparation.
  Metal sensitivity and inferred cofactor annotations cannot establish a physiological
  metal requirement. The Lys12 paper disagrees internally on the position of a substitution.
- An apo Lys9 model provides no substrate pose. The Lys1 C205S complex contains NADH
  and saccharopine, and its variant rates measure saccharopine synthesis. These observations
  do not measure peroxisomal lysine production.
- Reporter targeting varies with tag position and growth condition. A change in a
  pool or a redox rescue cannot identify the membrane crossed by a metabolite. The
  triple carrier phenotype, mitochondrial fractions and proteoliposome assays each
  cover different questions.
- The contact study reports three experiments in the Figure 4 legend. The 4F and 4G
  sheets have six replicate labels. The means use all 30 values per group. The number
  of independent cultures is uncertain. The binding partners and any metabolites crossing
  this interface remain unidentified.
- The two dehydrogenases can each balance the NAD, NADH and proton terms of Lys1 cleavage.
  This calculation and the cellular rescue phenotypes do not establish rates, a shared
  cofactor pool or transfer between enzyme molecules.
- The binding measurements use fluorescent probes with nine native residues. GFP with
  a native ten-residue tail, a full-length tagged protein and a peptide are distinct
  constructs. The competition and receptor substitution studies give separate affinity
  estimates.
- The acetate deletion comparisons and the glucose and oleate copy estimates have
  different baselines. The Pex7 protein comparison includes an imputed value. The
  Mdh3 purification and Gpd1 enzyme reports are used at indexed abstract scope.
- The mapping study measured recovery after disruption. Nuclear release can inflate
  a cytosolic fraction. Sedimenting complexes can reduce it. The fraction, classifier
  score and reference label answer different questions. Some proteins were training
  markers.
- The mitochondrial network reused earlier compartment assignments and predictions.
  The two Aco1 pairs pass the co-fractionation threshold. Their validation flags reflect
  STRING annotations. The data do not trace a substrate or demonstrate direct contact.
- The soluble matrix flag for Mdh3 is difficult to interpret given depletion during
  mitochondrial purification and its peroxisomal evidence. The retracted report flagged
  by the Lys1 reference entry was excluded.
- The reporter experiments used MR6 and W303 derivatives. The S288C mappings establish
  reference identities. Neither series measures pathway flux in S288C. Only the MR6
  contrasts are reported here as fitted estimates. The second wild-type comparison
  is descriptive.
- The submitted MaxQuant tables were checked without reprocessing spectra. The software
  versions differ between the article and archive. The transformation from search
  intensities to workbook values was not reconstructed. Matching, peptide identifications,
  LFQ intensities and normalized signals convey different information. NA does not
  establish absence. Only one MR6 intermembrane space value is available for Bna3.
  Its reported estimate cannot be reconstructed by simply subtracting the available
  log means.
- CBORG services were unavailable. This self-review used the previously checked evidence,
  archived primary figures, article and supplement files, and a separate carrier study.
  No independent scientific review or author contact occurred.
- Doubling times and the complemented metabolite ratio are approximate readings from
  the original plots. The published values for the four genotypes come from the Results.
  The doubling-time caption gives a sample size of three. The ratio panel has a separate
  legend without this sample size.
- The 2023 growth assay used S. cerevisiae hosts. The D. hansenii proteins are experimental
  complements. Two rows in the left panel carry the same wild-type label. The strain
  table gives different genotype detail for two plasmids. The picture cannot identify
  which of those entries corresponds to the spot test.
- The oocyte screen included Yhm2 and omitted both Odc carriers. Its substrate mixture
  differed from those used in reconstitution. A compound omitted from the defined
  mixture has no positive or negative result from that comparison.
- The cellular pool estimate does not distinguish cytosol, nucleus and peroxisome.
  The two activity tables in the 1988 report use different time units. The within-table
  effects do not require converting one table to the other.
- The GFP localization, LexA activation and GST binding experiments tested different
  constructs. The 1998 article gives two adjacent starting residues for the short
  GST fusion. The binding assay does not show that Lys14 directly binds aminoadipate
  semialdehyde.
- The reporter comparison for LYS20, LYS21, LYS2 and LYS4 used different lysine supplements
  for the two genotypes. The LYS2 reporter signal and a later negative motif search
  leave native regulation provisional.
- The glucose results come from a reanalysis of a PEX12 disruption experiment. The
  reported LYS9 ratios are 5.06 and 5.04 in Tables 1 and 2. The PEX3 comparison used
  a different strain background and carbon source. Nonsignificant results do not establish
  equivalent expression.
- The 2026 report includes Lys14 in a general statement about RNA and protein levels.
  The underlying 2025 tables have LYS14 RNA data only. The protein group containing
  YDR034C-D is a distinct genomic feature.
- The lys9 derepression phenotype prompted an early repressor hypothesis. Loss of
  the structural enzyme can also change its substrate pool. The activity measurements
  cannot establish a second direct regulatory function for Lys9.
- The 2018 proteome comparison varied arginine and lysine together. Its W303 table
  supports six named protein decreases. Aco2 could be confirmed only in the BY4741
  table. None of these abundance measurements assigns a native Lys14 binding site.
- The 1984 mutant grouping, 1987 lys9 comparisons, 1994 LexA experiment and 2000 GFP
  study use indexed abstracts. The 2002 source digest covers selected publisher passages
  and table rows. Only the statements available in those sources were assessed.
- The 2001 digest identifies four extracted rows of publisher Table 3. The authors
  interpret the lysine estimate in light of earlier localization results. A compartment
  label in a model does not establish a transport route.
- The 2003 zero-acetate column reuses the earlier glucose data. The reported 4.3%
  mitochondrial comparison and the 4.4% obtained from the displayed glutamate values
  both average three carbons.
- The 2017 model omits a separate nuclear pool and combines multiple reactions. Its
  Table 2 distinguishes a cytosolic annotation for Lys20 from uncertainty for Lys21.
  The two computational predictions for each protein are separate from the curated
  column.
- Match R130 and R131 in mmc6.xlsx with R132 and R133 in mmc5.xlsx by the chemical
  equations. Neither the fitted fractions nor the lysine distributions quantify isoform
  use or homocitrate transfer.
- The gradient with untagged Mdh2 used oleate induction. The lysine growth and metabolite
  comparisons used glucose. Detecting a reporter in glucose does not quantify native
  Mdh2 in those mutants.
- The Mdh3 tag comparison also changes promoter, and induction changes the carbon
  source. The two-hybrid controls support association without establishing the stoichiometry
  of an imported complex.
- Figure S2 and Methods label Mdh2–GFP. The opening legend names GFP–Mdh2. Keep the
  terminus uncertain. Panel B counts Mdh3 puncta with Mdh2 signal, with 100 puncta
  per repeat and two repeats per strain. Some overlap remains with the redirected
  construct.
- Table S3 describes H187A as inactive. Neither the targeting assay nor the structure
  containing histidine measures the turnover of this variant. No activity value can
  be assigned from either source.
- The two early studies on Mdh2 purification and Mdh3 targeting were checked at abstract
  level. The later antibody, fractionation and reporter controls carry the localization
  assignments.
- The Rhea entry specifies a chemical direction. The proposal for NAD recycling during
  fatty acid oxidation does not establish the direction or rate of Mdh2 flux during
  lysine synthesis.
- SMY2083 is an inducible strain. The measured quantity is RNA. The time course does
  not establish Lys14 abundance, binding to a particular site or the absence of intermediate
  regulators. The earlier reporter comparisons remain informative at construct scope.
- The signal in the workbook for LYS5 is zero at every point. The authors set filtered
  series to zero. The individual sample/reference ratios vary. Neither representation
  warrants a conclusion that Lys14 cannot affect LYS5.
- The BY4742 reference genotype includes lys2delta0. The LYS2 probe in that experiment
  was excluded as evidence for native LYS2 regulation. The independent induction comparison
  in SMY2083 and the Lys2 activity measurement in BY4741 were retained.
- The final deletion contrasts and the deposited sample ratios are different quantities.
  The two arrays support direction checks after the dye swap. They are not additional
  experiments beyond the final matrix. The deletion study was checked through its
  abstract, original GEO data, platform and protocols.
- The inducer time series, the BY4742 deletion study and the BY4741 enzyme assays
  used different strains and media. The positive LYS20 contrasts in both expression
  studies do not establish a constitutive sign of regulation.
- The lys20 deletion was excluded from the fit for the elasticity of 2-oxoglutarate
  supply. The control coefficient is for a group of reactions. Assigning it to Odc1
  or to Lys20 would overstate the experiment.
- Iron-55 incorporation indicates iron loading. It cannot count the iron atoms in
  each Lys4 cluster or show a direct transfer from Iba57, Isa1 or Isa2. Oxidation
  changes the aconitase species detected by spectroscopy.
- The Iba57 depletion and deletion phenotypes differ in protein abundance and mitochondrial
  DNA maintenance. The two glucose contrasts have different baselines. Bar heights
  are approximate.
- The 2017 correction replaces the Lys4-HA and Isa2 controls in Figure 3E. Visible
  bands do not establish identical protein amounts. The 2004 abstract supports a matrix
  assignment without resolving transport.
- Figure 1A on page 2 of PMID 43182557 pairs Mdh3 with Mdh1. Both the introduction
  and the repeated description on page 9 name Mdh2. The paired reaction here follows
  Figure 1B of PMID 28928432. Oleate oxidation in deletion strains cannot resolve
  the isozyme or demonstrate dicarboxylate movement during lysine synthesis.
- Dataset S2 contains processed intensities. The methods describe replacement of missing
  values. The workbook does not indicate which of the selected values, if any, were
  replaced. The three-value log₂ means yield 5.58-fold for Mdh2. The authors report
  approximately 5.7-fold.
- The recovery cultures received rich glucose medium. The separate lysine comparison
  used glucose without added lysine. Relative changes within proteins do not compare
  absolute enzyme amounts or measure compartment-specific catalysis.
- The 1992, 1994 and 2003 studies were assessed from their abstracts. The tagged reporters
  in the 2017 chase and the endogenous protein groups in the 2020 proteome require
  separate interpretation. The S12D result distinguishes inactivation from loss of
  protein.
- Whole yeast and disrupted mitochondrial preparations used different chromatographic
  conditions. Peak position supports a qualitative comparison. Neither the amount
  recovered nor the coeluting activities identify the protein or measure mitochondrial
  flux.
- The commercial yeast preparation and the F₂ growth experiments are distinct from
  the aro8-2 and tagged protein studies. The evidence does not assign fraction I or
  II to Aro8, Bna3 or YER152C.
- Several exponents in the October article are damaged in the text extraction. The
  record reports the high 2-oxoadipate effect qualitatively. The 2-oxoglutarate concentrations
  are explicit in the text. Neither assay establishes physiological inhibition in
  yeast.
- The authors interpreted the inhibition as approximately noncompetitive. Their suggestion
  that 2-oxoglutarate contributes to weak reverse activity in fraction I remains a
  hypothesis. No binding site or intracellular feedback loop was established.
- The institutional lookup provided metadata for the October paper. The public article
  text supplied the evidence. The June chromatograms were checked separately. Metadata
  alone for other transaminase papers was insufficient to assign a yeast protein to
  either fraction.
- The Lys20 internal deletion preserves the adjacent nuclear targeting sequence. The
  earlier deletion of the last ten residues and the export signal fusion altered targeting.
  Growth rescue under these conditions cannot assign flux to a compartment or quantify
  residual enzyme activity.
- The study used separate strains for lysine prototrophy and DNA damage sensitivity.
  The reference sequence confirms the residue coordinates only. The growth and immunofluorescence
  panels do not verify the full plasmid sequence.
- The mitochondrial omega screen has no individual validation result for the eight
  enzyme fusions discussed here. Table S2 includes white as well as blue colonies.
  Neither the older GFP intensity nor a blank score provides a complementation result.
- The split-GFP table covers a selection of strains. The additional comparison column
  points back to the earlier study. The fluorescence scores are normalized measurements
  from the workbook. No raw image intensities were reconstructed.
- Matrix exposure of a tagged end can be transient. The Odc1 and Mdh3 measurements
  below threshold do not exclude mitochondrial protein or establish orientation. The
  Iba57 score under DTT alone cannot establish a change in import.
- The separate positive Gpd1 result in the earlier screen has no paired validation
  or quantitative row in the second screen. It gives no evidence for a mitochondrial
  supply of NAD to Lys1. The record retains the conditional evidence for peroxisomal
  and cytosolic roles.
- Carbonate released the two protein A fusions from the membrane fraction. Neither
  this extraction nor colocalization determines how a conducting pore assembles. The
  conductance report gives ionic measurements for Pex11 only.
- The diagrams show malate export and oxaloacetate return. They do not identify a
  transporter, prove obligatory antiport or measure transport during lysine synthesis.
  The two summary links describe the same flux proposed in the explicit steps.
- Figure 1A of van Roermund et al. labels the external enzyme Mdh1p. The Discussion
  names Mdh2p, consistent with the earlier cycle. Direction in the graph follows the
  proposed NAD regeneration cycle.
- The oxidation experiment used oleate. The targeted reporter experiment used palmitate
  and measured carnitine esters. Four technical replicates do not establish biological
  variability or every pairwise difference. Peroxisome morphology could influence
  both readouts.
- Rescue of fatty acid oxidation by the D. hansenii carrier is a bypass. It leaves
  the native solutes and the role of Pex25 uncertain. It cannot resolve the strain
  discrepancy in the separate lysine growth study.
- The 1992 enzyme came from salt-stressed H44-3D yeast. GPD1 dosage and antibody recognition
  support the later Gpd1 attribution. An unresolved contribution from another enzyme
  limits interpretation of the weak oxidation activity.
- The historical GPD2 clone differs in stated length and chromosome from YOL059W.
  The current 440-residue reference matches the profiling workbook, but the initiator
  is uncertain. A sufficient targeting sequence does not establish the start used
  in every native molecule.
- The Gpd2 kinetics describe reduction in a desalted extract. Cytosolic recovery,
  matrix proximity and membrane fractionation do not identify the direction of the
  reaction in either cellular pool.
- The Gpd1 alpha fusion gave a blue colony with matrix-targeted omega. The fragments
  could meet before import. This is a reporter-specific prediction. The blank Gpd2
  field cannot exclude a mitochondrial pool.
- The Valadi evidence used here is the author abstract. Respiratory growth rescue
  and the anaerobic acetoin experiment address redox demand in different genetic backgrounds.
  Neither experiment traced movement of the two phosphorylated metabolites.
- The transport terms describe a glycerol phosphate activity and a broader triose
  phosphate activity. The shuttle diagram supplies dihydroxyacetone phosphate and
  the directions. It cannot identify a pore, demonstrate coupled exchange or assign
  a rate to either crossing.
- The GO definition spells 2-oxoglutarate inconsistently. Its preferred name, the
  yeast entry and the primary experiment agree on the substrate. The assay orientation
  follows citrate uptake in Figure 1.
- The C-terminal hexahistidine construct was purified from yeast. The separate mitochondrial
  extract comparison includes other carriers. Neither preparation fixes the net direction
  in a cell.
- The two growth studies and the early inner membrane study were assessed at abstract
  scope. Individual carrier complementation in the nitrogen comparison cannot be transferred
  to the lysine-prototrophic comparison.
- The low 2-oxoadipate signal with external citrate limits a specific pairing. It
  cannot exclude another partner, different gradients or different conditions. No
  homocitrate flux was measured.
- The peroxide, salt and glucose experiments use different media, backgrounds and
  endpoints. The proposed redox shuttle imports 2-oxoglutarate, opposite to the supply
  predictions for Lys20 and Lys21.
- The 2018 abstract describes 2-oxoglutarate self-exchange, growth without glutamate
  and GDH expression. Its nonfermentable carbon comparison cannot settle which metabolite
  crosses the membrane for lysine synthesis on glucose.
- The 4JE5 model retains an N-terminal GHM extension. Both Lys305 conformers in chain
  B were included. Distances describe the deposited model and cannot establish a catalytic
  time sequence or alternating activity in the dimer.
- HEPES occupies the proposed acceptor pocket. Aro8 bound to 2-oxoadipate was not
  observed in this structure. The authors could not assign a unique cofactor state
  to chain A.
- Only the indexed abstract of PMID 21982920 was used. The spectral change with 2-oxoadipate
  does not identify the amino donor or demonstrate formation of a particular cofactor
  intermediate.
- The formal ChEBI species balance the two steps. They do not resolve active-site
  protonation, imply cofactor release or represent the complete protein adduct.
- The forward carbon tracer cannot quantify nitrogen delivery by individual donors.
  The fraction assays lack gene assignments and the tagged reverse assay does not
  establish the physiological direction.
- The cytoplasmic means use all three reported entries per strain, including the single
  zero for wild-type saccharopine. The three zeros for wild-type 2-aminoadipate correspond
  to a nondetection in Figure 4. The mitochondrial NA entries have no numerical interpretation
  here.
- The four intermediate supplements did not restore the parental dilution series.
  Their uptake was unmeasured. Mutant growth is visible with added lysine in Figure
  S1, although it remains weaker than parental growth. The statement about failure
  to rescue in Results 3.2 cannot establish an absence of growth with lysine.
- The cited methods establish how the authors defined cytoplasm. They do not quantify
  peroxisome recovery, confirm fraction purity in the Sym1 samples or place either
  enzyme at the site of turnover.
- The single-copy fusion used the TDH3 promoter. Integration excludes a need for a
  centromeric plasmid in the wild-type control. It does not show the activity or expression
  level of unmodified Lys1.
- I read the plate controls qualitatively. The figure gives construct names. Tables
  S7 and S8 support their identities, but the plates do not show strain numbers, specific
  activity or metabolite concentrations.
- The Figure S8 fluorescence control used pdr5Δ cells. I did not use it to compare
  expression across the complementation plates. The mutation and PDB discrepancies
  concern separate analyses. I limited the inference to the wild-type coding sequence
  fused to GFP.
- The 2023 paper cites earlier work for cytosolic localization. The GFP images and
  mCherry rescue come from other studies. No experiment here directly measured compartment-specific
  saccharopine cleavage or traced its transfer from Lys9.
- The RJY5156, RJY5157 and RJY5158 strains carry lys2 and received lysine for isotope
  labeling. They cannot establish unperturbed lysine synthesis in S288C. The probes
  targeted compartments. They did not tag each pathway enzyme.
- The R16 matrix filter missed seven quantified positive controls. Lys4 has no quantitative
  ratios. Neither a failed cutoff nor an unavailable value excludes a matrix pool.
  The split reporter and APEX2 results concern different constructs and backgrounds.
- R11–R14 peptide counts and R16 and R18 isotope ratios are separate observations.
  The two cytosolic runs differed in peptide recovery. I did not convert counts or
  normalized ratios into compartment fractions or relative catalytic rates.
- The R18 control count depends on ratio availability. GAL11 lacks M/L. Thirteen FP-A
  or FP-B groups passed, and the two synthases already belonged to the positive set.
  I retained the reported calls and used Htb1 proximity alongside independent localization
  data.
- The W303-1A article and dissertation report a comparison without showing the double-mutant
  data. The displayed plate and strain lists concern single-deletion complementation.
  I cannot infer a quantitative growth bound or the exact lysine content of the unshown
  comparison.
- The yeast alignment matches 314 residues of Q04013. That agreement does not sequence
  the W303-1A clone. The purified transport assays on the Aspergillus homologs are
  separate from the yeast complementation experiment.
- The organelle gradients used different yeast strains. UTL-7A showed some marker
  overlap. The BJ1991 pox1 deletion preparation showed separation on Accudenz. These
  experiments do not identify the orientation of the carrier or rule out a small second
  pool.
- The reported maximal rates group two internal substrates for each tracer. Competition
  for citrate self-exchange gives no estimate of net lysine-pathway flux. The lys2-801
  and lys2Δ0 experiments cannot establish lysine independence.
- The Σ1278b series and the BY4742 labeling series use different strains and media.
  The vacuolar percentages belong to their respective experiments. They cannot correct
  metabolite ratios measured in redox or peroxisome mutants from other studies.
- Radiolabel partition includes derivatives. Figure 2E shows different total signals
  after dose adjustment. Bafilomycin and the vph1 deletion perturb vacuolar function.
  These comparisons cannot determine proton stoichiometry or assign a single physiological
  direction to Ypq1.
- The GFP tag interferes with Vsb1 function. The variant pool measurements used untagged
  proteins. Partial redistribution of Ypq1-GFP in starving lys2Δ cells limits extrapolation
  of its location across time.
- The isotope control lacks LYS2 and ARG4. This strain uses supplied lysine throughout.
  The measured light fractions are distinct from fitted export rates. The simple and
  detailed estimates come from the same experiment. Neither follows lysine synthesized
  by Lys1.
- The earlier LYS9 RNA response does not establish direct transcriptional control
  by Ypq1, local Lys9 activity or passage of saccharopine across a membrane.
- The X2180 product and inhibition results and the zinc and isotope experiments were
  available as indexed abstracts. They give no isozyme-specific metal occupancy in
  living yeast. The proposed hydrolysis sequence remains an interpretation.
- The CEN.PK113-7D experiment measured amino acid fragments. Assigning each C1 signal
  to a particular acetyl-CoA pool assumes a synthesis site. The two pools were not
  isolated.
- The table and prose disagree slightly on singly labeled lysine. Daughter fractions
  are normalized within each parent mass. Overall enrichment requires additional weights
  for those masses.
- The nuclear product balance applies to a steady-state model with no outlet for s_0835.
  A missing transport or consumption reaction could change it. No conclusion about
  absence of nuclear activity in cells follows.
- The model name for r_0027 conflicts with its substrate. The r_0027 and r_0542 gene
  rules cannot replace the yeast assays that distinguish aconitase from Lys4. The
  two releases share the same assignments.
- The reversible Odc1 or Odc2 row cannot select a physiological direction. It does
  not establish transport by Yhm2, the site of forward transamination or access of
  Lys1 to saccharopine and NAD.
- The NMR fragment fractions measure intact carbon bonds. The acetyl assignments in
  Figure 2B and the text on p. 2467 differ. The ratio equations cannot resolve transfer
  between pools with indistinguishable labeling.
- The bounds assume the published atom map, a common 2-oxoglutarate source for the
  subtractions and retention of the assigned carbons. Carbon rearrangement or selective
  use of different precursor pools could change the comparison.
- The rounding calculation covers only the printed precision. It gives no experimental
  confidence interval. A nonpositive lower bound does not establish equal labeling.
- Acetate supplied 4% of feed carbon in the reference and 5% in the deletion experiment.
  The different feeds prevent attributing the larger gap to loss of Mae1 alone. Glucose-only
  NMR and acetate labeling also measure different quantities.
- Only the indexed abstract was available for the short Leu4 protein. Expression from
  a strong promoter and imaging of tagged proteins in other strains cannot apportion
  native leucine synthesis in the tracer cultures.
- Only the indexed abstracts were available for PMID 17542618 and PMID 17223709. They
  support the reported alternative substrate and proposed proton transfers. I could
  not verify the constructs or compare forward rates in those papers.
- The cofactor in a particular organelle cannot be identified from an in vitro activity,
  a whole-cell metabolite ratio or a balanced equation. The NADP activity has no asserted
  compartment, cofactor supply route or physiological pathway membership.
- The 2011 reverse assays used two separate variants on a C205S background. Fold changes
  in the abstract differ from the results. Table 2 reports kinetic parameters, which
  do not by themselves measure binding equilibria.
- Figure 2B compares pooled fractions to matched wild type. The percentages are approximate
  readings from the image. They cannot quantify the proportion of cellular Gpd1 inside
  peroxisomes.
- The targeting experiment changed two serines and used a mixed organelle pellet.
  The pellet lane represented ten times as many cells as the soluble lane. Neither
  the images nor the blots isolate a Ser24 effect.
- The purified kinase experiment cannot establish how strongly Ypk1 inhibits Gpd1
  inside peroxisomes. The authors report residual phosphorylation after deleting YPK1
  alone without showing those data.
- The earlier thesis cannot identify the strain used in the 2023 growth panel. The
  promoter and plasmid lists still allow more than one construct. That panel does
  not measure cofactor transfer.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261231T000923Z-yeast-lys1-dinucleotide
  relationship: Reassesses cofactor supply and the open compartment finding in light
    of targeting, kinase and carrier experiments.
notes:
- I rechecked the 20 mappings, preserved the prior observations and their access dates,
  and compared the full native graph with its public projections. The detailed Aro8
  mechanism is unchanged.
- The shared catalog lookup was inconclusive for the 2010 localization paper and the
  thesis. For these two sources the digests identify observations taken from the public
  text and figure legends. The Pex21 image and the published carrier supplement have
  separate file digests.
```
