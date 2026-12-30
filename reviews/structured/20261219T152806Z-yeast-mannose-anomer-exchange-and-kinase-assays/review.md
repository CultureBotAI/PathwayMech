# Scientific successor review of mannose degradation

- Review: 20261219T152806Z-yeast-mannose-anomer-exchange-and-kinase-assays
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-19T15:28:00.702592Z
- Finished UTC: 2026-12-19T15:28:06.201766Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The yeast graph distinguishes kinase-specific evidence, mannose phosphate anomer exchange and the beta substrate of Pmi40. Glk1 assembly, carbon-dependent localization and inhibition are separated from phosphorylation. Purified Hxk1 kinetics and Hxk2 product verification remain open.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 4f0dc317738ca52c354f9aadf5158aabea6547f6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-1743 | data/pathways/mannose-degradation.yaml | maintained | mannose degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-compartment-and-mannose-release-1219/kgx | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-1743 | 8448 passed, 3 skipped, 22 warnings in 11310.00s (3:08:29) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-1743 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-1743.

The yeast graph distinguishes kinase-specific evidence, mannose phosphate anomer exchange and the beta substrate of Pmi40. Glk1 assembly, carbon-dependent localization and inhibition are separated from phosphorylation. Purified Hxk1 kinetics and Hxk2 product verification remain open.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-1743.

The coupled primary experiment distinguishes spontaneous exchange from the additional effect of active Pgi1. Independent NMR spectra demonstrate exchange by Ymr099c. The Glk1 study compares mannose and its phosphate in separate sedimentation lanes. The earlier glucokinase experiments distinguish ADP detection from a sugar-phosphate readout. All 29 imported facts were traced to their model evidence. The original UniProtKB rows agree with the four protein mappings. Rhea and ChEBI distinguish protonation from anomer specificity. Direct substrate comparisons take precedence over the inconsistent later discussion of Pmi40. The protein annotation for exchange cites the same experiment and adds no independent replication.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: gomodel:YeastPathways_PWY3O-1743.

Retain the major assay finding. The two purified Hxk2 forms, commercial PII, commercial enzyme of unspecified isozyme and pooled hexokinases remain distinct. The four activity locations, four kinase connections and the downstream contribution of anomer exchange are predictions.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-1743.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### hexokinase-mannose-assays: Purified Hxk1 mannose kinetics and product verification in specific Hxk2 preparations remain unresolved

major / open / confirmed; issue key: mannose-yeast-20261212-hexokinase-mannose.

The 1970 mannose row pooled the hexokinases. Its other hexokinase column quotes an earlier comparison. The anomer study used a commercial enzyme without an isozyme assignment. The single-isozyme growth and phosphorylation comparisons still leave purified Hxk1 kinetics unresolved. Commercial PII activity was measured through nucleotide turnover, while the later PII binding study used NMR. Neither establishes how the 1989 full-length and shortened Hxk2 preparations were assayed with mannose or independently verifies the sugar product. Glk1 assembly, coupled product detection and promoter measurements answer different questions.

## Recommended Actions And Acceptance Checks

### inspect-hexokinase-mannose-assays

Look for an isozyme-defined Hxk1 mannose assay with a specified donor, kinetic measurements and product controls. Check the full 1977 strain comparison and the detection chemistry for the two 1989 Hxk2 preparations. Distinguish binding, ADP or ATP detection, and evidence identifying mannose 6-phosphate.

- Verify exact yeast isozyme, preparation, mannose substrate, product, co-substrate, controls and experimental conditions.
- Update through native curation/history, regenerate projections, pass required checks and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/mannose-degradation.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 78 top-level edges and 41 references. The coupled primary experiment distinguishes spontaneous exchange from the additional effect of active Pgi1. Independent NMR spectra demonstrate exchange by Ymr099c. The Glk1 study compares mannose and its phosphate in separate sedimentation lanes. The earlier glucokinase experiments distinguish ADP detection from a sugar-phosphate readout. |
| predecessor | reviews/structured/20261218T211808Z-yeast-mannose-isomerase-carbon-response/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Retain the major assay finding. The two purified Hxk2 forms, commercial PII, commercial enzyme of unspecified isozyme and pooled hexokinases remain distinct. The four activity locations, four kinase connections and the downstream contribution of anomer exchange are predictions. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-1743; .temp/causal-graphs-2026-12-10/yeast-compartment-and-mannose-release-1219/final-projection-reading.json and .temp/causal-graphs-2026-12-10/yeast-compartment-and-mannose-release-1219/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. All protein mappings are unchanged. The article and the atlas workbook retain their record-specific checksums. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-compartment-and-mannose-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The coupled primary experiment distinguishes spontaneous exchange from the additional effect of active Pgi1. Independent NMR spectra demonstrate exchange by Ymr099c. The Glk1 study compares mannose and its phosphate in separate sedimentation lanes. The earlier glucokinase experiments distinguish ADP detection from a sugar-phosphate readout. |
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

## Limits And Additional Notes

- The 1982 commercial C-302 lot, strain, complete sequence and N-terminal state were unspecified. The independent commercial type mapping does not identify the assayed material as sequence-confirmed S288C protein. Forward and reverse rates had different reference substrates. The assay measured ADP or ATP and did not independently identify its sugar product or select a named anomer.
- The 1985 G-517/CECT 1317 glucokinase fraction was partially purified. Its coupled sugar-phosphate readout supplies no independent structural product identification and does not supply the missing 1989 Hxk2 readout.
- The single-isozyme growth genetics, the preserved abstract for the separate 1977 phosphorylation comparison, transcribed-gene measurements in DBY1315 and the two 1989 Hxk2 preparations retain their own experimental scopes. Purified Hxk1 mannose kinetics, exact historical alleles, endogenous Emi2 contribution and individual branch fluxes remain unmeasured.
- The DBY1315 blots, S-150-2B measurements and CEN.PK-derived disruption series use different genetic backgrounds and carbon-source comparisons. The deposited data check the published RNA ratios within one study. Neither the lysate assay nor the pool measurements quantify a specific kinase contribution to intracellular flux.
- The 1973 study was inspected in a web extraction of the JBC reprint. The retained text has OCR errors. The readable summary and results support beta specificity and enzyme-assisted exchange. The extraction does not support precise rates from damaged table cells. The fructose phosphate anomer remains unresolved.
- The 2006 discussion names different anomers in adjacent statements about phosphomannose isomerase. Its NMR experiment establishes exchange by Ymr099c. The 1973 specificity experiment supports use of beta by the downstream enzyme. Relative intracellular contributions from Pgi1, Ymr099c and spontaneous exchange remain unknown.
- The Glk1 activity plateau, the D-xylose inhibition constants and the Emi2 metal comparison were measured with glucose. The Glk1 sedimentation lanes establish a response to added mannose and its phosphate. They do not give a rate for mannose phosphorylation by the polymer.
- The indexed PII binding abstract concerns ligand discrimination. The inhibitory metal abstract is truncated. Its proposed hydroxide species derive from pH dependence. Neither free-ion concentrations nor physiological inhibition were established.
- Atlas and microscopy results describe fluorescent fusions under specific conditions. Promoter output, protein abundance, assembly and enzyme location supply no direct measurement of compartment-specific mannose flux.
- The two enzyme-assisted exchange reactions and spontaneous exchange have distinct evidence. PII binding, glucokinase assembly and sugar-specific product detection address different questions.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T152806Z-yeast-mannose-anomer-exchange-and-kinase-assays
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of mannose degradation
started_at: '2026-12-19T15:28:00.702592Z'
finished_at: '2026-12-19T15:28:06.201766Z'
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
summary: The yeast graph distinguishes kinase-specific evidence, mannose phosphate
  anomer exchange and the beta substrate of Pmi40. Glk1 assembly, carbon-dependent
  localization and inhibition are separated from phosphorylation. Purified Hxk1 kinetics
  and Hxk2 product verification remain open.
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
  - path: data/pathways/mannose-degradation.yaml
    sha256: e53d41ae1e7fd7161aee1bb3d5240806d9bc306241075f1ffff1051905aa69de
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-compartment-and-mannose-application.json
    sha256: 00c0a82b5159b4b6232d44dc025867b1c983d8ad10880c9d37cbfca49b6c00d1
    role: context
  - path: reviews/structured/20261218T211808Z-yeast-mannose-isomerase-carbon-response/review.yaml
    sha256: 69da78457c33a3f03ea6920610731e3e52ad6fdd9f6dc82e3ac7e0143687e5a3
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
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-compartment-and-mannose-release-1219/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-compartment-and-mannose-release-1219/kgx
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
  summary: 8448 passed, 3 skipped, 22 warnings in 11310.00s (3:08:29)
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
  accessed_at: '2026-12-19T15:28:06.201766Z'
  support: supports
  snapshot_sha256: e53d41ae1e7fd7161aee1bb3d5240806d9bc306241075f1ffff1051905aa69de
  summary: The record has 78 top-level edges and 41 references. The coupled primary
    experiment distinguishes spontaneous exchange from the additional effect of active
    Pgi1. Independent NMR spectra demonstrate exchange by Ymr099c. The Glk1 study
    compares mannose and its phosphate in separate sedimentation lanes. The earlier
    glucokinase experiments distinguish ADP detection from a sugar-phosphate readout.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261218T211808Z-yeast-mannose-isomerase-carbon-response/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-19T15:28:06.201766Z'
  support: context_only
  snapshot_sha256: 69da78457c33a3f03ea6920610731e3e52ad6fdd9f6dc82e3ac7e0143687e5a3
  summary: Retain the major assay finding. The two purified Hxk2 forms, commercial
    PII, commercial enzyme of unspecified isozyme and pooled hexokinases remain distinct.
    The four activity locations, four kinase connections and the downstream contribution
    of anomer exchange are predictions.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-1743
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
  summary: The coupled primary experiment distinguishes spontaneous exchange from
    the additional effect of active Pgi1. Independent NMR spectra demonstrate exchange
    by Ymr099c. The Glk1 study compares mannose and its phosphate in separate sedimentation
    lanes. The earlier glucokinase experiments distinguish ADP detection from a sugar-phosphate
    readout.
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
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The yeast graph distinguishes kinase-specific evidence, mannose phosphate
    anomer exchange and the beta substrate of Pmi40. Glk1 assembly, carbon-dependent
    localization and inhibition are separated from phosphorylation. Purified Hxk1
    kinetics and Hxk2 product verification remain open.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  evidence_ids:
  - native
  - mannose-kinase-direction
  - mannose-isomerase-directions
  - anomer-stoichiometry
  - glk1-product-coupling
  - emi2-sugar-and-metal-readouts
  - pmi-inhibitory-species
  - pgi1-c1-and-c2
  - glk1-subunit-comment
  - glk1-assembly-assays
  - maitra-fractions
  - kinase-nuclear-comparison
  - hxk1-promoter-comparison
  - mannose-phosphate-charge
  - fructose-phosphate-scope
  - mannose-ring
  - xylose-scope
  - atlas-kinase-distribution
  - atlas-reporter-construction
  - ymr099c-noesy
  - pmi-anomer-controls
  - ymr099c-s288c
  - pii-binding
  - hxk1-reaction-class
  - hxk2-reaction-class
  - pmi40-annotation
  - hxk2-nucleotide-and-sugar-detection
  - pii-mgatp-constants
  - isozyme-growth-controls
  - p1-kinase-comparison
  - pmi40-complementation
  - mannose-model-evidence
  - mannose-protein-mappings
  - mannose-rhea-directions
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The coupled primary experiment distinguishes spontaneous exchange from
    the additional effect of active Pgi1. Independent NMR spectra demonstrate exchange
    by Ymr099c. The Glk1 study compares mannose and its phosphate in separate sedimentation
    lanes. The earlier glucokinase experiments distinguish ADP detection from a sugar-phosphate
    readout. All 29 imported facts were traced to their model evidence. The original
    UniProtKB rows agree with the four protein mappings. Rhea and ChEBI distinguish
    protonation from anomer specificity. Direct substrate comparisons take precedence
    over the inconsistent later discussion of Pmi40. The protein annotation for exchange
    cites the same experiment and adds no independent replication.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  evidence_ids:
  - native
  - mannose-kinase-direction
  - mannose-isomerase-directions
  - anomer-stoichiometry
  - glk1-product-coupling
  - emi2-sugar-and-metal-readouts
  - pmi-inhibitory-species
  - pgi1-c1-and-c2
  - glk1-subunit-comment
  - glk1-assembly-assays
  - maitra-fractions
  - kinase-nuclear-comparison
  - hxk1-promoter-comparison
  - mannose-phosphate-charge
  - fructose-phosphate-scope
  - mannose-ring
  - xylose-scope
  - atlas-kinase-distribution
  - atlas-reporter-construction
  - ymr099c-noesy
  - pmi-anomer-controls
  - ymr099c-s288c
  - pii-binding
  - hxk1-reaction-class
  - hxk2-reaction-class
  - pmi40-annotation
  - hxk2-nucleotide-and-sugar-detection
  - pii-mgatp-constants
  - isozyme-growth-controls
  - p1-kinase-comparison
  - pmi40-complementation
  - mannose-model-evidence
  - mannose-protein-mappings
  - mannose-rhea-directions
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: Retain the major assay finding. The two purified Hxk2 forms, commercial
    PII, commercial enzyme of unspecified isozyme and pooled hexokinases remain distinct.
    The four activity locations, four kinase connections and the downstream contribution
    of anomer exchange are predictions.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  evidence_ids:
  - native
  - mannose-kinase-direction
  - mannose-isomerase-directions
  - anomer-stoichiometry
  - glk1-product-coupling
  - emi2-sugar-and-metal-readouts
  - pmi-inhibitory-species
  - pgi1-c1-and-c2
  - glk1-subunit-comment
  - glk1-assembly-assays
  - maitra-fractions
  - kinase-nuclear-comparison
  - hxk1-promoter-comparison
  - mannose-phosphate-charge
  - fructose-phosphate-scope
  - mannose-ring
  - xylose-scope
  - atlas-kinase-distribution
  - atlas-reporter-construction
  - ymr099c-noesy
  - pmi-anomer-controls
  - ymr099c-s288c
  - pii-binding
  - hxk1-reaction-class
  - hxk2-reaction-class
  - pmi40-annotation
  - hxk2-nucleotide-and-sugar-detection
  - pii-mgatp-constants
  - isozyme-growth-controls
  - p1-kinase-comparison
  - pmi40-complementation
  - mannose-model-evidence
  - mannose-protein-mappings
  - mannose-rhea-directions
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
  description: The 1970 mannose row pooled the hexokinases. Its other hexokinase column
    quotes an earlier comparison. The anomer study used a commercial enzyme without
    an isozyme assignment. The single-isozyme growth and phosphorylation comparisons
    still leave purified Hxk1 kinetics unresolved. Commercial PII activity was measured
    through nucleotide turnover, while the later PII binding study used NMR. Neither
    establishes how the 1989 full-length and shortened Hxk2 preparations were assayed
    with mannose or independently verifies the sugar product. Glk1 assembly, coupled
    product detection and promoter measurements answer different questions.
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
actions:
- action_id: inspect-hexokinase-mannose-assays
  description: Look for an isozyme-defined Hxk1 mannose assay with a specified donor,
    kinetic measurements and product controls. Check the full 1977 strain comparison
    and the detection chemistry for the two 1989 Hxk2 preparations. Distinguish binding,
    ADP or ATP detection, and evidence identifying mannose 6-phosphate.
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
- The 1982 commercial C-302 lot, strain, complete sequence and N-terminal state were
  unspecified. The independent commercial type mapping does not identify the assayed
  material as sequence-confirmed S288C protein. Forward and reverse rates had different
  reference substrates. The assay measured ADP or ATP and did not independently identify
  its sugar product or select a named anomer.
- The 1985 G-517/CECT 1317 glucokinase fraction was partially purified. Its coupled
  sugar-phosphate readout supplies no independent structural product identification
  and does not supply the missing 1989 Hxk2 readout.
- The single-isozyme growth genetics, the preserved abstract for the separate 1977
  phosphorylation comparison, transcribed-gene measurements in DBY1315 and the two
  1989 Hxk2 preparations retain their own experimental scopes. Purified Hxk1 mannose
  kinetics, exact historical alleles, endogenous Emi2 contribution and individual
  branch fluxes remain unmeasured.
- The DBY1315 blots, S-150-2B measurements and CEN.PK-derived disruption series use
  different genetic backgrounds and carbon-source comparisons. The deposited data
  check the published RNA ratios within one study. Neither the lysate assay nor the
  pool measurements quantify a specific kinase contribution to intracellular flux.
- The 1973 study was inspected in a web extraction of the JBC reprint. The retained
  text has OCR errors. The readable summary and results support beta specificity and
  enzyme-assisted exchange. The extraction does not support precise rates from damaged
  table cells. The fructose phosphate anomer remains unresolved.
- The 2006 discussion names different anomers in adjacent statements about phosphomannose
  isomerase. Its NMR experiment establishes exchange by Ymr099c. The 1973 specificity
  experiment supports use of beta by the downstream enzyme. Relative intracellular
  contributions from Pgi1, Ymr099c and spontaneous exchange remain unknown.
- The Glk1 activity plateau, the D-xylose inhibition constants and the Emi2 metal
  comparison were measured with glucose. The Glk1 sedimentation lanes establish a
  response to added mannose and its phosphate. They do not give a rate for mannose
  phosphorylation by the polymer.
- The indexed PII binding abstract concerns ligand discrimination. The inhibitory
  metal abstract is truncated. Its proposed hydroxide species derive from pH dependence.
  Neither free-ion concentrations nor physiological inhibition were established.
- Atlas and microscopy results describe fluorescent fusions under specific conditions.
  Promoter output, protein abundance, assembly and enzyme location supply no direct
  measurement of compartment-specific mannose flux.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261218T211808Z-yeast-mannose-isomerase-carbon-response
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The two enzyme-assisted exchange reactions and spontaneous exchange have distinct
  evidence. PII binding, glucokinase assembly and sugar-specific product detection
  address different questions.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
