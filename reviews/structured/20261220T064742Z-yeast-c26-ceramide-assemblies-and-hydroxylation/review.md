# Scientific successor review of sphingolipid biosynthesis (yeast)

- Review: 20261220T064742Z-yeast-c26-ceramide-assemblies-and-hydroxylation
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-20T06:47:38.145371Z
- Finished UTC: 2026-12-20T06:47:42.800012Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The yeast graph now distinguishes C26 acylation of two sphingoid bases, possible reaction orders and hydroxylation of the base versus the acyl chain. Direct cleavage of a defined 2′R-hydroxy C26 phytoceramide remains unresolved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d43be58d4df23bb77e2734c4fa28136b65197f7e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | data/pathways/sphingolipid-biosynthesis-yeast.yaml | maintained | sphingolipid biosynthesis (yeast) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/kgx | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | 8448 passed, 3 skipped, 22 warnings in 8875.89s (2:27:55) |
| git diff --check | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1.

The yeast graph now distinguishes C26 acylation of two sphingoid bases, possible reaction orders and hydroxylation of the base versus the acyl chain. Direct cleavage of a defined 2′R-hydroxy C26 phytoceramide remains unresolved.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1.

Four forward reactions contain 24 material roles. Each equation balances atoms and charge with cytochrome b5 kept protein-bound. Sequence and coordinate checks separate the Lag1–Lac1–Lip1 particle from Lac1–Lip1 assemblies and assign the two zinc sites per chain only to crystallized Scs7. The tracer, competition, fluorescent analog and CoA-release experiments address different substrates and readouts. The C26 structure leaves acyl C2 unspecified. The C26 hydrolysis citation points to a C16 experiment. The ER localization images and cellular pools cannot assign stereospecific turnover.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1.

Keep the Ypc1 and Ydc1 substrate finding open. The proposed substrate, product and transfer assignments are marked as predictions. The W303 membrane comparison supporting Ysr3 remains resolved within that preparation.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### ceramidase-alpha-hydroxy-substrates: Direct turnover of stereodefined 2′-hydroxy phytoceramide remains unmeasured for both paralogs

major / open / confirmed; issue key: sphingolipid-yeast-20261213-ceramidase-alpha-hydroxy-substrates.

The ER localization and lipid-recycling model support access to ceramides. They leave the cleavage of a 2′R-hydroxy C26 substrate unresolved for both candidates. The C26 hydroxylation product CHEBI:52374 leaves the acyl center unspecified. The RHEA:33836 hydrolysis equation instead has a nonhydroxylated chain. Its cited assay measured C16 palmitate release. Neither supplies the missing stereospecific result.

Disposition: The two proposed enzyme links, the two substrate and two fatty acid assignments and their six downstream transfers are predictions. The specific C26 product cannot identify the hydrolysis substrate without resolving acyl stereochemistry. The Mpo1 comparison and ER staining do not distinguish the catalysts.

### ysr3-phytosphingosine-phosphate: The Ysr3 source assignment now has a PHS-phosphate membrane assay with explicit gene and preparation scope

major / resolved / confirmed; issue key: sphingolipid-yeast-20261213-ysr3-phytosphingosine-phosphate.

A gene-specific W303 membrane assay now supports a YSR3-associated increase in PHS-phosphate hydrolysis. The record describes endogenous LCB3 and the near-WT Δlbp2 result. An isolated-Ysr3 activity or a positive endogenous S288C deletion phenotype remains unestablished.

Disposition: A gene-specific W303 membrane assay now supports a YSR3-associated increase in PHS-phosphate hydrolysis. The record describes endogenous LCB3 and the near-WT Δlbp2 result. An isolated-Ysr3 activity or a positive endogenous S288C deletion phenotype remains unestablished.

## Recommended Actions And Acceptance Checks

### resolve-ceramidase-alpha-hydroxy-substrates

Seek an isozyme-resolved forward product assay with a stereodefined 2′-hydroxyacyl phytoceramide. The observed C16 activities and C26 cellular pools have separate evidentiary scopes.

- Verify enzyme, substrate hydroxylation/base state, organism, construct and assay direction.
- Bind exact inspected source evidence, regenerate outputs and save a successor scientific assessment.

### resolve-ysr3-phytosphingosine-phosphate

The gene-specific W303 membrane assay, exact labeled substrate, Δlbp2 and LBP1 controls support the qualified assignment. Purified protein would be required for a broader isolated-catalyst claim.

- Verify enzyme, substrate hydroxylation/base state, organism, construct and assay direction.
- Bind exact inspected source evidence, regenerate outputs and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/sphingolipid-biosynthesis-yeast.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 282 top-level edges and 122 references. Four forward reactions contain 24 material roles. Each equation balances atoms and charge with cytochrome b5 kept protein-bound. Sequence and coordinate checks separate the Lag1–Lac1–Lip1 particle from Lac1–Lip1 assemblies and assign the two zinc sites per chain only to crystallized Scs7. |
| predecessor | reviews/structured/20261218T082408Z-yeast-ceramidases-assays-c26-alternatives/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Keep the Ypc1 and Ydc1 substrate finding open. The proposed substrate, product and transfer assignments are marked as predictions. The W303 membrane comparison supporting Ysr3 remains resolved within that preparation. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1; .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-projection-reading.json and .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. The source mappings are unchanged. The primary and auxiliary source files are distinguished by their checksums. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-cohort-1220-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | Four forward reactions contain 24 material roles. Each equation balances atoms and charge with cytochrome b5 kept protein-bound. Sequence and coordinate checks separate the Lag1–Lac1–Lip1 particle from Lac1–Lip1 assemblies and assign the two zinc sites per chain only to crystallized Scs7. |
| mandala-fig3 | PMID:9419344; Original article, pp. 151–152 Methods and Results; p. 153 Figure 3A and p. 154 Figure 5C. | supports | Figure 3A uses labeled PHS-phosphate in log-phase membranes. YEpLBP2 increased activity above WT while Δlbp2 remained near WT. Figure 5C used sphingosine phosphate. |
| ysr3-identity | UniProtKB:P23501; $.genes[0] and $.comments[1].reaction.name, entry 174. | supports | LBP2 and YSR3 identify the same YKR053C gene product. The reviewed catalytic equation gives DHS-phosphate. |
| voynova-fig2 | PMID:26432633; Published PDF, p. 1205, Fig. 2B legend, YPC1-overexpressing cells and free 24:0;1 and 26:0;1 species; p. 1212 discussion of free-fatty-acid interpretation. | supports | Overexpressing cells accumulate free monohydroxylated C24 and C26 fatty acids. Free fatty acids are pool measurements and the authors discuss alternative fates. |
| voynova-figs2 | DOI:10.1128/EC.00117-15; BioStudies S-EPMC4664882, EC.00117-15_zek999094496so1.pdf, Table S1 p. 3 and Fig. S2A/B p. 8, vector lanes 1–2 and YPC1 lanes 7–8. | supports | In untreated cells the PHS-C26OH TLC band accounted for about 4.5% with vector and 1.4% with YPC1. These are plotted estimates of [14C]serine-labeled lipid fractions. Genotype-dependent mobility supported the band assignment. |
| aerts-table1 | PMID:18500447; Original paper, p. 1934 yeast strain and lipid analysis, p. 1935 Table 1, Phyto-C26-Cer column, pYES2 and pYES2-YDC1 rows. | supports | The membrane lipid concentration decreased from 13.74 ± 2.27 to 8.79 ± 0.65 pmol/µmol Pi with YDC1 overexpression. The column gives acyl length and base class but does not specify fatty-acyl 2-hydroxylation. |
| ypc1-record | UniProtKB:P38298; $.comments[3,5].reaction.name, reviewed entry 172. | supports | The explicit N-palmitoyl phytoceramide has an unsubstituted acyl chain. The generic N-acyl reaction is broader. |
| ydc1-record | UniProtKB:Q02896; $.comments[1,2,3].reaction.name, reviewed entry 181. | supports | The three catalytic fields use sphinganine class chemistry; none identifies the exact hydroxy-phytoceramide turnover. |
| source-model | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1; GO-CAM /facts/54, /facts/131, /facts/164 with their typed subject and object individuals. | supports | The three gene assignments derive from three separate source facts. Both original ceramidase material inputs were normalized more specifically in the preceding curation. |
| reverse-comparator | PMID:24866405; Voynova 2014 main PDF, Figs. 5a–c and accompanying text; Supplementary Fig. S4 discussed in the labeling results. | supports | The Ypc1 reverse reaction and double deletion labeling results do not establish direct forward cleavage by either single enzyme. |
| ypc1-c16-forward | PMID:10702247; Mao et al., pp. 6877–6878 and 6880–6881, Figs. 6A and 7A,C. | supports | Microsomes of YPC1-expressing yeast released labeled palmitic acid from N-palmitoylphytosphingosine. A metal-affinity eluate containing His- and Xpress-tagged yeast Ypc1 showed activity toward this substrate relative to empty-vector eluate. |
| ypc1-c16-reverse | PMID:10702247; Mao et al., pp. 6878 and 6881–6882, Fig. 8A,B. | supports | The increase in labeled C16 phytoceramide was measured after giving yeast microsomes free labeled palmitic acid and phytosphingosine. The product was identified by thin-layer chromatography against a standard. |
| ypc1-er-access | PMID:23445175; University of Fribourg author manuscript, Figs. 3A, 7I and 8A,B on PDF pp. 17, 21 and 22; Methods pp. 3–4 and legends pp. 12–13. | supports | The N-terminal epitope and Kar2 were protected from external protease in intact microsomes. The reporter at 292 was cytosol-accessible, whereas the 233 fusion behaved as lumenal. TNBS in detergent strongly reduced incorporation of labeled palmitate into N-palmitoyl-PHS. That activity assay measured condensation. |
| ypc1-c16-chemistry | RHEA:33756; Rhea release 142 master 33755. Directed IDs 33756 and 33757 and the contains1 roles on the 33755_L/R sides. | supports | The directed pair identifies the palmitoyl phytoceramide, water, phytosphingosine cation and hexadecanoate. The hydrolysis and condensation equations each balance atoms and charge with unit coefficients. |
| ypc1-cortical-er | PMID:24866405; Voynova et al., original manuscript pp. 9–10, Fig. 6b and adjacent localization results. | supports | Fluorescence microscopy compared surface and midsection views of stationary-phase diploid FY1679 cells expressing C-terminally tagged Ypc1. The paper reports a cortical ER distribution in over 90 of 100 cells. |
| ydc1-f2b-tableii | PMID:10900202; Original Methods pp. 31370–31371, Fig. 2B p. 31372, Fig. 3C p. 31373 and Table II p. 31377. | supports | Microsomal YDC1 overexpression had a small effect on C16 phytoceramide. The FLAG eluate was tested on a different substrate. Most WT phytoceramidase activity persisted with YDC1 deleted. |
| c26-alternatives | PMID:32350077; Mori et al., Fig. 8C and legend on p. 1112, with the pathway overview in Fig. 8E. | supports | The authors propose Ypc1 or Ydc1 as the ceramidase supplying a 2-hydroxy C26 fatty acid. The diagram leaves the choice between the proteins open and does not assign the configuration of the acyl center. |
| c26-pools | PMID:32350077; Fig. 8A–B, p. 1112. Results on pp. 1110–1111. | supports | The mpo1 deletion and wild type had comparable 2-hydroxy C26 phytoceramide pools. The authors report a roughly 38-fold decrease for the 2-hydroxy C25 lipid in the deletion. Neither comparison distinguishes the two hydrolases. |
| mpo1-substrate | PMID:32350077; Fig. 8D, p. 1112 and the α-oxidation assay on p. 1106. | supports | The direct Mpo1 experiment starts with a free 2-hydroxy C24 acid and measures the C23 product. It does not test ceramide hydrolysis. |
| model-alternatives | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1; YeastPathways_SPHINGOLIPID-SYN-PWY-1.json, facts 131, 164, 159, 91, 51 and 154. Evidence individuals 269 and 85. | supports | The integrated model assigns YPC1 and YDC1 to separate activities via ECO:0000245. The CHEBI:31998 input and CHEBI:10283 output there are broader than the stereochemically normalized pathway terms. |
| ydc1-c6 | PMID:10900202; Fig. 2A–B, Fig. 3A–C and Table II, pp. 31372, 31373 and 31377. Tagged protein results on p. 31373. | supports | The yeast FLAG eluate liberated dihydrosphingosine from C6 dihydroceramide. The separate bacterial His preparation was inactive. The microsomal C6 activity fell from 5.4 to 0.51 units/mg on deletion of YDC1. The C16 phytoceramide comparison changes both base and chain length. |
| ypc1-c6 | PMID:10702247; Fig. 4A–B, p. 6879, and Fig. 7A–C, p. 6881. | supports | Yeast YPC1 overexpression increased microsomal release of the labeled base. The bacterial metal-affinity eluate containing tagged Ypc1 also gave a dihydroceramidase signal above vector in Fig. 7B. Panel C tests a different substrate. |
| c16-acyl-label | PMID:10900202; Microsomal assays on p. 31371, Fig. 6B on p. 31375 and Table III on p. 31377. | supports | Free labeled palmitate entered dihydroceramide with dihydrosphingosine supplied. Wild type, the ypc1 deletion, the ydc1 deletion and the double deletion yielded 9.8, 1.1, 7.4 and 0.6 units/mg respectively. These rates refer to microsomes. |
| c6-direction | RHEA:38888; Rhea 142, reaction 38888 via 38887_L and 38887_R. Inspect the four contains1 nodes and their ChEBI links. | supports | One N-hexanoyl-sphinganine and water give one sphinganine cation and one hexanoate. The isotope assay measured the released base. The complementary fatty acid follows from the formal equation. |
| c16-direction | RHEA:43441; Rhea 142, reaction 43441 via 43440_L and 43440_R. Inspect the four contains1 nodes and their ChEBI links. | supports | One sphinganine cation and one hexadecanoate give N-hexadecanoylsphinganine and water. This balanced synthesis uses a different acyl chain from the C6 hydrolysis. |
| er-fusions | PMID:10900202; Localization methods on p. 31370 and Fig. 9A–B on p. 31377. | supports | GFPuv fusion fractionation and comparison to the Ysr2 signal support ER localization. The preparation used for FLAG affinity purification was separate. |
| ydc1-topology | UniProtKB:Q02896; Entry v181, comments[4].subcellularLocations[0].location and .topology. | supports | ECO:0000269 supports assignment to the ER membrane. The multipass annotation has the distinct code ECO:0000255. |
| transfer-scope | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1; YeastPathways_SPHINGOLIPID-SYN-PWY-1.json, all 28 RO:0002413 assertions and their endpoint types, with edge-019 and edge-076 in the local graph. | supports | The source connects activities. The two steps flanking Scs7 require lipid subclass comparisons. The serine palmitoyltransferase representations describe one common step. The links do not measure intracellular flux or physical channeling. |
| phytoceramide-model-scope | PMID:32350077; Mori et al., Fig. 8C and legend, printed p. 1112. Fig. 8E illustrates the proposed C18 phytosphingosine and C26 hydroxyacyl branches. / Fig. 8A–B, p. 1112, Results pp. 1110–1111 and LC/MS/MS analyses p. 1106. | supports | The model assigns release of a 2-hydroxy C26:0 fatty acid from its ceramide to Ypc1 or Ydc1. The diagram does not select between them or establish turnover by both. BY4741 and the mpo1 deletion had comparable amounts of the PHS ceramide with a 2-hydroxy C26:0 chain. The authors report about 38-fold less 2-hydroxy C25:0 ceramide in the mutant. These are cellular lipid pools. The comparison does not perturb either ceramidase. |
| er-recycling-model | PMID:42873638; Willner et al., Fig. 6 and legend, p. 11. | supports | The model places release of free very-long-chain fatty acids by ER ceramidases upstream of their reuse. The legend includes Ydc1 and Ypc1. The figure does not identify a particular acyl stereoisomer or report its enzymatic cleavage. |
| ydc1-w303-microscopy | PMID:42873638; Willner et al., Fig. 1A and legend, p. 2, first Results section on p. 3 and key resources table, p. 16. | supports | N-terminal mNeon-Ydc1 and the ER reporter DsRed-HDEL gave overlapping signal in wild-type yeast. The resources table identifies the W303 derivative FFY6424. The correlations in panel C concern other proteins. |
| c26-rhea-citation | RHEA:33836; Rhea 142, rh:33835 rh:citation and rh:directionalReaction, rh:33836 rdfs:label. / Rhea 142, 33836 substrates → 33835_L → contains1 → Participant_33835_compound_7247 → Compound_7247 → chebi. / Rhea 142, 33836 products → 33835_R → contains1 → Participant_33835_compound_7356 → Compound_7356 → chebi. | supports | Master 33835 cites PMID 10702247. Its forward direction 33836 is hydrolysis of an unsubstituted C26 phytoceramide to hexacosanoate and phytosphingosine. The equation contains no 2-hydroxyacyl center. The substrates side of RHEA:33836 contains CHEBI:52980 with coefficient 1. The products side of RHEA:33836 contains CHEBI:31013 with coefficient 1. |
| mao-chain-length | PMID:10702247; Mao et al., p. 6877, preparation of radiolabeled ceramides, p. 6880, Fig. 6A, and p. 6881, Fig. 7C. | supports | The phytoceramide was made with a labeled palmitoyl group. Fig. 6A resolves the liberated palmitate and Fig. 7C tests the affinity eluate. These data concern a C16 acyl chain. |
| maos-microsome-comparison | PMID:10900202; Printed pp. 31370–31372, Methods and Fig. 2B. Separate pYES2-vector, YPC1 and YDC1 microsome lanes; labeled palmitic acid from N-palmitoyl-D-ribo-phytosphingosine. / Printed p. 31377, Table II, Phytoceramidase activity row. Values in units/mg microsomal protein. Table I, p. 31370, identifies the JK9-3d-derived deletion series. | supports | The YDC1 microsomes showed a small increase over vector in C16 phytoceramide hydrolysis. The YPC1 microsomes had much greater activity. The assay separated the released acyl label by TLC. The reported microsomal activities were 19.8 ± 0.5 (wild type), 1.2 ± 0.4 (Δypc1), 19.0 ± 1.0 (Δydc1) and 0.76 ± 0.2 (double deletion). The table describes duplicate measurements in a representative experiment. |
| c26-base-stereo | CHEBI:52374; ChEBI 255, #/entries/CHEBI:52374 statements for chemrof:inchi_string, chemrof:generalized_empirical_formula and IUPAC name. | supports | The C44H89NO5 lipid has a C26 acyl chain with a hydroxyl at C2. In the InChI, atom 42 carries O48 next to carbonyl C44. The tetrahedral layer /t40-,41+,42?,43- specifies the base centers and leaves acyl C2 undetermined. |
| c26-phytoceramide | CHEBI:52980; ChEBI 255, #/entries/CHEBI:52980 statements for IUPAC name and chemrof:generalized_empirical_formula. | supports | The C44H89NO4 molecule is a hexacosanamide of a (2S,3S,4R) trihydroxy C18 base. Its C26 acyl chain has no hydroxy group. |
| c26-dihydroceramide | CHEBI:52962; ChEBI 255, #/entries/CHEBI:52962 statements for IUPAC name. | supports | The C26 amide on a (2S,3R) dihydroxy C18 base retains a methylene at sphingoid C4. |
| c26-acyl-donor | CHEBI:64868; ChEBI 255, #/entries/CHEBI:64868 statements for name, charge and structure. | supports | The C26 saturated acyl group is linked to coenzyme A as a thioester. This form of hexacosanoyl-CoA carries charge −4. |
| hydroxylation-sequence | PMID:9368039; Haak et al., p. 29705, Fig. 1. Ceramides A, B and C with C26 acyl chains and the branches at dihydrosphingosine. / Haak et al., Discussion pp. 29708–29709 on the substrates of Sur2p and Scs7p. Compare the alternatives in Fig. 1. | supports | The scheme places sphingoid C4 hydroxylation either before N-acylation of dihydrosphingosine or after formation of ceramide A. Both alternatives reach phytoceramide B. The diagram places acyl hydroxylation between B and C. The authors leave open whether Sur2 acts on free dihydrosphingosine or on dihydroceramide. They also consider whether the Scs7 substrate is ceramide or inositol phosphorylceramide. |
| ceramide-moieties | PMID:9368039; Haak et al., pp. 29707–29708, analysis of ceramide moieties, Fig. 6A lanes 5–9 and Fig. 6B lanes 6–10. | supports | Cleavage of yeast sphingolipids separated the base and acyl phenotypes. The csg2 sur2 strain retained hydroxylated fatty acid with a dihydroxy base. The csg2 scs7 strain retained phytosphingosine with nonhydroxylated fatty acid. The triple mutant lacked both modifications. |
| base-supplementation | PMID:9368039; Haak et al., Fig. 4, p. 29707, lanes 8–9 and 11–12. | supports | Exogenous phytosphingosine restored IPC-C in the csg2 sur2 mutant where dihydrosphingosine did not. Supplying phytosphingosine did not restore IPC-C in the csg2 scs7 strain. |
| ipc-class-assignments | PMID:9368039; Haak et al., Fig. 2 and legend, p. 29706, lanes 1–4 and 6–7. Strains in Table I. | supports | In the TDY2037 series wild-type cells had MIPC-C, whereas the scs7 mutant accumulated MIPC-B. In a csg2 background the authors assigned IPC-A and IPC-B′ to loss of SUR2 and IPC-B to loss of SCS7. |
| ceramide-synthase-particle | SGD:S000218096; #/functions/0, #/crossReferences/10, #/crossReferences/13, #/crossReferences/18 | supports | CPX-1706 annotates C26 acyl-CoA transfer to a sphingoid base and links RHEA:33351, RHEA:35651 and structure 8QTN. The second equation describes the phytosphingosine reaction at class level. |
| mixed-structure | DOI:10.2210/pdb8qtn/pdb; 8QTN PDBx/mmCIF, _struct_ref, _entity_poly.pdbx_strand_id, _pdbx_struct_assembly_gen and _atom_site, model 1. | supports | The mixed tetramer contains Lag1 (P38703, A), Lac1 (P28496, B) and Lip1 (Q03579, C and D). The modeled Cα ranges in the catalytic chains are 75–383 and 75–379. The Lip1 sequences cover residues 18–150. The first modeled Cα is 18 in C and 20 in D. |
| mixed-acyl-links | DOI:10.2210/pdb8qtn/pdb; 8QTN PDBx/mmCIF, _struct_conn, covale rows, auth_asym_id and auth_seq_id, label_atom_id and pdbx_dist_value. | supports | The model links His255 NE2 of Lag1 to C26 of 7PO in A402 and His255 NE2 of Lac1 to C26 of 7PO in B403. The deposited bond lengths are 1.401 and 1.420 Å. The title calls the structure apo. |
| lac1-hexacosanoyl-coa | DOI:10.2210/pdb8izd/pdb; 8IZD PDBx/mmCIF, _struct_ref_seq, _entity_poly, _entity_src_gen, _atom_site and _chem_comp, model 1, A502 and C502. | supports | Yeast Lac1 chains A and C carry a C-terminal LEDYKDDDDK extension. B and D are Lip1. Each Lac1 site contains a modeled intact hexacosanoyl-CoA (9NY). The entry identifies a human expression host. |
| higher-order-particle | PMID:41917020; Publisher HTML, Fig. 1A–C and Results on the structural determination of the 4:4 Lac1–Lip1 complex. | supports | Particle classes from the earlier size-exclusion peak included both 2:2 and 4:4 Lac1–Lip1 complexes. The 3.36 Å reconstruction shows two copies of the 2:2 assembly associating through Lac1. This preparation contains no Lag1. |
| coisolation-of-three-subunits | PMID:15692566; Vallée and Riezman, Fig. 3B–C, especially panel C lanes 1 and 2. | supports | FLAG-Lip1 co-isolated with myc-Lag1 and HA-Lac1 in RH6344. RH6345 supplied the control. The interaction of the three yeast proteins does not determine their copy numbers. |
| gradient-apparent-mass | PMID:15692566; Vallée and Riezman, Fig. 5A–B with the apparent molecular mass analysis and Discussion of alternative stoichiometries. | supports | The gradient shown used FLAG-Lac1 with Lip1 and lacked Lag1. The authors report similar apparent masses near 250–260 kDa with different combinations of the large subunits in detergent. |
| lip1-membrane-topology | PMID:15692566; Vallée and Riezman, Fig. 6A–C, RH5666 and RH6068. / Vallée and Riezman, Fig. 9A and Results on Lip1 topology. Microsomes from RH6068, RH5666 and RH6348. | supports | FLAG-Lac1 and FLAG-Lip1 were enriched with Wbp1 in fractions 7–9. The Golgi marker Emp47 was in fractions 3–6. Both fusions showed perinuclear ER staining. The authors compared FLAG-Lip1 to Kar2. The N-terminal FLAG epitopes on Lip1 and Lac1 were protease accessible in sealed microsomes. The C-terminal tag on Lip1 and lumenal Kar2 remained protected until membrane disruption. |
| lip1-yeast-immunoisolate | PMID:15692566; Vallée and Riezman, Fig. 8B–C, RH5666 and RH6075 immunoisolates in panel C and accompanying Results. / Vallée and Riezman, Fig. 2A–C with the accompanying Results on substrate dependence. | supports | The lip1 deletion impaired incorporation of dihydrosphingosine into ceramide in vivo. The FLAG-Lac1 fraction isolated from the deletion strain lacked detectable synthase activity. The FLAG-Lac1 immunoisolate was assayed with radiolabeled dihydrosphingosine. The authors report apparent Km values of about 3 µM for C26-CoA and 30 µM for C20-CoA. |
| synthase-activity-comparison | PMID:37953642; Xie et al., Figs. 1A–B and EV2A–B, Results on the two purified complexes and enzyme assay in Methods. / Xie et al., Figs. 1C and EV2C–D. | supports | With dihydrosphingosine and C26-CoA, the purified Lag1–Lip1 preparation gave about 5% of the Lac1–Lip1 activity. The readout was free CoA. The H255A/H256A controls lacked detectable activity. Purified Lac1 alone gave a single size-exclusion peak but lacked detectable activity in the CoA-release assay. Lac1 with Lip1 was active over the substrate ranges tested. |
| acyl-chain-comparison | PMID:37953642; Xie et al., Fig. 3A–D and Results, acyl chain selectivity of Lac1–Lip1. | supports | The C26 acyl chain occupies a hydrophobic tunnel. With dihydrosphingosine, activity with C24-CoA was about one fifth of that with C26-CoA. Each tested C14–C22 donor gave less than 5% of the C26 signal. |
| one-step-proposal | PMID:37953642; Xie et al., Discussion and Fig. EV4A–B. | supports | The authors propose a single acyl-transfer step and identify the need for structures in other catalytic states. The reconstruction does not resolve the trajectory of the incoming base. |
| c26-microsome-tracer | PMID:11387200; Guillas et al., p. 2658, Fig. 4A lanes 1–2 and 8–9, B and C. Results on microsome labeling. / Guillas et al., Fig. 4A lanes 8, 11, 13 and 14, Fig. 4C and Results on p. 2658. Fig. 5C, p. 2659. | supports | C26-CoA supported a distinct labeled band in wild-type W303-1A microsomes supplied with tritiated dihydrosphingosine. The lag1 lac1 double mutant lacked that signal. Acid hydrolysis released the labeled base. The authors inferred the acyl chain from donor dependence. Microsomes lacking Ypc1, Scs7 or Sur2 retained the C26-CoA-dependent dihydroceramide signal. Free C26 fatty acid did not substitute for C26-CoA in the comparison with W303-1A microsomes. |
| phytosphingosine-competition | PMID:11387200; Guillas et al., Figs. 6A–B, p. 2659 and Results pp. 2658–2659. | supports | Unlabeled phytosphingosine and dihydrosphingosine gave overlapping competition curves over part of the tested range. The authors infer use of both bases. The tracer and the measured band were dihydrosphingosine and its C26 ceramide. |
| fluorescent-base-preference | PMID:31164445; Results on differential substrate specificity. Fig. 4A–D and legend. Materials and Methods, in vitro ceramide synthase assay. / Fig. 4E–F and accompanying Results, comparison of the lag1 sur2 and lac1 sur2 double mutants. | supports | The assays used yeast lysates, C26-CoA with acyl-CoA-binding protein and fluorescent sphingoid bases. Loss of Lac1 reduced the NBD-dihydroceramide signal. Lysates retaining only Lag1 or only Lac1 gave similar NBD-phytoceramide signals with NBD-phytosphingosine. With Sur2 absent, the Lag1-containing lysate had the lower apparent Km for the fluorescent phytosphingosine analog. The authors report no significant difference in apparent Km for the dihydrosphingosine analog or in maximal rates for either analog. |
| sur2-lipid-pools | PMID:31164445; Fig. 1C–D, legend and Results on steady-state lipids. | supports | Loss of Sur2 reduced phyto-sphingolipids. IPC-B and IPC-B′ were unresolved in the presence of Sur2. Total sphingolipid levels were maintained in the two single synthase mutants. |
| lag1-two-bases | UniProtKB:P38703; #/comments/2 / #/comments/6 | supports | Reviewed Lag1 links C26-CoA transfer to sphinganine to RHEA:33351 and its forward direction RHEA:33352. Reviewed Lag1 links N-acylation of phytosphingosine to the class reaction RHEA:35651 and forward direction RHEA:35652. |
| lac1-two-bases | UniProtKB:P28496; #/comments/2 / #/comments/5 | supports | Reviewed Lac1 links C26-CoA transfer to sphinganine to RHEA:33351 and its forward direction RHEA:33352. Reviewed Lac1 links N-acylation of phytosphingosine to the class reaction RHEA:35651 and forward direction RHEA:35652. |
| lip1-compositions | UniProtKB:Q03579; #/comments/1 | supports | UniProt describes a Lip1 pair with Lac1 on one side and either Lac1 or Lag1 on the other. |
| c26-dhs-equation | RHEA:33352; Rhea 142, rh:33352 rdfs:label and rh:substrates, rh:products. Master rh:33351, rh:directionalReaction. / Rhea 142, 33352 products → 33351_R → contains1 → Participant_33351_compound_7249 → Compound_7249 → chebi. | supports | hexacosanoyl-CoA + sphinganine =&gt; N-hexacosanoylsphinganine + CoA + H(+) The products side of RHEA:33352 contains CHEBI:52962 with coefficient 1. |
| c26-phs-equation | RHEA:33340; Rhea 142, rh:33340 rdfs:label and rh:substrates, rh:products. Master rh:33339, rh:directionalReaction. / Rhea 142, 33340 products → 33339_R → contains1 → Participant_33339_compound_7247 → Compound_7247 → chebi. | supports | hexacosanoyl-CoA + (4R)-hydroxysphinganine =&gt; N-hexacosanoyl-(4R)-hydroxysphinganine + CoA + H(+) The products side of RHEA:33340 contains CHEBI:52980 with coefficient 1. |
| c26-base-hydroxylation | RHEA:33600; Rhea 142, rh:33600 rdfs:label and rh:substrates, rh:products. Master rh:33599, rh:directionalReaction. / Rhea 142, 33600 products → 33599_R → contains1 → Participant_33599_compound_7247 → Compound_7247 → chebi. | supports | N-hexacosanoylsphinganine + 2 Fe(II)-[cytochrome b5] + O2 + 2 H(+) =&gt; N-hexacosanoyl-(4R)-hydroxysphinganine + 2 Fe(III)-[cytochrome b5] + H2O The products side of RHEA:33600 contains CHEBI:52980 with coefficient 1. |
| c26-acyl-hydroxylation | RHEA:33664; Rhea 142, rh:33664 rdfs:label and rh:substrates, rh:products. Master rh:33663, rh:directionalReaction. / Rhea 142, 33664 products → 33663_R → contains1 → Participant_33663_compound_7322 → Compound_7322 → chebi. | supports | N-hexacosanoyl-(4R)-hydroxysphinganine + 2 Fe(II)-[cytochrome b5] + O2 + 2 H(+) =&gt; N-(2-hydroxyhexacosanyl)-(4R)-hydroxysphinganine + 2 Fe(III)-[cytochrome b5] + H2O The products side of RHEA:33664 contains CHEBI:52374 with coefficient 1. |
| sur2-base-classes | UniProtKB:P38992; #/comments/1 / #/comments/2 | supports | The reviewed Sur2 activity converts free sphinganine to (4R)-hydroxysphinganine. UniProt records ECO:0000269 for RHEA:33519 and ECO:0000305 for the forward direction RHEA:33520. Sur2 also has the N-acylsphinganine class annotation RHEA:46364 with ECO:0000269. The physiological direction RHEA:46365 has ECO:0000305. This annotation leaves chain length open. |
| scs7-acyl-classes | UniProtKB:Q03529; #/comments/1 / #/comments/3 | supports | The class equation RHEA:46520 gives a 2R-hydroxyacyl product with a 4R-hydroxylated base. Its two PubMed evidence records use ECO:0000305. UniProt links Scs7 to C26 phytoceramide hydroxylation in RHEA:33663 with ECO:0000269 and to the forward direction RHEA:33664 with ECO:0000305. The product name leaves acyl C2 stereochemistry unspecified. |
| scs7-constructs | PMID:26515067; Experimental Procedures, Scs7p expression and structure determination, Table 1 and Results on the full-length and Δ95 crystals. | supports | The full-length and Δ2–95 constructs had cleavable C-terminal affinity tags. The full-length crystal lacked interpretable density for the first 116 residues, including the cytochrome b5 domain. The shorter construct gave the higher resolution structure. |
| scs7-metal-identification | PMID:26515067; Results, Fig. 3A–B, zinc-edge anomalous diffraction and coordination. Discussion of metal substitution. | supports | Zinc-edge peaks and fluorescence support two zinc ions in the crystalline hydroxylase domain. Five histidines coordinate each ion. The authors discuss replacement of iron by zinc during overexpression. |
| scs7-substrate-limit | PMID:26515067; Discussion, candidate substrates and shape of the Scs7p active site. | supports | The structure accommodates a sphingoid base and a very-long-chain fatty acid. The authors favor a ceramide substrate but explicitly leave the range of substrates unresolved. |
| scs7-complete-sequence | DOI:10.2210/pdb4zr0/pdb; 4ZR0 PDBx/mmCIF, _entity_poly, _struct_ref_seq and _atom_site, author chains A and B, ZN 401 and 402. | supports | The construct contains Q03529 followed by SGLEVLFQ. Cα coordinates begin at residues 117 and 119 in A and B. Two zinc sites per chain are separated by 6.24 and 6.12 Å, respectively. The deposited asymmetric unit contains two monomers. |
| scs7-domain-sequence | DOI:10.2210/pdb4zr1/pdb; 4ZR1 PDBx/mmCIF, _entity_poly, _struct_ref_seq, _pdbx_struct_assembly and _atom_site, chains A and B, ZN 401 and 402. | supports | The sequence retains the initiator followed by Q03529 residues 96–384 and SGLEVLFQ. Both Cα traces start at residue 117. The two zinc sites in A lie 6.21 Å apart and those in B lie 6.28 Å apart. The two biological assemblies are monomeric. |
| scs7-iron-carrier | RHEA:33664; Rhea 142, 33664 substrates → 33663_L → contains2 → Participant_33663_compound_10438 → Compound_10438 → reactivePart → Compound_10438_rp1 → chebi. / Rhea 142, 33664 products → 33663_R → contains2 → Participant_33663_compound_10439 → Compound_10439 → reactivePart → Compound_10439_rp1 → chebi. | supports | The substrates side counts 2 equivalents of Fe(II)-[cytochrome b5] (GENERIC:10438). CHEBI:29033 identifies the reactive iron within the protein. The products side counts 2 equivalents of Fe(III)-[cytochrome b5] (GENERIC:10439). CHEBI:29034 identifies the reactive iron within the protein. |
| csg1-csh1-pairing | PMID:12954640; PubMed abstract, selected MED record, abstractText. Interaction study and deletion comparisons in the final four sentences. / PubMed abstract, selected MED record, abstractText. Dihydrosphingosine labeling and CSG1 versus CSG1 CSH1 deletions. | supports | Csg2 interacted with both Csg1 and Csh1. Loss of Csg2 reduced Csg1 activity and abolished Csh1 activity in the reported comparison. The authors propose two complexes. Loss of Csg1 alone reduced mannosylated sphingolipids. Loss of both Csg1 and Csh1 eliminated them in the labeling experiment. The authors distinguish substrate specificities. |
| mipc-golgi | SGD:S000218211; #/functions/0 | supports | Complex Portal places Sur1–Csg2 mannosyltransferase function in the Golgi and records a preference for IPC-B and IPC-C relative to the alternative Csh1–Csg2 complex. |
| sur1-mannosylation | UniProtKB:P33300; #/comments/1 | supports | The reviewed Sur1 reaction transfers mannose from GDP-mannose to a hydroxyacyl inositol phosphoceramide. RHEA:64597 gives the forward direction. |
| csg2-role | UniProtKB:P35206; #/comments/0 / #/comments/1 | supports | UniProt assigns Csg2 a role in regulating the activities of Sur1 and Csh1 in MIPC synthesis. Csg2 has separate pairings with Csh1 and Sur1. |
| cytochrome-ferrous | CHEBI:16518; ChEBI 255, rows[subject="CHEBI:16518"]/statements, rdfs:label. | supports | The ChEBI label for CHEBI:16518 is ferrocytochrome b5. |
| cytochrome-ferric | CHEBI:18097; ChEBI 255, rows[subject="CHEBI:18097"]/statements, rdfs:label. | supports | The ChEBI label for CHEBI:18097 is ferricytochrome b5. |
| c26-rhea-directions | https://ftp.expasy.org/databases/rhea/tsv/rhea-directions.tsv; Rhea 142 directions table, master rows 33339, 33351, 33599, 33663 and 33835. | supports | The left-to-right reaction identifiers are 33340, 33352, 33600, 33664 and 33836. Only the first four are new reactions in the graph. The fifth identifies the scope of the Mao citation. |

## Limits And Additional Notes

- PHS-C26OH identity was assigned from TLC migration against hydroxylase-mutant lipid profiles. The measurements establish cellular labeling changes and do not resolve stereochemistry or direct single-enzyme flux.
- Ysr3 evidence comes from W303 preparations retaining LCB3. Figure 5C is a sphingosine phosphate assay. The 2015 Lcb3 membrane experiment remains scoped to Lcb3.
- The published Ydc1 table leaves fatty-acyl hydroxylation unspecified. The earlier 2014 study measured the reverse reaction or a double-deletion phenotype.
- The predecessor limitations concerning transport boundaries, Scs7 metal occupancy, complex stoichiometry and unavailable historical original sources remain applicable.
- The forward C16 substrate carried its label in palmitate. The complementary phytosphingosine and the water roles follow from the balanced equation. Membrane protection and TNBS sensitivity constrain orientation in the microsomal preparations. The data leave the leaflet of physiological C26 hydrolysis unresolved.
- C6 hydrolysis and C16 synthesis concern different substrates. The two tables use duplicate measurements from a representative experiment. The tagged preparations and genetic backgrounds remain distinct.
- The C26 alternatives are proposed in Fig. 8C. The Mpo1 assay in Fig. 8D tests a free C24 acid. The C25 comparison follows the Results and figure because the transition list on p. 1106 repeats the C24 label.
- The two class overlaps at Scs7 do not establish the chain distribution, flux or delivery from ER to Golgi. The GFPuv data leave catalytic sidedness unresolved.
- Guillas et al. traced dihydrosphingosine and inferred the C26 group from donor dependence. Unlabeled phytosphingosine competed in that experiment. The later lysate comparison used NBD-labeled bases. CoA release in purified complexes does not identify the ceramide product independently.
- Mixed and Lac1-only catalytic assemblies have different subunit counts. Gradient mass, emission from tagged proteins and the relative proportions of particles after size exclusion do not measure the native distribution. The structural states with intact acyl-CoA or modeled acyl-histidine bonds do not determine the catalytic sequence.
- The Haak assay distinguishes base and acyl hydroxylation. It leaves timing relative to acylation and IPC synthesis uncertain. The Scs7 crystal metals and the unresolved b5 domain do not identify the physiological metal or an exclusive electron source. Protein-bound carriers in the equations are formal redox states.
- The W303 mNeon fusion provides an independent ER comparison. The correlations for Fat1 and Faa4 cannot be assigned to Ydc1. The Csg1 and Csh1 deletion and interaction results were checked in the author abstract. The Golgi substrate preference comes from the curated complex.
- The two acylation reactions use different sphingoid bases. Hydroxylation of the acyl chain leaves the C2 configuration unspecified in the product class. The cited hydrolysis assay cannot establish turnover of a 2′R-hydroxy C26 substrate.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T064742Z-yeast-c26-ceramide-assemblies-and-hydroxylation
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of sphingolipid biosynthesis (yeast)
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
summary: The yeast graph now distinguishes C26 acylation of two sphingoid bases, possible
  reaction orders and hydroxylation of the base versus the acyl chain. Direct cleavage
  of a defined 2′R-hydroxy C26 phytoceramide remains unresolved.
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
  - path: data/pathways/sphingolipid-biosynthesis-yeast.yaml
    sha256: 0cc9f2df8f3672931cdc4e0976c76660fe3d1061dd73c6cec93eaf49522807a6
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-cohort-1220-application.json
    sha256: 8dd572bc34606a744d042302d941f459822e375b3062a409fd2669ac90398245
    role: context
  - path: reviews/structured/20261218T082408Z-yeast-ceramidases-assays-c26-alternatives/review.yaml
    sha256: 5ac8451cc14a8df616881f43c12b9f5834c6e7d09710a53ab960eda30b25e601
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
- target_id: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  path: data/pathways/sphingolipid-biosynthesis-yeast.yaml
  label: sphingolipid biosynthesis (yeast)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/sphingolipid-biosynthesis-yeast.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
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
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 8875.89s (2:27:55)
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/sphingolipid-biosynthesis-yeast.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: supports
  snapshot_sha256: 0cc9f2df8f3672931cdc4e0976c76660fe3d1061dd73c6cec93eaf49522807a6
  summary: The record has 282 top-level edges and 122 references. Four forward reactions
    contain 24 material roles. Each equation balances atoms and charge with cytochrome
    b5 kept protein-bound. Sequence and coordinate checks separate the Lag1–Lac1–Lip1
    particle from Lac1–Lip1 assemblies and assign the two zinc sites per chain only
    to crystallized Scs7.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261218T082408Z-yeast-ceramidases-assays-c26-alternatives/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: context_only
  snapshot_sha256: 5ac8451cc14a8df616881f43c12b9f5834c6e7d09710a53ab960eda30b25e601
  summary: Keep the Ypc1 and Ydc1 substrate finding open. The proposed substrate,
    product and transfer assignments are marked as predictions. The W303 membrane
    comparison supporting Ysr3 remains resolved within that preparation.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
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
  summary: Four forward reactions contain 24 material roles. Each equation balances
    atoms and charge with cytochrome b5 kept protein-bound. Sequence and coordinate
    checks separate the Lag1–Lac1–Lip1 particle from Lac1–Lip1 assemblies and assign
    the two zinc sites per chain only to crystallized Scs7.
- evidence_id: mandala-fig3
  kind: primary_source
  reference: PMID:9419344
  locator: Original article, pp. 151–152 Methods and Results; p. 153 Figure 3A and
    p. 154 Figure 5C.
  summary: Figure 3A uses labeled PHS-phosphate in log-phase membranes. YEpLBP2 increased
    activity above WT while Δlbp2 remained near WT. Figure 5C used sphingosine phosphate.
  snapshot_sha256: a39a795a72974f3a45f7ee2593d701cf2b7a53a440a8e4cce9ecef14cb3ac952
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ysr3-identity
  kind: primary_source
  reference: UniProtKB:P23501
  locator: $.genes[0] and $.comments[1].reaction.name, entry 174.
  summary: LBP2 and YSR3 identify the same YKR053C gene product. The reviewed catalytic
    equation gives DHS-phosphate.
  snapshot_sha256: fdaca8983447dd68131f9e249365cbbfa900cd4eefb7f31fca3503b074c31cc9
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: voynova-fig2
  kind: primary_source
  reference: PMID:26432633
  locator: Published PDF, p. 1205, Fig. 2B legend, YPC1-overexpressing cells and free
    24:0;1 and 26:0;1 species; p. 1212 discussion of free-fatty-acid interpretation.
  summary: Overexpressing cells accumulate free monohydroxylated C24 and C26 fatty
    acids. Free fatty acids are pool measurements and the authors discuss alternative
    fates.
  snapshot_sha256: 63d03f213021f48e233ef4ca8494e8c4eee5903406facae075ff5c6c844e5c69
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: voynova-figs2
  kind: primary_source
  reference: DOI:10.1128/EC.00117-15
  locator: BioStudies S-EPMC4664882, EC.00117-15_zek999094496so1.pdf, Table S1 p.
    3 and Fig. S2A/B p. 8, vector lanes 1–2 and YPC1 lanes 7–8.
  summary: In untreated cells the PHS-C26OH TLC band accounted for about 4.5% with
    vector and 1.4% with YPC1. These are plotted estimates of [14C]serine-labeled
    lipid fractions. Genotype-dependent mobility supported the band assignment.
  snapshot_sha256: 4ecb126716c05c42a950db4286ba28da1d99af7e8e91298235e72f1be9648ae4
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: aerts-table1
  kind: primary_source
  reference: PMID:18500447
  locator: Original paper, p. 1934 yeast strain and lipid analysis, p. 1935 Table
    1, Phyto-C26-Cer column, pYES2 and pYES2-YDC1 rows.
  summary: The membrane lipid concentration decreased from 13.74 ± 2.27 to 8.79 ±
    0.65 pmol/µmol Pi with YDC1 overexpression. The column gives acyl length and base
    class but does not specify fatty-acyl 2-hydroxylation.
  snapshot_sha256: 46cd389ca11bd1f0566a3d76592cfab34add0039891808afc0e1ae6a34226e27
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ypc1-record
  kind: primary_source
  reference: UniProtKB:P38298
  locator: $.comments[3,5].reaction.name, reviewed entry 172.
  summary: The explicit N-palmitoyl phytoceramide has an unsubstituted acyl chain.
    The generic N-acyl reaction is broader.
  snapshot_sha256: 622aedda169c3a5e78c4241fa418eec8e236da83b165d3f258cd64e7045f1a22
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ydc1-record
  kind: primary_source
  reference: UniProtKB:Q02896
  locator: $.comments[1,2,3].reaction.name, reviewed entry 181.
  summary: The three catalytic fields use sphinganine class chemistry; none identifies
    the exact hydroxy-phytoceramide turnover.
  snapshot_sha256: 7ede7b4564c0cfae68db5ad2928232ccfbc7e8ac221bbe5a5aa6f0b5978158d9
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: source-model
  kind: primary_source
  reference: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  locator: GO-CAM /facts/54, /facts/131, /facts/164 with their typed subject and object
    individuals.
  summary: The three gene assignments derive from three separate source facts. Both
    original ceramidase material inputs were normalized more specifically in the preceding
    curation.
  snapshot_sha256: 1227bd20f70b90a2d75617ad39e57aee97c0e916af70e54d801b096423686bc2
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: reverse-comparator
  kind: primary_source
  reference: PMID:24866405
  locator: Voynova 2014 main PDF, Figs. 5a–c and accompanying text; Supplementary
    Fig. S4 discussed in the labeling results.
  summary: The Ypc1 reverse reaction and double deletion labeling results do not establish
    direct forward cleavage by either single enzyme.
  snapshot_sha256: 571f45b3f77ef5803705da5e4795fef44df5b0046294029049621b676404e79d
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ypc1-c16-forward
  kind: primary_source
  reference: PMID:10702247
  locator: Mao et al., pp. 6877–6878 and 6880–6881, Figs. 6A and 7A,C.
  summary: Microsomes of YPC1-expressing yeast released labeled palmitic acid from
    N-palmitoylphytosphingosine. A metal-affinity eluate containing His- and Xpress-tagged
    yeast Ypc1 showed activity toward this substrate relative to empty-vector eluate.
  snapshot_sha256: 35c17c90ec543439bdd79a0145290126da1468ce62796c2001cddbbce20b39d9
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ypc1-c16-reverse
  kind: primary_source
  reference: PMID:10702247
  locator: Mao et al., pp. 6878 and 6881–6882, Fig. 8A,B.
  summary: The increase in labeled C16 phytoceramide was measured after giving yeast
    microsomes free labeled palmitic acid and phytosphingosine. The product was identified
    by thin-layer chromatography against a standard.
  snapshot_sha256: 35c17c90ec543439bdd79a0145290126da1468ce62796c2001cddbbce20b39d9
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ypc1-er-access
  kind: primary_source
  reference: PMID:23445175
  locator: University of Fribourg author manuscript, Figs. 3A, 7I and 8A,B on PDF
    pp. 17, 21 and 22; Methods pp. 3–4 and legends pp. 12–13.
  summary: The N-terminal epitope and Kar2 were protected from external protease in
    intact microsomes. The reporter at 292 was cytosol-accessible, whereas the 233
    fusion behaved as lumenal. TNBS in detergent strongly reduced incorporation of
    labeled palmitate into N-palmitoyl-PHS. That activity assay measured condensation.
  snapshot_sha256: 6d1bd14ce0bd5b498b3bc3ed3a62bfdc55432ed1f80197c690873e1d604f26cb
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ypc1-c16-chemistry
  kind: primary_source
  reference: RHEA:33756
  locator: Rhea release 142 master 33755. Directed IDs 33756 and 33757 and the contains1
    roles on the 33755_L/R sides.
  summary: The directed pair identifies the palmitoyl phytoceramide, water, phytosphingosine
    cation and hexadecanoate. The hydrolysis and condensation equations each balance
    atoms and charge with unit coefficients.
  snapshot_sha256: e6a95404ae484b8d347b45ac2d1b63924bfb7f9249820c861359e1c2a3386d9d
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ypc1-cortical-er
  kind: primary_source
  reference: PMID:24866405
  locator: Voynova et al., original manuscript pp. 9–10, Fig. 6b and adjacent localization
    results.
  summary: Fluorescence microscopy compared surface and midsection views of stationary-phase
    diploid FY1679 cells expressing C-terminally tagged Ypc1. The paper reports a
    cortical ER distribution in over 90 of 100 cells.
  support: supports
  snapshot_sha256: 571f45b3f77ef5803705da5e4795fef44df5b0046294029049621b676404e79d
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ydc1-f2b-tableii
  kind: primary_source
  reference: PMID:10900202
  locator: Original Methods pp. 31370–31371, Fig. 2B p. 31372, Fig. 3C p. 31373 and
    Table II p. 31377.
  summary: Microsomal YDC1 overexpression had a small effect on C16 phytoceramide.
    The FLAG eluate was tested on a different substrate. Most WT phytoceramidase activity
    persisted with YDC1 deleted.
  snapshot_sha256: b1160d72f9cadf5ada8ecfae9fcef76308ed9a57d3b0f65c28dbc1f2c944518d
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: c26-alternatives
  kind: primary_source
  reference: PMID:32350077
  locator: Mori et al., Fig. 8C and legend on p. 1112, with the pathway overview in
    Fig. 8E.
  snapshot_sha256: 6deb882d27a6af75b9520cf4cfcadb315faaff97d88526669d4bab7eabdff736
  support: supports
  summary: The authors propose Ypc1 or Ydc1 as the ceramidase supplying a 2-hydroxy
    C26 fatty acid. The diagram leaves the choice between the proteins open and does
    not assign the configuration of the acyl center.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: c26-pools
  kind: primary_source
  reference: PMID:32350077
  locator: Fig. 8A–B, p. 1112. Results on pp. 1110–1111.
  snapshot_sha256: 6deb882d27a6af75b9520cf4cfcadb315faaff97d88526669d4bab7eabdff736
  support: supports
  summary: The mpo1 deletion and wild type had comparable 2-hydroxy C26 phytoceramide
    pools. The authors report a roughly 38-fold decrease for the 2-hydroxy C25 lipid
    in the deletion. Neither comparison distinguishes the two hydrolases.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: mpo1-substrate
  kind: primary_source
  reference: PMID:32350077
  locator: Fig. 8D, p. 1112 and the α-oxidation assay on p. 1106.
  snapshot_sha256: 6deb882d27a6af75b9520cf4cfcadb315faaff97d88526669d4bab7eabdff736
  support: supports
  summary: The direct Mpo1 experiment starts with a free 2-hydroxy C24 acid and measures
    the C23 product. It does not test ceramide hydrolysis.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: model-alternatives
  kind: database
  reference: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  locator: YeastPathways_SPHINGOLIPID-SYN-PWY-1.json, facts 131, 164, 159, 91, 51
    and 154. Evidence individuals 269 and 85.
  snapshot_sha256: 7a6999245e9265f2167d6e47c7565adb17433ad26611f1a877dc79564279523b
  support: supports
  summary: The integrated model assigns YPC1 and YDC1 to separate activities via ECO:0000245.
    The CHEBI:31998 input and CHEBI:10283 output there are broader than the stereochemically
    normalized pathway terms.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: ydc1-c6
  kind: primary_source
  reference: PMID:10900202
  locator: Fig. 2A–B, Fig. 3A–C and Table II, pp. 31372, 31373 and 31377. Tagged protein
    results on p. 31373.
  snapshot_sha256: b1160d72f9cadf5ada8ecfae9fcef76308ed9a57d3b0f65c28dbc1f2c944518d
  support: supports
  summary: The yeast FLAG eluate liberated dihydrosphingosine from C6 dihydroceramide.
    The separate bacterial His preparation was inactive. The microsomal C6 activity
    fell from 5.4 to 0.51 units/mg on deletion of YDC1. The C16 phytoceramide comparison
    changes both base and chain length.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: ypc1-c6
  kind: primary_source
  reference: PMID:10702247
  locator: Fig. 4A–B, p. 6879, and Fig. 7A–C, p. 6881.
  snapshot_sha256: 35c17c90ec543439bdd79a0145290126da1468ce62796c2001cddbbce20b39d9
  support: supports
  summary: Yeast YPC1 overexpression increased microsomal release of the labeled base.
    The bacterial metal-affinity eluate containing tagged Ypc1 also gave a dihydroceramidase
    signal above vector in Fig. 7B. Panel C tests a different substrate.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: c16-acyl-label
  kind: primary_source
  reference: PMID:10900202
  locator: Microsomal assays on p. 31371, Fig. 6B on p. 31375 and Table III on p.
    31377.
  snapshot_sha256: b1160d72f9cadf5ada8ecfae9fcef76308ed9a57d3b0f65c28dbc1f2c944518d
  support: supports
  summary: Free labeled palmitate entered dihydroceramide with dihydrosphingosine
    supplied. Wild type, the ypc1 deletion, the ydc1 deletion and the double deletion
    yielded 9.8, 1.1, 7.4 and 0.6 units/mg respectively. These rates refer to microsomes.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: c6-direction
  kind: database
  reference: RHEA:38888
  locator: Rhea 142, reaction 38888 via 38887_L and 38887_R. Inspect the four contains1
    nodes and their ChEBI links.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: One N-hexanoyl-sphinganine and water give one sphinganine cation and one
    hexanoate. The isotope assay measured the released base. The complementary fatty
    acid follows from the formal equation.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: c16-direction
  kind: database
  reference: RHEA:43441
  locator: Rhea 142, reaction 43441 via 43440_L and 43440_R. Inspect the four contains1
    nodes and their ChEBI links.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: One sphinganine cation and one hexadecanoate give N-hexadecanoylsphinganine
    and water. This balanced synthesis uses a different acyl chain from the C6 hydrolysis.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: er-fusions
  kind: primary_source
  reference: PMID:10900202
  locator: Localization methods on p. 31370 and Fig. 9A–B on p. 31377.
  snapshot_sha256: b1160d72f9cadf5ada8ecfae9fcef76308ed9a57d3b0f65c28dbc1f2c944518d
  support: supports
  summary: GFPuv fusion fractionation and comparison to the Ysr2 signal support ER
    localization. The preparation used for FLAG affinity purification was separate.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: ydc1-topology
  kind: database
  reference: UniProtKB:Q02896
  locator: Entry v181, comments[4].subcellularLocations[0].location and .topology.
  snapshot_sha256: 7ede7b4564c0cfae68db5ad2928232ccfbc7e8ac221bbe5a5aa6f0b5978158d9
  support: supports
  summary: ECO:0000269 supports assignment to the ER membrane. The multipass annotation
    has the distinct code ECO:0000255.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: transfer-scope
  kind: database
  reference: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  locator: YeastPathways_SPHINGOLIPID-SYN-PWY-1.json, all 28 RO:0002413 assertions
    and their endpoint types, with edge-019 and edge-076 in the local graph.
  snapshot_sha256: 7a6999245e9265f2167d6e47c7565adb17433ad26611f1a877dc79564279523b
  support: supports
  summary: The source connects activities. The two steps flanking Scs7 require lipid
    subclass comparisons. The serine palmitoyltransferase representations describe
    one common step. The links do not measure intracellular flux or physical channeling.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: phytoceramide-model-scope
  kind: primary_source
  reference: PMID:32350077
  locator: Mori et al., Fig. 8C and legend, printed p. 1112. Fig. 8E illustrates the
    proposed C18 phytosphingosine and C26 hydroxyacyl branches. / Fig. 8A–B, p. 1112,
    Results pp. 1110–1111 and LC/MS/MS analyses p. 1106.
  snapshot_sha256: 6deb882d27a6af75b9520cf4cfcadb315faaff97d88526669d4bab7eabdff736
  support: supports
  summary: The model assigns release of a 2-hydroxy C26:0 fatty acid from its ceramide
    to Ypc1 or Ydc1. The diagram does not select between them or establish turnover
    by both. BY4741 and the mpo1 deletion had comparable amounts of the PHS ceramide
    with a 2-hydroxy C26:0 chain. The authors report about 38-fold less 2-hydroxy
    C25:0 ceramide in the mutant. These are cellular lipid pools. The comparison does
    not perturb either ceramidase.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: er-recycling-model
  kind: primary_source
  reference: PMID:42873638
  locator: Willner et al., Fig. 6 and legend, p. 11.
  snapshot_sha256: d045422a2ce6b6211fb311857e1a343af08927eb3d33c068a3967cee6ef3f200
  support: supports
  summary: The model places release of free very-long-chain fatty acids by ER ceramidases
    upstream of their reuse. The legend includes Ydc1 and Ypc1. The figure does not
    identify a particular acyl stereoisomer or report its enzymatic cleavage.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ydc1-w303-microscopy
  kind: primary_source
  reference: PMID:42873638
  locator: Willner et al., Fig. 1A and legend, p. 2, first Results section on p. 3
    and key resources table, p. 16.
  snapshot_sha256: d045422a2ce6b6211fb311857e1a343af08927eb3d33c068a3967cee6ef3f200
  support: supports
  summary: N-terminal mNeon-Ydc1 and the ER reporter DsRed-HDEL gave overlapping signal
    in wild-type yeast. The resources table identifies the W303 derivative FFY6424.
    The correlations in panel C concern other proteins.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: c26-rhea-citation
  kind: database
  reference: RHEA:33836
  locator: Rhea 142, rh:33835 rh:citation and rh:directionalReaction, rh:33836 rdfs:label.
    / Rhea 142, 33836 substrates → 33835_L → contains1 → Participant_33835_compound_7247
    → Compound_7247 → chebi. / Rhea 142, 33836 products → 33835_R → contains1 → Participant_33835_compound_7356
    → Compound_7356 → chebi.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Master 33835 cites PMID 10702247. Its forward direction 33836 is hydrolysis
    of an unsubstituted C26 phytoceramide to hexacosanoate and phytosphingosine. The
    equation contains no 2-hydroxyacyl center. The substrates side of RHEA:33836 contains
    CHEBI:52980 with coefficient 1. The products side of RHEA:33836 contains CHEBI:31013
    with coefficient 1.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mao-chain-length
  kind: primary_source
  reference: PMID:10702247
  locator: Mao et al., p. 6877, preparation of radiolabeled ceramides, p. 6880, Fig.
    6A, and p. 6881, Fig. 7C.
  snapshot_sha256: 35c17c90ec543439bdd79a0145290126da1468ce62796c2001cddbbce20b39d9
  support: supports
  summary: The phytoceramide was made with a labeled palmitoyl group. Fig. 6A resolves
    the liberated palmitate and Fig. 7C tests the affinity eluate. These data concern
    a C16 acyl chain.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: maos-microsome-comparison
  kind: primary_source
  reference: PMID:10900202
  locator: Printed pp. 31370–31372, Methods and Fig. 2B. Separate pYES2-vector, YPC1
    and YDC1 microsome lanes; labeled palmitic acid from N-palmitoyl-D-ribo-phytosphingosine.
    / Printed p. 31377, Table II, Phytoceramidase activity row. Values in units/mg
    microsomal protein. Table I, p. 31370, identifies the JK9-3d-derived deletion
    series.
  snapshot_sha256: b1160d72f9cadf5ada8ecfae9fcef76308ed9a57d3b0f65c28dbc1f2c944518d
  support: supports
  summary: The YDC1 microsomes showed a small increase over vector in C16 phytoceramide
    hydrolysis. The YPC1 microsomes had much greater activity. The assay separated
    the released acyl label by TLC. The reported microsomal activities were 19.8 ±
    0.5 (wild type), 1.2 ± 0.4 (Δypc1), 19.0 ± 1.0 (Δydc1) and 0.76 ± 0.2 (double
    deletion). The table describes duplicate measurements in a representative experiment.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: c26-base-stereo
  kind: database
  reference: CHEBI:52374
  locator: 'ChEBI 255, #/entries/CHEBI:52374 statements for chemrof:inchi_string,
    chemrof:generalized_empirical_formula and IUPAC name.'
  snapshot_sha256: 9fec26258807e284bbf8ce90177e5371c20a5b761d12fb3d0c3cb062115eccdd
  support: supports
  summary: The C44H89NO5 lipid has a C26 acyl chain with a hydroxyl at C2. In the
    InChI, atom 42 carries O48 next to carbonyl C44. The tetrahedral layer /t40-,41+,42?,43-
    specifies the base centers and leaves acyl C2 undetermined.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: c26-phytoceramide
  kind: database
  reference: CHEBI:52980
  locator: 'ChEBI 255, #/entries/CHEBI:52980 statements for IUPAC name and chemrof:generalized_empirical_formula.'
  snapshot_sha256: 9fec26258807e284bbf8ce90177e5371c20a5b761d12fb3d0c3cb062115eccdd
  support: supports
  summary: The C44H89NO4 molecule is a hexacosanamide of a (2S,3S,4R) trihydroxy C18
    base. Its C26 acyl chain has no hydroxy group.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: c26-dihydroceramide
  kind: database
  reference: CHEBI:52962
  locator: 'ChEBI 255, #/entries/CHEBI:52962 statements for IUPAC name.'
  snapshot_sha256: 9fec26258807e284bbf8ce90177e5371c20a5b761d12fb3d0c3cb062115eccdd
  support: supports
  summary: The C26 amide on a (2S,3R) dihydroxy C18 base retains a methylene at sphingoid
    C4.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: c26-acyl-donor
  kind: database
  reference: CHEBI:64868
  locator: 'ChEBI 255, #/entries/CHEBI:64868 statements for name, charge and structure.'
  snapshot_sha256: 9fec26258807e284bbf8ce90177e5371c20a5b761d12fb3d0c3cb062115eccdd
  support: supports
  summary: The C26 saturated acyl group is linked to coenzyme A as a thioester. This
    form of hexacosanoyl-CoA carries charge −4.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hydroxylation-sequence
  kind: primary_source
  reference: PMID:9368039
  locator: Haak et al., p. 29705, Fig. 1. Ceramides A, B and C with C26 acyl chains
    and the branches at dihydrosphingosine. / Haak et al., Discussion pp. 29708–29709
    on the substrates of Sur2p and Scs7p. Compare the alternatives in Fig. 1.
  snapshot_sha256: 2ebfa2c9be601a137175a13917a569e20cb87e2273b46706b7e47bd45889a741
  support: supports
  summary: The scheme places sphingoid C4 hydroxylation either before N-acylation
    of dihydrosphingosine or after formation of ceramide A. Both alternatives reach
    phytoceramide B. The diagram places acyl hydroxylation between B and C. The authors
    leave open whether Sur2 acts on free dihydrosphingosine or on dihydroceramide.
    They also consider whether the Scs7 substrate is ceramide or inositol phosphorylceramide.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ceramide-moieties
  kind: primary_source
  reference: PMID:9368039
  locator: Haak et al., pp. 29707–29708, analysis of ceramide moieties, Fig. 6A lanes
    5–9 and Fig. 6B lanes 6–10.
  snapshot_sha256: 2ebfa2c9be601a137175a13917a569e20cb87e2273b46706b7e47bd45889a741
  support: supports
  summary: Cleavage of yeast sphingolipids separated the base and acyl phenotypes.
    The csg2 sur2 strain retained hydroxylated fatty acid with a dihydroxy base. The
    csg2 scs7 strain retained phytosphingosine with nonhydroxylated fatty acid. The
    triple mutant lacked both modifications.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: base-supplementation
  kind: primary_source
  reference: PMID:9368039
  locator: Haak et al., Fig. 4, p. 29707, lanes 8–9 and 11–12.
  snapshot_sha256: 2ebfa2c9be601a137175a13917a569e20cb87e2273b46706b7e47bd45889a741
  support: supports
  summary: Exogenous phytosphingosine restored IPC-C in the csg2 sur2 mutant where
    dihydrosphingosine did not. Supplying phytosphingosine did not restore IPC-C in
    the csg2 scs7 strain.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ipc-class-assignments
  kind: primary_source
  reference: PMID:9368039
  locator: Haak et al., Fig. 2 and legend, p. 29706, lanes 1–4 and 6–7. Strains in
    Table I.
  snapshot_sha256: 2ebfa2c9be601a137175a13917a569e20cb87e2273b46706b7e47bd45889a741
  support: supports
  summary: In the TDY2037 series wild-type cells had MIPC-C, whereas the scs7 mutant
    accumulated MIPC-B. In a csg2 background the authors assigned IPC-A and IPC-B′
    to loss of SUR2 and IPC-B to loss of SCS7.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ceramide-synthase-particle
  kind: database
  reference: SGD:S000218096
  locator: '#/functions/0, #/crossReferences/10, #/crossReferences/13, #/crossReferences/18'
  snapshot_sha256: 7ab892c2b685fe0a2336a360516c98cdb65a1ea1b9fac039cc6188661835cab1
  support: supports
  summary: CPX-1706 annotates C26 acyl-CoA transfer to a sphingoid base and links
    RHEA:33351, RHEA:35651 and structure 8QTN. The second equation describes the phytosphingosine
    reaction at class level.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mixed-structure
  kind: primary_source
  reference: DOI:10.2210/pdb8qtn/pdb
  locator: 8QTN PDBx/mmCIF, _struct_ref, _entity_poly.pdbx_strand_id, _pdbx_struct_assembly_gen
    and _atom_site, model 1.
  snapshot_sha256: 43d049c8cf94a4497869ffb2c5297955ce2c932ef61e5563c9b269819bae72c9
  support: supports
  summary: The mixed tetramer contains Lag1 (P38703, A), Lac1 (P28496, B) and Lip1
    (Q03579, C and D). The modeled Cα ranges in the catalytic chains are 75–383 and
    75–379. The Lip1 sequences cover residues 18–150. The first modeled Cα is 18 in
    C and 20 in D.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mixed-acyl-links
  kind: primary_source
  reference: DOI:10.2210/pdb8qtn/pdb
  locator: 8QTN PDBx/mmCIF, _struct_conn, covale rows, auth_asym_id and auth_seq_id,
    label_atom_id and pdbx_dist_value.
  snapshot_sha256: 43d049c8cf94a4497869ffb2c5297955ce2c932ef61e5563c9b269819bae72c9
  support: supports
  summary: The model links His255 NE2 of Lag1 to C26 of 7PO in A402 and His255 NE2
    of Lac1 to C26 of 7PO in B403. The deposited bond lengths are 1.401 and 1.420
    Å. The title calls the structure apo.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: lac1-hexacosanoyl-coa
  kind: primary_source
  reference: DOI:10.2210/pdb8izd/pdb
  locator: 8IZD PDBx/mmCIF, _struct_ref_seq, _entity_poly, _entity_src_gen, _atom_site
    and _chem_comp, model 1, A502 and C502.
  snapshot_sha256: 54e0d094981e730b842e7fe95ef74d0ec8f806e70b27ca79d8f0ee822945fa70
  support: supports
  summary: Yeast Lac1 chains A and C carry a C-terminal LEDYKDDDDK extension. B and
    D are Lip1. Each Lac1 site contains a modeled intact hexacosanoyl-CoA (9NY). The
    entry identifies a human expression host.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: higher-order-particle
  kind: primary_source
  reference: PMID:41917020
  locator: Publisher HTML, Fig. 1A–C and Results on the structural determination of
    the 4:4 Lac1–Lip1 complex.
  snapshot_sha256: 9b1ef3b24a18305319a4edda1baae31334ad1c52da07c23895225cf0ec1183e5
  support: supports
  summary: Particle classes from the earlier size-exclusion peak included both 2:2
    and 4:4 Lac1–Lip1 complexes. The 3.36 Å reconstruction shows two copies of the
    2:2 assembly associating through Lac1. This preparation contains no Lag1.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: coisolation-of-three-subunits
  kind: primary_source
  reference: PMID:15692566
  locator: Vallée and Riezman, Fig. 3B–C, especially panel C lanes 1 and 2.
  snapshot_sha256: 462b64e3eee20757da56c4c5c06c7bb9869b928beb5f8b222ddf3959149c976f
  support: supports
  summary: FLAG-Lip1 co-isolated with myc-Lag1 and HA-Lac1 in RH6344. RH6345 supplied
    the control. The interaction of the three yeast proteins does not determine their
    copy numbers.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: gradient-apparent-mass
  kind: primary_source
  reference: PMID:15692566
  locator: Vallée and Riezman, Fig. 5A–B with the apparent molecular mass analysis
    and Discussion of alternative stoichiometries.
  snapshot_sha256: 462b64e3eee20757da56c4c5c06c7bb9869b928beb5f8b222ddf3959149c976f
  support: supports
  summary: The gradient shown used FLAG-Lac1 with Lip1 and lacked Lag1. The authors
    report similar apparent masses near 250–260 kDa with different combinations of
    the large subunits in detergent.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: lip1-membrane-topology
  kind: primary_source
  reference: PMID:15692566
  locator: Vallée and Riezman, Fig. 6A–C, RH5666 and RH6068. / Vallée and Riezman,
    Fig. 9A and Results on Lip1 topology. Microsomes from RH6068, RH5666 and RH6348.
  snapshot_sha256: 462b64e3eee20757da56c4c5c06c7bb9869b928beb5f8b222ddf3959149c976f
  support: supports
  summary: FLAG-Lac1 and FLAG-Lip1 were enriched with Wbp1 in fractions 7–9. The Golgi
    marker Emp47 was in fractions 3–6. Both fusions showed perinuclear ER staining.
    The authors compared FLAG-Lip1 to Kar2. The N-terminal FLAG epitopes on Lip1 and
    Lac1 were protease accessible in sealed microsomes. The C-terminal tag on Lip1
    and lumenal Kar2 remained protected until membrane disruption.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: lip1-yeast-immunoisolate
  kind: primary_source
  reference: PMID:15692566
  locator: Vallée and Riezman, Fig. 8B–C, RH5666 and RH6075 immunoisolates in panel
    C and accompanying Results. / Vallée and Riezman, Fig. 2A–C with the accompanying
    Results on substrate dependence.
  snapshot_sha256: 462b64e3eee20757da56c4c5c06c7bb9869b928beb5f8b222ddf3959149c976f
  support: supports
  summary: The lip1 deletion impaired incorporation of dihydrosphingosine into ceramide
    in vivo. The FLAG-Lac1 fraction isolated from the deletion strain lacked detectable
    synthase activity. The FLAG-Lac1 immunoisolate was assayed with radiolabeled dihydrosphingosine.
    The authors report apparent Km values of about 3 µM for C26-CoA and 30 µM for
    C20-CoA.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: synthase-activity-comparison
  kind: primary_source
  reference: PMID:37953642
  locator: Xie et al., Figs. 1A–B and EV2A–B, Results on the two purified complexes
    and enzyme assay in Methods. / Xie et al., Figs. 1C and EV2C–D.
  snapshot_sha256: 5556be976f23b8c9d9f3765271a70b4bdd10f1bc88b0546383aa55149b1d6fe7
  support: supports
  summary: With dihydrosphingosine and C26-CoA, the purified Lag1–Lip1 preparation
    gave about 5% of the Lac1–Lip1 activity. The readout was free CoA. The H255A/H256A
    controls lacked detectable activity. Purified Lac1 alone gave a single size-exclusion
    peak but lacked detectable activity in the CoA-release assay. Lac1 with Lip1 was
    active over the substrate ranges tested.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: acyl-chain-comparison
  kind: primary_source
  reference: PMID:37953642
  locator: Xie et al., Fig. 3A–D and Results, acyl chain selectivity of Lac1–Lip1.
  snapshot_sha256: 5556be976f23b8c9d9f3765271a70b4bdd10f1bc88b0546383aa55149b1d6fe7
  support: supports
  summary: The C26 acyl chain occupies a hydrophobic tunnel. With dihydrosphingosine,
    activity with C24-CoA was about one fifth of that with C26-CoA. Each tested C14–C22
    donor gave less than 5% of the C26 signal.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: one-step-proposal
  kind: primary_source
  reference: PMID:37953642
  locator: Xie et al., Discussion and Fig. EV4A–B.
  snapshot_sha256: 5556be976f23b8c9d9f3765271a70b4bdd10f1bc88b0546383aa55149b1d6fe7
  support: supports
  summary: The authors propose a single acyl-transfer step and identify the need for
    structures in other catalytic states. The reconstruction does not resolve the
    trajectory of the incoming base.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: c26-microsome-tracer
  kind: primary_source
  reference: PMID:11387200
  locator: Guillas et al., p. 2658, Fig. 4A lanes 1–2 and 8–9, B and C. Results on
    microsome labeling. / Guillas et al., Fig. 4A lanes 8, 11, 13 and 14, Fig. 4C
    and Results on p. 2658. Fig. 5C, p. 2659.
  snapshot_sha256: 3c05fa352b85b39ab3d14ec4da185e3ec855236ad17261cbc93fa6c3a60c013f
  support: supports
  summary: C26-CoA supported a distinct labeled band in wild-type W303-1A microsomes
    supplied with tritiated dihydrosphingosine. The lag1 lac1 double mutant lacked
    that signal. Acid hydrolysis released the labeled base. The authors inferred the
    acyl chain from donor dependence. Microsomes lacking Ypc1, Scs7 or Sur2 retained
    the C26-CoA-dependent dihydroceramide signal. Free C26 fatty acid did not substitute
    for C26-CoA in the comparison with W303-1A microsomes.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: phytosphingosine-competition
  kind: primary_source
  reference: PMID:11387200
  locator: Guillas et al., Figs. 6A–B, p. 2659 and Results pp. 2658–2659.
  snapshot_sha256: 3c05fa352b85b39ab3d14ec4da185e3ec855236ad17261cbc93fa6c3a60c013f
  support: supports
  summary: Unlabeled phytosphingosine and dihydrosphingosine gave overlapping competition
    curves over part of the tested range. The authors infer use of both bases. The
    tracer and the measured band were dihydrosphingosine and its C26 ceramide.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: fluorescent-base-preference
  kind: primary_source
  reference: PMID:31164445
  locator: Results on differential substrate specificity. Fig. 4A–D and legend. Materials
    and Methods, in vitro ceramide synthase assay. / Fig. 4E–F and accompanying Results,
    comparison of the lag1 sur2 and lac1 sur2 double mutants.
  snapshot_sha256: f69b42d6a91ab2c35691a53aaa268f7ccbed3e240bd85618a73ff06a6f1f559f
  support: supports
  summary: The assays used yeast lysates, C26-CoA with acyl-CoA-binding protein and
    fluorescent sphingoid bases. Loss of Lac1 reduced the NBD-dihydroceramide signal.
    Lysates retaining only Lag1 or only Lac1 gave similar NBD-phytoceramide signals
    with NBD-phytosphingosine. With Sur2 absent, the Lag1-containing lysate had the
    lower apparent Km for the fluorescent phytosphingosine analog. The authors report
    no significant difference in apparent Km for the dihydrosphingosine analog or
    in maximal rates for either analog.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: sur2-lipid-pools
  kind: primary_source
  reference: PMID:31164445
  locator: Fig. 1C–D, legend and Results on steady-state lipids.
  snapshot_sha256: f69b42d6a91ab2c35691a53aaa268f7ccbed3e240bd85618a73ff06a6f1f559f
  support: supports
  summary: Loss of Sur2 reduced phyto-sphingolipids. IPC-B and IPC-B′ were unresolved
    in the presence of Sur2. Total sphingolipid levels were maintained in the two
    single synthase mutants.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: lag1-two-bases
  kind: authority
  reference: UniProtKB:P38703
  locator: '#/comments/2 / #/comments/6'
  snapshot_sha256: f70e3a3f1b26ca7de0dc60de0cd8d887f6d3db093afc03b0588b081ad0ab4c47
  support: supports
  summary: Reviewed Lag1 links C26-CoA transfer to sphinganine to RHEA:33351 and its
    forward direction RHEA:33352. Reviewed Lag1 links N-acylation of phytosphingosine
    to the class reaction RHEA:35651 and forward direction RHEA:35652.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: lac1-two-bases
  kind: authority
  reference: UniProtKB:P28496
  locator: '#/comments/2 / #/comments/5'
  snapshot_sha256: 48f3ff76b4dd034d8c94d240437b66d5a87f1c8dedc619b093a84aac17f3287a
  support: supports
  summary: Reviewed Lac1 links C26-CoA transfer to sphinganine to RHEA:33351 and its
    forward direction RHEA:33352. Reviewed Lac1 links N-acylation of phytosphingosine
    to the class reaction RHEA:35651 and forward direction RHEA:35652.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: lip1-compositions
  kind: authority
  reference: UniProtKB:Q03579
  locator: '#/comments/1'
  snapshot_sha256: d9eeea9f02dc30b08c686586eac2d29bfb8096a27f0f728804941696b8dffef0
  support: supports
  summary: UniProt describes a Lip1 pair with Lac1 on one side and either Lac1 or
    Lag1 on the other.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: c26-dhs-equation
  kind: database
  reference: RHEA:33352
  locator: Rhea 142, rh:33352 rdfs:label and rh:substrates, rh:products. Master rh:33351,
    rh:directionalReaction. / Rhea 142, 33352 products → 33351_R → contains1 → Participant_33351_compound_7249
    → Compound_7249 → chebi.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: hexacosanoyl-CoA + sphinganine => N-hexacosanoylsphinganine + CoA + H(+)
    The products side of RHEA:33352 contains CHEBI:52962 with coefficient 1.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: c26-phs-equation
  kind: database
  reference: RHEA:33340
  locator: Rhea 142, rh:33340 rdfs:label and rh:substrates, rh:products. Master rh:33339,
    rh:directionalReaction. / Rhea 142, 33340 products → 33339_R → contains1 → Participant_33339_compound_7247
    → Compound_7247 → chebi.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: hexacosanoyl-CoA + (4R)-hydroxysphinganine => N-hexacosanoyl-(4R)-hydroxysphinganine
    + CoA + H(+) The products side of RHEA:33340 contains CHEBI:52980 with coefficient
    1.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: c26-base-hydroxylation
  kind: database
  reference: RHEA:33600
  locator: Rhea 142, rh:33600 rdfs:label and rh:substrates, rh:products. Master rh:33599,
    rh:directionalReaction. / Rhea 142, 33600 products → 33599_R → contains1 → Participant_33599_compound_7247
    → Compound_7247 → chebi.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: N-hexacosanoylsphinganine + 2 Fe(II)-[cytochrome b5] + O2 + 2 H(+) => N-hexacosanoyl-(4R)-hydroxysphinganine
    + 2 Fe(III)-[cytochrome b5] + H2O The products side of RHEA:33600 contains CHEBI:52980
    with coefficient 1.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: c26-acyl-hydroxylation
  kind: database
  reference: RHEA:33664
  locator: Rhea 142, rh:33664 rdfs:label and rh:substrates, rh:products. Master rh:33663,
    rh:directionalReaction. / Rhea 142, 33664 products → 33663_R → contains1 → Participant_33663_compound_7322
    → Compound_7322 → chebi.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: N-hexacosanoyl-(4R)-hydroxysphinganine + 2 Fe(II)-[cytochrome b5] + O2
    + 2 H(+) => N-(2-hydroxyhexacosanyl)-(4R)-hydroxysphinganine + 2 Fe(III)-[cytochrome
    b5] + H2O The products side of RHEA:33664 contains CHEBI:52374 with coefficient
    1.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: sur2-base-classes
  kind: authority
  reference: UniProtKB:P38992
  locator: '#/comments/1 / #/comments/2'
  snapshot_sha256: 624eecd6dda321c82c04d52562baa1019e876050dca42cad1887ed59cddd6214
  support: supports
  summary: The reviewed Sur2 activity converts free sphinganine to (4R)-hydroxysphinganine.
    UniProt records ECO:0000269 for RHEA:33519 and ECO:0000305 for the forward direction
    RHEA:33520. Sur2 also has the N-acylsphinganine class annotation RHEA:46364 with
    ECO:0000269. The physiological direction RHEA:46365 has ECO:0000305. This annotation
    leaves chain length open.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: scs7-acyl-classes
  kind: authority
  reference: UniProtKB:Q03529
  locator: '#/comments/1 / #/comments/3'
  snapshot_sha256: e7e725ab94eb1e8d425425fefee5c7fd2914e3814b9818c335997a62b587d411
  support: supports
  summary: The class equation RHEA:46520 gives a 2R-hydroxyacyl product with a 4R-hydroxylated
    base. Its two PubMed evidence records use ECO:0000305. UniProt links Scs7 to C26
    phytoceramide hydroxylation in RHEA:33663 with ECO:0000269 and to the forward
    direction RHEA:33664 with ECO:0000305. The product name leaves acyl C2 stereochemistry
    unspecified.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: scs7-constructs
  kind: primary_source
  reference: PMID:26515067
  locator: Experimental Procedures, Scs7p expression and structure determination,
    Table 1 and Results on the full-length and Δ95 crystals.
  snapshot_sha256: 3f0b13d73169f66a917a69cc58397a771673ff4f0ed69f1b0f3a2510a0a4f036
  support: supports
  summary: The full-length and Δ2–95 constructs had cleavable C-terminal affinity
    tags. The full-length crystal lacked interpretable density for the first 116 residues,
    including the cytochrome b5 domain. The shorter construct gave the higher resolution
    structure.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: scs7-metal-identification
  kind: primary_source
  reference: PMID:26515067
  locator: Results, Fig. 3A–B, zinc-edge anomalous diffraction and coordination. Discussion
    of metal substitution.
  snapshot_sha256: 3f0b13d73169f66a917a69cc58397a771673ff4f0ed69f1b0f3a2510a0a4f036
  support: supports
  summary: Zinc-edge peaks and fluorescence support two zinc ions in the crystalline
    hydroxylase domain. Five histidines coordinate each ion. The authors discuss replacement
    of iron by zinc during overexpression.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: scs7-substrate-limit
  kind: primary_source
  reference: PMID:26515067
  locator: Discussion, candidate substrates and shape of the Scs7p active site.
  snapshot_sha256: 3f0b13d73169f66a917a69cc58397a771673ff4f0ed69f1b0f3a2510a0a4f036
  support: supports
  summary: The structure accommodates a sphingoid base and a very-long-chain fatty
    acid. The authors favor a ceramide substrate but explicitly leave the range of
    substrates unresolved.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: scs7-complete-sequence
  kind: primary_source
  reference: DOI:10.2210/pdb4zr0/pdb
  locator: 4ZR0 PDBx/mmCIF, _entity_poly, _struct_ref_seq and _atom_site, author chains
    A and B, ZN 401 and 402.
  snapshot_sha256: 75727bbd9f3702bd3baa63c7413385d043ff61b97a07e77b6feeea5a033827b0
  support: supports
  summary: The construct contains Q03529 followed by SGLEVLFQ. Cα coordinates begin
    at residues 117 and 119 in A and B. Two zinc sites per chain are separated by
    6.24 and 6.12 Å, respectively. The deposited asymmetric unit contains two monomers.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: scs7-domain-sequence
  kind: primary_source
  reference: DOI:10.2210/pdb4zr1/pdb
  locator: 4ZR1 PDBx/mmCIF, _entity_poly, _struct_ref_seq, _pdbx_struct_assembly and
    _atom_site, chains A and B, ZN 401 and 402.
  snapshot_sha256: f80b9d0911afd56556cf3bf9f8e84c1056a5505ce5b1c3efea4a5fc69bf69d0b
  support: supports
  summary: The sequence retains the initiator followed by Q03529 residues 96–384 and
    SGLEVLFQ. Both Cα traces start at residue 117. The two zinc sites in A lie 6.21
    Å apart and those in B lie 6.28 Å apart. The two biological assemblies are monomeric.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: scs7-iron-carrier
  kind: database
  reference: RHEA:33664
  locator: Rhea 142, 33664 substrates → 33663_L → contains2 → Participant_33663_compound_10438
    → Compound_10438 → reactivePart → Compound_10438_rp1 → chebi. / Rhea 142, 33664
    products → 33663_R → contains2 → Participant_33663_compound_10439 → Compound_10439
    → reactivePart → Compound_10439_rp1 → chebi.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The substrates side counts 2 equivalents of Fe(II)-[cytochrome b5] (GENERIC:10438).
    CHEBI:29033 identifies the reactive iron within the protein. The products side
    counts 2 equivalents of Fe(III)-[cytochrome b5] (GENERIC:10439). CHEBI:29034 identifies
    the reactive iron within the protein.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: csg1-csh1-pairing
  kind: primary_source
  reference: PMID:12954640
  locator: PubMed abstract, selected MED record, abstractText. Interaction study and
    deletion comparisons in the final four sentences. / PubMed abstract, selected
    MED record, abstractText. Dihydrosphingosine labeling and CSG1 versus CSG1 CSH1
    deletions.
  snapshot_sha256: fbe16ce00e3c5870444dc82b2f2c9335f11226fc5470c96144a3947c7aade916
  support: supports
  summary: Csg2 interacted with both Csg1 and Csh1. Loss of Csg2 reduced Csg1 activity
    and abolished Csh1 activity in the reported comparison. The authors propose two
    complexes. Loss of Csg1 alone reduced mannosylated sphingolipids. Loss of both
    Csg1 and Csh1 eliminated them in the labeling experiment. The authors distinguish
    substrate specificities.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mipc-golgi
  kind: database
  reference: SGD:S000218211
  locator: '#/functions/0'
  snapshot_sha256: 224723739eccca134cfa6bb290e54a70824adc0d70bd0c43300a6515bbc20ccb
  support: supports
  summary: Complex Portal places Sur1–Csg2 mannosyltransferase function in the Golgi
    and records a preference for IPC-B and IPC-C relative to the alternative Csh1–Csg2
    complex.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: sur1-mannosylation
  kind: authority
  reference: UniProtKB:P33300
  locator: '#/comments/1'
  snapshot_sha256: 65235b223db72ca0433ca8d20fbae01565e8fe6b06deb04c15dc77e60804b023
  support: supports
  summary: The reviewed Sur1 reaction transfers mannose from GDP-mannose to a hydroxyacyl
    inositol phosphoceramide. RHEA:64597 gives the forward direction.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: csg2-role
  kind: authority
  reference: UniProtKB:P35206
  locator: '#/comments/0 / #/comments/1'
  snapshot_sha256: 3fe1d2026aab91e1559eba9b6ad2da9cf63b19a0236917e3f0d803217e76785b
  support: supports
  summary: UniProt assigns Csg2 a role in regulating the activities of Sur1 and Csh1
    in MIPC synthesis. Csg2 has separate pairings with Csh1 and Sur1.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: cytochrome-ferrous
  kind: database
  reference: CHEBI:16518
  locator: ChEBI 255, rows[subject="CHEBI:16518"]/statements, rdfs:label.
  snapshot_sha256: a98454f64439f858f93abb8ae6715130e11dca02724f6901e2579fd32d210148
  support: supports
  summary: The ChEBI label for CHEBI:16518 is ferrocytochrome b5.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: cytochrome-ferric
  kind: database
  reference: CHEBI:18097
  locator: ChEBI 255, rows[subject="CHEBI:18097"]/statements, rdfs:label.
  snapshot_sha256: a98454f64439f858f93abb8ae6715130e11dca02724f6901e2579fd32d210148
  support: supports
  summary: The ChEBI label for CHEBI:18097 is ferricytochrome b5.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: c26-rhea-directions
  kind: database
  reference: https://ftp.expasy.org/databases/rhea/tsv/rhea-directions.tsv
  locator: Rhea 142 directions table, master rows 33339, 33351, 33599, 33663 and 33835.
  snapshot_sha256: deae1911da372c70ee8fc97992809c7923e63b288a8702fc4396edcb2633fb04
  support: supports
  summary: The left-to-right reaction identifiers are 33340, 33352, 33600, 33664 and
    33836. Only the first four are new reactions in the graph. The fifth identifies
    the scope of the Mao citation.
  accessed_at: '2026-12-20T06:47:42.800012Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The yeast graph now distinguishes C26 acylation of two sphingoid bases,
    possible reaction orders and hydroxylation of the base versus the acyl chain.
    Direct cleavage of a defined 2′R-hydroxy C26 phytoceramide remains unresolved.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  evidence_ids:
  - native
  - phytoceramide-model-scope
  - er-recycling-model
  - ydc1-w303-microscopy
  - c26-rhea-citation
  - mao-chain-length
  - maos-microsome-comparison
  - c26-base-stereo
  - c26-phytoceramide
  - c26-dihydroceramide
  - c26-acyl-donor
  - hydroxylation-sequence
  - ceramide-moieties
  - base-supplementation
  - ipc-class-assignments
  - ceramide-synthase-particle
  - mixed-structure
  - mixed-acyl-links
  - lac1-hexacosanoyl-coa
  - higher-order-particle
  - coisolation-of-three-subunits
  - gradient-apparent-mass
  - lip1-membrane-topology
  - lip1-yeast-immunoisolate
  - synthase-activity-comparison
  - acyl-chain-comparison
  - one-step-proposal
  - c26-microsome-tracer
  - phytosphingosine-competition
  - fluorescent-base-preference
  - sur2-lipid-pools
  - lag1-two-bases
  - lac1-two-bases
  - lip1-compositions
  - c26-dhs-equation
  - c26-phs-equation
  - c26-base-hydroxylation
  - c26-acyl-hydroxylation
  - sur2-base-classes
  - scs7-acyl-classes
  - scs7-constructs
  - scs7-metal-identification
  - scs7-substrate-limit
  - scs7-complete-sequence
  - scs7-domain-sequence
  - scs7-iron-carrier
  - csg1-csh1-pairing
  - mipc-golgi
  - sur1-mannosylation
  - csg2-role
  - cytochrome-ferrous
  - cytochrome-ferric
  - c26-rhea-directions
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Four forward reactions contain 24 material roles. Each equation balances
    atoms and charge with cytochrome b5 kept protein-bound. Sequence and coordinate
    checks separate the Lag1–Lac1–Lip1 particle from Lac1–Lip1 assemblies and assign
    the two zinc sites per chain only to crystallized Scs7. The tracer, competition,
    fluorescent analog and CoA-release experiments address different substrates and
    readouts. The C26 structure leaves acyl C2 unspecified. The C26 hydrolysis citation
    points to a C16 experiment. The ER localization images and cellular pools cannot
    assign stereospecific turnover.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  evidence_ids:
  - native
  - phytoceramide-model-scope
  - er-recycling-model
  - ydc1-w303-microscopy
  - c26-rhea-citation
  - mao-chain-length
  - maos-microsome-comparison
  - c26-base-stereo
  - c26-phytoceramide
  - c26-dihydroceramide
  - c26-acyl-donor
  - hydroxylation-sequence
  - ceramide-moieties
  - base-supplementation
  - ipc-class-assignments
  - ceramide-synthase-particle
  - mixed-structure
  - mixed-acyl-links
  - lac1-hexacosanoyl-coa
  - higher-order-particle
  - coisolation-of-three-subunits
  - gradient-apparent-mass
  - lip1-membrane-topology
  - lip1-yeast-immunoisolate
  - synthase-activity-comparison
  - acyl-chain-comparison
  - one-step-proposal
  - c26-microsome-tracer
  - phytosphingosine-competition
  - fluorescent-base-preference
  - sur2-lipid-pools
  - lag1-two-bases
  - lac1-two-bases
  - lip1-compositions
  - c26-dhs-equation
  - c26-phs-equation
  - c26-base-hydroxylation
  - c26-acyl-hydroxylation
  - sur2-base-classes
  - scs7-acyl-classes
  - scs7-constructs
  - scs7-metal-identification
  - scs7-substrate-limit
  - scs7-complete-sequence
  - scs7-domain-sequence
  - scs7-iron-carrier
  - csg1-csh1-pairing
  - mipc-golgi
  - sur1-mannosylation
  - csg2-role
  - cytochrome-ferrous
  - cytochrome-ferric
  - c26-rhea-directions
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: Keep the Ypc1 and Ydc1 substrate finding open. The proposed substrate,
    product and transfer assignments are marked as predictions. The W303 membrane
    comparison supporting Ysr3 remains resolved within that preparation.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  evidence_ids:
  - native
  - phytoceramide-model-scope
  - er-recycling-model
  - ydc1-w303-microscopy
  - c26-rhea-citation
  - mao-chain-length
  - maos-microsome-comparison
  - c26-base-stereo
  - c26-phytoceramide
  - c26-dihydroceramide
  - c26-acyl-donor
  - hydroxylation-sequence
  - ceramide-moieties
  - base-supplementation
  - ipc-class-assignments
  - ceramide-synthase-particle
  - mixed-structure
  - mixed-acyl-links
  - lac1-hexacosanoyl-coa
  - higher-order-particle
  - coisolation-of-three-subunits
  - gradient-apparent-mass
  - lip1-membrane-topology
  - lip1-yeast-immunoisolate
  - synthase-activity-comparison
  - acyl-chain-comparison
  - one-step-proposal
  - c26-microsome-tracer
  - phytosphingosine-competition
  - fluorescent-base-preference
  - sur2-lipid-pools
  - lag1-two-bases
  - lac1-two-bases
  - lip1-compositions
  - c26-dhs-equation
  - c26-phs-equation
  - c26-base-hydroxylation
  - c26-acyl-hydroxylation
  - sur2-base-classes
  - scs7-acyl-classes
  - scs7-constructs
  - scs7-metal-identification
  - scs7-substrate-limit
  - scs7-complete-sequence
  - scs7-domain-sequence
  - scs7-iron-carrier
  - csg1-csh1-pairing
  - mipc-golgi
  - sur1-mannosylation
  - csg2-role
  - cytochrome-ferrous
  - cytochrome-ferric
  - c26-rhea-directions
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  evidence_ids:
  - projection
findings:
- finding_id: ceramidase-alpha-hydroxy-substrates
  issue_key: sphingolipid-yeast-20261213-ceramidase-alpha-hydroxy-substrates
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Direct turnover of stereodefined 2′-hydroxy phytoceramide remains unmeasured
    for both paralogs
  description: The ER localization and lipid-recycling model support access to ceramides.
    They leave the cleavage of a 2′R-hydroxy C26 substrate unresolved for both candidates.
    The C26 hydroxylation product CHEBI:52374 leaves the acyl center unspecified.
    The RHEA:33836 hydrolysis equation instead has a nonhydroxylated chain. Its cited
    assay measured C16 palmitate release. Neither supplies the missing stereospecific
    result.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  field_paths:
  - mechanistic_edges[id=ypc1-c16-hydrolysis]
  - mechanistic_edges[id=ydc1-c16-microsome-hydrolysis]
  - references[id=gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1]
  - references[id=PMID:18500447]
  - mechanistic_edges[id=ypc1-hydroxy-c26-proposal]
  - mechanistic_edges[id=ydc1-hydroxy-c26-proposal]
  - mechanistic_edges[id=ydc1-c6-dihydroceramide-hydrolysis]
  - mechanistic_edges[id=ypc1-c6-dihydroceramide-hydrolysis]
  - mechanistic_edges[id=ypc1-c16-dihydroceramide-synthesis]
  - mechanistic_edges[id=ydc1-c16-dihydroceramide-synthesis]
  - mechanistic_edges[id=edge-052]
  - mechanistic_edges[id=edge-092]
  - mechanistic_edges[id=edge-155]
  - mechanistic_edges[id=edge-160]
  - mechanistic_edges[id=edge-065]
  - mechanistic_edges[id=edge-066]
  - mechanistic_edges[id=edge-120]
  - mechanistic_edges[id=edge-008]
  - mechanistic_edges[id=edge-163]
  - mechanistic_edges[id=edge-166]
  - mechanistic_edges[id=yeast-33664-52374]
  - mechanistic_edges[id=scs7-c26-phytoceramide]
  - mechanistic_edges[id=location-ef34a7a9646d]
  - references[id=RHEA:33836]
  - participants[id=CHEBI:52374]
  evidence_ids:
  - native
  - predecessor
  - voynova-fig2
  - voynova-figs2
  - aerts-table1
  - ypc1-record
  - ydc1-record
  - source-model
  - reverse-comparator
  - ypc1-c16-forward
  - ypc1-c16-reverse
  - ypc1-er-access
  - ypc1-c16-chemistry
  - ydc1-f2b-tableii
  - c26-alternatives
  - c26-pools
  - mpo1-substrate
  - model-alternatives
  - ydc1-c6
  - ypc1-c6
  - c16-acyl-label
  - c6-direction
  - c16-direction
  - phytoceramide-model-scope
  - er-recycling-model
  - ydc1-w303-microscopy
  - c26-rhea-citation
  - mao-chain-length
  - maos-microsome-comparison
  - c26-base-stereo
  - c26-phytoceramide
  - scs7-acyl-classes
  - c26-acyl-hydroxylation
  - c26-rhea-directions
  normalization_reason: Retain the open experimental question while correcting the
    active gene-to-reaction scope.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/sphingolipid-biosynthesis-yeast.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T001050Z-sphingolipid-yeast-causal-graph
    finding_id: ceramidase-alpha-hydroxy-substrates
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-sphingolipid-yeast-gene-specific-lipid-assays
    finding_id: ceramidase-alpha-hydroxy-substrates
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-yeast-ceramidases-source-assignment-scope
    finding_id: ceramidase-alpha-hydroxy-substrates
  - repository: CultureBotAI/PathwayMech
    review_id: 20261218T082408Z-yeast-ceramidases-assays-c26-alternatives
    finding_id: ceramidase-alpha-hydroxy-substrates
  disposition_reason: The two proposed enzyme links, the two substrate and two fatty
    acid assignments and their six downstream transfers are predictions. The specific
    C26 product cannot identify the hydrolysis substrate without resolving acyl stereochemistry.
    The Mpo1 comparison and ER staining do not distinguish the catalysts.
- finding_id: ysr3-phytosphingosine-phosphate
  issue_key: sphingolipid-yeast-20261213-ysr3-phytosphingosine-phosphate
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: The Ysr3 source assignment now has a PHS-phosphate membrane assay with explicit
    gene and preparation scope
  description: A gene-specific W303 membrane assay now supports a YSR3-associated
    increase in PHS-phosphate hydrolysis. The record describes endogenous LCB3 and
    the near-WT Δlbp2 result. An isolated-Ysr3 activity or a positive endogenous S288C
    deletion phenotype remains unestablished.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  field_paths:
  - mechanistic_edges.edge-055
  evidence_ids:
  - native
  - predecessor
  - mandala-fig3
  - ysr3-identity
  - source-model
  - transfer-scope
  normalization_reason: Resolve the active native scope defect under gene-specific
    membrane evidence. Treat isolated-enzyme specificity as an experimental limitation
    outside the qualified assertion.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/sphingolipid-biosynthesis-yeast.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T001050Z-sphingolipid-yeast-causal-graph
    finding_id: ysr3-phytosphingosine-phosphate
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-sphingolipid-yeast-gene-specific-lipid-assays
    finding_id: ysr3-phytosphingosine-phosphate
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-yeast-ceramidases-source-assignment-scope
    finding_id: ysr3-phytosphingosine-phosphate
  - repository: CultureBotAI/PathwayMech
    review_id: 20261218T082408Z-yeast-ceramidases-assays-c26-alternatives
    finding_id: ysr3-phytosphingosine-phosphate
  disposition_reason: A gene-specific W303 membrane assay now supports a YSR3-associated
    increase in PHS-phosphate hydrolysis. The record describes endogenous LCB3 and
    the near-WT Δlbp2 result. An isolated-Ysr3 activity or a positive endogenous S288C
    deletion phenotype remains unestablished.
actions:
- action_id: resolve-ceramidase-alpha-hydroxy-substrates
  description: Seek an isozyme-resolved forward product assay with a stereodefined
    2′-hydroxyacyl phytoceramide. The observed C16 activities and C26 cellular pools
    have separate evidentiary scopes.
  finding_ids:
  - ceramidase-alpha-hydroxy-substrates
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/sphingolipid-biosynthesis-yeast.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify enzyme, substrate hydroxylation/base state, organism, construct and assay
    direction.
  - Bind exact inspected source evidence, regenerate outputs and save a successor
    scientific assessment.
- action_id: resolve-ysr3-phytosphingosine-phosphate
  description: The gene-specific W303 membrane assay, exact labeled substrate, Δlbp2
    and LBP1 controls support the qualified assignment. Purified protein would be
    required for a broader isolated-catalyst claim.
  finding_ids:
  - ysr3-phytosphingosine-phosphate
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/sphingolipid-biosynthesis-yeast.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify enzyme, substrate hydroxylation/base state, organism, construct and assay
    direction.
  - Bind exact inspected source evidence, regenerate outputs and save a successor
    scientific assessment.
limitations:
- PHS-C26OH identity was assigned from TLC migration against hydroxylase-mutant lipid
  profiles. The measurements establish cellular labeling changes and do not resolve
  stereochemistry or direct single-enzyme flux.
- Ysr3 evidence comes from W303 preparations retaining LCB3. Figure 5C is a sphingosine
  phosphate assay. The 2015 Lcb3 membrane experiment remains scoped to Lcb3.
- The published Ydc1 table leaves fatty-acyl hydroxylation unspecified. The earlier
  2014 study measured the reverse reaction or a double-deletion phenotype.
- The predecessor limitations concerning transport boundaries, Scs7 metal occupancy,
  complex stoichiometry and unavailable historical original sources remain applicable.
- The forward C16 substrate carried its label in palmitate. The complementary phytosphingosine
  and the water roles follow from the balanced equation. Membrane protection and TNBS
  sensitivity constrain orientation in the microsomal preparations. The data leave
  the leaflet of physiological C26 hydrolysis unresolved.
- C6 hydrolysis and C16 synthesis concern different substrates. The two tables use
  duplicate measurements from a representative experiment. The tagged preparations
  and genetic backgrounds remain distinct.
- The C26 alternatives are proposed in Fig. 8C. The Mpo1 assay in Fig. 8D tests a
  free C24 acid. The C25 comparison follows the Results and figure because the transition
  list on p. 1106 repeats the C24 label.
- The two class overlaps at Scs7 do not establish the chain distribution, flux or
  delivery from ER to Golgi. The GFPuv data leave catalytic sidedness unresolved.
- Guillas et al. traced dihydrosphingosine and inferred the C26 group from donor dependence.
  Unlabeled phytosphingosine competed in that experiment. The later lysate comparison
  used NBD-labeled bases. CoA release in purified complexes does not identify the
  ceramide product independently.
- Mixed and Lac1-only catalytic assemblies have different subunit counts. Gradient
  mass, emission from tagged proteins and the relative proportions of particles after
  size exclusion do not measure the native distribution. The structural states with
  intact acyl-CoA or modeled acyl-histidine bonds do not determine the catalytic sequence.
- The Haak assay distinguishes base and acyl hydroxylation. It leaves timing relative
  to acylation and IPC synthesis uncertain. The Scs7 crystal metals and the unresolved
  b5 domain do not identify the physiological metal or an exclusive electron source.
  Protein-bound carriers in the equations are formal redox states.
- The W303 mNeon fusion provides an independent ER comparison. The correlations for
  Fat1 and Faa4 cannot be assigned to Ydc1. The Csg1 and Csh1 deletion and interaction
  results were checked in the author abstract. The Golgi substrate preference comes
  from the curated complex.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261218T082408Z-yeast-ceramidases-assays-c26-alternatives
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The two acylation reactions use different sphingoid bases. Hydroxylation of the
  acyl chain leaves the C2 configuration unspecified in the product class. The cited
  hydrolysis assay cannot establish turnover of a 2′R-hydroxy C26 substrate.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
