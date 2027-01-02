# Which phospholipids stimulate MIPC cleavage by yeast Isc1?

- Review: 20270102T002051Z-yeast-isc1-lipid-regulation
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2027-01-02T00:20:21.730620Z
- Finished UTC: 2027-01-02T00:20:51.291801Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Phosphatidylserine gave the largest increase in MIPC cleavage. Phosphatidylinositol and cardiolipin had smaller effects. Phosphatidylglycerol bound and activated tagged Isc1 in another study. Neither experiment establishes how yeast hydrolyzes the amide bond of a 2′R-hydroxy C26 phytoceramide.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: I checked the complete yeast sphingolipid record, fourteen mappings and both earlier findings. I compared the MIPC assay with the tagged Isc1 study, the PGS1 comparison and the evidence for the mitochondrial ceramide pool.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base c8bd05614bc722c362d8a81c4a3a2f90797297d5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | data/pathways/sphingolipid-biosynthesis-yeast.yaml | maintained | sphingolipid biosynthesis (yeast) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Rendered all 330 records. |
| just sssom-export | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | All source mappings agree with the earlier export. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/m5-isc1-lipid-regulation-0101/kgx | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | The independently exported 21,132 edges and 6,877 nodes match the page downloads. |
| just lint | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Ruff checks passed. |
| just validate-strict | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | The closed schema validated 330 records. |
| just check-identifiers | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | All identifier and label policies passed for 330 records. |
| just validate-history | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | History checks passed for all record events. |
| just check-pages | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | All 330 records agree with the generated pages. |
| just validate | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Project validation passed for all 330 records. |
| just test | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | 8527 passed, 3 skipped, 22 warnings. |
| git diff --check | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | The curation commit passed whitespace checks. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1.

The record has 140 participants, 39 activities, 474 edges, 71 predictions and 238 references. The new phospholipids act as regulators. MIPC and water remain the only substrates in the hydrolysis equation.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1.

Figure 6E compares MIPC hydrolysis after adding lipid. Phosphatidylinositol is the second highest bar. Phosphatidylglycerol appears instead in the binding and activity experiments with tagged Isc1. Only those experiments support a phosphatidylglycerol activation edge here.

In Figure 6A, MIPC hydrolysis increases as the phosphatidylserine fraction rises. At a fixed MIPC fraction in panel C, the highest phosphatidylserine series consistently gives the greatest activity. Panel E places cardiolipin above the no-addition control and below phosphatidylinositol. The separate FLAG study reports binding to cardiolipin, phosphatidylserine and phosphatidylglycerol. The deletion and GFP experiments specifically test the region that binds phosphatidylserine.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1.

The mitochondrial α-hydroxy C26 pool fell after loss of ISC1. Its abundance cannot identify the lipid precursor or the ceramidase that consumes the product. The Ysr3 membrane result still supports hydrolysis of phytosphingosine phosphate.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1.

All 474 links resolve to the expected entries, including the three qualified targets for tagged Isc1. The exports preserve 2,625 direct and 322 endpoint evidence entries. The 20,658 edges from other pathways are unchanged.

## Findings

### ceramidase-alpha-hydroxy-substrates: Direct turnover of stereodefined 2′-hydroxy phytoceramide remains unmeasured for both paralogs

major / open / confirmed; issue key: sphingolipid-yeast-20261213-ceramidase-alpha-hydroxy-substrates.

The inspected evidence leaves cleavage of yeast 2′R-hydroxy C26 phytoceramide by Ypc1 and Ydc1 unresolved. The C16 assay identifies a different acyl group. The Tsc3 comparison follows a dihydroceramide pool and the formation of ceramides from a supplied C17 base. It does not measure hydrolysis of the modeled substrate.

Disposition: Isc1 releases ceramide from MIPC by phosphodiester hydrolysis. Neither a higher rate of this reaction nor binding to a phospholipid shows that Ypc1 or Ydc1 hydrolyzes the amide bond of a 2′R-hydroxy C26 phytoceramide. The available isozyme assays used other substrates.

### ysr3-phytosphingosine-phosphate: The Ysr3 source assignment now has a PHS-phosphate membrane assay with explicit gene and preparation scope

major / resolved / confirmed; issue key: sphingolipid-yeast-20261213-ysr3-phytosphingosine-phosphate.

A gene-specific W303 membrane assay now supports a YSR3-associated increase in PHS-phosphate hydrolysis. The record describes endogenous LCB3 and the near-WT Δlbp2 result. An isolated-Ysr3 activity or a positive endogenous S288C deletion phenotype remains unestablished.

Disposition: The W303 membrane result with extra LBP2 still supports the Ysr3 assignment. The phospholipid comparisons tested Isc1, and the evidence for the distinct phosphatase on edge-055 is unchanged.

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
| native | data/pathways/sphingolipid-biosynthesis-yeast.yaml; Complete maintained record, all material roles, evidence, constructs, predictions and source mappings. | supports | The record has 140 participants, 39 activities, 474 edges, 71 predictions and 238 references. The new phospholipids act as regulators. MIPC and water remain the only substrates in the hydrolysis equation. |
| predecessor | reviews/structured/20270101T202917Z-yeast-sphingolipid-directions/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The preceding review distinguished hydrolysis from reverse synthesis with palmitate. It left the hydroxyacyl substrate assignment open and retained the resolution of the Ysr3 finding. |
| projection | pages/records/gomodel_YeastPathways_SPHINGOLIPID-SYN-PWY-1.html; Record page, history, indices, map, graph exports and source mappings. | supports | All 474 links resolve to the expected entries, including the three qualified targets for tagged Isc1. The exports preserve 2,625 direct and 322 endpoint evidence entries. The 20,658 edges from other pathways are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-isc1-lipid-regulation-0101-application.json; Application for the yeast sphingolipid record, changed sections, evidence and history. | supports | The edit adds three phospholipid participants and six activation edges. It revises the evidence and description of MIPC cleavage. All prior reaction identifiers, coefficients, construct annotations and prediction labels remain unchanged. |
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
| isc1-ipt1-product | CHEBI:155884; ChEBI 255, #/rows/5/statements, chemrof:smiles_string, charge and generalized empirical formula. | supports | The M(IP)₂C product specifies a 2R-hydroxyacyl substituent and a hydroxylated base with variable chain lengths. The mannose linkage has a specified anomeric configuration. Its charge is -2. |
| isc1-mip2c-class | CHEBI:139090; ChEBI 255, #/entries/CHEBI:139090, label, structure, charge and formula statements. | supports | The dianion bears two inositol phosphate groups and a C18 phytosphingosine base. Its N-acyl group is variable and the stored SMILES leaves the mannose anomeric center unspecified. |
| isc1-mipc-synthesis | CHEBI:155885; ChEBI 255, #/rows/6/statements, chemrof:smiles_string, charge and generalized empirical formula. | supports | The MIPC product specifies a 2R-hydroxyacyl substituent and a hydroxylated base with variable chain lengths. The mannose linkage has a specified anomeric configuration. Its charge is -1. |
| isc1-mipc-class | CHEBI:64997; ChEBI 255, #/entries/CHEBI:64997, label, structure, charge and formula statements. | supports | The MIPC monoanion leaves both the fatty acyl substituent and distal base chain variable. Mannose is present with no fixed anomeric center in the stored SMILES. |
| isc1-ipc-synthesis | CHEBI:155926; ChEBI 255, #/rows/8/statements, chemrof:smiles_string, charge and generalized empirical formula. | supports | The IPC product specifies a 2R-hydroxyacyl substituent and a hydroxylated base with variable chain lengths. Its charge is -1. |
| isc1-ipc-class | CHEBI:64940; ChEBI 255, #/entries/CHEBI:64940, label, structure, charge and formula statements. | supports | The monoanion is a phosphoinositol conjugate with a C18 phytosphingosine backbone and an unspecified N-acyl group. |
| isc1-mitochondrial-markers | PMID:17880915; PMC2121593, §§2.1, 3.1 and Fig. 1A, WT and deletion markers. | supports | The authors call the yeast pair JK93α WT and isc1Δ. In the purified post-diauxic fractions Cox3 was enriched and Pgk1, V-ATPase and Dpm1 were depleted relative to the appropriate marker fractions. |
| isc1-lipid-normalization | PMID:17880915; PMC2121593, §§2.3, 2.6 and Fig. 3 and 4 legends. | supports | Targeted lipid measurements used calibrated mass spectrometry and normalization to phospholipid phosphate. The mitochondrial estimates used three measurements from two independent cultures and isolations. The whole-cell estimates came from three cultures. |
| isc1-c26-decrease | PMID:17880915; PMC2121593, §3.3 and Figs. 4A,D and 5A. | supports | After ISC1 loss the mitochondrial α-hydroxy C26 phytoceramide amount was 6.94% of wild type. Fig. 5A plots the reciprocal comparison. Mitochondrial enrichment over whole cells in the deletion was 2.58-fold, a different ratio. |
| isc1-c26-increase | PMID:17880915; PMC2121593, §3.3 and Figs. 3A, 4D and 5B, Phyto-C26-Cer. | supports | Nonhydroxylated C26 phytoceramide was detected in both mitochondrial preparations and increased after ISC1 loss. Fig. 5B gives the deletion-to-wild-type comparison. It is distinct from the α-hydroxylated C26 series in Fig. 5A. |
| isc1-ncbi | Entrez:856739; Entrezgene_gene/Gene-ref, Gene-track, BioSource, RefSeq Gene-commentary and Other-source links to Swiss-Prot. | supports | NCBI Gene 856739 records ISC1 at YER019W in S. cerevisiae S288C, SGD S000000821. It links NM_001178910.1 and NP_010935.1 and lists both D3DLR7 and P40015. |
| isc1-swissprot | UniProtKB:P40015; #/primaryAccession, #/secondaryAccessions, #/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/3, #/uniProtKBCrossReferences/17, #/uniProtKBCrossReferences/20 | supports | P40015 is the reviewed S288C product of ISC1, locus YER019W. It links GeneID 856739, SGD S000000821 and the matching RefSeq protein and transcript. D3DLR7 is secondary to P40015. |
| isc1-lysate-strain | PMID:11006294; Yeast strains and Table I, WT and KO columns. | supports | The wild type is designated JK9-3dα. Table I distinguishes wild-type and ISC1 deletion lysates from a separate vector and overexpression comparison. |
| isc1-annotated-cofactor | UniProtKB:P40015; #/comments/4/cofactors/0 | supports | The reviewed cofactor annotation identifies magnesium(2+) as CHEBI:18420. |
| isc1-cation-comparison | PMID:11006294; Results on IPS-PLC activity with MIPC and Fig. 5A caption. | supports | The MIPC assay showed magnesium dependence. Manganese supported activity over part of the range examined. Calcium did not support the reaction. The caption describes duplicate determinations and a second experiment. |
| isc1-metal-identity | CHEBI:18420; ChEBI 255, #/entries/CHEBI:18420, label, structure, charge and formula statements. | supports | The magnesium cation has charge +2. It is distinct from the proton in the balanced hydrolysis equations. |
| isc1-reactions | UniProtKB:P40015; #/comments/1/reaction, #/comments/1/physiologicalReactions/0 / #/comments/2/reaction, #/comments/2/physiologicalReactions/0 / #/comments/3/reaction, #/comments/3/physiologicalReactions/0 | supports | UniProtKB assigns Isc1 the IPC reaction RHEA:55688 and specifies RHEA:55689 for the left-to-right direction. Both annotations cite PMID 11006294 with ECO:0000269. UniProtKB assigns Isc1 the MIPC reaction RHEA:55696 and specifies RHEA:55697 for the left-to-right direction. Both annotations cite PMID 11006294 with ECO:0000269. UniProtKB assigns Isc1 the M(IP)₂C reaction RHEA:55700 and specifies RHEA:55701 for the left-to-right direction. Both annotations cite PMID 11006294 with ECO:0000269. |
| isc1-lysates | PMID:11006294; Results on yeast inositol phosphosphingolipids, Table I and text following Fig. 4. | supports | The substrates were radiolabeled IPC, MIPC and M(IP)₂C purified from yeast. The authors report enhanced hydrolysis in ISC1-overexpressing lysates and negligible activity in deletion lysates. These are substrate classes, without chain-resolved rates. |
| isc1-ipc-activity | PMID:11006294; Table I, IPC row, WT and KO columns and table note. | supports | The reported IPC phospholipase C activities were 0.009 ± 0.002 in wild-type lysate and 0 in the ISC1 deletion lysate, in nmol/μg/h. The table gives means and standard deviations from triplicate experiments. |
| isc1-ipc-product | PMID:11006294; Results before Fig. 4 and Fig. 4 caption, labeled IPC. | supports | A product of palmitate-labeled IPC migrated with the (phyto)ceramide standard by TLC. The figure compares no lysate, vector lysate and ISC1-overexpressing lysate. Migration does not establish acyl composition or stereochemistry. |
| isc1-radiolabel | PMID:11006294; Results on radiolabeling of IPS, Fig. 7A, wild type and deletion. | supports | After labeled dihydrosphingosine, IPC radioactivity rose from 28,000 dpm in wild type to 36,000 in the deletion. M(IP)₂C rose from 18,000 to 27,000 dpm. MIPC did not increase. These are counts in labeled pools. |
| isc1-ipc-equation | RHEA:55689; Rhea 142, 55689 substrates → 55688_L → contains1 → Participant_55688_compound_7284 → Compound_7284 → chebi and charge. / Rhea 142, 55689 products → 55688_R → contains1 → Participant_55688_compound_2280 → Compound_2280 → chebi and charge. / Rhea 142, 55689 products → 55688_R → contains1 → Participant_55688_compound_5774 → Compound_5774 → chebi and charge. | supports | RHEA:55689 has CHEBI:64940 on the input side with coefficient 1 and charge -1. RHEA:55689 has CHEBI:58433 on the output side with coefficient 1 and charge -2. RHEA:55689 has CHEBI:31998 on the output side with coefficient 1 and charge 0. |
| isc1-inositol-phosphate | CHEBI:58433; ChEBI 255, #/entries/CHEBI:58433, label, structure, charge and formula statements. | supports | The head group is 1D-myo-inositol 1-phosphate with charge −2. |
| isc1-phytoceramide-class | CHEBI:31998; ChEBI 255, #/rows/20/statements, chemrof:smiles_string, charge and generalized empirical formula. | supports | N-acylphytosphingosine has a saturated C18 phytosphingosine base and a variable acyl chain. The neutral class is broader than one C26 product. |
| isc1-mipc-activity | PMID:11006294; Table I, MIPC row, WT and KO columns and table note. | supports | The reported MIPC phospholipase C activities were 0.023 ± 0.003 in wild-type lysate and 0 in the ISC1 deletion lysate, in nmol/μg/h. The table gives means and standard deviations from triplicate experiments. |
| isc1-mipc-equation | RHEA:55697; Rhea 142, 55697 substrates → 55696_L → contains1 → Participant_55696_compound_14233 → Compound_14233 → chebi and charge. / Rhea 142, 55697 products → 55696_R → contains1 → Participant_55696_compound_14258 → Compound_14258 → chebi and charge. / Rhea 142, 55697 products → 55696_R → contains1 → Participant_55696_compound_10543 → Compound_10543 → chebi and charge. | supports | RHEA:55697 has CHEBI:64997 on the input side with coefficient 1 and charge -1. RHEA:55697 has CHEBI:139147 on the output side with coefficient 1 and charge -2. RHEA:55697 has CHEBI:83273 on the output side with coefficient 1 and charge 0. |
| isc1-mannosylinositol-phosphate | CHEBI:139147; ChEBI 255, #/entries/CHEBI:139147, label, structure, charge and formula statements. | supports | The charge −2 head group contains one mannose and one phosphorylated inositol. |
| isc1-ceramide-class | CHEBI:83273; ChEBI 255, #/entries/CHEBI:83273, label, structure, charge and formula statements. | supports | This neutral ceramide class retains an amide bond and represents both the sphingoid and fatty acid chains by variable groups. |
| isc1-mip2c-activity | PMID:11006294; Table I, M(IP)₂C row, WT and KO columns and table note. | supports | The reported M(IP)₂C phospholipase C activities were 0.034 ± 0.002 in wild-type lysate and 0.0011 ± 0.0011 in the ISC1 deletion lysate, in nmol/μg/h. The table gives means and standard deviations from triplicate experiments. |
| isc1-mip2c-product | PMID:11006294; Results immediately before Fig. 4, labeled M(IP)₂C. | supports | The text reports (phyto)ceramide from dihydrosphingosine-labeled M(IP)₂C and specifies that the data were not shown. The illustrated comparison used IPC. |
| isc1-mip2c-equation | RHEA:55701; Rhea 142, 55701 substrates → 55700_L → contains1 → Participant_55700_compound_14259 → Compound_14259 → chebi and charge. / Rhea 142, 55701 products → 55700_R → contains1 → Participant_55700_compound_14261 → Compound_14261 → chebi and charge. / Rhea 142, 55701 products → 55700_R → contains1 → Participant_55700_compound_5774 → Compound_5774 → chebi and charge. | supports | RHEA:55701 has CHEBI:139090 on the input side with coefficient 1 and charge -2. RHEA:55701 has CHEBI:139148 on the output side with coefficient 1 and charge -3. RHEA:55701 has CHEBI:31998 on the output side with coefficient 1 and charge 0. |
| isc1-mannosyldiinositol-phosphate | CHEBI:139148; ChEBI 255, #/entries/CHEBI:139148, label, structure, charge and formula statements. | supports | The charge −3 head group contains mannose and two phosphorylated inositol moieties. |
| isc1-er-annotation | UniProtKB:P40015; #/comments/8/subcellularLocations/0/location, #/comments/8/note | supports | The reviewed entry lists ER membrane and describes predominant early ER localization. Both the location and growth-phase note cite PMID 14699160. |
| isc1-fraction-limit | PMID:14699160; Discussion, four lines of localization evidence and caveat about crude fractions, indexed PDF p. 7. | supports | Early fluorescence overlapped the ER marker. The later pattern overlapped mitochondrial markers. ER membranes can sediment with both light and heavy fractions, so the crude pellet does not distinguish these locations on its own. |
| isc1-reporters | PMID:14699160; Table I, GFP-Isc1 and FLAG-Isc1 rows, name and coding-region columns. | supports | Both reporters include the entire Isc1 coding sequence. The fluorescent construct and the epitope-tagged construct are distinct. |
| isc1-fractionation | PMID:14699160; Results on FLAG-Isc1, Fig. 5a,b, indexed PDF p. 6. | supports | The overexpressed FLAG reporter was predominantly in the microsome-rich fraction at 4 h and predominantly in the mitochondria-rich fraction at 24 h. The direction of the redistribution agreed with the fluorescence observations. |
| isc1-colocalization | PMID:14699160; Quantification paragraph and Results around Fig. 4c, indexed PDF pp. 3 and 6. | supports | The denominator for colocalization was evaluable cells. GFP-Isc1 showed no mitochondrial colocalization at 4 h and 71% at 24 h. The authors describe continued proximity to the ER. |
| isc1-native-fraction | PMID:17880915; PMC2121593, §3.1 and Fig. 1B, Mit and cell bars. | supports | Endogenous Isc1 specific activity was reported as 2.8 pmol/μg/h in purified wild-type mitochondria and 1.0 in whole-cell homogenate. Both deletion samples gave background values. The comparison does not identify an individual endogenous lipid substrate. |
| isc1-protein-topology | UniProtKB:P40015; #/comments/8/subcellularLocations/1/location, #/comments/8/subcellularLocations/1/topology | supports | The location term is mitochondrial outer membrane, citing PMIDs 14699160 and 17880915. The separate multipass topology annotation has ECO:0000255. |
| isc1-pgs1-limit | PMID:15611094; #/resultList/result/0/abstractText | supports | Loss of PGS1 impaired the growth-associated increase in Isc1 activity and the post-diauxic rise in phytoceramide. A role for PG or cardiolipin as endogenous activator is proposed. The abstract does not resolve a direct interaction. |
| isc1-flag-tag | PMID:17880915; PMC2121593, §§2.4, 2.5, 3.1 and Fig. 1C,D. | supports | Submitochondrial fractionation and protease sensitivity used N-terminally FLAG-tagged Isc1 in the deletion background. The authors explicitly allow that the exposed portion could be limited to the FLAG tag. |
| isc1-outer-membrane | PMID:17880915; PMC2121593, §3.1, Fig. 1C, membrane and supernatant pairs, and Fig. 1D, lanes 1–4. | supports | FLAG-Isc1 remained with the membrane fraction like integral Cox3. In intact mitochondria the FLAG signal was protease-sensitive like porin, whereas Cox3 remained protected. Outer membrane association is supported, but catalytic orientation is unresolved. |
| isc1-c26-configuration | CHEBI:52374; ChEBI 255, #/entries/CHEBI:52374 statements for chemrof:inchi_string, chemrof:generalized_empirical_formula and IUPAC name. | supports | The C44H89NO5 lipid has a C26 acyl chain with a hydroxyl at C2. In the InChI, atom 42 carries O48 next to carbonyl C44. The tetrahedral layer /t40-,41+,42?,43- specifies the base centers and leaves acyl C2 undetermined. |
| isc1-normal-enrichment | PMID:17880915; PMC2121593, §3.2 and Fig. 3A,D, α-HO-Phyto C26-Cer. | supports | The most abundant species in the wild-type mitochondrial fraction was α-hydroxylated C26 phytoceramide. The authors report 21.7-fold enrichment relative to whole cells, using the ratio of lipid per phospholipid in the two samples. |
| isc1-annotation | UniProtKB:P40015; #/comments/0/texts/0 | supports | The reviewed entry attributes cleavage of IPC, MIPC and M(IP)₂C to Isc1 and cites PMID 11006294. It also describes regulation of mitochondrial sphingolipid metabolism. |
| isc1-nonhydroxylated | CHEBI:52980; ChEBI 255, #/entries/CHEBI:52980 statements for IUPAC name and chemrof:generalized_empirical_formula. | supports | The C44H89NO4 molecule is a hexacosanamide of a (2S,3S,4R) trihydroxy C18 base. Its C26 acyl chain has no hydroxy group. |
| isc1-forward-directions | https://ftp.expasy.org/databases/rhea/tsv/rhea-directions.tsv; Rhea 142, row master IDs 55688, 55696 and 55700, left-to-right column. | supports | Their forward reaction identifiers are 55689, 55697 and 55701. Each row also distinguishes the reverse and bidirectional forms. |
| isc1-panel-1a | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3f95/2121593/6dda9c12983e/nihms-34862-f0001.jpg; PMC2121593, Fig. 1A, lanes 1–8. | supports | Cox3 predominates in the purified mitochondrial lanes and Dpm1 in the postmitochondrial lanes. |
| isc1-panel-1b | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3f95/2121593/bb9801f81989/nihms-34862-f0002.jpg; PMC2121593, Fig. 1B–D. | supports | The WT mitochondrial activity bar is above the whole-cell bar. The FLAG blot shows retention with membranes and loss of signal with protease in intact mitochondria. |
| isc1-panel-3a | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3f95/2121593/8fd36fc38eeb/nihms-34862-f0004.jpg; PMC2121593, Fig. 3A–C. | supports | The α-hydroxy C26 phytoceramide bar occupies the upper segment of the broken axis. Nonhydroxylated C26 phytoceramide is much lower. |
| isc1-panel-3b | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3f95/2121593/b59cbe110867/nihms-34862-f0005.jpg; PMC2121593, Fig. 3D,E. | supports | Panel D places mitochondrial abundance in the numerator. The hydroxylated C26 point is above twenty. Panel E inverts the ratio for a different subset. |
| isc1-panel-4a | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3f95/2121593/0eede0cf1be3/nihms-34862-f0006.jpg; PMC2121593, Fig. 4A–C. | supports | Panel A shows the hydroxylated C26 species in deletion whole cells. This is the denominator of the deletion enrichment comparison. |
| isc1-panel-4b | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3f95/2121593/49ca6c255c61/nihms-34862-f0007.jpg; PMC2121593, Fig. 4D–F. | supports | Panel D shows hydroxylated and nonhydroxylated C26 phytoceramides in deletion mitochondria. It is on a different scale from WT Fig. 3A. |
| isc1-panel-5a | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3f95/2121593/90f1388c7fdc/nihms-34862-f0008.jpg; PMC2121593, Fig. 5A,B. | supports | Panel A plots WT divided by the deletion value for depleted lipids. Panel B reverses the ratio and shows elevated nonhydroxylated C26 phytoceramide in deletion mitochondria. |
| isc1-panel-5b | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3f95/2121593/293a1bb411d3/nihms-34862-f0009.jpg; PMC2121593, Fig. 5C. | supports | The FLAG-ISC1 sample partially recovers the α-hydroxylated C26 pool relative to WT and reduces the excess of nonhydroxylated C26 phytoceramide. |
| isc1-abstract-11006294 | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A11006294+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1; Europe PMC, MED 11006294, #/resultList/result/0/abstractText. | supports | The abstract gives the substrate class and describes loss of the endogenous activity. The Table I residual value for M(IP)₂C takes precedence for that substrate. |
| isc1-abstract-14699160 | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A14699160+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1; Europe PMC, MED 14699160, #/resultList/result/0/abstractText. | supports | The reported early ER and later mitochondrial association agrees with the indexed localization results. Activation through relocation is a proposed interpretation. |
| isc1-abstract-17880915 | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A17880915+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1; Europe PMC, MED 17880915, #/resultList/result/0/abstractText. | supports | The abstract separates endogenous mitochondrial activity from outer membrane localization of a tagged protein. The Results further identify the major C26 species. |
| ipc-erad-agent | CHEBI:61739; ChEBI 255, CHEBI:61739, label, definition and empirical formula. | supports | Aureobasidin A is a cyclic depsipeptide with formula C60H92N8O10. |
| ipc-erad-complex | GO:0070916; QuickGO entry GO:0070916, definition and taxon example. | supports | The synthase complex contains a catalytic and a regulatory subunit. In Saccharomyces these are Aur1 and Kei1, respectively. |
| ipc-erad-assay | PMID:41708645; Results and Fig. 4A–B, fluorescent ceramide assay and legend. | supports | Aureobasidin A inhibited the purified yeast complex in the C6-NBD-ceramide assay. The authors report similar inhibition for the wild-type preparation, the ALFA construct and the nanobody-bound construct across three independent repetitions. |
| ipc-erad-structure | PMID:41708645; Fig. 4C–G, ligand density and overlay of the two bound structures. | supports | The inhibitor occupies the reaction chamber in Aur1. Its modeled position overlaps part of the ceramide in the other structure. The comparison uses the nanobody-bound ALFA complex. |
| ipc-erad-construct | PMID:41708645; Methods, protein expression and purification. Results, construct design and Fig. 4B–C. | supports | The yeast complex was produced in HEK293F cells with Flag-tagged Aur1. In the structural preparation an ALFA tag replaces residues 127–131 of Kei1 and binds a nanobody. Panel B includes controls without the nanobody and without the ALFA substitution. |
| ipc-erad-fluor | PMID:10606729; Abstract, fluorometric HPLC assay and last sentence. | supports | The authors report tight binding and a noncompetitive fit with respect to the fluorescent short-chain ceramide in the S. cerevisiae assay. |
| ipc-erad-membrane | PMID:19047657; Abstract, detergent-washed membranes and wild-type S. cerevisiae enzyme. | supports | The yeast wild-type membrane activity showed time-dependent inhibition that the authors classified as irreversible. Their separate mutant and compound comparisons do not describe the wild-type preparation. |
| ipc-erad-golgi | PMID:10888667; Abstract, Aur1p immunofluorescence and fractionation. | supports | Both assays place yeast Aur1 in the Golgi apparatus. The authors describe a lumen-facing active site as apparent. They do not resolve a particular cisterna in the abstract. |
| ipc-erad-kei | UniProtKB:Q06346; Reviewed Q06346, genes[0], organism, comments[0–1] and SGD cross-reference. | supports | KEI1 (YDR367W, SGD S000002775) encodes the regulatory subunit of the S288C complex that also contains Aur1. This identifies the reference subunit independently of the experimental allele. |
| ipc-erad-process | GO:0036503; GO 2026-07-26, GO:0036503, label and definition. | supports | ER-associated degradation (ERAD) targets ER proteins for cytosolic proteasomal degradation. Recognition, dislocation from the ER and proteasomal degradation are distinct stages. |
| ipc-erad-control | PMID:36638172; Fig. 2E–F, cellular controls for the degradation assays. | supports | In the presence of aureobasidin A, the cytosolic reporters Cit2 and UBL-mScarlet-Su9 still decayed while the ER substrates in the paired comparisons persisted. |
| ipc-erad-aur | PMID:36638172; Fig. 2H and Results, second-copy comparison. Fig. 4D–E and accompanying Results. | supports | With endogenous AUR1 present, the authors compared additional tagged Aur1 forms. In the presence of aureobasidin A, CPY* and Erg3 persisted with extra wild-type Aur1 and continued to decay with the alternate form. |
| ipc-erad-allele | PMID:36638172; Fig. 3B–I, blots and plots. Results on the hypomorphic kei1-1 allele. | supports | CPY* and Hrd1 decayed more slowly in kei1-1 cells at both temperatures. The cytosolic reporter decayed in both backgrounds. The text groups Erg3 with both temperatures, but panels F–G display only the lower one. |
| ipc-erad-table | DOI:10.1126/sciadv.add8579; Tables S1–S2, JHY247, pJH70, pJH97 and pJH99. | supports | The yeast table identifies JHY247 as kei1-1. The plasmid table lists two tagged Aur1 forms for the comparison in Figures 2 and 4. The allele comparison and the extra-copy comparison use separate strains. |
| ipc-erad-pools | PMID:36638172; Fig. 4D–G and Dataset S1, Class row 9, Class-normalized row 15, VLC-Cer row 40. | supports | The mean IPC fraction in cells with extra wild-type Aur1 fell from 2.56 to 1.40 mol% with inhibitor. The comparison with the alternate copy gave 1.89 and 1.85 mol%. Each mean uses two entries. The separately measured Cer 44:0;4 signal rose in the first comparison. |
| ipc-erad-poolskei | PMID:36638172; Fig. 4F–G and Dataset S1, Class row 9 and Class-normalized row 15, temperature-matched pairs. | supports | The IPC means in wild-type and kei1-1 cells were 2.88 and 1.24 mol% at the lower temperature and 3.47 and 1.62 mol% at the higher temperature. These are relative lipid abundances. |
| ipc-erad-extraction | PMID:36638172; Results and legends for Figs. 6E–F and 7A–D, separate Erg3 assays. | supports | Under IPC synthase inhibition the authors detected increased ubiquitinated Erg3 in microsomes and reduced extraction of Erg3 into the cytoplasmic fraction. The ubiquitination and fractionation assays used differently tagged reporters. |
| ipc-erad-bases | PMID:36638172; Fig. 5A–B, CPY*-3xHA blots and quantification. Results on hydroxylation mutants. | supports | The inhibitor still slowed CPY* loss in cells lacking Scs7. The difference largely disappeared in cells lacking Sur2 alone or together with Scs7. This comparison separates the contribution of base hydroxylation from that of the acyl group. |
| ipc-erad-lipid | PMID:36638172; Results accompanying Fig. 5J and Discussion, assignment of the candidate lipid. | context_only | The authors favor α-hydroxy phytoceramide for the Cer 44:0;4 signal. The enriched pellet carried markers of both ER and plasma membrane. Its lipid signal cannot be assigned exclusively to the ER. |
| ipc-erad-sheets | DOI:10.1126/sciadv.add8579; Dataset descriptions after Table S2, compared with the workbook headers in the article ZIP. | context_only | The PDF calls the elo3 comparison Dataset S2 and the fractionation comparison S3. The supplied S2 workbook has the whole-cell and P13K columns, while the S3 workbook has the WT and Elo3 columns. The experiments are identifiable by their headers. |
| ipc-erad-mixed | PMID:36638172; Fig. 5J and add8579_Dataset_S2.xlsx, molp data and subspecies (mol%) row 30. Compare the names in the supplementary PDF. | context_only | For Cer 44:0;4 the pellet to whole-cell signal ratio was 1.7 without inhibitor and 4.3 with inhibitor, calculated within each condition. These samples did not compare Ypc1 with Ydc1. |
| ipc-erad-constructs | DOI:10.1126/sciadv.add8579; Table S2, Figure 5 plasmid rows pJH143 and pJH144. | context_only | The table lists PGK1 promoter and V5 entries for YDC1 and YPC1. These annotations conflict with the promoter and tags described in the Figure 5H legend. |
| ipc-erad-ypc1id | UniProtKB:P38298; Reviewed P38298, genes[0], organism and SGD cross-reference. | supports | The S288C entry links YPC1 (YBR183W) to SGD S000000387. This identifies the reference protein and leaves the experimental construct separate. |
| ipc-erad-ypc1 | PMID:36638172; Fig. 5H–I, Ypc1 lanes, vector controls and quantification. See also the corresponding Results paragraph. | supports | In the presence of aureobasidin A, more CPY*-3xHA disappeared over the hour in cells overexpressing Ypc1 than in the vector control. Panel H labels Ypc1 with 3xFlag and shows a Flag signal. The legend names the GPD promoter. Panel I reports means and SEM from three experiments. |
| ipc-erad-ydc1id | UniProtKB:Q02896; Reviewed Q02896, genes[0], organism and SGD cross-reference. | supports | The S288C entry links YDC1 (YPL087W) to SGD S000006008. This identifies the reference protein and leaves the experimental construct separate. |
| ipc-erad-ydc1 | PMID:36638172; Fig. 5H–I, Ydc1 lanes, vector controls and quantification. See also the corresponding Results paragraph. | supports | In the presence of aureobasidin A, more CPY*-3xHA disappeared over the hour in cells overexpressing Ydc1 than in the vector control. Panel H labels Ydc1 with 3xFlag and shows a Flag signal. The legend names the GPD promoter. Panel I reports means and SEM from three experiments. |
| ipc-erad-sur2id | UniProtKB:P38992; Reviewed P38992, genes[0], organism and SGD cross-reference. | supports | The S288C entry links SUR2 (YDR297W) to SGD S000002705. This identifies the reference protein and leaves the experimental construct separate. |
| ipc-erad-flag-panel | PMID:36638172; PMC9839339.1, sciadv.add8579-f5.jpg, Fig. 5H and I, expression and control lanes. | supports | The panel labels separate Ydc1 and Ypc1 arms and includes a Flag immunoblot below the CPY* blot. Both arms show greater reporter loss than the inhibited vector control. The image alone cannot distinguish the promoters. |
| ipc-erad-temperature | PMID:36638172; PMC9839339.1, sciadv.add8579-f3.jpg, Fig. 3B–I, temperature labels and matched controls. | supports | The figure shows CPY* and Hrd1 measurements at 26.5 and 32 °C. The Erg3 pair is labeled 26.5 °C. The cytosolic reporter decays in both backgrounds at both temperatures. |
| ipc-erad-cell-pairs | PMID:36638172; Dataset archive, add8579_Dataset_S1.xlsx, Class row 9, Class-normalized row 15 and VLC-Cer row 40. | supports | All eight IPC class means match the averages of their paired raw entries. The Aur1 and Kei1 comparisons lack a corresponding lipid series for the two tagged ceramidases. |
| ipc-erad-zip | PMID:36638172; Dataset archive, add8579_Dataset_S2.xlsx and add8579_Dataset_S3.xlsx, molp data lines 2 and 30 and subspecies (mol%) line 30. | context_only | Both sheets have matching whole-cell controls. The S2 fraction measurements reproduce the published ratios. For untreated Elo3 both raw Cer 44:0;4 cells are blank, although the S3 summary shows zero. A fold change against that baseline is undefined. |
| sph-flux-branches | PMID:26977056; Figure 3B–C and Results on conversion of C17 bases to ceramide. | context_only | Yeast given C17 dihydrosphingosine formed both dihydroceramide and phytoceramide. Hydroxylation of the free base and hydroxylation after acylation could both explain the phytoceramide signal. This tracer does not distinguish the order for a C18 base. |
| sph-flux-spectrum | PMID:26977056; Figure 2A–B and the opening Results paragraph. Compare the Figure S1 legend. | supports | After C17 phytosphingosine feeding, a signal at m/z 696.5 appeared alongside the endogenous peak at 710.5. The text gives 10 µM for this comparison, while the Figure 2 and S1 legends give 25 µM. The peak assignment does not require selecting a dose. |
| sph-flux-fragments | DOI:10.1194/jlr.D066472; Figure S1A–B, negative and positive ion spectra and fragment assignments. | supports | Negative ions at m/z 411.3 and 365.3 support a hydroxylated C26 acyl chain. Positive fragments near 286, 268 and 250 support the C17 base. This resolves the chain lengths in the tracer product without establishing acyl C2 configuration or the chain split in endogenous ceramide. |
| sph-flux-double | DOI:10.1194/jlr.D066472; Table S1, W303-1A and lac1Δ lag1Δ rows. Compare Figure 4D of the article. | context_only | The strain lacking both ceramide synthases is a W303-1A derivative with lac1::LEU2 and lag1::TRP1. The two genes were disrupted together. This comparison cannot distinguish their individual contributions or identify the active assembly. |
| sph-flux-synthases | PMID:26977056; Figure 4D, C17 Cer-B and Cer-C bars, and accompanying Results. | supports | The lac1 lag1 double mutant accumulated much less of both C17 ceramide B and C than wild type after receiving C17 phytosphingosine. This supports a role for the synthases in acylating the supplied base. The comparison does not test the mixed complex in isolation. |
| sph-flux-strain | DOI:10.1194/jlr.D066472; Table S1, BY4742 and the elo3Δ, scs7Δ and yor1Δ rows. | context_only | The ELO3, SCS7 and YOR1 disruptions were tested in separate BY4742 derivatives. They differ in genetic background from the W303-1A derivative used for the double synthase deletion. |
| sph-flux-length | PMID:26977056; Figure 4A–B, comparison of C17 ceramide C with 43 or 41 carbons. | supports | In the elo3 mutant the authors found no detectable C17 ceramide C with a C26 acyl chain. The shorter C24 species was detectable. The comparison supports dependence on acyl-chain supply without identifying the catalyst for either modification. |
| sph-flux-scs7 | PMID:26977056; Figure 4C and Results on Scs7. The panel plots ceramide B. | supports | After C17 phytosphingosine feeding, cells lacking Scs7 accumulated more C17 ceramide B than wild type. The authors report impaired conversion to ceramide C. The plotted precursor accumulation supports acyl hydroxylation but does not locate it relative to headgroup addition. |
| sph-flux-fumonisin | PMID:26977056; Figure 4E and its legend, paired comparisons within the yor1 deletion strain. | supports | Fumonisin B1 treatment lowered both C17 and endogenous C18 ceramide C in cells lacking the transporter Yor1. This links the two pools to ceramide synthesis without distinguishing Lag1 from Lac1. |
| sph-flux-accumulation | PMID:26977056; Figure 4F and its legend, wild-type cells, 30-minute tracer exposure. | supports | When aureobasidin A inhibited IPC synthesis, both C17 and endogenous C18 ceramide C accumulated. The increase supports consumption of hydroxylated ceramide by the IPC branch. It does not establish that every molecule undergoes hydroxylation before IPC synthesis. |
| sph-flux-downstream | PMID:26977056; Figure 5G–H and legend. Compare the separate ceramide measurements in Figure 4F. | supports | In the 45-minute tracer experiment, aureobasidin A lowered IPC-C and MIPC-C for both the C17 tracer and endogenous C18 pools. The response supports IPC as a precursor of MIPC without distinguishing the two mannosyltransferases. |
| sph-flux-time | PMID:26977056; Figure 5A–F and accompanying Results on complex sphingolipids. | supports | The C17 tracer appeared in both IPC-C and MIPC-C over time. Both signals rose with added C17 phytosphingosine. The authors report no corresponding increase in natural IPC and MIPC. The curves alone do not establish a direct transfer between enzymes. |
| sph-flux-ipc | DOI:10.1194/jlr.D066472; Figure S2A and C and the Figure S2 legend, washout after a 90-minute pulse. | context_only | C17 IPC-C remained detectable at 52 hours after washout. Its mean signal rose early and later fell. The endogenous panel combines IPCs and MIPCs. These pool measurements give no Isc1-specific cleavage rate for a C18 substrate. |
| sph-flux-mipc | DOI:10.1194/jlr.D066472; Figure S2B and C and the Figure S2 legend, washout after a 90-minute pulse. | context_only | C17 MIPC-C remained detectable through 52 hours after washout. The experiment did not compare ISC1 genotypes or trace release of C18 phytoceramide. Persistence alone cannot exclude turnover. |
| sph-flux-timing | PMID:26977056; Figure 4F and Figure 5G–H, legends and matched pairs of bars. | context_only | Both inhibitor comparisons used a 30-minute pretreatment. The ceramide comparison used 30 minutes of tracer exposure and the IPC and MIPC comparisons used 45 minutes. The bar directions agree across both base lengths. The two experiments cannot be combined into a mass balance. |
| sph-flux-peaks | DOI:10.1194/jlr.D066472; Figure S1A and B, precursor labels on the two spectra. Compare main Figure 2. | context_only | The negative and positive panels show precursors near m/z 696.5 and 698.6. In the main negative spectrum, the peaks at 696.5 and 710.5 differ by 14 units, compatible with a one-carbon difference between saturated homologues. The chain assignment for the tracer depends on fragmentation. |
| sph-flux-dose | DOI:10.1194/jlr.D066472; Figure S3A–B and legend, three doses in wild type and the orm1 orm2 double mutant. | context_only | At 10 µM the authors found no significant difference between the strains for either C17 ceramide C or C17 IPC-C. At 25 and 50 µM both signals were lower in the double mutant. High tracer concentrations can affect comparisons between genotypes. |
| sph-flux-medium | DOI:10.1194/jlr.D066472; Figure S4A–D, rich and synthetic medium comparisons and the 10 µM tracer measurements. | context_only | The double mutant had higher natural ceramide C and IPC-C than wild type in rich medium. In synthetic medium neither comparison was significant. Neither medium showed a significant genotype difference for the C17 measurements. Larger endogenous pools alone do not establish faster synthesis. |
| sph-flux-native | PMID:16498600; Ejsing et al., doi:10.1002/jms.997, Methods on strains and Results for Figures 2 and 3. Article text at https://publications.mpi-cbg.de/Ejsing_2006_572.pdf. The digest identifies the indexed MED record. | context_only | For wild-type S. cerevisiae RH690-15D, the authors assigned IPC at m/z 952.7 to a trihydroxy C18 base and a monohydroxy C26 acyl chain. The scs7 mutant IPC retained the C18 base but lacked the acyl hydroxyl. The single mutants used a BY4741 background. This comparison cannot establish acyl stereochemistry. |
| sph-flux-native-length | PMID:16498600; Ejsing et al., Results following Figure 2, comparison to elo3. Indexed MED digest and institutional article text. | context_only | The elo3 comparison assigns a C22 hydroxyacyl chain to an IPC species. The C24 product measured by the later tracer study was a ceramide with a C17 base. The studies concern different selected lipids and strain backgrounds. |
| sph-flux-native-classes | PMID:16498600; Ejsing et al., Table 2, S. cerevisiae rows and footnotes, and Results on MIPC and M(IP)₂C fragmentation. Indexed MED digest and institutional article text. | context_only | The 44-carbon species with four hydroxyls gave the largest relative signals for IPC and MIPC. For M(IP)₂C, the corresponding 46-carbon species gave the largest signal. The authors normalized intensities within each class. A fragment released in a mass spectrometer does not demonstrate amide cleavage by a yeast enzyme. |
| ypc1-study-construct | PMID:27008706; PMC5008273, article/body. Results on Ypc1 overexpression, Fig. 2A and Methods on expression plasmids. | context_only | The study compared FLAG-tagged Ypc1 with a Cys27-to-Phe variant after eight hours of galactose induction. The authors report similar protein levels. Panel A shows FLAG and tubulin signals in both lanes. A blot alone cannot establish equivalent folding. |
| ypc1-study-strain | DOI:10.18632/oncotarget.8195; Table S1, p. 3, YAG6B and Yi9–Yi11. | context_only | Yi10 and Yi11 carry the pYES2 constructs for YPC1 and its C27F allele in the YAG6B background. Yi9 carries the vector control. Figure 2 compares the two expressed forms. |
| ypc1-study-assay | PMID:27008706; PMC5008273, article/body. Materials and methods, reagents and ceramidase activity assay. Fig. 2B. | supports | The assay used C16:0 phytoceramide and a microsomal preparation. The investigators measured released phytosphingosine by LC-MS/MS. The substrate has a palmitoyl group. The readout follows the sphingoid base. |
| ypc1-study-hydrolysis | PMID:27008706; PMC5008273, article/body. Fig. 2A–B, C16-PHC bars and the corresponding Results. | supports | The microsomes expressing Ypc1 gave a larger signal than those expressing C27F. The plot marks the comparison significant and shows a small signal for C27F. It does not resolve the contribution of other proteins to that signal. |
| ypc1-study-design | PMID:27008706; PMC5008273, article/body. Fig. 2C–F and legend. Methods, sphingolipid measurements and statistics. | context_only | The investigators measured cellular sphingoid bases and phosphates by LC-MS/MS and normalized the values to total phosphate. The bars represent means with standard deviations for n = 3. An asterisk denotes p &lt; 0.05. Panel scales differ. |
| ypc1-study-phs | PMID:27008706; PMC5008273, article/body. Fig. 2C, PHS bars and overexpression Results. | supports | Cells expressing Ypc1 had more phytosphingosine than those expressing C27F. The comparison is significant. The measurement does not identify the ceramide species that contributed the free base. |
| ypc1-study-dhs | PMID:27008706; PMC5008273, article/body. Fig. 2C, DHS bars and overexpression Results. | supports | The dihydrosphingosine signal was higher with Ypc1 than with C27F. The difference is marked significant. The comparison does not identify the immediate source of dihydrosphingosine. |
| ypc1-study-phsp | PMID:27008706; PMC5008273, article/body. Fig. 2C, PHS-1P bars. | supports | The phytosphingosine 1-phosphate signal was higher in the Ypc1 group than in the C27F group. The plot marks the comparison significant. The experiment did not trace a particular free base into its phosphate. |
| ypc1-study-loss | DOI:10.18632/oncotarget.8195; Table S1, p. 3, JK93d and ceramidase mutant rows. | context_only | The table identifies the ypc1 mutant and the ydc1 ypc1 double mutant as derivatives of JK93d. The double mutant carries both the Δ183 and Δ087 disruptions. These are separate from the YAG6B expression strains. |
| ypc1-study-single | PMID:27008706; PMC5008273, article/body. Fig. 2E, WT and Ypc1Δ. | supports | The single YPC1 deletion gave more phytosphingosine than the parental strain. The PHS comparison carries an asterisk. The small difference in DHS does not. This panel does not measure Ydc1 expression. |
| ypc1-study-double | PMID:27008706; PMC5008273, article/body. Fig. 2F, WT and Ydc1ΔYpc1Δ. | supports | Removing both ceramidases lowered the measured amounts of phytosphingosine and dihydrosphingosine relative to wild type. Both comparisons carry asterisks. The experiment does not assign either change to one of the two proteins. |
| ypc1-study-alleles | DOI:10.18632/oncotarget.8195; Table S1, p. 3, Lcb4ΔLcb5Δ row. | context_only | The kinase comparison uses a JK93d derivative. The strain label uses deletion symbols, while the genotype column lists lcb4-1 lcb5-1. This table does not document the molecular extent of either lesion. |
| ypc1-study-both | PMID:27008706; PMC5008273, article/body. Fig. 2D, PHS and DHS bars. | supports | The double kinase mutant accumulated both free bases relative to wild type. Each difference is marked significant. This comparison cannot apportion the effect between Lcb4 and Lcb5. |
| ypc1-study-activity | PMID:9677363; $.resultList.result[0].abstractText. Abstract, yeast gene identities and heterologous activity. | supports | The report identifies LCB4 as YOR171c and LCB5 as YLR260w. Expression of either yeast gene in E. coli produced sphingoid base kinase activity. The abstract does not specify a purified enzyme preparation. |
| ypc1-study-acceptors | PMID:9677363; $.resultList.result[0].abstractText. Abstract, substrate comparison. | supports | The authors report use of phytosphingosine, dihydrosphingosine and sphingosine by both kinases. The abstract gives no individual rate for these substrates and does not identify the upstream source of a free base. |
| ypc1-study-partition | PMID:9677363; $.resultList.result[0].abstractText. Abstract, relative activity and phosphate detection in log phase. | supports | The authors attribute 97% of yeast long-chain base kinase activity to Lcb4 and the remainder to Lcb5. They detected no long-chain base phosphates in log-phase cells lacking LCB4. The proportion of enzyme activity is not a measurement of flux through each substrate branch. |
| ypc1-study-vo-strain | PMID:22738231; Table 1, p. 2, FBY5215, FBY5219 and FBY5277. Fig. 2A. | context_only | The study compared BY4742 microsomes carrying vector or overexpressing YPC1 with corresponding preparations lacking Lro1 and with LRO1 restored. The synthesis assay had native and boiled microsome controls. |
| ypc1-study-vo-phs | PMID:22738231; Fig. 2A–B, p. 4, lanes 2, 5, 6, 8 and 11. | supports | With phytosphingosine and tritiated palmitate the band assigned to C16 phytoceramide was stronger in WT.YPC1 than in WT.vector. The boiled preparation lacked the prominent product band. The ceramide band persisted in the lro1 mutant. |
| ypc1-study-vo-dhs | PMID:22738231; Fig. 2A–B, p. 4, lanes 1, 4, 7 and 10. | supports | The microsomes incorporated labeled free palmitate into a band assigned to C16 dihydroceramide when supplied with dihydrosphingosine. More label appeared in this band with YPC1 overexpression. The bars show fractions of lane counts. |
| ypc1-study-ester | PMID:22738231; Fig. 2A and 2C, p. 4, bands α through δ. | supports | Mild base treatment converted each faster band into a product migrating with the corresponding ceramide. The ceramide bands themselves resisted that treatment. Loss of Lro1 greatly reduced the faster bands. This test distinguishes ester cleavage from hydrolysis of the ceramide amide. |
| ypc1-study-analog | PMID:22738231; Fig. 3A–B and accompanying text, p. 5. | context_only | Microsomes overexpressing YPC1 in the double ceramidase mutant gave a faint band provisionally assigned to the free fluorescent C12 acid from C12-NBD phytoceramide. Boiling reduced the signal. Alkali also released some acid. The analogue differs from endogenous C26 phytoceramide. |
| ypc1-study-bands | PMID:22738231; Fig. 6A and legend, p. 8, and Discussion, p. 11. | context_only | The authors label the DHS-C26, PHS-C26 and PHS-C26-OH assignments tentative. Under these TLC conditions mobility depends mostly on hydroxyl count and poorly resolves chain length. A band position cannot establish the configuration of the hydroxylated acyl chain. |
| ypc1-study-cys | PMID:23445175; Results on cysteine requirements for reverse activity, Fig. 2B. | context_only | The earlier study tested a Cys27-to-Ala substitution in a yeast complementation experiment. That substitution did not support rescue. This differs from the Cys27-to-Phe construct used to measure forward hydrolysis. |
| ypc1-check-days | https://pmc-oa-opendata.s3.amazonaws.com/PMC5008273.1/oncotarget-07-21124-g001.jpg; Yi et al., Fig. 1A–B, horizontal axes and legend in PMC5008273. | context_only | The axes show days 4, 8, 12 and 16 after day 0. Results list these intervals too. The caption substitutes day 6 for day 12. The time series measures whole-cell lipid abundance and does not identify the hydrolyzed acyl chain. |
| ypc1-check-ceramides | https://pmc-oa-opendata.s3.amazonaws.com/PMC5008273.1/oncotarget-07-21124-g001.jpg; Fig. 1B, key and significance marks. Compare the first Results paragraph. | context_only | The plot labels squares as dihydroceramides and shows asterisks on that trace. The text states that the dihydroceramide changes were insignificant. The differing descriptions preclude choosing a ceramide class from this comparison. |
| ypc1-check-residual | https://pmc-oa-opendata.s3.amazonaws.com/PMC5008273.1/oncotarget-07-21124-g002.jpg; Fig. 2B, y axis and C16-PHC bar heights. | context_only | The C27F bar lies near 1 on an axis where the wild-type construct lies near 10. The authors describe C27F as inactive. The plot supports reduced signal in this preparation. It cannot establish zero intrinsic turnover or an exact fold difference. |
| ypc1-check-units | PMID:27008706; PMC5008273 article/body, ceramidase activity method. Compare Fig. 2B units. | context_only | With 2.5 nmol in 80 µL, complete conversion of the added substrate would yield 31.25 µM product. Dividing by 60 minutes and about 0.4 mg gives about 1.3 µM/min/mg on a reaction volume basis. The final extract volume differs. Without a documented conversion, the plotted scale is unsuitable for inferring an absolute rate. |
| ypc1-check-pool | https://pmc-oa-opendata.s3.amazonaws.com/PMC5008273.1/oncotarget-07-21124-g002.jpg; Fig. 2C, gray and black bars in the same panel. | context_only | The label key assigns gray to Ypc1 and black to C27F. PHS reaches about 280 versus 30 pmol per nmol of phosphate. DHS is smaller in both groups. This is a separate measurement from the C16 challenge of isolated microsomes. |
| ypc1-check-deletion | https://pmc-oa-opendata.s3.amazonaws.com/PMC5008273.1/oncotarget-07-21124-g002.jpg; Fig. 2E–F, PHS bars against the respective wild types. | context_only | PHS is about 32 versus 23 after YPC1 loss in panel E and about 7 versus 23 after loss of both genes in panel F. The panels have different scales. They do not compare YDC1 loss alone against wild type. |
| ypc1-check-conflict | https://pmc-oa-opendata.s3.amazonaws.com/PMC5008273.1/oncotarget-07-21124-g003.jpg; Fig. 3B, plotted symbol key and day 0. Compare the corresponding Results paragraph. | context_only | The graph labels circles as wild type and squares as the msn2 msn4 double mutant. At day 0 the squares are near fourfold and circles near 1.4-fold. The text attributes induction to wild type. The direction of a double-mutant effect on YPC1 RNA is unresolved. |
| ypc1-check-backgrounds | DOI:10.18632/oncotarget.8195; Table S1, p. 3, entries for the Msn regulator strains. | context_only | Both single mutants derive from BY4742. The combined disruption derives from W303-1A. Even a consistent symbol key would not turn panels 3A and 3B into direct comparisons in the same background. |
| ypc1-check-gal | DOI:10.18632/oncotarget.8195; Fig. S1, p. 1, and Table S1, p. 3. | context_only | The supplemental figure concerns a gal1 mutant used for a growth control. Figure 2A identifies YAG6B. The growth control does not assign a gal1 lesion to the microsomes used for the C16 comparison. |
| ypc1-check-vector | PMID:22738231; Table 1, p. 2, FBY5321 and FBY5322. Fig. 3A, p. 5. | context_only | Both preparations for the fluorescent substrate carry ypc1::LEU2 and ydc1::natMX. The plasmids are pYPC1-URA3 and vector pNP302. This comparison differs from the BY4742 series used for synthesis with free palmitate. |
| ypc1-check-resolution | PMID:22738231; Discussion, p. 11, first column. | context_only | The authors cite hydroxy C14 phytoceramide as an example with unknown mobility in their system. Co-migration limits inference from the products of ester cleavage. The study did not establish hydrolysis of a stereochemically defined C26 amide. |
| ypc1-check-localization | PMID:9677363; Europe PMC MED record, $.resultList.result[0].abstractText, fractionation. | context_only | The authors assign about two thirds of measured Lcb4 activity and one third of Lcb5 activity to the membrane fraction. Fractionation alone does not establish the membrane that supplies a substrate, the exposed face or a transfer from a specific ceramidase. |
| tsc10-study-mutant | PMID:9804843; $.resultList.result[0].abstractText. TSC10/YBR265w mutant and microsome results. | supports | The yeast mutants accumulated 3-ketosphinganine. Their microsomes had low 3-ketosphinganine reductase activity. |
| tsc10-study-recombinant | PMID:9804843; $.resultList.result[0].abstractText. His6-tagged protein and final activity assignment. | supports | The authors expressed yeast Tsc10 with a His6 tag in E. coli and isolated it by nickel affinity chromatography. The preparation reduced 3-ketosphinganine to dihydrosphingosine with NADPH. |
| tsc10-study-direction | UniProtKB:P38342; $.comments[1].reaction and $.comments[1].physiologicalReactions[0]. | supports | The reviewed Tsc10 entry gives the reversible equation under RHEA:22640 and assigns the physiological direction to its right-to-left member RHEA:22642. |
| tsc10-study-membrane | PMID:19141869; $.resultList.result[0].abstractText. Protease digestion and membrane behavior of yeast Tsc10. | supports | Protease digestion placed the yeast Tsc10 N terminus on the cytoplasmic side. Tsc10 behaved as an integral membrane protein. The two proposed C-terminal spans are predictions. The separate N-terminal targeting experiment used mammalian FVT1. |
| tsc10-study-formation | PMID:1556076; $.resultList.result[0].abstractText. Labeled serine and crude membrane experiment. | supports | Yeast membranes formed labeled 3-ketosphinganine from radiolabeled serine and palmitoyl-CoA. The preparations also supported transferase activity with other acyl-chain lengths. |
| tsc10-study-transferase | PMID:1556076; $.resultList.result[0].abstractText. Comparison of LCB1 and LCB2 complementation groups. | supports | Membrane preparations from mutants in either LCB1 or LCB2 showed negligible serine palmitoyltransferase activity. |
| tsc10-study-erythro | PMID:1556076; $.resultList.result[0].abstractText. Second step and lcb1 membrane comparison. | supports | The NADPH-dependent reduction of 3-ketosphinganine yielded erythrosphinganine. Both wild-type and lcb1 mutant membranes retained substantial reductase activity. This study did not assign the reductase to a particular protein. |
| tsc10-study-association | PMID:10713067; $.resultList.result[0].abstractText. Subunit stability and coimmunoprecipitation results. | supports | Loss of either Lcb1 or Lcb2 destabilized the other. Tsc3 coimmunoprecipitated with the complex. That experiment alone does not identify the binding partner. |
| tsc10-study-retention | PMID:10713067; $.resultList.result[0].abstractText. TSC3 loss and membrane association. | supports | Yeast lacking Tsc3 showed a large decrease in transferase activity even though Lcb1 and Lcb2 remained associated with each other and with membranes. |
| tsc10-study-bypass | PMID:12185836; $.resultList.result[0].abstractText. Dominant suppressors of the tsc3 deletion. | supports | The authors attributed growth suppression by dominant LCB2 alleles to higher residual serine palmitoyltransferase activity in the absence of Tsc3. |
| tsc10-study-isoforms | PMID:39167489; $.resultList.result[0].abstractText. Cryo-EM and comparison of transferase activities. | context_only | The authors report lower activity for a complex containing Orm2 than for one containing Orm1. The two preparations differ in their regulatory subunit. |
| tsc10-study-strain | PMID:30154231; Table 1 and Results accompanying Fig. 2B–F. | context_only | Table 1 lists tsc3 deletions in BY4741 and BY4742. The authors returned wild-type TSC3 on a plasmid under its native promoter. The figure labels do not identify a deletion isolate for every comparison. |
| tsc10-study-ketopool | PMID:30154231; Table 2, Fig. 2A and D and accompanying Results. | supports | Cellular 3-ketosphinganine rose after loss of Tsc3 in both growth comparisons. Returning TSC3 reduced the elevated pool in the plasmid comparison. Table 2 distinguishes this C18 base from its deoxy analogue. |
| tsc10-study-phspool | PMID:30154231; Table 2 and Fig. 2A, E and F. | supports | Cells lacking Tsc3 contained less phytosphingosine. The pool rose again after TSC3 complementation. Dihydrosphingosine changed in opposite directions in the two medium and plasmid comparisons. |
| tsc10-study-label | PMID:30154231; Table 2 and Fig. 3A–D, intact-cell labeling. | supports | Cells lacking Tsc3 incorporated deuterated L-serine into labeled 3-ketosphinganine faster than wild type. Incorporation of labeled alanine into the deoxy product fell below the linear measurement range in the mutant. |
| tsc10-study-inhibition | PMID:30154231; Fig. 4A and B, paired tests on the plots and accompanying Results. | supports | L-alanine reduced formation of labeled 3-ketosphinganine from labeled L-serine in wild-type microsomes (p = 0.0029). The comparison in microsomes lacking Tsc3 was not significant (p = 0.4909). These tests compare conditions within each preparation. |
| tsc10-study-kinetics | PMID:30154231; Fig. 4A–B and legend, fitted curves. | supports | The mutant microsomes had a lower maximal rate without alanine. In wild type, adding alanine raised the fitted apparent Km for serine and lowered the fitted maximum. The curves alone do not establish simple competitive inhibition. |
| tsc10-study-dhcpool | PMID:30154231; Fig. 5A and B, d18:0/26:0 DHC bars. | supports | The d18:0/26:0 dihydroceramide signal rose after loss of Tsc3. Reintroducing wild-type TSC3 reversed that change in the plasmid comparison. The assignment follows the reported base and acyl chains. |
| tsc10-study-c17 | PMID:30154231; Fig. 5C and Fig. 6A and C, C17-DHS labeling. | context_only | The tsc3 deletion raised incorporation of the supplied C17 base into d17:0/26:0 dihydroceramide. The increase was lost upon additional deletion of YPK1. This tracer product differs from the measured d18:0/26:0 pool. |
| tsc10-study-partial | PMID:30154231; Table 1, Fig. 6E and final Results on serine labeling. | supports | Deleting YPK1 in cells lacking Tsc3 decreased incorporation of labeled serine into 3-ketosphinganine. The rate remained above wild type. Table 1 places the double mutant in the BY4742 background. |
| tsc10-study-ypk | UniProtKB:P12688; $.primaryAccession, $.genes[0], $.organism.taxonId and $.uniProtKBCrossReferences[19]. | context_only | Reviewed P12688 identifies YPK1 at YKL126W in S. cerevisiae S288c and links to SGD:S000001609. This accession identifies the yeast kinase independently of the tags and substitutions in the experiments. |
| tsc10-study-alanine | CHEBI:57972; CHEBI:57972, rdfs:label, IAO:0000115, chemrof:charge and chemrof:smiles_string. | context_only | ChEBI defines this uncharged zwitterion of L-alanine with a protonated amino group and a carboxylate. The study reports L-alanine without measuring its protonation state. |
| tsc10-study-ormsites | PMID:22080611; Results and Fig. 2A–C, kinase specificity and Orm1 substitutions. | supports | Yeast Ypk1 phosphorylated GST-Orm1 residues 1–85. The inhibitor blocked the L424A kinase variant selectively. Replacing Orm1 Ser51, Ser52 and Ser53 together with alanine abolished labeling of this fragment. |
| tsc10-study-ormcell | PMID:22080611; Fig. 3A and Results on phosphate affinity electrophoresis. | supports | After myriocin exposure, slower migrating forms of 3×FLAG-Orm1 nearly disappeared in the ypk1 deletion comparison. Cells lacking Ypk2 retained the phosphorylation response. |
| tsc10-study-lacsites | PMID:25279700; Article body, Fig. 2D and Results on Lac1 as a Ypk1 substrate. | supports | The analog-sensitive Ypk1 preparation phosphorylated GST-Lac1 residues 1–76. The S23A/S24A double substitution removed the site pair implicated by the kinase assay. The authors report stronger labeling of Lac1 than of Lag1. |
| tsc10-study-laccell | PMID:25279700; Article body, Fig. 3A–B and Results on Ypk1 loss. | supports | Fig. 3A compares 3×HA-Lac1 with its S23A/S24A variant and includes phosphatase treatment. Fig. 3B shows that loss of Ypk1 abolished the Lac1 phosphorylation response. The response persisted without Ypk2. |
| tsc10-study-lagsites | PMID:25279700; Article body, Fig. 2D and Results on Lag1 as a Ypk1 substrate. | supports | The analog-sensitive Ypk1 preparation phosphorylated GST-Lag1 residues 1–80. The S23A/S24A double substitution removed the site pair implicated by the kinase assay. The authors report stronger labeling of Lac1 than of Lag1. |
| tsc10-study-lagcell | PMID:25279700; Article body, Fig. 3A–B and Results on Ypk1 loss. | supports | Fig. 3A compares 3×FLAG-Lag1 with its S23A/S24A variant and includes phosphatase treatment. The authors report loss of Lag1 phosphorylation in the ypk1 deletion, but the plotted deletion comparison in Fig. 3B is for Lac1. |
| tsc10-study-combined | PMID:25279700; Fig. 6C, Results on specific activity and Methods on ceramide synthesis. | supports | With phytosphingosine and C18 acyl-CoA, the enzyme carrying S23E/S24E in both synthase subunits had higher activity than wild type or the joint alanine variant. The latter lacked the wild-type increase after myriocin exposure. Neither comparison isolates one subunit. |
| tsc10-study-chebi-58299 | RHEA:22642; RHEA:22642, rh:substrates / rh:contains1, http://rdf.rhea-db.org/Participant_22640_compound_3834 / rh:compound / rh:chebi. | supports | The balanced reduction consumes 3-oxosphinganine (CHEBI:58299) with coefficient one. |
| tsc10-study-chebi-57783 | RHEA:22642; RHEA:22642, rh:substrates / rh:contains1, http://rdf.rhea-db.org/Participant_22640_compound_3438 / rh:compound / rh:chebi. | supports | The balanced reduction consumes NADPH (CHEBI:57783) with coefficient one. |
| tsc10-study-chebi-15378 | RHEA:22642; RHEA:22642, rh:substrates / rh:contains1, http://rdf.rhea-db.org/Participant_22640_compound_3249 / rh:compound / rh:chebi. | supports | The balanced reduction consumes a hydron (CHEBI:15378) with coefficient one. |
| tsc10-study-chebi-57817 | RHEA:22642; RHEA:22642, rh:products / rh:contains1, http://rdf.rhea-db.org/Participant_22640_compound_4315 / rh:compound / rh:chebi. | supports | The balanced reduction produces sphinganine (CHEBI:57817) with coefficient one. |
| tsc10-study-chebi-58349 | RHEA:22642; RHEA:22642, rh:products / rh:contains1, http://rdf.rhea-db.org/Participant_22640_compound_5188 / rh:compound / rh:chebi. | supports | The balanced reduction produces oxidized NADP (CHEBI:58349) with coefficient one. |
| tsc10-check-deoxy | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a04c/6210917/38b0229a14bf/2126fig1.jpg; PMID 30154231, Fig. 1A–G, structures and grouped bars. | context_only | The first three panels resolve deoxy bases. The three strain comparisons show higher alanine in defined medium. The bars for the corresponding hydroxylated and deoxy bases require separate chemical assignments. |
| tsc10-check-medium | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a04c/6210917/d83ba7294122/2126fig2.jpg; PMID 30154231, Fig. 2A–F, legend and bars. | context_only | In panel A the DHS bar rises in cells lacking Tsc3. In panel E the deletion strain carrying the vector lies below the wild type with vector. In both comparisons the 3KDS pool rises and the PHS pool falls. Panels D and F show reversal after complementation. |
| tsc10-check-tracers | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a04c/6210917/d6095e609958/2126fig3.jpg; PMID 30154231, Fig. 3A–D, product structures and time axes. | context_only | The D2 label from serine appears in 3KDS. Alanine supplies the D3 label in a separate deoxy product. The panels use different time and abundance scales. The mutant signal at the baseline in panel D cannot establish absence of synthesis. |
| tsc10-check-rates | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a04c/6210917/de0f33be0104/2126fig4.jpg; PMID 30154231, Fig. 4A and B, labels, ordinate ranges and tests. | context_only | The curves use different ordinate ranges and the axes give rates per mg of microsomes. The caption also uses per microgram in its description of velocity. The within-preparation tests do not supply a formal interaction test between genotypes. |
| tsc10-check-chain | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a04c/6210917/41881a7d9315/2126fig5.jpg; PMID 30154231, Fig. 5A–E, chain annotations. | context_only | Panel B follows d18:0/26:0 dihydroceramide. Panel C follows d17:0/26:0 after supplying a shorter base. The PHC panels also print the d prefix. This does not establish a hydroxylation pattern or the configuration at the acyl C2 position. |
| tsc10-check-labeling | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a04c/6210917/12bfb5ba3389/2126fig6.jpg; PMID 30154231, Fig. 6A–E, axes and genotype key. | context_only | The dihydroceramide response to TSC3 deletion persists in the ypk2 mutant and falls in the ypk1 mutant. Panel D labels PHC where the caption says PHS. In panel E, the double mutant accumulates more serine label in the ketobase than wild type and less than the tsc3 single mutant. |
| tsc10-check-ypk1 | UniProtKB:P12688; $.genes[0] and $.sequence.value, sequence version 2, one-based position 424. | context_only | The YPK1 reference sequence has leucine at 424. The sequence check confirms residue numbering. It cannot establish modification or occupancy in an experimental preparation. |
| tsc10-check-orm1 | UniProtKB:P53224; $.genes[0] and $.sequence.value, sequence version 1, one-based position 51–53. | context_only | The ORM1 reference sequence has three serines at 51–53. The sequence check confirms residue numbering. It cannot establish modification or occupancy in an experimental preparation. |
| tsc10-check-lac1 | UniProtKB:P28496; $.genes[0] and $.sequence.value, sequence version 2, one-based position 23–24. | context_only | The LAC1 reference sequence has two serines at 23–24. The sequence check confirms residue numbering. It cannot establish modification or occupancy in an experimental preparation. |
| tsc10-check-lag1 | UniProtKB:P38703; $.genes[0] and $.sequence.value, sequence version 1, one-based position 23–24. | context_only | The LAG1 reference sequence has two serines at 23–24. The sequence check confirms residue numbering. It cannot establish modification or occupancy in an experimental preparation. |
| tsc10-check-lcb2 | UniProtKB:P40970; $.genes[0] and $.sequence.value, sequence version 1, one-based position 366. | context_only | The LCB2 reference sequence has lysine at 366. The sequence check confirms residue numbering. It cannot establish modification or occupancy in an experimental preparation. |
| tsc10-check-assembly | PMID:37794019; JATS paragraph Par9, preparation and residual activity. | context_only | The internally tagged Lcb1 preparation also included Orm1 carrying alanine at all three kinase sites. The purified preparation retained measurable transferase activity. This distinguishes altered phosphorylation from a completely inactive enzyme. |
| tsc10-check-joint | PMID:25279700; Fig. 6C legend, corresponding Results and ceramide synthase methods. | context_only | The legend identifies HA-Lac1 and FLAG-Lag1 where the Results describe both as FLAG-tagged. Methods specify recovery via tagged Lag1. The C18 acyl donor and joint substitutions preclude a rate assignment to a single enzyme acting on C26 acyl-CoA. |
| tsc10-check-direction | RHEA:22642; Family 22640, direction table row 22640 and RDF sides 22640_R and 22640_L. | context_only | The reductive member consumes a ketobase, NADPH and a proton and produces sphinganine and oxidized NADP. All five coefficients are one. The original inverse-direction citations still describe the same reaction read in reverse. |
| ypc1-direction-compound | CHEBI:44485 https://www.ebi.ac.uk/chebi/CHEBI:44485; ChEBI public compound 44485, chebi_accession, ascii_name, is_released, secondary_ids and chemical_data. | supports | ChEBI identifies N-ethylmaleimide as CHEBI:44485. The released entry gives formula C6H7NO2 and charge zero. CHEBI:7269 and CHEBI:44483 are secondary identifiers. |
| ypc1-direction-identity | UniProtKB:P38298 https://rest.uniprot.org/uniprotkb/P38298.json; P38298, organism.taxonId, SGD cross-reference and sequence.value, one-based positions. | supports | The 316-residue yeast Ypc1 sequence has cysteines at positions 27, 107, 115, 219 and 271. P38298 links to SGD:S000000387. These positions describe the protein sequence before any vector residues are added. |
| ypc1-direction-tags | PMID:23445175 https://doi.org/10.1042/BJ20130085; Construction of strains and plasmids, paragraphs on pBF842 and pNAG3. Compare the Figure 2D and 4E legends. | context_only | The 7xHA construct has two additional linker cysteines. The authors transferred some alleles to a vector with a cysteine-free His6-V5 tag. Figure 4E specifies His6-V5. Figure 2D names the strains and the five positions in Ypc1 without specifying a tag. |
| ypc1-direction-rescue | PMID:23445175 https://doi.org/10.1042/BJ20130085; Author manuscript p. 16, Figure 2B, growth with and without FOA. Results on Cys27 and Cys219. | supports | C27A and C219A each failed to support rescue in the yeast complementation assay. The construct with glycine at 107, 115 and 271 retained both Cys27 and Cys219 and supported growth. |
| ypc1-direction-reverse | PMID:23445175 https://doi.org/10.1042/BJ20130085; Figure 2C on manuscript p. 16, allele key in B and legend for C. | supports | In microsomes the labeled N-palmitoylphytosphingosine product accounted for about 11% of lane counts with wild-type Ypc1 and 18% with CGGCG. The two variants retaining only Cys27 or only Cys219 gave signals near baseline. These are graphical estimates from two independent assays in duplicate. |
| ypc1-direction-nem | PMID:23445175 https://doi.org/10.1042/BJ20130085; Author manuscript p. 16, Figure 2D, first pair of bars and legend. Results on reverse activity. | supports | N-ethylmaleimide pretreatment reduced labeled palmitate incorporation into phytosphingosine from about 11% of lane counts to near background in FBY8203 microsomes carrying the wild-type YPC1 allele. The authors report three independent assays in duplicate. |
| ypc1-direction-retained | PMID:23445175 https://doi.org/10.1042/BJ20130085; Author manuscript p. 16, Figure 2B and D, second pair of bars in D and caption. | supports | With only Cys27 and Cys219 retained among the five native cysteines, FBY8204 microsomes gave about 18% incorporation in the control and 16% after N-ethylmaleimide. These are estimates from the plotted means. The authors describe this variant as resistant. |
| ypc1-direction-redox | PMID:23445175 https://doi.org/10.1042/BJ20130085; Author manuscript p. 18, Figure 4E, lanes 1–8. Results on the proposed disulfide between Cys27 and Cys219. | supports | The His6-V5 construct retaining only Cys27 and Cys219 showed a mobility shift with PEG-maleimide after reduction. The authors infer a disulfide between these residues. This experiment used a different reagent from the activity assay. |
| ypc1-direction-species | DOI:10.1128/EC.00117-15 https://www.ebi.ac.uk/biostudies/files/S-EPMC4664882/EC.00117-15_zek999094496so1.pdf; PDF p. 8, Figure S2A and B, treated pairs, colors and normalization. | supports | With aureobasidin A, the PHS-C26OH band accounted for about 10% of labeled lipid with vector and 5.6% with YPC1. With doxycycline the values were about 8.7% and 4.2%. The nonhydroxylated PHS-C26 bars remained near 8% in both doxycycline samples. These estimates come from one of three labeling experiments. |
| ypc1-direction-hosts | DOI:10.1128/EC.00117-15 https://www.ebi.ac.uk/biostudies/files/S-EPMC4664882/EC.00117-15_zek999094496so1.pdf; Tables S1 and S2, tetAUR1.URA3 and tetAUR1.YPC1, pNP302 and pYPC1-URA3. Figure S2A. | supports | The vector comparator in the labeling experiment carried pNP302, which encodes cytosolic GFP. YPC1 replaced GFP in pYPC1-URA3. These constitutive constructs differ from the GAL1 alleles used in the growth test. |
| ypc1-direction-control | DOI:10.1128/EC.00117-15 https://www.ebi.ac.uk/biostudies/files/S-EPMC4664882/EC.00117-15_zek999094496so1.pdf; Figure S1 on PDF p. 7, free C26:0;0 in the double and triple mutants, and legend. | context_only | Free nonhydroxylated C26 acid increased after aureobasidin A even in cells lacking Ypc1 and Ydc1. Additional loss of Sur2 or Dpl1 did not eliminate the increase. The bars show means of two technical repeats from one experiment. |
| ypc1-direction-scs7 | PMID:26432633 https://doi.org/10.1128/EC.00117-15; Printed p. 1205, Figure 2B, asterisk and Results spanning the two columns. | supports | The authors report a small free monohydroxylated C26 signal in treated wild-type cells. They could not detect it in treated cells lacking Scs7. The mutant measurement is described in the text and is absent from panel B. |
| ypc1-direction-pool | PMID:26432633 https://doi.org/10.1128/EC.00117-15; Discussion of free C24 and C26 hydroxy acids as indicators of ceramide turnover. | context_only | The authors allow for reuse of hydroxy acids in reverse ceramidase reactions, activation for acyl-CoA-dependent synthesis or degradation. These alternatives prevent quantitative estimation of turnover from the free acid pools. |
| ypc1-direction-construct | DOI:10.1128/EC.00117-15 https://www.ebi.ac.uk/biostudies/files/S-EPMC4664882/EC.00117-15_zek999094496so1.pdf; Tables S1 and S2, tetAUR1.GAL-YPC1 variants, pBF842, pBF847 and pBF843. | context_only | The induced comparison used pBF842 for tagged Ypc1. Among the five native cysteines, pBF847 retained only Cys219 and pBF843 retained only Cys27. These are different constructs from a single C27F substitution. |
| ypc1-direction-expression | PMID:26432633 https://doi.org/10.1128/EC.00117-15; Figure 4A and B on printed p. 1207, immunoblot and growth comparison. Results on pp. 1205–1206. | context_only | The two inactive variants gave visible bands after induction. Neither reproduced the wild-type growth effects during inhibition or repression of IPC synthesis. This comparison measured cellular responses and protein expression. |
| ypc1-direction-cerebrin-711 | PMID:13115360 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/8186/1269385/e6caedfd793a/biochemj01091-0180.png; PMID 13115360, p. 711, start of the second article, introduction and Experimental. | context_only | Chibnall and colleagues examined the hydroxy acid fraction of yeast cerebrin. The page begins with the end of the preceding paper on phrenosinic acid. Its conclusions concern a different preparation. |
| ypc1-direction-cerebrin-712 | PMID:13115360 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/8186/1269385/f2bb10400e94/biochemj01091-0181.png; PMID 13115360, p. 712, Table 1 and discussion of fractions 2 to 5. | context_only | The measured crystal spacings and melting points concern the acids obtained after oxidation. The predominance of C25 over C23 products underlies the inference about the original C26 and C24 hydroxy acids. |
| ypc1-direction-cerebrin-713 | PMID:13115360 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/8186/1269385/600556099d75/biochemj01091-0182.png; PMID 13115360, p. 713, fractions A and B. | context_only | Fraction A showed positive optical rotation in pyridine. Both fractions supported a predominantly C26 hydroxy acid mixture. Optical activity in a mixture does not identify the absolute configuration of each constituent. |
| ypc1-direction-cerebrin-714 | PMID:13115360 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/8186/1269385/a71d351f82ba/biochemj01091-0183.png; PMID 13115360, p. 714, summary items 4 and 5 and acknowledgment. | context_only | The authors estimated at most 10% alpha-hydroxy C24 acid with the predominant C26 acid. Reindel provided the samples. The paper does not identify a strain or a yeast enzyme responsible for release of the acids. |
| ypc1-direction-hrcak-246833 | Hrčak:246833 https://hrcak.srce.hr/en/file/358454; Proštenik, Croatica Chemica Acta 28, pp. 287–289, Table I and Experimental. Hrčak 246833. | context_only | Proštenik assigned the D configuration by comparing changes in molecular rotation for derivatives of a yeast hydroxy acid. The paper acknowledged possible C24 material in the C26 preparation. This historical assignment does not establish the configuration of a particular substrate in a genetically defined yeast strain. |
| ypc1-direction-PMID-4351782 | PMID:4351782 https://pubmed.ncbi.nlm.nih.gov/4351782/; Europe PMC indexed abstract for PMID 4351782, description of the polar esters. | context_only | This analysis of baker’s yeast cerebrin phosphate concerns 2,3-dihydroxy acids. Its erythro assignment cannot specify the monohydroxylated C26 substrate proposed for Ypc1 and Ydc1. |
| cer-delivery-svid | UniProtKB:Q05515 https://www.uniprot.org/uniprotkb/Q05515/entry; Q05515, genes[0], organism, sequence and uniProtKBCrossReferences[17,29,35,38]. | supports | SVF1, also called SGI1, is YDR346C in S288C. The 481-residue protein maps to SGD S000002754. Its annotations distinguish direct evidence for ceramide binding and cis-Golgi localization from mutant evidence for transport. |
| cer-delivery-nvid | UniProtKB:Q06833 https://www.uniprot.org/uniprotkb/Q06833/entry; Q06833, genes[0], organism, sequence and uniProtKBCrossReferences[18,32,38]. | supports | The S288C NVJ2 gene YPR091C encodes a 770-residue protein linked to SGD S000006295. The transport annotation cites a mutant phenotype. Residues 340 and 472 are leucine and isoleucine. |
| cer-delivery-cer | CHEBI:17761 https://www.ebi.ac.uk/chebi/CHEBI:17761; ChEBI 17761, name and definition. | supports | The class comprises sphingoid bases with an amide-linked fatty acid. A C2 hydroxyl group is common. The class name alone assigns neither the acyl chain nor its stereochemistry. |
| cer-delivery-proc | GO:0035621 https://www.ebi.ac.uk/QuickGO/term/GO:0035621; QuickGO GO:0035621, results[0], aspect and definition. | supports | This biological process describes movement of ceramide from the endoplasmic reticulum to the Golgi. The definition does not specify the protein responsible. |
| cer-delivery-bind | GO:0097001 https://www.ebi.ac.uk/QuickGO/term/GO:0097001; QuickGO GO:0097001, results[0], aspect and definition. | supports | The molecular function denotes binding of a ceramide. It makes no claim about release at an acceptor membrane. |
| cer-delivery-move | GO:0120017 https://www.ebi.ac.uk/QuickGO/term/GO:0120017; QuickGO GO:0120017, results[0], definition and synonyms. | supports | This activity removes ceramide from a donor, shields it in a hydrophobic pocket during transit through water and delivers it to an acceptor. These requirements go beyond binding or tethering. |
| cer-delivery-cis | GO:0005801 https://www.ebi.ac.uk/QuickGO/term/GO:0005801; QuickGO GO:0005801, results[0], aspect and definition. | supports | The cis-Golgi network comprises tubular and cisternal structures on the side of the Golgi adjacent to the ER. |
| cer-delivery-local | PMID:36897280 https://pmc.ncbi.nlm.nih.gov/articles/PMC10038888/; Figure 2a–b, Mnn9, Sec7, HDEL and Vps4 comparisons and time series. | supports | C-terminal Svf1-GFP puncta coincided with the early Golgi marker Mnn9. The authors distinguished these puncta from the Sec7, HDEL and Vps4 signals and also observed diffuse cytosolic fluorescence. |
| cer-delivery-vectors | DOI:10.1083/jcb.202109162 https://pmc-oa-opendata.s3.amazonaws.com/PMC10038888.1/JCB_202109162_TableS3.docx; Table S3, plasmids FFP550, FFP551, FFP552 and FFP580. | supports | The GAL1 constructs encode Svf1 with a C-terminal triple FLAG tag. The series includes the unaltered coding sequence and G7A/G8A, V12D and H273A/H274A variants. |
| cer-delivery-gfp | DOI:10.1083/jcb.202109162 https://pmc-oa-opendata.s3.amazonaws.com/PMC10038888.1/JCB_202109162_TableS3.docx; Table S3, FFP294, FFP295 and FFP579. | supports | The pRS405 constructs encode C-terminal GFP fusions of Svf1 and the V12D and H273A/H274A variants. The lipid purification plasmids use a different tag. |
| cer-delivery-bound | PMID:36897280 https://pmc.ncbi.nlm.nih.gov/articles/PMC10038888/; Figure 7d and Results on ceramide binding, detergent-free purification and targeted lipidomics. | supports | Ceramide 44:0;4 co-purified with overexpressed Svf1-FLAG from yeast. The bars for wild type, V12D and G7A/G8A are around 11 to 13 pmol per microgram of protein. H273A/H274A retained about 2. The legend specifies four independent samples. |
| cer-delivery-cap | PMID:36897280 https://pmc.ncbi.nlm.nih.gov/articles/PMC10038888/; Figure 7d–h, phosphatidylcholine control and Mnn9 images. | supports | H273A/H274A also reduced recovery of PC 16:0/18:1. The GFP-tagged double mutant lost the punctate Mnn9 overlap seen with the wild-type fusion. Effects of this variant extend beyond ceramide binding. |
| cer-delivery-model | PMID:36897280 https://pmc.ncbi.nlm.nih.gov/articles/PMC10038888/; Figure 7a–d and Methods on molecular docking, lipid structures. | context_only | The docking input specifies a phytosphingoid base with 18 carbons and a hydroxylated C26 acyl chain. The binding panel reports the sum composition 44:0;4. The modeled pose cannot identify the acyl stereocenter in the recovered lipid. |
| cer-delivery-pools | PMID:36897280 https://pmc.ncbi.nlm.nih.gov/articles/PMC10038888/; Figure 6a–c, WT, svf1Δ and sur2Δ comparison. | supports | Loss of SVF1 increased the mean ceramide 44:0;4 signal and lowered IPC and MIPC 44:0;4 relative to wild type. The figure reports ceramide per unit protein and complex lipids as peak areas. These quantities do not give a stoichiometric yield. |
| cer-delivery-sec | PMID:36897280 https://pmc.ncbi.nlm.nih.gov/articles/PMC10038888/; Figure 6d–g, restrictive temperature, and Results on the sec12 comparison. | context_only | Both IPC signals were lower in the sec12 mutant than in wild type. In panel g, MIPC 44:0;4 rose above wild type in the sec12 single mutant, despite the general statement of depletion. The double mutant had less of this lipid than sec12 alone. |
| cer-delivery-pair | PMID:36897280 https://pmc.ncbi.nlm.nih.gov/articles/PMC10038888/; Figure 6h–k, first four bars of each panel. | supports | Combining the SVF1 and NVJ2 deletions reduced IPC 44:0;3 relative to either deletion alone. For IPC 44:0;4 the double mutant was close to nvj2Δ. The effects differ between lipid species. |
| cer-delivery-trace | PMID:36897280 https://pmc.ncbi.nlm.nih.gov/articles/PMC10038888/; Figure 6l–n, IPC, PS and PI panels, 90 minutes after tracer addition. | supports | Less label from serine and inositol appeared together in IPC 44:0;4 in the deletion and V12D strains than with wild-type Svf1-GFP. The authors found no corresponding differences in serine labeling of PS or inositol labeling of PI. |
| cer-delivery-choice | PMID:36897280 https://pmc.ncbi.nlm.nih.gov/articles/PMC10038888/; Discussion, paragraph describing Figure 8 and the alternative sensing model. | context_only | The authors favor transfer through Svf1 from the ER to the cis-Golgi. They also consider ceramide sensing followed by regulation of Aur1. The proposed destination of Svf1 differs from the medial Golgi localization of Aur1. |
| cer-delivery-vesicle | PMID:36897280 https://pmc.ncbi.nlm.nih.gov/articles/PMC10038888/; Results on Figure 6h–k and Figure S5a–d. | supports | Loss of Svf1 had no detectable effect on the ceramide content of COPII vesicles generated in vitro. The authors propose a parallel route. The measurement does not rule out vesicular transport in cells. |
| cer-delivery-lysate | PMID:28011845 https://pmc.ncbi.nlm.nih.gov/articles/PMC5223604/; Figure 1H–I and Results on the lysate assay, including the Figure S1E control. | supports | After two hours with labeled dihydrosphingosine, lysates overexpressing Nvj2 formed about twice as much labeled IPC as wild type. Deletion lysates produced about 70% of wild type. The authors checked for differences in ceramide production. |
| cer-delivery-soluble | PMID:28011845 https://pmc.ncbi.nlm.nih.gov/articles/PMC5223604/; Figure 1J, MBP control and soluble Nvj2 additions, and adjoining Results. | supports | The purified fusion lacked the first 105 Nvj2 residues. Adding 100 and 500 pmol of the MBP fusion progressively increased IPC labeling in both wild-type and nvj2Δ lysates. MBP alone did not reproduce the increase. |
| cer-delivery-mutants | PMID:28011845 https://pmc.ncbi.nlm.nih.gov/articles/PMC5223604/; Figure 2B–D, osh234Δ cells and wild-type lysates. | supports | Neither L340A/I472A nor L340D/I472D reproduced the increase in the IPC to ceramide ratio seen with intact NVJ2 in osh234Δ cells. Panel D compares the soluble protein with the acidic double mutant using labeled IPC in lysates. |
| cer-delivery-plasmids | DOI:10.1083/jcb.201606059 https://pmc-oa-opendata.s3.amazonaws.com/PMC5223604.1/JCB_201606059_sm.pdf; Table S2, LKE340, LKE342, pAT836 and LKE345. | supports | The two full-length double mutants use the NVJ2 promoter. The soluble wild-type and L340D/I472D constructs have an MBP tag, nine histidines and a deletion of the transmembrane region. |
| cer-delivery-contacts | PMID:28011845 https://pmc.ncbi.nlm.nih.gov/articles/PMC5223604/; Figure 3A–C and Results on redistribution of Nvj2-GFP. | supports | After ER stress, the fraction of Nvj2-GFP puncta coinciding with Aur1-mKate rose from roughly 5% to about 70%. The authors interpret the change as movement within the ER to contact sites. Overlap alone cannot place Nvj2 in the Golgi membrane. |
| cer-delivery-tether | PMID:28011845 https://pmc.ncbi.nlm.nih.gov/articles/PMC5223604/; Figure 6C–E and Discussion on the function of the SMP domain. | supports | An artificial ER–Golgi tether partly rescued conversion in secretion mutants and increased IPC formation in lysates. The authors consider tethering as an explanation for Nvj2 function. They leave direct lipid carriage open. |
| cer-delivery-order | PMID:11733544 https://pmc.ncbi.nlm.nih.gov/articles/PMC2150913/; Figure 4C and Results introducing the two-stage assay in Figure 5. | supports | Combining fractions enriched in ER and Golgi supported efficient conversion of ceramide to IPC. The two-stage experiment first formed labeled ceramide in ER-enriched membranes and then washed the donors before adding acceptor membranes. |
| cer-delivery-acceptor | PMID:11733544 https://pmc.ncbi.nlm.nih.gov/articles/PMC2150913/; Figure 5A–B and Methods, strains RH5247 and RH5255. | supports | With aureobasidin A present, acceptors from resistant RH5255 supported labeled IPC production. Sensitive RH5247 acceptors failed to do so. Fumonisin B1 limited further ceramide synthesis during the transfer stage. |
| cer-delivery-energy | PMID:11733544 https://pmc.ncbi.nlm.nih.gov/articles/PMC2150913/; Figure 5B–C and Table I, cytosol, ATP depletion and detergent controls. | supports | Labeled IPC still formed when ATP was depleted during the second stage. Omitting cytosol impaired conversion. Detergent largely bypassed the cytosol requirement. The initial synthesis of the donor lipid used a separate energy supply. |
| cer-delivery-parallel | PMID:11733544 https://pmc.ncbi.nlm.nih.gov/articles/PMC2150913/; Figure 6 and adjoining Results, sec18 extracts and wild-type controls. | supports | The temperature shift reduced synthesis in both preparations. The mutant extracts showed no additional specific loss in this assay, consistent with a transfer route independent of normal vesicle delivery. |
| cer-delivery-competition | PMID:11733544 https://pmc.ncbi.nlm.nih.gov/articles/PMC2150913/; Figure 5E, RH5247 microsomes and D273-10B mitochondria as competitors. | supports | Increasing the amount of sensitive microsomal competitor lowered the conversion signal. The mitochondrial competitor had little effect. This favors selective delivery but does not identify an individual transfer protein. |
| cer-delivery-s2 | PMID:36897280 https://pmc-oa-opendata.s3.amazonaws.com/PMC10038888.1/JCB_202109162_Fig2.jpg; Figure 2a–b, marker labels and intensity profiles. | context_only | Svf1-GFP and Mnn9-mKate peaks coincide in panel a. Sec7, HDEL and Vps4 lack that pattern. The time series in b labels the red marker Mnn9-3xmCherry. The text refers to mKate. |
| cer-delivery-s6 | PMID:36897280 https://pmc-oa-opendata.s3.amazonaws.com/PMC10038888.1/JCB_202109162_Fig6.jpg; Figure 6g and l–n, MIPC peak area and tracer panels. | context_only | In g the sec12 single mutant gives a mean MIPC 44:0;4 area around 37 million versus 15 million in wild type. The double mutant falls below sec12. At 90 minutes, wild-type Svf1-GFP gives greater dual labeling of IPC than V12D or the deletion, with comparable precursor controls. |
| cer-delivery-s7 | PMID:36897280 https://pmc-oa-opendata.s3.amazonaws.com/PMC10038888.1/JCB_202109162_Fig7.jpg; Figure 7d, e and g, recovered lipids and localization. | context_only | The approximate ceramide amounts in pmol per microgram are 12.5 for wild type, 12 for V12D, 11 for G7A/G8A and 2 for H273A/H274A. The latter also shows altered phosphatidylcholine recovery and loss of localization to Mnn9 puncta. |
| cer-delivery-n1 | PMID:28011845 https://pmc-oa-opendata.s3.amazonaws.com/PMC5223604.1/JCB_201606059_Fig1.jpg; Figure 1H–J, lysate assays. | context_only | The panels normalize separately to wild type. Overexpression gives about 2.1 times the control in H and deletion about 0.67 in I. In J, addition of soluble MBP-Nvj2 increases the IPC signal relative to MBP. |
| cer-delivery-n2 | PMID:28011845 https://pmc-oa-opendata.s3.amazonaws.com/PMC5223604.1/JCB_201606059_Fig2.jpg; Figure 2C–D, mutant comparison and fusion labels. | context_only | The alanine and aspartate double mutants in C fail to reproduce the elevated ratio of full-length wild type. The acidic fusion label in D is abbreviated. Table S2 gives the deletion and tags of the soluble LKE345 construct. |
| cer-delivery-n3 | PMID:28011845 https://pmc-oa-opendata.s3.amazonaws.com/PMC5223604.1/JCB_201606059_Fig3.jpg; Figure 3B–C, puncta and junction measurements. | context_only | The fraction of Nvj2 puncta overlapping Aur1 rises from about 5% to 70% with DTT treatment in B. Panel C measures the fraction away from the nucleus–vacuole junction. The two denominators differ. |
| cer-delivery-f5 | PMID:11733544 https://pmc-oa-opendata.s3.amazonaws.com/PMC2150913.1/0105033f5.jpg; Figure 5B and E, resistant acceptors and competing membranes. | context_only | In B only resistant RH5255 acceptors among the two strains support IPC formation under aureobasidin A. In E competing sensitive microsomes inhibit the signal much more strongly than mitochondria. |
| cer-delivery-strains | DOI:10.1083/jcb.202109162 https://pmc-oa-opendata.s3.amazonaws.com/PMC10038888.1/JCB_202109162_TableS2.docx; Table S2, rows FFY1552, FFY2672, RSY263 and FFY2247. | context_only | FFY1552 pairs MNN9-3xmCherry with SVF1-GFP. FFY2672 lists MNN9-mKate, SEC63-Halo and plasmid SVF1-GFP. RSY263 carries sec12ts-4 and FFY2247 has the V12D variant. The strain list precludes assigning one construct to all panels. |
| cer-pools-ipc | CHEBI:60245 https://www.ebi.ac.uk/chebi/backend/api/public/compound/60245/; #/chebi_accession, #/name and #/definition | supports | Inositol and ceramide are joined through a phosphodiester. The lipid chains can vary within the IPC class. |
| cer-pools-mipc | CHEBI:25168 https://www.ebi.ac.uk/chebi/backend/api/public/compound/25168/; #/chebi_accession, #/name and #/definition | supports | MIPC carries a mannose and inositol phosphate head group. Members can differ in sphingoid base and fatty acid. |
| cer-pools-acid | CHEBI:10283 https://www.ebi.ac.uk/chebi/backend/api/public/compound/10283/; #/chebi_accession, #/name and #/definition | supports | The class places a hydroxyl at carbon 2 of the fatty acid. It does not specify the length of the chain or the configuration of that center. |
| cer-pools-lag | UniProtKB:P38703 https://rest.uniprot.org/uniprotkb/P38703.json; #/genes/0, #/organism/taxonId and #/uniProtKBCrossReferences/30 | supports | S288C LAG1 at YHL003C encodes P38703 and maps to SGD S000000995. |
| cer-pools-ydc | UniProtKB:Q02896 https://rest.uniprot.org/uniprotkb/Q02896.json; #/genes/0, #/organism/taxonId and #/uniProtKBCrossReferences/22 | supports | The S288C YDC1 protein at YPL087W maps to SGD S000006008. |
| cer-pools-lagstrain | PMID:19210614 https://doi.org/10.1111/j.1365-2958.2009.06628.x; pp. 1524–1525, first Results section and Figure 2 legend, and p. 1534, Table 2 | supports | The YPK9 derivative 2Δ.LAG1 lacks chromosomal LAG1 and LAC1 and carries GAL1-controlled LAG1 on pBM150-LAG1. Glucose depleted Lag1. The authors also compared parental YPK9 on glucose and galactose. |
| cer-pools-dep | PMID:19210614 https://doi.org/10.1111/j.1365-2958.2009.06628.x; pp. 1524–1525, Figure 2, lanes 5–8 after mild base treatment and lanes 1–4 before treatment | supports | The usual IPC and MIPC bands labeled from inositol disappeared after Lag1 depletion in the lac1 deletion background. Both carbon sources gave these bands in YPK9. Total incorporation into lipids persisted and an unidentified base-resistant band remained. |
| cer-pools-ydcstrain | PMID:19210614 https://doi.org/10.1111/j.1365-2958.2009.06628.x; p. 1534, Table 2, 2Δ.YDC1, 3Δ.YDC1 and 1Δ.YPC1 | supports | The YPK9 lag1Δ lac1Δ derivative 2Δ.YDC1 overexpressed YDC1 from pJJ26. FBY1220 also lacked SUR2. The YPC1 overexpression control retained LAC1 and lacked LAG1, so it cannot isolate a difference between the two ceramidases. |
| cer-pools-trace | PMID:19210614 https://doi.org/10.1111/j.1365-2958.2009.06628.x; p. 1525, Figure 3A–B and Results on labeling with inositol and dihydrosphingosine | supports | In 2Δ.YDC1, labeled inositol appeared in base-resistant bands comigrating with IPCs. Labeled dihydrosphingosine gave products less hydrophobic than the main hydroxylated C26 phytoceramide in YPK9. The authors did not establish their structures by chromatography alone. |
| cer-pools-del | PMID:19210614 https://doi.org/10.1111/j.1365-2958.2009.06628.x; pp. 1525–1526, Figure 3C, lanes 2, 4 and 6 and legend | supports | After base treatment, 44.4% of total labeled lipid remained in YPK9, 11.0% in 2Δ.YDC1 and 16.7% after additional SUR2 deletion. The main bands migrated similarly in the two derivatives. The percentages refer to the resistant fraction as a whole. |
| cer-pools-profile | PMID:19210614 https://doi.org/10.1111/j.1365-2958.2009.06628.x; pp. 1526–1527, Figure 4A and accompanying IPC analysis | supports | The IPC profile broadened from 42, 44 and 46 carbons in YPK9 to include 36, 38 and 40 in 2Δ.YDC1. Most IPCs in this derivative had two or three hydroxyls. Additional loss of SUR2 removed the minor IPC44-4 and IPC44-5 signals while leaving the main profile similar. |
| cer-pools-mass | PMID:19210614 https://doi.org/10.1111/j.1365-2958.2009.06628.x; p. 1526, Figure 4 legend and p. 1527, interpretation of the hydroxyl counts | context_only | The two numbers describe total carbons and hydroxyls in the ceramide moiety. Signals from lipids with dihydrosphingosine and phytosphingosine differ in ionization efficiency. With SUR2 absent, the authors attribute the third hydroxyl to the fatty acid. |
| cer-pools-select | PMID:19210614 https://doi.org/10.1111/j.1365-2958.2009.06628.x; p. 1527, Figure 4B interpretation and Table 1, and p. 1533, Discussion of Ydc1 | supports | The authors infer preferential use of dihydrosphingosine by Ydc1 even though 2Δ.YDC1 contained abundant free phytosphingosine. Shorter species prominent in the IPC profile contributed little to MIPC. The measurements describe pools downstream of ceramide synthesis. |
| cer-pools-drug | PMID:19210614 https://doi.org/10.1111/j.1365-2958.2009.06628.x; p. 1529, Figure 6, lower panel and legend, lanes 2–5 and 6–9 | supports | Aureobasidin A suppressed incorporation of labeled inositol into IPCs in both 2Δ.YDC1 and partially depleted 2Δ.LAG1. The paired comparisons cover two preculture media. A residual band near lyso-PI was sensitive to stronger deacylation. |
| cer-pools-lipids | PMID:19210614 https://doi.org/10.1111/j.1365-2958.2009.06628.x; p. 1530, Figure 7A–B and Results on the comparison with and without aureobasidin A | supports | Ceramide signals rose after treatment in YPK9 and 2Δ.YDC1. In the latter, untreated ceramides were below detection. The text also reports decreases in IPC of 3.4-fold in YPK9 and threefold in 2Δ.YDC1 without showing the underlying IPC measurements. |
| cer-pools-ion | PMID:19210614 https://doi.org/10.1111/j.1365-2958.2009.06628.x; p. 1530, Figure 7C, both strain pairs, and p. 1535, lipid analysis | supports | The m/z 411 signal assigned to monohydroxylated C26:0 was present in both untreated extracts and rose with aureobasidin A. The extracts underwent methanolic base treatment. Ion counts per unit of culture density cannot quantify the rate of amide cleavage. |
| cer-pools-hyp | PMID:19210614 https://doi.org/10.1111/j.1365-2958.2009.06628.x; pp. 1530 and 1534, interpretation of Figure 7C and Discussion of the ceramidases | context_only | The proposed origin of the hydroxy acid in sphingolipid breakdown depends on the assumption that Scs7 hydroxylates a lipid-bound chain. The authors discuss both Ypc1 and Ydc1. This comparison does not identify which enzyme produced the acid. |
| cer-pools-strain | DOI:10.1371/journal.pone.0145831.s001 https://doi.org/10.1371/journal.pone.0145831.s001; S1 File, pp. 1–2 and Table B, FBY7440 and FBY7471 on p. 5 | supports | FBY7440 derives from W303-1A and lacks LAC1, LAG1, YDC1 and YPC1. It carries SLC1-1 at TRP5. FBY7471 also lacks YJR116W and YPR114W. Neither strain tests either ceramidase alone. |
| cer-pools-residual | PMID:26752183 https://doi.org/10.1371/journal.pone.0145831; pp. 5–7, Figure 2A, Cer44:0;4 in the last two columns and the associated Results | context_only | The four- and six-deletion strains retained a small Cer44:0;4 signal. The reported range was 0.44–3.2% of wild type across ion modes. The summed composition does not specify the stereochemistry of the hydroxylated fatty acid. |
| cer-pools-short | PMID:26752183 https://doi.org/10.1371/journal.pone.0145831; pp. 6–7, Figure 2B–E, ceramide and IPC signals by total carbon count | context_only | Compared with wild type, both mutants had stronger IPC34 and IPC36 signals and much less IPC44. Shorter ceramides also persisted. The chromatograms do not determine the catalyst or the route by which the lipids formed. |
| cer-pools-sur | UniProtKB:P38992 https://rest.uniprot.org/uniprotkb/P38992.json; Reviewed P38992, genes[0], organism and SGD cross-reference. | supports | The S288C entry links SUR2 (YDR297W) to SGD S000002705. This identifies the reference protein and leaves the experimental construct separate. |
| cer-pools-aba | CHEBI:61739 https://www.ebi.ac.uk/chebi/CHEBI:61739; ChEBI 255, CHEBI:61739, label, definition and empirical formula. | supports | Aureobasidin A is a cyclic depsipeptide with formula C60H92N8O10. |
| cer-pools-cer | CHEBI:17761 https://www.ebi.ac.uk/chebi/CHEBI:17761; ChEBI 17761, name and definition. | supports | The class comprises sphingoid bases with an amide-linked fatty acid. A C2 hydroxyl group is common. The class name alone assigns neither the acyl chain nor its stereochemistry. |
| cer-pools-supplement | https://pmc.ncbi.nlm.nih.gov/articles/PMC4713442/; JATS article identifiers and supplementary-material element pone.0145831.s001. | context_only | The article identifies S1 File as pone.0145831.s001.pdf. The strain table and the main study describe the same experiment. |
| cer-pools-apex | PMID:26752183 https://doi.org/10.1371/journal.pone.0145831; Figure 2A, final two columns, peak labels for wild type, four deletions and six deletions. | context_only | The negative-mode peak labels are 135000, 611 and 595. The positive-mode labels are 575000, 8530 and 18600. Ratios to the corresponding wild type are about 0.45% and 0.44% in negative mode and 1.48% and 3.23% in positive mode. The chromatograms include wash traces. |
| cer-pools-notation | PMID:19210614 https://doi.org/10.1111/j.1365-2958.2009.06628.x; Figure 7A–B axes, legend and adjacent Results on p. 1530. | context_only | The figure labels the major species 44-0-4 and defines the order as carbon count, double bonds and hydroxyls. The text switches the last two numbers to 44-4-0. The interpretation here follows the axes and legend. The untreated mutant signal was below detection. |
| hu-pools-ypc | UniProtKB:P38298 https://rest.uniprot.org/uniprotkb/P38298.json; #/primaryAccession, #/genes/0, #/organism/taxonId and #/uniProtKBCrossReferences/21. | supports | The reviewed S288C entry P38298 identifies YPC1 at YBR183W and links SGD S000000387. |
| hu-pools-isoforms | PMID:23620586 https://pmc.ncbi.nlm.nih.gov/articles/PMC3682531/; PMC3682531, Plasmids (sec6), Fig. 2G and Fig. 6A–B, plasmid labels. | supports | The investigators cloned YPC1 and YDC1 from BY4741 DNA into separate multicopy YEp24 plasmids. Figure 2G compares both constructs with vector controls. The lipid measurements in Figure 6 compare only YPC1 with empty YEp24 in wild-type cells. |
| hu-pools-growth | PMID:23620586 https://pmc.ncbi.nlm.nih.gov/articles/PMC3682531/; PMC3682531, Fig. 2G, YEp24 control pairs on the two plates and Results (sec17) on overexpression. | context_only | The authors report increased hydroxyurea sensitivity with YPC1 overexpression and no effect on sensitivity with YDC1 overexpression. The growth comparison does not measure turnover of a particular phytoceramide. |
| hu-pools-ratio | PMID:23620586 https://pmc.ncbi.nlm.nih.gov/articles/PMC3682531/; PMC3682531, Lipid Determination (sec10), Statistics (sec12), Fig. 6A–B, axis labels and legend. | supports | For each transformant the bars compare hydroxyurea treatment at 20 hours with its own untreated control. The figure reports means from three independent experiments. These ratios do not give absolute lipid amounts across the two transformants. |
| hu-pools-c16 | PMID:23620586 https://pmc.ncbi.nlm.nih.gov/articles/PMC3682531/; PMC3682531, Fig. 6A–B, C16 bars on the fold scale at 20 hours. | supports | For C16 phytoceramide the treated-to-untreated ratio is above five in cells carrying YEp24 and below two in cells carrying YPC1. The graph reports phytoceramide species by fatty acyl chain and does not assign stereochemistry. |
| hu-pools-c26 | PMID:23620586 https://pmc.ncbi.nlm.nih.gov/articles/PMC3682531/; PMC3682531, Fig. 6A–B, C26 bars at 20 hours and Results (sec17) preceding Fig. 6. | supports | The C26 phytoceramide ratio exceeds five in the vector control. With extra YPC1 it lies between one and five. The authors describe the increases as abolished, but the plotted C26 response remains above one. C26:1 has a separate bar. |
| hu-pools-alpha | PMID:23620586 https://pmc.ncbi.nlm.nih.gov/articles/PMC3682531/; PMC3682531, Results (sec17), paragraph beginning “After 20 h of HU”, comparison with Figs. 4–6. | context_only | The authors distinguish phytoceramides from α-hydroxyphytoceramides and report no detectable change in the latter class. They give no separate value for a 2′R-hydroxy C26 substrate or its hydrolysis products. |
| hu-pools-isc | PMID:23620586 https://pmc.ncbi.nlm.nih.gov/articles/PMC3682531/; PMC3682531, Fig. 4C–D, C26 bars at 20 hours and Table 1, phytoceramides, C26 row. | supports | The whole-cell ratio of C26 phytoceramide with hydroxyurea to that without it exceeds five in wild type and falls below one in isc1Δ. Table 1 scores an increase only in wild type. The figure reports means of two independent experiments. |
| hu-pools-prep | PMID:23620586 https://pmc.ncbi.nlm.nih.gov/articles/PMC3682531/; PMC3682531, Strains and Media (sec5), Lipid Determination (sec10) and Fig. 4A–D. | supports | The study lists several yeast backgrounds and compares lipid extracts from cell pellets at 3 and 20 hours. Figure 4 labels the strains WT and isc1Δ without specifying a background for that pair. The measurements do not isolate mitochondria. |
| hu-pools-chem26 | CHEBI:52980 https://www.ebi.ac.uk/chebi/CHEBI:52980; ChEBI 255, #/entries/CHEBI:52980 statements for IUPAC name and chemrof:generalized_empirical_formula. | supports | The C44H89NO4 molecule is a hexacosanamide of a (2S,3S,4R) trihydroxy C18 base. Its C26 acyl chain has no hydroxy group. |
| hu-pools-F1 | PMID:23620586 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c946/3682531/cf9e75f3717b/zbc0281352050001.jpg; Figure 1B and its legend compared with the Plasmids section. | context_only | Sphingomyelin assay and growth panels. Image G163A, legend G167A and plasmids D163A disagree. Exclude variant attribution. |
| hu-pools-F2 | PMID:23620586 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c946/3682531/1687c6e06c95/zbc0281352050002.jpg; Figure 2G, two control groups and the corresponding Results. | context_only | Growth on hydroxyurea is reduced for YPC1 relative to its YEp24 control. The authors report no sensitivity effect for YDC1. |
| hu-pools-F4 | PMID:23620586 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c946/3682531/c2081b901c01/zbc0281352050004.jpg; Figure 4C–D, C26 bars, 20 h. Compare Table 1. | supports | C26 treated/control after 20 h, WT above five, isc1 deletion below one. Two independent experiments. Table 1 phytoceramide row C26 agrees. |
| hu-pools-F6 | PMID:23620586 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c946/3682531/008fefef31c2/zbc0281352050006.jpg; Figure 6A–B, C16 and C26 bars and denominators printed below each panel. | supports | C16 treated/control above five with YEp24 and near two with YPC1. C26 above five with YEp24 and between one and five with YPC1. Both groups at 20 h. Means of three independent experiments. No absolute cross-group ratios or significance inferred. |
| hu-pools-model | DOI:10.1371/journal.pone.0146839 https://doi.org/10.1371/journal.pone.0146839; Introduction, hydroxyurea tolerance and citation 9, and reference list entry 9. | context_only | The model paper attributes decreased tolerance to YDC1 overexpression and cites the 2013 experiment. Its source reports the sensitivity effect for YPC1 instead. Figure 6 in that source contains no YDC1 series. |
| ypc-competition-gene | UniProtKB:P38298 https://rest.uniprot.org/uniprotkb/P38298.json; Reviewed entry v172, genes[0] and SGD cross-reference. | supports | The S288C YPC1 gene at YBR183W maps to SGD S000000387. |
| ypc-competition-one | DOI:10.1111/1567-1364.12169 https://sonar.ch/documents/303711/files/con_sym_sm2.pdf; Tables S1 and S2, pp. 7–8, 1Δ.YPC1 and pPK183. | supports | The microsome strain 1Δ.YPC1 carries lag1Δ::TRP1 in YPK9 and retains LAC1. The 2µ plasmid pPK183 carries YPC1 with its own promoter and the LEU2 marker. |
| ypc-competition-two | DOI:10.1111/1567-1364.12169 https://sonar.ch/documents/303711/files/con_sym_sm2.pdf; Tables S1 and S2, pp. 7–8, YPK9, 2Δ.YPC1 and pPK183. | supports | The whole-cell strain 2Δ.YPC1 carries lag1Δ::TRP1 and lac1Δ::URA3 in YPK9. It carries YPC1 under its endogenous promoter on the 2µ plasmid pPK183. |
| ypc-competition-tracer | PMID:24866405 https://pubmed.ncbi.nlm.nih.gov/24866405/; Figure 5c and legend, manuscript p. 8, microsomal reaction and TLC readout. | supports | The authors added 0.3 nmol of tritiated palmitate and 5 nmol of phytosphingosine to Triton X-100 extracts of 1Δ.YPC1 microsomes. Without added competitor the C16 phytoceramide band contained 8% of the radioactivity in the lane. |
| ypc-competition-compare | PMID:24866405 https://pubmed.ncbi.nlm.nih.gov/24866405/; Figure 5c, p. 8, fourth bar of the C16:0 and C26:0 groups. | supports | With 30 nmol of unlabeled palmitate, the labeled product fell to about 3% of its value without competitor. With the same amount of C26:0 it remained near 100%. These are estimates from the logarithmic plot of relative incorporation. |
| ypc-competition-hydroxy | DOI:10.1111/1567-1364.12169 https://sonar.ch/documents/303711/files/con_sym_sm2.pdf; Figure S5a, con_sym_sm.pdf p. 5, C16:0 and C16:0 OH groups. Legend in con_sym_sm2.pdf p. 4, lines 116–118. | supports | At 30 nmol, α-hydroxy C16 left roughly one third of the control palmitate signal. Unmodified C16 left about 3%. The plot repeats the C16 comparison from Figure 5c. It does not show a hydroxylated C26 competitor or identify a product derived from the unlabeled acid. |
| ypc-competition-bases | DOI:10.1111/1567-1364.12169 https://sonar.ch/documents/303711/files/con_sym_sm2.pdf; Figure S5b, con_sym_sm.pdf p. 5. Legend in con_sym_sm2.pdf p. 4, lines 118–123. | supports | Replacing phytosphingosine with D-sphingosine increased labeled ceramide to about 128% of control. L-sphingosine gave about 32%. Both threo forms of dihydrosphingosine gave less than 10%. The authors report one test in duplicate. |
| ypc-competition-cells | PMID:24866405 https://pubmed.ncbi.nlm.nih.gov/24866405/; Figure 5a and b, p. 8, experimental groups and axis labels. | supports | The authors profiled lipids by LC-MS/MS after four hours with or without aureobasidin A. In the IPC labels the three numbers give the total carbons, double bonds and hydroxyls in the ceramide moiety. They do not specify the individual chains. |
| ypc-competition-species | PMID:24866405 https://pubmed.ncbi.nlm.nih.gov/24866405/; Results on in vivo specificity, p. 7, and Figure 5a and b, p. 8. | supports | IPC and MIPC signals were lower in 2Δ.YPC1 than in YPK9. IPC44 and IPC46 still predominated. IPC40 and IPC42 accounted for a larger fraction of IPC in the mutant. Species with three hydroxyls were more prominent than those with four in the mutant. YPK9 showed the opposite pattern. |
| ypc-competition-endogenous | PMID:24866405 https://pubmed.ncbi.nlm.nih.gov/24866405/; Results on in vivo specificity, p. 7, first paragraph. | supports | The double synthase mutant depended on the multicopy YPC1 plasmid for viability. The authors also identify endogenous Ydc1 as a possible contributor to ceramide production in these cells. |
| ypc-competition-inference | PMID:24866405 https://pubmed.ncbi.nlm.nih.gov/24866405/; Discussion, p. 10, comparison of 2Δ.YPC1 with 2Δ.YDC1 and Figure 5a. | context_only | The authors infer preferential use of C24 and C26 acids by Ypc1 from the narrower IPC profile relative to the earlier Ydc1 study. Their comparison assumes similar free fatty acid pools in the two strains. |
| ypc-competition-access | PMID:24866405 https://pubmed.ncbi.nlm.nih.gov/24866405/; Discussion, p. 10, paragraph on detergent micelles and the ER lumen. | context_only | The authors propose that short acids may exchange more readily between detergent micelles or that Ypc1 may encounter more very long chains in the ER. They report no measurements of fatty acid concentrations in the luminal leaflet. |
| ypc-competition-S5a | DOI:10.1111/1567-1364.12169 https://sonar.ch/documents/303711/files/con_sym_sm.pdf; Figure S5a, p. 5, fourth bars of the C16:0 and C16:0 OH groups. | supports | At 30 nmol, the C16:0 OH bar lies near 1.56 and the C16:0 bar near 0.42 on the log scale. These correspond to about 36% and 3% of control tracer incorporation. These visual estimates refer to the same palmitate comparison as Figure 5c. |
| ypc-competition-S5b | DOI:10.1111/1567-1364.12169 https://sonar.ch/documents/303711/files/con_sym_sm.pdf; Figure S5b, p. 5, sphingoid bases relative to phytosphingosine. | supports | With phytosphingosine at 100%, the D-sphingosine bar is near 128%, L-sphingosine near 32%, and both threo-dihydrosphingosine bars below 10%. The legend describes a single test in duplicate. |
| ipc-mannose-identity | UniProtKB:P38287 https://rest.uniprot.org/uniprotkb/P38287.json; Reviewed entry 175, genes[0], sequence and SGD and ComplexPortal cross-references. | supports | The S288C CSH1 product at YBR161W has 376 residues. P38287 links to S000000365 and CPX-1740. Its sequence has NST at 51–53 and NNS at 247–249. |
| ipc-mannose-enzyme | UniProtKB:P38287 https://rest.uniprot.org/uniprotkb/P38287.json; comments[0–1], function, catalytic activity, ChEBI cross-references and physiologicalReactions[0]. | supports | The entry assigns Csh1 the forward RHEA:64597 reaction. It pairs GDP-mannose with CHEBI:155926 and gives CHEBI:155885, GDP and a proton as products. The lipid terms specify a 2′R-hydroxy very-long-chain acyl group. |
| ipc-mannose-partners | UniProtKB:P38287 https://rest.uniprot.org/uniprotkb/P38287.json; comments[2] and [4], subunit and subcellular location. | context_only | The entry pairs Csh1 with Csg2 and annotates a vacuolar membrane location. The location of the protein does not determine the site of mannose transfer. |
| ipc-mannose-surseq | UniProtKB:P33300 https://rest.uniprot.org/uniprotkb/P33300.json; Sequence, positions 224–226 using one-based indexing. | supports | The reviewed 382-residue Sur1 sequence has Asn-Gly-Thr at residues 224–226. Gly225 completes the spacing of the glycosylation motif. |
| ipc-mannose-separate | PMID:12954640 https://pubmed.ncbi.nlm.nih.gov/12954640/; Abstract, comparison in ipt1, sur2 and scs7 backgrounds and Csg2 interaction results. | supports | The authors distinguish the preferences of Csg1 and Csh1 in backgrounds that change IPC structure or its downstream use. Csg2 interacted with each protein. Its loss reduced Csg1 activity and abolished Csh1 activity under the reported conditions. |
| ipc-mannose-strains | PMID:14583628 https://repository.tudelft.nl/file/File_d2dda2ae-ae08-4a8c-a895-550f7710395e; Chapter 2, p. 28, yeast strains, and p. 33, Figure 2A. | supports | EHY227 carries sec6-4. The deletions derived from this strain include JHY075 (csg1), JHY088 (csh1), JHY090 (both) and JHY079 (ipt1). The intact-cell experiment followed labeled inositol. |
| ipc-mannose-loss | PMID:14583628 https://repository.tudelft.nl/file/File_d2dda2ae-ae08-4a8c-a895-550f7710395e; Chapter 2, pp. 31–33, Figure 2A, lanes 1–4. | supports | Loss of Csg1 reduced the mannosylated lipids and increased IPC-C and IPC-D. The csh1 deletion resembled wild type in this comparison. The double deletion lost both MIPC and M(IP)₂C signals. |
| ipc-mannose-species | PMID:14583628 https://repository.tudelft.nl/file/File_d2dda2ae-ae08-4a8c-a895-550f7710395e; Chapter 2, p. 32, first paragraph and Figure 2A on p. 33. | context_only | The authors assign one hydroxyl on the C26 fatty acid of IPC-C and two on that of IPC-D. The separation does not establish the configuration of the hydroxyl group or the acyl chain of every product. |
| ipc-mannose-ipt | PMID:14583628 https://repository.tudelft.nl/file/File_d2dda2ae-ae08-4a8c-a895-550f7710395e; Chapter 2, Figure 2A on p. 33, lanes 1, 4 and 5, alkaline treatment. | supports | Loss of Ipt1 left a prominent MIPC band without the usual M(IP)₂C band. Loss of Csg1 and Csh1 eliminated both. These profiles distinguish the first mannose addition from the subsequent inositol phosphate transfer. |
| ipc-mannose-donor | PMID:14583628 https://repository.tudelft.nl/file/File_d2dda2ae-ae08-4a8c-a895-550f7710395e; Chapter 2, pp. 29–30 and 32–33, Figure 2B, lanes 1–4. | supports | Inositol-labeled double-deletion extracts supplied IPC. Unlabeled wild-type extract gave labeled MIPC and M(IP)₂C with GDP-mannose. The matched donor omission and the double-deletion extract control lacked those product bands. |
| ipc-mannose-plasmids | PMID:14583628 https://repository.tudelft.nl/file/File_d2dda2ae-ae08-4a8c-a895-550f7710395e; Chapter 2, p. 33, Figure 2B, lanes 4–6 and legend. | supports | Double-deletion extracts expressing multicopy CSG1 or CSH1 restored labeled products with GDP-mannose. Lane 5 tests CSG1 and lane 6 tests CSH1. Neither lane isolates a protein or selects just one IPC species. |
| ipc-mannose-gradient | PMID:14583628 https://repository.tudelft.nl/file/File_d2dda2ae-ae08-4a8c-a895-550f7710395e; Chapter 2, pp. 35–36, Figure 5A–B, antibody controls and sucrose gradient. | supports | In the strain expressing Aur1-HA, Csg1 and Csh1 overlapped early gradient fractions containing Gos1 and IPC synthase activity. Kex2 activity peaked later. The Csh1 signal is weak compared with the multicopy control in panel A. |
| ipc-mannose-spots | PMID:14583628 https://repository.tudelft.nl/file/File_d2dda2ae-ae08-4a8c-a895-550f7710395e; Chapter 2, p. 36, Figure 6A–B, and text above Figure 6. | supports | Csg1 staining was punctate and disappeared in the deletion control. Detecting Csh1 puncta required multicopy expression. Many overlapped HA-tagged Csg1. The authors report little overlap with the cis-Golgi marker Sed5. |
| ipc-mannose-trypsin | PMID:14583628 https://repository.tudelft.nl/file/File_d2dda2ae-ae08-4a8c-a895-550f7710395e; Chapter 2, pp. 34–35, Figure 4B–C. | context_only | Endo F shifted tagged Csg1 toward the smaller band. Trypsin left a roughly 24 kDa HA-positive fragment without detergent. The authors proposed a luminal C terminus. The assay probed a C-terminal triple HA tag. |
| ipc-mannose-shgrades | PMID:17220303 https://eprints.lib.hokudai.ac.jp/repo/huscap/all/22536/JBC282-12.pdf; Figure 4, SUY73 and SUY80. Results on manuscript pp. 6–7 and Table I. | supports | In SUY73 the broad mannan form of Csh1-3xFLAG overlapped Golgi marker Anp1. The smaller high-mannose form overlapped ER marker Dpm1. In SUY80 lacking Csg2 the high-mannose signal predominated and followed Dpm1. |
| ipc-mannose-turnover | PMID:17220303 https://eprints.lib.hokudai.ac.jp/repo/huscap/all/22536/JBC282-12.pdf; Figure 5A–B, SUY69, SUY96 and SUY99 versus SUY73, SUY98 and SUY100. | supports | Removing Pep4 and Prb1 increased tagged Csh1 recovery when Csg2 was present. The triple deletion including CSG2 lacked the strong band. Tagged Csg1 accumulated in the protease mutant even without Csg2. These blots address turnover. |
| ipc-mannose-sites | PMID:17220303 https://eprints.lib.hokudai.ac.jp/repo/huscap/all/22536/JBC282-12.pdf; Figure 6B and legend. KA31-1A with Csg2-3xHA and His6-Myc constructs. | supports | Changing both Asn51 and Asn247 of Csh1 to Gln removed the upper glycosylated forms. The single variants differed. The Csg1 N224Q comparison supported glycosylation at Asn224. |
| ipc-mannose-model | PMID:17220303 https://eprints.lib.hokudai.ac.jp/repo/huscap/all/22536/JBC282-12.pdf; Figure 6A,C and Discussion, manuscript pp. 8–9, PDF pp. 9–10. | context_only | The proposed models place both transferase domains in the lumen and the C termini in the cytosol. The authors note that Gly225 is missing in the earlier Csg1 alignment and question the single protected band. The models differ at the N terminus. |
| ipc-mannose-tagged | PMID:17220303 https://eprints.lib.hokudai.ac.jp/repo/huscap/all/22536/JBC282-12.pdf; Figure 7A and legend, integral membrane fractions after PNGase F, Dpm1 controls. | supports | After calcium chloride treatment the Csg1-3xFLAG band increased more in SUY69 than in SUY75 lacking Csg2. The authors report little change in tagged Csh1 or Csg2. The comparisons used separate strains. |
| ipc-mannose-rna | PMID:17220303 https://eprints.lib.hokudai.ac.jp/repo/huscap/all/22536/JBC282-12.pdf; Figure 7B, KA31-1A, CSG1 relative to ACT1, mean and SD of three experiments. | supports | The CSG1 transcript signal rose about twofold at 10 mM calcium chloride and more than fivefold at 100 mM relative to untreated cells. The CSH1 and CSG2 responses were smaller. This panel did not test the deletion. |
| ipc-mannose-calcium | PMID:17220303 https://eprints.lib.hokudai.ac.jp/repo/huscap/all/22536/JBC282-12.pdf; Figure 8, KA31-1A, both chromatograms and legend. | supports | After calcium chloride exposure, labeling from tritiated dihydrosphingosine decreased in IPC-C and increased in MIPC-C and M(IP)₂C-C. The second separation resolved IPC-D from MIPC-A. The cells retained both mannosyltransferases. |
| ipc-mannose-limits | PMID:17220303 https://eprints.lib.hokudai.ac.jp/repo/huscap/all/22536/JBC282-12.pdf; Figure 8 legend and Results, manuscript pp. 7–8. | context_only | The authors compared 0, 10 and 100 mM calcium chloride before a three-hour labeling period. They interpreted the changes as enhanced mannosylation. The experiment did not directly measure mannose transfer by an isolated enzyme or hydrolysis of free ceramide. |
| ipc-mannose-assembly | ComplexPortal CPX-1740 https://www.ebi.ac.uk/intact/complex-ws/complex/CPX-1740; CPX-1740, species, participants, function and comparison to CPX-1739. | context_only | The S288C Csh1 and Csg2 assembly is assigned a Golgi function and lower activity toward IPC-B and IPC-C than the Sur1 and Csg2 assembly. The two assemblies differ in their transferase subunit. |
| ipc-mannose-distribution | Lisman dissertation https://repository.tudelft.nl/file/File_d2dda2ae-ae08-4a8c-a895-550f7710395e#page=53; Chapter 3, pp. 47, 52–53, Figure 2A, antibodies and marker fractions. | context_only | The chapter identifies a manuscript in preparation. With untagged transferases, Csh1 and Csg1 signals overlap Gos1 near fractions 6–7 in wild type and the csg2 deletion. Dpm1 peaks earlier. Panel B shows microscopy for Csg1. This limits extrapolation from tagged Csh1. |
| ipc-mannose-metals | Lisman dissertation https://repository.tudelft.nl/file/File_d2dda2ae-ae08-4a8c-a895-550f7710395e#page=54; Chapter 3, p. 54, Figure 3, two enzyme extracts and the metal and donor comparisons. | context_only | Labeled substrate from cells lacking all three proteins gave MIPC-C and M(IP)₂C with wild-type or csg2 deletion extracts, GDP-mannose and manganese with or without calcium. Calcium alone did not suffice. The mixtures leave the binding protein unidentified. |
| aur1-ceramide-aur | PMID:22166213 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=22166213&amp;retmode=xml; Abstract, sentences 3–5, tetracycline-regulated AUR1. | supports | Repressing AUR1 led to ceramide accumulation and lower complex sphingolipid levels in wild type and the SCS7 and SUR2 mutants. The abstract gives no species-specific lipid amounts. |
| aur1-ceramide-growth | PMID:22166213 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=22166213&amp;retmode=xml; Abstract, sentences 4–5, comparison of the two hydroxylase deletions. | supports | Loss of SCS7 increased growth inhibition during AUR1 repression. Loss of SUR2 reduced it. Both mutants still accumulated ceramide. The direction of growth change alone cannot identify the ceramide responsible. |
| aur1-ceramide-lip | PMID:22166213 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=22166213&amp;retmode=xml; Abstract, sentences 6–7, LIP1 repression. | context_only | When the authors repressed the ceramide synthase subunit gene LIP1, deleting SCS7 had no effect on growth inhibition and deleting SUR2 did not suppress it. This comparison distinguishes the two pathway perturbations. |
| aur1-ceramide-promoter | PMID:26432633 https://doi.org/10.1128/EC.00117-15; Results, p. 1205, opening paragraph and last paragraph above the Figure 2 legend. | supports | The investigators placed AUR1 under a doxycycline-repressible promoter. They report that incorporation of labeled inositol into IPC fell by over 90% after eight hours at 10 µg/ml doxycycline. The underlying data were not shown. |
| aur1-ceramide-strain | DOI:10.1128/EC.00117-15 https://www.ebi.ac.uk/biostudies/files/S-EPMC4664882/EC.00117-15_zek999094496so1.pdf; Tables S1 and S2, FBY5318, FBY5332, FBY5333, pNP302 and pYPC1-URA3. | supports | FBY5332 and FBY5333 derive from the same tetO2-AUR1 strain, FBY5318. The ADH1 construct pNP302 expresses cytosolic GFP. In pYPC1-URA3, YPC1 replaces GFP. |
| aur1-ceramide-pulse | DOI:10.1128/EC.00117-15 https://www.ebi.ac.uk/biostudies/files/S-EPMC4664882/EC.00117-15_zek999094496so1.pdf; Figure S2 legend, p. 8, pretreatments and pulse. | supports | The authors used a one-hour pretreatment with 3 µg/ml aureobasidin A or eight hours with 10 µg/ml doxycycline. They then labeled the cells with carbon-14 serine for 160 minutes under the same conditions. A third group received neither treatment. |
| aur1-ceramide-denominator | DOI:10.1128/EC.00117-15 https://www.ebi.ac.uk/biostudies/files/S-EPMC4664882/EC.00117-15_zek999094496so1.pdf; Figure S2A and B, p. 8, MMA pairs and quantification. | supports | The authors compared paired mock and monomethylamine treatments and quantified bands relative to all labeled lipids in the corresponding non-deacylated sample. The plot shows one of three experiments. It gives relative labeling rather than absolute cellular amounts. |
| aur1-ceramide-bands | DOI:10.1128/EC.00117-15 https://www.ebi.ac.uk/biostudies/files/S-EPMC4664882/EC.00117-15_zek999094496so1.pdf; Figure S2A, p. 8, lanes 1–12 and legend on mobility. | context_only | Assignment of the bands relied on comparison with sur2, scs7 and double mutant lipids. Those comparison lanes are not shown. The bands cannot determine acyl stereochemistry or identify an enzyme that released a particular fatty acid. |
| aur1-ceramide-red | DOI:10.1128/EC.00117-15 https://www.ebi.ac.uk/biostudies/files/S-EPMC4664882/EC.00117-15_zek999094496so1.pdf; Figure S2B, p. 8, pink PHS-C26OH bars read against the 0–18% axis. | supports | With the GFP control and extra YPC1 respectively, the band assigned to hydroxylated C26 phytoceramide accounted for approximately 4.6% and 1.4% of labeled lipids without treatment, 10% and 5.6% with aureobasidin A, and 8.7% and 4.2% with doxycycline. |
| aur1-ceramide-blue | DOI:10.1128/EC.00117-15 https://www.ebi.ac.uk/biostudies/files/S-EPMC4664882/EC.00117-15_zek999094496so1.pdf; Figure S2B, p. 8, blue PHS-C26 bars across the same six samples. | supports | The band assigned to nonhydroxylated C26 phytoceramide rose from near 1% in the untreated control to about 16% with aureobasidin A and about 8% with doxycycline. With extra YPC1, the corresponding treated values were about 8% and 9%. |
| aur1-ceramide-growthmode | PMID:26432633 https://doi.org/10.1128/EC.00117-15; Figure 3A–B, p. 1206, glucose and galactose rows, and Results, p. 1205. | context_only | YPC1 overexpression improved growth during transcriptional repression of AUR1. The authors report that it usually worsened growth with aureobasidin A. The serial dilution tests used both constitutive and inducible expression and separate drug concentrations from the labeling assay. |
| aur1-ceramide-inactive | PMID:26432633 https://doi.org/10.1128/EC.00117-15; Figure 4A–B, p. 1207, galactose rows and anti-HA blot. | context_only | Both inactive variants were visible on the immunoblot after induction. Neither gave the growth response of wild-type Ypc1 on galactose with doxycycline or aureobasidin A. This control tests growth under induction. The lipid labeling experiment used a different promoter. |
| aur1-ceramide-other | PMID:26432633 https://doi.org/10.1128/EC.00117-15; Figure 4C and legend, p. 1207, and Results, p. 1206. | context_only | Australifungin and myriocin each improved growth of tetAUR1 cells with doxycycline and worsened growth with aureobasidin A. The authors compared each drug pair with its individual treatments. These spot tests provide no rates of ceramide hydrolysis. |
| aur1-ceramide-free | PMID:26432633 https://doi.org/10.1128/EC.00117-15; Figure 2B, p. 1205, and accompanying Results on hydroxylated fatty acids. | context_only | Free monohydroxylated C26 fatty acid was more abundant in the YPC1 overexpression comparison with aureobasidin A. The mass spectrometry experiment used a four-hour treatment and different comparators from the serine pulse. The two measurements cannot be paired as substrate consumption and product formation. |
| aur1-ceramide-epmc-abstract | EuropePMC https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A22166213+AND+SRC%3AMED&amp;resultType=core&amp;format=json; MED 22166213, abstract and DOI. | context_only | The Europe PMC text and PubMed abstract agree, including the different effects of SCS7 and SUR2 loss. These are two records of the same article. Only the abstract was used for this study. |
| aur1-ceramide-aur1-s2 | DOI:10.1128/EC.00117-15 https://doi.org/10.1128/EC.00117-15; Supplement p. 8, Figure S2B, plot scale and six pairs of bars. | context_only | Reading bar heights between the 0% and 18% grid lines gave about 8.2% and 8.7% for PHS-C26 with doxycycline and 8.7% and 4.2% for PHS-C26OH. The plot gives no replicate dispersion or absolute amounts. |
| aur1-ceramide-aur1-fig3 | PMID:26432633 https://doi.org/10.1128/EC.00117-15; Printed p. 1205, Figure 2B and legend. | context_only | The free acid panel compares BY4742 and tetAUR1.YPC1. It does not show the FBY5332 GFP comparator used in Figure S2. The mass spectrometry panel reports mole percent of monitored species. |
| aur1-ceramide-aur1-fig4 | PMID:26432633 https://doi.org/10.1128/EC.00117-15; Printed p. 1206, Figure 3A and B. | context_only | The glucose and galactose dilution series distinguish constitutive from inducible expression. On doxycycline the constitutive YPC1 strain grew farther along the dilution series. The pattern differed on aureobasidin A. |
| aur1-ceramide-aur1-fig5 | PMID:26432633 https://doi.org/10.1128/EC.00117-15; Printed p. 1207, Figure 4A–C. | context_only | Wild-type and altered Ypc1 were detectable on galactose. The inactive variants lacked the growth response of the wild type. The australifungin and myriocin comparisons used separate media and drug conditions. |
| mpo1-acids-gene | UniProtKB:P25338 https://rest.uniprot.org/uniprotkb/P25338.json; UniProtKB P25338, #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/18 and #/sequence/length. | supports | The reviewed S288C record identifies the 174-residue Mpo1 protein at YGL010W and links it to SGD S000002978. The mapping identifies the reference protein without assigning that exact sequence to every expression construct. |
| mpo1-acids-oxidase | UniProtKB:P25338 https://rest.uniprot.org/uniprotkb/P25338.json; UniProtKB P25338, #/comments/0 and #/comments/1. | supports | UniProt assigns iron-dependent 2-hydroxy fatty acid α-oxidation to Mpo1 and gives RHEA:62405 as the physiological direction of RHEA:62404. The specific substrate in that annotation has 16 carbons and the R configuration. |
| mpo1-acids-iron | UniProtKB:P25338 https://rest.uniprot.org/uniprotkb/P25338.json; UniProtKB P25338, #/comments/2/cofactors/0. | supports | The curated cofactor is ferrous iron, CHEBI:29033. This annotation does not specify the occupancy of a purified preparation. |
| mpo1-acids-membrane | UniProtKB:P25338 https://rest.uniprot.org/uniprotkb/P25338.json; UniProtKB P25338, #/comments/4/subcellularLocations/0. | supports | The reviewed entry assigns Mpo1 to the endoplasmic reticulum membrane and describes a multipass protein. |
| mpo1-acids-purified | PMID:30530523 https://pubmed.ncbi.nlm.nih.gov/30530523/; Abstract, purified enzyme and oxygen requirement. | supports | In the presence of ferrous iron, purified yeast Mpo1 converted free 2-hydroxypalmitic acid to a C15:0 acid. The authors report that oxygen was required. The abstract does not compare enantiomers. |
| mpo1-acids-rescue | PMID:30530523 https://pubmed.ncbi.nlm.nih.gov/30530523/; Abstract, fractionation and iron add-back. | supports | The membrane fraction containing Mpo1 initially required a soluble fraction for C16 substrate conversion. Ferrous iron removed that requirement. This experiment did not assign the number of iron atoms per enzyme. |
| mpo1-acids-reporter | PMID:32350077 https://eprints.lib.hokudai.ac.jp/repo/huscap/all/82334/WoS_94973_Kihara.pdf; Figure 1A–C and Results on membrane topology. | supports | In yeast strain 4378 lacking MPO1, only the reporter inserted after Leu69 among six tested 3×FLAG-Mpo1 constructs gave a mobility shift reversible with endoglycosidase H. This supports luminal exposure at the insertion site. The two membrane spans are a model. |
| mpo1-acids-image | PMID:32350077 https://eprints.lib.hokudai.ac.jp/repo/huscap/all/82334/WoS_94973_Kihara.pdf; Figure 5, p. 1110, and Results on the localization of the alanine mutants. | supports | The authors observed the cortical and perinuclear pattern characteristic of yeast ER with wild-type EGFP-Mpo1 from pNK47 in strain 4378. The six alanine variants retained this pattern. The vector control expressed EGFP alone. |
| mpo1-acids-memassay | PMID:32350077 https://eprints.lib.hokudai.ac.jp/repo/huscap/all/82334/WoS_94973_Kihara.pdf; Figure 6A, p. 1111, membrane assay with the C16 substrate. | supports | Membranes from strain 4378 expressing 3×FLAG-Mpo1 from pNK46 gave more C15:0 acid than the vector control with free 2-hydroxy C16:0 acid and ferrous iron. The authors quantified the AMPP derivative by LC/MS/MS. The comparison used three independent experiments. |
| mpo1-acids-long | PMID:32350077 https://eprints.lib.hokudai.ac.jp/repo/huscap/all/82334/WoS_94973_Kihara.pdf; Figure 8D, p. 1112, and Results on very long chain substrates. | supports | In a wheat germ system with phosphatidylcholine liposomes, 3×FLAG-Mpo1 gave more C23:0 acid from free 2-hydroxy C24:0 acid than the vector control. The authors quantified the AMPP derivative by LC/MS/MS in three independent experiments. The substrate was already free of ceramide. |
| mpo1-acids-dose | PMID:32350077 https://eprints.lib.hokudai.ac.jp/repo/huscap/all/82334/WoS_94973_Kihara.pdf; Methods on proteoliposomes, p. 1106, and Figure 8D legend, p. 1112. | context_only | The methods give 200 µM ferrous chloride for the proteoliposome assay. The Figure 8D legend gives 1 mM ferrous iron. Both specify ferrous iron, but the text leaves the concentration for this comparison uncertain. |
| mpo1-acids-pools | PMID:32350077 https://eprints.lib.hokudai.ac.jp/repo/huscap/all/82334/WoS_94973_Kihara.pdf; Figure 8A and B, p. 1112, and Results on very long chain substrates, p. 1110. | supports | BY4741 and its mpo1 deletion derivative 4378 had similar amounts of the phytoceramide assigned a 2-hydroxy C26:0 acyl chain. The authors report about 38-fold less of the species labeled 2-hydroxy C25:0 in the mutant. The comparison measures pools without tracing precursor into product. |
| mpo1-acids-labels | PMID:32350077 https://eprints.lib.hokudai.ac.jp/repo/huscap/all/82334/WoS_94973_Kihara.pdf; LC/MS/MS methods, p. 1106, compared with Figure 8A and B, p. 1112. | context_only | The methods label both 666.3/684.3 and 680.3/698.3 precursor pairs as hydroxy C24:0 phytoceramide and give 694.3/712.3 for C26:0. All use the 300.2 fragment. The 14-unit spacing fits the intervening C25 chain shown in panel B but cannot independently establish the assignment or stereochemistry. |
| mpo1-acids-cycle | PMID:32350077 https://eprints.lib.hokudai.ac.jp/repo/huscap/all/82334/WoS_94973_Kihara.pdf; Figure 8C and E, p. 1112, proposed routes. | context_only | The model places Ypc1 or Ydc1 before Mpo1. Free 2-hydroxy C26 acid would yield C25 acid. Activation, incorporation into ceramide and hydroxylation by Scs7 would precede the proposed hydroxy C25 lipid. The C16 acid in panel E comes from metabolism of the sphingoid base, a separate source. |
| mpo1-acids-chem | CHEBI:75927 https://www.ebi.ac.uk/chebi/CHEBI:75927; ChEBI 255, formulas and charges for CHEBI:76177, CHEBI:28868, CHEBI:75927 and CHEBI:78795. | supports | The class pair has formulas C2H2O3R and CO2R with the same variable chain. The C16 and C15 ions have formulas C16H31O3 and C15H29O2. Each carries charge −1. These formulas balance both equations with one dioxygen, one carbon dioxide and one water. |
| mpo1-acids-familyin | RHEA:62421 https://www.rhea-db.org/rhea/62421; RHEA:62421, rh:substrates and rh:contains1 on the substrate side of RHEA:62420. | supports | The approved forward reaction consumes one CHEBI:76177 and one dioxygen (CHEBI:15379). The R configuration is part of the class definition. |
| mpo1-acids-familyout | RHEA:62421 https://www.rhea-db.org/rhea/62421; RHEA:62421, rh:products and rh:contains1 on the product side of RHEA:62420. | supports | The approved forward reaction yields one CHEBI:28868, one carbon dioxide (CHEBI:16526) and one water (CHEBI:15377). These are formal products of the equation. |
| mpo1-acids-c16in | RHEA:62405 https://www.rhea-db.org/rhea/62405; RHEA:62405, rh:substrates and rh:contains1 on the substrate side of RHEA:62404. | supports | The approved forward reaction consumes one CHEBI:75927 and one dioxygen (CHEBI:15379). The definition specifies the R enantiomer of the C16 substrate. |
| mpo1-acids-c16out | RHEA:62405 https://www.rhea-db.org/rhea/62405; RHEA:62405, rh:products and rh:contains1 on the product side of RHEA:62404. | supports | The approved forward reaction yields one CHEBI:78795, one carbon dioxide (CHEBI:16526) and one water (CHEBI:15377). These are formal products of the equation. |
| residual-ipc-short | CHEBI:57817 https://www.ebi.ac.uk/chebi/CHEBI:57817; ChEBI 255, CHEBI:57817 definition, formula, charge and structure. | supports | The sphinganine cation has 18 carbons and one positive charge on the protonated amino group. It represents the C18 base in the comparison. |
| residual-ipc-long | CHEBI:64887 https://www.ebi.ac.uk/chebi/CHEBI:64887; ChEBI 255, CHEBI:64887 and CHEBI:64905, labels, structures, formula and charge. | supports | C20 sphinganine(1+) has formula C20H44NO2 and charge +1. Its amino group is protonated. The neutral base has the same carbon skeleton and configuration. The two cations compared here differ by C2H4. |
| residual-ipc-ipc | CHEBI:60245 https://www.ebi.ac.uk/chebi/backend/api/public/compound/60245/; ChEBI 60245, definition and generic structure. | supports | IPC contains ceramide joined to inositol through a phosphodiester. Both the base and the fatty acyl chain can vary. A phosphoinositol derivative of a free base lacks the ceramide moiety. |
| residual-ipc-strain | DOI:10.1074/jbc.M110.176875 https://ars.els-cdn.com/content/image/1-s2.0-S0021925820520504-mmc1.zip; Supplementary PDF, Table SI, pp. 6–7, FBY958, FBY958-Lnew, FBY2220 and BY4742. Table SII, p. 8, pBF212. | supports | W303.4Δ (FBY958) and W4Δ.SLC1-1 (FBY2220) derive from W303-1A and lack LAC1, LAG1, YDC1 and YPC1. FBY2220 also carries SLC1-1 on centromeric pBF212. The table lists FBY958-Lnew separately. BY4742 is a different background. |
| residual-ipc-stock | DOI:10.1074/jbc.M110.176875 https://ars.els-cdn.com/content/image/1-s2.0-S0021925820520504-mmc1.zip; Supplementary PDF, p. 1, Origin of materials. | supports | The authors purchased dihydrosphingosine from Avanti Polar. They give no catalog number or analysis of stereochemical purity here. The graph uses the conventional protonated sphinganine structures for the two chain lengths. |
| residual-ipc-compare | PMID:21173150 https://pmc.ncbi.nlm.nih.gov/articles/PMC3057787/; Figure 7A and legend, W303.4Δ and W4Δ.SLC1-1, paired myriocin conditions. | supports | The authors compared C18 and C20 dihydrosphingosine (DHS) in the presence of myriocin. They harvested cells after 24 hours and measured IPC by LC-ESI-MS with equal cell density equivalents. The untreated profiles also appear in Figure 6. |
| residual-ipc-shortsignal | PMID:21173150 https://pmc.ncbi.nlm.nih.gov/articles/PMC3057787/; Figure 7A, second and fifth groups, and Results on exogenous long-chain bases. | supports | With myriocin and DHS18, IPC44 species predominated in both four-deletion strains. The IPC44-3 signal exceeded the corresponding signal with DHS20. The numbers describe total carbons and hydroxyl groups in the ceramide moiety. |
| residual-ipc-longsignal | PMID:21173150 https://pmc.ncbi.nlm.nih.gov/articles/PMC3057787/; Figure 7A, third and sixth groups, and Results on exogenous long-chain bases. | supports | With myriocin and DHS20, IPC46 species predominated in both strains. IPC46-4 increased relative to the DHS18 condition. The authors interpret the two-carbon shift as consistent with a C26 fatty acid paired with either supplied base. |
| residual-ipc-origin | PMID:21173150 https://pmc.ncbi.nlm.nih.gov/articles/PMC3057787/; Figure 7A and Results, discussion of IPC-5 and of possible lipid uptake after Figure 7. | supports | The text questions formation of five-hydroxyl IPC from supplied bases. A small IPC44-5 signal remains in the W4Δ.SLC1-1 DHS18 group. The experiment used unlabeled bases and cannot establish the origin of every product. The authors also consider lipid uptake from the medium. |
| residual-ipc-lyso | PMID:21173150 https://pmc.ncbi.nlm.nih.gov/articles/PMC3057787/; Figures 5A–B and 7B, W303.4Δ, and Results on the identity of lipid a. | supports | The authors assign ions at m/z 558.6 and 586.6 to lyso-IPC with C18 and C20 phytosphingosine. Fragmentation of 558.6 yielded ions at 240.9 and 223.0. Figure 7B reports these nonacylated lipids separately from IPC in panel A. |
| residual-ipc-ratio | PMID:21173150 https://pmc.ncbi.nlm.nih.gov/articles/PMC3057787/; Figure 6A–B and legend, IPC and phosphatidylinositol (PI) ion intensities. | supports | The authors normalized the summed IPC signal to summed PI in each sample, then to BY4742. They report 1.3–1.4% of the reference ratio in the two mutants. Panel B instead gives the contribution of each IPC species to total IPC within a strain. |
| residual-ipc-sums | DOI:10.1074/jbc.M110.176875 https://ars.els-cdn.com/content/image/1-s2.0-S0021925820520504-mmc1.zip; Supplemental Table IV, Sheet1, C5:E30, C32:E32, C35:E40 and C42:E42. | supports | Summing the listed IPC intensities gives 10,135,212.1 for BY4742, 274,846.6 for FBY958 and 216,495.4 for FBY2220. These correspond to 2.712% and 2.136% of the BY4742 signal for the mutants. Molar fractions cannot be inferred from these instrument responses. |
| residual-ipc-norm | DOI:10.1074/jbc.M110.176875 https://ars.els-cdn.com/content/image/1-s2.0-S0021925820520504-mmc1.zip; Supplemental Table IV, Sheet1, rows 32 and 42, columns C–E. Recalculation of Figure 6A. | supports | Dividing each IPC sum by its own PI sum and expressing the result relative to BY4742 gives 1.336% for FBY958 and 1.391% for FBY2220. Both mutants have higher PI intensity than BY4742. The ratios do not measure reaction rates. |
| residual-ipc-mass | DOI:10.1074/jbc.M110.176875 https://ars.els-cdn.com/content/image/1-s2.0-S0021925820520504-mmc1.zip; Supplemental Table IV, Sheet1, A35:B40, mass spacing within the two hydroxyl series. | supports | The sheet pairs IPC44-5 with 964.722156 and IPC46-3 with 968.680583. Two within-series gaps are about 12.04 mass units. The other two are near 15.99. Interchanging the two mass entries would restore the spacing. The sheet cannot establish which entries to change. The sums use all six rows as printed. |
| residual-ipc-label | DOI:10.1074/jbc.M110.176875 https://ars.els-cdn.com/content/image/1-s2.0-S0021925820520504-mmc1.zip; Supplementary PDF, Table SV, p. 10, W303 and W4Δ.SLC1-1 rows and footnotes. | supports | After labeling with tritiated inositol, combined IPC and MIPC accounted for 0.86% and 0.75% of label in the initial lipid extract in two W4Δ.SLC1-1 experiments. The W303 row gives 26.91%. The table separates abnormal base-resistant lipids and pools IPC with MIPC. |
| residual-ipc-conflict | DOI:10.1074/jbc.M110.176875 https://ars.els-cdn.com/content/image/1-s2.0-S0021925820520504-mmc1.zip; Supplementary PDF, calculation on p. 2 compared with Table SV, p. 10. | supports | The calculation gives 0.91–1.1% for W4Δ.SLC1-1, which differs from its two table entries. The pooled 1.04% mean covers several four-deletion strains. Neither summary gives a separate MIPC fraction for W4Δ.SLC1-1. |
| residual-ipc-drug | PMID:21173150 https://pmc.ncbi.nlm.nih.gov/articles/PMC3057787/; Figure 4B, lanes 9–14 and legend, W4Δ.SLC1-1. | supports | Aureobasidin A sharply reduced labeling of the base-resistant bands, including the abnormal lipid. The control and drug extracts contained 8.1 and 3.3 µCi of free lipid label, respectively. Residual PI in lanes 12 and 14 indicates incomplete hydrolysis. Band intensity alone cannot give an IPC-specific inhibition fraction. |
| residual-ipc-four | DOI:10.1074/jbc.M110.176875 https://ars.els-cdn.com/content/image/1-s2.0-S0021925820520504-mmc1.zip; Supplemental Table IV, Sheet1, B36:E36 and B39:E39, IPC44-4 and IPC46-4. | supports | FBY958 and FBY2220 have nonzero signals for both four-hydroxyl entries. These sums give neither the position nor the configuration of an individual hydroxyl group. Neither entry is one of the two rows with inconsistent mass spacing. |
| ester-branch-class | CHEBI:228243 https://www.ebi.ac.uk/chebi/CHEBI:228243; ChEBI 255, CHEBI:228243 label and definition. Compare CHEBI:133444. | supports | ChEBI groups acylceramides under the ceramide class of sphingolipids. The separate 1-O-acylceramide term specifies substitution at the primary hydroxyl. The broader class leaves the position open. |
| ester-branch-activity | GO:0034318 https://www.ebi.ac.uk/QuickGO/term/GO:0034318; GO 2026-07-26, GO:0034318, definition. | supports | The enzyme transfers an acyl group to the oxygen of an alcohol acceptor. This term leaves the donor unspecified. Here the acceptor is a ceramide hydroxyl. |
| ester-branch-lro | UniProtKB:P40345 https://www.uniprot.org/uniprotkb/P40345/entry; UniProtKB 2026_03, results[1698], primaryAccession, organism, proteinDescription and uniProtKBCrossReferences[0]. | supports | The reviewed S288C entry P40345 (taxon 559292) links LRO1 to SGD:S000005291. Its recommended name is Phospholipid:diacylglycerol acyltransferase. The link establishes reference identity. The assays used other strain contexts. |
| ester-branch-dga | UniProtKB:Q08650 https://www.uniprot.org/uniprotkb/Q08650/entry; UniProtKB 2026_03, results[2902], primaryAccession, organism, proteinDescription and uniProtKBCrossReferences[0]. | supports | The reviewed S288C entry Q08650 (taxon 559292) links DGA1 to SGD:S000005771. Its recommended name is Diacylglycerol O-acyltransferase 1. The link establishes reference identity. The assays used other strain contexts. |
| ester-branch-rescue | PMID:22738231 https://folia.unifr.ch/documents/302713/files/con_npc.pdf; Repository PDF, p. 2, Tables 1–2 and p. 4, Figure 2A–B, lanes 4–12. | supports | With extra YPC1, deleting LRO1 in BY4742 derivatives left labeled C16 ceramides but strongly reduced the faster bands. Supplying LRO1 on a single-copy plasmid under its own promoter restored them. Boiled microsomes served as controls. |
| ester-branch-dhs | PMID:22738231 https://folia.unifr.ch/documents/302713/files/con_npc.pdf; PDF p. 4, Figure 2A and C, lanes 1, 3–6. | supports | Microsomes given dihydrosphingosine and labeled palmitate formed two bands. After isolation, mild base converted the faster α material to a band running with DHS-C16. The isolated β ceramide retained its mobility. |
| ester-branch-phs | PMID:22738231 https://folia.unifr.ch/documents/302713/files/con_npc.pdf; PDF p. 4, Figure 2A and C, lanes 2, 7–10. | supports | With phytosphingosine and labeled palmitate, mild base converted the isolated γ material to a band running with PHS-C16. The corresponding δ ceramide remained stable. The labile linkage is additional to the amide. |
| ester-branch-tag | PMID:22738231 https://folia.unifr.ch/documents/302713/files/con_npc.pdf; PDF p. 6, Figure 4F–G and accompanying purification results. | supports | The authors induced chromosomal GFP-tagged Lro1 with GAL1 and recovered it on anti-GFP beads. The assay contained phosphatidylcholine and fluorescent C6-NBD-DHS. The blot tracks the fusion through purification. |
| ester-branch-purified | PMID:22738231 https://folia.unifr.ch/documents/302713/files/con_npc.pdf; PDF p. 6, Figure 4F–G, lanes 1–8. | supports | The native bead fraction made a base-sensitive product from C6-NBD-DHS. The boiled fraction lacked that signal. Relative to the immunodepleted supernatant, the authors estimated more than 800-fold enrichment of activity per unit protein. |
| ester-branch-mass | PMID:22738231 https://folia.unifr.ch/documents/302713/files/con_npc.pdf; PDF pp. 6–7, Figure 5A–H and p. 14, Figure S2. | supports | With the fluorescent acceptor, wild-type microsomes gave an ion at m/z 840.6215 assigned by tandem MS to the C18:1 adduct of C6-NBD-DHS. Controls omitted the acceptor or used boiled membranes. Inducing LRO1 strongly increased the signal. |
| ester-branch-site | PMID:22738231 https://folia.unifr.ch/documents/302713/files/con_npc.pdf; PDF pp. 5–6, Figure 4A–E and p. 10, Discussion, final paragraph on the right. | supports | Oxidation indicated a free C3 hydroxyl in the acylated sphingosine probe, supporting C1 esterification there. Probes lacking C1 hydroxyl failed in the upstream Ypc1 reaction. The site remains uncertain for dihydrosphingosine and phytosphingosine derivatives. |
| ester-branch-whole | PMID:22738231 https://folia.unifr.ch/documents/302713/files/con_npc.pdf; PDF p. 8, Figure 6C–D, lanes 5–12 and quantification. | supports | After separate induction of DGA1 or LRO1 in cells lacking ARE1, ARE2 and the other transferase, the base-sensitive fraction accounted for about 7% or 2% of total incorporated label, respectively. The corresponding glucose cultures made little of this material. |
| ester-branch-induce | PMID:22738231 https://folia.unifr.ch/documents/302713/files/con_npc.pdf; PDF p. 2, Table 1, p. 8, Figure 6C and p. 14, Figure S3, lanes 1–6. | supports | The blot shows GFP-tagged Dga1 and Lro1 after galactose induction in separate strains. DGA1 was induced in cells lacking LRO1 and LRO1 in cells lacking DGA1. The expression comparison does not measure the relative contributions of endogenous enzymes. |
| ester-branch-dextract | PMID:22738231 https://folia.unifr.ch/documents/302713/files/con_npc.pdf; PDF pp. 4–5, Figures 2–3, p. 7, Figure 5H and p. 13, Figure S1. | supports | Adding acyl-CoAs to lro1Δ microsomes after C16 phytoceramide synthesis failed to restore appreciable ester formation. Microsomes from DGA1-induced cells also gave little C18:1 adduct with C6-NBD-DHS. The authors discuss possible separation of enzyme and acceptor during preparation. |
| ester-branch-order | PMID:22738231 https://folia.unifr.ch/documents/302713/files/con_npc.pdf; PDF pp. 7–8, Figure 6A–B and legend. | supports | During serine labeling of wild-type cells the summed ceramide signal approached a plateau around 40 minutes. The putative ester fraction continued to accumulate through 120 minutes. The authors describe the individual TLC assignments as tentative. |
| ester-branch-recover | PMID:22738231 https://folia.unifr.ch/documents/302713/files/con_npc.pdf; PDF p. 9, Figure 7B, lanes 6–7 and Table 3, three experiments. | supports | Mild base treatment of the isolated wild-type band gave 39.7% of recovered label at PHS-C26-OH mobility and 30.4% at DHS-C26 mobility. Resistant material accounted for 29.9%. These percentages refer to all recovered material, including that resistant fraction. |
| ester-branch-scs | PMID:22738231 https://folia.unifr.ch/documents/302713/files/con_npc.pdf; PDF pp. 9 and 11, Figure 7A and C and first paragraph of Discussion on p. 11. | supports | Myriocin reduced incorporation of serine label into the putative esters. In scs7Δ cells a prominent ester fraction remained and base treatment gave material running with PHS-C26 and DHS-C26. Other ceramides may migrate at the same positions. |
| ester-branch-chase | PMID:22738231 https://folia.unifr.ch/documents/302713/files/con_npc.pdf; PDF pp. 9–11, Figure 8A–B, conditions 1–3, and Discussion. | supports | During a six-hour glucose chase the ester signal largely disappeared with cerulenin and persisted without it. The strain label above panel A and the caption differ on the induced enzymes. The experiment identifies neither the hydrolase nor the fate of the esterified fatty acid. |
| ester-branch-myr | PMID:22738231 https://folia.unifr.ch/documents/302713/files/con_npc.pdf; PDF p. 10, Figure 8C and p. 15, Figure S5A–B. | supports | In wild-type and isc1Δ cells chased with unlabeled serine and myriocin, the ester signal persisted through seven hours. The panels differ on an intermediate sampling time (three versus four hours). The endpoints agree. |
| ester-branch-p16 | RHEA:33757 https://www.rhea-db.org/rhea/33757; RHEA:33757 products http://rdf.rhea-db.org/33755_L; contains1 http://rdf.rhea-db.org/Participant_33755_compound_7339; compound http://rdf.rhea-db.org/Compound_7339. | supports | Rhea release 142 places CHEBI:65107 on the products side of RHEA:33757 with coefficient 1. |
| ester-branch-d16 | RHEA:43441 https://www.rhea-db.org/rhea/43441; Rhea 142, 43441 products → 43440_R → contains1 → Participant_43440_compound_8035 → Compound_8035 → chebi. | supports | The product side contains one N-hexadecanoylsphinganine (CHEBI:67042). |
| ester-branch-p26 | RHEA:33664 https://www.rhea-db.org/rhea/33664; Rhea 142, 33664 products → 33663_R → contains1 → Participant_33663_compound_7322 → Compound_7322 → chebi. | supports | The products side of RHEA:33664 contains CHEBI:52374 with coefficient 1. |
| ester-annotation-p40345 | UniProtKB:P40345 https://rest.uniprot.org/uniprotkb/P40345.json; Entry version 184, genes[0], comments[0].texts[0] and references[7] (PMID:22738231). | context_only | The complete LRO1 entry (YNR008W) describes acylation at C1 and cites the same Voynova study. The site test used a sphingosine probe. It cannot locate the ester on the yeast phytoceramide. |
| ester-annotation-q08650 | UniProtKB:Q08650 https://rest.uniprot.org/uniprotkb/Q08650.json; Entry version 179, genes[0], comments[0].texts[0] and references[14] (PMID:22738231). | context_only | The complete DGA1 entry (YOR245C) describes acylation at C1 and cites the same Voynova study. The paper reports cellular labeling after DGA1 induction and little microsomal turnover. The annotation supplies no additional purified-enzyme test. |
| fat1-dhs | PMID:37953642 https://pubmed.ncbi.nlm.nih.gov/37953642/; Xie et al., Figs. 1A–B and EV2A–B, Results on the two purified complexes and enzyme assay in Methods. | supports | With dihydrosphingosine and C26-CoA, the purified Lag1–Lip1 preparation gave about 5% of the Lac1–Lip1 activity. The readout was free CoA. The H255A/H256A controls lacked detectable activity. |
| fat1-phs | PMID:31164445 https://pubmed.ncbi.nlm.nih.gov/31164445/; Results on differential substrate specificity. Fig. 4A–D and legend. Materials and Methods, in vitro ceramide synthase assay. | supports | The assays used yeast lysates, C26-CoA with acyl-CoA-binding protein and fluorescent sphingoid bases. Loss of Lac1 reduced the NBD-dihydroceramide signal. Lysates retaining only Lag1 or only Lac1 gave similar NBD-phytoceramide signals with NBD-phytosphingosine. |
| fat1-fat | UniProtKB:P38225 https://www.uniprot.org/uniprotkb/P38225/entry; Entry 194, genes[0], organism.taxonId, uniProtKBCrossReferences[21] and sequence, residues 1–669. | supports | The S288C FAT1 gene at YBR041W corresponds to SGD S000000245 and reviewed protein P38225. Residue 403 of the reference protein is alanine. |
| fat1-class | UniProtKB:P38225 https://www.uniprot.org/uniprotkb/P38225/entry; Comments 1 and 2, reaction names and Rhea cross-references, indexed from zero. | supports | The reviewed entry links Fat1 to activation of very long-chain fatty acids and to the C24 reaction in Rhea 33639. The C24 assignment cannot establish activation of a particular C26 substrate. |
| fat1-loc | UniProtKB:P38225 https://www.uniprot.org/uniprotkb/P38225/entry; Comment 4, subcellularLocations, entries 0–3. | context_only | The reviewed entry includes lipid droplets, the cell membrane and peroxisomes. Localization to droplets need not be exclusive. |
| fat1-ld | GO:0005811 https://amigo.geneontology.org/amigo/term/GO:0005811; GO:0005811, definition in the July 2026 release. | supports | The lipid droplet contains a lipid core with a phospholipid monolayer. Association with the droplet does not establish transport across a bilayer. |
| fat1-wt | PMID:42873638 https://pubmed.ncbi.nlm.nih.gov/42873638/; Figure 1B–C and legend, Results on Fat1 localization, and key resources table, W303 strains carrying FAT1-mNeon. | supports | Fat1-mNeon overlapped Faa4-mCherry in puncta. The three experiment means for the Pearson coefficient cluster near 0.8. The tagged protein supported recovery of progeny lacking both endogenous FAT1 and ELO3. |
| fat1-mut | PMID:42873638 https://pubmed.ncbi.nlm.nih.gov/42873638/; Figure 4F–G, Results on the A403F substitution and the key resources table, A403F-mNeon construct. | supports | The A403F reporter still overlapped the droplet marker. The mutant failed to rescue the double deletion. The authors report slightly lower mutant expression. The growth result does not measure activity toward any single acyl chain. |
| fat1-flag | PMID:42873638 https://pubmed.ncbi.nlm.nih.gov/42873638/; Figure 5A and legend, key resources table, FFY4182 and FFY6672, and Methods on Fat1 purification. | supports | The biochemical comparison used purified wild-type and A403F Fat1 with a C-terminal triple FLAG tag. Both preparations show a prominent band near the same apparent mass. The imaging experiment used fluorescent fusions. |
| fat1-amp | PMID:42873638 https://pubmed.ncbi.nlm.nih.gov/42873638/; Figure 5C, bars 1–4 and caption. Methods, AMP measurement. Compare the Results on activity with and without C26:0. | supports | The 30-minute AMP assay gave roughly 3.1 and 2.9 nmol per minute per mg for wild type with and without added C26:0, respectively. With C26:0 the A403F value was about 0.3. The ATP omission control was near zero. The bars summarize three technical replicates. |
| fat1-c16 | PMID:42873638 https://pubmed.ncbi.nlm.nih.gov/42873638/; Figure 5D and caption, 2.5–40 µM C16:0. Methods, pyrophosphate measurement, ATP addition and protein-free controls. | supports | With palmitate in detergent, wild-type diphosphate production rose from about 7 to 31 nmol per minute per mg across the concentration range. A403F rose from about 3 to 7. The one-hour assay measured diphosphate with CoA present. It did not quantify the thioester. |
| fat1-drops | PMID:42873638 https://pubmed.ncbi.nlm.nih.gov/42873638/; Figure 5E–F and caption. Methods, reconstitution in artificial lipid droplets and pyrophosphate measurement. | supports | Fat1 was recovered in the floating fraction in all three conditions. Diphosphate rates were about 50, 53 and 52 nmol per minute per mg without added acid, with C16:0 and with C26:0, respectively. There were two technical replicates without added acid and three for each supplemented condition. |
| fat1-two | PMID:42873638 https://pubmed.ncbi.nlm.nih.gov/42873638/; Figure 5B and legend, proposed activation mechanism. Compare the measured products in panels C, D and F. | context_only | The scheme places diphosphate release at acyl adenylate formation and AMP release at CoA ligation. Detection of diphosphate alone cannot establish that the second step occurred. |
| fat1-route | PMID:42873638 https://pubmed.ncbi.nlm.nih.gov/42873638/; Figure 6 and legend. Compare the Results and Discussion on fatty acid availability and product release. | context_only | The authors propose that free fatty acids released at the ER partition into droplets for activation by Fat1. They leave release and subsequent delivery of acyl-CoA open. The schematic does not distinguish which ceramidase released an individual molecule. |
| fat1-deletion | PMID:9660783 https://pubmed.ncbi.nlm.nih.gov/9660783/; Europe PMC MED 9660783, abstract, FAT1 disruption, fractionation, fatty acids by carbon source and complementation. | supports | Loss of FAT1 left about 40% of very-long-chain synthetase activity in both fractions. Relative C26:0 levels rose about threefold on dextrose and fivefold on oleate. FAT1 complementation corrected the defects. These changes do not identify the lipid that supplied the acid. |
| fat1-c24 | PMID:9988704 https://pubmed.ncbi.nlm.nih.gov/9988704/; Europe PMC MED 9988704, abstract, C24 activity and sphingolipid and phospholipid fractions. | context_only | The authors attributed about 90% of C24-specific activity to Fat1 in glucose-grown cells and about 66% under peroxisome induction. Very long chains accumulated in both sphingolipids and phospholipids after FAT1 disruption. |
| fat1-cerotate | CHEBI:31013 https://www.ebi.ac.uk/chebi/searchId.do?chebiId=CHEBI:31013; ChEBI 255, CHEBI:31013, preferred label, formula, charge and SMILES. | supports | Cerotate is the saturated C26 carboxylate with formula C26H51O2 and charge −1. Its two oxygen atoms belong to the carboxylate. It lacks the extra oxygen of a 2-hydroxy acid. |
| fat1-eq16 | RHEA:30752 https://www.rhea-db.org/rhea/30752; Rhea 142, 30752, sides 30751_L and 30751_R. Follow contains1 links to compounds 6261, 6372, 1264 and 5152, 2590, 2106, respectively. | supports | Hexadecanoate (CHEBI:7896), ATP and CoA form palmitoyl-CoA (CHEBI:57379), AMP and diphosphate. Each coefficient is one. This equation describes activation of a free fatty acid. |
| fat1-eq26 | RHEA:43749 https://www.rhea-db.org/rhea/43749; Rhea 142, 43749, sides 43748_L and 43748_R. Follow contains1 links to compounds 7356, 6372, 1264 and 7248, 2590, 2106, respectively. | supports | Hexacosanoate (CHEBI:31013) reacts with ATP and CoA to form hexacosanoyl-CoA (CHEBI:64868), AMP and diphosphate with unit coefficients. The acyl chain remains saturated and lacks a hydroxyl group. |
| fat1-release | PMID:10702247 https://doi.org/10.1074/jbc.275.10.6876; Mao et al., pp. 6877–6878, substrate preparation and hydrolysis assay, Figure 6A on p. 6880 and accompanying Results. | supports | The C16 phytoceramide carried label in its acyl group. Thin-layer chromatography separated free palmitic acid from the substrate. Microsomes overexpressing YPC1 showed greater hydrolysis than the vector control. |
| fat1-acid16 | RHEA:33756 https://www.rhea-db.org/rhea/33756; Rhea 142, direction 33756, products side. Compare the input acid of 30752. | supports | Hydrolysis of N-hexadecanoylphytosphingosine releases one hexadecanoate. The product has the same identifier as the acid in the C16 activation equation. |
| fat1-spt16 | RHEA:14762 https://www.rhea-db.org/rhea/14762; Direction 14762, substrates on 14761_L, compound accession CHEBI:57379. Compare the products of Rhea 30752. | supports | Palmitoyl-CoA is the C16 thioester used in condensation with serine. The equation leaves the origin of the thioester unspecified. |
| fat1-d26 | RHEA:33352 https://www.rhea-db.org/rhea/33352; Rhea 142, direction 33352, substrates on 33351_L. Compare product 7248 of 43749. | supports | The sphinganine acylation consumes one hexacosanoyl-CoA. CoA is released as the amide forms. |
| fat1-p26 | RHEA:33340 https://www.rhea-db.org/rhea/33340; Rhea 142, direction 33340, substrates on 33339_L. Compare product 7248 of 43749. | supports | Acylation of phytosphingosine uses the same saturated C26 thioester. The hydroxyl at C4 belongs to the base. |
| scs7-lipids-design | PMID:42320792 https://pubmed.ncbi.nlm.nih.gov/42320792/; Table 1 and sections 2.6 and 2.7. Figure 6C and the text accompanying Figure 5. | supports | The study compares RH6082 with derivatives carrying extra ISC1 or SUR2, lacking SCS7 or combining SCS7 deletion with extra SUR2. Each strain had five biological replicates with three extractions each. Areas were normalized to ergosterol. The lipid identifications are putative (level 2). |
| scs7-lipids-classes | PMID:42320792 https://pubmed.ncbi.nlm.nih.gov/42320792/; Figures 6C–D, p. 236, and Results spanning pp. 233–236. | supports | The authors report that nonhydroxylated phytoceramides (NP) rose from 5% of the measured ceramide pool in wild type to 46% with extra SUR2 and 75% in scs7Δ. The reported 15-fold increase in scs7Δ concerns the NP subclass. It cannot be applied to a single congener. |
| scs7-lipids-residual | PMID:42320792 https://pubmed.ncbi.nlm.nih.gov/42320792/; Figure 6C, p. 236, and Discussion on the residual hydroxy-phytoceramides on pp. 237–238. | supports | Hydroxy-phytoceramide signals (AP) persisted after SCS7 deletion. The authors leave the hydroxyl position unresolved. They propose use of previously hydroxylated acyl-CoA by ceramide synthase as one possible explanation. They do not measure that reaction. |
| scs7-lipids-labels | PMID:42320792 https://pubmed.ncbi.nlm.nih.gov/42320792/; Figure 5B–C and text describing wild-type congeners. Discussion on palmitoyl and stearoyl transfer on p. 237. | supports | The authors relate 16:0/26:0 and 18:0/26:0 species to palmitoyl and stearoyl donors for sphingoid base synthesis. The first number is consistent with the donor length. The finished base in the proposed C44 lipid with a C26 acyl chain has 18 carbons. |
| scs7-lipids-trace | PMID:42320792 https://pubmed.ncbi.nlm.nih.gov/42320792/; Figure 4A–B, p. 234, extracted ion chromatograms for AP and NP labeled 16:0/26:0. Compare Tables S3–S4. | supports | The wild-type AP and NP examples labeled 16:0/26:0 show peaks near 18.79 and 19.16 min. Tables S3 and S4 give 17.9 and 17.6 min for those labels. The figure also compares two AP chain assignments and separates NP from a hydroxylated dihydroceramide. Formula alone cannot resolve these alternatives. |
| scs7-lipids-groups | PMID:42320792 https://pubmed.ncbi.nlm.nih.gov/42320792/; Figure 7A–B, p. 237, 16:0/26:0 groups in the four-strain comparison. | supports | The NP plot assigns different groups to wild type, SUR2 overexpression and scs7Δ. The combined strain shares the SUR2 group. In the AP plot all four groups have different letters for this congener. The comparisons use the authors’ individual lipid assignments. |
| scs7-lipids-np | DOI:10.1016/j.nbt.2026.06.005 https://ars.els-cdn.com/content/image/1-s2.0-S1871678426000804-mmc5.docx; Table S4, NP (16:0/26:0), relative abundance columns in printed order. Compare Table S3 for the formula. | supports | The NP row labeled 16:0/26:0 has formula C44H89NO4. The reported relative areas are 0.8 in wild type, 0.32 with extra ISC1, 29 with extra SUR2, 51 in scs7Δ and 30 in scs7Δ with extra SUR2. These values describe the assigned signal, without an absolute concentration or flux. |
| scs7-lipids-ap | DOI:10.1016/j.nbt.2026.06.005 https://ars.els-cdn.com/content/image/1-s2.0-S1871678426000804-mmc5.docx; Table S4, AP (16:0/26:0), relative abundance columns in printed order. Compare Table S3 for the formula. | supports | The AP row labeled 16:0/26:0 has formula C44H89NO5. The reported relative areas are 13 in wild type, 16 with extra ISC1, 8.5 with extra SUR2, 0.7 in scs7Δ and 5 in scs7Δ with extra SUR2. The row does not establish acyl stereochemistry. |
| scs7-lipids-c46 | DOI:10.1016/j.nbt.2026.06.005 https://ars.els-cdn.com/content/image/1-s2.0-S1871678426000804-mmc5.docx; Tables S3 and S4, AP and NP rows labeled 18:0/26:0 and 16:0/26:0, formula and mass columns. | supports | The 18:0/26:0 rows have formulas C46H93NO5 for AP and C46H93NO4 for NP. The rows labeled 16:0/26:0 instead have 44 carbons. Reading the first number as the length of the finished base would conflict with the reported totals. |
| scs7-lipids-apalt | DOI:10.1016/j.nbt.2026.06.005 https://ars.els-cdn.com/content/image/1-s2.0-S1871678426000804-mmc5.docx; Tables S3 and S4, AP (16:0/26:0) and AP (18:0/24:0), retention times, masses and fragments. | supports | Both AP rows have formula C44H89NO5. Table S4 assigns the 17.9 min signal to 16:0/26:0 and the 18.8 min signal to 18:0/24:0. The fragment lists differ. The tabulated 18.8 min alternative is close to the time shown for 16:0/26:0 in Figure 4A. |
| scs7-lipids-npalt | DOI:10.1016/j.nbt.2026.06.005 https://ars.els-cdn.com/content/image/1-s2.0-S1871678426000804-mmc5.docx; Tables S3 and S4, NP (16:0/26:0) and ADS (16:0/26:0), formulas, observed masses and retention times. | supports | The NP and hydroxy-dihydroceramide (ADS) rows share C44H89NO4. Their reported mass-to-charge values are 696.68466 and 696.68547. The listed retention times are 17.6 and 19.9 min. Neither formula nor nominal mass locates a hydroxyl group. |
| scs7-lipids-sum | DOI:10.1016/j.nbt.2026.06.005 https://ars.els-cdn.com/content/image/1-s2.0-S1871678426000804-mmc5.docx; Table S4, scs7Δ column, all nine AP rows including AP (16:0/18:1) and AP (16:0/20:1). | supports | The nine printed central values for AP sum to about 12.95 in scs7Δ. The 16:0/18:1 and 16:0/20:1 rows alone contribute 5.6 and 4.9, about 81% of this sum. The 16:0/26:0 row contributes 0.7. The class signal therefore cannot stand in for the individual C26 assignment. |
| scs7-lipids-SCS7 | UniProtKB:Q03529 https://rest.uniprot.org/uniprotkb/Q03529.json; #/genes/0/geneName, #/organism/taxonId and #/uniProtKBCrossReferences/22 | supports | The reviewed S288C entry for SCS7 identifies Q03529 with the SGD cross-reference SGD:S000004885. The lipid measurements concern RH6082 and its derivatives. |
| scs7-lipids-SUR2 | UniProtKB:P38992 https://rest.uniprot.org/uniprotkb/P38992.json; #/genes/0/geneName, #/organism/taxonId and #/uniProtKBCrossReferences/21 | supports | The reviewed S288C entry for SUR2 identifies P38992 with the SGD cross-reference SGD:S000002705. The lipid measurements concern RH6082 and its derivatives. |
| scs7-lipids-ketobase | CHEBI:58299 https://www.ebi.ac.uk/chebi/CHEBI:58299; #/rows/36/statements, ChEBI 255, chemical definition and chemrof:generalized_empirical_formula. | supports | The C18 ketobase cation has formula C18H38NO2. Its carbon count includes the two carbons retained from serine in the palmitoyl-CoA reaction. |
| scs7-lipids-serine | CHEBI:33384 https://www.ebi.ac.uk/chebi/CHEBI:33384; #/rows/21/statements, ChEBI 255, chemical definition and chemrof:generalized_empirical_formula. | supports | The L-serine zwitterion contributes three carbons before decarboxylation (C3H7NO3). |
| scs7-lipids-carbon | CHEBI:16526 https://www.ebi.ac.uk/chebi/CHEBI:16526; #/rows/10/statements, ChEBI 255, chemical definition and chemrof:generalized_empirical_formula. | supports | Carbon dioxide contributes one carbon to the product side of the balance. |
| scs7-lipids-donor | CHEBI:57379 https://www.ebi.ac.uk/chebi/CHEBI:57379; #/rows/28/statements, ChEBI 255, chemical definition and chemrof:generalized_empirical_formula. | supports | Palmitoyl-CoA(4−) has 37 carbons, including the 21 carbons of the CoA moiety. |
| scs7-lipids-coa | CHEBI:57287 https://www.ebi.ac.uk/chebi/CHEBI:57287; #/rows/27/statements, ChEBI 255, chemical definition and chemrof:generalized_empirical_formula. | supports | CoA(4−) has 21 carbons. Subtracting these from the 37 in palmitoyl-CoA leaves 16 in the acyl group. |
| scs7-lipids-base | CHEBI:64124 https://www.ebi.ac.uk/chebi/CHEBI:64124; #/rows/43/statements, ChEBI 255, chemical definition and chemrof:generalized_empirical_formula. | supports | The reference phytosphingosine cation has 18 carbons (C18H40NO3). Linking its nitrogen to a C26 acyl group gives 44 carbons in the amide. |
| scs7-lipids-plain | CHEBI:52980 https://www.ebi.ac.uk/chebi/CHEBI:52980; #/entries/CHEBI:52980, ChEBI 255, formula and isomeric SMILES. | supports | The N-hexacosanoylphytosphingosine structure combines a C26 acyl group and a C18 base. Its formula C44H89NO4 matches the NP signal but also admits other structures. |
| scs7-lipids-hydroxy | CHEBI:52374 https://www.ebi.ac.uk/chebi/CHEBI:52374; #/entries/CHEBI:52374, ChEBI 255, formula, SMILES and InChI tetrahedral layer. | supports | The C44H89NO5 reference structure has a hydroxyl at C2 of the C26 acyl group. The InChI leaves the configuration at atom 42 unspecified. The base has 18 carbons. The formula cannot establish the position or configuration of the extra hydroxyl in an observed ion. |
| scs7-lipids-epmc | PMID:42320792 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A42320792+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Europe PMC MED core record, pmid, doi and title | context_only | PMID:42320792 and DOI:10.1016/j.nbt.2026.06.005 identify one article. Its tables and supplementary figures give additional detail on the same study. |
| scs7-lipids-s3 | PMID:42320792 https://ars.els-cdn.com/content/image/1-s2.0-S1871678426000804-mmc3.pdf; Supplementary Figure S3, ergosterol comparison across the five strains | context_only | All five ergosterol groups carry the same significance letter. This supports use of the reported normalization within the comparison. It does not turn normalized detector areas into molar quantities. |
| sch9-kin | UniProtKB:P11792 https://www.uniprot.org/uniprotkb/P11792/entry; genes[0], organism, sequence and uniProtKBCrossReferences[20]. | supports | The reviewed S288C Sch9 entry links YHR205W to SGD S000001248. The sequence has 824 residues. KOM1 is a synonym. |
| sch9-ypc1 | UniProtKB:P38298 https://rest.uniprot.org/uniprotkb/P38298.json; genes[0], organism and uniProtKBCrossReferences[21]. | supports | The S288C entry identifies YPC1 as the product of YBR183W and links it to SGD S000000387. This reference identifies the protein independently of the tags in the experiment. |
| sch9-ydc1 | UniProtKB:Q02896 https://rest.uniprot.org/uniprotkb/Q02896.json; genes[0], organism and uniProtKBCrossReferences[22]. | supports | The S288C entry identifies YDC1 as the product of YPL087W and links it to SGD S000006008. This reference identifies the protein independently of the tags in the experiment. |
| sch9-isc1 | UniProtKB:P40015 https://rest.uniprot.org/uniprotkb/P40015.json; genes[0], organism and uniProtKBCrossReferences[20]. | supports | The S288C entry identifies ISC1 as the product of YER019W and links it to SGD S000000821. This reference identifies the protein independently of the tags in the experiment. |
| sch9-strains | DOI:10.1091/mbc.E13-06-0340 https://pmc-oa-opendata.s3.amazonaws.com/PMC3873890.1/supp_E13-06-0340v1_CombinedSupMats.pdf; Table S1, JW 01 418 and JW 03 038. | supports | JW 01 418 carries a SCH9 deletion in W303-1A. JW 03 038 carries the deletion in BY4741. Both use NATMX4. These strains provide different genetic backgrounds for the lipid and protein measurements. |
| sch9-tags | DOI:10.1091/mbc.E13-06-0340 https://pmc-oa-opendata.s3.amazonaws.com/PMC3873890.1/supp_E13-06-0340v1_CombinedSupMats.pdf; Table S1, JW 04 610, 612, 613 and 615. | supports | JW 04 610 and 612 have C-terminal 9Myc tags on Ydc1 in BY4741 and JW 03 038, respectively. The corresponding Ypc1 strains are JW 04 613 and 615. |
| sch9-vectors | DOI:10.1091/mbc.E13-06-0340 https://pmc-oa-opendata.s3.amazonaws.com/PMC3873890.1/supp_E13-06-0340v1_CombinedSupMats.pdf; Table S2, FBp703–707. | supports | FBp703 and FBp704 carry YDC1 and YPC1 promoter regions from −750 to +30 in YEp357. The pRS415 plasmids FBp705, FBp706 and FBp707 carry SCH9, its 5A allele and its 2D3E allele, respectively. |
| sch9-blot | PMID:24196832 https://pmc.ncbi.nlm.nih.gov/articles/PMC3873890/; Figure 4C–E and legend. Table 1, notes a and b. | supports | The immunoblots compare genomic 9Myc fusions in BY4741 and its sch9 deletion derivative. The authors normalized to Adh2 and used two or three cultures. An unpaired test compares strains. A paired test compares samples before and one hour after rapamycin. The authors used P &lt; 0.1 for the blots. |
| sch9-promoters | PMID:24196832 https://pmc.ncbi.nlm.nih.gov/articles/PMC3873890/; Figure 5A–C and Methods on promoter fusions. | supports | The lacZ assays used four independent transformants per comparison. The multicopy promoter reporters measure a different response from the genomic protein tags. With SCH9 deleted, neither ceramidase reporter showed significant further induction by rapamycin. |
| sch9-ydc | PMID:24196832 https://pmc.ncbi.nlm.nih.gov/articles/PMC3873890/; Table 1, Ydc1-9Myc and YDC1pr rows. Figures 4C, 4E and 5. | supports | Deleting SCH9 increased Ydc1-9Myc 2.9-fold (P &lt; 0.05) and YDC1 reporter activity 13.4-fold (P &lt; 0.001). In wild type, rapamycin raised the reporter 2.0-fold (P &lt; 0.05). The 2.3-fold protein change carries only the less stringent P &lt; 0.1 mark. |
| sch9-ypc | PMID:24196832 https://pmc.ncbi.nlm.nih.gov/articles/PMC3873890/; Table 1, Ypc1-9Myc and YPC1pr rows. Figures 4D, 4E and 5. | supports | Deleting SCH9 increased Ypc1-9Myc 2.4-fold (P &lt; 0.05) and YPC1 reporter activity 18.7-fold (P &lt; 0.01). In wild type, rapamycin raised the protein signal 2.2-fold (P &lt; 0.001) and the reporter 2.0-fold (P &lt; 0.01). |
| sch9-rescue | PMID:24196832 https://pmc.ncbi.nlm.nih.gov/articles/PMC3873890/; Figure 6, both promoter panels and lower panels with expanded scales. | supports | Wild-type SCH9 restored low basal activity and rapamycin induction of both reporters in the deletion strain. Activity stayed high with the 5A allele and low with 2D3E. The two variants alter five TORC1 target sites. The experiment does not measure phosphorylation of a ceramidase. |
| sch9-synthesis | PMID:24196832 https://pmc.ncbi.nlm.nih.gov/articles/PMC3873890/; Table 1, first comparison. Discussion of the synthase response. | supports | In the sch9 deletion, the LAG1 and LAC1 reporters increased 4.9-fold and 5.4-fold. The corresponding protein ratios were 1.8 with the P &lt; 0.1 mark and 1.4 without significance. The study leaves open a compensatory response in synthesis. |
| sch9-lipids | PMID:24196832 https://pmc.ncbi.nlm.nih.gov/articles/PMC3873890/; Figure 3 legend and Methods on sphingolipidomics. | supports | The authors measured lipids from exponentially growing W303-1A and JW 01 418 by mass spectrometry. They normalized to lipid phosphate and measured three independent cultures in duplicate. The figure gives means and standard deviations without significance marks. |
| sch9-bases | PMID:24196832 https://pmc.ncbi.nlm.nih.gov/articles/PMC3873890/; Figure 3A, black wild-type bars and open deletion bars. | supports | The SCH9 deletion increased the mean signals for dihydrosphingosine, phytosphingosine and phytosphingosine phosphate. Dihydrosphingosine phosphate was below detection. These are cellular pool measurements. |
| sch9-nonoh | PMID:24196832 https://pmc.ncbi.nlm.nih.gov/articles/PMC3873890/; Figure 3C, rightmost bars and y-axis. | supports | The C26 phytoceramide means are approximately 0.16 in wild type and 0.04 in the sch9 deletion, in pmol per nmol lipid phosphate. These are visual estimates from the nonhydroxylated panel. |
| sch9-oh | PMID:24196832 https://pmc.ncbi.nlm.nih.gov/articles/PMC3873890/; Figure 3D, rightmost bars. Compare the species list in Methods. | supports | The α-hydroxy C26 phytoceramide means are about 0.25 in wild type and 0.16 in the deletion, in pmol per nmol lipid phosphate. The panel identifies the hydroxylated species. The method summary lists only nonhydroxylated ceramides and gives no acyl stereochemistry. |
| sch9-local | DOI:10.1091/mbc.E13-06-0340 https://pmc-oa-opendata.s3.amazonaws.com/PMC3873890.1/supp_E13-06-0340v1_CombinedSupMats.pdf; Tables S1 and S2, JW 04 606–607 and FBp708–709. Figure S2. | supports | FBp708 expresses Isc1-GFPuv from the ISC1 promoter on pRS426. FBp709 supplies the ER marker. The separate chromosomal Isc1-9Myc comparison used two cultures and showed no clear change in abundance with SCH9 deletion or rapamycin. |
| sch9-markers | PMID:24196832 https://pmc.ncbi.nlm.nih.gov/articles/PMC3873890/; Figure 8A–B, printed overlap percentages and legend. | supports | In glucose medium, over 98% of exponentially growing cells showed ER overlap in both strains. After the diauxic shift the means were 36.6% in BY4741 and 70.2% in JW 03 038. In separate mitochondrial marker experiments, overlap fell from 58.8% to 23.5% with SCH9 deletion. The authors scored 100–150 cells per condition with three transformants. |
| sch9-switch | PMID:29496584 https://pmc.ncbi.nlm.nih.gov/articles/PMC5899942/; Methods on strains and plasmids. Results accompanying Figures 2 and 3. | supports | After switching from galactose to glucose to repress new reporter expression, the authors saw mitochondrial Isc1-GFP in almost all wild-type cells by 60 minutes of acetic acid exposure. They report only 39% in sch9 mutants at 120 minutes. This was a pYES2 fusion with a mitochondrial CFP marker. |
| sch9-fraction | PMID:29496584 https://pmc.ncbi.nlm.nih.gov/articles/PMC5899942/; Figure 4A–C and Results on the mitochondrial lipid analysis. | supports | Before acetic acid treatment, mitochondrial α-hydroxyphytoceramides were lower in BY4741 derivatives lacking ISC1, SCH9 or both. The authors compared mitochondria before and after 120 minutes. The figure legend groups chain lengths and gives no C26-specific result. |
| sch9-short | PMID:23226203 https://pmc.ncbi.nlm.nih.gov/articles/PMC3511487/; Figure 6, horizontal labels and legend. Methods on lipid measurements. | supports | The earlier CG379 study reports whole-cell responses to acetic acid at 200 minutes. It plots C16 and C18 phytoceramides and the α-hydroxy C20 species. The latter rose variably in wild type. Neither deletion strain showed that rise. This panel cannot identify a C26 response. |
| sch9-age | PMID:21707788 https://pmc.ncbi.nlm.nih.gov/articles/PMC3133821/; Table 1, Figure 3 legend and Methods on sphingolipid analysis. | supports | The isc1 deletion strain derives from BY4741. Post-diauxic cells aged in water. The authors normalized whole-cell lipid amounts to total lipid phosphate. Figure 3 distinguishes the C26 species in panels B and D from the totals in A, C and E. |
| sch9-increase | PMID:21707788 https://pmc.ncbi.nlm.nih.gov/articles/PMC3133821/; Results on chronological aging, paragraph citing Figure 3A–D and Tables S1–S2. | supports | By day 10 the isc1 mutant had more C26 dihydroceramide and C26 phytoceramide than aged wild type. The 1.5-fold and 2.8-fold increases refer to total dihydroceramides and phytoceramides. The text groups individual increases across several species. |
| sch9-decrease | PMID:21707788 https://pmc.ncbi.nlm.nih.gov/articles/PMC3133821/; Results on chronological aging, paragraph citing Table S3 and Figure 3E. | supports | At day 10 the authors report a fourfold decrease in α-hydroxy C26 phytoceramide in the isc1 mutant relative to wild type. Total α-hydroxyphytoceramides were twofold lower despite a 3.8-fold rise from the mutant baseline. Figure 3E shows the class total. |
| sch9-sw3 | PMID:24196832 https://pmc-oa-opendata.s3.amazonaws.com/PMC3873890.1/196fig3.jpg; Figure 3A, C and D, bar heights and axes | context_only | The C26 pairs in panels C and D have different vertical scales. Both means are lower in the mutant. Panel A shows more free bases. The phosphate of dihydrosphingosine lies below detection. |
| sch9-sw4 | PMID:24196832 https://pmc-oa-opendata.s3.amazonaws.com/PMC3873890.1/196fig4.jpg; Figure 4C–E, normalized immunoblot comparisons | context_only | The deletion comparisons for both ceramidases carry single stars. Only the wild-type Ydc1 rapamycin comparison among those two ceramidases uses the P &lt; 0.1 symbol. |
| sch9-sw5 | PMID:24196832 https://pmc-oa-opendata.s3.amazonaws.com/PMC3873890.1/196fig5.jpg; Figure 5A–C, promoter activity | context_only | Panel A compares basal activities across strains. Panels B and C compare drug treatment within each strain. Their scales differ. The response in wild type is absent in the two deletion reporters. |
| sch9-sw6 | PMID:24196832 https://pmc-oa-opendata.s3.amazonaws.com/PMC3873890.1/196fig6.jpg; Figure 6, promoter complementation | context_only | The lower plots expand the scale for three groups already shown above. The wild-type allele restores induction in both reporter strains. I counted each comparison once. |
| sch9-sw8 | PMID:24196832 https://pmc-oa-opendata.s3.amazonaws.com/PMC3873890.1/196fig8.jpg; Figure 8, panels A and B | context_only | Postdiauxic ER overlap increased by 33.6 percentage points in the deletion. Overlap with mitochondria fell by 35.3 points in a separate comparison. These percentages describe cells scored with each marker. |
| sch9-acid6 | PMID:23226203 https://pmc-oa-opendata.s3.amazonaws.com/PMC3511487.1/pone.0048571.g006.jpg; Figure 6, final three groups | context_only | The two nonhydroxylated phytoceramides have C16 and C18 acyl chains. The α-hydroxylated C20 group spans a break in the vertical axis. No C26 measurement appears in these groups. |
| cwh43-id | UniProtKB:P25618 https://www.uniprot.org/uniprotkb/P25618/entry; Entry P25618, genes[0], organism, sequence and cross-reference 20 (zero-based). | supports | The reviewed S288C sequence has 953 residues. CWH43 maps to YCR017C and SGD S000000610 in taxon 559292. Residue 802 is histidine. |
| cwh43-er | UniProtKB:P25618 https://www.uniprot.org/uniprotkb/P25618/entry; Subcellular location comment and GO cross-reference GO:0005789. | supports | The entry lists a multipass protein in the ER and cell membranes. The GO link to ER membrane derives electronically from the subcellular annotation. |
| cwh43-scope | GO:0120574 https://www.ebi.ac.uk/QuickGO/term/GO:0120574; GO:0120574, aspect, definition and obsolescence flag. | supports | The active biological process concerns changes to a GPI anchor after its attachment to protein. It does not specify a donor or a catalytic mechanism. |
| cwh43-loss | PMID:17761529 https://pubmed.ncbi.nlm.nih.gov/17761529/; Abstract, CWH43 disruption and split protein comparisons. | supports | Umemura and colleagues report saturated and lyso forms of phosphatidylinositol in the mutant anchors but no inositolphosphorylceramides. They found the C-terminal region necessary for ceramide remodeling and the N-terminal region stimulatory. |
| cwh43-separate | PMID:17714445 https://pubmed.ncbi.nlm.nih.gov/17714445/; Abstract, CWH43 deletion and His802 result. | supports | Ghugtyal and colleagues report loss of ceramide anchors after CWH43 deletion despite continued exchange of C18 for C26 on diacylglycerol anchors. They identify His802 as necessary for ceramide remodeling. This result does not establish the chemistry of the residue. |
| cwh43-strains | PMID:19074599 https://pmc.ncbi.nlm.nih.gov/articles/PMC2653239/; Methods, strains. Figure 5A legend, lanes 1–4. | supports | The paper places the single CWH43 and SUR2 deletions in BY4741 or BY4742 without assigning each to one parent. The wild-type microsomes in Figure 5 came from X2180. The complementation test restored Cwh43 from a plasmid in the deletion strain. |
| cwh43-rescue | PMID:19074599 https://pmc.ncbi.nlm.nih.gov/articles/PMC2653239/; Figure 5A, lanes 1, 3 and 4. Results on Cwh43. | supports | Labeled dihydrosphingosine marked multiple proteins in wild-type microsomes. The deletion lane lost detectable protein labeling. Plasmid pCWH43 restored part of the signal. The report of full restoration in intact cells has no panel here. |
| cwh43-pool | PMID:19074599 https://pmc.ncbi.nlm.nih.gov/articles/PMC2653239/; Figure 5B, extracts from reactions 1 and 3 of panel A. | supports | Both wild-type and cwh43 deletion microsomes made labeled ceramides. The lipid bands persisted after mild base treatment even in the preparation that lacked protein labeling. |
| cwh43-bases | PMID:19074599 https://pmc.ncbi.nlm.nih.gov/articles/PMC2653239/; Figure 3A, lanes 1–5 and Results on intact cells. | supports | After release from anchor peptides, the main IPC/B band persisted without Scs7 but disappeared without Sur2. The sur2 mutant showed a faster IPC/A band. Lane 1 contains free lipids. Lane 5 omits the release step. This comparison supports a hydroxylated base in IPC/B. |
| cwh43-micro | PMID:19074599 https://pmc.ncbi.nlm.nih.gov/articles/PMC2653239/; Figures 3B–C and 4B, especially Figure 3C lanes 2–5 and Figure 4B lanes 4 and 7. | supports | Wild-type microsomes produced two base-resistant anchor bands from labeled dihydrosphingosine. The sur2 deletion retained IPC/A and lost IPC/B. Acid released mostly dihydrosphingosine with traces of phytosphingosine only in wild type. The authors caution that acid can destroy phytosphingosine. |
| cwh43-site | PMID:19074599 https://pmc.ncbi.nlm.nih.gov/articles/PMC2653239/; Figure 1 and Results introducing the anchor lipid classes before Figure 3. | supports | The authors place formation of the IPC/B anchor in the ER and distinguish a later IPC/C form associated with the Golgi. These compartment assignments draw on earlier work. The microsomal assay alone does not localize each product. |
| cwh43-acyl | PMID:19074599 https://pmc.ncbi.nlm.nih.gov/articles/PMC2653239/; Figure 8A bars 5–6 and 8B bars 8–9. Results on CoA and ATP. | supports | With ATP and CoA omitted, adding C26:0-CoA raised labeling of anchor peptides from about 65% of the standard to near the standard in both panels. The authors report little effect when adding it to the complete assay. The tracer follows the base. |
| cwh43-depletion | PMID:19074599 https://pmc.ncbi.nlm.nih.gov/articles/PMC2653239/; Figure 9, bars 3–9, graph and caption. | supports | After cerulenin exposure, omitting ATP or CoA reduced incorporation. With ATP present and CoA omitted, the higher C26:0-CoA addition gave more labeling than the lower one in bars 8 and 9. The duplicate assays measured label in anchor peptides relative to the standard. |
| cwh43-anchors | PMID:21173150 https://pmc.ncbi.nlm.nih.gov/articles/PMC3057787/; Figure 3, lanes 2, 6 and 8, legend and accompanying Results. | supports | In W4Δ.SLC1-1, IPC-3 and IPC-4 together accounted for 41% of the label in released anchor lipids. The corresponding shares were 45% for W4Δ.LAC1 and 69% for SJ21R. The authors assign these bands to phytoceramide with C26:0 or hydroxylated C26:0, respectively. Mobility does not resolve stereochemistry. |
| cwh43-control | PMID:21173150 https://pmc.ncbi.nlm.nih.gov/articles/PMC3057787/; Figure 3, lanes 1 and 7–9. Discussion comparing free IPCs with GPI anchors. | supports | Lane 1 shows free lipids. The lcb1 mutant in lane 7 yielded pG1 alone. The SJ21R control without nitrous acid in lane 9 lacked the bands released in lane 8. The authors report a much larger fall in free IPC than in ceramide anchors after loss of the four known synthases. |
| cwh43-inc3 | PMID:19074599 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fae5/2653239/312f76369926/zek0030932910003.jpg; Figure 3A and C, bands alongside the free-lipid standard | context_only | Panel A compares intact cells. IPC/B persists in lane 2 and disappears in lane 3. Panel C shows only the faster of the two main bands in the sur2 deletion lanes 4 and 5. |
| cwh43-inc4 | PMID:19074599 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fae5/2653239/1ffe715db63d/zek0030932910004.jpg; Figure 4B, lanes 4 and 7 | context_only | Acid hydrolysis of the wild-type products yielded a faint phytosphingosine signal below the intense dihydrosphingosine spot. The sur2 lane lacked that lower signal. Degradation during hydrolysis limits quantitation. |
| cwh43-inc5 | PMID:19074599 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fae5/2653239/353529a91f88/zek0030932910005.jpg; Figure 5A lanes 1, 3 and 4 and matched lipid extracts in B | context_only | The cwh43 deletion loses the protein pattern. The complemented lane restores part of it. Ceramide bands remain visible in the lipid extract from the deletion reaction. |
| cwh43-inc8 | PMID:19074599 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fae5/2653239/5400f2138408/zek0030932910008.jpg; Figure 8A bars 5–6 and B bars 8–9 | context_only | Both pairs lack ATP and CoA. The acyl-CoA addition brings the signal close to the standard. Each vertical scale reports incorporation relative to the standard. |
| cwh43-inc9 | PMID:19074599 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fae5/2653239/b6380c74afcf/zek0030932910009.jpg; Figure 9, condition rows for bars 8 and 9 | context_only | The two bars share ATP addition and CoA omission after cerulenin exposure. The higher acyl-CoA addition gives more labeling. These bars do not track transfer of the acyl chain. |
| cwh43-fig3 | PMID:21173150 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1571/3057787/bfca652f2a44/zbc0131151720003.jpg; Figure 3, lanes 1–2 and 6–9, label totals and IPC percentages | context_only | The anchor totals in lanes 2 and 6 are 151 and 251 thousand counts per minute. Their IPC shares of 41% and 45% do not imply equal amounts. Lane 1 contains free lipids. Lane 9 controls release from SJ21R peptides. |
| ipc-isomers-elo2 | UniProtKB:P25358 https://rest.uniprot.org/uniprotkb/P25358.json; #/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/24 and #/comments/0. | supports | The S288C entry links ELO2 at YCR034W to SGD S000000630. It places the protein in the microsomal fatty acid elongation system. The sequence reference identifies the gene product in the deletion comparison. |
| ipc-isomers-elo3 | UniProtKB:P40319 https://rest.uniprot.org/uniprotkb/P40319.json; #/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/26 and #/comments/0. | supports | The S288C entry links ELO3 at YLR372W to SGD S000004364. It places the protein in the microsomal fatty acid elongation system. The sequence reference identifies the gene product in the deletion comparison. |
| ipc-isomers-sites | PMID:16498600 https://publications.mpi-cbg.de/Ejsing_2006_572.pdf; Experimental section, strains. Results for Figures 2 and 3. Compare Ejsing, dissertation, page 89. | supports | RH690-15D supplied the wild-type extract. The single deletions of SCS7, SUR2 and ELO3 were in BY4741. The authors list the double deletion separately. The comparison identifies selected molecular species across different strains. |
| ipc-isomers-wt | PMID:16498600 https://publications.mpi-cbg.de/Ejsing_2006_572.pdf; Figure 2B–D, IPC 44:0;4 and the ceramide phosphate fragments. Compare dissertation Figure 24. | supports | The wild-type ion at m/z 952.6897 yielded a base fragment at 378.2412 and a hydroxyacyl fragment at 411.3840. The authors assigned a C18 phytosphingosine base and a monohydroxylated C26 chain. The fragments do not specify the configuration of acyl C2. |
| ipc-isomers-scs | PMID:16498600 https://publications.mpi-cbg.de/Ejsing_2006_572.pdf; Figure 3A–B, IPC 44:0;3 and accompanying Results. Compare dissertation Figure 25 on page 57. | supports | The scs7Δ precursor at m/z 936.6937 yielded base fragments at 378.2412 and 360.2307 and an acyl ion at 395.3887. The assignment retains the three hydroxyls of the C18 base and lacks the extra oxygen on the C26 chain. |
| ipc-isomers-sur | PMID:16498600 https://publications.mpi-cbg.de/Ejsing_2006_572.pdf; Results immediately after Figure 3, four IPC backbones and Table 1. Compare dissertation pages 57–58. | supports | The authors also identify IPC 18:0;2/26:0;1 in sur2Δ and IPC 18:0;2/26:0;0 in the double deletion. The individual spectra for these two assignments are not shown. The single mutants yield different placements of the same total of three hydroxyl groups. |
| ipc-isomers-series | PMID:16498600 https://publications.mpi-cbg.de/Ejsing_2006_572.pdf; Table 2, S. cerevisiae rows for IPC, MIPC and M(IP)₂C. Compare dissertation Table 6. | supports | The relative signals for the 44:0;4 and 46:0;4 species were 100 and 63 for IPC, 100 and 80 for MIPC and 91 and 100 for M(IP)₂C. Each class has its own maximum. These are summed compositions and within-class intensities. |
| ipc-isomers-short | PMID:16498600 https://publications.mpi-cbg.de/Ejsing_2006_572.pdf; Results for Figure 2, comparison with the elo3Δ IPC. Compare dissertation pages 55–56. | supports | The authors assigned IPC 18:0;3/22:0;1 in elo3Δ. It retained the C18 base fragments of the wild-type C26 example while the acyl chain was shorter. Selection of one precursor for fragmentation does not quantify its share of the pool. |
| ipc-isomers-background | PMID:24875539 https://pmc.ncbi.nlm.nih.gov/articles/PMC4076083/; Table 1, KA31-1A, SUY12, SUY16 and SUY359. Figure 1A–B, lanes 1–4. | supports | The authors compared the parent KA31-1A with derivatives lacking Sur2, Scs7 or both. In the pathway diagram, B carries a hydroxyl at base C4 and B′ carries one at acyl C2. The chromatogram labels the shared migration region B/B′. |
| ipc-isomers-single | PMID:24875539 https://pmc.ncbi.nlm.nih.gov/articles/PMC4076083/; Figure 1B, first four lanes, and first paragraph of Results. | supports | The authors assign the complex lipid forms A and B′ to sur2Δ, A and B to scs7Δ and only A to the double deletion. These assignments use the genotypes as well as migration. The shared band alone cannot distinguish the two positions. |
| ipc-isomers-controls | PMID:24875539 https://pmc.ncbi.nlm.nih.gov/articles/PMC4076083/; Table 1 and Figure 1B, SUY65, SUY401, SUY54 and SUY434, lanes 5–8. | supports | Without Csg1 and Csh1 the authors detected IPC but neither mannosylated class. Additional loss of Sur2 left IPC-A and IPC-B′, loss of Scs7 left IPC-A and IPC-B, and loss of both left IPC-A alone. |
| ipc-isomers-totals | PMID:24875539 https://pmc.ncbi.nlm.nih.gov/articles/PMC4076083/; Figure 1B–C, alkaline treatment, detection, combined densitometry and Results. | supports | The authors quantified the sum of IPC, MIPC and M(IP)₂C after mild alkaline treatment and chromatography. This combined measure was similar across the eight strains. A similar total leaves changes in individual forms unresolved. |
| ipc-isomers-ipc | CHEBI:60245 https://www.ebi.ac.uk/chebi/backend/api/public/compound/60245/; #/definition and #/default_structure/smiles, variable substituents. | supports | The ChEBI class inositol phosphoceramide permits variation in both the base and fatty acyl group. Its head group identifies the class without specifying either chain. |
| ipc-isomers-mipc | CHEBI:25168 https://www.ebi.ac.uk/chebi/backend/api/public/compound/25168/; #/definition and #/default_structure/smiles, variable substituents. | supports | The ChEBI class mannosylinositol phosphorylceramide permits variation in both the base and fatty acyl group. Its head group identifies the class without specifying either chain. |
| ipc-isomers-di | CHEBI:62682 https://www.ebi.ac.uk/chebi/backend/api/public/compound/62682/; #/definition and #/default_structure/smiles, variable substituents. | supports | The ChEBI class inositol phosphomannosylinositol phosphoceramide permits variation in both the base and fatty acyl group. Its head group identifies the class without specifying either chain. |
| ipc-isomers-wtpool | PMID:19174513 https://faculty.fiu.edu/~noriegaf/Papers%20Proteomics/shotgun%20lipidomics%20PNAS.pdf; Page 2138, wild-type lipidome, Figure 3 and legend. | supports | In BY4741 at 24 °C, M(IP)₂C 18:0;3/26:0;1 accounted for 8.9 mol% of the lipidome. The corresponding ceramide, IPC and MIPC were 128, 14 and 6 times less abundant, respectively. These are steady-state pools. |
| ipc-isomers-temperature | PMID:19174513 https://faculty.fiu.edu/~noriegaf/Papers%20Proteomics/shotgun%20lipidomics%20PNAS.pdf; Page 2138, temperature comparison immediately before the elongation analysis. | supports | The authors report an 18-fold increase in M(IP)₂C 20:0;3/26:0;1 at 37 °C relative to 24 °C. This species has a longer base than the C18 example. The comparison cannot resolve a difference between studies using different strains and methods. |
| ipc-isomers-classes | PMID:19174513 https://faculty.fiu.edu/~noriegaf/Papers%20Proteomics/shotgun%20lipidomics%20PNAS.pdf; Page 2139, Figure 4A and Results on the two elongase deletions. | supports | Compared with BY4741, elo2Δ and elo3Δ cells contained less MIPC and M(IP)₂C and accumulated 2.4 to 9.0 times as much IPC. Panel A reports each lipid class as a proportion of the lipidome. Panel B reports composition within a class. |
| ipc-isomers-e2ipc | PMID:19174513 https://faculty.fiu.edu/~noriegaf/Papers%20Proteomics/shotgun%20lipidomics%20PNAS.pdf; Page 2139, Figure 4B, left panel, blue bars. | supports | The elo2Δ cells contained IPC with an 18:0;3 base and shorter 16:0;0 or 18:0;0 acyl groups. The authors found no corresponding mannosylated products. The comparison measures cellular abundance and leaves individual enzyme rates open. |
| ipc-isomers-e2other | PMID:19174513 https://faculty.fiu.edu/~noriegaf/Papers%20Proteomics/shotgun%20lipidomics%20PNAS.pdf; Page 2139, Figure 4B, center and right panels, blue bars. | supports | With ELO2 deleted, 18:0;3/26:0;1 remained the most abundant species in each of MIPC and M(IP)₂C. The relative proportions differ between the two classes. |
| ipc-isomers-e3ipc | PMID:19174513 https://faculty.fiu.edu/~noriegaf/Papers%20Proteomics/shotgun%20lipidomics%20PNAS.pdf; Page 2139, Figure 4B, left panel, cyan bars and Results below the plot. | supports | IPC 18:0;3/22:0;1 gave the largest share of IPC in elo3Δ. The peak represents a shorter acyl chain than the dominant C26 form in wild type. The hydroxyl count does not establish the configuration at acyl C2. |
| ipc-isomers-e3plot | PMID:19174513 https://faculty.fiu.edu/~noriegaf/Papers%20Proteomics/shotgun%20lipidomics%20PNAS.pdf; Page 2139, Figure 4B, center panel, cyan bars for MIPC 18:0;3/22:0;1 and 18:0;3/24:0;1. | supports | The longer cyan bar aligns with the C22 row and reaches approximately 72% of MIPC. The C24 bar reaches about 28%. This order disagrees with the statement in the Results. |
| ipc-isomers-e3text | PMID:19174513 https://faculty.fiu.edu/~noriegaf/Papers%20Proteomics/shotgun%20lipidomics%20PNAS.pdf; Page 2139, final lines of the left column continuing at the top of the right column. Compare Figure 4B. | supports | The text names 18:0;3/24:0;1 as the predominant species of both MIPC and M(IP)₂C in elo3Δ. The right panel supports that reading for M(IP)₂C. The middle panel gives the larger MIPC share to 18:0;3/22:0;1. |
| ipc-isomers-e3di | PMID:19174513 https://faculty.fiu.edu/~noriegaf/Papers%20Proteomics/shotgun%20lipidomics%20PNAS.pdf; Page 2139, Figure 4B, right panel, cyan bars. | supports | The largest M(IP)₂C share in elo3Δ corresponds to 18:0;3/24:0;1. A substantial 18:0;3/22:0;1 signal is also visible. These proportions refer only to molecules within this class. |
| ipc-isomers-sheet | PMID:36638172 https://pmc.ncbi.nlm.nih.gov/articles/PMC9839339/; Figure 5 and yeast strains. Dataset archive, add8579_Dataset_S3.xlsx, pmol data and molp data, row 2. Compare supplemental dataset list. | supports | The workbook labeled S3 contains the untreated WT-A, WT-B, Elo3-A and Elo3-B columns and separate aureobasidin A samples. The supplement list puts this comparison under S2. I used the workbook headers and kept blank cells distinct from measured values. |
| ipc-isomers-s3ipc | PMID:36638172 https://pmc.ncbi.nlm.nih.gov/articles/PMC9839339/; Dataset archive, S3, molp data, D–E and H–I, rows 162, 165 and 169. | supports | Mean IPC 44:0;4 fell from 1.1174 to 0.0158 mol% between the two untreated wild-type and two elo3Δ samples. IPC 40:0;4 averaged 1.0873 mol% in the mutant. The labels give total carbons without specifying how they divide between the chains. |
| ipc-isomers-s3mi | PMID:36638172 https://pmc.ncbi.nlm.nih.gov/articles/PMC9839339/; Dataset archive, S3, molp data, D–E and H–I, rows 220, 222 and 224. Compare subspecies (mol%), D224. | supports | MIPC 40:0;4 exceeded 42:0;4 in both untreated elo3Δ samples. The means were 0.0357 and 0.0317 mol%. Both raw mutant cells for 44:0;4 were blank despite a zero in the summary. The sums do not identify the acyl lengths independently. |
| ipc-isomers-s3di | PMID:36638172 https://pmc.ncbi.nlm.nih.gov/articles/PMC9839339/; Dataset archive, S3, molp data, D–E and H–I, rows 212, 214 and 216. | supports | In untreated elo3Δ samples, M(IP)₂C 42:0;4 exceeded 40:0;4 in both columns, averaging 0.1614 against 0.0997 mol%. The 44:0;4 species fell from a mean of 1.7681 mol% in wild type to 0.0498 mol% in the mutant. |
| ipc-isomers-tat1 | PMID:24875539 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e530/4076083/d5cb00fbca31/1343fig1.jpg; Figure 1A–C, original 1343fig1.jpg, lanes 1–8 and combined quantification. | context_only | The authors mark the IPC B and B′ forms at the same position. The four strains lacking Csg1 and Csh1 lack the M(IP)₂C band and retain IPC. Panel C combines IPC, MIPC and M(IP)₂C. |
| ipc-isomers-thesis | C. S. Ejsing, Molecular characterization of the lipidome by mass spectrometry, TU Dresden, 2007 https://webdoc.sub.gwdg.de/ebook/dissts/Dresden/Ejsing2007.pdf; Pages 54–58, Figures 24–25 and Table 5. Table 6 on page 63 and strain information on page 89. Compare PMID:16498600, Figures 2–3 and Tables 1–2. | context_only | The base fragment at 378.2412 occurs in both the wild-type and scs7 spectra. The acyl fragments differ by about 16 mass units. The dissertation reports the sur2 and double mutant assignments without displaying their spectra. These observations overlap the journal study. |
| ipc-isomers-pnascore | PMID:19174513 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A19174513+AND+SRC%3AMED&amp;format=json&amp;resultType=core; Europe PMC MED record, resultList.result[0], identifiers and publication details. | context_only | The article indexed as PMC2650121 is the PNAS report with DOI 10.1073/pnas.0811700106. I used the journal PDF for the class denominators and the disagreement between the text and Figure 4B. |
| sc-ceramidase-background | PMID:42947429 https://pmc.ncbi.nlm.nih.gov/articles/PMC13714454/; Table 1, S. cerevisiae section, BY4742 and Scypc1∆ydc1∆ rows. Compare Figure 4A and B. | supports | The parent was BY4742. In the double deletion LEU2 replaced YPC1 and HIS3 replaced YDC1. The panel comparing copy number used the parental background. The comparison in the double deletion used high-copy plasmids. |
| sc-ceramidase-vectors | PMID:42947429 https://pmc-oa-opendata.s3.amazonaws.com/PMC13714454.1/MBT2-19-e70460-s001.docx; Supplementary Table S1, YCpU and YEpU rows for FLAG-ScYPC1 and FLAG-ScYDC1. Compare Table 1. | supports | The authors list FLAG-tagged S. cerevisiae Ypc1 and Ydc1 under GAL10 control on both centromeric and high-copy vectors. The empty-vector controls in Figure 4A differ between the two series. |
| sc-ceramidase-wild | PMID:42947429 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d544/13714454/7caeffe93b43/MBT2-19-e70460-g007.webp; Figure 4A, standard and two ScWT lane groups. Results paragraph describing the two vector types. | supports | The authors report stronger dihydrosphingosine and phytosphingosine signals in BY4742 expressing extra Ypc1 or Ydc1 than in vector controls. The effect was more apparent with high-copy plasmids. These whole-cell TLC comparisons lack a rate measurement. |
| sc-ceramidase-addback | PMID:42947429 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d544/13714454/7caeffe93b43/MBT2-19-e70460-g007.webp; Figure 4B, left-hand standards, ScWT, two double mutants and the EV and ScYPC1 lanes of isolate 1. | supports | Both double-deletion isolates have weak free-base signals. In isolate 1 the ScYPC1 lane shows distinct bands at the positions of dihydrosphingosine and phytosphingosine compared with empty vector. The assay does not identify the parent lipid of either base. |
| sc-ceramidase-ydlane | PMID:42947429 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d544/13714454/7caeffe93b43/MBT2-19-e70460-g007.webp; Figure 4B, ScYDC1 between ScYPC1 and YlYXC1, compared with EV and the standards. | supports | The ScYDC1 lane in the double mutant has a visible band at the dihydrosphingosine position. The lower phytosphingosine band is much less distinct than in the ScYPC1 lane. The panel provides no calibrated comparison of enzyme abundance or turnover. |
| sc-ceramidase-rows | PMID:42947429 https://pmc.ncbi.nlm.nih.gov/articles/PMC13714454/; Table 1, final BY4742 derivatives. Compare Figure 4B and C and their legend. | supports | The ScYPC1 lanes occur in both the double-mutant lipid panel and the microsome panel. Table 1 lists both ScYPC1 plasmids in the parental strain and an ScYDC1 transformant of the double deletion, but omits a separate ScYPC1 transformant row for the double deletion. |
| sc-ceramidase-blot | PMID:42947429 https://pmc-oa-opendata.s3.amazonaws.com/PMC13714454.1/MBT2-19-e70460-s001.docx; Supplementary Figure S7D, Coomassie and anti-FLAG panels and legend. | supports | In double-deletion microsomes the ScYPC1 lane shows anti-FLAG signal relative to vector. The blot includes the native and recoded Yarrowia constructs. It lacks a matched ScYDC1 lane and cannot normalize a comparison of the two S. cerevisiae enzymes. |
| sc-ceramidase-panel | PMID:42947429 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d544/13714454/7caeffe93b43/MBT2-19-e70460-g007.webp; Figure 4C, three substrate triplets and standards. See the microsome assay methods. | supports | The microsome panel compares empty vector, ScYPC1 and a recoded Yarrowia enzyme. The three substrates carry fluorescent C12 acyl chains on different bases. The measured product is the labeled fatty acid. The panel contains no ScYDC1 triplet. |
| sc-ceramidase-contrast | PMID:42947429 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d544/13714454/7caeffe93b43/MBT2-19-e70460-g007.webp; Figure 4C, NBD-C12-FA row under PHC in each triplet. Compare Results on substrate preference. | supports | The clearest product at the fatty acid standard position in the phytoceramide lanes is under optYXC1. The ScYPC1 signal is faint. The authors describe similar substrate preference, but the panel does not give substrate-specific rates for ScYpc1. |
| sc-ceramidase-cal | PMID:42947429 https://pmc-oa-opendata.s3.amazonaws.com/PMC13714454.1/MBT2-19-e70460-s001.docx; Supplementary Figure S8A, NBD-C12-FA standard lanes and fitted line. Compare Figure 4C. | supports | The fatty acid calibration covers 0.1 to 1.0 nmol and gives R² of 0.993. Figure 4C reports no corresponding numerical lane intensities. This calibration cannot yield a turnover rate for either S. cerevisiae enzyme from the printed panel. |
| sc-ceramidase-species | PMID:42947429 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d544/13714454/7caeffe93b43/MBT2-19-e70460-g007.webp; Figure 4D–F and legend. Compare the ScYPC1 control in Figure 4C. | supports | The amino acid substitutions, pH series and heat controls concern the Yarrowia enzyme expressed in yeast. The pH 11 maximum belongs to that construct. These panels do not establish a pH optimum for Ypc1 or Ydc1. |
| sc-ceramidase-growth | PMID:42947429 https://pmc-oa-opendata.s3.amazonaws.com/PMC13714454.1/MBT2-19-e70460-s001.docx; Supplementary Figure S5A, three strain rows at days 3 and 4. See also Figure 3A. | supports | At 50 µM phytosphingosine the double deletion grew farther across the dilution series than either BY4742 control, including the strain with restored HIS3 and LEU2. At 100 µM growth was confined to the first spot in all three rows. Growth cannot identify the substrate of either enzyme. |
| sc-ceramidase-oldgrowth | PMID:24866405 https://pubmed.ncbi.nlm.nih.gov/24866405/; Manuscript p. 7, Figure 4c and immediately following Results paragraph. | supports | The authors reported similar growth of wild type and the double deletion at 20 µM phytosphingosine. This comparison differs in dose and medium from the BY4742 marker control. It does not establish an individual ceramidase activity. |
| sc-ceramidase-profile | PMID:42947429 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d544/13714454/ac8dc98f6426/MBT2-19-e70460-g001.webp; Figure 3B, IPC panel, rightmost two lanes and legend. | supports | The two S. cerevisiae extracts retain a prominent IPC-C band and weaker mannosylated species after two extractions. The assignments rely on migration. The double deletion cannot resolve an individual enzyme or the location of a hydroxyl group. |
| sc-ceramidase-profile2 | PMID:24866405 https://pubmed.ncbi.nlm.nih.gov/24866405/; Manuscript p. 7, Figure 4a, untreated bars and caption. | supports | The untreated wild type and double deletion retain IPC and MIPC. The axis reports molar fractions of monitored lipids. The authors measured two biological replicates twice each. An abundance measurement and incorporation of labeled palmitate address different questions. |
| sc-ceramidase-label | PMID:10900202 https://doi.org/10.1074/jbc.M003683200; Page 31373, Results on ceramidase activity in cells. Figure 5 and its legend on p. 31374. | supports | The tracer was C6 dihydroceramide with tritium at C4 and C5 of the base. The paired lanes compare a yor1 deletion carrying pYES2, pYES2-YPC1 or pYES2-YDC1. Total lipids were separated by TLC alongside assignments based on standards. |
| sc-ceramidase-bases | PMID:10900202 https://doi.org/10.1074/jbc.M003683200; Figure 5, p. 31374, DHS and PHS positions. See the preceding Results on p. 31373. | supports | The authors report labeled dihydrosphingosine and phytosphingosine after expression of YDC1 or YPC1. The DHS signal is particularly apparent in the YDC1 lanes. The tracer already carries a dihydroxy base. Label in phytosphingosine therefore requires further chemistry. |
| sc-ceramidase-phos | PMID:10900202 https://doi.org/10.1074/jbc.M003683200; Figure 5, p. 31374, two lowest assignments. See the list of products on p. 31373. | supports | The authors assign radioactivity near the origin to dihydrosphingosine 1-phosphate and phytosphingosine 1-phosphate. They report increased breakdown with either ceramidase. The two bands are close together. The figure gives no individual phosphate concentrations or kinase assignments. |
| sc-ceramidase-deletions | PMID:10900202 https://doi.org/10.1074/jbc.M003683200; Table I, p. 31370, Figure 8, p. 31376, and Results on p. 31374. | supports | The palmitate tracer series compares JK9-3d, the YPC1 deletion, the YDC1 deletion and the double deletion. The authors report lower labeling of both base phosphates after either deletion. The displayed panel labels complex sphingolipids and lacks separate phosphate assignments. |
| sc-ceramidase-ipc | PMID:10900202 https://doi.org/10.1074/jbc.M003683200; Figure 8, p. 31376, the two arrows for IPC. See the Results on p. 31374. | supports | In the palmitate tracer experiment the upper IPC band is darker in the deletion lanes, especially the double deletion. The two IPC bands migrate differently. Their combined signal cannot identify which enzyme supplied the ceramide. |
| sc-ceramidase-mipc | PMID:10900202 https://doi.org/10.1074/jbc.M003683200; Figure 8, p. 31376, MIPC band below the IPC doublet. See the Results on p. 31374. | supports | The authors report increased palmitate labeling of MIPC after deletion of either ceramidase. The MIPC band is clearest in the double mutant. Neither the image nor the text supplies an absolute concentration for either single deletion. |
| sc-ceramidase-response | PMID:10900202 https://doi.org/10.1074/jbc.M003683200; Figure 7B, p. 31376, paired plates. Compare Results on p. 31374. | supports | At 25 µM phytosphingosine the YPC1 transformant grew farther across the dilution series than the YDC1 transformant. The Results describe slight protection by YDC1 while the figure caption credits protection to YPC1 alone. The plates measure growth under overexpression. |
| sc-ceramidase-mass | PMID:27008706 https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5008273/fullTextXML; Figure 2C, E and F, legend and last category on each horizontal axis. | supports | The authors mark differences in dihydrosphingosine 1-phosphate for Ypc1 versus C27F and for the single and double deletions versus their controls. The bars lie near the baseline on different scales. The reported values are relative to total phosphate and do not trace the source of the base. |
| sc-ceramidase-double | PMID:27008706 https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5008273/fullTextXML; Figure 2E and F, PHS, DHS and PHS-1P bars and significance marks. | supports | The YPC1 deletion alone increased phytosphingosine. The double deletion reduced both free bases and phytosphingosine 1-phosphate. The latter comparison cannot assign the decrease to Ydc1 alone. The bars show means and standard deviations for three measurements. |
| sc-ceramidase-precursor | RHEA:38888 https://www.rhea-db.org/rhea/38888; Release 142, products on side 38887_R, participant 38887_compound_4315. | supports | Hydrolysis of N-hexanoylsphinganine yields one sphinganine, CHEBI:57817. This base lacks the additional C4 hydroxyl of phytosphingosine. |
| sc-ceramidase-sur | RHEA:33520 https://www.rhea-db.org/rhea/33520; Directed reaction 33520, substrates and products of master 33519. | supports | The hydroxylation equation consumes one sphinganine, CHEBI:57817, and yields one phytosphingosine, CHEBI:64124. It does not specify the source of the sphinganine. |
| sc-ceramidase-order | PMID:9368039 https://pubmed.ncbi.nlm.nih.gov/9368039/; Discussion, p. 29708, right column, substrate for Sur2p. | supports | The yeast genetics leave two possible sites of hydroxylation, the free dihydroxy base and its N-acyl derivative. Detection of labeled phytosphingosine alone cannot distinguish these routes. |
| sc-ceramidase-kin | RHEA:15466 https://www.rhea-db.org/rhea/15466; Directed reaction 15466, sides 15465_L and 15465_R. | supports | The kinase reaction consumes sphinganine, CHEBI:57817, with ATP and produces sphinganine 1-phosphate, CHEBI:57939. The reaction specifies neither the supplying ceramidase nor the kinase isozyme. |
| sc-ceramidase-split | PMID:9677363 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A9677363+AND+SRC%3AMED&amp;resultType=core&amp;format=json&amp;pageSize=1; Abstract, kinase activities and substrate comparisons. | supports | Both Lcb4 and Lcb5 accepted dihydrosphingosine and phytosphingosine. Lcb4 accounted for 97% of measured yeast kinase activity. The authors found no detectable long-chain base phosphates in log-phase cells without Lcb4. These measurements do not assign a fraction of the C6 tracer to either enzyme. |
| sc-ceramidase-enzyme | PMID:25345524 https://pubmed.ncbi.nlm.nih.gov/25345524/; Methods, preparation of radiolabeled long-chain base phosphates and purification of 3xFLAG-Lcb4. | supports | The authors prepared labeled phosphates from the supplied free bases using purified, soluble 3xFLAG-Lcb4 from an akr1 deletion. The substrate preparation did not include a ceramidase. |
| sc-ceramidase-dform | CHEBI:57939 https://www.ebi.ac.uk/chebi/CHEBI:57939; ChEBI 255, formula, label and charge for CHEBI:57939. Compare CHEBI:57817. | supports | The modeled sphinganine 1-phosphate is the C18 monoanion C18H39NO5P. The tracer study reports a chromatographic assignment. The formal charge follows the ChEBI entry. |
| sc-ceramidase-pform | CHEBI:64795 https://www.ebi.ac.uk/chebi/CHEBI:64795; ChEBI 255, formula, label and charge for CHEBI:64795. Compare CHEBI:64124 and CHEBI:57939. | supports | The modeled phytosphingosine 1-phosphate is the C18 monoanion C18H39NO6P. It contains one more oxygen than the corresponding sphinganine phosphate. The pool measurements do not resolve all chain variants. |
| sc-ceramidase-alignment | PMID:42947429 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d544/13714454/6e41aaf7af05/MBT2-19-e70460-g004.webp; Figure 2A, first two rows. Compare the C-terminal boxes and the protein names in B and C. | supports | The two yeast sequences end in KKEK and KKNN. Panels B and C concern localization and modeling of the Yarrowia protein. They do not measure binding or turnover by either S. cerevisiae protein. |
| sc-ceramidase-ypc | UniProtKB:P38298 https://rest.uniprot.org/uniprotkb/P38298.json; Sequence version 1, positions 83–87, 98, 241–245 and 313–316. Compare Figure 2A. | supports | The 316-residue Ypc1 entry has the boxed serine and histidine motif beginning at Ser83, Asp98 and the second histidine motif beginning at His241. Its final four residues are KKEK. Sequence correspondence does not demonstrate catalysis. |
| sc-ceramidase-ydc | UniProtKB:Q02896 https://rest.uniprot.org/uniprotkb/Q02896.json; Sequence version 1, positions 82–86, 97, 241–245 and 314–317. Compare Figure 2A. | supports | The 317-residue Ydc1 entry has the first motif at Ser82, the aligned aspartate at position 97 and the second histidine motif beginning at His241. Its final four residues are KKNN. The alignment cannot assign the substrate preference. |
| scs7-b5-direction | RHEA:46681 https://www.rhea-db.org/rhea/46681; Rhea 142 RDF, 46681 substrates and products, compare the inverse reaction 46682. | supports | Direction 46681 takes substrates from 46680_L and products from 46680_R. One NADH reduces two ferric cytochrome b5 equivalents. The inverse direction uses the ferrous form and NAD⁺. |
| scs7-b5-ferric | RHEA:46681 https://www.rhea-db.org/rhea/46681; 46680_L, contains2, Participant_46680_compound_10439, Compound_10439 and reactive part 10439_rp1. | supports | The two ferric cytochrome b5 equivalents each have an Fe(III) center (CHEBI:29034). The generic participant includes the protein. The iron accounts for the change in charge. |
| scs7-b5-ferrous | RHEA:46681 https://www.rhea-db.org/rhea/46681; 46680_R, contains2, Participant_46680_compound_10438, Compound_10438 and reactive part 10438_rp1. | supports | The product side counts two equivalents of reduced cytochrome b5. Each protein-bound reactive center is Fe(II) (CHEBI:29033). |
| scs7-b5-nadh | RHEA:46681 https://www.rhea-db.org/rhea/46681; 46680_L, Participant_46680_compound_1650, Compound_1650, ChEBI, formula and charge. | supports | The single reduced nucleotide is NADH(2−), CHEBI:57945, with formula C21H27N7O14P2 and charge −2. |
| scs7-b5-nad | RHEA:46681 https://www.rhea-db.org/rhea/46681; 46680_R, Participant_46680_compound_3484, Compound_3484, ChEBI, formula and charge. | supports | One oxidized nucleotide appears as CHEBI:57540. Its formula is C21H26N7O14P2 and its net charge is −1. |
| scs7-b5-proton | RHEA:46681 https://www.rhea-db.org/rhea/46681; 46680_R, Participant_46680_compound_3249, Compound_3249, ChEBI and charge. | supports | The product side also contains one proton (CHEBI:15378). The charge totals +4 on each side when the two heme irons represent the reactive parts of the carriers. |
| scs7-b5-acyl | RHEA:33664 https://www.rhea-db.org/rhea/33664; 33663_L and 33663_R in direction 33664, compounds 10438, 10439 and 3249, and the two ceramides. | supports | The acyl hydroxylation takes two ferrous cytochrome b5 equivalents and two protons per C26 phytoceramide and yields two ferric equivalents. The identity of the carrier protein is unspecified. |
| scs7-b5-backbone | RHEA:33600 https://www.rhea-db.org/rhea/33600; 33599_L and 33599_R in direction 33600, carrier and proton coefficients and product CHEBI:52980. | supports | Hydroxylation of the long-chain base in C26 dihydroceramide uses two reduced cytochrome b5 equivalents and two protons. It yields C26 phytoceramide and two oxidized equivalents. |
| scs7-b5-construct | PMID:26515067 https://pubmed.ncbi.nlm.nih.gov/26515067/; PMC4705972, Experimental Procedures, expression constructs and syringomycin E assay. Compare Figure 3C, WT, EV and ΔN95. | supports | The deletion removes Scs7 residues 2–95. The authors compared tagged full-length and truncated Scs7 expressed from pRS316-ADH1 in a BY4742 derivative lacking SCS7. The assay compares colony growth with and without syringomycin E. |
| scs7-b5-truncation | PMID:26515067 https://pubmed.ncbi.nlm.nih.gov/26515067/; PMC4705972, Figure 3C and Discussion, paragraph on sensitivity of the Δ95 construct. | supports | Yeast expressing the truncated protein remained sensitive to syringomycin E despite loss of the fused cytochrome b5 domain. The authors proposed that an endogenous source of cytochrome b5 could substitute. The assay did not identify that source. |
| scs7-b5-limit | PMID:26515067 https://pubmed.ncbi.nlm.nih.gov/26515067/; PMC4705972, Results, paragraph introducing Figure 3C, choice of assay and interpretation of growth. | supports | The authors used a whole-cell phenotype because they could not readily reconstitute the electron transport chain with the hydrophobic substrate. They did not measure hydroxylation in vitro. |
| scs7-b5-locus | Entrez:855612 https://www.ncbi.nlm.nih.gov/gene/855612; Entrezgene 855612, Gene-ref locus and locus-tag, Dbtag SGD, genomic commentary and peptide product. | supports | The S288C CYB5 locus YNL111C carries the SGD identifier S000005055. Its RefSeq protein product is NP_014288.3. |
| scs7-b5-entry | UniProtKB:P40312 https://rest.uniprot.org/uniprotkb/search?query=%28accession%3AP40312%29&amp;format=json; UniProtKB entry 187, results[0], organism, genes and cross-references for RefSeq, GeneID and SGD. | supports | Reviewed yeast protein P40312 is the CYB5 product in S288C (taxon 559292). YNL111C, NP_014288.3, GeneID 855612 and SGD S000005055 agree across the two records. |
| scs7-b5-site | UniProtKB:P40312 https://rest.uniprot.org/uniprotkb/search?query=%28accession%3AP40312%29&amp;format=json; UniProtKB entry 187, features, domain 2–78 and binding sites at residues 37 and 61. | supports | The cytochrome b5 domain has two predicted axial ligands of heme iron at positions 37 and 61. Both annotations come from rule PRU00279. The entry identifies heme as CHEBI:30413. |
| scs7-b5-protein | PMID:6337556 https://europepmc.org/article/MED/6337556; Europe PMC MED 6337556, resultList.result[0].abstractText, intact preparation and comparison with purified reductase. | supports | Intact cytochrome b5 from yeast microsomes interacted effectively with intact NADH-dependent cytochrome b5 reductase from yeast or rabbit microsomes in dilute detergent. The comparison did not involve a ceramide substrate. |
| scs7-b5-fragment | PMID:6337556 https://europepmc.org/article/MED/6337556; Europe PMC MED 6337556, resultList.result[0].abstractText, tryptic digestion and absorption spectra. | supports | The hydrophilic fragment retained heme and the spectral features of the intact protein. It interacted poorly with reductase after the hydrophobic tail was removed. |
| scs7-b5-strains | PMID:37440478 https://pmc.ncbi.nlm.nih.gov/articles/PMC10471228/; PMC10471228, iyad129-s1.1, Yeast strains and plasmids, genetic analyses and colocalization strain. | supports | The study used a BY4741 deletion collection and an ncr1 deletion in Y7092. The authors made double mutants by synthetic genetic array analysis. Microscopy used a separate strain bearing CYB5-GFP and NCR1-mScarlet-I. |
| scs7-b5-method | PMID:37440478 https://pmc.ncbi.nlm.nih.gov/articles/PMC10471228/; PMC10471228, iyad129-F5, legend to Figure 5a, polar lipid collection, normalization and statistics. | supports | Postdiauxic polar lipids were measured by UHPLC-MS and normalized to total lipid. The authors report six biological replicates, mean and standard deviation, Brown–Forsythe and Welch tests and Games–Howell comparisons. |
| scs7-b5-mipc | PMID:37440478 https://pmc.ncbi.nlm.nih.gov/articles/PMC10471228/; PMC10471228, Figure 5a(4) and iyad129-s2.8, MIPC comparisons with wild type and the single deletions. | supports | MIPC was lower in cyb5Δ than in wild type (P = 0.009). The double deletion had more MIPC than wild type (P = 0.016), ncr1Δ (P = 0.0104) and cyb5Δ (P = 0.0007). |
| scs7-b5-mip2c | PMID:37440478 https://pmc.ncbi.nlm.nih.gov/articles/PMC10471228/; PMC10471228, Figure 5a(5) and iyad129-s2.8, final M(IP)2C comparisons with wild type. | supports | The M(IP)₂C signal was lower than wild type in cyb5Δ (P = 0.0022), ncr1Δ (P = 0.032) and the double deletion (P = 0.0028). |
| scs7-b5-imaging | PMID:37440478 https://pmc.ncbi.nlm.nih.gov/articles/PMC10471228/; PMC10471228, iyad129-s1.15 and iyad129-s2.11, Figure 7, Cyb5-GFP channel and merged image. | supports | The authors assigned Cyb5-GFP fluorescence to the ER membrane and Ncr1-mScarlet to the vacuolar membrane in confocal images of the doubly tagged strain. They observed overlap at the interface. |
| scs7-b5-bars | PMID:37440478 https://pmc.ncbi.nlm.nih.gov/articles/PMC10471228/#iyad129-F5; PMC10471228, Figure 5a, panels 1, 4 and 5, bars in the order WT, ncr1Δ, cyb5Δ and double mutant. | supports | The double mutant has the tallest ceramide and MIPC bars. The cyb5 single mutant has the shortest MIPC bar. All three mutant bars for M(IP)₂C fall below wild type. The grouped asterisks alone cannot specify the P value for each comparison. |
| scs7-b5-channels | PMID:37440478 https://pmc.ncbi.nlm.nih.gov/articles/PMC10471228/#iyad129-F7; PMC10471228, Figure 7, separate green and red channels and merged image. | supports | Cyb5-GFP surrounds parts of the cell periphery and internal structures. The green and red signals overlap in parts of the merged field. This image lacks an Scs7 channel. |
| sph-direction-reduction | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 https://current.geneontology.org/products/json/noctua-models-json.tgz; ./YeastPathways_SPHINGOLIPID-SYN-PWY-1.json#/individuals/174, rdfs:label and facts 53, 90, 92, 107 and 181. | supports | The label points from right to left. The input facts put the ketobase, NADPH and a proton on the reactant side. The output facts identify sphinganine and NADP. The arrow and the material roles agree. |
| sph-direction-reductase | RHEA:22642 https://www.rhea-db.org/rhea/22642; Rhea 142, direction table for 22640 and RDF 22642, substrates, products and equation. | supports | The right-to-left member of the 22640 family takes substrates from side 22640_R and yields products on 22640_L. The equation for 22642 itself prints the reduction with reactants first. |
| sph-direction-ydc | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 https://current.geneontology.org/products/json/noctua-models-json.tgz; ./YeastPathways_SPHINGOLIPID-SYN-PWY-1.json#/individuals/0, rdfs:label, and facts 51, 136, 154, 164 and 182. | supports | The equation associated with Ydc1 has a two-way arrow. The input facts specify a phytoceramide and water. The output facts specify a hydroxy fatty acid and phytosphingosine. The facts describe the hydrolytic direction and give no rate for the reverse reaction. |
| sph-direction-ypc | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 https://current.geneontology.org/products/json/noctua-models-json.tgz; ./YeastPathways_SPHINGOLIPID-SYN-PWY-1.json#/individuals/256, type GO:0017040, and facts 3, 91, 131, 148 and 159. | supports | The activity associated with Ypc1 has a hydrolase name and no equation label. Its inputs are water and a phytoceramide. Its outputs are a hydroxy fatty acid and phytosphingosine. These roles match the hydrolytic direction of the Ydc1 instance. |
| sph-direction-cleave | RHEA:33756 https://www.rhea-db.org/rhea/33756; Rhea 142, 33756, substrates 33755_L and products 33755_R. Check contains1 and the four compound accessions. | supports | Hydrolysis consumes CHEBI:65107 and one water. The products are phytosphingosine and hexadecanoate. The substrate has a C16 acyl chain without a 2-hydroxy group. |
| sph-direction-form | RHEA:33757 https://www.rhea-db.org/rhea/33757; Rhea 142, 33757, substrates 33755_R and products 33755_L. Check contains1 and the four compound accessions. | supports | The equation starts with phytosphingosine and free hexadecanoate. It produces one C16 phytoceramide and one water. Each participant has the opposite role to its role in 33756. |
| sph-direction-mixture | PMID:10900202 https://doi.org/10.1074/jbc.M003683200; Experimental Procedures, pp. 31370–31371, measurement of reverse activity. | supports | The authors incubated microsomes with 0.3 nmol of labeled free palmitic acid and 5 nmol of either phytosphingosine or dihydrosphingosine. They measured incorporation into ceramide after two hours at 30 °C. |
| sph-direction-contrast | PMID:10900202 https://doi.org/10.1074/jbc.M003683200; Results, pp. 31374–31375, Figure 6A versus 6B, overexpression and vector controls. | supports | With phytosphingosine, the authors report about 30 times the vector activity for YPC1 and no increase for YDC1. With dihydrosphingosine they report a threefold increase for YDC1. The first comparison tests synthesis of C16 phytoceramide, not its hydrolysis. |
| isc1-lipid-identity | UniProtKB:P40015 https://rest.uniprot.org/uniprotkb/P40015.json; #/primaryAccession, #/genes/0 and #/organism/taxonId | supports | The S288C reference protein P40015 corresponds to ISC1 (YER019W). The accession identifies the native sequence used as the graph endpoint. |
| isc1-lipid-rx | UniProtKB:P40015 https://rest.uniprot.org/uniprotkb/P40015.json; #/comments/2/reaction and #/comments/2/physiologicalReactions/0 | supports | The reviewed MIPC phospholipase annotation gives RHEA:55697 for the hydrolytic direction. The reaction removes the phosphorylated head group from MIPC. |
| isc1-lipid-input | RHEA:55697 https://www.rhea-db.org/rhea/55697; Rhea 142, 55696_L, Participant_55696_compound_14233, Compound_14233, chebi. | supports | MIPC, represented by CHEBI:64997, occurs on the substrate side of RHEA:55697. |
| isc1-lipid-assay | PMID:11006294 https://www.sciencedirect.com/science/article/pii/S0021925819559270; Table I, MIPC row and Results on yeast inositol phosphosphingolipids. | supports | Yeast lysates with extra ISC1 hydrolyzed labeled MIPC purified from yeast. The authors report 510 times the activity of vector controls. The deletion lysate gave zero in the MIPC row. |
| isc1-lipid-response | DOI:10.1074/jbc.M007721200 https://ars.els-cdn.com/content/image/1-s2.0-S0021925819559270-gr6_lrg.jpg; Figure 6A and B, MIPC activity versus PS and Hill plot. | supports | The activity rose from near zero without PS to about 0.46 nmol per μg per hour at the highest PS fraction plotted. The fitted line in panel B has slope 1.979. |
| isc1-lipid-series | DOI:10.1074/jbc.M007721200 https://ars.els-cdn.com/content/image/1-s2.0-S0021925819559270-gr6_lrg.jpg; Figure 6C and D, filled squares and open circles. | supports | The highest PS series gave greater MIPC hydrolysis than the lowest at all five substrate fractions. The reciprocal lines have different vertical intercepts. These measurements concern apparent activity in the assay mixture. |
| isc1-lipid-bars | DOI:10.1074/jbc.M007721200 https://ars.els-cdn.com/content/image/1-s2.0-S0021925819559270-gr6_lrg.jpg; Figure 6E, minus, PS, PI, PC, PE, PA and CL bars and caption. | supports | At the common lipid concentration, the PS, PI and CL bars read approximately 0.53, 0.23 and 0.13 nmol per μg per hour. The no-addition bar was near zero. PC, PE and PA were each below 0.05. The panel has no PG bar. |
| isc1-lipid-flag | PMID:12244059 https://pubmed.ncbi.nlm.nih.gov/12244059/; #/resultList/result/0/abstractText, FLAG construct and lipid overlay. | supports | The authors tested FLAG-tagged yeast Isc1. Activity increased with increasing phosphatidylserine, cardiolipin or phosphatidylglycerol. They report direct interaction with all three lipids in overlay assays. |
| isc1-lipid-domain | PMID:12244059 https://pubmed.ncbi.nlm.nih.gov/12244059/; #/resultList/result/0/abstractText, deletions and transfer to GFP. | supports | The second transmembrane segment and C-terminal region were required for PS binding in the deletion series. Together these regions conferred PS binding on GFP. |
| isc1-lipid-variants | PMID:12244059 https://pubmed.ncbi.nlm.nih.gov/12244059/; #/resultList/result/0/abstractText, substitution of basic residues. | supports | Changing positively charged residues in the C-terminal region reduced the activation response to PS. The authors propose a change in the position of the catalytic domain. |
| isc1-lipid-pgs | PMID:15611094 https://pubmed.ncbi.nlm.nih.gov/15611094/; #/resultList/result/0/abstractText, pgs1 deletion and post-diauxic lipid measurements. | supports | Loss of PGS1 affects synthesis of both phosphatidylglycerol and cardiolipin. Mutant cells showed impaired activation of Isc1 during growth and a smaller post-diauxic increase in phytoceramide. |
| isc1-lipid-ps | CHEBI:57262 https://www.ebi.ac.uk/chebi/CHEBI:57262; ChEBI 255, #/entries/CHEBI:57262, label, definition, charge and SMILES. | supports | The phosphatidyl-L-serine monoanion has a cationic amino group and anionic phosphate and carboxyl groups. Its two acyl substituents vary. |
| isc1-lipid-cl | CHEBI:62237 https://www.ebi.ac.uk/chebi/CHEBI:62237; ChEBI 255, #/entries/CHEBI:62237, label, definition, charge and SMILES. | supports | Cardiolipin carries two negative charges in this representation. The four acyl groups are unspecified. |
| isc1-lipid-pg | CHEBI:64716 https://www.ebi.ac.uk/chebi/CHEBI:64716; ChEBI 255, #/entries/CHEBI:64716, label, definition, charge and SMILES. | supports | The phosphatidylglycerol monoanion has a defined glycerol configuration on each side of the phosphate. The two acyl groups are variable. |
| isc1-lipid-pi | CHEBI:57880 https://www.ebi.ac.uk/chebi/CHEBI:57880; rows[subject="CHEBI:57880"]/statements, label, charge and SMILES. | supports | This phosphatidylinositol monoanion has a myo-inositol head group and two variable acyl chains. It is chemically distinct from phosphatidylglycerol. |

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
- Only selected indexed publisher passages were available for Sawai et al. and the growth-dependent localization study. Their figures were assessed through captions and reported results. For the PGS1 comparison only the MED abstract was used. A direct interaction with a particular phospholipid remains unassigned.
- The S288C gene and protein are reference identities. The phospholipase study names JK9-3dα and the mitochondrial manuscript names JK93α. No strain or sequence equivalence was inferred. The small residual M(IP)₂C signal in deletion lysate was preserved despite the broader abstract wording.
- The three predicted substrate transfers require overlap of the two lipid classes. An isomeric structure comparison gave matching results for a C18 phytosphingosine carrying a 2′R-hydroxy C26 chain when mannose configuration was retained. Inverting that configuration abolished the match without changing formula or charge. This example does not measure the acyl species or trace a transport route.
- Fig. 5A uses WT divided by deletion, whereas Fig. 5B uses deletion divided by WT. The 6.94% value is the amount remaining in deletion mitochondria reported in the Results. The 21.7 and 2.58 ratios compare each mitochondrial preparation with its own whole-cell value. Recovery in the FLAG sample was partial. The data leave catalytic sidedness, acyl stereochemistry and the origin of the mitochondrial lipids unresolved.
- Structural overlap and the kinetic behavior of a fluorescent short-chain substrate describe different measurements. The two earlier kinetic comparisons and the Aur1 location study are limited here to their MED abstracts. The structural assay does not measure native C26 turnover.
- The results for selected ERAD substrates cannot be extended to all protein degradation. The separate tagged Erg3 comparisons of ubiquitination and extraction were read from the primary text and legends. The microscopy and biochemical data do not place a particular hydrolysis reaction within the ER.
- The paper favors α-hydroxy phytoceramide. The CPY* response persisted without Scs7. The Cer 44:0;4 signal alone cannot resolve either chain allocation or acyl configuration. The pellet includes plasma membrane as well as ER.
- Figure 5H and the legend name Flag tags and the legend specifies GPD. Table S2 lists PGK1 and V5. Which construct was used remains uncertain. The reporter comparison supports neither direct cleavage nor a quantitative ranking of native ceramidases.
- The dataset names for fractionation and the Elo3 comparison are reversed in the PDF relative to the ZIP contents. The workbook headers and raw measurements determine the comparisons used here. Blank values do not establish absence.
- The article text gives 10 µM for the Figure 2 spectrum. The figure legend and supplementary fragmentation legend give 25 µM. The review uses the peak identities and makes no quantitative comparison across those spectra.
- The C17 tracer is one carbon shorter than the modeled C18 base. The 43-carbon tracer product has supporting fragments for each chain. The endogenous 44-carbon mass alone leaves the chain split and stereochemistry open.
- Table S1 assigns the double synthase deletion to W303-1A and the elo3, scs7 and yor1 deletions to BY4742 derivatives. Figure 4C plots the precursor. The statement about loss of conversion to ceramide C also uses the authors’ text.
- For PMID 16498600, the checksum identifies the Europe PMC MED record. The strain, chain assignments and relative signals come from the institutional copy of the article read as text. The underlying spectra were not reanalyzed. The wild type and individual mutants came from different backgrounds.
- The figure checks compare the ordering of the bars within each panel. No underlying replicate values were recovered from the figures. The washout plots show amounts per optical density and cannot establish a zero turnover rate or enzyme-specific cleavage.
- The three measured pool responses compare the expressed FLAG-tagged protein to C27F. The plot names the lipid pools without resolving individual sphingoid chain lengths. The graph uses the named base or phosphate to identify each readout. The measurements do not establish the stoichiometry of a specific precursor.
- The C16 activity assay is a comparison in microsomes. The mutant signal is above the axis. The authors do not specify how the final extract was scaled to the reaction volume for the reported units. The review uses relative activity only.
- The earlier C27A result is a complementation test in the reverse direction. The C27F comparison measures a different substitution and includes a forward activity assay. Neither demonstrates that Cys27 directly catalyzes bond cleavage.
- The ypc1 single-mutant panel gives no independent estimate of Ydc1 activity. The double-mutant result is compatible with overlapping function, yet it does not establish that compensation occurred or identify the acyl substrate.
- The yeast kinase paper was available as an indexed abstract. It supports substrate use by both proteins and the reported share of activity. The detailed construct and assay conditions could not be checked in the full paper. The later double-mutant comparison lists lcb4-1 lcb5-1 in the strain table.
- The plotted labels for the day 0 YPC1 RNA response in the msn2 msn4 comparison conflict with the Results. This review assigns no direction to that regulatory effect. The single and double mutants also differ in strain background.
- Six studies were available at abstract scope. They support the reported mutant comparisons, subunit behavior, enzyme activities and Tsc10 topology. The complete assay controls, strain details and figures for those six studies were unavailable.
- The two transferase activity identifiers describe one reaction. The ability of recombinant Tsc10 to reduce the product does not demonstrate a channel between the two enzymes. The reaction resource supplies the ionic forms and proton balance.
- In the Tsc3 study, cellular dihydrosphingosine changed in opposite directions between the defined-medium and vector comparisons. The plasmid test also changes the medium. These data do not isolate a medium effect or a single direction for dihydrosphingosine.
- The microsome plot and its caption differ in their normalization units. The graph uses directions and the paired tests printed on each panel. These comparisons do not establish a specific binding site for alanine or a genotype-by-treatment interaction.
- The C17 base tracer and the cellular C18 pool describe different molecules. Figure 6D names a phytoceramide on the plot and a free base in the caption. No stereospecific product assignment depends on that panel.
- The cellular loss of Lag1 phosphorylation after YPK1 deletion is reported in the text. Figure 3B displays Lac1. The Figure 6C legend and Results differ on the Lac1 tag. The assay changed both subunits and used a C18 acyl donor. It does not measure their individual C26 preferences.
- The plotted percentages in the microsome experiments refer to lane counts. They do not give an absolute synthesis rate. Figure 2C reports two independent assays and Figure 2D reports three, each in duplicate.
- The five letters in each variant denote native cysteine positions. The linker may add cysteines. The Figure 2D caption identifies the strains but leaves the tag unspecified. The 2013 strain supplement was unavailable from the checked sources. The His6-V5 construct in Figure 4E is distinct from the reporters used for growth.
- The labeling experiment compares a constitutive YPC1 construct with a GFP vector. The induced variants, the knockout comparison and the C27F hydrolysis measurements use other preparations. The small free acid signal in the Scs7 comparison is described without a mutant panel.
- The historical yeast cerebrin papers concern mixtures of isolated acids. The 1956 assignment uses changes in molecular rotation. It cannot establish the intact lipid species, yeast strain or direction of a particular ceramidase reaction.
- The 44:0;4 composition in lipidomics is compatible with the species used for docking. It cannot establish the positions or stereochemistry of the hydroxyl groups. No released acyl product was measured in these assays.
- Svf1 binding and localization were studied with different C-terminal tags. H273A/H274A also altered recovery of a control lipid and localization. The mutant does not isolate a specific transfer defect.
- The single sec12 mutant has a higher mean MIPC 44:0;4 peak area in Figure 6g despite the general statement of depletion. Neither peak areas nor normalized tracer signals provide a mass balance.
- Nvj2 promotes IPC production in lysates. A tether can also increase conversion. Overlap with Aur1 during stress does not establish that Nvj2 enters the Golgi membrane or directly ferries ceramide.
- The two-stage membrane experiment supports selective delivery. Its ATP depletion applies to the second stage. The assay cannot identify a carrier, rule out secretion in cells or resolve transfer from the cis-Golgi to the site of Aur1 activity.
- The YPK9 comparisons change the carbon source to regulate plasmid-borne LAG1. The parental strain controls for carbon source, but residual protein was not measured in the labeling panel.
- The YPC1 overexpression control retained LAC1. The YDC1 derivatives lacked both acyl-CoA-dependent synthases. Their different IPC profiles cannot establish relative catalytic efficiencies.
- The total base-resistant fraction includes lipids other than IPC. The ratio of signal intensities for lipids with different sphingoid bases depends on ionization. Total carbon and hydroxyl counts can represent multiple structures.
- The hydroxy C26 signal was measured after chemical deacylation. It does not determine the amount of unesterified acid in intact cells, the source amide, or which enzyme released the acid.
- The W303 derivatives carry SLC1-1. The weak Cer44:0;4 signals vary with ion mode. They neither establish an alternative mechanism nor measure flux in YPK9 or S288C.
- BY4741 supplied the plasmid inserts. The paper lists several backgrounds and does not identify the wild type of each lipid panel as S288C.
- Figure 4 reports means of two experiments and Figure 6 means of three. The bar ranges are visual comparisons. Separate untreated controls preclude an inference about absolute amounts across transformants.
- The text describes loss of the phytoceramide increases. Figure 6B retains a C26 ratio above one. The authors give no individual α-hydroxy C26 trace or stereochemical measurement.
- The model paper names YDC1 when citing a growth effect that the primary paper assigns to YPC1. The growth phenotype cannot determine substrate specificity.
- Figure 1B, its caption and the plasmid list disagree on the first Isc1 mutant. The graph draws no residue-level conclusion from that comparison.
- Both strains derive from YPK9. Only the intact-cell comparison removes LAC1 along with LAG1. The S288C protein record establishes gene identity.
- The repeated C16 series in Figures 5c and S5a represents one comparison. Bar heights give approximate percentages on a logarithmic scale. Unlabeled palmitate can dilute the tracer even if total synthesis is unchanged.
- Figure S5b reports a single test in duplicate. The threo isomers cannot stand in for natural erythro-dihydrosphingosine.
- Endogenous Ydc1 remains in the YPC1 overexpressor. The earlier YDC1 profile came from another study. Similar free fatty acid pools and equal access of all acids to the active site were not established.
- IPC labels give summed carbons and hydroxyls. The MS readout cannot locate the hydroxyls or establish the 2′R configuration.
- The EHY227 comparison used a sec6-4 background. Loss of Csh1 alone had little effect in Figure 2A. This result limits generalization of the disruption phenotype in the S288C protein entry.
- The paired GDP-mannose omission in Figure 2B applies to the wild-type extract. The two multicopy extracts were tested with donor. The mixture does not resolve the individual IPC substrates or isolate the enzymes.
- In the 2007 study the high-mannose Csh1-3xFLAG signal tracked Dpm1 in SUY80. In Chapter 3 the untagged protein still overlapped Gos1 after loss of Csg2. Strain, tag and fractionation differences prevent a universal claim of ER retention.
- The earlier Csg1 alignment omitted Gly225. The glycosylation data and the earlier protected HA fragment led to different C-terminal models. Neither the topology model nor a vacuolar turnover signal fixes the site of catalysis.
- The calcium experiments measured CSG1 RNA, tagged protein and labeled lipid pools. They leave the calcium binding site, the share of each enzyme in the lipid response and any direct metal requirement unresolved.
- The 2003 comparison was available here as an abstract. The C26 assignments in the later gels do not establish stereochemistry, direct supply to Isc1 or cleavage of the defined 2′R-hydroxy C26 substrate.
- For PMID 22166213 the public abstract reports the direction of the genetic effects. It does not give enough information to assign them to FBY5318 or any particular C26 species.
- Figure S2 reports the distribution of serine label in one experiment. Pretreatment differed between the inhibitor and the repression experiments. Comparison of the two conditions cannot yield relative reaction rates.
- The spot assays, the free fatty acid profile and the labeling study used different comparisons. The yeast cells retained possible alternative sources of the measured lipids.
- Migration with other hydroxylated lipid bands cannot resolve acyl C2 configuration. The assignment to CHEBI:52374 remains a prediction, and its definition does not specify the modeled 2′R stereochemistry.
- The Seki assertions use the indexed abstract. It does not identify the expression construct or compare isolated substrate enantiomers. The structured annotation supplies the R configuration.
- The Mori methods and Figure 8D legend give different ferrous iron concentrations for proteoliposomes. This comparison supports activity with iron and cannot define a unique assay concentration.
- The flanking precursor pairs differ from the middle pair by 14 mass units. The shared fragment at 300.2 cannot identify the acyl chain on its own. I retained the reported C25 pool as a qualified comparison and left the printed transition labels unchanged.
- The C26 and putative C25 pools were measured in a deletion comparison without a tracer linking them. The free C24 substrate bypasses amide hydrolysis. Neither experiment can distinguish the ceramidases or establish a physical transfer complex.
- The paper identifies the supplier and chain lengths. It gives no stereochemical analysis of the two preparations. The ChEBI entries supply the conventional protonation and stereochemistry.
- The six printed IPC rows give consistent totals. The masses in A37 and A38 interrupt both hydroxyl series. Exchanging only those masses would restore a spacing near 15.995 in each series. I left the printed assignments unchanged. Without the underlying spectra I cannot tell whether the mass values, labels or signal assignments are at fault.
- The text questions whether supplied bases give rise to five-hydroxyl IPC. A small IPC44-5 bar in the C18 condition cannot resolve its origin. The experiment did not use isotope-labeled bases or exclude every contribution from lipid uptake.
- The supplemental calculation and Table SV disagree for the W4Δ.SLC1-1 labeling fraction. I kept both values and excluded the pooled mutant mean as a strain-specific estimate. Residual PI after mild base treatment further limits interpretation of the inhibitor lanes.
- A search of primary studies on Ypc1, Ydc1 and hydroxy phytoceramides and a search by the paper DOI for corrections did not identify a stereodefined forward product assay or a correction to Table IV. The local source and record searches included hidden and ignored paths. This bounded search cannot rule out other experiments.
- Both full UniProtKB entries describe C1 substitution from the same study. The oxidation experiment locates the ester on the sphingosine analogue. It cannot place the ester on endogenous phytoceramide. The deoxy controls failed before the acylation step.
- The DGA1 induction comparison does not measure the normal relative contributions of Dga1 and Lro1. Possible separation of enzyme and substrate during membrane preparation complicates the negative in vitro result.
- A band that migrates with PHS-C26-OH could include other species. Its identity and stereochemistry remain uncertain. The material resistant to base remains unidentified.
- Figure 8A and its caption describe different enzyme backgrounds. Figure 8C and Figure S5 disagree about a middle time point. The comparison uses treatment conditions and common endpoints only.
- This self-review reuses the retained study, ontology and protein snapshots. The complete protein records served as a separate check on the scope of the annotations. The three changed authority or configuration inputs preserve earlier entries. The prior evidence retains its dates and digests. All fourteen protein mappings still resolve. The inspected iModulonDB dataset list contained no yeast entry.
- The two older FAT1 papers were available for this assessment as indexed abstracts. They support the reported activity and abundance comparisons within the conditions described there.
- The rates are approximate readings from Figure 5. The bars show technical replicates. The AMP and diphosphate experiments differ in reaction conditions and duration.
- The authors suggest that bound fatty acid could contribute to the control signal. These measurements cannot distinguish preloading, substrate availability and product release.
- The assays do not trace palmitate from Ypc1 through Fat1 to serine condensation or C26 acyl-CoA from droplets into either ceramide synthase reaction.
- Figure 4 and the tables disagree on the retention times of both C44 labels. I preserved the published labels and left exact structures provisional.
- The reported 15-fold increase refers to the whole nonhydroxylated phytoceramide subclass. The C26 comparison must use the individual row.
- The 81% estimate uses rounded central values from Table S4. Ion responses can differ by lipid. The sum yields neither a molar fraction nor a flux.
- The residual signal cannot locate the hydroxyl or assign its configuration. The proposal that ceramide synthase uses a previously hydroxylated acyl donor remains untested here.
- The five strains give different backgrounds for the SUR2 comparison. The observed changes do not establish direct control of an individual lipid by either protein.
- The lipid measurements in W303 and the abundance measurements in BY4741 cannot establish a turnover rate or a causal sequence between the two readouts.
- The C26 bar heights are approximate. The hydroxylated panel labels the species, but the method summary omits that class and the data do not resolve acyl C2 configuration.
- The lacZ fusions and tagged proteins measure different responses. The reporter comparisons do not identify a direct kinase substrate or a promoter binding factor.
- I could inspect the aging manuscript but could not retrieve its supplementary tables. I used the class and species distinctions in the main text. The second localization paper was available as manuscript XML. Its percentages come from the Results.
- Shared retrieval was incomplete. I used the institutional resolver, open article files, the matching published supplement and the retained yeast proteome. CBORG was unavailable.
- I could inspect the 2007 disruption and domain results only in the two abstracts. I used the full microsome article and its figure panels to assess protein labeling and partial rescue.
- The microsomal comparison uses X2180 and BY derivatives. The two earlier loss-of-function reports and plasmid rescue help interpret the background difference.
- The IPC-4 assignment combines chromatographic mobility with earlier composition studies. It does not establish the acyl configuration in the four-deletion strain.
- The GO releases differ in spelling. The record keeps the pinned label. UniProtKB supplies the ER membrane annotation. Microsomal activity does not independently establish exclusive ER localization.
- Shared lookups remained incomplete or failed. I used public sources with the institutional resolver and verified the retained article and yeast proteome locally. CBORG was unavailable.
- The wild-type and single-mutant spectra come from different strain backgrounds. The paper and the dissertation present overlapping data. The spectra for the sur2 and double deletions are described in the text only. I checked the published assignments without reprocessing raw spectra.
- The matched deletion series groups B and B′ together on the plate. Its pooled measurement cannot quantify any one lipid class. Fragmentation does not establish the absolute configuration at acyl C2.
- Figure 4B and the accompanying text disagree on the predominant MIPC of elo3 cells. I estimated the shares from the bar lengths. The quantitative study’s supplementary files were unavailable through the checked routes. The separate workbook reports sum compositions and does not settle the discrepancy.
- The workbook uses S3 for the WT and Elo3 comparison despite the S2 designation in the supplemental list. I checked the raw headers, kept untreated samples separate and treated blanks as missing. Means of two columns are descriptive. They do not establish significance or reaction rates.
- The shared library has a publication hold. Some catalog lookups failed or remained incomplete, and CBORG was unavailable. I used verified prior files, public article copies and the full dissertation. The digest for PMID:16498600 identifies the indexed MED record. The dissertation has its own digest.
- The shared library lookup was incomplete and the retry did not retrieve the article. The LBNL resolver supplied the Europe PMC XML. I inspected the linked figures and original supplement separately. CBORG was unavailable.
- Figure 4 and Figure S7 identify ScYPC1 in the double deletion. Table 1 omits a separate strain row. The two listed plasmids and the anti-FLAG blot do not authenticate the complete insert in that isolate.
- The cellular TLC lanes are qualitative. The fluorescent fatty acid calibration cannot quantify the free-base bands. The ScYdc1 protein amount was not measured in the matched microsome blot.
- The older tracer study reports two phosphates close together on the plate. The single-deletion assignments for the phosphate changes rely on the text. The later mass spectrometry plot marks differences near the baseline without enough resolution for a reliable ratio.
- The growth comparisons differ in medium, dose and genetic background. The 25 µM plate caption and text also differ on whether the YDC1 strain had slight protection. Growth does not establish the direction of enzymatic turnover.
- The kinase substrate comparison uses the verified Nagiec abstract. The independent purified Lcb4 preparation supports free-base use. No reviewed experiment assigned a fraction of the C6 tracer to Lcb5.
- The reductase comparison rests on the retained Europe PMC abstract. The shared library lookups for two additional abstracts were incomplete. I did not use either candidate. CBORG was unavailable.
- The Scs7 study measured growth with syringomycin E. The deletion construct does not establish that native Scs7 uses the separate CYB5 product. No specific reductase is assigned here.
- Figure 5a groups significance symbols over several bars. I used the individual P values from the Results. The directions agree with the bar heights. In particular, the double mutant versus wild type and versus ncr1Δ gave P = 0.016 and P = 0.0104 for MIPC.
- The genetic comparisons do not estimate a formal interaction or identify which lipid flux changed. The confocal images cannot establish contact between Cyb5 and Scs7.
- Each cytochrome b5 equivalent counts one redox change. The cofactor balance cannot identify the protein chain, distinguish one carrier cycling twice from two carriers, or identify the stereochemistry of a hydrolyzed lipid.
- I used the assigned input and output roles to orient six activity instances without printed equations. Their direction records the model convention. The comparison cannot establish net flux or thermodynamic reversibility in yeast.
- No increase over vector in a microsome experiment sets no numerical upper bound on purified Ydc1 activity. Palmitate incorporation and release are distinct readouts, and neither identifies turnover of the stereodefined hydroxy-C26 lipid.
- The plotted bar heights are approximate. The Hill slope describes the response under the assay conditions and cannot count phosphatidylserine binding sites.
- The FLAG study abstract does not name the substrate for the activation assay. Loss of PGS1 affects both phosphatidylglycerol and cardiolipin and cannot identify which one activates Isc1 in mitochondria.
- The publisher figure and the text selection from PMID:11006294 describe one study. The separate figure digest allows inspection of all five panels.
- The preceding review lists the older ceramidase file in its predecessor evidence entry. Its digest and related review both identify 20270101T185805Z-yeast-scs7-electron-supply. I verified that digest and linked this review directly to the intervening directions review. The historical files remain unchanged.
- This self-review retains the open ceramidase finding and the resolved Ysr3 finding.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20270102T002051Z-yeast-isc1-lipid-regulation
kind: record
repository: CultureBotAI/PathwayMech
title: Which phospholipids stimulate MIPC cleavage by yeast Isc1?
started_at: '2027-01-02T00:20:21.730620Z'
finished_at: '2027-01-02T00:20:51.291801Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and assessed the record. This is a self-review.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: Phosphatidylserine gave the largest increase in MIPC cleavage. Phosphatidylinositol
  and cardiolipin had smaller effects. Phosphatidylglycerol bound and activated tagged
  Isc1 in another study. Neither experiment establishes how yeast hydrolyzes the amide
  bond of a 2′R-hydroxy C26 phytoceramide.
source:
  git_revision: c8bd05614bc722c362d8a81c4a3a2f90797297d5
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
    sha256: 30df641c3809abdf242a3346865fba428ee1ba60b62384fa06fb9cf7c21061fa
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 28a3f2320e3521c3ad1d9ececd064705ac9691ec055381f8d3750cc6869e6670
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 621f886b1ec3510b871686d9ec85d98e41c6592f6ce97256b94ee7f4cfe24c7f
    role: context
  - path: data/pathways/sphingolipid-biosynthesis-yeast.yaml
    sha256: 56f0de5693b82e12b0199d775c04f50922c88c7fca7998808c14989f989219c2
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
  - path: history/records/sphingolipid-biosynthesis-yeast/2027-01-01T235850Z-codex-286ef8.yaml
    sha256: 19422f7dccfce6e53c6f301b4ec79c28747fc8e2a075e60e04effea93e2759da
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-isc1-lipid-regulation-0101-application.json
    sha256: 81e156511a5d9c2ae8d2110ed3c6932e715c50f16a156fb75c7f1c7c203ad527
    role: context
  - path: reviews/structured/20270101T202917Z-yeast-sphingolipid-directions/review.yaml
    sha256: e9b5ba249cd946fd40bf33ed204dabb423decd34d5ebd437c0fc2b9bf5e5f758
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
  selection: I checked the complete yeast sphingolipid record, fourteen mappings and
    both earlier findings. I compared the MIPC assay with the tagged Isc1 study, the
    PGS1 comparison and the evidence for the mitochondrial ceramide pool.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
checks:
- check_id: render-pages
  name: just render-pages
  command: just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: Rendered all 330 records.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: sssom-export
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All source mappings agree with the earlier export.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: kgx-export
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/m5-isc1-lipid-regulation-0101/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/m5-isc1-lipid-regulation-0101/kgx
  status: passed
  required: true
  exit_code: 0
  summary: The independently exported 21,132 edges and 6,877 nodes match the page
    downloads.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: lint
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Ruff checks passed.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: validate-strict
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: The closed schema validated 330 records.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: check-identifiers
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: All identifier and label policies passed for 330 records.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: validate-history
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: History checks passed for all record events.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: check-pages
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 330 records agree with the generated pages.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: validate
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Project validation passed for all 330 records.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: test
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8527 passed, 3 skipped, 22 warnings.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: The curation commit passed whitespace checks.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/sphingolipid-biosynthesis-yeast.yaml
  locator: Complete maintained record, all material roles, evidence, constructs, predictions
    and source mappings.
  accessed_at: '2027-01-02T00:20:49.983082Z'
  support: supports
  snapshot_sha256: 56f0de5693b82e12b0199d775c04f50922c88c7fca7998808c14989f989219c2
  summary: The record has 140 participants, 39 activities, 474 edges, 71 predictions
    and 238 references. The new phospholipids act as regulators. MIPC and water remain
    the only substrates in the hydrolysis equation.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20270101T202917Z-yeast-sphingolipid-directions/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2027-01-02T00:20:49.983082Z'
  support: context_only
  snapshot_sha256: e9b5ba249cd946fd40bf33ed204dabb423decd34d5ebd437c0fc2b9bf5e5f758
  summary: The preceding review distinguished hydrolysis from reverse synthesis with
    palmitate. It left the hydroxyacyl substrate assignment open and retained the
    resolution of the Ysr3 finding.
- evidence_id: projection
  kind: record_content
  reference: pages/records/gomodel_YeastPathways_SPHINGOLIPID-SYN-PWY-1.html
  locator: Record page, history, indices, map, graph exports and source mappings.
  accessed_at: '2027-01-02T00:20:49.983082Z'
  support: supports
  summary: All 474 links resolve to the expected entries, including the three qualified
    targets for tagged Isc1. The exports preserve 2,625 direct and 322 endpoint evidence
    entries. The 20,658 edges from other pathways are unchanged.
  snapshot_sha256: 21dfafce86483d78e96d001fb2804d6f90b380dedb7fc2cf284c726bb8e77794
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/yeast-isc1-lipid-regulation-0101-application.json
  locator: Application for the yeast sphingolipid record, changed sections, evidence
    and history.
  accessed_at: '2027-01-02T00:20:49.983082Z'
  support: supports
  snapshot_sha256: 81e156511a5d9c2ae8d2110ed3c6932e715c50f16a156fb75c7f1c7c203ad527
  summary: The edit adds three phospholipid participants and six activation edges.
    It revises the evidence and description of MIPC cleavage. All prior reaction identifiers,
    coefficients, construct annotations and prediction labels remain unchanged.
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
- evidence_id: isc1-ipt1-product
  kind: database
  reference: CHEBI:155884
  locator: 'ChEBI 255, #/rows/5/statements, chemrof:smiles_string, charge and generalized
    empirical formula.'
  snapshot_sha256: a98454f64439f858f93abb8ae6715130e11dca02724f6901e2579fd32d210148
  support: supports
  summary: The M(IP)₂C product specifies a 2R-hydroxyacyl substituent and a hydroxylated
    base with variable chain lengths. The mannose linkage has a specified anomeric
    configuration. Its charge is -2.
  accessed_at: '2026-12-28T08:23:46.866256Z'
- evidence_id: isc1-mip2c-class
  kind: database
  reference: CHEBI:139090
  locator: 'ChEBI 255, #/entries/CHEBI:139090, label, structure, charge and formula
    statements.'
  snapshot_sha256: 1ef668685097ed5f51a2409d9931d187f9f6ac5a7962cdd1a439e1138b390eae
  support: supports
  summary: The dianion bears two inositol phosphate groups and a C18 phytosphingosine
    base. Its N-acyl group is variable and the stored SMILES leaves the mannose anomeric
    center unspecified.
  accessed_at: '2026-12-28T08:23:46.866447Z'
- evidence_id: isc1-mipc-synthesis
  kind: database
  reference: CHEBI:155885
  locator: 'ChEBI 255, #/rows/6/statements, chemrof:smiles_string, charge and generalized
    empirical formula.'
  snapshot_sha256: a98454f64439f858f93abb8ae6715130e11dca02724f6901e2579fd32d210148
  support: supports
  summary: The MIPC product specifies a 2R-hydroxyacyl substituent and a hydroxylated
    base with variable chain lengths. The mannose linkage has a specified anomeric
    configuration. Its charge is -1.
  accessed_at: '2026-12-28T08:23:46.866538Z'
- evidence_id: isc1-mipc-class
  kind: database
  reference: CHEBI:64997
  locator: 'ChEBI 255, #/entries/CHEBI:64997, label, structure, charge and formula
    statements.'
  snapshot_sha256: 1ef668685097ed5f51a2409d9931d187f9f6ac5a7962cdd1a439e1138b390eae
  support: supports
  summary: The MIPC monoanion leaves both the fatty acyl substituent and distal base
    chain variable. Mannose is present with no fixed anomeric center in the stored
    SMILES.
  accessed_at: '2026-12-28T08:23:46.866588Z'
- evidence_id: isc1-ipc-synthesis
  kind: database
  reference: CHEBI:155926
  locator: 'ChEBI 255, #/rows/8/statements, chemrof:smiles_string, charge and generalized
    empirical formula.'
  snapshot_sha256: a98454f64439f858f93abb8ae6715130e11dca02724f6901e2579fd32d210148
  support: supports
  summary: The IPC product specifies a 2R-hydroxyacyl substituent and a hydroxylated
    base with variable chain lengths. Its charge is -1.
  accessed_at: '2026-12-28T08:23:46.866624Z'
- evidence_id: isc1-ipc-class
  kind: database
  reference: CHEBI:64940
  locator: 'ChEBI 255, #/entries/CHEBI:64940, label, structure, charge and formula
    statements.'
  snapshot_sha256: 1ef668685097ed5f51a2409d9931d187f9f6ac5a7962cdd1a439e1138b390eae
  support: supports
  summary: The monoanion is a phosphoinositol conjugate with a C18 phytosphingosine
    backbone and an unspecified N-acyl group.
  accessed_at: '2026-12-28T08:23:46.866662Z'
- evidence_id: isc1-mitochondrial-markers
  kind: primary_source
  reference: PMID:17880915
  locator: PMC2121593, §§2.1, 3.1 and Fig. 1A, WT and deletion markers.
  snapshot_sha256: fe315407bda90ab08713eb23b28010348736534853e067e9965cbaa36a61bf33
  support: supports
  summary: The authors call the yeast pair JK93α WT and isc1Δ. In the purified post-diauxic
    fractions Cox3 was enriched and Pgk1, V-ATPase and Dpm1 were depleted relative
    to the appropriate marker fractions.
  accessed_at: '2026-12-28T08:23:46.866987Z'
- evidence_id: isc1-lipid-normalization
  kind: primary_source
  reference: PMID:17880915
  locator: PMC2121593, §§2.3, 2.6 and Fig. 3 and 4 legends.
  snapshot_sha256: fe315407bda90ab08713eb23b28010348736534853e067e9965cbaa36a61bf33
  support: supports
  summary: Targeted lipid measurements used calibrated mass spectrometry and normalization
    to phospholipid phosphate. The mitochondrial estimates used three measurements
    from two independent cultures and isolations. The whole-cell estimates came from
    three cultures.
  accessed_at: '2026-12-28T08:23:46.867106Z'
- evidence_id: isc1-c26-decrease
  kind: primary_source
  reference: PMID:17880915
  locator: PMC2121593, §3.3 and Figs. 4A,D and 5A.
  snapshot_sha256: fe315407bda90ab08713eb23b28010348736534853e067e9965cbaa36a61bf33
  support: supports
  summary: After ISC1 loss the mitochondrial α-hydroxy C26 phytoceramide amount was
    6.94% of wild type. Fig. 5A plots the reciprocal comparison. Mitochondrial enrichment
    over whole cells in the deletion was 2.58-fold, a different ratio.
  accessed_at: '2026-12-28T08:23:46.867206Z'
- evidence_id: isc1-c26-increase
  kind: primary_source
  reference: PMID:17880915
  locator: PMC2121593, §3.3 and Figs. 3A, 4D and 5B, Phyto-C26-Cer.
  snapshot_sha256: fe315407bda90ab08713eb23b28010348736534853e067e9965cbaa36a61bf33
  support: supports
  summary: Nonhydroxylated C26 phytoceramide was detected in both mitochondrial preparations
    and increased after ISC1 loss. Fig. 5B gives the deletion-to-wild-type comparison.
    It is distinct from the α-hydroxylated C26 series in Fig. 5A.
  accessed_at: '2026-12-28T08:23:46.867300Z'
- evidence_id: isc1-ncbi
  kind: authority
  reference: Entrez:856739
  locator: Entrezgene_gene/Gene-ref, Gene-track, BioSource, RefSeq Gene-commentary
    and Other-source links to Swiss-Prot.
  snapshot_sha256: 763f40571e30e04fdfa9f28e855eb1d6cb34981b3d0ae576fc7293268c552e97
  support: supports
  summary: NCBI Gene 856739 records ISC1 at YER019W in S. cerevisiae S288C, SGD S000000821.
    It links NM_001178910.1 and NP_010935.1 and lists both D3DLR7 and P40015.
  accessed_at: '2026-12-28T08:23:46.867796Z'
- evidence_id: isc1-swissprot
  kind: authority
  reference: UniProtKB:P40015
  locator: '#/primaryAccession, #/secondaryAccessions, #/genes/0, #/organism/taxonId,
    #/uniProtKBCrossReferences/3, #/uniProtKBCrossReferences/17, #/uniProtKBCrossReferences/20'
  snapshot_sha256: b700f671423b60d26f3436835da468d20bd8bd937d25acbb0f727d9c332b6634
  support: supports
  summary: P40015 is the reviewed S288C product of ISC1, locus YER019W. It links GeneID
    856739, SGD S000000821 and the matching RefSeq protein and transcript. D3DLR7
    is secondary to P40015.
  accessed_at: '2026-12-28T08:23:46.867832Z'
- evidence_id: isc1-lysate-strain
  kind: primary_source
  reference: PMID:11006294
  locator: Yeast strains and Table I, WT and KO columns.
  snapshot_sha256: d6e739f73a19a963c31e42e25405c5b783053f901a6f4341388e3a3bbe2bafd5
  support: supports
  summary: The wild type is designated JK9-3dα. Table I distinguishes wild-type and
    ISC1 deletion lysates from a separate vector and overexpression comparison.
  accessed_at: '2026-12-28T08:23:46.868028Z'
- evidence_id: isc1-annotated-cofactor
  kind: authority
  reference: UniProtKB:P40015
  locator: '#/comments/4/cofactors/0'
  snapshot_sha256: b700f671423b60d26f3436835da468d20bd8bd937d25acbb0f727d9c332b6634
  support: supports
  summary: The reviewed cofactor annotation identifies magnesium(2+) as CHEBI:18420.
  accessed_at: '2026-12-28T08:23:46.868064Z'
- evidence_id: isc1-cation-comparison
  kind: primary_source
  reference: PMID:11006294
  locator: Results on IPS-PLC activity with MIPC and Fig. 5A caption.
  snapshot_sha256: d6e739f73a19a963c31e42e25405c5b783053f901a6f4341388e3a3bbe2bafd5
  support: supports
  summary: The MIPC assay showed magnesium dependence. Manganese supported activity
    over part of the range examined. Calcium did not support the reaction. The caption
    describes duplicate determinations and a second experiment.
  accessed_at: '2026-12-28T08:23:46.868087Z'
- evidence_id: isc1-metal-identity
  kind: database
  reference: CHEBI:18420
  locator: 'ChEBI 255, #/entries/CHEBI:18420, label, structure, charge and formula
    statements.'
  snapshot_sha256: 1ef668685097ed5f51a2409d9931d187f9f6ac5a7962cdd1a439e1138b390eae
  support: supports
  summary: The magnesium cation has charge +2. It is distinct from the proton in the
    balanced hydrolysis equations.
  accessed_at: '2026-12-28T08:23:46.868126Z'
- evidence_id: isc1-reactions
  kind: authority
  reference: UniProtKB:P40015
  locator: '#/comments/1/reaction, #/comments/1/physiologicalReactions/0 / #/comments/2/reaction,
    #/comments/2/physiologicalReactions/0 / #/comments/3/reaction, #/comments/3/physiologicalReactions/0'
  snapshot_sha256: b700f671423b60d26f3436835da468d20bd8bd937d25acbb0f727d9c332b6634
  support: supports
  summary: UniProtKB assigns Isc1 the IPC reaction RHEA:55688 and specifies RHEA:55689
    for the left-to-right direction. Both annotations cite PMID 11006294 with ECO:0000269.
    UniProtKB assigns Isc1 the MIPC reaction RHEA:55696 and specifies RHEA:55697 for
    the left-to-right direction. Both annotations cite PMID 11006294 with ECO:0000269.
    UniProtKB assigns Isc1 the M(IP)₂C reaction RHEA:55700 and specifies RHEA:55701
    for the left-to-right direction. Both annotations cite PMID 11006294 with ECO:0000269.
  accessed_at: '2026-12-28T08:23:46.868156Z'
- evidence_id: isc1-lysates
  kind: primary_source
  reference: PMID:11006294
  locator: Results on yeast inositol phosphosphingolipids, Table I and text following
    Fig. 4.
  snapshot_sha256: d6e739f73a19a963c31e42e25405c5b783053f901a6f4341388e3a3bbe2bafd5
  support: supports
  summary: The substrates were radiolabeled IPC, MIPC and M(IP)₂C purified from yeast.
    The authors report enhanced hydrolysis in ISC1-overexpressing lysates and negligible
    activity in deletion lysates. These are substrate classes, without chain-resolved
    rates.
  accessed_at: '2026-12-28T08:23:46.868177Z'
- evidence_id: isc1-ipc-activity
  kind: primary_source
  reference: PMID:11006294
  locator: Table I, IPC row, WT and KO columns and table note.
  snapshot_sha256: d6e739f73a19a963c31e42e25405c5b783053f901a6f4341388e3a3bbe2bafd5
  support: supports
  summary: The reported IPC phospholipase C activities were 0.009 ± 0.002 in wild-type
    lysate and 0 in the ISC1 deletion lysate, in nmol/μg/h. The table gives means
    and standard deviations from triplicate experiments.
  accessed_at: '2026-12-28T08:23:46.868197Z'
- evidence_id: isc1-ipc-product
  kind: primary_source
  reference: PMID:11006294
  locator: Results before Fig. 4 and Fig. 4 caption, labeled IPC.
  snapshot_sha256: d6e739f73a19a963c31e42e25405c5b783053f901a6f4341388e3a3bbe2bafd5
  support: supports
  summary: A product of palmitate-labeled IPC migrated with the (phyto)ceramide standard
    by TLC. The figure compares no lysate, vector lysate and ISC1-overexpressing lysate.
    Migration does not establish acyl composition or stereochemistry.
  accessed_at: '2026-12-28T08:23:46.868217Z'
- evidence_id: isc1-radiolabel
  kind: primary_source
  reference: PMID:11006294
  locator: Results on radiolabeling of IPS, Fig. 7A, wild type and deletion.
  snapshot_sha256: d6e739f73a19a963c31e42e25405c5b783053f901a6f4341388e3a3bbe2bafd5
  support: supports
  summary: After labeled dihydrosphingosine, IPC radioactivity rose from 28,000 dpm
    in wild type to 36,000 in the deletion. M(IP)₂C rose from 18,000 to 27,000 dpm.
    MIPC did not increase. These are counts in labeled pools.
  accessed_at: '2026-12-28T08:23:46.868237Z'
- evidence_id: isc1-ipc-equation
  kind: database
  reference: RHEA:55689
  locator: Rhea 142, 55689 substrates → 55688_L → contains1 → Participant_55688_compound_7284
    → Compound_7284 → chebi and charge. / Rhea 142, 55689 products → 55688_R → contains1
    → Participant_55688_compound_2280 → Compound_2280 → chebi and charge. / Rhea 142,
    55689 products → 55688_R → contains1 → Participant_55688_compound_5774 → Compound_5774
    → chebi and charge.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: RHEA:55689 has CHEBI:64940 on the input side with coefficient 1 and charge
    -1. RHEA:55689 has CHEBI:58433 on the output side with coefficient 1 and charge
    -2. RHEA:55689 has CHEBI:31998 on the output side with coefficient 1 and charge
    0.
  accessed_at: '2026-12-28T08:23:46.872019Z'
- evidence_id: isc1-inositol-phosphate
  kind: database
  reference: CHEBI:58433
  locator: 'ChEBI 255, #/entries/CHEBI:58433, label, structure, charge and formula
    statements.'
  snapshot_sha256: 1ef668685097ed5f51a2409d9931d187f9f6ac5a7962cdd1a439e1138b390eae
  support: supports
  summary: The head group is 1D-myo-inositol 1-phosphate with charge −2.
  accessed_at: '2026-12-28T08:23:46.872084Z'
- evidence_id: isc1-phytoceramide-class
  kind: database
  reference: CHEBI:31998
  locator: 'ChEBI 255, #/rows/20/statements, chemrof:smiles_string, charge and generalized
    empirical formula.'
  snapshot_sha256: a98454f64439f858f93abb8ae6715130e11dca02724f6901e2579fd32d210148
  support: supports
  summary: N-acylphytosphingosine has a saturated C18 phytosphingosine base and a
    variable acyl chain. The neutral class is broader than one C26 product.
  accessed_at: '2026-12-28T08:23:46.872128Z'
- evidence_id: isc1-mipc-activity
  kind: primary_source
  reference: PMID:11006294
  locator: Table I, MIPC row, WT and KO columns and table note.
  snapshot_sha256: d6e739f73a19a963c31e42e25405c5b783053f901a6f4341388e3a3bbe2bafd5
  support: supports
  summary: The reported MIPC phospholipase C activities were 0.023 ± 0.003 in wild-type
    lysate and 0 in the ISC1 deletion lysate, in nmol/μg/h. The table gives means
    and standard deviations from triplicate experiments.
  accessed_at: '2026-12-28T08:23:46.872157Z'
- evidence_id: isc1-mipc-equation
  kind: database
  reference: RHEA:55697
  locator: Rhea 142, 55697 substrates → 55696_L → contains1 → Participant_55696_compound_14233
    → Compound_14233 → chebi and charge. / Rhea 142, 55697 products → 55696_R → contains1
    → Participant_55696_compound_14258 → Compound_14258 → chebi and charge. / Rhea
    142, 55697 products → 55696_R → contains1 → Participant_55696_compound_10543 →
    Compound_10543 → chebi and charge.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: RHEA:55697 has CHEBI:64997 on the input side with coefficient 1 and charge
    -1. RHEA:55697 has CHEBI:139147 on the output side with coefficient 1 and charge
    -2. RHEA:55697 has CHEBI:83273 on the output side with coefficient 1 and charge
    0.
  accessed_at: '2026-12-28T08:23:46.875233Z'
- evidence_id: isc1-mannosylinositol-phosphate
  kind: database
  reference: CHEBI:139147
  locator: 'ChEBI 255, #/entries/CHEBI:139147, label, structure, charge and formula
    statements.'
  snapshot_sha256: 1ef668685097ed5f51a2409d9931d187f9f6ac5a7962cdd1a439e1138b390eae
  support: supports
  summary: The charge −2 head group contains one mannose and one phosphorylated inositol.
  accessed_at: '2026-12-28T08:23:46.875295Z'
- evidence_id: isc1-ceramide-class
  kind: database
  reference: CHEBI:83273
  locator: 'ChEBI 255, #/entries/CHEBI:83273, label, structure, charge and formula
    statements.'
  snapshot_sha256: 1ef668685097ed5f51a2409d9931d187f9f6ac5a7962cdd1a439e1138b390eae
  support: supports
  summary: This neutral ceramide class retains an amide bond and represents both the
    sphingoid and fatty acid chains by variable groups.
  accessed_at: '2026-12-28T08:23:46.875337Z'
- evidence_id: isc1-mip2c-activity
  kind: primary_source
  reference: PMID:11006294
  locator: Table I, M(IP)₂C row, WT and KO columns and table note.
  snapshot_sha256: d6e739f73a19a963c31e42e25405c5b783053f901a6f4341388e3a3bbe2bafd5
  support: supports
  summary: The reported M(IP)₂C phospholipase C activities were 0.034 ± 0.002 in wild-type
    lysate and 0.0011 ± 0.0011 in the ISC1 deletion lysate, in nmol/μg/h. The table
    gives means and standard deviations from triplicate experiments.
  accessed_at: '2026-12-28T08:23:46.875360Z'
- evidence_id: isc1-mip2c-product
  kind: primary_source
  reference: PMID:11006294
  locator: Results immediately before Fig. 4, labeled M(IP)₂C.
  snapshot_sha256: d6e739f73a19a963c31e42e25405c5b783053f901a6f4341388e3a3bbe2bafd5
  support: supports
  summary: The text reports (phyto)ceramide from dihydrosphingosine-labeled M(IP)₂C
    and specifies that the data were not shown. The illustrated comparison used IPC.
  accessed_at: '2026-12-28T08:23:46.875381Z'
- evidence_id: isc1-mip2c-equation
  kind: database
  reference: RHEA:55701
  locator: Rhea 142, 55701 substrates → 55700_L → contains1 → Participant_55700_compound_14259
    → Compound_14259 → chebi and charge. / Rhea 142, 55701 products → 55700_R → contains1
    → Participant_55700_compound_14261 → Compound_14261 → chebi and charge. / Rhea
    142, 55701 products → 55700_R → contains1 → Participant_55700_compound_5774 →
    Compound_5774 → chebi and charge.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: RHEA:55701 has CHEBI:139090 on the input side with coefficient 1 and charge
    -2. RHEA:55701 has CHEBI:139148 on the output side with coefficient 1 and charge
    -3. RHEA:55701 has CHEBI:31998 on the output side with coefficient 1 and charge
    0.
  accessed_at: '2026-12-28T08:23:46.878594Z'
- evidence_id: isc1-mannosyldiinositol-phosphate
  kind: database
  reference: CHEBI:139148
  locator: 'ChEBI 255, #/entries/CHEBI:139148, label, structure, charge and formula
    statements.'
  snapshot_sha256: 1ef668685097ed5f51a2409d9931d187f9f6ac5a7962cdd1a439e1138b390eae
  support: supports
  summary: The charge −3 head group contains mannose and two phosphorylated inositol
    moieties.
  accessed_at: '2026-12-28T08:23:46.878658Z'
- evidence_id: isc1-er-annotation
  kind: authority
  reference: UniProtKB:P40015
  locator: '#/comments/8/subcellularLocations/0/location, #/comments/8/note'
  snapshot_sha256: b700f671423b60d26f3436835da468d20bd8bd937d25acbb0f727d9c332b6634
  support: supports
  summary: The reviewed entry lists ER membrane and describes predominant early ER
    localization. Both the location and growth-phase note cite PMID 14699160.
  accessed_at: '2026-12-28T08:23:46.878695Z'
- evidence_id: isc1-fraction-limit
  kind: primary_source
  reference: PMID:14699160
  locator: Discussion, four lines of localization evidence and caveat about crude
    fractions, indexed PDF p. 7.
  snapshot_sha256: 11486de2a67b52cb1e7a4115e418f7e8d2ab28346e83ca5ce8be3a732b3751fb
  support: supports
  summary: Early fluorescence overlapped the ER marker. The later pattern overlapped
    mitochondrial markers. ER membranes can sediment with both light and heavy fractions,
    so the crude pellet does not distinguish these locations on its own.
  accessed_at: '2026-12-28T08:23:46.878904Z'
- evidence_id: isc1-reporters
  kind: primary_source
  reference: PMID:14699160
  locator: Table I, GFP-Isc1 and FLAG-Isc1 rows, name and coding-region columns.
  snapshot_sha256: 11486de2a67b52cb1e7a4115e418f7e8d2ab28346e83ca5ce8be3a732b3751fb
  support: supports
  summary: Both reporters include the entire Isc1 coding sequence. The fluorescent
    construct and the epitope-tagged construct are distinct.
  accessed_at: '2026-12-28T08:23:46.878938Z'
- evidence_id: isc1-fractionation
  kind: primary_source
  reference: PMID:14699160
  locator: Results on FLAG-Isc1, Fig. 5a,b, indexed PDF p. 6.
  snapshot_sha256: 11486de2a67b52cb1e7a4115e418f7e8d2ab28346e83ca5ce8be3a732b3751fb
  support: supports
  summary: The overexpressed FLAG reporter was predominantly in the microsome-rich
    fraction at 4 h and predominantly in the mitochondria-rich fraction at 24 h. The
    direction of the redistribution agreed with the fluorescence observations.
  accessed_at: '2026-12-28T08:23:46.878962Z'
- evidence_id: isc1-colocalization
  kind: primary_source
  reference: PMID:14699160
  locator: Quantification paragraph and Results around Fig. 4c, indexed PDF pp. 3
    and 6.
  snapshot_sha256: 11486de2a67b52cb1e7a4115e418f7e8d2ab28346e83ca5ce8be3a732b3751fb
  support: supports
  summary: The denominator for colocalization was evaluable cells. GFP-Isc1 showed
    no mitochondrial colocalization at 4 h and 71% at 24 h. The authors describe continued
    proximity to the ER.
  accessed_at: '2026-12-28T08:23:46.878985Z'
- evidence_id: isc1-native-fraction
  kind: primary_source
  reference: PMID:17880915
  locator: PMC2121593, §3.1 and Fig. 1B, Mit and cell bars.
  snapshot_sha256: fe315407bda90ab08713eb23b28010348736534853e067e9965cbaa36a61bf33
  support: supports
  summary: Endogenous Isc1 specific activity was reported as 2.8 pmol/μg/h in purified
    wild-type mitochondria and 1.0 in whole-cell homogenate. Both deletion samples
    gave background values. The comparison does not identify an individual endogenous
    lipid substrate.
  accessed_at: '2026-12-28T08:23:46.879098Z'
- evidence_id: isc1-protein-topology
  kind: authority
  reference: UniProtKB:P40015
  locator: '#/comments/8/subcellularLocations/1/location, #/comments/8/subcellularLocations/1/topology'
  snapshot_sha256: b700f671423b60d26f3436835da468d20bd8bd937d25acbb0f727d9c332b6634
  support: supports
  summary: The location term is mitochondrial outer membrane, citing PMIDs 14699160
    and 17880915. The separate multipass topology annotation has ECO:0000255.
  accessed_at: '2026-12-28T08:23:46.879127Z'
- evidence_id: isc1-pgs1-limit
  kind: primary_source
  reference: PMID:15611094
  locator: '#/resultList/result/0/abstractText'
  snapshot_sha256: 13c0475e0c7180e8156869e527075505cd87dae64bca6293d1c8f74af2d329f5
  support: supports
  summary: Loss of PGS1 impaired the growth-associated increase in Isc1 activity and
    the post-diauxic rise in phytoceramide. A role for PG or cardiolipin as endogenous
    activator is proposed. The abstract does not resolve a direct interaction.
  accessed_at: '2026-12-28T08:23:46.879300Z'
- evidence_id: isc1-flag-tag
  kind: primary_source
  reference: PMID:17880915
  locator: PMC2121593, §§2.4, 2.5, 3.1 and Fig. 1C,D.
  snapshot_sha256: fe315407bda90ab08713eb23b28010348736534853e067e9965cbaa36a61bf33
  support: supports
  summary: Submitochondrial fractionation and protease sensitivity used N-terminally
    FLAG-tagged Isc1 in the deletion background. The authors explicitly allow that
    the exposed portion could be limited to the FLAG tag.
  accessed_at: '2026-12-28T08:23:46.879418Z'
- evidence_id: isc1-outer-membrane
  kind: primary_source
  reference: PMID:17880915
  locator: PMC2121593, §3.1, Fig. 1C, membrane and supernatant pairs, and Fig. 1D,
    lanes 1–4.
  snapshot_sha256: fe315407bda90ab08713eb23b28010348736534853e067e9965cbaa36a61bf33
  support: supports
  summary: FLAG-Isc1 remained with the membrane fraction like integral Cox3. In intact
    mitochondria the FLAG signal was protease-sensitive like porin, whereas Cox3 remained
    protected. Outer membrane association is supported, but catalytic orientation
    is unresolved.
  accessed_at: '2026-12-28T08:23:46.879520Z'
- evidence_id: isc1-c26-configuration
  kind: database
  reference: CHEBI:52374
  locator: 'ChEBI 255, #/entries/CHEBI:52374 statements for chemrof:inchi_string,
    chemrof:generalized_empirical_formula and IUPAC name.'
  snapshot_sha256: 9fec26258807e284bbf8ce90177e5371c20a5b761d12fb3d0c3cb062115eccdd
  support: supports
  summary: The C44H89NO5 lipid has a C26 acyl chain with a hydroxyl at C2. In the
    InChI, atom 42 carries O48 next to carbonyl C44. The tetrahedral layer /t40-,41+,42?,43-
    specifies the base centers and leaves acyl C2 undetermined.
  accessed_at: '2026-12-28T08:23:46.880295Z'
- evidence_id: isc1-normal-enrichment
  kind: primary_source
  reference: PMID:17880915
  locator: PMC2121593, §3.2 and Fig. 3A,D, α-HO-Phyto C26-Cer.
  snapshot_sha256: fe315407bda90ab08713eb23b28010348736534853e067e9965cbaa36a61bf33
  support: supports
  summary: The most abundant species in the wild-type mitochondrial fraction was α-hydroxylated
    C26 phytoceramide. The authors report 21.7-fold enrichment relative to whole cells,
    using the ratio of lipid per phospholipid in the two samples.
  accessed_at: '2026-12-28T08:23:46.880399Z'
- evidence_id: isc1-annotation
  kind: authority
  reference: UniProtKB:P40015
  locator: '#/comments/0/texts/0'
  snapshot_sha256: b700f671423b60d26f3436835da468d20bd8bd937d25acbb0f727d9c332b6634
  support: supports
  summary: The reviewed entry attributes cleavage of IPC, MIPC and M(IP)₂C to Isc1
    and cites PMID 11006294. It also describes regulation of mitochondrial sphingolipid
    metabolism.
  accessed_at: '2026-12-28T08:23:46.880429Z'
- evidence_id: isc1-nonhydroxylated
  kind: database
  reference: CHEBI:52980
  locator: 'ChEBI 255, #/entries/CHEBI:52980 statements for IUPAC name and chemrof:generalized_empirical_formula.'
  snapshot_sha256: 9fec26258807e284bbf8ce90177e5371c20a5b761d12fb3d0c3cb062115eccdd
  support: supports
  summary: The C44H89NO4 molecule is a hexacosanamide of a (2S,3S,4R) trihydroxy C18
    base. Its C26 acyl chain has no hydroxy group.
  accessed_at: '2026-12-28T08:23:46.880462Z'
- evidence_id: isc1-forward-directions
  kind: database
  reference: https://ftp.expasy.org/databases/rhea/tsv/rhea-directions.tsv
  locator: Rhea 142, row master IDs 55688, 55696 and 55700, left-to-right column.
  snapshot_sha256: deae1911da372c70ee8fc97992809c7923e63b288a8702fc4396edcb2633fb04
  support: supports
  summary: Their forward reaction identifiers are 55689, 55697 and 55701. Each row
    also distinguishes the reverse and bidirectional forms.
  accessed_at: '2026-12-28T08:23:46.881005Z'
- evidence_id: isc1-panel-1a
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3f95/2121593/6dda9c12983e/nihms-34862-f0001.jpg
  locator: PMC2121593, Fig. 1A, lanes 1–8.
  snapshot_sha256: 44a69030acda818aa3cf6d02637537205f6e6ced0b49bfb9a7c38cb8f9ba9cfb
  support: supports
  summary: Cox3 predominates in the purified mitochondrial lanes and Dpm1 in the postmitochondrial
    lanes.
  accessed_at: '2026-12-28T08:23:46.881255Z'
- evidence_id: isc1-panel-1b
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3f95/2121593/bb9801f81989/nihms-34862-f0002.jpg
  locator: PMC2121593, Fig. 1B–D.
  snapshot_sha256: 60f575fcfbf0b23f9f6aa5edb005bc6e266235bf5bded666806cd789b0876484
  support: supports
  summary: The WT mitochondrial activity bar is above the whole-cell bar. The FLAG
    blot shows retention with membranes and loss of signal with protease in intact
    mitochondria.
  accessed_at: '2026-12-28T08:23:46.881444Z'
- evidence_id: isc1-panel-3a
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3f95/2121593/8fd36fc38eeb/nihms-34862-f0004.jpg
  locator: PMC2121593, Fig. 3A–C.
  snapshot_sha256: 5305247ccc163ec9483a62914292c793e6cae809186724a2ec041c69f7bd68fa
  support: supports
  summary: The α-hydroxy C26 phytoceramide bar occupies the upper segment of the broken
    axis. Nonhydroxylated C26 phytoceramide is much lower.
  accessed_at: '2026-12-28T08:23:46.881724Z'
- evidence_id: isc1-panel-3b
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3f95/2121593/b59cbe110867/nihms-34862-f0005.jpg
  locator: PMC2121593, Fig. 3D,E.
  snapshot_sha256: 326cea0dcd99dcaafef2a0ea2d706010cd932ca4f9198163e7b23f385d522a26
  support: supports
  summary: Panel D places mitochondrial abundance in the numerator. The hydroxylated
    C26 point is above twenty. Panel E inverts the ratio for a different subset.
  accessed_at: '2026-12-28T08:23:46.881939Z'
- evidence_id: isc1-panel-4a
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3f95/2121593/0eede0cf1be3/nihms-34862-f0006.jpg
  locator: PMC2121593, Fig. 4A–C.
  snapshot_sha256: 17a3a786de257a359300d97215053b5ea95a75fbac104be9fe79c8fbf1d95ea0
  support: supports
  summary: Panel A shows the hydroxylated C26 species in deletion whole cells. This
    is the denominator of the deletion enrichment comparison.
  accessed_at: '2026-12-28T08:23:46.882125Z'
- evidence_id: isc1-panel-4b
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3f95/2121593/49ca6c255c61/nihms-34862-f0007.jpg
  locator: PMC2121593, Fig. 4D–F.
  snapshot_sha256: 1ea70ec6214c3a9e00dbca4fefd4639473664c47a56925c405db6ea2eecb58ce
  support: supports
  summary: Panel D shows hydroxylated and nonhydroxylated C26 phytoceramides in deletion
    mitochondria. It is on a different scale from WT Fig. 3A.
  accessed_at: '2026-12-28T08:23:46.882414Z'
- evidence_id: isc1-panel-5a
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3f95/2121593/90f1388c7fdc/nihms-34862-f0008.jpg
  locator: PMC2121593, Fig. 5A,B.
  snapshot_sha256: 906912644f4baddb2d7153cdd4db60bf40138a158507b8401934e9e4741ed763
  support: supports
  summary: Panel A plots WT divided by the deletion value for depleted lipids. Panel
    B reverses the ratio and shows elevated nonhydroxylated C26 phytoceramide in deletion
    mitochondria.
  accessed_at: '2026-12-28T08:23:46.882583Z'
- evidence_id: isc1-panel-5b
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3f95/2121593/293a1bb411d3/nihms-34862-f0009.jpg
  locator: PMC2121593, Fig. 5C.
  snapshot_sha256: 11d5ef545705c97abfa527992fafe7df1c6b2728998bed41ed4f954e492fe165
  support: supports
  summary: The FLAG-ISC1 sample partially recovers the α-hydroxylated C26 pool relative
    to WT and reduces the excess of nonhydroxylated C26 phytoceramide.
  accessed_at: '2026-12-28T08:23:46.882762Z'
- evidence_id: isc1-abstract-11006294
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A11006294+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  locator: 'Europe PMC, MED 11006294, #/resultList/result/0/abstractText.'
  snapshot_sha256: cd5b0eb1b9d6b7d77e120e6d0995a7bffad54b0aa9ebb87ab09628efcc465c06
  support: supports
  summary: The abstract gives the substrate class and describes loss of the endogenous
    activity. The Table I residual value for M(IP)₂C takes precedence for that substrate.
  accessed_at: '2026-12-28T08:23:46.882899Z'
- evidence_id: isc1-abstract-14699160
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A14699160+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  locator: 'Europe PMC, MED 14699160, #/resultList/result/0/abstractText.'
  snapshot_sha256: 644476cd8192117e0e05093f49dbc3f45fd85445683a057b40c7e6d7a6b6e517
  support: supports
  summary: The reported early ER and later mitochondrial association agrees with the
    indexed localization results. Activation through relocation is a proposed interpretation.
  accessed_at: '2026-12-28T08:23:46.883020Z'
- evidence_id: isc1-abstract-17880915
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A17880915+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  locator: 'Europe PMC, MED 17880915, #/resultList/result/0/abstractText.'
  snapshot_sha256: 3b222f5879ac3292e951cc50339019994f454f0ee079b456fead90d6fb1b5ca0
  support: supports
  summary: The abstract separates endogenous mitochondrial activity from outer membrane
    localization of a tagged protein. The Results further identify the major C26 species.
  accessed_at: '2026-12-28T08:23:46.883154Z'
- evidence_id: ipc-erad-agent
  kind: authority
  reference: CHEBI:61739
  locator: ChEBI 255, CHEBI:61739, label, definition and empirical formula.
  summary: Aureobasidin A is a cyclic depsipeptide with formula C60H92N8O10.
  snapshot_sha256: 7ab4fe1baae40d9165f179e88655d0b2d2a0820493e8052efd0a1ebd673c2e72
  support: supports
  accessed_at: '2026-12-28T13:46:07.921406Z'
- evidence_id: ipc-erad-complex
  kind: authority
  reference: GO:0070916
  locator: QuickGO entry GO:0070916, definition and taxon example.
  summary: The synthase complex contains a catalytic and a regulatory subunit. In
    Saccharomyces these are Aur1 and Kei1, respectively.
  snapshot_sha256: 36124f4c00c21966486b267728994c64886957f68306e21932cec6132732fbd6
  support: supports
  accessed_at: '2026-12-28T13:46:07.921406Z'
- evidence_id: ipc-erad-assay
  kind: primary_source
  reference: PMID:41708645
  locator: Results and Fig. 4A–B, fluorescent ceramide assay and legend.
  summary: Aureobasidin A inhibited the purified yeast complex in the C6-NBD-ceramide
    assay. The authors report similar inhibition for the wild-type preparation, the
    ALFA construct and the nanobody-bound construct across three independent repetitions.
  snapshot_sha256: 96151826280a256ab913fce7e7478c6b4cee76b21716b8f9d4d591b2159ac042
  support: supports
  accessed_at: '2026-12-28T13:46:07.921406Z'
- evidence_id: ipc-erad-structure
  kind: primary_source
  reference: PMID:41708645
  locator: Fig. 4C–G, ligand density and overlay of the two bound structures.
  summary: The inhibitor occupies the reaction chamber in Aur1. Its modeled position
    overlaps part of the ceramide in the other structure. The comparison uses the
    nanobody-bound ALFA complex.
  snapshot_sha256: 96151826280a256ab913fce7e7478c6b4cee76b21716b8f9d4d591b2159ac042
  support: supports
  accessed_at: '2026-12-28T13:46:07.921406Z'
- evidence_id: ipc-erad-construct
  kind: primary_source
  reference: PMID:41708645
  locator: Methods, protein expression and purification. Results, construct design
    and Fig. 4B–C.
  summary: The yeast complex was produced in HEK293F cells with Flag-tagged Aur1.
    In the structural preparation an ALFA tag replaces residues 127–131 of Kei1 and
    binds a nanobody. Panel B includes controls without the nanobody and without the
    ALFA substitution.
  snapshot_sha256: 96151826280a256ab913fce7e7478c6b4cee76b21716b8f9d4d591b2159ac042
  support: supports
  accessed_at: '2026-12-28T13:46:07.921406Z'
- evidence_id: ipc-erad-fluor
  kind: primary_source
  reference: PMID:10606729
  locator: Abstract, fluorometric HPLC assay and last sentence.
  summary: The authors report tight binding and a noncompetitive fit with respect
    to the fluorescent short-chain ceramide in the S. cerevisiae assay.
  snapshot_sha256: e073b728118cf85854763bc1c14ca2b76fa49b22fb12d52c17fc407f442bfdc6
  support: supports
  accessed_at: '2026-12-28T13:46:07.921406Z'
- evidence_id: ipc-erad-membrane
  kind: primary_source
  reference: PMID:19047657
  locator: Abstract, detergent-washed membranes and wild-type S. cerevisiae enzyme.
  summary: The yeast wild-type membrane activity showed time-dependent inhibition
    that the authors classified as irreversible. Their separate mutant and compound
    comparisons do not describe the wild-type preparation.
  snapshot_sha256: f8793fd5a65b52fbb6fa718e29d1ea5784fc8f17159acdbf316b86d41b44b3ad
  support: supports
  accessed_at: '2026-12-28T13:46:07.921406Z'
- evidence_id: ipc-erad-golgi
  kind: primary_source
  reference: PMID:10888667
  locator: Abstract, Aur1p immunofluorescence and fractionation.
  summary: Both assays place yeast Aur1 in the Golgi apparatus. The authors describe
    a lumen-facing active site as apparent. They do not resolve a particular cisterna
    in the abstract.
  snapshot_sha256: 576c8b5077d51c75ad5de19728ee67cab15e62907e8eb9c77cfce5cb5aa1b867
  support: supports
  accessed_at: '2026-12-28T13:46:07.921406Z'
- evidence_id: ipc-erad-kei
  kind: database
  reference: UniProtKB:Q06346
  locator: Reviewed Q06346, genes[0], organism, comments[0–1] and SGD cross-reference.
  summary: KEI1 (YDR367W, SGD S000002775) encodes the regulatory subunit of the S288C
    complex that also contains Aur1. This identifies the reference subunit independently
    of the experimental allele.
  snapshot_sha256: 07e09313d03ae894fd3cd6527cfc4aaa754ee4a6a898328605ba6f70bb9489de
  support: supports
  accessed_at: '2026-12-28T13:46:07.921406Z'
- evidence_id: ipc-erad-process
  kind: authority
  reference: GO:0036503
  locator: GO 2026-07-26, GO:0036503, label and definition.
  summary: ER-associated degradation (ERAD) targets ER proteins for cytosolic proteasomal
    degradation. Recognition, dislocation from the ER and proteasomal degradation
    are distinct stages.
  snapshot_sha256: fb6f21ca55fa2eeed691f3c7112b3119fa1cf915dfae4fc116b060e11e2a9905
  support: supports
  accessed_at: '2026-12-28T13:46:07.921406Z'
- evidence_id: ipc-erad-control
  kind: primary_source
  reference: PMID:36638172
  locator: Fig. 2E–F, cellular controls for the degradation assays.
  summary: In the presence of aureobasidin A, the cytosolic reporters Cit2 and UBL-mScarlet-Su9
    still decayed while the ER substrates in the paired comparisons persisted.
  snapshot_sha256: 8dc95df3ac3c940748c58222c394521b261111a932561600b11762fe59f29e5b
  support: supports
  accessed_at: '2026-12-28T13:46:07.921406Z'
- evidence_id: ipc-erad-aur
  kind: primary_source
  reference: PMID:36638172
  locator: Fig. 2H and Results, second-copy comparison. Fig. 4D–E and accompanying
    Results.
  summary: With endogenous AUR1 present, the authors compared additional tagged Aur1
    forms. In the presence of aureobasidin A, CPY* and Erg3 persisted with extra wild-type
    Aur1 and continued to decay with the alternate form.
  snapshot_sha256: 8dc95df3ac3c940748c58222c394521b261111a932561600b11762fe59f29e5b
  support: supports
  accessed_at: '2026-12-28T13:46:07.921406Z'
- evidence_id: ipc-erad-allele
  kind: primary_source
  reference: PMID:36638172
  locator: Fig. 3B–I, blots and plots. Results on the hypomorphic kei1-1 allele.
  summary: CPY* and Hrd1 decayed more slowly in kei1-1 cells at both temperatures.
    The cytosolic reporter decayed in both backgrounds. The text groups Erg3 with
    both temperatures, but panels F–G display only the lower one.
  snapshot_sha256: 8dc95df3ac3c940748c58222c394521b261111a932561600b11762fe59f29e5b
  support: supports
  accessed_at: '2026-12-28T13:46:07.921406Z'
- evidence_id: ipc-erad-table
  kind: primary_source
  reference: DOI:10.1126/sciadv.add8579
  locator: Tables S1–S2, JHY247, pJH70, pJH97 and pJH99.
  summary: The yeast table identifies JHY247 as kei1-1. The plasmid table lists two
    tagged Aur1 forms for the comparison in Figures 2 and 4. The allele comparison
    and the extra-copy comparison use separate strains.
  snapshot_sha256: 0004c25b81203da392d815ca9935e31ec08970b582d13be58f4d28ef7f598599
  support: supports
  accessed_at: '2026-12-28T13:46:07.921406Z'
- evidence_id: ipc-erad-pools
  kind: primary_source
  reference: PMID:36638172
  locator: Fig. 4D–G and Dataset S1, Class row 9, Class-normalized row 15, VLC-Cer
    row 40.
  summary: The mean IPC fraction in cells with extra wild-type Aur1 fell from 2.56
    to 1.40 mol% with inhibitor. The comparison with the alternate copy gave 1.89
    and 1.85 mol%. Each mean uses two entries. The separately measured Cer 44:0;4
    signal rose in the first comparison.
  snapshot_sha256: 8dc95df3ac3c940748c58222c394521b261111a932561600b11762fe59f29e5b
  support: supports
  accessed_at: '2026-12-28T13:46:07.921406Z'
- evidence_id: ipc-erad-poolskei
  kind: primary_source
  reference: PMID:36638172
  locator: Fig. 4F–G and Dataset S1, Class row 9 and Class-normalized row 15, temperature-matched
    pairs.
  summary: The IPC means in wild-type and kei1-1 cells were 2.88 and 1.24 mol% at
    the lower temperature and 3.47 and 1.62 mol% at the higher temperature. These
    are relative lipid abundances.
  snapshot_sha256: 8dc95df3ac3c940748c58222c394521b261111a932561600b11762fe59f29e5b
  support: supports
  accessed_at: '2026-12-28T13:46:07.921406Z'
- evidence_id: ipc-erad-extraction
  kind: primary_source
  reference: PMID:36638172
  locator: Results and legends for Figs. 6E–F and 7A–D, separate Erg3 assays.
  summary: Under IPC synthase inhibition the authors detected increased ubiquitinated
    Erg3 in microsomes and reduced extraction of Erg3 into the cytoplasmic fraction.
    The ubiquitination and fractionation assays used differently tagged reporters.
  snapshot_sha256: 8dc95df3ac3c940748c58222c394521b261111a932561600b11762fe59f29e5b
  support: supports
  accessed_at: '2026-12-28T13:46:07.921406Z'
- evidence_id: ipc-erad-bases
  kind: primary_source
  reference: PMID:36638172
  locator: Fig. 5A–B, CPY*-3xHA blots and quantification. Results on hydroxylation
    mutants.
  summary: The inhibitor still slowed CPY* loss in cells lacking Scs7. The difference
    largely disappeared in cells lacking Sur2 alone or together with Scs7. This comparison
    separates the contribution of base hydroxylation from that of the acyl group.
  snapshot_sha256: 8dc95df3ac3c940748c58222c394521b261111a932561600b11762fe59f29e5b
  support: supports
  accessed_at: '2026-12-28T13:46:07.921406Z'
- evidence_id: ipc-erad-lipid
  kind: primary_source
  reference: PMID:36638172
  locator: Results accompanying Fig. 5J and Discussion, assignment of the candidate
    lipid.
  summary: The authors favor α-hydroxy phytoceramide for the Cer 44:0;4 signal. The
    enriched pellet carried markers of both ER and plasma membrane. Its lipid signal
    cannot be assigned exclusively to the ER.
  snapshot_sha256: 8dc95df3ac3c940748c58222c394521b261111a932561600b11762fe59f29e5b
  support: context_only
  accessed_at: '2026-12-28T13:46:07.921406Z'
- evidence_id: ipc-erad-sheets
  kind: primary_source
  reference: DOI:10.1126/sciadv.add8579
  locator: Dataset descriptions after Table S2, compared with the workbook headers
    in the article ZIP.
  summary: The PDF calls the elo3 comparison Dataset S2 and the fractionation comparison
    S3. The supplied S2 workbook has the whole-cell and P13K columns, while the S3
    workbook has the WT and Elo3 columns. The experiments are identifiable by their
    headers.
  snapshot_sha256: 0004c25b81203da392d815ca9935e31ec08970b582d13be58f4d28ef7f598599
  support: context_only
  accessed_at: '2026-12-28T13:46:07.921406Z'
- evidence_id: ipc-erad-mixed
  kind: primary_source
  reference: PMID:36638172
  locator: Fig. 5J and add8579_Dataset_S2.xlsx, molp data and subspecies (mol%) row
    30. Compare the names in the supplementary PDF.
  summary: For Cer 44:0;4 the pellet to whole-cell signal ratio was 1.7 without inhibitor
    and 4.3 with inhibitor, calculated within each condition. These samples did not
    compare Ypc1 with Ydc1.
  snapshot_sha256: 8dc95df3ac3c940748c58222c394521b261111a932561600b11762fe59f29e5b
  support: context_only
  accessed_at: '2026-12-28T13:46:07.921406Z'
- evidence_id: ipc-erad-constructs
  kind: primary_source
  reference: DOI:10.1126/sciadv.add8579
  locator: Table S2, Figure 5 plasmid rows pJH143 and pJH144.
  summary: The table lists PGK1 promoter and V5 entries for YDC1 and YPC1. These annotations
    conflict with the promoter and tags described in the Figure 5H legend.
  snapshot_sha256: 0004c25b81203da392d815ca9935e31ec08970b582d13be58f4d28ef7f598599
  support: context_only
  accessed_at: '2026-12-28T13:46:07.921406Z'
- evidence_id: ipc-erad-ypc1id
  kind: database
  reference: UniProtKB:P38298
  locator: Reviewed P38298, genes[0], organism and SGD cross-reference.
  summary: The S288C entry links YPC1 (YBR183W) to SGD S000000387. This identifies
    the reference protein and leaves the experimental construct separate.
  snapshot_sha256: 622aedda169c3a5e78c4241fa418eec8e236da83b165d3f258cd64e7045f1a22
  support: supports
  accessed_at: '2026-12-28T13:46:07.921406Z'
- evidence_id: ipc-erad-ypc1
  kind: primary_source
  reference: PMID:36638172
  locator: Fig. 5H–I, Ypc1 lanes, vector controls and quantification. See also the
    corresponding Results paragraph.
  summary: In the presence of aureobasidin A, more CPY*-3xHA disappeared over the
    hour in cells overexpressing Ypc1 than in the vector control. Panel H labels Ypc1
    with 3xFlag and shows a Flag signal. The legend names the GPD promoter. Panel
    I reports means and SEM from three experiments.
  snapshot_sha256: 8dc95df3ac3c940748c58222c394521b261111a932561600b11762fe59f29e5b
  support: supports
  accessed_at: '2026-12-28T13:46:07.921406Z'
- evidence_id: ipc-erad-ydc1id
  kind: database
  reference: UniProtKB:Q02896
  locator: Reviewed Q02896, genes[0], organism and SGD cross-reference.
  summary: The S288C entry links YDC1 (YPL087W) to SGD S000006008. This identifies
    the reference protein and leaves the experimental construct separate.
  snapshot_sha256: 7ede7b4564c0cfae68db5ad2928232ccfbc7e8ac221bbe5a5aa6f0b5978158d9
  support: supports
  accessed_at: '2026-12-28T13:46:07.921406Z'
- evidence_id: ipc-erad-ydc1
  kind: primary_source
  reference: PMID:36638172
  locator: Fig. 5H–I, Ydc1 lanes, vector controls and quantification. See also the
    corresponding Results paragraph.
  summary: In the presence of aureobasidin A, more CPY*-3xHA disappeared over the
    hour in cells overexpressing Ydc1 than in the vector control. Panel H labels Ydc1
    with 3xFlag and shows a Flag signal. The legend names the GPD promoter. Panel
    I reports means and SEM from three experiments.
  snapshot_sha256: 8dc95df3ac3c940748c58222c394521b261111a932561600b11762fe59f29e5b
  support: supports
  accessed_at: '2026-12-28T13:46:07.921406Z'
- evidence_id: ipc-erad-sur2id
  kind: database
  reference: UniProtKB:P38992
  locator: Reviewed P38992, genes[0], organism and SGD cross-reference.
  summary: The S288C entry links SUR2 (YDR297W) to SGD S000002705. This identifies
    the reference protein and leaves the experimental construct separate.
  snapshot_sha256: 624eecd6dda321c82c04d52562baa1019e876050dca42cad1887ed59cddd6214
  support: supports
  accessed_at: '2026-12-28T13:46:07.921406Z'
- evidence_id: ipc-erad-flag-panel
  kind: primary_source
  reference: PMID:36638172
  locator: PMC9839339.1, sciadv.add8579-f5.jpg, Fig. 5H and I, expression and control
    lanes.
  summary: The panel labels separate Ydc1 and Ypc1 arms and includes a Flag immunoblot
    below the CPY* blot. Both arms show greater reporter loss than the inhibited vector
    control. The image alone cannot distinguish the promoters.
  snapshot_sha256: 69c7731ff8edac5c649a86e0bbdce4bb192788e6f6ffd77a41b79a6ae4f82994
  support: supports
  accessed_at: '2026-12-28T13:46:07.921406Z'
- evidence_id: ipc-erad-temperature
  kind: primary_source
  reference: PMID:36638172
  locator: PMC9839339.1, sciadv.add8579-f3.jpg, Fig. 3B–I, temperature labels and
    matched controls.
  summary: The figure shows CPY* and Hrd1 measurements at 26.5 and 32 °C. The Erg3
    pair is labeled 26.5 °C. The cytosolic reporter decays in both backgrounds at
    both temperatures.
  snapshot_sha256: 83280a235beb136ab163466bf968d1c125eb8d15b34e94b7bda3135ec9434fb5
  support: supports
  accessed_at: '2026-12-28T13:46:07.921406Z'
- evidence_id: ipc-erad-cell-pairs
  kind: primary_source
  reference: PMID:36638172
  locator: Dataset archive, add8579_Dataset_S1.xlsx, Class row 9, Class-normalized
    row 15 and VLC-Cer row 40.
  summary: All eight IPC class means match the averages of their paired raw entries.
    The Aur1 and Kei1 comparisons lack a corresponding lipid series for the two tagged
    ceramidases.
  snapshot_sha256: 7e0f34f93efdcb6ab6cca1b1876377159f7181f3aa33d07b59b50b8f64556ca4
  support: supports
  accessed_at: '2026-12-28T13:46:07.921406Z'
- evidence_id: ipc-erad-zip
  kind: primary_source
  reference: PMID:36638172
  locator: Dataset archive, add8579_Dataset_S2.xlsx and add8579_Dataset_S3.xlsx, molp
    data lines 2 and 30 and subspecies (mol%) line 30.
  summary: Both sheets have matching whole-cell controls. The S2 fraction measurements
    reproduce the published ratios. For untreated Elo3 both raw Cer 44:0;4 cells are
    blank, although the S3 summary shows zero. A fold change against that baseline
    is undefined.
  snapshot_sha256: 7e0f34f93efdcb6ab6cca1b1876377159f7181f3aa33d07b59b50b8f64556ca4
  support: context_only
  accessed_at: '2026-12-28T13:46:07.921406Z'
- evidence_id: sph-flux-branches
  kind: primary_source
  reference: PMID:26977056
  locator: Figure 3B–C and Results on conversion of C17 bases to ceramide.
  summary: Yeast given C17 dihydrosphingosine formed both dihydroceramide and phytoceramide.
    Hydroxylation of the free base and hydroxylation after acylation could both explain
    the phytoceramide signal. This tracer does not distinguish the order for a C18
    base.
  snapshot_sha256: 83e0b75a5fdae28c90a35de7d6f9fe3750ee8a24ec7ff409213e183508e0ff85
  support: context_only
  accessed_at: '2026-12-28T15:01:41.263494Z'
- evidence_id: sph-flux-spectrum
  kind: primary_source
  reference: PMID:26977056
  locator: Figure 2A–B and the opening Results paragraph. Compare the Figure S1 legend.
  summary: After C17 phytosphingosine feeding, a signal at m/z 696.5 appeared alongside
    the endogenous peak at 710.5. The text gives 10 µM for this comparison, while
    the Figure 2 and S1 legends give 25 µM. The peak assignment does not require selecting
    a dose.
  snapshot_sha256: 83e0b75a5fdae28c90a35de7d6f9fe3750ee8a24ec7ff409213e183508e0ff85
  support: supports
  accessed_at: '2026-12-28T15:01:41.263494Z'
- evidence_id: sph-flux-fragments
  kind: primary_source
  reference: DOI:10.1194/jlr.D066472
  locator: Figure S1A–B, negative and positive ion spectra and fragment assignments.
  summary: Negative ions at m/z 411.3 and 365.3 support a hydroxylated C26 acyl chain.
    Positive fragments near 286, 268 and 250 support the C17 base. This resolves the
    chain lengths in the tracer product without establishing acyl C2 configuration
    or the chain split in endogenous ceramide.
  snapshot_sha256: 562280abfdaf74cb54b43173a3869d327ea1ce99089c0ae59a0d944a0963970e
  support: supports
  accessed_at: '2026-12-28T15:01:41.263494Z'
- evidence_id: sph-flux-double
  kind: primary_source
  reference: DOI:10.1194/jlr.D066472
  locator: Table S1, W303-1A and lac1Δ lag1Δ rows. Compare Figure 4D of the article.
  summary: The strain lacking both ceramide synthases is a W303-1A derivative with
    lac1::LEU2 and lag1::TRP1. The two genes were disrupted together. This comparison
    cannot distinguish their individual contributions or identify the active assembly.
  snapshot_sha256: 562280abfdaf74cb54b43173a3869d327ea1ce99089c0ae59a0d944a0963970e
  support: context_only
  accessed_at: '2026-12-28T15:01:41.263494Z'
- evidence_id: sph-flux-synthases
  kind: primary_source
  reference: PMID:26977056
  locator: Figure 4D, C17 Cer-B and Cer-C bars, and accompanying Results.
  summary: The lac1 lag1 double mutant accumulated much less of both C17 ceramide
    B and C than wild type after receiving C17 phytosphingosine. This supports a role
    for the synthases in acylating the supplied base. The comparison does not test
    the mixed complex in isolation.
  snapshot_sha256: 83e0b75a5fdae28c90a35de7d6f9fe3750ee8a24ec7ff409213e183508e0ff85
  support: supports
  accessed_at: '2026-12-28T15:01:41.263494Z'
- evidence_id: sph-flux-strain
  kind: primary_source
  reference: DOI:10.1194/jlr.D066472
  locator: Table S1, BY4742 and the elo3Δ, scs7Δ and yor1Δ rows.
  summary: The ELO3, SCS7 and YOR1 disruptions were tested in separate BY4742 derivatives.
    They differ in genetic background from the W303-1A derivative used for the double
    synthase deletion.
  snapshot_sha256: 562280abfdaf74cb54b43173a3869d327ea1ce99089c0ae59a0d944a0963970e
  support: context_only
  accessed_at: '2026-12-28T15:01:41.263494Z'
- evidence_id: sph-flux-length
  kind: primary_source
  reference: PMID:26977056
  locator: Figure 4A–B, comparison of C17 ceramide C with 43 or 41 carbons.
  summary: In the elo3 mutant the authors found no detectable C17 ceramide C with
    a C26 acyl chain. The shorter C24 species was detectable. The comparison supports
    dependence on acyl-chain supply without identifying the catalyst for either modification.
  snapshot_sha256: 83e0b75a5fdae28c90a35de7d6f9fe3750ee8a24ec7ff409213e183508e0ff85
  support: supports
  accessed_at: '2026-12-28T15:01:41.263494Z'
- evidence_id: sph-flux-scs7
  kind: primary_source
  reference: PMID:26977056
  locator: Figure 4C and Results on Scs7. The panel plots ceramide B.
  summary: After C17 phytosphingosine feeding, cells lacking Scs7 accumulated more
    C17 ceramide B than wild type. The authors report impaired conversion to ceramide
    C. The plotted precursor accumulation supports acyl hydroxylation but does not
    locate it relative to headgroup addition.
  snapshot_sha256: 83e0b75a5fdae28c90a35de7d6f9fe3750ee8a24ec7ff409213e183508e0ff85
  support: supports
  accessed_at: '2026-12-28T15:01:41.263494Z'
- evidence_id: sph-flux-fumonisin
  kind: primary_source
  reference: PMID:26977056
  locator: Figure 4E and its legend, paired comparisons within the yor1 deletion strain.
  summary: Fumonisin B1 treatment lowered both C17 and endogenous C18 ceramide C in
    cells lacking the transporter Yor1. This links the two pools to ceramide synthesis
    without distinguishing Lag1 from Lac1.
  snapshot_sha256: 83e0b75a5fdae28c90a35de7d6f9fe3750ee8a24ec7ff409213e183508e0ff85
  support: supports
  accessed_at: '2026-12-28T15:01:41.263494Z'
- evidence_id: sph-flux-accumulation
  kind: primary_source
  reference: PMID:26977056
  locator: Figure 4F and its legend, wild-type cells, 30-minute tracer exposure.
  summary: When aureobasidin A inhibited IPC synthesis, both C17 and endogenous C18
    ceramide C accumulated. The increase supports consumption of hydroxylated ceramide
    by the IPC branch. It does not establish that every molecule undergoes hydroxylation
    before IPC synthesis.
  snapshot_sha256: 83e0b75a5fdae28c90a35de7d6f9fe3750ee8a24ec7ff409213e183508e0ff85
  support: supports
  accessed_at: '2026-12-28T15:01:41.263494Z'
- evidence_id: sph-flux-downstream
  kind: primary_source
  reference: PMID:26977056
  locator: Figure 5G–H and legend. Compare the separate ceramide measurements in Figure
    4F.
  summary: In the 45-minute tracer experiment, aureobasidin A lowered IPC-C and MIPC-C
    for both the C17 tracer and endogenous C18 pools. The response supports IPC as
    a precursor of MIPC without distinguishing the two mannosyltransferases.
  snapshot_sha256: 83e0b75a5fdae28c90a35de7d6f9fe3750ee8a24ec7ff409213e183508e0ff85
  support: supports
  accessed_at: '2026-12-28T15:01:41.263494Z'
- evidence_id: sph-flux-time
  kind: primary_source
  reference: PMID:26977056
  locator: Figure 5A–F and accompanying Results on complex sphingolipids.
  summary: The C17 tracer appeared in both IPC-C and MIPC-C over time. Both signals
    rose with added C17 phytosphingosine. The authors report no corresponding increase
    in natural IPC and MIPC. The curves alone do not establish a direct transfer between
    enzymes.
  snapshot_sha256: 83e0b75a5fdae28c90a35de7d6f9fe3750ee8a24ec7ff409213e183508e0ff85
  support: supports
  accessed_at: '2026-12-28T15:01:41.263494Z'
- evidence_id: sph-flux-ipc
  kind: primary_source
  reference: DOI:10.1194/jlr.D066472
  locator: Figure S2A and C and the Figure S2 legend, washout after a 90-minute pulse.
  summary: C17 IPC-C remained detectable at 52 hours after washout. Its mean signal
    rose early and later fell. The endogenous panel combines IPCs and MIPCs. These
    pool measurements give no Isc1-specific cleavage rate for a C18 substrate.
  snapshot_sha256: 562280abfdaf74cb54b43173a3869d327ea1ce99089c0ae59a0d944a0963970e
  support: context_only
  accessed_at: '2026-12-28T15:01:41.263494Z'
- evidence_id: sph-flux-mipc
  kind: primary_source
  reference: DOI:10.1194/jlr.D066472
  locator: Figure S2B and C and the Figure S2 legend, washout after a 90-minute pulse.
  summary: C17 MIPC-C remained detectable through 52 hours after washout. The experiment
    did not compare ISC1 genotypes or trace release of C18 phytoceramide. Persistence
    alone cannot exclude turnover.
  snapshot_sha256: 562280abfdaf74cb54b43173a3869d327ea1ce99089c0ae59a0d944a0963970e
  support: context_only
  accessed_at: '2026-12-28T15:01:41.263494Z'
- evidence_id: sph-flux-timing
  kind: primary_source
  reference: PMID:26977056
  locator: Figure 4F and Figure 5G–H, legends and matched pairs of bars.
  summary: Both inhibitor comparisons used a 30-minute pretreatment. The ceramide
    comparison used 30 minutes of tracer exposure and the IPC and MIPC comparisons
    used 45 minutes. The bar directions agree across both base lengths. The two experiments
    cannot be combined into a mass balance.
  snapshot_sha256: 83e0b75a5fdae28c90a35de7d6f9fe3750ee8a24ec7ff409213e183508e0ff85
  support: context_only
  accessed_at: '2026-12-28T15:01:41.263494Z'
- evidence_id: sph-flux-peaks
  kind: primary_source
  reference: DOI:10.1194/jlr.D066472
  locator: Figure S1A and B, precursor labels on the two spectra. Compare main Figure
    2.
  summary: The negative and positive panels show precursors near m/z 696.5 and 698.6.
    In the main negative spectrum, the peaks at 696.5 and 710.5 differ by 14 units,
    compatible with a one-carbon difference between saturated homologues. The chain
    assignment for the tracer depends on fragmentation.
  snapshot_sha256: 562280abfdaf74cb54b43173a3869d327ea1ce99089c0ae59a0d944a0963970e
  support: context_only
  accessed_at: '2026-12-28T15:01:41.263494Z'
- evidence_id: sph-flux-dose
  kind: primary_source
  reference: DOI:10.1194/jlr.D066472
  locator: Figure S3A–B and legend, three doses in wild type and the orm1 orm2 double
    mutant.
  summary: At 10 µM the authors found no significant difference between the strains
    for either C17 ceramide C or C17 IPC-C. At 25 and 50 µM both signals were lower
    in the double mutant. High tracer concentrations can affect comparisons between
    genotypes.
  snapshot_sha256: 562280abfdaf74cb54b43173a3869d327ea1ce99089c0ae59a0d944a0963970e
  support: context_only
  accessed_at: '2026-12-28T15:01:41.263494Z'
- evidence_id: sph-flux-medium
  kind: primary_source
  reference: DOI:10.1194/jlr.D066472
  locator: Figure S4A–D, rich and synthetic medium comparisons and the 10 µM tracer
    measurements.
  summary: The double mutant had higher natural ceramide C and IPC-C than wild type
    in rich medium. In synthetic medium neither comparison was significant. Neither
    medium showed a significant genotype difference for the C17 measurements. Larger
    endogenous pools alone do not establish faster synthesis.
  snapshot_sha256: 562280abfdaf74cb54b43173a3869d327ea1ce99089c0ae59a0d944a0963970e
  support: context_only
  accessed_at: '2026-12-28T15:01:41.263494Z'
- evidence_id: sph-flux-native
  kind: primary_source
  reference: PMID:16498600
  locator: Ejsing et al., doi:10.1002/jms.997, Methods on strains and Results for
    Figures 2 and 3. Article text at https://publications.mpi-cbg.de/Ejsing_2006_572.pdf.
    The digest identifies the indexed MED record.
  summary: For wild-type S. cerevisiae RH690-15D, the authors assigned IPC at m/z
    952.7 to a trihydroxy C18 base and a monohydroxy C26 acyl chain. The scs7 mutant
    IPC retained the C18 base but lacked the acyl hydroxyl. The single mutants used
    a BY4741 background. This comparison cannot establish acyl stereochemistry.
  snapshot_sha256: 7a7b9e3720246d5250c74b5405c75e64eff4b3e48dd47443efd9a312786291d9
  support: context_only
  accessed_at: '2026-12-28T15:01:41.263494Z'
- evidence_id: sph-flux-native-length
  kind: primary_source
  reference: PMID:16498600
  locator: Ejsing et al., Results following Figure 2, comparison to elo3. Indexed
    MED digest and institutional article text.
  summary: The elo3 comparison assigns a C22 hydroxyacyl chain to an IPC species.
    The C24 product measured by the later tracer study was a ceramide with a C17 base.
    The studies concern different selected lipids and strain backgrounds.
  snapshot_sha256: 7a7b9e3720246d5250c74b5405c75e64eff4b3e48dd47443efd9a312786291d9
  support: context_only
  accessed_at: '2026-12-28T15:01:41.263494Z'
- evidence_id: sph-flux-native-classes
  kind: primary_source
  reference: PMID:16498600
  locator: Ejsing et al., Table 2, S. cerevisiae rows and footnotes, and Results on
    MIPC and M(IP)₂C fragmentation. Indexed MED digest and institutional article text.
  summary: The 44-carbon species with four hydroxyls gave the largest relative signals
    for IPC and MIPC. For M(IP)₂C, the corresponding 46-carbon species gave the largest
    signal. The authors normalized intensities within each class. A fragment released
    in a mass spectrometer does not demonstrate amide cleavage by a yeast enzyme.
  snapshot_sha256: 7a7b9e3720246d5250c74b5405c75e64eff4b3e48dd47443efd9a312786291d9
  support: context_only
  accessed_at: '2026-12-28T15:01:41.263494Z'
- evidence_id: ypc1-study-construct
  reference: PMID:27008706
  kind: primary_source
  locator: PMC5008273, article/body. Results on Ypc1 overexpression, Fig. 2A and Methods
    on expression plasmids.
  summary: The study compared FLAG-tagged Ypc1 with a Cys27-to-Phe variant after eight
    hours of galactose induction. The authors report similar protein levels. Panel
    A shows FLAG and tubulin signals in both lanes. A blot alone cannot establish
    equivalent folding.
  snapshot_sha256: 8e5cd17310142a2fdc52f5eff845e3fbb09880fceb4423f0199e51b31e7b85c5
  accessed_at: '2026-12-28T19:04:56.978086Z'
  support: context_only
- evidence_id: ypc1-study-strain
  reference: DOI:10.18632/oncotarget.8195
  kind: primary_source
  locator: Table S1, p. 3, YAG6B and Yi9–Yi11.
  summary: Yi10 and Yi11 carry the pYES2 constructs for YPC1 and its C27F allele in
    the YAG6B background. Yi9 carries the vector control. Figure 2 compares the two
    expressed forms.
  snapshot_sha256: 597accbc1d6c15f26c8da25f97342e79e4a3c8866814d2c1517d2bcbe2dcd380
  accessed_at: '2026-12-28T19:04:56.978086Z'
  support: context_only
- evidence_id: ypc1-study-assay
  reference: PMID:27008706
  kind: primary_source
  locator: PMC5008273, article/body. Materials and methods, reagents and ceramidase
    activity assay. Fig. 2B.
  summary: The assay used C16:0 phytoceramide and a microsomal preparation. The investigators
    measured released phytosphingosine by LC-MS/MS. The substrate has a palmitoyl
    group. The readout follows the sphingoid base.
  snapshot_sha256: 8e5cd17310142a2fdc52f5eff845e3fbb09880fceb4423f0199e51b31e7b85c5
  accessed_at: '2026-12-28T19:04:56.978086Z'
  support: supports
- evidence_id: ypc1-study-hydrolysis
  reference: PMID:27008706
  kind: primary_source
  locator: PMC5008273, article/body. Fig. 2A–B, C16-PHC bars and the corresponding
    Results.
  summary: The microsomes expressing Ypc1 gave a larger signal than those expressing
    C27F. The plot marks the comparison significant and shows a small signal for C27F.
    It does not resolve the contribution of other proteins to that signal.
  snapshot_sha256: 8e5cd17310142a2fdc52f5eff845e3fbb09880fceb4423f0199e51b31e7b85c5
  accessed_at: '2026-12-28T19:04:56.978086Z'
  support: supports
- evidence_id: ypc1-study-design
  reference: PMID:27008706
  kind: primary_source
  locator: PMC5008273, article/body. Fig. 2C–F and legend. Methods, sphingolipid measurements
    and statistics.
  summary: The investigators measured cellular sphingoid bases and phosphates by LC-MS/MS
    and normalized the values to total phosphate. The bars represent means with standard
    deviations for n = 3. An asterisk denotes p < 0.05. Panel scales differ.
  snapshot_sha256: 8e5cd17310142a2fdc52f5eff845e3fbb09880fceb4423f0199e51b31e7b85c5
  accessed_at: '2026-12-28T19:04:56.978086Z'
  support: context_only
- evidence_id: ypc1-study-phs
  reference: PMID:27008706
  kind: primary_source
  locator: PMC5008273, article/body. Fig. 2C, PHS bars and overexpression Results.
  summary: Cells expressing Ypc1 had more phytosphingosine than those expressing C27F.
    The comparison is significant. The measurement does not identify the ceramide
    species that contributed the free base.
  snapshot_sha256: 8e5cd17310142a2fdc52f5eff845e3fbb09880fceb4423f0199e51b31e7b85c5
  accessed_at: '2026-12-28T19:04:56.978086Z'
  support: supports
- evidence_id: ypc1-study-dhs
  reference: PMID:27008706
  kind: primary_source
  locator: PMC5008273, article/body. Fig. 2C, DHS bars and overexpression Results.
  summary: The dihydrosphingosine signal was higher with Ypc1 than with C27F. The
    difference is marked significant. The comparison does not identify the immediate
    source of dihydrosphingosine.
  snapshot_sha256: 8e5cd17310142a2fdc52f5eff845e3fbb09880fceb4423f0199e51b31e7b85c5
  accessed_at: '2026-12-28T19:04:56.978086Z'
  support: supports
- evidence_id: ypc1-study-phsp
  reference: PMID:27008706
  kind: primary_source
  locator: PMC5008273, article/body. Fig. 2C, PHS-1P bars.
  summary: The phytosphingosine 1-phosphate signal was higher in the Ypc1 group than
    in the C27F group. The plot marks the comparison significant. The experiment did
    not trace a particular free base into its phosphate.
  snapshot_sha256: 8e5cd17310142a2fdc52f5eff845e3fbb09880fceb4423f0199e51b31e7b85c5
  accessed_at: '2026-12-28T19:04:56.978086Z'
  support: supports
- evidence_id: ypc1-study-loss
  reference: DOI:10.18632/oncotarget.8195
  kind: primary_source
  locator: Table S1, p. 3, JK93d and ceramidase mutant rows.
  summary: The table identifies the ypc1 mutant and the ydc1 ypc1 double mutant as
    derivatives of JK93d. The double mutant carries both the Δ183 and Δ087 disruptions.
    These are separate from the YAG6B expression strains.
  snapshot_sha256: 597accbc1d6c15f26c8da25f97342e79e4a3c8866814d2c1517d2bcbe2dcd380
  accessed_at: '2026-12-28T19:04:56.978086Z'
  support: context_only
- evidence_id: ypc1-study-single
  reference: PMID:27008706
  kind: primary_source
  locator: PMC5008273, article/body. Fig. 2E, WT and Ypc1Δ.
  summary: The single YPC1 deletion gave more phytosphingosine than the parental strain.
    The PHS comparison carries an asterisk. The small difference in DHS does not.
    This panel does not measure Ydc1 expression.
  snapshot_sha256: 8e5cd17310142a2fdc52f5eff845e3fbb09880fceb4423f0199e51b31e7b85c5
  accessed_at: '2026-12-28T19:04:56.978086Z'
  support: supports
- evidence_id: ypc1-study-double
  reference: PMID:27008706
  kind: primary_source
  locator: PMC5008273, article/body. Fig. 2F, WT and Ydc1ΔYpc1Δ.
  summary: Removing both ceramidases lowered the measured amounts of phytosphingosine
    and dihydrosphingosine relative to wild type. Both comparisons carry asterisks.
    The experiment does not assign either change to one of the two proteins.
  snapshot_sha256: 8e5cd17310142a2fdc52f5eff845e3fbb09880fceb4423f0199e51b31e7b85c5
  accessed_at: '2026-12-28T19:04:56.978086Z'
  support: supports
- evidence_id: ypc1-study-alleles
  reference: DOI:10.18632/oncotarget.8195
  kind: primary_source
  locator: Table S1, p. 3, Lcb4ΔLcb5Δ row.
  summary: The kinase comparison uses a JK93d derivative. The strain label uses deletion
    symbols, while the genotype column lists lcb4-1 lcb5-1. This table does not document
    the molecular extent of either lesion.
  snapshot_sha256: 597accbc1d6c15f26c8da25f97342e79e4a3c8866814d2c1517d2bcbe2dcd380
  accessed_at: '2026-12-28T19:04:56.978086Z'
  support: context_only
- evidence_id: ypc1-study-both
  reference: PMID:27008706
  kind: primary_source
  locator: PMC5008273, article/body. Fig. 2D, PHS and DHS bars.
  summary: The double kinase mutant accumulated both free bases relative to wild type.
    Each difference is marked significant. This comparison cannot apportion the effect
    between Lcb4 and Lcb5.
  snapshot_sha256: 8e5cd17310142a2fdc52f5eff845e3fbb09880fceb4423f0199e51b31e7b85c5
  accessed_at: '2026-12-28T19:04:56.978086Z'
  support: supports
- evidence_id: ypc1-study-activity
  reference: PMID:9677363
  kind: primary_source
  locator: $.resultList.result[0].abstractText. Abstract, yeast gene identities and
    heterologous activity.
  summary: The report identifies LCB4 as YOR171c and LCB5 as YLR260w. Expression of
    either yeast gene in E. coli produced sphingoid base kinase activity. The abstract
    does not specify a purified enzyme preparation.
  snapshot_sha256: 21960b0bfd0e5db896ef8a0bef6d5fad1a091d95d7b2f584c2ec5051b679716e
  accessed_at: '2026-12-28T19:04:56.978086Z'
  support: supports
- evidence_id: ypc1-study-acceptors
  reference: PMID:9677363
  kind: primary_source
  locator: $.resultList.result[0].abstractText. Abstract, substrate comparison.
  summary: The authors report use of phytosphingosine, dihydrosphingosine and sphingosine
    by both kinases. The abstract gives no individual rate for these substrates and
    does not identify the upstream source of a free base.
  snapshot_sha256: 21960b0bfd0e5db896ef8a0bef6d5fad1a091d95d7b2f584c2ec5051b679716e
  accessed_at: '2026-12-28T19:04:56.978086Z'
  support: supports
- evidence_id: ypc1-study-partition
  reference: PMID:9677363
  kind: primary_source
  locator: $.resultList.result[0].abstractText. Abstract, relative activity and phosphate
    detection in log phase.
  summary: The authors attribute 97% of yeast long-chain base kinase activity to Lcb4
    and the remainder to Lcb5. They detected no long-chain base phosphates in log-phase
    cells lacking LCB4. The proportion of enzyme activity is not a measurement of
    flux through each substrate branch.
  snapshot_sha256: 21960b0bfd0e5db896ef8a0bef6d5fad1a091d95d7b2f584c2ec5051b679716e
  accessed_at: '2026-12-28T19:04:56.978086Z'
  support: supports
- evidence_id: ypc1-study-vo-strain
  reference: PMID:22738231
  kind: primary_source
  locator: Table 1, p. 2, FBY5215, FBY5219 and FBY5277. Fig. 2A.
  summary: The study compared BY4742 microsomes carrying vector or overexpressing
    YPC1 with corresponding preparations lacking Lro1 and with LRO1 restored. The
    synthesis assay had native and boiled microsome controls.
  snapshot_sha256: e8b49283e6875f5aa8b3bd6f38f717f113e55c250250de29b674b3f9338a5563
  accessed_at: '2026-12-28T19:04:56.978086Z'
  support: context_only
- evidence_id: ypc1-study-vo-phs
  reference: PMID:22738231
  kind: primary_source
  locator: Fig. 2A–B, p. 4, lanes 2, 5, 6, 8 and 11.
  summary: With phytosphingosine and tritiated palmitate the band assigned to C16
    phytoceramide was stronger in WT.YPC1 than in WT.vector. The boiled preparation
    lacked the prominent product band. The ceramide band persisted in the lro1 mutant.
  snapshot_sha256: e8b49283e6875f5aa8b3bd6f38f717f113e55c250250de29b674b3f9338a5563
  accessed_at: '2026-12-28T19:04:56.978086Z'
  support: supports
- evidence_id: ypc1-study-vo-dhs
  reference: PMID:22738231
  kind: primary_source
  locator: Fig. 2A–B, p. 4, lanes 1, 4, 7 and 10.
  summary: The microsomes incorporated labeled free palmitate into a band assigned
    to C16 dihydroceramide when supplied with dihydrosphingosine. More label appeared
    in this band with YPC1 overexpression. The bars show fractions of lane counts.
  snapshot_sha256: e8b49283e6875f5aa8b3bd6f38f717f113e55c250250de29b674b3f9338a5563
  accessed_at: '2026-12-28T19:04:56.978086Z'
  support: supports
- evidence_id: ypc1-study-ester
  reference: PMID:22738231
  kind: primary_source
  locator: Fig. 2A and 2C, p. 4, bands α through δ.
  summary: Mild base treatment converted each faster band into a product migrating
    with the corresponding ceramide. The ceramide bands themselves resisted that treatment.
    Loss of Lro1 greatly reduced the faster bands. This test distinguishes ester cleavage
    from hydrolysis of the ceramide amide.
  snapshot_sha256: e8b49283e6875f5aa8b3bd6f38f717f113e55c250250de29b674b3f9338a5563
  accessed_at: '2026-12-28T19:04:56.978086Z'
  support: supports
- evidence_id: ypc1-study-analog
  reference: PMID:22738231
  kind: primary_source
  locator: Fig. 3A–B and accompanying text, p. 5.
  summary: Microsomes overexpressing YPC1 in the double ceramidase mutant gave a faint
    band provisionally assigned to the free fluorescent C12 acid from C12-NBD phytoceramide.
    Boiling reduced the signal. Alkali also released some acid. The analogue differs
    from endogenous C26 phytoceramide.
  snapshot_sha256: e8b49283e6875f5aa8b3bd6f38f717f113e55c250250de29b674b3f9338a5563
  accessed_at: '2026-12-28T19:04:56.978086Z'
  support: context_only
- evidence_id: ypc1-study-bands
  reference: PMID:22738231
  kind: primary_source
  locator: Fig. 6A and legend, p. 8, and Discussion, p. 11.
  summary: The authors label the DHS-C26, PHS-C26 and PHS-C26-OH assignments tentative.
    Under these TLC conditions mobility depends mostly on hydroxyl count and poorly
    resolves chain length. A band position cannot establish the configuration of the
    hydroxylated acyl chain.
  snapshot_sha256: e8b49283e6875f5aa8b3bd6f38f717f113e55c250250de29b674b3f9338a5563
  accessed_at: '2026-12-28T19:04:56.978086Z'
  support: context_only
- evidence_id: ypc1-study-cys
  reference: PMID:23445175
  kind: primary_source
  locator: Results on cysteine requirements for reverse activity, Fig. 2B.
  summary: The earlier study tested a Cys27-to-Ala substitution in a yeast complementation
    experiment. That substitution did not support rescue. This differs from the Cys27-to-Phe
    construct used to measure forward hydrolysis.
  snapshot_sha256: 6d1bd14ce0bd5b498b3bc3ed3a62bfdc55432ed1f80197c690873e1d604f26cb
  accessed_at: '2026-12-28T19:04:56.978086Z'
  support: context_only
- kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5008273.1/oncotarget-07-21124-g001.jpg
  locator: Yi et al., Fig. 1A–B, horizontal axes and legend in PMC5008273.
  summary: The axes show days 4, 8, 12 and 16 after day 0. Results list these intervals
    too. The caption substitutes day 6 for day 12. The time series measures whole-cell
    lipid abundance and does not identify the hydrolyzed acyl chain.
  snapshot_sha256: 0480370477edf51b8b1c0d4af4b4cf6dd4caf3059048161539763d5b7fc0167f
  evidence_id: ypc1-check-days
  support: context_only
  accessed_at: '2026-12-28T19:04:56.978086Z'
- kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5008273.1/oncotarget-07-21124-g001.jpg
  locator: Fig. 1B, key and significance marks. Compare the first Results paragraph.
  summary: The plot labels squares as dihydroceramides and shows asterisks on that
    trace. The text states that the dihydroceramide changes were insignificant. The
    differing descriptions preclude choosing a ceramide class from this comparison.
  snapshot_sha256: 0480370477edf51b8b1c0d4af4b4cf6dd4caf3059048161539763d5b7fc0167f
  evidence_id: ypc1-check-ceramides
  support: context_only
  accessed_at: '2026-12-28T19:04:56.978086Z'
- kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5008273.1/oncotarget-07-21124-g002.jpg
  locator: Fig. 2B, y axis and C16-PHC bar heights.
  summary: The C27F bar lies near 1 on an axis where the wild-type construct lies
    near 10. The authors describe C27F as inactive. The plot supports reduced signal
    in this preparation. It cannot establish zero intrinsic turnover or an exact fold
    difference.
  snapshot_sha256: 367fc4c3242f92966712cf41d0de8e3e77b777dfbaf11d76f2329ff2e1eb7538
  evidence_id: ypc1-check-residual
  support: context_only
  accessed_at: '2026-12-28T19:04:56.978086Z'
- kind: primary_source
  reference: PMID:27008706
  locator: PMC5008273 article/body, ceramidase activity method. Compare Fig. 2B units.
  summary: With 2.5 nmol in 80 µL, complete conversion of the added substrate would
    yield 31.25 µM product. Dividing by 60 minutes and about 0.4 mg gives about 1.3
    µM/min/mg on a reaction volume basis. The final extract volume differs. Without
    a documented conversion, the plotted scale is unsuitable for inferring an absolute
    rate.
  snapshot_sha256: 8e5cd17310142a2fdc52f5eff845e3fbb09880fceb4423f0199e51b31e7b85c5
  evidence_id: ypc1-check-units
  support: context_only
  accessed_at: '2026-12-28T19:04:56.978086Z'
- kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5008273.1/oncotarget-07-21124-g002.jpg
  locator: Fig. 2C, gray and black bars in the same panel.
  summary: The label key assigns gray to Ypc1 and black to C27F. PHS reaches about
    280 versus 30 pmol per nmol of phosphate. DHS is smaller in both groups. This
    is a separate measurement from the C16 challenge of isolated microsomes.
  snapshot_sha256: 367fc4c3242f92966712cf41d0de8e3e77b777dfbaf11d76f2329ff2e1eb7538
  evidence_id: ypc1-check-pool
  support: context_only
  accessed_at: '2026-12-28T19:04:56.978086Z'
- kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5008273.1/oncotarget-07-21124-g002.jpg
  locator: Fig. 2E–F, PHS bars against the respective wild types.
  summary: PHS is about 32 versus 23 after YPC1 loss in panel E and about 7 versus
    23 after loss of both genes in panel F. The panels have different scales. They
    do not compare YDC1 loss alone against wild type.
  snapshot_sha256: 367fc4c3242f92966712cf41d0de8e3e77b777dfbaf11d76f2329ff2e1eb7538
  evidence_id: ypc1-check-deletion
  support: context_only
  accessed_at: '2026-12-28T19:04:56.978086Z'
- kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5008273.1/oncotarget-07-21124-g003.jpg
  locator: Fig. 3B, plotted symbol key and day 0. Compare the corresponding Results
    paragraph.
  summary: The graph labels circles as wild type and squares as the msn2 msn4 double
    mutant. At day 0 the squares are near fourfold and circles near 1.4-fold. The
    text attributes induction to wild type. The direction of a double-mutant effect
    on YPC1 RNA is unresolved.
  snapshot_sha256: 85035e5862261765048b27110c7d564b3d5411133478e9277aa81cdeec31b26e
  evidence_id: ypc1-check-conflict
  support: context_only
  accessed_at: '2026-12-28T19:04:56.978086Z'
- kind: primary_source
  reference: DOI:10.18632/oncotarget.8195
  locator: Table S1, p. 3, entries for the Msn regulator strains.
  summary: Both single mutants derive from BY4742. The combined disruption derives
    from W303-1A. Even a consistent symbol key would not turn panels 3A and 3B into
    direct comparisons in the same background.
  snapshot_sha256: 597accbc1d6c15f26c8da25f97342e79e4a3c8866814d2c1517d2bcbe2dcd380
  evidence_id: ypc1-check-backgrounds
  support: context_only
  accessed_at: '2026-12-28T19:04:56.978086Z'
- kind: primary_source
  reference: DOI:10.18632/oncotarget.8195
  locator: Fig. S1, p. 1, and Table S1, p. 3.
  summary: The supplemental figure concerns a gal1 mutant used for a growth control.
    Figure 2A identifies YAG6B. The growth control does not assign a gal1 lesion to
    the microsomes used for the C16 comparison.
  snapshot_sha256: 597accbc1d6c15f26c8da25f97342e79e4a3c8866814d2c1517d2bcbe2dcd380
  evidence_id: ypc1-check-gal
  support: context_only
  accessed_at: '2026-12-28T19:04:56.978086Z'
- kind: primary_source
  reference: PMID:22738231
  locator: Table 1, p. 2, FBY5321 and FBY5322. Fig. 3A, p. 5.
  summary: Both preparations for the fluorescent substrate carry ypc1::LEU2 and ydc1::natMX.
    The plasmids are pYPC1-URA3 and vector pNP302. This comparison differs from the
    BY4742 series used for synthesis with free palmitate.
  snapshot_sha256: e8b49283e6875f5aa8b3bd6f38f717f113e55c250250de29b674b3f9338a5563
  evidence_id: ypc1-check-vector
  support: context_only
  accessed_at: '2026-12-28T19:04:56.978086Z'
- kind: primary_source
  reference: PMID:22738231
  locator: Discussion, p. 11, first column.
  summary: The authors cite hydroxy C14 phytoceramide as an example with unknown mobility
    in their system. Co-migration limits inference from the products of ester cleavage.
    The study did not establish hydrolysis of a stereochemically defined C26 amide.
  snapshot_sha256: e8b49283e6875f5aa8b3bd6f38f717f113e55c250250de29b674b3f9338a5563
  evidence_id: ypc1-check-resolution
  support: context_only
  accessed_at: '2026-12-28T19:04:56.978086Z'
- kind: primary_source
  reference: PMID:9677363
  locator: Europe PMC MED record, $.resultList.result[0].abstractText, fractionation.
  summary: The authors assign about two thirds of measured Lcb4 activity and one third
    of Lcb5 activity to the membrane fraction. Fractionation alone does not establish
    the membrane that supplies a substrate, the exposed face or a transfer from a
    specific ceramidase.
  snapshot_sha256: 21960b0bfd0e5db896ef8a0bef6d5fad1a091d95d7b2f584c2ec5051b679716e
  evidence_id: ypc1-check-localization
  support: context_only
  accessed_at: '2026-12-28T19:04:56.978086Z'
- evidence_id: tsc10-study-mutant
  reference: PMID:9804843
  kind: primary_source
  locator: $.resultList.result[0].abstractText. TSC10/YBR265w mutant and microsome
    results.
  summary: The yeast mutants accumulated 3-ketosphinganine. Their microsomes had low
    3-ketosphinganine reductase activity.
  snapshot_sha256: 47ba6e5f7dd9ce6ad9b380cc197138ed28a6c20f165c5ebe62cc620c58b20c4e
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: supports
- evidence_id: tsc10-study-recombinant
  reference: PMID:9804843
  kind: primary_source
  locator: $.resultList.result[0].abstractText. His6-tagged protein and final activity
    assignment.
  summary: The authors expressed yeast Tsc10 with a His6 tag in E. coli and isolated
    it by nickel affinity chromatography. The preparation reduced 3-ketosphinganine
    to dihydrosphingosine with NADPH.
  snapshot_sha256: 47ba6e5f7dd9ce6ad9b380cc197138ed28a6c20f165c5ebe62cc620c58b20c4e
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: supports
- evidence_id: tsc10-study-direction
  reference: UniProtKB:P38342
  kind: authority
  locator: $.comments[1].reaction and $.comments[1].physiologicalReactions[0].
  summary: The reviewed Tsc10 entry gives the reversible equation under RHEA:22640
    and assigns the physiological direction to its right-to-left member RHEA:22642.
  snapshot_sha256: 58a5b62c232bdc9553207d3e8dc362ccd9cd61d91bc5ea6f90bbb6a8b93a7b56
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: supports
- evidence_id: tsc10-study-membrane
  reference: PMID:19141869
  kind: primary_source
  locator: $.resultList.result[0].abstractText. Protease digestion and membrane behavior
    of yeast Tsc10.
  summary: Protease digestion placed the yeast Tsc10 N terminus on the cytoplasmic
    side. Tsc10 behaved as an integral membrane protein. The two proposed C-terminal
    spans are predictions. The separate N-terminal targeting experiment used mammalian
    FVT1.
  snapshot_sha256: 3c715fd97842541bb790b6e8fcffc9104a433c4f3c650fc731a4e6ead8514ca9
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: supports
- evidence_id: tsc10-study-formation
  reference: PMID:1556076
  kind: primary_source
  locator: $.resultList.result[0].abstractText. Labeled serine and crude membrane
    experiment.
  summary: Yeast membranes formed labeled 3-ketosphinganine from radiolabeled serine
    and palmitoyl-CoA. The preparations also supported transferase activity with other
    acyl-chain lengths.
  snapshot_sha256: 69c4ef7eefb483744c2263742aee46fd81207aefc4c33660daaa05a0a835b561
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: supports
- evidence_id: tsc10-study-transferase
  reference: PMID:1556076
  kind: primary_source
  locator: $.resultList.result[0].abstractText. Comparison of LCB1 and LCB2 complementation
    groups.
  summary: Membrane preparations from mutants in either LCB1 or LCB2 showed negligible
    serine palmitoyltransferase activity.
  snapshot_sha256: 69c4ef7eefb483744c2263742aee46fd81207aefc4c33660daaa05a0a835b561
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: supports
- evidence_id: tsc10-study-erythro
  reference: PMID:1556076
  kind: primary_source
  locator: $.resultList.result[0].abstractText. Second step and lcb1 membrane comparison.
  summary: The NADPH-dependent reduction of 3-ketosphinganine yielded erythrosphinganine.
    Both wild-type and lcb1 mutant membranes retained substantial reductase activity.
    This study did not assign the reductase to a particular protein.
  snapshot_sha256: 69c4ef7eefb483744c2263742aee46fd81207aefc4c33660daaa05a0a835b561
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: supports
- evidence_id: tsc10-study-association
  reference: PMID:10713067
  kind: primary_source
  locator: $.resultList.result[0].abstractText. Subunit stability and coimmunoprecipitation
    results.
  summary: Loss of either Lcb1 or Lcb2 destabilized the other. Tsc3 coimmunoprecipitated
    with the complex. That experiment alone does not identify the binding partner.
  snapshot_sha256: 515fc1b78a60580749c77e5b1885cbee95c94be5bedc8480bf285e7f4bbefab1
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: supports
- evidence_id: tsc10-study-retention
  reference: PMID:10713067
  kind: primary_source
  locator: $.resultList.result[0].abstractText. TSC3 loss and membrane association.
  summary: Yeast lacking Tsc3 showed a large decrease in transferase activity even
    though Lcb1 and Lcb2 remained associated with each other and with membranes.
  snapshot_sha256: 515fc1b78a60580749c77e5b1885cbee95c94be5bedc8480bf285e7f4bbefab1
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: supports
- evidence_id: tsc10-study-bypass
  reference: PMID:12185836
  kind: primary_source
  locator: $.resultList.result[0].abstractText. Dominant suppressors of the tsc3 deletion.
  summary: The authors attributed growth suppression by dominant LCB2 alleles to higher
    residual serine palmitoyltransferase activity in the absence of Tsc3.
  snapshot_sha256: 785bcad924e4a7b3d1991e94eafe00059928ee244ae1db4bac4f6d9cf7429c30
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: supports
- evidence_id: tsc10-study-isoforms
  reference: PMID:39167489
  kind: primary_source
  locator: $.resultList.result[0].abstractText. Cryo-EM and comparison of transferase
    activities.
  summary: The authors report lower activity for a complex containing Orm2 than for
    one containing Orm1. The two preparations differ in their regulatory subunit.
  snapshot_sha256: 07e12c5773609f13700417e5708120a5d855d00b18d4830d0745d41d8c9a7e3d
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: context_only
- evidence_id: tsc10-study-strain
  reference: PMID:30154231
  kind: primary_source
  locator: Table 1 and Results accompanying Fig. 2B–F.
  summary: Table 1 lists tsc3 deletions in BY4741 and BY4742. The authors returned
    wild-type TSC3 on a plasmid under its native promoter. The figure labels do not
    identify a deletion isolate for every comparison.
  snapshot_sha256: 7a154f4a78995317c4616cd651e75553b06434a296b66ea637793477038f5b25
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: context_only
- evidence_id: tsc10-study-ketopool
  reference: PMID:30154231
  kind: primary_source
  locator: Table 2, Fig. 2A and D and accompanying Results.
  summary: Cellular 3-ketosphinganine rose after loss of Tsc3 in both growth comparisons.
    Returning TSC3 reduced the elevated pool in the plasmid comparison. Table 2 distinguishes
    this C18 base from its deoxy analogue.
  snapshot_sha256: 7a154f4a78995317c4616cd651e75553b06434a296b66ea637793477038f5b25
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: supports
- evidence_id: tsc10-study-phspool
  reference: PMID:30154231
  kind: primary_source
  locator: Table 2 and Fig. 2A, E and F.
  summary: Cells lacking Tsc3 contained less phytosphingosine. The pool rose again
    after TSC3 complementation. Dihydrosphingosine changed in opposite directions
    in the two medium and plasmid comparisons.
  snapshot_sha256: 7a154f4a78995317c4616cd651e75553b06434a296b66ea637793477038f5b25
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: supports
- evidence_id: tsc10-study-label
  reference: PMID:30154231
  kind: primary_source
  locator: Table 2 and Fig. 3A–D, intact-cell labeling.
  summary: Cells lacking Tsc3 incorporated deuterated L-serine into labeled 3-ketosphinganine
    faster than wild type. Incorporation of labeled alanine into the deoxy product
    fell below the linear measurement range in the mutant.
  snapshot_sha256: 7a154f4a78995317c4616cd651e75553b06434a296b66ea637793477038f5b25
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: supports
- evidence_id: tsc10-study-inhibition
  reference: PMID:30154231
  kind: primary_source
  locator: Fig. 4A and B, paired tests on the plots and accompanying Results.
  summary: L-alanine reduced formation of labeled 3-ketosphinganine from labeled L-serine
    in wild-type microsomes (p = 0.0029). The comparison in microsomes lacking Tsc3
    was not significant (p = 0.4909). These tests compare conditions within each preparation.
  snapshot_sha256: 7a154f4a78995317c4616cd651e75553b06434a296b66ea637793477038f5b25
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: supports
- evidence_id: tsc10-study-kinetics
  reference: PMID:30154231
  kind: primary_source
  locator: Fig. 4A–B and legend, fitted curves.
  summary: The mutant microsomes had a lower maximal rate without alanine. In wild
    type, adding alanine raised the fitted apparent Km for serine and lowered the
    fitted maximum. The curves alone do not establish simple competitive inhibition.
  snapshot_sha256: 7a154f4a78995317c4616cd651e75553b06434a296b66ea637793477038f5b25
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: supports
- evidence_id: tsc10-study-dhcpool
  reference: PMID:30154231
  kind: primary_source
  locator: Fig. 5A and B, d18:0/26:0 DHC bars.
  summary: The d18:0/26:0 dihydroceramide signal rose after loss of Tsc3. Reintroducing
    wild-type TSC3 reversed that change in the plasmid comparison. The assignment
    follows the reported base and acyl chains.
  snapshot_sha256: 7a154f4a78995317c4616cd651e75553b06434a296b66ea637793477038f5b25
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: supports
- evidence_id: tsc10-study-c17
  reference: PMID:30154231
  kind: primary_source
  locator: Fig. 5C and Fig. 6A and C, C17-DHS labeling.
  summary: The tsc3 deletion raised incorporation of the supplied C17 base into d17:0/26:0
    dihydroceramide. The increase was lost upon additional deletion of YPK1. This
    tracer product differs from the measured d18:0/26:0 pool.
  snapshot_sha256: 7a154f4a78995317c4616cd651e75553b06434a296b66ea637793477038f5b25
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: context_only
- evidence_id: tsc10-study-partial
  reference: PMID:30154231
  kind: primary_source
  locator: Table 1, Fig. 6E and final Results on serine labeling.
  summary: Deleting YPK1 in cells lacking Tsc3 decreased incorporation of labeled
    serine into 3-ketosphinganine. The rate remained above wild type. Table 1 places
    the double mutant in the BY4742 background.
  snapshot_sha256: 7a154f4a78995317c4616cd651e75553b06434a296b66ea637793477038f5b25
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: supports
- evidence_id: tsc10-study-ypk
  reference: UniProtKB:P12688
  kind: authority
  locator: $.primaryAccession, $.genes[0], $.organism.taxonId and $.uniProtKBCrossReferences[19].
  summary: Reviewed P12688 identifies YPK1 at YKL126W in S. cerevisiae S288c and links
    to SGD:S000001609. This accession identifies the yeast kinase independently of
    the tags and substitutions in the experiments.
  snapshot_sha256: b2ef69bc9d58c952d4513b7d1eada01bc8f082ad6a8aaa6369fb98d5bf8fbe92
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: context_only
- evidence_id: tsc10-study-alanine
  reference: CHEBI:57972
  kind: authority
  locator: CHEBI:57972, rdfs:label, IAO:0000115, chemrof:charge and chemrof:smiles_string.
  summary: ChEBI defines this uncharged zwitterion of L-alanine with a protonated
    amino group and a carboxylate. The study reports L-alanine without measuring its
    protonation state.
  snapshot_sha256: 6195aa984bf5ea02e28d2b2a62b26ac21a64aa630e51eadfd8f2d3bf84c27d82
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: context_only
- evidence_id: tsc10-study-ormsites
  reference: PMID:22080611
  kind: primary_source
  locator: Results and Fig. 2A–C, kinase specificity and Orm1 substitutions.
  summary: Yeast Ypk1 phosphorylated GST-Orm1 residues 1–85. The inhibitor blocked
    the L424A kinase variant selectively. Replacing Orm1 Ser51, Ser52 and Ser53 together
    with alanine abolished labeling of this fragment.
  snapshot_sha256: 7e355049b768ce515c27ab30994a032f53b44c8c32ab2f6fe409f37a03be24f5
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: supports
- evidence_id: tsc10-study-ormcell
  reference: PMID:22080611
  kind: primary_source
  locator: Fig. 3A and Results on phosphate affinity electrophoresis.
  summary: After myriocin exposure, slower migrating forms of 3×FLAG-Orm1 nearly disappeared
    in the ypk1 deletion comparison. Cells lacking Ypk2 retained the phosphorylation
    response.
  snapshot_sha256: 7e355049b768ce515c27ab30994a032f53b44c8c32ab2f6fe409f37a03be24f5
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: supports
- evidence_id: tsc10-study-lacsites
  reference: PMID:25279700
  kind: primary_source
  locator: Article body, Fig. 2D and Results on Lac1 as a Ypk1 substrate.
  summary: The analog-sensitive Ypk1 preparation phosphorylated GST-Lac1 residues
    1–76. The S23A/S24A double substitution removed the site pair implicated by the
    kinase assay. The authors report stronger labeling of Lac1 than of Lag1.
  snapshot_sha256: 48a34f99cc4eb1eef767bf2fdab51f047896d64f5454a969bf411e17c8fe6ee9
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: supports
- evidence_id: tsc10-study-laccell
  reference: PMID:25279700
  kind: primary_source
  locator: Article body, Fig. 3A–B and Results on Ypk1 loss.
  summary: Fig. 3A compares 3×HA-Lac1 with its S23A/S24A variant and includes phosphatase
    treatment. Fig. 3B shows that loss of Ypk1 abolished the Lac1 phosphorylation
    response. The response persisted without Ypk2.
  snapshot_sha256: 48a34f99cc4eb1eef767bf2fdab51f047896d64f5454a969bf411e17c8fe6ee9
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: supports
- evidence_id: tsc10-study-lagsites
  reference: PMID:25279700
  kind: primary_source
  locator: Article body, Fig. 2D and Results on Lag1 as a Ypk1 substrate.
  summary: The analog-sensitive Ypk1 preparation phosphorylated GST-Lag1 residues
    1–80. The S23A/S24A double substitution removed the site pair implicated by the
    kinase assay. The authors report stronger labeling of Lac1 than of Lag1.
  snapshot_sha256: 48a34f99cc4eb1eef767bf2fdab51f047896d64f5454a969bf411e17c8fe6ee9
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: supports
- evidence_id: tsc10-study-lagcell
  reference: PMID:25279700
  kind: primary_source
  locator: Article body, Fig. 3A–B and Results on Ypk1 loss.
  summary: Fig. 3A compares 3×FLAG-Lag1 with its S23A/S24A variant and includes phosphatase
    treatment. The authors report loss of Lag1 phosphorylation in the ypk1 deletion,
    but the plotted deletion comparison in Fig. 3B is for Lac1.
  snapshot_sha256: 48a34f99cc4eb1eef767bf2fdab51f047896d64f5454a969bf411e17c8fe6ee9
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: supports
- evidence_id: tsc10-study-combined
  reference: PMID:25279700
  kind: primary_source
  locator: Fig. 6C, Results on specific activity and Methods on ceramide synthesis.
  summary: With phytosphingosine and C18 acyl-CoA, the enzyme carrying S23E/S24E in
    both synthase subunits had higher activity than wild type or the joint alanine
    variant. The latter lacked the wild-type increase after myriocin exposure. Neither
    comparison isolates one subunit.
  snapshot_sha256: 48a34f99cc4eb1eef767bf2fdab51f047896d64f5454a969bf411e17c8fe6ee9
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: supports
- evidence_id: tsc10-study-chebi-58299
  reference: RHEA:22642
  kind: database
  locator: RHEA:22642, rh:substrates / rh:contains1, http://rdf.rhea-db.org/Participant_22640_compound_3834
    / rh:compound / rh:chebi.
  summary: The balanced reduction consumes 3-oxosphinganine (CHEBI:58299) with coefficient
    one.
  snapshot_sha256: b8f3f91bf34c92027595e78161a8777d195f3052bb516bed54534fca2d0a0657
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: supports
- evidence_id: tsc10-study-chebi-57783
  reference: RHEA:22642
  kind: database
  locator: RHEA:22642, rh:substrates / rh:contains1, http://rdf.rhea-db.org/Participant_22640_compound_3438
    / rh:compound / rh:chebi.
  summary: The balanced reduction consumes NADPH (CHEBI:57783) with coefficient one.
  snapshot_sha256: b8f3f91bf34c92027595e78161a8777d195f3052bb516bed54534fca2d0a0657
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: supports
- evidence_id: tsc10-study-chebi-15378
  reference: RHEA:22642
  kind: database
  locator: RHEA:22642, rh:substrates / rh:contains1, http://rdf.rhea-db.org/Participant_22640_compound_3249
    / rh:compound / rh:chebi.
  summary: The balanced reduction consumes a hydron (CHEBI:15378) with coefficient
    one.
  snapshot_sha256: b8f3f91bf34c92027595e78161a8777d195f3052bb516bed54534fca2d0a0657
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: supports
- evidence_id: tsc10-study-chebi-57817
  reference: RHEA:22642
  kind: database
  locator: RHEA:22642, rh:products / rh:contains1, http://rdf.rhea-db.org/Participant_22640_compound_4315
    / rh:compound / rh:chebi.
  summary: The balanced reduction produces sphinganine (CHEBI:57817) with coefficient
    one.
  snapshot_sha256: b8f3f91bf34c92027595e78161a8777d195f3052bb516bed54534fca2d0a0657
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: supports
- evidence_id: tsc10-study-chebi-58349
  reference: RHEA:22642
  kind: database
  locator: RHEA:22642, rh:products / rh:contains1, http://rdf.rhea-db.org/Participant_22640_compound_5188
    / rh:compound / rh:chebi.
  summary: The balanced reduction produces oxidized NADP (CHEBI:58349) with coefficient
    one.
  snapshot_sha256: b8f3f91bf34c92027595e78161a8777d195f3052bb516bed54534fca2d0a0657
  accessed_at: '2026-12-28T20:30:20.178216Z'
  support: supports
- kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a04c/6210917/38b0229a14bf/2126fig1.jpg
  locator: PMID 30154231, Fig. 1A–G, structures and grouped bars.
  summary: The first three panels resolve deoxy bases. The three strain comparisons
    show higher alanine in defined medium. The bars for the corresponding hydroxylated
    and deoxy bases require separate chemical assignments.
  snapshot_sha256: 5f7041c70a103a8f440fea0e1dfd3158a22647ed1b324c04835302e6c39ea57b
  evidence_id: tsc10-check-deoxy
  support: context_only
  accessed_at: '2026-12-28T20:30:20.178216Z'
- kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a04c/6210917/d83ba7294122/2126fig2.jpg
  locator: PMID 30154231, Fig. 2A–F, legend and bars.
  summary: In panel A the DHS bar rises in cells lacking Tsc3. In panel E the deletion
    strain carrying the vector lies below the wild type with vector. In both comparisons
    the 3KDS pool rises and the PHS pool falls. Panels D and F show reversal after
    complementation.
  snapshot_sha256: 3b21c4953b01d330841a817c360926490815a14be3b127d58a4bb1b87914bcdd
  evidence_id: tsc10-check-medium
  support: context_only
  accessed_at: '2026-12-28T20:30:20.178216Z'
- kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a04c/6210917/d6095e609958/2126fig3.jpg
  locator: PMID 30154231, Fig. 3A–D, product structures and time axes.
  summary: The D2 label from serine appears in 3KDS. Alanine supplies the D3 label
    in a separate deoxy product. The panels use different time and abundance scales.
    The mutant signal at the baseline in panel D cannot establish absence of synthesis.
  snapshot_sha256: bc062859900b1dbe490c5fa2d1b50054c224dc836b3c7ce4bf24c2f4dc733790
  evidence_id: tsc10-check-tracers
  support: context_only
  accessed_at: '2026-12-28T20:30:20.178216Z'
- kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a04c/6210917/de0f33be0104/2126fig4.jpg
  locator: PMID 30154231, Fig. 4A and B, labels, ordinate ranges and tests.
  summary: The curves use different ordinate ranges and the axes give rates per mg
    of microsomes. The caption also uses per microgram in its description of velocity.
    The within-preparation tests do not supply a formal interaction test between genotypes.
  snapshot_sha256: 07001a247efabd79a4f7299650e258b0ca9dcadb1f84784399e434ce7067781a
  evidence_id: tsc10-check-rates
  support: context_only
  accessed_at: '2026-12-28T20:30:20.178216Z'
- kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a04c/6210917/41881a7d9315/2126fig5.jpg
  locator: PMID 30154231, Fig. 5A–E, chain annotations.
  summary: Panel B follows d18:0/26:0 dihydroceramide. Panel C follows d17:0/26:0
    after supplying a shorter base. The PHC panels also print the d prefix. This does
    not establish a hydroxylation pattern or the configuration at the acyl C2 position.
  snapshot_sha256: dd97bcc6e47d78ceffbcbc70324d532cae357cb598bc529cb7a4caa7ef195a69
  evidence_id: tsc10-check-chain
  support: context_only
  accessed_at: '2026-12-28T20:30:20.178216Z'
- kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a04c/6210917/12bfb5ba3389/2126fig6.jpg
  locator: PMID 30154231, Fig. 6A–E, axes and genotype key.
  summary: The dihydroceramide response to TSC3 deletion persists in the ypk2 mutant
    and falls in the ypk1 mutant. Panel D labels PHC where the caption says PHS. In
    panel E, the double mutant accumulates more serine label in the ketobase than
    wild type and less than the tsc3 single mutant.
  snapshot_sha256: 3fcaad7bb615672208d96d9fb9dcfa6007e93477d504705f7c074d8daaff3051
  evidence_id: tsc10-check-labeling
  support: context_only
  accessed_at: '2026-12-28T20:30:20.178216Z'
- kind: authority
  reference: UniProtKB:P12688
  locator: $.genes[0] and $.sequence.value, sequence version 2, one-based position
    424.
  summary: The YPK1 reference sequence has leucine at 424. The sequence check confirms
    residue numbering. It cannot establish modification or occupancy in an experimental
    preparation.
  snapshot_sha256: b2ef69bc9d58c952d4513b7d1eada01bc8f082ad6a8aaa6369fb98d5bf8fbe92
  evidence_id: tsc10-check-ypk1
  support: context_only
  accessed_at: '2026-12-28T20:30:20.178216Z'
- kind: authority
  reference: UniProtKB:P53224
  locator: $.genes[0] and $.sequence.value, sequence version 1, one-based position
    51–53.
  summary: The ORM1 reference sequence has three serines at 51–53. The sequence check
    confirms residue numbering. It cannot establish modification or occupancy in an
    experimental preparation.
  snapshot_sha256: fa8dc3e4b05440bae11ba226988da48ce016cc776fda0db3f37d3ff2ab6b9400
  evidence_id: tsc10-check-orm1
  support: context_only
  accessed_at: '2026-12-28T20:30:20.178216Z'
- kind: authority
  reference: UniProtKB:P28496
  locator: $.genes[0] and $.sequence.value, sequence version 2, one-based position
    23–24.
  summary: The LAC1 reference sequence has two serines at 23–24. The sequence check
    confirms residue numbering. It cannot establish modification or occupancy in an
    experimental preparation.
  snapshot_sha256: 48f3ff76b4dd034d8c94d240437b66d5a87f1c8dedc619b093a84aac17f3287a
  evidence_id: tsc10-check-lac1
  support: context_only
  accessed_at: '2026-12-28T20:30:20.178216Z'
- kind: authority
  reference: UniProtKB:P38703
  locator: $.genes[0] and $.sequence.value, sequence version 1, one-based position
    23–24.
  summary: The LAG1 reference sequence has two serines at 23–24. The sequence check
    confirms residue numbering. It cannot establish modification or occupancy in an
    experimental preparation.
  snapshot_sha256: f70e3a3f1b26ca7de0dc60de0cd8d887f6d3db093afc03b0588b081ad0ab4c47
  evidence_id: tsc10-check-lag1
  support: context_only
  accessed_at: '2026-12-28T20:30:20.178216Z'
- kind: authority
  reference: UniProtKB:P40970
  locator: $.genes[0] and $.sequence.value, sequence version 1, one-based position
    366.
  summary: The LCB2 reference sequence has lysine at 366. The sequence check confirms
    residue numbering. It cannot establish modification or occupancy in an experimental
    preparation.
  snapshot_sha256: 03001ec88125ef73df70c5b09f177887d35a806408155614ab13833a0c7e97e2
  evidence_id: tsc10-check-lcb2
  support: context_only
  accessed_at: '2026-12-28T20:30:20.178216Z'
- kind: primary_source
  reference: PMID:37794019
  locator: JATS paragraph Par9, preparation and residual activity.
  summary: The internally tagged Lcb1 preparation also included Orm1 carrying alanine
    at all three kinase sites. The purified preparation retained measurable transferase
    activity. This distinguishes altered phosphorylation from a completely inactive
    enzyme.
  snapshot_sha256: 7a724fedd25f448ea2509ff97f7be3088e418a599bc4a2d233e01a42a89a57f6
  evidence_id: tsc10-check-assembly
  support: context_only
  accessed_at: '2026-12-28T20:30:20.178216Z'
- kind: primary_source
  reference: PMID:25279700
  locator: Fig. 6C legend, corresponding Results and ceramide synthase methods.
  summary: The legend identifies HA-Lac1 and FLAG-Lag1 where the Results describe
    both as FLAG-tagged. Methods specify recovery via tagged Lag1. The C18 acyl donor
    and joint substitutions preclude a rate assignment to a single enzyme acting on
    C26 acyl-CoA.
  snapshot_sha256: 48a34f99cc4eb1eef767bf2fdab51f047896d64f5454a969bf411e17c8fe6ee9
  evidence_id: tsc10-check-joint
  support: context_only
  accessed_at: '2026-12-28T20:30:20.178216Z'
- kind: database
  reference: RHEA:22642
  locator: Family 22640, direction table row 22640 and RDF sides 22640_R and 22640_L.
  summary: The reductive member consumes a ketobase, NADPH and a proton and produces
    sphinganine and oxidized NADP. All five coefficients are one. The original inverse-direction
    citations still describe the same reaction read in reverse.
  snapshot_sha256: b8f3f91bf34c92027595e78161a8777d195f3052bb516bed54534fca2d0a0657
  evidence_id: tsc10-check-direction
  support: context_only
  accessed_at: '2026-12-28T20:30:20.178216Z'
- evidence_id: ypc1-direction-compound
  kind: authority
  reference: CHEBI:44485 https://www.ebi.ac.uk/chebi/CHEBI:44485
  locator: ChEBI public compound 44485, chebi_accession, ascii_name, is_released,
    secondary_ids and chemical_data.
  summary: ChEBI identifies N-ethylmaleimide as CHEBI:44485. The released entry gives
    formula C6H7NO2 and charge zero. CHEBI:7269 and CHEBI:44483 are secondary identifiers.
  snapshot_sha256: eff9d7e8f18336b503a33ebe18e6e33ddf07cf9c18c60d127ecc55211cb6a29a
  support: supports
  accessed_at: '2026-12-29T02:45:03.677553Z'
- evidence_id: ypc1-direction-identity
  kind: database
  reference: UniProtKB:P38298 https://rest.uniprot.org/uniprotkb/P38298.json
  locator: P38298, organism.taxonId, SGD cross-reference and sequence.value, one-based
    positions.
  summary: The 316-residue yeast Ypc1 sequence has cysteines at positions 27, 107,
    115, 219 and 271. P38298 links to SGD:S000000387. These positions describe the
    protein sequence before any vector residues are added.
  snapshot_sha256: 622aedda169c3a5e78c4241fa418eec8e236da83b165d3f258cd64e7045f1a22
  support: supports
  accessed_at: '2026-12-29T02:45:03.677553Z'
- evidence_id: ypc1-direction-tags
  kind: primary_source
  reference: PMID:23445175 https://doi.org/10.1042/BJ20130085
  locator: Construction of strains and plasmids, paragraphs on pBF842 and pNAG3. Compare
    the Figure 2D and 4E legends.
  summary: The 7xHA construct has two additional linker cysteines. The authors transferred
    some alleles to a vector with a cysteine-free His6-V5 tag. Figure 4E specifies
    His6-V5. Figure 2D names the strains and the five positions in Ypc1 without specifying
    a tag.
  snapshot_sha256: 6d1bd14ce0bd5b498b3bc3ed3a62bfdc55432ed1f80197c690873e1d604f26cb
  support: context_only
  accessed_at: '2026-12-29T02:45:03.677553Z'
- evidence_id: ypc1-direction-rescue
  kind: primary_source
  reference: PMID:23445175 https://doi.org/10.1042/BJ20130085
  locator: Author manuscript p. 16, Figure 2B, growth with and without FOA. Results
    on Cys27 and Cys219.
  summary: C27A and C219A each failed to support rescue in the yeast complementation
    assay. The construct with glycine at 107, 115 and 271 retained both Cys27 and
    Cys219 and supported growth.
  snapshot_sha256: 6d1bd14ce0bd5b498b3bc3ed3a62bfdc55432ed1f80197c690873e1d604f26cb
  support: supports
  accessed_at: '2026-12-29T02:45:03.677553Z'
- evidence_id: ypc1-direction-reverse
  kind: primary_source
  reference: PMID:23445175 https://doi.org/10.1042/BJ20130085
  locator: Figure 2C on manuscript p. 16, allele key in B and legend for C.
  summary: In microsomes the labeled N-palmitoylphytosphingosine product accounted
    for about 11% of lane counts with wild-type Ypc1 and 18% with CGGCG. The two variants
    retaining only Cys27 or only Cys219 gave signals near baseline. These are graphical
    estimates from two independent assays in duplicate.
  snapshot_sha256: 6d1bd14ce0bd5b498b3bc3ed3a62bfdc55432ed1f80197c690873e1d604f26cb
  support: supports
  accessed_at: '2026-12-29T02:45:03.677553Z'
- evidence_id: ypc1-direction-nem
  kind: primary_source
  reference: PMID:23445175 https://doi.org/10.1042/BJ20130085
  locator: Author manuscript p. 16, Figure 2D, first pair of bars and legend. Results
    on reverse activity.
  summary: N-ethylmaleimide pretreatment reduced labeled palmitate incorporation into
    phytosphingosine from about 11% of lane counts to near background in FBY8203 microsomes
    carrying the wild-type YPC1 allele. The authors report three independent assays
    in duplicate.
  snapshot_sha256: 6d1bd14ce0bd5b498b3bc3ed3a62bfdc55432ed1f80197c690873e1d604f26cb
  support: supports
  accessed_at: '2026-12-29T02:45:03.677553Z'
- evidence_id: ypc1-direction-retained
  kind: primary_source
  reference: PMID:23445175 https://doi.org/10.1042/BJ20130085
  locator: Author manuscript p. 16, Figure 2B and D, second pair of bars in D and
    caption.
  summary: With only Cys27 and Cys219 retained among the five native cysteines, FBY8204
    microsomes gave about 18% incorporation in the control and 16% after N-ethylmaleimide.
    These are estimates from the plotted means. The authors describe this variant
    as resistant.
  snapshot_sha256: 6d1bd14ce0bd5b498b3bc3ed3a62bfdc55432ed1f80197c690873e1d604f26cb
  support: supports
  accessed_at: '2026-12-29T02:45:03.677553Z'
- evidence_id: ypc1-direction-redox
  kind: primary_source
  reference: PMID:23445175 https://doi.org/10.1042/BJ20130085
  locator: Author manuscript p. 18, Figure 4E, lanes 1–8. Results on the proposed
    disulfide between Cys27 and Cys219.
  summary: The His6-V5 construct retaining only Cys27 and Cys219 showed a mobility
    shift with PEG-maleimide after reduction. The authors infer a disulfide between
    these residues. This experiment used a different reagent from the activity assay.
  snapshot_sha256: 6d1bd14ce0bd5b498b3bc3ed3a62bfdc55432ed1f80197c690873e1d604f26cb
  support: supports
  accessed_at: '2026-12-29T02:45:03.677553Z'
- evidence_id: ypc1-direction-species
  kind: primary_source
  reference: DOI:10.1128/EC.00117-15 https://www.ebi.ac.uk/biostudies/files/S-EPMC4664882/EC.00117-15_zek999094496so1.pdf
  locator: PDF p. 8, Figure S2A and B, treated pairs, colors and normalization.
  summary: With aureobasidin A, the PHS-C26OH band accounted for about 10% of labeled
    lipid with vector and 5.6% with YPC1. With doxycycline the values were about 8.7%
    and 4.2%. The nonhydroxylated PHS-C26 bars remained near 8% in both doxycycline
    samples. These estimates come from one of three labeling experiments.
  snapshot_sha256: 4ecb126716c05c42a950db4286ba28da1d99af7e8e91298235e72f1be9648ae4
  support: supports
  accessed_at: '2026-12-29T02:45:03.677553Z'
- evidence_id: ypc1-direction-hosts
  kind: primary_source
  reference: DOI:10.1128/EC.00117-15 https://www.ebi.ac.uk/biostudies/files/S-EPMC4664882/EC.00117-15_zek999094496so1.pdf
  locator: Tables S1 and S2, tetAUR1.URA3 and tetAUR1.YPC1, pNP302 and pYPC1-URA3.
    Figure S2A.
  summary: The vector comparator in the labeling experiment carried pNP302, which
    encodes cytosolic GFP. YPC1 replaced GFP in pYPC1-URA3. These constitutive constructs
    differ from the GAL1 alleles used in the growth test.
  snapshot_sha256: 4ecb126716c05c42a950db4286ba28da1d99af7e8e91298235e72f1be9648ae4
  support: supports
  accessed_at: '2026-12-29T02:45:03.677553Z'
- evidence_id: ypc1-direction-control
  kind: primary_source
  reference: DOI:10.1128/EC.00117-15 https://www.ebi.ac.uk/biostudies/files/S-EPMC4664882/EC.00117-15_zek999094496so1.pdf
  locator: Figure S1 on PDF p. 7, free C26:0;0 in the double and triple mutants, and
    legend.
  summary: Free nonhydroxylated C26 acid increased after aureobasidin A even in cells
    lacking Ypc1 and Ydc1. Additional loss of Sur2 or Dpl1 did not eliminate the increase.
    The bars show means of two technical repeats from one experiment.
  snapshot_sha256: 4ecb126716c05c42a950db4286ba28da1d99af7e8e91298235e72f1be9648ae4
  support: context_only
  accessed_at: '2026-12-29T02:45:03.677553Z'
- evidence_id: ypc1-direction-scs7
  kind: primary_source
  reference: PMID:26432633 https://doi.org/10.1128/EC.00117-15
  locator: Printed p. 1205, Figure 2B, asterisk and Results spanning the two columns.
  summary: The authors report a small free monohydroxylated C26 signal in treated
    wild-type cells. They could not detect it in treated cells lacking Scs7. The mutant
    measurement is described in the text and is absent from panel B.
  snapshot_sha256: 63d03f213021f48e233ef4ca8494e8c4eee5903406facae075ff5c6c844e5c69
  support: supports
  accessed_at: '2026-12-29T02:45:03.677553Z'
- evidence_id: ypc1-direction-pool
  kind: primary_source
  reference: PMID:26432633 https://doi.org/10.1128/EC.00117-15
  locator: Discussion of free C24 and C26 hydroxy acids as indicators of ceramide
    turnover.
  summary: The authors allow for reuse of hydroxy acids in reverse ceramidase reactions,
    activation for acyl-CoA-dependent synthesis or degradation. These alternatives
    prevent quantitative estimation of turnover from the free acid pools.
  snapshot_sha256: 63d03f213021f48e233ef4ca8494e8c4eee5903406facae075ff5c6c844e5c69
  support: context_only
  accessed_at: '2026-12-29T02:45:03.677553Z'
- evidence_id: ypc1-direction-construct
  kind: primary_source
  reference: DOI:10.1128/EC.00117-15 https://www.ebi.ac.uk/biostudies/files/S-EPMC4664882/EC.00117-15_zek999094496so1.pdf
  locator: Tables S1 and S2, tetAUR1.GAL-YPC1 variants, pBF842, pBF847 and pBF843.
  summary: The induced comparison used pBF842 for tagged Ypc1. Among the five native
    cysteines, pBF847 retained only Cys219 and pBF843 retained only Cys27. These are
    different constructs from a single C27F substitution.
  snapshot_sha256: 4ecb126716c05c42a950db4286ba28da1d99af7e8e91298235e72f1be9648ae4
  support: context_only
  accessed_at: '2026-12-29T02:45:03.677553Z'
- evidence_id: ypc1-direction-expression
  kind: primary_source
  reference: PMID:26432633 https://doi.org/10.1128/EC.00117-15
  locator: Figure 4A and B on printed p. 1207, immunoblot and growth comparison. Results
    on pp. 1205–1206.
  summary: The two inactive variants gave visible bands after induction. Neither reproduced
    the wild-type growth effects during inhibition or repression of IPC synthesis.
    This comparison measured cellular responses and protein expression.
  snapshot_sha256: 63d03f213021f48e233ef4ca8494e8c4eee5903406facae075ff5c6c844e5c69
  support: context_only
  accessed_at: '2026-12-29T02:45:03.677553Z'
- evidence_id: ypc1-direction-cerebrin-711
  kind: primary_source
  reference: PMID:13115360 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/8186/1269385/e6caedfd793a/biochemj01091-0180.png
  locator: PMID 13115360, p. 711, start of the second article, introduction and Experimental.
  summary: Chibnall and colleagues examined the hydroxy acid fraction of yeast cerebrin.
    The page begins with the end of the preceding paper on phrenosinic acid. Its conclusions
    concern a different preparation.
  snapshot_sha256: 94a047540b274f228352385d77b982203dcbb87d0d297dcf9218d8b6a416ee1f
  support: context_only
  accessed_at: '2026-12-29T02:45:03.677553Z'
- evidence_id: ypc1-direction-cerebrin-712
  kind: primary_source
  reference: PMID:13115360 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/8186/1269385/f2bb10400e94/biochemj01091-0181.png
  locator: PMID 13115360, p. 712, Table 1 and discussion of fractions 2 to 5.
  summary: The measured crystal spacings and melting points concern the acids obtained
    after oxidation. The predominance of C25 over C23 products underlies the inference
    about the original C26 and C24 hydroxy acids.
  snapshot_sha256: 7e63ab4ebd2c85288dd71326bbd8047ce12dd20578ba33a14dc68ffef60845d8
  support: context_only
  accessed_at: '2026-12-29T02:45:03.677553Z'
- evidence_id: ypc1-direction-cerebrin-713
  kind: primary_source
  reference: PMID:13115360 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/8186/1269385/600556099d75/biochemj01091-0182.png
  locator: PMID 13115360, p. 713, fractions A and B.
  summary: Fraction A showed positive optical rotation in pyridine. Both fractions
    supported a predominantly C26 hydroxy acid mixture. Optical activity in a mixture
    does not identify the absolute configuration of each constituent.
  snapshot_sha256: 5594bd15da1fd019397285db252e1406e352ffc8cb10610e0f0b68e332ef3b74
  support: context_only
  accessed_at: '2026-12-29T02:45:03.677553Z'
- evidence_id: ypc1-direction-cerebrin-714
  kind: primary_source
  reference: PMID:13115360 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/8186/1269385/a71d351f82ba/biochemj01091-0183.png
  locator: PMID 13115360, p. 714, summary items 4 and 5 and acknowledgment.
  summary: The authors estimated at most 10% alpha-hydroxy C24 acid with the predominant
    C26 acid. Reindel provided the samples. The paper does not identify a strain or
    a yeast enzyme responsible for release of the acids.
  snapshot_sha256: 6d6f82b29392d36bf471cdd5dd325790792ac89215758c62088a4d6612d354e3
  support: context_only
  accessed_at: '2026-12-29T02:45:03.677553Z'
- evidence_id: ypc1-direction-hrcak-246833
  kind: primary_source
  reference: Hrčak:246833 https://hrcak.srce.hr/en/file/358454
  locator: Proštenik, Croatica Chemica Acta 28, pp. 287–289, Table I and Experimental.
    Hrčak 246833.
  summary: Proštenik assigned the D configuration by comparing changes in molecular
    rotation for derivatives of a yeast hydroxy acid. The paper acknowledged possible
    C24 material in the C26 preparation. This historical assignment does not establish
    the configuration of a particular substrate in a genetically defined yeast strain.
  snapshot_sha256: b348d21ff33d57a5dfefb346b6d14352cbb67f4220542e1ade1498ac41d027ae
  support: context_only
  accessed_at: '2026-12-29T02:45:03.677553Z'
- evidence_id: ypc1-direction-PMID-4351782
  kind: primary_source
  reference: PMID:4351782 https://pubmed.ncbi.nlm.nih.gov/4351782/
  locator: Europe PMC indexed abstract for PMID 4351782, description of the polar
    esters.
  summary: This analysis of baker’s yeast cerebrin phosphate concerns 2,3-dihydroxy
    acids. Its erythro assignment cannot specify the monohydroxylated C26 substrate
    proposed for Ypc1 and Ydc1.
  snapshot_sha256: a97d4c51a97581e5d5f19998eecc7ace7604ca77dcb80dcb0d47e2605d155069
  support: context_only
  accessed_at: '2026-12-29T02:45:03.677553Z'
- evidence_id: cer-delivery-svid
  kind: database
  reference: UniProtKB:Q05515 https://www.uniprot.org/uniprotkb/Q05515/entry
  locator: Q05515, genes[0], organism, sequence and uniProtKBCrossReferences[17,29,35,38].
  summary: SVF1, also called SGI1, is YDR346C in S288C. The 481-residue protein maps
    to SGD S000002754. Its annotations distinguish direct evidence for ceramide binding
    and cis-Golgi localization from mutant evidence for transport.
  snapshot_sha256: 1059c993a281afe5bc17223a79033450d011fd5dd65ee69fb1b072c7cd4189a6
  support: supports
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-nvid
  kind: database
  reference: UniProtKB:Q06833 https://www.uniprot.org/uniprotkb/Q06833/entry
  locator: Q06833, genes[0], organism, sequence and uniProtKBCrossReferences[18,32,38].
  summary: The S288C NVJ2 gene YPR091C encodes a 770-residue protein linked to SGD
    S000006295. The transport annotation cites a mutant phenotype. Residues 340 and
    472 are leucine and isoleucine.
  snapshot_sha256: 9f27c18460aed2e25593d5f694165c24a0cfd6c9f43dd936d95e680b42d05f25
  support: supports
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-cer
  kind: database
  reference: CHEBI:17761 https://www.ebi.ac.uk/chebi/CHEBI:17761
  locator: ChEBI 17761, name and definition.
  summary: The class comprises sphingoid bases with an amide-linked fatty acid. A
    C2 hydroxyl group is common. The class name alone assigns neither the acyl chain
    nor its stereochemistry.
  snapshot_sha256: f298cac1fa85ce39134b8b98468d16a741dfb1ab4e487f900060fd7583459473
  support: supports
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-proc
  kind: database
  reference: GO:0035621 https://www.ebi.ac.uk/QuickGO/term/GO:0035621
  locator: QuickGO GO:0035621, results[0], aspect and definition.
  summary: This biological process describes movement of ceramide from the endoplasmic
    reticulum to the Golgi. The definition does not specify the protein responsible.
  snapshot_sha256: b8bad5bceba6878f099fd9ec74f0f81dbf7304811f1d4658b569a5875ab683b4
  support: supports
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-bind
  kind: database
  reference: GO:0097001 https://www.ebi.ac.uk/QuickGO/term/GO:0097001
  locator: QuickGO GO:0097001, results[0], aspect and definition.
  summary: The molecular function denotes binding of a ceramide. It makes no claim
    about release at an acceptor membrane.
  snapshot_sha256: 3eff2054bb10e67afa7cb6eed11d831a5aaf6f03a7ed935518757f0502fad51a
  support: supports
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-move
  kind: database
  reference: GO:0120017 https://www.ebi.ac.uk/QuickGO/term/GO:0120017
  locator: QuickGO GO:0120017, results[0], definition and synonyms.
  summary: This activity removes ceramide from a donor, shields it in a hydrophobic
    pocket during transit through water and delivers it to an acceptor. These requirements
    go beyond binding or tethering.
  snapshot_sha256: e11ee8261282cb471f21455950354e57a9055dd8bb061794223214eda952735e
  support: supports
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-cis
  kind: database
  reference: GO:0005801 https://www.ebi.ac.uk/QuickGO/term/GO:0005801
  locator: QuickGO GO:0005801, results[0], aspect and definition.
  summary: The cis-Golgi network comprises tubular and cisternal structures on the
    side of the Golgi adjacent to the ER.
  snapshot_sha256: e1677973635d4a2f5770f4c4fae7a3bce68ca82d433996eed2387c88cd38f9fb
  support: supports
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-local
  kind: primary_source
  reference: PMID:36897280 https://pmc.ncbi.nlm.nih.gov/articles/PMC10038888/
  locator: Figure 2a–b, Mnn9, Sec7, HDEL and Vps4 comparisons and time series.
  summary: C-terminal Svf1-GFP puncta coincided with the early Golgi marker Mnn9.
    The authors distinguished these puncta from the Sec7, HDEL and Vps4 signals and
    also observed diffuse cytosolic fluorescence.
  snapshot_sha256: b57139a26c470a00ab2fbc658863cd8e8d7c5ecc6f2e0d13bdc2ebc86d579a11
  support: supports
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-vectors
  kind: primary_source
  reference: DOI:10.1083/jcb.202109162 https://pmc-oa-opendata.s3.amazonaws.com/PMC10038888.1/JCB_202109162_TableS3.docx
  locator: Table S3, plasmids FFP550, FFP551, FFP552 and FFP580.
  summary: The GAL1 constructs encode Svf1 with a C-terminal triple FLAG tag. The
    series includes the unaltered coding sequence and G7A/G8A, V12D and H273A/H274A
    variants.
  snapshot_sha256: b1fef660e1c730e9597a1d63e21587bb59f43aa647220b0f1dc15272a90936c1
  support: supports
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-gfp
  kind: primary_source
  reference: DOI:10.1083/jcb.202109162 https://pmc-oa-opendata.s3.amazonaws.com/PMC10038888.1/JCB_202109162_TableS3.docx
  locator: Table S3, FFP294, FFP295 and FFP579.
  summary: The pRS405 constructs encode C-terminal GFP fusions of Svf1 and the V12D
    and H273A/H274A variants. The lipid purification plasmids use a different tag.
  snapshot_sha256: b1fef660e1c730e9597a1d63e21587bb59f43aa647220b0f1dc15272a90936c1
  support: supports
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-bound
  kind: primary_source
  reference: PMID:36897280 https://pmc.ncbi.nlm.nih.gov/articles/PMC10038888/
  locator: Figure 7d and Results on ceramide binding, detergent-free purification
    and targeted lipidomics.
  summary: Ceramide 44:0;4 co-purified with overexpressed Svf1-FLAG from yeast. The
    bars for wild type, V12D and G7A/G8A are around 11 to 13 pmol per microgram of
    protein. H273A/H274A retained about 2. The legend specifies four independent samples.
  snapshot_sha256: b57139a26c470a00ab2fbc658863cd8e8d7c5ecc6f2e0d13bdc2ebc86d579a11
  support: supports
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-cap
  kind: primary_source
  reference: PMID:36897280 https://pmc.ncbi.nlm.nih.gov/articles/PMC10038888/
  locator: Figure 7d–h, phosphatidylcholine control and Mnn9 images.
  summary: H273A/H274A also reduced recovery of PC 16:0/18:1. The GFP-tagged double
    mutant lost the punctate Mnn9 overlap seen with the wild-type fusion. Effects
    of this variant extend beyond ceramide binding.
  snapshot_sha256: b57139a26c470a00ab2fbc658863cd8e8d7c5ecc6f2e0d13bdc2ebc86d579a11
  support: supports
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-model
  kind: primary_source
  reference: PMID:36897280 https://pmc.ncbi.nlm.nih.gov/articles/PMC10038888/
  locator: Figure 7a–d and Methods on molecular docking, lipid structures.
  summary: The docking input specifies a phytosphingoid base with 18 carbons and a
    hydroxylated C26 acyl chain. The binding panel reports the sum composition 44:0;4.
    The modeled pose cannot identify the acyl stereocenter in the recovered lipid.
  snapshot_sha256: b57139a26c470a00ab2fbc658863cd8e8d7c5ecc6f2e0d13bdc2ebc86d579a11
  support: context_only
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-pools
  kind: primary_source
  reference: PMID:36897280 https://pmc.ncbi.nlm.nih.gov/articles/PMC10038888/
  locator: Figure 6a–c, WT, svf1Δ and sur2Δ comparison.
  summary: Loss of SVF1 increased the mean ceramide 44:0;4 signal and lowered IPC
    and MIPC 44:0;4 relative to wild type. The figure reports ceramide per unit protein
    and complex lipids as peak areas. These quantities do not give a stoichiometric
    yield.
  snapshot_sha256: b57139a26c470a00ab2fbc658863cd8e8d7c5ecc6f2e0d13bdc2ebc86d579a11
  support: supports
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-sec
  kind: primary_source
  reference: PMID:36897280 https://pmc.ncbi.nlm.nih.gov/articles/PMC10038888/
  locator: Figure 6d–g, restrictive temperature, and Results on the sec12 comparison.
  summary: Both IPC signals were lower in the sec12 mutant than in wild type. In panel
    g, MIPC 44:0;4 rose above wild type in the sec12 single mutant, despite the general
    statement of depletion. The double mutant had less of this lipid than sec12 alone.
  snapshot_sha256: b57139a26c470a00ab2fbc658863cd8e8d7c5ecc6f2e0d13bdc2ebc86d579a11
  support: context_only
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-pair
  kind: primary_source
  reference: PMID:36897280 https://pmc.ncbi.nlm.nih.gov/articles/PMC10038888/
  locator: Figure 6h–k, first four bars of each panel.
  summary: Combining the SVF1 and NVJ2 deletions reduced IPC 44:0;3 relative to either
    deletion alone. For IPC 44:0;4 the double mutant was close to nvj2Δ. The effects
    differ between lipid species.
  snapshot_sha256: b57139a26c470a00ab2fbc658863cd8e8d7c5ecc6f2e0d13bdc2ebc86d579a11
  support: supports
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-trace
  kind: primary_source
  reference: PMID:36897280 https://pmc.ncbi.nlm.nih.gov/articles/PMC10038888/
  locator: Figure 6l–n, IPC, PS and PI panels, 90 minutes after tracer addition.
  summary: Less label from serine and inositol appeared together in IPC 44:0;4 in
    the deletion and V12D strains than with wild-type Svf1-GFP. The authors found
    no corresponding differences in serine labeling of PS or inositol labeling of
    PI.
  snapshot_sha256: b57139a26c470a00ab2fbc658863cd8e8d7c5ecc6f2e0d13bdc2ebc86d579a11
  support: supports
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-choice
  kind: primary_source
  reference: PMID:36897280 https://pmc.ncbi.nlm.nih.gov/articles/PMC10038888/
  locator: Discussion, paragraph describing Figure 8 and the alternative sensing model.
  summary: The authors favor transfer through Svf1 from the ER to the cis-Golgi. They
    also consider ceramide sensing followed by regulation of Aur1. The proposed destination
    of Svf1 differs from the medial Golgi localization of Aur1.
  snapshot_sha256: b57139a26c470a00ab2fbc658863cd8e8d7c5ecc6f2e0d13bdc2ebc86d579a11
  support: context_only
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-vesicle
  kind: primary_source
  reference: PMID:36897280 https://pmc.ncbi.nlm.nih.gov/articles/PMC10038888/
  locator: Results on Figure 6h–k and Figure S5a–d.
  summary: Loss of Svf1 had no detectable effect on the ceramide content of COPII
    vesicles generated in vitro. The authors propose a parallel route. The measurement
    does not rule out vesicular transport in cells.
  snapshot_sha256: b57139a26c470a00ab2fbc658863cd8e8d7c5ecc6f2e0d13bdc2ebc86d579a11
  support: supports
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-lysate
  kind: primary_source
  reference: PMID:28011845 https://pmc.ncbi.nlm.nih.gov/articles/PMC5223604/
  locator: Figure 1H–I and Results on the lysate assay, including the Figure S1E control.
  summary: After two hours with labeled dihydrosphingosine, lysates overexpressing
    Nvj2 formed about twice as much labeled IPC as wild type. Deletion lysates produced
    about 70% of wild type. The authors checked for differences in ceramide production.
  snapshot_sha256: 1900b6c06a9f45493491ed6817aac6de753eb70225fff043cb59bfec3d1d1cca
  support: supports
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-soluble
  kind: primary_source
  reference: PMID:28011845 https://pmc.ncbi.nlm.nih.gov/articles/PMC5223604/
  locator: Figure 1J, MBP control and soluble Nvj2 additions, and adjoining Results.
  summary: The purified fusion lacked the first 105 Nvj2 residues. Adding 100 and
    500 pmol of the MBP fusion progressively increased IPC labeling in both wild-type
    and nvj2Δ lysates. MBP alone did not reproduce the increase.
  snapshot_sha256: 1900b6c06a9f45493491ed6817aac6de753eb70225fff043cb59bfec3d1d1cca
  support: supports
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-mutants
  kind: primary_source
  reference: PMID:28011845 https://pmc.ncbi.nlm.nih.gov/articles/PMC5223604/
  locator: Figure 2B–D, osh234Δ cells and wild-type lysates.
  summary: Neither L340A/I472A nor L340D/I472D reproduced the increase in the IPC
    to ceramide ratio seen with intact NVJ2 in osh234Δ cells. Panel D compares the
    soluble protein with the acidic double mutant using labeled IPC in lysates.
  snapshot_sha256: 1900b6c06a9f45493491ed6817aac6de753eb70225fff043cb59bfec3d1d1cca
  support: supports
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-plasmids
  kind: primary_source
  reference: DOI:10.1083/jcb.201606059 https://pmc-oa-opendata.s3.amazonaws.com/PMC5223604.1/JCB_201606059_sm.pdf
  locator: Table S2, LKE340, LKE342, pAT836 and LKE345.
  summary: The two full-length double mutants use the NVJ2 promoter. The soluble wild-type
    and L340D/I472D constructs have an MBP tag, nine histidines and a deletion of
    the transmembrane region.
  snapshot_sha256: 96b8e80c692cb056b9dd6473806f999784587e2f27b30215701ab27cc404efce
  support: supports
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-contacts
  kind: primary_source
  reference: PMID:28011845 https://pmc.ncbi.nlm.nih.gov/articles/PMC5223604/
  locator: Figure 3A–C and Results on redistribution of Nvj2-GFP.
  summary: After ER stress, the fraction of Nvj2-GFP puncta coinciding with Aur1-mKate
    rose from roughly 5% to about 70%. The authors interpret the change as movement
    within the ER to contact sites. Overlap alone cannot place Nvj2 in the Golgi membrane.
  snapshot_sha256: 1900b6c06a9f45493491ed6817aac6de753eb70225fff043cb59bfec3d1d1cca
  support: supports
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-tether
  kind: primary_source
  reference: PMID:28011845 https://pmc.ncbi.nlm.nih.gov/articles/PMC5223604/
  locator: Figure 6C–E and Discussion on the function of the SMP domain.
  summary: An artificial ER–Golgi tether partly rescued conversion in secretion mutants
    and increased IPC formation in lysates. The authors consider tethering as an explanation
    for Nvj2 function. They leave direct lipid carriage open.
  snapshot_sha256: 1900b6c06a9f45493491ed6817aac6de753eb70225fff043cb59bfec3d1d1cca
  support: supports
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-order
  kind: primary_source
  reference: PMID:11733544 https://pmc.ncbi.nlm.nih.gov/articles/PMC2150913/
  locator: Figure 4C and Results introducing the two-stage assay in Figure 5.
  summary: Combining fractions enriched in ER and Golgi supported efficient conversion
    of ceramide to IPC. The two-stage experiment first formed labeled ceramide in
    ER-enriched membranes and then washed the donors before adding acceptor membranes.
  snapshot_sha256: 8b86e1ae4b5a4395becfa1f703ded998012bfac982b05d81a67bfc8173c3e511
  support: supports
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-acceptor
  kind: primary_source
  reference: PMID:11733544 https://pmc.ncbi.nlm.nih.gov/articles/PMC2150913/
  locator: Figure 5A–B and Methods, strains RH5247 and RH5255.
  summary: With aureobasidin A present, acceptors from resistant RH5255 supported
    labeled IPC production. Sensitive RH5247 acceptors failed to do so. Fumonisin
    B1 limited further ceramide synthesis during the transfer stage.
  snapshot_sha256: 8b86e1ae4b5a4395becfa1f703ded998012bfac982b05d81a67bfc8173c3e511
  support: supports
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-energy
  kind: primary_source
  reference: PMID:11733544 https://pmc.ncbi.nlm.nih.gov/articles/PMC2150913/
  locator: Figure 5B–C and Table I, cytosol, ATP depletion and detergent controls.
  summary: Labeled IPC still formed when ATP was depleted during the second stage.
    Omitting cytosol impaired conversion. Detergent largely bypassed the cytosol requirement.
    The initial synthesis of the donor lipid used a separate energy supply.
  snapshot_sha256: 8b86e1ae4b5a4395becfa1f703ded998012bfac982b05d81a67bfc8173c3e511
  support: supports
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-parallel
  kind: primary_source
  reference: PMID:11733544 https://pmc.ncbi.nlm.nih.gov/articles/PMC2150913/
  locator: Figure 6 and adjoining Results, sec18 extracts and wild-type controls.
  summary: The temperature shift reduced synthesis in both preparations. The mutant
    extracts showed no additional specific loss in this assay, consistent with a transfer
    route independent of normal vesicle delivery.
  snapshot_sha256: 8b86e1ae4b5a4395becfa1f703ded998012bfac982b05d81a67bfc8173c3e511
  support: supports
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-competition
  kind: primary_source
  reference: PMID:11733544 https://pmc.ncbi.nlm.nih.gov/articles/PMC2150913/
  locator: Figure 5E, RH5247 microsomes and D273-10B mitochondria as competitors.
  summary: Increasing the amount of sensitive microsomal competitor lowered the conversion
    signal. The mitochondrial competitor had little effect. This favors selective
    delivery but does not identify an individual transfer protein.
  snapshot_sha256: 8b86e1ae4b5a4395becfa1f703ded998012bfac982b05d81a67bfc8173c3e511
  support: supports
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-s2
  kind: primary_source
  reference: PMID:36897280 https://pmc-oa-opendata.s3.amazonaws.com/PMC10038888.1/JCB_202109162_Fig2.jpg
  locator: Figure 2a–b, marker labels and intensity profiles.
  summary: Svf1-GFP and Mnn9-mKate peaks coincide in panel a. Sec7, HDEL and Vps4
    lack that pattern. The time series in b labels the red marker Mnn9-3xmCherry.
    The text refers to mKate.
  snapshot_sha256: d9bb70fe980553a3275433d9e0d2d71c6d7503145964450245d9ca7504ca265c
  support: context_only
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-s6
  kind: primary_source
  reference: PMID:36897280 https://pmc-oa-opendata.s3.amazonaws.com/PMC10038888.1/JCB_202109162_Fig6.jpg
  locator: Figure 6g and l–n, MIPC peak area and tracer panels.
  summary: In g the sec12 single mutant gives a mean MIPC 44:0;4 area around 37 million
    versus 15 million in wild type. The double mutant falls below sec12. At 90 minutes,
    wild-type Svf1-GFP gives greater dual labeling of IPC than V12D or the deletion,
    with comparable precursor controls.
  snapshot_sha256: 86a7e67f1a1324c558e816dd3275d83717824e1ca728dd67811f286bc676fb8e
  support: context_only
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-s7
  kind: primary_source
  reference: PMID:36897280 https://pmc-oa-opendata.s3.amazonaws.com/PMC10038888.1/JCB_202109162_Fig7.jpg
  locator: Figure 7d, e and g, recovered lipids and localization.
  summary: The approximate ceramide amounts in pmol per microgram are 12.5 for wild
    type, 12 for V12D, 11 for G7A/G8A and 2 for H273A/H274A. The latter also shows
    altered phosphatidylcholine recovery and loss of localization to Mnn9 puncta.
  snapshot_sha256: 0b727d44f68f2bfecf99fb8111a5f9ed087210ed6de40d2185434ca2d060c8bc
  support: context_only
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-n1
  kind: primary_source
  reference: PMID:28011845 https://pmc-oa-opendata.s3.amazonaws.com/PMC5223604.1/JCB_201606059_Fig1.jpg
  locator: Figure 1H–J, lysate assays.
  summary: The panels normalize separately to wild type. Overexpression gives about
    2.1 times the control in H and deletion about 0.67 in I. In J, addition of soluble
    MBP-Nvj2 increases the IPC signal relative to MBP.
  snapshot_sha256: 47ae9554b953a935e58955399d1bc37b890d9bc87de4fa66e7412f2bdd582cca
  support: context_only
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-n2
  kind: primary_source
  reference: PMID:28011845 https://pmc-oa-opendata.s3.amazonaws.com/PMC5223604.1/JCB_201606059_Fig2.jpg
  locator: Figure 2C–D, mutant comparison and fusion labels.
  summary: The alanine and aspartate double mutants in C fail to reproduce the elevated
    ratio of full-length wild type. The acidic fusion label in D is abbreviated. Table
    S2 gives the deletion and tags of the soluble LKE345 construct.
  snapshot_sha256: d5c9361496e6d8e532ee4aa278e96eb6c212b835aa774b81119f2d90583c98ce
  support: context_only
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-n3
  kind: primary_source
  reference: PMID:28011845 https://pmc-oa-opendata.s3.amazonaws.com/PMC5223604.1/JCB_201606059_Fig3.jpg
  locator: Figure 3B–C, puncta and junction measurements.
  summary: The fraction of Nvj2 puncta overlapping Aur1 rises from about 5% to 70%
    with DTT treatment in B. Panel C measures the fraction away from the nucleus–vacuole
    junction. The two denominators differ.
  snapshot_sha256: 75198c4ce7915728dc267ee980038bcf4e9d75dad18fb7310f0113e35bc433f7
  support: context_only
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-f5
  kind: primary_source
  reference: PMID:11733544 https://pmc-oa-opendata.s3.amazonaws.com/PMC2150913.1/0105033f5.jpg
  locator: Figure 5B and E, resistant acceptors and competing membranes.
  summary: In B only resistant RH5255 acceptors among the two strains support IPC
    formation under aureobasidin A. In E competing sensitive microsomes inhibit the
    signal much more strongly than mitochondria.
  snapshot_sha256: 8ca267fc2907b78140c2bd5935bc4d269217a3180ec81ef0c7c8abe669ce4597
  support: context_only
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-delivery-strains
  kind: primary_source
  reference: DOI:10.1083/jcb.202109162 https://pmc-oa-opendata.s3.amazonaws.com/PMC10038888.1/JCB_202109162_TableS2.docx
  locator: Table S2, rows FFY1552, FFY2672, RSY263 and FFY2247.
  summary: FFY1552 pairs MNN9-3xmCherry with SVF1-GFP. FFY2672 lists MNN9-mKate, SEC63-Halo
    and plasmid SVF1-GFP. RSY263 carries sec12ts-4 and FFY2247 has the V12D variant.
    The strain list precludes assigning one construct to all panels.
  snapshot_sha256: ecaf32fdf6dee2a36c7ad7fd52219a835915622a516e08b34f3ce12fd8819b21
  support: context_only
  accessed_at: '2026-12-29T11:57:54.630972Z'
- evidence_id: cer-pools-ipc
  kind: database
  reference: CHEBI:60245 https://www.ebi.ac.uk/chebi/backend/api/public/compound/60245/
  locator: '#/chebi_accession, #/name and #/definition'
  summary: Inositol and ceramide are joined through a phosphodiester. The lipid chains
    can vary within the IPC class.
  snapshot_sha256: d8ac2a71919c2bef24a8b792fdfefced85002be676fbb905b32ea71c53e07bdf
  support: supports
  accessed_at: '2026-12-29T14:30:04.854897Z'
- evidence_id: cer-pools-mipc
  kind: database
  reference: CHEBI:25168 https://www.ebi.ac.uk/chebi/backend/api/public/compound/25168/
  locator: '#/chebi_accession, #/name and #/definition'
  summary: MIPC carries a mannose and inositol phosphate head group. Members can differ
    in sphingoid base and fatty acid.
  snapshot_sha256: 4822adb40b8279a12cf4f8969036725aaff8c6d1037d28e9b4aad047136bc380
  support: supports
  accessed_at: '2026-12-29T14:30:04.854897Z'
- evidence_id: cer-pools-acid
  kind: database
  reference: CHEBI:10283 https://www.ebi.ac.uk/chebi/backend/api/public/compound/10283/
  locator: '#/chebi_accession, #/name and #/definition'
  summary: The class places a hydroxyl at carbon 2 of the fatty acid. It does not
    specify the length of the chain or the configuration of that center.
  snapshot_sha256: 0ecacd70728fa836eacbbc52a0a02294bc1a5c4a6df8aa20dc5403be32bd4186
  support: supports
  accessed_at: '2026-12-29T14:30:04.854897Z'
- evidence_id: cer-pools-lag
  kind: database
  reference: UniProtKB:P38703 https://rest.uniprot.org/uniprotkb/P38703.json
  locator: '#/genes/0, #/organism/taxonId and #/uniProtKBCrossReferences/30'
  summary: S288C LAG1 at YHL003C encodes P38703 and maps to SGD S000000995.
  snapshot_sha256: f70e3a3f1b26ca7de0dc60de0cd8d887f6d3db093afc03b0588b081ad0ab4c47
  support: supports
  accessed_at: '2026-12-29T14:30:04.854897Z'
- evidence_id: cer-pools-ydc
  kind: database
  reference: UniProtKB:Q02896 https://rest.uniprot.org/uniprotkb/Q02896.json
  locator: '#/genes/0, #/organism/taxonId and #/uniProtKBCrossReferences/22'
  summary: The S288C YDC1 protein at YPL087W maps to SGD S000006008.
  snapshot_sha256: 7ede7b4564c0cfae68db5ad2928232ccfbc7e8ac221bbe5a5aa6f0b5978158d9
  support: supports
  accessed_at: '2026-12-29T14:30:04.854897Z'
- evidence_id: cer-pools-lagstrain
  kind: primary_source
  reference: PMID:19210614 https://doi.org/10.1111/j.1365-2958.2009.06628.x
  locator: pp. 1524–1525, first Results section and Figure 2 legend, and p. 1534,
    Table 2
  summary: The YPK9 derivative 2Δ.LAG1 lacks chromosomal LAG1 and LAC1 and carries
    GAL1-controlled LAG1 on pBM150-LAG1. Glucose depleted Lag1. The authors also compared
    parental YPK9 on glucose and galactose.
  snapshot_sha256: d997b63a65c54196e4decbd6fd99e2e5c074a71fdd8b9a8ae947ff59eb0b8150
  support: supports
  accessed_at: '2026-12-29T14:30:04.854897Z'
- evidence_id: cer-pools-dep
  kind: primary_source
  reference: PMID:19210614 https://doi.org/10.1111/j.1365-2958.2009.06628.x
  locator: pp. 1524–1525, Figure 2, lanes 5–8 after mild base treatment and lanes
    1–4 before treatment
  summary: The usual IPC and MIPC bands labeled from inositol disappeared after Lag1
    depletion in the lac1 deletion background. Both carbon sources gave these bands
    in YPK9. Total incorporation into lipids persisted and an unidentified base-resistant
    band remained.
  snapshot_sha256: d997b63a65c54196e4decbd6fd99e2e5c074a71fdd8b9a8ae947ff59eb0b8150
  support: supports
  accessed_at: '2026-12-29T14:30:04.854897Z'
- evidence_id: cer-pools-ydcstrain
  kind: primary_source
  reference: PMID:19210614 https://doi.org/10.1111/j.1365-2958.2009.06628.x
  locator: p. 1534, Table 2, 2Δ.YDC1, 3Δ.YDC1 and 1Δ.YPC1
  summary: The YPK9 lag1Δ lac1Δ derivative 2Δ.YDC1 overexpressed YDC1 from pJJ26.
    FBY1220 also lacked SUR2. The YPC1 overexpression control retained LAC1 and lacked
    LAG1, so it cannot isolate a difference between the two ceramidases.
  snapshot_sha256: d997b63a65c54196e4decbd6fd99e2e5c074a71fdd8b9a8ae947ff59eb0b8150
  support: supports
  accessed_at: '2026-12-29T14:30:04.854897Z'
- evidence_id: cer-pools-trace
  kind: primary_source
  reference: PMID:19210614 https://doi.org/10.1111/j.1365-2958.2009.06628.x
  locator: p. 1525, Figure 3A–B and Results on labeling with inositol and dihydrosphingosine
  summary: In 2Δ.YDC1, labeled inositol appeared in base-resistant bands comigrating
    with IPCs. Labeled dihydrosphingosine gave products less hydrophobic than the
    main hydroxylated C26 phytoceramide in YPK9. The authors did not establish their
    structures by chromatography alone.
  snapshot_sha256: d997b63a65c54196e4decbd6fd99e2e5c074a71fdd8b9a8ae947ff59eb0b8150
  support: supports
  accessed_at: '2026-12-29T14:30:04.854897Z'
- evidence_id: cer-pools-del
  kind: primary_source
  reference: PMID:19210614 https://doi.org/10.1111/j.1365-2958.2009.06628.x
  locator: pp. 1525–1526, Figure 3C, lanes 2, 4 and 6 and legend
  summary: After base treatment, 44.4% of total labeled lipid remained in YPK9, 11.0%
    in 2Δ.YDC1 and 16.7% after additional SUR2 deletion. The main bands migrated similarly
    in the two derivatives. The percentages refer to the resistant fraction as a whole.
  snapshot_sha256: d997b63a65c54196e4decbd6fd99e2e5c074a71fdd8b9a8ae947ff59eb0b8150
  support: supports
  accessed_at: '2026-12-29T14:30:04.854897Z'
- evidence_id: cer-pools-profile
  kind: primary_source
  reference: PMID:19210614 https://doi.org/10.1111/j.1365-2958.2009.06628.x
  locator: pp. 1526–1527, Figure 4A and accompanying IPC analysis
  summary: The IPC profile broadened from 42, 44 and 46 carbons in YPK9 to include
    36, 38 and 40 in 2Δ.YDC1. Most IPCs in this derivative had two or three hydroxyls.
    Additional loss of SUR2 removed the minor IPC44-4 and IPC44-5 signals while leaving
    the main profile similar.
  snapshot_sha256: d997b63a65c54196e4decbd6fd99e2e5c074a71fdd8b9a8ae947ff59eb0b8150
  support: supports
  accessed_at: '2026-12-29T14:30:04.854897Z'
- evidence_id: cer-pools-mass
  kind: primary_source
  reference: PMID:19210614 https://doi.org/10.1111/j.1365-2958.2009.06628.x
  locator: p. 1526, Figure 4 legend and p. 1527, interpretation of the hydroxyl counts
  summary: The two numbers describe total carbons and hydroxyls in the ceramide moiety.
    Signals from lipids with dihydrosphingosine and phytosphingosine differ in ionization
    efficiency. With SUR2 absent, the authors attribute the third hydroxyl to the
    fatty acid.
  snapshot_sha256: d997b63a65c54196e4decbd6fd99e2e5c074a71fdd8b9a8ae947ff59eb0b8150
  support: context_only
  accessed_at: '2026-12-29T14:30:04.854897Z'
- evidence_id: cer-pools-select
  kind: primary_source
  reference: PMID:19210614 https://doi.org/10.1111/j.1365-2958.2009.06628.x
  locator: p. 1527, Figure 4B interpretation and Table 1, and p. 1533, Discussion
    of Ydc1
  summary: The authors infer preferential use of dihydrosphingosine by Ydc1 even though
    2Δ.YDC1 contained abundant free phytosphingosine. Shorter species prominent in
    the IPC profile contributed little to MIPC. The measurements describe pools downstream
    of ceramide synthesis.
  snapshot_sha256: d997b63a65c54196e4decbd6fd99e2e5c074a71fdd8b9a8ae947ff59eb0b8150
  support: supports
  accessed_at: '2026-12-29T14:30:04.854897Z'
- evidence_id: cer-pools-drug
  kind: primary_source
  reference: PMID:19210614 https://doi.org/10.1111/j.1365-2958.2009.06628.x
  locator: p. 1529, Figure 6, lower panel and legend, lanes 2–5 and 6–9
  summary: Aureobasidin A suppressed incorporation of labeled inositol into IPCs in
    both 2Δ.YDC1 and partially depleted 2Δ.LAG1. The paired comparisons cover two
    preculture media. A residual band near lyso-PI was sensitive to stronger deacylation.
  snapshot_sha256: d997b63a65c54196e4decbd6fd99e2e5c074a71fdd8b9a8ae947ff59eb0b8150
  support: supports
  accessed_at: '2026-12-29T14:30:04.854897Z'
- evidence_id: cer-pools-lipids
  kind: primary_source
  reference: PMID:19210614 https://doi.org/10.1111/j.1365-2958.2009.06628.x
  locator: p. 1530, Figure 7A–B and Results on the comparison with and without aureobasidin
    A
  summary: Ceramide signals rose after treatment in YPK9 and 2Δ.YDC1. In the latter,
    untreated ceramides were below detection. The text also reports decreases in IPC
    of 3.4-fold in YPK9 and threefold in 2Δ.YDC1 without showing the underlying IPC
    measurements.
  snapshot_sha256: d997b63a65c54196e4decbd6fd99e2e5c074a71fdd8b9a8ae947ff59eb0b8150
  support: supports
  accessed_at: '2026-12-29T14:30:04.854897Z'
- evidence_id: cer-pools-ion
  kind: primary_source
  reference: PMID:19210614 https://doi.org/10.1111/j.1365-2958.2009.06628.x
  locator: p. 1530, Figure 7C, both strain pairs, and p. 1535, lipid analysis
  summary: The m/z 411 signal assigned to monohydroxylated C26:0 was present in both
    untreated extracts and rose with aureobasidin A. The extracts underwent methanolic
    base treatment. Ion counts per unit of culture density cannot quantify the rate
    of amide cleavage.
  snapshot_sha256: d997b63a65c54196e4decbd6fd99e2e5c074a71fdd8b9a8ae947ff59eb0b8150
  support: supports
  accessed_at: '2026-12-29T14:30:04.854897Z'
- evidence_id: cer-pools-hyp
  kind: primary_source
  reference: PMID:19210614 https://doi.org/10.1111/j.1365-2958.2009.06628.x
  locator: pp. 1530 and 1534, interpretation of Figure 7C and Discussion of the ceramidases
  summary: The proposed origin of the hydroxy acid in sphingolipid breakdown depends
    on the assumption that Scs7 hydroxylates a lipid-bound chain. The authors discuss
    both Ypc1 and Ydc1. This comparison does not identify which enzyme produced the
    acid.
  snapshot_sha256: d997b63a65c54196e4decbd6fd99e2e5c074a71fdd8b9a8ae947ff59eb0b8150
  support: context_only
  accessed_at: '2026-12-29T14:30:04.854897Z'
- evidence_id: cer-pools-strain
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0145831.s001 https://doi.org/10.1371/journal.pone.0145831.s001
  locator: S1 File, pp. 1–2 and Table B, FBY7440 and FBY7471 on p. 5
  summary: FBY7440 derives from W303-1A and lacks LAC1, LAG1, YDC1 and YPC1. It carries
    SLC1-1 at TRP5. FBY7471 also lacks YJR116W and YPR114W. Neither strain tests either
    ceramidase alone.
  snapshot_sha256: 9e1916aa02ffcb8f58c7123f328acdf732ed2833545d228c2fbbcba215c20838
  support: supports
  accessed_at: '2026-12-29T14:30:04.854897Z'
- evidence_id: cer-pools-residual
  kind: primary_source
  reference: PMID:26752183 https://doi.org/10.1371/journal.pone.0145831
  locator: pp. 5–7, Figure 2A, Cer44:0;4 in the last two columns and the associated
    Results
  summary: The four- and six-deletion strains retained a small Cer44:0;4 signal. The
    reported range was 0.44–3.2% of wild type across ion modes. The summed composition
    does not specify the stereochemistry of the hydroxylated fatty acid.
  snapshot_sha256: 3a7c1ee8bc423f74916417ca8e3a928d76ec71b590e78911e8c265334a07c4ba
  support: context_only
  accessed_at: '2026-12-29T14:30:04.854897Z'
- evidence_id: cer-pools-short
  kind: primary_source
  reference: PMID:26752183 https://doi.org/10.1371/journal.pone.0145831
  locator: pp. 6–7, Figure 2B–E, ceramide and IPC signals by total carbon count
  summary: Compared with wild type, both mutants had stronger IPC34 and IPC36 signals
    and much less IPC44. Shorter ceramides also persisted. The chromatograms do not
    determine the catalyst or the route by which the lipids formed.
  snapshot_sha256: 3a7c1ee8bc423f74916417ca8e3a928d76ec71b590e78911e8c265334a07c4ba
  support: context_only
  accessed_at: '2026-12-29T14:30:04.854897Z'
- evidence_id: cer-pools-sur
  kind: database
  reference: UniProtKB:P38992 https://rest.uniprot.org/uniprotkb/P38992.json
  locator: Reviewed P38992, genes[0], organism and SGD cross-reference.
  summary: The S288C entry links SUR2 (YDR297W) to SGD S000002705. This identifies
    the reference protein and leaves the experimental construct separate.
  snapshot_sha256: 624eecd6dda321c82c04d52562baa1019e876050dca42cad1887ed59cddd6214
  support: supports
  accessed_at: '2026-12-29T14:30:04.854897Z'
- evidence_id: cer-pools-aba
  kind: database
  reference: CHEBI:61739 https://www.ebi.ac.uk/chebi/CHEBI:61739
  locator: ChEBI 255, CHEBI:61739, label, definition and empirical formula.
  summary: Aureobasidin A is a cyclic depsipeptide with formula C60H92N8O10.
  snapshot_sha256: 7ab4fe1baae40d9165f179e88655d0b2d2a0820493e8052efd0a1ebd673c2e72
  support: supports
  accessed_at: '2026-12-29T14:30:04.854897Z'
- evidence_id: cer-pools-cer
  kind: database
  reference: CHEBI:17761 https://www.ebi.ac.uk/chebi/CHEBI:17761
  locator: ChEBI 17761, name and definition.
  summary: The class comprises sphingoid bases with an amide-linked fatty acid. A
    C2 hydroxyl group is common. The class name alone assigns neither the acyl chain
    nor its stereochemistry.
  snapshot_sha256: f298cac1fa85ce39134b8b98468d16a741dfb1ab4e487f900060fd7583459473
  support: supports
  accessed_at: '2026-12-29T14:30:04.854897Z'
- evidence_id: cer-pools-supplement
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC4713442/
  locator: JATS article identifiers and supplementary-material element pone.0145831.s001.
  summary: The article identifies S1 File as pone.0145831.s001.pdf. The strain table
    and the main study describe the same experiment.
  snapshot_sha256: 75e7fa266a9f0fb51453f64568c076e087d170da1a85663b70925f0199bdf509
  support: context_only
  accessed_at: '2026-12-29T14:30:04.854897Z'
- evidence_id: cer-pools-apex
  kind: primary_source
  reference: PMID:26752183 https://doi.org/10.1371/journal.pone.0145831
  locator: Figure 2A, final two columns, peak labels for wild type, four deletions
    and six deletions.
  summary: The negative-mode peak labels are 135000, 611 and 595. The positive-mode
    labels are 575000, 8530 and 18600. Ratios to the corresponding wild type are about
    0.45% and 0.44% in negative mode and 1.48% and 3.23% in positive mode. The chromatograms
    include wash traces.
  snapshot_sha256: 3a7c1ee8bc423f74916417ca8e3a928d76ec71b590e78911e8c265334a07c4ba
  support: context_only
  accessed_at: '2026-12-29T14:30:04.854897Z'
- evidence_id: cer-pools-notation
  kind: primary_source
  reference: PMID:19210614 https://doi.org/10.1111/j.1365-2958.2009.06628.x
  locator: Figure 7A–B axes, legend and adjacent Results on p. 1530.
  summary: The figure labels the major species 44-0-4 and defines the order as carbon
    count, double bonds and hydroxyls. The text switches the last two numbers to 44-4-0.
    The interpretation here follows the axes and legend. The untreated mutant signal
    was below detection.
  snapshot_sha256: d997b63a65c54196e4decbd6fd99e2e5c074a71fdd8b9a8ae947ff59eb0b8150
  support: context_only
  accessed_at: '2026-12-29T14:30:04.854897Z'
- evidence_id: hu-pools-ypc
  kind: database
  reference: UniProtKB:P38298 https://rest.uniprot.org/uniprotkb/P38298.json
  locator: '#/primaryAccession, #/genes/0, #/organism/taxonId and #/uniProtKBCrossReferences/21.'
  summary: The reviewed S288C entry P38298 identifies YPC1 at YBR183W and links SGD
    S000000387.
  snapshot_sha256: 622aedda169c3a5e78c4241fa418eec8e236da83b165d3f258cd64e7045f1a22
  support: supports
  accessed_at: '2026-12-30T03:30:23.748410Z'
- evidence_id: hu-pools-isoforms
  kind: primary_source
  reference: PMID:23620586 https://pmc.ncbi.nlm.nih.gov/articles/PMC3682531/
  locator: PMC3682531, Plasmids (sec6), Fig. 2G and Fig. 6A–B, plasmid labels.
  summary: The investigators cloned YPC1 and YDC1 from BY4741 DNA into separate multicopy
    YEp24 plasmids. Figure 2G compares both constructs with vector controls. The lipid
    measurements in Figure 6 compare only YPC1 with empty YEp24 in wild-type cells.
  snapshot_sha256: 506baa4172e1b9f6e83722a3190e55da3765afbd5809942fe4c9406f3c32d463
  support: supports
  accessed_at: '2026-12-30T03:30:23.748410Z'
- evidence_id: hu-pools-growth
  kind: primary_source
  reference: PMID:23620586 https://pmc.ncbi.nlm.nih.gov/articles/PMC3682531/
  locator: PMC3682531, Fig. 2G, YEp24 control pairs on the two plates and Results
    (sec17) on overexpression.
  summary: The authors report increased hydroxyurea sensitivity with YPC1 overexpression
    and no effect on sensitivity with YDC1 overexpression. The growth comparison does
    not measure turnover of a particular phytoceramide.
  snapshot_sha256: 506baa4172e1b9f6e83722a3190e55da3765afbd5809942fe4c9406f3c32d463
  support: context_only
  accessed_at: '2026-12-30T03:30:23.748410Z'
- evidence_id: hu-pools-ratio
  kind: primary_source
  reference: PMID:23620586 https://pmc.ncbi.nlm.nih.gov/articles/PMC3682531/
  locator: PMC3682531, Lipid Determination (sec10), Statistics (sec12), Fig. 6A–B,
    axis labels and legend.
  summary: For each transformant the bars compare hydroxyurea treatment at 20 hours
    with its own untreated control. The figure reports means from three independent
    experiments. These ratios do not give absolute lipid amounts across the two transformants.
  snapshot_sha256: 506baa4172e1b9f6e83722a3190e55da3765afbd5809942fe4c9406f3c32d463
  support: supports
  accessed_at: '2026-12-30T03:30:23.748410Z'
- evidence_id: hu-pools-c16
  kind: primary_source
  reference: PMID:23620586 https://pmc.ncbi.nlm.nih.gov/articles/PMC3682531/
  locator: PMC3682531, Fig. 6A–B, C16 bars on the fold scale at 20 hours.
  summary: For C16 phytoceramide the treated-to-untreated ratio is above five in cells
    carrying YEp24 and below two in cells carrying YPC1. The graph reports phytoceramide
    species by fatty acyl chain and does not assign stereochemistry.
  snapshot_sha256: 506baa4172e1b9f6e83722a3190e55da3765afbd5809942fe4c9406f3c32d463
  support: supports
  accessed_at: '2026-12-30T03:30:23.748410Z'
- evidence_id: hu-pools-c26
  kind: primary_source
  reference: PMID:23620586 https://pmc.ncbi.nlm.nih.gov/articles/PMC3682531/
  locator: PMC3682531, Fig. 6A–B, C26 bars at 20 hours and Results (sec17) preceding
    Fig. 6.
  summary: The C26 phytoceramide ratio exceeds five in the vector control. With extra
    YPC1 it lies between one and five. The authors describe the increases as abolished,
    but the plotted C26 response remains above one. C26:1 has a separate bar.
  snapshot_sha256: 506baa4172e1b9f6e83722a3190e55da3765afbd5809942fe4c9406f3c32d463
  support: supports
  accessed_at: '2026-12-30T03:30:23.748410Z'
- evidence_id: hu-pools-alpha
  kind: primary_source
  reference: PMID:23620586 https://pmc.ncbi.nlm.nih.gov/articles/PMC3682531/
  locator: PMC3682531, Results (sec17), paragraph beginning “After 20 h of HU”, comparison
    with Figs. 4–6.
  summary: The authors distinguish phytoceramides from α-hydroxyphytoceramides and
    report no detectable change in the latter class. They give no separate value for
    a 2′R-hydroxy C26 substrate or its hydrolysis products.
  snapshot_sha256: 506baa4172e1b9f6e83722a3190e55da3765afbd5809942fe4c9406f3c32d463
  support: context_only
  accessed_at: '2026-12-30T03:30:23.748410Z'
- evidence_id: hu-pools-isc
  kind: primary_source
  reference: PMID:23620586 https://pmc.ncbi.nlm.nih.gov/articles/PMC3682531/
  locator: PMC3682531, Fig. 4C–D, C26 bars at 20 hours and Table 1, phytoceramides,
    C26 row.
  summary: The whole-cell ratio of C26 phytoceramide with hydroxyurea to that without
    it exceeds five in wild type and falls below one in isc1Δ. Table 1 scores an increase
    only in wild type. The figure reports means of two independent experiments.
  snapshot_sha256: 506baa4172e1b9f6e83722a3190e55da3765afbd5809942fe4c9406f3c32d463
  support: supports
  accessed_at: '2026-12-30T03:30:23.748410Z'
- evidence_id: hu-pools-prep
  kind: primary_source
  reference: PMID:23620586 https://pmc.ncbi.nlm.nih.gov/articles/PMC3682531/
  locator: PMC3682531, Strains and Media (sec5), Lipid Determination (sec10) and Fig.
    4A–D.
  summary: The study lists several yeast backgrounds and compares lipid extracts from
    cell pellets at 3 and 20 hours. Figure 4 labels the strains WT and isc1Δ without
    specifying a background for that pair. The measurements do not isolate mitochondria.
  snapshot_sha256: 506baa4172e1b9f6e83722a3190e55da3765afbd5809942fe4c9406f3c32d463
  support: supports
  accessed_at: '2026-12-30T03:30:23.748410Z'
- evidence_id: hu-pools-chem26
  kind: database
  reference: CHEBI:52980 https://www.ebi.ac.uk/chebi/CHEBI:52980
  locator: 'ChEBI 255, #/entries/CHEBI:52980 statements for IUPAC name and chemrof:generalized_empirical_formula.'
  summary: The C44H89NO4 molecule is a hexacosanamide of a (2S,3S,4R) trihydroxy C18
    base. Its C26 acyl chain has no hydroxy group.
  snapshot_sha256: 9fec26258807e284bbf8ce90177e5371c20a5b761d12fb3d0c3cb062115eccdd
  support: supports
  accessed_at: '2026-12-30T03:30:23.748410Z'
- evidence_id: hu-pools-F1
  kind: primary_source
  reference: PMID:23620586 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c946/3682531/cf9e75f3717b/zbc0281352050001.jpg
  locator: Figure 1B and its legend compared with the Plasmids section.
  summary: Sphingomyelin assay and growth panels. Image G163A, legend G167A and plasmids
    D163A disagree. Exclude variant attribution.
  snapshot_sha256: 7174920fd6faf83016e0df5f4b7eff7be390b40ffb42bb699109b46d566b3705
  support: context_only
  accessed_at: '2026-12-30T03:30:23.748410Z'
- evidence_id: hu-pools-F2
  kind: primary_source
  reference: PMID:23620586 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c946/3682531/1687c6e06c95/zbc0281352050002.jpg
  locator: Figure 2G, two control groups and the corresponding Results.
  summary: Growth on hydroxyurea is reduced for YPC1 relative to its YEp24 control.
    The authors report no sensitivity effect for YDC1.
  snapshot_sha256: 477d3091b6d026a69517435503eef03ac76810671f6279eedf6fe710045fdb77
  support: context_only
  accessed_at: '2026-12-30T03:30:23.748410Z'
- evidence_id: hu-pools-F4
  kind: primary_source
  reference: PMID:23620586 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c946/3682531/c2081b901c01/zbc0281352050004.jpg
  locator: Figure 4C–D, C26 bars, 20 h. Compare Table 1.
  summary: C26 treated/control after 20 h, WT above five, isc1 deletion below one.
    Two independent experiments. Table 1 phytoceramide row C26 agrees.
  snapshot_sha256: 6fbb0712dfa551c6e3a4d8e64b7b9e6ebe273c97834a2ab39d8ac307a32746af
  support: supports
  accessed_at: '2026-12-30T03:30:23.748410Z'
- evidence_id: hu-pools-F6
  kind: primary_source
  reference: PMID:23620586 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c946/3682531/008fefef31c2/zbc0281352050006.jpg
  locator: Figure 6A–B, C16 and C26 bars and denominators printed below each panel.
  summary: C16 treated/control above five with YEp24 and near two with YPC1. C26 above
    five with YEp24 and between one and five with YPC1. Both groups at 20 h. Means
    of three independent experiments. No absolute cross-group ratios or significance
    inferred.
  snapshot_sha256: c4cc64b277ebcf0070072459345da2b10877c44161f10316731558011af7d2e0
  support: supports
  accessed_at: '2026-12-30T03:30:23.748410Z'
- evidence_id: hu-pools-model
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0146839 https://doi.org/10.1371/journal.pone.0146839
  locator: Introduction, hydroxyurea tolerance and citation 9, and reference list
    entry 9.
  summary: The model paper attributes decreased tolerance to YDC1 overexpression and
    cites the 2013 experiment. Its source reports the sensitivity effect for YPC1
    instead. Figure 6 in that source contains no YDC1 series.
  snapshot_sha256: b7d2224e3cb398e2bf2c32b1d895893d2b6571d2d0d54004f511e1611beddbad
  support: context_only
  accessed_at: '2026-12-30T03:30:23.748410Z'
- evidence_id: ypc-competition-gene
  kind: database
  reference: UniProtKB:P38298 https://rest.uniprot.org/uniprotkb/P38298.json
  locator: Reviewed entry v172, genes[0] and SGD cross-reference.
  summary: The S288C YPC1 gene at YBR183W maps to SGD S000000387.
  snapshot_sha256: 622aedda169c3a5e78c4241fa418eec8e236da83b165d3f258cd64e7045f1a22
  support: supports
  accessed_at: '2026-12-30T06:34:21.519316Z'
- evidence_id: ypc-competition-one
  kind: primary_source
  reference: DOI:10.1111/1567-1364.12169 https://sonar.ch/documents/303711/files/con_sym_sm2.pdf
  locator: Tables S1 and S2, pp. 7–8, 1Δ.YPC1 and pPK183.
  summary: The microsome strain 1Δ.YPC1 carries lag1Δ::TRP1 in YPK9 and retains LAC1.
    The 2µ plasmid pPK183 carries YPC1 with its own promoter and the LEU2 marker.
  snapshot_sha256: f788c96d798b615265b7309324a033772cebe39bc2003d395830f8518092b617
  support: supports
  accessed_at: '2026-12-30T06:34:21.519316Z'
- evidence_id: ypc-competition-two
  kind: primary_source
  reference: DOI:10.1111/1567-1364.12169 https://sonar.ch/documents/303711/files/con_sym_sm2.pdf
  locator: Tables S1 and S2, pp. 7–8, YPK9, 2Δ.YPC1 and pPK183.
  summary: The whole-cell strain 2Δ.YPC1 carries lag1Δ::TRP1 and lac1Δ::URA3 in YPK9.
    It carries YPC1 under its endogenous promoter on the 2µ plasmid pPK183.
  snapshot_sha256: f788c96d798b615265b7309324a033772cebe39bc2003d395830f8518092b617
  support: supports
  accessed_at: '2026-12-30T06:34:21.519316Z'
- evidence_id: ypc-competition-tracer
  kind: primary_source
  reference: PMID:24866405 https://pubmed.ncbi.nlm.nih.gov/24866405/
  locator: Figure 5c and legend, manuscript p. 8, microsomal reaction and TLC readout.
  summary: The authors added 0.3 nmol of tritiated palmitate and 5 nmol of phytosphingosine
    to Triton X-100 extracts of 1Δ.YPC1 microsomes. Without added competitor the C16
    phytoceramide band contained 8% of the radioactivity in the lane.
  snapshot_sha256: 571f45b3f77ef5803705da5e4795fef44df5b0046294029049621b676404e79d
  support: supports
  accessed_at: '2026-12-30T06:34:21.519316Z'
- evidence_id: ypc-competition-compare
  kind: primary_source
  reference: PMID:24866405 https://pubmed.ncbi.nlm.nih.gov/24866405/
  locator: Figure 5c, p. 8, fourth bar of the C16:0 and C26:0 groups.
  summary: With 30 nmol of unlabeled palmitate, the labeled product fell to about
    3% of its value without competitor. With the same amount of C26:0 it remained
    near 100%. These are estimates from the logarithmic plot of relative incorporation.
  snapshot_sha256: 571f45b3f77ef5803705da5e4795fef44df5b0046294029049621b676404e79d
  support: supports
  accessed_at: '2026-12-30T06:34:21.519316Z'
- evidence_id: ypc-competition-hydroxy
  kind: primary_source
  reference: DOI:10.1111/1567-1364.12169 https://sonar.ch/documents/303711/files/con_sym_sm2.pdf
  locator: Figure S5a, con_sym_sm.pdf p. 5, C16:0 and C16:0 OH groups. Legend in con_sym_sm2.pdf
    p. 4, lines 116–118.
  summary: At 30 nmol, α-hydroxy C16 left roughly one third of the control palmitate
    signal. Unmodified C16 left about 3%. The plot repeats the C16 comparison from
    Figure 5c. It does not show a hydroxylated C26 competitor or identify a product
    derived from the unlabeled acid.
  snapshot_sha256: f788c96d798b615265b7309324a033772cebe39bc2003d395830f8518092b617
  support: supports
  accessed_at: '2026-12-30T06:34:21.519316Z'
- evidence_id: ypc-competition-bases
  kind: primary_source
  reference: DOI:10.1111/1567-1364.12169 https://sonar.ch/documents/303711/files/con_sym_sm2.pdf
  locator: Figure S5b, con_sym_sm.pdf p. 5. Legend in con_sym_sm2.pdf p. 4, lines
    118–123.
  summary: Replacing phytosphingosine with D-sphingosine increased labeled ceramide
    to about 128% of control. L-sphingosine gave about 32%. Both threo forms of dihydrosphingosine
    gave less than 10%. The authors report one test in duplicate.
  snapshot_sha256: f788c96d798b615265b7309324a033772cebe39bc2003d395830f8518092b617
  support: supports
  accessed_at: '2026-12-30T06:34:21.519316Z'
- evidence_id: ypc-competition-cells
  kind: primary_source
  reference: PMID:24866405 https://pubmed.ncbi.nlm.nih.gov/24866405/
  locator: Figure 5a and b, p. 8, experimental groups and axis labels.
  summary: The authors profiled lipids by LC-MS/MS after four hours with or without
    aureobasidin A. In the IPC labels the three numbers give the total carbons, double
    bonds and hydroxyls in the ceramide moiety. They do not specify the individual
    chains.
  snapshot_sha256: 571f45b3f77ef5803705da5e4795fef44df5b0046294029049621b676404e79d
  support: supports
  accessed_at: '2026-12-30T06:34:21.519316Z'
- evidence_id: ypc-competition-species
  kind: primary_source
  reference: PMID:24866405 https://pubmed.ncbi.nlm.nih.gov/24866405/
  locator: Results on in vivo specificity, p. 7, and Figure 5a and b, p. 8.
  summary: IPC and MIPC signals were lower in 2Δ.YPC1 than in YPK9. IPC44 and IPC46
    still predominated. IPC40 and IPC42 accounted for a larger fraction of IPC in
    the mutant. Species with three hydroxyls were more prominent than those with four
    in the mutant. YPK9 showed the opposite pattern.
  snapshot_sha256: 571f45b3f77ef5803705da5e4795fef44df5b0046294029049621b676404e79d
  support: supports
  accessed_at: '2026-12-30T06:34:21.519316Z'
- evidence_id: ypc-competition-endogenous
  kind: primary_source
  reference: PMID:24866405 https://pubmed.ncbi.nlm.nih.gov/24866405/
  locator: Results on in vivo specificity, p. 7, first paragraph.
  summary: The double synthase mutant depended on the multicopy YPC1 plasmid for viability.
    The authors also identify endogenous Ydc1 as a possible contributor to ceramide
    production in these cells.
  snapshot_sha256: 571f45b3f77ef5803705da5e4795fef44df5b0046294029049621b676404e79d
  support: supports
  accessed_at: '2026-12-30T06:34:21.519316Z'
- evidence_id: ypc-competition-inference
  kind: primary_source
  reference: PMID:24866405 https://pubmed.ncbi.nlm.nih.gov/24866405/
  locator: Discussion, p. 10, comparison of 2Δ.YPC1 with 2Δ.YDC1 and Figure 5a.
  summary: The authors infer preferential use of C24 and C26 acids by Ypc1 from the
    narrower IPC profile relative to the earlier Ydc1 study. Their comparison assumes
    similar free fatty acid pools in the two strains.
  snapshot_sha256: 571f45b3f77ef5803705da5e4795fef44df5b0046294029049621b676404e79d
  support: context_only
  accessed_at: '2026-12-30T06:34:21.519316Z'
- evidence_id: ypc-competition-access
  kind: primary_source
  reference: PMID:24866405 https://pubmed.ncbi.nlm.nih.gov/24866405/
  locator: Discussion, p. 10, paragraph on detergent micelles and the ER lumen.
  summary: The authors propose that short acids may exchange more readily between
    detergent micelles or that Ypc1 may encounter more very long chains in the ER.
    They report no measurements of fatty acid concentrations in the luminal leaflet.
  snapshot_sha256: 571f45b3f77ef5803705da5e4795fef44df5b0046294029049621b676404e79d
  support: context_only
  accessed_at: '2026-12-30T06:34:21.519316Z'
- evidence_id: ypc-competition-S5a
  kind: primary_source
  reference: DOI:10.1111/1567-1364.12169 https://sonar.ch/documents/303711/files/con_sym_sm.pdf
  locator: Figure S5a, p. 5, fourth bars of the C16:0 and C16:0 OH groups.
  summary: At 30 nmol, the C16:0 OH bar lies near 1.56 and the C16:0 bar near 0.42
    on the log scale. These correspond to about 36% and 3% of control tracer incorporation.
    These visual estimates refer to the same palmitate comparison as Figure 5c.
  snapshot_sha256: 25a113a54fcc0db765027c70f4ea5aa078a672fedbb9ccdbda4ab633be205598
  support: supports
  accessed_at: '2026-12-30T06:34:21.519316Z'
- evidence_id: ypc-competition-S5b
  kind: primary_source
  reference: DOI:10.1111/1567-1364.12169 https://sonar.ch/documents/303711/files/con_sym_sm.pdf
  locator: Figure S5b, p. 5, sphingoid bases relative to phytosphingosine.
  summary: With phytosphingosine at 100%, the D-sphingosine bar is near 128%, L-sphingosine
    near 32%, and both threo-dihydrosphingosine bars below 10%. The legend describes
    a single test in duplicate.
  snapshot_sha256: 25a113a54fcc0db765027c70f4ea5aa078a672fedbb9ccdbda4ab633be205598
  support: supports
  accessed_at: '2026-12-30T06:34:21.519316Z'
- evidence_id: ipc-mannose-identity
  kind: database
  reference: UniProtKB:P38287 https://rest.uniprot.org/uniprotkb/P38287.json
  locator: Reviewed entry 175, genes[0], sequence and SGD and ComplexPortal cross-references.
  summary: The S288C CSH1 product at YBR161W has 376 residues. P38287 links to S000000365
    and CPX-1740. Its sequence has NST at 51–53 and NNS at 247–249.
  snapshot_sha256: 443665e756bdc78c25b26f9d86ad8d5b8548b08fb915f3ce1894b7fb560a47a8
  support: supports
  accessed_at: '2026-12-30T15:10:46.065824Z'
- evidence_id: ipc-mannose-enzyme
  kind: database
  reference: UniProtKB:P38287 https://rest.uniprot.org/uniprotkb/P38287.json
  locator: comments[0–1], function, catalytic activity, ChEBI cross-references and
    physiologicalReactions[0].
  summary: The entry assigns Csh1 the forward RHEA:64597 reaction. It pairs GDP-mannose
    with CHEBI:155926 and gives CHEBI:155885, GDP and a proton as products. The lipid
    terms specify a 2′R-hydroxy very-long-chain acyl group.
  snapshot_sha256: 443665e756bdc78c25b26f9d86ad8d5b8548b08fb915f3ce1894b7fb560a47a8
  support: supports
  accessed_at: '2026-12-30T15:10:46.065824Z'
- evidence_id: ipc-mannose-partners
  kind: database
  reference: UniProtKB:P38287 https://rest.uniprot.org/uniprotkb/P38287.json
  locator: comments[2] and [4], subunit and subcellular location.
  summary: The entry pairs Csh1 with Csg2 and annotates a vacuolar membrane location.
    The location of the protein does not determine the site of mannose transfer.
  snapshot_sha256: 443665e756bdc78c25b26f9d86ad8d5b8548b08fb915f3ce1894b7fb560a47a8
  support: context_only
  accessed_at: '2026-12-30T15:10:46.065824Z'
- evidence_id: ipc-mannose-surseq
  kind: database
  reference: UniProtKB:P33300 https://rest.uniprot.org/uniprotkb/P33300.json
  locator: Sequence, positions 224–226 using one-based indexing.
  summary: The reviewed 382-residue Sur1 sequence has Asn-Gly-Thr at residues 224–226.
    Gly225 completes the spacing of the glycosylation motif.
  snapshot_sha256: 65235b223db72ca0433ca8d20fbae01565e8fe6b06deb04c15dc77e60804b023
  support: supports
  accessed_at: '2026-12-30T15:10:46.065824Z'
- evidence_id: ipc-mannose-separate
  kind: primary_source
  reference: PMID:12954640 https://pubmed.ncbi.nlm.nih.gov/12954640/
  locator: Abstract, comparison in ipt1, sur2 and scs7 backgrounds and Csg2 interaction
    results.
  summary: The authors distinguish the preferences of Csg1 and Csh1 in backgrounds
    that change IPC structure or its downstream use. Csg2 interacted with each protein.
    Its loss reduced Csg1 activity and abolished Csh1 activity under the reported
    conditions.
  snapshot_sha256: fbe16ce00e3c5870444dc82b2f2c9335f11226fc5470c96144a3947c7aade916
  support: supports
  accessed_at: '2026-12-30T15:10:46.065824Z'
- evidence_id: ipc-mannose-strains
  kind: primary_source
  reference: PMID:14583628 https://repository.tudelft.nl/file/File_d2dda2ae-ae08-4a8c-a895-550f7710395e
  locator: Chapter 2, p. 28, yeast strains, and p. 33, Figure 2A.
  summary: EHY227 carries sec6-4. The deletions derived from this strain include JHY075
    (csg1), JHY088 (csh1), JHY090 (both) and JHY079 (ipt1). The intact-cell experiment
    followed labeled inositol.
  snapshot_sha256: 1b0a3ff42754122580ff3f90477c34aafbb212dfe5426befd0e308e14eac2afd
  support: supports
  accessed_at: '2026-12-30T15:10:46.065824Z'
- evidence_id: ipc-mannose-loss
  kind: primary_source
  reference: PMID:14583628 https://repository.tudelft.nl/file/File_d2dda2ae-ae08-4a8c-a895-550f7710395e
  locator: Chapter 2, pp. 31–33, Figure 2A, lanes 1–4.
  summary: Loss of Csg1 reduced the mannosylated lipids and increased IPC-C and IPC-D.
    The csh1 deletion resembled wild type in this comparison. The double deletion
    lost both MIPC and M(IP)₂C signals.
  snapshot_sha256: 1b0a3ff42754122580ff3f90477c34aafbb212dfe5426befd0e308e14eac2afd
  support: supports
  accessed_at: '2026-12-30T15:10:46.065824Z'
- evidence_id: ipc-mannose-species
  kind: primary_source
  reference: PMID:14583628 https://repository.tudelft.nl/file/File_d2dda2ae-ae08-4a8c-a895-550f7710395e
  locator: Chapter 2, p. 32, first paragraph and Figure 2A on p. 33.
  summary: The authors assign one hydroxyl on the C26 fatty acid of IPC-C and two
    on that of IPC-D. The separation does not establish the configuration of the hydroxyl
    group or the acyl chain of every product.
  snapshot_sha256: 1b0a3ff42754122580ff3f90477c34aafbb212dfe5426befd0e308e14eac2afd
  support: context_only
  accessed_at: '2026-12-30T15:10:46.065824Z'
- evidence_id: ipc-mannose-ipt
  kind: primary_source
  reference: PMID:14583628 https://repository.tudelft.nl/file/File_d2dda2ae-ae08-4a8c-a895-550f7710395e
  locator: Chapter 2, Figure 2A on p. 33, lanes 1, 4 and 5, alkaline treatment.
  summary: Loss of Ipt1 left a prominent MIPC band without the usual M(IP)₂C band.
    Loss of Csg1 and Csh1 eliminated both. These profiles distinguish the first mannose
    addition from the subsequent inositol phosphate transfer.
  snapshot_sha256: 1b0a3ff42754122580ff3f90477c34aafbb212dfe5426befd0e308e14eac2afd
  support: supports
  accessed_at: '2026-12-30T15:10:46.065824Z'
- evidence_id: ipc-mannose-donor
  kind: primary_source
  reference: PMID:14583628 https://repository.tudelft.nl/file/File_d2dda2ae-ae08-4a8c-a895-550f7710395e
  locator: Chapter 2, pp. 29–30 and 32–33, Figure 2B, lanes 1–4.
  summary: Inositol-labeled double-deletion extracts supplied IPC. Unlabeled wild-type
    extract gave labeled MIPC and M(IP)₂C with GDP-mannose. The matched donor omission
    and the double-deletion extract control lacked those product bands.
  snapshot_sha256: 1b0a3ff42754122580ff3f90477c34aafbb212dfe5426befd0e308e14eac2afd
  support: supports
  accessed_at: '2026-12-30T15:10:46.065824Z'
- evidence_id: ipc-mannose-plasmids
  kind: primary_source
  reference: PMID:14583628 https://repository.tudelft.nl/file/File_d2dda2ae-ae08-4a8c-a895-550f7710395e
  locator: Chapter 2, p. 33, Figure 2B, lanes 4–6 and legend.
  summary: Double-deletion extracts expressing multicopy CSG1 or CSH1 restored labeled
    products with GDP-mannose. Lane 5 tests CSG1 and lane 6 tests CSH1. Neither lane
    isolates a protein or selects just one IPC species.
  snapshot_sha256: 1b0a3ff42754122580ff3f90477c34aafbb212dfe5426befd0e308e14eac2afd
  support: supports
  accessed_at: '2026-12-30T15:10:46.065824Z'
- evidence_id: ipc-mannose-gradient
  kind: primary_source
  reference: PMID:14583628 https://repository.tudelft.nl/file/File_d2dda2ae-ae08-4a8c-a895-550f7710395e
  locator: Chapter 2, pp. 35–36, Figure 5A–B, antibody controls and sucrose gradient.
  summary: In the strain expressing Aur1-HA, Csg1 and Csh1 overlapped early gradient
    fractions containing Gos1 and IPC synthase activity. Kex2 activity peaked later.
    The Csh1 signal is weak compared with the multicopy control in panel A.
  snapshot_sha256: 1b0a3ff42754122580ff3f90477c34aafbb212dfe5426befd0e308e14eac2afd
  support: supports
  accessed_at: '2026-12-30T15:10:46.065824Z'
- evidence_id: ipc-mannose-spots
  kind: primary_source
  reference: PMID:14583628 https://repository.tudelft.nl/file/File_d2dda2ae-ae08-4a8c-a895-550f7710395e
  locator: Chapter 2, p. 36, Figure 6A–B, and text above Figure 6.
  summary: Csg1 staining was punctate and disappeared in the deletion control. Detecting
    Csh1 puncta required multicopy expression. Many overlapped HA-tagged Csg1. The
    authors report little overlap with the cis-Golgi marker Sed5.
  snapshot_sha256: 1b0a3ff42754122580ff3f90477c34aafbb212dfe5426befd0e308e14eac2afd
  support: supports
  accessed_at: '2026-12-30T15:10:46.065824Z'
- evidence_id: ipc-mannose-trypsin
  kind: primary_source
  reference: PMID:14583628 https://repository.tudelft.nl/file/File_d2dda2ae-ae08-4a8c-a895-550f7710395e
  locator: Chapter 2, pp. 34–35, Figure 4B–C.
  summary: Endo F shifted tagged Csg1 toward the smaller band. Trypsin left a roughly
    24 kDa HA-positive fragment without detergent. The authors proposed a luminal
    C terminus. The assay probed a C-terminal triple HA tag.
  snapshot_sha256: 1b0a3ff42754122580ff3f90477c34aafbb212dfe5426befd0e308e14eac2afd
  support: context_only
  accessed_at: '2026-12-30T15:10:46.065824Z'
- evidence_id: ipc-mannose-shgrades
  kind: primary_source
  reference: PMID:17220303 https://eprints.lib.hokudai.ac.jp/repo/huscap/all/22536/JBC282-12.pdf
  locator: Figure 4, SUY73 and SUY80. Results on manuscript pp. 6–7 and Table I.
  summary: In SUY73 the broad mannan form of Csh1-3xFLAG overlapped Golgi marker Anp1.
    The smaller high-mannose form overlapped ER marker Dpm1. In SUY80 lacking Csg2
    the high-mannose signal predominated and followed Dpm1.
  snapshot_sha256: 809910c61a7c3d3d2037720c084f5f6b02fbf56aeaae8ee718aec1045a677ff6
  support: supports
  accessed_at: '2026-12-30T15:10:46.065824Z'
- evidence_id: ipc-mannose-turnover
  kind: primary_source
  reference: PMID:17220303 https://eprints.lib.hokudai.ac.jp/repo/huscap/all/22536/JBC282-12.pdf
  locator: Figure 5A–B, SUY69, SUY96 and SUY99 versus SUY73, SUY98 and SUY100.
  summary: Removing Pep4 and Prb1 increased tagged Csh1 recovery when Csg2 was present.
    The triple deletion including CSG2 lacked the strong band. Tagged Csg1 accumulated
    in the protease mutant even without Csg2. These blots address turnover.
  snapshot_sha256: 809910c61a7c3d3d2037720c084f5f6b02fbf56aeaae8ee718aec1045a677ff6
  support: supports
  accessed_at: '2026-12-30T15:10:46.065824Z'
- evidence_id: ipc-mannose-sites
  kind: primary_source
  reference: PMID:17220303 https://eprints.lib.hokudai.ac.jp/repo/huscap/all/22536/JBC282-12.pdf
  locator: Figure 6B and legend. KA31-1A with Csg2-3xHA and His6-Myc constructs.
  summary: Changing both Asn51 and Asn247 of Csh1 to Gln removed the upper glycosylated
    forms. The single variants differed. The Csg1 N224Q comparison supported glycosylation
    at Asn224.
  snapshot_sha256: 809910c61a7c3d3d2037720c084f5f6b02fbf56aeaae8ee718aec1045a677ff6
  support: supports
  accessed_at: '2026-12-30T15:10:46.065824Z'
- evidence_id: ipc-mannose-model
  kind: primary_source
  reference: PMID:17220303 https://eprints.lib.hokudai.ac.jp/repo/huscap/all/22536/JBC282-12.pdf
  locator: Figure 6A,C and Discussion, manuscript pp. 8–9, PDF pp. 9–10.
  summary: The proposed models place both transferase domains in the lumen and the
    C termini in the cytosol. The authors note that Gly225 is missing in the earlier
    Csg1 alignment and question the single protected band. The models differ at the
    N terminus.
  snapshot_sha256: 809910c61a7c3d3d2037720c084f5f6b02fbf56aeaae8ee718aec1045a677ff6
  support: context_only
  accessed_at: '2026-12-30T15:10:46.065824Z'
- evidence_id: ipc-mannose-tagged
  kind: primary_source
  reference: PMID:17220303 https://eprints.lib.hokudai.ac.jp/repo/huscap/all/22536/JBC282-12.pdf
  locator: Figure 7A and legend, integral membrane fractions after PNGase F, Dpm1
    controls.
  summary: After calcium chloride treatment the Csg1-3xFLAG band increased more in
    SUY69 than in SUY75 lacking Csg2. The authors report little change in tagged Csh1
    or Csg2. The comparisons used separate strains.
  snapshot_sha256: 809910c61a7c3d3d2037720c084f5f6b02fbf56aeaae8ee718aec1045a677ff6
  support: supports
  accessed_at: '2026-12-30T15:10:46.065824Z'
- evidence_id: ipc-mannose-rna
  kind: primary_source
  reference: PMID:17220303 https://eprints.lib.hokudai.ac.jp/repo/huscap/all/22536/JBC282-12.pdf
  locator: Figure 7B, KA31-1A, CSG1 relative to ACT1, mean and SD of three experiments.
  summary: The CSG1 transcript signal rose about twofold at 10 mM calcium chloride
    and more than fivefold at 100 mM relative to untreated cells. The CSH1 and CSG2
    responses were smaller. This panel did not test the deletion.
  snapshot_sha256: 809910c61a7c3d3d2037720c084f5f6b02fbf56aeaae8ee718aec1045a677ff6
  support: supports
  accessed_at: '2026-12-30T15:10:46.065824Z'
- evidence_id: ipc-mannose-calcium
  kind: primary_source
  reference: PMID:17220303 https://eprints.lib.hokudai.ac.jp/repo/huscap/all/22536/JBC282-12.pdf
  locator: Figure 8, KA31-1A, both chromatograms and legend.
  summary: After calcium chloride exposure, labeling from tritiated dihydrosphingosine
    decreased in IPC-C and increased in MIPC-C and M(IP)₂C-C. The second separation
    resolved IPC-D from MIPC-A. The cells retained both mannosyltransferases.
  snapshot_sha256: 809910c61a7c3d3d2037720c084f5f6b02fbf56aeaae8ee718aec1045a677ff6
  support: supports
  accessed_at: '2026-12-30T15:10:46.065824Z'
- evidence_id: ipc-mannose-limits
  kind: primary_source
  reference: PMID:17220303 https://eprints.lib.hokudai.ac.jp/repo/huscap/all/22536/JBC282-12.pdf
  locator: Figure 8 legend and Results, manuscript pp. 7–8.
  summary: The authors compared 0, 10 and 100 mM calcium chloride before a three-hour
    labeling period. They interpreted the changes as enhanced mannosylation. The experiment
    did not directly measure mannose transfer by an isolated enzyme or hydrolysis
    of free ceramide.
  snapshot_sha256: 809910c61a7c3d3d2037720c084f5f6b02fbf56aeaae8ee718aec1045a677ff6
  support: context_only
  accessed_at: '2026-12-30T15:10:46.065824Z'
- evidence_id: ipc-mannose-assembly
  kind: database
  reference: ComplexPortal CPX-1740 https://www.ebi.ac.uk/intact/complex-ws/complex/CPX-1740
  locator: CPX-1740, species, participants, function and comparison to CPX-1739.
  summary: The S288C Csh1 and Csg2 assembly is assigned a Golgi function and lower
    activity toward IPC-B and IPC-C than the Sur1 and Csg2 assembly. The two assemblies
    differ in their transferase subunit.
  snapshot_sha256: 07c8a7c696c57c8d1f90c2433beaa3c29eaffbc62f7e72237687f554979d49b6
  support: context_only
  accessed_at: '2026-12-30T15:10:46.065824Z'
- evidence_id: ipc-mannose-distribution
  kind: primary_source
  reference: Lisman dissertation https://repository.tudelft.nl/file/File_d2dda2ae-ae08-4a8c-a895-550f7710395e#page=53
  locator: Chapter 3, pp. 47, 52–53, Figure 2A, antibodies and marker fractions.
  summary: The chapter identifies a manuscript in preparation. With untagged transferases,
    Csh1 and Csg1 signals overlap Gos1 near fractions 6–7 in wild type and the csg2
    deletion. Dpm1 peaks earlier. Panel B shows microscopy for Csg1. This limits extrapolation
    from tagged Csh1.
  snapshot_sha256: 1b0a3ff42754122580ff3f90477c34aafbb212dfe5426befd0e308e14eac2afd
  support: context_only
  accessed_at: '2026-12-30T15:10:46.065824Z'
- evidence_id: ipc-mannose-metals
  kind: primary_source
  reference: Lisman dissertation https://repository.tudelft.nl/file/File_d2dda2ae-ae08-4a8c-a895-550f7710395e#page=54
  locator: Chapter 3, p. 54, Figure 3, two enzyme extracts and the metal and donor
    comparisons.
  summary: Labeled substrate from cells lacking all three proteins gave MIPC-C and
    M(IP)₂C with wild-type or csg2 deletion extracts, GDP-mannose and manganese with
    or without calcium. Calcium alone did not suffice. The mixtures leave the binding
    protein unidentified.
  snapshot_sha256: 1b0a3ff42754122580ff3f90477c34aafbb212dfe5426befd0e308e14eac2afd
  support: context_only
  accessed_at: '2026-12-30T15:10:46.065824Z'
- evidence_id: aur1-ceramide-aur
  kind: primary_source
  reference: PMID:22166213 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=22166213&retmode=xml
  locator: Abstract, sentences 3–5, tetracycline-regulated AUR1.
  summary: Repressing AUR1 led to ceramide accumulation and lower complex sphingolipid
    levels in wild type and the SCS7 and SUR2 mutants. The abstract gives no species-specific
    lipid amounts.
  snapshot_sha256: f09da35bd4f0fffb7145814a9c0235a21a5536596c85150cd79e3033dc4bef76
  support: supports
  accessed_at: '2026-12-30T20:23:40.464645Z'
- evidence_id: aur1-ceramide-growth
  kind: primary_source
  reference: PMID:22166213 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=22166213&retmode=xml
  locator: Abstract, sentences 4–5, comparison of the two hydroxylase deletions.
  summary: Loss of SCS7 increased growth inhibition during AUR1 repression. Loss of
    SUR2 reduced it. Both mutants still accumulated ceramide. The direction of growth
    change alone cannot identify the ceramide responsible.
  snapshot_sha256: f09da35bd4f0fffb7145814a9c0235a21a5536596c85150cd79e3033dc4bef76
  support: supports
  accessed_at: '2026-12-30T20:23:40.464645Z'
- evidence_id: aur1-ceramide-lip
  kind: primary_source
  reference: PMID:22166213 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=22166213&retmode=xml
  locator: Abstract, sentences 6–7, LIP1 repression.
  summary: When the authors repressed the ceramide synthase subunit gene LIP1, deleting
    SCS7 had no effect on growth inhibition and deleting SUR2 did not suppress it.
    This comparison distinguishes the two pathway perturbations.
  snapshot_sha256: f09da35bd4f0fffb7145814a9c0235a21a5536596c85150cd79e3033dc4bef76
  support: context_only
  accessed_at: '2026-12-30T20:23:40.464645Z'
- evidence_id: aur1-ceramide-promoter
  kind: primary_source
  reference: PMID:26432633 https://doi.org/10.1128/EC.00117-15
  locator: Results, p. 1205, opening paragraph and last paragraph above the Figure
    2 legend.
  summary: The investigators placed AUR1 under a doxycycline-repressible promoter.
    They report that incorporation of labeled inositol into IPC fell by over 90% after
    eight hours at 10 µg/ml doxycycline. The underlying data were not shown.
  snapshot_sha256: 63d03f213021f48e233ef4ca8494e8c4eee5903406facae075ff5c6c844e5c69
  support: supports
  accessed_at: '2026-12-30T20:23:40.464645Z'
- evidence_id: aur1-ceramide-strain
  kind: primary_source
  reference: DOI:10.1128/EC.00117-15 https://www.ebi.ac.uk/biostudies/files/S-EPMC4664882/EC.00117-15_zek999094496so1.pdf
  locator: Tables S1 and S2, FBY5318, FBY5332, FBY5333, pNP302 and pYPC1-URA3.
  summary: FBY5332 and FBY5333 derive from the same tetO2-AUR1 strain, FBY5318. The
    ADH1 construct pNP302 expresses cytosolic GFP. In pYPC1-URA3, YPC1 replaces GFP.
  snapshot_sha256: 4ecb126716c05c42a950db4286ba28da1d99af7e8e91298235e72f1be9648ae4
  support: supports
  accessed_at: '2026-12-30T20:23:40.464645Z'
- evidence_id: aur1-ceramide-pulse
  kind: primary_source
  reference: DOI:10.1128/EC.00117-15 https://www.ebi.ac.uk/biostudies/files/S-EPMC4664882/EC.00117-15_zek999094496so1.pdf
  locator: Figure S2 legend, p. 8, pretreatments and pulse.
  summary: The authors used a one-hour pretreatment with 3 µg/ml aureobasidin A or
    eight hours with 10 µg/ml doxycycline. They then labeled the cells with carbon-14
    serine for 160 minutes under the same conditions. A third group received neither
    treatment.
  snapshot_sha256: 4ecb126716c05c42a950db4286ba28da1d99af7e8e91298235e72f1be9648ae4
  support: supports
  accessed_at: '2026-12-30T20:23:40.464645Z'
- evidence_id: aur1-ceramide-denominator
  kind: primary_source
  reference: DOI:10.1128/EC.00117-15 https://www.ebi.ac.uk/biostudies/files/S-EPMC4664882/EC.00117-15_zek999094496so1.pdf
  locator: Figure S2A and B, p. 8, MMA pairs and quantification.
  summary: The authors compared paired mock and monomethylamine treatments and quantified
    bands relative to all labeled lipids in the corresponding non-deacylated sample.
    The plot shows one of three experiments. It gives relative labeling rather than
    absolute cellular amounts.
  snapshot_sha256: 4ecb126716c05c42a950db4286ba28da1d99af7e8e91298235e72f1be9648ae4
  support: supports
  accessed_at: '2026-12-30T20:23:40.464645Z'
- evidence_id: aur1-ceramide-bands
  kind: primary_source
  reference: DOI:10.1128/EC.00117-15 https://www.ebi.ac.uk/biostudies/files/S-EPMC4664882/EC.00117-15_zek999094496so1.pdf
  locator: Figure S2A, p. 8, lanes 1–12 and legend on mobility.
  summary: Assignment of the bands relied on comparison with sur2, scs7 and double
    mutant lipids. Those comparison lanes are not shown. The bands cannot determine
    acyl stereochemistry or identify an enzyme that released a particular fatty acid.
  snapshot_sha256: 4ecb126716c05c42a950db4286ba28da1d99af7e8e91298235e72f1be9648ae4
  support: context_only
  accessed_at: '2026-12-30T20:23:40.464645Z'
- evidence_id: aur1-ceramide-red
  kind: primary_source
  reference: DOI:10.1128/EC.00117-15 https://www.ebi.ac.uk/biostudies/files/S-EPMC4664882/EC.00117-15_zek999094496so1.pdf
  locator: Figure S2B, p. 8, pink PHS-C26OH bars read against the 0–18% axis.
  summary: With the GFP control and extra YPC1 respectively, the band assigned to
    hydroxylated C26 phytoceramide accounted for approximately 4.6% and 1.4% of labeled
    lipids without treatment, 10% and 5.6% with aureobasidin A, and 8.7% and 4.2%
    with doxycycline.
  snapshot_sha256: 4ecb126716c05c42a950db4286ba28da1d99af7e8e91298235e72f1be9648ae4
  support: supports
  accessed_at: '2026-12-30T20:23:40.464645Z'
- evidence_id: aur1-ceramide-blue
  kind: primary_source
  reference: DOI:10.1128/EC.00117-15 https://www.ebi.ac.uk/biostudies/files/S-EPMC4664882/EC.00117-15_zek999094496so1.pdf
  locator: Figure S2B, p. 8, blue PHS-C26 bars across the same six samples.
  summary: The band assigned to nonhydroxylated C26 phytoceramide rose from near 1%
    in the untreated control to about 16% with aureobasidin A and about 8% with doxycycline.
    With extra YPC1, the corresponding treated values were about 8% and 9%.
  snapshot_sha256: 4ecb126716c05c42a950db4286ba28da1d99af7e8e91298235e72f1be9648ae4
  support: supports
  accessed_at: '2026-12-30T20:23:40.464645Z'
- evidence_id: aur1-ceramide-growthmode
  kind: primary_source
  reference: PMID:26432633 https://doi.org/10.1128/EC.00117-15
  locator: Figure 3A–B, p. 1206, glucose and galactose rows, and Results, p. 1205.
  summary: YPC1 overexpression improved growth during transcriptional repression of
    AUR1. The authors report that it usually worsened growth with aureobasidin A.
    The serial dilution tests used both constitutive and inducible expression and
    separate drug concentrations from the labeling assay.
  snapshot_sha256: 63d03f213021f48e233ef4ca8494e8c4eee5903406facae075ff5c6c844e5c69
  support: context_only
  accessed_at: '2026-12-30T20:23:40.464645Z'
- evidence_id: aur1-ceramide-inactive
  kind: primary_source
  reference: PMID:26432633 https://doi.org/10.1128/EC.00117-15
  locator: Figure 4A–B, p. 1207, galactose rows and anti-HA blot.
  summary: Both inactive variants were visible on the immunoblot after induction.
    Neither gave the growth response of wild-type Ypc1 on galactose with doxycycline
    or aureobasidin A. This control tests growth under induction. The lipid labeling
    experiment used a different promoter.
  snapshot_sha256: 63d03f213021f48e233ef4ca8494e8c4eee5903406facae075ff5c6c844e5c69
  support: context_only
  accessed_at: '2026-12-30T20:23:40.464645Z'
- evidence_id: aur1-ceramide-other
  kind: primary_source
  reference: PMID:26432633 https://doi.org/10.1128/EC.00117-15
  locator: Figure 4C and legend, p. 1207, and Results, p. 1206.
  summary: Australifungin and myriocin each improved growth of tetAUR1 cells with
    doxycycline and worsened growth with aureobasidin A. The authors compared each
    drug pair with its individual treatments. These spot tests provide no rates of
    ceramide hydrolysis.
  snapshot_sha256: 63d03f213021f48e233ef4ca8494e8c4eee5903406facae075ff5c6c844e5c69
  support: context_only
  accessed_at: '2026-12-30T20:23:40.464645Z'
- evidence_id: aur1-ceramide-free
  kind: primary_source
  reference: PMID:26432633 https://doi.org/10.1128/EC.00117-15
  locator: Figure 2B, p. 1205, and accompanying Results on hydroxylated fatty acids.
  summary: Free monohydroxylated C26 fatty acid was more abundant in the YPC1 overexpression
    comparison with aureobasidin A. The mass spectrometry experiment used a four-hour
    treatment and different comparators from the serine pulse. The two measurements
    cannot be paired as substrate consumption and product formation.
  snapshot_sha256: 63d03f213021f48e233ef4ca8494e8c4eee5903406facae075ff5c6c844e5c69
  support: context_only
  accessed_at: '2026-12-30T20:23:40.464645Z'
- evidence_id: aur1-ceramide-epmc-abstract
  kind: database
  reference: EuropePMC https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A22166213+AND+SRC%3AMED&resultType=core&format=json
  locator: MED 22166213, abstract and DOI.
  summary: The Europe PMC text and PubMed abstract agree, including the different
    effects of SCS7 and SUR2 loss. These are two records of the same article. Only
    the abstract was used for this study.
  snapshot_sha256: c70b86bbb15e7e5e5e6c49c37cc891f98fe90be660e37718fffd01190d50650e
  support: context_only
  accessed_at: '2026-12-30T20:23:40.464645Z'
- evidence_id: aur1-ceramide-aur1-s2
  kind: primary_source
  reference: DOI:10.1128/EC.00117-15 https://doi.org/10.1128/EC.00117-15
  locator: Supplement p. 8, Figure S2B, plot scale and six pairs of bars.
  summary: Reading bar heights between the 0% and 18% grid lines gave about 8.2% and
    8.7% for PHS-C26 with doxycycline and 8.7% and 4.2% for PHS-C26OH. The plot gives
    no replicate dispersion or absolute amounts.
  snapshot_sha256: 51e89143b821622b895b1a36af95afd6faea7b3f642e0475aa8afe53ca5c92b4
  support: context_only
  accessed_at: '2026-12-30T20:23:40.464645Z'
- evidence_id: aur1-ceramide-aur1-fig3
  kind: primary_source
  reference: PMID:26432633 https://doi.org/10.1128/EC.00117-15
  locator: Printed p. 1205, Figure 2B and legend.
  summary: The free acid panel compares BY4742 and tetAUR1.YPC1. It does not show
    the FBY5332 GFP comparator used in Figure S2. The mass spectrometry panel reports
    mole percent of monitored species.
  snapshot_sha256: 911c39da28dc510798773ef48cedd86eecab6480eec8c9238bca2d57563b8d89
  support: context_only
  accessed_at: '2026-12-30T20:23:40.464645Z'
- evidence_id: aur1-ceramide-aur1-fig4
  kind: primary_source
  reference: PMID:26432633 https://doi.org/10.1128/EC.00117-15
  locator: Printed p. 1206, Figure 3A and B.
  summary: The glucose and galactose dilution series distinguish constitutive from
    inducible expression. On doxycycline the constitutive YPC1 strain grew farther
    along the dilution series. The pattern differed on aureobasidin A.
  snapshot_sha256: b2b21b81b18acf8688ead5d32b1560db6a740e607e0f35d0809382edaabfaf67
  support: context_only
  accessed_at: '2026-12-30T20:23:40.464645Z'
- evidence_id: aur1-ceramide-aur1-fig5
  kind: primary_source
  reference: PMID:26432633 https://doi.org/10.1128/EC.00117-15
  locator: Printed p. 1207, Figure 4A–C.
  summary: Wild-type and altered Ypc1 were detectable on galactose. The inactive variants
    lacked the growth response of the wild type. The australifungin and myriocin comparisons
    used separate media and drug conditions.
  snapshot_sha256: 4678b47b3120e9df37e56f374a9b4cac36acc5e55694a5aa003f9f166c8a851a
  support: context_only
  accessed_at: '2026-12-30T20:23:40.464645Z'
- evidence_id: mpo1-acids-gene
  kind: authority
  reference: UniProtKB:P25338 https://rest.uniprot.org/uniprotkb/P25338.json
  locator: 'UniProtKB P25338, #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/18
    and #/sequence/length.'
  summary: The reviewed S288C record identifies the 174-residue Mpo1 protein at YGL010W
    and links it to SGD S000002978. The mapping identifies the reference protein without
    assigning that exact sequence to every expression construct.
  accessed_at: '2026-12-31T02:41:30.470185Z'
  snapshot_sha256: ae69ffcdfec20a3edf0e67bb9d562bd03794b7bd586fbd31a7939328927f062c
  support: supports
- evidence_id: mpo1-acids-oxidase
  kind: authority
  reference: UniProtKB:P25338 https://rest.uniprot.org/uniprotkb/P25338.json
  locator: 'UniProtKB P25338, #/comments/0 and #/comments/1.'
  summary: UniProt assigns iron-dependent 2-hydroxy fatty acid α-oxidation to Mpo1
    and gives RHEA:62405 as the physiological direction of RHEA:62404. The specific
    substrate in that annotation has 16 carbons and the R configuration.
  accessed_at: '2026-12-31T02:41:30.470185Z'
  snapshot_sha256: ae69ffcdfec20a3edf0e67bb9d562bd03794b7bd586fbd31a7939328927f062c
  support: supports
- evidence_id: mpo1-acids-iron
  kind: authority
  reference: UniProtKB:P25338 https://rest.uniprot.org/uniprotkb/P25338.json
  locator: 'UniProtKB P25338, #/comments/2/cofactors/0.'
  summary: The curated cofactor is ferrous iron, CHEBI:29033. This annotation does
    not specify the occupancy of a purified preparation.
  accessed_at: '2026-12-31T02:41:30.470185Z'
  snapshot_sha256: ae69ffcdfec20a3edf0e67bb9d562bd03794b7bd586fbd31a7939328927f062c
  support: supports
- evidence_id: mpo1-acids-membrane
  kind: authority
  reference: UniProtKB:P25338 https://rest.uniprot.org/uniprotkb/P25338.json
  locator: 'UniProtKB P25338, #/comments/4/subcellularLocations/0.'
  summary: The reviewed entry assigns Mpo1 to the endoplasmic reticulum membrane and
    describes a multipass protein.
  accessed_at: '2026-12-31T02:41:30.470185Z'
  snapshot_sha256: ae69ffcdfec20a3edf0e67bb9d562bd03794b7bd586fbd31a7939328927f062c
  support: supports
- evidence_id: mpo1-acids-purified
  kind: primary_source
  reference: PMID:30530523 https://pubmed.ncbi.nlm.nih.gov/30530523/
  locator: Abstract, purified enzyme and oxygen requirement.
  summary: In the presence of ferrous iron, purified yeast Mpo1 converted free 2-hydroxypalmitic
    acid to a C15:0 acid. The authors report that oxygen was required. The abstract
    does not compare enantiomers.
  accessed_at: '2026-12-31T02:41:30.470185Z'
  snapshot_sha256: 6f6c3a8d10cbb1a0ad615c0969ba1c724da283cb3eefa040b7fefaadbc584fc8
  support: supports
- evidence_id: mpo1-acids-rescue
  kind: primary_source
  reference: PMID:30530523 https://pubmed.ncbi.nlm.nih.gov/30530523/
  locator: Abstract, fractionation and iron add-back.
  summary: The membrane fraction containing Mpo1 initially required a soluble fraction
    for C16 substrate conversion. Ferrous iron removed that requirement. This experiment
    did not assign the number of iron atoms per enzyme.
  accessed_at: '2026-12-31T02:41:30.470185Z'
  snapshot_sha256: 6f6c3a8d10cbb1a0ad615c0969ba1c724da283cb3eefa040b7fefaadbc584fc8
  support: supports
- evidence_id: mpo1-acids-reporter
  kind: primary_source
  reference: PMID:32350077 https://eprints.lib.hokudai.ac.jp/repo/huscap/all/82334/WoS_94973_Kihara.pdf
  locator: Figure 1A–C and Results on membrane topology.
  summary: In yeast strain 4378 lacking MPO1, only the reporter inserted after Leu69
    among six tested 3×FLAG-Mpo1 constructs gave a mobility shift reversible with
    endoglycosidase H. This supports luminal exposure at the insertion site. The two
    membrane spans are a model.
  accessed_at: '2026-12-31T02:41:30.470185Z'
  snapshot_sha256: 6deb882d27a6af75b9520cf4cfcadb315faaff97d88526669d4bab7eabdff736
  support: supports
- evidence_id: mpo1-acids-image
  kind: primary_source
  reference: PMID:32350077 https://eprints.lib.hokudai.ac.jp/repo/huscap/all/82334/WoS_94973_Kihara.pdf
  locator: Figure 5, p. 1110, and Results on the localization of the alanine mutants.
  summary: The authors observed the cortical and perinuclear pattern characteristic
    of yeast ER with wild-type EGFP-Mpo1 from pNK47 in strain 4378. The six alanine
    variants retained this pattern. The vector control expressed EGFP alone.
  accessed_at: '2026-12-31T02:41:30.470185Z'
  snapshot_sha256: 6deb882d27a6af75b9520cf4cfcadb315faaff97d88526669d4bab7eabdff736
  support: supports
- evidence_id: mpo1-acids-memassay
  kind: primary_source
  reference: PMID:32350077 https://eprints.lib.hokudai.ac.jp/repo/huscap/all/82334/WoS_94973_Kihara.pdf
  locator: Figure 6A, p. 1111, membrane assay with the C16 substrate.
  summary: Membranes from strain 4378 expressing 3×FLAG-Mpo1 from pNK46 gave more
    C15:0 acid than the vector control with free 2-hydroxy C16:0 acid and ferrous
    iron. The authors quantified the AMPP derivative by LC/MS/MS. The comparison used
    three independent experiments.
  accessed_at: '2026-12-31T02:41:30.470185Z'
  snapshot_sha256: 6deb882d27a6af75b9520cf4cfcadb315faaff97d88526669d4bab7eabdff736
  support: supports
- evidence_id: mpo1-acids-long
  kind: primary_source
  reference: PMID:32350077 https://eprints.lib.hokudai.ac.jp/repo/huscap/all/82334/WoS_94973_Kihara.pdf
  locator: Figure 8D, p. 1112, and Results on very long chain substrates.
  summary: In a wheat germ system with phosphatidylcholine liposomes, 3×FLAG-Mpo1
    gave more C23:0 acid from free 2-hydroxy C24:0 acid than the vector control. The
    authors quantified the AMPP derivative by LC/MS/MS in three independent experiments.
    The substrate was already free of ceramide.
  accessed_at: '2026-12-31T02:41:30.470185Z'
  snapshot_sha256: 6deb882d27a6af75b9520cf4cfcadb315faaff97d88526669d4bab7eabdff736
  support: supports
- evidence_id: mpo1-acids-dose
  kind: primary_source
  reference: PMID:32350077 https://eprints.lib.hokudai.ac.jp/repo/huscap/all/82334/WoS_94973_Kihara.pdf
  locator: Methods on proteoliposomes, p. 1106, and Figure 8D legend, p. 1112.
  summary: The methods give 200 µM ferrous chloride for the proteoliposome assay.
    The Figure 8D legend gives 1 mM ferrous iron. Both specify ferrous iron, but the
    text leaves the concentration for this comparison uncertain.
  accessed_at: '2026-12-31T02:41:30.470185Z'
  snapshot_sha256: 6deb882d27a6af75b9520cf4cfcadb315faaff97d88526669d4bab7eabdff736
  support: context_only
- evidence_id: mpo1-acids-pools
  kind: primary_source
  reference: PMID:32350077 https://eprints.lib.hokudai.ac.jp/repo/huscap/all/82334/WoS_94973_Kihara.pdf
  locator: Figure 8A and B, p. 1112, and Results on very long chain substrates, p.
    1110.
  summary: BY4741 and its mpo1 deletion derivative 4378 had similar amounts of the
    phytoceramide assigned a 2-hydroxy C26:0 acyl chain. The authors report about
    38-fold less of the species labeled 2-hydroxy C25:0 in the mutant. The comparison
    measures pools without tracing precursor into product.
  accessed_at: '2026-12-31T02:41:30.470185Z'
  snapshot_sha256: 6deb882d27a6af75b9520cf4cfcadb315faaff97d88526669d4bab7eabdff736
  support: supports
- evidence_id: mpo1-acids-labels
  kind: primary_source
  reference: PMID:32350077 https://eprints.lib.hokudai.ac.jp/repo/huscap/all/82334/WoS_94973_Kihara.pdf
  locator: LC/MS/MS methods, p. 1106, compared with Figure 8A and B, p. 1112.
  summary: The methods label both 666.3/684.3 and 680.3/698.3 precursor pairs as hydroxy
    C24:0 phytoceramide and give 694.3/712.3 for C26:0. All use the 300.2 fragment.
    The 14-unit spacing fits the intervening C25 chain shown in panel B but cannot
    independently establish the assignment or stereochemistry.
  accessed_at: '2026-12-31T02:41:30.470185Z'
  snapshot_sha256: 6deb882d27a6af75b9520cf4cfcadb315faaff97d88526669d4bab7eabdff736
  support: context_only
- evidence_id: mpo1-acids-cycle
  kind: primary_source
  reference: PMID:32350077 https://eprints.lib.hokudai.ac.jp/repo/huscap/all/82334/WoS_94973_Kihara.pdf
  locator: Figure 8C and E, p. 1112, proposed routes.
  summary: The model places Ypc1 or Ydc1 before Mpo1. Free 2-hydroxy C26 acid would
    yield C25 acid. Activation, incorporation into ceramide and hydroxylation by Scs7
    would precede the proposed hydroxy C25 lipid. The C16 acid in panel E comes from
    metabolism of the sphingoid base, a separate source.
  accessed_at: '2026-12-31T02:41:30.470185Z'
  snapshot_sha256: 6deb882d27a6af75b9520cf4cfcadb315faaff97d88526669d4bab7eabdff736
  support: context_only
- evidence_id: mpo1-acids-chem
  kind: authority
  reference: CHEBI:75927 https://www.ebi.ac.uk/chebi/CHEBI:75927
  locator: ChEBI 255, formulas and charges for CHEBI:76177, CHEBI:28868, CHEBI:75927
    and CHEBI:78795.
  summary: The class pair has formulas C2H2O3R and CO2R with the same variable chain.
    The C16 and C15 ions have formulas C16H31O3 and C15H29O2. Each carries charge
    −1. These formulas balance both equations with one dioxygen, one carbon dioxide
    and one water.
  accessed_at: '2026-12-31T02:41:30.470185Z'
  snapshot_sha256: 00e5fe005c61ee451c31744cf1702fa4d7bcf822fc39e07b85e600e87533f6a7
  support: supports
- evidence_id: mpo1-acids-familyin
  kind: authority
  reference: RHEA:62421 https://www.rhea-db.org/rhea/62421
  locator: RHEA:62421, rh:substrates and rh:contains1 on the substrate side of RHEA:62420.
  summary: The approved forward reaction consumes one CHEBI:76177 and one dioxygen
    (CHEBI:15379). The R configuration is part of the class definition.
  accessed_at: '2026-12-31T02:41:30.470185Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: mpo1-acids-familyout
  kind: authority
  reference: RHEA:62421 https://www.rhea-db.org/rhea/62421
  locator: RHEA:62421, rh:products and rh:contains1 on the product side of RHEA:62420.
  summary: The approved forward reaction yields one CHEBI:28868, one carbon dioxide
    (CHEBI:16526) and one water (CHEBI:15377). These are formal products of the equation.
  accessed_at: '2026-12-31T02:41:30.470185Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: mpo1-acids-c16in
  kind: authority
  reference: RHEA:62405 https://www.rhea-db.org/rhea/62405
  locator: RHEA:62405, rh:substrates and rh:contains1 on the substrate side of RHEA:62404.
  summary: The approved forward reaction consumes one CHEBI:75927 and one dioxygen
    (CHEBI:15379). The definition specifies the R enantiomer of the C16 substrate.
  accessed_at: '2026-12-31T02:41:30.470185Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: mpo1-acids-c16out
  kind: authority
  reference: RHEA:62405 https://www.rhea-db.org/rhea/62405
  locator: RHEA:62405, rh:products and rh:contains1 on the product side of RHEA:62404.
  summary: The approved forward reaction yields one CHEBI:78795, one carbon dioxide
    (CHEBI:16526) and one water (CHEBI:15377). These are formal products of the equation.
  accessed_at: '2026-12-31T02:41:30.470185Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: residual-ipc-short
  kind: authority
  reference: CHEBI:57817 https://www.ebi.ac.uk/chebi/CHEBI:57817
  locator: ChEBI 255, CHEBI:57817 definition, formula, charge and structure.
  summary: The sphinganine cation has 18 carbons and one positive charge on the protonated
    amino group. It represents the C18 base in the comparison.
  accessed_at: '2026-12-31T10:52:19.077450Z'
  snapshot_sha256: a98454f64439f858f93abb8ae6715130e11dca02724f6901e2579fd32d210148
  support: supports
- evidence_id: residual-ipc-long
  kind: authority
  reference: CHEBI:64887 https://www.ebi.ac.uk/chebi/CHEBI:64887
  locator: ChEBI 255, CHEBI:64887 and CHEBI:64905, labels, structures, formula and
    charge.
  summary: C20 sphinganine(1+) has formula C20H44NO2 and charge +1. Its amino group
    is protonated. The neutral base has the same carbon skeleton and configuration.
    The two cations compared here differ by C2H4.
  accessed_at: '2026-12-31T10:52:19.077450Z'
  snapshot_sha256: aaf04459b5f7d8cde1bac9b865740f87ddcb7c9482148be9bf35eba552c889d5
  support: supports
- evidence_id: residual-ipc-ipc
  kind: authority
  reference: CHEBI:60245 https://www.ebi.ac.uk/chebi/backend/api/public/compound/60245/
  locator: ChEBI 60245, definition and generic structure.
  summary: IPC contains ceramide joined to inositol through a phosphodiester. Both
    the base and the fatty acyl chain can vary. A phosphoinositol derivative of a
    free base lacks the ceramide moiety.
  accessed_at: '2026-12-31T10:52:19.077450Z'
  snapshot_sha256: d8ac2a71919c2bef24a8b792fdfefced85002be676fbb905b32ea71c53e07bdf
  support: supports
- evidence_id: residual-ipc-strain
  kind: primary_source
  reference: DOI:10.1074/jbc.M110.176875 https://ars.els-cdn.com/content/image/1-s2.0-S0021925820520504-mmc1.zip
  locator: Supplementary PDF, Table SI, pp. 6–7, FBY958, FBY958-Lnew, FBY2220 and
    BY4742. Table SII, p. 8, pBF212.
  summary: W303.4Δ (FBY958) and W4Δ.SLC1-1 (FBY2220) derive from W303-1A and lack
    LAC1, LAG1, YDC1 and YPC1. FBY2220 also carries SLC1-1 on centromeric pBF212.
    The table lists FBY958-Lnew separately. BY4742 is a different background.
  accessed_at: '2026-12-31T10:52:19.077450Z'
  snapshot_sha256: 63fcf8776a4572bfb12ab52b52ecb36c24eca7bbd0c5c4c30c83380d9a4e93a9
  support: supports
- evidence_id: residual-ipc-stock
  kind: primary_source
  reference: DOI:10.1074/jbc.M110.176875 https://ars.els-cdn.com/content/image/1-s2.0-S0021925820520504-mmc1.zip
  locator: Supplementary PDF, p. 1, Origin of materials.
  summary: The authors purchased dihydrosphingosine from Avanti Polar. They give no
    catalog number or analysis of stereochemical purity here. The graph uses the conventional
    protonated sphinganine structures for the two chain lengths.
  accessed_at: '2026-12-31T10:52:19.077450Z'
  snapshot_sha256: 63fcf8776a4572bfb12ab52b52ecb36c24eca7bbd0c5c4c30c83380d9a4e93a9
  support: supports
- evidence_id: residual-ipc-compare
  kind: primary_source
  reference: PMID:21173150 https://pmc.ncbi.nlm.nih.gov/articles/PMC3057787/
  locator: Figure 7A and legend, W303.4Δ and W4Δ.SLC1-1, paired myriocin conditions.
  summary: The authors compared C18 and C20 dihydrosphingosine (DHS) in the presence
    of myriocin. They harvested cells after 24 hours and measured IPC by LC-ESI-MS
    with equal cell density equivalents. The untreated profiles also appear in Figure
    6.
  accessed_at: '2026-12-31T10:52:19.077450Z'
  snapshot_sha256: d54c71a83227f73a051725ecb4bde70e0eee17ad7eb684d53b532c8006af0691
  support: supports
- evidence_id: residual-ipc-shortsignal
  kind: primary_source
  reference: PMID:21173150 https://pmc.ncbi.nlm.nih.gov/articles/PMC3057787/
  locator: Figure 7A, second and fifth groups, and Results on exogenous long-chain
    bases.
  summary: With myriocin and DHS18, IPC44 species predominated in both four-deletion
    strains. The IPC44-3 signal exceeded the corresponding signal with DHS20. The
    numbers describe total carbons and hydroxyl groups in the ceramide moiety.
  accessed_at: '2026-12-31T10:52:19.077450Z'
  snapshot_sha256: d54c71a83227f73a051725ecb4bde70e0eee17ad7eb684d53b532c8006af0691
  support: supports
- evidence_id: residual-ipc-longsignal
  kind: primary_source
  reference: PMID:21173150 https://pmc.ncbi.nlm.nih.gov/articles/PMC3057787/
  locator: Figure 7A, third and sixth groups, and Results on exogenous long-chain
    bases.
  summary: With myriocin and DHS20, IPC46 species predominated in both strains. IPC46-4
    increased relative to the DHS18 condition. The authors interpret the two-carbon
    shift as consistent with a C26 fatty acid paired with either supplied base.
  accessed_at: '2026-12-31T10:52:19.077450Z'
  snapshot_sha256: d54c71a83227f73a051725ecb4bde70e0eee17ad7eb684d53b532c8006af0691
  support: supports
- evidence_id: residual-ipc-origin
  kind: primary_source
  reference: PMID:21173150 https://pmc.ncbi.nlm.nih.gov/articles/PMC3057787/
  locator: Figure 7A and Results, discussion of IPC-5 and of possible lipid uptake
    after Figure 7.
  summary: The text questions formation of five-hydroxyl IPC from supplied bases.
    A small IPC44-5 signal remains in the W4Δ.SLC1-1 DHS18 group. The experiment used
    unlabeled bases and cannot establish the origin of every product. The authors
    also consider lipid uptake from the medium.
  accessed_at: '2026-12-31T10:52:19.077450Z'
  snapshot_sha256: d54c71a83227f73a051725ecb4bde70e0eee17ad7eb684d53b532c8006af0691
  support: supports
- evidence_id: residual-ipc-lyso
  kind: primary_source
  reference: PMID:21173150 https://pmc.ncbi.nlm.nih.gov/articles/PMC3057787/
  locator: Figures 5A–B and 7B, W303.4Δ, and Results on the identity of lipid a.
  summary: The authors assign ions at m/z 558.6 and 586.6 to lyso-IPC with C18 and
    C20 phytosphingosine. Fragmentation of 558.6 yielded ions at 240.9 and 223.0.
    Figure 7B reports these nonacylated lipids separately from IPC in panel A.
  accessed_at: '2026-12-31T10:52:19.077450Z'
  snapshot_sha256: d54c71a83227f73a051725ecb4bde70e0eee17ad7eb684d53b532c8006af0691
  support: supports
- evidence_id: residual-ipc-ratio
  kind: primary_source
  reference: PMID:21173150 https://pmc.ncbi.nlm.nih.gov/articles/PMC3057787/
  locator: Figure 6A–B and legend, IPC and phosphatidylinositol (PI) ion intensities.
  summary: The authors normalized the summed IPC signal to summed PI in each sample,
    then to BY4742. They report 1.3–1.4% of the reference ratio in the two mutants.
    Panel B instead gives the contribution of each IPC species to total IPC within
    a strain.
  accessed_at: '2026-12-31T10:52:19.077450Z'
  snapshot_sha256: d54c71a83227f73a051725ecb4bde70e0eee17ad7eb684d53b532c8006af0691
  support: supports
- evidence_id: residual-ipc-sums
  kind: primary_source
  reference: DOI:10.1074/jbc.M110.176875 https://ars.els-cdn.com/content/image/1-s2.0-S0021925820520504-mmc1.zip
  locator: Supplemental Table IV, Sheet1, C5:E30, C32:E32, C35:E40 and C42:E42.
  summary: Summing the listed IPC intensities gives 10,135,212.1 for BY4742, 274,846.6
    for FBY958 and 216,495.4 for FBY2220. These correspond to 2.712% and 2.136% of
    the BY4742 signal for the mutants. Molar fractions cannot be inferred from these
    instrument responses.
  accessed_at: '2026-12-31T10:52:19.077450Z'
  snapshot_sha256: 63fcf8776a4572bfb12ab52b52ecb36c24eca7bbd0c5c4c30c83380d9a4e93a9
  support: supports
- evidence_id: residual-ipc-norm
  kind: primary_source
  reference: DOI:10.1074/jbc.M110.176875 https://ars.els-cdn.com/content/image/1-s2.0-S0021925820520504-mmc1.zip
  locator: Supplemental Table IV, Sheet1, rows 32 and 42, columns C–E. Recalculation
    of Figure 6A.
  summary: Dividing each IPC sum by its own PI sum and expressing the result relative
    to BY4742 gives 1.336% for FBY958 and 1.391% for FBY2220. Both mutants have higher
    PI intensity than BY4742. The ratios do not measure reaction rates.
  accessed_at: '2026-12-31T10:52:19.077450Z'
  snapshot_sha256: 63fcf8776a4572bfb12ab52b52ecb36c24eca7bbd0c5c4c30c83380d9a4e93a9
  support: supports
- evidence_id: residual-ipc-mass
  kind: primary_source
  reference: DOI:10.1074/jbc.M110.176875 https://ars.els-cdn.com/content/image/1-s2.0-S0021925820520504-mmc1.zip
  locator: Supplemental Table IV, Sheet1, A35:B40, mass spacing within the two hydroxyl
    series.
  summary: The sheet pairs IPC44-5 with 964.722156 and IPC46-3 with 968.680583. Two
    within-series gaps are about 12.04 mass units. The other two are near 15.99. Interchanging
    the two mass entries would restore the spacing. The sheet cannot establish which
    entries to change. The sums use all six rows as printed.
  accessed_at: '2026-12-31T10:52:19.077450Z'
  snapshot_sha256: 63fcf8776a4572bfb12ab52b52ecb36c24eca7bbd0c5c4c30c83380d9a4e93a9
  support: supports
- evidence_id: residual-ipc-label
  kind: primary_source
  reference: DOI:10.1074/jbc.M110.176875 https://ars.els-cdn.com/content/image/1-s2.0-S0021925820520504-mmc1.zip
  locator: Supplementary PDF, Table SV, p. 10, W303 and W4Δ.SLC1-1 rows and footnotes.
  summary: After labeling with tritiated inositol, combined IPC and MIPC accounted
    for 0.86% and 0.75% of label in the initial lipid extract in two W4Δ.SLC1-1 experiments.
    The W303 row gives 26.91%. The table separates abnormal base-resistant lipids
    and pools IPC with MIPC.
  accessed_at: '2026-12-31T10:52:19.077450Z'
  snapshot_sha256: 63fcf8776a4572bfb12ab52b52ecb36c24eca7bbd0c5c4c30c83380d9a4e93a9
  support: supports
- evidence_id: residual-ipc-conflict
  kind: primary_source
  reference: DOI:10.1074/jbc.M110.176875 https://ars.els-cdn.com/content/image/1-s2.0-S0021925820520504-mmc1.zip
  locator: Supplementary PDF, calculation on p. 2 compared with Table SV, p. 10.
  summary: The calculation gives 0.91–1.1% for W4Δ.SLC1-1, which differs from its
    two table entries. The pooled 1.04% mean covers several four-deletion strains.
    Neither summary gives a separate MIPC fraction for W4Δ.SLC1-1.
  accessed_at: '2026-12-31T10:52:19.077450Z'
  snapshot_sha256: 63fcf8776a4572bfb12ab52b52ecb36c24eca7bbd0c5c4c30c83380d9a4e93a9
  support: supports
- evidence_id: residual-ipc-drug
  kind: primary_source
  reference: PMID:21173150 https://pmc.ncbi.nlm.nih.gov/articles/PMC3057787/
  locator: Figure 4B, lanes 9–14 and legend, W4Δ.SLC1-1.
  summary: Aureobasidin A sharply reduced labeling of the base-resistant bands, including
    the abnormal lipid. The control and drug extracts contained 8.1 and 3.3 µCi of
    free lipid label, respectively. Residual PI in lanes 12 and 14 indicates incomplete
    hydrolysis. Band intensity alone cannot give an IPC-specific inhibition fraction.
  accessed_at: '2026-12-31T10:52:19.077450Z'
  snapshot_sha256: d54c71a83227f73a051725ecb4bde70e0eee17ad7eb684d53b532c8006af0691
  support: supports
- evidence_id: residual-ipc-four
  kind: primary_source
  reference: DOI:10.1074/jbc.M110.176875 https://ars.els-cdn.com/content/image/1-s2.0-S0021925820520504-mmc1.zip
  locator: Supplemental Table IV, Sheet1, B36:E36 and B39:E39, IPC44-4 and IPC46-4.
  summary: FBY958 and FBY2220 have nonzero signals for both four-hydroxyl entries.
    These sums give neither the position nor the configuration of an individual hydroxyl
    group. Neither entry is one of the two rows with inconsistent mass spacing.
  accessed_at: '2026-12-31T10:52:19.077450Z'
  snapshot_sha256: 63fcf8776a4572bfb12ab52b52ecb36c24eca7bbd0c5c4c30c83380d9a4e93a9
  support: supports
- evidence_id: ester-branch-class
  kind: authority
  reference: CHEBI:228243 https://www.ebi.ac.uk/chebi/CHEBI:228243
  locator: ChEBI 255, CHEBI:228243 label and definition. Compare CHEBI:133444.
  summary: ChEBI groups acylceramides under the ceramide class of sphingolipids. The
    separate 1-O-acylceramide term specifies substitution at the primary hydroxyl.
    The broader class leaves the position open.
  accessed_at: '2026-12-31T14:18:53.654083Z'
  snapshot_sha256: 71191527410908cd4b39cadab49b1e2cb8174e69398031c4f36d3e4e912268f7
  support: supports
- evidence_id: ester-branch-activity
  kind: authority
  reference: GO:0034318 https://www.ebi.ac.uk/QuickGO/term/GO:0034318
  locator: GO 2026-07-26, GO:0034318, definition.
  summary: The enzyme transfers an acyl group to the oxygen of an alcohol acceptor.
    This term leaves the donor unspecified. Here the acceptor is a ceramide hydroxyl.
  accessed_at: '2026-12-31T14:18:53.654083Z'
  snapshot_sha256: 71191527410908cd4b39cadab49b1e2cb8174e69398031c4f36d3e4e912268f7
  support: supports
- evidence_id: ester-branch-lro
  kind: authority
  reference: UniProtKB:P40345 https://www.uniprot.org/uniprotkb/P40345/entry
  locator: UniProtKB 2026_03, results[1698], primaryAccession, organism, proteinDescription
    and uniProtKBCrossReferences[0].
  summary: The reviewed S288C entry P40345 (taxon 559292) links LRO1 to SGD:S000005291.
    Its recommended name is Phospholipid:diacylglycerol acyltransferase. The link
    establishes reference identity. The assays used other strain contexts.
  accessed_at: '2026-12-31T14:18:53.654083Z'
  snapshot_sha256: 1378282d22c5518215707964664b55946f468ba74a227a6ea1bbf27db69ddbc4
  support: supports
- evidence_id: ester-branch-dga
  kind: authority
  reference: UniProtKB:Q08650 https://www.uniprot.org/uniprotkb/Q08650/entry
  locator: UniProtKB 2026_03, results[2902], primaryAccession, organism, proteinDescription
    and uniProtKBCrossReferences[0].
  summary: The reviewed S288C entry Q08650 (taxon 559292) links DGA1 to SGD:S000005771.
    Its recommended name is Diacylglycerol O-acyltransferase 1. The link establishes
    reference identity. The assays used other strain contexts.
  accessed_at: '2026-12-31T14:18:53.654083Z'
  snapshot_sha256: 1378282d22c5518215707964664b55946f468ba74a227a6ea1bbf27db69ddbc4
  support: supports
- evidence_id: ester-branch-rescue
  kind: primary_source
  reference: PMID:22738231 https://folia.unifr.ch/documents/302713/files/con_npc.pdf
  locator: Repository PDF, p. 2, Tables 1–2 and p. 4, Figure 2A–B, lanes 4–12.
  summary: With extra YPC1, deleting LRO1 in BY4742 derivatives left labeled C16 ceramides
    but strongly reduced the faster bands. Supplying LRO1 on a single-copy plasmid
    under its own promoter restored them. Boiled microsomes served as controls.
  accessed_at: '2026-12-31T14:18:53.654083Z'
  snapshot_sha256: e8b49283e6875f5aa8b3bd6f38f717f113e55c250250de29b674b3f9338a5563
  support: supports
- evidence_id: ester-branch-dhs
  kind: primary_source
  reference: PMID:22738231 https://folia.unifr.ch/documents/302713/files/con_npc.pdf
  locator: PDF p. 4, Figure 2A and C, lanes 1, 3–6.
  summary: Microsomes given dihydrosphingosine and labeled palmitate formed two bands.
    After isolation, mild base converted the faster α material to a band running with
    DHS-C16. The isolated β ceramide retained its mobility.
  accessed_at: '2026-12-31T14:18:53.654083Z'
  snapshot_sha256: e8b49283e6875f5aa8b3bd6f38f717f113e55c250250de29b674b3f9338a5563
  support: supports
- evidence_id: ester-branch-phs
  kind: primary_source
  reference: PMID:22738231 https://folia.unifr.ch/documents/302713/files/con_npc.pdf
  locator: PDF p. 4, Figure 2A and C, lanes 2, 7–10.
  summary: With phytosphingosine and labeled palmitate, mild base converted the isolated
    γ material to a band running with PHS-C16. The corresponding δ ceramide remained
    stable. The labile linkage is additional to the amide.
  accessed_at: '2026-12-31T14:18:53.654083Z'
  snapshot_sha256: e8b49283e6875f5aa8b3bd6f38f717f113e55c250250de29b674b3f9338a5563
  support: supports
- evidence_id: ester-branch-tag
  kind: primary_source
  reference: PMID:22738231 https://folia.unifr.ch/documents/302713/files/con_npc.pdf
  locator: PDF p. 6, Figure 4F–G and accompanying purification results.
  summary: The authors induced chromosomal GFP-tagged Lro1 with GAL1 and recovered
    it on anti-GFP beads. The assay contained phosphatidylcholine and fluorescent
    C6-NBD-DHS. The blot tracks the fusion through purification.
  accessed_at: '2026-12-31T14:18:53.654083Z'
  snapshot_sha256: e8b49283e6875f5aa8b3bd6f38f717f113e55c250250de29b674b3f9338a5563
  support: supports
- evidence_id: ester-branch-purified
  kind: primary_source
  reference: PMID:22738231 https://folia.unifr.ch/documents/302713/files/con_npc.pdf
  locator: PDF p. 6, Figure 4F–G, lanes 1–8.
  summary: The native bead fraction made a base-sensitive product from C6-NBD-DHS.
    The boiled fraction lacked that signal. Relative to the immunodepleted supernatant,
    the authors estimated more than 800-fold enrichment of activity per unit protein.
  accessed_at: '2026-12-31T14:18:53.654083Z'
  snapshot_sha256: e8b49283e6875f5aa8b3bd6f38f717f113e55c250250de29b674b3f9338a5563
  support: supports
- evidence_id: ester-branch-mass
  kind: primary_source
  reference: PMID:22738231 https://folia.unifr.ch/documents/302713/files/con_npc.pdf
  locator: PDF pp. 6–7, Figure 5A–H and p. 14, Figure S2.
  summary: With the fluorescent acceptor, wild-type microsomes gave an ion at m/z
    840.6215 assigned by tandem MS to the C18:1 adduct of C6-NBD-DHS. Controls omitted
    the acceptor or used boiled membranes. Inducing LRO1 strongly increased the signal.
  accessed_at: '2026-12-31T14:18:53.654083Z'
  snapshot_sha256: e8b49283e6875f5aa8b3bd6f38f717f113e55c250250de29b674b3f9338a5563
  support: supports
- evidence_id: ester-branch-site
  kind: primary_source
  reference: PMID:22738231 https://folia.unifr.ch/documents/302713/files/con_npc.pdf
  locator: PDF pp. 5–6, Figure 4A–E and p. 10, Discussion, final paragraph on the
    right.
  summary: Oxidation indicated a free C3 hydroxyl in the acylated sphingosine probe,
    supporting C1 esterification there. Probes lacking C1 hydroxyl failed in the upstream
    Ypc1 reaction. The site remains uncertain for dihydrosphingosine and phytosphingosine
    derivatives.
  accessed_at: '2026-12-31T14:18:53.654083Z'
  snapshot_sha256: e8b49283e6875f5aa8b3bd6f38f717f113e55c250250de29b674b3f9338a5563
  support: supports
- evidence_id: ester-branch-whole
  kind: primary_source
  reference: PMID:22738231 https://folia.unifr.ch/documents/302713/files/con_npc.pdf
  locator: PDF p. 8, Figure 6C–D, lanes 5–12 and quantification.
  summary: After separate induction of DGA1 or LRO1 in cells lacking ARE1, ARE2 and
    the other transferase, the base-sensitive fraction accounted for about 7% or 2%
    of total incorporated label, respectively. The corresponding glucose cultures
    made little of this material.
  accessed_at: '2026-12-31T14:18:53.654083Z'
  snapshot_sha256: e8b49283e6875f5aa8b3bd6f38f717f113e55c250250de29b674b3f9338a5563
  support: supports
- evidence_id: ester-branch-induce
  kind: primary_source
  reference: PMID:22738231 https://folia.unifr.ch/documents/302713/files/con_npc.pdf
  locator: PDF p. 2, Table 1, p. 8, Figure 6C and p. 14, Figure S3, lanes 1–6.
  summary: The blot shows GFP-tagged Dga1 and Lro1 after galactose induction in separate
    strains. DGA1 was induced in cells lacking LRO1 and LRO1 in cells lacking DGA1.
    The expression comparison does not measure the relative contributions of endogenous
    enzymes.
  accessed_at: '2026-12-31T14:18:53.654083Z'
  snapshot_sha256: e8b49283e6875f5aa8b3bd6f38f717f113e55c250250de29b674b3f9338a5563
  support: supports
- evidence_id: ester-branch-dextract
  kind: primary_source
  reference: PMID:22738231 https://folia.unifr.ch/documents/302713/files/con_npc.pdf
  locator: PDF pp. 4–5, Figures 2–3, p. 7, Figure 5H and p. 13, Figure S1.
  summary: Adding acyl-CoAs to lro1Δ microsomes after C16 phytoceramide synthesis
    failed to restore appreciable ester formation. Microsomes from DGA1-induced cells
    also gave little C18:1 adduct with C6-NBD-DHS. The authors discuss possible separation
    of enzyme and acceptor during preparation.
  accessed_at: '2026-12-31T14:18:53.654083Z'
  snapshot_sha256: e8b49283e6875f5aa8b3bd6f38f717f113e55c250250de29b674b3f9338a5563
  support: supports
- evidence_id: ester-branch-order
  kind: primary_source
  reference: PMID:22738231 https://folia.unifr.ch/documents/302713/files/con_npc.pdf
  locator: PDF pp. 7–8, Figure 6A–B and legend.
  summary: During serine labeling of wild-type cells the summed ceramide signal approached
    a plateau around 40 minutes. The putative ester fraction continued to accumulate
    through 120 minutes. The authors describe the individual TLC assignments as tentative.
  accessed_at: '2026-12-31T14:18:53.654083Z'
  snapshot_sha256: e8b49283e6875f5aa8b3bd6f38f717f113e55c250250de29b674b3f9338a5563
  support: supports
- evidence_id: ester-branch-recover
  kind: primary_source
  reference: PMID:22738231 https://folia.unifr.ch/documents/302713/files/con_npc.pdf
  locator: PDF p. 9, Figure 7B, lanes 6–7 and Table 3, three experiments.
  summary: Mild base treatment of the isolated wild-type band gave 39.7% of recovered
    label at PHS-C26-OH mobility and 30.4% at DHS-C26 mobility. Resistant material
    accounted for 29.9%. These percentages refer to all recovered material, including
    that resistant fraction.
  accessed_at: '2026-12-31T14:18:53.654083Z'
  snapshot_sha256: e8b49283e6875f5aa8b3bd6f38f717f113e55c250250de29b674b3f9338a5563
  support: supports
- evidence_id: ester-branch-scs
  kind: primary_source
  reference: PMID:22738231 https://folia.unifr.ch/documents/302713/files/con_npc.pdf
  locator: PDF pp. 9 and 11, Figure 7A and C and first paragraph of Discussion on
    p. 11.
  summary: Myriocin reduced incorporation of serine label into the putative esters.
    In scs7Δ cells a prominent ester fraction remained and base treatment gave material
    running with PHS-C26 and DHS-C26. Other ceramides may migrate at the same positions.
  accessed_at: '2026-12-31T14:18:53.654083Z'
  snapshot_sha256: e8b49283e6875f5aa8b3bd6f38f717f113e55c250250de29b674b3f9338a5563
  support: supports
- evidence_id: ester-branch-chase
  kind: primary_source
  reference: PMID:22738231 https://folia.unifr.ch/documents/302713/files/con_npc.pdf
  locator: PDF pp. 9–11, Figure 8A–B, conditions 1–3, and Discussion.
  summary: During a six-hour glucose chase the ester signal largely disappeared with
    cerulenin and persisted without it. The strain label above panel A and the caption
    differ on the induced enzymes. The experiment identifies neither the hydrolase
    nor the fate of the esterified fatty acid.
  accessed_at: '2026-12-31T14:18:53.654083Z'
  snapshot_sha256: e8b49283e6875f5aa8b3bd6f38f717f113e55c250250de29b674b3f9338a5563
  support: supports
- evidence_id: ester-branch-myr
  kind: primary_source
  reference: PMID:22738231 https://folia.unifr.ch/documents/302713/files/con_npc.pdf
  locator: PDF p. 10, Figure 8C and p. 15, Figure S5A–B.
  summary: In wild-type and isc1Δ cells chased with unlabeled serine and myriocin,
    the ester signal persisted through seven hours. The panels differ on an intermediate
    sampling time (three versus four hours). The endpoints agree.
  accessed_at: '2026-12-31T14:18:53.654083Z'
  snapshot_sha256: e8b49283e6875f5aa8b3bd6f38f717f113e55c250250de29b674b3f9338a5563
  support: supports
- evidence_id: ester-branch-p16
  kind: authority
  reference: RHEA:33757 https://www.rhea-db.org/rhea/33757
  locator: RHEA:33757 products http://rdf.rhea-db.org/33755_L; contains1 http://rdf.rhea-db.org/Participant_33755_compound_7339;
    compound http://rdf.rhea-db.org/Compound_7339.
  summary: Rhea release 142 places CHEBI:65107 on the products side of RHEA:33757
    with coefficient 1.
  accessed_at: '2026-12-31T14:18:53.654083Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: ester-branch-d16
  kind: authority
  reference: RHEA:43441 https://www.rhea-db.org/rhea/43441
  locator: Rhea 142, 43441 products → 43440_R → contains1 → Participant_43440_compound_8035
    → Compound_8035 → chebi.
  summary: The product side contains one N-hexadecanoylsphinganine (CHEBI:67042).
  accessed_at: '2026-12-31T14:18:53.654083Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: ester-branch-p26
  kind: authority
  reference: RHEA:33664 https://www.rhea-db.org/rhea/33664
  locator: Rhea 142, 33664 products → 33663_R → contains1 → Participant_33663_compound_7322
    → Compound_7322 → chebi.
  summary: The products side of RHEA:33664 contains CHEBI:52374 with coefficient 1.
  accessed_at: '2026-12-31T14:18:53.654083Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: ester-annotation-p40345
  kind: database
  reference: UniProtKB:P40345 https://rest.uniprot.org/uniprotkb/P40345.json
  locator: Entry version 184, genes[0], comments[0].texts[0] and references[7] (PMID:22738231).
  summary: The complete LRO1 entry (YNR008W) describes acylation at C1 and cites the
    same Voynova study. The site test used a sphingosine probe. It cannot locate the
    ester on the yeast phytoceramide.
  accessed_at: '2026-12-31T14:18:53.654083Z'
  snapshot_sha256: 6468ffbe5edfc21a0c5a34c3a820a6693bc94fd0dd06175d492bdf740da5f975
  support: context_only
- evidence_id: ester-annotation-q08650
  kind: database
  reference: UniProtKB:Q08650 https://rest.uniprot.org/uniprotkb/Q08650.json
  locator: Entry version 179, genes[0], comments[0].texts[0] and references[14] (PMID:22738231).
  summary: The complete DGA1 entry (YOR245C) describes acylation at C1 and cites the
    same Voynova study. The paper reports cellular labeling after DGA1 induction and
    little microsomal turnover. The annotation supplies no additional purified-enzyme
    test.
  accessed_at: '2026-12-31T14:18:53.654083Z'
  snapshot_sha256: 012ca7b462646d7e46e48cec7c882f9d307ff5e002869ba2db3a46da1f019286
  support: context_only
- evidence_id: fat1-dhs
  kind: primary_source
  reference: PMID:37953642 https://pubmed.ncbi.nlm.nih.gov/37953642/
  locator: Xie et al., Figs. 1A–B and EV2A–B, Results on the two purified complexes
    and enzyme assay in Methods.
  summary: With dihydrosphingosine and C26-CoA, the purified Lag1–Lip1 preparation
    gave about 5% of the Lac1–Lip1 activity. The readout was free CoA. The H255A/H256A
    controls lacked detectable activity.
  accessed_at: '2026-12-31T17:04:25.280294Z'
  snapshot_sha256: 5556be976f23b8c9d9f3765271a70b4bdd10f1bc88b0546383aa55149b1d6fe7
  support: supports
- evidence_id: fat1-phs
  kind: primary_source
  reference: PMID:31164445 https://pubmed.ncbi.nlm.nih.gov/31164445/
  locator: Results on differential substrate specificity. Fig. 4A–D and legend. Materials
    and Methods, in vitro ceramide synthase assay.
  summary: The assays used yeast lysates, C26-CoA with acyl-CoA-binding protein and
    fluorescent sphingoid bases. Loss of Lac1 reduced the NBD-dihydroceramide signal.
    Lysates retaining only Lag1 or only Lac1 gave similar NBD-phytoceramide signals
    with NBD-phytosphingosine.
  accessed_at: '2026-12-31T17:04:25.280294Z'
  snapshot_sha256: f69b42d6a91ab2c35691a53aaa268f7ccbed3e240bd85618a73ff06a6f1f559f
  support: supports
- evidence_id: fat1-fat
  kind: authority
  reference: UniProtKB:P38225 https://www.uniprot.org/uniprotkb/P38225/entry
  locator: Entry 194, genes[0], organism.taxonId, uniProtKBCrossReferences[21] and
    sequence, residues 1–669.
  summary: The S288C FAT1 gene at YBR041W corresponds to SGD S000000245 and reviewed
    protein P38225. Residue 403 of the reference protein is alanine.
  accessed_at: '2026-12-31T17:04:25.280294Z'
  snapshot_sha256: 4479a9f4c891744ef64a8f0406e659d2efb616fd8b94c5f2ac66fd9e31aba3dc
  support: supports
- evidence_id: fat1-class
  kind: authority
  reference: UniProtKB:P38225 https://www.uniprot.org/uniprotkb/P38225/entry
  locator: Comments 1 and 2, reaction names and Rhea cross-references, indexed from
    zero.
  summary: The reviewed entry links Fat1 to activation of very long-chain fatty acids
    and to the C24 reaction in Rhea 33639. The C24 assignment cannot establish activation
    of a particular C26 substrate.
  accessed_at: '2026-12-31T17:04:25.280294Z'
  snapshot_sha256: 4479a9f4c891744ef64a8f0406e659d2efb616fd8b94c5f2ac66fd9e31aba3dc
  support: supports
- evidence_id: fat1-loc
  kind: authority
  reference: UniProtKB:P38225 https://www.uniprot.org/uniprotkb/P38225/entry
  locator: Comment 4, subcellularLocations, entries 0–3.
  summary: The reviewed entry includes lipid droplets, the cell membrane and peroxisomes.
    Localization to droplets need not be exclusive.
  accessed_at: '2026-12-31T17:04:25.280294Z'
  snapshot_sha256: 4479a9f4c891744ef64a8f0406e659d2efb616fd8b94c5f2ac66fd9e31aba3dc
  support: context_only
- evidence_id: fat1-ld
  kind: authority
  reference: GO:0005811 https://amigo.geneontology.org/amigo/term/GO:0005811
  locator: GO:0005811, definition in the July 2026 release.
  summary: The lipid droplet contains a lipid core with a phospholipid monolayer.
    Association with the droplet does not establish transport across a bilayer.
  accessed_at: '2026-12-31T17:04:25.280294Z'
  snapshot_sha256: f95f36217fa1cfe9f58867a75a9617c34693d36ad03762282d44e1fd4b27fbcb
  support: supports
- evidence_id: fat1-wt
  kind: primary_source
  reference: PMID:42873638 https://pubmed.ncbi.nlm.nih.gov/42873638/
  locator: Figure 1B–C and legend, Results on Fat1 localization, and key resources
    table, W303 strains carrying FAT1-mNeon.
  summary: Fat1-mNeon overlapped Faa4-mCherry in puncta. The three experiment means
    for the Pearson coefficient cluster near 0.8. The tagged protein supported recovery
    of progeny lacking both endogenous FAT1 and ELO3.
  accessed_at: '2026-12-31T17:04:25.280294Z'
  snapshot_sha256: d045422a2ce6b6211fb311857e1a343af08927eb3d33c068a3967cee6ef3f200
  support: supports
- evidence_id: fat1-mut
  kind: primary_source
  reference: PMID:42873638 https://pubmed.ncbi.nlm.nih.gov/42873638/
  locator: Figure 4F–G, Results on the A403F substitution and the key resources table,
    A403F-mNeon construct.
  summary: The A403F reporter still overlapped the droplet marker. The mutant failed
    to rescue the double deletion. The authors report slightly lower mutant expression.
    The growth result does not measure activity toward any single acyl chain.
  accessed_at: '2026-12-31T17:04:25.280294Z'
  snapshot_sha256: d045422a2ce6b6211fb311857e1a343af08927eb3d33c068a3967cee6ef3f200
  support: supports
- evidence_id: fat1-flag
  kind: primary_source
  reference: PMID:42873638 https://pubmed.ncbi.nlm.nih.gov/42873638/
  locator: Figure 5A and legend, key resources table, FFY4182 and FFY6672, and Methods
    on Fat1 purification.
  summary: The biochemical comparison used purified wild-type and A403F Fat1 with
    a C-terminal triple FLAG tag. Both preparations show a prominent band near the
    same apparent mass. The imaging experiment used fluorescent fusions.
  accessed_at: '2026-12-31T17:04:25.280294Z'
  snapshot_sha256: d045422a2ce6b6211fb311857e1a343af08927eb3d33c068a3967cee6ef3f200
  support: supports
- evidence_id: fat1-amp
  kind: primary_source
  reference: PMID:42873638 https://pubmed.ncbi.nlm.nih.gov/42873638/
  locator: Figure 5C, bars 1–4 and caption. Methods, AMP measurement. Compare the
    Results on activity with and without C26:0.
  summary: The 30-minute AMP assay gave roughly 3.1 and 2.9 nmol per minute per mg
    for wild type with and without added C26:0, respectively. With C26:0 the A403F
    value was about 0.3. The ATP omission control was near zero. The bars summarize
    three technical replicates.
  accessed_at: '2026-12-31T17:04:25.280294Z'
  snapshot_sha256: d045422a2ce6b6211fb311857e1a343af08927eb3d33c068a3967cee6ef3f200
  support: supports
- evidence_id: fat1-c16
  kind: primary_source
  reference: PMID:42873638 https://pubmed.ncbi.nlm.nih.gov/42873638/
  locator: Figure 5D and caption, 2.5–40 µM C16:0. Methods, pyrophosphate measurement,
    ATP addition and protein-free controls.
  summary: With palmitate in detergent, wild-type diphosphate production rose from
    about 7 to 31 nmol per minute per mg across the concentration range. A403F rose
    from about 3 to 7. The one-hour assay measured diphosphate with CoA present. It
    did not quantify the thioester.
  accessed_at: '2026-12-31T17:04:25.280294Z'
  snapshot_sha256: d045422a2ce6b6211fb311857e1a343af08927eb3d33c068a3967cee6ef3f200
  support: supports
- evidence_id: fat1-drops
  kind: primary_source
  reference: PMID:42873638 https://pubmed.ncbi.nlm.nih.gov/42873638/
  locator: Figure 5E–F and caption. Methods, reconstitution in artificial lipid droplets
    and pyrophosphate measurement.
  summary: Fat1 was recovered in the floating fraction in all three conditions. Diphosphate
    rates were about 50, 53 and 52 nmol per minute per mg without added acid, with
    C16:0 and with C26:0, respectively. There were two technical replicates without
    added acid and three for each supplemented condition.
  accessed_at: '2026-12-31T17:04:25.280294Z'
  snapshot_sha256: d045422a2ce6b6211fb311857e1a343af08927eb3d33c068a3967cee6ef3f200
  support: supports
- evidence_id: fat1-two
  kind: primary_source
  reference: PMID:42873638 https://pubmed.ncbi.nlm.nih.gov/42873638/
  locator: Figure 5B and legend, proposed activation mechanism. Compare the measured
    products in panels C, D and F.
  summary: The scheme places diphosphate release at acyl adenylate formation and AMP
    release at CoA ligation. Detection of diphosphate alone cannot establish that
    the second step occurred.
  accessed_at: '2026-12-31T17:04:25.280294Z'
  snapshot_sha256: d045422a2ce6b6211fb311857e1a343af08927eb3d33c068a3967cee6ef3f200
  support: context_only
- evidence_id: fat1-route
  kind: primary_source
  reference: PMID:42873638 https://pubmed.ncbi.nlm.nih.gov/42873638/
  locator: Figure 6 and legend. Compare the Results and Discussion on fatty acid availability
    and product release.
  summary: The authors propose that free fatty acids released at the ER partition
    into droplets for activation by Fat1. They leave release and subsequent delivery
    of acyl-CoA open. The schematic does not distinguish which ceramidase released
    an individual molecule.
  accessed_at: '2026-12-31T17:04:25.280294Z'
  snapshot_sha256: d045422a2ce6b6211fb311857e1a343af08927eb3d33c068a3967cee6ef3f200
  support: context_only
- evidence_id: fat1-deletion
  kind: primary_source
  reference: PMID:9660783 https://pubmed.ncbi.nlm.nih.gov/9660783/
  locator: Europe PMC MED 9660783, abstract, FAT1 disruption, fractionation, fatty
    acids by carbon source and complementation.
  summary: Loss of FAT1 left about 40% of very-long-chain synthetase activity in both
    fractions. Relative C26:0 levels rose about threefold on dextrose and fivefold
    on oleate. FAT1 complementation corrected the defects. These changes do not identify
    the lipid that supplied the acid.
  accessed_at: '2026-12-31T17:04:25.280294Z'
  snapshot_sha256: 9380499a9ead9ec1ca3ba2c152065769c765d63e6b0a98fd42c7d8a1fbf8c441
  support: supports
- evidence_id: fat1-c24
  kind: primary_source
  reference: PMID:9988704 https://pubmed.ncbi.nlm.nih.gov/9988704/
  locator: Europe PMC MED 9988704, abstract, C24 activity and sphingolipid and phospholipid
    fractions.
  summary: The authors attributed about 90% of C24-specific activity to Fat1 in glucose-grown
    cells and about 66% under peroxisome induction. Very long chains accumulated in
    both sphingolipids and phospholipids after FAT1 disruption.
  accessed_at: '2026-12-31T17:04:25.280294Z'
  snapshot_sha256: db8a978b75f13441e2312c8a004e5a61f59a04c88e91780f372446b792f44667
  support: context_only
- evidence_id: fat1-cerotate
  kind: authority
  reference: CHEBI:31013 https://www.ebi.ac.uk/chebi/searchId.do?chebiId=CHEBI:31013
  locator: ChEBI 255, CHEBI:31013, preferred label, formula, charge and SMILES.
  summary: Cerotate is the saturated C26 carboxylate with formula C26H51O2 and charge
    −1. Its two oxygen atoms belong to the carboxylate. It lacks the extra oxygen
    of a 2-hydroxy acid.
  accessed_at: '2026-12-31T17:04:25.280294Z'
  snapshot_sha256: f95f36217fa1cfe9f58867a75a9617c34693d36ad03762282d44e1fd4b27fbcb
  support: supports
- evidence_id: fat1-eq16
  kind: authority
  reference: RHEA:30752 https://www.rhea-db.org/rhea/30752
  locator: Rhea 142, 30752, sides 30751_L and 30751_R. Follow contains1 links to compounds
    6261, 6372, 1264 and 5152, 2590, 2106, respectively.
  summary: Hexadecanoate (CHEBI:7896), ATP and CoA form palmitoyl-CoA (CHEBI:57379),
    AMP and diphosphate. Each coefficient is one. This equation describes activation
    of a free fatty acid.
  accessed_at: '2026-12-31T17:04:25.280294Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: fat1-eq26
  kind: authority
  reference: RHEA:43749 https://www.rhea-db.org/rhea/43749
  locator: Rhea 142, 43749, sides 43748_L and 43748_R. Follow contains1 links to compounds
    7356, 6372, 1264 and 7248, 2590, 2106, respectively.
  summary: Hexacosanoate (CHEBI:31013) reacts with ATP and CoA to form hexacosanoyl-CoA
    (CHEBI:64868), AMP and diphosphate with unit coefficients. The acyl chain remains
    saturated and lacks a hydroxyl group.
  accessed_at: '2026-12-31T17:04:25.280294Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: fat1-release
  kind: primary_source
  reference: PMID:10702247 https://doi.org/10.1074/jbc.275.10.6876
  locator: Mao et al., pp. 6877–6878, substrate preparation and hydrolysis assay,
    Figure 6A on p. 6880 and accompanying Results.
  summary: The C16 phytoceramide carried label in its acyl group. Thin-layer chromatography
    separated free palmitic acid from the substrate. Microsomes overexpressing YPC1
    showed greater hydrolysis than the vector control.
  accessed_at: '2026-12-31T17:04:25.280294Z'
  snapshot_sha256: 35c17c90ec543439bdd79a0145290126da1468ce62796c2001cddbbce20b39d9
  support: supports
- evidence_id: fat1-acid16
  kind: authority
  reference: RHEA:33756 https://www.rhea-db.org/rhea/33756
  locator: Rhea 142, direction 33756, products side. Compare the input acid of 30752.
  summary: Hydrolysis of N-hexadecanoylphytosphingosine releases one hexadecanoate.
    The product has the same identifier as the acid in the C16 activation equation.
  accessed_at: '2026-12-31T17:04:25.280294Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: fat1-spt16
  kind: authority
  reference: RHEA:14762 https://www.rhea-db.org/rhea/14762
  locator: Direction 14762, substrates on 14761_L, compound accession CHEBI:57379.
    Compare the products of Rhea 30752.
  summary: Palmitoyl-CoA is the C16 thioester used in condensation with serine. The
    equation leaves the origin of the thioester unspecified.
  accessed_at: '2026-12-31T17:04:25.280294Z'
  snapshot_sha256: b8f3f91bf34c92027595e78161a8777d195f3052bb516bed54534fca2d0a0657
  support: supports
- evidence_id: fat1-d26
  kind: authority
  reference: RHEA:33352 https://www.rhea-db.org/rhea/33352
  locator: Rhea 142, direction 33352, substrates on 33351_L. Compare product 7248
    of 43749.
  summary: The sphinganine acylation consumes one hexacosanoyl-CoA. CoA is released
    as the amide forms.
  accessed_at: '2026-12-31T17:04:25.280294Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: fat1-p26
  kind: authority
  reference: RHEA:33340 https://www.rhea-db.org/rhea/33340
  locator: Rhea 142, direction 33340, substrates on 33339_L. Compare product 7248
    of 43749.
  summary: Acylation of phytosphingosine uses the same saturated C26 thioester. The
    hydroxyl at C4 belongs to the base.
  accessed_at: '2026-12-31T17:04:25.280294Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: scs7-lipids-design
  kind: primary_source
  reference: PMID:42320792 https://pubmed.ncbi.nlm.nih.gov/42320792/
  locator: Table 1 and sections 2.6 and 2.7. Figure 6C and the text accompanying Figure
    5.
  summary: The study compares RH6082 with derivatives carrying extra ISC1 or SUR2,
    lacking SCS7 or combining SCS7 deletion with extra SUR2. Each strain had five
    biological replicates with three extractions each. Areas were normalized to ergosterol.
    The lipid identifications are putative (level 2).
  accessed_at: '2026-12-31T19:45:02.936149Z'
  snapshot_sha256: c294574a22ffa1160627960a9a7d3f183ca037a858c6d443bb6eb2d06aa799f4
  support: supports
- evidence_id: scs7-lipids-classes
  kind: primary_source
  reference: PMID:42320792 https://pubmed.ncbi.nlm.nih.gov/42320792/
  locator: Figures 6C–D, p. 236, and Results spanning pp. 233–236.
  summary: The authors report that nonhydroxylated phytoceramides (NP) rose from 5%
    of the measured ceramide pool in wild type to 46% with extra SUR2 and 75% in scs7Δ.
    The reported 15-fold increase in scs7Δ concerns the NP subclass. It cannot be
    applied to a single congener.
  accessed_at: '2026-12-31T19:45:02.936149Z'
  snapshot_sha256: c294574a22ffa1160627960a9a7d3f183ca037a858c6d443bb6eb2d06aa799f4
  support: supports
- evidence_id: scs7-lipids-residual
  kind: primary_source
  reference: PMID:42320792 https://pubmed.ncbi.nlm.nih.gov/42320792/
  locator: Figure 6C, p. 236, and Discussion on the residual hydroxy-phytoceramides
    on pp. 237–238.
  summary: Hydroxy-phytoceramide signals (AP) persisted after SCS7 deletion. The authors
    leave the hydroxyl position unresolved. They propose use of previously hydroxylated
    acyl-CoA by ceramide synthase as one possible explanation. They do not measure
    that reaction.
  accessed_at: '2026-12-31T19:45:02.936149Z'
  snapshot_sha256: c294574a22ffa1160627960a9a7d3f183ca037a858c6d443bb6eb2d06aa799f4
  support: supports
- evidence_id: scs7-lipids-labels
  kind: primary_source
  reference: PMID:42320792 https://pubmed.ncbi.nlm.nih.gov/42320792/
  locator: Figure 5B–C and text describing wild-type congeners. Discussion on palmitoyl
    and stearoyl transfer on p. 237.
  summary: The authors relate 16:0/26:0 and 18:0/26:0 species to palmitoyl and stearoyl
    donors for sphingoid base synthesis. The first number is consistent with the donor
    length. The finished base in the proposed C44 lipid with a C26 acyl chain has
    18 carbons.
  accessed_at: '2026-12-31T19:45:02.936149Z'
  snapshot_sha256: c294574a22ffa1160627960a9a7d3f183ca037a858c6d443bb6eb2d06aa799f4
  support: supports
- evidence_id: scs7-lipids-trace
  kind: primary_source
  reference: PMID:42320792 https://pubmed.ncbi.nlm.nih.gov/42320792/
  locator: Figure 4A–B, p. 234, extracted ion chromatograms for AP and NP labeled
    16:0/26:0. Compare Tables S3–S4.
  summary: The wild-type AP and NP examples labeled 16:0/26:0 show peaks near 18.79
    and 19.16 min. Tables S3 and S4 give 17.9 and 17.6 min for those labels. The figure
    also compares two AP chain assignments and separates NP from a hydroxylated dihydroceramide.
    Formula alone cannot resolve these alternatives.
  accessed_at: '2026-12-31T19:45:02.936149Z'
  snapshot_sha256: c294574a22ffa1160627960a9a7d3f183ca037a858c6d443bb6eb2d06aa799f4
  support: supports
- evidence_id: scs7-lipids-groups
  kind: primary_source
  reference: PMID:42320792 https://pubmed.ncbi.nlm.nih.gov/42320792/
  locator: Figure 7A–B, p. 237, 16:0/26:0 groups in the four-strain comparison.
  summary: The NP plot assigns different groups to wild type, SUR2 overexpression
    and scs7Δ. The combined strain shares the SUR2 group. In the AP plot all four
    groups have different letters for this congener. The comparisons use the authors’
    individual lipid assignments.
  accessed_at: '2026-12-31T19:45:02.936149Z'
  snapshot_sha256: c294574a22ffa1160627960a9a7d3f183ca037a858c6d443bb6eb2d06aa799f4
  support: supports
- evidence_id: scs7-lipids-np
  kind: primary_source
  reference: DOI:10.1016/j.nbt.2026.06.005 https://ars.els-cdn.com/content/image/1-s2.0-S1871678426000804-mmc5.docx
  locator: Table S4, NP (16:0/26:0), relative abundance columns in printed order.
    Compare Table S3 for the formula.
  summary: The NP row labeled 16:0/26:0 has formula C44H89NO4. The reported relative
    areas are 0.8 in wild type, 0.32 with extra ISC1, 29 with extra SUR2, 51 in scs7Δ
    and 30 in scs7Δ with extra SUR2. These values describe the assigned signal, without
    an absolute concentration or flux.
  accessed_at: '2026-12-31T19:45:02.936149Z'
  snapshot_sha256: 13cfa9dbb09b3bebf18bb8c22168aba6096908280994e45d6c21d504a6afb647
  support: supports
- evidence_id: scs7-lipids-ap
  kind: primary_source
  reference: DOI:10.1016/j.nbt.2026.06.005 https://ars.els-cdn.com/content/image/1-s2.0-S1871678426000804-mmc5.docx
  locator: Table S4, AP (16:0/26:0), relative abundance columns in printed order.
    Compare Table S3 for the formula.
  summary: The AP row labeled 16:0/26:0 has formula C44H89NO5. The reported relative
    areas are 13 in wild type, 16 with extra ISC1, 8.5 with extra SUR2, 0.7 in scs7Δ
    and 5 in scs7Δ with extra SUR2. The row does not establish acyl stereochemistry.
  accessed_at: '2026-12-31T19:45:02.936149Z'
  snapshot_sha256: 13cfa9dbb09b3bebf18bb8c22168aba6096908280994e45d6c21d504a6afb647
  support: supports
- evidence_id: scs7-lipids-c46
  kind: primary_source
  reference: DOI:10.1016/j.nbt.2026.06.005 https://ars.els-cdn.com/content/image/1-s2.0-S1871678426000804-mmc5.docx
  locator: Tables S3 and S4, AP and NP rows labeled 18:0/26:0 and 16:0/26:0, formula
    and mass columns.
  summary: The 18:0/26:0 rows have formulas C46H93NO5 for AP and C46H93NO4 for NP.
    The rows labeled 16:0/26:0 instead have 44 carbons. Reading the first number as
    the length of the finished base would conflict with the reported totals.
  accessed_at: '2026-12-31T19:45:02.936149Z'
  snapshot_sha256: 13cfa9dbb09b3bebf18bb8c22168aba6096908280994e45d6c21d504a6afb647
  support: supports
- evidence_id: scs7-lipids-apalt
  kind: primary_source
  reference: DOI:10.1016/j.nbt.2026.06.005 https://ars.els-cdn.com/content/image/1-s2.0-S1871678426000804-mmc5.docx
  locator: Tables S3 and S4, AP (16:0/26:0) and AP (18:0/24:0), retention times, masses
    and fragments.
  summary: Both AP rows have formula C44H89NO5. Table S4 assigns the 17.9 min signal
    to 16:0/26:0 and the 18.8 min signal to 18:0/24:0. The fragment lists differ.
    The tabulated 18.8 min alternative is close to the time shown for 16:0/26:0 in
    Figure 4A.
  accessed_at: '2026-12-31T19:45:02.936149Z'
  snapshot_sha256: 13cfa9dbb09b3bebf18bb8c22168aba6096908280994e45d6c21d504a6afb647
  support: supports
- evidence_id: scs7-lipids-npalt
  kind: primary_source
  reference: DOI:10.1016/j.nbt.2026.06.005 https://ars.els-cdn.com/content/image/1-s2.0-S1871678426000804-mmc5.docx
  locator: Tables S3 and S4, NP (16:0/26:0) and ADS (16:0/26:0), formulas, observed
    masses and retention times.
  summary: The NP and hydroxy-dihydroceramide (ADS) rows share C44H89NO4. Their reported
    mass-to-charge values are 696.68466 and 696.68547. The listed retention times
    are 17.6 and 19.9 min. Neither formula nor nominal mass locates a hydroxyl group.
  accessed_at: '2026-12-31T19:45:02.936149Z'
  snapshot_sha256: 13cfa9dbb09b3bebf18bb8c22168aba6096908280994e45d6c21d504a6afb647
  support: supports
- evidence_id: scs7-lipids-sum
  kind: primary_source
  reference: DOI:10.1016/j.nbt.2026.06.005 https://ars.els-cdn.com/content/image/1-s2.0-S1871678426000804-mmc5.docx
  locator: Table S4, scs7Δ column, all nine AP rows including AP (16:0/18:1) and AP
    (16:0/20:1).
  summary: The nine printed central values for AP sum to about 12.95 in scs7Δ. The
    16:0/18:1 and 16:0/20:1 rows alone contribute 5.6 and 4.9, about 81% of this sum.
    The 16:0/26:0 row contributes 0.7. The class signal therefore cannot stand in
    for the individual C26 assignment.
  accessed_at: '2026-12-31T19:45:02.936149Z'
  snapshot_sha256: 13cfa9dbb09b3bebf18bb8c22168aba6096908280994e45d6c21d504a6afb647
  support: supports
- evidence_id: scs7-lipids-SCS7
  kind: database
  reference: UniProtKB:Q03529 https://rest.uniprot.org/uniprotkb/Q03529.json
  locator: '#/genes/0/geneName, #/organism/taxonId and #/uniProtKBCrossReferences/22'
  summary: The reviewed S288C entry for SCS7 identifies Q03529 with the SGD cross-reference
    SGD:S000004885. The lipid measurements concern RH6082 and its derivatives.
  accessed_at: '2026-12-31T19:45:02.936149Z'
  snapshot_sha256: e7e725ab94eb1e8d425425fefee5c7fd2914e3814b9818c335997a62b587d411
  support: supports
- evidence_id: scs7-lipids-SUR2
  kind: database
  reference: UniProtKB:P38992 https://rest.uniprot.org/uniprotkb/P38992.json
  locator: '#/genes/0/geneName, #/organism/taxonId and #/uniProtKBCrossReferences/21'
  summary: The reviewed S288C entry for SUR2 identifies P38992 with the SGD cross-reference
    SGD:S000002705. The lipid measurements concern RH6082 and its derivatives.
  accessed_at: '2026-12-31T19:45:02.936149Z'
  snapshot_sha256: 624eecd6dda321c82c04d52562baa1019e876050dca42cad1887ed59cddd6214
  support: supports
- evidence_id: scs7-lipids-ketobase
  kind: authority
  reference: CHEBI:58299 https://www.ebi.ac.uk/chebi/CHEBI:58299
  locator: '#/rows/36/statements, ChEBI 255, chemical definition and chemrof:generalized_empirical_formula.'
  summary: The C18 ketobase cation has formula C18H38NO2. Its carbon count includes
    the two carbons retained from serine in the palmitoyl-CoA reaction.
  accessed_at: '2026-12-31T19:45:02.936149Z'
  snapshot_sha256: a98454f64439f858f93abb8ae6715130e11dca02724f6901e2579fd32d210148
  support: supports
- evidence_id: scs7-lipids-serine
  kind: authority
  reference: CHEBI:33384 https://www.ebi.ac.uk/chebi/CHEBI:33384
  locator: '#/rows/21/statements, ChEBI 255, chemical definition and chemrof:generalized_empirical_formula.'
  summary: The L-serine zwitterion contributes three carbons before decarboxylation
    (C3H7NO3).
  accessed_at: '2026-12-31T19:45:02.936149Z'
  snapshot_sha256: a98454f64439f858f93abb8ae6715130e11dca02724f6901e2579fd32d210148
  support: supports
- evidence_id: scs7-lipids-carbon
  kind: authority
  reference: CHEBI:16526 https://www.ebi.ac.uk/chebi/CHEBI:16526
  locator: '#/rows/10/statements, ChEBI 255, chemical definition and chemrof:generalized_empirical_formula.'
  summary: Carbon dioxide contributes one carbon to the product side of the balance.
  accessed_at: '2026-12-31T19:45:02.936149Z'
  snapshot_sha256: a98454f64439f858f93abb8ae6715130e11dca02724f6901e2579fd32d210148
  support: supports
- evidence_id: scs7-lipids-donor
  kind: authority
  reference: CHEBI:57379 https://www.ebi.ac.uk/chebi/CHEBI:57379
  locator: '#/rows/28/statements, ChEBI 255, chemical definition and chemrof:generalized_empirical_formula.'
  summary: Palmitoyl-CoA(4−) has 37 carbons, including the 21 carbons of the CoA moiety.
  accessed_at: '2026-12-31T19:45:02.936149Z'
  snapshot_sha256: a98454f64439f858f93abb8ae6715130e11dca02724f6901e2579fd32d210148
  support: supports
- evidence_id: scs7-lipids-coa
  kind: authority
  reference: CHEBI:57287 https://www.ebi.ac.uk/chebi/CHEBI:57287
  locator: '#/rows/27/statements, ChEBI 255, chemical definition and chemrof:generalized_empirical_formula.'
  summary: CoA(4−) has 21 carbons. Subtracting these from the 37 in palmitoyl-CoA
    leaves 16 in the acyl group.
  accessed_at: '2026-12-31T19:45:02.936149Z'
  snapshot_sha256: a98454f64439f858f93abb8ae6715130e11dca02724f6901e2579fd32d210148
  support: supports
- evidence_id: scs7-lipids-base
  kind: authority
  reference: CHEBI:64124 https://www.ebi.ac.uk/chebi/CHEBI:64124
  locator: '#/rows/43/statements, ChEBI 255, chemical definition and chemrof:generalized_empirical_formula.'
  summary: The reference phytosphingosine cation has 18 carbons (C18H40NO3). Linking
    its nitrogen to a C26 acyl group gives 44 carbons in the amide.
  accessed_at: '2026-12-31T19:45:02.936149Z'
  snapshot_sha256: a98454f64439f858f93abb8ae6715130e11dca02724f6901e2579fd32d210148
  support: supports
- evidence_id: scs7-lipids-plain
  kind: authority
  reference: CHEBI:52980 https://www.ebi.ac.uk/chebi/CHEBI:52980
  locator: '#/entries/CHEBI:52980, ChEBI 255, formula and isomeric SMILES.'
  summary: The N-hexacosanoylphytosphingosine structure combines a C26 acyl group
    and a C18 base. Its formula C44H89NO4 matches the NP signal but also admits other
    structures.
  accessed_at: '2026-12-31T19:45:02.936149Z'
  snapshot_sha256: 9fec26258807e284bbf8ce90177e5371c20a5b761d12fb3d0c3cb062115eccdd
  support: supports
- evidence_id: scs7-lipids-hydroxy
  kind: authority
  reference: CHEBI:52374 https://www.ebi.ac.uk/chebi/CHEBI:52374
  locator: '#/entries/CHEBI:52374, ChEBI 255, formula, SMILES and InChI tetrahedral
    layer.'
  summary: The C44H89NO5 reference structure has a hydroxyl at C2 of the C26 acyl
    group. The InChI leaves the configuration at atom 42 unspecified. The base has
    18 carbons. The formula cannot establish the position or configuration of the
    extra hydroxyl in an observed ion.
  accessed_at: '2026-12-31T19:45:02.936149Z'
  snapshot_sha256: 9fec26258807e284bbf8ce90177e5371c20a5b761d12fb3d0c3cb062115eccdd
  support: supports
- evidence_id: scs7-lipids-epmc
  kind: database
  reference: PMID:42320792 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A42320792+AND+SRC%3AMED&resultType=core&format=json
  locator: Europe PMC MED core record, pmid, doi and title
  summary: PMID:42320792 and DOI:10.1016/j.nbt.2026.06.005 identify one article. Its
    tables and supplementary figures give additional detail on the same study.
  accessed_at: '2026-12-31T19:45:02.936149Z'
  snapshot_sha256: 42f5a1bd9cafe1fdcdf78d2266f7cd9818bfeb12ad26cbce3a6bdfb8ff6a34c3
  support: context_only
- evidence_id: scs7-lipids-s3
  kind: primary_source
  reference: PMID:42320792 https://ars.els-cdn.com/content/image/1-s2.0-S1871678426000804-mmc3.pdf
  locator: Supplementary Figure S3, ergosterol comparison across the five strains
  summary: All five ergosterol groups carry the same significance letter. This supports
    use of the reported normalization within the comparison. It does not turn normalized
    detector areas into molar quantities.
  accessed_at: '2026-12-31T19:45:02.936149Z'
  snapshot_sha256: 1044eca13ab2ab017ee4ee09148bd90d640ee5973c0acfa39b6fbb99286b17e6
  support: context_only
- evidence_id: sch9-kin
  kind: database
  reference: UniProtKB:P11792 https://www.uniprot.org/uniprotkb/P11792/entry
  locator: genes[0], organism, sequence and uniProtKBCrossReferences[20].
  summary: The reviewed S288C Sch9 entry links YHR205W to SGD S000001248. The sequence
    has 824 residues. KOM1 is a synonym.
  accessed_at: '2026-12-31T22:38:04.698425Z'
  snapshot_sha256: 19f3704e2a2ad31c43218df446c36e92740de75fb74245202e98f24ce2fa837b
  support: supports
- evidence_id: sch9-ypc1
  kind: database
  reference: UniProtKB:P38298 https://rest.uniprot.org/uniprotkb/P38298.json
  locator: genes[0], organism and uniProtKBCrossReferences[21].
  summary: The S288C entry identifies YPC1 as the product of YBR183W and links it
    to SGD S000000387. This reference identifies the protein independently of the
    tags in the experiment.
  accessed_at: '2026-12-31T22:38:04.698425Z'
  snapshot_sha256: 622aedda169c3a5e78c4241fa418eec8e236da83b165d3f258cd64e7045f1a22
  support: supports
- evidence_id: sch9-ydc1
  kind: database
  reference: UniProtKB:Q02896 https://rest.uniprot.org/uniprotkb/Q02896.json
  locator: genes[0], organism and uniProtKBCrossReferences[22].
  summary: The S288C entry identifies YDC1 as the product of YPL087W and links it
    to SGD S000006008. This reference identifies the protein independently of the
    tags in the experiment.
  accessed_at: '2026-12-31T22:38:04.698425Z'
  snapshot_sha256: 7ede7b4564c0cfae68db5ad2928232ccfbc7e8ac221bbe5a5aa6f0b5978158d9
  support: supports
- evidence_id: sch9-isc1
  kind: database
  reference: UniProtKB:P40015 https://rest.uniprot.org/uniprotkb/P40015.json
  locator: genes[0], organism and uniProtKBCrossReferences[20].
  summary: The S288C entry identifies ISC1 as the product of YER019W and links it
    to SGD S000000821. This reference identifies the protein independently of the
    tags in the experiment.
  accessed_at: '2026-12-31T22:38:04.698425Z'
  snapshot_sha256: b700f671423b60d26f3436835da468d20bd8bd937d25acbb0f727d9c332b6634
  support: supports
- evidence_id: sch9-strains
  kind: primary_source
  reference: DOI:10.1091/mbc.E13-06-0340 https://pmc-oa-opendata.s3.amazonaws.com/PMC3873890.1/supp_E13-06-0340v1_CombinedSupMats.pdf
  locator: Table S1, JW 01 418 and JW 03 038.
  summary: JW 01 418 carries a SCH9 deletion in W303-1A. JW 03 038 carries the deletion
    in BY4741. Both use NATMX4. These strains provide different genetic backgrounds
    for the lipid and protein measurements.
  accessed_at: '2026-12-31T22:38:04.698425Z'
  snapshot_sha256: 0e7e2d2fb178fbd9f9d72ca279b186135dde4f00b28b9f67463dbc42f3ab880f
  support: supports
- evidence_id: sch9-tags
  kind: primary_source
  reference: DOI:10.1091/mbc.E13-06-0340 https://pmc-oa-opendata.s3.amazonaws.com/PMC3873890.1/supp_E13-06-0340v1_CombinedSupMats.pdf
  locator: Table S1, JW 04 610, 612, 613 and 615.
  summary: JW 04 610 and 612 have C-terminal 9Myc tags on Ydc1 in BY4741 and JW 03
    038, respectively. The corresponding Ypc1 strains are JW 04 613 and 615.
  accessed_at: '2026-12-31T22:38:04.698425Z'
  snapshot_sha256: 0e7e2d2fb178fbd9f9d72ca279b186135dde4f00b28b9f67463dbc42f3ab880f
  support: supports
- evidence_id: sch9-vectors
  kind: primary_source
  reference: DOI:10.1091/mbc.E13-06-0340 https://pmc-oa-opendata.s3.amazonaws.com/PMC3873890.1/supp_E13-06-0340v1_CombinedSupMats.pdf
  locator: Table S2, FBp703–707.
  summary: FBp703 and FBp704 carry YDC1 and YPC1 promoter regions from −750 to +30
    in YEp357. The pRS415 plasmids FBp705, FBp706 and FBp707 carry SCH9, its 5A allele
    and its 2D3E allele, respectively.
  accessed_at: '2026-12-31T22:38:04.698425Z'
  snapshot_sha256: 0e7e2d2fb178fbd9f9d72ca279b186135dde4f00b28b9f67463dbc42f3ab880f
  support: supports
- evidence_id: sch9-blot
  kind: primary_source
  reference: PMID:24196832 https://pmc.ncbi.nlm.nih.gov/articles/PMC3873890/
  locator: Figure 4C–E and legend. Table 1, notes a and b.
  summary: The immunoblots compare genomic 9Myc fusions in BY4741 and its sch9 deletion
    derivative. The authors normalized to Adh2 and used two or three cultures. An
    unpaired test compares strains. A paired test compares samples before and one
    hour after rapamycin. The authors used P < 0.1 for the blots.
  accessed_at: '2026-12-31T22:38:04.698425Z'
  snapshot_sha256: 25ebd93f61eb2d5c9707dfe3bd155e3fd496f2ddb7c1c37236c98fa5e5ea4862
  support: supports
- evidence_id: sch9-promoters
  kind: primary_source
  reference: PMID:24196832 https://pmc.ncbi.nlm.nih.gov/articles/PMC3873890/
  locator: Figure 5A–C and Methods on promoter fusions.
  summary: The lacZ assays used four independent transformants per comparison. The
    multicopy promoter reporters measure a different response from the genomic protein
    tags. With SCH9 deleted, neither ceramidase reporter showed significant further
    induction by rapamycin.
  accessed_at: '2026-12-31T22:38:04.698425Z'
  snapshot_sha256: 25ebd93f61eb2d5c9707dfe3bd155e3fd496f2ddb7c1c37236c98fa5e5ea4862
  support: supports
- evidence_id: sch9-ydc
  kind: primary_source
  reference: PMID:24196832 https://pmc.ncbi.nlm.nih.gov/articles/PMC3873890/
  locator: Table 1, Ydc1-9Myc and YDC1pr rows. Figures 4C, 4E and 5.
  summary: Deleting SCH9 increased Ydc1-9Myc 2.9-fold (P < 0.05) and YDC1 reporter
    activity 13.4-fold (P < 0.001). In wild type, rapamycin raised the reporter 2.0-fold
    (P < 0.05). The 2.3-fold protein change carries only the less stringent P < 0.1
    mark.
  accessed_at: '2026-12-31T22:38:04.698425Z'
  snapshot_sha256: 25ebd93f61eb2d5c9707dfe3bd155e3fd496f2ddb7c1c37236c98fa5e5ea4862
  support: supports
- evidence_id: sch9-ypc
  kind: primary_source
  reference: PMID:24196832 https://pmc.ncbi.nlm.nih.gov/articles/PMC3873890/
  locator: Table 1, Ypc1-9Myc and YPC1pr rows. Figures 4D, 4E and 5.
  summary: Deleting SCH9 increased Ypc1-9Myc 2.4-fold (P < 0.05) and YPC1 reporter
    activity 18.7-fold (P < 0.01). In wild type, rapamycin raised the protein signal
    2.2-fold (P < 0.001) and the reporter 2.0-fold (P < 0.01).
  accessed_at: '2026-12-31T22:38:04.698425Z'
  snapshot_sha256: 25ebd93f61eb2d5c9707dfe3bd155e3fd496f2ddb7c1c37236c98fa5e5ea4862
  support: supports
- evidence_id: sch9-rescue
  kind: primary_source
  reference: PMID:24196832 https://pmc.ncbi.nlm.nih.gov/articles/PMC3873890/
  locator: Figure 6, both promoter panels and lower panels with expanded scales.
  summary: Wild-type SCH9 restored low basal activity and rapamycin induction of both
    reporters in the deletion strain. Activity stayed high with the 5A allele and
    low with 2D3E. The two variants alter five TORC1 target sites. The experiment
    does not measure phosphorylation of a ceramidase.
  accessed_at: '2026-12-31T22:38:04.698425Z'
  snapshot_sha256: 25ebd93f61eb2d5c9707dfe3bd155e3fd496f2ddb7c1c37236c98fa5e5ea4862
  support: supports
- evidence_id: sch9-synthesis
  kind: primary_source
  reference: PMID:24196832 https://pmc.ncbi.nlm.nih.gov/articles/PMC3873890/
  locator: Table 1, first comparison. Discussion of the synthase response.
  summary: In the sch9 deletion, the LAG1 and LAC1 reporters increased 4.9-fold and
    5.4-fold. The corresponding protein ratios were 1.8 with the P < 0.1 mark and
    1.4 without significance. The study leaves open a compensatory response in synthesis.
  accessed_at: '2026-12-31T22:38:04.698425Z'
  snapshot_sha256: 25ebd93f61eb2d5c9707dfe3bd155e3fd496f2ddb7c1c37236c98fa5e5ea4862
  support: supports
- evidence_id: sch9-lipids
  kind: primary_source
  reference: PMID:24196832 https://pmc.ncbi.nlm.nih.gov/articles/PMC3873890/
  locator: Figure 3 legend and Methods on sphingolipidomics.
  summary: The authors measured lipids from exponentially growing W303-1A and JW 01
    418 by mass spectrometry. They normalized to lipid phosphate and measured three
    independent cultures in duplicate. The figure gives means and standard deviations
    without significance marks.
  accessed_at: '2026-12-31T22:38:04.698425Z'
  snapshot_sha256: 25ebd93f61eb2d5c9707dfe3bd155e3fd496f2ddb7c1c37236c98fa5e5ea4862
  support: supports
- evidence_id: sch9-bases
  kind: primary_source
  reference: PMID:24196832 https://pmc.ncbi.nlm.nih.gov/articles/PMC3873890/
  locator: Figure 3A, black wild-type bars and open deletion bars.
  summary: The SCH9 deletion increased the mean signals for dihydrosphingosine, phytosphingosine
    and phytosphingosine phosphate. Dihydrosphingosine phosphate was below detection.
    These are cellular pool measurements.
  accessed_at: '2026-12-31T22:38:04.698425Z'
  snapshot_sha256: 25ebd93f61eb2d5c9707dfe3bd155e3fd496f2ddb7c1c37236c98fa5e5ea4862
  support: supports
- evidence_id: sch9-nonoh
  kind: primary_source
  reference: PMID:24196832 https://pmc.ncbi.nlm.nih.gov/articles/PMC3873890/
  locator: Figure 3C, rightmost bars and y-axis.
  summary: The C26 phytoceramide means are approximately 0.16 in wild type and 0.04
    in the sch9 deletion, in pmol per nmol lipid phosphate. These are visual estimates
    from the nonhydroxylated panel.
  accessed_at: '2026-12-31T22:38:04.698425Z'
  snapshot_sha256: 25ebd93f61eb2d5c9707dfe3bd155e3fd496f2ddb7c1c37236c98fa5e5ea4862
  support: supports
- evidence_id: sch9-oh
  kind: primary_source
  reference: PMID:24196832 https://pmc.ncbi.nlm.nih.gov/articles/PMC3873890/
  locator: Figure 3D, rightmost bars. Compare the species list in Methods.
  summary: The α-hydroxy C26 phytoceramide means are about 0.25 in wild type and 0.16
    in the deletion, in pmol per nmol lipid phosphate. The panel identifies the hydroxylated
    species. The method summary lists only nonhydroxylated ceramides and gives no
    acyl stereochemistry.
  accessed_at: '2026-12-31T22:38:04.698425Z'
  snapshot_sha256: 25ebd93f61eb2d5c9707dfe3bd155e3fd496f2ddb7c1c37236c98fa5e5ea4862
  support: supports
- evidence_id: sch9-local
  kind: primary_source
  reference: DOI:10.1091/mbc.E13-06-0340 https://pmc-oa-opendata.s3.amazonaws.com/PMC3873890.1/supp_E13-06-0340v1_CombinedSupMats.pdf
  locator: Tables S1 and S2, JW 04 606–607 and FBp708–709. Figure S2.
  summary: FBp708 expresses Isc1-GFPuv from the ISC1 promoter on pRS426. FBp709 supplies
    the ER marker. The separate chromosomal Isc1-9Myc comparison used two cultures
    and showed no clear change in abundance with SCH9 deletion or rapamycin.
  accessed_at: '2026-12-31T22:38:04.698425Z'
  snapshot_sha256: 0e7e2d2fb178fbd9f9d72ca279b186135dde4f00b28b9f67463dbc42f3ab880f
  support: supports
- evidence_id: sch9-markers
  kind: primary_source
  reference: PMID:24196832 https://pmc.ncbi.nlm.nih.gov/articles/PMC3873890/
  locator: Figure 8A–B, printed overlap percentages and legend.
  summary: In glucose medium, over 98% of exponentially growing cells showed ER overlap
    in both strains. After the diauxic shift the means were 36.6% in BY4741 and 70.2%
    in JW 03 038. In separate mitochondrial marker experiments, overlap fell from
    58.8% to 23.5% with SCH9 deletion. The authors scored 100–150 cells per condition
    with three transformants.
  accessed_at: '2026-12-31T22:38:04.698425Z'
  snapshot_sha256: 25ebd93f61eb2d5c9707dfe3bd155e3fd496f2ddb7c1c37236c98fa5e5ea4862
  support: supports
- evidence_id: sch9-switch
  kind: primary_source
  reference: PMID:29496584 https://pmc.ncbi.nlm.nih.gov/articles/PMC5899942/
  locator: Methods on strains and plasmids. Results accompanying Figures 2 and 3.
  summary: After switching from galactose to glucose to repress new reporter expression,
    the authors saw mitochondrial Isc1-GFP in almost all wild-type cells by 60 minutes
    of acetic acid exposure. They report only 39% in sch9 mutants at 120 minutes.
    This was a pYES2 fusion with a mitochondrial CFP marker.
  accessed_at: '2026-12-31T22:38:04.698425Z'
  snapshot_sha256: 5eaa160fde3bbb0cab38a7e921a314e604ff2e55edc9174dcdc2c800bb428660
  support: supports
- evidence_id: sch9-fraction
  kind: primary_source
  reference: PMID:29496584 https://pmc.ncbi.nlm.nih.gov/articles/PMC5899942/
  locator: Figure 4A–C and Results on the mitochondrial lipid analysis.
  summary: Before acetic acid treatment, mitochondrial α-hydroxyphytoceramides were
    lower in BY4741 derivatives lacking ISC1, SCH9 or both. The authors compared mitochondria
    before and after 120 minutes. The figure legend groups chain lengths and gives
    no C26-specific result.
  accessed_at: '2026-12-31T22:38:04.698425Z'
  snapshot_sha256: 5eaa160fde3bbb0cab38a7e921a314e604ff2e55edc9174dcdc2c800bb428660
  support: supports
- evidence_id: sch9-short
  kind: primary_source
  reference: PMID:23226203 https://pmc.ncbi.nlm.nih.gov/articles/PMC3511487/
  locator: Figure 6, horizontal labels and legend. Methods on lipid measurements.
  summary: The earlier CG379 study reports whole-cell responses to acetic acid at
    200 minutes. It plots C16 and C18 phytoceramides and the α-hydroxy C20 species.
    The latter rose variably in wild type. Neither deletion strain showed that rise.
    This panel cannot identify a C26 response.
  accessed_at: '2026-12-31T22:38:04.698425Z'
  snapshot_sha256: 2b880bca84a83ee2c10edda98f574181a350f7eabccf821d0978d9365d3f1e5c
  support: supports
- evidence_id: sch9-age
  kind: primary_source
  reference: PMID:21707788 https://pmc.ncbi.nlm.nih.gov/articles/PMC3133821/
  locator: Table 1, Figure 3 legend and Methods on sphingolipid analysis.
  summary: The isc1 deletion strain derives from BY4741. Post-diauxic cells aged in
    water. The authors normalized whole-cell lipid amounts to total lipid phosphate.
    Figure 3 distinguishes the C26 species in panels B and D from the totals in A,
    C and E.
  accessed_at: '2026-12-31T22:38:04.698425Z'
  snapshot_sha256: 70786054bd1e95206d41d00503e85724be83f1221879b02f29a219ed04ec7d1e
  support: supports
- evidence_id: sch9-increase
  kind: primary_source
  reference: PMID:21707788 https://pmc.ncbi.nlm.nih.gov/articles/PMC3133821/
  locator: Results on chronological aging, paragraph citing Figure 3A–D and Tables
    S1–S2.
  summary: By day 10 the isc1 mutant had more C26 dihydroceramide and C26 phytoceramide
    than aged wild type. The 1.5-fold and 2.8-fold increases refer to total dihydroceramides
    and phytoceramides. The text groups individual increases across several species.
  accessed_at: '2026-12-31T22:38:04.698425Z'
  snapshot_sha256: 70786054bd1e95206d41d00503e85724be83f1221879b02f29a219ed04ec7d1e
  support: supports
- evidence_id: sch9-decrease
  kind: primary_source
  reference: PMID:21707788 https://pmc.ncbi.nlm.nih.gov/articles/PMC3133821/
  locator: Results on chronological aging, paragraph citing Table S3 and Figure 3E.
  summary: At day 10 the authors report a fourfold decrease in α-hydroxy C26 phytoceramide
    in the isc1 mutant relative to wild type. Total α-hydroxyphytoceramides were twofold
    lower despite a 3.8-fold rise from the mutant baseline. Figure 3E shows the class
    total.
  accessed_at: '2026-12-31T22:38:04.698425Z'
  snapshot_sha256: 70786054bd1e95206d41d00503e85724be83f1221879b02f29a219ed04ec7d1e
  support: supports
- evidence_id: sch9-sw3
  kind: primary_source
  reference: PMID:24196832 https://pmc-oa-opendata.s3.amazonaws.com/PMC3873890.1/196fig3.jpg
  locator: Figure 3A, C and D, bar heights and axes
  summary: The C26 pairs in panels C and D have different vertical scales. Both means
    are lower in the mutant. Panel A shows more free bases. The phosphate of dihydrosphingosine
    lies below detection.
  accessed_at: '2026-12-31T22:38:04.698425Z'
  snapshot_sha256: 893d5d611568b1279d1febc6ff02961ff4c124bcb0b95b322c12444cb648cf81
  support: context_only
- evidence_id: sch9-sw4
  kind: primary_source
  reference: PMID:24196832 https://pmc-oa-opendata.s3.amazonaws.com/PMC3873890.1/196fig4.jpg
  locator: Figure 4C–E, normalized immunoblot comparisons
  summary: The deletion comparisons for both ceramidases carry single stars. Only
    the wild-type Ydc1 rapamycin comparison among those two ceramidases uses the P
    < 0.1 symbol.
  accessed_at: '2026-12-31T22:38:04.698425Z'
  snapshot_sha256: 2ccd8ef2eaa7e8da461268ed1e4c85d0ddcce9cb790bb0d59655ebde7ec5eb22
  support: context_only
- evidence_id: sch9-sw5
  kind: primary_source
  reference: PMID:24196832 https://pmc-oa-opendata.s3.amazonaws.com/PMC3873890.1/196fig5.jpg
  locator: Figure 5A–C, promoter activity
  summary: Panel A compares basal activities across strains. Panels B and C compare
    drug treatment within each strain. Their scales differ. The response in wild type
    is absent in the two deletion reporters.
  accessed_at: '2026-12-31T22:38:04.698425Z'
  snapshot_sha256: ced530dbffd29fc90dca23d457f339a202f7ea1ac84aee92b309e0f99cd55ee9
  support: context_only
- evidence_id: sch9-sw6
  kind: primary_source
  reference: PMID:24196832 https://pmc-oa-opendata.s3.amazonaws.com/PMC3873890.1/196fig6.jpg
  locator: Figure 6, promoter complementation
  summary: The lower plots expand the scale for three groups already shown above.
    The wild-type allele restores induction in both reporter strains. I counted each
    comparison once.
  accessed_at: '2026-12-31T22:38:04.698425Z'
  snapshot_sha256: cdc5daaad67f452ecf3a63465c18bd1d79c7ff5b44cd2674d248f835622b1804
  support: context_only
- evidence_id: sch9-sw8
  kind: primary_source
  reference: PMID:24196832 https://pmc-oa-opendata.s3.amazonaws.com/PMC3873890.1/196fig8.jpg
  locator: Figure 8, panels A and B
  summary: Postdiauxic ER overlap increased by 33.6 percentage points in the deletion.
    Overlap with mitochondria fell by 35.3 points in a separate comparison. These
    percentages describe cells scored with each marker.
  accessed_at: '2026-12-31T22:38:04.698425Z'
  snapshot_sha256: dfb95437b7e4c79d80d87392590d48b4ff7828c9e25897f3400da12c7c92e463
  support: context_only
- evidence_id: sch9-acid6
  kind: primary_source
  reference: PMID:23226203 https://pmc-oa-opendata.s3.amazonaws.com/PMC3511487.1/pone.0048571.g006.jpg
  locator: Figure 6, final three groups
  summary: The two nonhydroxylated phytoceramides have C16 and C18 acyl chains. The
    α-hydroxylated C20 group spans a break in the vertical axis. No C26 measurement
    appears in these groups.
  accessed_at: '2026-12-31T22:38:04.698425Z'
  snapshot_sha256: 0a50cf9c002537488ce5636ea554dd6dc235f15d6d16ddd25d9f092b9e9c2f7d
  support: context_only
- evidence_id: cwh43-id
  kind: database
  reference: UniProtKB:P25618 https://www.uniprot.org/uniprotkb/P25618/entry
  locator: Entry P25618, genes[0], organism, sequence and cross-reference 20 (zero-based).
  summary: The reviewed S288C sequence has 953 residues. CWH43 maps to YCR017C and
    SGD S000000610 in taxon 559292. Residue 802 is histidine.
  accessed_at: '2027-01-01T03:48:24.241429Z'
  snapshot_sha256: f6eeb965ec8bdb965a69a196115df6df590d8dd7399603d1b2f99b034d34fdad
  support: supports
- evidence_id: cwh43-er
  kind: database
  reference: UniProtKB:P25618 https://www.uniprot.org/uniprotkb/P25618/entry
  locator: Subcellular location comment and GO cross-reference GO:0005789.
  summary: The entry lists a multipass protein in the ER and cell membranes. The GO
    link to ER membrane derives electronically from the subcellular annotation.
  accessed_at: '2027-01-01T03:48:24.241429Z'
  snapshot_sha256: f6eeb965ec8bdb965a69a196115df6df590d8dd7399603d1b2f99b034d34fdad
  support: supports
- evidence_id: cwh43-scope
  kind: authority
  reference: GO:0120574 https://www.ebi.ac.uk/QuickGO/term/GO:0120574
  locator: GO:0120574, aspect, definition and obsolescence flag.
  summary: The active biological process concerns changes to a GPI anchor after its
    attachment to protein. It does not specify a donor or a catalytic mechanism.
  accessed_at: '2027-01-01T03:48:24.241429Z'
  snapshot_sha256: eb9b8ee0c321c84a9d98c7941d78fa9d3aba7bb4dc1d84e7391ab010baa2a340
  support: supports
- evidence_id: cwh43-loss
  kind: primary_source
  reference: PMID:17761529 https://pubmed.ncbi.nlm.nih.gov/17761529/
  locator: Abstract, CWH43 disruption and split protein comparisons.
  summary: Umemura and colleagues report saturated and lyso forms of phosphatidylinositol
    in the mutant anchors but no inositolphosphorylceramides. They found the C-terminal
    region necessary for ceramide remodeling and the N-terminal region stimulatory.
  accessed_at: '2027-01-01T03:48:24.241429Z'
  snapshot_sha256: f9e3e480c73cdcac5de93a3506269e3e0db9e11aa0b97e464716e7651a23250b
  support: supports
- evidence_id: cwh43-separate
  kind: primary_source
  reference: PMID:17714445 https://pubmed.ncbi.nlm.nih.gov/17714445/
  locator: Abstract, CWH43 deletion and His802 result.
  summary: Ghugtyal and colleagues report loss of ceramide anchors after CWH43 deletion
    despite continued exchange of C18 for C26 on diacylglycerol anchors. They identify
    His802 as necessary for ceramide remodeling. This result does not establish the
    chemistry of the residue.
  accessed_at: '2027-01-01T03:48:24.241429Z'
  snapshot_sha256: 03161e66a00877b6116221802955f62eca930f09e158a5ecbf2980c858d60671
  support: supports
- evidence_id: cwh43-strains
  kind: primary_source
  reference: PMID:19074599 https://pmc.ncbi.nlm.nih.gov/articles/PMC2653239/
  locator: Methods, strains. Figure 5A legend, lanes 1–4.
  summary: The paper places the single CWH43 and SUR2 deletions in BY4741 or BY4742
    without assigning each to one parent. The wild-type microsomes in Figure 5 came
    from X2180. The complementation test restored Cwh43 from a plasmid in the deletion
    strain.
  accessed_at: '2027-01-01T03:48:24.241429Z'
  snapshot_sha256: e6f5a99a062ec07a7373fa81145e2fdddb85ca6fc83e8864f45a5d8b541f0a99
  support: supports
- evidence_id: cwh43-rescue
  kind: primary_source
  reference: PMID:19074599 https://pmc.ncbi.nlm.nih.gov/articles/PMC2653239/
  locator: Figure 5A, lanes 1, 3 and 4. Results on Cwh43.
  summary: Labeled dihydrosphingosine marked multiple proteins in wild-type microsomes.
    The deletion lane lost detectable protein labeling. Plasmid pCWH43 restored part
    of the signal. The report of full restoration in intact cells has no panel here.
  accessed_at: '2027-01-01T03:48:24.241429Z'
  snapshot_sha256: e6f5a99a062ec07a7373fa81145e2fdddb85ca6fc83e8864f45a5d8b541f0a99
  support: supports
- evidence_id: cwh43-pool
  kind: primary_source
  reference: PMID:19074599 https://pmc.ncbi.nlm.nih.gov/articles/PMC2653239/
  locator: Figure 5B, extracts from reactions 1 and 3 of panel A.
  summary: Both wild-type and cwh43 deletion microsomes made labeled ceramides. The
    lipid bands persisted after mild base treatment even in the preparation that lacked
    protein labeling.
  accessed_at: '2027-01-01T03:48:24.241429Z'
  snapshot_sha256: e6f5a99a062ec07a7373fa81145e2fdddb85ca6fc83e8864f45a5d8b541f0a99
  support: supports
- evidence_id: cwh43-bases
  kind: primary_source
  reference: PMID:19074599 https://pmc.ncbi.nlm.nih.gov/articles/PMC2653239/
  locator: Figure 3A, lanes 1–5 and Results on intact cells.
  summary: After release from anchor peptides, the main IPC/B band persisted without
    Scs7 but disappeared without Sur2. The sur2 mutant showed a faster IPC/A band.
    Lane 1 contains free lipids. Lane 5 omits the release step. This comparison supports
    a hydroxylated base in IPC/B.
  accessed_at: '2027-01-01T03:48:24.241429Z'
  snapshot_sha256: e6f5a99a062ec07a7373fa81145e2fdddb85ca6fc83e8864f45a5d8b541f0a99
  support: supports
- evidence_id: cwh43-micro
  kind: primary_source
  reference: PMID:19074599 https://pmc.ncbi.nlm.nih.gov/articles/PMC2653239/
  locator: Figures 3B–C and 4B, especially Figure 3C lanes 2–5 and Figure 4B lanes
    4 and 7.
  summary: Wild-type microsomes produced two base-resistant anchor bands from labeled
    dihydrosphingosine. The sur2 deletion retained IPC/A and lost IPC/B. Acid released
    mostly dihydrosphingosine with traces of phytosphingosine only in wild type. The
    authors caution that acid can destroy phytosphingosine.
  accessed_at: '2027-01-01T03:48:24.241429Z'
  snapshot_sha256: e6f5a99a062ec07a7373fa81145e2fdddb85ca6fc83e8864f45a5d8b541f0a99
  support: supports
- evidence_id: cwh43-site
  kind: primary_source
  reference: PMID:19074599 https://pmc.ncbi.nlm.nih.gov/articles/PMC2653239/
  locator: Figure 1 and Results introducing the anchor lipid classes before Figure
    3.
  summary: The authors place formation of the IPC/B anchor in the ER and distinguish
    a later IPC/C form associated with the Golgi. These compartment assignments draw
    on earlier work. The microsomal assay alone does not localize each product.
  accessed_at: '2027-01-01T03:48:24.241429Z'
  snapshot_sha256: e6f5a99a062ec07a7373fa81145e2fdddb85ca6fc83e8864f45a5d8b541f0a99
  support: supports
- evidence_id: cwh43-acyl
  kind: primary_source
  reference: PMID:19074599 https://pmc.ncbi.nlm.nih.gov/articles/PMC2653239/
  locator: Figure 8A bars 5–6 and 8B bars 8–9. Results on CoA and ATP.
  summary: With ATP and CoA omitted, adding C26:0-CoA raised labeling of anchor peptides
    from about 65% of the standard to near the standard in both panels. The authors
    report little effect when adding it to the complete assay. The tracer follows
    the base.
  accessed_at: '2027-01-01T03:48:24.241429Z'
  snapshot_sha256: e6f5a99a062ec07a7373fa81145e2fdddb85ca6fc83e8864f45a5d8b541f0a99
  support: supports
- evidence_id: cwh43-depletion
  kind: primary_source
  reference: PMID:19074599 https://pmc.ncbi.nlm.nih.gov/articles/PMC2653239/
  locator: Figure 9, bars 3–9, graph and caption.
  summary: After cerulenin exposure, omitting ATP or CoA reduced incorporation. With
    ATP present and CoA omitted, the higher C26:0-CoA addition gave more labeling
    than the lower one in bars 8 and 9. The duplicate assays measured label in anchor
    peptides relative to the standard.
  accessed_at: '2027-01-01T03:48:24.241429Z'
  snapshot_sha256: e6f5a99a062ec07a7373fa81145e2fdddb85ca6fc83e8864f45a5d8b541f0a99
  support: supports
- evidence_id: cwh43-anchors
  kind: primary_source
  reference: PMID:21173150 https://pmc.ncbi.nlm.nih.gov/articles/PMC3057787/
  locator: Figure 3, lanes 2, 6 and 8, legend and accompanying Results.
  summary: In W4Δ.SLC1-1, IPC-3 and IPC-4 together accounted for 41% of the label
    in released anchor lipids. The corresponding shares were 45% for W4Δ.LAC1 and
    69% for SJ21R. The authors assign these bands to phytoceramide with C26:0 or hydroxylated
    C26:0, respectively. Mobility does not resolve stereochemistry.
  accessed_at: '2027-01-01T03:48:24.241429Z'
  snapshot_sha256: d54c71a83227f73a051725ecb4bde70e0eee17ad7eb684d53b532c8006af0691
  support: supports
- evidence_id: cwh43-control
  kind: primary_source
  reference: PMID:21173150 https://pmc.ncbi.nlm.nih.gov/articles/PMC3057787/
  locator: Figure 3, lanes 1 and 7–9. Discussion comparing free IPCs with GPI anchors.
  summary: Lane 1 shows free lipids. The lcb1 mutant in lane 7 yielded pG1 alone.
    The SJ21R control without nitrous acid in lane 9 lacked the bands released in
    lane 8. The authors report a much larger fall in free IPC than in ceramide anchors
    after loss of the four known synthases.
  accessed_at: '2027-01-01T03:48:24.241429Z'
  snapshot_sha256: d54c71a83227f73a051725ecb4bde70e0eee17ad7eb684d53b532c8006af0691
  support: supports
- evidence_id: cwh43-inc3
  kind: primary_source
  reference: PMID:19074599 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fae5/2653239/312f76369926/zek0030932910003.jpg
  locator: Figure 3A and C, bands alongside the free-lipid standard
  summary: Panel A compares intact cells. IPC/B persists in lane 2 and disappears
    in lane 3. Panel C shows only the faster of the two main bands in the sur2 deletion
    lanes 4 and 5.
  accessed_at: '2027-01-01T03:48:24.241429Z'
  snapshot_sha256: d3b7f0c8ce8c37b1720308df0d3e5d8378dec4c0539fd012551b134b08031a06
  support: context_only
- evidence_id: cwh43-inc4
  kind: primary_source
  reference: PMID:19074599 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fae5/2653239/1ffe715db63d/zek0030932910004.jpg
  locator: Figure 4B, lanes 4 and 7
  summary: Acid hydrolysis of the wild-type products yielded a faint phytosphingosine
    signal below the intense dihydrosphingosine spot. The sur2 lane lacked that lower
    signal. Degradation during hydrolysis limits quantitation.
  accessed_at: '2027-01-01T03:48:24.241429Z'
  snapshot_sha256: 0c7ff845eb8556b93ecf58905b2c443ed1232285841e5b236d6ffee4bf866bb5
  support: context_only
- evidence_id: cwh43-inc5
  kind: primary_source
  reference: PMID:19074599 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fae5/2653239/353529a91f88/zek0030932910005.jpg
  locator: Figure 5A lanes 1, 3 and 4 and matched lipid extracts in B
  summary: The cwh43 deletion loses the protein pattern. The complemented lane restores
    part of it. Ceramide bands remain visible in the lipid extract from the deletion
    reaction.
  accessed_at: '2027-01-01T03:48:24.241429Z'
  snapshot_sha256: c7e7c40fc4c3e2623815fe2c058c058dc4ab3adf2ecabfd1967e0834bc7d2e31
  support: context_only
- evidence_id: cwh43-inc8
  kind: primary_source
  reference: PMID:19074599 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fae5/2653239/5400f2138408/zek0030932910008.jpg
  locator: Figure 8A bars 5–6 and B bars 8–9
  summary: Both pairs lack ATP and CoA. The acyl-CoA addition brings the signal close
    to the standard. Each vertical scale reports incorporation relative to the standard.
  accessed_at: '2027-01-01T03:48:24.241429Z'
  snapshot_sha256: 6866d817428a3c1166a304128011ebf2381f70b3f3abc1ab3b03729d74fb70df
  support: context_only
- evidence_id: cwh43-inc9
  kind: primary_source
  reference: PMID:19074599 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fae5/2653239/b6380c74afcf/zek0030932910009.jpg
  locator: Figure 9, condition rows for bars 8 and 9
  summary: The two bars share ATP addition and CoA omission after cerulenin exposure.
    The higher acyl-CoA addition gives more labeling. These bars do not track transfer
    of the acyl chain.
  accessed_at: '2027-01-01T03:48:24.241429Z'
  snapshot_sha256: 8228461909ab1df7de052f99a5f26ae0abb86885d8fde299fa3c74f94d8097db
  support: context_only
- evidence_id: cwh43-fig3
  kind: primary_source
  reference: PMID:21173150 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1571/3057787/bfca652f2a44/zbc0131151720003.jpg
  locator: Figure 3, lanes 1–2 and 6–9, label totals and IPC percentages
  summary: The anchor totals in lanes 2 and 6 are 151 and 251 thousand counts per
    minute. Their IPC shares of 41% and 45% do not imply equal amounts. Lane 1 contains
    free lipids. Lane 9 controls release from SJ21R peptides.
  accessed_at: '2027-01-01T03:48:24.241429Z'
  snapshot_sha256: a3b87d02714fb8f853e041d8fdd253791289ff55af2c836518adb9e113ff1c59
  support: context_only
- evidence_id: ipc-isomers-elo2
  kind: database
  reference: UniProtKB:P25358 https://rest.uniprot.org/uniprotkb/P25358.json
  locator: '#/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/24 and #/comments/0.'
  summary: The S288C entry links ELO2 at YCR034W to SGD S000000630. It places the
    protein in the microsomal fatty acid elongation system. The sequence reference
    identifies the gene product in the deletion comparison.
  accessed_at: '2027-01-01T08:17:21.425136Z'
  snapshot_sha256: 009778014668c32578011313de27b915ffa7dd6a612788ccc83e6ebae0f05fa0
  support: supports
- evidence_id: ipc-isomers-elo3
  kind: database
  reference: UniProtKB:P40319 https://rest.uniprot.org/uniprotkb/P40319.json
  locator: '#/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/26 and #/comments/0.'
  summary: The S288C entry links ELO3 at YLR372W to SGD S000004364. It places the
    protein in the microsomal fatty acid elongation system. The sequence reference
    identifies the gene product in the deletion comparison.
  accessed_at: '2027-01-01T08:17:21.425136Z'
  snapshot_sha256: d3332c19939a453443371b812b44ff01a387b85c557a2134ec486e913cc629cf
  support: supports
- evidence_id: ipc-isomers-sites
  kind: primary_source
  reference: PMID:16498600 https://publications.mpi-cbg.de/Ejsing_2006_572.pdf
  locator: Experimental section, strains. Results for Figures 2 and 3. Compare Ejsing,
    dissertation, page 89.
  summary: RH690-15D supplied the wild-type extract. The single deletions of SCS7,
    SUR2 and ELO3 were in BY4741. The authors list the double deletion separately.
    The comparison identifies selected molecular species across different strains.
  accessed_at: '2027-01-01T08:17:21.425136Z'
  snapshot_sha256: 7a7b9e3720246d5250c74b5405c75e64eff4b3e48dd47443efd9a312786291d9
  support: supports
- evidence_id: ipc-isomers-wt
  kind: primary_source
  reference: PMID:16498600 https://publications.mpi-cbg.de/Ejsing_2006_572.pdf
  locator: Figure 2B–D, IPC 44:0;4 and the ceramide phosphate fragments. Compare dissertation
    Figure 24.
  summary: The wild-type ion at m/z 952.6897 yielded a base fragment at 378.2412 and
    a hydroxyacyl fragment at 411.3840. The authors assigned a C18 phytosphingosine
    base and a monohydroxylated C26 chain. The fragments do not specify the configuration
    of acyl C2.
  accessed_at: '2027-01-01T08:17:21.425136Z'
  snapshot_sha256: 7a7b9e3720246d5250c74b5405c75e64eff4b3e48dd47443efd9a312786291d9
  support: supports
- evidence_id: ipc-isomers-scs
  kind: primary_source
  reference: PMID:16498600 https://publications.mpi-cbg.de/Ejsing_2006_572.pdf
  locator: Figure 3A–B, IPC 44:0;3 and accompanying Results. Compare dissertation
    Figure 25 on page 57.
  summary: The scs7Δ precursor at m/z 936.6937 yielded base fragments at 378.2412
    and 360.2307 and an acyl ion at 395.3887. The assignment retains the three hydroxyls
    of the C18 base and lacks the extra oxygen on the C26 chain.
  accessed_at: '2027-01-01T08:17:21.425136Z'
  snapshot_sha256: 7a7b9e3720246d5250c74b5405c75e64eff4b3e48dd47443efd9a312786291d9
  support: supports
- evidence_id: ipc-isomers-sur
  kind: primary_source
  reference: PMID:16498600 https://publications.mpi-cbg.de/Ejsing_2006_572.pdf
  locator: Results immediately after Figure 3, four IPC backbones and Table 1. Compare
    dissertation pages 57–58.
  summary: The authors also identify IPC 18:0;2/26:0;1 in sur2Δ and IPC 18:0;2/26:0;0
    in the double deletion. The individual spectra for these two assignments are not
    shown. The single mutants yield different placements of the same total of three
    hydroxyl groups.
  accessed_at: '2027-01-01T08:17:21.425136Z'
  snapshot_sha256: 7a7b9e3720246d5250c74b5405c75e64eff4b3e48dd47443efd9a312786291d9
  support: supports
- evidence_id: ipc-isomers-series
  kind: primary_source
  reference: PMID:16498600 https://publications.mpi-cbg.de/Ejsing_2006_572.pdf
  locator: Table 2, S. cerevisiae rows for IPC, MIPC and M(IP)₂C. Compare dissertation
    Table 6.
  summary: The relative signals for the 44:0;4 and 46:0;4 species were 100 and 63
    for IPC, 100 and 80 for MIPC and 91 and 100 for M(IP)₂C. Each class has its own
    maximum. These are summed compositions and within-class intensities.
  accessed_at: '2027-01-01T08:17:21.425136Z'
  snapshot_sha256: 7a7b9e3720246d5250c74b5405c75e64eff4b3e48dd47443efd9a312786291d9
  support: supports
- evidence_id: ipc-isomers-short
  kind: primary_source
  reference: PMID:16498600 https://publications.mpi-cbg.de/Ejsing_2006_572.pdf
  locator: Results for Figure 2, comparison with the elo3Δ IPC. Compare dissertation
    pages 55–56.
  summary: The authors assigned IPC 18:0;3/22:0;1 in elo3Δ. It retained the C18 base
    fragments of the wild-type C26 example while the acyl chain was shorter. Selection
    of one precursor for fragmentation does not quantify its share of the pool.
  accessed_at: '2027-01-01T08:17:21.425136Z'
  snapshot_sha256: 7a7b9e3720246d5250c74b5405c75e64eff4b3e48dd47443efd9a312786291d9
  support: supports
- evidence_id: ipc-isomers-background
  kind: primary_source
  reference: PMID:24875539 https://pmc.ncbi.nlm.nih.gov/articles/PMC4076083/
  locator: Table 1, KA31-1A, SUY12, SUY16 and SUY359. Figure 1A–B, lanes 1–4.
  summary: The authors compared the parent KA31-1A with derivatives lacking Sur2,
    Scs7 or both. In the pathway diagram, B carries a hydroxyl at base C4 and B′ carries
    one at acyl C2. The chromatogram labels the shared migration region B/B′.
  accessed_at: '2027-01-01T08:17:21.425136Z'
  snapshot_sha256: f55f73fb77a7908178e8b221e1444448e1f12e853e0b98270f77dad7b68e3be7
  support: supports
- evidence_id: ipc-isomers-single
  kind: primary_source
  reference: PMID:24875539 https://pmc.ncbi.nlm.nih.gov/articles/PMC4076083/
  locator: Figure 1B, first four lanes, and first paragraph of Results.
  summary: The authors assign the complex lipid forms A and B′ to sur2Δ, A and B to
    scs7Δ and only A to the double deletion. These assignments use the genotypes as
    well as migration. The shared band alone cannot distinguish the two positions.
  accessed_at: '2027-01-01T08:17:21.425136Z'
  snapshot_sha256: f55f73fb77a7908178e8b221e1444448e1f12e853e0b98270f77dad7b68e3be7
  support: supports
- evidence_id: ipc-isomers-controls
  kind: primary_source
  reference: PMID:24875539 https://pmc.ncbi.nlm.nih.gov/articles/PMC4076083/
  locator: Table 1 and Figure 1B, SUY65, SUY401, SUY54 and SUY434, lanes 5–8.
  summary: Without Csg1 and Csh1 the authors detected IPC but neither mannosylated
    class. Additional loss of Sur2 left IPC-A and IPC-B′, loss of Scs7 left IPC-A
    and IPC-B, and loss of both left IPC-A alone.
  accessed_at: '2027-01-01T08:17:21.425136Z'
  snapshot_sha256: f55f73fb77a7908178e8b221e1444448e1f12e853e0b98270f77dad7b68e3be7
  support: supports
- evidence_id: ipc-isomers-totals
  kind: primary_source
  reference: PMID:24875539 https://pmc.ncbi.nlm.nih.gov/articles/PMC4076083/
  locator: Figure 1B–C, alkaline treatment, detection, combined densitometry and Results.
  summary: The authors quantified the sum of IPC, MIPC and M(IP)₂C after mild alkaline
    treatment and chromatography. This combined measure was similar across the eight
    strains. A similar total leaves changes in individual forms unresolved.
  accessed_at: '2027-01-01T08:17:21.425136Z'
  snapshot_sha256: f55f73fb77a7908178e8b221e1444448e1f12e853e0b98270f77dad7b68e3be7
  support: supports
- evidence_id: ipc-isomers-ipc
  kind: database
  reference: CHEBI:60245 https://www.ebi.ac.uk/chebi/backend/api/public/compound/60245/
  locator: '#/definition and #/default_structure/smiles, variable substituents.'
  summary: The ChEBI class inositol phosphoceramide permits variation in both the
    base and fatty acyl group. Its head group identifies the class without specifying
    either chain.
  accessed_at: '2027-01-01T08:17:21.425136Z'
  snapshot_sha256: d8ac2a71919c2bef24a8b792fdfefced85002be676fbb905b32ea71c53e07bdf
  support: supports
- evidence_id: ipc-isomers-mipc
  kind: database
  reference: CHEBI:25168 https://www.ebi.ac.uk/chebi/backend/api/public/compound/25168/
  locator: '#/definition and #/default_structure/smiles, variable substituents.'
  summary: The ChEBI class mannosylinositol phosphorylceramide permits variation in
    both the base and fatty acyl group. Its head group identifies the class without
    specifying either chain.
  accessed_at: '2027-01-01T08:17:21.425136Z'
  snapshot_sha256: 4822adb40b8279a12cf4f8969036725aaff8c6d1037d28e9b4aad047136bc380
  support: supports
- evidence_id: ipc-isomers-di
  kind: database
  reference: CHEBI:62682 https://www.ebi.ac.uk/chebi/backend/api/public/compound/62682/
  locator: '#/definition and #/default_structure/smiles, variable substituents.'
  summary: The ChEBI class inositol phosphomannosylinositol phosphoceramide permits
    variation in both the base and fatty acyl group. Its head group identifies the
    class without specifying either chain.
  accessed_at: '2027-01-01T08:17:21.425136Z'
  snapshot_sha256: 6e6c36e1b1a3233ed0b47d176223e8e103868be50ad33888795651ae42ead295
  support: supports
- evidence_id: ipc-isomers-wtpool
  kind: primary_source
  reference: PMID:19174513 https://faculty.fiu.edu/~noriegaf/Papers%20Proteomics/shotgun%20lipidomics%20PNAS.pdf
  locator: Page 2138, wild-type lipidome, Figure 3 and legend.
  summary: In BY4741 at 24 °C, M(IP)₂C 18:0;3/26:0;1 accounted for 8.9 mol% of the
    lipidome. The corresponding ceramide, IPC and MIPC were 128, 14 and 6 times less
    abundant, respectively. These are steady-state pools.
  accessed_at: '2027-01-01T08:17:21.425136Z'
  snapshot_sha256: be23ec49d605603b62dde458371034349076036bbefe6e68c6c62012abeebd9f
  support: supports
- evidence_id: ipc-isomers-temperature
  kind: primary_source
  reference: PMID:19174513 https://faculty.fiu.edu/~noriegaf/Papers%20Proteomics/shotgun%20lipidomics%20PNAS.pdf
  locator: Page 2138, temperature comparison immediately before the elongation analysis.
  summary: The authors report an 18-fold increase in M(IP)₂C 20:0;3/26:0;1 at 37 °C
    relative to 24 °C. This species has a longer base than the C18 example. The comparison
    cannot resolve a difference between studies using different strains and methods.
  accessed_at: '2027-01-01T08:17:21.425136Z'
  snapshot_sha256: be23ec49d605603b62dde458371034349076036bbefe6e68c6c62012abeebd9f
  support: supports
- evidence_id: ipc-isomers-classes
  kind: primary_source
  reference: PMID:19174513 https://faculty.fiu.edu/~noriegaf/Papers%20Proteomics/shotgun%20lipidomics%20PNAS.pdf
  locator: Page 2139, Figure 4A and Results on the two elongase deletions.
  summary: Compared with BY4741, elo2Δ and elo3Δ cells contained less MIPC and M(IP)₂C
    and accumulated 2.4 to 9.0 times as much IPC. Panel A reports each lipid class
    as a proportion of the lipidome. Panel B reports composition within a class.
  accessed_at: '2027-01-01T08:17:21.425136Z'
  snapshot_sha256: be23ec49d605603b62dde458371034349076036bbefe6e68c6c62012abeebd9f
  support: supports
- evidence_id: ipc-isomers-e2ipc
  kind: primary_source
  reference: PMID:19174513 https://faculty.fiu.edu/~noriegaf/Papers%20Proteomics/shotgun%20lipidomics%20PNAS.pdf
  locator: Page 2139, Figure 4B, left panel, blue bars.
  summary: The elo2Δ cells contained IPC with an 18:0;3 base and shorter 16:0;0 or
    18:0;0 acyl groups. The authors found no corresponding mannosylated products.
    The comparison measures cellular abundance and leaves individual enzyme rates
    open.
  accessed_at: '2027-01-01T08:17:21.425136Z'
  snapshot_sha256: be23ec49d605603b62dde458371034349076036bbefe6e68c6c62012abeebd9f
  support: supports
- evidence_id: ipc-isomers-e2other
  kind: primary_source
  reference: PMID:19174513 https://faculty.fiu.edu/~noriegaf/Papers%20Proteomics/shotgun%20lipidomics%20PNAS.pdf
  locator: Page 2139, Figure 4B, center and right panels, blue bars.
  summary: With ELO2 deleted, 18:0;3/26:0;1 remained the most abundant species in
    each of MIPC and M(IP)₂C. The relative proportions differ between the two classes.
  accessed_at: '2027-01-01T08:17:21.425136Z'
  snapshot_sha256: be23ec49d605603b62dde458371034349076036bbefe6e68c6c62012abeebd9f
  support: supports
- evidence_id: ipc-isomers-e3ipc
  kind: primary_source
  reference: PMID:19174513 https://faculty.fiu.edu/~noriegaf/Papers%20Proteomics/shotgun%20lipidomics%20PNAS.pdf
  locator: Page 2139, Figure 4B, left panel, cyan bars and Results below the plot.
  summary: IPC 18:0;3/22:0;1 gave the largest share of IPC in elo3Δ. The peak represents
    a shorter acyl chain than the dominant C26 form in wild type. The hydroxyl count
    does not establish the configuration at acyl C2.
  accessed_at: '2027-01-01T08:17:21.425136Z'
  snapshot_sha256: be23ec49d605603b62dde458371034349076036bbefe6e68c6c62012abeebd9f
  support: supports
- evidence_id: ipc-isomers-e3plot
  kind: primary_source
  reference: PMID:19174513 https://faculty.fiu.edu/~noriegaf/Papers%20Proteomics/shotgun%20lipidomics%20PNAS.pdf
  locator: Page 2139, Figure 4B, center panel, cyan bars for MIPC 18:0;3/22:0;1 and
    18:0;3/24:0;1.
  summary: The longer cyan bar aligns with the C22 row and reaches approximately 72%
    of MIPC. The C24 bar reaches about 28%. This order disagrees with the statement
    in the Results.
  accessed_at: '2027-01-01T08:17:21.425136Z'
  snapshot_sha256: be23ec49d605603b62dde458371034349076036bbefe6e68c6c62012abeebd9f
  support: supports
- evidence_id: ipc-isomers-e3text
  kind: primary_source
  reference: PMID:19174513 https://faculty.fiu.edu/~noriegaf/Papers%20Proteomics/shotgun%20lipidomics%20PNAS.pdf
  locator: Page 2139, final lines of the left column continuing at the top of the
    right column. Compare Figure 4B.
  summary: The text names 18:0;3/24:0;1 as the predominant species of both MIPC and
    M(IP)₂C in elo3Δ. The right panel supports that reading for M(IP)₂C. The middle
    panel gives the larger MIPC share to 18:0;3/22:0;1.
  accessed_at: '2027-01-01T08:17:21.425136Z'
  snapshot_sha256: be23ec49d605603b62dde458371034349076036bbefe6e68c6c62012abeebd9f
  support: supports
- evidence_id: ipc-isomers-e3di
  kind: primary_source
  reference: PMID:19174513 https://faculty.fiu.edu/~noriegaf/Papers%20Proteomics/shotgun%20lipidomics%20PNAS.pdf
  locator: Page 2139, Figure 4B, right panel, cyan bars.
  summary: The largest M(IP)₂C share in elo3Δ corresponds to 18:0;3/24:0;1. A substantial
    18:0;3/22:0;1 signal is also visible. These proportions refer only to molecules
    within this class.
  accessed_at: '2027-01-01T08:17:21.425136Z'
  snapshot_sha256: be23ec49d605603b62dde458371034349076036bbefe6e68c6c62012abeebd9f
  support: supports
- evidence_id: ipc-isomers-sheet
  kind: primary_source
  reference: PMID:36638172 https://pmc.ncbi.nlm.nih.gov/articles/PMC9839339/
  locator: Figure 5 and yeast strains. Dataset archive, add8579_Dataset_S3.xlsx, pmol
    data and molp data, row 2. Compare supplemental dataset list.
  summary: The workbook labeled S3 contains the untreated WT-A, WT-B, Elo3-A and Elo3-B
    columns and separate aureobasidin A samples. The supplement list puts this comparison
    under S2. I used the workbook headers and kept blank cells distinct from measured
    values.
  accessed_at: '2027-01-01T08:17:21.425136Z'
  snapshot_sha256: 8dc95df3ac3c940748c58222c394521b261111a932561600b11762fe59f29e5b
  support: supports
- evidence_id: ipc-isomers-s3ipc
  kind: primary_source
  reference: PMID:36638172 https://pmc.ncbi.nlm.nih.gov/articles/PMC9839339/
  locator: Dataset archive, S3, molp data, D–E and H–I, rows 162, 165 and 169.
  summary: Mean IPC 44:0;4 fell from 1.1174 to 0.0158 mol% between the two untreated
    wild-type and two elo3Δ samples. IPC 40:0;4 averaged 1.0873 mol% in the mutant.
    The labels give total carbons without specifying how they divide between the chains.
  accessed_at: '2027-01-01T08:17:21.425136Z'
  snapshot_sha256: 8dc95df3ac3c940748c58222c394521b261111a932561600b11762fe59f29e5b
  support: supports
- evidence_id: ipc-isomers-s3mi
  kind: primary_source
  reference: PMID:36638172 https://pmc.ncbi.nlm.nih.gov/articles/PMC9839339/
  locator: Dataset archive, S3, molp data, D–E and H–I, rows 220, 222 and 224. Compare
    subspecies (mol%), D224.
  summary: MIPC 40:0;4 exceeded 42:0;4 in both untreated elo3Δ samples. The means
    were 0.0357 and 0.0317 mol%. Both raw mutant cells for 44:0;4 were blank despite
    a zero in the summary. The sums do not identify the acyl lengths independently.
  accessed_at: '2027-01-01T08:17:21.425136Z'
  snapshot_sha256: 8dc95df3ac3c940748c58222c394521b261111a932561600b11762fe59f29e5b
  support: supports
- evidence_id: ipc-isomers-s3di
  kind: primary_source
  reference: PMID:36638172 https://pmc.ncbi.nlm.nih.gov/articles/PMC9839339/
  locator: Dataset archive, S3, molp data, D–E and H–I, rows 212, 214 and 216.
  summary: In untreated elo3Δ samples, M(IP)₂C 42:0;4 exceeded 40:0;4 in both columns,
    averaging 0.1614 against 0.0997 mol%. The 44:0;4 species fell from a mean of 1.7681
    mol% in wild type to 0.0498 mol% in the mutant.
  accessed_at: '2027-01-01T08:17:21.425136Z'
  snapshot_sha256: 8dc95df3ac3c940748c58222c394521b261111a932561600b11762fe59f29e5b
  support: supports
- evidence_id: ipc-isomers-tat1
  kind: primary_source
  reference: PMID:24875539 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e530/4076083/d5cb00fbca31/1343fig1.jpg
  locator: Figure 1A–C, original 1343fig1.jpg, lanes 1–8 and combined quantification.
  summary: The authors mark the IPC B and B′ forms at the same position. The four
    strains lacking Csg1 and Csh1 lack the M(IP)₂C band and retain IPC. Panel C combines
    IPC, MIPC and M(IP)₂C.
  accessed_at: '2027-01-01T08:17:21.425136Z'
  snapshot_sha256: 89276df6908f6d8db60aa23e85d136e56ee5bde598df06071b03394703104e0f
  support: context_only
- evidence_id: ipc-isomers-thesis
  kind: primary_source
  reference: C. S. Ejsing, Molecular characterization of the lipidome by mass spectrometry,
    TU Dresden, 2007 https://webdoc.sub.gwdg.de/ebook/dissts/Dresden/Ejsing2007.pdf
  locator: Pages 54–58, Figures 24–25 and Table 5. Table 6 on page 63 and strain information
    on page 89. Compare PMID:16498600, Figures 2–3 and Tables 1–2.
  summary: The base fragment at 378.2412 occurs in both the wild-type and scs7 spectra.
    The acyl fragments differ by about 16 mass units. The dissertation reports the
    sur2 and double mutant assignments without displaying their spectra. These observations
    overlap the journal study.
  accessed_at: '2027-01-01T08:17:21.425136Z'
  snapshot_sha256: 0928a4434b52502a9f70884b1f07c50cfbfec11e0aee1b1b8a36a796c394c4d8
  support: context_only
- evidence_id: ipc-isomers-pnascore
  kind: database
  reference: PMID:19174513 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A19174513+AND+SRC%3AMED&format=json&resultType=core
  locator: Europe PMC MED record, resultList.result[0], identifiers and publication
    details.
  summary: The article indexed as PMC2650121 is the PNAS report with DOI 10.1073/pnas.0811700106.
    I used the journal PDF for the class denominators and the disagreement between
    the text and Figure 4B.
  accessed_at: '2027-01-01T08:17:21.425136Z'
  snapshot_sha256: d3065f0f3d03aa2ba5c00a0843a688a5cc68a41dc004271158c72ba33eae14be
  support: context_only
- evidence_id: sc-ceramidase-background
  kind: primary_source
  reference: PMID:42947429 https://pmc.ncbi.nlm.nih.gov/articles/PMC13714454/
  locator: Table 1, S. cerevisiae section, BY4742 and Scypc1∆ydc1∆ rows. Compare Figure
    4A and B.
  summary: The parent was BY4742. In the double deletion LEU2 replaced YPC1 and HIS3
    replaced YDC1. The panel comparing copy number used the parental background. The
    comparison in the double deletion used high-copy plasmids.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: f0abbb52784f48537813d0320fe191b23de1ee3ccf18ecf0bd2a0e1e53c31362
  support: supports
- evidence_id: sc-ceramidase-vectors
  kind: primary_source
  reference: PMID:42947429 https://pmc-oa-opendata.s3.amazonaws.com/PMC13714454.1/MBT2-19-e70460-s001.docx
  locator: Supplementary Table S1, YCpU and YEpU rows for FLAG-ScYPC1 and FLAG-ScYDC1.
    Compare Table 1.
  summary: The authors list FLAG-tagged S. cerevisiae Ypc1 and Ydc1 under GAL10 control
    on both centromeric and high-copy vectors. The empty-vector controls in Figure
    4A differ between the two series.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: a1600005097e58062e5bd617597128c4b883bf82116f6e77fa5320b6b50694f4
  support: supports
- evidence_id: sc-ceramidase-wild
  kind: primary_source
  reference: PMID:42947429 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d544/13714454/7caeffe93b43/MBT2-19-e70460-g007.webp
  locator: Figure 4A, standard and two ScWT lane groups. Results paragraph describing
    the two vector types.
  summary: The authors report stronger dihydrosphingosine and phytosphingosine signals
    in BY4742 expressing extra Ypc1 or Ydc1 than in vector controls. The effect was
    more apparent with high-copy plasmids. These whole-cell TLC comparisons lack a
    rate measurement.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: cbe461e2f690ff06b16f4f29dcb302b208021a20b630ead0b036096d406aec5a
  support: supports
- evidence_id: sc-ceramidase-addback
  kind: primary_source
  reference: PMID:42947429 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d544/13714454/7caeffe93b43/MBT2-19-e70460-g007.webp
  locator: Figure 4B, left-hand standards, ScWT, two double mutants and the EV and
    ScYPC1 lanes of isolate 1.
  summary: Both double-deletion isolates have weak free-base signals. In isolate 1
    the ScYPC1 lane shows distinct bands at the positions of dihydrosphingosine and
    phytosphingosine compared with empty vector. The assay does not identify the parent
    lipid of either base.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: cbe461e2f690ff06b16f4f29dcb302b208021a20b630ead0b036096d406aec5a
  support: supports
- evidence_id: sc-ceramidase-ydlane
  kind: primary_source
  reference: PMID:42947429 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d544/13714454/7caeffe93b43/MBT2-19-e70460-g007.webp
  locator: Figure 4B, ScYDC1 between ScYPC1 and YlYXC1, compared with EV and the standards.
  summary: The ScYDC1 lane in the double mutant has a visible band at the dihydrosphingosine
    position. The lower phytosphingosine band is much less distinct than in the ScYPC1
    lane. The panel provides no calibrated comparison of enzyme abundance or turnover.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: cbe461e2f690ff06b16f4f29dcb302b208021a20b630ead0b036096d406aec5a
  support: supports
- evidence_id: sc-ceramidase-rows
  kind: primary_source
  reference: PMID:42947429 https://pmc.ncbi.nlm.nih.gov/articles/PMC13714454/
  locator: Table 1, final BY4742 derivatives. Compare Figure 4B and C and their legend.
  summary: The ScYPC1 lanes occur in both the double-mutant lipid panel and the microsome
    panel. Table 1 lists both ScYPC1 plasmids in the parental strain and an ScYDC1
    transformant of the double deletion, but omits a separate ScYPC1 transformant
    row for the double deletion.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: f0abbb52784f48537813d0320fe191b23de1ee3ccf18ecf0bd2a0e1e53c31362
  support: supports
- evidence_id: sc-ceramidase-blot
  kind: primary_source
  reference: PMID:42947429 https://pmc-oa-opendata.s3.amazonaws.com/PMC13714454.1/MBT2-19-e70460-s001.docx
  locator: Supplementary Figure S7D, Coomassie and anti-FLAG panels and legend.
  summary: In double-deletion microsomes the ScYPC1 lane shows anti-FLAG signal relative
    to vector. The blot includes the native and recoded Yarrowia constructs. It lacks
    a matched ScYDC1 lane and cannot normalize a comparison of the two S. cerevisiae
    enzymes.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: a1600005097e58062e5bd617597128c4b883bf82116f6e77fa5320b6b50694f4
  support: supports
- evidence_id: sc-ceramidase-panel
  kind: primary_source
  reference: PMID:42947429 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d544/13714454/7caeffe93b43/MBT2-19-e70460-g007.webp
  locator: Figure 4C, three substrate triplets and standards. See the microsome assay
    methods.
  summary: The microsome panel compares empty vector, ScYPC1 and a recoded Yarrowia
    enzyme. The three substrates carry fluorescent C12 acyl chains on different bases.
    The measured product is the labeled fatty acid. The panel contains no ScYDC1 triplet.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: cbe461e2f690ff06b16f4f29dcb302b208021a20b630ead0b036096d406aec5a
  support: supports
- evidence_id: sc-ceramidase-contrast
  kind: primary_source
  reference: PMID:42947429 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d544/13714454/7caeffe93b43/MBT2-19-e70460-g007.webp
  locator: Figure 4C, NBD-C12-FA row under PHC in each triplet. Compare Results on
    substrate preference.
  summary: The clearest product at the fatty acid standard position in the phytoceramide
    lanes is under optYXC1. The ScYPC1 signal is faint. The authors describe similar
    substrate preference, but the panel does not give substrate-specific rates for
    ScYpc1.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: cbe461e2f690ff06b16f4f29dcb302b208021a20b630ead0b036096d406aec5a
  support: supports
- evidence_id: sc-ceramidase-cal
  kind: primary_source
  reference: PMID:42947429 https://pmc-oa-opendata.s3.amazonaws.com/PMC13714454.1/MBT2-19-e70460-s001.docx
  locator: Supplementary Figure S8A, NBD-C12-FA standard lanes and fitted line. Compare
    Figure 4C.
  summary: The fatty acid calibration covers 0.1 to 1.0 nmol and gives R² of 0.993.
    Figure 4C reports no corresponding numerical lane intensities. This calibration
    cannot yield a turnover rate for either S. cerevisiae enzyme from the printed
    panel.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: a1600005097e58062e5bd617597128c4b883bf82116f6e77fa5320b6b50694f4
  support: supports
- evidence_id: sc-ceramidase-species
  kind: primary_source
  reference: PMID:42947429 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d544/13714454/7caeffe93b43/MBT2-19-e70460-g007.webp
  locator: Figure 4D–F and legend. Compare the ScYPC1 control in Figure 4C.
  summary: The amino acid substitutions, pH series and heat controls concern the Yarrowia
    enzyme expressed in yeast. The pH 11 maximum belongs to that construct. These
    panels do not establish a pH optimum for Ypc1 or Ydc1.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: cbe461e2f690ff06b16f4f29dcb302b208021a20b630ead0b036096d406aec5a
  support: supports
- evidence_id: sc-ceramidase-growth
  kind: primary_source
  reference: PMID:42947429 https://pmc-oa-opendata.s3.amazonaws.com/PMC13714454.1/MBT2-19-e70460-s001.docx
  locator: Supplementary Figure S5A, three strain rows at days 3 and 4. See also Figure
    3A.
  summary: At 50 µM phytosphingosine the double deletion grew farther across the dilution
    series than either BY4742 control, including the strain with restored HIS3 and
    LEU2. At 100 µM growth was confined to the first spot in all three rows. Growth
    cannot identify the substrate of either enzyme.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: a1600005097e58062e5bd617597128c4b883bf82116f6e77fa5320b6b50694f4
  support: supports
- evidence_id: sc-ceramidase-oldgrowth
  kind: primary_source
  reference: PMID:24866405 https://pubmed.ncbi.nlm.nih.gov/24866405/
  locator: Manuscript p. 7, Figure 4c and immediately following Results paragraph.
  summary: The authors reported similar growth of wild type and the double deletion
    at 20 µM phytosphingosine. This comparison differs in dose and medium from the
    BY4742 marker control. It does not establish an individual ceramidase activity.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: 571f45b3f77ef5803705da5e4795fef44df5b0046294029049621b676404e79d
  support: supports
- evidence_id: sc-ceramidase-profile
  kind: primary_source
  reference: PMID:42947429 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d544/13714454/ac8dc98f6426/MBT2-19-e70460-g001.webp
  locator: Figure 3B, IPC panel, rightmost two lanes and legend.
  summary: The two S. cerevisiae extracts retain a prominent IPC-C band and weaker
    mannosylated species after two extractions. The assignments rely on migration.
    The double deletion cannot resolve an individual enzyme or the location of a hydroxyl
    group.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: abf4b2f195e6a4199903770ef031128d9661293b07aafdd7f7ee3acf4baeb37d
  support: supports
- evidence_id: sc-ceramidase-profile2
  kind: primary_source
  reference: PMID:24866405 https://pubmed.ncbi.nlm.nih.gov/24866405/
  locator: Manuscript p. 7, Figure 4a, untreated bars and caption.
  summary: The untreated wild type and double deletion retain IPC and MIPC. The axis
    reports molar fractions of monitored lipids. The authors measured two biological
    replicates twice each. An abundance measurement and incorporation of labeled palmitate
    address different questions.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: 571f45b3f77ef5803705da5e4795fef44df5b0046294029049621b676404e79d
  support: supports
- evidence_id: sc-ceramidase-label
  kind: primary_source
  reference: PMID:10900202 https://doi.org/10.1074/jbc.M003683200
  locator: Page 31373, Results on ceramidase activity in cells. Figure 5 and its legend
    on p. 31374.
  summary: The tracer was C6 dihydroceramide with tritium at C4 and C5 of the base.
    The paired lanes compare a yor1 deletion carrying pYES2, pYES2-YPC1 or pYES2-YDC1.
    Total lipids were separated by TLC alongside assignments based on standards.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: b1160d72f9cadf5ada8ecfae9fcef76308ed9a57d3b0f65c28dbc1f2c944518d
  support: supports
- evidence_id: sc-ceramidase-bases
  kind: primary_source
  reference: PMID:10900202 https://doi.org/10.1074/jbc.M003683200
  locator: Figure 5, p. 31374, DHS and PHS positions. See the preceding Results on
    p. 31373.
  summary: The authors report labeled dihydrosphingosine and phytosphingosine after
    expression of YDC1 or YPC1. The DHS signal is particularly apparent in the YDC1
    lanes. The tracer already carries a dihydroxy base. Label in phytosphingosine
    therefore requires further chemistry.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: b1160d72f9cadf5ada8ecfae9fcef76308ed9a57d3b0f65c28dbc1f2c944518d
  support: supports
- evidence_id: sc-ceramidase-phos
  kind: primary_source
  reference: PMID:10900202 https://doi.org/10.1074/jbc.M003683200
  locator: Figure 5, p. 31374, two lowest assignments. See the list of products on
    p. 31373.
  summary: The authors assign radioactivity near the origin to dihydrosphingosine
    1-phosphate and phytosphingosine 1-phosphate. They report increased breakdown
    with either ceramidase. The two bands are close together. The figure gives no
    individual phosphate concentrations or kinase assignments.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: b1160d72f9cadf5ada8ecfae9fcef76308ed9a57d3b0f65c28dbc1f2c944518d
  support: supports
- evidence_id: sc-ceramidase-deletions
  kind: primary_source
  reference: PMID:10900202 https://doi.org/10.1074/jbc.M003683200
  locator: Table I, p. 31370, Figure 8, p. 31376, and Results on p. 31374.
  summary: The palmitate tracer series compares JK9-3d, the YPC1 deletion, the YDC1
    deletion and the double deletion. The authors report lower labeling of both base
    phosphates after either deletion. The displayed panel labels complex sphingolipids
    and lacks separate phosphate assignments.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: b1160d72f9cadf5ada8ecfae9fcef76308ed9a57d3b0f65c28dbc1f2c944518d
  support: supports
- evidence_id: sc-ceramidase-ipc
  kind: primary_source
  reference: PMID:10900202 https://doi.org/10.1074/jbc.M003683200
  locator: Figure 8, p. 31376, the two arrows for IPC. See the Results on p. 31374.
  summary: In the palmitate tracer experiment the upper IPC band is darker in the
    deletion lanes, especially the double deletion. The two IPC bands migrate differently.
    Their combined signal cannot identify which enzyme supplied the ceramide.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: b1160d72f9cadf5ada8ecfae9fcef76308ed9a57d3b0f65c28dbc1f2c944518d
  support: supports
- evidence_id: sc-ceramidase-mipc
  kind: primary_source
  reference: PMID:10900202 https://doi.org/10.1074/jbc.M003683200
  locator: Figure 8, p. 31376, MIPC band below the IPC doublet. See the Results on
    p. 31374.
  summary: The authors report increased palmitate labeling of MIPC after deletion
    of either ceramidase. The MIPC band is clearest in the double mutant. Neither
    the image nor the text supplies an absolute concentration for either single deletion.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: b1160d72f9cadf5ada8ecfae9fcef76308ed9a57d3b0f65c28dbc1f2c944518d
  support: supports
- evidence_id: sc-ceramidase-response
  kind: primary_source
  reference: PMID:10900202 https://doi.org/10.1074/jbc.M003683200
  locator: Figure 7B, p. 31376, paired plates. Compare Results on p. 31374.
  summary: At 25 µM phytosphingosine the YPC1 transformant grew farther across the
    dilution series than the YDC1 transformant. The Results describe slight protection
    by YDC1 while the figure caption credits protection to YPC1 alone. The plates
    measure growth under overexpression.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: b1160d72f9cadf5ada8ecfae9fcef76308ed9a57d3b0f65c28dbc1f2c944518d
  support: supports
- evidence_id: sc-ceramidase-mass
  kind: primary_source
  reference: PMID:27008706 https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5008273/fullTextXML
  locator: Figure 2C, E and F, legend and last category on each horizontal axis.
  summary: The authors mark differences in dihydrosphingosine 1-phosphate for Ypc1
    versus C27F and for the single and double deletions versus their controls. The
    bars lie near the baseline on different scales. The reported values are relative
    to total phosphate and do not trace the source of the base.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: 8e5cd17310142a2fdc52f5eff845e3fbb09880fceb4423f0199e51b31e7b85c5
  support: supports
- evidence_id: sc-ceramidase-double
  kind: primary_source
  reference: PMID:27008706 https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5008273/fullTextXML
  locator: Figure 2E and F, PHS, DHS and PHS-1P bars and significance marks.
  summary: The YPC1 deletion alone increased phytosphingosine. The double deletion
    reduced both free bases and phytosphingosine 1-phosphate. The latter comparison
    cannot assign the decrease to Ydc1 alone. The bars show means and standard deviations
    for three measurements.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: 8e5cd17310142a2fdc52f5eff845e3fbb09880fceb4423f0199e51b31e7b85c5
  support: supports
- evidence_id: sc-ceramidase-precursor
  kind: database
  reference: RHEA:38888 https://www.rhea-db.org/rhea/38888
  locator: Release 142, products on side 38887_R, participant 38887_compound_4315.
  summary: Hydrolysis of N-hexanoylsphinganine yields one sphinganine, CHEBI:57817.
    This base lacks the additional C4 hydroxyl of phytosphingosine.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: sc-ceramidase-sur
  kind: database
  reference: RHEA:33520 https://www.rhea-db.org/rhea/33520
  locator: Directed reaction 33520, substrates and products of master 33519.
  summary: The hydroxylation equation consumes one sphinganine, CHEBI:57817, and yields
    one phytosphingosine, CHEBI:64124. It does not specify the source of the sphinganine.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: b8f3f91bf34c92027595e78161a8777d195f3052bb516bed54534fca2d0a0657
  support: supports
- evidence_id: sc-ceramidase-order
  kind: primary_source
  reference: PMID:9368039 https://pubmed.ncbi.nlm.nih.gov/9368039/
  locator: Discussion, p. 29708, right column, substrate for Sur2p.
  summary: The yeast genetics leave two possible sites of hydroxylation, the free
    dihydroxy base and its N-acyl derivative. Detection of labeled phytosphingosine
    alone cannot distinguish these routes.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: 2ebfa2c9be601a137175a13917a569e20cb87e2273b46706b7e47bd45889a741
  support: supports
- evidence_id: sc-ceramidase-kin
  kind: database
  reference: RHEA:15466 https://www.rhea-db.org/rhea/15466
  locator: Directed reaction 15466, sides 15465_L and 15465_R.
  summary: The kinase reaction consumes sphinganine, CHEBI:57817, with ATP and produces
    sphinganine 1-phosphate, CHEBI:57939. The reaction specifies neither the supplying
    ceramidase nor the kinase isozyme.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: b8f3f91bf34c92027595e78161a8777d195f3052bb516bed54534fca2d0a0657
  support: supports
- evidence_id: sc-ceramidase-split
  kind: primary_source
  reference: PMID:9677363 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A9677363+AND+SRC%3AMED&resultType=core&format=json&pageSize=1
  locator: Abstract, kinase activities and substrate comparisons.
  summary: Both Lcb4 and Lcb5 accepted dihydrosphingosine and phytosphingosine. Lcb4
    accounted for 97% of measured yeast kinase activity. The authors found no detectable
    long-chain base phosphates in log-phase cells without Lcb4. These measurements
    do not assign a fraction of the C6 tracer to either enzyme.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: 21960b0bfd0e5db896ef8a0bef6d5fad1a091d95d7b2f584c2ec5051b679716e
  support: supports
- evidence_id: sc-ceramidase-enzyme
  kind: primary_source
  reference: PMID:25345524 https://pubmed.ncbi.nlm.nih.gov/25345524/
  locator: Methods, preparation of radiolabeled long-chain base phosphates and purification
    of 3xFLAG-Lcb4.
  summary: The authors prepared labeled phosphates from the supplied free bases using
    purified, soluble 3xFLAG-Lcb4 from an akr1 deletion. The substrate preparation
    did not include a ceramidase.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: 0ed99bea74442c1f82ac1a3576d758a7ecde71750f7b4c4fa4329efa5afbad43
  support: supports
- evidence_id: sc-ceramidase-dform
  kind: database
  reference: CHEBI:57939 https://www.ebi.ac.uk/chebi/CHEBI:57939
  locator: ChEBI 255, formula, label and charge for CHEBI:57939. Compare CHEBI:57817.
  summary: The modeled sphinganine 1-phosphate is the C18 monoanion C18H39NO5P. The
    tracer study reports a chromatographic assignment. The formal charge follows the
    ChEBI entry.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: a98454f64439f858f93abb8ae6715130e11dca02724f6901e2579fd32d210148
  support: supports
- evidence_id: sc-ceramidase-pform
  kind: database
  reference: CHEBI:64795 https://www.ebi.ac.uk/chebi/CHEBI:64795
  locator: ChEBI 255, formula, label and charge for CHEBI:64795. Compare CHEBI:64124
    and CHEBI:57939.
  summary: The modeled phytosphingosine 1-phosphate is the C18 monoanion C18H39NO6P.
    It contains one more oxygen than the corresponding sphinganine phosphate. The
    pool measurements do not resolve all chain variants.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: a98454f64439f858f93abb8ae6715130e11dca02724f6901e2579fd32d210148
  support: supports
- evidence_id: sc-ceramidase-alignment
  kind: primary_source
  reference: PMID:42947429 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d544/13714454/6e41aaf7af05/MBT2-19-e70460-g004.webp
  locator: Figure 2A, first two rows. Compare the C-terminal boxes and the protein
    names in B and C.
  summary: The two yeast sequences end in KKEK and KKNN. Panels B and C concern localization
    and modeling of the Yarrowia protein. They do not measure binding or turnover
    by either S. cerevisiae protein.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: ca74dd6926dc14ef4b864ff38e149885c96deac8ea9cb91d5352c33f3b46aff0
  support: supports
- evidence_id: sc-ceramidase-ypc
  kind: database
  reference: UniProtKB:P38298 https://rest.uniprot.org/uniprotkb/P38298.json
  locator: Sequence version 1, positions 83–87, 98, 241–245 and 313–316. Compare Figure
    2A.
  summary: The 316-residue Ypc1 entry has the boxed serine and histidine motif beginning
    at Ser83, Asp98 and the second histidine motif beginning at His241. Its final
    four residues are KKEK. Sequence correspondence does not demonstrate catalysis.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: 622aedda169c3a5e78c4241fa418eec8e236da83b165d3f258cd64e7045f1a22
  support: supports
- evidence_id: sc-ceramidase-ydc
  kind: database
  reference: UniProtKB:Q02896 https://rest.uniprot.org/uniprotkb/Q02896.json
  locator: Sequence version 1, positions 82–86, 97, 241–245 and 314–317. Compare Figure
    2A.
  summary: The 317-residue Ydc1 entry has the first motif at Ser82, the aligned aspartate
    at position 97 and the second histidine motif beginning at His241. Its final four
    residues are KKNN. The alignment cannot assign the substrate preference.
  accessed_at: '2027-01-01T13:55:43.563339Z'
  snapshot_sha256: 7ede7b4564c0cfae68db5ad2928232ccfbc7e8ac221bbe5a5aa6f0b5978158d9
  support: supports
- evidence_id: scs7-b5-direction
  kind: database
  reference: RHEA:46681 https://www.rhea-db.org/rhea/46681
  locator: Rhea 142 RDF, 46681 substrates and products, compare the inverse reaction
    46682.
  summary: Direction 46681 takes substrates from 46680_L and products from 46680_R.
    One NADH reduces two ferric cytochrome b5 equivalents. The inverse direction uses
    the ferrous form and NAD⁺.
  accessed_at: '2027-01-01T18:58:04.240474Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: scs7-b5-ferric
  kind: database
  reference: RHEA:46681 https://www.rhea-db.org/rhea/46681
  locator: 46680_L, contains2, Participant_46680_compound_10439, Compound_10439 and
    reactive part 10439_rp1.
  summary: The two ferric cytochrome b5 equivalents each have an Fe(III) center (CHEBI:29034).
    The generic participant includes the protein. The iron accounts for the change
    in charge.
  accessed_at: '2027-01-01T18:58:04.240474Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: scs7-b5-ferrous
  kind: database
  reference: RHEA:46681 https://www.rhea-db.org/rhea/46681
  locator: 46680_R, contains2, Participant_46680_compound_10438, Compound_10438 and
    reactive part 10438_rp1.
  summary: The product side counts two equivalents of reduced cytochrome b5. Each
    protein-bound reactive center is Fe(II) (CHEBI:29033).
  accessed_at: '2027-01-01T18:58:04.240474Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: scs7-b5-nadh
  kind: database
  reference: RHEA:46681 https://www.rhea-db.org/rhea/46681
  locator: 46680_L, Participant_46680_compound_1650, Compound_1650, ChEBI, formula
    and charge.
  summary: The single reduced nucleotide is NADH(2−), CHEBI:57945, with formula C21H27N7O14P2
    and charge −2.
  accessed_at: '2027-01-01T18:58:04.240474Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: scs7-b5-nad
  kind: database
  reference: RHEA:46681 https://www.rhea-db.org/rhea/46681
  locator: 46680_R, Participant_46680_compound_3484, Compound_3484, ChEBI, formula
    and charge.
  summary: One oxidized nucleotide appears as CHEBI:57540. Its formula is C21H26N7O14P2
    and its net charge is −1.
  accessed_at: '2027-01-01T18:58:04.240474Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: scs7-b5-proton
  kind: database
  reference: RHEA:46681 https://www.rhea-db.org/rhea/46681
  locator: 46680_R, Participant_46680_compound_3249, Compound_3249, ChEBI and charge.
  summary: The product side also contains one proton (CHEBI:15378). The charge totals
    +4 on each side when the two heme irons represent the reactive parts of the carriers.
  accessed_at: '2027-01-01T18:58:04.240474Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: scs7-b5-acyl
  kind: database
  reference: RHEA:33664 https://www.rhea-db.org/rhea/33664
  locator: 33663_L and 33663_R in direction 33664, compounds 10438, 10439 and 3249,
    and the two ceramides.
  summary: The acyl hydroxylation takes two ferrous cytochrome b5 equivalents and
    two protons per C26 phytoceramide and yields two ferric equivalents. The identity
    of the carrier protein is unspecified.
  accessed_at: '2027-01-01T18:58:04.240474Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: scs7-b5-backbone
  kind: database
  reference: RHEA:33600 https://www.rhea-db.org/rhea/33600
  locator: 33599_L and 33599_R in direction 33600, carrier and proton coefficients
    and product CHEBI:52980.
  summary: Hydroxylation of the long-chain base in C26 dihydroceramide uses two reduced
    cytochrome b5 equivalents and two protons. It yields C26 phytoceramide and two
    oxidized equivalents.
  accessed_at: '2027-01-01T18:58:04.240474Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: scs7-b5-construct
  kind: primary_source
  reference: PMID:26515067 https://pubmed.ncbi.nlm.nih.gov/26515067/
  locator: PMC4705972, Experimental Procedures, expression constructs and syringomycin
    E assay. Compare Figure 3C, WT, EV and ΔN95.
  summary: The deletion removes Scs7 residues 2–95. The authors compared tagged full-length
    and truncated Scs7 expressed from pRS316-ADH1 in a BY4742 derivative lacking SCS7.
    The assay compares colony growth with and without syringomycin E.
  accessed_at: '2027-01-01T18:58:04.240474Z'
  snapshot_sha256: 3f0b13d73169f66a917a69cc58397a771673ff4f0ed69f1b0f3a2510a0a4f036
  support: supports
- evidence_id: scs7-b5-truncation
  kind: primary_source
  reference: PMID:26515067 https://pubmed.ncbi.nlm.nih.gov/26515067/
  locator: PMC4705972, Figure 3C and Discussion, paragraph on sensitivity of the Δ95
    construct.
  summary: Yeast expressing the truncated protein remained sensitive to syringomycin
    E despite loss of the fused cytochrome b5 domain. The authors proposed that an
    endogenous source of cytochrome b5 could substitute. The assay did not identify
    that source.
  accessed_at: '2027-01-01T18:58:04.240474Z'
  snapshot_sha256: 3f0b13d73169f66a917a69cc58397a771673ff4f0ed69f1b0f3a2510a0a4f036
  support: supports
- evidence_id: scs7-b5-limit
  kind: primary_source
  reference: PMID:26515067 https://pubmed.ncbi.nlm.nih.gov/26515067/
  locator: PMC4705972, Results, paragraph introducing Figure 3C, choice of assay and
    interpretation of growth.
  summary: The authors used a whole-cell phenotype because they could not readily
    reconstitute the electron transport chain with the hydrophobic substrate. They
    did not measure hydroxylation in vitro.
  accessed_at: '2027-01-01T18:58:04.240474Z'
  snapshot_sha256: 3f0b13d73169f66a917a69cc58397a771673ff4f0ed69f1b0f3a2510a0a4f036
  support: supports
- evidence_id: scs7-b5-locus
  kind: database
  reference: Entrez:855612 https://www.ncbi.nlm.nih.gov/gene/855612
  locator: Entrezgene 855612, Gene-ref locus and locus-tag, Dbtag SGD, genomic commentary
    and peptide product.
  summary: The S288C CYB5 locus YNL111C carries the SGD identifier S000005055. Its
    RefSeq protein product is NP_014288.3.
  accessed_at: '2027-01-01T18:58:04.240474Z'
  snapshot_sha256: c9732c5daea5293fc9bb2ccc03ec9e0cea8df286f75c294246273a4556afb370
  support: supports
- evidence_id: scs7-b5-entry
  kind: database
  reference: UniProtKB:P40312 https://rest.uniprot.org/uniprotkb/search?query=%28accession%3AP40312%29&format=json
  locator: UniProtKB entry 187, results[0], organism, genes and cross-references for
    RefSeq, GeneID and SGD.
  summary: Reviewed yeast protein P40312 is the CYB5 product in S288C (taxon 559292).
    YNL111C, NP_014288.3, GeneID 855612 and SGD S000005055 agree across the two records.
  accessed_at: '2027-01-01T18:58:04.240474Z'
  snapshot_sha256: 8183c80a06e9d58e887731da7399fa3ee7a182a7edc5d1f48b39541829d47be3
  support: supports
- evidence_id: scs7-b5-site
  kind: database
  reference: UniProtKB:P40312 https://rest.uniprot.org/uniprotkb/search?query=%28accession%3AP40312%29&format=json
  locator: UniProtKB entry 187, features, domain 2–78 and binding sites at residues
    37 and 61.
  summary: The cytochrome b5 domain has two predicted axial ligands of heme iron at
    positions 37 and 61. Both annotations come from rule PRU00279. The entry identifies
    heme as CHEBI:30413.
  accessed_at: '2027-01-01T18:58:04.240474Z'
  snapshot_sha256: 8183c80a06e9d58e887731da7399fa3ee7a182a7edc5d1f48b39541829d47be3
  support: supports
- evidence_id: scs7-b5-protein
  kind: primary_source
  reference: PMID:6337556 https://europepmc.org/article/MED/6337556
  locator: Europe PMC MED 6337556, resultList.result[0].abstractText, intact preparation
    and comparison with purified reductase.
  summary: Intact cytochrome b5 from yeast microsomes interacted effectively with
    intact NADH-dependent cytochrome b5 reductase from yeast or rabbit microsomes
    in dilute detergent. The comparison did not involve a ceramide substrate.
  accessed_at: '2027-01-01T18:58:04.240474Z'
  snapshot_sha256: 0b353aee1308a8e40ec45a286656dba774039327416a0d2737cefacc82e2fdf9
  support: supports
- evidence_id: scs7-b5-fragment
  kind: primary_source
  reference: PMID:6337556 https://europepmc.org/article/MED/6337556
  locator: Europe PMC MED 6337556, resultList.result[0].abstractText, tryptic digestion
    and absorption spectra.
  summary: The hydrophilic fragment retained heme and the spectral features of the
    intact protein. It interacted poorly with reductase after the hydrophobic tail
    was removed.
  accessed_at: '2027-01-01T18:58:04.240474Z'
  snapshot_sha256: 0b353aee1308a8e40ec45a286656dba774039327416a0d2737cefacc82e2fdf9
  support: supports
- evidence_id: scs7-b5-strains
  kind: primary_source
  reference: PMID:37440478 https://pmc.ncbi.nlm.nih.gov/articles/PMC10471228/
  locator: PMC10471228, iyad129-s1.1, Yeast strains and plasmids, genetic analyses
    and colocalization strain.
  summary: The study used a BY4741 deletion collection and an ncr1 deletion in Y7092.
    The authors made double mutants by synthetic genetic array analysis. Microscopy
    used a separate strain bearing CYB5-GFP and NCR1-mScarlet-I.
  accessed_at: '2027-01-01T18:58:04.240474Z'
  snapshot_sha256: 16c3f44550473a286ac81537c078848f808ad1f4dcf4184f0a30d827b4744322
  support: supports
- evidence_id: scs7-b5-method
  kind: primary_source
  reference: PMID:37440478 https://pmc.ncbi.nlm.nih.gov/articles/PMC10471228/
  locator: PMC10471228, iyad129-F5, legend to Figure 5a, polar lipid collection, normalization
    and statistics.
  summary: Postdiauxic polar lipids were measured by UHPLC-MS and normalized to total
    lipid. The authors report six biological replicates, mean and standard deviation,
    Brown–Forsythe and Welch tests and Games–Howell comparisons.
  accessed_at: '2027-01-01T18:58:04.240474Z'
  snapshot_sha256: 16c3f44550473a286ac81537c078848f808ad1f4dcf4184f0a30d827b4744322
  support: supports
- evidence_id: scs7-b5-mipc
  kind: primary_source
  reference: PMID:37440478 https://pmc.ncbi.nlm.nih.gov/articles/PMC10471228/
  locator: PMC10471228, Figure 5a(4) and iyad129-s2.8, MIPC comparisons with wild
    type and the single deletions.
  summary: MIPC was lower in cyb5Δ than in wild type (P = 0.009). The double deletion
    had more MIPC than wild type (P = 0.016), ncr1Δ (P = 0.0104) and cyb5Δ (P = 0.0007).
  accessed_at: '2027-01-01T18:58:04.240474Z'
  snapshot_sha256: 16c3f44550473a286ac81537c078848f808ad1f4dcf4184f0a30d827b4744322
  support: supports
- evidence_id: scs7-b5-mip2c
  kind: primary_source
  reference: PMID:37440478 https://pmc.ncbi.nlm.nih.gov/articles/PMC10471228/
  locator: PMC10471228, Figure 5a(5) and iyad129-s2.8, final M(IP)2C comparisons with
    wild type.
  summary: The M(IP)₂C signal was lower than wild type in cyb5Δ (P = 0.0022), ncr1Δ
    (P = 0.032) and the double deletion (P = 0.0028).
  accessed_at: '2027-01-01T18:58:04.240474Z'
  snapshot_sha256: 16c3f44550473a286ac81537c078848f808ad1f4dcf4184f0a30d827b4744322
  support: supports
- evidence_id: scs7-b5-imaging
  kind: primary_source
  reference: PMID:37440478 https://pmc.ncbi.nlm.nih.gov/articles/PMC10471228/
  locator: PMC10471228, iyad129-s1.15 and iyad129-s2.11, Figure 7, Cyb5-GFP channel
    and merged image.
  summary: The authors assigned Cyb5-GFP fluorescence to the ER membrane and Ncr1-mScarlet
    to the vacuolar membrane in confocal images of the doubly tagged strain. They
    observed overlap at the interface.
  accessed_at: '2027-01-01T18:58:04.240474Z'
  snapshot_sha256: 16c3f44550473a286ac81537c078848f808ad1f4dcf4184f0a30d827b4744322
  support: supports
- evidence_id: scs7-b5-bars
  kind: primary_source
  reference: PMID:37440478 https://pmc.ncbi.nlm.nih.gov/articles/PMC10471228/#iyad129-F5
  locator: PMC10471228, Figure 5a, panels 1, 4 and 5, bars in the order WT, ncr1Δ,
    cyb5Δ and double mutant.
  summary: The double mutant has the tallest ceramide and MIPC bars. The cyb5 single
    mutant has the shortest MIPC bar. All three mutant bars for M(IP)₂C fall below
    wild type. The grouped asterisks alone cannot specify the P value for each comparison.
  accessed_at: '2027-01-01T18:58:04.240474Z'
  snapshot_sha256: 8ac8321f5fa4d49b6b065c5207f6b67b3f815681823ec5c89cc64f2221a5da4e
  support: supports
- evidence_id: scs7-b5-channels
  kind: primary_source
  reference: PMID:37440478 https://pmc.ncbi.nlm.nih.gov/articles/PMC10471228/#iyad129-F7
  locator: PMC10471228, Figure 7, separate green and red channels and merged image.
  summary: Cyb5-GFP surrounds parts of the cell periphery and internal structures.
    The green and red signals overlap in parts of the merged field. This image lacks
    an Scs7 channel.
  accessed_at: '2027-01-01T18:58:04.240474Z'
  snapshot_sha256: 0c548e6e06302ccf0978dc8623d89927d5b804115634657c8860555b7d318e38
  support: supports
- evidence_id: sph-direction-reduction
  kind: database
  reference: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 https://current.geneontology.org/products/json/noctua-models-json.tgz
  locator: ./YeastPathways_SPHINGOLIPID-SYN-PWY-1.json#/individuals/174, rdfs:label
    and facts 53, 90, 92, 107 and 181.
  summary: The label points from right to left. The input facts put the ketobase,
    NADPH and a proton on the reactant side. The output facts identify sphinganine
    and NADP. The arrow and the material roles agree.
  accessed_at: '2027-01-01T20:29:17.227527Z'
  snapshot_sha256: 7a6999245e9265f2167d6e47c7565adb17433ad26611f1a877dc79564279523b
  support: supports
- evidence_id: sph-direction-reductase
  kind: database
  reference: RHEA:22642 https://www.rhea-db.org/rhea/22642
  locator: Rhea 142, direction table for 22640 and RDF 22642, substrates, products
    and equation.
  summary: The right-to-left member of the 22640 family takes substrates from side
    22640_R and yields products on 22640_L. The equation for 22642 itself prints the
    reduction with reactants first.
  accessed_at: '2027-01-01T20:29:17.227527Z'
  snapshot_sha256: b8f3f91bf34c92027595e78161a8777d195f3052bb516bed54534fca2d0a0657
  support: supports
- evidence_id: sph-direction-ydc
  kind: database
  reference: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 https://current.geneontology.org/products/json/noctua-models-json.tgz
  locator: ./YeastPathways_SPHINGOLIPID-SYN-PWY-1.json#/individuals/0, rdfs:label,
    and facts 51, 136, 154, 164 and 182.
  summary: The equation associated with Ydc1 has a two-way arrow. The input facts
    specify a phytoceramide and water. The output facts specify a hydroxy fatty acid
    and phytosphingosine. The facts describe the hydrolytic direction and give no
    rate for the reverse reaction.
  accessed_at: '2027-01-01T20:29:17.227527Z'
  snapshot_sha256: 7a6999245e9265f2167d6e47c7565adb17433ad26611f1a877dc79564279523b
  support: supports
- evidence_id: sph-direction-ypc
  kind: database
  reference: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 https://current.geneontology.org/products/json/noctua-models-json.tgz
  locator: ./YeastPathways_SPHINGOLIPID-SYN-PWY-1.json#/individuals/256, type GO:0017040,
    and facts 3, 91, 131, 148 and 159.
  summary: The activity associated with Ypc1 has a hydrolase name and no equation
    label. Its inputs are water and a phytoceramide. Its outputs are a hydroxy fatty
    acid and phytosphingosine. These roles match the hydrolytic direction of the Ydc1
    instance.
  accessed_at: '2027-01-01T20:29:17.227527Z'
  snapshot_sha256: 7a6999245e9265f2167d6e47c7565adb17433ad26611f1a877dc79564279523b
  support: supports
- evidence_id: sph-direction-cleave
  kind: database
  reference: RHEA:33756 https://www.rhea-db.org/rhea/33756
  locator: Rhea 142, 33756, substrates 33755_L and products 33755_R. Check contains1
    and the four compound accessions.
  summary: Hydrolysis consumes CHEBI:65107 and one water. The products are phytosphingosine
    and hexadecanoate. The substrate has a C16 acyl chain without a 2-hydroxy group.
  accessed_at: '2027-01-01T20:29:17.227527Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: sph-direction-form
  kind: database
  reference: RHEA:33757 https://www.rhea-db.org/rhea/33757
  locator: Rhea 142, 33757, substrates 33755_R and products 33755_L. Check contains1
    and the four compound accessions.
  summary: The equation starts with phytosphingosine and free hexadecanoate. It produces
    one C16 phytoceramide and one water. Each participant has the opposite role to
    its role in 33756.
  accessed_at: '2027-01-01T20:29:17.227527Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: sph-direction-mixture
  kind: primary_source
  reference: PMID:10900202 https://doi.org/10.1074/jbc.M003683200
  locator: Experimental Procedures, pp. 31370–31371, measurement of reverse activity.
  summary: The authors incubated microsomes with 0.3 nmol of labeled free palmitic
    acid and 5 nmol of either phytosphingosine or dihydrosphingosine. They measured
    incorporation into ceramide after two hours at 30 °C.
  accessed_at: '2027-01-01T20:29:17.227527Z'
  snapshot_sha256: b1160d72f9cadf5ada8ecfae9fcef76308ed9a57d3b0f65c28dbc1f2c944518d
  support: supports
- evidence_id: sph-direction-contrast
  kind: primary_source
  reference: PMID:10900202 https://doi.org/10.1074/jbc.M003683200
  locator: Results, pp. 31374–31375, Figure 6A versus 6B, overexpression and vector
    controls.
  summary: With phytosphingosine, the authors report about 30 times the vector activity
    for YPC1 and no increase for YDC1. With dihydrosphingosine they report a threefold
    increase for YDC1. The first comparison tests synthesis of C16 phytoceramide,
    not its hydrolysis.
  accessed_at: '2027-01-01T20:29:17.227527Z'
  snapshot_sha256: b1160d72f9cadf5ada8ecfae9fcef76308ed9a57d3b0f65c28dbc1f2c944518d
  support: supports
- evidence_id: isc1-lipid-identity
  kind: database
  reference: UniProtKB:P40015 https://rest.uniprot.org/uniprotkb/P40015.json
  locator: '#/primaryAccession, #/genes/0 and #/organism/taxonId'
  summary: The S288C reference protein P40015 corresponds to ISC1 (YER019W). The accession
    identifies the native sequence used as the graph endpoint.
  accessed_at: '2027-01-02T00:20:49.983082Z'
  snapshot_sha256: b700f671423b60d26f3436835da468d20bd8bd937d25acbb0f727d9c332b6634
  support: supports
- evidence_id: isc1-lipid-rx
  kind: database
  reference: UniProtKB:P40015 https://rest.uniprot.org/uniprotkb/P40015.json
  locator: '#/comments/2/reaction and #/comments/2/physiologicalReactions/0'
  summary: The reviewed MIPC phospholipase annotation gives RHEA:55697 for the hydrolytic
    direction. The reaction removes the phosphorylated head group from MIPC.
  accessed_at: '2027-01-02T00:20:49.983082Z'
  snapshot_sha256: b700f671423b60d26f3436835da468d20bd8bd937d25acbb0f727d9c332b6634
  support: supports
- evidence_id: isc1-lipid-input
  kind: database
  reference: RHEA:55697 https://www.rhea-db.org/rhea/55697
  locator: Rhea 142, 55696_L, Participant_55696_compound_14233, Compound_14233, chebi.
  summary: MIPC, represented by CHEBI:64997, occurs on the substrate side of RHEA:55697.
  accessed_at: '2027-01-02T00:20:49.983082Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: isc1-lipid-assay
  kind: primary_source
  reference: PMID:11006294 https://www.sciencedirect.com/science/article/pii/S0021925819559270
  locator: Table I, MIPC row and Results on yeast inositol phosphosphingolipids.
  summary: Yeast lysates with extra ISC1 hydrolyzed labeled MIPC purified from yeast.
    The authors report 510 times the activity of vector controls. The deletion lysate
    gave zero in the MIPC row.
  accessed_at: '2027-01-02T00:20:49.983082Z'
  snapshot_sha256: d6e739f73a19a963c31e42e25405c5b783053f901a6f4341388e3a3bbe2bafd5
  support: supports
- evidence_id: isc1-lipid-response
  kind: primary_source
  reference: DOI:10.1074/jbc.M007721200 https://ars.els-cdn.com/content/image/1-s2.0-S0021925819559270-gr6_lrg.jpg
  locator: Figure 6A and B, MIPC activity versus PS and Hill plot.
  summary: The activity rose from near zero without PS to about 0.46 nmol per μg per
    hour at the highest PS fraction plotted. The fitted line in panel B has slope
    1.979.
  accessed_at: '2027-01-02T00:20:49.983082Z'
  snapshot_sha256: d4bd2540930567a0839427a2353a384b16da15f5772f1fea03ef92a3eff5297c
  support: supports
- evidence_id: isc1-lipid-series
  kind: primary_source
  reference: DOI:10.1074/jbc.M007721200 https://ars.els-cdn.com/content/image/1-s2.0-S0021925819559270-gr6_lrg.jpg
  locator: Figure 6C and D, filled squares and open circles.
  summary: The highest PS series gave greater MIPC hydrolysis than the lowest at all
    five substrate fractions. The reciprocal lines have different vertical intercepts.
    These measurements concern apparent activity in the assay mixture.
  accessed_at: '2027-01-02T00:20:49.983082Z'
  snapshot_sha256: d4bd2540930567a0839427a2353a384b16da15f5772f1fea03ef92a3eff5297c
  support: supports
- evidence_id: isc1-lipid-bars
  kind: primary_source
  reference: DOI:10.1074/jbc.M007721200 https://ars.els-cdn.com/content/image/1-s2.0-S0021925819559270-gr6_lrg.jpg
  locator: Figure 6E, minus, PS, PI, PC, PE, PA and CL bars and caption.
  summary: At the common lipid concentration, the PS, PI and CL bars read approximately
    0.53, 0.23 and 0.13 nmol per μg per hour. The no-addition bar was near zero. PC,
    PE and PA were each below 0.05. The panel has no PG bar.
  accessed_at: '2027-01-02T00:20:49.983082Z'
  snapshot_sha256: d4bd2540930567a0839427a2353a384b16da15f5772f1fea03ef92a3eff5297c
  support: supports
- evidence_id: isc1-lipid-flag
  kind: primary_source
  reference: PMID:12244059 https://pubmed.ncbi.nlm.nih.gov/12244059/
  locator: '#/resultList/result/0/abstractText, FLAG construct and lipid overlay.'
  summary: The authors tested FLAG-tagged yeast Isc1. Activity increased with increasing
    phosphatidylserine, cardiolipin or phosphatidylglycerol. They report direct interaction
    with all three lipids in overlay assays.
  accessed_at: '2027-01-02T00:20:49.983082Z'
  snapshot_sha256: 8a494b328ab8f588bf123022b7aedffa261b5092b53ae3660bba358f7fb9abac
  support: supports
- evidence_id: isc1-lipid-domain
  kind: primary_source
  reference: PMID:12244059 https://pubmed.ncbi.nlm.nih.gov/12244059/
  locator: '#/resultList/result/0/abstractText, deletions and transfer to GFP.'
  summary: The second transmembrane segment and C-terminal region were required for
    PS binding in the deletion series. Together these regions conferred PS binding
    on GFP.
  accessed_at: '2027-01-02T00:20:49.983082Z'
  snapshot_sha256: 8a494b328ab8f588bf123022b7aedffa261b5092b53ae3660bba358f7fb9abac
  support: supports
- evidence_id: isc1-lipid-variants
  kind: primary_source
  reference: PMID:12244059 https://pubmed.ncbi.nlm.nih.gov/12244059/
  locator: '#/resultList/result/0/abstractText, substitution of basic residues.'
  summary: Changing positively charged residues in the C-terminal region reduced the
    activation response to PS. The authors propose a change in the position of the
    catalytic domain.
  accessed_at: '2027-01-02T00:20:49.983082Z'
  snapshot_sha256: 8a494b328ab8f588bf123022b7aedffa261b5092b53ae3660bba358f7fb9abac
  support: supports
- evidence_id: isc1-lipid-pgs
  kind: primary_source
  reference: PMID:15611094 https://pubmed.ncbi.nlm.nih.gov/15611094/
  locator: '#/resultList/result/0/abstractText, pgs1 deletion and post-diauxic lipid
    measurements.'
  summary: Loss of PGS1 affects synthesis of both phosphatidylglycerol and cardiolipin.
    Mutant cells showed impaired activation of Isc1 during growth and a smaller post-diauxic
    increase in phytoceramide.
  accessed_at: '2027-01-02T00:20:49.983082Z'
  snapshot_sha256: 13c0475e0c7180e8156869e527075505cd87dae64bca6293d1c8f74af2d329f5
  support: supports
- evidence_id: isc1-lipid-ps
  kind: database
  reference: CHEBI:57262 https://www.ebi.ac.uk/chebi/CHEBI:57262
  locator: 'ChEBI 255, #/entries/CHEBI:57262, label, definition, charge and SMILES.'
  summary: The phosphatidyl-L-serine monoanion has a cationic amino group and anionic
    phosphate and carboxyl groups. Its two acyl substituents vary.
  accessed_at: '2027-01-02T00:20:49.983082Z'
  snapshot_sha256: 20b474c9da536c0ced895eb08645faf7b58eb5398d561fc16eb2c986f49d8a7a
  support: supports
- evidence_id: isc1-lipid-cl
  kind: database
  reference: CHEBI:62237 https://www.ebi.ac.uk/chebi/CHEBI:62237
  locator: 'ChEBI 255, #/entries/CHEBI:62237, label, definition, charge and SMILES.'
  summary: Cardiolipin carries two negative charges in this representation. The four
    acyl groups are unspecified.
  accessed_at: '2027-01-02T00:20:49.983082Z'
  snapshot_sha256: 20b474c9da536c0ced895eb08645faf7b58eb5398d561fc16eb2c986f49d8a7a
  support: supports
- evidence_id: isc1-lipid-pg
  kind: database
  reference: CHEBI:64716 https://www.ebi.ac.uk/chebi/CHEBI:64716
  locator: 'ChEBI 255, #/entries/CHEBI:64716, label, definition, charge and SMILES.'
  summary: The phosphatidylglycerol monoanion has a defined glycerol configuration
    on each side of the phosphate. The two acyl groups are variable.
  accessed_at: '2027-01-02T00:20:49.983082Z'
  snapshot_sha256: 20b474c9da536c0ced895eb08645faf7b58eb5398d561fc16eb2c986f49d8a7a
  support: supports
- evidence_id: isc1-lipid-pi
  kind: database
  reference: CHEBI:57880 https://www.ebi.ac.uk/chebi/CHEBI:57880
  locator: rows[subject="CHEBI:57880"]/statements, label, charge and SMILES.
  summary: This phosphatidylinositol monoanion has a myo-inositol head group and two
    variable acyl chains. It is chemically distinct from phosphatidylglycerol.
  accessed_at: '2027-01-02T00:20:49.983082Z'
  snapshot_sha256: a98454f64439f858f93abb8ae6715130e11dca02724f6901e2579fd32d210148
  support: supports
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The record has 140 participants, 39 activities, 474 edges, 71 predictions
    and 238 references. The new phospholipids act as regulators. MIPC and water remain
    the only substrates in the hydrolysis equation.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  evidence_ids:
  - native
  - isc1-ipt1-product
  - isc1-mip2c-class
  - isc1-mipc-synthesis
  - isc1-mipc-class
  - isc1-ipc-synthesis
  - isc1-ipc-class
  - isc1-mitochondrial-markers
  - isc1-lipid-normalization
  - isc1-c26-decrease
  - isc1-c26-increase
  - isc1-ncbi
  - isc1-swissprot
  - isc1-lysate-strain
  - isc1-annotated-cofactor
  - isc1-cation-comparison
  - isc1-metal-identity
  - isc1-reactions
  - isc1-lysates
  - isc1-ipc-activity
  - isc1-ipc-product
  - isc1-radiolabel
  - isc1-ipc-equation
  - isc1-inositol-phosphate
  - isc1-phytoceramide-class
  - isc1-mipc-activity
  - isc1-mipc-equation
  - isc1-mannosylinositol-phosphate
  - isc1-ceramide-class
  - isc1-mip2c-activity
  - isc1-mip2c-product
  - isc1-mip2c-equation
  - isc1-mannosyldiinositol-phosphate
  - isc1-er-annotation
  - isc1-fraction-limit
  - isc1-reporters
  - isc1-fractionation
  - isc1-colocalization
  - isc1-native-fraction
  - isc1-protein-topology
  - isc1-pgs1-limit
  - isc1-flag-tag
  - isc1-outer-membrane
  - isc1-c26-configuration
  - isc1-normal-enrichment
  - isc1-annotation
  - isc1-nonhydroxylated
  - isc1-forward-directions
  - isc1-panel-1a
  - isc1-panel-1b
  - isc1-panel-3a
  - isc1-panel-3b
  - isc1-panel-4a
  - isc1-panel-4b
  - isc1-panel-5a
  - isc1-panel-5b
  - isc1-abstract-11006294
  - isc1-abstract-14699160
  - isc1-abstract-17880915
  - ipc-erad-agent
  - ipc-erad-complex
  - ipc-erad-assay
  - ipc-erad-structure
  - ipc-erad-construct
  - ipc-erad-fluor
  - ipc-erad-membrane
  - ipc-erad-golgi
  - ipc-erad-kei
  - ipc-erad-process
  - ipc-erad-control
  - ipc-erad-aur
  - ipc-erad-allele
  - ipc-erad-table
  - ipc-erad-pools
  - ipc-erad-poolskei
  - ipc-erad-extraction
  - ipc-erad-bases
  - ipc-erad-lipid
  - ipc-erad-sheets
  - ipc-erad-mixed
  - ipc-erad-constructs
  - ipc-erad-ypc1id
  - ipc-erad-ypc1
  - ipc-erad-ydc1id
  - ipc-erad-ydc1
  - ipc-erad-sur2id
  - ipc-erad-flag-panel
  - ipc-erad-temperature
  - ipc-erad-cell-pairs
  - ipc-erad-zip
  - sph-flux-branches
  - sph-flux-spectrum
  - sph-flux-fragments
  - sph-flux-double
  - sph-flux-synthases
  - sph-flux-strain
  - sph-flux-length
  - sph-flux-scs7
  - sph-flux-fumonisin
  - sph-flux-accumulation
  - sph-flux-downstream
  - sph-flux-time
  - sph-flux-ipc
  - sph-flux-mipc
  - sph-flux-timing
  - sph-flux-peaks
  - sph-flux-dose
  - sph-flux-medium
  - sph-flux-native
  - sph-flux-native-length
  - sph-flux-native-classes
  - ypc1-study-construct
  - ypc1-study-strain
  - ypc1-study-assay
  - ypc1-study-hydrolysis
  - ypc1-study-design
  - ypc1-study-phs
  - ypc1-study-dhs
  - ypc1-study-phsp
  - ypc1-study-loss
  - ypc1-study-single
  - ypc1-study-double
  - ypc1-study-alleles
  - ypc1-study-both
  - ypc1-study-activity
  - ypc1-study-acceptors
  - ypc1-study-partition
  - ypc1-study-vo-strain
  - ypc1-study-vo-phs
  - ypc1-study-vo-dhs
  - ypc1-study-ester
  - ypc1-study-analog
  - ypc1-study-bands
  - ypc1-study-cys
  - ypc1-check-days
  - ypc1-check-ceramides
  - ypc1-check-residual
  - ypc1-check-units
  - ypc1-check-pool
  - ypc1-check-deletion
  - ypc1-check-conflict
  - ypc1-check-backgrounds
  - ypc1-check-gal
  - ypc1-check-vector
  - ypc1-check-resolution
  - ypc1-check-localization
  - tsc10-study-mutant
  - tsc10-study-recombinant
  - tsc10-study-direction
  - tsc10-study-membrane
  - tsc10-study-formation
  - tsc10-study-transferase
  - tsc10-study-erythro
  - tsc10-study-association
  - tsc10-study-retention
  - tsc10-study-bypass
  - tsc10-study-isoforms
  - tsc10-study-strain
  - tsc10-study-ketopool
  - tsc10-study-phspool
  - tsc10-study-label
  - tsc10-study-inhibition
  - tsc10-study-kinetics
  - tsc10-study-dhcpool
  - tsc10-study-c17
  - tsc10-study-partial
  - tsc10-study-ypk
  - tsc10-study-alanine
  - tsc10-study-ormsites
  - tsc10-study-ormcell
  - tsc10-study-lacsites
  - tsc10-study-laccell
  - tsc10-study-lagsites
  - tsc10-study-lagcell
  - tsc10-study-combined
  - tsc10-study-chebi-58299
  - tsc10-study-chebi-57783
  - tsc10-study-chebi-15378
  - tsc10-study-chebi-57817
  - tsc10-study-chebi-58349
  - tsc10-check-deoxy
  - tsc10-check-medium
  - tsc10-check-tracers
  - tsc10-check-rates
  - tsc10-check-chain
  - tsc10-check-labeling
  - tsc10-check-ypk1
  - tsc10-check-orm1
  - tsc10-check-lac1
  - tsc10-check-lag1
  - tsc10-check-lcb2
  - tsc10-check-assembly
  - tsc10-check-joint
  - tsc10-check-direction
  - ypc1-direction-compound
  - ypc1-direction-identity
  - ypc1-direction-tags
  - ypc1-direction-rescue
  - ypc1-direction-reverse
  - ypc1-direction-nem
  - ypc1-direction-retained
  - ypc1-direction-redox
  - ypc1-direction-species
  - ypc1-direction-hosts
  - ypc1-direction-control
  - ypc1-direction-scs7
  - ypc1-direction-pool
  - ypc1-direction-construct
  - ypc1-direction-expression
  - ypc1-direction-cerebrin-711
  - ypc1-direction-cerebrin-712
  - ypc1-direction-cerebrin-713
  - ypc1-direction-cerebrin-714
  - ypc1-direction-hrcak-246833
  - ypc1-direction-PMID-4351782
  - cer-delivery-svid
  - cer-delivery-nvid
  - cer-delivery-cer
  - cer-delivery-proc
  - cer-delivery-bind
  - cer-delivery-move
  - cer-delivery-cis
  - cer-delivery-local
  - cer-delivery-vectors
  - cer-delivery-gfp
  - cer-delivery-bound
  - cer-delivery-cap
  - cer-delivery-model
  - cer-delivery-pools
  - cer-delivery-sec
  - cer-delivery-pair
  - cer-delivery-trace
  - cer-delivery-choice
  - cer-delivery-vesicle
  - cer-delivery-lysate
  - cer-delivery-soluble
  - cer-delivery-mutants
  - cer-delivery-plasmids
  - cer-delivery-contacts
  - cer-delivery-tether
  - cer-delivery-order
  - cer-delivery-acceptor
  - cer-delivery-energy
  - cer-delivery-parallel
  - cer-delivery-competition
  - cer-delivery-s2
  - cer-delivery-s6
  - cer-delivery-s7
  - cer-delivery-n1
  - cer-delivery-n2
  - cer-delivery-n3
  - cer-delivery-f5
  - cer-delivery-strains
  - cer-pools-ipc
  - cer-pools-mipc
  - cer-pools-acid
  - cer-pools-lag
  - cer-pools-ydc
  - cer-pools-lagstrain
  - cer-pools-dep
  - cer-pools-ydcstrain
  - cer-pools-trace
  - cer-pools-del
  - cer-pools-profile
  - cer-pools-mass
  - cer-pools-select
  - cer-pools-drug
  - cer-pools-lipids
  - cer-pools-ion
  - cer-pools-hyp
  - cer-pools-strain
  - cer-pools-residual
  - cer-pools-short
  - cer-pools-sur
  - cer-pools-aba
  - cer-pools-cer
  - cer-pools-supplement
  - cer-pools-apex
  - cer-pools-notation
  - hu-pools-ypc
  - hu-pools-isoforms
  - hu-pools-growth
  - hu-pools-ratio
  - hu-pools-c16
  - hu-pools-c26
  - hu-pools-alpha
  - hu-pools-isc
  - hu-pools-prep
  - hu-pools-chem26
  - hu-pools-F1
  - hu-pools-F2
  - hu-pools-F4
  - hu-pools-F6
  - hu-pools-model
  - ypc-competition-gene
  - ypc-competition-one
  - ypc-competition-two
  - ypc-competition-tracer
  - ypc-competition-compare
  - ypc-competition-hydroxy
  - ypc-competition-bases
  - ypc-competition-cells
  - ypc-competition-species
  - ypc-competition-endogenous
  - ypc-competition-inference
  - ypc-competition-access
  - ypc-competition-S5a
  - ypc-competition-S5b
  - ipc-mannose-identity
  - ipc-mannose-enzyme
  - ipc-mannose-partners
  - ipc-mannose-surseq
  - ipc-mannose-separate
  - ipc-mannose-strains
  - ipc-mannose-loss
  - ipc-mannose-species
  - ipc-mannose-ipt
  - ipc-mannose-donor
  - ipc-mannose-plasmids
  - ipc-mannose-gradient
  - ipc-mannose-spots
  - ipc-mannose-trypsin
  - ipc-mannose-shgrades
  - ipc-mannose-turnover
  - ipc-mannose-sites
  - ipc-mannose-model
  - ipc-mannose-tagged
  - ipc-mannose-rna
  - ipc-mannose-calcium
  - ipc-mannose-limits
  - ipc-mannose-assembly
  - ipc-mannose-distribution
  - ipc-mannose-metals
  - aur1-ceramide-aur
  - aur1-ceramide-growth
  - aur1-ceramide-lip
  - aur1-ceramide-promoter
  - aur1-ceramide-strain
  - aur1-ceramide-pulse
  - aur1-ceramide-denominator
  - aur1-ceramide-bands
  - aur1-ceramide-red
  - aur1-ceramide-blue
  - aur1-ceramide-growthmode
  - aur1-ceramide-inactive
  - aur1-ceramide-other
  - aur1-ceramide-free
  - aur1-ceramide-epmc-abstract
  - aur1-ceramide-aur1-s2
  - aur1-ceramide-aur1-fig3
  - aur1-ceramide-aur1-fig4
  - aur1-ceramide-aur1-fig5
  - mpo1-acids-gene
  - mpo1-acids-oxidase
  - mpo1-acids-iron
  - mpo1-acids-membrane
  - mpo1-acids-purified
  - mpo1-acids-rescue
  - mpo1-acids-reporter
  - mpo1-acids-image
  - mpo1-acids-memassay
  - mpo1-acids-long
  - mpo1-acids-dose
  - mpo1-acids-pools
  - mpo1-acids-labels
  - mpo1-acids-cycle
  - mpo1-acids-chem
  - mpo1-acids-familyin
  - mpo1-acids-familyout
  - mpo1-acids-c16in
  - mpo1-acids-c16out
  - residual-ipc-short
  - residual-ipc-long
  - residual-ipc-ipc
  - residual-ipc-strain
  - residual-ipc-stock
  - ester-branch-class
  - ester-branch-activity
  - ester-branch-lro
  - ester-branch-dga
  - ester-branch-p16
  - ester-branch-d16
  - ester-branch-p26
  - fat1-fat
  - fat1-loc
  - fat1-ld
  - fat1-eq16
  - fat1-eq26
  - fat1-cerotate
  - scs7-lipids-SCS7
  - scs7-lipids-SUR2
  - scs7-lipids-ketobase
  - scs7-lipids-serine
  - scs7-lipids-carbon
  - scs7-lipids-donor
  - scs7-lipids-coa
  - scs7-lipids-base
  - scs7-lipids-plain
  - scs7-lipids-hydroxy
  - sch9-kin
  - sch9-ypc1
  - sch9-ydc1
  - sch9-isc1
  - sch9-strains
  - cwh43-id
  - cwh43-er
  - cwh43-scope
  - cwh43-strains
  - ipc-isomers-elo2
  - ipc-isomers-elo3
  - ipc-isomers-ipc
  - ipc-isomers-mipc
  - ipc-isomers-di
  - ipc-isomers-background
  - ipc-isomers-single
  - ipc-isomers-controls
  - ipc-isomers-totals
  - ipc-isomers-tat1
  - sc-ceramidase-background
  - sc-ceramidase-vectors
  - sc-ceramidase-rows
  - sc-ceramidase-blot
  - sc-ceramidase-alignment
  - sc-ceramidase-ypc
  - sc-ceramidase-ydc
  - scs7-b5-locus
  - scs7-b5-entry
  - scs7-b5-site
  - scs7-b5-protein
  - scs7-b5-fragment
  - scs7-b5-direction
  - scs7-b5-ferric
  - scs7-b5-ferrous
  - scs7-b5-nadh
  - scs7-b5-nad
  - scs7-b5-proton
  - scs7-b5-acyl
  - scs7-b5-backbone
  - source-bindings
  - sph-direction-reduction
  - sph-direction-reductase
  - sph-direction-ydc
  - sph-direction-ypc
  - isc1-lipid-assay
  - isc1-lipid-input
  - isc1-lipid-rx
  - isc1-lipid-response
  - isc1-lipid-series
  - isc1-lipid-bars
  - isc1-lipid-pi
  - isc1-lipid-ps
  - isc1-lipid-cl
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Figure 6E compares MIPC hydrolysis after adding lipid. Phosphatidylinositol
    is the second highest bar. Phosphatidylglycerol appears instead in the binding
    and activity experiments with tagged Isc1. Only those experiments support a phosphatidylglycerol
    activation edge here.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  evidence_ids:
  - native
  - isc1-ipt1-product
  - isc1-mip2c-class
  - isc1-mipc-synthesis
  - isc1-mipc-class
  - isc1-ipc-synthesis
  - isc1-ipc-class
  - isc1-mitochondrial-markers
  - isc1-lipid-normalization
  - isc1-c26-decrease
  - isc1-c26-increase
  - isc1-ncbi
  - isc1-swissprot
  - isc1-lysate-strain
  - isc1-annotated-cofactor
  - isc1-cation-comparison
  - isc1-metal-identity
  - isc1-reactions
  - isc1-lysates
  - isc1-ipc-activity
  - isc1-ipc-product
  - isc1-radiolabel
  - isc1-ipc-equation
  - isc1-inositol-phosphate
  - isc1-phytoceramide-class
  - isc1-mipc-activity
  - isc1-mipc-equation
  - isc1-mannosylinositol-phosphate
  - isc1-ceramide-class
  - isc1-mip2c-activity
  - isc1-mip2c-product
  - isc1-mip2c-equation
  - isc1-mannosyldiinositol-phosphate
  - isc1-er-annotation
  - isc1-fraction-limit
  - isc1-reporters
  - isc1-fractionation
  - isc1-colocalization
  - isc1-native-fraction
  - isc1-protein-topology
  - isc1-pgs1-limit
  - isc1-flag-tag
  - isc1-outer-membrane
  - isc1-c26-configuration
  - isc1-normal-enrichment
  - isc1-annotation
  - isc1-nonhydroxylated
  - isc1-forward-directions
  - isc1-panel-1a
  - isc1-panel-1b
  - isc1-panel-3a
  - isc1-panel-3b
  - isc1-panel-4a
  - isc1-panel-4b
  - isc1-panel-5a
  - isc1-panel-5b
  - isc1-abstract-11006294
  - isc1-abstract-14699160
  - isc1-abstract-17880915
  - ipc-erad-agent
  - ipc-erad-complex
  - ipc-erad-assay
  - ipc-erad-structure
  - ipc-erad-construct
  - ipc-erad-fluor
  - ipc-erad-membrane
  - ipc-erad-golgi
  - ipc-erad-kei
  - ipc-erad-process
  - ipc-erad-control
  - ipc-erad-aur
  - ipc-erad-allele
  - ipc-erad-table
  - ipc-erad-pools
  - ipc-erad-poolskei
  - ipc-erad-extraction
  - ipc-erad-bases
  - ipc-erad-lipid
  - ipc-erad-sheets
  - ipc-erad-mixed
  - ipc-erad-constructs
  - ipc-erad-ypc1id
  - ipc-erad-ypc1
  - ipc-erad-ydc1id
  - ipc-erad-ydc1
  - ipc-erad-sur2id
  - ipc-erad-flag-panel
  - ipc-erad-temperature
  - ipc-erad-cell-pairs
  - ipc-erad-zip
  - sph-flux-branches
  - sph-flux-spectrum
  - sph-flux-fragments
  - sph-flux-double
  - sph-flux-synthases
  - sph-flux-strain
  - sph-flux-length
  - sph-flux-scs7
  - sph-flux-fumonisin
  - sph-flux-accumulation
  - sph-flux-downstream
  - sph-flux-time
  - sph-flux-ipc
  - sph-flux-mipc
  - sph-flux-timing
  - sph-flux-peaks
  - sph-flux-dose
  - sph-flux-medium
  - sph-flux-native
  - sph-flux-native-length
  - sph-flux-native-classes
  - ypc1-study-construct
  - ypc1-study-strain
  - ypc1-study-assay
  - ypc1-study-hydrolysis
  - ypc1-study-design
  - ypc1-study-phs
  - ypc1-study-dhs
  - ypc1-study-phsp
  - ypc1-study-loss
  - ypc1-study-single
  - ypc1-study-double
  - ypc1-study-alleles
  - ypc1-study-both
  - ypc1-study-activity
  - ypc1-study-acceptors
  - ypc1-study-partition
  - ypc1-study-vo-strain
  - ypc1-study-vo-phs
  - ypc1-study-vo-dhs
  - ypc1-study-ester
  - ypc1-study-analog
  - ypc1-study-bands
  - ypc1-study-cys
  - ypc1-check-days
  - ypc1-check-ceramides
  - ypc1-check-residual
  - ypc1-check-units
  - ypc1-check-pool
  - ypc1-check-deletion
  - ypc1-check-conflict
  - ypc1-check-backgrounds
  - ypc1-check-gal
  - ypc1-check-vector
  - ypc1-check-resolution
  - ypc1-check-localization
  - tsc10-study-mutant
  - tsc10-study-recombinant
  - tsc10-study-direction
  - tsc10-study-membrane
  - tsc10-study-formation
  - tsc10-study-transferase
  - tsc10-study-erythro
  - tsc10-study-association
  - tsc10-study-retention
  - tsc10-study-bypass
  - tsc10-study-isoforms
  - tsc10-study-strain
  - tsc10-study-ketopool
  - tsc10-study-phspool
  - tsc10-study-label
  - tsc10-study-inhibition
  - tsc10-study-kinetics
  - tsc10-study-dhcpool
  - tsc10-study-c17
  - tsc10-study-partial
  - tsc10-study-ypk
  - tsc10-study-alanine
  - tsc10-study-ormsites
  - tsc10-study-ormcell
  - tsc10-study-lacsites
  - tsc10-study-laccell
  - tsc10-study-lagsites
  - tsc10-study-lagcell
  - tsc10-study-combined
  - tsc10-study-chebi-58299
  - tsc10-study-chebi-57783
  - tsc10-study-chebi-15378
  - tsc10-study-chebi-57817
  - tsc10-study-chebi-58349
  - tsc10-check-deoxy
  - tsc10-check-medium
  - tsc10-check-tracers
  - tsc10-check-rates
  - tsc10-check-chain
  - tsc10-check-labeling
  - tsc10-check-ypk1
  - tsc10-check-orm1
  - tsc10-check-lac1
  - tsc10-check-lag1
  - tsc10-check-lcb2
  - tsc10-check-assembly
  - tsc10-check-joint
  - tsc10-check-direction
  - ypc1-direction-compound
  - ypc1-direction-identity
  - ypc1-direction-tags
  - ypc1-direction-rescue
  - ypc1-direction-reverse
  - ypc1-direction-nem
  - ypc1-direction-retained
  - ypc1-direction-redox
  - ypc1-direction-species
  - ypc1-direction-hosts
  - ypc1-direction-control
  - ypc1-direction-scs7
  - ypc1-direction-pool
  - ypc1-direction-construct
  - ypc1-direction-expression
  - ypc1-direction-cerebrin-711
  - ypc1-direction-cerebrin-712
  - ypc1-direction-cerebrin-713
  - ypc1-direction-cerebrin-714
  - ypc1-direction-hrcak-246833
  - ypc1-direction-PMID-4351782
  - cer-delivery-svid
  - cer-delivery-nvid
  - cer-delivery-cer
  - cer-delivery-proc
  - cer-delivery-bind
  - cer-delivery-move
  - cer-delivery-cis
  - cer-delivery-local
  - cer-delivery-vectors
  - cer-delivery-gfp
  - cer-delivery-bound
  - cer-delivery-cap
  - cer-delivery-model
  - cer-delivery-pools
  - cer-delivery-sec
  - cer-delivery-pair
  - cer-delivery-trace
  - cer-delivery-choice
  - cer-delivery-vesicle
  - cer-delivery-lysate
  - cer-delivery-soluble
  - cer-delivery-mutants
  - cer-delivery-plasmids
  - cer-delivery-contacts
  - cer-delivery-tether
  - cer-delivery-order
  - cer-delivery-acceptor
  - cer-delivery-energy
  - cer-delivery-parallel
  - cer-delivery-competition
  - cer-delivery-s2
  - cer-delivery-s6
  - cer-delivery-s7
  - cer-delivery-n1
  - cer-delivery-n2
  - cer-delivery-n3
  - cer-delivery-f5
  - cer-delivery-strains
  - cer-pools-ipc
  - cer-pools-mipc
  - cer-pools-acid
  - cer-pools-lag
  - cer-pools-ydc
  - cer-pools-lagstrain
  - cer-pools-dep
  - cer-pools-ydcstrain
  - cer-pools-trace
  - cer-pools-del
  - cer-pools-profile
  - cer-pools-mass
  - cer-pools-select
  - cer-pools-drug
  - cer-pools-lipids
  - cer-pools-ion
  - cer-pools-hyp
  - cer-pools-strain
  - cer-pools-residual
  - cer-pools-short
  - cer-pools-sur
  - cer-pools-aba
  - cer-pools-cer
  - cer-pools-supplement
  - cer-pools-apex
  - cer-pools-notation
  - hu-pools-ypc
  - hu-pools-isoforms
  - hu-pools-growth
  - hu-pools-ratio
  - hu-pools-c16
  - hu-pools-c26
  - hu-pools-alpha
  - hu-pools-isc
  - hu-pools-prep
  - hu-pools-chem26
  - hu-pools-F1
  - hu-pools-F2
  - hu-pools-F4
  - hu-pools-F6
  - hu-pools-model
  - ypc-competition-gene
  - ypc-competition-one
  - ypc-competition-two
  - ypc-competition-tracer
  - ypc-competition-compare
  - ypc-competition-hydroxy
  - ypc-competition-bases
  - ypc-competition-cells
  - ypc-competition-species
  - ypc-competition-endogenous
  - ypc-competition-inference
  - ypc-competition-access
  - ypc-competition-S5a
  - ypc-competition-S5b
  - ipc-mannose-identity
  - ipc-mannose-enzyme
  - ipc-mannose-partners
  - ipc-mannose-surseq
  - ipc-mannose-separate
  - ipc-mannose-strains
  - ipc-mannose-loss
  - ipc-mannose-species
  - ipc-mannose-ipt
  - ipc-mannose-donor
  - ipc-mannose-plasmids
  - ipc-mannose-gradient
  - ipc-mannose-spots
  - ipc-mannose-trypsin
  - ipc-mannose-shgrades
  - ipc-mannose-turnover
  - ipc-mannose-sites
  - ipc-mannose-model
  - ipc-mannose-tagged
  - ipc-mannose-rna
  - ipc-mannose-calcium
  - ipc-mannose-limits
  - ipc-mannose-assembly
  - ipc-mannose-distribution
  - ipc-mannose-metals
  - aur1-ceramide-aur
  - aur1-ceramide-growth
  - aur1-ceramide-lip
  - aur1-ceramide-promoter
  - aur1-ceramide-strain
  - aur1-ceramide-pulse
  - aur1-ceramide-denominator
  - aur1-ceramide-bands
  - aur1-ceramide-red
  - aur1-ceramide-blue
  - aur1-ceramide-growthmode
  - aur1-ceramide-inactive
  - aur1-ceramide-other
  - aur1-ceramide-free
  - aur1-ceramide-epmc-abstract
  - aur1-ceramide-aur1-s2
  - aur1-ceramide-aur1-fig3
  - aur1-ceramide-aur1-fig4
  - aur1-ceramide-aur1-fig5
  - mpo1-acids-gene
  - mpo1-acids-oxidase
  - mpo1-acids-iron
  - mpo1-acids-membrane
  - mpo1-acids-purified
  - mpo1-acids-rescue
  - mpo1-acids-reporter
  - mpo1-acids-image
  - mpo1-acids-memassay
  - mpo1-acids-long
  - mpo1-acids-dose
  - mpo1-acids-pools
  - mpo1-acids-labels
  - mpo1-acids-cycle
  - mpo1-acids-chem
  - mpo1-acids-familyin
  - mpo1-acids-familyout
  - mpo1-acids-c16in
  - mpo1-acids-c16out
  - residual-ipc-short
  - residual-ipc-long
  - residual-ipc-ipc
  - residual-ipc-strain
  - residual-ipc-stock
  - residual-ipc-compare
  - residual-ipc-shortsignal
  - residual-ipc-longsignal
  - residual-ipc-origin
  - residual-ipc-lyso
  - residual-ipc-drug
  - residual-ipc-ratio
  - residual-ipc-sums
  - residual-ipc-norm
  - residual-ipc-mass
  - residual-ipc-label
  - residual-ipc-conflict
  - residual-ipc-four
  - ester-branch-class
  - ester-branch-activity
  - ester-branch-lro
  - ester-branch-dga
  - ester-branch-p16
  - ester-branch-d16
  - ester-branch-p26
  - ester-branch-rescue
  - ester-branch-dhs
  - ester-branch-phs
  - ester-branch-tag
  - ester-branch-purified
  - ester-branch-mass
  - ester-branch-site
  - ester-branch-dextract
  - ester-branch-whole
  - ester-branch-induce
  - ester-branch-order
  - ester-branch-recover
  - ester-branch-scs
  - ester-branch-chase
  - ester-branch-myr
  - ester-annotation-p40345
  - ester-annotation-q08650
  - fat1-dhs
  - fat1-phs
  - fat1-fat
  - fat1-class
  - fat1-loc
  - fat1-ld
  - fat1-wt
  - fat1-mut
  - fat1-flag
  - fat1-amp
  - fat1-c16
  - fat1-drops
  - fat1-two
  - fat1-route
  - fat1-deletion
  - fat1-c24
  - fat1-cerotate
  - fat1-eq16
  - fat1-eq26
  - fat1-release
  - fat1-acid16
  - fat1-spt16
  - fat1-d26
  - fat1-p26
  - scs7-lipids-SCS7
  - scs7-lipids-SUR2
  - scs7-lipids-ketobase
  - scs7-lipids-serine
  - scs7-lipids-carbon
  - scs7-lipids-donor
  - scs7-lipids-coa
  - scs7-lipids-base
  - scs7-lipids-plain
  - scs7-lipids-hydroxy
  - scs7-lipids-design
  - scs7-lipids-classes
  - scs7-lipids-residual
  - scs7-lipids-groups
  - scs7-lipids-np
  - scs7-lipids-ap
  - scs7-lipids-sum
  - scs7-lipids-s3
  - scs7-lipids-labels
  - scs7-lipids-trace
  - scs7-lipids-c46
  - scs7-lipids-apalt
  - scs7-lipids-npalt
  - scs7-lipids-epmc
  - ipc-class-assignments
  - ydc1-f2b-tableii
  - mao-chain-length
  - aerts-table1
  - voynova-fig2
  - mandala-fig3
  - ysr3-identity
  - sch9-kin
  - sch9-ypc1
  - sch9-ydc1
  - sch9-isc1
  - sch9-strains
  - sch9-tags
  - sch9-vectors
  - sch9-blot
  - sch9-promoters
  - sch9-ydc
  - sch9-ypc
  - sch9-rescue
  - sch9-synthesis
  - sch9-lipids
  - sch9-bases
  - sch9-nonoh
  - sch9-oh
  - sch9-local
  - sch9-markers
  - sch9-switch
  - sch9-fraction
  - sch9-short
  - sch9-age
  - sch9-increase
  - sch9-decrease
  - sch9-sw3
  - sch9-sw4
  - sch9-sw5
  - sch9-sw6
  - sch9-sw8
  - sch9-acid6
  - cwh43-id
  - cwh43-er
  - cwh43-scope
  - cwh43-loss
  - cwh43-separate
  - cwh43-strains
  - cwh43-rescue
  - cwh43-pool
  - cwh43-bases
  - cwh43-micro
  - cwh43-site
  - cwh43-acyl
  - cwh43-depletion
  - cwh43-anchors
  - cwh43-control
  - cwh43-inc3
  - cwh43-inc4
  - cwh43-inc5
  - cwh43-inc8
  - cwh43-inc9
  - cwh43-fig3
  - ipc-isomers-elo2
  - ipc-isomers-elo3
  - ipc-isomers-ipc
  - ipc-isomers-mipc
  - ipc-isomers-di
  - ipc-isomers-sites
  - ipc-isomers-wt
  - ipc-isomers-scs
  - ipc-isomers-sur
  - ipc-isomers-series
  - ipc-isomers-short
  - ipc-isomers-thesis
  - ipc-isomers-background
  - ipc-isomers-single
  - ipc-isomers-controls
  - ipc-isomers-totals
  - ipc-isomers-tat1
  - ipc-isomers-wtpool
  - ipc-isomers-temperature
  - ipc-isomers-classes
  - ipc-isomers-e2ipc
  - ipc-isomers-e2other
  - ipc-isomers-e3ipc
  - ipc-isomers-e3plot
  - ipc-isomers-e3text
  - ipc-isomers-e3di
  - ipc-isomers-pnascore
  - ipc-isomers-sheet
  - ipc-isomers-s3ipc
  - ipc-isomers-s3mi
  - ipc-isomers-s3di
  - sc-ceramidase-background
  - sc-ceramidase-vectors
  - sc-ceramidase-rows
  - sc-ceramidase-blot
  - sc-ceramidase-alignment
  - sc-ceramidase-ypc
  - sc-ceramidase-ydc
  - sc-ceramidase-wild
  - sc-ceramidase-addback
  - sc-ceramidase-ydlane
  - sc-ceramidase-double
  - sc-ceramidase-mass
  - sc-ceramidase-growth
  - sc-ceramidase-oldgrowth
  - sc-ceramidase-response
  - sc-ceramidase-panel
  - sc-ceramidase-contrast
  - sc-ceramidase-cal
  - sc-ceramidase-species
  - sc-ceramidase-label
  - sc-ceramidase-bases
  - sc-ceramidase-phos
  - sc-ceramidase-deletions
  - sc-ceramidase-ipc
  - sc-ceramidase-mipc
  - sc-ceramidase-profile
  - sc-ceramidase-profile2
  - sc-ceramidase-precursor
  - sc-ceramidase-sur
  - sc-ceramidase-order
  - sc-ceramidase-kin
  - sc-ceramidase-split
  - sc-ceramidase-enzyme
  - sc-ceramidase-dform
  - sc-ceramidase-pform
  - ypc1-c16-forward
  - ydc1-c6
  - ypc1-c6
  - scs7-b5-locus
  - scs7-b5-entry
  - scs7-b5-site
  - scs7-b5-protein
  - scs7-b5-fragment
  - scs7-b5-construct
  - scs7-b5-truncation
  - scs7-b5-limit
  - scs7-b5-strains
  - scs7-b5-method
  - scs7-b5-imaging
  - scs7-b5-channels
  - scs7-b5-mipc
  - scs7-b5-mip2c
  - scs7-b5-bars
  - scs7-b5-direction
  - scs7-b5-ferric
  - scs7-b5-ferrous
  - scs7-b5-nadh
  - scs7-b5-nad
  - scs7-b5-proton
  - scs7-b5-acyl
  - scs7-b5-backbone
  - sph-direction-reduction
  - sph-direction-reductase
  - sph-direction-ydc
  - sph-direction-ypc
  - sph-direction-cleave
  - sph-direction-form
  - ypc1-c16-chemistry
  - sph-direction-mixture
  - sph-direction-contrast
  - ypc1-c16-reverse
  - isc1-lipid-assay
  - isc1-lipid-input
  - isc1-lipid-rx
  - isc1-lipid-response
  - isc1-lipid-series
  - isc1-lipid-bars
  - isc1-lipid-pi
  - isc1-lipid-ps
  - isc1-lipid-cl
  - isc1-lipid-identity
  - isc1-lipid-flag
  - isc1-lipid-domain
  - isc1-lipid-variants
  - isc1-lipid-pg
  - isc1-lipid-pgs
  details: In Figure 6A, MIPC hydrolysis increases as the phosphatidylserine fraction
    rises. At a fixed MIPC fraction in panel C, the highest phosphatidylserine series
    consistently gives the greatest activity. Panel E places cardiolipin above the
    no-addition control and below phosphatidylinositol. The separate FLAG study reports
    binding to cardiolipin, phosphatidylserine and phosphatidylglycerol. The deletion
    and GFP experiments specifically test the region that binds phosphatidylserine.
  dimensions:
  - name: evidence_tier
    value: Lipid addition and protein binding
    definition: The MIPC rates come from the publisher figure. The binding, domain
      transfer and mutant observations come from the abstract of a second study. Its
      activity readout cannot be assigned to MIPC from the abstract.
    evidence_ids:
    - isc1-lipid-assay
    - isc1-lipid-input
    - isc1-lipid-rx
    - isc1-lipid-response
    - isc1-lipid-series
    - isc1-lipid-bars
    - isc1-lipid-pi
    - isc1-lipid-ps
    - isc1-lipid-cl
    - isc1-mipc-activity
    - isc1-mipc-equation
    - isc1-ceramide-class
    - isc1-lipid-identity
    - isc1-lipid-flag
    - isc1-lipid-domain
    - isc1-lipid-variants
    - isc1-lipid-pg
  - name: taxon_condition
    value: Yeast lysates, tagged protein and whole cells
    definition: The lysate comparison links MIPC cleavage to ISC1. The FLAG experiments
      concern a tagged protein. The growth phenotype after loss of PGS1 cannot distinguish
      the two mitochondrial phospholipids.
    evidence_ids:
    - isc1-lipid-assay
    - isc1-lipid-flag
    - isc1-lipid-pgs
    - isc1-c26-decrease
    - isc1-c26-increase
    - isc1-pgs1-limit
  - name: source_object
    value: Lipid class and reaction direction
    definition: The three additional ChEBI entries leave the acyl chains open. The
      depicted charges describe the selected chemical forms. The measurements do not
      establish reagent stereochemistry or acyl composition.
    evidence_ids:
    - isc1-lipid-input
    - isc1-lipid-rx
    - isc1-lipid-pi
    - isc1-lipid-ps
    - isc1-lipid-pg
    - isc1-lipid-cl
    - isc1-lipid-bars
  - name: component_role
    value: Ceramide release and subsequent hydrolysis
    definition: Isc1 removes the phosphorylated head group. The product retains the
      amide linkage. The modeled ceramidases would split this bond and release a free
      base and acid.
    evidence_ids:
    - isc1-lipid-assay
    - isc1-lipid-input
    - isc1-lipid-rx
    - isc1-lipid-response
    - isc1-lipid-series
    - isc1-lipid-bars
    - isc1-lipid-pi
    - isc1-lipid-ps
    - isc1-lipid-cl
    - isc1-mipc-activity
    - isc1-mipc-equation
    - isc1-ceramide-class
    - sph-direction-ydc
    - sph-direction-ypc
    - ypc1-c16-forward
    - ydc1-f2b-tableii
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: The mitochondrial α-hydroxy C26 pool fell after loss of ISC1. Its abundance
    cannot identify the lipid precursor or the ceramidase that consumes the product.
    The Ysr3 membrane result still supports hydrolysis of phytosphingosine phosphate.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  evidence_ids:
  - native
  - isc1-ipt1-product
  - isc1-mip2c-class
  - isc1-mipc-synthesis
  - isc1-mipc-class
  - isc1-ipc-synthesis
  - isc1-ipc-class
  - isc1-mitochondrial-markers
  - isc1-lipid-normalization
  - isc1-c26-decrease
  - isc1-c26-increase
  - isc1-ncbi
  - isc1-swissprot
  - isc1-lysate-strain
  - isc1-annotated-cofactor
  - isc1-cation-comparison
  - isc1-metal-identity
  - isc1-reactions
  - isc1-lysates
  - isc1-ipc-activity
  - isc1-ipc-product
  - isc1-radiolabel
  - isc1-ipc-equation
  - isc1-inositol-phosphate
  - isc1-phytoceramide-class
  - isc1-mipc-activity
  - isc1-mipc-equation
  - isc1-mannosylinositol-phosphate
  - isc1-ceramide-class
  - isc1-mip2c-activity
  - isc1-mip2c-product
  - isc1-mip2c-equation
  - isc1-mannosyldiinositol-phosphate
  - isc1-er-annotation
  - isc1-fraction-limit
  - isc1-reporters
  - isc1-fractionation
  - isc1-colocalization
  - isc1-native-fraction
  - isc1-protein-topology
  - isc1-pgs1-limit
  - isc1-flag-tag
  - isc1-outer-membrane
  - isc1-c26-configuration
  - isc1-normal-enrichment
  - isc1-annotation
  - isc1-nonhydroxylated
  - isc1-forward-directions
  - isc1-panel-1a
  - isc1-panel-1b
  - isc1-panel-3a
  - isc1-panel-3b
  - isc1-panel-4a
  - isc1-panel-4b
  - isc1-panel-5a
  - isc1-panel-5b
  - isc1-abstract-11006294
  - isc1-abstract-14699160
  - isc1-abstract-17880915
  - predecessor
  - ipc-erad-aur
  - ipc-erad-allele
  - ipc-erad-bases
  - ipc-erad-lipid
  - ipc-erad-mixed
  - ipc-erad-sheets
  - ipc-erad-constructs
  - ipc-erad-ypc1
  - ipc-erad-ydc1
  - ipc-erad-flag-panel
  - ipc-erad-cell-pairs
  - ipc-erad-zip
  - sph-flux-spectrum
  - sph-flux-fragments
  - sph-flux-synthases
  - sph-flux-double
  - sph-flux-length
  - sph-flux-scs7
  - sph-flux-strain
  - sph-flux-accumulation
  - sph-flux-downstream
  - sph-flux-ipc
  - sph-flux-mipc
  - sph-flux-timing
  - sph-flux-peaks
  - sph-flux-native
  - sph-flux-native-length
  - sph-flux-native-classes
  - ypc1-study-construct
  - ypc1-study-strain
  - ypc1-study-assay
  - ypc1-study-hydrolysis
  - ypc1-study-phs
  - ypc1-study-dhs
  - ypc1-study-phsp
  - ypc1-study-single
  - ypc1-study-double
  - ypc1-study-loss
  - ypc1-study-acceptors
  - ypc1-study-partition
  - ypc1-study-ester
  - ypc1-study-analog
  - ypc1-study-bands
  - ypc1-check-residual
  - ypc1-check-units
  - ypc1-check-pool
  - ypc1-check-deletion
  - ypc1-check-vector
  - ypc1-check-resolution
  - ypc1-c16-forward
  - ypc1-c16-reverse
  - c26-rhea-citation
  - voynova-fig2
  - voynova-figs2
  - c26-alternatives
  - tsc10-study-phspool
  - tsc10-study-dhcpool
  - tsc10-study-c17
  - tsc10-study-combined
  - tsc10-check-chain
  - tsc10-check-labeling
  - tsc10-check-joint
  - ypc1-direction-compound
  - ypc1-direction-identity
  - ypc1-direction-tags
  - ypc1-direction-rescue
  - ypc1-direction-reverse
  - ypc1-direction-nem
  - ypc1-direction-retained
  - ypc1-direction-redox
  - ypc1-direction-species
  - ypc1-direction-hosts
  - ypc1-direction-control
  - ypc1-direction-scs7
  - ypc1-direction-pool
  - ypc1-direction-construct
  - ypc1-direction-expression
  - ypc1-direction-cerebrin-711
  - ypc1-direction-cerebrin-712
  - ypc1-direction-cerebrin-713
  - ypc1-direction-cerebrin-714
  - ypc1-direction-hrcak-246833
  - ypc1-direction-PMID-4351782
  - cer-delivery-svid
  - cer-delivery-nvid
  - cer-delivery-cer
  - cer-delivery-proc
  - cer-delivery-bind
  - cer-delivery-move
  - cer-delivery-cis
  - cer-delivery-local
  - cer-delivery-vectors
  - cer-delivery-gfp
  - cer-delivery-bound
  - cer-delivery-cap
  - cer-delivery-model
  - cer-delivery-pools
  - cer-delivery-sec
  - cer-delivery-pair
  - cer-delivery-trace
  - cer-delivery-choice
  - cer-delivery-vesicle
  - cer-delivery-lysate
  - cer-delivery-soluble
  - cer-delivery-mutants
  - cer-delivery-plasmids
  - cer-delivery-contacts
  - cer-delivery-tether
  - cer-delivery-order
  - cer-delivery-acceptor
  - cer-delivery-energy
  - cer-delivery-parallel
  - cer-delivery-competition
  - cer-delivery-s2
  - cer-delivery-s6
  - cer-delivery-s7
  - cer-delivery-n1
  - cer-delivery-n2
  - cer-delivery-n3
  - cer-delivery-f5
  - cer-delivery-strains
  - cer-pools-ipc
  - cer-pools-mipc
  - cer-pools-acid
  - cer-pools-lag
  - cer-pools-ydc
  - cer-pools-lagstrain
  - cer-pools-dep
  - cer-pools-ydcstrain
  - cer-pools-trace
  - cer-pools-del
  - cer-pools-profile
  - cer-pools-mass
  - cer-pools-select
  - cer-pools-drug
  - cer-pools-lipids
  - cer-pools-ion
  - cer-pools-hyp
  - cer-pools-strain
  - cer-pools-residual
  - cer-pools-short
  - cer-pools-sur
  - cer-pools-aba
  - cer-pools-cer
  - cer-pools-supplement
  - cer-pools-apex
  - cer-pools-notation
  - hu-pools-ypc
  - hu-pools-isoforms
  - hu-pools-growth
  - hu-pools-ratio
  - hu-pools-c16
  - hu-pools-c26
  - hu-pools-alpha
  - hu-pools-isc
  - hu-pools-prep
  - hu-pools-chem26
  - hu-pools-F1
  - hu-pools-F2
  - hu-pools-F4
  - hu-pools-F6
  - hu-pools-model
  - ypc-competition-gene
  - ypc-competition-one
  - ypc-competition-two
  - ypc-competition-tracer
  - ypc-competition-compare
  - ypc-competition-hydroxy
  - ypc-competition-bases
  - ypc-competition-cells
  - ypc-competition-species
  - ypc-competition-endogenous
  - ypc-competition-inference
  - ypc-competition-access
  - ypc-competition-S5a
  - ypc-competition-S5b
  - ipc-mannose-identity
  - ipc-mannose-enzyme
  - ipc-mannose-partners
  - ipc-mannose-surseq
  - ipc-mannose-separate
  - ipc-mannose-strains
  - ipc-mannose-loss
  - ipc-mannose-species
  - ipc-mannose-ipt
  - ipc-mannose-donor
  - ipc-mannose-plasmids
  - ipc-mannose-gradient
  - ipc-mannose-spots
  - ipc-mannose-trypsin
  - ipc-mannose-shgrades
  - ipc-mannose-turnover
  - ipc-mannose-sites
  - ipc-mannose-model
  - ipc-mannose-tagged
  - ipc-mannose-rna
  - ipc-mannose-calcium
  - ipc-mannose-limits
  - ipc-mannose-assembly
  - ipc-mannose-distribution
  - ipc-mannose-metals
  - aur1-ceramide-aur
  - aur1-ceramide-growth
  - aur1-ceramide-lip
  - aur1-ceramide-promoter
  - aur1-ceramide-strain
  - aur1-ceramide-pulse
  - aur1-ceramide-denominator
  - aur1-ceramide-bands
  - aur1-ceramide-red
  - aur1-ceramide-blue
  - aur1-ceramide-growthmode
  - aur1-ceramide-inactive
  - aur1-ceramide-other
  - aur1-ceramide-free
  - aur1-ceramide-epmc-abstract
  - aur1-ceramide-aur1-s2
  - aur1-ceramide-aur1-fig3
  - aur1-ceramide-aur1-fig4
  - aur1-ceramide-aur1-fig5
  - mpo1-acids-gene
  - mpo1-acids-oxidase
  - mpo1-acids-iron
  - mpo1-acids-membrane
  - mpo1-acids-purified
  - mpo1-acids-rescue
  - mpo1-acids-reporter
  - mpo1-acids-image
  - mpo1-acids-memassay
  - mpo1-acids-long
  - mpo1-acids-dose
  - mpo1-acids-pools
  - mpo1-acids-labels
  - mpo1-acids-cycle
  - mpo1-acids-chem
  - mpo1-acids-familyin
  - mpo1-acids-familyout
  - mpo1-acids-c16in
  - mpo1-acids-c16out
  - c26-pools
  - mpo1-substrate
  - phytoceramide-model-scope
  - residual-ipc-strain
  - residual-ipc-compare
  - residual-ipc-origin
  - residual-ipc-mass
  - residual-ipc-four
  - mandala-fig3
  - ysr3-identity
  - ester-branch-recover
  - ester-branch-scs
  - ester-branch-chase
  - ester-branch-myr
  - ester-branch-site
  - fat1-release
  - fat1-acid16
  - fat1-c16
  - fat1-cerotate
  - fat1-deletion
  - fat1-c24
  - fat1-route
  - fat1-drops
  - fat1-amp
  - fat1-eq26
  - ipc-class-assignments
  - ydc1-f2b-tableii
  - mao-chain-length
  - aerts-table1
  - scs7-lipids-residual
  - scs7-lipids-trace
  - scs7-lipids-ap
  - scs7-lipids-apalt
  - scs7-lipids-npalt
  - scs7-lipids-sum
  - scs7-lipids-hydroxy
  - sch9-kin
  - sch9-ypc1
  - sch9-ydc1
  - sch9-tags
  - sch9-vectors
  - sch9-blot
  - sch9-promoters
  - sch9-ydc
  - sch9-ypc
  - sch9-rescue
  - sch9-synthesis
  - sch9-sw4
  - sch9-sw5
  - sch9-sw6
  - sch9-isc1
  - sch9-local
  - sch9-markers
  - sch9-switch
  - sch9-fraction
  - sch9-short
  - sch9-sw8
  - sch9-acid6
  - sch9-strains
  - sch9-lipids
  - sch9-bases
  - sch9-nonoh
  - sch9-oh
  - sch9-age
  - sch9-increase
  - sch9-decrease
  - sch9-sw3
  - cwh43-id
  - cwh43-er
  - cwh43-scope
  - cwh43-loss
  - cwh43-separate
  - cwh43-strains
  - cwh43-rescue
  - cwh43-pool
  - cwh43-inc5
  - cwh43-site
  - cwh43-bases
  - cwh43-micro
  - cwh43-inc3
  - cwh43-inc4
  - cwh43-acyl
  - cwh43-depletion
  - cwh43-anchors
  - cwh43-control
  - cwh43-inc8
  - cwh43-inc9
  - cwh43-fig3
  - ipc-isomers-elo2
  - ipc-isomers-elo3
  - ipc-isomers-ipc
  - ipc-isomers-mipc
  - ipc-isomers-di
  - ipc-isomers-sites
  - ipc-isomers-wt
  - ipc-isomers-scs
  - ipc-isomers-sur
  - ipc-isomers-series
  - ipc-isomers-short
  - ipc-isomers-thesis
  - ipc-isomers-background
  - ipc-isomers-single
  - ipc-isomers-controls
  - ipc-isomers-totals
  - ipc-isomers-tat1
  - ipc-isomers-wtpool
  - ipc-isomers-temperature
  - ipc-isomers-classes
  - ipc-isomers-e2ipc
  - ipc-isomers-e2other
  - ipc-isomers-e3ipc
  - ipc-isomers-e3plot
  - ipc-isomers-e3text
  - ipc-isomers-e3di
  - ipc-isomers-pnascore
  - ipc-isomers-sheet
  - ipc-isomers-s3ipc
  - ipc-isomers-s3mi
  - ipc-isomers-s3di
  - sc-ceramidase-background
  - sc-ceramidase-vectors
  - sc-ceramidase-rows
  - sc-ceramidase-blot
  - sc-ceramidase-alignment
  - sc-ceramidase-ypc
  - sc-ceramidase-ydc
  - sc-ceramidase-wild
  - sc-ceramidase-addback
  - sc-ceramidase-ydlane
  - sc-ceramidase-double
  - sc-ceramidase-mass
  - sc-ceramidase-growth
  - sc-ceramidase-oldgrowth
  - sc-ceramidase-response
  - sc-ceramidase-panel
  - sc-ceramidase-contrast
  - sc-ceramidase-cal
  - sc-ceramidase-species
  - sc-ceramidase-label
  - sc-ceramidase-bases
  - sc-ceramidase-phos
  - sc-ceramidase-deletions
  - sc-ceramidase-ipc
  - sc-ceramidase-mipc
  - sc-ceramidase-profile
  - sc-ceramidase-profile2
  - sc-ceramidase-precursor
  - sc-ceramidase-sur
  - sc-ceramidase-order
  - sc-ceramidase-kin
  - sc-ceramidase-split
  - sc-ceramidase-enzyme
  - sc-ceramidase-dform
  - sc-ceramidase-pform
  - ydc1-c6
  - ypc1-c6
  - scs7-b5-locus
  - scs7-b5-entry
  - scs7-b5-site
  - scs7-b5-protein
  - scs7-b5-fragment
  - scs7-b5-construct
  - scs7-b5-truncation
  - scs7-b5-limit
  - scs7-b5-strains
  - scs7-b5-method
  - scs7-b5-imaging
  - scs7-b5-channels
  - scs7-b5-mipc
  - scs7-b5-mip2c
  - scs7-b5-bars
  - scs7-b5-direction
  - scs7-b5-ferric
  - scs7-b5-ferrous
  - scs7-b5-nadh
  - scs7-b5-nad
  - scs7-b5-proton
  - scs7-b5-acyl
  - scs7-b5-backbone
  - sph-direction-ydc
  - sph-direction-ypc
  - sph-direction-mixture
  - sph-direction-contrast
  - isc1-lipid-pgs
  - isc1-lipid-assay
  - isc1-lipid-input
  - isc1-lipid-rx
  - isc1-lipid-response
  - isc1-lipid-series
  - isc1-lipid-bars
  - isc1-lipid-pi
  - isc1-lipid-ps
  - isc1-lipid-cl
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: All 474 links resolve to the expected entries, including the three qualified
    targets for tagged Isc1. The exports preserve 2,625 direct and 322 endpoint evidence
    entries. The 20,658 edges from other pathways are unchanged.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  evidence_ids:
  - projection
  - source-bindings
findings:
- finding_id: ceramidase-alpha-hydroxy-substrates
  issue_key: sphingolipid-yeast-20261213-ceramidase-alpha-hydroxy-substrates
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Direct turnover of stereodefined 2′-hydroxy phytoceramide remains unmeasured
    for both paralogs
  description: The inspected evidence leaves cleavage of yeast 2′R-hydroxy C26 phytoceramide
    by Ypc1 and Ydc1 unresolved. The C16 assay identifies a different acyl group.
    The Tsc3 comparison follows a dihydroceramide pool and the formation of ceramides
    from a supplied C17 base. It does not measure hydrolysis of the modeled substrate.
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
  - mechanistic_edges[id=isc1-hydroxy-c26-pool]
  - mechanistic_edges[id=isc1-plain-c26-pool]
  - mechanistic_edges[id=mitochondrial-hydroxy-c26]
  - mechanistic_edges[id=mitochondrial-plain-c26]
  - mechanistic_edges[id=ipc-synthase-erad]
  - mechanistic_edges[id=ypc1-erad-response]
  - mechanistic_edges[id=ydc1-erad-response]
  - mechanistic_edges[id=sur2-erad-response]
  - references[id=PMID:36638172]
  - references[id=DOI:10.1126/sciadv.add8579]
  - mechanistic_edges[id=edge-019]
  - mechanistic_edges[id=edge-076]
  - mechanistic_edges[id=edge-133]
  - mechanistic_edges[id=edge-153]
  - mechanistic_edges[id=candidate-ipc-to-isc1]
  - mechanistic_edges[id=candidate-mipc-to-isc1]
  - mechanistic_edges[id=yeast-phytoceramide-synthase-to-scs7]
  - references[id=PMID:26977056]
  - references[id=DOI:10.1194/jlr.D066472]
  - mechanistic_edges[id=ypc1-33756-64124]
  - mechanistic_edges[id=edge-154]
  - mechanistic_edges[id=edge-157]
  - mechanistic_edges[id=ypc1-phs-pool]
  - mechanistic_edges[id=ypc1-dhs-pool]
  - mechanistic_edges[id=ypc1-phs1p-pool]
  - references[id=PMID:27008706]
  - references[id=DOI:10.18632/oncotarget.8195]
  - references[id=PMID:22738231]
  - references[id=PMID:9677363]
  - mechanistic_edges[id=tsc3-phs-pool]
  - mechanistic_edges[id=tsc3-c26-dhc-pool]
  - mechanistic_edges[id=tsc10-to-c26-dihydroceramide]
  - mechanistic_edges[id=ypk1-lac1]
  - mechanistic_edges[id=ypk1-lag1]
  - references[id=PMID:30154231]
  - references[id=PMID:25279700]
  - mechanistic_edges[id=ypc1-c16-condensation]
  - mechanistic_edges[id=ypc1-33757-65107]
  - mechanistic_edges[id=location-7d277fddf7af]
  - mechanistic_edges[id=edge-011]
  - mechanistic_edges[id=nem-inhibits-ypc1-c16-condensation]
  - mechanistic_edges[id=edge-161]
  - mechanistic_edges[id=ceramide-transfer-to-aur1]
  - mechanistic_edges[id=c26-ceramide-for-transfer]
  - mechanistic_edges[id=svf1-bound-ceramide]
  - references[id=PMID:36897280]
  - references[id=PMID:28011845]
  - references[id=PMID:11733544]
  - references[id=CHEBI:17761]
  - mechanistic_edges[id=aba-ipc-synthase]
  - mechanistic_edges[id=lag1-ipc-labeling]
  - mechanistic_edges[id=lag1-mipc-labeling]
  - mechanistic_edges[id=ydc1-ipc-supply]
  - mechanistic_edges[id=sur2-ipc-composition]
  - mechanistic_edges[id=aba-ipc-labeling]
  - mechanistic_edges[id=aba-ceramide-accumulation]
  - mechanistic_edges[id=aba-hydroxy-acid-signal]
  - references[id=CHEBI:60245]
  - references[id=CHEBI:25168]
  - references[id=CHEBI:10283]
  - references[id=PMID:19210614]
  - references[id=PMID:26752183]
  - references[id=DOI:10.1371/journal.pone.0145831.s001]
  - mechanistic_edges[id=ypc1-c16-phytoceramide-response]
  - mechanistic_edges[id=ypc1-c26-phytoceramide-response]
  - references[id=PMID:23620586]
  - mechanistic_edges[id=ypc1-33757-64124]
  - mechanistic_edges[id=ypc1-33757-7896]
  - mechanistic_edges[id=ypc1-ipc-supply]
  - references[id=DOI:10.1111/1567-1364.12169]
  - mechanistic_edges[id=edge-006]
  - mechanistic_edges[id=edge-022]
  - mechanistic_edges[id=edge-060]
  - mechanistic_edges[id=edge-096]
  - mechanistic_edges[id=edge-138]
  - mechanistic_edges[id=edge-152]
  - mechanistic_edges[id=edge-178]
  - mechanistic_edges[id=complex-f96a0dffb400]
  - mechanistic_edges[id=complex-82c199a2d6e6]
  - mechanistic_edges[id=complex-981742557bf6]
  - mechanistic_edges[id=location-f1f67fe5b506]
  - mechanistic_edges[id=csh1-ipc-mannose]
  - mechanistic_edges[id=csh1-golgi]
  - mechanistic_edges[id=sur1-golgi]
  - mechanistic_edges[id=csh1-er-fraction]
  - mechanistic_edges[id=csg2-csh1-distribution]
  - mechanistic_edges[id=csg2-sur1-response]
  - mechanistic_edges[id=calcium-sur1-abundance]
  - mechanistic_edges[id=calcium-mipc-label]
  - references[id=UniProtKB:P38287]
  - references[id=PMID:14583628]
  - references[id=PMID:17220303]
  - mechanistic_edges[id=edge-069]
  - mechanistic_edges[id=aur1-ceramide-pool]
  - mechanistic_edges[id=ypc1-ceramide-label]
  - mechanistic_edges[id=ypc1-hydroxy-c26-label]
  - references[id=PMID:22166213]
  - mechanistic_edges[id=mpo1-er]
  - mechanistic_edges[id=mpo1-ferrous-iron]
  - mechanistic_edges[id=mpo1-free-acid]
  - mechanistic_edges[id=mpo1-c16-example]
  - mechanistic_edges[id=mpo1-family-substrate]
  - mechanistic_edges[id=mpo1-family-oxygen]
  - mechanistic_edges[id=mpo1-family-fatty-acid]
  - mechanistic_edges[id=mpo1-family-carbon-dioxide]
  - mechanistic_edges[id=mpo1-family-water]
  - mechanistic_edges[id=mpo1-c16-substrate]
  - mechanistic_edges[id=mpo1-c16-oxygen]
  - mechanistic_edges[id=mpo1-c16-fatty-acid]
  - mechanistic_edges[id=mpo1-c16-carbon-dioxide]
  - mechanistic_edges[id=mpo1-c16-water]
  - mechanistic_edges[id=ypc1-to-mpo1]
  - mechanistic_edges[id=ydc1-to-mpo1]
  - participants[id=UniProtKB:P25338]
  - reactions[id=RHEA:62421]
  - reactions[id=RHEA:62405]
  - references[id=UniProtKB:P25338]
  - references[id=PMID:30530523]
  - references[id=RHEA:62421]
  - references[id=RHEA:62405]
  - references[id=CHEBI:75927]
  - references[id=PMID:32350077]
  - mechanistic_edges[id=dhs-c18-residual-ipc]
  - mechanistic_edges[id=dhs-c20-residual-ipc]
  - participants[id=CHEBI:57817]
  - participants[id=CHEBI:64887]
  - participants[id=CHEBI:60245]
  - references[id=CHEBI:64887]
  - references[id=PMID:21173150]
  - references[id=DOI:10.1074/jbc.M110.176875]
  - mechanistic_edges[id=lro1-ceramide-ester]
  - mechanistic_edges[id=dga1-ceramide-ester]
  - mechanistic_edges[id=ceramide-ester-acceptor]
  - mechanistic_edges[id=ceramide-ester-product]
  - mechanistic_edges[id=ypc1-phytoceramide-for-ester]
  - mechanistic_edges[id=ypc1-dihydroceramide-for-ester]
  - mechanistic_edges[id=hydroxy-c26-for-ester]
  - participants[id=UniProtKB:P40345]
  - participants[id=UniProtKB:Q08650]
  - participants[id=CHEBI:228243]
  - reactions[id=GO:0034318]
  - references[id=CHEBI:228243]
  - references[id=GO:0034318]
  - references[id=UniProtKB:P40345]
  - references[id=UniProtKB:Q08650]
  - mechanistic_edges[id=ypc1-33756-7896]
  - mechanistic_edges[id=fat1-c26-cerotate]
  - mechanistic_edges[id=fat1-hexacosanoyl-coa]
  - mechanistic_edges[id=ypc1-c16-to-fat1]
  - participants[id=CHEBI:31013]
  - reactions[id=RHEA:43749]
  - references[id=PMID:42873638]
  - mechanistic_edges[id=scs7-c26-nonhydroxylated-pool]
  - mechanistic_edges[id=scs7-c26-hydroxylated-pool]
  - mechanistic_edges[id=sur2-c26-nonhydroxylated-pool]
  - mechanistic_edges[id=sur2-c26-hydroxylated-pool]
  - references[id=PMID:42320792]
  - references[id=DOI:10.1016/j.nbt.2026.06.005]
  - mechanistic_edges[id=sch9-ypc1-abundance]
  - mechanistic_edges[id=sch9-ydc1-abundance]
  - mechanistic_edges[id=sch9-isc1-distribution]
  - mechanistic_edges[id=sch9-c26-phytoceramide-pool]
  - mechanistic_edges[id=sch9-hydroxy-c26-phytoceramide-pool]
  - mechanistic_edges[id=sch9-dhs-pool]
  - mechanistic_edges[id=sch9-phs-pool]
  - mechanistic_edges[id=sch9-phs-phosphate-pool]
  - mechanistic_edges[id=isc1-dihydro-c26-pool]
  - references[id=UniProtKB:P11792]
  - references[id=PMID:24196832]
  - references[id=PMID:21707788]
  - references[id=PMID:29496584]
  - references[id=PMID:23226203]
  - references[id=DOI:10.1091/mbc.E13-06-0340]
  - mechanistic_edges[id=cwh43-anchor-remodeling]
  - mechanistic_edges[id=cwh43-er-membrane]
  - mechanistic_edges[id=ceramide-anchor-er]
  - mechanistic_edges[id=sur2-anchor-composition]
  - mechanistic_edges[id=hexacosanoyl-coa-anchor-label]
  - references[id=UniProtKB:P25618]
  - references[id=GO:0120574]
  - references[id=PMID:19074599]
  - references[id=PMID:17761529]
  - references[id=PMID:17714445]
  - mechanistic_edges[id=scs7-ipc-hydroxylation]
  - mechanistic_edges[id=scs7-mipc-hydroxylation]
  - mechanistic_edges[id=scs7-mip2c-hydroxylation]
  - mechanistic_edges[id=sur2-ipc-hydroxylation]
  - mechanistic_edges[id=sur2-mipc-hydroxylation]
  - mechanistic_edges[id=sur2-mip2c-hydroxylation]
  - mechanistic_edges[id=elo2-ipc-profile]
  - mechanistic_edges[id=elo2-mipc-profile]
  - mechanistic_edges[id=elo2-mip2c-profile]
  - mechanistic_edges[id=elo3-ipc-profile]
  - mechanistic_edges[id=elo3-mipc-profile]
  - mechanistic_edges[id=elo3-mip2c-profile]
  - mechanistic_edges[id=edge-015]
  - mechanistic_edges[id=candidate-mip2c-to-isc1]
  - references[id=PMID:16498600]
  - references[id=PMID:24875539]
  - references[id=PMID:19174513]
  - references[id=CHEBI:62682]
  - references[id=UniProtKB:P25358]
  - references[id=UniProtKB:P40319]
  - mechanistic_edges[id=ydc1-dhs-pool]
  - mechanistic_edges[id=ydc1-phs-pool]
  - mechanistic_edges[id=ypc1-dhs1p-label]
  - mechanistic_edges[id=ypc1-mipc-label]
  - mechanistic_edges[id=ydc1-dhs1p-label]
  - mechanistic_edges[id=ydc1-mipc-label]
  - mechanistic_edges[id=ydc1-phs1p-label]
  - mechanistic_edges[id=c6-base-to-sur2]
  - mechanistic_edges[id=c6-base-to-lcb4]
  - mechanistic_edges[id=c6-base-to-lcb5]
  - mechanistic_edges[id=edge-149]
  - mechanistic_edges[id=edge-183]
  - references[id=CHEBI:57939]
  - references[id=CHEBI:64795]
  - references[id=PMID:10900202]
  - references[id=PMID:24866405]
  - references[id=PMID:25345524]
  - references[id=PMID:42947429]
  - references[id=PMID:9368039]
  - references[id=RHEA:15466]
  - references[id=RHEA:33520]
  - references[id=RHEA:38888]
  - mechanistic_edges[id=cyb5-mipc-pool]
  - mechanistic_edges[id=cyb5-mip2c-pool]
  - mechanistic_edges[id=yeast-33664-16518]
  - references[id=PMID:37440478]
  - mechanistic_edges[id=ypc1-33756-15377]
  - mechanistic_edges[id=ypc1-33757-15377]
  - reactions[id=gomodel:CERAMIDASE-YEAST-RXN]
  - reactions[id=gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1/6a4c244800006275]
  - reactions[id=RHEA:33756]
  - reactions[id=RHEA:33757]
  - mechanistic_edges[id=isc1-cleaves-mipc]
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
  - isc1-lipid-normalization
  - isc1-c26-decrease
  - isc1-c26-increase
  - isc1-c26-configuration
  - isc1-normal-enrichment
  - isc1-nonhydroxylated
  - isc1-native-fraction
  - isc1-panel-5a
  - isc1-panel-5b
  - ipc-erad-aur
  - ipc-erad-allele
  - ipc-erad-bases
  - ipc-erad-lipid
  - ipc-erad-mixed
  - ipc-erad-sheets
  - ipc-erad-constructs
  - ipc-erad-ypc1
  - ipc-erad-ydc1
  - ipc-erad-flag-panel
  - ipc-erad-cell-pairs
  - ipc-erad-zip
  - sph-flux-spectrum
  - sph-flux-fragments
  - sph-flux-synthases
  - sph-flux-double
  - sph-flux-length
  - sph-flux-scs7
  - sph-flux-strain
  - sph-flux-accumulation
  - sph-flux-downstream
  - sph-flux-ipc
  - sph-flux-mipc
  - sph-flux-timing
  - sph-flux-peaks
  - sph-flux-native
  - sph-flux-native-length
  - sph-flux-native-classes
  - ypc1-study-construct
  - ypc1-study-strain
  - ypc1-study-assay
  - ypc1-study-hydrolysis
  - ypc1-study-phs
  - ypc1-study-dhs
  - ypc1-study-phsp
  - ypc1-study-single
  - ypc1-study-double
  - ypc1-study-loss
  - ypc1-study-acceptors
  - ypc1-study-partition
  - ypc1-study-ester
  - ypc1-study-analog
  - ypc1-study-bands
  - ypc1-check-residual
  - ypc1-check-units
  - ypc1-check-pool
  - ypc1-check-deletion
  - ypc1-check-vector
  - ypc1-check-resolution
  - tsc10-study-phspool
  - tsc10-study-dhcpool
  - tsc10-study-c17
  - tsc10-study-combined
  - tsc10-check-chain
  - tsc10-check-labeling
  - tsc10-check-joint
  - ypc1-direction-compound
  - ypc1-direction-identity
  - ypc1-direction-tags
  - ypc1-direction-rescue
  - ypc1-direction-reverse
  - ypc1-direction-nem
  - ypc1-direction-retained
  - ypc1-direction-redox
  - ypc1-direction-species
  - ypc1-direction-hosts
  - ypc1-direction-control
  - ypc1-direction-scs7
  - ypc1-direction-pool
  - ypc1-direction-construct
  - ypc1-direction-expression
  - ypc1-direction-cerebrin-711
  - ypc1-direction-cerebrin-712
  - ypc1-direction-cerebrin-713
  - ypc1-direction-cerebrin-714
  - ypc1-direction-hrcak-246833
  - ypc1-direction-PMID-4351782
  - cer-delivery-cer
  - cer-delivery-model
  - cer-delivery-bound
  - cer-delivery-pools
  - cer-delivery-sec
  - cer-delivery-s6
  - cer-delivery-s7
  - cer-delivery-lysate
  - cer-delivery-order
  - cer-delivery-acceptor
  - cer-delivery-trace
  - cer-delivery-tether
  - cer-delivery-choice
  - cer-pools-ydcstrain
  - cer-pools-trace
  - cer-pools-profile
  - cer-pools-mass
  - cer-pools-select
  - cer-pools-ion
  - cer-pools-hyp
  - cer-pools-strain
  - cer-pools-residual
  - cer-pools-short
  - cer-pools-apex
  - cer-pools-notation
  - hu-pools-ypc
  - hu-pools-isoforms
  - hu-pools-growth
  - hu-pools-ratio
  - hu-pools-c16
  - hu-pools-c26
  - hu-pools-alpha
  - hu-pools-isc
  - hu-pools-prep
  - hu-pools-chem26
  - hu-pools-F2
  - hu-pools-F4
  - hu-pools-F6
  - hu-pools-model
  - ypc-competition-gene
  - ypc-competition-one
  - ypc-competition-two
  - ypc-competition-tracer
  - ypc-competition-compare
  - ypc-competition-hydroxy
  - ypc-competition-bases
  - ypc-competition-cells
  - ypc-competition-species
  - ypc-competition-endogenous
  - ypc-competition-inference
  - ypc-competition-access
  - ypc-competition-S5a
  - ypc-competition-S5b
  - ipc-mannose-identity
  - ipc-mannose-enzyme
  - ipc-mannose-partners
  - ipc-mannose-surseq
  - ipc-mannose-separate
  - ipc-mannose-strains
  - ipc-mannose-loss
  - ipc-mannose-species
  - ipc-mannose-ipt
  - ipc-mannose-donor
  - ipc-mannose-plasmids
  - ipc-mannose-gradient
  - ipc-mannose-spots
  - ipc-mannose-trypsin
  - ipc-mannose-shgrades
  - ipc-mannose-turnover
  - ipc-mannose-sites
  - ipc-mannose-model
  - ipc-mannose-tagged
  - ipc-mannose-rna
  - ipc-mannose-calcium
  - ipc-mannose-limits
  - ipc-mannose-assembly
  - ipc-mannose-distribution
  - ipc-mannose-metals
  - aur1-ceramide-aur
  - aur1-ceramide-growth
  - aur1-ceramide-lip
  - aur1-ceramide-promoter
  - aur1-ceramide-strain
  - aur1-ceramide-pulse
  - aur1-ceramide-denominator
  - aur1-ceramide-bands
  - aur1-ceramide-red
  - aur1-ceramide-blue
  - aur1-ceramide-growthmode
  - aur1-ceramide-inactive
  - aur1-ceramide-other
  - aur1-ceramide-free
  - aur1-ceramide-epmc-abstract
  - aur1-ceramide-aur1-s2
  - aur1-ceramide-aur1-fig3
  - aur1-ceramide-aur1-fig4
  - aur1-ceramide-aur1-fig5
  - mpo1-acids-gene
  - mpo1-acids-oxidase
  - mpo1-acids-iron
  - mpo1-acids-membrane
  - mpo1-acids-purified
  - mpo1-acids-rescue
  - mpo1-acids-reporter
  - mpo1-acids-image
  - mpo1-acids-memassay
  - mpo1-acids-long
  - mpo1-acids-dose
  - mpo1-acids-pools
  - mpo1-acids-labels
  - mpo1-acids-cycle
  - mpo1-acids-chem
  - mpo1-acids-familyin
  - mpo1-acids-familyout
  - mpo1-acids-c16in
  - mpo1-acids-c16out
  - residual-ipc-short
  - residual-ipc-long
  - residual-ipc-ipc
  - residual-ipc-strain
  - residual-ipc-stock
  - residual-ipc-compare
  - residual-ipc-shortsignal
  - residual-ipc-longsignal
  - residual-ipc-origin
  - residual-ipc-lyso
  - residual-ipc-drug
  - residual-ipc-ratio
  - residual-ipc-sums
  - residual-ipc-norm
  - residual-ipc-mass
  - residual-ipc-label
  - residual-ipc-conflict
  - residual-ipc-four
  - cer-pools-lagstrain
  - ester-branch-class
  - ester-branch-activity
  - ester-branch-lro
  - ester-branch-dga
  - ester-branch-p16
  - ester-branch-d16
  - ester-branch-p26
  - ester-branch-rescue
  - ester-branch-dhs
  - ester-branch-phs
  - ester-branch-tag
  - ester-branch-purified
  - ester-branch-mass
  - ester-branch-site
  - ester-branch-dextract
  - ester-branch-whole
  - ester-branch-induce
  - ester-branch-order
  - ester-branch-recover
  - ester-branch-scs
  - ester-branch-chase
  - ester-branch-myr
  - ester-annotation-p40345
  - ester-annotation-q08650
  - fat1-release
  - fat1-acid16
  - fat1-c16
  - fat1-class
  - fat1-deletion
  - fat1-c24
  - fat1-cerotate
  - fat1-amp
  - fat1-drops
  - fat1-route
  - fat1-eq26
  - ipc-class-assignments
  - scs7-lipids-design
  - scs7-lipids-classes
  - scs7-lipids-residual
  - scs7-lipids-groups
  - scs7-lipids-np
  - scs7-lipids-ap
  - scs7-lipids-sum
  - scs7-lipids-s3
  - scs7-lipids-labels
  - scs7-lipids-trace
  - scs7-lipids-c46
  - scs7-lipids-apalt
  - scs7-lipids-npalt
  - scs7-lipids-epmc
  - scs7-lipids-base
  - scs7-lipids-plain
  - scs7-lipids-hydroxy
  - scs7-lipids-SCS7
  - scs7-lipids-SUR2
  - sch9-kin
  - sch9-ypc1
  - sch9-ydc1
  - sch9-tags
  - sch9-vectors
  - sch9-blot
  - sch9-promoters
  - sch9-ydc
  - sch9-ypc
  - sch9-rescue
  - sch9-synthesis
  - sch9-sw4
  - sch9-sw5
  - sch9-sw6
  - sch9-strains
  - sch9-lipids
  - sch9-bases
  - sch9-nonoh
  - sch9-oh
  - sch9-age
  - sch9-increase
  - sch9-decrease
  - sch9-sw3
  - sch9-isc1
  - sch9-local
  - sch9-markers
  - sch9-switch
  - sch9-fraction
  - sch9-short
  - sch9-sw8
  - sch9-acid6
  - cwh43-id
  - cwh43-er
  - cwh43-scope
  - cwh43-loss
  - cwh43-separate
  - cwh43-strains
  - cwh43-rescue
  - cwh43-pool
  - cwh43-inc5
  - cwh43-acyl
  - cwh43-depletion
  - cwh43-anchors
  - cwh43-control
  - cwh43-inc8
  - cwh43-inc9
  - cwh43-fig3
  - cwh43-site
  - cwh43-bases
  - cwh43-micro
  - cwh43-inc3
  - cwh43-inc4
  - ipc-isomers-elo2
  - ipc-isomers-elo3
  - ipc-isomers-ipc
  - ipc-isomers-mipc
  - ipc-isomers-di
  - ipc-isomers-sites
  - ipc-isomers-wt
  - ipc-isomers-scs
  - ipc-isomers-sur
  - ipc-isomers-series
  - ipc-isomers-short
  - ipc-isomers-thesis
  - ipc-isomers-background
  - ipc-isomers-single
  - ipc-isomers-controls
  - ipc-isomers-totals
  - ipc-isomers-tat1
  - ipc-isomers-wtpool
  - ipc-isomers-temperature
  - ipc-isomers-classes
  - ipc-isomers-e2ipc
  - ipc-isomers-e2other
  - ipc-isomers-e3ipc
  - ipc-isomers-e3plot
  - ipc-isomers-e3text
  - ipc-isomers-e3di
  - ipc-isomers-pnascore
  - ipc-isomers-sheet
  - ipc-isomers-s3ipc
  - ipc-isomers-s3mi
  - ipc-isomers-s3di
  - sc-ceramidase-background
  - sc-ceramidase-vectors
  - sc-ceramidase-rows
  - sc-ceramidase-blot
  - sc-ceramidase-alignment
  - sc-ceramidase-ypc
  - sc-ceramidase-ydc
  - sc-ceramidase-wild
  - sc-ceramidase-addback
  - sc-ceramidase-ydlane
  - sc-ceramidase-double
  - sc-ceramidase-mass
  - sc-ceramidase-growth
  - sc-ceramidase-oldgrowth
  - sc-ceramidase-response
  - sc-ceramidase-panel
  - sc-ceramidase-contrast
  - sc-ceramidase-cal
  - sc-ceramidase-species
  - sc-ceramidase-label
  - sc-ceramidase-bases
  - sc-ceramidase-phos
  - sc-ceramidase-deletions
  - sc-ceramidase-ipc
  - sc-ceramidase-mipc
  - sc-ceramidase-profile
  - sc-ceramidase-profile2
  - sc-ceramidase-precursor
  - sc-ceramidase-sur
  - sc-ceramidase-order
  - sc-ceramidase-kin
  - sc-ceramidase-split
  - sc-ceramidase-enzyme
  - sc-ceramidase-dform
  - sc-ceramidase-pform
  - scs7-b5-mipc
  - scs7-b5-mip2c
  - scs7-b5-bars
  - scs7-b5-strains
  - scs7-b5-method
  - scs7-b5-imaging
  - scs7-b5-channels
  - scs7-b5-acyl
  - scs7-b5-truncation
  - scs7-b5-limit
  - sph-direction-ydc
  - sph-direction-ypc
  - sph-direction-mixture
  - sph-direction-contrast
  - sph-direction-cleave
  - sph-direction-form
  - isc1-lipid-pgs
  - isc1-pgs1-limit
  - isc1-lipid-assay
  - isc1-lipid-bars
  - isc1-lipid-input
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261220T064742Z-yeast-c26-ceramide-assemblies-and-hydroxylation
    finding_id: ceramidase-alpha-hydroxy-substrates
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T082346Z-yeast-isc1-phosphosphingolipid-turnover
    finding_id: ceramidase-alpha-hydroxy-substrates
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T134607Z-yeast-ipc-erad
    finding_id: ceramidase-alpha-hydroxy-substrates
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T150141Z-yeast-sphingoid-flux
    finding_id: ceramidase-alpha-hydroxy-substrates
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T190456Z-yeast-ypc1-base-pools
    finding_id: ceramidase-alpha-hydroxy-substrates
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T203020Z-yeast-tsc10-and-spt
    finding_id: ceramidase-alpha-hydroxy-substrates
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T024503Z-yeast-ypc1-condensation
    finding_id: ceramidase-alpha-hydroxy-substrates
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T115754Z-yeast-ceramide-golgi
    finding_id: ceramidase-alpha-hydroxy-substrates
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T143004Z-yeast-ceramide-hydrolysis
    finding_id: ceramidase-alpha-hydroxy-substrates
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T033023Z-yeast-ypc1-hydroxyurea
    finding_id: ceramidase-alpha-hydroxy-substrates
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T063421Z-yeast-ypc1-competition
    finding_id: ceramidase-alpha-hydroxy-substrates
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T151046Z-yeast-csh1-ipc
    finding_id: ceramidase-alpha-hydroxy-substrates
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T202340Z-yeast-aur1-ceramide
    finding_id: ceramidase-alpha-hydroxy-substrates
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T024131Z-yeast-mpo1-sphingolipids
    finding_id: ceramidase-alpha-hydroxy-substrates
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T105219Z-yeast-ceramide-residual
    finding_id: ceramidase-alpha-hydroxy-substrates
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T141854Z-yeast-ceramide-esters
    finding_id: ceramidase-alpha-hydroxy-substrates
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T170426Z-yeast-fat1-c26
    finding_id: ceramidase-alpha-hydroxy-substrates
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T194503Z-yeast-scs7-phytoceramide
    finding_id: ceramidase-alpha-hydroxy-substrates
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T223805Z-yeast-sch9-isc1
    finding_id: ceramidase-alpha-hydroxy-substrates
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T034825Z-yeast-cwh43-anchors
    finding_id: ceramidase-alpha-hydroxy-substrates
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T081721Z-yeast-ipc-isomers
    finding_id: ceramidase-alpha-hydroxy-substrates
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T135544Z-yeast-ceramidase
    finding_id: ceramidase-alpha-hydroxy-substrates
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T185805Z-yeast-scs7-electron-supply
    finding_id: ceramidase-alpha-hydroxy-substrates
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T202917Z-yeast-sphingolipid-directions
    finding_id: ceramidase-alpha-hydroxy-substrates
  disposition_reason: Isc1 releases ceramide from MIPC by phosphodiester hydrolysis.
    Neither a higher rate of this reaction nor binding to a phospholipid shows that
    Ypc1 or Ydc1 hydrolyzes the amide bond of a 2′R-hydroxy C26 phytoceramide. The
    available isozyme assays used other substrates.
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261220T064742Z-yeast-c26-ceramide-assemblies-and-hydroxylation
    finding_id: ysr3-phytosphingosine-phosphate
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T082346Z-yeast-isc1-phosphosphingolipid-turnover
    finding_id: ysr3-phytosphingosine-phosphate
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T134607Z-yeast-ipc-erad
    finding_id: ysr3-phytosphingosine-phosphate
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T150141Z-yeast-sphingoid-flux
    finding_id: ysr3-phytosphingosine-phosphate
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T190456Z-yeast-ypc1-base-pools
    finding_id: ysr3-phytosphingosine-phosphate
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T203020Z-yeast-tsc10-and-spt
    finding_id: ysr3-phytosphingosine-phosphate
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T024503Z-yeast-ypc1-condensation
    finding_id: ysr3-phytosphingosine-phosphate
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T115754Z-yeast-ceramide-golgi
    finding_id: ysr3-phytosphingosine-phosphate
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T143004Z-yeast-ceramide-hydrolysis
    finding_id: ysr3-phytosphingosine-phosphate
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T033023Z-yeast-ypc1-hydroxyurea
    finding_id: ysr3-phytosphingosine-phosphate
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T063421Z-yeast-ypc1-competition
    finding_id: ysr3-phytosphingosine-phosphate
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T151046Z-yeast-csh1-ipc
    finding_id: ysr3-phytosphingosine-phosphate
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T202340Z-yeast-aur1-ceramide
    finding_id: ysr3-phytosphingosine-phosphate
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T024131Z-yeast-mpo1-sphingolipids
    finding_id: ysr3-phytosphingosine-phosphate
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T105219Z-yeast-ceramide-residual
    finding_id: ysr3-phytosphingosine-phosphate
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T141854Z-yeast-ceramide-esters
    finding_id: ysr3-phytosphingosine-phosphate
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T170426Z-yeast-fat1-c26
    finding_id: ysr3-phytosphingosine-phosphate
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T194503Z-yeast-scs7-phytoceramide
    finding_id: ysr3-phytosphingosine-phosphate
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T223805Z-yeast-sch9-isc1
    finding_id: ysr3-phytosphingosine-phosphate
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T034825Z-yeast-cwh43-anchors
    finding_id: ysr3-phytosphingosine-phosphate
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T081721Z-yeast-ipc-isomers
    finding_id: ysr3-phytosphingosine-phosphate
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T135544Z-yeast-ceramidase
    finding_id: ysr3-phytosphingosine-phosphate
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T185805Z-yeast-scs7-electron-supply
    finding_id: ysr3-phytosphingosine-phosphate
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T202917Z-yeast-sphingolipid-directions
    finding_id: ysr3-phytosphingosine-phosphate
  disposition_reason: The W303 membrane result with extra LBP2 still supports the
    Ysr3 assignment. The phospholipid comparisons tested Isc1, and the evidence for
    the distinct phosphatase on edge-055 is unchanged.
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
- Only selected indexed publisher passages were available for Sawai et al. and the
  growth-dependent localization study. Their figures were assessed through captions
  and reported results. For the PGS1 comparison only the MED abstract was used. A
  direct interaction with a particular phospholipid remains unassigned.
- The S288C gene and protein are reference identities. The phospholipase study names
  JK9-3dα and the mitochondrial manuscript names JK93α. No strain or sequence equivalence
  was inferred. The small residual M(IP)₂C signal in deletion lysate was preserved
  despite the broader abstract wording.
- The three predicted substrate transfers require overlap of the two lipid classes.
  An isomeric structure comparison gave matching results for a C18 phytosphingosine
  carrying a 2′R-hydroxy C26 chain when mannose configuration was retained. Inverting
  that configuration abolished the match without changing formula or charge. This
  example does not measure the acyl species or trace a transport route.
- Fig. 5A uses WT divided by deletion, whereas Fig. 5B uses deletion divided by WT.
  The 6.94% value is the amount remaining in deletion mitochondria reported in the
  Results. The 21.7 and 2.58 ratios compare each mitochondrial preparation with its
  own whole-cell value. Recovery in the FLAG sample was partial. The data leave catalytic
  sidedness, acyl stereochemistry and the origin of the mitochondrial lipids unresolved.
- Structural overlap and the kinetic behavior of a fluorescent short-chain substrate
  describe different measurements. The two earlier kinetic comparisons and the Aur1
  location study are limited here to their MED abstracts. The structural assay does
  not measure native C26 turnover.
- The results for selected ERAD substrates cannot be extended to all protein degradation.
  The separate tagged Erg3 comparisons of ubiquitination and extraction were read
  from the primary text and legends. The microscopy and biochemical data do not place
  a particular hydrolysis reaction within the ER.
- The paper favors α-hydroxy phytoceramide. The CPY* response persisted without Scs7.
  The Cer 44:0;4 signal alone cannot resolve either chain allocation or acyl configuration.
  The pellet includes plasma membrane as well as ER.
- Figure 5H and the legend name Flag tags and the legend specifies GPD. Table S2 lists
  PGK1 and V5. Which construct was used remains uncertain. The reporter comparison
  supports neither direct cleavage nor a quantitative ranking of native ceramidases.
- The dataset names for fractionation and the Elo3 comparison are reversed in the
  PDF relative to the ZIP contents. The workbook headers and raw measurements determine
  the comparisons used here. Blank values do not establish absence.
- The article text gives 10 µM for the Figure 2 spectrum. The figure legend and supplementary
  fragmentation legend give 25 µM. The review uses the peak identities and makes no
  quantitative comparison across those spectra.
- The C17 tracer is one carbon shorter than the modeled C18 base. The 43-carbon tracer
  product has supporting fragments for each chain. The endogenous 44-carbon mass alone
  leaves the chain split and stereochemistry open.
- Table S1 assigns the double synthase deletion to W303-1A and the elo3, scs7 and
  yor1 deletions to BY4742 derivatives. Figure 4C plots the precursor. The statement
  about loss of conversion to ceramide C also uses the authors’ text.
- For PMID 16498600, the checksum identifies the Europe PMC MED record. The strain,
  chain assignments and relative signals come from the institutional copy of the article
  read as text. The underlying spectra were not reanalyzed. The wild type and individual
  mutants came from different backgrounds.
- The figure checks compare the ordering of the bars within each panel. No underlying
  replicate values were recovered from the figures. The washout plots show amounts
  per optical density and cannot establish a zero turnover rate or enzyme-specific
  cleavage.
- The three measured pool responses compare the expressed FLAG-tagged protein to C27F.
  The plot names the lipid pools without resolving individual sphingoid chain lengths.
  The graph uses the named base or phosphate to identify each readout. The measurements
  do not establish the stoichiometry of a specific precursor.
- The C16 activity assay is a comparison in microsomes. The mutant signal is above
  the axis. The authors do not specify how the final extract was scaled to the reaction
  volume for the reported units. The review uses relative activity only.
- The earlier C27A result is a complementation test in the reverse direction. The
  C27F comparison measures a different substitution and includes a forward activity
  assay. Neither demonstrates that Cys27 directly catalyzes bond cleavage.
- The ypc1 single-mutant panel gives no independent estimate of Ydc1 activity. The
  double-mutant result is compatible with overlapping function, yet it does not establish
  that compensation occurred or identify the acyl substrate.
- The yeast kinase paper was available as an indexed abstract. It supports substrate
  use by both proteins and the reported share of activity. The detailed construct
  and assay conditions could not be checked in the full paper. The later double-mutant
  comparison lists lcb4-1 lcb5-1 in the strain table.
- The plotted labels for the day 0 YPC1 RNA response in the msn2 msn4 comparison conflict
  with the Results. This review assigns no direction to that regulatory effect. The
  single and double mutants also differ in strain background.
- Six studies were available at abstract scope. They support the reported mutant comparisons,
  subunit behavior, enzyme activities and Tsc10 topology. The complete assay controls,
  strain details and figures for those six studies were unavailable.
- The two transferase activity identifiers describe one reaction. The ability of recombinant
  Tsc10 to reduce the product does not demonstrate a channel between the two enzymes.
  The reaction resource supplies the ionic forms and proton balance.
- In the Tsc3 study, cellular dihydrosphingosine changed in opposite directions between
  the defined-medium and vector comparisons. The plasmid test also changes the medium.
  These data do not isolate a medium effect or a single direction for dihydrosphingosine.
- The microsome plot and its caption differ in their normalization units. The graph
  uses directions and the paired tests printed on each panel. These comparisons do
  not establish a specific binding site for alanine or a genotype-by-treatment interaction.
- The C17 base tracer and the cellular C18 pool describe different molecules. Figure
  6D names a phytoceramide on the plot and a free base in the caption. No stereospecific
  product assignment depends on that panel.
- The cellular loss of Lag1 phosphorylation after YPK1 deletion is reported in the
  text. Figure 3B displays Lac1. The Figure 6C legend and Results differ on the Lac1
  tag. The assay changed both subunits and used a C18 acyl donor. It does not measure
  their individual C26 preferences.
- The plotted percentages in the microsome experiments refer to lane counts. They
  do not give an absolute synthesis rate. Figure 2C reports two independent assays
  and Figure 2D reports three, each in duplicate.
- The five letters in each variant denote native cysteine positions. The linker may
  add cysteines. The Figure 2D caption identifies the strains but leaves the tag unspecified.
  The 2013 strain supplement was unavailable from the checked sources. The His6-V5
  construct in Figure 4E is distinct from the reporters used for growth.
- The labeling experiment compares a constitutive YPC1 construct with a GFP vector.
  The induced variants, the knockout comparison and the C27F hydrolysis measurements
  use other preparations. The small free acid signal in the Scs7 comparison is described
  without a mutant panel.
- The historical yeast cerebrin papers concern mixtures of isolated acids. The 1956
  assignment uses changes in molecular rotation. It cannot establish the intact lipid
  species, yeast strain or direction of a particular ceramidase reaction.
- The 44:0;4 composition in lipidomics is compatible with the species used for docking.
  It cannot establish the positions or stereochemistry of the hydroxyl groups. No
  released acyl product was measured in these assays.
- Svf1 binding and localization were studied with different C-terminal tags. H273A/H274A
  also altered recovery of a control lipid and localization. The mutant does not isolate
  a specific transfer defect.
- The single sec12 mutant has a higher mean MIPC 44:0;4 peak area in Figure 6g despite
  the general statement of depletion. Neither peak areas nor normalized tracer signals
  provide a mass balance.
- Nvj2 promotes IPC production in lysates. A tether can also increase conversion.
  Overlap with Aur1 during stress does not establish that Nvj2 enters the Golgi membrane
  or directly ferries ceramide.
- The two-stage membrane experiment supports selective delivery. Its ATP depletion
  applies to the second stage. The assay cannot identify a carrier, rule out secretion
  in cells or resolve transfer from the cis-Golgi to the site of Aur1 activity.
- The YPK9 comparisons change the carbon source to regulate plasmid-borne LAG1. The
  parental strain controls for carbon source, but residual protein was not measured
  in the labeling panel.
- The YPC1 overexpression control retained LAC1. The YDC1 derivatives lacked both
  acyl-CoA-dependent synthases. Their different IPC profiles cannot establish relative
  catalytic efficiencies.
- The total base-resistant fraction includes lipids other than IPC. The ratio of signal
  intensities for lipids with different sphingoid bases depends on ionization. Total
  carbon and hydroxyl counts can represent multiple structures.
- The hydroxy C26 signal was measured after chemical deacylation. It does not determine
  the amount of unesterified acid in intact cells, the source amide, or which enzyme
  released the acid.
- The W303 derivatives carry SLC1-1. The weak Cer44:0;4 signals vary with ion mode.
  They neither establish an alternative mechanism nor measure flux in YPK9 or S288C.
- BY4741 supplied the plasmid inserts. The paper lists several backgrounds and does
  not identify the wild type of each lipid panel as S288C.
- Figure 4 reports means of two experiments and Figure 6 means of three. The bar ranges
  are visual comparisons. Separate untreated controls preclude an inference about
  absolute amounts across transformants.
- The text describes loss of the phytoceramide increases. Figure 6B retains a C26
  ratio above one. The authors give no individual α-hydroxy C26 trace or stereochemical
  measurement.
- The model paper names YDC1 when citing a growth effect that the primary paper assigns
  to YPC1. The growth phenotype cannot determine substrate specificity.
- Figure 1B, its caption and the plasmid list disagree on the first Isc1 mutant. The
  graph draws no residue-level conclusion from that comparison.
- Both strains derive from YPK9. Only the intact-cell comparison removes LAC1 along
  with LAG1. The S288C protein record establishes gene identity.
- The repeated C16 series in Figures 5c and S5a represents one comparison. Bar heights
  give approximate percentages on a logarithmic scale. Unlabeled palmitate can dilute
  the tracer even if total synthesis is unchanged.
- Figure S5b reports a single test in duplicate. The threo isomers cannot stand in
  for natural erythro-dihydrosphingosine.
- Endogenous Ydc1 remains in the YPC1 overexpressor. The earlier YDC1 profile came
  from another study. Similar free fatty acid pools and equal access of all acids
  to the active site were not established.
- IPC labels give summed carbons and hydroxyls. The MS readout cannot locate the hydroxyls
  or establish the 2′R configuration.
- The EHY227 comparison used a sec6-4 background. Loss of Csh1 alone had little effect
  in Figure 2A. This result limits generalization of the disruption phenotype in the
  S288C protein entry.
- The paired GDP-mannose omission in Figure 2B applies to the wild-type extract. The
  two multicopy extracts were tested with donor. The mixture does not resolve the
  individual IPC substrates or isolate the enzymes.
- In the 2007 study the high-mannose Csh1-3xFLAG signal tracked Dpm1 in SUY80. In
  Chapter 3 the untagged protein still overlapped Gos1 after loss of Csg2. Strain,
  tag and fractionation differences prevent a universal claim of ER retention.
- The earlier Csg1 alignment omitted Gly225. The glycosylation data and the earlier
  protected HA fragment led to different C-terminal models. Neither the topology model
  nor a vacuolar turnover signal fixes the site of catalysis.
- The calcium experiments measured CSG1 RNA, tagged protein and labeled lipid pools.
  They leave the calcium binding site, the share of each enzyme in the lipid response
  and any direct metal requirement unresolved.
- The 2003 comparison was available here as an abstract. The C26 assignments in the
  later gels do not establish stereochemistry, direct supply to Isc1 or cleavage of
  the defined 2′R-hydroxy C26 substrate.
- For PMID 22166213 the public abstract reports the direction of the genetic effects.
  It does not give enough information to assign them to FBY5318 or any particular
  C26 species.
- Figure S2 reports the distribution of serine label in one experiment. Pretreatment
  differed between the inhibitor and the repression experiments. Comparison of the
  two conditions cannot yield relative reaction rates.
- The spot assays, the free fatty acid profile and the labeling study used different
  comparisons. The yeast cells retained possible alternative sources of the measured
  lipids.
- Migration with other hydroxylated lipid bands cannot resolve acyl C2 configuration.
  The assignment to CHEBI:52374 remains a prediction, and its definition does not
  specify the modeled 2′R stereochemistry.
- The Seki assertions use the indexed abstract. It does not identify the expression
  construct or compare isolated substrate enantiomers. The structured annotation supplies
  the R configuration.
- The Mori methods and Figure 8D legend give different ferrous iron concentrations
  for proteoliposomes. This comparison supports activity with iron and cannot define
  a unique assay concentration.
- The flanking precursor pairs differ from the middle pair by 14 mass units. The shared
  fragment at 300.2 cannot identify the acyl chain on its own. I retained the reported
  C25 pool as a qualified comparison and left the printed transition labels unchanged.
- The C26 and putative C25 pools were measured in a deletion comparison without a
  tracer linking them. The free C24 substrate bypasses amide hydrolysis. Neither experiment
  can distinguish the ceramidases or establish a physical transfer complex.
- The paper identifies the supplier and chain lengths. It gives no stereochemical
  analysis of the two preparations. The ChEBI entries supply the conventional protonation
  and stereochemistry.
- The six printed IPC rows give consistent totals. The masses in A37 and A38 interrupt
  both hydroxyl series. Exchanging only those masses would restore a spacing near
  15.995 in each series. I left the printed assignments unchanged. Without the underlying
  spectra I cannot tell whether the mass values, labels or signal assignments are
  at fault.
- The text questions whether supplied bases give rise to five-hydroxyl IPC. A small
  IPC44-5 bar in the C18 condition cannot resolve its origin. The experiment did not
  use isotope-labeled bases or exclude every contribution from lipid uptake.
- The supplemental calculation and Table SV disagree for the W4Δ.SLC1-1 labeling fraction.
  I kept both values and excluded the pooled mutant mean as a strain-specific estimate.
  Residual PI after mild base treatment further limits interpretation of the inhibitor
  lanes.
- A search of primary studies on Ypc1, Ydc1 and hydroxy phytoceramides and a search
  by the paper DOI for corrections did not identify a stereodefined forward product
  assay or a correction to Table IV. The local source and record searches included
  hidden and ignored paths. This bounded search cannot rule out other experiments.
- Both full UniProtKB entries describe C1 substitution from the same study. The oxidation
  experiment locates the ester on the sphingosine analogue. It cannot place the ester
  on endogenous phytoceramide. The deoxy controls failed before the acylation step.
- The DGA1 induction comparison does not measure the normal relative contributions
  of Dga1 and Lro1. Possible separation of enzyme and substrate during membrane preparation
  complicates the negative in vitro result.
- A band that migrates with PHS-C26-OH could include other species. Its identity and
  stereochemistry remain uncertain. The material resistant to base remains unidentified.
- Figure 8A and its caption describe different enzyme backgrounds. Figure 8C and Figure
  S5 disagree about a middle time point. The comparison uses treatment conditions
  and common endpoints only.
- This self-review reuses the retained study, ontology and protein snapshots. The
  complete protein records served as a separate check on the scope of the annotations.
  The three changed authority or configuration inputs preserve earlier entries. The
  prior evidence retains its dates and digests. All fourteen protein mappings still
  resolve. The inspected iModulonDB dataset list contained no yeast entry.
- The two older FAT1 papers were available for this assessment as indexed abstracts.
  They support the reported activity and abundance comparisons within the conditions
  described there.
- The rates are approximate readings from Figure 5. The bars show technical replicates.
  The AMP and diphosphate experiments differ in reaction conditions and duration.
- The authors suggest that bound fatty acid could contribute to the control signal.
  These measurements cannot distinguish preloading, substrate availability and product
  release.
- The assays do not trace palmitate from Ypc1 through Fat1 to serine condensation
  or C26 acyl-CoA from droplets into either ceramide synthase reaction.
- Figure 4 and the tables disagree on the retention times of both C44 labels. I preserved
  the published labels and left exact structures provisional.
- The reported 15-fold increase refers to the whole nonhydroxylated phytoceramide
  subclass. The C26 comparison must use the individual row.
- The 81% estimate uses rounded central values from Table S4. Ion responses can differ
  by lipid. The sum yields neither a molar fraction nor a flux.
- The residual signal cannot locate the hydroxyl or assign its configuration. The
  proposal that ceramide synthase uses a previously hydroxylated acyl donor remains
  untested here.
- The five strains give different backgrounds for the SUR2 comparison. The observed
  changes do not establish direct control of an individual lipid by either protein.
- The lipid measurements in W303 and the abundance measurements in BY4741 cannot establish
  a turnover rate or a causal sequence between the two readouts.
- The C26 bar heights are approximate. The hydroxylated panel labels the species,
  but the method summary omits that class and the data do not resolve acyl C2 configuration.
- The lacZ fusions and tagged proteins measure different responses. The reporter comparisons
  do not identify a direct kinase substrate or a promoter binding factor.
- I could inspect the aging manuscript but could not retrieve its supplementary tables.
  I used the class and species distinctions in the main text. The second localization
  paper was available as manuscript XML. Its percentages come from the Results.
- Shared retrieval was incomplete. I used the institutional resolver, open article
  files, the matching published supplement and the retained yeast proteome. CBORG
  was unavailable.
- I could inspect the 2007 disruption and domain results only in the two abstracts.
  I used the full microsome article and its figure panels to assess protein labeling
  and partial rescue.
- The microsomal comparison uses X2180 and BY derivatives. The two earlier loss-of-function
  reports and plasmid rescue help interpret the background difference.
- The IPC-4 assignment combines chromatographic mobility with earlier composition
  studies. It does not establish the acyl configuration in the four-deletion strain.
- The GO releases differ in spelling. The record keeps the pinned label. UniProtKB
  supplies the ER membrane annotation. Microsomal activity does not independently
  establish exclusive ER localization.
- Shared lookups remained incomplete or failed. I used public sources with the institutional
  resolver and verified the retained article and yeast proteome locally. CBORG was
  unavailable.
- The wild-type and single-mutant spectra come from different strain backgrounds.
  The paper and the dissertation present overlapping data. The spectra for the sur2
  and double deletions are described in the text only. I checked the published assignments
  without reprocessing raw spectra.
- The matched deletion series groups B and B′ together on the plate. Its pooled measurement
  cannot quantify any one lipid class. Fragmentation does not establish the absolute
  configuration at acyl C2.
- Figure 4B and the accompanying text disagree on the predominant MIPC of elo3 cells.
  I estimated the shares from the bar lengths. The quantitative study’s supplementary
  files were unavailable through the checked routes. The separate workbook reports
  sum compositions and does not settle the discrepancy.
- The workbook uses S3 for the WT and Elo3 comparison despite the S2 designation in
  the supplemental list. I checked the raw headers, kept untreated samples separate
  and treated blanks as missing. Means of two columns are descriptive. They do not
  establish significance or reaction rates.
- The shared library has a publication hold. Some catalog lookups failed or remained
  incomplete, and CBORG was unavailable. I used verified prior files, public article
  copies and the full dissertation. The digest for PMID:16498600 identifies the indexed
  MED record. The dissertation has its own digest.
- The shared library lookup was incomplete and the retry did not retrieve the article.
  The LBNL resolver supplied the Europe PMC XML. I inspected the linked figures and
  original supplement separately. CBORG was unavailable.
- Figure 4 and Figure S7 identify ScYPC1 in the double deletion. Table 1 omits a separate
  strain row. The two listed plasmids and the anti-FLAG blot do not authenticate the
  complete insert in that isolate.
- The cellular TLC lanes are qualitative. The fluorescent fatty acid calibration cannot
  quantify the free-base bands. The ScYdc1 protein amount was not measured in the
  matched microsome blot.
- The older tracer study reports two phosphates close together on the plate. The single-deletion
  assignments for the phosphate changes rely on the text. The later mass spectrometry
  plot marks differences near the baseline without enough resolution for a reliable
  ratio.
- The growth comparisons differ in medium, dose and genetic background. The 25 µM
  plate caption and text also differ on whether the YDC1 strain had slight protection.
  Growth does not establish the direction of enzymatic turnover.
- The kinase substrate comparison uses the verified Nagiec abstract. The independent
  purified Lcb4 preparation supports free-base use. No reviewed experiment assigned
  a fraction of the C6 tracer to Lcb5.
- The reductase comparison rests on the retained Europe PMC abstract. The shared library
  lookups for two additional abstracts were incomplete. I did not use either candidate.
  CBORG was unavailable.
- The Scs7 study measured growth with syringomycin E. The deletion construct does
  not establish that native Scs7 uses the separate CYB5 product. No specific reductase
  is assigned here.
- Figure 5a groups significance symbols over several bars. I used the individual P
  values from the Results. The directions agree with the bar heights. In particular,
  the double mutant versus wild type and versus ncr1Δ gave P = 0.016 and P = 0.0104
  for MIPC.
- The genetic comparisons do not estimate a formal interaction or identify which lipid
  flux changed. The confocal images cannot establish contact between Cyb5 and Scs7.
- Each cytochrome b5 equivalent counts one redox change. The cofactor balance cannot
  identify the protein chain, distinguish one carrier cycling twice from two carriers,
  or identify the stereochemistry of a hydrolyzed lipid.
- I used the assigned input and output roles to orient six activity instances without
  printed equations. Their direction records the model convention. The comparison
  cannot establish net flux or thermodynamic reversibility in yeast.
- No increase over vector in a microsome experiment sets no numerical upper bound
  on purified Ydc1 activity. Palmitate incorporation and release are distinct readouts,
  and neither identifies turnover of the stereodefined hydroxy-C26 lipid.
- The plotted bar heights are approximate. The Hill slope describes the response under
  the assay conditions and cannot count phosphatidylserine binding sites.
- The FLAG study abstract does not name the substrate for the activation assay. Loss
  of PGS1 affects both phosphatidylglycerol and cardiolipin and cannot identify which
  one activates Isc1 in mitochondria.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20270101T202917Z-yeast-sphingolipid-directions
  relationship: The previous review distinguished the two directions of the ceramidase
    reactions. This review checks the separate release of ceramide by phosphodiester
    cleavage.
notes:
- The publisher figure and the text selection from PMID:11006294 describe one study.
  The separate figure digest allows inspection of all five panels.
- The preceding review lists the older ceramidase file in its predecessor evidence
  entry. Its digest and related review both identify 20270101T185805Z-yeast-scs7-electron-supply.
  I verified that digest and linked this review directly to the intervening directions
  review. The historical files remain unchanged.
- This self-review retains the open ceramidase finding and the resolved Ysr3 finding.
```
