# Scientific successor review of mannose degradation

- Review: 20261220T142727Z-yeast-mannose-kinase-expression-and-mig1
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-20T14:27:24.464482Z
- Finished UTC: 2026-12-20T14:27:27.728749Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In budding yeast, the initial nuclear response of Mig1 to mannose persisted after loss of both hexokinases. Later shuttling depended on Hxk2 at native expression levels. Kinase activity, promoter output and sugar-product detection remain distinct. The Hxk1 and Hxk2 assay finding remains open.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 1c3acf1ff5986cb256ab0688b427ebef99a26d6b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-1743 | data/pathways/mannose-degradation.yaml | maintained | mannose degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-expression-and-mitochondrial-localization-1220/kgx | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-1743 | 8448 passed, 3 skipped, 22 warnings in 8208.11s (2:16:48) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-1743 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-1743.

In budding yeast, the initial nuclear response of Mig1 to mannose persisted after loss of both hexokinases. Later shuttling depended on Hxk2 at native expression levels. Kinase activity, promoter output and sugar-product detection remain distinct. The Hxk1 and Hxk2 assay finding remains open.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-1743.

The three Mig1 localization comparisons agree with the W303 strain table and the separate time windows. Extra expression of either hexokinase supported late shuttling. Extra Glk1 increased the early response only. The promoter studies identify conditional effects of Mig1 and Mig2 on HXK1, EMI2 and HXT1. The S288C protein and gene cross-references agree with the assignments. Read the imaging panels, the strain and expression tables and the original promoter figures. Verified the twelve RNA sample labels against the run archive and recalculated the triplicate means and the high-glucose ratios without S10. The ratio of HXK1 RNA in the HXK2 deletion to wild type was 4.72 at high glucose and 0.86 after restriction. These comparisons do not establish direct transcriptional control by Hxk2.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: gomodel:YeastPathways_PWY3O-1743.

Keep the major finding open. The new reaction-product evidence lacks an isozyme assignment. The nuclear localization comparison used a deletion of residues 7–16 and cannot clarify the mannose assay of the protein missing the first 15 residues.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-1743.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### hexokinase-mannose-assays: Purified Hxk1 mannose kinetics and product verification in specific Hxk2 preparations remain unresolved

major / open / confirmed; issue key: mannose-yeast-20261212-hexokinase-mannose.

A purified yeast hexokinase produced labeled mannose 6-phosphate. The report leaves its isozyme and species unspecified. The early Mig1 response and survival of the W303-derived double mutant during imaging do not resolve the growth difference across strains. Neither reporter output nor shuttling establishes purified Hxk1 kinetics or the method of sugar-product detection for full-length and shortened Hxk2.

Disposition: The two hexokinase product links and all four transfers from the free intracellular pool are predictions. Growth with both hexokinase activities absent differed between D308 and the S288C-background vector control. The separate HXK2 uptake study identifies a growth-stage effect but cannot explain the strain discrepancy. The Glk1 coupling system and the Pmi40 exchange spectrum address different proteins.

## Recommended Actions And Acceptance Checks

### inspect-hexokinase-mannose-assays

Retain the two predicted mannose 6-phosphate products. Seek an original report assigning a purified mannose assay to Hxk1 and documentation identifying the sugar readout in the two Hxk2 preparations. Check the protein forms, substrate, nucleotide readout and coupled product assay independently.

- Verify exact yeast isozyme, preparation, mannose substrate, product, co-substrate, controls and experimental conditions.
- Update through native curation/history, regenerate projections, pass required checks and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/mannose-degradation.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 119 top-level edges and 69 references. The three Mig1 localization comparisons agree with the W303 strain table and the separate time windows. Extra expression of either hexokinase supported late shuttling. Extra Glk1 increased the early response only. The promoter studies identify conditional effects of Mig1 and Mig2 on HXK1, EMI2 and HXT1. The S288C protein and gene cross-references agree with the assignments. |
| predecessor | reviews/structured/20261220T064742Z-yeast-mannose-uptake-and-beta-phosphate-exchange/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Keep the major finding open. The new reaction-product evidence lacks an isozyme assignment. The nuclear localization comparison used a deletion of residues 7–16 and cannot clarify the mannose assay of the protein missing the first 15 residues. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-1743; .temp/causal-graphs-2026-12-10/yeast-expression-and-mitochondrial-localization-1220/final-projection-reading.json and .temp/causal-graphs-2026-12-10/yeast-expression-and-mitochondrial-localization-1220/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. The source mappings are unchanged. The primary and auxiliary source files are distinguished by their checksums. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-expression-and-mitochondrial-localization-1220-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The three Mig1 localization comparisons agree with the W303 strain table and the separate time windows. Extra expression of either hexokinase supported late shuttling. Extra Glk1 increased the early response only. The promoter studies identify conditional effects of Mig1 and Mig2 on HXK1, EMI2 and HXT1. The S288C protein and gene cross-references agree with the assignments. |
| 1977-genetics-growth | PMID:17248750; Publisher PDF, printed pp. 727–730, Tables 1–2 and their legends, and pp. 742–743, reversion results. DOI 10.1093/genetics/86.4.727. | supports | P1+ P2− GK− and P1− P2+ GK− segregants and the glucokinase-positive double-hexokinase mutant D308 each had confluent growth on mannose-supplemented YEP agar in two days. The strain deficient for all three tested activities grew on galactose and showed no visible growth on mannose after seven days. HXK1 and HXK2 encode P1 and P2, respectively, in the authors’ genetic interpretation. |
| 1977-isozyme-strains | PMID:332086; Indian Academy of Sciences item 31314, archived authors’ abstract, single-enzyme genetic crosses and P1 versus P2 strain result. DOI 10.1016/0003-9861(77)90544-6. | supports | The abstract reports the mannose phosphorylation ranking for strains carrying one hexokinase. The partially purified enzyme ratios concern fructose relative to glucose. Quantitative mannose kinetics and assay conditions are unavailable from the inspected source. |
| 1989-hxk2-assay-recheck | PMID:2674934; Original publisher PDF, printed p. 220 assay Methods, pp. 221–222, Table II with footnotes, Table IV and its footnote. | supports | Table II gives mannose Km and activity for purified wild-type Hxk2 and the first-15-residue deletion. Table IV uses fructose for the activity measurements even for cells grown on mannose. The stated assay method does not specify how mannose 6-phosphate enters the reported glucose-6-phosphate detection system. |
| 1982-c302-mannose | PMID:7041974; Printed pp. 1295–1297, Methods, Tables I–II and footnotes. | supports | Table II reports forward mannose Km 0.091 ± 0.005 mM and 42% relative velocity (glucose reference), with ADP measured via pyruvate kinase/lactate dehydrogenase. The reverse mannose-6-phosphate row has Km 0.66 ± 0.10 mM and 95% relative velocity (glucose-6-phosphate reference) with ATP detected via glycerol kinase/glycerophosphate dehydrogenase. |
| 2003-sigma-type | PMID:12611889; Printed pp. 18709–18710, abstract and Experimental Procedures, Materials. | supports | The two Sigma preparations are explicitly identified as C-301/PI and C-302/PII. The paper’s own quantitative calorimetric experiments used glucose. |
| 1985-native-glucokinase | PMID:3906028; Original publisher PDF, pp. 2706–2707, Methods, Results, Fig. 1 and Table 1. | supports | G-517 glucokinase showed a mannose Km of 0.04 mM using a phosphomannose isomerase/phosphoglucose isomerase/glucose-6-phosphate dehydrogenase assay. PI/PII were recognized according to fructose/glucose activity. Fig. 1 measured those two sugars. Table 1 gives percentages of total glucose-phosphorylating activity. |
| pmi40-ncbi-gene | Entrez:856720; Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD cross-reference and organism in the S288C XML. | supports | The mapped PMI40 gene at YER003C links to SGD S000000805. The reviewed P29952 entry links the same gene and SGD identifiers. |
| hxk1-ncbi-gene | Entrez:850614; Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD cross-reference and organism in the S288C XML. | supports | The mapped HXK1 gene at YFR053C links to SGD S000001949. The reviewed P04806 entry links the same gene and SGD identifiers. |
| hxk2-ncbi-gene | Entrez:852639; Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD cross-reference and organism in the S288C XML. | supports | The mapped HXK2 gene at YGL253W links to SGD S000003222. The reviewed P04807 entry links the same gene and SGD identifiers. |
| glk1-ncbi-gene | Entrez:850317; Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD cross-reference and organism in the S288C XML. | supports | The mapped GLK1 gene at YCL040W links to SGD S000000545. The reviewed P17709 entry links the same gene and SGD identifiers. |
| pmi-assay | PMID:2002003; PMC207734, pp. 2006–2010. Table 1, enzyme assays on p. 2007, Table 2 and Fig. 4. | supports | The coupled assay starts with mannose 6-phosphate. The parent and S-40 extracts differ in activity and heat stability. For mutant cells grown at 37 °C, the table prints 0.09 despite the text reporting no detection. The extract assay ran at 25 °C. The S-40 growth phenotype distinguishes mixed from single sugars. |
| pmi-identity | PMID:1377774; PMC364505, pp. 2924–2930. Strain definitions, Fig. 1, 17A complementation, Figs. 2–4, disruption, Table 1 and Figs. 6–7. | supports | pSPMI2 restored growth in the mutant segregant, and internal PMI peptides map to the predicted protein. S-150-2B showed relative PMI40 RNA of 12.4 on mannose and 1.0 on glucose with specific activities of 0.088 and 0.112 respectively. The immunoblot showed comparable protein signals. |
| pmi-zinc | PMID:8448139; Europe PMC indexed abstract truncated at 250 words, opening and pH-dependent inhibition sentences. | supports | The abstract distinguishes zinc dependence from competitive inhibition by excess zinc with mannose 6-phosphate as substrate. The authors assigned inhibition to Zn(OH)+. |
| pmi-reviewed | UniProtKB:P29952; Version 199, comments[2], [3] and [7]. | supports | The reviewed entry assigns one Zn(2+) per subunit and reports excess zinc inhibition and induction by mannose. These annotations alone do not identify the level of induction. |
| db-y1315-northerns | PMID:7732723; pp. 138–141, Fig. 1a–c, Man and Gal lanes and ACT1 controls. Compare the caption and general RNA method. | supports | In DBY1315, mannose versus galactose gave relative signals of 0.11 versus 2.3 for HXK1 and 1.93 versus 0.06 for HXK2. GLK1 was undetectable versus 2.1. The figure caption gives OD600 2.0 while the general method says 1.0. |
| hxk2-kinetics-growth | PMID:2674934; p. 220, Enzyme Assays, and p. 222, Tables II–IV with footnotes. | supports | The two Hxk2 forms have reported mannose kinetics. Both supported growth with mannose in the double-null host. The stated coupling exception concerns fructose. Table IV used fructose as assay substrate even for cells grown with mannose. |
| pgi-identity | UniProtKB:P12709; Version 220, genes[0], cross-reference 24 and comments[1].reaction. | supports | PGI1 at YBR196C identifies the S288C glucose-6-phosphate isomerase, SGD S000000400. Its identity is distinct from the preparation used to test inhibition. |
| pgi-inhibition | PMID:15520001; JBC 279, pp. 55737–55742, strain and sampling definitions, Table I, Fig. 2 open circles and Fig. 4. | supports | Added mannose 6-phosphate reduced phosphoglucose isomerase activity in a common lysate. The separate cellular series varied mannose with glucose present. The disrupted strain showed higher mannose 6-phosphate and lower kinase RNA signals at 5 versus 1 g/L mannose. |
| geo-platform | https://ftp.ncbi.nlm.nih.gov/geo/platforms/GPLnnn/GPL90/annot/GPL90.annot.gz; GPL90, annotation of 2016-08-09. Gene symbol, Gene ID and Platform_ORF columns of the platform table. | supports | 5307_at, 5260_at and 6937_at map uniquely to HXK1, HXK2 and GLK1 respectively. The separate 6936_g_at assignment includes YCL042W. PGI1 maps to 7152_at and PMI40 to 5702_at. |
| geo-replay | https://ftp.ncbi.nlm.nih.gov/geo/series/GSE1nnn/GSE1938/matrix/GSE1938_series_matrix.txt.gz; GSE1938, 15 samples, 9,335 rows. Compare GSM34758–60 with GSM34764–66. Divide by each chip median and each resulting probe median, then take the log2 ratio of group means. | supports | The 5 versus 1 g/L values round to −1.9, −1.0 and −0.6 for HXK1, HXK2 and GLK1, −0.5 for PGI1 and +0.5 for the PMI40 probe. All five agree with Fig. 4 of the same study. Signal from the disrupted locus cannot establish active protein. |
| mannose-kinase-direction | RHEA:11028; Rhea 142 RDF, rh:11029 rh:substrates rh:11028_L and rh:products rh:11028_R. Master rh:11028 rh:directionalReaction rh:11029. | supports | The approved reaction uses master 11028 from side L to side R. Its equation is D-mannose + ATP =&gt; D-mannose 6-phosphate + ADP + H(+). |
| mannose-isomerase-directions | RHEA:12356; Rhea 142 RDF, rh:12357 rh:substrates rh:12356_L and rh:products rh:12356_R. Master rh:12356 rh:directionalReaction rh:12357. / Rhea 142 RDF, rh:12358 rh:substrates rh:12356_R and rh:products rh:12356_L. Master rh:12356 rh:directionalReaction rh:12358. | supports | The approved reaction uses master 12356 from side L to side R. Its equation is D-mannose 6-phosphate =&gt; D-fructose 6-phosphate. The approved reaction uses master 12356 from side R to side L. Its equation is D-fructose 6-phosphate =&gt; D-mannose 6-phosphate. |
| anomer-stoichiometry | RHEA:85583; Rhea 142, 85583, directionalReaction 85584 and 85585, sides 85583_L and 85583_R. | supports | The master reaction relates alpha-D-mannose 6-phosphate to beta-D-mannose 6-phosphate. Reaction 85584 reads left to right and 85585 reverses it. Neither assigns net intracellular flux. |
| glk1-product-coupling | PMID:3906028; p. 2706, Methods, Enzyme assays, mannose additions and blank. / p. 2707, Results, paragraph immediately after Table 1. / pp. 2706–2707, Methods and Fig. 1 legend, peak assignments. | supports | Phosphomannose isomerase and phosphoglucose isomerase couple mannose 6-phosphate to the glucose-6-phosphate dehydrogenase readout. The ATP omission controls background. This test does not resolve product anomers. The authors report a mannose Km of 0.04 mM for glucokinase and competitive inhibition versus glucose with Ki 0.06 mM. The two constants refer to different measurements. The G-517 hydroxylapatite fractions were partially purified. Fructose to glucose activity ratios of 2.5 and 1.5 distinguished PI and PII. The glucokinase peak eluted separately. Neither Fig. 1 nor Table 1 quantifies mannose turnover by PI or PII. |
| emi2-sugar-and-metal-readouts | PMID:34354536; p. 106, Table 1, Mannose and Glucose rows and footnote. / p. 104, PK-LDH coupled method and p. 106, Results below Table 1. / p. 105, divalent cation comparison, and p. 106, Fig. 4 and caption. | supports | Relative activity with mannose was 43 ± 8.0% of the glucose value. The table reports the standard deviation from three assays. This comparison at a fixed sugar concentration does not measure mannose Km. The mannose mixture contained 10 mM sugar, 1 mM ATP and 2 mM MgCl2. ADP formation was followed through NADH oxidation by the coupling system. The study did not independently characterize the sugar phosphate. With glucose, the reported relative activities at equal added metal concentration were 100% with Mg, 108% with Co and 39% with Mn. Activity fell near background with EDTA. The figure reports the average of two assays. |
| pmi-inhibitory-species | PMID:8448139; Europe PMC, truncated abstract, first three sentences. / Europe PMC, truncated abstract, cadmium and double-inhibition results. / Europe PMC, truncated abstract, mercury and double-inhibition results. / Europe PMC, truncated abstract, pH dependence and assigned inhibitory species, before the truncation. | supports | Yeast phosphomannose isomerase depends on zinc. Excess zinc competed with mannose 6-phosphate with Kis 6.4 µM at pH 8.0 and 37 °C. The inhibition assay does not determine the stoichiometry of structural or catalytic zinc. Cadmium gave predominantly competitive inhibition with Kis 19.5 µM. Double-inhibition analysis distinguished mutually exclusive inhibition by cadmium and zinc from the simultaneous effects of mercury and zinc. Mercury gave predominantly competitive inhibition with Kis 6.0 µM and a hyperbolic Dixon plot. The authors inferred simultaneous binding of zinc and mercury from their double-inhibition data. The authors attribute pH-dependent inhibition to Zn(OH)+ and Cd(OH)+. For mercury the weak pH dependence is consistent with neutral Hg(OH)2. These assignments interpret the kinetics and do not directly measure the bound species. |
| pgi1-c1-and-c2 | UniProtKB:P12709; #/comments/4/reaction / #/comments/5/reaction | supports | P12709 is assigned reversible exchange of the alpha and beta anomers of D-mannose 6-phosphate in RHEA:85583. The ECO:0000269 citation is PMID:4570473. It is the same paper cited here for the assay. The different reaction RHEA:85575 changes configuration at C2 between glucose and mannose phosphates. Its yeast annotation uses ECO:0000250 from Q9N1E2. It is excluded from the experimentally supported C1 exchange. |
| glk1-subunit-comment | UniProtKB:P17709; #/comments/4 | supports | The reviewed subunit comment describes a monomer without a ligand condition. A single oligomeric state cannot be inferred across different carbon supplies. |
| glk1-assembly-assays | PMID:32108112; PDF p. 34, Fig. S5, left gel, Mannose and sugar-free rows, paired supernatant and pellet lanes. / PDF p. 34, Fig. S5, right gel, Mannose-6-P row and ADP-only control. / PDF pp. 5–6 and Fig. 1E, concentration series. Fig. S5, mannose lanes. / PDF pp. 8 and 48–49, NonPol-Glk1 definition and Fig. S20, upper left Mannose panel. | supports | Purified Glk1 appears in the pellet with mannose alone and with mannose plus ATP or AMP-PNP. The sugar-free controls mainly retain protein in the supernatant. Sedimentation with mannose does not require a demonstrated phosphorylation event. Mannose 6-phosphate gave a Glk1 pellet band both without nucleotide and with ADP. ADP alone left the protein predominantly soluble. The experiment tests added ligand, without assigning a binding site or phosphate anomer. The activity plateau above the reported critical concentration was measured as glucose 6-phosphate production. The mannose and mannose 6-phosphate lanes measure assembly. They supply no rate of mannose turnover by the polymer. In W303 competition on mannose the nonpolymerizing Glk1 F3S strain declined relative to wild type. The deletion and combined F3S/K182A controls did not follow that decline. The competition measures relative fitness. Substrate-specific turnover remains unmeasured in these cells. |
| maitra-fractions | PMID:5442282; p. 2425, Table II, Mannose row, first two column pairs and footnote a. Fig. 1 and text below Table II. / p. 2425, Table II, Mannose row, Fraction II and Glucokinase from mutant columns, heading and assay note. / p. 2423, Enzyme Assay, ADP detection. p. 2425, Table II, assay exceptions. | supports | Maitra reports a mannose Km of 0.11 mM and a relative Vmax of 47 for pooled hexokinase fraction I. The 0.05 mM and 80 pair belongs to a literature comparator. Neither column is identified as purified Hxk1 or Hxk2. With 2.5 mM ATP the wild-type glucokinase fraction gave a mannose Km of 0.24 mM and relative Vmax of 27. The mutant preparation gave 0.12 mM and 20. Each glucose reference is 100. The comparator column marked a comes from Sols et al. Only glucose and fructose used the glucose-6-phosphate dehydrogenase assay in Table II. The mannose experiment measured ADP through pyruvate kinase and lactate dehydrogenase. The product equivalence check in Methods concerns glucose. |
| kinase-nuclear-comparison | PMID:37196001; Results, sec003, Fig. 1A–D and S1C–F. / Results, sec004, second paragraph and Fig. 1A–D. / Results, sec004, first paragraph and Fig. 1A–D. | supports | Hxk2-GFP was largely cytosolic in high glucose. Its mean nuclear signal rose threefold and the nuclear to whole-cell ratio more than doubled after glucose restriction. Integrated Hxk2-mNeonGreen also showed nuclear enrichment. Glycerol exposure before imaging affected the result. Glk1-GFP showed cytosolic inclusions in high glucose that diminished at low glucose. Some overlapped the nuclear marker. Normalized nuclear enrichment did not increase on glucose restriction. Hxk1-GFP showed about 2.5-fold higher whole-cell fluorescence during glucose restriction. The nuclear to whole-cell ratio did not increase. The nuclear signal alone would confound abundance with redistribution. |
| hxk1-promoter-comparison | PMID:32948893; PMC7524853.1, Sec11, Par21 and Par25, Fig. 4B and Fig. S8. / PMC7524853.1, Results Sec9, Par13 and Par15, Fig. 2 and Fig. S1. | supports | After an ethanol-to-mannose shift the HXK1 promoter reporter increased about 2.5-fold on HXK1 deletion relative to wild type. The HXK2 deletion gave the largest reporter signal. The reporter and the endogenous Northern measurements test different contrasts. An acute Mig1-GFP nuclear response to mannose remained after loss of both hexokinases, with reduced amplitude and duration. The sustained response under endogenous expression depended on Hxk2. This is a signaling readout. |
| mannose-phosphate-charge | CHEBI:58735; ChEBI 255, CHEBI:48066 and CHEBI:58735. Formula, charge and reciprocal RO:0018034 and RO:0018033 restrictions. | supports | The GO-CAM source names the neutral phosphate C6H13O9P, CHEBI:48066. Its conjugate base in the balanced Rhea equation is the dianion C6H11O9P, CHEBI:58735. The difference is protonation, with the same pyranose skeleton. |
| fructose-phosphate-scope | CHEBI:61527; ChEBI 255, CHEBI:57634 rdfs:subClassOf CHEBI:61527, formula and charge of both subjects. | supports | The GO-CAM product is the beta anomer CHEBI:57634. Its parent CHEBI:61527 in Rhea leaves the anomer unspecified. Both are C6H11O9P dianions. The broader output does not establish a measured anomer distribution. |
| mannose-ring | CHEBI:4208; ChEBI 255, CHEBI:4208 definition, formula, rdfs:subClassOf CHEBI:16024. | supports | The participant names the six-membered ring form of D-mannose. An assay reported for total mannose does not by itself identify a ring form or anomer. |
| xylose-scope | CHEBI:65327; ChEBI 255, CHEBI:65327 label and definition, rdfs:subClassOf CHEBI:18222. | supports | D-xylose has the D configuration. This term permits the assay sugar without choosing an anomer or assuming its open-chain form. |
| atlas-kinase-distribution | PMID:24150937; Sheet1, row 1 headers, A228, B228 and F228, K228, P228, U228, V228, AA228. / Sheet1, row 1 headers, A4899, B4899 and F4899, K4899, P4899, U4899, V4899, AA4899. | supports | YGL253W encodes HXK2 in the atlas. Starvation U228 reads nucleus. The five other localization calls read cytosol. YCL040W encodes GLK1 in the atlas. DTT, peroxide and starvation read cytosol. Control, Pup2-DAmP and MA3 are below threshold. |
| atlas-reporter-construction | DOI:10.1093/nar/gkt933; p. D726, construction of the yeast collection and fluorescence measurements. | supports | LoQAtE localizations refer to C-terminal GFP fusions expressed under the natural promoter. Fluorescence intensity and localization were scored separately. |
| ymr099c-noesy | PMID:16857670; pp. 30181–30182, Fig. 5C, Man6P spectra and legend, and Results on exchange cross-peaks. / pp. 30180 and 30183, Table 2, Man6P row and paragraph below Fig. 7. / p. 30183, Discussion, right column, sentences around citation 41. p. 30185, reference 41. | supports | The two-dimensional NOESY spectrum with Ymr099c shows cross-peaks between the alpha and beta mannose 6-phosphate proton signals. The comparison spectrum lacks those exchange cross-peaks without added protein. This is an exchange measurement, independent of phosphomannose isomerase. The 0.16 mM value for mannose 6-phosphate is a binding Kd. The authors did not determine mutarotation kinetic parameters for this sugar. The glucose 6-phosphate kinetic data cannot substitute for them. The discussion names alpha as the phosphomannose isomerase substrate, then proposes providing beta to that enzyme. Both statements concern the earlier Rose study. Fig. 5C measures exchange by Ymr099c and does not test substrate preference of Pmi40. |
| pmi-anomer-controls | PMID:4570473; pp. 2232–2233, Summary and Results, Tables I and II, especially experiments 4 and 5. PDF extraction lines 10–18 and 176–196. / p. 2232, Experimental Procedure. PDF extraction lines 32–51. / p. 2234, Table III and accompanying text, active versus affinity-inactivated phosphoglucose isomerase. PDF extraction lines 218–258. / p. 2234, Results following Table III, enzyme omission and product measurements. / p. 2234, Discussion, first paragraph, PDF extraction lines 260–271. | supports | The beta anomer of mannose 6-phosphate supported fructose 6-phosphate formation by yeast phosphomannose isomerase. An excess of the alpha form gave little if any inhibition. The authors concluded that the isomerase itself did not catalyze anomer exchange. The authors used commercial yeast phosphomannose isomerase from Sigma and yeast hexokinase and phosphoglucose isomerase from Boehringer Mannheim. The hexokinase preparation has no P1 or P2 assignment. Active yeast phosphoglucose isomerase accelerated conversion from the alpha phosphate into material usable by phosphomannose isomerase. Affinity inactivation eliminated the enhancement. The control without added phosphoglucose isomerase shows spontaneous exchange. The readout combined fructose and glucose phosphates. Product formation required phosphomannose isomerase. Phosphoglucose isomerase alone did not deplete mannose 6-phosphate. This coupled system distinguishes anomer exchange from net carbon conversion. The authors left fructose 6-phosphate anomer specificity for further study. Demonstrating beta specificity on the mannose side does not measure the fructose product anomer. |
| ymr099c-s288c | UniProtKB:Q03161; #/genes/0/orderedLocusNames/0, #/organism/taxonId, #/uniProtKBCrossReferences/20, #/sequence/length / #/comments/2/reaction | supports | The 297-residue S288C reference Q03161 is the product of YMR099C, SGD:S000004705. The preferred protein name reflects glucose 6-phosphate activity. The mannose phosphate assignment has separate evidence. Q03161 is assigned reversible exchange of the alpha and beta anomers of D-mannose 6-phosphate in RHEA:85583. The ECO:0000269 citation is PMID:16857670. It is the same paper cited here for the assay. |
| pii-binding | PMID:19362294; Indexed abstract, STD-NMR and competitive titration results. | supports | Mannose ranked highest in binding affinity among the sugars tested with yeast PII. The reported anomer preference for phosphorylation concerns glucose. Ligand binding does not determine mannose turnover or identify its phosphate product. |
| hxk1-reaction-class | UniProtKB:P04806; #/comments/1/reaction | supports | The annotated D-hexose reaction RHEA:22740 permits a class of sugars. It does not give a mannose-specific Km for Hxk1 or identify the phosphorylated sugar in an experimental sample. |
| hxk2-reaction-class | UniProtKB:P04807; #/comments/1/reaction | supports | The annotated D-hexose reaction RHEA:22740 permits a class of sugars. It does not give a mannose-specific Km for Hxk2 or identify the phosphorylated sugar in an experimental sample. |
| pmi40-annotation | UniProtKB:P29952; #/comments/1/reaction / #/comments/2/cofactors/0, #/comments/2/note/texts/0 | supports | P29952 is annotated to RHEA:12356. The entry gives D-mannose 6-phosphate = D-fructose 6-phosphate. This equation does not establish the direction in living yeast. P29952 carries a Zn(2+) cofactor annotation with stoichiometry one per subunit. This comment does not specify an inhibitory site or an assay concentration. |
| hxk2-nucleotide-and-sugar-detection | PMID:2674934; p. 220, Enzyme Assays, general mixture and fructose exception. p. 222, Table IV, hexokinase activity footnote. / p. 222, Table III, On mannose column and first footnote. Compare Table IV, hexokinase activity footnote. | supports | The general assay includes ATP, MgCl2, NADP and glucose-6-phosphate dehydrogenase. The authors specify added phosphoglucose isomerase for fructose. This account leaves the mannose-specific coupling step unclear. Table IV assays fructose even after growth on mannose. In the chromosomal hxk1 hxk2 double null, Table III gives mannose doubling times of 2.91 h with wild-type pRB312 and 3.17 h with short-form pRB1168. The YEp420 vector row reads no growth. Table IV used fructose for the activity assay. |
| pii-mgatp-constants | PMID:7041974; p. 1297, Table I, D-mannose row and footnote a, and Table II, D-mannose row and footnotes a–b. / p. 1297, Table II, first rows of each section and both footnotes. | supports | With D-mannose, the MgATP constants were 0.028 ± 0.006 mM in Table I and 0.025 ± 0.002 mM in Table II. The reported Km for mannose itself was 0.091 mM. The forward readout measured ADP. The tables do not identify a mannose phosphate anomer. Forward and reverse assays used different sugars as velocity references. The 42% forward value is relative to glucose. The 95% reverse value is relative to glucose 6-phosphate. Their ratio does not specify net flux. |
| isozyme-growth-controls | PMID:17248750; Printed p. 730, Table 2, mannose column 3, galactose column 4, plate-scoring legend and key to P1, P2 and GK. See pp. 742–743 for the separate reversion experiment. | supports | The P1+ P2− GK− segregant gave confluent growth on mannose-supplemented YEP agar in two days. The strain deficient in all three tested activities showed no visible growth on mannose by seven days at 30 °C and grew on galactose. The glucokinase-only D308 and the P2-only segregant also grew on mannose. |
| p1-kinase-comparison | PMID:332086; Indian Academy of Sciences item 31314, abstract, genetic crosses and substrate comparisons. | supports | The P1 and P2 comparison with mannose concerned strains derived by genetic crosses. The abstract reports faster phosphorylation by the P1 strain. The enzyme fraction comparison concerns fructose relative to glucose, without a purified P1 mannose rate. |
| pmi40-complementation | PMID:1377774; pp. 2925–2927, 17A complementation, Figs. 2–4, internal peptides and deduced amino acid sequence. | supports | Two peptides from purified yeast PMI match the gene product inferred from the complementing DNA. The pSPMI2 result links that gene to rescue of the temperature-sensitive phenotype in 17A. |
| mannose-model-evidence | gomodel:YeastPathways_PWY3O-1743; GO-CAM JSON, #/facts/0 through #/facts/28, evidence nodes and endpoint types. Facts 4, 16, 17 and 25 have the neutral sugar phosphate. Fact 5 has the beta fructose phosphate. | supports | All 29 facts have imported evidence ECO:0000245, GO_REF:0000123 and SGD_PWY:PWY3O-1743. The model supplies activity assignments. Neither compartment-specific flux nor transfer between enzymes was measured by the import. |
| mannose-protein-mappings | https://rest.uniprot.org/uniprotkb/stream?query=taxonomy_id%3A559292+AND+reviewed%3Atrue&amp;format=json&amp;fields=accession%2Cprotein_name%2Cxref_sgd%2Ccc_cofactor%2Corganism_id%2Ccc_caution; UniProtKB 2026_03, #/results/470, 822, 90 and 91, uniProtKBCrossReferences/0, primaryAccession and organism. | supports | The four original sequence database rows identify P17709, P29952, P04806 and P04807 in the S288C reference proteome. Their SGD identifiers agree with the maintained mappings. Sequence identity of the historical preparations cannot be inferred from the mappings. |
| mannose-rhea-directions | https://ftp.expasy.org/databases/rhea/tsv/rhea-directions.tsv; Rhea 142 direction table, masters 11028, 12356 and 85583, RHEA_ID_LR and RHEA_ID_RL. | supports | Phosphorylation follows 11029. Isomerization toward fructose phosphate follows 12357. The anomer edges display 85584. Their reverse reactions are 11030, 12358 and 85585, respectively. |
| transport-model-forms | gomodel:YeastPathways_PWY3O-1743; #/facts/5; endpoint types: /individuals/6/type; /individuals/5/type; /individuals/12/annotations / #/facts/16; endpoint types: /individuals/6/type; /individuals/4/type; /individuals/11/annotations | supports | The source links GO:0004476 to CHEBI:57634 with RO:0002234. GO_REF:0000123 and SGD_PWY:PWY3O-1743 identify this as a pathway import. The beta-D-fructofuranose 6-phosphate dianion is the exact source product. The source links GO:0004476 to CHEBI:48066 with RO:0002233. GO_REF:0000123 and SGD_PWY:PWY3O-1743 identify this as an import. This is the neutral mannopyranose phosphate without anomer specificity. Charge normalization and beta specificity have separate evidence. |
| pmi-exchange-spectrum | PMID:1448058; Europe PMC MED, #/resultList/result/0/abstractText, first sentence. / Europe PMC MED, #/resultList/result/0/abstractText, sentences 2 and 3. | supports | The authors used phase-sensitive two-dimensional carbon-13 exchange NMR with hexose phosphates enriched at C2. The abstract describes yeast phosphomannose isomerase and does not identify a species, strain or sequence. Only one pair of isomerization cross-peaks was reported. The pair connects the C2 signals of beta-D-mannose 6-phosphate and beta-D-fructose 6-phosphate. The authors infer reversible conversion between the two beta forms. |
| pmi-channeling-limits | PMID:1448058; Europe PMC MED, #/resultList/result/0/abstractText, last sentence. | supports | The authors propose that beta-fructose 6-phosphate could pass directly between enzymes. The spectrum concerns reversible isomerization and does not measure intracellular channeling or the direction of net flux. |
| beta-fructose-phosphate | CHEBI:57634; ChEBI 255, selected_rows/CHEBI:57634, definition, label, rdfs:subClassOf, chemrof:charge and generalized_empirical_formula. | supports | CHEBI:57634 designates the beta-D-fructofuranose 6-phosphate dianion. Its formula is C6H11O9P and its charge is −2. The class is a child of CHEBI:61527, the anomer-unspecified fructofuranose phosphate dianion used by Rhea. |
| early-mannose-specificity | PMID:4570473; pp. 2232–2233, Summary and Results, Tables I and II, especially experiments 4 and 5. PDF extraction lines 10–18 and 176–196. / p. 2234, Discussion, first paragraph, PDF extraction lines 260–271. | supports | The beta anomer of mannose 6-phosphate supported fructose 6-phosphate formation by yeast phosphomannose isomerase. An excess of the alpha form gave little if any inhibition. The authors concluded that the isomerase itself did not catalyze anomer exchange. The authors left fructose 6-phosphate anomer specificity for further study. Demonstrating beta specificity on the mannose side does not measure the fructose product anomer. |
| tritium-entry-and-loss | PMID:8203152; Europe PMC MED, #/resultList/result/0/abstractText, first two sentences. / Europe PMC MED, #/resultList/result/0/abstractText, third sentence and meshHeadingList/meshHeading/0/descriptorName. | supports | The authors used mannose labeled with tritium at C2. After phosphorylation, conversion to fructose 6-phosphate removes the label. Retained radioactivity can therefore depend on metabolism after entry. The wild-type yeast result supports entry of hexose without phosphorylation during transport. MEDLINE indexes S. cerevisiae. The abstract does not identify a specific carrier, kinase or strain. |
| permeabilized-yeast-product | PMID:7021369; Europe PMC MED, #/resultList/result/0/abstractText, first sentence and meshHeadingList/meshHeading/1/descriptorName. | supports | The authors report conversion of mannose to mannose 6-phosphate by hexokinase in permeabilized yeast. The study is indexed for S. cerevisiae. The abstract does not name an isozyme, distinguish product anomers or specify the analytical readout. |
| glucokinase-d308 | PMID:17248750; p. 728, Table 1, D308. p. 730, Table 2, paired strain row including D308, columns 1–4 and legend. | supports | D308 carries hxk1-2 and hxk2-2. The row with P1 and P2 activities absent and glucokinase retained scores positive for glucose, mannose and galactose and negative for fructose. These are plate growth scores, without an uptake measurement. |
| hxk2-product-readout | PMID:2674934; p. 222, Table II, Mannose row, column headings and both footnotes. See Methods, p. 220. | supports | The reported specific activities of 133 and 211 units/mg for wild-type and short Hxk2 were calculated from maximum velocities and enzyme concentrations. The uncertainties on Km are deviations from fitted lines. This table contains no direct sugar-product measurement. |
| hxk2-mass-and-material | PMID:2674934; pp. 220–221, Gel Filtration, Fig. 4 and Results on enzyme size. / p. 220, Gel Filtration, purchased proteolyzed enzyme. p. 221, Fig. 4. p. 223, final Discussion paragraph. | supports | Gel filtration at pH 8 gave apparent masses of 121 kDa for wild-type Hxk2 and 51 kDa for the short form, interpreted as dimer and monomer. The samples differed in protein concentration. Their assembly during the separate mannose assay was not determined. The additional Sigma C302 comparator in gel filtration was proteolyzed. The authors distinguish it from the genetically shortened enzyme. This comparison does not establish the N-terminal state of a C-302 sample in a different paper. |
| hxk2-control-background | PMID:2674934; p. 218, Strains and Plasmids. Table III, p. 222, YEp420 row and footnotes. / p. 222, Table III, all six rows and footnotes. Compare Table IV, activity footnote. | supports | The yeast strains were isogenic to S288C, with gal2 in the stated background. The chromosomal hxk1 hxk2 double null with the vector alone grew on glucose but failed to grow on mannose or fructose. The study does not report a GLK1 deletion. All five strains bearing a wild-type or shortened HXK2 plasmid grew on mannose. The YEp420 control did not. The growth readout was turbidity. Even for cells grown on mannose the enzyme activity column in Table IV was measured with fructose. |
| hxk2-uptake-hypothesis | PMID:2674934; p. 223, Discussion, left column, first paragraph. | supports | The authors recognize mannose as a glucokinase substrate and leave the growth failure unexplained. They suggest impaired mannose import in the absence of hexokinase. They do not measure uptake in this comparison. |
| pmi40-zinc-sites | UniProtKB:P29952; #/features/3, #/features/4, #/features/5, #/features/6 | supports | UniProtKB annotates zinc binding at residues 109, 111, 136 and 281 by similarity (ECO:0000250). These four residue annotations do not imply four ions. The separate cofactor note assigns one zinc per subunit. |
| hexose-pool-comparison | PMID:15520001; pp. 55737–55739, Yeast Strains, Table I and the sampling paragraph. Fig. 2 identifies the assay material. / pp. 55738–55741, Table I and Figs. 2 and 4, PMI40 disruption, 5 versus 1 g/L initial mannose. Fig. 4 uses log2 ratios. | supports | The disrupted strain was a PMI40::HIS3 derivative of CEN.PK113-7A. The deletion series used 15 g/L initial glucose with different amounts of mannose and was sampled after 6 h. The separate control was CEN.PK113-7D, sampled after 4 h. The authors measured individual hexose 6-phosphates enzymatically. The intracellular mannose 6-phosphate signal rose by 1.9 log2 units in the PMI40 disruption background with glucose present. The growth comparison includes controls sampled at a different time. |
| transcript-comparison | PMID:15520001; p. 55739, Table I, five disruption-strain columns and Fig. 1 caption. p. 55740, Genome-wide Analysis. / p. 55739, Table I and last sentences of Transport and Phosphorylation of Hexoses. See Fig. 4, p. 55741. | supports | The horizontal axis of Fig. 1 is residual glucose plus mannose per dry cell mass. Across the five initial mannose conditions the residual values are 1.0, 3.6, 6.8, 21 and 24 g/g. The authors excluded the lowest initial condition from the statistical analysis because of a diauxic shift. The authors relate HXK1 and GLK1 expression to the HXT6 profile and HXK2 expression to the HXT4 profile. Residual glucose, residual mannose and growth differed across the series. A similar profile cannot assign the transporter supplying an individual kinase. |
| hxt1-mixed-sugar-series | PMID:15520001; p. 55739, Fig. 1, filled diamonds on the right axis, and Transport and Phosphorylation of Hexoses. | supports | HXT1 RNA increased across the residual hexose series in the PMI40 disruption. The right-hand scale applies to HXT1 alone. Neither extracellular sugar remained fixed at sampling. This plot does not establish direct promoter regulation by mannose. |
| hxt5-mixed-sugar-series | PMID:15520001; p. 55739, Fig. 1, filled squares on the left axis. Table I and Transport and Phosphorylation of Hexoses. | supports | The HXT5 RNA signal was higher at the lowest residual hexose level than at the next level and rose again at the two highest levels. This response was not monotonic. The high values occurred as growth slowed. |
| hxt1-entrez | Entrez:856494; Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version. | supports | NCBI Gene assigns HXT1 (YHR094C, SGD S000001136) to S. cerevisiae S288C, taxon 559292. It lists the transcript NM_001179224.1 and protein NP_011962.1. The cross-references include P32465. |
| hxt1-reference | UniProtKB:P32465; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/23, #/uniProtKBCrossReferences/5 / #/references/0, #/features/33, #/features/34, #/uniProtKBCrossReferences/1, #/sequence/length | supports | The S288C HXT1 entry links YHR094C to GeneID 856494, SGD S000001136 and RefSeq NP_011962.1 on NM_001179224.1. The reviewed reference protein has 570 residues. P32465 is 570 residues long. Reference 1 is the 1991 study. The record marks sequence conflicts at positions 70 and 469 for AAA34700 and links AAA34700.1 to M82963. These discrepancies preclude assuming that the published translation and the current reference are identical. |
| hxt1-annotation | UniProtKB:P32465; #/comments/2/subcellularLocations/0, #/uniProtKBCrossReferences/37 / #/comments/0, #/uniProtKBCrossReferences/42, #/uniProtKBCrossReferences/46 | supports | The reviewed entry describes a multipass membrane protein. The SGD annotation for HXT1 specifies the plasma membrane (GO:0005886, IDA). This location annotation alone does not identify the transported sugar. The reviewed function includes mannose transport. SGD attributes mannose transporter activity by author statement and involvement in mannose transport by mutant phenotype. The two annotations answer different questions. |
| hxt1-glucose-comment | UniProtKB:P32465; #/comments/4 | supports | The induction comment describes repression at high glucose without specifying the comparison or growth stage. It does not establish the direction of an effect of mannose in the PMI40 disruption series. |
| hxt5-entrez | Entrez:856496; Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version. | supports | NCBI Gene assigns HXT5 (YHR096C, SGD S000001138) to S. cerevisiae S288C, taxon 559292. It lists the transcript NM_001179226.1 and protein NP_011964.1. The cross-references include P38695. |
| hxt5-reference | UniProtKB:P38695; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/18, #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/4 | supports | The S288C HXT5 entry links YHR096C to GeneID 856496, SGD S000001138 and RefSeq NP_011964.1 on NM_001179226.1. The reviewed reference protein has 592 residues. |
| hxt5-annotation | UniProtKB:P38695; #/comments/2/subcellularLocations/0, #/uniProtKBCrossReferences/35 / #/comments/0, #/uniProtKBCrossReferences/39 | supports | The reviewed entry describes a multipass membrane protein. The SGD annotation for HXT5 specifies the plasma membrane (GO:0005886, HDA). This location annotation alone does not identify the transported sugar. The function comment concerns probable glucose transport. The separate SGD mannose transporter annotation uses mutant phenotype evidence. It gives no rate or affinity. |
| hxt7-entrez | Entrez:851943; Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version. | supports | NCBI Gene assigns HXT7 (YDR342C, SGD S000002750) to S. cerevisiae S288C, taxon 559292. It lists the transcript NM_001180650.3 and protein NP_010629.3. The cross-references include P39004. |
| hxt7-reference | UniProtKB:P39004; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/23, #/uniProtKBCrossReferences/4 | supports | The S288C HXT7 entry links YDR342C to GeneID 851943, SGD S000002750 and RefSeq NP_010629.3 on NM_001180650.3. The reviewed reference protein has 570 residues. |
| hxt7-annotation | UniProtKB:P39004; #/comments/1/subcellularLocations/0, #/uniProtKBCrossReferences/36 / #/comments/0, #/uniProtKBCrossReferences/40 | supports | The reviewed entry describes a multipass membrane protein. The SGD annotation for HXT7 specifies the plasma membrane (GO:0005886, IDA). This location annotation alone does not identify the transported sugar. The high-affinity function statement concerns glucose. The mannose transporter activity annotation is an SGD traceable author statement. Neither supplies a mannose Km. |
| gal2-reference | UniProtKB:P13181; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/23, #/uniProtKBCrossReferences/7 | supports | The S288C GAL2 entry links YLR081W to GeneID 850770, SGD S000004071 and RefSeq NP_013182.1 on NM_001181968.1. The reviewed reference protein has 574 residues. |
| gal2-annotation | UniProtKB:P13181; #/comments/1/subcellularLocations/0, #/uniProtKBCrossReferences/36 / #/comments/0, #/uniProtKBCrossReferences/37, #/uniProtKBCrossReferences/38, #/uniProtKBCrossReferences/39 | supports | The reviewed entry describes a multipass membrane protein. The SGD annotation for GAL2 specifies the plasma membrane (GO:0005886, IDA). This location annotation alone does not identify the transported sugar. The function statement concerns facilitated galactose transport. SGD annotations identify glucose and galactose activities. A broader ancestral symport annotation does not establish a proton requirement for mannose uptake. |
| hxt5-reporter | PMID:24150937; Sheet1, row 794, YHR096C HXT5. Headers F1, K1, P1, U1, V1 and AA1. | supports | The control, DTT, peroxide, Pup2-DAmP and MA3 calls are cell periphery. The starvation entry U794 includes both vacuole and cell periphery. Starvation abundance values are NA. A localization label does not establish transport at that site. |
| gal2-reporter | PMID:24150937; Sheet1, row 3536, YLR081W GAL2. Compare F3536, K3536, P3536, U3536, V3536 and AA3536. | supports | The control and MA3 calls are below threshold. The DTT, peroxide and starvation calls are cytosol. The Pup2-DAmP entry lists cell periphery and vacuole. The worksheet does not distinguish intact Gal2 from a fluorescent fragment. |
| transport-reporter-method | DOI:10.1093/nar/gkt933; p. D726, construction of the yeast collection and fluorescence measurements. | supports | LoQAtE localizations refer to C-terminal GFP fusions expressed under the natural promoter. Fluorescence intensity and localization were scored separately. |
| free-mannose-transport | RHEA:78392; Rhea 142, rh:78391 rh:directionalReaction rh:78392 and rh:78393. See rh:equation, rh:isTransport and rh:status. | supports | RHEA:78392 represents D-mannose(out) =&gt; D-mannose(in). Its reverse is RHEA:78393. The approved transport equation contains one neutral sugar on each side. It does not identify a yeast carrier or establish physiological irreversibility. |
| transport-in-and-out | RHEA:78392; Rhea 142, rh:78392 rh:substrates rh:78391_L, rh:contains1 rh:Participant_78391_compound_5591_out, rh:location and rh:compound. / Rhea 142, rh:78392 rh:products rh:78391_R, rh:contains1 rh:Participant_78391_compound_5591_in, rh:location and rh:compound. | supports | The substrates side assigns one Compound_5591 to location Out. The compound points to CHEBI:4208 with formula C6H12O6 and charge zero. The products side assigns one Compound_5591 to location In. The compound points to CHEBI:4208 with formula C6H12O6 and charge zero. |
| hxt1-uptake-comparison | PMID:2046678; pp. 3804–3805, Strains and Table 1. p. 3811, Fig. 7B–C strain key. / p. 3809, upper right, comparison on mannose. p. 3811, Fig. 7B, filled and open squares. | supports | The authors identify the LBY and YPH strains as S288C background. Fig. 7B compares YPH500 with LBY202 lacking HXT1. Panel C compares LBY403 lacking SNF3 with LBY203 lacking both genes. These are different comparisons. The authors report about a 50% decrease in mannose transport in the HXT1 disruption strain relative to wild type after growth on mannose. Uptake persisted. This is a whole-cell difference and does not measure an intrinsic affinity of isolated Hxt1. |
| hxt1-substrate-label | PMID:2046678; pp. 3804 and 3806, Materials and Growth and hexose transport assays. Fig. 7, p. 3811. / p. 3806, Growth and hexose transport assays, last substrate in the list. Fig. 7, p. 3811. | supports | Zero-trans influx of tritium-labeled D-mannose was monitored by scintillation. Fig. 7 identifies the substrate as mannose but its velocity unit names glucose. The substrate assignment follows the tracer, the Results and the panel descriptions. The HXT1 comparison used D-mannose labeled with tritium at C2. The assay measures cell-associated label. The reported comparison does not partition the label between intracellular chemical species. |
| hxt1-historical-sequence | PMID:2046678; p. 3806, Nucleotide sequence accession number. Compare p. 3807, DNA sequence analysis. / p. 3807, DNA sequence analysis. pp. 3808–3809, Figs. 3 and 4. p. 3811, Discussion. | supports | The paper prints M38709 as the sequence accession. Its predicted 569-residue product is the historical sequence assignment. The accession alone does not reconcile the current sequence cross-reference. The reported HXT1 reading frame encodes 569 residues. The discussion considers a transporter and an alternative sensing role. The disruption phenotype alone cannot distinguish transport by the named protein from an effect on other uptake components. |
| hxt1-uptake-after-mannose | PMID:2046678; p. 3809, Results, mannose transport paragraph across columns. Fig. 7A on p. 3811. | supports | In YPH500, the authors detected high-affinity mannose uptake after growth on mannose. Following growth on glucose they detected low-affinity uptake without the high-affinity component. The authors leave induction and relief of repression as alternatives. |
| hxt1-promoter-limit | PMID:2046678; pp. 3809 and 3811–3812, HXT1 promoter reporter and Fig. 8B and D. | supports | The multicopy HXT1 promoter reporter rose transiently after transfer to fresh glucose medium. A similar profile occurred with raffinose. The authors considered a response to resumed growth as well as a response to sugar. This experiment does not isolate a mannose signal. |
| hxt5-affinity-bound | PMID:11748728; Europe PMC MED, #/resultList/result/0/abstractText, first sentence. | supports | The authors report a mannose Km greater than 100 mM for Hxt5. They give glucose and fructose values of 10 and 40 mM respectively. The abstract supplies a lower bound on the mannose Km and no uncertainty estimate for it. |
| hxt5-slow-growth | PMID:11748728; Europe PMC MED, #/resultList/result/0/abstractText, flux, growth, Northern and GFP observations. | supports | The carbon flux result concerns glucose. Hxt5 expression increased under slow growth and after depletion of a fermentable carbon source. The suggested reserve role concerns glucose. This does not quantify the contribution to mannose flux. |
| hxk2-loss-and-mannose-entry | PMID:11073928; PMC111426, zero-trans influx method and text immediately before Fig. 1. Compare the glucose axes and legend. / PMC111426, paragraph immediately after Fig. 1, first two sentences. | supports | In glucose-grown cells during exponential growth, the HXK2 deletion strain showed an additional high-affinity mannose uptake component. The authors report this result without showing the mannose data. The values plotted in Fig. 1 concern glucose. After glucose exhaustion the authors found no difference in mannose transport kinetics between wild type and the HXK2 deletion strain. They report an approximate mannose Km of 14 mM. That value describes cellular uptake, not phosphorylation or a single transporter. |
| hxk2-hxt7-deletion | PMID:11073928; PMC111426, strain definitions for KY114, KY116 and KY168. Fig. 1 legend and following paragraph. | supports | The methods identify KY168 as an HXT7 disruption in KY114. Fig. 1 labels the second gene HXK7, whereas the Results name HXT7 and describe glucose uptake. That double-mutant comparison supplies no Hxt7-specific mannose kinetic constant. |
| hxk2-rna-controls | PMID:11073928; PMC111426, Fig. 2 caption and paragraph before it. | supports | The blots compare CEN.PK113-7D and its HXK2 deletion derivative KY116. Lanes 1 and 2 correspond to exponential growth on glucose. Lanes 3 and 4 correspond to glucose exhaustion. PDA1 controls RNA loading. |
| hxk2-hxt1-rna | PMID:11073928; PMC111426, Fig. 2, HXT1 and PDA1 rows, lanes 1–4. Results above the figure. | supports | During exponential growth on glucose the HXT1 RNA signal was lower in KY116 than in the parent. Both HXT1 signals were weak after glucose exhaustion. This is an expression comparison in a different background from the HXT1 mannose uptake study. |
| hxk2-hxt7-rna | PMID:11073928; PMC111426, Fig. 2, HXT6, HXT7 and PDA1 rows. Results above the figure. | supports | The HXT7 signal in KY116 was greater than in the parent during exponential growth on glucose. After glucose exhaustion the parent had the stronger signal. HXT6 and HXT7 have separate probe rows. |
| ey12-transporter-tests | PMID:21421781; PMC3126430, Table 3, S. cerevisiae entries, protein identifiers. Table 2, corresponding expression plasmids. / PMC3126430, Tables 1 and 2. Results, paragraph immediately before Table 4. | supports | The study identifies the HXT7 and GAL2 proteins as P39004 and P13181. These identify the intended gene products without establishing all sequence details or expression levels in EY12. The study compared transporter-expressing derivatives of EY12 with an empty-vector control. The authors emphasize that this modified host differs from ordinary yeast. Growth under each sugar condition depends on transport and subsequent metabolism. |
| ey12-mannose-growth | PMID:21421781; PMC3126430, Table 4, mannose column, empty vector and S. cerevisiae rows. Table footnote and growth assay. / PMC3126430, Table 4, statistical key and HXT13 row. Results below Table 5. | supports | The HXT7 and GAL2 rows give specific growth rates of 0.151 ± 0.014 and 0.173 ± 0.009 per hour on mannose. Both are bold in the table. The vector control failed to double in 48 hours. These are growth rates, without a direct measurement of mannose influx. The authors also report mannose growth for HXT13. That table entry lacks the bold marking used for HXT7 and GAL2. The assay supports comparison on a common carbon source. It cannot rank the intrinsic affinities of these proteins. |
| transport-directions | https://ftp.expasy.org/databases/rhea/tsv/rhea-directions.tsv; Rhea 142 directions file, master 78391, all four columns. | supports | The directional pair is 78392 and 78393. The bidirectional entry is 78394. The graph uses 78392 to represent entry. |
| carrier-probe-assignment | https://ftp.ncbi.nlm.nih.gov/geo/platforms/GPLnnn/GPL90/annot/GPL90.annot.gz; GPL90 annotation of 9 August 2016, 4430_at and 4432_at, Gene symbol, Gene ID and Platform_ORF. Compare 6128_f_at and 6129_f_at. | supports | The two probes map to HXT1, YHR094C, GeneID 856494 and HXT5, YHR096C, GeneID 856496 respectively. The HXT6 and HXT7 family probes have similar profiles and were excluded from gene-specific inferences. |
| carrier-rna-replay | https://ftp.ncbi.nlm.nih.gov/geo/series/GSE1nnn/GSE1938/matrix/GSE1938_series_matrix.txt.gz; GSE1938 matrix, 9335 probes and GSM34752–GSM34766. Sample titles, 4430_at and 4432_at. Compare GSM34758–60 with GSM34764–66. | supports | After chip and probe median normalization, the log2 changes in mean signal at 5 versus 1 g/L initial mannose were +4.989 for HXT1 and +3.847 for HXT5. Across all five initial concentrations in ascending order the HXT5 means were 1.078, 0.301, 0.491, 1.168 and 4.329. The authors excluded the lowest condition from statistical comparisons. |
| hxk2-blot-image | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a7e9/111426/6aa14e8ae7b8/jb2300661002.jpg; PMC111426, Figure 2, lanes 1–4, HXT1, HXT5, HXT6, HXT7 and PDA1. | supports | The HXT1 band is stronger in lane 1 than in lane 2. Both later bands are weak. HXT7 is stronger in lane 2 than lane 1 and in lane 3 than lane 4. Loading and band intensity were checked visually. The blot provides no quantitative HXT5 effect here. |
| ey12-growth-image | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a69a/3126430/be5951cdc1ea/zam9991020560002.jpg; PMC3126430, Table 4 image, mannose column for the vector and the HXT7, GAL2 and HXT13 constructs. | supports | The table emphasizes HXT7 and GAL2 in bold. HXT13 lacks that marking. The control is below the growth threshold. These are whole-cell growth results. |
| mig1-labeled-product | PMID:1332548; Europe PMC MED, #/resultList/result/0/abstractText, sentences 1–3. | supports | The authors report making tritium-labeled mannose 6-phosphate with purified yeast hexokinase and ATP. The labeled phosphate was retained on the anion exchanger. The abstract does not identify the yeast species, kinase isozyme or product anomer. |
| mig1-w303-viability | PMID:32948893; Sec10, Par16 and Par18, Fig. 3A, Mannose, vector control. See also Sec9, Par13. | supports | The double hexokinase deletion with vector retained an early Mig1 response and was described as viable after the mannose shift. Survival during observation does not establish sustained growth on mannose or direct sugar-phosphate detection. |
| mig1-w303-complement | DOI:10.1007/s00438-020-01715-4; Supplementary Information 1, strain table, FRY2169 and FRY2279–2282. | supports | The double hexokinase deletion with Mig1-GFP is the parent of the vector, HXK1, HXK2 and GLK1 plasmid series, respectively. The extra kinase is expressed from the TDH3 promoter. The constructs carry a separate fluorescent reporter. |
| mig1-w303-markers | DOI:10.1007/s00438-020-01715-4; Supplementary Information 1, strain table, YSH202, YSH297, YSH310, YSH327 and FRY2166–2169. | supports | The W303-1A parent and its HXK1, HXK2 and double deletion derivatives each have a corresponding strain with Mig1-GFP and the Nrd1-mCherry nuclear marker. FRY2169 retains GLK1. |
| mig1-early-signal | PMID:32948893; Fig. 2D, Mannose, WT and three deletion genotypes. Sec9, Par13. | supports | The mean early maximum of the localization index was about 0.45 in wild type, 0.436 without Hxk1, 0.531 without Hxk2 and 0.332 in the double deletion. The double mutant retained an early response. |
| mig1-selection | PMID:32948893; Sec10, Par16, Par18–19 and Fig. 3. | supports | The double mutant retains endogenous Glk1. High hexokinase expression impaired survival in mannose, especially with Hxk2. The study used a separate fluorescence signal as a proxy for expression. Viable cells can therefore represent a selected subset. |
| mig1-extra-kinases | PMID:32948893; Fig. 3A, Mannose, labels above the four columns. Sec10, Par17. / Fig. 3B, Mannose, labels above the four columns. Sec10, Par19–20. | supports | The reported means of the early Mig1-GFP maxima were 0.324 with vector, 0.531 with extra Hxk2, 0.512 with Hxk1 and 0.420 with extra Glk1. The vector baseline includes chromosomal GLK1. Late means were 0.134 with vector, 0.158 with Hxk2, 0.203 with Hxk1 and 0.125 with extra Glk1. The authors describe recovery of shuttling for the hexokinases. The Hxk2 group is sparse and its late mean is close to the vector value. |
| mig1-late-signal | PMID:32948893; Fig. 2E, Mannose, WT and three deletion genotypes. Sec9, Par14–15. | supports | From 240 to 480 minutes, the means were 0.196 for wild type, 0.187 without Hxk1, 0.134 without Hxk2 and 0.113 without either hexokinase. The latter two groups approached their pre-shift baselines. |
| mig1-shortened-hxk2 | PMID:37196001; Results, sec009, Fig. 5A–F. Compare sec011 and S9A legend. | supports | The Hxk2 variant missing residues 7–16 accumulated in nuclei in both glucose conditions. A separate Hxk2 pulldown did not recover tagged Mig1 above background. These data challenge a simple nuclear exclusion model. They do not test the Hxk2 preparation missing the first 15 residues. |
| mig1-promoter-strains | DOI:10.1007/s00438-020-01715-4; Supplementary Information 1, strain table, FRY2325, FRY2328, FRY2331 and FRY2334. | supports | HXK1 promoter–Citrine strains branch from YSH202, YSH297, YSH310 and YSH327, respectively. They are separate from the Mig1-GFP series. The HXK1 deletion removes the native kinase but leaves the promoter reporter available for measurement. |
| mig1-mannose-promoter | PMID:32948893; Sec11, Par21 and Par24–25. Fig. 4B, Mannose, labels above the four groups. / Sec11, Par25 and Fig. 4B, WT and hxk1 deletion across the three sugars. | supports | The late HXK1 promoter–Citrine labels read 287 for wild type, 730 for HXK1 loss, 1300 for HXK2 loss and 622 for the double deletion. The labels and axis differ in scale. The corresponding ratios to wild type are about 2.54, 4.53 and 2.17. The reporter rose on HXK1 deletion after a shift to mannose. In glucose and fructose the authors found similar signals for the single HXK1 deletion and wild type. Removing HXK1 in the HXK2 deletion background lowered the mannose response. |
| mig1-decoupling | PMID:32948893; Sec12, Par30. Compare Figs. 2E and 4B, Mannose, hxk1 deletion. | supports | In mannose, the strain lacking Hxk1 retained nuclear Mig1-GFP in the imaging series, while a separate reporter strain lacking Hxk1 showed expression from the HXK1 promoter. Nuclear localization alone did not predict repression. |
| mig1-prior-regulation | PMID:11311123; Europe PMC MED, #/resultList/result/0/abstractText, sentences 1–4. | supports | The study reports HXK2 expression during growth on mannose, fructose or glucose. The regulatory comparisons implicate Hxk2 in glucose-dependent repression of HXK1 and GLK1. The glucose result cannot specify the response to mannose. |
| mig1-nuclear-model | PMID:11311123; Europe PMC MED, #/resultList/result/0/abstractText, nuclear localization and mobility-shift statements. | supports | The authors attribute glucose-dependent regulation to a nuclear Hxk2 function based on a truncated protein and electrophoretic mobility shifts. The abstract does not identify the removed residues or demonstrate direct binding of isolated Hxk2 to DNA. |
| mig1-rna-design | PMID:37196001; Results, sec012 and Fig. 11A–E legend. Methods, sec025, RNA-Seq sample preparation and analyses. | supports | The authors analyzed three independent cultures per group and estimated transcript abundance with kallisto. The legend gives q &lt; 0.05 while Methods state a false discovery rate threshold of 0.01%. Comparisons here use descriptive means from the deposited workbook. |
| mig1-sample-order | DOI:10.1371/journal.pgen.1010745.s015; Readme, A3:B7. RNAseq-tpm, C1:N1 and A2084:N2084. | supports | Columns C–E and F–H give MSY1212 at 2% glucose and two hours after a shift to 0.05%. I–K and L–N give MSY1255, labeled hxk2 deletion, under the same conditions. All six deletion samples have zero reported TPM for HXK2. |
| mig1-strain-table | DOI:10.1371/journal.pgen.1010745.s013; S1 Table, Strain column, all 14 entries, especially the MSY1212 and MSY1475 rows. | supports | The strain list includes MSY1212. It omits MSY1255, the deletion strain named by the RNA workbook. Other rows with HXK2 deletions cannot supply the missing genotype. Exact background matching remains unverified from these tables. |
| mig1-emi2-rna | DOI:10.1371/journal.pgen.1010745.s015; RNAseq-tpm, A1420:N1420. Triplicate groups C–E, I–K, F–H and L–N, keyed in Readme A4:B7. / RNAseq-tpm, A1420:N1420 and A2084:N2084. Compare C–E with I–K and with J–K alone. Readme, A4:B7. | supports | EMI2 (YDR516C) averaged 40.47 TPM in wild type and 87.05 in the deletion at high glucose. After restriction the means were 67.72 and 59.15. The ratios of deletion to wild-type triplicate means were 2.15 and 0.87, respectively. Column I is S10, with zero HXK2 TPM. With the workbook grouping, the high-glucose EMI2 ratio is 2.151. Excluding S10 gives 2.210 from two deletion samples. The direction is unchanged. This sensitivity check cannot verify sample identity. |
| mig1-global-response | PMID:37196001; Results, sec012, Fig. 11C–F and S11A–B legend, pgen.1010745.s012. | supports | The authors found differences for selected genes, including HXK1, while the broad glucose response persisted in cells lacking HXK2. They discuss compensation for kinase loss. These comparisons do not establish direct transcriptional control by Hxk2. |
| mig1-ena-conflict | DOI:10.1371/journal.pgen.1010745; PRJNA885127, ENA read_run, columns run_accession, experiment_accession, sample_accession, library_name, strain, sample_title and experiment_title. Compare S10 through S12. | supports | All 12 libraries list strain S288c. All experiment titles match the workbook. S10 (SRR21743028, SRX17738609) is labeled hxk2-high replicate 1 but links to wild-type BioSample SAMN14306110. S11 and S12 link to the deletion BioSample SAMN14306114. |
| mig1-emi2-reference | UniProtKB:Q04409; #/genes/0, #/sequence/length and #/uniProtKBCrossReferences/3, /15 and /18. / #/primaryAccession, #/secondaryAccessions/0 and #/genes/0. | supports | The 500-residue S288C Emi2 entry maps YDR516C to GeneID 852128, SGD S000002924 and NP_010804.3. This is a reference identity. It does not identify the allele used for the promoter assay. The Swiss-Prot links Q04409 and D6VTD7 at the EMI2 locus resolve to one reviewed entry. D6VTD7 is a secondary accession. |
| mig1-emi2-locus | Entrez:852128; Gene-track_geneid, Org-ref_db, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db, Gene-commentary_accession and Dbtag. | supports | The S288C EMI2 locus is YDR516C, SGD S000002924. Gene 852128 links NM_001180824.3 with NP_010804.3 and lists Q04409 among its Swiss-Prot references. |
| mig1-hxk1-rna | DOI:10.1371/journal.pgen.1010745.s015; RNAseq-tpm, A1848:N1848. Triplicate groups C–E, I–K, F–H and L–N, keyed in Readme A4:B7. / RNAseq-tpm, A1848:N1848 and A2084:N2084. Compare C–E with I–K and with J–K alone. Readme, A4:B7. | supports | HXK1 (YFR053C) averaged 165.35 TPM in wild type and 780.84 in the deletion at high glucose. After restriction the means were 312.30 and 269.68. The ratios of deletion to wild-type triplicate means were 4.72 and 0.86, respectively. Column I is S10, with zero HXK2 TPM. With the workbook grouping, the high-glucose HXK1 ratio is 4.722. Excluding S10 gives 4.982 from two deletion samples. The direction is unchanged. This sensitivity check cannot verify sample identity. |
| mig1-reverse-test | PMID:37196001; Results, sec011, comparisons of mig1 deletion to wild type and the Hxk2-V5 pulldown. | supports | Removing Mig1 did not prevent Hxk2 nuclear accumulation during glucose limitation. The authors did not detect enrichment of tagged Mig1 over background in the pulldown. This tests a different direction and carbon source from the mannose imaging series. |
| mig1-hxt1-rna | DOI:10.1371/journal.pgen.1010745.s015; RNAseq-tpm, A2533:N2533. Triplicate groups C–E, I–K, F–H and L–N, keyed in Readme A4:B7. / RNAseq-tpm, A2533:N2533 and A2084:N2084. Compare C–E with I–K and with J–K alone. Readme, A4:B7. | supports | HXT1 (YHR094C) averaged 249.56 TPM in wild type and 69.96 in the deletion at high glucose. After restriction the means were 1.27 and 0.58. The ratios of deletion to wild-type triplicate means were 0.28 and 0.46, respectively. Column I is S10, with zero HXK2 TPM. With the workbook grouping, the high-glucose HXT1 ratio is 0.280. Excluding S10 gives 0.276 from two deletion samples. The direction is unchanged. This sensitivity check cannot verify sample identity. |
| mig1-hxt7-rna | DOI:10.1371/journal.pgen.1010745.s015; RNAseq-tpm, A1256:N1256. Triplicate groups C–E, I–K, F–H and L–N, keyed in Readme A4:B7. / RNAseq-tpm, A1256:N1256 and A2084:N2084. Compare C–E with I–K and with J–K alone. Readme, A4:B7. | supports | HXT7 (YDR342C) averaged 96.83 TPM in wild type and 662.13 in the deletion at high glucose. After restriction the means were 165.73 and 179.79. The ratios of deletion to wild-type triplicate means were 6.838 and 1.085, respectively. This is the estimate assigned to HXT7. The table does not establish unique mapping of every read. Column I is S10, with zero HXK2 TPM. With the workbook grouping, the high-glucose HXT7 ratio is 6.838. Excluding S10 gives 7.121 from two deletion samples. The direction is unchanged. This sensitivity check cannot verify sample identity. |
| mig1-hxt-pair | PMID:19087243; Results, Combinatorial regulation of the HXT genes, paragraph beginning with the high affinity pair HXT6 and HXT7. | supports | The authors report only three nucleotide differences between HXT6 and HXT7 and could not separate their transcripts by real-time PCR. They also caution about the array probes. This is an independent reason to check specificity. It does not quantify cross-mapping in the later RNA sequencing study. |
| mig1-glk1-rna | DOI:10.1371/journal.pgen.1010745.s015; RNAseq-tpm, A563:N563. Triplicate groups C–E, I–K, F–H and L–N, keyed in Readme A4:B7. / RNAseq-tpm, A563:N563 and A2084:N2084. Compare C–E with I–K and with J–K alone. Readme, A4:B7. | supports | GLK1 (YCL040W) averaged 127.22 TPM in wild type and 183.75 in the deletion at high glucose. After restriction the means were 1577.86 and 1279.92. The ratios of deletion to wild-type triplicate means were 1.44 and 0.81, respectively. Column I is S10, with zero HXK2 TPM. With the workbook grouping, the high-glucose GLK1 ratio is 1.444. Excluding S10 gives 1.529 from two deletion samples. The direction is unchanged. This sensitivity check cannot verify sample identity. |
| mig1-hxk2-identity | UniProtKB:P04807; UniProtKB P04807 version 236, genes[0] and uniProtKBCrossReferences[26, 29]. | supports | The reviewed yeast entry identifies the HXK2 product at YGL253W and links GeneID 852639 and SGD S000003222. |
| mig1-glk1-locus | Entrez:850317; NCBI Gene XML, Gene-track_geneid and Gene-ref fields for locus, locus-tag and SGD Dbtag. | supports | Gene 850317 is GLK1 at YCL040W in S288C. Its SGD identifier is S000000545. |
| mig1-reporter | PMID:32948893; PMC7524853.1, Sec11, Par21 and Fig. 4B legend. | supports | A destabilized fluorescent reporter under the HXK1 promoter was compared in wild type and hexokinase deletion strains following a shift from ethanol to the named hexose. It measures promoter output, separately from enzyme activity. |
| mig1-hxk1-identity | UniProtKB:P04806; UniProtKB P04806 version 236, genes[0] and uniProtKBCrossReferences[21, 24]. | supports | The reviewed yeast entry identifies the HXK1 product at YFR053C and links GeneID 850614 and SGD S000001949. |
| mig1-hxk1-locus | Entrez:850614; NCBI Gene XML, Gene-track_geneid and Gene-ref fields for locus, locus-tag and SGD Dbtag. | supports | Gene 850614 is HXK1 at YFR053C in S288C. Its SGD identifier is S000001949. |
| mig1-shuttling | PMID:32948893; Sec9, Par12 and Fig. 2A–C, wild type. Par14–15. | supports | On shifting wild-type cells from ethanol to a hexose, nuclear Mig1-GFP peaked within about 30 minutes and then declined. The time series shows shuttling between nucleus and cytosol. On return to ethanol the fusion redistributed to the cytoplasm. |
| mig1-measurement | PMID:32948893; Sec5, Par8, localization equation. Sec9, Par12 and Fig. 2A–E legend. | supports | The equation uses median nuclear fluorescence divided by median whole-cell fluorescence minus one. The caption calls this a fraction. The early statistic is the maximum in the first 60 minutes and the late statistic is the mean from 240 to 480 minutes. Points are individual cells. |
| mig1-atlas | PMID:24150937; Sheet1 row 1 headers, A1441, B1441, F1441, K1441, P1441, U1441, V1441 and AA1441. | supports | The YGL035C row identifies Mig1. The atlas calls the nucleus in the control and four other columns. Pup2-DAmP has a distinct vacuole and cytosol call. The workbook does not contain a mannose time course. |
| mig1-compartments | UniProtKB:P27705; #/comments/2/subcellularLocations/0 and #/uniProtKBCrossReferences/39. / #/uniProtKBCrossReferences/37. | supports | The reviewed record lists the nucleus and links GO:0005634 to a direct assay annotation from SGD. The entry does not specify which sugar was present for each localization. The GO:0005737 annotation from SGD concerns cytoplasm. The more specific cytosolic assignment here relies on the imaging results. |
| mig1-identity | UniProtKB:P27705; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/6, /21 and /24. | supports | The reviewed S288C MIG1 product has 504 residues. YGL035C maps to SGD S000003003, GeneID 852848 and RefSeq NP_011480.1 on NM_001180900.1. |
| mig1-sugar | CHEBI:4208; ChEBI 255, CHEBI:4208 definition, formula, rdfs:subClassOf CHEBI:16024. | supports | The participant names the six-membered ring form of D-mannose. An assay reported for total mannose does not by itself identify a ring form or anomer. |
| mig1-glk1-identity | UniProtKB:P17709; UniProtKB P17709 version 212, genes[0] and uniProtKBCrossReferences[19, 22]. | supports | The reviewed yeast entry identifies the GLK1 product at YCL040W and links GeneID 850317 and SGD S000000545. |
| mig1-emi2-constructs | PMID:34354536; pp. 104–106, recombinant protein Methods, first Results section, Figs. 1–2. / pp. 104–105, Immunoblot analysis. p. 107, Fig. 5 legend. | supports | The full BY4741 EMI2 coding region was cloned for N-terminal His6 fusion. Fig. 2 shows the purified recombinant fraction and the empty-vector extract. The sequence comparison refers to the 500-residue Q04409 reference. The expression comparison used chromosomal C-terminal Emi2-GFP under its own promoter in BY4741 and the corresponding HXK2 deletion derivative. Tubulin was the loading control. This reporter differs from the purified His6 fusion. |
| mig1-lacZ | PMID:9832517; pp. 1379–1380, Tables 1–2. p. 1388, Fig. 10A and G and caption. | supports | The HXK1 and HXT1 promoter fusions are pBM3513 and pBM2636. The plotted beta-galactosidase activities are means from two or three independent transformants. The dark bars represent 4% glucose. The other condition combines glycerol with 0.05% glucose. |
| mig1-strain-difference | PMID:9832517; p. 1379, Table 1 and footnotes c–d. Compare legends on pp. 1387–1388. | supports | Figs. 9 and 10 share YM4797, YM4966 and YM4664 as the wild-type and single-deletion comparators. Their double deletions differ. Fig. 9 uses YM4968 and Fig. 10 uses YM4738. Table 1 distinguishes their MIG1 replacements and background markers. |
| mig1-hxk1-lacZ | PMID:9832517; p. 1388, Fig. 10A, dark bars for WT, mig1, mig2 and mig1 mig2. See p. 1386, Results below Table 5. | supports | HXK1 promoter activity in high glucose was 1003 Miller units in wild type, 3774 after MIG1 loss, 1457 after MIG2 loss and 16631 in the double deletion. The authors attribute a clear Mig2 effect to the background lacking Mig1. |
| mig1-array-design | PMID:19087243; Methods, Yeast strains, Microarray experiments and Microarray data analysis. | supports | The array experiment compared BY4742 and congenic strains on 2% glucose with three to five biological replicates per strain. The study used an adjusted significance threshold and at least a twofold expression difference. This is an RNA comparison at a different glucose concentration from the earlier promoter assay. |
| mig1-array-class | PMID:19087243; Results, The degree of Mig1/Mig2 redundancy correlates with gene classification, paragraph naming HXK1. | supports | The authors classify HXK1 with MTH1 and HXT4 in the group repressed by Mig1 alone in their array experiment. A contribution from Mig2 in the earlier promoter assay therefore need not generalize to endogenous HXK1 RNA in these conditions. |
| mig1-reporter-sites | PMID:42845491; Preprint, Results S8, P45–P46 and Fig. 6A caption P202. Methods P76. / Preprint, P45–P46, Fig. 5D discussion and Fig. 6A caption. See P64. | supports | In FY4-derived S288c yeast, glucose repression of an HXK1 promoter reporter across 1 and 128 mM glucose fell from 11.5-fold to 1.6-fold after deletion of four predicted Mig1 sites. Fig. 6A represents three biological replicates. The changes were confined to the reporter. The authors note a growth defect in the mig1 deletion. Mutating the predicted sites in the reporter avoided this growth difference. The comparison does not measure Mig1 occupancy or establish the response on mannose. The study could not measure flux across the full glucose range. |
| mig1-hxk1-array | PMID:19087243; Additional file 1, 1471-2164-9-601-S1.xls, Blad1, A3:I4, A19:I19 and A104. | supports | For YFR053C (HXK1), expression relative to wild type was 2.1 in the mig1 deletion and 2.5 in the double deletion. The redundancy measure is 0.166. These ratios use the same wild-type denominator. The table does not give a direct test comparing the two mutant means. |
| mig1-mig2-identity | UniProtKB:P53035; #/genes/0, #/organism/taxonId, #/sequence/length and #/uniProtKBCrossReferences/8, #/uniProtKBCrossReferences/19, #/uniProtKBCrossReferences/22. | supports | The reviewed 382-residue S288C Mig2 maps to YGL209W, GeneID 852663, SGD S000003177 and NP_011306.1 on NM_001181074.1. |
| mig1-hxt1-locus | Entrez:856494; Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version. | supports | NCBI Gene assigns HXT1 (YHR094C, SGD S000001136) to S. cerevisiae S288C, taxon 559292. It lists the transcript NM_001179224.1 and protein NP_011962.1. The cross-references include P32465. |
| mig1-hxt1-lacZ | PMID:9832517; p. 1388, Fig. 10G, HXT1-lacZ, dark and light bars. See p. 1386, text above Discussion. | supports | High-glucose HXT1 reporter activities were 6100, 4932, 5940 and 2620 Miller units in wild type, mig1, mig2 and the double deletion, respectively. The low-glucose glycerol values were 55, 45, 57 and 28. The authors leave direct binding open. |
| mig1-hxt1-array | PMID:19087243; Results, Combinatorial regulation of the HXT genes by Mig1 and Mig2, final paragraph on HXT1 and HXT3. / Results, Promoters whose activation depend on Mig1 and/or Mig2 are enriched for PAC and rRPE motifs, first paragraph. | supports | HXT1 RNA in the mig1 mig2 double deletion fell to 4% of the wild-type signal on 2% glucose. The authors found no single-mutant effect. They measured HXT1 only on the array. The double deletion result establishes a joint dependence. The authors consider an indirect explanation for lower HXT1 and HXT3 expression involving Rgt1. The expression contrasts cannot establish direct promoter activation by either Mig protein. |
| mig1-hxt1-table | PMID:19087243; Additional file 2, 1471-2164-9-601-S2.xls, Blad1, A3:I4, A51:I51 and A84. | supports | For YHR094C (HXT1), the table displays the mig1 and double-deletion ratios to wild type as 0.6 and 0.0. The Results give 4% for the latter. The one-decimal display cannot establish complete loss of expression. |
| mig1-emi2-lacZ | PMID:9832517; p. 1378, construction of promoter fusions. p. 1380, Table 2, pBM3461. p. 1386, Table 5, row 3. / pp. 1380, 1386–1387, pBM3461 in Table 2, YDR516 in Table 5, Fig. 9C and caption. | supports | The paper labels the glucokinase homolog YDR516. The reporter contains its promoter fused to lacZ. The assay measures beta-galactosidase activity and does not measure Emi2 abundance or catalysis. For the YDR516 promoter fusion the 4% glucose values were below 1, 25, 27 and 317 Miller units in wild type, mig1, mig2 and the double deletion. The corresponding values with glycerol and low glucose were 258, 663, 266 and 523. This assay measured a reporter. |
| mig1-emi2-array | PMID:19087243; Additional file 1, 1471-2164-9-601-S1.xls, Blad1, A3:I4, A40:I40 and A104. | supports | For YDR516C (EMI2), the mig1 and double-deletion expression ratios to wild type are 1.5 and 2.1, with listed P values of 0.093 and 0.013. The single deletion does not meet the stated twofold threshold. The motif flag is not a binding measurement. |
| mig1-fig2-image | https://pmc-oa-opendata.s3.amazonaws.com/PMC7524853.1/438_2020_1715_Fig2_HTML.jpg; Original image, D and E, middle mannose block. | supports | The mean early maximum of the localization index was about 0.45 in wild type, 0.436 without Hxk1, 0.531 without Hxk2 and 0.332 in the double deletion. The double mutant retained an early response. From 240 to 480 minutes, the means were 0.196 for wild type, 0.187 without Hxk1, 0.134 without Hxk2 and 0.113 without either hexokinase. The latter two groups approached their pre-shift baselines. |
| mig1-fig3-image | https://pmc-oa-opendata.s3.amazonaws.com/PMC7524853.1/438_2020_1715_Fig3_HTML.jpg; Original image, A and B, middle mannose block. | supports | The reported means of the early Mig1-GFP maxima were 0.324 with vector, 0.531 with extra Hxk2, 0.512 with Hxk1 and 0.420 with extra Glk1. The vector baseline includes chromosomal GLK1. Late means were 0.134 with vector, 0.158 with Hxk2, 0.203 with Hxk1 and 0.125 with extra Glk1. The authors describe recovery of shuttling for the hexokinases. The Hxk2 group is sparse and its late mean is close to the vector value. |
| mig1-fig4-image | https://pmc-oa-opendata.s3.amazonaws.com/PMC7524853.1/438_2020_1715_Fig4_HTML.jpg; Original image, B, second block of four groups. | supports | The late HXK1 promoter–Citrine labels read 287 for wild type, 730 for HXK1 loss, 1300 for HXK2 loss and 622 for the double deletion. The labels and axis differ in scale. The corresponding ratios to wild type are about 2.54, 4.53 and 2.17. |
| mig1-repression-table | https://pmc-oa-opendata.s3.amazonaws.com/PMC2631581.1/1471-2164-9-601-S1.xls; Blad1, A3:I4, A19:I19, A40:I40 and A104. | supports | For YFR053C (HXK1), expression relative to wild type was 2.1 in the mig1 deletion and 2.5 in the double deletion. The redundancy measure is 0.166. These ratios use the same wild-type denominator. The table does not give a direct test comparing the two mutant means. For YDR516C (EMI2), the mig1 and double-deletion expression ratios to wild type are 1.5 and 2.1, with listed P values of 0.093 and 0.013. The single deletion does not meet the stated twofold threshold. The motif flag is not a binding measurement. |
| mig1-positive-table | https://pmc-oa-opendata.s3.amazonaws.com/PMC2631581.1/1471-2164-9-601-S2.xls; Blad1, A3:I4, A51:I51 and A84. | supports | For YHR094C (HXT1), the table displays the mig1 and double-deletion ratios to wild type as 0.6 and 0.0. The Results give 4% for the latter. The one-decimal display cannot establish complete loss of expression. |
| mig1-array-strains | https://pmc-oa-opendata.s3.amazonaws.com/PMC2631581.1/1471-2164-9-601-S4.xls; Additional file 4, Table S3, Blad1 A1:C3, A6:C13 and A16. | supports | The table lists BY4742, Y14403 (mig1), Y14575 (mig2) and H1447 (mig1 mig2) among eight strains sharing the BY4742 markers. These are distinct from the 1998 promoter comparison strains. |
| mig1-9832517-abstract | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A9832517+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1; Europe PMC MED, #/resultList/result/0, pmid, doi, title and abstractText. | supports | The authors distinguish overlapping repressor effects in budding yeast. The promoter values were read in the original Figures 9 and 10. Both files represent the same study. |
| mig1-42845491-abstract | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A42845491+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1; Europe PMC MED, #/resultList/result/0, pmid, doi, title and abstractText. | supports | The unreviewed study concerns glucose-responsive repression in budding yeast. The article provides the four-site comparison. Both files represent the same study. |

## Limits And Additional Notes

- The tritium study reports synthesis with purified yeast hexokinase in its abstract. It cannot identify the product of either specific isozyme. The earlier growth and transport comparisons still differ in strain and readout.
- The W303 study used separate Mig1-GFP and HXK1 promoter reporters. The localization index is a normalized fluorescence ratio. The late Hxk2 plasmid group in mannose is sparse and survival varied with expression. A viable vector control does not establish sustained growth.
- S3 Table labels MSY1255 as the HXK2 deletion. S1 Table omits this identifier. All twelve ENA experiment titles agree with the workbook and list S288c in the strain field. S10 links to a wild-type BioSample despite a deletion title. The workbook reports zero HXK2 TPM for S10. Excluding it preserves all five directions but cannot authenticate the sample.
- The RNA ratios are descriptive. Methods and the Fig. 11 legend give different false discovery thresholds. The comparison after two hours of glucose restriction differs from glucose exhaustion. An older study could not distinguish HXT6 from HXT7. Unique assignment in the later RNA experiment has not been independently verified.
- The historical promoter figures use different double-deletion strains. The 2% glucose array experiment and the 4% glucose reporter study differ in readout, strain and condition. The HXT1 table displays 0.0 for the double mutant and the text gives 4% of wild type.
- The FY4 reporter study is a preprint. Deleting predicted sites in a reporter tests sequence dependence without establishing occupancy. Its glucose comparison does not extend to mannose. The two abstracts and their corresponding articles are separate representations of the same studies.
- The first nuclear response of Mig1 persisted without either hexokinase. Later shuttling and the measurements of mannose phosphorylation address different events. The truncated proteins used for localization and catalysis differ at their N termini.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T142727Z-yeast-mannose-kinase-expression-and-mig1
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of mannose degradation
started_at: '2026-12-20T14:27:24.464482Z'
finished_at: '2026-12-20T14:27:27.728749Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and reassessed the pathway; no independent
    or human approval is claimed.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: In budding yeast, the initial nuclear response of Mig1 to mannose persisted
  after loss of both hexokinases. Later shuttling depended on Hxk2 at native expression
  levels. Kinase activity, promoter output and sugar-product detection remain distinct.
  The Hxk1 and Hxk2 assay finding remains open.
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
  - path: data/pathways/mannose-degradation.yaml
    sha256: 475e085eff7316c15997880fc3a380ff4067936d0d40136a633fd1769f2531bd
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-expression-and-mitochondrial-localization-1220-application.json
    sha256: 3457769b95c8f7dad3140e877bae65b77ea980857ff9d762d7d716183a4f306c
    role: context
  - path: reviews/structured/20261220T064742Z-yeast-mannose-uptake-and-beta-phosphate-exchange/review.yaml
    sha256: 7ac959ce6cc8025a0df2ff92dd691da5a7b107eb6bc31150e5b4609e392483b3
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
- target_id: gomodel:YeastPathways_PWY3O-1743
  path: data/pathways/mannose-degradation.yaml
  label: mannose degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mannose-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-1743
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
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-expression-and-mitochondrial-localization-1220/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-expression-and-mitochondrial-localization-1220/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 8208.11s (2:16:48)
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/mannose-degradation.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-20T14:27:27.728749Z'
  support: supports
  snapshot_sha256: 475e085eff7316c15997880fc3a380ff4067936d0d40136a633fd1769f2531bd
  summary: The record has 119 top-level edges and 69 references. The three Mig1 localization
    comparisons agree with the W303 strain table and the separate time windows. Extra
    expression of either hexokinase supported late shuttling. Extra Glk1 increased
    the early response only. The promoter studies identify conditional effects of
    Mig1 and Mig2 on HXK1, EMI2 and HXT1. The S288C protein and gene cross-references
    agree with the assignments.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261220T064742Z-yeast-mannose-uptake-and-beta-phosphate-exchange/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-20T14:27:27.728749Z'
  support: context_only
  snapshot_sha256: 7ac959ce6cc8025a0df2ff92dd691da5a7b107eb6bc31150e5b4609e392483b3
  summary: Keep the major finding open. The new reaction-product evidence lacks an
    isozyme assignment. The nuclear localization comparison used a deletion of residues
    7–16 and cannot clarify the mannose assay of the protein missing the first 15
    residues.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-1743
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
  summary: The three Mig1 localization comparisons agree with the W303 strain table
    and the separate time windows. Extra expression of either hexokinase supported
    late shuttling. Extra Glk1 increased the early response only. The promoter studies
    identify conditional effects of Mig1 and Mig2 on HXK1, EMI2 and HXT1. The S288C
    protein and gene cross-references agree with the assignments.
- evidence_id: 1977-genetics-growth
  kind: primary_source
  reference: PMID:17248750
  locator: Publisher PDF, printed pp. 727–730, Tables 1–2 and their legends, and pp.
    742–743, reversion results. DOI 10.1093/genetics/86.4.727.
  support: supports
  snapshot_sha256: b3092269762ca857af20c1f9271d29ec3d699abf738556d165b0ddd5c74d5201
  summary: P1+ P2− GK− and P1− P2+ GK− segregants and the glucokinase-positive double-hexokinase
    mutant D308 each had confluent growth on mannose-supplemented YEP agar in two
    days. The strain deficient for all three tested activities grew on galactose and
    showed no visible growth on mannose after seven days. HXK1 and HXK2 encode P1
    and P2, respectively, in the authors’ genetic interpretation.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: 1977-isozyme-strains
  kind: primary_source
  reference: PMID:332086
  locator: Indian Academy of Sciences item 31314, archived authors’ abstract, single-enzyme
    genetic crosses and P1 versus P2 strain result. DOI 10.1016/0003-9861(77)90544-6.
  support: supports
  snapshot_sha256: a64be2f6587950ed14b97238728159e42bc6bcc783d4dd491551e65ea3a0d6c5
  summary: The abstract reports the mannose phosphorylation ranking for strains carrying
    one hexokinase. The partially purified enzyme ratios concern fructose relative
    to glucose. Quantitative mannose kinetics and assay conditions are unavailable
    from the inspected source.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: 1989-hxk2-assay-recheck
  kind: primary_source
  reference: PMID:2674934
  locator: Original publisher PDF, printed p. 220 assay Methods, pp. 221–222, Table
    II with footnotes, Table IV and its footnote.
  support: supports
  snapshot_sha256: e72b3ff8072316f582b1dd011b1cd1e95184f6d136bdc44161634cc678b76ab3
  summary: Table II gives mannose Km and activity for purified wild-type Hxk2 and
    the first-15-residue deletion. Table IV uses fructose for the activity measurements
    even for cells grown on mannose. The stated assay method does not specify how
    mannose 6-phosphate enters the reported glucose-6-phosphate detection system.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: 1982-c302-mannose
  kind: primary_source
  reference: PMID:7041974
  locator: Printed pp. 1295–1297, Methods, Tables I–II and footnotes.
  support: supports
  snapshot_sha256: 3e9893ea662248cbaa8e5af57ceba5c5b0fd1ec2b28de0b506b6294893d2cbab
  summary: Table II reports forward mannose Km 0.091 ± 0.005 mM and 42% relative velocity
    (glucose reference), with ADP measured via pyruvate kinase/lactate dehydrogenase.
    The reverse mannose-6-phosphate row has Km 0.66 ± 0.10 mM and 95% relative velocity
    (glucose-6-phosphate reference) with ATP detected via glycerol kinase/glycerophosphate
    dehydrogenase.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: 2003-sigma-type
  kind: primary_source
  reference: PMID:12611889
  locator: Printed pp. 18709–18710, abstract and Experimental Procedures, Materials.
  support: supports
  snapshot_sha256: 6e43633dd67c62a2a19016224f587aa85d48d2130f8d58dd701c24fdbfe67540
  summary: The two Sigma preparations are explicitly identified as C-301/PI and C-302/PII.
    The paper’s own quantitative calorimetric experiments used glucose.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: 1985-native-glucokinase
  kind: primary_source
  reference: PMID:3906028
  locator: Original publisher PDF, pp. 2706–2707, Methods, Results, Fig. 1 and Table
    1.
  support: supports
  snapshot_sha256: 1eef199f6a203e5949010cb62847c5efad9a66ce2b3c477ef8c6aebf5aa14f7e
  summary: G-517 glucokinase showed a mannose Km of 0.04 mM using a phosphomannose
    isomerase/phosphoglucose isomerase/glucose-6-phosphate dehydrogenase assay. PI/PII
    were recognized according to fructose/glucose activity. Fig. 1 measured those
    two sugars. Table 1 gives percentages of total glucose-phosphorylating activity.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pmi40-ncbi-gene
  kind: database
  reference: Entrez:856720
  locator: Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD cross-reference
    and organism in the S288C XML.
  snapshot_sha256: 86c338341e8839d6e2819d35efa1baa5b1bfd35bf573d7080de7bfc3f81d5394
  support: supports
  summary: The mapped PMI40 gene at YER003C links to SGD S000000805. The reviewed
    P29952 entry links the same gene and SGD identifiers.
  accessed_at: '2026-12-18T21:18:08.345339Z'
- evidence_id: hxk1-ncbi-gene
  kind: database
  reference: Entrez:850614
  locator: Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD cross-reference
    and organism in the S288C XML.
  snapshot_sha256: 313e63a7bc7892a50bf62512a96d766934a23f6faa751bca0dc7f01f40337693
  support: supports
  summary: The mapped HXK1 gene at YFR053C links to SGD S000001949. The reviewed P04806
    entry links the same gene and SGD identifiers.
  accessed_at: '2026-12-18T21:18:08.345339Z'
- evidence_id: hxk2-ncbi-gene
  kind: database
  reference: Entrez:852639
  locator: Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD cross-reference
    and organism in the S288C XML.
  snapshot_sha256: 26682749cf35dcdb4f7e79cd89d640a2cc6038818fe25141350ab234c4598120
  support: supports
  summary: The mapped HXK2 gene at YGL253W links to SGD S000003222. The reviewed P04807
    entry links the same gene and SGD identifiers.
  accessed_at: '2026-12-18T21:18:08.345339Z'
- evidence_id: glk1-ncbi-gene
  kind: database
  reference: Entrez:850317
  locator: Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD cross-reference
    and organism in the S288C XML.
  snapshot_sha256: 12c4f427d03af5212b0b319965886e089232589079188169a4325fc2d4e7e5d7
  support: supports
  summary: The mapped GLK1 gene at YCL040W links to SGD S000000545. The reviewed P17709
    entry links the same gene and SGD identifiers.
  accessed_at: '2026-12-18T21:18:08.345339Z'
- evidence_id: pmi-assay
  kind: primary_source
  reference: PMID:2002003
  locator: PMC207734, pp. 2006–2010. Table 1, enzyme assays on p. 2007, Table 2 and
    Fig. 4.
  snapshot_sha256: 91f20fbc653b858f9a96420aef71865159e25f9d0af1fa79691f878b4119fe59
  support: supports
  summary: The coupled assay starts with mannose 6-phosphate. The parent and S-40
    extracts differ in activity and heat stability. For mutant cells grown at 37 °C,
    the table prints 0.09 despite the text reporting no detection. The extract assay
    ran at 25 °C. The S-40 growth phenotype distinguishes mixed from single sugars.
  accessed_at: '2026-12-18T21:18:08.345339Z'
- evidence_id: pmi-identity
  kind: primary_source
  reference: PMID:1377774
  locator: PMC364505, pp. 2924–2930. Strain definitions, Fig. 1, 17A complementation,
    Figs. 2–4, disruption, Table 1 and Figs. 6–7.
  snapshot_sha256: 239da516c663f9b946d10f9df5aa52e4ad7b47a35d9df22c57e2f47d86405575
  support: supports
  summary: pSPMI2 restored growth in the mutant segregant, and internal PMI peptides
    map to the predicted protein. S-150-2B showed relative PMI40 RNA of 12.4 on mannose
    and 1.0 on glucose with specific activities of 0.088 and 0.112 respectively. The
    immunoblot showed comparable protein signals.
  accessed_at: '2026-12-18T21:18:08.345339Z'
- evidence_id: pmi-zinc
  kind: primary_source
  reference: PMID:8448139
  locator: Europe PMC indexed abstract truncated at 250 words, opening and pH-dependent
    inhibition sentences.
  snapshot_sha256: e824e1e032ad32260910f5703f3d0cddc72216e0833bd21f3c767cb395bb168d
  support: supports
  summary: The abstract distinguishes zinc dependence from competitive inhibition
    by excess zinc with mannose 6-phosphate as substrate. The authors assigned inhibition
    to Zn(OH)+.
  accessed_at: '2026-12-18T21:18:08.345339Z'
- evidence_id: pmi-reviewed
  kind: database
  reference: UniProtKB:P29952
  locator: Version 199, comments[2], [3] and [7].
  snapshot_sha256: 3cc39b402e428bf0393b0c278e30e37f8403c11e452520b9c5182a0fffebdaea
  support: supports
  summary: The reviewed entry assigns one Zn(2+) per subunit and reports excess zinc
    inhibition and induction by mannose. These annotations alone do not identify the
    level of induction.
  accessed_at: '2026-12-18T21:18:08.345339Z'
- evidence_id: db-y1315-northerns
  kind: primary_source
  reference: PMID:7732723
  locator: pp. 138–141, Fig. 1a–c, Man and Gal lanes and ACT1 controls. Compare the
    caption and general RNA method.
  snapshot_sha256: cf59186ff722186c9e0c1da279cabf8e85fc7ab5896683f5e1ba27a817aa4524
  support: supports
  summary: In DBY1315, mannose versus galactose gave relative signals of 0.11 versus
    2.3 for HXK1 and 1.93 versus 0.06 for HXK2. GLK1 was undetectable versus 2.1.
    The figure caption gives OD600 2.0 while the general method says 1.0.
  accessed_at: '2026-12-18T21:18:08.345339Z'
- evidence_id: hxk2-kinetics-growth
  kind: primary_source
  reference: PMID:2674934
  locator: p. 220, Enzyme Assays, and p. 222, Tables II–IV with footnotes.
  snapshot_sha256: e72b3ff8072316f582b1dd011b1cd1e95184f6d136bdc44161634cc678b76ab3
  support: supports
  summary: The two Hxk2 forms have reported mannose kinetics. Both supported growth
    with mannose in the double-null host. The stated coupling exception concerns fructose.
    Table IV used fructose as assay substrate even for cells grown with mannose.
  accessed_at: '2026-12-18T21:18:08.345339Z'
- evidence_id: pgi-identity
  kind: database
  reference: UniProtKB:P12709
  locator: Version 220, genes[0], cross-reference 24 and comments[1].reaction.
  snapshot_sha256: 0b7b92685a911d79e61d2272b34a6dfbb38c0c7c9ea422bfbf1c7881dd0074c8
  support: supports
  summary: PGI1 at YBR196C identifies the S288C glucose-6-phosphate isomerase, SGD
    S000000400. Its identity is distinct from the preparation used to test inhibition.
  accessed_at: '2026-12-18T21:18:08.345339Z'
- evidence_id: pgi-inhibition
  kind: primary_source
  reference: PMID:15520001
  locator: JBC 279, pp. 55737–55742, strain and sampling definitions, Table I, Fig.
    2 open circles and Fig. 4.
  snapshot_sha256: bef5ea4f836dfa0f1eec91af3f96a786e1e630b29b08c45c4a72e169656032a5
  support: supports
  summary: Added mannose 6-phosphate reduced phosphoglucose isomerase activity in
    a common lysate. The separate cellular series varied mannose with glucose present.
    The disrupted strain showed higher mannose 6-phosphate and lower kinase RNA signals
    at 5 versus 1 g/L mannose.
  accessed_at: '2026-12-18T21:18:08.345339Z'
- evidence_id: geo-platform
  kind: database
  reference: https://ftp.ncbi.nlm.nih.gov/geo/platforms/GPLnnn/GPL90/annot/GPL90.annot.gz
  locator: GPL90, annotation of 2016-08-09. Gene symbol, Gene ID and Platform_ORF
    columns of the platform table.
  snapshot_sha256: b6f4ffe7d97bb2af64cff3e7799b1cb530475ad97ac489cf1230819eda2e4586
  support: supports
  summary: 5307_at, 5260_at and 6937_at map uniquely to HXK1, HXK2 and GLK1 respectively.
    The separate 6936_g_at assignment includes YCL042W. PGI1 maps to 7152_at and PMI40
    to 5702_at.
  accessed_at: '2026-12-18T21:18:08.345339Z'
- evidence_id: geo-replay
  kind: database
  reference: https://ftp.ncbi.nlm.nih.gov/geo/series/GSE1nnn/GSE1938/matrix/GSE1938_series_matrix.txt.gz
  locator: GSE1938, 15 samples, 9,335 rows. Compare GSM34758–60 with GSM34764–66.
    Divide by each chip median and each resulting probe median, then take the log2
    ratio of group means.
  snapshot_sha256: 2a1a98ecf5f61c967b8c1d794d47a72c1eca1daf34dfb808d893bf38c2b3636b
  support: supports
  summary: The 5 versus 1 g/L values round to −1.9, −1.0 and −0.6 for HXK1, HXK2 and
    GLK1, −0.5 for PGI1 and +0.5 for the PMI40 probe. All five agree with Fig. 4 of
    the same study. Signal from the disrupted locus cannot establish active protein.
  accessed_at: '2026-12-18T21:18:08.345339Z'
- evidence_id: mannose-kinase-direction
  kind: database
  reference: RHEA:11028
  locator: Rhea 142 RDF, rh:11029 rh:substrates rh:11028_L and rh:products rh:11028_R.
    Master rh:11028 rh:directionalReaction rh:11029.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved reaction uses master 11028 from side L to side R. Its equation
    is D-mannose + ATP => D-mannose 6-phosphate + ADP + H(+).
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: mannose-isomerase-directions
  kind: database
  reference: RHEA:12356
  locator: Rhea 142 RDF, rh:12357 rh:substrates rh:12356_L and rh:products rh:12356_R.
    Master rh:12356 rh:directionalReaction rh:12357. / Rhea 142 RDF, rh:12358 rh:substrates
    rh:12356_R and rh:products rh:12356_L. Master rh:12356 rh:directionalReaction
    rh:12358.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved reaction uses master 12356 from side L to side R. Its equation
    is D-mannose 6-phosphate => D-fructose 6-phosphate. The approved reaction uses
    master 12356 from side R to side L. Its equation is D-fructose 6-phosphate =>
    D-mannose 6-phosphate.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: anomer-stoichiometry
  kind: database
  reference: RHEA:85583
  locator: Rhea 142, 85583, directionalReaction 85584 and 85585, sides 85583_L and
    85583_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The master reaction relates alpha-D-mannose 6-phosphate to beta-D-mannose
    6-phosphate. Reaction 85584 reads left to right and 85585 reverses it. Neither
    assigns net intracellular flux.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: glk1-product-coupling
  kind: primary_source
  reference: PMID:3906028
  locator: p. 2706, Methods, Enzyme assays, mannose additions and blank. / p. 2707,
    Results, paragraph immediately after Table 1. / pp. 2706–2707, Methods and Fig.
    1 legend, peak assignments.
  snapshot_sha256: 1eef199f6a203e5949010cb62847c5efad9a66ce2b3c477ef8c6aebf5aa14f7e
  support: supports
  summary: Phosphomannose isomerase and phosphoglucose isomerase couple mannose 6-phosphate
    to the glucose-6-phosphate dehydrogenase readout. The ATP omission controls background.
    This test does not resolve product anomers. The authors report a mannose Km of
    0.04 mM for glucokinase and competitive inhibition versus glucose with Ki 0.06
    mM. The two constants refer to different measurements. The G-517 hydroxylapatite
    fractions were partially purified. Fructose to glucose activity ratios of 2.5
    and 1.5 distinguished PI and PII. The glucokinase peak eluted separately. Neither
    Fig. 1 nor Table 1 quantifies mannose turnover by PI or PII.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: emi2-sugar-and-metal-readouts
  kind: primary_source
  reference: PMID:34354536
  locator: p. 106, Table 1, Mannose and Glucose rows and footnote. / p. 104, PK-LDH
    coupled method and p. 106, Results below Table 1. / p. 105, divalent cation comparison,
    and p. 106, Fig. 4 and caption.
  snapshot_sha256: 217967eff44a21043cc6b73de455634875c01b42ae5332cbbe988eba4a32ec92
  support: supports
  summary: Relative activity with mannose was 43 ± 8.0% of the glucose value. The
    table reports the standard deviation from three assays. This comparison at a fixed
    sugar concentration does not measure mannose Km. The mannose mixture contained
    10 mM sugar, 1 mM ATP and 2 mM MgCl2. ADP formation was followed through NADH
    oxidation by the coupling system. The study did not independently characterize
    the sugar phosphate. With glucose, the reported relative activities at equal added
    metal concentration were 100% with Mg, 108% with Co and 39% with Mn. Activity
    fell near background with EDTA. The figure reports the average of two assays.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: pmi-inhibitory-species
  kind: primary_source
  reference: PMID:8448139
  locator: Europe PMC, truncated abstract, first three sentences. / Europe PMC, truncated
    abstract, cadmium and double-inhibition results. / Europe PMC, truncated abstract,
    mercury and double-inhibition results. / Europe PMC, truncated abstract, pH dependence
    and assigned inhibitory species, before the truncation.
  snapshot_sha256: e824e1e032ad32260910f5703f3d0cddc72216e0833bd21f3c767cb395bb168d
  support: supports
  summary: Yeast phosphomannose isomerase depends on zinc. Excess zinc competed with
    mannose 6-phosphate with Kis 6.4 µM at pH 8.0 and 37 °C. The inhibition assay
    does not determine the stoichiometry of structural or catalytic zinc. Cadmium
    gave predominantly competitive inhibition with Kis 19.5 µM. Double-inhibition
    analysis distinguished mutually exclusive inhibition by cadmium and zinc from
    the simultaneous effects of mercury and zinc. Mercury gave predominantly competitive
    inhibition with Kis 6.0 µM and a hyperbolic Dixon plot. The authors inferred simultaneous
    binding of zinc and mercury from their double-inhibition data. The authors attribute
    pH-dependent inhibition to Zn(OH)+ and Cd(OH)+. For mercury the weak pH dependence
    is consistent with neutral Hg(OH)2. These assignments interpret the kinetics and
    do not directly measure the bound species.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: pgi1-c1-and-c2
  kind: database
  reference: UniProtKB:P12709
  locator: '#/comments/4/reaction / #/comments/5/reaction'
  snapshot_sha256: 0b7b92685a911d79e61d2272b34a6dfbb38c0c7c9ea422bfbf1c7881dd0074c8
  support: supports
  summary: P12709 is assigned reversible exchange of the alpha and beta anomers of
    D-mannose 6-phosphate in RHEA:85583. The ECO:0000269 citation is PMID:4570473.
    It is the same paper cited here for the assay. The different reaction RHEA:85575
    changes configuration at C2 between glucose and mannose phosphates. Its yeast
    annotation uses ECO:0000250 from Q9N1E2. It is excluded from the experimentally
    supported C1 exchange.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: glk1-subunit-comment
  kind: database
  reference: UniProtKB:P17709
  locator: '#/comments/4'
  snapshot_sha256: b34c77601a0f37223f22f7fb46c28574f8877b36f680e3aa4ef75e656a548623
  support: supports
  summary: The reviewed subunit comment describes a monomer without a ligand condition.
    A single oligomeric state cannot be inferred across different carbon supplies.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: glk1-assembly-assays
  kind: primary_source
  reference: PMID:32108112
  locator: PDF p. 34, Fig. S5, left gel, Mannose and sugar-free rows, paired supernatant
    and pellet lanes. / PDF p. 34, Fig. S5, right gel, Mannose-6-P row and ADP-only
    control. / PDF pp. 5–6 and Fig. 1E, concentration series. Fig. S5, mannose lanes.
    / PDF pp. 8 and 48–49, NonPol-Glk1 definition and Fig. S20, upper left Mannose
    panel.
  snapshot_sha256: 224c0c1fade614b0de718782dc3ac9443b1578cfe5f616043ac4c022da99d69c
  support: supports
  summary: Purified Glk1 appears in the pellet with mannose alone and with mannose
    plus ATP or AMP-PNP. The sugar-free controls mainly retain protein in the supernatant.
    Sedimentation with mannose does not require a demonstrated phosphorylation event.
    Mannose 6-phosphate gave a Glk1 pellet band both without nucleotide and with ADP.
    ADP alone left the protein predominantly soluble. The experiment tests added ligand,
    without assigning a binding site or phosphate anomer. The activity plateau above
    the reported critical concentration was measured as glucose 6-phosphate production.
    The mannose and mannose 6-phosphate lanes measure assembly. They supply no rate
    of mannose turnover by the polymer. In W303 competition on mannose the nonpolymerizing
    Glk1 F3S strain declined relative to wild type. The deletion and combined F3S/K182A
    controls did not follow that decline. The competition measures relative fitness.
    Substrate-specific turnover remains unmeasured in these cells.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: maitra-fractions
  kind: primary_source
  reference: PMID:5442282
  locator: p. 2425, Table II, Mannose row, first two column pairs and footnote a.
    Fig. 1 and text below Table II. / p. 2425, Table II, Mannose row, Fraction II
    and Glucokinase from mutant columns, heading and assay note. / p. 2423, Enzyme
    Assay, ADP detection. p. 2425, Table II, assay exceptions.
  snapshot_sha256: ae35cbe8d1015aa3155595364810746f9373a8861ff98e29821c7f1dcda19768
  support: supports
  summary: Maitra reports a mannose Km of 0.11 mM and a relative Vmax of 47 for pooled
    hexokinase fraction I. The 0.05 mM and 80 pair belongs to a literature comparator.
    Neither column is identified as purified Hxk1 or Hxk2. With 2.5 mM ATP the wild-type
    glucokinase fraction gave a mannose Km of 0.24 mM and relative Vmax of 27. The
    mutant preparation gave 0.12 mM and 20. Each glucose reference is 100. The comparator
    column marked a comes from Sols et al. Only glucose and fructose used the glucose-6-phosphate
    dehydrogenase assay in Table II. The mannose experiment measured ADP through pyruvate
    kinase and lactate dehydrogenase. The product equivalence check in Methods concerns
    glucose.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: kinase-nuclear-comparison
  kind: primary_source
  reference: PMID:37196001
  locator: Results, sec003, Fig. 1A–D and S1C–F. / Results, sec004, second paragraph
    and Fig. 1A–D. / Results, sec004, first paragraph and Fig. 1A–D.
  snapshot_sha256: ee660b97dc002e9fdcf3e2ec76e10dfed5dc51c520851b47df507296826108a1
  support: supports
  summary: Hxk2-GFP was largely cytosolic in high glucose. Its mean nuclear signal
    rose threefold and the nuclear to whole-cell ratio more than doubled after glucose
    restriction. Integrated Hxk2-mNeonGreen also showed nuclear enrichment. Glycerol
    exposure before imaging affected the result. Glk1-GFP showed cytosolic inclusions
    in high glucose that diminished at low glucose. Some overlapped the nuclear marker.
    Normalized nuclear enrichment did not increase on glucose restriction. Hxk1-GFP
    showed about 2.5-fold higher whole-cell fluorescence during glucose restriction.
    The nuclear to whole-cell ratio did not increase. The nuclear signal alone would
    confound abundance with redistribution.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: hxk1-promoter-comparison
  kind: primary_source
  reference: PMID:32948893
  locator: PMC7524853.1, Sec11, Par21 and Par25, Fig. 4B and Fig. S8. / PMC7524853.1,
    Results Sec9, Par13 and Par15, Fig. 2 and Fig. S1.
  snapshot_sha256: 6d38348cc083b7b0a4a31cf82c762ec234532700f736d83d5bd374038288da69
  support: supports
  summary: After an ethanol-to-mannose shift the HXK1 promoter reporter increased
    about 2.5-fold on HXK1 deletion relative to wild type. The HXK2 deletion gave
    the largest reporter signal. The reporter and the endogenous Northern measurements
    test different contrasts. An acute Mig1-GFP nuclear response to mannose remained
    after loss of both hexokinases, with reduced amplitude and duration. The sustained
    response under endogenous expression depended on Hxk2. This is a signaling readout.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: mannose-phosphate-charge
  kind: database
  reference: CHEBI:58735
  locator: ChEBI 255, CHEBI:48066 and CHEBI:58735. Formula, charge and reciprocal
    RO:0018034 and RO:0018033 restrictions.
  snapshot_sha256: 830a5e010671cfcd6be92c3edefcb290ad39346aaa3a0986dad6124405026b27
  support: supports
  summary: The GO-CAM source names the neutral phosphate C6H13O9P, CHEBI:48066. Its
    conjugate base in the balanced Rhea equation is the dianion C6H11O9P, CHEBI:58735.
    The difference is protonation, with the same pyranose skeleton.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: fructose-phosphate-scope
  kind: database
  reference: CHEBI:61527
  locator: ChEBI 255, CHEBI:57634 rdfs:subClassOf CHEBI:61527, formula and charge
    of both subjects.
  snapshot_sha256: 830a5e010671cfcd6be92c3edefcb290ad39346aaa3a0986dad6124405026b27
  support: supports
  summary: The GO-CAM product is the beta anomer CHEBI:57634. Its parent CHEBI:61527
    in Rhea leaves the anomer unspecified. Both are C6H11O9P dianions. The broader
    output does not establish a measured anomer distribution.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: mannose-ring
  kind: database
  reference: CHEBI:4208
  locator: ChEBI 255, CHEBI:4208 definition, formula, rdfs:subClassOf CHEBI:16024.
  snapshot_sha256: 830a5e010671cfcd6be92c3edefcb290ad39346aaa3a0986dad6124405026b27
  support: supports
  summary: The participant names the six-membered ring form of D-mannose. An assay
    reported for total mannose does not by itself identify a ring form or anomer.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: xylose-scope
  kind: database
  reference: CHEBI:65327
  locator: ChEBI 255, CHEBI:65327 label and definition, rdfs:subClassOf CHEBI:18222.
  snapshot_sha256: 830a5e010671cfcd6be92c3edefcb290ad39346aaa3a0986dad6124405026b27
  support: supports
  summary: D-xylose has the D configuration. This term permits the assay sugar without
    choosing an anomer or assuming its open-chain form.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: atlas-kinase-distribution
  kind: primary_source
  reference: PMID:24150937
  locator: Sheet1, row 1 headers, A228, B228 and F228, K228, P228, U228, V228, AA228.
    / Sheet1, row 1 headers, A4899, B4899 and F4899, K4899, P4899, U4899, V4899, AA4899.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: YGL253W encodes HXK2 in the atlas. Starvation U228 reads nucleus. The five
    other localization calls read cytosol. YCL040W encodes GLK1 in the atlas. DTT,
    peroxide and starvation read cytosol. Control, Pup2-DAmP and MA3 are below threshold.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: atlas-reporter-construction
  kind: primary_source
  reference: DOI:10.1093/nar/gkt933
  locator: p. D726, construction of the yeast collection and fluorescence measurements.
  snapshot_sha256: cd7208baef193038737d86f83a5c589d8fdda3ca52aceeccb7fb0471a4eb86ca
  support: supports
  summary: LoQAtE localizations refer to C-terminal GFP fusions expressed under the
    natural promoter. Fluorescence intensity and localization were scored separately.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: ymr099c-noesy
  kind: primary_source
  reference: PMID:16857670
  locator: pp. 30181–30182, Fig. 5C, Man6P spectra and legend, and Results on exchange
    cross-peaks. / pp. 30180 and 30183, Table 2, Man6P row and paragraph below Fig.
    7. / p. 30183, Discussion, right column, sentences around citation 41. p. 30185,
    reference 41.
  snapshot_sha256: 3ef24f8f24e84181342f8b5f883f805f10733c5985b5493ed080638f1ac46142
  support: supports
  summary: The two-dimensional NOESY spectrum with Ymr099c shows cross-peaks between
    the alpha and beta mannose 6-phosphate proton signals. The comparison spectrum
    lacks those exchange cross-peaks without added protein. This is an exchange measurement,
    independent of phosphomannose isomerase. The 0.16 mM value for mannose 6-phosphate
    is a binding Kd. The authors did not determine mutarotation kinetic parameters
    for this sugar. The glucose 6-phosphate kinetic data cannot substitute for them.
    The discussion names alpha as the phosphomannose isomerase substrate, then proposes
    providing beta to that enzyme. Both statements concern the earlier Rose study.
    Fig. 5C measures exchange by Ymr099c and does not test substrate preference of
    Pmi40.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: pmi-anomer-controls
  kind: primary_source
  reference: PMID:4570473
  locator: pp. 2232–2233, Summary and Results, Tables I and II, especially experiments
    4 and 5. PDF extraction lines 10–18 and 176–196. / p. 2232, Experimental Procedure.
    PDF extraction lines 32–51. / p. 2234, Table III and accompanying text, active
    versus affinity-inactivated phosphoglucose isomerase. PDF extraction lines 218–258.
    / p. 2234, Results following Table III, enzyme omission and product measurements.
    / p. 2234, Discussion, first paragraph, PDF extraction lines 260–271.
  snapshot_sha256: f70520109d505cef0b5496b7e552961332b6d7ce3f4875912662e03f7c5014c6
  support: supports
  summary: The beta anomer of mannose 6-phosphate supported fructose 6-phosphate formation
    by yeast phosphomannose isomerase. An excess of the alpha form gave little if
    any inhibition. The authors concluded that the isomerase itself did not catalyze
    anomer exchange. The authors used commercial yeast phosphomannose isomerase from
    Sigma and yeast hexokinase and phosphoglucose isomerase from Boehringer Mannheim.
    The hexokinase preparation has no P1 or P2 assignment. Active yeast phosphoglucose
    isomerase accelerated conversion from the alpha phosphate into material usable
    by phosphomannose isomerase. Affinity inactivation eliminated the enhancement.
    The control without added phosphoglucose isomerase shows spontaneous exchange.
    The readout combined fructose and glucose phosphates. Product formation required
    phosphomannose isomerase. Phosphoglucose isomerase alone did not deplete mannose
    6-phosphate. This coupled system distinguishes anomer exchange from net carbon
    conversion. The authors left fructose 6-phosphate anomer specificity for further
    study. Demonstrating beta specificity on the mannose side does not measure the
    fructose product anomer.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: ymr099c-s288c
  kind: database
  reference: UniProtKB:Q03161
  locator: '#/genes/0/orderedLocusNames/0, #/organism/taxonId, #/uniProtKBCrossReferences/20,
    #/sequence/length / #/comments/2/reaction'
  snapshot_sha256: 17410fa239175f88249c7b35bcab145bb5e0ca89ae577243c74cb4391a82ff85
  support: supports
  summary: The 297-residue S288C reference Q03161 is the product of YMR099C, SGD:S000004705.
    The preferred protein name reflects glucose 6-phosphate activity. The mannose
    phosphate assignment has separate evidence. Q03161 is assigned reversible exchange
    of the alpha and beta anomers of D-mannose 6-phosphate in RHEA:85583. The ECO:0000269
    citation is PMID:16857670. It is the same paper cited here for the assay.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: pii-binding
  kind: primary_source
  reference: PMID:19362294
  locator: Indexed abstract, STD-NMR and competitive titration results.
  snapshot_sha256: 2013788e98ebc2f0c87d43da913e3dace95f7d0e7465aee5f1d06a15cb45f6fc
  support: supports
  summary: Mannose ranked highest in binding affinity among the sugars tested with
    yeast PII. The reported anomer preference for phosphorylation concerns glucose.
    Ligand binding does not determine mannose turnover or identify its phosphate product.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: hxk1-reaction-class
  kind: database
  reference: UniProtKB:P04806
  locator: '#/comments/1/reaction'
  snapshot_sha256: f88ec88a06879ec5914cc9f1a501f5afcebdbda5434d07acf00584d567bc4847
  support: supports
  summary: The annotated D-hexose reaction RHEA:22740 permits a class of sugars. It
    does not give a mannose-specific Km for Hxk1 or identify the phosphorylated sugar
    in an experimental sample.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: hxk2-reaction-class
  kind: database
  reference: UniProtKB:P04807
  locator: '#/comments/1/reaction'
  snapshot_sha256: 4ee1b0ab29c5956f5435b089b795bc1e4873315f88e0d22eba3a3881c0b205ab
  support: supports
  summary: The annotated D-hexose reaction RHEA:22740 permits a class of sugars. It
    does not give a mannose-specific Km for Hxk2 or identify the phosphorylated sugar
    in an experimental sample.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: pmi40-annotation
  kind: database
  reference: UniProtKB:P29952
  locator: '#/comments/1/reaction / #/comments/2/cofactors/0, #/comments/2/note/texts/0'
  snapshot_sha256: 3cc39b402e428bf0393b0c278e30e37f8403c11e452520b9c5182a0fffebdaea
  support: supports
  summary: P29952 is annotated to RHEA:12356. The entry gives D-mannose 6-phosphate
    = D-fructose 6-phosphate. This equation does not establish the direction in living
    yeast. P29952 carries a Zn(2+) cofactor annotation with stoichiometry one per
    subunit. This comment does not specify an inhibitory site or an assay concentration.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: hxk2-nucleotide-and-sugar-detection
  kind: primary_source
  reference: PMID:2674934
  locator: p. 220, Enzyme Assays, general mixture and fructose exception. p. 222,
    Table IV, hexokinase activity footnote. / p. 222, Table III, On mannose column
    and first footnote. Compare Table IV, hexokinase activity footnote.
  snapshot_sha256: e72b3ff8072316f582b1dd011b1cd1e95184f6d136bdc44161634cc678b76ab3
  support: supports
  summary: The general assay includes ATP, MgCl2, NADP and glucose-6-phosphate dehydrogenase.
    The authors specify added phosphoglucose isomerase for fructose. This account
    leaves the mannose-specific coupling step unclear. Table IV assays fructose even
    after growth on mannose. In the chromosomal hxk1 hxk2 double null, Table III gives
    mannose doubling times of 2.91 h with wild-type pRB312 and 3.17 h with short-form
    pRB1168. The YEp420 vector row reads no growth. Table IV used fructose for the
    activity assay.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: pii-mgatp-constants
  kind: primary_source
  reference: PMID:7041974
  locator: p. 1297, Table I, D-mannose row and footnote a, and Table II, D-mannose
    row and footnotes a–b. / p. 1297, Table II, first rows of each section and both
    footnotes.
  snapshot_sha256: 3e9893ea662248cbaa8e5af57ceba5c5b0fd1ec2b28de0b506b6294893d2cbab
  support: supports
  summary: With D-mannose, the MgATP constants were 0.028 ± 0.006 mM in Table I and
    0.025 ± 0.002 mM in Table II. The reported Km for mannose itself was 0.091 mM.
    The forward readout measured ADP. The tables do not identify a mannose phosphate
    anomer. Forward and reverse assays used different sugars as velocity references.
    The 42% forward value is relative to glucose. The 95% reverse value is relative
    to glucose 6-phosphate. Their ratio does not specify net flux.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: isozyme-growth-controls
  kind: primary_source
  reference: PMID:17248750
  locator: Printed p. 730, Table 2, mannose column 3, galactose column 4, plate-scoring
    legend and key to P1, P2 and GK. See pp. 742–743 for the separate reversion experiment.
  snapshot_sha256: b3092269762ca857af20c1f9271d29ec3d699abf738556d165b0ddd5c74d5201
  support: supports
  summary: The P1+ P2− GK− segregant gave confluent growth on mannose-supplemented
    YEP agar in two days. The strain deficient in all three tested activities showed
    no visible growth on mannose by seven days at 30 °C and grew on galactose. The
    glucokinase-only D308 and the P2-only segregant also grew on mannose.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: p1-kinase-comparison
  kind: primary_source
  reference: PMID:332086
  locator: Indian Academy of Sciences item 31314, abstract, genetic crosses and substrate
    comparisons.
  snapshot_sha256: a64be2f6587950ed14b97238728159e42bc6bcc783d4dd491551e65ea3a0d6c5
  support: supports
  summary: The P1 and P2 comparison with mannose concerned strains derived by genetic
    crosses. The abstract reports faster phosphorylation by the P1 strain. The enzyme
    fraction comparison concerns fructose relative to glucose, without a purified
    P1 mannose rate.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: pmi40-complementation
  kind: primary_source
  reference: PMID:1377774
  locator: pp. 2925–2927, 17A complementation, Figs. 2–4, internal peptides and deduced
    amino acid sequence.
  snapshot_sha256: 239da516c663f9b946d10f9df5aa52e4ad7b47a35d9df22c57e2f47d86405575
  support: supports
  summary: Two peptides from purified yeast PMI match the gene product inferred from
    the complementing DNA. The pSPMI2 result links that gene to rescue of the temperature-sensitive
    phenotype in 17A.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: mannose-model-evidence
  kind: database
  reference: gomodel:YeastPathways_PWY3O-1743
  locator: 'GO-CAM JSON, #/facts/0 through #/facts/28, evidence nodes and endpoint
    types. Facts 4, 16, 17 and 25 have the neutral sugar phosphate. Fact 5 has the
    beta fructose phosphate.'
  snapshot_sha256: 726de76a6e04e7d49dd77c9b8ceac1b9b76c2cae07655fb5d871154faa2fef3d
  support: supports
  summary: All 29 facts have imported evidence ECO:0000245, GO_REF:0000123 and SGD_PWY:PWY3O-1743.
    The model supplies activity assignments. Neither compartment-specific flux nor
    transfer between enzymes was measured by the import.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: mannose-protein-mappings
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/stream?query=taxonomy_id%3A559292+AND+reviewed%3Atrue&format=json&fields=accession%2Cprotein_name%2Cxref_sgd%2Ccc_cofactor%2Corganism_id%2Ccc_caution
  locator: 'UniProtKB 2026_03, #/results/470, 822, 90 and 91, uniProtKBCrossReferences/0,
    primaryAccession and organism.'
  snapshot_sha256: 1378282d22c5518215707964664b55946f468ba74a227a6ea1bbf27db69ddbc4
  support: supports
  summary: The four original sequence database rows identify P17709, P29952, P04806
    and P04807 in the S288C reference proteome. Their SGD identifiers agree with the
    maintained mappings. Sequence identity of the historical preparations cannot be
    inferred from the mappings.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: mannose-rhea-directions
  kind: database
  reference: https://ftp.expasy.org/databases/rhea/tsv/rhea-directions.tsv
  locator: Rhea 142 direction table, masters 11028, 12356 and 85583, RHEA_ID_LR and
    RHEA_ID_RL.
  snapshot_sha256: deae1911da372c70ee8fc97992809c7923e63b288a8702fc4396edcb2633fb04
  support: supports
  summary: Phosphorylation follows 11029. Isomerization toward fructose phosphate
    follows 12357. The anomer edges display 85584. Their reverse reactions are 11030,
    12358 and 85585, respectively.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: transport-model-forms
  kind: database
  reference: gomodel:YeastPathways_PWY3O-1743
  locator: '#/facts/5; endpoint types: /individuals/6/type; /individuals/5/type; /individuals/12/annotations
    / #/facts/16; endpoint types: /individuals/6/type; /individuals/4/type; /individuals/11/annotations'
  snapshot_sha256: 726de76a6e04e7d49dd77c9b8ceac1b9b76c2cae07655fb5d871154faa2fef3d
  support: supports
  summary: The source links GO:0004476 to CHEBI:57634 with RO:0002234. GO_REF:0000123
    and SGD_PWY:PWY3O-1743 identify this as a pathway import. The beta-D-fructofuranose
    6-phosphate dianion is the exact source product. The source links GO:0004476 to
    CHEBI:48066 with RO:0002233. GO_REF:0000123 and SGD_PWY:PWY3O-1743 identify this
    as an import. This is the neutral mannopyranose phosphate without anomer specificity.
    Charge normalization and beta specificity have separate evidence.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: pmi-exchange-spectrum
  kind: primary_source
  reference: PMID:1448058
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, first sentence. /
    Europe PMC MED, #/resultList/result/0/abstractText, sentences 2 and 3.'
  snapshot_sha256: 43c6dd4dbae81bdc6cc3042552d5dd7cb99069339e3b7dc0a2940042a008a762
  support: supports
  summary: The authors used phase-sensitive two-dimensional carbon-13 exchange NMR
    with hexose phosphates enriched at C2. The abstract describes yeast phosphomannose
    isomerase and does not identify a species, strain or sequence. Only one pair of
    isomerization cross-peaks was reported. The pair connects the C2 signals of beta-D-mannose
    6-phosphate and beta-D-fructose 6-phosphate. The authors infer reversible conversion
    between the two beta forms.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: pmi-channeling-limits
  kind: primary_source
  reference: PMID:1448058
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, last sentence.'
  snapshot_sha256: 43c6dd4dbae81bdc6cc3042552d5dd7cb99069339e3b7dc0a2940042a008a762
  support: supports
  summary: The authors propose that beta-fructose 6-phosphate could pass directly
    between enzymes. The spectrum concerns reversible isomerization and does not measure
    intracellular channeling or the direction of net flux.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: beta-fructose-phosphate
  kind: database
  reference: CHEBI:57634
  locator: ChEBI 255, selected_rows/CHEBI:57634, definition, label, rdfs:subClassOf,
    chemrof:charge and generalized_empirical_formula.
  snapshot_sha256: 830a5e010671cfcd6be92c3edefcb290ad39346aaa3a0986dad6124405026b27
  support: supports
  summary: CHEBI:57634 designates the beta-D-fructofuranose 6-phosphate dianion. Its
    formula is C6H11O9P and its charge is −2. The class is a child of CHEBI:61527,
    the anomer-unspecified fructofuranose phosphate dianion used by Rhea.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: early-mannose-specificity
  kind: primary_source
  reference: PMID:4570473
  locator: pp. 2232–2233, Summary and Results, Tables I and II, especially experiments
    4 and 5. PDF extraction lines 10–18 and 176–196. / p. 2234, Discussion, first
    paragraph, PDF extraction lines 260–271.
  snapshot_sha256: f70520109d505cef0b5496b7e552961332b6d7ce3f4875912662e03f7c5014c6
  support: supports
  summary: The beta anomer of mannose 6-phosphate supported fructose 6-phosphate formation
    by yeast phosphomannose isomerase. An excess of the alpha form gave little if
    any inhibition. The authors concluded that the isomerase itself did not catalyze
    anomer exchange. The authors left fructose 6-phosphate anomer specificity for
    further study. Demonstrating beta specificity on the mannose side does not measure
    the fructose product anomer.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tritium-entry-and-loss
  kind: primary_source
  reference: PMID:8203152
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, first two sentences.
    / Europe PMC MED, #/resultList/result/0/abstractText, third sentence and meshHeadingList/meshHeading/0/descriptorName.'
  snapshot_sha256: b7d98141374a84f160e054c6ebcd01777d2d7a7d1831cdabd757a3d8cb1b009f
  support: supports
  summary: The authors used mannose labeled with tritium at C2. After phosphorylation,
    conversion to fructose 6-phosphate removes the label. Retained radioactivity can
    therefore depend on metabolism after entry. The wild-type yeast result supports
    entry of hexose without phosphorylation during transport. MEDLINE indexes S. cerevisiae.
    The abstract does not identify a specific carrier, kinase or strain.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: permeabilized-yeast-product
  kind: primary_source
  reference: PMID:7021369
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, first sentence and
    meshHeadingList/meshHeading/1/descriptorName.'
  snapshot_sha256: b1d372752a55c4d5f2d43503828fb116982489ceb8c1c4bbb4984b4573124940
  support: supports
  summary: The authors report conversion of mannose to mannose 6-phosphate by hexokinase
    in permeabilized yeast. The study is indexed for S. cerevisiae. The abstract does
    not name an isozyme, distinguish product anomers or specify the analytical readout.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: glucokinase-d308
  kind: primary_source
  reference: PMID:17248750
  locator: p. 728, Table 1, D308. p. 730, Table 2, paired strain row including D308,
    columns 1–4 and legend.
  snapshot_sha256: b3092269762ca857af20c1f9271d29ec3d699abf738556d165b0ddd5c74d5201
  support: supports
  summary: D308 carries hxk1-2 and hxk2-2. The row with P1 and P2 activities absent
    and glucokinase retained scores positive for glucose, mannose and galactose and
    negative for fructose. These are plate growth scores, without an uptake measurement.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hxk2-product-readout
  kind: primary_source
  reference: PMID:2674934
  locator: p. 222, Table II, Mannose row, column headings and both footnotes. See
    Methods, p. 220.
  snapshot_sha256: e72b3ff8072316f582b1dd011b1cd1e95184f6d136bdc44161634cc678b76ab3
  support: supports
  summary: The reported specific activities of 133 and 211 units/mg for wild-type
    and short Hxk2 were calculated from maximum velocities and enzyme concentrations.
    The uncertainties on Km are deviations from fitted lines. This table contains
    no direct sugar-product measurement.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hxk2-mass-and-material
  kind: primary_source
  reference: PMID:2674934
  locator: pp. 220–221, Gel Filtration, Fig. 4 and Results on enzyme size. / p. 220,
    Gel Filtration, purchased proteolyzed enzyme. p. 221, Fig. 4. p. 223, final Discussion
    paragraph.
  snapshot_sha256: e72b3ff8072316f582b1dd011b1cd1e95184f6d136bdc44161634cc678b76ab3
  support: supports
  summary: Gel filtration at pH 8 gave apparent masses of 121 kDa for wild-type Hxk2
    and 51 kDa for the short form, interpreted as dimer and monomer. The samples differed
    in protein concentration. Their assembly during the separate mannose assay was
    not determined. The additional Sigma C302 comparator in gel filtration was proteolyzed.
    The authors distinguish it from the genetically shortened enzyme. This comparison
    does not establish the N-terminal state of a C-302 sample in a different paper.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hxk2-control-background
  kind: primary_source
  reference: PMID:2674934
  locator: p. 218, Strains and Plasmids. Table III, p. 222, YEp420 row and footnotes.
    / p. 222, Table III, all six rows and footnotes. Compare Table IV, activity footnote.
  snapshot_sha256: e72b3ff8072316f582b1dd011b1cd1e95184f6d136bdc44161634cc678b76ab3
  support: supports
  summary: The yeast strains were isogenic to S288C, with gal2 in the stated background.
    The chromosomal hxk1 hxk2 double null with the vector alone grew on glucose but
    failed to grow on mannose or fructose. The study does not report a GLK1 deletion.
    All five strains bearing a wild-type or shortened HXK2 plasmid grew on mannose.
    The YEp420 control did not. The growth readout was turbidity. Even for cells grown
    on mannose the enzyme activity column in Table IV was measured with fructose.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hxk2-uptake-hypothesis
  kind: primary_source
  reference: PMID:2674934
  locator: p. 223, Discussion, left column, first paragraph.
  snapshot_sha256: e72b3ff8072316f582b1dd011b1cd1e95184f6d136bdc44161634cc678b76ab3
  support: supports
  summary: The authors recognize mannose as a glucokinase substrate and leave the
    growth failure unexplained. They suggest impaired mannose import in the absence
    of hexokinase. They do not measure uptake in this comparison.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: pmi40-zinc-sites
  kind: authority
  reference: UniProtKB:P29952
  locator: '#/features/3, #/features/4, #/features/5, #/features/6'
  snapshot_sha256: 3cc39b402e428bf0393b0c278e30e37f8403c11e452520b9c5182a0fffebdaea
  support: supports
  summary: UniProtKB annotates zinc binding at residues 109, 111, 136 and 281 by similarity
    (ECO:0000250). These four residue annotations do not imply four ions. The separate
    cofactor note assigns one zinc per subunit.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hexose-pool-comparison
  kind: primary_source
  reference: PMID:15520001
  locator: pp. 55737–55739, Yeast Strains, Table I and the sampling paragraph. Fig.
    2 identifies the assay material. / pp. 55738–55741, Table I and Figs. 2 and 4,
    PMI40 disruption, 5 versus 1 g/L initial mannose. Fig. 4 uses log2 ratios.
  snapshot_sha256: bef5ea4f836dfa0f1eec91af3f96a786e1e630b29b08c45c4a72e169656032a5
  support: supports
  summary: The disrupted strain was a PMI40::HIS3 derivative of CEN.PK113-7A. The
    deletion series used 15 g/L initial glucose with different amounts of mannose
    and was sampled after 6 h. The separate control was CEN.PK113-7D, sampled after
    4 h. The authors measured individual hexose 6-phosphates enzymatically. The intracellular
    mannose 6-phosphate signal rose by 1.9 log2 units in the PMI40 disruption background
    with glucose present. The growth comparison includes controls sampled at a different
    time.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: transcript-comparison
  kind: primary_source
  reference: PMID:15520001
  locator: p. 55739, Table I, five disruption-strain columns and Fig. 1 caption. p.
    55740, Genome-wide Analysis. / p. 55739, Table I and last sentences of Transport
    and Phosphorylation of Hexoses. See Fig. 4, p. 55741.
  snapshot_sha256: bef5ea4f836dfa0f1eec91af3f96a786e1e630b29b08c45c4a72e169656032a5
  support: supports
  summary: The horizontal axis of Fig. 1 is residual glucose plus mannose per dry
    cell mass. Across the five initial mannose conditions the residual values are
    1.0, 3.6, 6.8, 21 and 24 g/g. The authors excluded the lowest initial condition
    from the statistical analysis because of a diauxic shift. The authors relate HXK1
    and GLK1 expression to the HXT6 profile and HXK2 expression to the HXT4 profile.
    Residual glucose, residual mannose and growth differed across the series. A similar
    profile cannot assign the transporter supplying an individual kinase.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hxt1-mixed-sugar-series
  kind: primary_source
  reference: PMID:15520001
  locator: p. 55739, Fig. 1, filled diamonds on the right axis, and Transport and
    Phosphorylation of Hexoses.
  snapshot_sha256: bef5ea4f836dfa0f1eec91af3f96a786e1e630b29b08c45c4a72e169656032a5
  support: supports
  summary: HXT1 RNA increased across the residual hexose series in the PMI40 disruption.
    The right-hand scale applies to HXT1 alone. Neither extracellular sugar remained
    fixed at sampling. This plot does not establish direct promoter regulation by
    mannose.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hxt5-mixed-sugar-series
  kind: primary_source
  reference: PMID:15520001
  locator: p. 55739, Fig. 1, filled squares on the left axis. Table I and Transport
    and Phosphorylation of Hexoses.
  snapshot_sha256: bef5ea4f836dfa0f1eec91af3f96a786e1e630b29b08c45c4a72e169656032a5
  support: supports
  summary: The HXT5 RNA signal was higher at the lowest residual hexose level than
    at the next level and rose again at the two highest levels. This response was
    not monotonic. The high values occurred as growth slowed.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hxt1-entrez
  kind: authority
  reference: Entrez:856494
  locator: Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag,
    Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version.
  snapshot_sha256: 596b3da2497f1656a0a504ad1517c69f41b1ffc80df47515bd7fe70ee0447ddd
  support: supports
  summary: NCBI Gene assigns HXT1 (YHR094C, SGD S000001136) to S. cerevisiae S288C,
    taxon 559292. It lists the transcript NM_001179224.1 and protein NP_011962.1.
    The cross-references include P32465.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hxt1-reference
  kind: authority
  reference: UniProtKB:P32465
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/20,
    #/uniProtKBCrossReferences/23, #/uniProtKBCrossReferences/5 / #/references/0,
    #/features/33, #/features/34, #/uniProtKBCrossReferences/1, #/sequence/length'
  snapshot_sha256: ca1bfd81a97e54c7a664fc5d2dcfce9ccb91f8dc3f6a98ae38a8d382460e9415
  support: supports
  summary: The S288C HXT1 entry links YHR094C to GeneID 856494, SGD S000001136 and
    RefSeq NP_011962.1 on NM_001179224.1. The reviewed reference protein has 570 residues.
    P32465 is 570 residues long. Reference 1 is the 1991 study. The record marks sequence
    conflicts at positions 70 and 469 for AAA34700 and links AAA34700.1 to M82963.
    These discrepancies preclude assuming that the published translation and the current
    reference are identical.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hxt1-annotation
  kind: authority
  reference: UniProtKB:P32465
  locator: '#/comments/2/subcellularLocations/0, #/uniProtKBCrossReferences/37 / #/comments/0,
    #/uniProtKBCrossReferences/42, #/uniProtKBCrossReferences/46'
  snapshot_sha256: ca1bfd81a97e54c7a664fc5d2dcfce9ccb91f8dc3f6a98ae38a8d382460e9415
  support: supports
  summary: The reviewed entry describes a multipass membrane protein. The SGD annotation
    for HXT1 specifies the plasma membrane (GO:0005886, IDA). This location annotation
    alone does not identify the transported sugar. The reviewed function includes
    mannose transport. SGD attributes mannose transporter activity by author statement
    and involvement in mannose transport by mutant phenotype. The two annotations
    answer different questions.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hxt1-glucose-comment
  kind: authority
  reference: UniProtKB:P32465
  locator: '#/comments/4'
  snapshot_sha256: ca1bfd81a97e54c7a664fc5d2dcfce9ccb91f8dc3f6a98ae38a8d382460e9415
  support: supports
  summary: The induction comment describes repression at high glucose without specifying
    the comparison or growth stage. It does not establish the direction of an effect
    of mannose in the PMI40 disruption series.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hxt5-entrez
  kind: authority
  reference: Entrez:856496
  locator: Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag,
    Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version.
  snapshot_sha256: 16c2432ecac48f7de045f032fef8e13f40edcaf44ddddfbbd10691c55782bfb6
  support: supports
  summary: NCBI Gene assigns HXT5 (YHR096C, SGD S000001138) to S. cerevisiae S288C,
    taxon 559292. It lists the transcript NM_001179226.1 and protein NP_011964.1.
    The cross-references include P38695.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hxt5-reference
  kind: authority
  reference: UniProtKB:P38695
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/18,
    #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/4'
  snapshot_sha256: 58cdee6a6b236835305f4ee2a00edabc71042bd7e0bb757eb8f20b6df161da45
  support: supports
  summary: The S288C HXT5 entry links YHR096C to GeneID 856496, SGD S000001138 and
    RefSeq NP_011964.1 on NM_001179226.1. The reviewed reference protein has 592 residues.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hxt5-annotation
  kind: authority
  reference: UniProtKB:P38695
  locator: '#/comments/2/subcellularLocations/0, #/uniProtKBCrossReferences/35 / #/comments/0,
    #/uniProtKBCrossReferences/39'
  snapshot_sha256: 58cdee6a6b236835305f4ee2a00edabc71042bd7e0bb757eb8f20b6df161da45
  support: supports
  summary: The reviewed entry describes a multipass membrane protein. The SGD annotation
    for HXT5 specifies the plasma membrane (GO:0005886, HDA). This location annotation
    alone does not identify the transported sugar. The function comment concerns probable
    glucose transport. The separate SGD mannose transporter annotation uses mutant
    phenotype evidence. It gives no rate or affinity.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hxt7-entrez
  kind: authority
  reference: Entrez:851943
  locator: Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag,
    Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version.
  snapshot_sha256: e21d2095399c94a37c5a9c8d366948b8452fb39f1c5134d74d0dc57a614f851b
  support: supports
  summary: NCBI Gene assigns HXT7 (YDR342C, SGD S000002750) to S. cerevisiae S288C,
    taxon 559292. It lists the transcript NM_001180650.3 and protein NP_010629.3.
    The cross-references include P39004.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hxt7-reference
  kind: authority
  reference: UniProtKB:P39004
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/20,
    #/uniProtKBCrossReferences/23, #/uniProtKBCrossReferences/4'
  snapshot_sha256: 3846a329d28aaf2ccb5b2e2fc43d55a1cc02fbc747004a852f4fe2ed50e197ff
  support: supports
  summary: The S288C HXT7 entry links YDR342C to GeneID 851943, SGD S000002750 and
    RefSeq NP_010629.3 on NM_001180650.3. The reviewed reference protein has 570 residues.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hxt7-annotation
  kind: authority
  reference: UniProtKB:P39004
  locator: '#/comments/1/subcellularLocations/0, #/uniProtKBCrossReferences/36 / #/comments/0,
    #/uniProtKBCrossReferences/40'
  snapshot_sha256: 3846a329d28aaf2ccb5b2e2fc43d55a1cc02fbc747004a852f4fe2ed50e197ff
  support: supports
  summary: The reviewed entry describes a multipass membrane protein. The SGD annotation
    for HXT7 specifies the plasma membrane (GO:0005886, IDA). This location annotation
    alone does not identify the transported sugar. The high-affinity function statement
    concerns glucose. The mannose transporter activity annotation is an SGD traceable
    author statement. Neither supplies a mannose Km.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: gal2-reference
  kind: authority
  reference: UniProtKB:P13181
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/20,
    #/uniProtKBCrossReferences/23, #/uniProtKBCrossReferences/7'
  snapshot_sha256: 6c2a2976485bcd877853e2abc546c4855618dff1991a6ed624faf754fae89197
  support: supports
  summary: The S288C GAL2 entry links YLR081W to GeneID 850770, SGD S000004071 and
    RefSeq NP_013182.1 on NM_001181968.1. The reviewed reference protein has 574 residues.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: gal2-annotation
  kind: authority
  reference: UniProtKB:P13181
  locator: '#/comments/1/subcellularLocations/0, #/uniProtKBCrossReferences/36 / #/comments/0,
    #/uniProtKBCrossReferences/37, #/uniProtKBCrossReferences/38, #/uniProtKBCrossReferences/39'
  snapshot_sha256: 6c2a2976485bcd877853e2abc546c4855618dff1991a6ed624faf754fae89197
  support: supports
  summary: The reviewed entry describes a multipass membrane protein. The SGD annotation
    for GAL2 specifies the plasma membrane (GO:0005886, IDA). This location annotation
    alone does not identify the transported sugar. The function statement concerns
    facilitated galactose transport. SGD annotations identify glucose and galactose
    activities. A broader ancestral symport annotation does not establish a proton
    requirement for mannose uptake.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hxt5-reporter
  kind: database
  reference: PMID:24150937
  locator: Sheet1, row 794, YHR096C HXT5. Headers F1, K1, P1, U1, V1 and AA1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: The control, DTT, peroxide, Pup2-DAmP and MA3 calls are cell periphery.
    The starvation entry U794 includes both vacuole and cell periphery. Starvation
    abundance values are NA. A localization label does not establish transport at
    that site.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: gal2-reporter
  kind: database
  reference: PMID:24150937
  locator: Sheet1, row 3536, YLR081W GAL2. Compare F3536, K3536, P3536, U3536, V3536
    and AA3536.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: The control and MA3 calls are below threshold. The DTT, peroxide and starvation
    calls are cytosol. The Pup2-DAmP entry lists cell periphery and vacuole. The worksheet
    does not distinguish intact Gal2 from a fluorescent fragment.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: transport-reporter-method
  kind: primary_source
  reference: DOI:10.1093/nar/gkt933
  locator: p. D726, construction of the yeast collection and fluorescence measurements.
  snapshot_sha256: cd7208baef193038737d86f83a5c589d8fdda3ca52aceeccb7fb0471a4eb86ca
  support: supports
  summary: LoQAtE localizations refer to C-terminal GFP fusions expressed under the
    natural promoter. Fluorescence intensity and localization were scored separately.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: free-mannose-transport
  kind: database
  reference: RHEA:78392
  locator: Rhea 142, rh:78391 rh:directionalReaction rh:78392 and rh:78393. See rh:equation,
    rh:isTransport and rh:status.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: RHEA:78392 represents D-mannose(out) => D-mannose(in). Its reverse is RHEA:78393.
    The approved transport equation contains one neutral sugar on each side. It does
    not identify a yeast carrier or establish physiological irreversibility.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: transport-in-and-out
  kind: database
  reference: RHEA:78392
  locator: Rhea 142, rh:78392 rh:substrates rh:78391_L, rh:contains1 rh:Participant_78391_compound_5591_out,
    rh:location and rh:compound. / Rhea 142, rh:78392 rh:products rh:78391_R, rh:contains1
    rh:Participant_78391_compound_5591_in, rh:location and rh:compound.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The substrates side assigns one Compound_5591 to location Out. The compound
    points to CHEBI:4208 with formula C6H12O6 and charge zero. The products side assigns
    one Compound_5591 to location In. The compound points to CHEBI:4208 with formula
    C6H12O6 and charge zero.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hxt1-uptake-comparison
  kind: primary_source
  reference: PMID:2046678
  locator: pp. 3804–3805, Strains and Table 1. p. 3811, Fig. 7B–C strain key. / p.
    3809, upper right, comparison on mannose. p. 3811, Fig. 7B, filled and open squares.
  snapshot_sha256: 566f9bd67ec42f3ce9ac5a194471ba697f79e3793a5cd19232ba29bd8995af85
  support: supports
  summary: The authors identify the LBY and YPH strains as S288C background. Fig.
    7B compares YPH500 with LBY202 lacking HXT1. Panel C compares LBY403 lacking SNF3
    with LBY203 lacking both genes. These are different comparisons. The authors report
    about a 50% decrease in mannose transport in the HXT1 disruption strain relative
    to wild type after growth on mannose. Uptake persisted. This is a whole-cell difference
    and does not measure an intrinsic affinity of isolated Hxt1.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hxt1-substrate-label
  kind: primary_source
  reference: PMID:2046678
  locator: pp. 3804 and 3806, Materials and Growth and hexose transport assays. Fig.
    7, p. 3811. / p. 3806, Growth and hexose transport assays, last substrate in the
    list. Fig. 7, p. 3811.
  snapshot_sha256: 566f9bd67ec42f3ce9ac5a194471ba697f79e3793a5cd19232ba29bd8995af85
  support: supports
  summary: Zero-trans influx of tritium-labeled D-mannose was monitored by scintillation.
    Fig. 7 identifies the substrate as mannose but its velocity unit names glucose.
    The substrate assignment follows the tracer, the Results and the panel descriptions.
    The HXT1 comparison used D-mannose labeled with tritium at C2. The assay measures
    cell-associated label. The reported comparison does not partition the label between
    intracellular chemical species.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hxt1-historical-sequence
  kind: primary_source
  reference: PMID:2046678
  locator: p. 3806, Nucleotide sequence accession number. Compare p. 3807, DNA sequence
    analysis. / p. 3807, DNA sequence analysis. pp. 3808–3809, Figs. 3 and 4. p. 3811,
    Discussion.
  snapshot_sha256: 566f9bd67ec42f3ce9ac5a194471ba697f79e3793a5cd19232ba29bd8995af85
  support: supports
  summary: The paper prints M38709 as the sequence accession. Its predicted 569-residue
    product is the historical sequence assignment. The accession alone does not reconcile
    the current sequence cross-reference. The reported HXT1 reading frame encodes
    569 residues. The discussion considers a transporter and an alternative sensing
    role. The disruption phenotype alone cannot distinguish transport by the named
    protein from an effect on other uptake components.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hxt1-uptake-after-mannose
  kind: primary_source
  reference: PMID:2046678
  locator: p. 3809, Results, mannose transport paragraph across columns. Fig. 7A on
    p. 3811.
  snapshot_sha256: 566f9bd67ec42f3ce9ac5a194471ba697f79e3793a5cd19232ba29bd8995af85
  support: supports
  summary: In YPH500, the authors detected high-affinity mannose uptake after growth
    on mannose. Following growth on glucose they detected low-affinity uptake without
    the high-affinity component. The authors leave induction and relief of repression
    as alternatives.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hxt1-promoter-limit
  kind: primary_source
  reference: PMID:2046678
  locator: pp. 3809 and 3811–3812, HXT1 promoter reporter and Fig. 8B and D.
  snapshot_sha256: 566f9bd67ec42f3ce9ac5a194471ba697f79e3793a5cd19232ba29bd8995af85
  support: supports
  summary: The multicopy HXT1 promoter reporter rose transiently after transfer to
    fresh glucose medium. A similar profile occurred with raffinose. The authors considered
    a response to resumed growth as well as a response to sugar. This experiment does
    not isolate a mannose signal.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hxt5-affinity-bound
  kind: primary_source
  reference: PMID:11748728
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, first sentence.'
  snapshot_sha256: 0baaae073c778da9ee18e481869a7265f091f942f2e1baff2ea848bc56eb964b
  support: supports
  summary: The authors report a mannose Km greater than 100 mM for Hxt5. They give
    glucose and fructose values of 10 and 40 mM respectively. The abstract supplies
    a lower bound on the mannose Km and no uncertainty estimate for it.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hxt5-slow-growth
  kind: primary_source
  reference: PMID:11748728
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, flux, growth, Northern
    and GFP observations.'
  snapshot_sha256: 0baaae073c778da9ee18e481869a7265f091f942f2e1baff2ea848bc56eb964b
  support: supports
  summary: The carbon flux result concerns glucose. Hxt5 expression increased under
    slow growth and after depletion of a fermentable carbon source. The suggested
    reserve role concerns glucose. This does not quantify the contribution to mannose
    flux.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hxk2-loss-and-mannose-entry
  kind: primary_source
  reference: PMID:11073928
  locator: PMC111426, zero-trans influx method and text immediately before Fig. 1.
    Compare the glucose axes and legend. / PMC111426, paragraph immediately after
    Fig. 1, first two sentences.
  snapshot_sha256: ce8e22f57838dc2ceebfb68c8afa012b75cc57bc623aa5dee9b59ed594996727
  support: supports
  summary: In glucose-grown cells during exponential growth, the HXK2 deletion strain
    showed an additional high-affinity mannose uptake component. The authors report
    this result without showing the mannose data. The values plotted in Fig. 1 concern
    glucose. After glucose exhaustion the authors found no difference in mannose transport
    kinetics between wild type and the HXK2 deletion strain. They report an approximate
    mannose Km of 14 mM. That value describes cellular uptake, not phosphorylation
    or a single transporter.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hxk2-hxt7-deletion
  kind: primary_source
  reference: PMID:11073928
  locator: PMC111426, strain definitions for KY114, KY116 and KY168. Fig. 1 legend
    and following paragraph.
  snapshot_sha256: ce8e22f57838dc2ceebfb68c8afa012b75cc57bc623aa5dee9b59ed594996727
  support: supports
  summary: The methods identify KY168 as an HXT7 disruption in KY114. Fig. 1 labels
    the second gene HXK7, whereas the Results name HXT7 and describe glucose uptake.
    That double-mutant comparison supplies no Hxt7-specific mannose kinetic constant.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hxk2-rna-controls
  kind: primary_source
  reference: PMID:11073928
  locator: PMC111426, Fig. 2 caption and paragraph before it.
  snapshot_sha256: ce8e22f57838dc2ceebfb68c8afa012b75cc57bc623aa5dee9b59ed594996727
  support: supports
  summary: The blots compare CEN.PK113-7D and its HXK2 deletion derivative KY116.
    Lanes 1 and 2 correspond to exponential growth on glucose. Lanes 3 and 4 correspond
    to glucose exhaustion. PDA1 controls RNA loading.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hxk2-hxt1-rna
  kind: primary_source
  reference: PMID:11073928
  locator: PMC111426, Fig. 2, HXT1 and PDA1 rows, lanes 1–4. Results above the figure.
  snapshot_sha256: ce8e22f57838dc2ceebfb68c8afa012b75cc57bc623aa5dee9b59ed594996727
  support: supports
  summary: During exponential growth on glucose the HXT1 RNA signal was lower in KY116
    than in the parent. Both HXT1 signals were weak after glucose exhaustion. This
    is an expression comparison in a different background from the HXT1 mannose uptake
    study.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hxk2-hxt7-rna
  kind: primary_source
  reference: PMID:11073928
  locator: PMC111426, Fig. 2, HXT6, HXT7 and PDA1 rows. Results above the figure.
  snapshot_sha256: ce8e22f57838dc2ceebfb68c8afa012b75cc57bc623aa5dee9b59ed594996727
  support: supports
  summary: The HXT7 signal in KY116 was greater than in the parent during exponential
    growth on glucose. After glucose exhaustion the parent had the stronger signal.
    HXT6 and HXT7 have separate probe rows.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ey12-transporter-tests
  kind: primary_source
  reference: PMID:21421781
  locator: PMC3126430, Table 3, S. cerevisiae entries, protein identifiers. Table
    2, corresponding expression plasmids. / PMC3126430, Tables 1 and 2. Results, paragraph
    immediately before Table 4.
  snapshot_sha256: 96d3e5b07cbf024a204e114dea203259b5a226a1136811f433d9ada14bd6857f
  support: supports
  summary: The study identifies the HXT7 and GAL2 proteins as P39004 and P13181. These
    identify the intended gene products without establishing all sequence details
    or expression levels in EY12. The study compared transporter-expressing derivatives
    of EY12 with an empty-vector control. The authors emphasize that this modified
    host differs from ordinary yeast. Growth under each sugar condition depends on
    transport and subsequent metabolism.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ey12-mannose-growth
  kind: primary_source
  reference: PMID:21421781
  locator: PMC3126430, Table 4, mannose column, empty vector and S. cerevisiae rows.
    Table footnote and growth assay. / PMC3126430, Table 4, statistical key and HXT13
    row. Results below Table 5.
  snapshot_sha256: 96d3e5b07cbf024a204e114dea203259b5a226a1136811f433d9ada14bd6857f
  support: supports
  summary: The HXT7 and GAL2 rows give specific growth rates of 0.151 ± 0.014 and
    0.173 ± 0.009 per hour on mannose. Both are bold in the table. The vector control
    failed to double in 48 hours. These are growth rates, without a direct measurement
    of mannose influx. The authors also report mannose growth for HXT13. That table
    entry lacks the bold marking used for HXT7 and GAL2. The assay supports comparison
    on a common carbon source. It cannot rank the intrinsic affinities of these proteins.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: transport-directions
  kind: database
  reference: https://ftp.expasy.org/databases/rhea/tsv/rhea-directions.tsv
  locator: Rhea 142 directions file, master 78391, all four columns.
  snapshot_sha256: deae1911da372c70ee8fc97992809c7923e63b288a8702fc4396edcb2633fb04
  support: supports
  summary: The directional pair is 78392 and 78393. The bidirectional entry is 78394.
    The graph uses 78392 to represent entry.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: carrier-probe-assignment
  kind: database
  reference: https://ftp.ncbi.nlm.nih.gov/geo/platforms/GPLnnn/GPL90/annot/GPL90.annot.gz
  locator: GPL90 annotation of 9 August 2016, 4430_at and 4432_at, Gene symbol, Gene
    ID and Platform_ORF. Compare 6128_f_at and 6129_f_at.
  snapshot_sha256: b6f4ffe7d97bb2af64cff3e7799b1cb530475ad97ac489cf1230819eda2e4586
  support: supports
  summary: The two probes map to HXT1, YHR094C, GeneID 856494 and HXT5, YHR096C, GeneID
    856496 respectively. The HXT6 and HXT7 family probes have similar profiles and
    were excluded from gene-specific inferences.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: carrier-rna-replay
  kind: database
  reference: https://ftp.ncbi.nlm.nih.gov/geo/series/GSE1nnn/GSE1938/matrix/GSE1938_series_matrix.txt.gz
  locator: GSE1938 matrix, 9335 probes and GSM34752–GSM34766. Sample titles, 4430_at
    and 4432_at. Compare GSM34758–60 with GSM34764–66.
  snapshot_sha256: 2a1a98ecf5f61c967b8c1d794d47a72c1eca1daf34dfb808d893bf38c2b3636b
  support: supports
  summary: After chip and probe median normalization, the log2 changes in mean signal
    at 5 versus 1 g/L initial mannose were +4.989 for HXT1 and +3.847 for HXT5. Across
    all five initial concentrations in ascending order the HXT5 means were 1.078,
    0.301, 0.491, 1.168 and 4.329. The authors excluded the lowest condition from
    statistical comparisons.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hxk2-blot-image
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a7e9/111426/6aa14e8ae7b8/jb2300661002.jpg
  locator: PMC111426, Figure 2, lanes 1–4, HXT1, HXT5, HXT6, HXT7 and PDA1.
  snapshot_sha256: e8cfee12f41b3f80744ee2c0f20abb5e5ceeb47ba4fafae870c66f154f74db11
  support: supports
  summary: The HXT1 band is stronger in lane 1 than in lane 2. Both later bands are
    weak. HXT7 is stronger in lane 2 than lane 1 and in lane 3 than lane 4. Loading
    and band intensity were checked visually. The blot provides no quantitative HXT5
    effect here.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ey12-growth-image
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a69a/3126430/be5951cdc1ea/zam9991020560002.jpg
  locator: PMC3126430, Table 4 image, mannose column for the vector and the HXT7,
    GAL2 and HXT13 constructs.
  snapshot_sha256: 19a8deb94cb3729d6369b5c101cb8b0711f0bf3e4145fc59251271efbff936a5
  support: supports
  summary: The table emphasizes HXT7 and GAL2 in bold. HXT13 lacks that marking. The
    control is below the growth threshold. These are whole-cell growth results.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mig1-labeled-product
  kind: primary_source
  reference: PMID:1332548
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, sentences 1–3.'
  snapshot_sha256: a058892a062155e043e0191c40a9486866a7f288fa1d96cd811dc18d37743471
  support: supports
  summary: The authors report making tritium-labeled mannose 6-phosphate with purified
    yeast hexokinase and ATP. The labeled phosphate was retained on the anion exchanger.
    The abstract does not identify the yeast species, kinase isozyme or product anomer.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-w303-viability
  kind: primary_source
  reference: PMID:32948893
  locator: Sec10, Par16 and Par18, Fig. 3A, Mannose, vector control. See also Sec9,
    Par13.
  snapshot_sha256: 6d38348cc083b7b0a4a31cf82c762ec234532700f736d83d5bd374038288da69
  support: supports
  summary: The double hexokinase deletion with vector retained an early Mig1 response
    and was described as viable after the mannose shift. Survival during observation
    does not establish sustained growth on mannose or direct sugar-phosphate detection.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-w303-complement
  kind: primary_source
  reference: DOI:10.1007/s00438-020-01715-4
  locator: Supplementary Information 1, strain table, FRY2169 and FRY2279–2282.
  snapshot_sha256: 3c95e5d3bf2fb108c3c6565938943dbfe8695171cb233b272c64aa7c9c031b97
  support: supports
  summary: The double hexokinase deletion with Mig1-GFP is the parent of the vector,
    HXK1, HXK2 and GLK1 plasmid series, respectively. The extra kinase is expressed
    from the TDH3 promoter. The constructs carry a separate fluorescent reporter.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-w303-markers
  kind: primary_source
  reference: DOI:10.1007/s00438-020-01715-4
  locator: Supplementary Information 1, strain table, YSH202, YSH297, YSH310, YSH327
    and FRY2166–2169.
  snapshot_sha256: 3c95e5d3bf2fb108c3c6565938943dbfe8695171cb233b272c64aa7c9c031b97
  support: supports
  summary: The W303-1A parent and its HXK1, HXK2 and double deletion derivatives each
    have a corresponding strain with Mig1-GFP and the Nrd1-mCherry nuclear marker.
    FRY2169 retains GLK1.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-early-signal
  kind: primary_source
  reference: PMID:32948893
  locator: Fig. 2D, Mannose, WT and three deletion genotypes. Sec9, Par13.
  snapshot_sha256: 6d38348cc083b7b0a4a31cf82c762ec234532700f736d83d5bd374038288da69
  support: supports
  summary: The mean early maximum of the localization index was about 0.45 in wild
    type, 0.436 without Hxk1, 0.531 without Hxk2 and 0.332 in the double deletion.
    The double mutant retained an early response.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-selection
  kind: primary_source
  reference: PMID:32948893
  locator: Sec10, Par16, Par18–19 and Fig. 3.
  snapshot_sha256: 6d38348cc083b7b0a4a31cf82c762ec234532700f736d83d5bd374038288da69
  support: supports
  summary: The double mutant retains endogenous Glk1. High hexokinase expression impaired
    survival in mannose, especially with Hxk2. The study used a separate fluorescence
    signal as a proxy for expression. Viable cells can therefore represent a selected
    subset.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-extra-kinases
  kind: primary_source
  reference: PMID:32948893
  locator: Fig. 3A, Mannose, labels above the four columns. Sec10, Par17. / Fig. 3B,
    Mannose, labels above the four columns. Sec10, Par19–20.
  snapshot_sha256: 6d38348cc083b7b0a4a31cf82c762ec234532700f736d83d5bd374038288da69
  support: supports
  summary: The reported means of the early Mig1-GFP maxima were 0.324 with vector,
    0.531 with extra Hxk2, 0.512 with Hxk1 and 0.420 with extra Glk1. The vector baseline
    includes chromosomal GLK1. Late means were 0.134 with vector, 0.158 with Hxk2,
    0.203 with Hxk1 and 0.125 with extra Glk1. The authors describe recovery of shuttling
    for the hexokinases. The Hxk2 group is sparse and its late mean is close to the
    vector value.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-late-signal
  kind: primary_source
  reference: PMID:32948893
  locator: Fig. 2E, Mannose, WT and three deletion genotypes. Sec9, Par14–15.
  snapshot_sha256: 6d38348cc083b7b0a4a31cf82c762ec234532700f736d83d5bd374038288da69
  support: supports
  summary: From 240 to 480 minutes, the means were 0.196 for wild type, 0.187 without
    Hxk1, 0.134 without Hxk2 and 0.113 without either hexokinase. The latter two groups
    approached their pre-shift baselines.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-shortened-hxk2
  kind: primary_source
  reference: PMID:37196001
  locator: Results, sec009, Fig. 5A–F. Compare sec011 and S9A legend.
  snapshot_sha256: ee660b97dc002e9fdcf3e2ec76e10dfed5dc51c520851b47df507296826108a1
  support: supports
  summary: The Hxk2 variant missing residues 7–16 accumulated in nuclei in both glucose
    conditions. A separate Hxk2 pulldown did not recover tagged Mig1 above background.
    These data challenge a simple nuclear exclusion model. They do not test the Hxk2
    preparation missing the first 15 residues.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-promoter-strains
  kind: primary_source
  reference: DOI:10.1007/s00438-020-01715-4
  locator: Supplementary Information 1, strain table, FRY2325, FRY2328, FRY2331 and
    FRY2334.
  snapshot_sha256: 3c95e5d3bf2fb108c3c6565938943dbfe8695171cb233b272c64aa7c9c031b97
  support: supports
  summary: HXK1 promoter–Citrine strains branch from YSH202, YSH297, YSH310 and YSH327,
    respectively. They are separate from the Mig1-GFP series. The HXK1 deletion removes
    the native kinase but leaves the promoter reporter available for measurement.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-mannose-promoter
  kind: primary_source
  reference: PMID:32948893
  locator: Sec11, Par21 and Par24–25. Fig. 4B, Mannose, labels above the four groups.
    / Sec11, Par25 and Fig. 4B, WT and hxk1 deletion across the three sugars.
  snapshot_sha256: 6d38348cc083b7b0a4a31cf82c762ec234532700f736d83d5bd374038288da69
  support: supports
  summary: The late HXK1 promoter–Citrine labels read 287 for wild type, 730 for HXK1
    loss, 1300 for HXK2 loss and 622 for the double deletion. The labels and axis
    differ in scale. The corresponding ratios to wild type are about 2.54, 4.53 and
    2.17. The reporter rose on HXK1 deletion after a shift to mannose. In glucose
    and fructose the authors found similar signals for the single HXK1 deletion and
    wild type. Removing HXK1 in the HXK2 deletion background lowered the mannose response.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-decoupling
  kind: primary_source
  reference: PMID:32948893
  locator: Sec12, Par30. Compare Figs. 2E and 4B, Mannose, hxk1 deletion.
  snapshot_sha256: 6d38348cc083b7b0a4a31cf82c762ec234532700f736d83d5bd374038288da69
  support: supports
  summary: In mannose, the strain lacking Hxk1 retained nuclear Mig1-GFP in the imaging
    series, while a separate reporter strain lacking Hxk1 showed expression from the
    HXK1 promoter. Nuclear localization alone did not predict repression.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-prior-regulation
  kind: primary_source
  reference: PMID:11311123
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, sentences 1–4.'
  snapshot_sha256: 8095db2fa016cd9bd81bd930a73b7d483f9349a91b84f3f365e453f6f786aa07
  support: supports
  summary: The study reports HXK2 expression during growth on mannose, fructose or
    glucose. The regulatory comparisons implicate Hxk2 in glucose-dependent repression
    of HXK1 and GLK1. The glucose result cannot specify the response to mannose.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-nuclear-model
  kind: primary_source
  reference: PMID:11311123
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, nuclear localization
    and mobility-shift statements.'
  snapshot_sha256: 8095db2fa016cd9bd81bd930a73b7d483f9349a91b84f3f365e453f6f786aa07
  support: supports
  summary: The authors attribute glucose-dependent regulation to a nuclear Hxk2 function
    based on a truncated protein and electrophoretic mobility shifts. The abstract
    does not identify the removed residues or demonstrate direct binding of isolated
    Hxk2 to DNA.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-rna-design
  kind: primary_source
  reference: PMID:37196001
  locator: Results, sec012 and Fig. 11A–E legend. Methods, sec025, RNA-Seq sample
    preparation and analyses.
  snapshot_sha256: ee660b97dc002e9fdcf3e2ec76e10dfed5dc51c520851b47df507296826108a1
  support: supports
  summary: The authors analyzed three independent cultures per group and estimated
    transcript abundance with kallisto. The legend gives q < 0.05 while Methods state
    a false discovery rate threshold of 0.01%. Comparisons here use descriptive means
    from the deposited workbook.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-sample-order
  kind: primary_source
  reference: DOI:10.1371/journal.pgen.1010745.s015
  locator: Readme, A3:B7. RNAseq-tpm, C1:N1 and A2084:N2084.
  snapshot_sha256: e73032b6558b7b039dcec91600e91ef202d7d6cc7274b09abf7d32354da8dcac
  support: supports
  summary: Columns C–E and F–H give MSY1212 at 2% glucose and two hours after a shift
    to 0.05%. I–K and L–N give MSY1255, labeled hxk2 deletion, under the same conditions.
    All six deletion samples have zero reported TPM for HXK2.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-strain-table
  kind: primary_source
  reference: DOI:10.1371/journal.pgen.1010745.s013
  locator: S1 Table, Strain column, all 14 entries, especially the MSY1212 and MSY1475
    rows.
  snapshot_sha256: 45dca05601a55887bb1f134d9cc3e889cd9cda768d40cc474de84ac33d91e434
  support: supports
  summary: The strain list includes MSY1212. It omits MSY1255, the deletion strain
    named by the RNA workbook. Other rows with HXK2 deletions cannot supply the missing
    genotype. Exact background matching remains unverified from these tables.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-emi2-rna
  kind: primary_source
  reference: DOI:10.1371/journal.pgen.1010745.s015
  locator: RNAseq-tpm, A1420:N1420. Triplicate groups C–E, I–K, F–H and L–N, keyed
    in Readme A4:B7. / RNAseq-tpm, A1420:N1420 and A2084:N2084. Compare C–E with I–K
    and with J–K alone. Readme, A4:B7.
  snapshot_sha256: e73032b6558b7b039dcec91600e91ef202d7d6cc7274b09abf7d32354da8dcac
  support: supports
  summary: EMI2 (YDR516C) averaged 40.47 TPM in wild type and 87.05 in the deletion
    at high glucose. After restriction the means were 67.72 and 59.15. The ratios
    of deletion to wild-type triplicate means were 2.15 and 0.87, respectively. Column
    I is S10, with zero HXK2 TPM. With the workbook grouping, the high-glucose EMI2
    ratio is 2.151. Excluding S10 gives 2.210 from two deletion samples. The direction
    is unchanged. This sensitivity check cannot verify sample identity.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-global-response
  kind: primary_source
  reference: PMID:37196001
  locator: Results, sec012, Fig. 11C–F and S11A–B legend, pgen.1010745.s012.
  snapshot_sha256: ee660b97dc002e9fdcf3e2ec76e10dfed5dc51c520851b47df507296826108a1
  support: supports
  summary: The authors found differences for selected genes, including HXK1, while
    the broad glucose response persisted in cells lacking HXK2. They discuss compensation
    for kinase loss. These comparisons do not establish direct transcriptional control
    by Hxk2.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-ena-conflict
  kind: primary_source
  reference: DOI:10.1371/journal.pgen.1010745
  locator: PRJNA885127, ENA read_run, columns run_accession, experiment_accession,
    sample_accession, library_name, strain, sample_title and experiment_title. Compare
    S10 through S12.
  snapshot_sha256: e99a31d68307307a2fb1b01f430ad2cd000c41167b083c1083e2cf6ecdfd8565
  support: supports
  summary: All 12 libraries list strain S288c. All experiment titles match the workbook.
    S10 (SRR21743028, SRX17738609) is labeled hxk2-high replicate 1 but links to wild-type
    BioSample SAMN14306110. S11 and S12 link to the deletion BioSample SAMN14306114.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-emi2-reference
  kind: database
  reference: UniProtKB:Q04409
  locator: '#/genes/0, #/sequence/length and #/uniProtKBCrossReferences/3, /15 and
    /18. / #/primaryAccession, #/secondaryAccessions/0 and #/genes/0.'
  snapshot_sha256: 0e0bb114341c54ef8e83efe3f2a5e7226cea044a14806e49b755ab3aab80d464
  support: supports
  summary: The 500-residue S288C Emi2 entry maps YDR516C to GeneID 852128, SGD S000002924
    and NP_010804.3. This is a reference identity. It does not identify the allele
    used for the promoter assay. The Swiss-Prot links Q04409 and D6VTD7 at the EMI2
    locus resolve to one reviewed entry. D6VTD7 is a secondary accession.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-emi2-locus
  kind: database
  reference: Entrez:852128
  locator: Gene-track_geneid, Org-ref_db, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db,
    Gene-commentary_accession and Dbtag.
  snapshot_sha256: f041084d7803635129b3b56aae7babe30b5d7e689b957949719197b0ac7f62e0
  support: supports
  summary: The S288C EMI2 locus is YDR516C, SGD S000002924. Gene 852128 links NM_001180824.3
    with NP_010804.3 and lists Q04409 among its Swiss-Prot references.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-hxk1-rna
  kind: primary_source
  reference: DOI:10.1371/journal.pgen.1010745.s015
  locator: RNAseq-tpm, A1848:N1848. Triplicate groups C–E, I–K, F–H and L–N, keyed
    in Readme A4:B7. / RNAseq-tpm, A1848:N1848 and A2084:N2084. Compare C–E with I–K
    and with J–K alone. Readme, A4:B7.
  snapshot_sha256: e73032b6558b7b039dcec91600e91ef202d7d6cc7274b09abf7d32354da8dcac
  support: supports
  summary: HXK1 (YFR053C) averaged 165.35 TPM in wild type and 780.84 in the deletion
    at high glucose. After restriction the means were 312.30 and 269.68. The ratios
    of deletion to wild-type triplicate means were 4.72 and 0.86, respectively. Column
    I is S10, with zero HXK2 TPM. With the workbook grouping, the high-glucose HXK1
    ratio is 4.722. Excluding S10 gives 4.982 from two deletion samples. The direction
    is unchanged. This sensitivity check cannot verify sample identity.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-reverse-test
  kind: primary_source
  reference: PMID:37196001
  locator: Results, sec011, comparisons of mig1 deletion to wild type and the Hxk2-V5
    pulldown.
  snapshot_sha256: ee660b97dc002e9fdcf3e2ec76e10dfed5dc51c520851b47df507296826108a1
  support: supports
  summary: Removing Mig1 did not prevent Hxk2 nuclear accumulation during glucose
    limitation. The authors did not detect enrichment of tagged Mig1 over background
    in the pulldown. This tests a different direction and carbon source from the mannose
    imaging series.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-hxt1-rna
  kind: primary_source
  reference: DOI:10.1371/journal.pgen.1010745.s015
  locator: RNAseq-tpm, A2533:N2533. Triplicate groups C–E, I–K, F–H and L–N, keyed
    in Readme A4:B7. / RNAseq-tpm, A2533:N2533 and A2084:N2084. Compare C–E with I–K
    and with J–K alone. Readme, A4:B7.
  snapshot_sha256: e73032b6558b7b039dcec91600e91ef202d7d6cc7274b09abf7d32354da8dcac
  support: supports
  summary: HXT1 (YHR094C) averaged 249.56 TPM in wild type and 69.96 in the deletion
    at high glucose. After restriction the means were 1.27 and 0.58. The ratios of
    deletion to wild-type triplicate means were 0.28 and 0.46, respectively. Column
    I is S10, with zero HXK2 TPM. With the workbook grouping, the high-glucose HXT1
    ratio is 0.280. Excluding S10 gives 0.276 from two deletion samples. The direction
    is unchanged. This sensitivity check cannot verify sample identity.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-hxt7-rna
  kind: primary_source
  reference: DOI:10.1371/journal.pgen.1010745.s015
  locator: RNAseq-tpm, A1256:N1256. Triplicate groups C–E, I–K, F–H and L–N, keyed
    in Readme A4:B7. / RNAseq-tpm, A1256:N1256 and A2084:N2084. Compare C–E with I–K
    and with J–K alone. Readme, A4:B7.
  snapshot_sha256: e73032b6558b7b039dcec91600e91ef202d7d6cc7274b09abf7d32354da8dcac
  support: supports
  summary: HXT7 (YDR342C) averaged 96.83 TPM in wild type and 662.13 in the deletion
    at high glucose. After restriction the means were 165.73 and 179.79. The ratios
    of deletion to wild-type triplicate means were 6.838 and 1.085, respectively.
    This is the estimate assigned to HXT7. The table does not establish unique mapping
    of every read. Column I is S10, with zero HXK2 TPM. With the workbook grouping,
    the high-glucose HXT7 ratio is 6.838. Excluding S10 gives 7.121 from two deletion
    samples. The direction is unchanged. This sensitivity check cannot verify sample
    identity.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-hxt-pair
  kind: primary_source
  reference: PMID:19087243
  locator: Results, Combinatorial regulation of the HXT genes, paragraph beginning
    with the high affinity pair HXT6 and HXT7.
  snapshot_sha256: aa78c6c767f42018d9c84f384a2d72f727daac8e5f5ade499af9c21c83e6a837
  support: supports
  summary: The authors report only three nucleotide differences between HXT6 and HXT7
    and could not separate their transcripts by real-time PCR. They also caution about
    the array probes. This is an independent reason to check specificity. It does
    not quantify cross-mapping in the later RNA sequencing study.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-glk1-rna
  kind: primary_source
  reference: DOI:10.1371/journal.pgen.1010745.s015
  locator: RNAseq-tpm, A563:N563. Triplicate groups C–E, I–K, F–H and L–N, keyed in
    Readme A4:B7. / RNAseq-tpm, A563:N563 and A2084:N2084. Compare C–E with I–K and
    with J–K alone. Readme, A4:B7.
  snapshot_sha256: e73032b6558b7b039dcec91600e91ef202d7d6cc7274b09abf7d32354da8dcac
  support: supports
  summary: GLK1 (YCL040W) averaged 127.22 TPM in wild type and 183.75 in the deletion
    at high glucose. After restriction the means were 1577.86 and 1279.92. The ratios
    of deletion to wild-type triplicate means were 1.44 and 0.81, respectively. Column
    I is S10, with zero HXK2 TPM. With the workbook grouping, the high-glucose GLK1
    ratio is 1.444. Excluding S10 gives 1.529 from two deletion samples. The direction
    is unchanged. This sensitivity check cannot verify sample identity.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-hxk2-identity
  kind: database
  reference: UniProtKB:P04807
  locator: UniProtKB P04807 version 236, genes[0] and uniProtKBCrossReferences[26,
    29].
  snapshot_sha256: 4ee1b0ab29c5956f5435b089b795bc1e4873315f88e0d22eba3a3881c0b205ab
  support: supports
  summary: The reviewed yeast entry identifies the HXK2 product at YGL253W and links
    GeneID 852639 and SGD S000003222.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-glk1-locus
  kind: database
  reference: Entrez:850317
  locator: NCBI Gene XML, Gene-track_geneid and Gene-ref fields for locus, locus-tag
    and SGD Dbtag.
  snapshot_sha256: 12c4f427d03af5212b0b319965886e089232589079188169a4325fc2d4e7e5d7
  support: supports
  summary: Gene 850317 is GLK1 at YCL040W in S288C. Its SGD identifier is S000000545.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-reporter
  kind: primary_source
  reference: PMID:32948893
  locator: PMC7524853.1, Sec11, Par21 and Fig. 4B legend.
  snapshot_sha256: 6d38348cc083b7b0a4a31cf82c762ec234532700f736d83d5bd374038288da69
  support: supports
  summary: A destabilized fluorescent reporter under the HXK1 promoter was compared
    in wild type and hexokinase deletion strains following a shift from ethanol to
    the named hexose. It measures promoter output, separately from enzyme activity.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-hxk1-identity
  kind: database
  reference: UniProtKB:P04806
  locator: UniProtKB P04806 version 236, genes[0] and uniProtKBCrossReferences[21,
    24].
  snapshot_sha256: f88ec88a06879ec5914cc9f1a501f5afcebdbda5434d07acf00584d567bc4847
  support: supports
  summary: The reviewed yeast entry identifies the HXK1 product at YFR053C and links
    GeneID 850614 and SGD S000001949.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-hxk1-locus
  kind: database
  reference: Entrez:850614
  locator: NCBI Gene XML, Gene-track_geneid and Gene-ref fields for locus, locus-tag
    and SGD Dbtag.
  snapshot_sha256: 313e63a7bc7892a50bf62512a96d766934a23f6faa751bca0dc7f01f40337693
  support: supports
  summary: Gene 850614 is HXK1 at YFR053C in S288C. Its SGD identifier is S000001949.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-shuttling
  kind: primary_source
  reference: PMID:32948893
  locator: Sec9, Par12 and Fig. 2A–C, wild type. Par14–15.
  snapshot_sha256: 6d38348cc083b7b0a4a31cf82c762ec234532700f736d83d5bd374038288da69
  support: supports
  summary: On shifting wild-type cells from ethanol to a hexose, nuclear Mig1-GFP
    peaked within about 30 minutes and then declined. The time series shows shuttling
    between nucleus and cytosol. On return to ethanol the fusion redistributed to
    the cytoplasm.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-measurement
  kind: primary_source
  reference: PMID:32948893
  locator: Sec5, Par8, localization equation. Sec9, Par12 and Fig. 2A–E legend.
  snapshot_sha256: 6d38348cc083b7b0a4a31cf82c762ec234532700f736d83d5bd374038288da69
  support: supports
  summary: The equation uses median nuclear fluorescence divided by median whole-cell
    fluorescence minus one. The caption calls this a fraction. The early statistic
    is the maximum in the first 60 minutes and the late statistic is the mean from
    240 to 480 minutes. Points are individual cells.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-atlas
  kind: primary_source
  reference: PMID:24150937
  locator: Sheet1 row 1 headers, A1441, B1441, F1441, K1441, P1441, U1441, V1441 and
    AA1441.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: The YGL035C row identifies Mig1. The atlas calls the nucleus in the control
    and four other columns. Pup2-DAmP has a distinct vacuole and cytosol call. The
    workbook does not contain a mannose time course.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-compartments
  kind: database
  reference: UniProtKB:P27705
  locator: '#/comments/2/subcellularLocations/0 and #/uniProtKBCrossReferences/39.
    / #/uniProtKBCrossReferences/37.'
  snapshot_sha256: cc4bbd9e20d5ba40bb588e40aa2a5bd8e235643c8b426f3bd8af0cf5b062170d
  support: supports
  summary: The reviewed record lists the nucleus and links GO:0005634 to a direct
    assay annotation from SGD. The entry does not specify which sugar was present
    for each localization. The GO:0005737 annotation from SGD concerns cytoplasm.
    The more specific cytosolic assignment here relies on the imaging results.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-identity
  kind: database
  reference: UniProtKB:P27705
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/6,
    /21 and /24.'
  snapshot_sha256: cc4bbd9e20d5ba40bb588e40aa2a5bd8e235643c8b426f3bd8af0cf5b062170d
  support: supports
  summary: The reviewed S288C MIG1 product has 504 residues. YGL035C maps to SGD S000003003,
    GeneID 852848 and RefSeq NP_011480.1 on NM_001180900.1.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-sugar
  kind: database
  reference: CHEBI:4208
  locator: ChEBI 255, CHEBI:4208 definition, formula, rdfs:subClassOf CHEBI:16024.
  snapshot_sha256: 830a5e010671cfcd6be92c3edefcb290ad39346aaa3a0986dad6124405026b27
  support: supports
  summary: The participant names the six-membered ring form of D-mannose. An assay
    reported for total mannose does not by itself identify a ring form or anomer.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-glk1-identity
  kind: database
  reference: UniProtKB:P17709
  locator: UniProtKB P17709 version 212, genes[0] and uniProtKBCrossReferences[19,
    22].
  snapshot_sha256: b34c77601a0f37223f22f7fb46c28574f8877b36f680e3aa4ef75e656a548623
  support: supports
  summary: The reviewed yeast entry identifies the GLK1 product at YCL040W and links
    GeneID 850317 and SGD S000000545.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-emi2-constructs
  kind: primary_source
  reference: PMID:34354536
  locator: pp. 104–106, recombinant protein Methods, first Results section, Figs.
    1–2. / pp. 104–105, Immunoblot analysis. p. 107, Fig. 5 legend.
  snapshot_sha256: 217967eff44a21043cc6b73de455634875c01b42ae5332cbbe988eba4a32ec92
  support: supports
  summary: The full BY4741 EMI2 coding region was cloned for N-terminal His6 fusion.
    Fig. 2 shows the purified recombinant fraction and the empty-vector extract. The
    sequence comparison refers to the 500-residue Q04409 reference. The expression
    comparison used chromosomal C-terminal Emi2-GFP under its own promoter in BY4741
    and the corresponding HXK2 deletion derivative. Tubulin was the loading control.
    This reporter differs from the purified His6 fusion.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-lacZ
  kind: primary_source
  reference: PMID:9832517
  locator: pp. 1379–1380, Tables 1–2. p. 1388, Fig. 10A and G and caption.
  snapshot_sha256: de32880525af5e263deff790687ec065532652ff9a23f65fa0e36679a7c07503
  support: supports
  summary: The HXK1 and HXT1 promoter fusions are pBM3513 and pBM2636. The plotted
    beta-galactosidase activities are means from two or three independent transformants.
    The dark bars represent 4% glucose. The other condition combines glycerol with
    0.05% glucose.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-strain-difference
  kind: primary_source
  reference: PMID:9832517
  locator: p. 1379, Table 1 and footnotes c–d. Compare legends on pp. 1387–1388.
  snapshot_sha256: de32880525af5e263deff790687ec065532652ff9a23f65fa0e36679a7c07503
  support: supports
  summary: Figs. 9 and 10 share YM4797, YM4966 and YM4664 as the wild-type and single-deletion
    comparators. Their double deletions differ. Fig. 9 uses YM4968 and Fig. 10 uses
    YM4738. Table 1 distinguishes their MIG1 replacements and background markers.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-hxk1-lacZ
  kind: primary_source
  reference: PMID:9832517
  locator: p. 1388, Fig. 10A, dark bars for WT, mig1, mig2 and mig1 mig2. See p. 1386,
    Results below Table 5.
  snapshot_sha256: de32880525af5e263deff790687ec065532652ff9a23f65fa0e36679a7c07503
  support: supports
  summary: HXK1 promoter activity in high glucose was 1003 Miller units in wild type,
    3774 after MIG1 loss, 1457 after MIG2 loss and 16631 in the double deletion. The
    authors attribute a clear Mig2 effect to the background lacking Mig1.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-array-design
  kind: primary_source
  reference: PMID:19087243
  locator: Methods, Yeast strains, Microarray experiments and Microarray data analysis.
  snapshot_sha256: aa78c6c767f42018d9c84f384a2d72f727daac8e5f5ade499af9c21c83e6a837
  support: supports
  summary: The array experiment compared BY4742 and congenic strains on 2% glucose
    with three to five biological replicates per strain. The study used an adjusted
    significance threshold and at least a twofold expression difference. This is an
    RNA comparison at a different glucose concentration from the earlier promoter
    assay.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-array-class
  kind: primary_source
  reference: PMID:19087243
  locator: Results, The degree of Mig1/Mig2 redundancy correlates with gene classification,
    paragraph naming HXK1.
  snapshot_sha256: aa78c6c767f42018d9c84f384a2d72f727daac8e5f5ade499af9c21c83e6a837
  support: supports
  summary: The authors classify HXK1 with MTH1 and HXT4 in the group repressed by
    Mig1 alone in their array experiment. A contribution from Mig2 in the earlier
    promoter assay therefore need not generalize to endogenous HXK1 RNA in these conditions.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-reporter-sites
  kind: primary_source
  reference: PMID:42845491
  locator: Preprint, Results S8, P45–P46 and Fig. 6A caption P202. Methods P76. /
    Preprint, P45–P46, Fig. 5D discussion and Fig. 6A caption. See P64.
  snapshot_sha256: 075f3633c285fef2d5de2193d4c94aefea3c9287fd8adf53ea2c188d23fc711a
  support: supports
  summary: In FY4-derived S288c yeast, glucose repression of an HXK1 promoter reporter
    across 1 and 128 mM glucose fell from 11.5-fold to 1.6-fold after deletion of
    four predicted Mig1 sites. Fig. 6A represents three biological replicates. The
    changes were confined to the reporter. The authors note a growth defect in the
    mig1 deletion. Mutating the predicted sites in the reporter avoided this growth
    difference. The comparison does not measure Mig1 occupancy or establish the response
    on mannose. The study could not measure flux across the full glucose range.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-hxk1-array
  kind: primary_source
  reference: PMID:19087243
  locator: Additional file 1, 1471-2164-9-601-S1.xls, Blad1, A3:I4, A19:I19 and A104.
  snapshot_sha256: aa78c6c767f42018d9c84f384a2d72f727daac8e5f5ade499af9c21c83e6a837
  support: supports
  summary: For YFR053C (HXK1), expression relative to wild type was 2.1 in the mig1
    deletion and 2.5 in the double deletion. The redundancy measure is 0.166. These
    ratios use the same wild-type denominator. The table does not give a direct test
    comparing the two mutant means.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-mig2-identity
  kind: database
  reference: UniProtKB:P53035
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length and #/uniProtKBCrossReferences/8,
    #/uniProtKBCrossReferences/19, #/uniProtKBCrossReferences/22.'
  snapshot_sha256: 8b25b16ab0fae4114349a22334ca29e47e353ecda4ff665d3b713fe5c4c21ee9
  support: supports
  summary: The reviewed 382-residue S288C Mig2 maps to YGL209W, GeneID 852663, SGD
    S000003177 and NP_011306.1 on NM_001181074.1.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-hxt1-locus
  kind: database
  reference: Entrez:856494
  locator: Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag,
    Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version.
  snapshot_sha256: 596b3da2497f1656a0a504ad1517c69f41b1ffc80df47515bd7fe70ee0447ddd
  support: supports
  summary: NCBI Gene assigns HXT1 (YHR094C, SGD S000001136) to S. cerevisiae S288C,
    taxon 559292. It lists the transcript NM_001179224.1 and protein NP_011962.1.
    The cross-references include P32465.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-hxt1-lacZ
  kind: primary_source
  reference: PMID:9832517
  locator: p. 1388, Fig. 10G, HXT1-lacZ, dark and light bars. See p. 1386, text above
    Discussion.
  snapshot_sha256: de32880525af5e263deff790687ec065532652ff9a23f65fa0e36679a7c07503
  support: supports
  summary: High-glucose HXT1 reporter activities were 6100, 4932, 5940 and 2620 Miller
    units in wild type, mig1, mig2 and the double deletion, respectively. The low-glucose
    glycerol values were 55, 45, 57 and 28. The authors leave direct binding open.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-hxt1-array
  kind: primary_source
  reference: PMID:19087243
  locator: Results, Combinatorial regulation of the HXT genes by Mig1 and Mig2, final
    paragraph on HXT1 and HXT3. / Results, Promoters whose activation depend on Mig1
    and/or Mig2 are enriched for PAC and rRPE motifs, first paragraph.
  snapshot_sha256: aa78c6c767f42018d9c84f384a2d72f727daac8e5f5ade499af9c21c83e6a837
  support: supports
  summary: HXT1 RNA in the mig1 mig2 double deletion fell to 4% of the wild-type signal
    on 2% glucose. The authors found no single-mutant effect. They measured HXT1 only
    on the array. The double deletion result establishes a joint dependence. The authors
    consider an indirect explanation for lower HXT1 and HXT3 expression involving
    Rgt1. The expression contrasts cannot establish direct promoter activation by
    either Mig protein.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-hxt1-table
  kind: primary_source
  reference: PMID:19087243
  locator: Additional file 2, 1471-2164-9-601-S2.xls, Blad1, A3:I4, A51:I51 and A84.
  snapshot_sha256: aa78c6c767f42018d9c84f384a2d72f727daac8e5f5ade499af9c21c83e6a837
  support: supports
  summary: For YHR094C (HXT1), the table displays the mig1 and double-deletion ratios
    to wild type as 0.6 and 0.0. The Results give 4% for the latter. The one-decimal
    display cannot establish complete loss of expression.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-emi2-lacZ
  kind: primary_source
  reference: PMID:9832517
  locator: p. 1378, construction of promoter fusions. p. 1380, Table 2, pBM3461. p.
    1386, Table 5, row 3. / pp. 1380, 1386–1387, pBM3461 in Table 2, YDR516 in Table
    5, Fig. 9C and caption.
  snapshot_sha256: de32880525af5e263deff790687ec065532652ff9a23f65fa0e36679a7c07503
  support: supports
  summary: The paper labels the glucokinase homolog YDR516. The reporter contains
    its promoter fused to lacZ. The assay measures beta-galactosidase activity and
    does not measure Emi2 abundance or catalysis. For the YDR516 promoter fusion the
    4% glucose values were below 1, 25, 27 and 317 Miller units in wild type, mig1,
    mig2 and the double deletion. The corresponding values with glycerol and low glucose
    were 258, 663, 266 and 523. This assay measured a reporter.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-emi2-array
  kind: primary_source
  reference: PMID:19087243
  locator: Additional file 1, 1471-2164-9-601-S1.xls, Blad1, A3:I4, A40:I40 and A104.
  snapshot_sha256: aa78c6c767f42018d9c84f384a2d72f727daac8e5f5ade499af9c21c83e6a837
  support: supports
  summary: For YDR516C (EMI2), the mig1 and double-deletion expression ratios to wild
    type are 1.5 and 2.1, with listed P values of 0.093 and 0.013. The single deletion
    does not meet the stated twofold threshold. The motif flag is not a binding measurement.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-fig2-image
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC7524853.1/438_2020_1715_Fig2_HTML.jpg
  locator: Original image, D and E, middle mannose block.
  snapshot_sha256: c9ee6221615cefe62b5e4700dacd0b30c8f13b1453df1b17c65b1dae17c9a33b
  support: supports
  summary: The mean early maximum of the localization index was about 0.45 in wild
    type, 0.436 without Hxk1, 0.531 without Hxk2 and 0.332 in the double deletion.
    The double mutant retained an early response. From 240 to 480 minutes, the means
    were 0.196 for wild type, 0.187 without Hxk1, 0.134 without Hxk2 and 0.113 without
    either hexokinase. The latter two groups approached their pre-shift baselines.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-fig3-image
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC7524853.1/438_2020_1715_Fig3_HTML.jpg
  locator: Original image, A and B, middle mannose block.
  snapshot_sha256: 4e184f0d44d5c3ad4a23656da523b2d4df542b2c92836054130c18f5ebbd0d11
  support: supports
  summary: The reported means of the early Mig1-GFP maxima were 0.324 with vector,
    0.531 with extra Hxk2, 0.512 with Hxk1 and 0.420 with extra Glk1. The vector baseline
    includes chromosomal GLK1. Late means were 0.134 with vector, 0.158 with Hxk2,
    0.203 with Hxk1 and 0.125 with extra Glk1. The authors describe recovery of shuttling
    for the hexokinases. The Hxk2 group is sparse and its late mean is close to the
    vector value.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-fig4-image
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC7524853.1/438_2020_1715_Fig4_HTML.jpg
  locator: Original image, B, second block of four groups.
  snapshot_sha256: e78c20c62c84e78a588a72a90c24b2dd65ac6bea0d17e3fc2fdb2ac7a3a73e99
  support: supports
  summary: The late HXK1 promoter–Citrine labels read 287 for wild type, 730 for HXK1
    loss, 1300 for HXK2 loss and 622 for the double deletion. The labels and axis
    differ in scale. The corresponding ratios to wild type are about 2.54, 4.53 and
    2.17.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-repression-table
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC2631581.1/1471-2164-9-601-S1.xls
  locator: Blad1, A3:I4, A19:I19, A40:I40 and A104.
  snapshot_sha256: 9d5ceb1a12b936ac524864ea1ea2902c30824bf193e8f98c626b9adf2ad508a6
  support: supports
  summary: For YFR053C (HXK1), expression relative to wild type was 2.1 in the mig1
    deletion and 2.5 in the double deletion. The redundancy measure is 0.166. These
    ratios use the same wild-type denominator. The table does not give a direct test
    comparing the two mutant means. For YDR516C (EMI2), the mig1 and double-deletion
    expression ratios to wild type are 1.5 and 2.1, with listed P values of 0.093
    and 0.013. The single deletion does not meet the stated twofold threshold. The
    motif flag is not a binding measurement.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-positive-table
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC2631581.1/1471-2164-9-601-S2.xls
  locator: Blad1, A3:I4, A51:I51 and A84.
  snapshot_sha256: 1a5b0cb3322bce5cfd8b4f45556cb3d92cd517eede361dbdc627bdea31b8c85b
  support: supports
  summary: For YHR094C (HXT1), the table displays the mig1 and double-deletion ratios
    to wild type as 0.6 and 0.0. The Results give 4% for the latter. The one-decimal
    display cannot establish complete loss of expression.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-array-strains
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC2631581.1/1471-2164-9-601-S4.xls
  locator: Additional file 4, Table S3, Blad1 A1:C3, A6:C13 and A16.
  snapshot_sha256: 24da42d1e524270781040949c5b69117d68477dc20c0f453e95cc1a7bd3e7da2
  support: supports
  summary: The table lists BY4742, Y14403 (mig1), Y14575 (mig2) and H1447 (mig1 mig2)
    among eight strains sharing the BY4742 markers. These are distinct from the 1998
    promoter comparison strains.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-9832517-abstract
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A9832517+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  locator: 'Europe PMC MED, #/resultList/result/0, pmid, doi, title and abstractText.'
  snapshot_sha256: ab9a5a59d8bec4cd2a95a2a84c8ef1d98b61a56464bf25ce6f35d0c3d9e9c715
  support: supports
  summary: The authors distinguish overlapping repressor effects in budding yeast.
    The promoter values were read in the original Figures 9 and 10. Both files represent
    the same study.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: mig1-42845491-abstract
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A42845491+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  locator: 'Europe PMC MED, #/resultList/result/0, pmid, doi, title and abstractText.'
  snapshot_sha256: 4dae9f366841cd9001295bac05cc10613c62cf9aad761ec9a24d15b313416180
  support: supports
  summary: The unreviewed study concerns glucose-responsive repression in budding
    yeast. The article provides the four-site comparison. Both files represent the
    same study.
  accessed_at: '2026-12-20T14:27:27.728749Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: In budding yeast, the initial nuclear response of Mig1 to mannose persisted
    after loss of both hexokinases. Later shuttling depended on Hxk2 at native expression
    levels. Kinase activity, promoter output and sugar-product detection remain distinct.
    The Hxk1 and Hxk2 assay finding remains open.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  evidence_ids:
  - native
  - mig1-labeled-product
  - mig1-w303-viability
  - mig1-w303-complement
  - mig1-w303-markers
  - mig1-early-signal
  - mig1-selection
  - mig1-extra-kinases
  - mig1-late-signal
  - mig1-shortened-hxk2
  - mig1-promoter-strains
  - mig1-mannose-promoter
  - mig1-decoupling
  - mig1-prior-regulation
  - mig1-nuclear-model
  - mig1-rna-design
  - mig1-sample-order
  - mig1-strain-table
  - mig1-emi2-rna
  - mig1-global-response
  - mig1-ena-conflict
  - mig1-emi2-reference
  - mig1-emi2-locus
  - mig1-hxk1-rna
  - mig1-reverse-test
  - mig1-hxt1-rna
  - mig1-hxt7-rna
  - mig1-hxt-pair
  - mig1-glk1-rna
  - mig1-hxk2-identity
  - mig1-glk1-locus
  - mig1-reporter
  - mig1-hxk1-identity
  - mig1-hxk1-locus
  - mig1-shuttling
  - mig1-measurement
  - mig1-atlas
  - mig1-compartments
  - mig1-identity
  - mig1-sugar
  - mig1-glk1-identity
  - mig1-emi2-constructs
  - mig1-lacZ
  - mig1-strain-difference
  - mig1-hxk1-lacZ
  - mig1-array-design
  - mig1-array-class
  - mig1-reporter-sites
  - mig1-hxk1-array
  - mig1-mig2-identity
  - mig1-hxt1-locus
  - mig1-hxt1-lacZ
  - mig1-hxt1-array
  - mig1-hxt1-table
  - mig1-emi2-lacZ
  - mig1-emi2-array
  - mig1-fig2-image
  - mig1-fig3-image
  - mig1-fig4-image
  - mig1-repression-table
  - mig1-positive-table
  - mig1-array-strains
  - mig1-9832517-abstract
  - mig1-42845491-abstract
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The three Mig1 localization comparisons agree with the W303 strain table
    and the separate time windows. Extra expression of either hexokinase supported
    late shuttling. Extra Glk1 increased the early response only. The promoter studies
    identify conditional effects of Mig1 and Mig2 on HXK1, EMI2 and HXT1. The S288C
    protein and gene cross-references agree with the assignments. Read the imaging
    panels, the strain and expression tables and the original promoter figures. Verified
    the twelve RNA sample labels against the run archive and recalculated the triplicate
    means and the high-glucose ratios without S10. The ratio of HXK1 RNA in the HXK2
    deletion to wild type was 4.72 at high glucose and 0.86 after restriction. These
    comparisons do not establish direct transcriptional control by Hxk2.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  evidence_ids:
  - native
  - mig1-labeled-product
  - mig1-w303-viability
  - mig1-w303-complement
  - mig1-w303-markers
  - mig1-early-signal
  - mig1-selection
  - mig1-extra-kinases
  - mig1-late-signal
  - mig1-shortened-hxk2
  - mig1-promoter-strains
  - mig1-mannose-promoter
  - mig1-decoupling
  - mig1-prior-regulation
  - mig1-nuclear-model
  - mig1-rna-design
  - mig1-sample-order
  - mig1-strain-table
  - mig1-emi2-rna
  - mig1-global-response
  - mig1-ena-conflict
  - mig1-emi2-reference
  - mig1-emi2-locus
  - mig1-hxk1-rna
  - mig1-reverse-test
  - mig1-hxt1-rna
  - mig1-hxt7-rna
  - mig1-hxt-pair
  - mig1-glk1-rna
  - mig1-hxk2-identity
  - mig1-glk1-locus
  - mig1-reporter
  - mig1-hxk1-identity
  - mig1-hxk1-locus
  - mig1-shuttling
  - mig1-measurement
  - mig1-atlas
  - mig1-compartments
  - mig1-identity
  - mig1-sugar
  - mig1-glk1-identity
  - mig1-emi2-constructs
  - mig1-lacZ
  - mig1-strain-difference
  - mig1-hxk1-lacZ
  - mig1-array-design
  - mig1-array-class
  - mig1-reporter-sites
  - mig1-hxk1-array
  - mig1-mig2-identity
  - mig1-hxt1-locus
  - mig1-hxt1-lacZ
  - mig1-hxt1-array
  - mig1-hxt1-table
  - mig1-emi2-lacZ
  - mig1-emi2-array
  - mig1-fig2-image
  - mig1-fig3-image
  - mig1-fig4-image
  - mig1-repression-table
  - mig1-positive-table
  - mig1-array-strains
  - mig1-9832517-abstract
  - mig1-42845491-abstract
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: Keep the major finding open. The new reaction-product evidence lacks an
    isozyme assignment. The nuclear localization comparison used a deletion of residues
    7–16 and cannot clarify the mannose assay of the protein missing the first 15
    residues.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  evidence_ids:
  - native
  - mig1-labeled-product
  - mig1-w303-viability
  - mig1-w303-complement
  - mig1-w303-markers
  - mig1-early-signal
  - mig1-selection
  - mig1-extra-kinases
  - mig1-late-signal
  - mig1-shortened-hxk2
  - mig1-promoter-strains
  - mig1-mannose-promoter
  - mig1-decoupling
  - mig1-prior-regulation
  - mig1-nuclear-model
  - mig1-rna-design
  - mig1-sample-order
  - mig1-strain-table
  - mig1-emi2-rna
  - mig1-global-response
  - mig1-ena-conflict
  - mig1-emi2-reference
  - mig1-emi2-locus
  - mig1-hxk1-rna
  - mig1-reverse-test
  - mig1-hxt1-rna
  - mig1-hxt7-rna
  - mig1-hxt-pair
  - mig1-glk1-rna
  - mig1-hxk2-identity
  - mig1-glk1-locus
  - mig1-reporter
  - mig1-hxk1-identity
  - mig1-hxk1-locus
  - mig1-shuttling
  - mig1-measurement
  - mig1-atlas
  - mig1-compartments
  - mig1-identity
  - mig1-sugar
  - mig1-glk1-identity
  - mig1-emi2-constructs
  - mig1-lacZ
  - mig1-strain-difference
  - mig1-hxk1-lacZ
  - mig1-array-design
  - mig1-array-class
  - mig1-reporter-sites
  - mig1-hxk1-array
  - mig1-mig2-identity
  - mig1-hxt1-locus
  - mig1-hxt1-lacZ
  - mig1-hxt1-array
  - mig1-hxt1-table
  - mig1-emi2-lacZ
  - mig1-emi2-array
  - mig1-fig2-image
  - mig1-fig3-image
  - mig1-fig4-image
  - mig1-repression-table
  - mig1-positive-table
  - mig1-array-strains
  - mig1-9832517-abstract
  - mig1-42845491-abstract
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  evidence_ids:
  - projection
findings:
- finding_id: hexokinase-mannose-assays
  issue_key: mannose-yeast-20261212-hexokinase-mannose
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Purified Hxk1 mannose kinetics and product verification in specific Hxk2
    preparations remain unresolved
  description: A purified yeast hexokinase produced labeled mannose 6-phosphate. The
    report leaves its isozyme and species unspecified. The early Mig1 response and
    survival of the W303-derived double mutant during imaging do not resolve the growth
    difference across strains. Neither reporter output nor shuttling establishes purified
    Hxk1 kinetics or the method of sugar-product detection for full-length and shortened
    Hxk2.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  field_paths:
  - mechanistic_edges[edge-009]
  - mechanistic_edges[edge-023]
  - mechanistic_edges[edge-027]
  - mechanistic_edges[edge-005]
  - mechanistic_edges[edge-019]
  - mechanistic_edges[edge-026]
  - mechanistic_edges[mannose-regulates-glk1-assembly]
  - mechanistic_edges[mannose-curated-002]
  - mechanistic_edges[mannose-curated-003]
  - mechanistic_edges[id=edge-018]
  - mechanistic_edges[id=edge-021]
  - mechanistic_edges[id=edge-024]
  - mechanistic_edges[id=edge-028]
  - mechanistic_edges[id=hxk2-regulates-mannose-uptake]
  - mechanistic_edges[id=mannose-entry-to-glk1]
  - mechanistic_edges[id=mannose-entry-to-hxk1]
  - mechanistic_edges[id=mannose-entry-to-hxk2]
  - references[id=PMID:7021369]
  - mechanistic_edges[id=hxk1-regulates-mig1-localization]
  - mechanistic_edges[id=hxk2-regulates-mig1-localization]
  - mechanistic_edges[id=glk1-regulates-mig1-localization]
  - mechanistic_edges[id=mannose-regulates-mig1-localization]
  - mechanistic_edges[id=emi2-encodes-emi2-protein]
  - references[id=PMID:1332548]
  evidence_ids:
  - native
  - 1977-genetics-growth
  - 1977-isozyme-strains
  - 1989-hxk2-assay-recheck
  - 1982-c302-mannose
  - 2003-sigma-type
  - 1985-native-glucokinase
  - predecessor
  - source-bindings
  - hxk1-ncbi-gene
  - hxk2-ncbi-gene
  - glk1-ncbi-gene
  - db-y1315-northerns
  - hxk2-kinetics-growth
  - pgi-inhibition
  - geo-platform
  - geo-replay
  - maitra-fractions
  - isozyme-growth-controls
  - p1-kinase-comparison
  - hxk2-nucleotide-and-sugar-detection
  - pii-mgatp-constants
  - pii-binding
  - glk1-assembly-assays
  - glk1-product-coupling
  - pmi-anomer-controls
  - hxk1-reaction-class
  - hxk2-reaction-class
  - hxk1-promoter-comparison
  - mannose-protein-mappings
  - permeabilized-yeast-product
  - tritium-entry-and-loss
  - glucokinase-d308
  - hxk2-product-readout
  - hxk2-mass-and-material
  - hxk2-control-background
  - hxk2-uptake-hypothesis
  - hxk2-loss-and-mannose-entry
  - hxk2-rna-controls
  - hxk2-blot-image
  - hxt1-uptake-comparison
  - hxt1-substrate-label
  - mig1-labeled-product
  - mig1-w303-viability
  - mig1-w303-complement
  - mig1-w303-markers
  - mig1-early-signal
  - mig1-extra-kinases
  - mig1-late-signal
  - mig1-selection
  - mig1-shortened-hxk2
  - mig1-measurement
  - mig1-fig2-image
  - mig1-fig3-image
  - mig1-emi2-constructs
  - mig1-hxk1-identity
  - mig1-hxk2-identity
  - mig1-glk1-identity
  normalization_reason: The persisted occurrence remains open and distinguishes preparation-specific
    nucleotide turnover, enzyme-coupled sugar detection, commercial type identity
    and whole-cell growth.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mannose-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T101442Z-mannose-yeast-causal-graph
    finding_id: hexokinase-mannose-assays
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-mannose-evidence-followup
    finding_id: hexokinase-mannose-assays
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-mannose-primary-followup
    finding_id: hexokinase-mannose-assays
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-mannose-historical-isozyme-followup
    finding_id: hexokinase-mannose-assays
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-mannose-isoenzyme-segregant-growth
    finding_id: hexokinase-mannose-assays
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-mannose-commercial-pii-kinetics
    finding_id: hexokinase-mannose-assays
  - repository: CultureBotAI/PathwayMech
    review_id: 20261218T211808Z-yeast-mannose-isomerase-carbon-response
    finding_id: hexokinase-mannose-assays
  - repository: CultureBotAI/PathwayMech
    review_id: 20261219T152806Z-yeast-mannose-anomer-exchange-and-kinase-assays
    finding_id: hexokinase-mannose-assays
  - repository: CultureBotAI/PathwayMech
    review_id: 20261220T064742Z-yeast-mannose-uptake-and-beta-phosphate-exchange
    finding_id: hexokinase-mannose-assays
  disposition_reason: The two hexokinase product links and all four transfers from
    the free intracellular pool are predictions. Growth with both hexokinase activities
    absent differed between D308 and the S288C-background vector control. The separate
    HXK2 uptake study identifies a growth-stage effect but cannot explain the strain
    discrepancy. The Glk1 coupling system and the Pmi40 exchange spectrum address
    different proteins.
actions:
- action_id: inspect-hexokinase-mannose-assays
  description: Retain the two predicted mannose 6-phosphate products. Seek an original
    report assigning a purified mannose assay to Hxk1 and documentation identifying
    the sugar readout in the two Hxk2 preparations. Check the protein forms, substrate,
    nucleotide readout and coupled product assay independently.
  finding_ids:
  - hexokinase-mannose-assays
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mannose-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify exact yeast isozyme, preparation, mannose substrate, product, co-substrate,
    controls and experimental conditions.
  - Update through native curation/history, regenerate projections, pass required
    checks and save a successor scientific assessment.
limitations:
- The tritium study reports synthesis with purified yeast hexokinase in its abstract.
  It cannot identify the product of either specific isozyme. The earlier growth and
  transport comparisons still differ in strain and readout.
- The W303 study used separate Mig1-GFP and HXK1 promoter reporters. The localization
  index is a normalized fluorescence ratio. The late Hxk2 plasmid group in mannose
  is sparse and survival varied with expression. A viable vector control does not
  establish sustained growth.
- S3 Table labels MSY1255 as the HXK2 deletion. S1 Table omits this identifier. All
  twelve ENA experiment titles agree with the workbook and list S288c in the strain
  field. S10 links to a wild-type BioSample despite a deletion title. The workbook
  reports zero HXK2 TPM for S10. Excluding it preserves all five directions but cannot
  authenticate the sample.
- The RNA ratios are descriptive. Methods and the Fig. 11 legend give different false
  discovery thresholds. The comparison after two hours of glucose restriction differs
  from glucose exhaustion. An older study could not distinguish HXT6 from HXT7. Unique
  assignment in the later RNA experiment has not been independently verified.
- The historical promoter figures use different double-deletion strains. The 2% glucose
  array experiment and the 4% glucose reporter study differ in readout, strain and
  condition. The HXT1 table displays 0.0 for the double mutant and the text gives
  4% of wild type.
- The FY4 reporter study is a preprint. Deleting predicted sites in a reporter tests
  sequence dependence without establishing occupancy. Its glucose comparison does
  not extend to mannose. The two abstracts and their corresponding articles are separate
  representations of the same studies.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261220T064742Z-yeast-mannose-uptake-and-beta-phosphate-exchange
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The first nuclear response of Mig1 persisted without either hexokinase. Later shuttling
  and the measurements of mannose phosphorylation address different events. The truncated
  proteins used for localization and catalysis differ at their N termini.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
