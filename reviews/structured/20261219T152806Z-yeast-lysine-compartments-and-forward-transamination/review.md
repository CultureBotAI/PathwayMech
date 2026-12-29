# Scientific successor review of L-lysine biosynthesis IV

- Review: 20261219T152806Z-yeast-lysine-compartments-and-forward-transamination
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-19T15:28:00.702592Z
- Finished UTC: 2026-12-19T15:28:06.201766Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The yeast graph now distinguishes an Aro8 contribution in the biosynthetic direction from the reverse activity of three tagged proteins. Carrier exchange and competition, protein localization, and reporter abundance have separate evidence. The routes connecting the native compartments remain uncertain.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 4f0dc317738ca52c354f9aadf5158aabea6547f6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | data/pathways/l-lysine-biosynthesis-iv.yaml | maintained | L-lysine biosynthesis IV |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-compartment-and-mannose-release-1219/kgx | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | 8448 passed, 3 skipped, 22 warnings in 11310.00s (3:08:29) |
| git diff --check | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2.

The yeast graph now distinguishes an Aro8 contribution in the biosynthetic direction from the reverse activity of three tagged proteins. Carrier exchange and competition, protein localization, and reporter abundance have separate evidence. The routes connecting the native compartments remain uncertain.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2.

Both tetrad comparisons support an Aro8 contribution with substantial residual activity. Reconstituted Odc1 and Odc2 support exchange with internal 2-oxoadipate. The Yhm2 citrate assay provides a useful negative comparison. Signal masking and restoration at the Lys12 locus distinguish organelle positioning from import. The Lys1 studies distinguish targeting from abundance and redox rescue. All nine directional Rhea equations balance. Four explicit coefficients complete the reverse transamination. The original protein tables distinguish mitochondrial enrichment from reporter localization and separate the two tag orientations. Recomputed contact fractions from S1 Data match the direction of the Lys12 comparisons. Direct checks of 4JE5, 3B46, 2AXQ and 3UH1 distinguish cofactor models from substrate measurements.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2.

Keep the compartment finding open. Evidence for forward Aro8 activity narrows the problem to its cellular contribution and location. Neither the carrier experiments nor the peroxisomal comparisons resolve the proposed transfers. The graph marks inferred routes and metal assignments as predictions.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### compartment-transport-gaps: Yeast transaminase assays distinguish the two directions while metabolite transfers remain unresolved

major / open / confirmed; issue key: lysine-yeast-20261213-compartment-transport.

The aro8-2 extracts retained about half the forward activity. The assay does not localize that reaction. Neither the precursor labeling nor the synthase reporters trace homocitrate to a specific aconitase. In vesicles the Odc carriers exchanged oxoglutarate against several substrates. Yhm2 showed little signal with internal oxoadipate in a different tracer assay. The Lys12 targeting signal affects the fraction of peroxisomes near mitochondria. This does not identify a transported intermediate. The native exchange partner, the site of aminoadipate formation and delivery of saccharopine to peroxisomal Lys1 remain unresolved.

## Recommended Actions And Acceptance Checks

### resolve-compartment-transfers

Seek compartment-resolved measurements of homocitrate delivery, oxoadipate exchange and saccharopine entry in yeast. Distinguish counter-substrate identity and net direction from carrier competition. Track the site of forward aminoadipate production separately from protein localization and the reverse enzyme assay.

- Preserve tag, promoter, strain, assay direction and inferred annotation scope.
- Support each new transfer with an inspected primary or traceable structured assertion; shared chemical identity alone is insufficient.
- Save supported changes through native history, run required gates, inspect generated projections and persist a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/l-lysine-biosynthesis-iv.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 145 top-level edges and 80 references. Both tetrad comparisons support an Aro8 contribution with substantial residual activity. Reconstituted Odc1 and Odc2 support exchange with internal 2-oxoadipate. The Yhm2 citrate assay provides a useful negative comparison. Signal masking and restoration at the Lys12 locus distinguish organelle positioning from import. The Lys1 studies distinguish targeting from abundance and redox rescue. |
| predecessor | reviews/structured/20261218T012138Z-yeast-aminoadipate-assay-direction/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Keep the compartment finding open. Evidence for forward Aro8 activity narrows the problem to its cellular contribution and location. Neither the carrier experiments nor the peroxisomal comparisons resolve the proposed transfers. The graph marks inferred routes and metal assignments as predictions. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2; .temp/causal-graphs-2026-12-10/yeast-compartment-and-mannose-release-1219/final-projection-reading.json and .temp/causal-graphs-2026-12-10/yeast-compartment-and-mannose-release-1219/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. All protein mappings are unchanged. The article and the atlas workbook retain their record-specific checksums. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-compartment-and-mannose-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | Both tetrad comparisons support an Aro8 contribution with substantial residual activity. Reconstituted Odc1 and Odc2 support exchange with internal 2-oxoadipate. The Yhm2 citrate assay provides a useful negative comparison. Signal masking and restoration at the Lys12 locus distinguish organelle positioning from import. The Lys1 studies distinguish targeting from abundance and redox rescue. |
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

## Limits And Additional Notes

- The historical fractions lack sequence assignments. The three preparations assayed with aminoadipate have named yeast open reading frames but their exact sequences, tag positions and expression host strains remain unspecified.
- The tagged-protein assay measures glutamate production. The SGD direct-assay annotations refer to that study. The separate forward comparison follows labeled 2-oxoglutarate formation in desalted extracts. Neither assay quantifies Aro8 flux in S288C.
- The trapping study detected a derivative indirectly. The separate Lys2 fragment study was inspected through its indexed abstract. Neither result establishes donor exclusivity for full-length Lys2.
- The tagged synthase abstracts do not establish the isoform for every preparation. Metal sensitivity and inferred cofactor annotations cannot establish a physiological metal requirement. The Lys12 paper disagrees internally on the position of a substitution.
- An apo Lys9 model provides no substrate pose. The Lys1 C205S complex contains NADH and saccharopine, and its variant rates measure saccharopine synthesis. These observations do not measure peroxisomal lysine production.
- Reporter targeting varies with tag position and growth condition. A change in a pool or a redox rescue cannot identify the membrane crossed by a metabolite. The triple carrier phenotype, mitochondrial fractions and proteoliposome assays each cover different questions.
- The contact study reports three experiments in the Figure 4 legend. The 4F and 4G sheets have six replicate labels. The means use all 30 values per group. The number of independent cultures is uncertain. The binding partners and any metabolites crossing this interface remain unidentified.
- The tetrad comparison measured the biosynthetic direction in extracts. Reconstituted exchange and organelle proximity do not identify the route in living cells.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T152806Z-yeast-lysine-compartments-and-forward-transamination
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of L-lysine biosynthesis IV
started_at: '2026-12-19T15:28:00.702592Z'
finished_at: '2026-12-19T15:28:06.201766Z'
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
summary: The yeast graph now distinguishes an Aro8 contribution in the biosynthetic
  direction from the reverse activity of three tagged proteins. Carrier exchange and
  competition, protein localization, and reporter abundance have separate evidence.
  The routes connecting the native compartments remain uncertain.
source:
  git_revision: 4f0dc317738ca52c354f9aadf5158aabea6547f6
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 4a19259ddbf7b6203a7ef929c480128a2a71804235276f0a717ed13901fff898
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 8afd70250208320f67a34f4167fff34dc55a963a2701b2beccc71a010822f579
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 53596ea8df02b94573b4acb7bd060a51fc4a0de75139ba1bf3729051fb35ccd9
    role: context
  - path: data/pathways/l-lysine-biosynthesis-iv.yaml
    sha256: b717ebd3491aa1cc2903f8e8b4b13cf2f71085e688f8d3d9027da2c0dff46e0f
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-compartment-and-mannose-application.json
    sha256: 00c0a82b5159b4b6232d44dc025867b1c983d8ad10880c9d37cbfca49b6c00d1
    role: context
  - path: reviews/structured/20261218T012138Z-yeast-aminoadipate-assay-direction/review.yaml
    sha256: 2a51946f69937081bf1d301ddd0e8952bb5d27e64dcdcb23922514b423657a13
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
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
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
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-compartment-and-mannose-release-1219/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-compartment-and-mannose-release-1219/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 11310.00s (3:08:29)
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/l-lysine-biosynthesis-iv.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-19T15:28:06.201766Z'
  support: supports
  snapshot_sha256: b717ebd3491aa1cc2903f8e8b4b13cf2f71085e688f8d3d9027da2c0dff46e0f
  summary: The record has 145 top-level edges and 80 references. Both tetrad comparisons
    support an Aro8 contribution with substantial residual activity. Reconstituted
    Odc1 and Odc2 support exchange with internal 2-oxoadipate. The Yhm2 citrate assay
    provides a useful negative comparison. Signal masking and restoration at the Lys12
    locus distinguish organelle positioning from import. The Lys1 studies distinguish
    targeting from abundance and redox rescue.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261218T012138Z-yeast-aminoadipate-assay-direction/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-19T15:28:06.201766Z'
  support: context_only
  snapshot_sha256: 2a51946f69937081bf1d301ddd0e8952bb5d27e64dcdcb23922514b423657a13
  summary: Keep the compartment finding open. Evidence for forward Aro8 activity narrows
    the problem to its cellular contribution and location. Neither the carrier experiments
    nor the peroxisomal comparisons resolve the proposed transfers. The graph marks
    inferred routes and metal assignments as predictions.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  locator: .temp/causal-graphs-2026-12-10/yeast-compartment-and-mannose-release-1219/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/yeast-compartment-and-mannose-release-1219/final-output-checks.json
  accessed_at: '2026-12-19T15:28:06.201766Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. All protein mappings are unchanged. The article and the atlas workbook
    retain their record-specific checksums.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/yeast-compartment-and-mannose-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-19T15:28:06.201766Z'
  support: supports
  snapshot_sha256: 00c0a82b5159b4b6232d44dc025867b1c983d8ad10880c9d37cbfca49b6c00d1
  summary: Both tetrad comparisons support an Aro8 contribution with substantial residual
    activity. Reconstituted Odc1 and Odc2 support exchange with internal 2-oxoadipate.
    The Yhm2 citrate assay provides a useful negative comparison. Signal masking and
    restoration at the Lys12 locus distinguish organelle positioning from import.
    The Lys1 studies distinguish targeting from abundance and redox rescue.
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
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The yeast graph now distinguishes an Aro8 contribution in the biosynthetic
    direction from the reverse activity of three tagged proteins. Carrier exchange
    and competition, protein localization, and reporter abundance have separate evidence.
    The routes connecting the native compartments remain uncertain.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  evidence_ids:
  - native
  - lys-rhea-12930
  - lys-rhea-26102
  - lys-rhea-15487
  - lys-rhea-11901
  - lys-rhea-12603
  - lys-rhea-12602
  - lys-rhea-46938
  - lys-rhea-10022
  - lys-rhea-12441
  - lys20-disruption
  - lys21-carbon-source
  - hcs-pool-comparison
  - hcs-binding-order
  - hcs-coa-assay
  - hcs-substitutions
  - hcs-salt-comparison
  - acetate-labeling
  - lys21-screen
  - lys4-fraction
  - aco1-fraction
  - aco1-loading
  - ketoacid-balance
  - lys12-turnover
  - aro8-forward-extracts
  - aro8-substrates
  - aro8-cofactor-model
  - bna3-specificity
  - bna3-plp-model
  - lys9-apo
  - lys1-reverse-rates
  - lys1-closed-model
  - swat-conditions
  - swat-lys1-row
  - pex3-lysine
  - sym1-pools
  - yhm2-citrate
  - lys-rhea-directions
  - aco1-complementation
  - aco1-autoradiograph
  - lys1-binding-sites
  - yhm2-substrate-panel
  - lys12-contact-signal
  - lys12-contact-means
  - lysine-protein-abundance
  - organelle-contact-definition
  - tether-binding-definition
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Both tetrad comparisons support an Aro8 contribution with substantial residual
    activity. Reconstituted Odc1 and Odc2 support exchange with internal 2-oxoadipate.
    The Yhm2 citrate assay provides a useful negative comparison. Signal masking and
    restoration at the Lys12 locus distinguish organelle positioning from import.
    The Lys1 studies distinguish targeting from abundance and redox rescue. All nine
    directional Rhea equations balance. Four explicit coefficients complete the reverse
    transamination. The original protein tables distinguish mitochondrial enrichment
    from reporter localization and separate the two tag orientations. Recomputed contact
    fractions from S1 Data match the direction of the Lys12 comparisons. Direct checks
    of 4JE5, 3B46, 2AXQ and 3UH1 distinguish cofactor models from substrate measurements.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  evidence_ids:
  - native
  - lys-rhea-12930
  - lys-rhea-26102
  - lys-rhea-15487
  - lys-rhea-11901
  - lys-rhea-12603
  - lys-rhea-12602
  - lys-rhea-46938
  - lys-rhea-10022
  - lys-rhea-12441
  - lys20-disruption
  - lys21-carbon-source
  - hcs-pool-comparison
  - hcs-binding-order
  - hcs-coa-assay
  - hcs-substitutions
  - hcs-salt-comparison
  - acetate-labeling
  - lys21-screen
  - lys4-fraction
  - aco1-fraction
  - aco1-loading
  - ketoacid-balance
  - lys12-turnover
  - aro8-forward-extracts
  - aro8-substrates
  - aro8-cofactor-model
  - bna3-specificity
  - bna3-plp-model
  - lys9-apo
  - lys1-reverse-rates
  - lys1-closed-model
  - swat-conditions
  - swat-lys1-row
  - pex3-lysine
  - sym1-pools
  - yhm2-citrate
  - lys-rhea-directions
  - aco1-complementation
  - aco1-autoradiograph
  - lys1-binding-sites
  - yhm2-substrate-panel
  - lys12-contact-signal
  - lys12-contact-means
  - lysine-protein-abundance
  - organelle-contact-definition
  - tether-binding-definition
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: Keep the compartment finding open. Evidence for forward Aro8 activity narrows
    the problem to its cellular contribution and location. Neither the carrier experiments
    nor the peroxisomal comparisons resolve the proposed transfers. The graph marks
    inferred routes and metal assignments as predictions.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  evidence_ids:
  - native
  - lys-rhea-12930
  - lys-rhea-26102
  - lys-rhea-15487
  - lys-rhea-11901
  - lys-rhea-12603
  - lys-rhea-12602
  - lys-rhea-46938
  - lys-rhea-10022
  - lys-rhea-12441
  - lys20-disruption
  - lys21-carbon-source
  - hcs-pool-comparison
  - hcs-binding-order
  - hcs-coa-assay
  - hcs-substitutions
  - hcs-salt-comparison
  - acetate-labeling
  - lys21-screen
  - lys4-fraction
  - aco1-fraction
  - aco1-loading
  - ketoacid-balance
  - lys12-turnover
  - aro8-forward-extracts
  - aro8-substrates
  - aro8-cofactor-model
  - bna3-specificity
  - bna3-plp-model
  - lys9-apo
  - lys1-reverse-rates
  - lys1-closed-model
  - swat-conditions
  - swat-lys1-row
  - pex3-lysine
  - sym1-pools
  - yhm2-citrate
  - lys-rhea-directions
  - aco1-complementation
  - aco1-autoradiograph
  - lys1-binding-sites
  - yhm2-substrate-panel
  - lys12-contact-signal
  - lys12-contact-means
  - lysine-protein-abundance
  - organelle-contact-definition
  - tether-binding-definition
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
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
  description: The aro8-2 extracts retained about half the forward activity. The assay
    does not localize that reaction. Neither the precursor labeling nor the synthase
    reporters trace homocitrate to a specific aconitase. In vesicles the Odc carriers
    exchanged oxoglutarate against several substrates. Yhm2 showed little signal with
    internal oxoadipate in a different tracer assay. The Lys12 targeting signal affects
    the fraction of peroxisomes near mitochondria. This does not identify a transported
    intermediate. The native exchange partner, the site of aminoadipate formation
    and delivery of saccharopine to peroxisomal Lys1 remain unresolved.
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
actions:
- action_id: resolve-compartment-transfers
  description: Seek compartment-resolved measurements of homocitrate delivery, oxoadipate
    exchange and saccharopine entry in yeast. Distinguish counter-substrate identity
    and net direction from carrier competition. Track the site of forward aminoadipate
    production separately from protein localization and the reverse enzyme assay.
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
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261218T012138Z-yeast-aminoadipate-assay-direction
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The tetrad comparison measured the biosynthetic direction in extracts. Reconstituted
  exchange and organelle proximity do not identify the route in living cells.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
