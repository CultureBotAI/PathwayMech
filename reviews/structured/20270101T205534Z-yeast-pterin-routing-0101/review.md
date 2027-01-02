# Where does free diphosphate arise in the yeast pterin pathway?

- Review: 20270101T205534Z-yeast-pterin-routing-0101
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2027-01-01T20:55:26.348029Z
- Finished UTC: 2027-01-01T20:55:34.684853Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The models predict a cytosolic release during triphosphate cleavage and a mitochondrial release during dihydropteroate synthesis. The transported pterin carries no phosphate. The later diphosphate comes from ATP in the kinase equation. The yeast assays do not establish the early cleavage sequence or its catalysts.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: Review the S288C pterin record, both protein mappings, the detailed AKP1 mechanism and the unresolved catalyst assignments. Check five reaction directions and the exchange of free dihydroneopterin against the source models. Compare the two sources of free diphosphate with the yeast assay readouts.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 88dcc834e6d0afdd13f30d0e2589373402e7f6da.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-6147 | data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml | maintained | 6-hydroxymethyl-dihydropterin diphosphate biosynthesis I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-6147 | Rendered all 330 records. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-6147 | All source mappings agree with the earlier export. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/m5-pterin-routing-0101/kgx | passed | True | gomodel:YeastPathways_PWY-6147 | The independently exported 21,115 edges and 6,876 nodes match the page downloads. |
| just lint | passed | True | gomodel:YeastPathways_PWY-6147 | Ruff checks passed. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-6147 | The closed schema validated 330 records. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-6147 | All identifier and label policies passed for 330 records. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-6147 | History checks passed for all record events. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-6147 | All 330 records agree with the generated pages. |
| just validate | passed | True | gomodel:YeastPathways_PWY-6147 | Project validation passed for all 330 records. |
| just test | passed | True | gomodel:YeastPathways_PWY-6147 | 8527 passed, 3 skipped, 22 warnings. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-6147 | The curation commit passed whitespace checks. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY-6147.

The record retains 46 participants, ten reactions, 118 edges, 42 predictions, 118 references and two protein mappings. Nine molecular reactions have explicit directions. The tenth node is the neighboring tetrahydrofolate process. The AKP1 mechanism retains 16 links and 64 evidence entries.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY-6147.

The first proposed cleavage releases diphosphate from a GTP-derived triphosphate. Free dihydroneopterin supplies no phosphorus to the kinase. In the activated route, the synthase releases diphosphate that the kinase supplied from ATP.

The five arrows agree with all 22 source inputs and outputs. For monophosphate hydrolysis, the forward arrow on the yeast activity corresponds to Rhea 25308, which reads the master equation from right to left. Hydrolysis of the first diphosphate by Ipp1 would give the same overall phosphate yield as the single AKP1 equation. The three models connect free dihydroneopterin to the aldolase by reversible exchange. In the kinase route, one ATP supplies two phosphorus atoms to the activated pterin and one to AMP. The following synthase reaction releases both pterin phosphorus atoms as diphosphate. The alternative model route bypasses the kinase. The synthase assay supplied activated pterin and cannot establish use of that alternative in cells.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: gomodel:YeastPathways_PWY-6147.

The five equation directions and the transport balance establish which compounds the models connect. A bulk diphosphate measurement could include release during dihydropteroate synthesis. The yeast extract study did not trace the phosphate groups or assign the early cleavages to specific enzymes. The bacterial comparison cannot supply those yeast assignments.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-6147.

All 118 pathway links and 16 detailed mechanism links reach their evidence. The export preserves 1,268 direct and 128 endpoint evidence entries. Five reaction nodes gained direction and the two transport edges gained unit coefficients. All 20,997 other pathway edges are unchanged.

## Findings

### phosphatase-catalysts: The yeast phosphate-removal sequence and its physiological catalyst assignment remain unresolved

major / open / confirmed; issue key: pterin-diphosphate-yeast-20261212-phosphatase-catalysts.

Yeast extracts hydrolyzed the triphosphate during the assay. The analytical phosphatase was added after oxidation. The experiments do not distinguish release of diphosphate from sequential release of orthophosphate or show that free monophosphate accumulates. The enzyme or enzymes responsible in yeast remain unknown.

Disposition: The five equation directions and the transport balance establish which compounds the models connect. A bulk diphosphate measurement could include release during dihydropteroate synthesis. The yeast extract study did not trace the phosphate groups or assign the early cleavages to specific enzymes. The bacterial comparison cannot supply those yeast assignments.

## Recommended Actions And Acceptance Checks

### resolve-phosphatase-catalysts

Look for yeast measurements distinguishing diphosphate release and monophosphate turnover from the net balance. Check enzyme identity, processing state, compartment and access to the pterin substrate. Keep the Pho8 prediction specific to the net model until direct evidence identifies a step.

- Inspect exact original-source evidence and preserve organism, chemical and construct scope.
- Save supported changes through native history and a successor scientific assessment; do not infer source absence from failed retrieval.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml; All native participants, reactions, coefficients, endpoint qualifiers, evidence, references and mappings. | supports | The record retains 46 participants, ten reactions, 118 edges, 42 predictions, 118 references and two protein mappings. Nine molecular reactions have explicit directions. The tenth node is the neighboring tetrahydrofolate process. The AKP1 mechanism retains 16 links and 64 evidence entries. |
| predecessor | reviews/structured/20270101T143217Z-yeast-pterin-phosphate-products/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The earlier review found evidence for release of diphosphate by a purified bacterial enzyme. The yeast investigators used monophosphate as a recovery standard and did not measure the released inorganic products. |
| projection | pages/records/gomodel_YeastPathways_PWY-6147.html; Rendered pterin record, AKP1 detail, graph links, history, download files, browser, indexes and source mappings. | supports | All 118 pathway links and 16 detailed mechanism links reach their evidence. The export preserves 1,268 direct and 128 endpoint evidence entries. Five reaction nodes gained direction and the two transport edges gained unit coefficients. All 20,997 other pathway edges are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-pterin-routing-0101-application.json; Application record, checked source hashes, history and authority changes. | supports | Nine source assertions support ten evidence entries on eight edges. The transport prediction retains its reversible direction. No gene assignment, identifier, protein mapping or prediction status changed. |
| fol2-disruption-1996 | PMID:8573145; Nardese et al., original author abstract in Europe PMC core result 0, gene replacement results. | supports | The yeast FOL2 knockout lost detectable specific enzymatic activity and showed recessive folinic-acid auxotrophy. The author abstract leaves the knockout parent unspecified. |
| fol2-fy1679-deposit | GenBank:X94314.1 and NCBIProtein:CAA63975.1; Original X94314.1 chromosome VII record, references and source/CDS features. | supports | The clone was from FY1679. Its 243-residue translation is identical to S288C P51601 and the CDS cross-references the model SGD locus. The clone background and the 1996 knockout parent are distinct provenance questions. |
| fol2-complementation-1999 | PMID:10049741; Mancini et al. NLM-deposited author abstract, wild-type E. coli and human complementation and folE-3x controls. | supports | Bacterial folE and human GTP cyclohydrolase I cDNA restored folate prototrophy. The bacterial triple-mutant allele did not complement. These are heterologous rescue data in yeast. |
| fol2-pterin-rescue | PMID:17220358; Original article, yeast genotypes in Materials and Methods, yeast Results and Figure 7. | supports | Compared with WT 971/6c, 971/6a fol2:HIS3 lost sustained growth without supplements. Downstream dihydropterins supported growth, and 6-hydroxymethylpterin was the only oxidized pterin to do so consistently. This whole-cell endpoint cannot identify downstream phosphatases. |
| huh-fol2-record | Huh et al., DOI 10.1038/nature02026, YGR267C original gene record; Yeast GFP Fusion Localization Database, initial and final assignments for cytoplasm and nucleus; empty colocalization row. | supports | The 2003 screen scored both cytoplasm and nucleus for FOL2-GFP. Both assigned positions link to the same microscopy crop. The site lists no independent RFP confirmation for this ORF. |
| huh-strain-construct | PMID:14562095; Complete original article pp. 690–691, GFP fusion collection construction and imaging methods. | supports | The genomic C-terminal GFP libraries were constructed in the ATCC 201388 parent. The different parent used for the red marker collection cannot be substituted for this GFP strain. |
| loqate-experiment | Breker et al. LoQAtE, PMID:24150937; Original summary workbook, Sheet1 row 949, header row 1 and columns F, K, P, U, V, AA. | supports | LoQAtE scored cytosol for tagged YGR267C in its control, three stress conditions and two genetic backgrounds. The control median intensity was 52.81. These measurements come from a different screen than the Huh cytoplasm/nucleus calls. |
| loqate-construct | DOI:10.1093/nar/gkt933; Original atlas paper p. D726 on library design; screening and localization classification. | supports | The atlas screened C-terminal GFP constructs expressed from natural yeast promoters. Fluorescence alone cannot locate the GTP cyclohydrolase reaction. |
| yeast-model-conversion | gomodel:YeastPathways_PWY-6147; Noctua JSON archive member YeastPathways_PWY-6147.json, zero-based facts 3, 5 and 20, typed individuals and evidence instances. | supports | One computationally sourced handoff and two controller assertions derive from SGD_PWY:PWY-6147, GO_REF:0000123 and ECO:0000245. Each controller has the generic PR:000000001 type. Their model identifiers do not enumerate distinct physiological proteins. |
| sgd-phosphatase-holes | SGD, PWY-6147 pathway holes; Current Pathway Holes report, consecutive rows for dihydroneopterin 3′-triphosphate pyrophosphohydrolase and dihydroneopterin 3′-phosphate phosphatase. | supports | SGD lists both transformations as pathway holes under 6-hydroxymethyl-dihydropterin diphosphate biosynthesis I. The issuer describes pathway holes as reactions inferred to occur without an identified enzyme. |
| yeast-fol1-schematic | PMID:15169867; Original Güldener et al. Figure 1. First phosphate-removal arrow between triphosphorylated and free 7,8-dihydroneopterin, labeled Pase with a boxed question mark. Legend in the original article. | supports | A single schematic arrow spans the entire interval. Its caption allows one or more phosphatases and suggests PHO8. The figure provides neither intermediate measurements nor catalytic stoichiometry. |
| yeast-fol1-downstream-assay | PMID:15169867; Materials and Methods, Assay of 7,8-Dihydroneopterin Aldolase. Table 3 DHNA column, three Saccharomyces rows, units and detection-limit footnote. Figure 1 legend. | supports | With 100 μM purchased free 7,8-dihydro-D-neopterin, extract activities were 6.0 ± 1 for CEN.PK2-1C, below 1.0 for YUG1 fol1Δ and 61.7 ± 20 for YUG3 FOL1 overexpression in nmol per mg protein per hour. HPLC detected the oxidized hydroxymethylpterin derivative. The assay bypassed release of the free substrate from its phosphates. |
| pterin-directional-rhea | RHEA:25302 and RHEA:25306; Rhea RDF, oriented RHEA:25303 and RHEA:25308. The monophosphate species CHEBI:58762 cancels when the two native reactions are added. | supports | The formal net equation consumes two waters and dihydroneopterin triphosphate(4−) and produces free dihydroneopterin, one diphosphate(3−), one hydrogenphosphate and one proton. Rhea supplies reaction chemistry independent of the yeast pathway assignment. |
| pterin-bigg-net | BiGG:AKP1 in iMM904; Model-specific BiGG API, signed metabolites[].stoichiometry, results[0].reaction_string, gene_reaction_rule and genes. | supports | The iMM904 reaction uses three waters and yields three orthophosphates, two protons and free dihydroneopterin. It attaches PHO8 to the lumped conversion. The formal phosphate products differ from the native split model by diphosphate hydrolysis. The gene rule supplies reconstruction provenance. |
| fol2-to-anonymous-hydrolase | gomodel:YeastPathways_PWY-6147; NOCTUA YeastPathways_PWY-6147.json, zero-based facts 4, 5 and 22, with endpoint types in individuals 19 and 21. | supports | The modeled cyclohydrolase supplies the first anonymous phosphate-removal activity. The downstream Fol1 aldolase consumes free dihydroneopterin. |
| yeast-fol1-coordinate-magnesium | PMID:15826662; Associated deposited structure 2BMB, chain A DBREF and HETATM records; PDBe nonpolymer ligand inventory, author residues 1865 and 1866. | supports | The recombinant HPPK–DHPS fragment spans yeast Fol1 residues 337–864. The two deposited ligands are pterin-6-yl-methyl-monophosphate. The coordinates contain water and no modeled magnesium. They do not determine metal occupancy on native Fol1. |
| fol1-separate-assays | PMID:15169867; Güldener et al. (2004), Materials and Methods, Enzymatic Assays, DHNA and HPPK assays. | supports | The aldolase assay starts with free dihydroneopterin. The authors detected an oxidized hydroxymethylpterin derivative and supplied the corresponding reduced compound in the next assay. The pyrophosphorylated derivative had a different retention volume. |
| fol1-hppk-dosage | PMID:15169867; Güldener et al. (2004), Table 3, yeast and XL1Blue rows, strain key and detection-limit footnote. | supports | Yeast kinase activities were 1.0 ± 0.5, below the 0.3 detection limit and 43.8 ± 15 nmol per mg per hour in the control, deletion and overexpression extracts. Both activities also increased above the bacterial host background. |
| fol1-donor-boundary | PMID:15169867; Güldener et al. (2004), Materials and Methods, Enzymatic Assays, DHNA and HPPK assays. | supports | The HPPK mixture lists magnesium and the pterin substrate. ATP is missing from the published list. The paper does not compare donors or quantify AMP. It cannot resolve magnesium dependence. |
| fol1-reaction-annotations | UniProtKB:P53848; UniProtKB P53848, /comments/1/reaction and /comments/2/reaction. | supports | The entry links the two consecutive Fol1 activities to RHEA:10540 and RHEA:11412. The annotations give glycolaldehyde as the aldolase coproduct and ATP, AMP and a proton in the kinase equation. Both cite the same 2004 study. |
| fol1-bifunctional-enzyme | PMID:15866722; Berglez et al. (2005), Europe PMC MED abstract, expression and purification, activity readout and gel filtration. | supports | The authors report both kinase and synthase activity in a purified His-tagged fragment with these two domains. The incorporation of labeled aminobenzoate is a coupled readout. Gel filtration suggested a dimer for the fragment. |
| fol1-pdb-numbering | PMID:15826662; 2BMB, chain A, COMPND, DBREF and SEQRES. Compare the 528 residues after the first 17 with UniProtKB P53848, entry 209, sequence/value. | supports | Chain A contains 545 declared residues. The deposition assigns the first 17 to the construct and the remaining 528 to the yeast sequence using historical positions 337–864. Its two pterin monophosphate ligands do not establish turnover or metal occupancy. |
| fol1-current-numbering | UniProtKB:P53848; UniProtKB P53848, /sequence/length, /sequence/value, /features/3 through /features/6 and /uniProtKBCrossReferences/6. | supports | The 528 residues match the unique 297–824 suffix of the current Fol1 sequence exactly. The broader chain range of 293–824 given in a cross-reference is not an exact identity interval. The two N-terminal aldolase regions lie outside the matched segment. |
| fol1-tag-and-antibody | PMID:15169867; Güldener et al. (2004), Figures 5 and 6 and Results, Fol1p Is Localized at the Mitochondrial Membrane. See also the discussion of membrane localization. | supports | The C-terminal fusion localized with mitochondrial staining in Figure 5. Figure 6 distinguishes N-terminal GFP immunogold from the native peptide antibody. The earlier qualifier cited Figure 8, which concerns filamentous growth. Membrane sidedness remains unresolved. |
| folate-aldol-equation | RHEA:10540; Rhea 142 RDF, rh:10540 rh:directionalReaction rh:10541. Direction 10541, rh:substrates rh:10540_L and rh:products rh:10540_R. | supports | The approved direction 10541 reads 7,8-dihydroneopterin =&gt; 6-hydroxymethyl-7,8-dihydropterin + glycolaldehyde. The formal aldol cleavage yields a seven-carbon pterin product and glycolaldehyde. |
| folate-kinase-equation | RHEA:11412; Rhea 142 RDF, rh:11412 rh:directionalReaction rh:11413. Direction 11413, rh:substrates rh:11412_L and rh:products rh:11412_R. | supports | The approved direction 11413 reads 6-hydroxymethyl-7,8-dihydropterin + ATP =&gt; (7,8-dihydropterin-6-yl)methyl diphosphate + AMP + H(+). The nucleotide pair is ATP and AMP. The formal pterin product is the reduced diphosphate. |
| folate-gtp-equation | RHEA:17473; Rhea 142 RDF, rh:17473 rh:directionalReaction rh:17474. Direction 17474, rh:substrates rh:17473_L and rh:products rh:17473_R. | supports | The approved direction 17474 reads GTP + H2O =&gt; 7,8-dihydroneopterin 3'-triphosphate + formate + H(+). Formate and a proton accompany the triphosphate. The reaction uses one water. |
| folate-triphosphate-hydrolysis | RHEA:25302; Rhea 142 RDF, rh:25302 rh:directionalReaction rh:25303. Direction 25303, rh:substrates rh:25302_L and rh:products rh:25302_R. | supports | The approved direction 25303 reads 7,8-dihydroneopterin 3'-triphosphate + H2O =&gt; 7,8-dihydroneopterin 3'-phosphate + diphosphate + H(+). The first formal hydrolysis releases diphosphate. The equation and its literature links do not specify a yeast enzyme. |
| folate-ester-hydrolysis | RHEA:25306; Rhea 142 RDF, rh:25306 rh:directionalReaction rh:25308. Direction 25308, rh:substrates rh:25306_R and rh:products rh:25306_L. | supports | The approved direction 25308 reads 7,8-dihydroneopterin 3'-phosphate + H2O =&gt; 7,8-dihydroneopterin + phosphate. The hydrolysis runs right to left relative to the master. The substrate has one phosphate ester. The directional record supplies no yeast enzyme assignment. |
| folate-synthase-equation | RHEA:19949; Rhea 142 RDF, rh:19950 rh:substrates rh:19949_L, rh:contains1 rh:Participant_19949_compound_7891, rh:compound rh:Compound_7891 and rh:accession. See rh:19950 rh:equation. | supports | The synthase direction uses one CHEBI:72950 with 4-aminobenzoate to give dihydropteroate and diphosphate. The kinase product and synthase substrate both use Compound_7891. |
| folate-gene-replacement | PMID:8573145; Europe PMC core record, author abstract, gene replacement and identification of FOL2. | supports | The FOL2 knockout had no detectable specific GTP cyclohydrolase I activity and acquired recessive folinic-acid auxotrophy. |
| folate-complementation | PMID:10049741; NLM XML MedlineCitation/Article/Abstract/AbstractText, wild-type heterologous genes and folE-3x comparison. | supports | Wild-type E. coli folE and human GTP cyclohydrolase I cDNA each restored folate prototrophy in the yeast fol2 mutant. The bacterial folE-3x allele failed to complement. |
| folate-bypass | PMID:17220358; Materials and Methods, Escherichia coli and Yeast Strains; Results, Folate Synthesis from Dihydropterins or PtCH2OH in Yeast; Figure 7. | supports | The 971/6a fol2:HIS3 strain stopped growing after successive passages in unsupplemented medium. Dihydropterins sustained growth. Among oxidized pterins, 6-hydroxymethylpterin consistently rescued growth. The corresponding wild type was 971/6c. |
| folate-gfp-collection | PMID:14562095; Methods pp. 690–691, Construction of GFP-tagged strains and Microscopic imaging of GFP-tagged strains. | supports | The study tagged chromosomal proteins at the C terminus in the ATCC 201388 parent and imaged the GFP fusions in growing yeast. |
| folate-gfp-scoring | DOI:10.1038/nature02026; FOL2/YGR267C, initial and final localization fields o3514I0/I1 and o3514F0/F1. The colocalization row is empty. | supports | The initial and final calls for FOL2 are cytoplasm and nucleus. Both call links display the same image field. The record carries no separate RFP colocalization result. |
| folate-atlas-methods | DOI:10.1093/nar/gkt933; Atlas introduction, p. D726, yeast GFP collection and microscopy scoring; Figure 1. | supports | The atlas visualized yeast proteins carrying C-terminal GFP under their natural promoters. The assigned locations concern the fluorescent proteins in the screened backgrounds. |
| folate-atlas-proteins | PMID:24150937; Original proteomesummary workbook, Sheet1 A949/B949 and F949, K949, P949, U949, V949, AA949 with column headers in row 1. / Sheet1, row 4463, A and B with localization columns F, K, P, U, V and AA and row 1 headers. | supports | The FOL2/YGR267C row scores cytosol for control, DTT, peroxide, starvation, Pup2-DAmP and MA3. The control median GFP intensity is 52.81. The Fol1 reporter at YNL256W was classified as cytosolic under DTT, peroxide and starvation. The control, Pup2-DAmP and MA3 entries were below threshold. |
| folate-net-balance | BiGG:AKP1; #/model_bigg_id, #/results/0/genes/0, #/results/0/gene_reaction_rule, #/results/0/reaction_string and #/metabolites/0 through /4. / #/metabolites/0 through /4 and #/results/0/reaction_string. Compare RHEA:25303 and RHEA:25308. | supports | iMM904 assigns YDR481C (PHO8) to the entire cytosolic AKP1 conversion. Its equation bypasses a separate monophosphate node. The gene rule does not identify either individual GO-CAM protein. The AKP1 model releases three phosphates and two protons with three waters consumed. The two Rhea hydrolyses together release one diphosphate, one phosphate and one proton with two waters consumed. The difference balances as diphosphate hydrolysis. Neither representation measures a yeast product spectrum. |
| folate-two-domain-reference | PMID:15826662; 2BMB chain A, DBREF and SEQRES. Compare X96722.1, translation CAA65488.1, and P53848 sequence version 2. | supports | After 17 construct residues, the 528-residue yeast polymer matches CAA65488.1 positions 337–864 and current Fol1 positions 297–824. Its start is two residues inside the current kinase annotation. This alignment does not reconstruct the extract proteins. |
| folate-coupled-readout | PMID:15866722; Berglez et al. (2005), Europe PMC MED abstract, expression and purification, activity readout and gel filtration. | supports | The authors purified a His-tagged two-domain yeast fragment expressed in bacteria. They reported pyrophosphokinase and dihydropteroate synthase activity by following incorporation of tritiated para-aminobenzoate. The latter substrate is used by the synthase. |
| folate-synthase-activity | PMID:15169867; PMC491839, Methods, Assay of Dihydropteroate Synthase and Table 3, DHPS column and strain key. / PMC491839, Figure 1 caption and Results on assignment of three activities, Table 3 and its footnote. | supports | The assay supplied reduced pterin diphosphate and labeled aminobenzoate. The synthase activities were 16 in CEN.PK2-1C, 5 in YUG1 and 60 in YUG3, in nmol per mg per hour. The deletion value in this column is above zero. The paper places the aldolase, kinase and synthase in sequence and assigns all three to Fol1. The detection-limit notation applies to the first two activities in the deletion extract. The synthase column reports a residual value. |
| folate-diphosphate-ion | CHEBI:33019; /rows/CHEBI:33019, rdfs:label, chemrof:generalized_empirical_formula and chemrof:charge. See /authority_snapshot. | supports | CHEBI:33019 is diphosphate(3-) with formula HO7P2 and charge -3. |
| folate-diphosphate-acid | CHEBI:29888; /rows/CHEBI:29888, rdfs:label, chemrof:generalized_empirical_formula and chemrof:charge. See /authority_snapshot. | supports | CHEBI:29888 is diphosphoric acid with formula H4O7P2 and charge 0. |
| folate-pterin-acid | CHEBI:73083; /rows/CHEBI:73083, rdfs:label, chemrof:generalized_empirical_formula and chemrof:charge. See /authority_snapshot. | supports | CHEBI:73083 is (7,8-dihydropterin-6-yl)methyl diphosphate with formula C7H11N5O8P2 and charge 0. |
| folate-pterin-ion | CHEBI:72950; /rows/CHEBI:72950, rdfs:label, chemrof:generalized_empirical_formula and chemrof:charge. See /authority_snapshot. | supports | CHEBI:72950 is (7,8-dihydropterin-6-yl)methyl diphosphate(3-) with formula C7H8N5O8P2 and charge -3. |
| folate-triphosphate | CHEBI:58462; /rows/CHEBI:58462, rdfs:label, chemrof:generalized_empirical_formula and chemrof:charge. See /authority_snapshot. | supports | CHEBI:58462 is 7,8-dihydroneopterin 3'-triphosphate(4-) with formula C9H12N5O13P3 and charge -4. |
| folate-monophosphate | CHEBI:58762; /rows/CHEBI:58762, rdfs:label, chemrof:generalized_empirical_formula and chemrof:charge. See /authority_snapshot. | supports | CHEBI:58762 is 7,8-dihydroneopterin 3'-phosphate(2-) with formula C9H12N5O7P and charge -2. |
| folate-aldol-substrate | CHEBI:17001; /rows/CHEBI:17001, rdfs:label, chemrof:generalized_empirical_formula and chemrof:charge. See /authority_snapshot. | supports | CHEBI:17001 is 7,8-dihydroneopterin with formula C9H13N5O4 and charge 0. |
| folate-kinase-substrate | CHEBI:44841; /rows/CHEBI:44841, rdfs:label, chemrof:generalized_empirical_formula and chemrof:charge. See /authority_snapshot. | supports | CHEBI:44841 is 2-amino-6-(hydroxymethyl)-7,8-dihydropteridin-4-one with formula C7H9N5O2 and charge 0. |
| folate-phosphate-ion | CHEBI:43474; /rows/CHEBI:43474, rdfs:label, chemrof:generalized_empirical_formula and chemrof:charge. See /authority_snapshot. | supports | CHEBI:43474 is hydrogenphosphate with formula HO4P and charge -2. |
| folate-zinc-ion | CHEBI:29105; /rows/CHEBI:29105, rdfs:label, chemrof:generalized_empirical_formula and chemrof:charge. See /authority_snapshot. | supports | CHEBI:29105 is zinc(2+) with formula Zn and charge 2. |
| folate-receiver | gomodel:YeastPathways_PWY-6614; #/annotations/4 and /9, #/facts/17, #/individuals/16/type and /44/type, /individuals/50/annotations. / #/facts/13 and /19, #/individuals/13/type, /16/type and /18/type. Evidence individuals 37 and 40. | supports | In the S288C import, dihydropteroate synthase belongs to the tetrahydrofolate biosynthetic process GO:0046654. The pathway reference is SGD_PWY:PWY-6614. The model assigns the synthase to SGD:S000005200 and identifies the pterin input as CHEBI:73083. The upstream model uses the same neutral form as its kinase product. Both are represented here by the trianion. |
| folate-inner-membrane-term | GO:0031314; #/results/0/id, /name, /aspect and /definition/text. | supports | The term describes a protein or complex bound at the surface of the inner membrane without integration into its hydrophobic region. It does not choose a membrane face. |
| folate-matrix-group | DOI:10.1016/j.celrep.2017.06.014; Table S1, Results - Summary of Study, row 5557, A–B, F, H, M, AT, AV, AW and BH–BJ. Header row 2. / Table S1, Results - Summary of Study, row 2832, A–B, F, H, M, AT, AV, AW and BH, with row 2 headers. | supports | YNL256W, FOL1 and P53848 map to group 1198. Fol1 is a high-confidence mitochondrial protein in class 1 with mean log2 purified to crude ratio 0.293238 across four replicates. Its high-confidence subcompartment call is Matrix/IM. FOL2/YGR267C, P51601, is in class 3. The mean log2 purified to crude mitochondrial ratio is −0.903238 over four replicates. The study gives neither a high-confidence mitochondrial assignment nor a submitochondrial classification for Fol2. |
| folate-accessibility-methods | PMID:28658629; PMC5494306, sec2.4, paragraph on protease accessibility and Figure 5A–D. | supports | The authors profiled accessibility in intact mitochondria, mitoplasts and lysed organelles. Their classification groups matrix-exposed proteins, including inner membrane proteins exposed to the matrix. It does not establish solubility by itself. |
| folate-fractionation | DOI:10.1038/s41467-017-00359-0; Supplementary Data 5, row 261, columns A–B, D–E, G–J and K–M with the row 2 headers. / Supplementary Data 5, row 261, columns A–B, H and N–Q, headers in row 2. | supports | The FOL1/YNL256W row reports supernatant to pellet ratios of 0.8106 after sonication and 4.8492 after carbonate extraction. The authors classify Fol1 as peripheral. The peripheral, integral and soluble scores are 0.8538, 0.0292 and 0, respectively. The integrated map marks the peripheral column H and the inner membrane column O for Fol1. This is a protein classification, without an assigned active-site orientation. |
| folate-integrated-methods | PMID:28819139; PMC5561175, sections Sec3, Sec5 and Sec6, Figure 4f and Sec17, Statistical model and prediction. | supports | The authors classified solubility using sonication and carbonate profiles. They combined this with reference proteomes for the outer membrane and intermembrane space. Their separate outer versus total membrane comparison concerned integral proteins. |
| folate-matrix-proximity | DOI:10.1038/s44318-025-00486-1; Dataset EV1, Normalized signal sum, row 1080, A–D, AC–AN and AO–AZ with header row 1. / Dataset EV1, MR6 IMS - MR6 Su9, row 76, A–G, comparison and headers in row 1. | supports | The row connects P53848, YNL256W, S000005200 and FOL1. All four Su9 values exceed the measured intermembrane space values in the MR6 group and separately in the WT group. One WT intermembrane space value and the mock values are marked NA. The ordered MR6 intermembrane space minus matrix comparison for Fol1 has log2 fold change −4.512 and reported P value 2.25 × 10⁻¹². The direction favors proximity to the matrix probe. |
| folate-proximity-methods | PMID:40524011; PMC12317151, Sec3, APEX-based sublocalization of the mitoproteome, Figure 1B–J and Figure EV1. | supports | The authors compared matrix and intermembrane space probes in isolated yeast mitochondria, using four replicates. Inner membrane proteins could show either pattern depending on topology. The reporters labeled neighboring proteins. |
| folate-fol2-mapping | NCBIProtein:CAA69198.1; Y07893.1, lines 18 and 41, CDS complement(2768..3499) at lines 64–79, protein_id, db_xref and translation. | supports | The deposit labels the strain S288C (FY1679), links PMID 9605509 and assigns CAA69198.1 to fol2, SGD:S000003499 and P51601. All 243 residues match P51601. This is evidence for identity. |
| folate-human-site | UniProtKB:P30793; #/features/4, #/features/5, #/features/6, #/uniProtKBCrossReferences/27, #/sequence/value | supports | Human GCH1 has zinc binding annotations at Cys141, His144 and Cys212 with experimental evidence from PMID 11087827. The entry links structure 1FB1. |
| folate-human-structure | DOI:10.2210/pdb1fb1/pdb; 1FB1, DBREF A–E, REMARK 620 and ATOM/HETATM coordinates for His143, His144, Cys141, Cys212 and Zn300 in each chain. | supports | All five chains map to P30793. The metal contacts list His144 NE2 and the two cysteines. Across chains, His144 NE2 is within 2.20 Å of zinc and the nearest His143 ring nitrogen is over 4.82 Å away. These are model distances at 3.1 Å resolution. |
| folate-human-numbering | PMID:11087827; PMC17616, Results for the Δ42 human enzyme, section 18, metal identification and Figure 1a. | supports | The authors identified zinc by atomic absorption and reported two cysteine ligands and a histidine in a truncated human preparation. Their text calls the histidine His143. The deposited coordinates and the reviewed human entry put this ligand at His144. |
| folate-extended-translation | NCBIProtein:CAA65488.1; X96722.1, lines 43–47 and 165–192. CDS 9626..12220, ORF N0848, protein_id and translation. Compare P53848 sequence version 2. | supports | The chromosome XIV record names S288C, substrain FY1679, and cosmid 14-4. CAA65488.1 contains 864 residues. Positions 41–864 are identical to all 824 residues of current Fol1. This accounts for a 40-residue numbering offset. |
| folate-fol1-regions | UniProtKB:P53848; #/features/3, #/features/4, #/features/5, #/features/6 / #/comments/14, #/comments/15, #/uniProtKBCrossReferences/0, #/uniProtKBCrossReferences/1, #/uniProtKBCrossReferences/2, #/references/3 | supports | The current sequence has two annotated aldolase regions at 22–144 and 147–284, followed by kinase at 295–466 and synthase at 506–824. These regions do not establish two separately active aldolases. UniProt flags the extended N termini of CAA65488.1 and CAA96163.1 as erroneous initiation. It links AY899248 to the partial translation and cites the W303-1A transcript study for residues 1–85. |
| folate-fol2-annotation | UniProtKB:P51601; #/references/0, #/comments/0, #/comments/1/reaction, #/comments/2 / #/features/2, #/features/3, #/features/4, #/sequence/value | supports | The first-step function has experimental annotation. The complete RHEA:17473 equation and the one-step triphosphate pathway bear ECO:0000305. Reference 1 is a genomic submission for C836. The accession for the FY1679 sequence is distinct. The three yeast zinc sites at Cys132, His135 and Cys203 each have ECO:0000250 from human P30793. The record does not assign direct yeast binding evidence to these sites. |
| folate-first-translation | NCBIProtein:CAA63975.1; GenBank X94314.1 source strain and clone fields, CDS protein_id, db_xref and translation, citing PMID 8573145. | supports | The FY1679 genomic clone encodes CAA63975.1. Its 243 translated residues match the reviewed S288C P51601 sequence, and the CDS cross-references SGD:S000003499. |
| folate-partial-transcript | NCBIProtein:AAX83933.1; AY899248.1, lines 21, 39 and 45–62. Partial CDS 92..&gt;346, protein_id and translation. Compare P53848 sequence version 2. | supports | The partial W303-1A mRNA encodes AAX83933.1. All 85 residues match positions 1–85 of current Fol1. This record cannot independently verify the remainder of the protein or the start used in an extract. |
| folate-start-sites | PMID:15905473; PMC1131933, Results on correction of gene annotation and Table 3, XML table-wrap tbl3, all 14 data rows. | supports | The authors discuss possible changes in translation initiation. YNL256W is absent from the 14 proposed corrections in Table 3. The table cannot verify a revised FOL1 start or establish the N terminus of the earlier construct. |
| folate-import | gomodel:YeastPathways_PWY-6147; Noctua member ./YeastPathways_PWY-6147.json, facts 0–40, especially 2, 5, 8, 15, 20 and 36. Individuals 18, 21, 66 and 68. See individual 18, annotation 7. | supports | The imported hydrolyses have separate protein instances typed only as PR:000000001. The second equation describes a phosphate ester despite its anhydride type. Two imported outputs use neutral acids. Cytosolic Fol1 assignments in facts 8 and 36 are withheld. |
| folate-authority-batch | https://rest.uniprot.org/uniprotkb/stream; Reviewed S288C proteome JSON, #/results/3922/uniProtKBCrossReferences/0 and #/results/2262/uniProtKBCrossReferences/0, gene and organism fields. | supports | The two reference mappings connect YGR267C and SGD:S000003499 with P51601 and YNL256W and SGD:S000005200 with P53848. The two anonymous proteins have no gene mapping here. |
| folate-yeast-gaps | https://pathway.yeastgenome.org/YEAST/missing-rxns.html; SGD Yeast Pathways, Pathway Holes, HTML tr indices 52 and 53, dihydroneopterin triphosphate pyrophosphohydrolase and dihydroneopterin monophosphate phosphatase. | supports | The report lists both hydrolyses under the same pathway without identifying the proteins. EC 3.6.1.67 accompanies the first step. The second row reports an incomplete 3.6.1 designation for a monophosphate substrate. The named reaction does not establish an anhydride bond. |
| folate-unresolved-arrow | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/af4a/491839/3952b7784f87/zmk0080427680001.jpg; PMC491839, original Figure 1, Pase arrow and the two flanking pterins. Read with the caption and Table 3 of PMID 15169867. | supports | The scheme leaves one question mark over phosphate removal. A single arrow links triphosphorylated and free dihydroneopterin without specifying an intermediate. The experimental comparison of Fol1 activities begins downstream. |
| folate-raw-fractionation | https://pmc-oa-opendata.s3.amazonaws.com/PMC5561175.1/41467_2017_359_MOESM4_ESM.xlsx; Supplementary Data 2, sheet Supplementaryl Data 2, row 715, A–B, D–E, S, AF, AS, BF and DI–DP. Compare Supplementary Data 5 row 261. | supports | The two sonication and two carbonate measurements have peptide counts of 6, 5, 11 and 3. The pairwise means reproduce 0.8106 and 4.8492. The second set of count fields is blank. This is one dataset underlying the integrated classification. |
| folate-raw-accessibility | https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc3.xlsx; Table S2, G - submito profiling (1), header row 1, row 1077, A–I, N–W and AA–AQ. Compare Table S1 group 1198. | supports | The P53848 sequence matches after removal of the terminal stop. Accounting for the reciprocal second replicate gives mean ratios of 0.74087, 0.47162 and 0.06449 for the three conditions. Group 1198 belongs to cluster 3 in this sheet. Its Table S1 call is Matrix/IM. |
| pho8-gene | Entrez:852092; Entrezgene_track-info/Gene-track, Org-ref_taxname and taxon, Gene-ref_locus, Gene-ref_locus-tag and SGD Dbtag. See the RefSeq Gene-commentary accession and version pairs and Swiss-Prot Dbtags. | supports | NCBI Gene 852092 is the S288C locus PHO8, YDR481C, SGD S000002889. The record lists NM_001180789.3 and NP_010769.3. P11491 is one of several Swiss-Prot links, so the link alone does not identify the reference protein. |
| pho8-reference | UniProtKB:P11491; #/organism/taxonId, #/genes/0, #/sequence/length, #/uniProtKBCrossReferences/5, #/uniProtKBCrossReferences/18, #/uniProtKBCrossReferences/21 | supports | The reviewed 566-residue S288C protein maps to PHO8, YDR481C, SGD S000002889 and GeneID 852092. It links NP_010769.3 and NM_001180789.3. These paired identifiers distinguish this reference from other protein links at the locus. |
| pho8-chains | UniProtKB:P11491; #/features/0, #/features/2, #/features/3, #/features/4, #/features/5, #/comments/7, #/uniProtKBCrossReferences/38 / #/features/1, #/comments/8, #/references/5/referencePositions | supports | The membrane form retains the N terminus. P11491 annotates cytoplasmic residues 1–33, a predicted helix at 34–59 and a vacuolar region starting at 60. The start of the C-terminal propeptide is unknown. The SGD location cross-reference for GO:0000329 carries IDA evidence. The soluble chain PRO_0000401198 begins at residue 63 and has an unspecified C terminus. The entry assigns this form to cytoplasm. The cited sequence work covers residues 63–79 and concerns farnesyl diphosphatase activity. |
| pho8-substrates | UniProtKB:P11491; #/comments/0, #/comments/1/reaction, #/comments/2/reaction, #/comments/3/reaction | supports | The entry lists a generic phosphate monoester, farnesyl diphosphate and fructose 2,6-bisphosphate in separate catalytic annotations. Only the farnesyl diphosphate activity is explicitly assigned to a truncated soluble form in the function comment. None of these annotations identifies a pterin substrate. |
| pho8-ion-sites | UniProtKB:P11491; #/comments/5, #/features/10, #/features/14, #/features/15, #/features/16, #/features/17, #/features/18, #/sequence/value / #/comments/4, #/features/9, #/features/11, #/features/12, #/features/13, #/sequence/value | supports | Two zinc ions are annotated by similarity. The first ligand set is Asp330, His334 and His484. The second is Asp75, Asp373 and His374. The coordinates and ion count are transferred annotations. The annotation assigns one magnesium ion by similarity. The inferred contacts are Asp75, Asp174, Thr176 and Glu325. The entry supplies no direct occupancy measurement at these positions. |
| pho8-membrane-term | GO:0000329; #/results/0/id, /name, /aspect, /isObsolete and /definition/text. | supports | The active cellular component term describes the lipid bilayer that separates a fungal-type vacuole from the cytoplasm. Its definition gives budding yeast as an example. |
| pho8-interior-term | GO:0000328; #/results/0/id, /name, /aspect, /isObsolete and /definition/text. | supports | The active cellular component term describes the volume inside the vacuolar membrane. The definition names S. cerevisiae as an example. The membrane itself has a separate identifier. |
| pho8-model-gene | BiGG:iMM904; #/reactions/73/gene_reaction_rule and #/genes/338, including annotation/ncbigene and annotation/sgd. | supports | The model assigns YDR481C to the net AKP1 reaction. The gene row names PHO8 and links SGD S000002889 and NCBI Gene 852092. The rule does not specify the protein form or identify any individual hydrolysis. |
| pho8-compartment | BiGG:iMM904; #/reactions/73/metabolites, #/compartments/c and #/metabolites/224, /407, /619, /657 and /1065. | supports | Every AKP1 metabolite has compartment c, which the model defines as cytosol. This places the conversion in the model. It does not localize the gene product experimentally. |
| pho8-bounds | BiGG:iMM904; #/reactions/73/id, /lower_bound, /upper_bound and /subsystem. Compare #/compartments/c. | supports | AKP1 belongs to S_Folate_Metabolism. Its lower and upper bounds are 0 and 999999, respectively. The reconstruction permits forward flow or zero. It does not establish the magnitude or occurrence of a physiological flux. |
| pho8-stoichiometry | BiGG:iMM904; #/reactions/73/metabolites. Compare the two directional equations for RHEA:25303 and RHEA:25308. | supports | AKP1 consumes three waters and releases three hydrogenphosphates and two protons per triphosphate. Relative to the two separate hydrolyses, the net balance consumes one diphosphate and one more water and releases two more hydrogenphosphates and one more proton. |
| pho8-clone | PMID:3319783; Europe PMC MED, #/resultList/result/0/abstractText, PHO8 locus and the previously isolated clone. | supports | Kaneko et al. describe a 1,698-base PHO8 coding region. An earlier clone replaced the final 22 amino acids with 17 vector-derived residues. That clone retained alkaline phosphatase activity without proteinase A. The abstract does not report turnover of a folate intermediate. |
| pho8-membrane | PMID:2676517; pp. 2243–2244, Figures 2 and 3 and Results, Membrane association of alkaline phosphatase. / pp. 2244–2245, Figures 5 and 6, Location of the ALP propeptide. See also Discussion, p. 2248. | supports | Figure 3 shows mature alkaline phosphatase in the pellet of SEY2101 and precursor in the pellet of its pep4 deletion derivative. The corresponding carboxypeptidase Y bands are in the supernatants. After carbonate extraction the authors report 70% of mature phosphatase in the pellet. Protease on the cytoplasmic side changes the mobility of precursor and mature protein. Mature protein retains the two initial methionines by Edman analysis. The authors infer a cytoplasmic N terminus, a lumen-facing C-terminal region and removal of a C-terminal propeptide. |
| pho8-strain | PMID:2676517; Figure 3 legend, p. 2243. Compare the Figure 6 legend on p. 2245 and Strains and media on p. 2248. | supports | The membrane fractionation names SEY2101 and SEY2101-Δpep4. The sequencing legend names SEY2108. The methods list includes SEY2109 but does not specify SEY2108. The figures cannot be taken as a single strain-resolved series. |
| pho8-purified-soluble | PMID:16484724; Europe PMC MED, #/resultList/result/0/abstractText, first three sentences, phosphatase peaks and N-terminal sequence. / Europe PMC MED, #/resultList/result/0/abstractText, isoprenyl diphosphate selectivity and metal effects. | supports | Song found two p-nitrophenyl phosphatase peaks in the soluble fraction of a yeast extract. Only the second converted farnesyl diphosphate to E,E-farnesol. The purified enzyme lacked the first 62 residues of Pho8. Fractionation after cell disruption does not establish where the protein acted in the cell. The purified Pho8Δ62 hydrolyzed farnesyl, geranyl and geranylgeranyl diphosphates. Magnesium and manganese inhibited the farnesyl and geranylgeranyl reactions. These observations concern the truncated protein with particular substrates. The abstract reports no pterin hydrolysis. |
| pho8-sugar-assay | PMID:1848184; Results, p. 193 and Table 3, p. 194, strains P28-24C, K160-3A, K160-3C, K118-1A and YHH32. | supports | Fructose 2,6-bisphosphate 6-phosphatase activity was 4.0 and 0.8 mU/mg in the two PHO8-positive strains, including a pho13 mutant. Both pho8 mutants and the proteinase A and B mutant YHH32 gave less than 0.1 mU/mg. K160-3C retained 60 mU/mg with the nitrophenyl substrate. |
| pho8-activity-ratios | PMID:1848184; Table 1, p. 192, ratio and specific activity columns. Compare Figure 1, p. 193 and Table 4, p. 194. | supports | The nitrophenyl phosphate to sugar bisphosphate activity ratios are 133 and 130 at the first and last stages. The heat step prints 45, although 0.529 U/mg divided by 3.65 mU/mg gives about 145. The substrates have different pH profiles. The broader sugar phosphate panel includes no pterin. |
| pho8-vacuolar-enrichment | PMID:1848184; Table 2 and Results, p. 192. Compare the lysate denominator in the legend with the stated enrichment in the final paragraph. | supports | The relative specific activity of the sugar 6-phosphatase in the vacuole preparation is 17 in Table 2, with the spheroplast lysate set to one. The text reports a 45-fold increase over lysate. Both indicate enrichment. The exact factor is inconsistent and the experiment does not localize a pterin reaction. |
| pho8-access-hypotheses | PMID:1848184; Discussion, p. 195, final paragraph before the acknowledgments, spanning both columns. | supports | The authors consider two explanations for access to cytosolic fructose 2,6-bisphosphate. The enzyme might leave the vacuole or the substrate might enter it. They do not demonstrate either route, and the discussion concerns a sugar phosphate. |
| pho8-metal-recovery | PMID:1848184; Enzyme assays, p. 192, and Figure 3 with Results, p. 194. Compare Discussion, p. 195. / Results, p. 194 and Figure 4A–B, p. 195, sugar 6-phosphatase assay after exposure to neocuproine. | supports | The authors report about 1.5 zinc and 1.3 copper atoms per subunit by atomic absorption, using a subunit mass of 60 kDa. Elemental analysis does not establish site occupancy or a catalytic role for each metal. Zinc restored activity of the purified enzyme after chelation. Copper did not restore it in the comparison. This supports a functional zinc requirement for the sugar phosphate assay without establishing which form binds zinc in a cell. |
| pho8-soluble-band | PMID:19298366; PMC2741694, Results P10, Figure 1C and legend P50, with fractionation method P40. / PMC2741694, Results P10, interpretation of soluble m2 after the Figure 1C immunoblot. | supports | The authors distinguish a precursor near 71 kDa from two mature forms near 69 and 63 kDa. They report that m1 remained membrane associated while m2 cofractionated with soluble proteins. Both fractions had phosphatase activity. The immunoblot and the fractionation answer different questions. Detection after acid lysis led the authors to favor production of m2 in vivo. They propose cleavage on the luminal side of the anchor and release into the vacuole. Their comparison with the purified protein missing 62 residues does not establish the m2 cleavage site. |
| pho8-zinc-readout | PMID:19298366; PMC2741694, Experimental Procedures P38, Alkaline phosphatase activity assays. / PMC2741694, Figure 7B–C, Results P20–P21 and legend P56. | supports | The study used PNPP to assay alkaline phosphatase in permeabilized cells. The buffer contained magnesium sulfate and EDTA. This readout does not measure activity with dihydroneopterin phosphates or test whether magnesium is essential. At similar amounts of mature Pho8, the activity normalized to m1 plus m2 remained low under zinc limitation. In zinc-replete cells the zrc1 cot1 mutant had lower normalized activity than wild type. Treatment with a zinc ionophore restored activity toward wild type. |
| pho8-ligand-mutant | PMID:19298366; PMC2741694, Figure 5A–C and Results P17–P18. | supports | The Pho8lig variant, altered at ligands in both proposed zinc sites, lacked detectable activity in both zinc conditions. Its abundance still responded to zinc. The activity result and the protein stability response are therefore distinct observations. |
| pho8-deletions | PMID:19298366; PMC2741694, Results P25–P27, Figure 9A–E and legend P58. | supports | Figure 9 distinguishes engineered Pho8ΔN60 and Pho8ΔN60ΔC22 in BY4743 pho8 cells. The doubly deleted protein showed activity under zinc- and nitrogen-replete conditions, with an increase after nitrogen withdrawal. These constructs differ from the purified protein missing 62 N-terminal residues. |
| pho8-universal | https://bigg.ucsd.edu/api/v2/universal/reactions/AKP1; Universal reaction JSON, #/bigg_id, /name, /reaction_string, /metabolites and /models_containing_reaction. | supports | The universal AKP1 entry has a reversible arrow. The organism-specific iMM904 reaction and the complete model set a zero lower bound and retain a forward arrow. The local direction follows the yeast model. |
| pho8-abstract | https://europepmc.org/article/MED/1848184; Europe PMC MED result for PMID 1848184, #/resultList/result/0/abstractText. Compare pp. 192–195 of the original article. | supports | The abstract describes the activity ratio as constant and reports preferential vacuolar activity. It does not give the inconsistent enrichment figures or the separate residual activities in the strain comparison. The table measurements and the zinc recovery result were checked in the full article. |
| pho8-panel-1 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9473/2741694/b45741063bfc/nihms141593f1.jpg; PMC2741694, original Figure 1, panels A–C. Compare the legend and Results in PMID 19298366. | supports | The largest zinc response in A belongs to wild-type cells expressing PHO8 from the plasmid. In C the pep4 lane shows precursor, while the wild-type series resolves m1 and m2. This blot distinguishes the bands without assigning their fractions. |
| pho8-panel-5 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9473/2741694/0ccf4d425867/nihms141593f5.jpg; PMC2741694, original Figure 5, panels A–C. Compare the legend and Results in PMID 19298366. | supports | Panel A marks four substitutions across the two proposed zinc sites. The zinc-replete activity of the ligand variant in B is near vector background. The immunoblot in C still detects protein in the zinc-replete wild-type background. |
| pho8-panel-7 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9473/2741694/3a43568e4011/nihms141593f7.jpg; PMC2741694, original Figure 7, panels B–C. Compare the legend and Results in PMID 19298366. | supports | The blot compares the mature forms alongside Pgk1. In C the normalized activities under zinc limitation are low in both strains. Zinc alone leaves the mutant below wild type. With zinc and pyrithione the mutant approaches the wild-type value. |
| pho8-panel-9 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9473/2741694/b6df2aaabb3c/nihms141593f9.jpg; PMC2741694, original Figure 9, panels A–E. Compare the legend and Results in PMID 19298366. | supports | Panel A separates the two deletions by retention of the inhibitory peptide. With nitrogen and zinc present, the double deletion in C has a higher initial activity than the single deletion in B. The blot in E distinguishes their mobilities. Neither is the purified form missing 62 residues. |
| pterin-location-fol2-recovery | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, row 2671, A–G and M. Compare (A) Protein copy numbers, row 2444, A–C. | supports | Fol2 (P51601, YGR267C) had mean cytosolic recovery 0.8378 with standard deviation 0.0222. The remaining fraction was 0.1622. The estimate covers six maps and is assigned to the protein group. |
| pterin-location-design | PMID:41330938; Results, Establishment of the DOMs spatial proteomics approach, Figure 1a–c. Methods, Yeast strains and Cytosolic pool analysis. | supports | The six steady-state maps represent three biological replicates of unperturbed W303-derived yeast with two technical replicates each. The cytosolic estimate uses intensities weighted by protein recovery in each of seven fractions. Proteins released during fractionation can enter the supernatant. |
| pterin-location-fol2-shared | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (C) SVM predictions, row 2859, A–F. Compare (D) SVMs vs reference database, row 559, A–H. | supports | The classifier assigns Fol2 (P51601) to vacuole with medium confidence. The reference reads cytosol. Agreement changes from 0 to 1 when the additional cytosolic pool is considered. |
| pterin-location-comparison | PMID:41330938; Methods, Organellar mapping data analysis in DOM-ABC, SVM compartment classification, Cytosolic pool analysis and Comparison of SVM localization predictions with reference database. | supports | The classifier used profiles across the six organelle fractions. The cytosolic fraction was excluded. A protein with an organelle assignment and more than 30% cytosolic recovery was considered potentially dual in distribution. The classifier score is not a fraction of the cellular protein. |
| pterin-location-fol2-score | DOI:10.1016/j.cbpa.2018.10.026; Supplementary Data 3, Vacuole, A49–E49. Cutoff at D70–E70. See the legend on Vacuole, A1. | supports | The P51601 row for FOL2 scores 0.5109 against the vacuole cutoff of 0.3109. The score lies above the threshold. The blank disagreement cell allows both corroboration and a lack of earlier low-throughput evidence. |
| pterin-location-profiling | PMID:30503867; Paragraph par0180 and Figure 2. Supplementary data 1 and 3. | supports | The study combined four biological replicates of yeast spatial proteomics, two with nuclear preparations and two without. A support vector machine classified the profiles of 2,846 common protein groups. A classification does not measure the fraction of a protein in that compartment. |
| pterin-location-fol1-recovery | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, row 2968, A–G and M. Compare (A) Protein copy numbers, row 2707, A–C. | supports | Fol1 (P53848, YNL256W) had mean cytosolic recovery 0.6832 with standard deviation 0.0307. The remaining fraction was 0.3168. The estimate covers six maps and is assigned to the protein group. |
| pterin-location-fol1-classifier | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (C) SVM predictions, row 1431, A–F. Compare (D) SVMs vs reference database, row 1429, A–H. | supports | The classifier assigns Fol1 (P53848) to mitochondria with low confidence. The reference reads mitochondria. The reference and classifier agree before the separate recovery estimate is considered. |
| pterin-location-fol1-consensus | DOI:10.1038/s41467-026-72525-2; Supplementary Data 1, core set, row 219, A–F and J–M. Source headings in rows 3–5. | supports | The Fol1 row cites the 2004 envelope result, records an inner membrane assignment from Vögtle and an outer membrane prediction from DeepMito. The final consensus leaves the submitochondrial compartment unknown. |
| pterin-location-core-assignment | PMID:42086547; Results, AP-MS profiling of mitochondrial proteins, first paragraph and Figure 1b. | supports | The study integrated prior evidence and predictions when assigning mitochondrial compartments. Reuse of a previous location in the core list does not establish a new measurement of orientation. |
| pterin-location-fol1-score | DOI:10.1016/j.cbpa.2018.10.026; Supplementary Data 3, Nucleus, A101–E101. Cutoff at D172–E172. See the legend on Vacuole, A1. | supports | The P53848 row for FOL1 scores 0.6411 against the nucleus cutoff of 0.5411. The score lies above the threshold. The authors flag disagreement with earlier low-throughput evidence. |
| pterin-location-pho8-recovery | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, row 333, A–G and M. Compare (A) Protein copy numbers, row 311, A–C. | supports | Pho8 (P11491, YDR481C) had mean cytosolic recovery 0.0567 with standard deviation 0.0096. The remaining fraction was 0.9433. The estimate covers six maps and is assigned to the protein group. |
| pterin-location-pho8-classifier | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (C) SVM predictions, row 2818, A–F. Compare (D) SVMs vs reference database, row 2529, A–H. | supports | The classifier assigns Pho8 (P11491) to vacuole with high confidence. The reference reads vacuole. The reference and classifier agree before the separate recovery estimate is considered. |
| pterin-location-marker | PMID:41330938; Results, Figure 1b–c. Methods, SVM compartment classification. Supplementary Data 2, (B) Compartment markers, row 1799, A–E. | supports | The study lists P11491 (Pho8, YDR481C) as a vacuole marker. The classifier assigned locations to the profiled proteins, including its training markers. Its agreement with the marker label supplies limited independent evidence. |
| pterin-location-fol1-ratios | DOI:10.7554/eLife.108181; Primary analysis, row 1259, A–N, Q and AM–AT. | supports | The FOL1 group (P53848) has 11 unique peptides. Values in H, J and L are 1.265, 0.737 and 0.301. They fall on both sides of one. The significance columns are blank. This comparison does not resolve an organelle-specific pool. |
| pterin-location-grouped | DOI:10.7554/eLife.108181; Primary analysis, row 3047, M–Q and AP–AT. | supports | P11491 appears in both protein identifier columns. The PHO8 row lists 38 unique peptides, names both repressible and soluble alkaline phosphatase and reports one protein group. Its abundance cannot be apportioned between mature forms. |
| pterin-location-summary-table | DOI:10.7554/eLife.108181; Tabelle1, A1, C2–J2, A9–J9. Compare Primary analysis, H3047, J3047 and L3047. | supports | The summary labels the comparison as vacuolar fraction over total extract of BY4742 spheroplasts. The three Pho8 values are 40.4592, 27.3867 and 34.6438. Their mean is 34.1632 with sample standard deviation 6.5495. The same values occur in the primary analysis. |
| pterin-location-formulas | DOI:10.7554/eLife.108181; Primary analysis, A1–L1, G3047–L3047 and AN3047. Compare Tabelle1 A1. | supports | The formulas exponentiate the differences A minus B, C minus D and E minus F with base two. The labels put spheroplasts first in each pair. This order is opposite to the heading in the summary. The first pair is labeled Bj and the next two By. |
| pterin-location-assignment | PMID:41324358; Data availability, PRIDE PXD060102. Sample_list.xlsx A2–E7 and sample_description.sdrf.txt rows 2–7, assay name, data file and purification. Compare Supplementary file 1, Primary analysis A1–F1. | supports | Both deposited files identify 14371, 14392 and 14394 as vacuoles. Their paired samples 14370, 14393 and 14395 are whole-cell preparations. By assay ID the ratios are vacuole over extract. The text labels in columns A–F reverse the fractions. |
| pterin-location-strain | PMID:41324358; Data availability, PRIDE PXD060102. Sample_list.xlsx B2–B7 and sample_description.sdrf.txt, strain/breed column. Compare Supplementary file 1, Tabelle1 A1. | supports | The deposit identifies the first pair as Bj3505 and the other two as BY4741. The summary worksheet names BY4742. The mean combines the three comparisons and cannot be assigned specifically to BY4742. |
| pterin-location-results | PMID:41324358; Results, section s2-3, paragraph on mass spectrometry of purified vacuoles. Methods, Quantification of the vacuolar proteome. | supports | The authors report 34-fold enrichment of Pho8 in purified vacuoles relative to whole-cell extract. They compare this marker with Pho91. This is a protein-level comparison. The reported direction agrees with the deposited sample assignments. |
| pterin-location-fol2-ratios | DOI:10.7554/eLife.108181; Primary analysis, row 869, A–N, Q and AM–AT. | supports | The FOL2 group (P51601) has 15 unique peptides. Values in H, J and L are 1.557, 0.623 and 0.746. They fall on both sides of one. The significance columns are blank. This comparison does not resolve an organelle-specific pool. |
| pterin-location-training | PMID:30503867; Paragraph par0180, training data. Supplementary data 2, mmc2.xlsx, row 210. | supports | The training set lists YDR481C (Pho8) as a vacuole marker. Neither YGR267C (Fol2) nor YNL256W (Fol1) appears in that set. The Pho8 result reuses known localization information. |
| pterin-location-fol2-comparison | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (E) SVMs vs LOPIT, row 756, A–F. | supports | The comparison assigns Fol2 to vacuole in the Nightingale dataset and to vacuole in this study. The calls refer to protein distributions across fractions. |
| pterin-location-fol1-comparison | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (E) SVMs vs LOPIT, row 455, A–F. | supports | The comparison assigns Fol1 to nucleus in the Nightingale dataset and to mitochondria in this study. The calls refer to protein distributions across fractions. |
| pterin-location-pho8-score | DOI:10.1016/j.cbpa.2018.10.026; Supplementary Data 3, Vacuole, A4–E4. Cutoff at D70–E70. See the legend on Vacuole, A1. | supports | The P11491 row for PHO8 scores 1.0000 against the vacuole cutoff of 0.3109. The score lies above the threshold. This classification does not identify the form or orientation of Pho8. |
| pterin-location-pho8-comparison | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (E) SVMs vs LOPIT, row 717, A–F. | supports | The comparison assigns Pho8 to vacuole in the Nightingale dataset and to vacuole in this study. The calls refer to protein distributions across fractions. |
| pterin-location-pho8-depletion | DOI:10.1016/j.celrep.2017.06.014; Table S1, Results - Summary of Study, row 1727, columns A–B, F, H, M and AT–AW. | supports | The sequence for YDR481C matches P11491. Pho8 has a mean log₂ purified to crude mitochondrial ratio of −3.19724 across four replicates and falls in class 4, outside the high-confidence mitochondrial set. Depletion cannot identify a specific vacuolar form. |
| pterin-location-mitochondrial-ratios | https://pmc-oa-opendata.s3.amazonaws.com/PMC5561175.1/41467_2017_359_MOESM4_ESM.xlsx; Supplementary Data 2, row 715. Mean ratios D–E and individual measurements S, AF, AS, BF, BS, CF, CS and DF. | supports | The two reported ratios for each treatment reproduce the Fol1 means 0.8106 and 4.8492. Four other entries are dashes. The measurements concern membrane association and do not locate the individual catalytic domains. |
| pterin-location-markers | https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM5_ESM.xlsx; Supplementary Data 2, (A) reference rows 1167, 2831 and 5287. (B) Compartment markers A1799–E1799. | supports | The reference list assigns Fol2 to cytosol, Fol1 to mitochondria and Pho8 to vacuole. Of these proteins only Pho8 occurs in the compartment marker list. The vacuole label was used for training. |
| pterin-location-profile-scores | https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM6_ESM.xlsx; Supplementary Data 3, MC split Q4277, Q944 and Q2220. SVM predictions rows 2818, 2859 and 1431. ReferenceMaps_normalized_data rows 261, 1925 and 2111. | supports | Pho8 and Fol2 have vacuole scores of 0.8633 and 0.7741. Their cytosol fraction estimates are 0.0567 and 0.8378. Fol1 has a mitochondrial score of 0.6145 and cytosolic recovery of 0.6832. These scores concern the six organelle fractions. |
| pterin-location-map-input | https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM17_ESM.zip; Supplementary Data 14, Steady State Maps, ProteinGroups_Yeast_Steady_State_Maps.txt rows 416, 2803 and 3102. AnalysedDatasets_Yeast_Steady_State_Maps.json, 0/1 normalized data, keys 297, 2256 and 2496. | supports | The individual Pho8, Fol2 and Fol1 groups have 24, 15 and 32 unique peptides. Within-map normalization of six fraction intensities reproduces 18 reported organelle profiles. The separate, weighted cytosol estimates were checked against the processed tables. |
| pterin-location-bait | https://pmc-oa-opendata.s3.amazonaws.com/PMC13350749.1/41467_2026_72525_MOESM4_ESM.xlsx; Supplementary Data 2, A–C, row 190. Compare Supplementary Data 1, core set row 219, BC–BD. | supports | The bait list reports two attempts for Fol1. The core table leaves the success field dashed. These entries do not resolve its membrane orientation. |
| pterin-location-protein-list | https://pmc-oa-opendata.s3.amazonaws.com/PMC13350749.1/41467_2026_72525_MOESM9_ESM.xlsx; Supplementary Data 7, Final from previous sheet, rows 3889, 4735 and 6662, A–J. | supports | The list assigns Fol2 to cytosol, Fol1 to mitochondria and cytosol, and Pho8 to vacuole. These labels provide context for the classification differences. They do not establish where pterins are dephosphorylated. |
| pterin-location-measured-profiles | https://pmc-oa-opendata.s3.amazonaws.com/PMC6391909.1/mmc1.csv; Supplementary data 1, mmc1.csv, rows 255, 1860 and 2037. Compare the four groups of ten fractions described in the first row. | supports | P11491, P51601 and P53848 have profiles across the forty fraction columns. The measured intensities define the protein groups used for the comparison with the classifier results. |
| pterin-location-training-set | https://pmc-oa-opendata.s3.amazonaws.com/PMC6391909.1/mmc2.xlsx; Supplementary data 2, Appendix 4.1, marker list, row 210. | supports | YDR481C was a vacuole marker. Neither Fol1 nor Fol2 is listed as a training protein. The distinction matters when assessing the matching vacuole calls for Pho8. |
| pterin-location-filtered | https://pmc-oa-opendata.s3.amazonaws.com/PMC6391909.1/mmc4.xlsx; Supplementary data 4, Vacuole rows 10 and 50 and Nucleus row 16. Compare the filtered localization column with the Huh column. | supports | The filtered comparison retains the vacuolar assignments for Pho8 and Fol2 and the nuclear assignment for Fol1. The microscopy comparison puts Fol2 in cytoplasm and nucleus and Fol1 in cytoplasm and mitochondria. |
| pterin-location-assay-list | https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/09/PXD060102/Sample_list.xlsx; PRIDE PXD060102, Sample_list.xlsx, rows 2–7, A–E. | supports | The samples numbered 14371, 14392 and 14394 are vacuoles. The paired IDs 14370, 14393 and 14395 denote whole-cell preparations. The first two samples have Bj3505 names, and the remaining four have BY4741 names. |
| pterin-location-sample-assignment | https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/09/PXD060102/sample_description.sdrf.txt; PRIDE PXD060102, sample_description.sdrf.txt, rows 2–7. Source name, strain, assay, data file and purification fields. | supports | Each file name, numeric assay, strain and purification label agrees with the sample list. Pairing by assay number resolves the direction of the three ratios despite the reversed text labels in the published worksheet. The summary strain discrepancy persists. |
| pterin-location-sample-integrity | https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/09/PXD060102/checksum.txt; PRIDE PXD060102, checksum.txt, rows 4–5. | supports | The recorded checksums match the original Sample_list.xlsx and sample_description.sdrf.txt. These records document the mapping of sample IDs. They do not verify the identities of the physical samples. |
| pterin-assay-strains | PMID:12221287; Materials and Methods, Yeast Strains and Culture Conditions. Compare the Figure 3A and 3B legends. | context_only | The strain list and panel A identify 971/6c as wild type and 971/6a as the fol2:HIS3 mutant. The panel B legend also calls 971/6a wild type. The extract comparison follows the WT and vector labels without assigning the WT bar to a particular isolate. |
| pterin-assay-rescue | PMID:12221287; Figure 3A, both plates and legend. Results, complementation and retransformation. | supports | With folate supplied, all five sectors show growth. Without it, the wild type and the mutant expressing either full-length plant enzyme grew. The untransformed mutant and the mutant carrying the empty vector did not. The authors also report rescue upon retransformation. |
| pterin-assay-rate | PMID:12221287; Figure 3B, WT, V, Le, At, Le-N and Le-C bars and legend. Results, activity in desalted extracts. | supports | The WT bar is just above 5 pmol per minute per mg of protein. The full-length tomato and Arabidopsis enzymes gave higher activities in the mutant. The authors detected no activity in the empty-vector control or with either isolated tomato domain. |
| pterin-assay-gtp | PMID:12221287; Materials and Methods, Protein Extraction and Analysis and GCHI Assays. Figure 3B–C. | supports | The standard assay used 1 mM GTP with enzyme for one hour. The yeast extracts were clarified and desalted. The GTP concentration series in panel C tests the recombinant tomato enzyme. |
| pterin-assay-hydrolysis | PMID:12221287; Materials and Methods, GCHI Assays, bracketed control after the oxidation protocol. | supports | The authors report hydrolysis of dihydroneopterin triphosphate by phosphatases in yeast extracts during the reaction. They did not identify the enzyme, measure the released phosphate species or resolve the order of cleavage. |
| pterin-assay-cyclization | PMID:12221287; Materials and Methods, GCHI Assays, control for the alkaline treatment. Results following Figure 3E. | context_only | Triphosphate remaining at the alkaline step can form a cyclic monophosphate that resists phosphatase. The authors used cyclization as a diagnostic for triphosphate. This cyclic product is chemically distinct from a linear 3′-phosphate. |
| pterin-assay-workup | PMID:12221287; Materials and Methods, GCHI Assays, quench, alkaline phosphatase treatment and fluorescence detection. | supports | The investigators stopped the assay with an acidic iodine solution, then treated the oxidized sample with alkaline phosphatase. They quantified neopterin by fluorescence against a standard. This added phosphatase was part of the analytical procedure. |
| pterin-assay-spike | PMID:12221287; Materials and Methods, GCHI Assays, recovery correction before the pterin standards. | context_only | The investigators added 7,8-dihydro-D-neopterin 3′-monophosphate before incubation to estimate recovery. They corrected the results for about 50% recovery. This addition does not show that yeast formed the monophosphate. |
| pterin-assay-wt | PMID:12221287; Figure 3D, N, WT and Le traces. Results, assay product after oxidation and dephosphorylation. | supports | The processed WT and tomato samples gave peaks near the neopterin standard at about seven minutes. The readout does not distinguish the phosphorylation states present before sample processing. |
| pterin-assay-tomato | PMID:12221287; Figure 3E, T and Le traces and legend. Results, direct product of the plant enzyme. | context_only | After chromatographic separation from endogenous phosphatases, the oxidized tomato enzyme product coeluted with neopterin triphosphate without added phosphatase treatment. This panel has no WT yeast trace. |
| pterin-assay-neopterin | PMID:17220358; Figure 7, NPt row and upper controls. See the Figure 6 legend for abbreviations and the yeast Results for serial growth. | supports | The fol2 mutant grew when supplied with dihydroneopterin. The oxidized neopterin comparison lacked visible mutant growth, although wild type grew. Folinic acid also supported the mutant. Growth on the supplied dihydro form bypasses the proposed phosphate removals. |
| pterin-assay-hydroxymethyl | PMID:17220358; Figure 7, PtCH₂OH row. Results, Folate Synthesis from Dihydropterins or PtCH₂OH in Yeast. | supports | Both reduced and oxidized hydroxymethylpterin supported growth of the fol2 mutant. The authors infer reduction of the oxidized compound. These plates do not identify a reductase or measure the substrate bound by the Fol1 kinase. |
| pterin-assay-conditions | PMID:17220358; Figure 7, yeast growth conditions and replication in the legend. | context_only | The experiment compared four independent mutant clones with wild type after two successive streaks. The medium contained ascorbate and dithiothreitol and the plates were incubated under nitrogen. The endpoint was growth under these reducing conditions. |
| pterin-assay-formyl | PMID:17220358; Figure 7, PtCHO row, and the last sentences of the yeast Results. | context_only | The reduced aldehyde supported mutant growth. The photographed oxidized aldehyde condition shows no comparable growth. The authors mention occasional growth with the oxidized compound in other experiments. This variability limits inference from a single plate. |
| pterin-assay-extracts | PMID:12221287; Figure 3A–B, sectors and bars. Compare the genotype list and caption. | supports | The full-length tomato and Arabidopsis constructs support growth without added folate. Their bars are approximately 11 and 21 pmol per minute per mg of protein. The WT control is near 5.5. The values are visual estimates from a plot of means with standard errors for three replicates. They cannot be assigned to equivalent amounts of purified enzyme. |
| pterin-assay-chromatograms | PMID:12221287; Figure 3D and E, labeled traces, standards and separate time axes. | supports | Panel D compares processed WT, Le and neopterin traces near seven minutes. Panel E compares only Le and the triphosphate standard between two and three minutes. An intact yeast triphosphate peak cannot be read from panel E. |
| pterin-assay-genotypes | PMID:17220358; Materials and Methods, Escherichia coli and Yeast Strains. Compare the strain list in the 2002 assay paper. | context_only | The later study also lists 971/6c without the disruption and 971/6a with fol2:HIS3. The genotype lists support the growth comparison. They cannot resolve the conflicting WT designation on the earlier extract panel. |
| pterin-assay-plate | PMID:17220358; Figure 7, upper rescue controls and NPt, MPt, PtCH₂OH, Pte and PtCHO rows. Compare the yeast Results. | supports | The mutant streaks are visible in all five dihydro rows. Among the photographed oxidized compounds, clear mutant growth is confined to the hydroxymethyl row. The WT streaks are visible in the oxidized column throughout. The comparison measures growth and does not identify a transport or reduction enzyme. |
| pterin-assay-folio | PMID:15169867; Materials and Methods, reagents and aldolase assay. Figure 1 legend and Table 3, yeast rows. | supports | The investigators started the aldolase assay with purchased free dihydroneopterin. Activity was below the detection limit in the fol1 deletion extract and rose with Fol1 overexpression. The scheme suggests Pho8 upstream. The aldolase experiment did not supply the triphosphate to test that suggestion. |
| pterin-assay-chebi | CHEBI:58762; ChEBI release 255, CHEBI:58762 label, empirical formula and charge. Compare the two linear phosphate edges in the maintained record. | context_only | The linear dianion has formula C9H12N5O7P and charge −2. It cancels with coefficient one on summing the two modeled reactions. The alkaline cyclization control did not identify this intermediate. |
| pterin-assay-equations | BiGG:iMM904; Zero-based reactions 73 and 1319, metabolites, lower bounds and gene rules. Compare native edges for both GO-CAM hydrolyses. | context_only | The two steps consume two waters and yield one diphosphate, one orthophosphate and one proton along with the free pterin. Reaction PPA consumes a diphosphate and water and yields two orthophosphates and one proton. The sum is identical to AKP1 for every metabolite and charge. This is a stoichiometric comparison. |
| pterin-assay-rules | BiGG:iMM904; Zero-based reactions 73, 1319 and 1320. Gene rows 338, 648 and 651 and compartment suffixes. | context_only | AKP1 uses YDR481C, PHO8. The cytosolic PPA rule specifies YBR011C, IPP1. PPAm uses mitochondrial metabolites and YMR267W, PPA2. The mitochondrial equation cannot be substituted in the cytosolic balance without specifying transport. |
| pterin-assay-ipp | PMID:23479727; Pages 13083 and 13085, strain and assay methods, Figure 1A–B and legend. | context_only | YPC3 is a W303-1a derivative with conditional IPP1 expression. The release assay used inorganic diphosphate. The authors subtracted activity remaining with fluoride. Activity decreased on both glucose regimens while the galactose control retained activity. They did not test pterin phosphates. |
| pterin-assay-timing | PMID:23479727; Pages 13083–13085, Cell Extracts and Enzymatic Assays, Results on Ipp1 depletion, Figure 1B, both square symbols at six hours. | context_only | The text describes undetectable activity at six hours on glucose, but both plotted means are above zero at that time. The legend describes whole lysates and the methods describe fractions enriched for cytosol. The direction of the change is clear. The exact time of activity loss and fraction purity are uncertain. |
| pho8-study-pep4 | UniProtKB:P07267; #/organism/taxonId, #/genes/0, #/proteinDescription/recommendedName and #/uniProtKBCrossReferences/38. | supports | The reviewed yeast entry maps PEP4 at YPL154C to SGD S000006075 in S288C (taxon 559292). Its recommended protein name is Saccharopepsin. |
| pho8-study-zrc1 | UniProtKB:P20107; #/organism/taxonId, #/genes/0, #/proteinDescription/recommendedName and #/uniProtKBCrossReferences/22. | supports | The reviewed yeast entry maps ZRC1 at YMR243C to SGD S000004856 in S288C (taxon 559292). Its recommended protein name is Vacuolar zinc transporter ZRC1. |
| pho8-study-cot1 | UniProtKB:P32798; #/organism/taxonId, #/genes/0, #/proteinDescription/recommendedName and #/uniProtKBCrossReferences/22. | supports | The reviewed yeast entry maps COT1 at YOR316C to SGD S000005843 in S288C (taxon 559292). Its recommended protein name is Vacuolar zinc transporter COT1. |
| pho8-study-vps4 | UniProtKB:P52917; #/organism/taxonId, #/genes/0, #/proteinDescription/recommendedName and #/uniProtKBCrossReferences/47. | supports | The reviewed yeast entry maps VPS4 at YPR173C to SGD S000006377 in S288C (taxon 559292). Its recommended protein name is Vacuolar protein sorting-associated protein 4. |
| pho8-study-protease | UniProtKB:P07267; #/comments/0/texts and #/comments/2/subcellularLocations/0. | supports | The reviewed entry places the aspartyl protease Pep4 in the vacuole and describes its role in processing other vacuolar proteases. |
| pho8-study-zrc-membrane | UniProtKB:P20107; #/comments/3/subcellularLocations/0 and #/comments/0/texts/0. | supports | UniProt places Zrc1 in the vacuole membrane and describes zinc transport into the vacuole. The location carries experimental evidence. The multipass topology is a sequence prediction. |
| pho8-study-cot-membrane | UniProtKB:P32798; #/comments/3/subcellularLocations/0 and #/comments/0/texts/0. | supports | UniProt places Cot1 in the vacuole membrane and describes zinc transport into the vacuole. The location carries experimental evidence. The multipass topology is a sequence prediction. |
| pho8-study-sorting | UniProtKB:P52917; #/comments/0/texts/0. | supports | The reviewed yeast record assigns Vps4 a role in multivesicular body sorting and transport from the prevacuolar compartment. |
| pho8-study-strains | PMID:19298366; Experimental Procedures, yeast strains. Compare Figures 1, 2, 6 and 7. | context_only | WQY11 carries the pep4 disruption in CM100. CM102 and CM103 are the respective zrc1 and cot1 single mutants in that background. CM137 carries both disruptions. |
| pho8-study-precursor | PMID:19298366; Results on Pho8 turnover, Figure 2A–C. Compare Figure 1A. | supports | After shutting off expression, Pho8 signal declined faster at low zinc. In pep4 cells, the authors detected only precursor, with little change across zinc levels. They note that several proteases depend on Pep4 for maturation. |
| pho8-study-pellet | PMID:2676517; Figure 3, p. 2243, and Figures 5–6, pp. 2244–2245. | supports | Mature Pho8 in SEY2101 and precursor in the pep4 derivative both partitioned into the membrane pellet. The mature form retained its N terminus. The authors inferred processing at the C terminus. |
| pho8-study-bypass | PMID:19298366; Results and Figure 8A–B, full-length Pho8 and Pho8ΔC22. The two plots in B have different scales. | supports | Deleting the 22 C-terminal residues removed the inhibitory segment. The shortened protein gave zinc-responsive phosphatase activity in pep4 cells, where the full-length construct gave little activity. The pep4 signal for the shortened protein remained below that in wild type. |
| pho8-study-truncated | PMID:19298366; Figure 8C, pPHO8-ΔC22. Compare Figure 6A. | supports | The C-terminal deletion retained a strong response to zinc. In zinc-replete cells loss of both Zrc1 and Cot1 still reduced the activity of this construct. Loss of Msc2 and Zrg17 together had little effect in cells retaining Zrc1 and Cot1. |
| pho8-study-pair | PMID:19298366; Results and Figure 6A–B, pGAL1-PHO8. Compare the single, double and quadruple mutants. | supports | With ample zinc, either single mutant retained near-control activity. The authors report about 30% of control activity in the zrc1 cot1 double mutant. Additional loss of Msc2 and Zrg17 did not eliminate the residual activity. |
| pho8-study-normalized | PMID:19298366; Figure 7A–C, expression adjustment and normalization to m1 plus m2. | supports | Under zinc-replete conditions, the double mutant showed lower activity than wild type after adjustment for mature Pho8. Zinc plus pyrithione raised normalized activity toward the wild-type value. The analysis combined both mature forms. |
| pho8-study-nterm | PMID:19298366; Figure 9A–C and E, Pho8ΔN60 and Pho8ΔN60ΔC22. | supports | The ΔN60 reporter retains the C-terminal inhibitory region. With zinc and nitrogen present, the construct lacking both termini showed more activity than ΔN60. The authors could not resolve a processed ΔN60 band on the blot after nitrogen withdrawal. |
| pho8-study-withdrawal | PMID:19298366; Figure 9C–D and Results on cytosolic Pho8ΔN60ΔC22. | supports | The doubly truncated reporter had appreciable initial activity in both backgrounds in panel D. Nitrogen withdrawal increased activity in wild type. The zrc1 cot1 mutant lacked this increase. The test did not identify the active compartment of each molecule. |
| pho8-study-reporter | PMID:19298366; Experimental Procedures, alkaline phosphatase activity assay. Compare Figures 6–9. | context_only | The alkaline phosphatase readout used p-nitrophenyl phosphate in permeabilized cells. It does not measure dephosphorylation of a pterin or zinc occupancy of either mature form. |
| pho8-study-total | PMID:10856230; Figure 8A (cdd305f8), CM100–107, ZRT3-positive and zrt3 backgrounds. | supports | Atomic absorption measurements showed less cell-associated zinc in each single mutant and the lowest amounts with both ZRC1 and COT1 disrupted. The additional accumulation seen on loss of ZRT3 largely disappeared in the double transporter mutant. |
| pho8-study-vesicles | PMID:12161436; #/resultList/result/0/abstractText, vacuolar membrane vesicles. | supports | The authors measured a ZRC1-dependent zinc transport activity in yeast vacuolar membrane vesicles. They also measured residual transport independent of both Zrc1 and Cot1. The vesicle assay does not assign this residual component to Cot1. |
| pho8-study-storage | PMID:17526722; #/resultList/result/0/abstractText, fractionation and X-ray microanalysis. | supports | The authors report a joint requirement for Zrc1 and Cot1 in vacuolar zinc uptake during steady growth. Other transporters contributed when cells received zinc after zinc limitation. |
| pho8-study-endogenous | PMID:25902403; Materials and methods, yeast strains and Pho8 assays. Compare Figure 5B–C. | supports | The study used the SEY6210 background for Figure 5. The fluorigenic assay measured endogenous soluble Pho8. The authors separately assayed an engineered Pho8Δ60 reporter in strains from a different background. |
| pho8-study-mutants | DOI:10.7554/eLife.07736.023; Blatt1, A4–B16 and A40–B40. Compare the strain exceptions in the article methods. | context_only | MBY3 and MBY4 carry vps4 disruptions in SEY6210 and SEY6210.1, respectively. TVY614 carries pep4, prc1 and prb1 disruptions in SEY6210. Rows 15–16 list the separate PHO8Δ60 reporter strains. The table alone does not assign a single vps4 isolate to each panel. |
| pho8-study-triple | PMID:25902403; Figure 5B, lane 1, and Figure 5C, left group. | supports | The pep4 prb1 prc1 triple mutant retained precursor. The authors detected neither maturation nor soluble activity. This comparison removes three peptidases together. |
| pho8-study-processing | PMID:25902403; Figure 5B, lanes 2–5, and Results on the production of soluble Pho8. | supports | Cells lacking Vps4 still formed mature membrane Pho8. During starvation the soluble band increased much less than in wild type. The authors attribute release of soluble Pho8 to a second, unidentified proteolytic activity in the vacuole. |
| pho8-study-activity | PMID:25902403; Figure 5C, rich medium and three hours of starvation. Compare the atg8 and atg5 controls. | supports | Within three hours, soluble Pho8 activity rose at least fivefold in wild type and roughly twofold from a lower baseline in the vps4 mutant. Both autophagy mutants retained an early increase. The values are relative activities, with four replicates. |
| pho8-study-sorting-control | PMID:25902403; Figure 5D and legend, Figure 5 supplement 1C and Results on Vps10 overexpression. | context_only | Extra Vps10 raised soluble Pho8 activity in vps4 cells to about 80% of the control in rich medium. A large deficit remained after three hours of starvation. The control in panels D and E carried a multicopy VPS10 plasmid in a vps10 deletion strain. |
| pho8-study-tagged | PMID:25902403; Figure 5E, Pep4-GFP and FM4-64, rich medium and four hours of starvation. See also Results on hydrolase sorting. | supports | Pep4-GFP signal occupied the vacuole lumen in the control. In vps4 cells the authors detected the fusion in both the vacuole lumen and class E compartments. Delivery to the vacuole persisted. |
| pho8-study-pho8-ratio | DOI:10.7554/eLife.07736.019; Sheet1, A1–H4 and A2496–H2496. Compare Figure 5A. | context_only | The PHO8 row (YDR481C) reports normalized log2 starvation-to-rich ratios of 0.683483 in wild type and 0.163591 in vps4 cells. The row lists five and four unique peptides, respectively. Neither significance column is marked. These measurements pool Pho8 forms. |
| pho8-study-pep4-ratio | DOI:10.7554/eLife.07736.019; Sheet1, A1–H4 and A2563–H2563. Compare Figure 5A. | context_only | The PEP4 row (YPL154C) gives normalized log2 starvation-to-rich ratios of 0.962266 in wild type and 0.370322 in vps4 cells, with 14 and 11 unique peptides. Only the wild-type change is marked significant. The flags concern changes within each genotype. |
| pho8-check-precursor | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9473/2741694/d68521af809e/nihms141593f2.jpg; PMID:19298366, Figure 2A–C. Compare the three Pho8 bands with the Pgk1 loading control. | context_only | The pep4 lanes retain one upper band across zinc conditions. The chase and the steady-state comparison test different effects. Loss of the precursor band can reflect maturation as well as degradation. |
| pho8-check-double | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9473/2741694/883ee89d0b5e/nihms141593f6.jpg; PMID:19298366, Figure 6A and B. The panels compare activity in the indicated genotypes. | context_only | The high-zinc bars for the single mutants lie close to wild type. The double and quadruple mutants retain measurable activity across the upper range. The panel gives no evidence of direct binding between a transporter and Pho8. |
| pho8-check-tail | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9473/2741694/2dde1260e143/nihms141593f8.jpg; PMID:19298366, Figure 8A–C. Compare the scales in panel B and the transporter pairs in C. | context_only | The pep4 axis in B runs to 50 and the wild-type axis to 250. Removing the tail permits zinc-responsive activity in pep4 cells without restoring the wild-type magnitude. The transmembrane region remains in this construct. |
| pho8-check-cells | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a5e9/203372/8a3e2eb3fca6/cdd305f8.jpg; PMID:10856230, Figure 8A and B. Compare the two ZRT3 backgrounds. | context_only | Panel A measures zinc per cell number. In each ZRT3 background the double mutant has less cell-associated zinc than either single mutant. Panel B measures a transcriptional response. Neither reports occupancy of Pho8. |
| pho8-check-soluble | https://pmc-oa-opendata.s3.amazonaws.com/PMC4424281.1/elife07736f005.jpg; PMID:25902403, Figure 5B–E. Compare bands p, m and s with the three time points in panel C. | context_only | The mutant retains the mature membrane band while wild type accumulates a strong soluble band. The plot puts wild type in rich medium at one. The fold changes compare each genotype with its own baseline. The Pep4 fusion images at four hours are separate from the three-hour protein comparison. |
| pho8-check-control | https://pmc-oa-opendata.s3.amazonaws.com/PMC4424281.1/elife07736fs005.jpg; PMID:25902403, Figure 5 supplement 1A–C, particularly the Pho8 series in C. | context_only | The authors distinguish precursor, mature and soluble Pho8 on the blot. The Vps10 comparison also examines other hydrolases. The sorting reporter in B uses a Prc1 signal and cannot itself localize Pho8. |
| pho8-check-ionophore | PMID:19298366; Figure 7B–C, paired blots and activities after expression adjustment. | context_only | The high-zinc bar for the double mutant is still lower after normalization. The ionophore narrows that difference. This does not separate m1 from m2 or measure metal on either form. |
| pho8-check-cytosol | PMID:19298366; Figure 9A–E, including time zero in D and the mobility controls in E. | context_only | The double transporter mutant starts above wild type in panel D. The distinguishing observation is the increase after nitrogen withdrawal in wild type. The reporter lacks 60 N-terminal and 22 C-terminal residues. No identity with a native soluble form follows. |
| pho8-check-balances | BiGG:iMM904; Reactions 73, 1319 and 1320, genes 338, 648 and 651. Compare the charged molecules with the two GO-CAM balances. | context_only | The net AKP1 balance equals the sum of the two model hydrolyses plus cytosolic diphosphate hydrolysis. Only AKP1 lists PHO8. The other two gene rules identify IPP1 and PPA2. This algebra does not identify a pterin substrate of any of the three proteins. |
| pho8-check-extract | PMID:12221287; GCHI assay methods, endogenous hydrolysis and added alkaline phosphatase. Compare the yeast extract assay with the isolated plant protein. | context_only | The yeast extract observation can accommodate multiple enzymes. The added phosphatase acted after oxidation. None of the zinc, sorting or cleavage comparisons identifies the enzyme acting on the original yeast product. |
| pho8-model-split | BiGG:iMM904; #/reactions/397 and #/reactions/396, metabolites, lower and upper bounds and annotations for DNTPPA and DNMPPA. | context_only | The reconstruction includes a two-step route alongside AKP1. DNTPPA produces the monophosphate and diphosphate. DNMPPA consumes the monophosphate and yields free dihydroneopterin and orthophosphate. Both balances match the corresponding GO-CAM hydrolyses. |
| pho8-model-intermediate | BiGG:iMM904; #/metabolites/412 and the dhpmp_c coefficients in reactions 397 and 396. | context_only | The shared model species is cytosolic dhpmp_c, with formula C9H12N5O7P and charge −2. The list of cross-references includes CHEBI:58762. Agreement of the formula and charge cannot establish the intermediate in a yeast cell. |
| pho8-model-rules | BiGG:iMM904; #/reactions/397/gene_reaction_rule, #/reactions/396/gene_reaction_rule, #/genes/126 and #/reactions/73. | context_only | DNTPPA has a blank gene rule. DNMPPA lists YDL100C, named GET3 with synonym ARR4 and SGD identifier S000002258. The separate AKP1 rule assigns YDR481C. These are reconstruction choices. They do not name the two anonymous GO-CAM protein instances. |
| pho8-model-identity | UniProtKB:Q12154; Reviewed entry 212, #/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/45 and #/comments/0. | context_only | Q12154 maps GET3, also named ARR4, to YDL100C and SGD S000002258 in S288C. The entry describes an ATPase involved in delivering tail-anchored proteins to the endoplasmic reticulum. |
| pho8-model-substrate | PMID:23610396; PMC3651441, final paragraph of the Introduction, Results on Figures 2 and 5 and ATPase assay methods. | context_only | The authors measured hydrolysis of ATP by yeast Get3, including a comparison with the Get3–Sbh1 complex. The radiolabeled substrate was ATP. These measurements cannot establish or exclude hydrolysis of dihydroneopterin monophosphate. |
| fol2-separate | BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json; BiGG iND750 JSON, #/reactions/665 and #/reactions/664, metabolites, bounds and gene_reaction_rule. | supports | The cytosolic DNTPPA equation releases diphosphate and the monophosphate intermediate. Its gene rule is empty. DNMPPA consumes the monophosphate, releasing orthophosphate and free dihydroneopterin. Only DNMPPA lists YDL100C. |
| fol2-gene | BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json; BiGG iND750 JSON, #/genes/239 and #/metabolites/658. Compare #/reactions/664. | supports | The model names YDL100C as GET3 with synonym ARR4 and SGD identifier S000002258. The DNMPPA substrate dhpmp_c has formula C9H12N5O7P and includes a cross-reference to CHEBI:58762. These annotations do not establish a substrate of the yeast protein. |
| fol2-net | BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json; BiGG iND750 JSON, #/reactions/487 and #/genes/241. Compare #/reactions/664 and #/reactions/665. | supports | AKP1 consumes the triphosphate and three waters, producing free dihydroneopterin, three orthophosphates and two protons. It names YDR481C, or PHO8. The two separate reactions give this balance only after adding hydrolysis of the released diphosphate. |
| fol2-double-mutant | PMID:41091082 https://pmc.ncbi.nlm.nih.gov/articles/PMC12687453/; Vashist et al., p. 1609, Figure 1B and Results directly below the panel. Tetrad methods on p. 1621. | supports | On medium containing folinic acid, W303 spores lacking FOL2 alone formed smaller colonies than wild type. Spores also lacking OPT1 showed no visible growth on day three. The authors report tiny colonies on day six. |
| fol2-tetrads | DOI:10.1042/BCJ20253359 https://pmc-oa-opendata.s3.amazonaws.com/PMC12687453.1/bcj-482-21-BCJ20253359-s001.docx; Supplementary Table S3, the W303 diploid row. Table S6, strains ABC6515 and ABC6516. | supports | The W303 cross yielded 32 tetrads. Six were parental ditypes, 20 were tetratypes and six were nonparental ditypes. The table counts genotype classes. The three examples in Figure 1B do not provide a quantitative estimate of colony size for all spores. |
| fol2-complement | PMID:41091082 https://pmc.ncbi.nlm.nih.gov/articles/PMC12687453/; Printed p. 1611, Figure 3C and preceding Results paragraph. Compare A and B. | supports | The BY4742 fol2 deletion strain carrying TEF-OPT1 grew better than the vector control on supplied folinic acid, methyltetrahydrofolate and folic acid. The authors could not measure folic acid uptake directly because of its low solubility. |
| fol2-intracellular | PMID:41091082 https://pmc.ncbi.nlm.nih.gov/articles/PMC12687453/; Printed p. 1611, Figure 3A and B, legend, Results on pp. 1610–1611 and Transport experiments on p. 1622. | context_only | In opt1 deletion cells given folinic acid, the five-minute peak area for intracellular folinic acid was about 40,000 cpm with TEF-OPT1 and 4,000 cpm with empty vector. These are estimates from the plotted means. This comparison used a different strain from the fol2 growth assay. |
| fol2-direction | BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json; BiGG iND750 JSON, #/reactions/665 and #/reactions/664, annotation/rhea, metabolites and lower_bound. | supports | Both reaction entries cross-reference both directions in Rhea. The signed coefficients and zero lower bounds select triphosphate hydrolysis as in RHEA:25303 and monophosphate hydrolysis as in RHEA:25308. The latter runs opposite to the master equation. |
| fol2-product | BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json; BiGG iMM904 JSON, #/reactions/397/metabolites and #/reactions/396/metabolites. Compare #/metabolites/412. | supports | The coefficient of dhpmp_c is +1 in DNTPPA and −1 in DNMPPA. The other phosphorus product of DNTPPA is ppi_c. DNMPPA releases pi_c. No coefficient here distinguishes one bifunctional phosphatase from two enzymes. |
| fol2-compartment | BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json; BiGG iND750 JSON, #/compartments/c, #/metabolites/417, 658 and 412 and #/reactions/665, 664 and 487. | supports | The model assigns the triphosphate, monophosphate and free dihydroneopterin to the cytosol. All participants in DNTPPA, DNMPPA and AKP1 use that compartment. The model assignments do not locate the hydrolytic activity measured in yeast extracts. |
| fol2-ions | DOI:10.1042/BCJ20253359 https://pmc-oa-opendata.s3.amazonaws.com/PMC12687453.1/bcj-482-21-BCJ20253359-s001.docx; Supplementary Table S4, metabolite rows and Q1/Q3 columns. | context_only | The table assigns distinct parent and product ions to folinic acid and methyltetrahydrofolate. It includes a folic acid transition. Listing that transition does not show uptake of folic acid in the cells used for Figure 3. |
| fol2-screen | DOI:10.1042/BCJ20253359 https://pmc-oa-opendata.s3.amazonaws.com/PMC12687453.1/bcj-482-21-BCJ20253359-s001.docx; Supplementary Table 1, data rows 27, 76 and 80. Table S6, ABC1530, ABC6349, ABC6363 and ABC1481. | context_only | The 80 rows list 79 distinct systematic identifiers. MMP1 occurs twice as YLL061W. Both entries correspond to parental strain ABC1530 and the two derived strains have different numbers. The sole OPT1 entry lists YJL212C. The rows cannot establish 80 distinct loci. |
| fol2-frequencies | DOI:10.1042/BCJ20253359 https://pmc-oa-opendata.s3.amazonaws.com/PMC12687453.1/bcj-482-21-BCJ20253359-s001.docx; Supplementary Table 2, both BY4741 rows. Compare Figure S1 caption and p. 1608 of the main article. | context_only | Among the colonies examined, 17 of 21 in wild type and none of 68 in the opt1 deletion showed folate auxotrophy. The wild-type fraction is about 81% from the counts. The table prints about 85%. The comparison scores a growth phenotype and leaves integration sites unverified. |
| fol2-alleles | DOI:10.1042/BCJ20253359 https://pmc-oa-opendata.s3.amazonaws.com/PMC12687453.1/bcj-482-21-BCJ20253359-s001.docx; Supplementary Table S6, ABC6480, ABC1481, ABC6515 and ABC6516. Table S8, first row and mutants beginning with pA179G. | context_only | The strain list separates the BY4742 fol2 deletion, the BY4741 YJL212C deletion and the W303 cross. The mutant plasmids specify a His-Hgt1-HA construct. The labels in Figure 3 do not resolve the tag on the tested TEF-OPT1 plasmid. |
| fol2-separate-assays | PMID:41091082 https://pmc.ncbi.nlm.nih.gov/articles/PMC12687453/; Figures 1B and 3A–C, substrate names and strain backgrounds. | context_only | Folinic acid supports a route around the FOL2 requirement. These assays do not measure uptake of dihydroneopterin, removal of phosphate from its triphosphate or the supply of endogenous substrate to Fol1. |
| fol1-transfer-entry | BiGG:DHNPTtm https://bigg.ucsd.edu/api/v2/universal/reactions/DHNPTtm; Universal reaction DHNPTtm, bigg_id, models_containing_reaction, metabolites and reaction_string. | supports | BiGG lists iND750 and iMM904 for S. cerevisiae S288C. The two terms are one dihydroneopterin in c and one in m with opposite signs. The equation contains neither a second solute nor an energy donor. |
| fol1-transfer-nd | BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json; iND750 JSON, reactions[646], compartments.c and compartments.m, metabolites[412] and [612]. | supports | DHNPTtm takes one dhnpt_c from the cytosol and gives one dhnpt_m in mitochondria in the written direction. Both have formula C9H13N5O4. Bounds of −999999 and 999999 allow reverse flow. The gene rule is empty. |
| fol1-transfer-mm | BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json; iMM904 JSON, reactions[367], compartments.c and compartments.m, metabolites[407] and [408]. | supports | The signed terms for DHNPTtm are −1 dhnpt_c and +1 dhnpt_m. Both are neutral with the same formula. The bounds extend from −999999 to 999999. The model leaves the gene rule empty. |
| fol1-transfer-species | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; SBML listOfSpecies, s_0343 and s_0344, compartment, fbc chemicalFormula and charge, and ChEBI links. See listOfCompartments, c and m. | supports | The cytoplasmic and mitochondrial species both map to 7,8-dihydroneopterin (CHEBI:17001), with formula C9H13N5O4 and charge zero. Phosphorylated forms have separate identifiers. |
| fol1-transfer-exchange | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; SBML r_1738, notes, annotation, reactant, product and flux bounds. See parameters FB1N1000 and FB5N1000. | supports | The reversible reaction links s_0343 to s_0344 at unit stoichiometry and cites BiGG DHNPTtm. The flux bounds are −1000 and 1000. The confidence level is 0 and the reaction lacks a gene product association. |
| fol1-transfer-method | PMID:39134886 https://pmc.ncbi.nlm.nih.gov/articles/PMC11450192/; Methods, Curation of transporter annotations. Discussion, paragraph beginning “From a mathematical perspective”. | context_only | The authors used TCDB, SGD, UniProt and KEGG for transporter curation. They explain why feasible model fluxes can differ from biological fluxes. The methods supply no substrate uptake measurement for DHNPTtm. |
| fol1-transfer-branch | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; SBML r_1744 and r_0348, notes, gene product associations and the species s_0346, s_0345 and s_0343. | supports | The model releases diphosphate from the triphosphate in r_1744. This reaction has confidence 0 and no gene rule. The monophosphate s_0345 supplies r_0348, which assigns YDL100C to release of phosphate and free s_0343 in c. |
| fol1-transfer-net | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; SBML r_0188, fbc gene product association and lists of reactants and products. Compare r_0348 and r_1738. | supports | The model assigns YDR481C to the conversion of s_0346 and three waters to s_0343, two protons and three phosphates in c. Its product enters the same modeled pool as the product of r_0348. |
| fol1-transfer-mono | BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json; iMM904 JSON, reactions[396], [367] and [366], metabolites and lower_bound. | supports | DNMPPA produces one dhnpt_c. The forward direction of DHNPTtm converts that pool to dhnpt_m, which DHNPAm consumes. The phosphatase and aldolase have zero lower bounds. Only the transport reaction in this sequence is reversible. |
| fol1-transfer-akp | BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json; iND750 JSON, reactions[487], [646] and [645], metabolites and gene_reaction_rule. | supports | AKP1 with gene rule YDR481C releases dhnpt_c. The forward direction of the unassigned DHNPTtm supplies dhnpt_m to DHNPAm with gene rule YNL256W. This route requires access to substrate on the cytosolic side. |
| fol1-transfer-balance | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; SBML listOfReactions, all species references to s_0343 and s_0344 in r_0188, r_0348, r_1738 and r_0347. | supports | The only sources of s_0343 outside the exchange are r_0188 and r_0348. The only other reaction using s_0344 is forward aldolase r_0347. At steady state the model therefore requires net import equal to the aldolase flux if that flux is positive. |
| fol1-transfer-ald | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; SBML r_0347, YNL256W, reactant s_0344 and products s_0148 and s_0777. Compare r_1738. | supports | The mitochondrial aldolase assigned to FOL1 uses free 7,8-dihydroneopterin and produces a hydroxymethylpterin and glycolaldehyde. Its only substrate is the mitochondrial species on the product side of the written transport equation. |
| fol1-transfer-kin | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; SBML r_0017 and r_0347, gene product YNL256W and metabolites s_0148, s_0437, s_0006 and s_0424. | supports | The model places the kinase in mitochondria with the aldolase. It takes s_0148 and ATP and produces the activated pterin, AMP and a proton. The model uses the 4-ol form of the intermediate (CHEBI:17083). |
| fol1-transfer-aldold | BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json; iND750 JSON, reactions[645] and [942], metabolites and gene_reaction_rule. | supports | The model assigns DHNPAm and HPPKm to YNL256W. Both use the mitochondrial pool 2ahhmp_m. DHNPAm also releases h_m. This proton term is specific to the model comparison. |
| fol1-transfer-kinold | BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json; iMM904 JSON, reactions[366] and [930], gene_reaction_rule and metabolites. | supports | DHNPAm produces 2ahhmp_m. HPPKm consumes this intermediate and atp_m and releases 2ahhmd_m, amp_m and h_m. Both reactions carry YNL256W. The common compartment is m. |
| fol1-transfer-synth | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; SBML r_0017, r_0351 and r_0350, lists of reactants and products and annotations on s_0006 and s_0148. | supports | The activated product s_0006 (CHEBI:57602) enters r_0351 with aminobenzoate, releasing diphosphate. The separate entry r_0350 uses unactivated s_0148 with aminobenzoate and releases water. All three reactions carry YNL256W. |
| fol1-transfer-later | PMID:15169867 https://pmc.ncbi.nlm.nih.gov/articles/PMC491839/; Discussion, paragraph beginning “What are the implications” on the localization of Fol1p. Compare Figure 1 and Table 3. | context_only | The authors speculate about movement of dihydropteroate or folate derivatives after the Fol1 reactions. Their proposal concerns downstream compounds. The extract activities do not measure mitochondrial uptake of the free aldolase substrate. |
| fol1-transfer-release | yeast912 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.1.2/model/yeast-GEM.xml; Yeast-GEM v9.1.2 SBML, R_r_0017, 0188, 0347, 0348, 0350, 0351, 0524, 1738 and 1744. Compare the same nine reactions in v9.0.2. | context_only | The two releases agree on all nine sets of signed species, flux bounds, reversibility and gene rules after accounting for SBML identifier prefixes. R_r_1738 still has confidence 0 and no gene assignment. The releases share model history. |
| pterin-route-pool | PMID:14576278 https://pmc.ncbi.nlm.nih.gov/articles/PMC263752/; PMC263752, Results on Figure 1C and the combined list in Table 1. | context_only | The authors combined several separation methods, including analyses of material released with salt or trypsin. Their list of 750 proteins does not specify the contributing fractions for each identification. |
| pterin-route-sickrow | DOI:10.1073/pnas.2135385100 https://sgd-prod-upload.s3.amazonaws.com:443/S000251698/14576278.zip; Supplementary Table 1, row 167 counting the header. Compare row 647. | supports | YNL256w (FOL1) has 17.6% sequence coverage and a predicted mass of 97,675 Da. The mention of FOL2 in the description at row 647 concerns the region next to YGR266w. It is not an identification of Fol2. |
| pterin-route-lc | PMID:16823961 https://sgd-prod-upload.s3.amazonaws.com:443/S000253824/16823961.zip; Tables 2, 5 and 6, PDF pp. 28, 44, 47 and 64. The column headers on p. 44 apply to the continuation on p. 47. | supports | YNL256w appears in the last column of Table 5, for proteins identified only by two-dimensional liquid chromatography. The tables list 93,119 Da and two predicted transmembrane domains. They do not establish membrane insertion or the position of active sites. |
| pterin-route-cross | PMID:16407407 https://sgd-prod-upload.s3.amazonaws.com:443/S000253292/16407407.zip; Table3.pdf, headings on p. 1 and YNL256w on p. 13. | context_only | The YNL256w row marks the earlier Sickmann survey. The outer membrane column is blank. This comparison supplies no additional detection of Fol1 in the outer membrane. |
| pterin-route-sequence | UniProtKB:P53848 https://rest.uniprot.org/uniprotkb/P53848.json; Reviewed Fol1 entry, sequence.length, sequence.molWeight and sequence.value. Compare the X96722.1 translation CAA65488.1. | context_only | The present 824-residue sequence has a calculated mass of 93,120 Da. The last 824 residues of the historical 864-residue translation match it exactly. The mass columns in the two proteomic lists cannot determine which amino terminus was present. |
| pterin-route-strain | PMID:31323700 https://doi.org/10.1111/febs.15007; Table 2 on p. 339, RJY5323. Figure 5A and B, p. 334, lane 3. Methods on chromosomal tagging. | supports | RJY5323 carries FOL2 tagged at the C terminus with mCherry and the GFP-Sec63 plasmid pJK59. The immunoblot shows an anti-mCherry band in the Fol2 lane. The images concern this fusion. |
| pterin-route-image | PMID:31323700 https://doi.org/10.1111/febs.15007; Results on p. 333, Figure 5D on p. 334 and discussion on p. 337. | supports | Fluorescence from Fol2-mCherry was enriched in the nucleus. The authors also detected a weaker cytoplasmic signal. GFP-Sec63 outlines the nuclear envelope and labels the continuous endoplasmic reticulum. |
| pterin-route-proximity | PMID:31323700 https://doi.org/10.1111/febs.15007; Figures 3 and 4, Table 2 strains RJY5156, RJY5157 and RJY5158, and discussion of the matrix cutoff. | context_only | Separate experiments used a matrix reporter or an APEX2 fusion to histone Htb1. Cytosolic labeling served as a comparison. The matrix filter missed seven positive controls. Proximity to the histone reporter does not demonstrate chromatin binding. |
| pterin-route-frac2 | DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip; Table S1, proteins_R11R12R13R14, row 1580, columns A–I. Table S2, proteinGroups_R16_APEX_mito, row 254, columns A–F and AC. | context_only | The Fol2 group P51601 has six Htb1 and seven cytosolic peptides in R11 and R12. R13 and R14 list zero. The separate R16 group has six peptides and fails the matrix cutoff. These counts do not measure the relative sizes of the pools. |
| pterin-route-nuc2 | DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip; Table S2, proteinGroups_R18_APEX_chrom, row 2, columns A–J and Z. | context_only | The FOL2 group P51601 passed the chromatin filter with log₂ heavy to light and heavy to medium ratios of 5.802 and 2.321. The table classifies it as a positive control. This is a proximity measurement with a different reporter from Fol2-mCherry. |
| pterin-route-frac1 | DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip; Table S1, proteins_R11R12R13R14, row 1730, columns A–I and L–O. Table S2, proteinGroups_R16_APEX_mito, 1,444 data rows. | context_only | The FOL1 group P53848 has two peptides with 2.9% coverage in the cytosolic R12 sample and zero in R11, R13 and R14. No R16 group lists P53848. These differences limit the comparison between the cytosol and matrix. |
| pterin-route-nuc1 | DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip; Table S2, proteinGroups_R18_APEX_chrom, row 366, columns A–D and Z. Compare row 2. | context_only | The Fol1 group repeats P53848 three times and falls below the histone proximity cutoff. The Fol2 group passes. The Fol1 result does not exclude a nuclear pool. |
| pterin-route-pho | DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip; Table S1, proteins_R11R12R13R14, row 242, columns A–I. Table S2, proteinGroups_R18_APEX_chrom, row 1407, columns A–J and Z. | context_only | Pho8 (P11491) has one peptide in R11 and three in R12. Its R18 group lacks numeric ratios. The presence of Pho8 and Fol2 in the same labeling lists does not show that Fol2 product reaches the active site of Pho8. |
| pterin-route-ind | BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json; BiGG JSON, reactions[645], [653], [785] and [942] (zero-based). Inspect all occurrences of 2ahhmp_m and 2ahhmd_m. | supports | DHNPAm supplies 2ahhmp_m to either HPPKm or DHPSm. HPPKm uses ATP to make 2ahhmd_m. Only FOLD3m consumes that diphosphate. DHPSm combines the unactivated intermediate with 4abz_m and releases water. All four reactions have the YNL256W gene rule. |
| pterin-route-imm | BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json; BiGG JSON, reactions[366], [377], [930] and [978] (zero-based), bounds and coefficients. | supports | The four YNL256W reactions run forward in the model. DHPSm and FOLD3m both consume 4abz_m and produce dhpt_m. DHPSm takes the free product of DHNPAm, whereas FOLD3m takes the diphosphate from HPPKm and releases ppi_m. |
| pterin-route-net | BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json; Sum HPPKm and FOLD3m, then subtract DHPSm. Compare coefficients, formulas and charges in the mitochondrial compartment. | supports | Cancellation leaves ATP plus water on the input side and AMP, diphosphate and a proton on the output side. The difference conserves atoms and charge. This comparison describes the extra ATP cost of the activated route in the model. |
| pterin-route-steady | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; Yeast9 SBML, all reactant and product lists containing s_0148 or s_0006. See r_0347, r_0017, r_0350 and r_0351. | supports | At steady state the sole source and sink of s_0006 require equal flux through r_0017 and r_0351. Product s_0148 from r_0347 can instead feed r_0350. This equation omits activation. All four reactions have the same YNL256W gene association. |
| pterin-route-ucsd | UCSD iND750 reaction table https://systemsbiology.ucsd.edu/sites/systemsbiology.ucsd.edu/files/Attachments/Images/InSilicoOrganisms/yeast/iND750_network.pdf; Indexed table, Folate Metabolism and Transport, Mitochondrial. Selected rows in local reading. | context_only | The indexed DNTPPA and DHNPTtm rows lack an ORF. DNMPPA lists YDL100C and AKP1 lists YDR481C. The indexed kinase row repeats the free substrate code. I used the explicit BiGG JSON pools for stoichiometry. The digest covers selected indexed fields, not the original PDF. |
| pterin-route-coupled | PMID:17134675 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A17134675+AND+SRC%3AMED&amp;format=json&amp;resultType=core; Europe PMC core record, author abstract. | context_only | The assay follows a reduction downstream of the synthase. The abstract does not specify a yeast construct or distinguish direct use of the free intermediate from use of the diphosphate. I did not use it as yeast-specific support. |
| fol1-matrix-split | PMID:41400464 https://pmc-oa-opendata.s3.amazonaws.com/PMC12707816.1/PMC12707816.1.xml; Introduction, final paragraph, and Results, construction of the diploid BiG Mito-Split library, Figure 1. | supports | The nuclear gene encoded a C-terminal 3×GFP11 fusion. The GFP1–10 fragment was encoded in mitochondrial DNA and made in the matrix. A fluorescent signal requires the tagged end to reach that fragment and avoids complementation in the cytosol before import. |
| fol1-matrix-control | PMID:41400464 https://pmc-oa-opendata.s3.amazonaws.com/PMC12707816.1/PMC12707816.1.xml; Results, Figure 2, and Methods, secondary imaging and quantification of 543 selected strains, 123 controls and 102 additional strains. | supports | The authors identified mitochondrial objects with mCherry, measured GFP within them and standardized the median signal against nonfluorescent controls. They classed scores above five standard deviations as confident. A score does not measure the fraction of an enzyme in the matrix. |
| fol1-matrix-well | DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx; Supplementary file 1, Data, A166:R166, columns H–M in header order. See Legend, rows 9–19. | supports | YNL256W (FOL1), plate 1 well F09, scored 13.69 in glucose log phase, 12.52 in stationary phase, 5.53 in phosphate depletion, 7.17 with DTT, 10.01 during nitrogen starvation and 7.45 on oleate. The row records six scores above five and an OBSERVED call. |
| fol1-matrix-limits | PMID:41400464 https://pmc-oa-opendata.s3.amazonaws.com/PMC12707816.1/PMC12707816.1.xml; Results, Figure 5B and comparison of 23 inner membrane proteins, and Discussion, paragraph on translocation intermediates. | supports | The screen detected seven inner membrane proteins whose C termini were expected to face the intermembrane space. The authors consider transient access during sorting. A positive signal need not identify the final orientation of the protein. |
| fol1-matrix-predict | DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx; Supplementary file 1, Data, AB166:AE166, and Legend, rows 29–32. | supports | The highest predicted mitochondrial targeting score for Fol1 was 0.688 at the annotated start and 0.9569 at a start 40 codons upstream. These are sequence predictions. The fluorescence measurement does not distinguish start sites. |
| fol1-matrix-regions | UniProtKB:P53848 https://rest.uniprot.org/uniprotkb/P53848.json; Reviewed P53848, sequence length and Region features DHNA 1, DHNA 2, HPPK and DHPS. | supports | The 824-residue reference assigns residues 22–144 and 147–284 to aldolase regions, 295–466 to kinase and 506–824 to synthase. A C-terminal tag follows the synthase region. The aldolase and kinase are farther from the tag. |
| fol1-matrix-starts | PMID:32710835 https://compbio.mit.edu/publications/Eisenberg_CellSystems_20.pdf; Figure 6H–I and Results on FOL1, p. 154. STAR Methods, yeast strains and GFP constructs. | supports | In SK1 yeast the authors identified an upstream in-frame GUG, the annotated AUG and a second AUG at Met20. Initiation profiles varied by condition. The Fol1-GFP blot did not separate the three products by size. |
| fol1-matrix-length | DOI:10.1016/j.cels.2020.06.011 https://sgd-prod-upload.s3.amazonaws.com:443/S000276938/32710835.zip; Tables S2 and S4, mmc3.xlsx row 5353 and mmc5.xlsx row 191, Sheet1. Compare columns A–K and M–S in Table S4. | supports | The annotated YNL256W call encodes 824 residues. Table S4 lists a GTG extension with 840 residues in total and 16 before the annotated start. The extension score is 0.664. The table also records evidence for translation at the annotated AUG. |
| fol1-matrix-bands | PMID:32710835 https://compbio.mit.edu/publications/Eisenberg_CellSystems_20.pdf; Figure 6E–I, p. 154. Compare Fol1-GFP, α-tubulin and the transcript panel. | supports | Fol1-GFP was detectable with an upstream stop and either M1A or M20A, leaving the other AUG available. With both AUGs changed and no upstream stop, the protein and transcript signals fell. Loss of UPF1 partially restored both. These measurements concern expression. |
| fol1-matrix-repeat | DOI:10.1016/j.cels.2020.06.011 https://sgd-prod-upload.s3.amazonaws.com:443/S000276938/32710835.zip; Supplementary Figure S5E–F, mmc1.pdf pp. 7–8, and Table S5, mmc6.xlsx rows 27, 30, 34–36 and 39–41. | supports | Table S5 lists the TRP1-integrated Fol1 reporters. In the replicate blot, ustop-M1A gave a weaker GFP band than ustop-M20A. The double mutant gave a clearer band with UPF1 deleted. The blot cannot quantify the relative amounts of native isoforms. |
| fol1-matrix-peptide | PMID:32710835 https://compbio.mit.edu/publications/Eisenberg_CellSystems_20.pdf; Figure 4A, p. 151, FOL1 row and caption. STAR Methods, analysis of meiotic mass spectrometry data, p. e5. | supports | Reanalysis of meiotic mass spectra assigned VIASSLINK to positions 1–9 of the Fol1 extension. The search used Trypsin/P and included predicted protein extensions. The peptide provides evidence for sequence upstream of the annotated start. It does not locate that protein within the cell. |
| fol1-matrix-older | NCBIProtein:CAA65488.1 https://www.ebi.ac.uk/ena/browser/view/X96722.1; ENA X96722.1, chromosome XIV, CDS 9626..12220 and translation CAA65488.1, residues 24–41 and 60. Coordinates are one-based. | supports | The historical CDS starts at ATG 9626. GTG 9698 is 16 codons before ATG 9746, which corresponds to current Met1. ATG 9803 corresponds to Met20. The peptide VIASSLINK also occurs at positions 25–33 of the historical translation, immediately after Lys24. The peptide alone cannot distinguish these upstream starts. |
| fol1-matrix-images | biad-fol1 https://www.ebi.ac.uk/biostudies/api/v1/studies/S-BIAD2409/files?search=YNL256W&amp;offset=0&amp;limit=200; BioImage Archive S-BIAD2409, file manifest for YNL256W, plate 1, well F9, number 129. | context_only | All 84 entries refer to FOL1. The manifest lists GFP, mCherry and transmitted light at 28 positions across the six conditions. I checked the well assignment and used the published measurements. |
| fol1-matrix-roster | DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip; Table S8, S. cerevisiae Data, YNL256W row 2860, columns G–J. Compare the split GFP workbook, Data S166. | context_only | G, I and J are empty. The 12.363133 in H belongs to a separate assay. The NOT FOUND entry in the comparison column of the split GFP workbook cannot be interpreted as a measured negative. |
| fol1-matrix-archive | tis-archive https://www.yeastgenome.org/backend/reference/32710835; SGD S000276938, supplement metadata for PMID 32710835. | context_only | The SGD entry identifies the 7,984,166-byte supplement archive for this article. The individual tables and replicate figure belong to the same study. |
| fol1-matrix-methods | tis-xml https://pmc-oa-opendata.s3.amazonaws.com/PMC7508262.1/PMC7508262.1.xml; PMC7508262, STAR Methods, strain background and peptide identification. | context_only | The reporters were studied in SK1. The MaxQuant 1.6.0.16 search used Trypsin/P, 1% peptide and protein false discovery rates and a 2014_09 S288C database supplemented with predicted sequences. |
| get3-pterin-gene | Entrez:851458 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&amp;id=851458&amp;rettype=xml; Entrezgene_track-info, Entrezgene_source, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_syn, SGD Dbtag and the nested RefSeq Gene-commentary accessions and versions. | supports | Gene 851458 in S288C (taxon 559292) is GET3, alias ARR4, locus YDL100C and SGD S000002258. The transcript NM_001180159.1 links to NP_010183.1. Several Swiss-Prot identifiers appear in the record. |
| get3-pterin-product | UniProtKB:Q12154 https://rest.uniprot.org/uniprotkb/Q12154.json; Reviewed entry 212, #/genes/0, #/organism/taxonId, #/sequence/length and #/uniProtKBCrossReferences at indices 5, 42 and 45. | supports | The 354-residue S288C entry Q12154 names GET3, ARR4 and YDL100C. It links GeneID 851458 and SGD S000002258 to the same RefSeq pair, NP_010183.1 and NM_001180159.1. |
| get3-pterin-ind | BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json; #/genes/239, #/reactions/664 and 665, #/metabolites/658 and #/reactions/487. | supports | YDL100C maps to GET3 and GeneID 851458. The model assigns it to DNMPPA, which consumes dhpmp_c and water and releases dhnpt_c and phosphate. The substrate links to CHEBI:58762. DNTPPA lacks a gene rule. AKP1 has a different rule, YDR481C. |
| get3-pterin-imm | BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json; #/genes/126, #/reactions/396 and 397, #/metabolites/412 and #/reactions/73. | supports | DNMPPA assigns YDL100C to the same forward reaction with the same four cytosolic metabolites. The substrate has charge −2. The reaction links to Rhea 25306 through 25309. The gene rule concerns only the monophosphate step. |
| get3-pterin-yeast | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; Yeast9 v9.0.2 SBML, r_0348 and r_1744, notes, reactants, products and fbc gene product associations. | supports | The model assigns YDL100C to r_0348 with confidence level 2. Its reactants are s_0345 and water. The preceding r_1744 produces s_0345, has confidence level 0 and lacks a gene rule. These levels describe model annotations. |
| get3-pterin-ester | RHEA:25306 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142 RDF, master 25306, directional reaction 25308, status and equation. Compare the participant with compound 5512. | supports | Direction 25308 consumes water and 7,8-dihydroneopterin 3′-phosphate and releases dihydroneopterin and phosphate. Cleavage of this ester differs from removal of the terminal phosphate of ATP. |
| get3-pterin-atp | PMID:23610396 https://pmc.ncbi.nlm.nih.gov/articles/PMC3651441/; PMC3651441, ATPase Assays, Figures 2 and 5 and the Get3/Sbh1 kinetic comparisons. | context_only | The ATPase assay used ATP labeled on the terminal phosphate. The investigators separated products by thin-layer chromatography and quantified the radiolabel by autoradiography. The comparisons of yeast Get3 with and without Sbh1 did not test the pterin ester. |
| get3-pterin-redox | PMID:25242142 https://pubmed.ncbi.nlm.nih.gov/25242142/; Figure 2A and 2C, page 119, and Experimental Procedures, ATPase activity. | context_only | The coupled assay measured ATPase activity. Relative to reduced Get3, the oxidized preparation retained less than 10% activity. After treatment with DTT, zinc and MgATP the bar reached about 60%. These are estimates from the figure and concern ATP alone. |
| get3-pterin-pool | DOI:10.1038/s41467-025-66946-8 https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM4_ESM.xlsx; Supplementary Data 1, sheet A row 3641, A–C and sheet B row 4047, A–G and M. | supports | Q12154 is GET3, YDL100C. The mean cytosolic fraction was 0.6683 with a standard deviation of 0.0157 across six maps. The mean noncytosolic fraction was 0.3317. The reference annotation was ambiguous. |
| get3-pterin-classifier | DOI:10.1038/s41467-025-66946-8 https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM4_ESM.xlsx; Supplementary Data 1, sheet C row 595 and sheet F row 54, A–F. | supports | Both tables list Q12154 with an ER assignment in the very high confidence category. Sheet F repeats the prediction. The two entries describe one analysis. |
| get3-pterin-methods | PMID:41330938 https://pubmed.ncbi.nlm.nih.gov/41330938/; Results on steady-state maps and Figure 1. Methods on yeast strains, cytosolic pool analysis and compartment classification. | supports | The six unperturbed maps came from three pairs of measurements in W303-derived yeast. The pool estimate includes the final supernatant. The classifier compares six organelle fractions and excludes that supernatant. A high ER score can therefore coexist with substantial cytosolic recovery. |
| get3-pterin-image | PMID:25242142 https://pubmed.ncbi.nlm.nih.gov/25242142/; Figure 6A, page 124, upper row of the get3 deletion panel and corresponding Results. | supports | Wild-type GFP-tagged Get3 showed diffuse cytosolic fluorescence in the 30 °C control. Foci appeared after four hours at 37 °C with 1 mM copper sulfate. Temperature and copper exposure changed together. |
| get3-pterin-control | PMID:25242142 https://pubmed.ncbi.nlm.nih.gov/25242142/; Figure 6B, page 124, upper row of the get1 get2 get3 deletion panel. Compare Figure 6A and the surrounding Results. | context_only | In the strain also lacking Get1 and Get2, the wild-type reporter showed foci even in the control. The paper uses both GFP-Get3 and Get3-GFP in the text. The images do not establish an exact fusion junction or catalytic activity. |
| ipp1-pterin-identity | UniProtKB:P00817 https://rest.uniprot.org/uniprotkb/P00817.json; Entry 237, genes[0], organism, sequence and uniProtKBCrossReferences indices 5, 38 and 41. | supports | The 287-residue S288C protein P00817 corresponds to IPP1, YBR011C, SGD S000000215 and GeneID 852296. The entry links RefSeq NP_009565.1. PPA1 is an alias of IPP1. |
| ipp1-pterin-reaction | UniProtKB:P00817 https://rest.uniprot.org/uniprotkb/P00817.json; Entry 237, comments[0], reaction and reactionCrossReferences. | supports | The reviewed entry assigns EC 3.6.1.1 and Rhea 24576 to Ipp1. One diphosphate and water give two phosphates and one hydron in the displayed orientation. |
| ipp1-pterin-metal | UniProtKB:P00817 https://rest.uniprot.org/uniprotkb/P00817.json; Entry 237, comments[1].cofactors[0] and comments[4].subcellularLocations. | supports | The entry lists magnesium, CHEBI:18420, with the similarity code ECO:0000250. It places Ipp1 in the cytoplasm. The cofactor annotation does not determine the number of bound ions. |
| ipp1-pterin-rhs | RHEA:24577 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142, 24577 products, side 24576_R, contains2 and contains1, compounds 5518 and 3249. | supports | The directed hydrolysis produces two hydrogenphosphates (CHEBI:43474) and one hydron (CHEBI:15378). These coefficients refer to the specified ionic forms. |
| ipp1-pterin-lhs | RHEA:24577 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142, 24576 directionalReaction 24577, substrates 24576_L, contains1, compounds 2106 and 1283. | supports | The substrate side contains one diphosphate(3−), CHEBI:33019, and one water, CHEBI:15377. The hydrolysis consumes free diphosphate without a pterin moiety. |
| ipp1-pterin-control | PMID:23479727 https://pubmed.ncbi.nlm.nih.gov/23479727/; Experimental Procedures, p. 13083, strains and Cell Extracts and Enzymatic Assays. | supports | YPC3 derives from W303-1a and has a galactose-regulated IPP1 promoter. The authors measured phosphate release from inorganic diphosphate and subtracted the activity remaining with fluoride. The subtracted fraction was below 5% in controls. |
| ipp1-pterin-depletion | PMID:23479727 https://pubmed.ncbi.nlm.nih.gov/23479727/; Results on Ipp1 depletion, p. 13084 and Figure 1A–B on p. 13085. | supports | After transfer from galactose to glucose, Ipp1 immunoreactivity and diphosphate hydrolysis fell. Both glucose series in panel B still show activity above zero at six hours despite the text describing loss of detectable activity by then. |
| ipp1-pterin-pools | PMID:23479727 https://pubmed.ncbi.nlm.nih.gov/23479727/; Quantitation of Metabolites and Results, p. 13084, 24 hour measurements. | supports | The reported diphosphate contents in YPC3 were 0.31, 0.31, 0.21 and 0.02 nmol per million cells in standard glucose, restricted glucose, glycerol and galactose respectively. The measurements combine diphosphate from multiple sources. |
| ipp1-pterin-form | PMID:1317797 https://pubmed.ncbi.nlm.nih.gov/1317797/; Experimental Procedures on p. 463 and Initial rates of pyrophosphate hydrolysis on p. 465. | supports | Baykov and Shestakov purified the enzyme from baker’s yeast and monitored hydrolysis of magnesium pyrophosphate photometrically. This preparation followed Michaelis–Menten kinetics. They distinguish a second form with different kinetics. |
| ipp1-pterin-rates | PMID:1317797 https://pubmed.ncbi.nlm.nih.gov/1317797/; Figure 3 and Table 1, p. 465, free magnesium and apparent catalytic constant columns. | supports | At 0.05, 0.5 and 50 mM free magnesium the reported apparent catalytic constants were 354 ± 32, 349 ± 14 and 205 ± 5 per second. The table places predictions from the kinetic scheme in parentheses. |
| ipp1-pterin-reverse | PMID:1317797 https://pubmed.ncbi.nlm.nih.gov/1317797/; Figures 1 and 2 on p. 464 and Figure 7 on p. 466. | context_only | The authors also measured formation of diphosphate from phosphate. They fitted parallel routes involving three or four magnesium ions. The model does not specify an invariant magnesium count for the cellular enzyme. |
| ipp1-pterin-specificity | PMID:14898026 https://pubmed.ncbi.nlm.nih.gov/14898026/; The Enzymatic Properties of Crystalline Pyrophosphatase, p. 435, section 1. | supports | With magnesium the crystalline baker’s yeast preparation hydrolyzed sodium or potassium pyrophosphate to orthophosphate. The authors reported no hydrolysis of ADP, ATP or thiamine diphosphate under the conditions examined. |
| ipp1-pterin-short | PMID:14898026 https://pubmed.ncbi.nlm.nih.gov/14898026/; Page 435, specificity, last paragraph. | context_only | After one or two crystallizations, the specific activity on the inorganic polyphosphates tested was below 1% of that on pyrophosphate. It declined with recrystallization. Kunitz attributed this activity to contamination. |
| ipp1-pterin-oxygen | PMID:6143570 https://pubmed.ncbi.nlm.nih.gov/6143570/; Indexed abstract, single turnover of inorganic pyrophosphate in oxygen-18 water. | supports | Each mole of diphosphate hydrolyzed gave one mole of phosphate containing one oxygen-18 and one mole containing only oxygen-16. This places one oxygen from water in one of the two phosphate products. |
| ipp1-pterin-thiol | PMID:6143570 https://pubmed.ncbi.nlm.nih.gov/6143570/; Indexed abstract, stereochemical experiment and interpretation. | context_only | Inversion was observed with labeled ATPγS. The authors combined this result with the separate diphosphate experiment to argue for direct transfer to water. Only the latter experiment used inorganic diphosphate. |
| ipp1-pterin-order | PMID:11279052 https://pubmed.ncbi.nlm.nih.gov/11279052/; Indexed abstract, phosphate and water oxygen exchange and interpretation. | supports | The authors followed five isotope forms of phosphate during oxygen exchange. They infer that water attacks the phosphorus at subsite P2 and that the phosphate containing the incoming oxygen leaves second. |
| ipp1-pterin-specific | PMID:12169093 https://pubmed.ncbi.nlm.nih.gov/12169093/; Indexed abstract, comparison of ATP and tripolyphosphate hydrolysis and yeast ATP binding. | context_only | The study compared magnesium, manganese, zinc and cobalt. The S. cerevisiae enzyme had low affinity for ATP with magnesium. The authors relate activity on bulkier substrates to binding of the terminal phosphate at subsite P2. |
| ipp1-pterin-local | DOI:10.1038/s41467-025-66946-8 https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM4_ESM.xlsx; Supplementary Data 1, sheet A row 47, sheet B rows 48 and 869, columns A–G and M, and sheet C row 191. | supports | P00817 is IPP1, YBR011C. Across six maps the mean cytosolic fractions of Ipp1 and Ppa2 were 0.9376 and 0 respectively. The standard deviation for Ipp1 was 0.0025. The classifier assigned Ipp1 to the cytosol. |
| ipp1-pterin-method | PMID:41330938 https://pubmed.ncbi.nlm.nih.gov/41330938/; Steady-state maps, Figure 1a and Methods on strain and cytosolic pools. | context_only | In the W303-derived SSY122 strain the authors separated six sedimenting fractions and a supernatant. The six steady-state maps comprise three biological pairs. Recovery of protein in a fraction does not locate the hydrolysis of a particular substrate molecule. |
| ipp1-pterin-ind | BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json; Zero-based reactions 487, 664, 665, 1089 and 1090 and gene 558. | supports | DNTPPA releases ppi_c and dhpmp_c. DNMPPA consumes dhpmp_c. PPA, assigned to YBR011C (IPP1), consumes ppi_c and water and releases two pi_c and one h_c. Adding these three reactions reproduces AKP1 exactly. PPAm uses mitochondrial metabolites. |
| ipp1-pterin-indpool | BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json; All reactions containing ppi_c or dhpmp_c, including ORPT at zero-based index 323. | supports | Only DNTPPA and DNMPPA contain dhpmp_c. In contrast, 71 reactions contain ppi_c. Both PPA and the displayed orientation of reversible ORPT consume this diphosphate. An entry in this pool does not establish a unique source or sink. |
| ipp1-pterin-imm | BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json; Zero-based reactions 73, 396, 397, 1319 and 1320 and gene 648. | supports | DNTPPA releases ppi_c and dhpmp_c. DNMPPA consumes dhpmp_c. PPA, assigned to YBR011C (IPP1), consumes ppi_c and water and releases two pi_c and one h_c. Adding these three reactions reproduces AKP1 exactly. PPAm uses mitochondrial metabolites. |
| ipp1-pterin-immpool | BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json; All reactions containing ppi_c or dhpmp_c, including ORPT at zero-based index 1243. | supports | Only DNTPPA and DNMPPA contain dhpmp_c. In contrast, 73 reactions contain ppi_c. Both PPA and the displayed orientation of reversible ORPT consume this diphosphate. An entry in this pool does not establish a unique source or sink. |
| ipp1-pterin-gem | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; Yeast-GEM v9.0.2 SBML, r_0188, r_0348, r_0568 and r_1744, species references and gene associations. | supports | The sum of r_1744, r_0348 and r_0568 equals r_0188. The first row lacks a gene. The next two name YDL100C and YBR011C. Only the net row names YDR481C. All four use the cytoplasmic compartment. |
| ipp1-pterin-movement | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; Yeast-GEM v9.0.2 SBML, r_0568, r_0569 and r_2032, bounds, notes and gene associations. | context_only | The model distinguishes YBR011C acting on s_0633 from YMR267W acting on mitochondrial s_0636. Both hydrolyses have confidence 3. Reversible diphosphate transport between those pools has confidence 0 and lacks a gene assignment. |
| ipp1-pterin-fit | PMID:1317797 https://pubmed.ncbi.nlm.nih.gov/1317797/; Page 465, Table 1, ten magnesium levels and Figure 3. | context_only | The ten rows account for 108 rate measurements. At 0.05 and 50 mM free magnesium the values in parentheses, 367 and 206 per second, come from the fitted scheme. The estimates from individual curves were 354 and 205 per second. |
| ipp1-pterin-ratio | PMID:23479727 https://pubmed.ncbi.nlm.nih.gov/23479727/; Results, p. 13084, YPC3 diphosphate after 24 hours. | context_only | Dividing the rounded means by the galactose mean gives about 15.5 times as much diphosphate in either glucose condition and 10.5 times as much in glycerol. These ratios describe the whole cellular pool. Growth conditions also differ. |
| ipp1-pterin-affinity | PMID:11279052 https://pubmed.ncbi.nlm.nih.gov/11279052/; Indexed abstract, P1 and P2 substitutions and assay readout. | context_only | With manganese or cobalt the P2 substitutions Y93F and K56R reduced apparent phosphate affinity more than R78K and K193R at P1. The authors inferred binding from inhibition of ATP hydrolysis at a concentration below the ATP Michaelis constant. |
| ipp1-pterin-pool902 | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; SBML v9.0.2, all reactions with species s_0633 and s_0345. | context_only | The model contains 85 reactions involving cytosolic diphosphate and only two involving the pterin monophosphate. The latter must have equal flux at steady state. Diphosphate balance alone imposes no such equality between the pterin cleavage and Ipp1. |
| ipp1-pterin-pool912 | yeast912 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.1.2/model/yeast-GEM.xml; Yeast-GEM v9.1.2 SBML, R_r_1744, R_r_0348, R_r_0568 and R_r_0188, all occurrences of s_0633. | context_only | The later version retains the four equations and gene rules. The number of reactions involving cytosolic diphosphate falls to 81. Within the bounds, replacing a unit of the net reaction with one of each component reaction conserves the balance of every species. |
| pho8-ap3-apm3 | UniProtKB:P38153 https://rest.uniprot.org/uniprotkb/P38153.json; UniProtKB P38153, #/organism/taxonId, #/genes/0 and #/uniProtKBCrossReferences/26. | supports | The reviewed S288C entry identifies APM3 at YBR288C as P38153 and links it to SGD S000000492. This identifies the reference protein without assigning its exact sequence to other strains. |
| pho8-ap3-aps3 | UniProtKB:P47064 https://rest.uniprot.org/uniprotkb/P47064.json; UniProtKB P47064, #/organism/taxonId, #/genes/0 and #/uniProtKBCrossReferences/23. | supports | The reviewed S288C entry identifies APS3 at YJL024C as P47064 and links it to SGD S000003561. This identifies the reference protein without assigning its exact sequence to other strains. |
| pho8-ap3-vps45 | UniProtKB:P38932 https://rest.uniprot.org/uniprotkb/P38932.json; UniProtKB P38932, #/organism/taxonId, #/genes/0 and #/uniProtKBCrossReferences/21. | supports | The reviewed S288C entry identifies VPS45 at YGL095C as P38932 and links it to SGD S000003063. This identifies the reference protein without assigning its exact sequence to other strains. |
| pho8-ap3-pair | PMID:9412470 https://pmc.ncbi.nlm.nih.gov/articles/PMC2132655/; Table I, Plasmids and Figures 3A, 4 and 5. | supports | SL1652 and SL1653 each carry the APM3 deletion. In Figures 3A and 4 the control is SL1652 with the centromeric APM3 plasmid pDS24. The microscopy in Figure 5 uses SL1653 with and without that plasmid. |
| pho8-ap3-chase | PMID:9412470 https://pmc.ncbi.nlm.nih.gov/articles/PMC2132655/; Figure 3A and Results, transport and processing of alkaline phosphatase. | supports | The authors report a precursor processing half-time of about 6 minutes in the complemented control and about 45 minutes in cells lacking Apm3. The latter estimate averages five experiments. A smaller band near 66 kDa predominated in the mutant after 120 minutes. |
| pho8-ap3-steady | PMID:9412470 https://pmc.ncbi.nlm.nih.gov/articles/PMC2132655/; Figure 3B and Table I, steady-state blot. | supports | The pho8 deletion lane lacks the bands. Precursor accumulated in each of the four AP-3 subunit deletion strains, including SL1652 and the aps3 mutant LRB739. Mature and smaller forms remained detectable. The separate apm3 pep4 prb1 lane shows only precursor. |
| pho8-ap3-fraction | PMID:9412470 https://pmc.ncbi.nlm.nih.gov/articles/PMC2132655/; Figure 4 and Results, fractionation of alkaline phosphatase. | supports | In the apm3 mutant, the precursor sedimented at 100,000 × g and the mature form mainly at 13,000 × g. The smaller form, labeled *ALP, remained in the 100,000 × g supernatant. These are fractions of lysed cells. |
| pho8-ap3-rim | PMID:9412470 https://pmc.ncbi.nlm.nih.gov/articles/PMC2132655/; Figure 5, paired alkaline phosphatase and vacuolar ATPase images. | supports | Pho8 staining followed the vacuolar ATPase at the vacuole rim in complemented SL1653. Without Apm3 most Pho8 staining appeared in small puncta. The ATPase still outlined the vacuole. The antibody images do not resolve the individual bands. |
| pho8-ap3-condition | PMID:9412470 https://pmc.ncbi.nlm.nih.gov/articles/PMC2132655/; Table I and Figure 7B, strain pair and temperature shift. | supports | SL1904 lacks APM3. SL2956 also carries the temperature-sensitive vps45-13 allele. The authors shifted both cultures to 37 °C before labeling. They report similar processing at 25 °C in the text without showing that control. |
| pho8-ap3-delay | PMID:9412470 https://pmc.ncbi.nlm.nih.gov/articles/PMC2132655/; Figure 7B and Results, partial rerouting through the Vps pathway. | supports | At 37 °C precursor persisted longer in the double mutant. The smaller band appeared later but remained detectable. The authors left the compartment of this processing unresolved. |
| pho8-ap3-alternate | PMID:9412470 https://pmc.ncbi.nlm.nih.gov/articles/PMC2132655/; Figure 7A and Results, partial rerouting through the Vps pathway. | context_only | In a separate apm3 deletion strain, the authors found similar processing kinetics with end4-1 and with END4 complementation. This comparison tested a possible route through the cell surface. |
| pho8-ap3-release | PMID:9412470 https://pmc.ncbi.nlm.nih.gov/articles/PMC2132655/; Figure 4 and Results, fractionation, read with Figure 7B. | context_only | The authors suggest that cleavage near the membrane could release a soluble fragment from a fragile compartment during fractionation. The smaller band alone does not locate the protein in the cytosol of intact cells. |
| pho8-ap3-tag | PMID:35417721 https://pmc.ncbi.nlm.nih.gov/articles/PMC9074372/; Key resources table, ZSY200, ZSY243 and ZSY248, strain construction and Figure 3E–F. | supports | The BY4742 derivative ZSY200 lacks APS3. Its derivatives ZSY243 and ZSY248 carry the vector control and APS3 with a C-terminal Flag tag, respectively. The rescue construct included 133 bases upstream of APS3 and integrated at his3. |
| pho8-ap3-rescue | PMID:35417721 https://pmc.ncbi.nlm.nih.gov/articles/PMC9074372/; Figure 3F, immunoblots beneath the plot, and accompanying Results. | supports | In unheated samples, the endogenous Pho8 precursor accumulated in the deletion and empty vector lanes. The mature band predominated in the wild type and the tagged Aps3 rescue. The authors included Flag and PGK blots. The reported significance tests concern survival, not band intensities. |
| pterin-nudix-docking | PMID:40597586 https://pmc-oa-opendata.s3.amazonaws.com/PMC12210691.1/PMC12210691.1.xml; Methods, Molecular docking for substrate identification, and Results, substrate preferences of the newly identified subfamilies, Figure 6. | context_only | Pasterny et al. modeled two representatives per new fungal subfamily with twelve ligands including dihydroneopterin triphosphate. They report conservation of residues associated with its hydrolysis in group B, but their docking favored other substrates. The calculations did not measure phosphate release. |
| pterin-nudix-s288c | PMID:40597586 https://pmc-oa-opendata.s3.amazonaws.com/PMC12210691.1/12864_2025_11778_MOESM1_ESM.xlsx; Supplementary material 1, S1 row 5 and S2 columns A–Z, especially C2:D21. | context_only | The 183 assemblies include S288C, GCA_000146045.2, taxon 559292. None of the 754 protein entries listed for new subfamilies A through M names S. cerevisiae. Group B lists 20 proteins with 19 distinct organism labels. This list does not cover all known NUDIX families. |
| fol-construct-fol1 | Entrez:855465 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&amp;id=855465&amp;rettype=xml; Gene 855465, Gene-track, BioSource, Gene-ref, SGD and UniProtKB/Swiss-Prot Dbtags and nested RefSeq Gene-commentary accessions and versions. | supports | The S288C gene FOL1 at YNL256W links to SGD S000005200 and UniProtKB P53848. The transcript NM_001183094.1 specifies NP_014143.2. |
| fol-construct-fol1ref | UniProtKB:P53848 https://rest.uniprot.org/uniprotkb/P53848.json; P53848, genes[0], organism, sequence and cross-references 5, 19 and 22 in the reviewed entry. | supports | The 824-residue S288C product of YNL256W links to GeneID 855465, SGD S000005200 and the RefSeq pair NM_001183094.1 and NP_014143.2. The length refers to the reference protein. |
| fol-construct-fol2 | Entrez:853183 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&amp;id=853183&amp;rettype=xml; Gene 853183, Gene-track, BioSource, Gene-ref, SGD and UniProtKB/Swiss-Prot Dbtags and nested RefSeq Gene-commentary accessions and versions. | supports | The S288C gene FOL2 at YGR267C links to SGD S000003499 and UniProtKB P51601. The transcript NM_001181396.1 specifies NP_011783.1. |
| fol-construct-fol2ref | UniProtKB:P51601 https://rest.uniprot.org/uniprotkb/P51601.json; P51601, genes[0], organism, sequence and cross-references 8, 21 and 24 in the reviewed entry. | supports | The 243-residue S288C product of YGR267C links to GeneID 853183, SGD S000003499 and the RefSeq pair NM_001181396.1 and NP_011783.1. The length refers to the reference protein. |
| fol-construct-fol2study | PMID:8573145 https://pubmed.ncbi.nlm.nih.gov/8573145/; Indexed abstract, chromosome VII sequence, transcript and gene replacement. | supports | The authors placed FOL2 on the right arm of chromosome VII and reported a major transcript of about 1,000 nucleotides encoding a 243-residue protein. Gene replacement eliminated detectable GTP cyclohydrolase I activity. |
| fol-construct-historical | NCBIProtein:CAA65488.1 https://www.ebi.ac.uk/ena/browser/view/X96722.1; X96722.1, cosmid 14-4, CDS 9626–12220 and CAA65488.1 residues 1–864. Compare P53848 sequence version 2. | supports | The historical translation starts at 9626. The AUG corresponding to current Met1 begins at 9746, 120 bases later. Historical residues 41–864 match the entire 824-residue reference. Position 2 of the historical protein lies outside that reference. |
| fol-construct-insert | PMID:15169867 https://pmc.ncbi.nlm.nih.gov/articles/PMC491839/; Methods, FOL1 Overexpression in Yeast. Table 2, primers 327 and 328 for pUG15. Compare X96722.1 bases 9626–9643 and 12200–12220. | supports | The authors amplified the pUG15 insert from a subclone of cosmid 14-4. The last 18 bases of primer 327 match the historical coding start. The last 21 bases of primer 328 match the reverse complement of the other end through the stop codon. The design includes all 40 upstream codons. |
| fol-construct-bacterial | PMID:15169867 https://pmc.ncbi.nlm.nih.gov/articles/PMC491839/; Methods, FOL1 Expression in E. coli. Table 2, primer 346 for pSH50. Compare X96722.1 bases 9626–9643. | supports | The authors transferred the pSH50 insert to pSH51 for expression in XL1Blue. The final 18 bases of primer 346 differ from the historical start at base four. The NcoI junction predicts GTA instead of ATA, hence Val instead of Ile at historical residue 2. This is a prediction from the primer. |
| fol-construct-segregant | PMID:15169867 https://pmc.ncbi.nlm.nih.gov/articles/PMC491839/; Methods, disruption in CEN.PK2 and FOL1 Overexpression in Yeast. Table 1, CEN.HE4 and YUG3. Table 3 and its strain descriptions. | supports | The CEN.HE4 disruption retained the first 357 coding bases. The authors selected G418-resistant, Trp-positive segregants for YUG3. Table 1 lists pUG15 without a chromosomal disruption for YUG3. Table 3 labels the sample FOL1 plus plasmid. The chromosomal contribution remains uncertain. |
| fol-construct-microscopy | PMID:15169867 https://pmc.ncbi.nlm.nih.gov/articles/PMC491839/; Methods, electron microscopy, pUG16 construction. Figure 6a–c. Compare the pUG15 construction and Table 2. | supports | The N-terminal GFP fusion in CEN.PK2 used the FOL1 fragment from pUG15. Its design places GFP ahead of the historical extension. The same insert also supplied the yeast overexpression plasmid. This comparison concerns the design of the reporter. |
| fol-construct-extract | PMID:15169867 https://pmc.ncbi.nlm.nih.gov/articles/PMC491839/; Table 3, DHNA, HPPK and DHPS columns, and the yeast and bacterial expression assignments below the table. | supports | The pUG15 sample had aldolase, kinase and synthase activities of 61.7, 43.8 and 60 nmol per mg per hour. The corresponding XL1Blue values with pSH51 were 364.0, 310.7 and 1714. The two hosts also differed in baseline activity. The comparison does not isolate an effect of the second codon. |
| pterin-balance-net | BiGG:AKP1 https://bigg.ucsd.edu/api/v2/models/iMM904/reactions/AKP1; AKP1, metabolites, bigg_id and stoichiometry for ahdt, h2o, dhnpt, h and pi in c. | supports | The net conversion consumes one dihydroneopterin triphosphate and three waters. It yields one free dihydroneopterin, two hydrons and three phosphates. The equation specifies no intermediate. |
| pterin-balance-early | BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json; Zero-based reaction rows 487, 665, 664 and 1089, AKP1, DNTPPA, DNMPPA and PPA. Compare metabolites and gene_reaction_rule. | supports | DNTPPA forms one dhpmp_c and one ppi_c. DNMPPA consumes the former and PPA consumes the latter. Adding the three equations gives AKP1. The gene rules assign YDL100C to DNMPPA, YBR011C to PPA and YDR481C to AKP1. DNTPPA has no gene rule. |
| pterin-balance-late | BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json; Zero-based reaction rows 73, 397, 396 and 1319, AKP1, DNTPPA, DNMPPA and PPA. Compare metabolites and gene_reaction_rule. | supports | DNTPPA forms one dhpmp_c and one ppi_c. DNMPPA consumes the former and PPA consumes the latter. Adding the three equations gives AKP1. The gene rules assign YDL100C to DNMPPA, YBR011C to PPA and YDR481C to AKP1. DNTPPA has no gene rule. |
| pterin-balance-gem | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; Yeast-GEM v9.0.2, SBML reactions r_1744, r_0348, r_0568 and r_0188. Compare species s_0345, s_0633 and s_1322. | supports | The two products of r_1744 include the linear monophosphate and diphosphate. The former supplies r_0348 and the latter supplies r_0568. These rows yield one and two phosphates, respectively. Their sum with r_1744 gives r_0188 without specifying which product reacts first. |
| pterin-balance-go | gomodel:YeastPathways_PWY-6147 https://current.geneontology.org/products/json/noctua-models-json.tgz; YeastPathways_PWY-6147.json, zero-based facts 2, 3, 5, 10, 17, 20 and 25. See also individuals ending in 0919 and 0922. | supports | The first reaction feeds the second through a shared CHEBI:58762 individual. Both protein individuals have the generic protein type. The diphosphate output at fact 2 uses the acid CHEBI:29888. The charged equation here follows Rhea. |
| pterin-balance-control | PMID:12221287 https://pmc.ncbi.nlm.nih.gov/articles/PMC129472/; GCHI Assays, bracketed hydrolysis control. Results, Figure 3E and the cyclization test. | supports | Yeast extract hydrolyzed triphosphate during the assay. The authors distinguished this effect from later phosphatase treatment. High pH can convert residual substrate to a resistant cyclic monophosphate. That product does not establish a free linear monophosphate in yeast. |
| pterin-balance-first | RHEA:25302 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 25303, substrates 25302_L and products 25302_R. Unit coefficients on all five contains1 links. | supports | One triphosphate (CHEBI:58462) and water yield the linear monophosphate (CHEBI:58762), diphosphate (CHEBI:33019) and a hydron. This direction retains one phosphorus atom on the pterin. |
| pterin-balance-second | RHEA:25306 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 25308, substrates 25306_R and products 25306_L, four contains1 links. | supports | In the hydrolytic direction the linear monophosphate and one water yield 7,8-dihydroneopterin (CHEBI:17001) and one hydrogenphosphate (CHEBI:43474). This step consumes no free diphosphate. |
| pterin-balance-water | PMID:6143570 https://pubmed.ncbi.nlm.nih.gov/6143570/; Abstract, single-turnover experiment in H₂¹⁸O, following the ATPγS stereochemistry experiment. | supports | One turnover with inorganic diphosphate yielded one phosphate carrying a single oxygen-18 and one with only oxygen-16. The configuration experiment used a sulfur analog of ATP. The single turnover counts both phosphate products of diphosphate hydrolysis. |
| pterin-balance-order | PMID:11279052 https://pubmed.ncbi.nlm.nih.gov/11279052/; Abstract, phosphate isotopomer time course during phosphate and water exchange. | context_only | The authors inferred that the phosphate containing oxygen from water leaves after the other phosphate. This order concerns two products at one active site. It does not order the two hydrolyses downstream of pterin cleavage. |
| pterin-balance-entry | UniProtKB:P00817 https://rest.uniprot.org/uniprotkb/P00817.json; S288C organism, primary accession, genes[0] and comments[0], reaction and Rhea cross-reference. | supports | P00817 identifies IPP1 at YBR011C. The entry assigns diphosphate hydrolysis to the Rhea 24576 family. It does not establish which yeast protein formed diphosphate in the older assay. |
| pterin-balance-prep | PMID:1317797 https://pubmed.ncbi.nlm.nih.gov/1317797/; Page 463, abstract and Materials and methods, pyrophosphatase preparation. Page 465, comparison with the other enzyme form. | context_only | The authors purified inorganic pyrophosphatase from baker’s yeast. They distinguish this preparation from one with different kinetics. Their description does not identify a strain or link the preparation to an S288C sequence. |
| pterin-balance-coupling | PMID:1317797 https://pubmed.ncbi.nlm.nih.gov/1317797/; Page 464, Figure 1 and discussion of the two-step assay for synthesis in the medium. | supports | ATP sulfurylase trapped newly formed diphosphate as ATP. The second assay used luciferase to measure ATP. Removing free diphosphate in the first assay allowed ATP to accumulate beyond the equilibrium amount of diphosphate. |
| pterin-balance-dependence | PMID:1317797 https://pubmed.ncbi.nlm.nih.gov/1317797/; Pages 464–465, Figure 2 and the paragraph immediately preceding initial rates of hydrolysis. | supports | The synthesis rate scaled with pyrophosphatase concentration. The dependence on phosphate was sigmoidal, consistent with two phosphates as substrates. Neither the curve nor the ATP readout counts protons. |
| pterin-balance-solution | PMID:1317797 https://pubmed.ncbi.nlm.nih.gov/1317797/; Page 466, Figure 6 and equilibrium of pyrophosphate synthesis in solution. | supports | In a separate equilibrium measurement the authors quantified diphosphate after quenching. They estimated that less than 2% of the total was enzyme bound under those conditions. The analysis used 50 measurements. This provides evidence for product in solution independently of the initial-rate experiment. |
| pterin-balance-forward | RHEA:24577 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; RDF 24577, substrates 24576_L, contains1 for Compound_2106 and Compound_1283. Products 24576_R, contains2 for Compound_5518 and contains1 for Compound_3249. | supports | One diphosphate trianion and one water give two hydrogenphosphates and one hydron. Both sides have three hydrogen, eight oxygen and two phosphorus atoms, with total charge −3. |
| pterin-balance-reverse | RHEA:24578 https://www.rhea-db.org/rhea/24578; RDF 24578, substrates 24576_R and products 24576_L. Compare contains2 for Compound_5518 with contains1 for Compound_3249, Compound_2106 and Compound_1283. | supports | The reverse equation consumes two hydrogenphosphates and a hydron and releases one diphosphate trianion and one water. The hydron and water terms reflect the chosen molecular forms. They are not measurements of transport or solvent exchange. |
| fol1-recovery-reuse | PMID:38636458 https://pmc.ncbi.nlm.nih.gov/articles/PMC11075746/; Results P11 and STAR Methods P75, initiation profiling. See reference 6 and Eisenberg et al. (2020), Figure 6H–I. | supports | Higdon and colleagues reanalyzed initiation profiles from the earlier SK1 study to find internal starts. These two analyses share data. The second call for FOL1 does not independently replicate the first. |
| fol1-recovery-offset | PMID:38636458 https://pmc.ncbi.nlm.nih.gov/articles/PMC11075746/; Linked Table S1, mmc2.xlsx, Sheet 1, row 313, columns A–L and header row 2. See STAR Methods P75. | supports | The YNL256W entry has an in-frame ATG 19 codons after the annotated start and ten time points with a call. This places the internal start at Met20. The TSS field reads NA and does not establish an alternative transcript. |
| fol1-recovery-scores | DOI:10.1016/j.cels.2024.03.005 https://ars.els-cdn.com/content/image/1-s2.0-S2405471224000905-mmc6.xlsx; Table S5, mmc6.xlsx, Sheet1, A113:Z113, headers in row 1. Join to Table S1 by YNL256W_806aa_ATG. | supports | DeepLoc scores for mitochondria and cytoplasm are 0.9194 and 0.0582 for the annotated form, respectively. For the shorter form they are 0.0597 and 0.6632. These values predict localization from sequence. They do not measure the distribution of either product in cells. |
| fol1-recovery-regions | UniProtKB:P53848 https://rest.uniprot.org/uniprotkb/P53848.json; Reviewed entry 209, #/sequence, version 2, and #/features/3 through #/features/6. | supports | The S288C reference has methionines at positions 1 and 20. A start at Met20 would retain both annotated aldolase regions at 22–144 and 147–284, the kinase at 295–466 and the synthase at 506–824. Retaining these regions does not establish catalytic activity. |
| fol1-recovery-capture | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; PMC12317151, Figure 1G and paragraphs Par17 and Par50, APEX comparison and mass spectrometry. | supports | The authors recovered biotinylated proteins on streptavidin before digestion. Peptides identify sequence present in the recovered material. Their positions do not locate the biotin label, the active site relative to a membrane or a processing site. |
| fol1-recovery-runs | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; Data availability, PRIDE PXD057245, txt.zip, txt/summary.txt lines 14–25 and 38–49, Experiment and Raw file. See txt/parameters.txt, Match between runs. | supports | Each of the S1 and S2 wild-type series has four matrix, four intermembrane space and four mock runs. Matching between runs was enabled. Counts here use only identifications marked By MS/MS in each run and keep the two series distinct. |
| fol1-recovery-map | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; PRIDE PXD057245, txt.zip, txt/proteinGroups.txt line 1597, group 1595, and txt/peptides.txt, Protein group IDs, Start position and End position. | supports | All 58 unique peptide assignments for FOL1 group P53848 align to the reviewed sequence. Three start before Met20. Peptide 14538 covers residues 4–12, peptide 9625 covers 13–21 and peptide 9626 covers 13–27. The last two share a start position. |
| fol1-recovery-matrix | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; PRIDE PXD057245, txt.zip, txt/peptides.txt lines 14540, 9627 and 9628, Identification type columns for S1_WT_MATRIX and S2_WT_MATRIX, runs 1–4. | supports | Tandem mass spectra identified residues 4–12 in five matrix runs, 13–21 in five and 13–27 in one. Counting each run once, at least one of these three peptides occurs by direct identification in four of four runs in each series. All three peptides contain sequence missing from a Met20 product. |
| fol1-recovery-control | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; PRIDE PXD057245, txt.zip, txt/peptides.txt, group 1595, lines 14540, 9627 and 9628 versus the other 55 rows. S1 and S2 WT_IMS and WT control columns 1–4. | supports | None of the three peptides with sequence before Met20 was identified in the eight intermembrane space runs or the eight mock runs. Other Fol1 peptides had direct identifications in six intermembrane space runs and two mock runs. These controls do not establish exclusive localization. |
| fol1-recovery-proteinGroups | PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245; txt.zip, txt/proteinGroups.txt, line 1597, id 1595, Protein IDs and Peptide IDs. | supports | The group contains P53848 alone. Its 58 peptide IDs match the 58 rows assigned to FOL1. A unique match to the protein does not imply a unique initiation site. |
| fol1-recovery-peptides | PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245; txt.zip, txt/peptides.txt, group 1595. Compare the three intervals starting before Met20 with the remaining 55, by Identification type. | supports | Matrix runs 1–4 yielded 8, 13, 15 and 16 direct peptide identifications in S1 and 26, 29, 31 and 38 in S2. Counts for the three early intervals alone were 1, 1, 2 and 1 in S1 and 1, 1, 2 and 2 in S2. No control had an identification at those intervals. |
| fol1-recovery-summary | PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245; txt.zip, txt/summary.txt, Experiment and Raw file columns, lines 14–25 and 38–49. | supports | The deposited wild-type samples fall into S1 and S2. In each series suffixes MATRIX and IMS designate the two reporters. The four wild-type runs without either suffix are the mock comparison. I counted runs separately within each series. |
| fol1-recovery-parameters | PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245; txt.zip, txt/parameters.txt, Version and Match between runs. | supports | MaxQuant 2.6.4.0 had matching enabled. For residues 4–12 the search reported five matrix runs with tandem spectra and three by matching. The corresponding counts were five and one for 13–21 and one and one for 13–27. I excluded the matches when testing coverage in each run. |
| fol1-recovery-S1 | PMID:38636458 https://ars.els-cdn.com/content/image/1-s2.0-S2405471224000905-mmc2.xlsx; Table S1, mmc2.xlsx, Sheet 1, row 313, columns A–L and header row 2. | supports | The locus YNL256W, the 19-codon offset and ten reported calls identify the entry for the internal start. The same identifier links the initiation call to the two DeepLoc predictions in Table S5. I used the offset for numbering and drew no conclusion about mature protein length. |
| fol1-recovery-index | PMID:38636458 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A38636458+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Europe PMC MED record, pmid, doi and pmcid. | context_only | PMID:38636458, DOI:10.1016/j.cels.2024.03.005 and PMC11075746 identify one study. The manuscript and its linked workbooks provide different parts of the same analysis. |
| prb1-activation-identity | UniProtKB:P09232 https://rest.uniprot.org/uniprotkb/P09232.json; #/genes/0, #/organism/taxonId, #/proteinDescription and #/uniProtKBCrossReferences/25. | supports | The reviewed S288C entry identifies PRB1 at YEL060C as SGD S000000786. The recommended name is Cerevisin and the alternative names include vacuolar protease B. |
| prb1-activation-location | UniProtKB:P09232 https://rest.uniprot.org/uniprotkb/P09232.json; #/comments/2/subcellularLocations/0/location, SL-0272. | supports | The reviewed entry places Prb1 in the vacuole. This annotation alone does not distinguish the processing intermediates. |
| prb1-activation-order | PMID:2645294 https://pmc.ncbi.nlm.nih.gov/articles/PMC2115423/; Figures 9A–B and 10A, pp. 317–318, and discussion of vacuolar processing on p. 322. | supports | In the pulse chase, the 40 kDa form of protease B preceded a short-lived 37–38 kDa intermediate and the mature 31 kDa protein. An antibody to the mature amino terminus recognized both the 40 and 31 kDa forms. The comparison supports processing toward the carboxyl end without mapping a scissile bond. |
| prb1-activation-cross | PMID:2645294 https://pmc.ncbi.nlm.nih.gov/articles/PMC2115423/; Figure 11 and accompanying text on p. 319, BJ3496 × BJ52. See also the discussion on p. 322. | supports | The prb1-628 strain BJ52 accumulated a 37 kDa band alongside mature-size protein. Only the 40 kDa species was detected in the pep4 prb1 double mutant. The pep4 block precedes the step slowed by prb1-628. Similar migration alone does not identify the mutant band with the transient intermediate. |
| prb1-activation-pep | PMID:2645294 https://pmc.ncbi.nlm.nih.gov/articles/PMC2115423/; Discussion, p. 322, paragraphs on processing of the 40 kDa precursor and other PEP mutants. | supports | The authors assign the usual transition from 40 to 37 kDa to the PEP4 product, protease A. They discuss other genes affecting maturation and leave the enzyme for the final step uncertain. |
| prb1-activation-donors | PMID:15286284 https://faculty.washington.edu/merza/assets/papers/04merz_wickner_pnas.pdf; Introduction and Materials and Methods, pp. 11548–11549, strains, plasmids and vacuole preparations. | supports | BJ3505 lacks functional Pep4 and Prb1 and supplies the PHO8 precursor. The pho8 deletion strain DKY6281 supplies vacuolar proteases. Its derivatives AMY45, AMY47 and AMY49 carry the empty vector, extra PRB1 and extra PEP4, respectively. |
| prb1-activation-readout | PMID:15286284 https://faculty.washington.edu/merza/assets/papers/04merz_wickner_pnas.pdf; Materials and Methods, p. 11549, alkaline phosphatase assay and definition of units. | supports | The authors measured release of p-nitrophenolate from p-nitrophenyl phosphate. The lysate rate measures how quickly active Pho8 appears. It does not count precursor cleavages or measure a pterin reaction. |
| prb1-activation-inhibitors | PMID:15286284 https://faculty.washington.edu/merza/assets/papers/04merz_wickner_pnas.pdf; Figure 1A–B and Results, pp. 11549–11550, inhibitor addition before or after incubation. | supports | PMSF inhibited activation in intact vacuole reactions and lysates. The membrane-impermeant Prb1 inhibitor IB2 blocked activation only in lysates. Addition at the end preserved activity. The protection in intact vacuoles places the sensitive activation step inside the vacuole. |
| prb1-activation-pepstatin | PMID:15286284 https://faculty.washington.edu/merza/assets/papers/04merz_wickner_pnas.pdf; Figure 1B and Results, pp. 11549–11550, protease inhibition in dilute lysates. | supports | Pepstatin A did not block Pho8 activation in lysates that already contained active proteases. A prior role for Pep4 in Prb1 maturation can account for dependence on Pep4 in cells without requiring Pep4 to act directly on Pho8 during the assay. |
| prb1-activation-rates | PMID:15286284 https://faculty.washington.edu/merza/assets/papers/04merz_wickner_pnas.pdf; Results, p. 11550, paragraph comparing DKY6281 derivatives. See the separate examples in Figure 2 insets. | supports | With extra Prb1, the rate of appearance of Pho8 activity in detergent lysates was 0.064 ± 0.018 units/min versus 0.020 ± 0.004 with vector alone (means ± SD, five experiments). Extra Pep4 gave 0.021 ± 0.005 units/min in three experiments. |
| prb1-activation-intact | PMID:15286284 https://faculty.washington.edu/merza/assets/papers/04merz_wickner_pnas.pdf; Figure 2A–B and insets, p. 11551, and accompanying Results on p. 11550. | supports | Extra Prb1 accelerated activation in dilute lysates from the same preparations. The time courses for fusion of intact vacuoles were similar with and without extra Prb1, including after synchronized docking. Reporter activation did not set the observed fusion rate. |
| prb1-activation-residual | PMID:15286284 https://faculty.washington.edu/merza/assets/papers/04merz_wickner_pnas.pdf; Results, p. 11550, text immediately below Figure 1. The deletion and complementation results are reported without plots. | supports | The authors report that BY4742 vacuoles lacking Prb1 typically retained about a quarter of parental Pho8 activity. They also report rescue by extra PEP4 in the pep4 prb1 prc1 mutant BJ2168. They propose a slower route independent of Prb1. The residual activity does not identify its protease. |
| prb1-activation-merz-index | PMID:15286284 https://europepmc.org/article/MED/15286284; Europe PMC MED record, id, doi, title and pageInfo. | supports | The cell-free fusion study is PMID:15286284, DOI:10.1073/pnas.0404583101, pp. 11548–11553. Figures 1 and 2 and the accompanying results provide the activation evidence. |
| prb1-activation-prb-index | PMID:2645294 https://europepmc.org/article/MED/2645294; Europe PMC MED record, id, pmcid, doi, title and pageInfo. | supports | The protease B processing study is PMID:2645294, DOI:10.1083/jcb.108.2.309, PMC2115423. The pulse chase and genetic cross are distinct experiments in that paper. |
| prb1-activation-fusion-index | PMID:17664431 https://europepmc.org/article/MED/17664431; Europe PMC MED record, abstractText, description of the standard fusion assay. | supports | Jun and Wickner identify the standard reporter as pro-Pho8 in protease-deficient vacuoles and describe a separate split beta-lactamase assay. Recovery of activity reports content mixing. The abstract gives no evidence of pterin turnover. |
| pho8-reporter-precursor | PMID:7741731 https://europepmc.org/article/MED/7741731; Europe PMC MED, #/resultList/result/0/abstractText, sentences 2–4. | supports | Noda et al. describe an inactive modified alkaline phosphatase precursor in the cytosol. During starvation, processing and activity appeared together and the mature form localized to the vacuole. Disruption of APG1 abolished both readouts in that experiment. |
| pho8-reporter-background | DOI:10.7554/eLife.07736.023 https://pmc-oa-opendata.s3.amazonaws.com/PMC4424281.1/elife07736s007.xlsx; Supplementary file 7, Blatt1, A9–B17. Compare the strain exceptions in the article methods. | supports | YCK804, DTY530 and DTY529 carry PHO8Δ60 and a disruption of PHO13. DTY530 also lacks VPS4 and DTY529 lacks ATG8. Only YCK804 names BY4742 in these three rows. The table lists separate vps4 and atg8 mutants in the SEY6210 series. |
| pho8-reporter-methods | PMID:25902403 https://pmc-oa-opendata.s3.amazonaws.com/PMC4424281.1/PMC4424281.1.xml; Materials and methods, strain backgrounds and the two Pho8 assays. Compare Figures 3D and 5C. | supports | The authors distinguish the Pho8Δ60 reporter in BY strains from the fluorigenic assay for endogenous soluble Pho8 in the SEY6210 series. The comparisons use different strain backgrounds and sampling times. |
| pho8-reporter-contrast | PMID:25902403 https://pmc-oa-opendata.s3.amazonaws.com/PMC4424281.1/PMC4424281.1.xml; Figure 3D and Results, autophagy in ESCRT mutants. Read together with the eight-replicate figure legend. | supports | After four hours of starvation, mean Pho8Δ60 activity in wild type and the vps4 mutant exceeded 400% of the wild-type value in rich medium. In the atg8 mutant the mean stayed near its starting level. The common denominator differs from each mutant’s own baseline. |
| pho8-reporter-time | PMID:25902403 https://pmc-oa-opendata.s3.amazonaws.com/PMC4424281.1/PMC4424281.1.xml; Figure 1, figure supplement 1C and legend, six replicates. Compare the normalization in Figure 3D. | supports | The time course sets wild-type Pho8Δ60 activity at 20 hours to 100%. The atg8 mutant gave a small signal at 20 hours, about a tenth of the wild-type value by inspection. The early comparison does not imply zero signal at all times. |
| pho8-reporter-native | PMID:25902403 https://pmc-oa-opendata.s3.amazonaws.com/PMC4424281.1/PMC4424281.1.xml; Figure 5C, endogenous soluble Pho8 at 0, 3 and 18 hours, four replicates. Compare the Results on vacuolar activity. | supports | At three hours the atg8 mutant retained a large rise in soluble Pho8 activity, while the vps4 mutant showed a smaller rise. At 18 hours the atg8 and atg5 means were both between 3 and 4 on the plot, compared with just over 8 in wild type. The plot uses the starting wild-type activity as its reference. |
| pho8-reporter-reporter-fig3 | DOI:10.7554/eLife.07736.007 https://pmc-oa-opendata.s3.amazonaws.com/PMC4424281.1/elife07736f003.jpg; Figure 3D, rich medium and four hours of starvation. | supports | The rich-medium vps4 mean starts above the wild-type reference. Both means exceed 400% on the common scale after starvation. The four-hour vps4 mean is about three times its own starting value by inspection. |
| pho8-reporter-reporter-fig1s1 | DOI:10.7554/eLife.07736.004 https://pmc-oa-opendata.s3.amazonaws.com/PMC4424281.1/elife07736fs001.jpg; Figure 1, figure supplement 1C, time course from rich medium through 20 hours. | supports | The early atg8 values lie near baseline, while a small signal is visible at 20 hours. The denominator here is the late wild-type value. Percentages from this panel and Figure 3D cannot be combined into one time course. |
| pterin-products-substrate | PMID:38888337 https://pmc.ncbi.nlm.nih.gov/articles/PMC11267939/; PMC11267939, Results s2-3 and s2-4, Figures 5A–C and 6A. See Methods s4-2 and s4-5 to s4-7. | context_only | Recombinant E. coli FolE produced the substrate for the purified L. reuteri enzyme. The triphosphate signal at m/z 493.989 appeared with FolE. The HPLC peak near 5.4 minutes decreased upon addition of Lreu_1276. Both proteins carried an N-terminal His tag. |
| pterin-products-control | PMID:38888337 https://pmc.ncbi.nlm.nih.gov/articles/PMC11267939/; PMC11267939, Discussion s3, paragraph on manganese and spontaneous degradation. Compare Figure 6A and Methods s4-7. | context_only | The authors observed loss of dihydroneopterin triphosphate in manganese without detectable monophosphate at the sampled times up to five hours. Monophosphate appeared with Lreu_1276. Substrate loss alone would be ambiguous in this system. |
| pterin-products-product | PMID:38888337 https://pmc.ncbi.nlm.nih.gov/articles/PMC11267939/; PMC11267939, Results s2-4, Figure 6A–C and Methods s4-7. | context_only | With purified L. reuteri Lreu_1276, a new HPLC peak near 6.6 minutes matched the monophosphate standard. A separate LC-MS comparison showed a prominent signal at m/z 334.056 near 6.7 minutes with the enzyme. These measurements identify the pterin product and leave the inorganic product undetermined. |
| pterin-products-inorganic | PMID:38888337 https://pmc.ncbi.nlm.nih.gov/articles/PMC11267939/; PMC11267939, Methods s4-11, quantification of pyrophosphate and phosphate. | context_only | In the Lreu_1276 experiment, a coupled assay measured free diphosphate through NADPH formation at 340 nm. A separate colorimetric assay measured free orthophosphate at 620 nm against a phosphate calibration curve. |
| pterin-products-yield | PMID:38888337 https://pmc.ncbi.nlm.nih.gov/articles/PMC11267939/; PMC11267939, Results s2-7, reaction stoichiometry and reaction mechanism. Compare Methods s4-11. | context_only | With 107 µM triphosphate, the authors report 106 ± 1 µM monophosphate and 88 ± 6 µM diphosphate for L. reuteri Lreu_1276. They detected no free phosphate production. This supports diphosphate release in the bacterial assay, with less diphosphate recovered than monophosphate. |
| pterin-products-cyclic | PMID:12221287 https://pmc.ncbi.nlm.nih.gov/articles/PMC129472/; PMC129472, GCHI assays sec6, preparation of standards, and Results sec11, Figure 3D–E and accompanying text. | supports | The authors oxidized the FolE product before preparing the cyclic standard. The oxidized tomato enzyme product also gave a peak matching cyclic neopterin monophosphate after alkaline treatment. The wild-type yeast trace in panel D shows processed neopterin. Panel E tests the tomato enzyme. |
| pterin-products-lreu-f5 | PMID:38888337 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/38fd/11267939/3812d3687e34/aem.00814-24.f005.jpg; Figure 5A–C, E. coli FolE substrate preparation, traces with and without enzyme. | context_only | The new peak in the red HPLC trace is near 5.4 minutes. The extracted mass trace in panel C peaks near 7.7 minutes. Panel B lacks that peak. The plots use different separation methods. |
| pterin-products-lreu-f6 | PMID:38888337 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/38fd/11267939/53a4e98369af/aem.00814-24.f006.jpg; Figure 6A–C, Lreu_1276, standard and enzyme controls. | context_only | The red HPLC trace overlaps the monophosphate standard near 6.6 minutes. The mass trace in panel C has a large peak near 6.7 minutes. The small signal in the control in panel B occurs earlier, near six minutes. |
| pterin-products-rhea | RHEA:25303; Rhea 142 RDF, rh:25303, rh:citation, rh:substrates and rh:products. Follow rh:contains1 on rh:25302_L and rh:25302_R to the five compound accessions. | supports | The approved direction cites PMID 38888337. It assigns dihydroneopterin triphosphate and water as inputs, and the linear monophosphate, diphosphate and one hydron as outputs. The citation concerns a bacterial catalyst. |
| pterin-routing-early | RHEA:17473 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142, direction 17474, sides 17473_L and 17473_R. Compare the compound formulas for CHEBI:37565 and CHEBI:58462. | supports | GTP and the pterin product each contain three phosphorus atoms. Water, formate and the hydron contain none. All three phosphorus atoms therefore remain on the pterin in this equation. |
| pterin-routing-pools | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; Yeast9 SBML, products of r_1744 and r_0351. Compare the compartment attributes of s_0633 and s_0636 and the substrates of r_0350. | supports | The proposed triphosphate cleavage releases cytosolic diphosphate (s_0633). The synthase reaction with activated pterin releases mitochondrial diphosphate (s_0636). The alternative synthase reaction uses the unactivated pterin and releases water instead. |
| pterin-routing-mono | RHEA:25306 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142, 25308, substrates on 25306_R and products on 25306_L. Compare the formulas for CHEBI:58762, CHEBI:17001 and CHEBI:43474. | supports | In the hydrolysis direction the monophosphate supplies one phosphorus atom. It occurs in the phosphate product. Free dihydroneopterin has formula C9H13N5O4. The right-to-left direction of the master record matches the forward arrow on the yeast activity. |
| pterin-routing-transport | BiGG:DHNPTtm https://bigg.ucsd.edu/api/v2/universal/reactions/DHNPTtm; Universal reaction DHNPTtm, metabolites[0] and metabolites[1], bigg_id, compartment_bigg_id and stoichiometry. | supports | The signed coefficients for dhnpt are −1 in c and +1 in m. Thus the written direction withdraws one molecule from the cytosolic pool for each molecule it adds to the mitochondrial pool. |
| pterin-routing-uptake | BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json; Model JSON, reactions DHNPTtm and DHNPAm, metabolites dhnpt_c and dhnpt_m, formula and compartment. | supports | Both entries for dihydroneopterin have formula C9H13N5O4. DHNPTtm adds one dhnpt_m in the import direction and DHNPAm consumes one. The exchange carries no phosphorus. |
| pterin-routing-uptake2 | BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json; Model JSON, dhnpt_c and dhnpt_m formulas, DHNPTtm and DHNPAm metabolite coefficients and lower and upper bounds. | supports | Reversible transport links two forms of C9H13N5O4 in different compartments. Import of one molecule supplies the amount consumed by one forward aldolase reaction. Neither reaction transfers a phosphate group. |
| pterin-routing-aldolase | RHEA:10540 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142, reaction 10541, sides 10540_L and 10540_R, formulas for CHEBI:17001, CHEBI:44841 and CHEBI:17071. | supports | The nine carbons of free dihydroneopterin partition between the seven-carbon pterin and two-carbon glycolaldehyde. All three compounds lack phosphorus. The aldolase product therefore enters the kinase reaction without a phosphate group. |
| pterin-routing-donor | RHEA:11412 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142, direction 11413, contains1 on 11412_L and 11412_R. Compare the formulas of CHEBI:30616, CHEBI:456215, CHEBI:44841 and CHEBI:72950. | supports | Only ATP supplies phosphorus on the input side. AMP accounts for one of its three phosphorus atoms and pterin diphosphate accounts for the other two. The equation gives no free diphosphate at this step. |
| pterin-routing-release | RHEA:19949 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142, direction 19950, sides 19949_L and 19949_R. Check the phosphorus counts of CHEBI:72950, CHEBI:17836, CHEBI:17839 and CHEBI:33019. | supports | The pterin substrate supplies both phosphorus atoms in the synthase reaction. They leave together in one free diphosphate. Neither 4-aminobenzoate nor the dihydropteroate product contains phosphorus. |
| pterin-routing-arrows | gomodel:YeastPathways_PWY-6147 https://current.geneontology.org/products/json/noctua-models-json.tgz; ./YeastPathways_PWY-6147.json, individuals 18–22, rdfs:label. Compare facts 10/14/21/38, 23/27/32/35/37, 18/19/34, 2/17/25/28/33 and 0/9/15/16/24 respectively. Indices start at zero. | supports | All five labels point from left to right. The 22 input and output roles agree after normalizing two acid forms to their trianions. The equation on individual 18 describes removal of the single phosphate ester despite the phosphorus anhydride activity type. |

## Limits And Additional Notes

- The 1996 and 1999 primary evidence inspected for knockout and rescue comes from the complete author abstracts. The FY1679 accession documents the cloned genomic sequence. It does not establish which strain supplied the knockout cells.
- The 2007 971/6a fol2:HIS3 rescue experiment measures growth after alternative pterin supply. It does not identify the protein responsible for a salvage reaction or either model phosphatase.
- The 2003 ATCC 201388 study scored cytoplasm and nucleus for the chromosomal Fol2-GFP fusion. The separate LoQAtE study scored cytosol in its own backgrounds. The observations locate tagged protein, while upstream reaction compartments in the model remain computational.
- The measured Fol1 reaction used a free, purchased substrate in extracts. It does not establish endogenous production, transfer to Fol1, a hydrolytic compartment or a physiological phosphate-product spectrum.
- No yeast measurement in the reviewed material establishes the reduced monophosphate, the order of release, the number of proteins, spontaneous hydrolysis, or a substrate-specific PHO8 or GET3 assignment. A single pathway arrow or lumped net reaction leaves all of these questions open.
- The earlier uncertainty about Fol1 activity compartments, mitochondrial membrane side and transport persists.
- Yeast Fol1 magnesium occupancy and any module-specific metal requirement remain unresolved. Absence of a metal in 2BMB does not exclude activity with magnesium.
- The coupled activity and dimer assignment were evaluated from the Berglez et al. abstract. The identity of the purified activity preparation with the deposited crystallographic construct has not been established.
- The deposited polymer comparison excludes 17 construct residues. It does not imply coverage by resolved atoms of every position or identity of the full historical 864-residue ORF to the 824-residue reference.
- The 243-residue FY1679 translations agree with P51601. The cited UniProt function submission names C836. These records do not identify the knockout parent or measure yeast zinc binding. The human paper numbers a histidine differently from the structure and reviewed human sequence.
- The 864-residue genomic translation contains the entire current reference after a 40-residue extension. The cosmid name is shared with the assay report. The partial W303-1A transcript covers 85 residues and the start-site table omits YNL256W. Neither establishes the N terminus of the assayed protein.
- The model and the yeast extract assays support the aldolase to kinase connection. The kinase methods omit ATP from the listed mixture. Glycolaldehyde and AMP were not separate assay readouts. The synthase assay supplied the diphosphate directly and retained measurable activity in the deletion extract.
- The peripheral inner membrane assignment combines fractionation, classification and proximity to a matrix probe. The second set of extraction counts is blank and one WT intermembrane signal is missing. The chromosomal reporter was below threshold in control cells. The stress calls do not show mitochondrial export.
- The formal phosphate-removal model conserves atoms and charge. This check cannot distinguish the two physiological routes or demonstrate a phosphate balance in cells. The adjacent tetrahydrofolate pathway is represented only at the receiving boundary.
- The reaction and gene rule in the yeast reconstruction are model assumptions. The same five metabolite terms occur in the universal entry, whose arrow differs. Chemical balance does not establish pathway flux.
- The 1989 paper uses SEY2108 in two legends and lists SEY2109 in the methods. The membrane fractionation names its own pair of strains. The proposed luminal release of m2 comes from the 2009 Results. The supplementary fractionation figure was unavailable. The m2 band, the sequenced soluble protein and the engineered truncations cannot be treated as identical.
- Plankert et al. report 45-fold vacuolar enrichment in the text and 17 in Table 2. Table 1 also contains a ratio inconsistent with the specific activities in its heat-treatment row. The zinc recovery experiment concerns a sugar phosphate. No pterin activity, copper cofactor assignment or native metal occupancy follows from it.
- The Kaneko and Song comparisons use their indexed abstracts. The full Plankert article was inspected under institutional access. Its checksum and page locators distinguish it from the public abstract.
- Cytosolic recovery after disruption can include protein released from organelles. The two classifiers used Pho8 as a training marker. Their agreement does not independently establish membrane topology.
- The numerical assay IDs in PXD060102 resolve the reversed fraction labels in Primary analysis. The deposit names Bj3505 and BY4741, while Tabelle1 names BY4742. The comparison supports a protein group, with no estimate specific to an individual form or to BY4742. The raw mass spectra were not reprocessed.
- The earlier nuclear classification of Fol1 conflicts with mitochondrial evidence. The later mitochondrial consensus leaves the membrane unresolved. Neither the recovered cytosol fraction nor the reporter observations assign catalysis to a compartment.
- The two genotype lists and Figure 3A agree on the mutant. The wild-type strain suffix in Figure 3B conflicts with that designation. Use the displayed control labels for the extract comparison.
- The authors report hydrolysis in the yeast extract in the assay methods. They did not isolate the endogenous enzyme or quantify its products independently. The direct triphosphate comparison used the separated tomato enzyme.
- The monophosphate spike controls analytical recovery. Cyclization under alkaline conditions does not demonstrate formation of the modeled linear phosphate. The in vivo phosphate-removal sequence remains uncertain.
- Growth supported by the supplied compounds cannot distinguish transport, chemical reduction in the medium and enzymatic conversion inside the cell. The yeast and bacterial plates are separate experiments.
- The Ipp1 measurement used inorganic diphosphate in a different strain. The six-hour activity and fraction descriptions differ between the plot, legend and text. No pterin flux through Ipp1 is implied by the model sum.
- The deletion of 22 C-terminal residues bypasses a processing requirement. It does not determine the native cleavage site. The two panels comparing pep4 and wild type use different vertical scales.
- The pep4 mutation affects several proteases. The second study removed three proteases together. Neither experiment resolves the enzyme that releases soluble Pho8 or establishes that the soluble bands across studies have identical termini.
- The zinc transporter single mutants retain substantial Pho8 activity. Joint loss reduces activity even after correction for mature protein abundance. This genetic effect does not establish direct transfer of zinc to Pho8 or identify the metal content of either mature form.
- Two zinc studies were available at abstract scope. They distinguish vesicle transport, steady-state storage and resupply after limitation. The additional whole-cell measurements cannot specify the free zinc concentration in the vacuole.
- The four-hour Pep4-GFP images and the three-hour soluble activity comparison have different readouts. Figure 5D and E use a VPS10-complemented control. The proteomics flags concern changes within each genotype. The table does not test a difference between those changes.
- The engineered Pho8ΔN60 reporter and its additional tail deletion differ from the protein purified from yeast with its first 62 residues missing. The endogenous soluble activity assay does not localize that purified form or demonstrate access to the modeled pterin.
- The YDL100C assignment comes from the gene rule for DNMPPA. The GET3 synonym ARR4 and the SGD identifier agree across the model and the reference protein. The independent ATPase study neither demonstrates nor excludes a second substrate.
- The iND750 comparison uses the public BiGG JSON. I could not verify the original publication supplement. Agreement with iMM904 is agreement between reconstructions. Neither model measured intracellular phosphate release or identified the two GO-CAM proteins.
- The W303 tetrad counts describe segregation. Three representative tetrads illustrate growth. The BY4742 complementation assay and the intracellular measurements in opt1 deletion cells used different strains. The figure labels leave the protein tag unspecified.
- Peak areas at five minutes are estimates from Figure 3A. The mass spectrometry table lists a transition for folic acid, but the authors report that its low solubility prevented direct uptake measurement. The folic acid result concerns growth.
- Table S1 lists 80 rows for 79 distinct loci. Two MMP1 derivatives share a parent. In Table S2 the wild-type count gives 17 of 21, about 81%, where the table reports about 85%. Neither discrepancy changes the tetrad counts in Table S3.
- The targeted searches for yeast pterin activity of Get3, Pho13, Phm8 and Sdt1 did not establish a catalyst. This search cannot exclude other sources or an additional substrate for any of these proteins.
- BiGG lists DHNPTtm in both S288C reconstructions. Yeast9 links r_1738 to the same identifier. The shared annotation and agreement between software releases do not constitute independent experimental replication.
- At steady state, the mitochondrial free pool in each model has one exchange and one sink. Consumption requires net import under these constraints. The bounds alone permit both directions and do not show that the pathway carries flux.
- Neither r_1738 nor DHNPTtm specifies a carrier, a separate membrane step or an energy source. The confidence level of zero in Yeast9 is a model field. It is not a measured probability of transport.
- The two transported pools match CHEBI:17001. Yeast9 uses CHEBI:17083 and CHEBI:57602 for later products, while the Rhea equations use CHEBI:44841 and CHEBI:72950. The BiGG aldolase reactions include an additional proton. The location comparisons do not replace the Rhea equations.
- The Fol1 paper discusses possible movement of downstream compounds. Extract assays, a peripheral membrane assignment and recovery in a cytosolic fraction do not identify the compartment of catalysis. A cytosolic route might avoid import.
- The Fol2-mCherry fusion in RJY5323 and the chromosomal GFP fusion from the earlier collection differ. The histone labeling used a third reporter. A nuclear signal does not locate GTP turnover. R18 treats Fol2 as a positive control and lacks usable ratios for Pho8.
- The Sickmann and Reinders surveys list different predicted masses for YNL256W. Neither mass identifies an amino terminus. The Zahedi comparison marks the earlier survey only. The R16 list has no P53848 group and its cutoff missed seven controls. These observations do not exclude a Fol1 pool.
- The balance calculation uses the charges in iMM904 and Yeast9. The iND750 JSON supplies formulas without charge fields for these species. The extra ATP cost is a difference between model equations. It does not measure flux or establish a physiological kinase bypass.
- I could inspect an indexed rendering of the UCSD reaction table. Its kinase line may contain a transcription error. Direct retrieval of the original PDF failed, so the indexed fields cannot establish an error in the publication.
- Only the abstract of PMID 17134675 was verified. Its coupled endpoint cannot identify which substrate the yeast synthase accepts in cells.
- The split GFP assay can trap a transient encounter in the matrix. It cannot resolve native topology, accessibility of the earlier catalytic domains or the fraction of Fol1 in any compartment. I did not remeasure the deposited images.
- The 40-residue extension used for the targeting prediction and the 16-residue GUG extension in the SK1 study are distinct. The upstream peptide after Lys24 in the older sequence cannot choose between the two starts.
- The SK1 reporters leave alternative initiation sites available. Changing both AUGs also affected transcript abundance. A weaker GFP band cannot establish a smaller native pool in a particular compartment.
- The two studies used different constructs. Neither identified the translation start of the molecule that complemented GFP or measured transport of the pterin substrate.
- The S288C identifiers and RefSeq pair establish the reference product. The organelle maps used W303-derived yeast. They do not establish an identical sequence for every tested strain.
- The organelle classifier excludes the final supernatant. Its ER call does not measure the fraction of total Get3 bound to the ER. The soluble fraction can include protein released during preparation.
- The microscopy panels compare different genetic backgrounds. The stress comparison changes both temperature and copper exposure. The exact fusion junction is unresolved.
- The three model assignments may share an annotation history. Agreement on YDL100C gives no independent activity measurement. The standard added before incubation cannot establish release of monophosphate from the triphosphate.
- The S288C protein entry supplies the reference sequence. The depletion and fractionation experiments used distinct W303 derivatives. The historical purified enzymes lack strain-specific sequence assignments.
- The single-turnover oxygen experiment used diphosphate. The separate stereochemical test used ATPγS. The isotope, exchange and metal comparison papers were available here as indexed abstracts only.
- The six-hour points in both glucose series appear above zero in Figure 1B despite the wording in the text. Neither total cellular diphosphate nor extract activity identifies the fraction derived from pterin.
- The two Yeast-GEM versions share model history. The balance calculation tests stoichiometric equivalence within the flux bounds. It cannot measure flux or establish mitochondrial transport.
- Ipp1 localization and hydrolysis are supported separately. Their combination with a particular source of diphosphate remains a prediction. None of the Ipp1 assays establishes that Get3 or Pho8 acts on the pterin.
- The Stepp study calls the smaller species soluble and proposes luminal release. The fractionation distinguishes sedimentation behavior after lysis. It does not establish the compartment of cleavage or exact fragment termini.
- The vps45-13 comparison tests residual processing in the absence of Apm3. The authors report the permissive temperature comparison without showing the data. No general requirement for Vps45 in normal Pho8 processing follows.
- The Aps3 rescue uses a tagged construct at his3. Figure 3F measures Pho8 by immunoblot in unheated samples. Its significance tests apply to survival. None of these experiments measures pterin conversion.
- The S288C entry is in the assembly inventory of the NUDIX study. The list of proteins in the thirteen newly described subfamilies is narrower. It cannot exclude another yeast enzyme or identify a substrate by sequence similarity.
- The pUG15 boundaries follow from the reported primers and cosmid sequence. The alignment does not establish where translation began in the protein fraction responsible for activity.
- The predicted Ile to Val substitution concerns historical residue 2. It is upstream of the current reference start. I could not confirm the sequence of the expressed pSH51 product or an effect of this codon on activity.
- The authors selected G418-resistant, Trp-positive segregants for YUG3. Its strain entry lists the plasmid and omits a chromosomal disruption. The relative contributions of plasmid and chromosome cannot be recovered from the activity table.
- The pUG16 reporter places GFP ahead of the extension. Its localization cannot establish which endogenous start directs Fol1 to mitochondria.
- The three-step decomposition is one way to reproduce the net equation. Its intermediate identities remain proposed for yeast.
- The single-turnover experiment used free diphosphate. Its oxygen balance cannot establish which pterin bond broke first.
- The reverse assay measured a purified baker’s yeast preparation and gives no estimate of net cellular synthesis or of a contribution from the S288C protein.
- The shared catalog returned incomplete lookups for two older oxygen-exchange papers. Neither paper contributes to this assessment.
- I checked the deposited peptide assignments against the reference sequence. I did not rescore spectra or estimate abundance from identification counts.
- The three intervals distinguish material extending upstream of Met20. They cannot distinguish Met1 from an earlier start or exclude a mixture containing the short form.
- The controls contain other Fol1 peptides. The lack of an early peptide in those runs cannot establish the absence of a longer protein outside the matrix.
- The targeting scores are predictions. Cytosol fractionation does not distinguish initiation sites. The split reporter reads the tagged end of the protein.
- I could not verify the Fol1-specific row of the separate NatB study. I did not use the database annotation of N-terminal modification to assign the initiation site of the matrix-associated population.
- Band migration and recognition by an antibody to the amino terminus support the order of Prb1 processing. They do not specify the exact cleavage sites or establish that the BJ52 band is identical to the transient intermediate.
- The 3.2-fold comparison uses the reported means in detergent. The individual examples in Figure 2 use separate preparations. The comparison does not measure a rate of proteolysis or a change in intact vacuole fusion.
- Merz and Wickner describe residual activity and complementation in the text without displaying the underlying data. A slower route remains plausible. Its protease is unresolved.
- The later fusion study is used here only for the identity of the reporter and the distinction between readouts in its abstract. Neither the earlier nor the later fusion assay identifies a pterin substrate.
- The Noda et al. abstract establishes precursor location and the APG1 comparison. I could not check the full report for deletion boundaries, strain details or an activity detection limit.
- The two reporter plots use different controls. Their approximate bar heights do not give raw enzyme activities. The two reporter panels use different sample sizes.
- Endogenous soluble Pho8 and the engineered reporter were measured in different strain backgrounds at different times. Neither assay identifies the N terminus of native soluble Pho8 or its access to dihydroneopterin triphosphate.
- The bacterial study reports less diphosphate than monophosphate. The measurements support the identity of the released product but do not establish quantitative recovery or exclude a small amount of orthophosphate below detection.
- The pterin ion masses do not identify the inorganic product or establish a phosphate position on their own. The yeast study did not monitor both reduced pterins alongside free diphosphate and orthophosphate.
- The phosphorus counts follow from the equations. The yeast experiments did not distinguish diphosphate released during pterin cleavage from diphosphate released by dihydropteroate synthase or other enzymes.
- A unit transport coefficient specifies the model exchange. It cannot determine the physiological direction, the carrier, or how much aldolase activity occurs on either side of the mitochondrial membranes.
- I checked the five GO-CAM directions against the material roles and balanced Rhea equations. I also compared the three models with the yeast extract methods and the prior bacterial comparison.
- This self-review retains the earlier evidence, recommendations and open catalyst finding. The other pathway records remain outside its scope.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20270101T205534Z-yeast-pterin-routing-0101
kind: record
repository: CultureBotAI/PathwayMech
title: Where does free diphosphate arise in the yeast pterin pathway?
started_at: '2027-01-01T20:55:26.348029Z'
finished_at: '2027-01-01T20:55:34.684853Z'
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
summary: The models predict a cytosolic release during triphosphate cleavage and a
  mitochondrial release during dihydropteroate synthesis. The transported pterin carries
  no phosphate. The later diphosphate comes from ATP in the kinase equation. The yeast
  assays do not establish the early cleavage sequence or its catalysts.
source:
  git_revision: 88dcc834e6d0afdd13f30d0e2589373402e7f6da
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
    sha256: 621f886b1ec3510b871686d9ec85d98e41c6592f6ce97256b94ee7f4cfe24c7f
    role: context
  - path: data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml
    sha256: 3392837e16518e4b40acd12a0b190870caa59c91aaee0adadb8069868f70aef9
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
  - path: history/records/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i/2027-01-01T203927Z-codex-fca933.yaml
    sha256: ab45809e17bdd29998fd9440832848efa1f33ba5a2eb6f9d047a4eed47ea35c1
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-pterin-routing-0101-application.json
    sha256: fc9ca72bfe5796c7ea4fd3998579e7dec7c56ee4da477afc5de62d5aa469a44c
    role: context
  - path: reviews/structured/20270101T143217Z-yeast-pterin-phosphate-products/review.yaml
    sha256: 5efae14e5dfdb0d653c8b09312564b66f68800c6748955bdd73624cf74b27b5d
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
- target_id: gomodel:YeastPathways_PWY-6147
  path: data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml
  label: 6-hydroxymethyl-dihydropterin diphosphate biosynthesis I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: Review the S288C pterin record, both protein mappings, the detailed AKP1
    mechanism and the unresolved catalyst assignments. Check five reaction directions
    and the exchange of free dihydroneopterin against the source models. Compare the
    two sources of free diphosphate with the yeast assay readouts.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY-6147
checks:
- check_id: render-pages
  name: just render-pages
  command: just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: Rendered all 330 records.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: sssom-export
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All source mappings agree with the earlier export.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: kgx-export
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/m5-pterin-routing-0101/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/m5-pterin-routing-0101/kgx
  status: passed
  required: true
  exit_code: 0
  summary: The independently exported 21,115 edges and 6,876 nodes match the page
    downloads.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: lint
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Ruff checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: validate-strict
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: The closed schema validated 330 records.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: check-identifiers
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: All identifier and label policies passed for 330 records.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: validate-history
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: History checks passed for all record events.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: check-pages
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 330 records agree with the generated pages.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: validate
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Project validation passed for all 330 records.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: test
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8527 passed, 3 skipped, 22 warnings.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: The curation commit passed whitespace checks.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml
  locator: All native participants, reactions, coefficients, endpoint qualifiers,
    evidence, references and mappings.
  accessed_at: '2027-01-01T20:55:34.251565Z'
  support: supports
  snapshot_sha256: 3392837e16518e4b40acd12a0b190870caa59c91aaee0adadb8069868f70aef9
  summary: The record retains 46 participants, ten reactions, 118 edges, 42 predictions,
    118 references and two protein mappings. Nine molecular reactions have explicit
    directions. The tenth node is the neighboring tetrahydrofolate process. The AKP1
    mechanism retains 16 links and 64 evidence entries.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20270101T143217Z-yeast-pterin-phosphate-products/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2027-01-01T20:55:34.251565Z'
  support: context_only
  snapshot_sha256: 5efae14e5dfdb0d653c8b09312564b66f68800c6748955bdd73624cf74b27b5d
  summary: The earlier review found evidence for release of diphosphate by a purified
    bacterial enzyme. The yeast investigators used monophosphate as a recovery standard
    and did not measure the released inorganic products.
- evidence_id: projection
  kind: record_content
  reference: pages/records/gomodel_YeastPathways_PWY-6147.html
  locator: Rendered pterin record, AKP1 detail, graph links, history, download files,
    browser, indexes and source mappings.
  accessed_at: '2027-01-01T20:55:34.251565Z'
  support: supports
  summary: All 118 pathway links and 16 detailed mechanism links reach their evidence.
    The export preserves 1,268 direct and 128 endpoint evidence entries. Five reaction
    nodes gained direction and the two transport edges gained unit coefficients. All
    20,997 other pathway edges are unchanged.
  snapshot_sha256: bb066587e1bdce02aa99ed591e0db8abcb5099f36efc14002b82625526486d35
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/yeast-pterin-routing-0101-application.json
  locator: Application record, checked source hashes, history and authority changes.
  accessed_at: '2027-01-01T20:55:34.251565Z'
  support: supports
  snapshot_sha256: fc9ca72bfe5796c7ea4fd3998579e7dec7c56ee4da477afc5de62d5aa469a44c
  summary: Nine source assertions support ten evidence entries on eight edges. The
    transport prediction retains its reversible direction. No gene assignment, identifier,
    protein mapping or prediction status changed.
- evidence_id: fol2-disruption-1996
  kind: primary_source
  reference: PMID:8573145
  locator: Nardese et al., original author abstract in Europe PMC core result 0, gene
    replacement results.
  summary: The yeast FOL2 knockout lost detectable specific enzymatic activity and
    showed recessive folinic-acid auxotrophy. The author abstract leaves the knockout
    parent unspecified.
  snapshot_sha256: 46a8f06212799be2c75918068336fd1689211f0ab4078c7d80096c721efc1780
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fol2-fy1679-deposit
  kind: database
  reference: GenBank:X94314.1 and NCBIProtein:CAA63975.1
  locator: Original X94314.1 chromosome VII record, references and source/CDS features.
  summary: The clone was from FY1679. Its 243-residue translation is identical to
    S288C P51601 and the CDS cross-references the model SGD locus. The clone background
    and the 1996 knockout parent are distinct provenance questions.
  snapshot_sha256: 3673f605861a55b3071c69b4d12f6b61e844aa4804c2101c31103aea1eed7bfb
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fol2-complementation-1999
  kind: primary_source
  reference: PMID:10049741
  locator: Mancini et al. NLM-deposited author abstract, wild-type E. coli and human
    complementation and folE-3x controls.
  summary: Bacterial folE and human GTP cyclohydrolase I cDNA restored folate prototrophy.
    The bacterial triple-mutant allele did not complement. These are heterologous
    rescue data in yeast.
  snapshot_sha256: 7e570759be9689c51e338f3252783edd00285ea118dd95d326cd172cb19e72ab
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fol2-pterin-rescue
  kind: primary_source
  reference: PMID:17220358
  locator: Original article, yeast genotypes in Materials and Methods, yeast Results
    and Figure 7.
  summary: Compared with WT 971/6c, 971/6a fol2:HIS3 lost sustained growth without
    supplements. Downstream dihydropterins supported growth, and 6-hydroxymethylpterin
    was the only oxidized pterin to do so consistently. This whole-cell endpoint cannot
    identify downstream phosphatases.
  snapshot_sha256: 3efb86e2722d1c5a5075a8d4370c95c1f6cb71596d09e6f4d7f5d7409439927e
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: huh-fol2-record
  kind: primary_source
  reference: Huh et al., DOI 10.1038/nature02026, YGR267C original gene record
  locator: Yeast GFP Fusion Localization Database, initial and final assignments for
    cytoplasm and nucleus; empty colocalization row.
  summary: The 2003 screen scored both cytoplasm and nucleus for FOL2-GFP. Both assigned
    positions link to the same microscopy crop. The site lists no independent RFP
    confirmation for this ORF.
  snapshot_sha256: 2b360ddaa25980db350966357c3d6cc4d2dbb332bac83d7d8948ec65500f9e06
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: huh-strain-construct
  kind: primary_source
  reference: PMID:14562095
  locator: Complete original article pp. 690–691, GFP fusion collection construction
    and imaging methods.
  summary: The genomic C-terminal GFP libraries were constructed in the ATCC 201388
    parent. The different parent used for the red marker collection cannot be substituted
    for this GFP strain.
  snapshot_sha256: 664a4205db1726d46b115fa5a856b3683da811f2a0112ba26d4bada34d40f65c
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: loqate-experiment
  kind: primary_source
  reference: Breker et al. LoQAtE, PMID:24150937
  locator: Original summary workbook, Sheet1 row 949, header row 1 and columns F,
    K, P, U, V, AA.
  summary: LoQAtE scored cytosol for tagged YGR267C in its control, three stress conditions
    and two genetic backgrounds. The control median intensity was 52.81. These measurements
    come from a different screen than the Huh cytoplasm/nucleus calls.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: loqate-construct
  kind: primary_source
  reference: DOI:10.1093/nar/gkt933
  locator: Original atlas paper p. D726 on library design; screening and localization
    classification.
  summary: The atlas screened C-terminal GFP constructs expressed from natural yeast
    promoters. Fluorescence alone cannot locate the GTP cyclohydrolase reaction.
  snapshot_sha256: cd7208baef193038737d86f83a5c589d8fdda3ca52aceeccb7fb0471a4eb86ca
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yeast-model-conversion
  kind: database
  reference: gomodel:YeastPathways_PWY-6147
  locator: Noctua JSON archive member YeastPathways_PWY-6147.json, zero-based facts
    3, 5 and 20, typed individuals and evidence instances.
  snapshot_sha256: 7a6999245e9265f2167d6e47c7565adb17433ad26611f1a877dc79564279523b
  support: supports
  summary: One computationally sourced handoff and two controller assertions derive
    from SGD_PWY:PWY-6147, GO_REF:0000123 and ECO:0000245. Each controller has the
    generic PR:000000001 type. Their model identifiers do not enumerate distinct physiological
    proteins.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sgd-phosphatase-holes
  kind: database
  reference: SGD, PWY-6147 pathway holes
  locator: Current Pathway Holes report, consecutive rows for dihydroneopterin 3′-triphosphate
    pyrophosphohydrolase and dihydroneopterin 3′-phosphate phosphatase.
  snapshot_sha256: 8f25aab25c4e60208c0c6018b970c9a587a671955184fb50f5ac42272975bd68
  support: supports
  summary: SGD lists both transformations as pathway holes under 6-hydroxymethyl-dihydropterin
    diphosphate biosynthesis I. The issuer describes pathway holes as reactions inferred
    to occur without an identified enzyme.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yeast-fol1-schematic
  kind: primary_source
  reference: PMID:15169867
  locator: Original Güldener et al. Figure 1. First phosphate-removal arrow between
    triphosphorylated and free 7,8-dihydroneopterin, labeled Pase with a boxed question
    mark. Legend in the original article.
  snapshot_sha256: 6dd98dba9208ce5bc87f8682e4a227aa90357bd0a8f42d690b8d65c49a201739
  support: supports
  summary: A single schematic arrow spans the entire interval. Its caption allows
    one or more phosphatases and suggests PHO8. The figure provides neither intermediate
    measurements nor catalytic stoichiometry.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yeast-fol1-downstream-assay
  kind: primary_source
  reference: PMID:15169867
  locator: Materials and Methods, Assay of 7,8-Dihydroneopterin Aldolase. Table 3
    DHNA column, three Saccharomyces rows, units and detection-limit footnote. Figure
    1 legend.
  snapshot_sha256: 5303b1a517fdf4b6fa0e80173641c7a9d97e30c338b9009b661c8f8dac1267a8
  support: supports
  summary: With 100 μM purchased free 7,8-dihydro-D-neopterin, extract activities
    were 6.0 ± 1 for CEN.PK2-1C, below 1.0 for YUG1 fol1Δ and 61.7 ± 20 for YUG3 FOL1
    overexpression in nmol per mg protein per hour. HPLC detected the oxidized hydroxymethylpterin
    derivative. The assay bypassed release of the free substrate from its phosphates.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pterin-directional-rhea
  kind: database
  reference: RHEA:25302 and RHEA:25306
  locator: Rhea RDF, oriented RHEA:25303 and RHEA:25308. The monophosphate species
    CHEBI:58762 cancels when the two native reactions are added.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The formal net equation consumes two waters and dihydroneopterin triphosphate(4−)
    and produces free dihydroneopterin, one diphosphate(3−), one hydrogenphosphate
    and one proton. Rhea supplies reaction chemistry independent of the yeast pathway
    assignment.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pterin-bigg-net
  kind: database
  reference: BiGG:AKP1 in iMM904
  locator: Model-specific BiGG API, signed metabolites[].stoichiometry, results[0].reaction_string,
    gene_reaction_rule and genes.
  snapshot_sha256: cd48cfae46b2219672a794693158471f983e6e9a016ff6e49a6f19dcd0d8818b
  support: supports
  summary: The iMM904 reaction uses three waters and yields three orthophosphates,
    two protons and free dihydroneopterin. It attaches PHO8 to the lumped conversion.
    The formal phosphate products differ from the native split model by diphosphate
    hydrolysis. The gene rule supplies reconstruction provenance.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fol2-to-anonymous-hydrolase
  kind: database
  reference: gomodel:YeastPathways_PWY-6147
  locator: NOCTUA YeastPathways_PWY-6147.json, zero-based facts 4, 5 and 22, with
    endpoint types in individuals 19 and 21.
  snapshot_sha256: a62f1d63d3fee78025af07c36718a06a4e6cb4244fb0718a5d688923e2925de9
  support: supports
  summary: The modeled cyclohydrolase supplies the first anonymous phosphate-removal
    activity. The downstream Fol1 aldolase consumes free dihydroneopterin.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yeast-fol1-coordinate-magnesium
  kind: primary_source
  reference: PMID:15826662
  locator: Associated deposited structure 2BMB, chain A DBREF and HETATM records;
    PDBe nonpolymer ligand inventory, author residues 1865 and 1866.
  summary: The recombinant HPPK–DHPS fragment spans yeast Fol1 residues 337–864. The
    two deposited ligands are pterin-6-yl-methyl-monophosphate. The coordinates contain
    water and no modeled magnesium. They do not determine metal occupancy on native
    Fol1.
  snapshot_sha256: 2f3933ea6617d7bb16030d0a7eaf412aa61e9a950d1fbf2a24c7d2dd5b3d2c74
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fol1-separate-assays
  reference: PMID:15169867
  kind: primary_source
  locator: Güldener et al. (2004), Materials and Methods, Enzymatic Assays, DHNA and
    HPPK assays.
  snapshot_sha256: 5303b1a517fdf4b6fa0e80173641c7a9d97e30c338b9009b661c8f8dac1267a8
  support: supports
  summary: The aldolase assay starts with free dihydroneopterin. The authors detected
    an oxidized hydroxymethylpterin derivative and supplied the corresponding reduced
    compound in the next assay. The pyrophosphorylated derivative had a different
    retention volume.
  accessed_at: '2026-12-18T04:49:44.207030Z'
- evidence_id: fol1-hppk-dosage
  reference: PMID:15169867
  kind: primary_source
  locator: Güldener et al. (2004), Table 3, yeast and XL1Blue rows, strain key and
    detection-limit footnote.
  snapshot_sha256: 5303b1a517fdf4b6fa0e80173641c7a9d97e30c338b9009b661c8f8dac1267a8
  support: supports
  summary: Yeast kinase activities were 1.0 ± 0.5, below the 0.3 detection limit and
    43.8 ± 15 nmol per mg per hour in the control, deletion and overexpression extracts.
    Both activities also increased above the bacterial host background.
  accessed_at: '2026-12-18T04:49:44.207030Z'
- evidence_id: fol1-donor-boundary
  reference: PMID:15169867
  kind: primary_source
  locator: Güldener et al. (2004), Materials and Methods, Enzymatic Assays, DHNA and
    HPPK assays.
  snapshot_sha256: 5303b1a517fdf4b6fa0e80173641c7a9d97e30c338b9009b661c8f8dac1267a8
  support: supports
  summary: The HPPK mixture lists magnesium and the pterin substrate. ATP is missing
    from the published list. The paper does not compare donors or quantify AMP. It
    cannot resolve magnesium dependence.
  accessed_at: '2026-12-18T04:49:44.207030Z'
- evidence_id: fol1-reaction-annotations
  reference: UniProtKB:P53848
  kind: database
  locator: UniProtKB P53848, /comments/1/reaction and /comments/2/reaction.
  snapshot_sha256: e5acc32c05acc49e183bee643c92fc1cf2b4206eea73e3c97fb3e6460082af7d
  support: supports
  summary: The entry links the two consecutive Fol1 activities to RHEA:10540 and RHEA:11412.
    The annotations give glycolaldehyde as the aldolase coproduct and ATP, AMP and
    a proton in the kinase equation. Both cite the same 2004 study.
  accessed_at: '2026-12-18T04:49:44.207030Z'
- evidence_id: fol1-bifunctional-enzyme
  reference: PMID:15866722
  kind: primary_source
  locator: Berglez et al. (2005), Europe PMC MED abstract, expression and purification,
    activity readout and gel filtration.
  snapshot_sha256: a32a223c31eb26bfdf6cd2ae60343a874f440222636152dda0ee3048c76339c0
  support: supports
  summary: The authors report both kinase and synthase activity in a purified His-tagged
    fragment with these two domains. The incorporation of labeled aminobenzoate is
    a coupled readout. Gel filtration suggested a dimer for the fragment.
  accessed_at: '2026-12-18T04:49:44.207030Z'
- evidence_id: fol1-pdb-numbering
  reference: PMID:15826662
  kind: database
  locator: 2BMB, chain A, COMPND, DBREF and SEQRES. Compare the 528 residues after
    the first 17 with UniProtKB P53848, entry 209, sequence/value.
  snapshot_sha256: 2f3933ea6617d7bb16030d0a7eaf412aa61e9a950d1fbf2a24c7d2dd5b3d2c74
  support: supports
  summary: Chain A contains 545 declared residues. The deposition assigns the first
    17 to the construct and the remaining 528 to the yeast sequence using historical
    positions 337–864. Its two pterin monophosphate ligands do not establish turnover
    or metal occupancy.
  accessed_at: '2026-12-18T04:49:44.207030Z'
- evidence_id: fol1-current-numbering
  reference: UniProtKB:P53848
  kind: database
  locator: UniProtKB P53848, /sequence/length, /sequence/value, /features/3 through
    /features/6 and /uniProtKBCrossReferences/6.
  snapshot_sha256: e5acc32c05acc49e183bee643c92fc1cf2b4206eea73e3c97fb3e6460082af7d
  support: supports
  summary: The 528 residues match the unique 297–824 suffix of the current Fol1 sequence
    exactly. The broader chain range of 293–824 given in a cross-reference is not
    an exact identity interval. The two N-terminal aldolase regions lie outside the
    matched segment.
  accessed_at: '2026-12-18T04:49:44.207030Z'
- evidence_id: fol1-tag-and-antibody
  reference: PMID:15169867
  kind: primary_source
  locator: Güldener et al. (2004), Figures 5 and 6 and Results, Fol1p Is Localized
    at the Mitochondrial Membrane. See also the discussion of membrane localization.
  snapshot_sha256: 5303b1a517fdf4b6fa0e80173641c7a9d97e30c338b9009b661c8f8dac1267a8
  support: supports
  summary: The C-terminal fusion localized with mitochondrial staining in Figure 5.
    Figure 6 distinguishes N-terminal GFP immunogold from the native peptide antibody.
    The earlier qualifier cited Figure 8, which concerns filamentous growth. Membrane
    sidedness remains unresolved.
  accessed_at: '2026-12-18T04:49:44.207030Z'
- evidence_id: folate-aldol-equation
  kind: database
  reference: RHEA:10540
  locator: Rhea 142 RDF, rh:10540 rh:directionalReaction rh:10541. Direction 10541,
    rh:substrates rh:10540_L and rh:products rh:10540_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved direction 10541 reads 7,8-dihydroneopterin => 6-hydroxymethyl-7,8-dihydropterin
    + glycolaldehyde. The formal aldol cleavage yields a seven-carbon pterin product
    and glycolaldehyde.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-kinase-equation
  kind: database
  reference: RHEA:11412
  locator: Rhea 142 RDF, rh:11412 rh:directionalReaction rh:11413. Direction 11413,
    rh:substrates rh:11412_L and rh:products rh:11412_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved direction 11413 reads 6-hydroxymethyl-7,8-dihydropterin +
    ATP => (7,8-dihydropterin-6-yl)methyl diphosphate + AMP + H(+). The nucleotide
    pair is ATP and AMP. The formal pterin product is the reduced diphosphate.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-gtp-equation
  kind: database
  reference: RHEA:17473
  locator: Rhea 142 RDF, rh:17473 rh:directionalReaction rh:17474. Direction 17474,
    rh:substrates rh:17473_L and rh:products rh:17473_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved direction 17474 reads GTP + H2O => 7,8-dihydroneopterin 3'-triphosphate
    + formate + H(+). Formate and a proton accompany the triphosphate. The reaction
    uses one water.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-triphosphate-hydrolysis
  kind: database
  reference: RHEA:25302
  locator: Rhea 142 RDF, rh:25302 rh:directionalReaction rh:25303. Direction 25303,
    rh:substrates rh:25302_L and rh:products rh:25302_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved direction 25303 reads 7,8-dihydroneopterin 3'-triphosphate
    + H2O => 7,8-dihydroneopterin 3'-phosphate + diphosphate + H(+). The first formal
    hydrolysis releases diphosphate. The equation and its literature links do not
    specify a yeast enzyme.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-ester-hydrolysis
  kind: database
  reference: RHEA:25306
  locator: Rhea 142 RDF, rh:25306 rh:directionalReaction rh:25308. Direction 25308,
    rh:substrates rh:25306_R and rh:products rh:25306_L.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved direction 25308 reads 7,8-dihydroneopterin 3'-phosphate +
    H2O => 7,8-dihydroneopterin + phosphate. The hydrolysis runs right to left relative
    to the master. The substrate has one phosphate ester. The directional record supplies
    no yeast enzyme assignment.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-synthase-equation
  kind: database
  reference: RHEA:19949
  locator: Rhea 142 RDF, rh:19950 rh:substrates rh:19949_L, rh:contains1 rh:Participant_19949_compound_7891,
    rh:compound rh:Compound_7891 and rh:accession. See rh:19950 rh:equation.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The synthase direction uses one CHEBI:72950 with 4-aminobenzoate to give
    dihydropteroate and diphosphate. The kinase product and synthase substrate both
    use Compound_7891.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-gene-replacement
  kind: primary_source
  reference: PMID:8573145
  locator: Europe PMC core record, author abstract, gene replacement and identification
    of FOL2.
  snapshot_sha256: 46a8f06212799be2c75918068336fd1689211f0ab4078c7d80096c721efc1780
  support: supports
  summary: The FOL2 knockout had no detectable specific GTP cyclohydrolase I activity
    and acquired recessive folinic-acid auxotrophy.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-complementation
  kind: primary_source
  reference: PMID:10049741
  locator: NLM XML MedlineCitation/Article/Abstract/AbstractText, wild-type heterologous
    genes and folE-3x comparison.
  snapshot_sha256: 7e570759be9689c51e338f3252783edd00285ea118dd95d326cd172cb19e72ab
  support: supports
  summary: Wild-type E. coli folE and human GTP cyclohydrolase I cDNA each restored
    folate prototrophy in the yeast fol2 mutant. The bacterial folE-3x allele failed
    to complement.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-bypass
  kind: primary_source
  reference: PMID:17220358
  locator: Materials and Methods, Escherichia coli and Yeast Strains; Results, Folate
    Synthesis from Dihydropterins or PtCH2OH in Yeast; Figure 7.
  snapshot_sha256: 3efb86e2722d1c5a5075a8d4370c95c1f6cb71596d09e6f4d7f5d7409439927e
  support: supports
  summary: The 971/6a fol2:HIS3 strain stopped growing after successive passages in
    unsupplemented medium. Dihydropterins sustained growth. Among oxidized pterins,
    6-hydroxymethylpterin consistently rescued growth. The corresponding wild type
    was 971/6c.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-gfp-collection
  kind: primary_source
  reference: PMID:14562095
  locator: Methods pp. 690–691, Construction of GFP-tagged strains and Microscopic
    imaging of GFP-tagged strains.
  snapshot_sha256: 664a4205db1726d46b115fa5a856b3683da811f2a0112ba26d4bada34d40f65c
  support: supports
  summary: The study tagged chromosomal proteins at the C terminus in the ATCC 201388
    parent and imaged the GFP fusions in growing yeast.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-gfp-scoring
  kind: primary_source
  reference: DOI:10.1038/nature02026
  locator: FOL2/YGR267C, initial and final localization fields o3514I0/I1 and o3514F0/F1.
    The colocalization row is empty.
  snapshot_sha256: 2b360ddaa25980db350966357c3d6cc4d2dbb332bac83d7d8948ec65500f9e06
  support: supports
  summary: The initial and final calls for FOL2 are cytoplasm and nucleus. Both call
    links display the same image field. The record carries no separate RFP colocalization
    result.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-atlas-methods
  kind: primary_source
  reference: DOI:10.1093/nar/gkt933
  locator: Atlas introduction, p. D726, yeast GFP collection and microscopy scoring;
    Figure 1.
  snapshot_sha256: cd7208baef193038737d86f83a5c589d8fdda3ca52aceeccb7fb0471a4eb86ca
  support: supports
  summary: The atlas visualized yeast proteins carrying C-terminal GFP under their
    natural promoters. The assigned locations concern the fluorescent proteins in
    the screened backgrounds.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-atlas-proteins
  kind: primary_source
  reference: PMID:24150937
  locator: Original proteomesummary workbook, Sheet1 A949/B949 and F949, K949, P949,
    U949, V949, AA949 with column headers in row 1. / Sheet1, row 4463, A and B with
    localization columns F, K, P, U, V and AA and row 1 headers.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: The FOL2/YGR267C row scores cytosol for control, DTT, peroxide, starvation,
    Pup2-DAmP and MA3. The control median GFP intensity is 52.81. The Fol1 reporter
    at YNL256W was classified as cytosolic under DTT, peroxide and starvation. The
    control, Pup2-DAmP and MA3 entries were below threshold.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-net-balance
  kind: database
  reference: BiGG:AKP1
  locator: '#/model_bigg_id, #/results/0/genes/0, #/results/0/gene_reaction_rule,
    #/results/0/reaction_string and #/metabolites/0 through /4. / #/metabolites/0
    through /4 and #/results/0/reaction_string. Compare RHEA:25303 and RHEA:25308.'
  snapshot_sha256: cd48cfae46b2219672a794693158471f983e6e9a016ff6e49a6f19dcd0d8818b
  support: supports
  summary: iMM904 assigns YDR481C (PHO8) to the entire cytosolic AKP1 conversion.
    Its equation bypasses a separate monophosphate node. The gene rule does not identify
    either individual GO-CAM protein. The AKP1 model releases three phosphates and
    two protons with three waters consumed. The two Rhea hydrolyses together release
    one diphosphate, one phosphate and one proton with two waters consumed. The difference
    balances as diphosphate hydrolysis. Neither representation measures a yeast product
    spectrum.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-two-domain-reference
  kind: database
  reference: PMID:15826662
  locator: 2BMB chain A, DBREF and SEQRES. Compare X96722.1, translation CAA65488.1,
    and P53848 sequence version 2.
  snapshot_sha256: 2f3933ea6617d7bb16030d0a7eaf412aa61e9a950d1fbf2a24c7d2dd5b3d2c74
  support: supports
  summary: After 17 construct residues, the 528-residue yeast polymer matches CAA65488.1
    positions 337–864 and current Fol1 positions 297–824. Its start is two residues
    inside the current kinase annotation. This alignment does not reconstruct the
    extract proteins.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-coupled-readout
  kind: primary_source
  reference: PMID:15866722
  locator: Berglez et al. (2005), Europe PMC MED abstract, expression and purification,
    activity readout and gel filtration.
  snapshot_sha256: a32a223c31eb26bfdf6cd2ae60343a874f440222636152dda0ee3048c76339c0
  support: supports
  summary: The authors purified a His-tagged two-domain yeast fragment expressed in
    bacteria. They reported pyrophosphokinase and dihydropteroate synthase activity
    by following incorporation of tritiated para-aminobenzoate. The latter substrate
    is used by the synthase.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-synthase-activity
  kind: primary_source
  reference: PMID:15169867
  locator: PMC491839, Methods, Assay of Dihydropteroate Synthase and Table 3, DHPS
    column and strain key. / PMC491839, Figure 1 caption and Results on assignment
    of three activities, Table 3 and its footnote.
  snapshot_sha256: 5303b1a517fdf4b6fa0e80173641c7a9d97e30c338b9009b661c8f8dac1267a8
  support: supports
  summary: The assay supplied reduced pterin diphosphate and labeled aminobenzoate.
    The synthase activities were 16 in CEN.PK2-1C, 5 in YUG1 and 60 in YUG3, in nmol
    per mg per hour. The deletion value in this column is above zero. The paper places
    the aldolase, kinase and synthase in sequence and assigns all three to Fol1. The
    detection-limit notation applies to the first two activities in the deletion extract.
    The synthase column reports a residual value.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-diphosphate-ion
  kind: database
  reference: CHEBI:33019
  locator: /rows/CHEBI:33019, rdfs:label, chemrof:generalized_empirical_formula and
    chemrof:charge. See /authority_snapshot.
  snapshot_sha256: 522dc9f4a0ff436781b46363a5528254905c4c30a75e62ea2118f24753ee8f1d
  support: supports
  summary: CHEBI:33019 is diphosphate(3-) with formula HO7P2 and charge -3.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-diphosphate-acid
  kind: database
  reference: CHEBI:29888
  locator: /rows/CHEBI:29888, rdfs:label, chemrof:generalized_empirical_formula and
    chemrof:charge. See /authority_snapshot.
  snapshot_sha256: 522dc9f4a0ff436781b46363a5528254905c4c30a75e62ea2118f24753ee8f1d
  support: supports
  summary: CHEBI:29888 is diphosphoric acid with formula H4O7P2 and charge 0.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-pterin-acid
  kind: database
  reference: CHEBI:73083
  locator: /rows/CHEBI:73083, rdfs:label, chemrof:generalized_empirical_formula and
    chemrof:charge. See /authority_snapshot.
  snapshot_sha256: 522dc9f4a0ff436781b46363a5528254905c4c30a75e62ea2118f24753ee8f1d
  support: supports
  summary: CHEBI:73083 is (7,8-dihydropterin-6-yl)methyl diphosphate with formula
    C7H11N5O8P2 and charge 0.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-pterin-ion
  kind: database
  reference: CHEBI:72950
  locator: /rows/CHEBI:72950, rdfs:label, chemrof:generalized_empirical_formula and
    chemrof:charge. See /authority_snapshot.
  snapshot_sha256: 522dc9f4a0ff436781b46363a5528254905c4c30a75e62ea2118f24753ee8f1d
  support: supports
  summary: CHEBI:72950 is (7,8-dihydropterin-6-yl)methyl diphosphate(3-) with formula
    C7H8N5O8P2 and charge -3.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-triphosphate
  kind: database
  reference: CHEBI:58462
  locator: /rows/CHEBI:58462, rdfs:label, chemrof:generalized_empirical_formula and
    chemrof:charge. See /authority_snapshot.
  snapshot_sha256: 522dc9f4a0ff436781b46363a5528254905c4c30a75e62ea2118f24753ee8f1d
  support: supports
  summary: CHEBI:58462 is 7,8-dihydroneopterin 3'-triphosphate(4-) with formula C9H12N5O13P3
    and charge -4.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-monophosphate
  kind: database
  reference: CHEBI:58762
  locator: /rows/CHEBI:58762, rdfs:label, chemrof:generalized_empirical_formula and
    chemrof:charge. See /authority_snapshot.
  snapshot_sha256: 522dc9f4a0ff436781b46363a5528254905c4c30a75e62ea2118f24753ee8f1d
  support: supports
  summary: CHEBI:58762 is 7,8-dihydroneopterin 3'-phosphate(2-) with formula C9H12N5O7P
    and charge -2.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-aldol-substrate
  kind: database
  reference: CHEBI:17001
  locator: /rows/CHEBI:17001, rdfs:label, chemrof:generalized_empirical_formula and
    chemrof:charge. See /authority_snapshot.
  snapshot_sha256: 522dc9f4a0ff436781b46363a5528254905c4c30a75e62ea2118f24753ee8f1d
  support: supports
  summary: CHEBI:17001 is 7,8-dihydroneopterin with formula C9H13N5O4 and charge 0.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-kinase-substrate
  kind: database
  reference: CHEBI:44841
  locator: /rows/CHEBI:44841, rdfs:label, chemrof:generalized_empirical_formula and
    chemrof:charge. See /authority_snapshot.
  snapshot_sha256: 522dc9f4a0ff436781b46363a5528254905c4c30a75e62ea2118f24753ee8f1d
  support: supports
  summary: CHEBI:44841 is 2-amino-6-(hydroxymethyl)-7,8-dihydropteridin-4-one with
    formula C7H9N5O2 and charge 0.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-phosphate-ion
  kind: database
  reference: CHEBI:43474
  locator: /rows/CHEBI:43474, rdfs:label, chemrof:generalized_empirical_formula and
    chemrof:charge. See /authority_snapshot.
  snapshot_sha256: 522dc9f4a0ff436781b46363a5528254905c4c30a75e62ea2118f24753ee8f1d
  support: supports
  summary: CHEBI:43474 is hydrogenphosphate with formula HO4P and charge -2.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-zinc-ion
  kind: database
  reference: CHEBI:29105
  locator: /rows/CHEBI:29105, rdfs:label, chemrof:generalized_empirical_formula and
    chemrof:charge. See /authority_snapshot.
  snapshot_sha256: 522dc9f4a0ff436781b46363a5528254905c4c30a75e62ea2118f24753ee8f1d
  support: supports
  summary: CHEBI:29105 is zinc(2+) with formula Zn and charge 2.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-receiver
  kind: database
  reference: gomodel:YeastPathways_PWY-6614
  locator: '#/annotations/4 and /9, #/facts/17, #/individuals/16/type and /44/type,
    /individuals/50/annotations. / #/facts/13 and /19, #/individuals/13/type, /16/type
    and /18/type. Evidence individuals 37 and 40.'
  snapshot_sha256: 5d12cba0618dc9121f9b6be6ca2ac52a5cccdaf8b0514e78f9b5481727bb6100
  support: supports
  summary: In the S288C import, dihydropteroate synthase belongs to the tetrahydrofolate
    biosynthetic process GO:0046654. The pathway reference is SGD_PWY:PWY-6614. The
    model assigns the synthase to SGD:S000005200 and identifies the pterin input as
    CHEBI:73083. The upstream model uses the same neutral form as its kinase product.
    Both are represented here by the trianion.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-inner-membrane-term
  kind: database
  reference: GO:0031314
  locator: '#/results/0/id, /name, /aspect and /definition/text.'
  snapshot_sha256: 69791bb861bebe52d877ee4a61bde5c1303d8b12d32bc5f953bf9475d3549f7c
  support: supports
  summary: The term describes a protein or complex bound at the surface of the inner
    membrane without integration into its hydrophobic region. It does not choose a
    membrane face.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-matrix-group
  kind: primary_source
  reference: DOI:10.1016/j.celrep.2017.06.014
  locator: Table S1, Results - Summary of Study, row 5557, A–B, F, H, M, AT, AV, AW
    and BH–BJ. Header row 2. / Table S1, Results - Summary of Study, row 2832, A–B,
    F, H, M, AT, AV, AW and BH, with row 2 headers.
  snapshot_sha256: 6ba5e58d420dccfa4369e75ce1c33796197fb236ac579bf43088004443da64e7
  support: supports
  summary: YNL256W, FOL1 and P53848 map to group 1198. Fol1 is a high-confidence mitochondrial
    protein in class 1 with mean log2 purified to crude ratio 0.293238 across four
    replicates. Its high-confidence subcompartment call is Matrix/IM. FOL2/YGR267C,
    P51601, is in class 3. The mean log2 purified to crude mitochondrial ratio is
    −0.903238 over four replicates. The study gives neither a high-confidence mitochondrial
    assignment nor a submitochondrial classification for Fol2.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-accessibility-methods
  kind: primary_source
  reference: PMID:28658629
  locator: PMC5494306, sec2.4, paragraph on protease accessibility and Figure 5A–D.
  snapshot_sha256: ab2f9743a73c577a37e97da77ae21c372cd5b53414c489ea59706cc807c493f2
  support: supports
  summary: The authors profiled accessibility in intact mitochondria, mitoplasts and
    lysed organelles. Their classification groups matrix-exposed proteins, including
    inner membrane proteins exposed to the matrix. It does not establish solubility
    by itself.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-fractionation
  kind: primary_source
  reference: DOI:10.1038/s41467-017-00359-0
  locator: Supplementary Data 5, row 261, columns A–B, D–E, G–J and K–M with the row
    2 headers. / Supplementary Data 5, row 261, columns A–B, H and N–Q, headers in
    row 2.
  snapshot_sha256: b31619df13a0b0b321f9f0e38b425e83f87534ad8ca1c7d454a356eb78f1d1f7
  support: supports
  summary: The FOL1/YNL256W row reports supernatant to pellet ratios of 0.8106 after
    sonication and 4.8492 after carbonate extraction. The authors classify Fol1 as
    peripheral. The peripheral, integral and soluble scores are 0.8538, 0.0292 and
    0, respectively. The integrated map marks the peripheral column H and the inner
    membrane column O for Fol1. This is a protein classification, without an assigned
    active-site orientation.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-integrated-methods
  kind: primary_source
  reference: PMID:28819139
  locator: PMC5561175, sections Sec3, Sec5 and Sec6, Figure 4f and Sec17, Statistical
    model and prediction.
  snapshot_sha256: 25bbbde34f60fcc7a047ba8fcdd8971f4ea9c76acaf3827007613aad3d21b2df
  support: supports
  summary: The authors classified solubility using sonication and carbonate profiles.
    They combined this with reference proteomes for the outer membrane and intermembrane
    space. Their separate outer versus total membrane comparison concerned integral
    proteins.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-matrix-proximity
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1
  locator: Dataset EV1, Normalized signal sum, row 1080, A–D, AC–AN and AO–AZ with
    header row 1. / Dataset EV1, MR6 IMS - MR6 Su9, row 76, A–G, comparison and headers
    in row 1.
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
  summary: The row connects P53848, YNL256W, S000005200 and FOL1. All four Su9 values
    exceed the measured intermembrane space values in the MR6 group and separately
    in the WT group. One WT intermembrane space value and the mock values are marked
    NA. The ordered MR6 intermembrane space minus matrix comparison for Fol1 has log2
    fold change −4.512 and reported P value 2.25 × 10⁻¹². The direction favors proximity
    to the matrix probe.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-proximity-methods
  kind: primary_source
  reference: PMID:40524011
  locator: PMC12317151, Sec3, APEX-based sublocalization of the mitoproteome, Figure
    1B–J and Figure EV1.
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
  summary: The authors compared matrix and intermembrane space probes in isolated
    yeast mitochondria, using four replicates. Inner membrane proteins could show
    either pattern depending on topology. The reporters labeled neighboring proteins.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-fol2-mapping
  kind: database
  reference: NCBIProtein:CAA69198.1
  locator: Y07893.1, lines 18 and 41, CDS complement(2768..3499) at lines 64–79, protein_id,
    db_xref and translation.
  snapshot_sha256: 1c60d42e82438532cdc50198dc7471ce262b5c88ad3b889b78c2e4860b19ed39
  support: supports
  summary: The deposit labels the strain S288C (FY1679), links PMID 9605509 and assigns
    CAA69198.1 to fol2, SGD:S000003499 and P51601. All 243 residues match P51601.
    This is evidence for identity.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-human-site
  kind: database
  reference: UniProtKB:P30793
  locator: '#/features/4, #/features/5, #/features/6, #/uniProtKBCrossReferences/27,
    #/sequence/value'
  snapshot_sha256: 9ea6d947e0620fb149524b3e5231376ca20820ecd1e0dea521b2293f7a9228ef
  support: supports
  summary: Human GCH1 has zinc binding annotations at Cys141, His144 and Cys212 with
    experimental evidence from PMID 11087827. The entry links structure 1FB1.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-human-structure
  kind: database
  reference: DOI:10.2210/pdb1fb1/pdb
  locator: 1FB1, DBREF A–E, REMARK 620 and ATOM/HETATM coordinates for His143, His144,
    Cys141, Cys212 and Zn300 in each chain.
  snapshot_sha256: 47fa4379a588aa04ff5e48c7b088789c1b95c2ea14dc09877be3c97f470c7558
  support: supports
  summary: All five chains map to P30793. The metal contacts list His144 NE2 and the
    two cysteines. Across chains, His144 NE2 is within 2.20 Å of zinc and the nearest
    His143 ring nitrogen is over 4.82 Å away. These are model distances at 3.1 Å resolution.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-human-numbering
  kind: primary_source
  reference: PMID:11087827
  locator: PMC17616, Results for the Δ42 human enzyme, section 18, metal identification
    and Figure 1a.
  snapshot_sha256: 73df9b92c0f8ec27dd3f8dc15de183d163efed3108b65b200e4b5c86fff90673
  support: supports
  summary: The authors identified zinc by atomic absorption and reported two cysteine
    ligands and a histidine in a truncated human preparation. Their text calls the
    histidine His143. The deposited coordinates and the reviewed human entry put this
    ligand at His144.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-extended-translation
  kind: database
  reference: NCBIProtein:CAA65488.1
  locator: X96722.1, lines 43–47 and 165–192. CDS 9626..12220, ORF N0848, protein_id
    and translation. Compare P53848 sequence version 2.
  snapshot_sha256: c840d0e5b2dccd27c484c02aa52884b48f072eedcb8c8279b238f4856ef1ba87
  support: supports
  summary: The chromosome XIV record names S288C, substrain FY1679, and cosmid 14-4.
    CAA65488.1 contains 864 residues. Positions 41–864 are identical to all 824 residues
    of current Fol1. This accounts for a 40-residue numbering offset.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-fol1-regions
  kind: database
  reference: UniProtKB:P53848
  locator: '#/features/3, #/features/4, #/features/5, #/features/6 / #/comments/14,
    #/comments/15, #/uniProtKBCrossReferences/0, #/uniProtKBCrossReferences/1, #/uniProtKBCrossReferences/2,
    #/references/3'
  snapshot_sha256: e5acc32c05acc49e183bee643c92fc1cf2b4206eea73e3c97fb3e6460082af7d
  support: supports
  summary: The current sequence has two annotated aldolase regions at 22–144 and 147–284,
    followed by kinase at 295–466 and synthase at 506–824. These regions do not establish
    two separately active aldolases. UniProt flags the extended N termini of CAA65488.1
    and CAA96163.1 as erroneous initiation. It links AY899248 to the partial translation
    and cites the W303-1A transcript study for residues 1–85.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-fol2-annotation
  kind: database
  reference: UniProtKB:P51601
  locator: '#/references/0, #/comments/0, #/comments/1/reaction, #/comments/2 / #/features/2,
    #/features/3, #/features/4, #/sequence/value'
  snapshot_sha256: 35d54ed6387b24c1408684175006ea1d1434811940b812d8ee8abd62a69776dc
  support: supports
  summary: The first-step function has experimental annotation. The complete RHEA:17473
    equation and the one-step triphosphate pathway bear ECO:0000305. Reference 1 is
    a genomic submission for C836. The accession for the FY1679 sequence is distinct.
    The three yeast zinc sites at Cys132, His135 and Cys203 each have ECO:0000250
    from human P30793. The record does not assign direct yeast binding evidence to
    these sites.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-first-translation
  kind: database
  reference: NCBIProtein:CAA63975.1
  locator: GenBank X94314.1 source strain and clone fields, CDS protein_id, db_xref
    and translation, citing PMID 8573145.
  snapshot_sha256: 3673f605861a55b3071c69b4d12f6b61e844aa4804c2101c31103aea1eed7bfb
  support: supports
  summary: The FY1679 genomic clone encodes CAA63975.1. Its 243 translated residues
    match the reviewed S288C P51601 sequence, and the CDS cross-references SGD:S000003499.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-partial-transcript
  kind: database
  reference: NCBIProtein:AAX83933.1
  locator: AY899248.1, lines 21, 39 and 45–62. Partial CDS 92..>346, protein_id and
    translation. Compare P53848 sequence version 2.
  snapshot_sha256: 7d46334bb18cff7a7fe606016332a7d44a21150635e3fe2d8fd8f8ec9f0dd61b
  support: supports
  summary: The partial W303-1A mRNA encodes AAX83933.1. All 85 residues match positions
    1–85 of current Fol1. This record cannot independently verify the remainder of
    the protein or the start used in an extract.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-start-sites
  kind: primary_source
  reference: PMID:15905473
  locator: PMC1131933, Results on correction of gene annotation and Table 3, XML table-wrap
    tbl3, all 14 data rows.
  snapshot_sha256: 20a84545f0f443905ee2521e32498bc1be0ab32400f7f658098ea0fcb34afccb
  support: supports
  summary: The authors discuss possible changes in translation initiation. YNL256W
    is absent from the 14 proposed corrections in Table 3. The table cannot verify
    a revised FOL1 start or establish the N terminus of the earlier construct.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-import
  kind: database
  reference: gomodel:YeastPathways_PWY-6147
  locator: Noctua member ./YeastPathways_PWY-6147.json, facts 0–40, especially 2,
    5, 8, 15, 20 and 36. Individuals 18, 21, 66 and 68. See individual 18, annotation
    7.
  snapshot_sha256: 7a6999245e9265f2167d6e47c7565adb17433ad26611f1a877dc79564279523b
  support: supports
  summary: The imported hydrolyses have separate protein instances typed only as PR:000000001.
    The second equation describes a phosphate ester despite its anhydride type. Two
    imported outputs use neutral acids. Cytosolic Fol1 assignments in facts 8 and
    36 are withheld.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-authority-batch
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/stream
  locator: 'Reviewed S288C proteome JSON, #/results/3922/uniProtKBCrossReferences/0
    and #/results/2262/uniProtKBCrossReferences/0, gene and organism fields.'
  snapshot_sha256: 1378282d22c5518215707964664b55946f468ba74a227a6ea1bbf27db69ddbc4
  support: supports
  summary: The two reference mappings connect YGR267C and SGD:S000003499 with P51601
    and YNL256W and SGD:S000005200 with P53848. The two anonymous proteins have no
    gene mapping here.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-yeast-gaps
  kind: database
  reference: https://pathway.yeastgenome.org/YEAST/missing-rxns.html
  locator: SGD Yeast Pathways, Pathway Holes, HTML tr indices 52 and 53, dihydroneopterin
    triphosphate pyrophosphohydrolase and dihydroneopterin monophosphate phosphatase.
  snapshot_sha256: 8f25aab25c4e60208c0c6018b970c9a587a671955184fb50f5ac42272975bd68
  support: supports
  summary: The report lists both hydrolyses under the same pathway without identifying
    the proteins. EC 3.6.1.67 accompanies the first step. The second row reports an
    incomplete 3.6.1 designation for a monophosphate substrate. The named reaction
    does not establish an anhydride bond.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-unresolved-arrow
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/af4a/491839/3952b7784f87/zmk0080427680001.jpg
  locator: PMC491839, original Figure 1, Pase arrow and the two flanking pterins.
    Read with the caption and Table 3 of PMID 15169867.
  snapshot_sha256: 6dd98dba9208ce5bc87f8682e4a227aa90357bd0a8f42d690b8d65c49a201739
  support: supports
  summary: The scheme leaves one question mark over phosphate removal. A single arrow
    links triphosphorylated and free dihydroneopterin without specifying an intermediate.
    The experimental comparison of Fol1 activities begins downstream.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-raw-fractionation
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5561175.1/41467_2017_359_MOESM4_ESM.xlsx
  locator: Supplementary Data 2, sheet Supplementaryl Data 2, row 715, A–B, D–E, S,
    AF, AS, BF and DI–DP. Compare Supplementary Data 5 row 261.
  snapshot_sha256: 92817f80b8f41954a4379cd073a50efe3e829756663eedf792f718545d518a6b
  support: supports
  summary: The two sonication and two carbonate measurements have peptide counts of
    6, 5, 11 and 3. The pairwise means reproduce 0.8106 and 4.8492. The second set
    of count fields is blank. This is one dataset underlying the integrated classification.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: folate-raw-accessibility
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc3.xlsx
  locator: Table S2, G - submito profiling (1), header row 1, row 1077, A–I, N–W and
    AA–AQ. Compare Table S1 group 1198.
  snapshot_sha256: 1792892f06a12d4e1c80644720d8f6fd9ec0c87be044224a914186946cdc60b5
  support: supports
  summary: The P53848 sequence matches after removal of the terminal stop. Accounting
    for the reciprocal second replicate gives mean ratios of 0.74087, 0.47162 and
    0.06449 for the three conditions. Group 1198 belongs to cluster 3 in this sheet.
    Its Table S1 call is Matrix/IM.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: pho8-gene
  kind: database
  reference: Entrez:852092
  locator: Entrezgene_track-info/Gene-track, Org-ref_taxname and taxon, Gene-ref_locus,
    Gene-ref_locus-tag and SGD Dbtag. See the RefSeq Gene-commentary accession and
    version pairs and Swiss-Prot Dbtags.
  snapshot_sha256: d058a99191d4c3bc15e726e40b282bbd19e67e709633f31ea67c2dcc791f0c43
  support: supports
  summary: NCBI Gene 852092 is the S288C locus PHO8, YDR481C, SGD S000002889. The
    record lists NM_001180789.3 and NP_010769.3. P11491 is one of several Swiss-Prot
    links, so the link alone does not identify the reference protein.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: pho8-reference
  kind: database
  reference: UniProtKB:P11491
  locator: '#/organism/taxonId, #/genes/0, #/sequence/length, #/uniProtKBCrossReferences/5,
    #/uniProtKBCrossReferences/18, #/uniProtKBCrossReferences/21'
  snapshot_sha256: 088df9eb7c5e24da3969c2a71a1884d7a92e616fd0dd7718a2dd3efc04427c0e
  support: supports
  summary: The reviewed 566-residue S288C protein maps to PHO8, YDR481C, SGD S000002889
    and GeneID 852092. It links NP_010769.3 and NM_001180789.3. These paired identifiers
    distinguish this reference from other protein links at the locus.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: pho8-chains
  kind: database
  reference: UniProtKB:P11491
  locator: '#/features/0, #/features/2, #/features/3, #/features/4, #/features/5,
    #/comments/7, #/uniProtKBCrossReferences/38 / #/features/1, #/comments/8, #/references/5/referencePositions'
  snapshot_sha256: 088df9eb7c5e24da3969c2a71a1884d7a92e616fd0dd7718a2dd3efc04427c0e
  support: supports
  summary: The membrane form retains the N terminus. P11491 annotates cytoplasmic
    residues 1–33, a predicted helix at 34–59 and a vacuolar region starting at 60.
    The start of the C-terminal propeptide is unknown. The SGD location cross-reference
    for GO:0000329 carries IDA evidence. The soluble chain PRO_0000401198 begins at
    residue 63 and has an unspecified C terminus. The entry assigns this form to cytoplasm.
    The cited sequence work covers residues 63–79 and concerns farnesyl diphosphatase
    activity.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: pho8-substrates
  kind: database
  reference: UniProtKB:P11491
  locator: '#/comments/0, #/comments/1/reaction, #/comments/2/reaction, #/comments/3/reaction'
  snapshot_sha256: 088df9eb7c5e24da3969c2a71a1884d7a92e616fd0dd7718a2dd3efc04427c0e
  support: supports
  summary: The entry lists a generic phosphate monoester, farnesyl diphosphate and
    fructose 2,6-bisphosphate in separate catalytic annotations. Only the farnesyl
    diphosphate activity is explicitly assigned to a truncated soluble form in the
    function comment. None of these annotations identifies a pterin substrate.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: pho8-ion-sites
  kind: database
  reference: UniProtKB:P11491
  locator: '#/comments/5, #/features/10, #/features/14, #/features/15, #/features/16,
    #/features/17, #/features/18, #/sequence/value / #/comments/4, #/features/9, #/features/11,
    #/features/12, #/features/13, #/sequence/value'
  snapshot_sha256: 088df9eb7c5e24da3969c2a71a1884d7a92e616fd0dd7718a2dd3efc04427c0e
  support: supports
  summary: Two zinc ions are annotated by similarity. The first ligand set is Asp330,
    His334 and His484. The second is Asp75, Asp373 and His374. The coordinates and
    ion count are transferred annotations. The annotation assigns one magnesium ion
    by similarity. The inferred contacts are Asp75, Asp174, Thr176 and Glu325. The
    entry supplies no direct occupancy measurement at these positions.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: pho8-membrane-term
  kind: database
  reference: GO:0000329
  locator: '#/results/0/id, /name, /aspect, /isObsolete and /definition/text.'
  snapshot_sha256: 6f63981050a5fa2b09c7671501b2d0c0ecca28d39a8a97af212d6027b50544ac
  support: supports
  summary: The active cellular component term describes the lipid bilayer that separates
    a fungal-type vacuole from the cytoplasm. Its definition gives budding yeast as
    an example.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: pho8-interior-term
  kind: database
  reference: GO:0000328
  locator: '#/results/0/id, /name, /aspect, /isObsolete and /definition/text.'
  snapshot_sha256: 8cbe313823b2ad3a8c0d100e1a2e405bfea1d7cfeb813496a3b0f8eed6797c4a
  support: supports
  summary: The active cellular component term describes the volume inside the vacuolar
    membrane. The definition names S. cerevisiae as an example. The membrane itself
    has a separate identifier.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: pho8-model-gene
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/73/gene_reaction_rule and #/genes/338, including annotation/ncbigene
    and annotation/sgd.'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: The model assigns YDR481C to the net AKP1 reaction. The gene row names
    PHO8 and links SGD S000002889 and NCBI Gene 852092. The rule does not specify
    the protein form or identify any individual hydrolysis.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: pho8-compartment
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/73/metabolites, #/compartments/c and #/metabolites/224, /407,
    /619, /657 and /1065.'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: Every AKP1 metabolite has compartment c, which the model defines as cytosol.
    This places the conversion in the model. It does not localize the gene product
    experimentally.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: pho8-bounds
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/73/id, /lower_bound, /upper_bound and /subsystem. Compare
    #/compartments/c.'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: AKP1 belongs to S_Folate_Metabolism. Its lower and upper bounds are 0 and
    999999, respectively. The reconstruction permits forward flow or zero. It does
    not establish the magnitude or occurrence of a physiological flux.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: pho8-stoichiometry
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/73/metabolites. Compare the two directional equations for
    RHEA:25303 and RHEA:25308.'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: AKP1 consumes three waters and releases three hydrogenphosphates and two
    protons per triphosphate. Relative to the two separate hydrolyses, the net balance
    consumes one diphosphate and one more water and releases two more hydrogenphosphates
    and one more proton.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: pho8-clone
  kind: primary_source
  reference: PMID:3319783
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, PHO8 locus and the
    previously isolated clone.'
  snapshot_sha256: 007b37cb07fb63d48bfb8c3a4078fa005d1137cfbda279782b024bbe80058c9a
  support: supports
  summary: Kaneko et al. describe a 1,698-base PHO8 coding region. An earlier clone
    replaced the final 22 amino acids with 17 vector-derived residues. That clone
    retained alkaline phosphatase activity without proteinase A. The abstract does
    not report turnover of a folate intermediate.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: pho8-membrane
  kind: primary_source
  reference: PMID:2676517
  locator: pp. 2243–2244, Figures 2 and 3 and Results, Membrane association of alkaline
    phosphatase. / pp. 2244–2245, Figures 5 and 6, Location of the ALP propeptide.
    See also Discussion, p. 2248.
  snapshot_sha256: 45ceb6665c451e5ade4b47ccd3c5fa349cfdf665cf588176c151c186d639d564
  support: supports
  summary: Figure 3 shows mature alkaline phosphatase in the pellet of SEY2101 and
    precursor in the pellet of its pep4 deletion derivative. The corresponding carboxypeptidase
    Y bands are in the supernatants. After carbonate extraction the authors report
    70% of mature phosphatase in the pellet. Protease on the cytoplasmic side changes
    the mobility of precursor and mature protein. Mature protein retains the two initial
    methionines by Edman analysis. The authors infer a cytoplasmic N terminus, a lumen-facing
    C-terminal region and removal of a C-terminal propeptide.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: pho8-strain
  kind: primary_source
  reference: PMID:2676517
  locator: Figure 3 legend, p. 2243. Compare the Figure 6 legend on p. 2245 and Strains
    and media on p. 2248.
  snapshot_sha256: 45ceb6665c451e5ade4b47ccd3c5fa349cfdf665cf588176c151c186d639d564
  support: supports
  summary: The membrane fractionation names SEY2101 and SEY2101-Δpep4. The sequencing
    legend names SEY2108. The methods list includes SEY2109 but does not specify SEY2108.
    The figures cannot be taken as a single strain-resolved series.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: pho8-purified-soluble
  kind: primary_source
  reference: PMID:16484724
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, first three sentences,
    phosphatase peaks and N-terminal sequence. / Europe PMC MED, #/resultList/result/0/abstractText,
    isoprenyl diphosphate selectivity and metal effects.'
  snapshot_sha256: 5de08410f8379c1cac37f773905554f7ff99951e099d32915720b389c0832f6f
  support: supports
  summary: Song found two p-nitrophenyl phosphatase peaks in the soluble fraction
    of a yeast extract. Only the second converted farnesyl diphosphate to E,E-farnesol.
    The purified enzyme lacked the first 62 residues of Pho8. Fractionation after
    cell disruption does not establish where the protein acted in the cell. The purified
    Pho8Δ62 hydrolyzed farnesyl, geranyl and geranylgeranyl diphosphates. Magnesium
    and manganese inhibited the farnesyl and geranylgeranyl reactions. These observations
    concern the truncated protein with particular substrates. The abstract reports
    no pterin hydrolysis.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: pho8-sugar-assay
  kind: primary_source
  reference: PMID:1848184
  locator: Results, p. 193 and Table 3, p. 194, strains P28-24C, K160-3A, K160-3C,
    K118-1A and YHH32.
  snapshot_sha256: 46a8012d78e7efcbe232d19ff455dca9a4d4898c0a3a29312c42afb74d4eaf56
  support: supports
  summary: Fructose 2,6-bisphosphate 6-phosphatase activity was 4.0 and 0.8 mU/mg
    in the two PHO8-positive strains, including a pho13 mutant. Both pho8 mutants
    and the proteinase A and B mutant YHH32 gave less than 0.1 mU/mg. K160-3C retained
    60 mU/mg with the nitrophenyl substrate.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: pho8-activity-ratios
  kind: primary_source
  reference: PMID:1848184
  locator: Table 1, p. 192, ratio and specific activity columns. Compare Figure 1,
    p. 193 and Table 4, p. 194.
  snapshot_sha256: 46a8012d78e7efcbe232d19ff455dca9a4d4898c0a3a29312c42afb74d4eaf56
  support: supports
  summary: The nitrophenyl phosphate to sugar bisphosphate activity ratios are 133
    and 130 at the first and last stages. The heat step prints 45, although 0.529
    U/mg divided by 3.65 mU/mg gives about 145. The substrates have different pH profiles.
    The broader sugar phosphate panel includes no pterin.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: pho8-vacuolar-enrichment
  kind: primary_source
  reference: PMID:1848184
  locator: Table 2 and Results, p. 192. Compare the lysate denominator in the legend
    with the stated enrichment in the final paragraph.
  snapshot_sha256: 46a8012d78e7efcbe232d19ff455dca9a4d4898c0a3a29312c42afb74d4eaf56
  support: supports
  summary: The relative specific activity of the sugar 6-phosphatase in the vacuole
    preparation is 17 in Table 2, with the spheroplast lysate set to one. The text
    reports a 45-fold increase over lysate. Both indicate enrichment. The exact factor
    is inconsistent and the experiment does not localize a pterin reaction.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: pho8-access-hypotheses
  kind: primary_source
  reference: PMID:1848184
  locator: Discussion, p. 195, final paragraph before the acknowledgments, spanning
    both columns.
  snapshot_sha256: 46a8012d78e7efcbe232d19ff455dca9a4d4898c0a3a29312c42afb74d4eaf56
  support: supports
  summary: The authors consider two explanations for access to cytosolic fructose
    2,6-bisphosphate. The enzyme might leave the vacuole or the substrate might enter
    it. They do not demonstrate either route, and the discussion concerns a sugar
    phosphate.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: pho8-metal-recovery
  kind: primary_source
  reference: PMID:1848184
  locator: Enzyme assays, p. 192, and Figure 3 with Results, p. 194. Compare Discussion,
    p. 195. / Results, p. 194 and Figure 4A–B, p. 195, sugar 6-phosphatase assay after
    exposure to neocuproine.
  snapshot_sha256: 46a8012d78e7efcbe232d19ff455dca9a4d4898c0a3a29312c42afb74d4eaf56
  support: supports
  summary: The authors report about 1.5 zinc and 1.3 copper atoms per subunit by atomic
    absorption, using a subunit mass of 60 kDa. Elemental analysis does not establish
    site occupancy or a catalytic role for each metal. Zinc restored activity of the
    purified enzyme after chelation. Copper did not restore it in the comparison.
    This supports a functional zinc requirement for the sugar phosphate assay without
    establishing which form binds zinc in a cell.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: pho8-soluble-band
  kind: primary_source
  reference: PMID:19298366
  locator: PMC2741694, Results P10, Figure 1C and legend P50, with fractionation method
    P40. / PMC2741694, Results P10, interpretation of soluble m2 after the Figure
    1C immunoblot.
  snapshot_sha256: 405f7a0fa293b9476b3f55649f47e22b5cb3f422a72cc1620b9e212aaf988f42
  support: supports
  summary: The authors distinguish a precursor near 71 kDa from two mature forms near
    69 and 63 kDa. They report that m1 remained membrane associated while m2 cofractionated
    with soluble proteins. Both fractions had phosphatase activity. The immunoblot
    and the fractionation answer different questions. Detection after acid lysis led
    the authors to favor production of m2 in vivo. They propose cleavage on the luminal
    side of the anchor and release into the vacuole. Their comparison with the purified
    protein missing 62 residues does not establish the m2 cleavage site.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: pho8-zinc-readout
  kind: primary_source
  reference: PMID:19298366
  locator: PMC2741694, Experimental Procedures P38, Alkaline phosphatase activity
    assays. / PMC2741694, Figure 7B–C, Results P20–P21 and legend P56.
  snapshot_sha256: 405f7a0fa293b9476b3f55649f47e22b5cb3f422a72cc1620b9e212aaf988f42
  support: supports
  summary: The study used PNPP to assay alkaline phosphatase in permeabilized cells.
    The buffer contained magnesium sulfate and EDTA. This readout does not measure
    activity with dihydroneopterin phosphates or test whether magnesium is essential.
    At similar amounts of mature Pho8, the activity normalized to m1 plus m2 remained
    low under zinc limitation. In zinc-replete cells the zrc1 cot1 mutant had lower
    normalized activity than wild type. Treatment with a zinc ionophore restored activity
    toward wild type.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: pho8-ligand-mutant
  kind: primary_source
  reference: PMID:19298366
  locator: PMC2741694, Figure 5A–C and Results P17–P18.
  snapshot_sha256: 405f7a0fa293b9476b3f55649f47e22b5cb3f422a72cc1620b9e212aaf988f42
  support: supports
  summary: The Pho8lig variant, altered at ligands in both proposed zinc sites, lacked
    detectable activity in both zinc conditions. Its abundance still responded to
    zinc. The activity result and the protein stability response are therefore distinct
    observations.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: pho8-deletions
  kind: primary_source
  reference: PMID:19298366
  locator: PMC2741694, Results P25–P27, Figure 9A–E and legend P58.
  snapshot_sha256: 405f7a0fa293b9476b3f55649f47e22b5cb3f422a72cc1620b9e212aaf988f42
  support: supports
  summary: Figure 9 distinguishes engineered Pho8ΔN60 and Pho8ΔN60ΔC22 in BY4743 pho8
    cells. The doubly deleted protein showed activity under zinc- and nitrogen-replete
    conditions, with an increase after nitrogen withdrawal. These constructs differ
    from the purified protein missing 62 N-terminal residues.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: pho8-universal
  kind: database
  reference: https://bigg.ucsd.edu/api/v2/universal/reactions/AKP1
  locator: 'Universal reaction JSON, #/bigg_id, /name, /reaction_string, /metabolites
    and /models_containing_reaction.'
  snapshot_sha256: 9d64d61aa20bdf6d5a04e7a4731835a166fbfed0b01c65ee4540e8cce56e7d99
  support: supports
  summary: The universal AKP1 entry has a reversible arrow. The organism-specific
    iMM904 reaction and the complete model set a zero lower bound and retain a forward
    arrow. The local direction follows the yeast model.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: pho8-abstract
  kind: primary_source
  reference: https://europepmc.org/article/MED/1848184
  locator: 'Europe PMC MED result for PMID 1848184, #/resultList/result/0/abstractText.
    Compare pp. 192–195 of the original article.'
  snapshot_sha256: 7fe8f04286af05256138e0fd8b6591931b6fb53edc35007d8f600dbc2aa93b91
  support: supports
  summary: The abstract describes the activity ratio as constant and reports preferential
    vacuolar activity. It does not give the inconsistent enrichment figures or the
    separate residual activities in the strain comparison. The table measurements
    and the zinc recovery result were checked in the full article.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: pho8-panel-1
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9473/2741694/b45741063bfc/nihms141593f1.jpg
  locator: PMC2741694, original Figure 1, panels A–C. Compare the legend and Results
    in PMID 19298366.
  snapshot_sha256: 2e90d08e93c01a6d8b6cbbcba7a0cf6c779d08ace65c649110d6c782517117ff
  support: supports
  summary: The largest zinc response in A belongs to wild-type cells expressing PHO8
    from the plasmid. In C the pep4 lane shows precursor, while the wild-type series
    resolves m1 and m2. This blot distinguishes the bands without assigning their
    fractions.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: pho8-panel-5
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9473/2741694/0ccf4d425867/nihms141593f5.jpg
  locator: PMC2741694, original Figure 5, panels A–C. Compare the legend and Results
    in PMID 19298366.
  snapshot_sha256: 9e5698f69c3ce75eae5d4907a6a9dde81eed47258f66a9870aaa3a2db5e9ce7e
  support: supports
  summary: Panel A marks four substitutions across the two proposed zinc sites. The
    zinc-replete activity of the ligand variant in B is near vector background. The
    immunoblot in C still detects protein in the zinc-replete wild-type background.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: pho8-panel-7
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9473/2741694/3a43568e4011/nihms141593f7.jpg
  locator: PMC2741694, original Figure 7, panels B–C. Compare the legend and Results
    in PMID 19298366.
  snapshot_sha256: 47f1b1f656e076180adf05f48674a6dd2d53af8a8d5f389695a1b564d1dad32c
  support: supports
  summary: The blot compares the mature forms alongside Pgk1. In C the normalized
    activities under zinc limitation are low in both strains. Zinc alone leaves the
    mutant below wild type. With zinc and pyrithione the mutant approaches the wild-type
    value.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: pho8-panel-9
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9473/2741694/b6df2aaabb3c/nihms141593f9.jpg
  locator: PMC2741694, original Figure 9, panels A–E. Compare the legend and Results
    in PMID 19298366.
  snapshot_sha256: da418856f3634196dc58988b0e1c213e5f76c6f14231ea155d31f20ccbd16606
  support: supports
  summary: Panel A separates the two deletions by retention of the inhibitory peptide.
    With nitrogen and zinc present, the double deletion in C has a higher initial
    activity than the single deletion in B. The blot in E distinguishes their mobilities.
    Neither is the purified form missing 62 residues.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: pterin-location-fol2-recovery
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, row 2671, A–G and M.
    Compare (A) Protein copy numbers, row 2444, A–C.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: Fol2 (P51601, YGR267C) had mean cytosolic recovery 0.8378 with standard
    deviation 0.0222. The remaining fraction was 0.1622. The estimate covers six maps
    and is assigned to the protein group.
  accessed_at: '2026-12-28T08:23:46.782682Z'
- evidence_id: pterin-location-design
  kind: primary_source
  reference: PMID:41330938
  locator: Results, Establishment of the DOMs spatial proteomics approach, Figure
    1a–c. Methods, Yeast strains and Cytosolic pool analysis.
  snapshot_sha256: 40e548d5bca26c46d3fb4facf256c81a840314e065823a2c62e6334fab8c28bd
  support: supports
  summary: The six steady-state maps represent three biological replicates of unperturbed
    W303-derived yeast with two technical replicates each. The cytosolic estimate
    uses intensities weighted by protein recovery in each of seven fractions. Proteins
    released during fractionation can enter the supernatant.
  accessed_at: '2026-12-28T08:23:46.782789Z'
- evidence_id: pterin-location-fol2-shared
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (C) SVM predictions, row 2859, A–F. Compare (D) SVMs
    vs reference database, row 559, A–H.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: The classifier assigns Fol2 (P51601) to vacuole with medium confidence.
    The reference reads cytosol. Agreement changes from 0 to 1 when the additional
    cytosolic pool is considered.
  accessed_at: '2026-12-28T08:23:46.783244Z'
- evidence_id: pterin-location-comparison
  kind: primary_source
  reference: PMID:41330938
  locator: Methods, Organellar mapping data analysis in DOM-ABC, SVM compartment classification,
    Cytosolic pool analysis and Comparison of SVM localization predictions with reference
    database.
  snapshot_sha256: 40e548d5bca26c46d3fb4facf256c81a840314e065823a2c62e6334fab8c28bd
  support: supports
  summary: The classifier used profiles across the six organelle fractions. The cytosolic
    fraction was excluded. A protein with an organelle assignment and more than 30%
    cytosolic recovery was considered potentially dual in distribution. The classifier
    score is not a fraction of the cellular protein.
  accessed_at: '2026-12-28T08:23:46.783335Z'
- evidence_id: pterin-location-fol2-score
  kind: primary_source
  reference: DOI:10.1016/j.cbpa.2018.10.026
  locator: Supplementary Data 3, Vacuole, A49–E49. Cutoff at D70–E70. See the legend
    on Vacuole, A1.
  snapshot_sha256: 89360626ba39ddf4b5b074f99563fd5e9ba9911bfcb77edcbae0b777ae4b480b
  support: supports
  summary: The P51601 row for FOL2 scores 0.5109 against the vacuole cutoff of 0.3109.
    The score lies above the threshold. The blank disagreement cell allows both corroboration
    and a lack of earlier low-throughput evidence.
  accessed_at: '2026-12-28T08:23:46.783853Z'
- evidence_id: pterin-location-profiling
  kind: primary_source
  reference: PMID:30503867
  locator: Paragraph par0180 and Figure 2. Supplementary data 1 and 3.
  snapshot_sha256: 22466db6d0acd3f5a0b6da45fa9c9833b0c3b71670a8bd16021d135002f0bbf0
  support: supports
  summary: The study combined four biological replicates of yeast spatial proteomics,
    two with nuclear preparations and two without. A support vector machine classified
    the profiles of 2,846 common protein groups. A classification does not measure
    the fraction of a protein in that compartment.
  accessed_at: '2026-12-28T08:23:46.784222Z'
- evidence_id: pterin-location-fol1-recovery
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, row 2968, A–G and M.
    Compare (A) Protein copy numbers, row 2707, A–C.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: Fol1 (P53848, YNL256W) had mean cytosolic recovery 0.6832 with standard
    deviation 0.0307. The remaining fraction was 0.3168. The estimate covers six maps
    and is assigned to the protein group.
  accessed_at: '2026-12-28T08:23:46.784742Z'
- evidence_id: pterin-location-fol1-classifier
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (C) SVM predictions, row 1431, A–F. Compare (D) SVMs
    vs reference database, row 1429, A–H.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: The classifier assigns Fol1 (P53848) to mitochondria with low confidence.
    The reference reads mitochondria. The reference and classifier agree before the
    separate recovery estimate is considered.
  accessed_at: '2026-12-28T08:23:46.785203Z'
- evidence_id: pterin-location-fol1-consensus
  kind: primary_source
  reference: DOI:10.1038/s41467-026-72525-2
  locator: Supplementary Data 1, core set, row 219, A–F and J–M. Source headings in
    rows 3–5.
  snapshot_sha256: db3dc2e60a57b4cd83b49abefb6ab330f518f0cb06950a7d5cdfae2798d4a5a9
  support: supports
  summary: The Fol1 row cites the 2004 envelope result, records an inner membrane
    assignment from Vögtle and an outer membrane prediction from DeepMito. The final
    consensus leaves the submitochondrial compartment unknown.
  accessed_at: '2026-12-28T08:23:46.785327Z'
- evidence_id: pterin-location-core-assignment
  kind: primary_source
  reference: PMID:42086547
  locator: Results, AP-MS profiling of mitochondrial proteins, first paragraph and
    Figure 1b.
  snapshot_sha256: 0676077f1719a62f1fca70f1b730fe46c652fe9a18c4b1e1c27fb09a98bcf54f
  support: supports
  summary: The study integrated prior evidence and predictions when assigning mitochondrial
    compartments. Reuse of a previous location in the core list does not establish
    a new measurement of orientation.
  accessed_at: '2026-12-28T08:23:46.785434Z'
- evidence_id: pterin-location-fol1-score
  kind: primary_source
  reference: DOI:10.1016/j.cbpa.2018.10.026
  locator: Supplementary Data 3, Nucleus, A101–E101. Cutoff at D172–E172. See the
    legend on Vacuole, A1.
  snapshot_sha256: 89360626ba39ddf4b5b074f99563fd5e9ba9911bfcb77edcbae0b777ae4b480b
  support: supports
  summary: The P53848 row for FOL1 scores 0.6411 against the nucleus cutoff of 0.5411.
    The score lies above the threshold. The authors flag disagreement with earlier
    low-throughput evidence.
  accessed_at: '2026-12-28T08:23:46.785532Z'
- evidence_id: pterin-location-pho8-recovery
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, row 333, A–G and M.
    Compare (A) Protein copy numbers, row 311, A–C.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: Pho8 (P11491, YDR481C) had mean cytosolic recovery 0.0567 with standard
    deviation 0.0096. The remaining fraction was 0.9433. The estimate covers six maps
    and is assigned to the protein group.
  accessed_at: '2026-12-28T08:23:46.786038Z'
- evidence_id: pterin-location-pho8-classifier
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (C) SVM predictions, row 2818, A–F. Compare (D) SVMs
    vs reference database, row 2529, A–H.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: The classifier assigns Pho8 (P11491) to vacuole with high confidence. The
    reference reads vacuole. The reference and classifier agree before the separate
    recovery estimate is considered.
  accessed_at: '2026-12-28T08:23:46.786505Z'
- evidence_id: pterin-location-marker
  kind: primary_source
  reference: PMID:41330938
  locator: Results, Figure 1b–c. Methods, SVM compartment classification. Supplementary
    Data 2, (B) Compartment markers, row 1799, A–E.
  snapshot_sha256: 40e548d5bca26c46d3fb4facf256c81a840314e065823a2c62e6334fab8c28bd
  support: supports
  summary: The study lists P11491 (Pho8, YDR481C) as a vacuole marker. The classifier
    assigned locations to the profiled proteins, including its training markers. Its
    agreement with the marker label supplies limited independent evidence.
  accessed_at: '2026-12-28T08:23:46.786613Z'
- evidence_id: pterin-location-fol1-ratios
  kind: primary_source
  reference: DOI:10.7554/eLife.108181
  locator: Primary analysis, row 1259, A–N, Q and AM–AT.
  snapshot_sha256: 3fc50fa5f1846d3afb596707c0d35f6adf0773dbbb5c5517fabf8b2c0fd67577
  support: supports
  summary: The FOL1 group (P53848) has 11 unique peptides. Values in H, J and L are
    1.265, 0.737 and 0.301. They fall on both sides of one. The significance columns
    are blank. This comparison does not resolve an organelle-specific pool.
  accessed_at: '2026-12-28T08:23:46.787968Z'
- evidence_id: pterin-location-grouped
  kind: primary_source
  reference: DOI:10.7554/eLife.108181
  locator: Primary analysis, row 3047, M–Q and AP–AT.
  snapshot_sha256: 3fc50fa5f1846d3afb596707c0d35f6adf0773dbbb5c5517fabf8b2c0fd67577
  support: supports
  summary: P11491 appears in both protein identifier columns. The PHO8 row lists 38
    unique peptides, names both repressible and soluble alkaline phosphatase and reports
    one protein group. Its abundance cannot be apportioned between mature forms.
  accessed_at: '2026-12-28T08:23:46.788930Z'
- evidence_id: pterin-location-summary-table
  kind: primary_source
  reference: DOI:10.7554/eLife.108181
  locator: Tabelle1, A1, C2–J2, A9–J9. Compare Primary analysis, H3047, J3047 and
    L3047.
  snapshot_sha256: 3fc50fa5f1846d3afb596707c0d35f6adf0773dbbb5c5517fabf8b2c0fd67577
  support: supports
  summary: The summary labels the comparison as vacuolar fraction over total extract
    of BY4742 spheroplasts. The three Pho8 values are 40.4592, 27.3867 and 34.6438.
    Their mean is 34.1632 with sample standard deviation 6.5495. The same values occur
    in the primary analysis.
  accessed_at: '2026-12-28T08:23:46.789813Z'
- evidence_id: pterin-location-formulas
  kind: primary_source
  reference: DOI:10.7554/eLife.108181
  locator: Primary analysis, A1–L1, G3047–L3047 and AN3047. Compare Tabelle1 A1.
  snapshot_sha256: 3fc50fa5f1846d3afb596707c0d35f6adf0773dbbb5c5517fabf8b2c0fd67577
  support: supports
  summary: The formulas exponentiate the differences A minus B, C minus D and E minus
    F with base two. The labels put spheroplasts first in each pair. This order is
    opposite to the heading in the summary. The first pair is labeled Bj and the next
    two By.
  accessed_at: '2026-12-28T08:23:46.790696Z'
- evidence_id: pterin-location-assignment
  kind: primary_source
  reference: PMID:41324358
  locator: Data availability, PRIDE PXD060102. Sample_list.xlsx A2–E7 and sample_description.sdrf.txt
    rows 2–7, assay name, data file and purification. Compare Supplementary file 1,
    Primary analysis A1–F1.
  snapshot_sha256: 7428fdd754ce8e666aaa5212bb77a13a03e0fa6416dca98b694192b91f618ef9
  support: supports
  summary: Both deposited files identify 14371, 14392 and 14394 as vacuoles. Their
    paired samples 14370, 14393 and 14395 are whole-cell preparations. By assay ID
    the ratios are vacuole over extract. The text labels in columns A–F reverse the
    fractions.
  accessed_at: '2026-12-28T08:23:46.791068Z'
- evidence_id: pterin-location-strain
  kind: primary_source
  reference: PMID:41324358
  locator: Data availability, PRIDE PXD060102. Sample_list.xlsx B2–B7 and sample_description.sdrf.txt,
    strain/breed column. Compare Supplementary file 1, Tabelle1 A1.
  snapshot_sha256: 7428fdd754ce8e666aaa5212bb77a13a03e0fa6416dca98b694192b91f618ef9
  support: supports
  summary: The deposit identifies the first pair as Bj3505 and the other two as BY4741.
    The summary worksheet names BY4742. The mean combines the three comparisons and
    cannot be assigned specifically to BY4742.
  accessed_at: '2026-12-28T08:23:46.791219Z'
- evidence_id: pterin-location-results
  kind: primary_source
  reference: PMID:41324358
  locator: Results, section s2-3, paragraph on mass spectrometry of purified vacuoles.
    Methods, Quantification of the vacuolar proteome.
  snapshot_sha256: 7428fdd754ce8e666aaa5212bb77a13a03e0fa6416dca98b694192b91f618ef9
  support: supports
  summary: The authors report 34-fold enrichment of Pho8 in purified vacuoles relative
    to whole-cell extract. They compare this marker with Pho91. This is a protein-level
    comparison. The reported direction agrees with the deposited sample assignments.
  accessed_at: '2026-12-28T08:23:46.791327Z'
- evidence_id: pterin-location-fol2-ratios
  kind: primary_source
  reference: DOI:10.7554/eLife.108181
  locator: Primary analysis, row 869, A–N, Q and AM–AT.
  snapshot_sha256: 3fc50fa5f1846d3afb596707c0d35f6adf0773dbbb5c5517fabf8b2c0fd67577
  support: supports
  summary: The FOL2 group (P51601) has 15 unique peptides. Values in H, J and L are
    1.557, 0.623 and 0.746. They fall on both sides of one. The significance columns
    are blank. This comparison does not resolve an organelle-specific pool.
  accessed_at: '2026-12-28T08:23:46.792249Z'
- evidence_id: pterin-location-training
  kind: primary_source
  reference: PMID:30503867
  locator: Paragraph par0180, training data. Supplementary data 2, mmc2.xlsx, row
    210.
  snapshot_sha256: 22466db6d0acd3f5a0b6da45fa9c9833b0c3b71670a8bd16021d135002f0bbf0
  support: supports
  summary: The training set lists YDR481C (Pho8) as a vacuole marker. Neither YGR267C
    (Fol2) nor YNL256W (Fol1) appears in that set. The Pho8 result reuses known localization
    information.
  accessed_at: '2026-12-28T08:23:46.792350Z'
- evidence_id: pterin-location-fol2-comparison
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (E) SVMs vs LOPIT, row 756, A–F.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: The comparison assigns Fol2 to vacuole in the Nightingale dataset and to
    vacuole in this study. The calls refer to protein distributions across fractions.
  accessed_at: '2026-12-28T08:23:46.792890Z'
- evidence_id: pterin-location-fol1-comparison
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (E) SVMs vs LOPIT, row 455, A–F.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: The comparison assigns Fol1 to nucleus in the Nightingale dataset and to
    mitochondria in this study. The calls refer to protein distributions across fractions.
  accessed_at: '2026-12-28T08:23:46.793377Z'
- evidence_id: pterin-location-pho8-score
  kind: primary_source
  reference: DOI:10.1016/j.cbpa.2018.10.026
  locator: Supplementary Data 3, Vacuole, A4–E4. Cutoff at D70–E70. See the legend
    on Vacuole, A1.
  snapshot_sha256: 89360626ba39ddf4b5b074f99563fd5e9ba9911bfcb77edcbae0b777ae4b480b
  support: supports
  summary: The P11491 row for PHO8 scores 1.0000 against the vacuole cutoff of 0.3109.
    The score lies above the threshold. This classification does not identify the
    form or orientation of Pho8.
  accessed_at: '2026-12-28T08:23:46.793472Z'
- evidence_id: pterin-location-pho8-comparison
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (E) SVMs vs LOPIT, row 717, A–F.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: The comparison assigns Pho8 to vacuole in the Nightingale dataset and to
    vacuole in this study. The calls refer to protein distributions across fractions.
  accessed_at: '2026-12-28T08:23:46.793953Z'
- evidence_id: pterin-location-pho8-depletion
  kind: primary_source
  reference: DOI:10.1016/j.celrep.2017.06.014
  locator: Table S1, Results - Summary of Study, row 1727, columns A–B, F, H, M and
    AT–AW.
  snapshot_sha256: 6ba5e58d420dccfa4369e75ce1c33796197fb236ac579bf43088004443da64e7
  support: supports
  summary: The sequence for YDR481C matches P11491. Pho8 has a mean log₂ purified
    to crude mitochondrial ratio of −3.19724 across four replicates and falls in class
    4, outside the high-confidence mitochondrial set. Depletion cannot identify a
    specific vacuolar form.
  accessed_at: '2026-12-28T08:23:46.796316Z'
- evidence_id: pterin-location-mitochondrial-ratios
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5561175.1/41467_2017_359_MOESM4_ESM.xlsx
  locator: Supplementary Data 2, row 715. Mean ratios D–E and individual measurements
    S, AF, AS, BF, BS, CF, CS and DF.
  snapshot_sha256: 92817f80b8f41954a4379cd073a50efe3e829756663eedf792f718545d518a6b
  support: supports
  summary: The two reported ratios for each treatment reproduce the Fol1 means 0.8106
    and 4.8492. Four other entries are dashes. The measurements concern membrane association
    and do not locate the individual catalytic domains.
  accessed_at: '2026-12-28T08:23:46.796852Z'
- evidence_id: pterin-location-markers
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM5_ESM.xlsx
  locator: Supplementary Data 2, (A) reference rows 1167, 2831 and 5287. (B) Compartment
    markers A1799–E1799.
  snapshot_sha256: d78659c95201f2e44f4ddf2003b78908d410e9c4c19519cedc799fa82c84bead
  support: supports
  summary: The reference list assigns Fol2 to cytosol, Fol1 to mitochondria and Pho8
    to vacuole. Of these proteins only Pho8 occurs in the compartment marker list.
    The vacuole label was used for training.
  accessed_at: '2026-12-28T08:23:46.797088Z'
- evidence_id: pterin-location-profile-scores
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM6_ESM.xlsx
  locator: Supplementary Data 3, MC split Q4277, Q944 and Q2220. SVM predictions rows
    2818, 2859 and 1431. ReferenceMaps_normalized_data rows 261, 1925 and 2111.
  snapshot_sha256: 95f0a55f7e759e5f0ab46c3e99b8eb2c1f72bf9081db6542177c54b139a2bc0b
  support: supports
  summary: Pho8 and Fol2 have vacuole scores of 0.8633 and 0.7741. Their cytosol fraction
    estimates are 0.0567 and 0.8378. Fol1 has a mitochondrial score of 0.6145 and
    cytosolic recovery of 0.6832. These scores concern the six organelle fractions.
  accessed_at: '2026-12-28T08:23:46.800403Z'
- evidence_id: pterin-location-map-input
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM17_ESM.zip
  locator: Supplementary Data 14, Steady State Maps, ProteinGroups_Yeast_Steady_State_Maps.txt
    rows 416, 2803 and 3102. AnalysedDatasets_Yeast_Steady_State_Maps.json, 0/1 normalized
    data, keys 297, 2256 and 2496.
  snapshot_sha256: f54c1f5f519732a75b35e86a7a9aa6f32e769968ac9671644f33ec3b1b020945
  support: supports
  summary: The individual Pho8, Fol2 and Fol1 groups have 24, 15 and 32 unique peptides.
    Within-map normalization of six fraction intensities reproduces 18 reported organelle
    profiles. The separate, weighted cytosol estimates were checked against the processed
    tables.
  accessed_at: '2026-12-28T08:23:46.805517Z'
- evidence_id: pterin-location-bait
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC13350749.1/41467_2026_72525_MOESM4_ESM.xlsx
  locator: Supplementary Data 2, A–C, row 190. Compare Supplementary Data 1, core
    set row 219, BC–BD.
  snapshot_sha256: 68201bdcf2f1fac7a6d7e38573c52f4940521bbf8b444003fc80cbda3a05e760
  support: supports
  summary: The bait list reports two attempts for Fol1. The core table leaves the
    success field dashed. These entries do not resolve its membrane orientation.
  accessed_at: '2026-12-28T08:23:46.805602Z'
- evidence_id: pterin-location-protein-list
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC13350749.1/41467_2026_72525_MOESM9_ESM.xlsx
  locator: Supplementary Data 7, Final from previous sheet, rows 3889, 4735 and 6662,
    A–J.
  snapshot_sha256: 8d3733c5e7eb5c35a0afdf56bd980f93ea41187648adf201bd5f47cdf9429549
  support: supports
  summary: The list assigns Fol2 to cytosol, Fol1 to mitochondria and cytosol, and
    Pho8 to vacuole. These labels provide context for the classification differences.
    They do not establish where pterins are dephosphorylated.
  accessed_at: '2026-12-28T08:23:46.807060Z'
- evidence_id: pterin-location-measured-profiles
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC6391909.1/mmc1.csv
  locator: Supplementary data 1, mmc1.csv, rows 255, 1860 and 2037. Compare the four
    groups of ten fractions described in the first row.
  snapshot_sha256: 98abb07c6d27a0dcf6f8b75dc6ea4060f6930c6ef6e4af17527673e5d94e17e2
  support: supports
  summary: P11491, P51601 and P53848 have profiles across the forty fraction columns.
    The measured intensities define the protein groups used for the comparison with
    the classifier results.
  accessed_at: '2026-12-28T08:23:46.808280Z'
- evidence_id: pterin-location-training-set
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC6391909.1/mmc2.xlsx
  locator: Supplementary data 2, Appendix 4.1, marker list, row 210.
  snapshot_sha256: b832649b693dbc25e467b4d6e7f10e1adeb8b940d4a47332492e60f2e04daea7
  support: supports
  summary: YDR481C was a vacuole marker. Neither Fol1 nor Fol2 is listed as a training
    protein. The distinction matters when assessing the matching vacuole calls for
    Pho8.
  accessed_at: '2026-12-28T08:23:46.808523Z'
- evidence_id: pterin-location-filtered
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC6391909.1/mmc4.xlsx
  locator: Supplementary data 4, Vacuole rows 10 and 50 and Nucleus row 16. Compare
    the filtered localization column with the Huh column.
  snapshot_sha256: ebb2e4f3c739a3f71707ea857c74b0708f22f023608b150345e56d0c37c47992
  support: supports
  summary: The filtered comparison retains the vacuolar assignments for Pho8 and Fol2
    and the nuclear assignment for Fol1. The microscopy comparison puts Fol2 in cytoplasm
    and nucleus and Fol1 in cytoplasm and mitochondria.
  accessed_at: '2026-12-28T08:23:46.808810Z'
- evidence_id: pterin-location-assay-list
  kind: primary_source
  reference: https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/09/PXD060102/Sample_list.xlsx
  locator: PRIDE PXD060102, Sample_list.xlsx, rows 2–7, A–E.
  snapshot_sha256: 35585203395673a6ca732277f8b284ae47c091ab6211cc7c384279677f761f2a
  support: supports
  summary: The samples numbered 14371, 14392 and 14394 are vacuoles. The paired IDs
    14370, 14393 and 14395 denote whole-cell preparations. The first two samples have
    Bj3505 names, and the remaining four have BY4741 names.
  accessed_at: '2026-12-28T08:23:46.809143Z'
- evidence_id: pterin-location-sample-assignment
  kind: primary_source
  reference: https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/09/PXD060102/sample_description.sdrf.txt
  locator: PRIDE PXD060102, sample_description.sdrf.txt, rows 2–7. Source name, strain,
    assay, data file and purification fields.
  snapshot_sha256: aba03b8eac345de730369308fb88f5e6259cec311e8bb4f711bb58d8d825b60d
  support: supports
  summary: Each file name, numeric assay, strain and purification label agrees with
    the sample list. Pairing by assay number resolves the direction of the three ratios
    despite the reversed text labels in the published worksheet. The summary strain
    discrepancy persists.
  accessed_at: '2026-12-28T08:23:46.809361Z'
- evidence_id: pterin-location-sample-integrity
  kind: primary_source
  reference: https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/09/PXD060102/checksum.txt
  locator: PRIDE PXD060102, checksum.txt, rows 4–5.
  snapshot_sha256: ac8f003963417e982b0cb751ea95331bd5fc53d58728dfedc9072a66c6ebcf73
  support: supports
  summary: The recorded checksums match the original Sample_list.xlsx and sample_description.sdrf.txt.
    These records document the mapping of sample IDs. They do not verify the identities
    of the physical samples.
  accessed_at: '2026-12-28T08:23:46.809496Z'
- evidence_id: pterin-assay-strains
  kind: primary_source
  reference: PMID:12221287
  locator: Materials and Methods, Yeast Strains and Culture Conditions. Compare the
    Figure 3A and 3B legends.
  summary: The strain list and panel A identify 971/6c as wild type and 971/6a as
    the fol2:HIS3 mutant. The panel B legend also calls 971/6a wild type. The extract
    comparison follows the WT and vector labels without assigning the WT bar to a
    particular isolate.
  snapshot_sha256: 4cbb66224eb4089d300df0e162bed1823d81d2a414490fd0fc3e17d00dd6ccfe
  support: context_only
  accessed_at: '2026-12-28T16:21:17.624960Z'
- evidence_id: pterin-assay-rescue
  kind: primary_source
  reference: PMID:12221287
  locator: Figure 3A, both plates and legend. Results, complementation and retransformation.
  summary: With folate supplied, all five sectors show growth. Without it, the wild
    type and the mutant expressing either full-length plant enzyme grew. The untransformed
    mutant and the mutant carrying the empty vector did not. The authors also report
    rescue upon retransformation.
  snapshot_sha256: 4cbb66224eb4089d300df0e162bed1823d81d2a414490fd0fc3e17d00dd6ccfe
  support: supports
  accessed_at: '2026-12-28T16:21:17.624960Z'
- evidence_id: pterin-assay-rate
  kind: primary_source
  reference: PMID:12221287
  locator: Figure 3B, WT, V, Le, At, Le-N and Le-C bars and legend. Results, activity
    in desalted extracts.
  summary: The WT bar is just above 5 pmol per minute per mg of protein. The full-length
    tomato and Arabidopsis enzymes gave higher activities in the mutant. The authors
    detected no activity in the empty-vector control or with either isolated tomato
    domain.
  snapshot_sha256: 4cbb66224eb4089d300df0e162bed1823d81d2a414490fd0fc3e17d00dd6ccfe
  support: supports
  accessed_at: '2026-12-28T16:21:17.624960Z'
- evidence_id: pterin-assay-gtp
  kind: primary_source
  reference: PMID:12221287
  locator: Materials and Methods, Protein Extraction and Analysis and GCHI Assays.
    Figure 3B–C.
  summary: The standard assay used 1 mM GTP with enzyme for one hour. The yeast extracts
    were clarified and desalted. The GTP concentration series in panel C tests the
    recombinant tomato enzyme.
  snapshot_sha256: 4cbb66224eb4089d300df0e162bed1823d81d2a414490fd0fc3e17d00dd6ccfe
  support: supports
  accessed_at: '2026-12-28T16:21:17.624960Z'
- evidence_id: pterin-assay-hydrolysis
  kind: primary_source
  reference: PMID:12221287
  locator: Materials and Methods, GCHI Assays, bracketed control after the oxidation
    protocol.
  summary: The authors report hydrolysis of dihydroneopterin triphosphate by phosphatases
    in yeast extracts during the reaction. They did not identify the enzyme, measure
    the released phosphate species or resolve the order of cleavage.
  snapshot_sha256: 4cbb66224eb4089d300df0e162bed1823d81d2a414490fd0fc3e17d00dd6ccfe
  support: supports
  accessed_at: '2026-12-28T16:21:17.624960Z'
- evidence_id: pterin-assay-cyclization
  kind: primary_source
  reference: PMID:12221287
  locator: Materials and Methods, GCHI Assays, control for the alkaline treatment.
    Results following Figure 3E.
  summary: Triphosphate remaining at the alkaline step can form a cyclic monophosphate
    that resists phosphatase. The authors used cyclization as a diagnostic for triphosphate.
    This cyclic product is chemically distinct from a linear 3′-phosphate.
  snapshot_sha256: 4cbb66224eb4089d300df0e162bed1823d81d2a414490fd0fc3e17d00dd6ccfe
  support: context_only
  accessed_at: '2026-12-28T16:21:17.624960Z'
- evidence_id: pterin-assay-workup
  kind: primary_source
  reference: PMID:12221287
  locator: Materials and Methods, GCHI Assays, quench, alkaline phosphatase treatment
    and fluorescence detection.
  summary: The investigators stopped the assay with an acidic iodine solution, then
    treated the oxidized sample with alkaline phosphatase. They quantified neopterin
    by fluorescence against a standard. This added phosphatase was part of the analytical
    procedure.
  snapshot_sha256: 4cbb66224eb4089d300df0e162bed1823d81d2a414490fd0fc3e17d00dd6ccfe
  support: supports
  accessed_at: '2026-12-28T16:21:17.624960Z'
- evidence_id: pterin-assay-spike
  kind: primary_source
  reference: PMID:12221287
  locator: Materials and Methods, GCHI Assays, recovery correction before the pterin
    standards.
  summary: The investigators added 7,8-dihydro-D-neopterin 3′-monophosphate before
    incubation to estimate recovery. They corrected the results for about 50% recovery.
    This addition does not show that yeast formed the monophosphate.
  snapshot_sha256: 4cbb66224eb4089d300df0e162bed1823d81d2a414490fd0fc3e17d00dd6ccfe
  support: context_only
  accessed_at: '2026-12-28T16:21:17.624960Z'
- evidence_id: pterin-assay-wt
  kind: primary_source
  reference: PMID:12221287
  locator: Figure 3D, N, WT and Le traces. Results, assay product after oxidation
    and dephosphorylation.
  summary: The processed WT and tomato samples gave peaks near the neopterin standard
    at about seven minutes. The readout does not distinguish the phosphorylation states
    present before sample processing.
  snapshot_sha256: 4cbb66224eb4089d300df0e162bed1823d81d2a414490fd0fc3e17d00dd6ccfe
  support: supports
  accessed_at: '2026-12-28T16:21:17.624960Z'
- evidence_id: pterin-assay-tomato
  kind: primary_source
  reference: PMID:12221287
  locator: Figure 3E, T and Le traces and legend. Results, direct product of the plant
    enzyme.
  summary: After chromatographic separation from endogenous phosphatases, the oxidized
    tomato enzyme product coeluted with neopterin triphosphate without added phosphatase
    treatment. This panel has no WT yeast trace.
  snapshot_sha256: 4cbb66224eb4089d300df0e162bed1823d81d2a414490fd0fc3e17d00dd6ccfe
  support: context_only
  accessed_at: '2026-12-28T16:21:17.624960Z'
- evidence_id: pterin-assay-neopterin
  kind: primary_source
  reference: PMID:17220358
  locator: Figure 7, NPt row and upper controls. See the Figure 6 legend for abbreviations
    and the yeast Results for serial growth.
  summary: The fol2 mutant grew when supplied with dihydroneopterin. The oxidized
    neopterin comparison lacked visible mutant growth, although wild type grew. Folinic
    acid also supported the mutant. Growth on the supplied dihydro form bypasses the
    proposed phosphate removals.
  snapshot_sha256: 3efb86e2722d1c5a5075a8d4370c95c1f6cb71596d09e6f4d7f5d7409439927e
  support: supports
  accessed_at: '2026-12-28T16:21:17.624960Z'
- evidence_id: pterin-assay-hydroxymethyl
  kind: primary_source
  reference: PMID:17220358
  locator: Figure 7, PtCH₂OH row. Results, Folate Synthesis from Dihydropterins or
    PtCH₂OH in Yeast.
  summary: Both reduced and oxidized hydroxymethylpterin supported growth of the fol2
    mutant. The authors infer reduction of the oxidized compound. These plates do
    not identify a reductase or measure the substrate bound by the Fol1 kinase.
  snapshot_sha256: 3efb86e2722d1c5a5075a8d4370c95c1f6cb71596d09e6f4d7f5d7409439927e
  support: supports
  accessed_at: '2026-12-28T16:21:17.624960Z'
- evidence_id: pterin-assay-conditions
  kind: primary_source
  reference: PMID:17220358
  locator: Figure 7, yeast growth conditions and replication in the legend.
  summary: The experiment compared four independent mutant clones with wild type after
    two successive streaks. The medium contained ascorbate and dithiothreitol and
    the plates were incubated under nitrogen. The endpoint was growth under these
    reducing conditions.
  snapshot_sha256: 3efb86e2722d1c5a5075a8d4370c95c1f6cb71596d09e6f4d7f5d7409439927e
  support: context_only
  accessed_at: '2026-12-28T16:21:17.624960Z'
- evidence_id: pterin-assay-formyl
  kind: primary_source
  reference: PMID:17220358
  locator: Figure 7, PtCHO row, and the last sentences of the yeast Results.
  summary: The reduced aldehyde supported mutant growth. The photographed oxidized
    aldehyde condition shows no comparable growth. The authors mention occasional
    growth with the oxidized compound in other experiments. This variability limits
    inference from a single plate.
  snapshot_sha256: 3efb86e2722d1c5a5075a8d4370c95c1f6cb71596d09e6f4d7f5d7409439927e
  support: context_only
  accessed_at: '2026-12-28T16:21:17.624960Z'
- evidence_id: pterin-assay-extracts
  kind: primary_source
  reference: PMID:12221287
  locator: Figure 3A–B, sectors and bars. Compare the genotype list and caption.
  summary: The full-length tomato and Arabidopsis constructs support growth without
    added folate. Their bars are approximately 11 and 21 pmol per minute per mg of
    protein. The WT control is near 5.5. The values are visual estimates from a plot
    of means with standard errors for three replicates. They cannot be assigned to
    equivalent amounts of purified enzyme.
  snapshot_sha256: 39a2994cce2c08b5a3894ed6f575674a35af31a3a41cde814a13f9674d392608
  support: supports
  accessed_at: '2026-12-28T16:21:17.624960Z'
- evidence_id: pterin-assay-chromatograms
  kind: primary_source
  reference: PMID:12221287
  locator: Figure 3D and E, labeled traces, standards and separate time axes.
  summary: Panel D compares processed WT, Le and neopterin traces near seven minutes.
    Panel E compares only Le and the triphosphate standard between two and three minutes.
    An intact yeast triphosphate peak cannot be read from panel E.
  snapshot_sha256: 39a2994cce2c08b5a3894ed6f575674a35af31a3a41cde814a13f9674d392608
  support: supports
  accessed_at: '2026-12-28T16:21:17.624960Z'
- evidence_id: pterin-assay-genotypes
  kind: primary_source
  reference: PMID:17220358
  locator: Materials and Methods, Escherichia coli and Yeast Strains. Compare the
    strain list in the 2002 assay paper.
  summary: The later study also lists 971/6c without the disruption and 971/6a with
    fol2:HIS3. The genotype lists support the growth comparison. They cannot resolve
    the conflicting WT designation on the earlier extract panel.
  snapshot_sha256: 3efb86e2722d1c5a5075a8d4370c95c1f6cb71596d09e6f4d7f5d7409439927e
  support: context_only
  accessed_at: '2026-12-28T16:21:17.624960Z'
- evidence_id: pterin-assay-plate
  kind: primary_source
  reference: PMID:17220358
  locator: Figure 7, upper rescue controls and NPt, MPt, PtCH₂OH, Pte and PtCHO rows.
    Compare the yeast Results.
  summary: The mutant streaks are visible in all five dihydro rows. Among the photographed
    oxidized compounds, clear mutant growth is confined to the hydroxymethyl row.
    The WT streaks are visible in the oxidized column throughout. The comparison measures
    growth and does not identify a transport or reduction enzyme.
  snapshot_sha256: 9d88bfeb39416eef41bb8f90af2d925885cf0300140a8e41650ceaf0d17fb29a
  support: supports
  accessed_at: '2026-12-28T16:21:17.624960Z'
- evidence_id: pterin-assay-folio
  kind: primary_source
  reference: PMID:15169867
  locator: Materials and Methods, reagents and aldolase assay. Figure 1 legend and
    Table 3, yeast rows.
  summary: The investigators started the aldolase assay with purchased free dihydroneopterin.
    Activity was below the detection limit in the fol1 deletion extract and rose with
    Fol1 overexpression. The scheme suggests Pho8 upstream. The aldolase experiment
    did not supply the triphosphate to test that suggestion.
  snapshot_sha256: 5303b1a517fdf4b6fa0e80173641c7a9d97e30c338b9009b661c8f8dac1267a8
  support: supports
  accessed_at: '2026-12-28T16:21:17.624960Z'
- evidence_id: pterin-assay-chebi
  kind: database
  reference: CHEBI:58762
  locator: ChEBI release 255, CHEBI:58762 label, empirical formula and charge. Compare
    the two linear phosphate edges in the maintained record.
  summary: The linear dianion has formula C9H12N5O7P and charge −2. It cancels with
    coefficient one on summing the two modeled reactions. The alkaline cyclization
    control did not identify this intermediate.
  snapshot_sha256: 522dc9f4a0ff436781b46363a5528254905c4c30a75e62ea2118f24753ee8f1d
  support: context_only
  accessed_at: '2026-12-28T16:21:17.624960Z'
- evidence_id: pterin-assay-equations
  kind: database
  reference: BiGG:iMM904
  locator: Zero-based reactions 73 and 1319, metabolites, lower bounds and gene rules.
    Compare native edges for both GO-CAM hydrolyses.
  summary: The two steps consume two waters and yield one diphosphate, one orthophosphate
    and one proton along with the free pterin. Reaction PPA consumes a diphosphate
    and water and yields two orthophosphates and one proton. The sum is identical
    to AKP1 for every metabolite and charge. This is a stoichiometric comparison.
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: context_only
  accessed_at: '2026-12-28T16:21:17.624960Z'
- evidence_id: pterin-assay-rules
  kind: database
  reference: BiGG:iMM904
  locator: Zero-based reactions 73, 1319 and 1320. Gene rows 338, 648 and 651 and
    compartment suffixes.
  summary: AKP1 uses YDR481C, PHO8. The cytosolic PPA rule specifies YBR011C, IPP1.
    PPAm uses mitochondrial metabolites and YMR267W, PPA2. The mitochondrial equation
    cannot be substituted in the cytosolic balance without specifying transport.
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: context_only
  accessed_at: '2026-12-28T16:21:17.624960Z'
- evidence_id: pterin-assay-ipp
  kind: primary_source
  reference: PMID:23479727
  locator: Pages 13083 and 13085, strain and assay methods, Figure 1A–B and legend.
  summary: YPC3 is a W303-1a derivative with conditional IPP1 expression. The release
    assay used inorganic diphosphate. The authors subtracted activity remaining with
    fluoride. Activity decreased on both glucose regimens while the galactose control
    retained activity. They did not test pterin phosphates.
  snapshot_sha256: 0485453a314f78c93277f64b51312d3417d1f654e46cdd15a3398c00da424fe6
  support: context_only
  accessed_at: '2026-12-28T16:21:17.624960Z'
- evidence_id: pterin-assay-timing
  kind: primary_source
  reference: PMID:23479727
  locator: Pages 13083–13085, Cell Extracts and Enzymatic Assays, Results on Ipp1
    depletion, Figure 1B, both square symbols at six hours.
  summary: The text describes undetectable activity at six hours on glucose, but both
    plotted means are above zero at that time. The legend describes whole lysates
    and the methods describe fractions enriched for cytosol. The direction of the
    change is clear. The exact time of activity loss and fraction purity are uncertain.
  snapshot_sha256: 0485453a314f78c93277f64b51312d3417d1f654e46cdd15a3398c00da424fe6
  support: context_only
  accessed_at: '2026-12-28T16:21:17.624960Z'
- evidence_id: pho8-study-pep4
  reference: UniProtKB:P07267
  kind: authority
  locator: '#/organism/taxonId, #/genes/0, #/proteinDescription/recommendedName and
    #/uniProtKBCrossReferences/38.'
  summary: The reviewed yeast entry maps PEP4 at YPL154C to SGD S000006075 in S288C
    (taxon 559292). Its recommended protein name is Saccharopepsin.
  snapshot_sha256: d351c2047fe3314c46b441ee7e5b85f56b199b36e34a337686c1227a22c2e944
  accessed_at: '2026-12-28T21:00:53.699121Z'
  support: supports
- evidence_id: pho8-study-zrc1
  reference: UniProtKB:P20107
  kind: authority
  locator: '#/organism/taxonId, #/genes/0, #/proteinDescription/recommendedName and
    #/uniProtKBCrossReferences/22.'
  summary: The reviewed yeast entry maps ZRC1 at YMR243C to SGD S000004856 in S288C
    (taxon 559292). Its recommended protein name is Vacuolar zinc transporter ZRC1.
  snapshot_sha256: 99bc70b90e8acd84a6c7daf32c0fccc9b93e4951137dfcda41fa641d791f2a5e
  accessed_at: '2026-12-28T21:00:53.699121Z'
  support: supports
- evidence_id: pho8-study-cot1
  reference: UniProtKB:P32798
  kind: authority
  locator: '#/organism/taxonId, #/genes/0, #/proteinDescription/recommendedName and
    #/uniProtKBCrossReferences/22.'
  summary: The reviewed yeast entry maps COT1 at YOR316C to SGD S000005843 in S288C
    (taxon 559292). Its recommended protein name is Vacuolar zinc transporter COT1.
  snapshot_sha256: f837bcc3f4da809d3bf58583b948a235abbdf1adfb27bf650f0bc0ee0094059e
  accessed_at: '2026-12-28T21:00:53.699121Z'
  support: supports
- evidence_id: pho8-study-vps4
  reference: UniProtKB:P52917
  kind: authority
  locator: '#/organism/taxonId, #/genes/0, #/proteinDescription/recommendedName and
    #/uniProtKBCrossReferences/47.'
  summary: The reviewed yeast entry maps VPS4 at YPR173C to SGD S000006377 in S288C
    (taxon 559292). Its recommended protein name is Vacuolar protein sorting-associated
    protein 4.
  snapshot_sha256: 1c21ec9d43901eb7299891de3aecd4f1cc9756e005906c44ccc47152fce1a509
  accessed_at: '2026-12-28T21:00:53.699121Z'
  support: supports
- evidence_id: pho8-study-protease
  reference: UniProtKB:P07267
  kind: authority
  locator: '#/comments/0/texts and #/comments/2/subcellularLocations/0.'
  summary: The reviewed entry places the aspartyl protease Pep4 in the vacuole and
    describes its role in processing other vacuolar proteases.
  snapshot_sha256: d351c2047fe3314c46b441ee7e5b85f56b199b36e34a337686c1227a22c2e944
  accessed_at: '2026-12-28T21:00:53.699121Z'
  support: supports
- evidence_id: pho8-study-zrc-membrane
  reference: UniProtKB:P20107
  kind: authority
  locator: '#/comments/3/subcellularLocations/0 and #/comments/0/texts/0.'
  summary: UniProt places Zrc1 in the vacuole membrane and describes zinc transport
    into the vacuole. The location carries experimental evidence. The multipass topology
    is a sequence prediction.
  snapshot_sha256: 99bc70b90e8acd84a6c7daf32c0fccc9b93e4951137dfcda41fa641d791f2a5e
  accessed_at: '2026-12-28T21:00:53.699121Z'
  support: supports
- evidence_id: pho8-study-cot-membrane
  reference: UniProtKB:P32798
  kind: authority
  locator: '#/comments/3/subcellularLocations/0 and #/comments/0/texts/0.'
  summary: UniProt places Cot1 in the vacuole membrane and describes zinc transport
    into the vacuole. The location carries experimental evidence. The multipass topology
    is a sequence prediction.
  snapshot_sha256: f837bcc3f4da809d3bf58583b948a235abbdf1adfb27bf650f0bc0ee0094059e
  accessed_at: '2026-12-28T21:00:53.699121Z'
  support: supports
- evidence_id: pho8-study-sorting
  reference: UniProtKB:P52917
  kind: authority
  locator: '#/comments/0/texts/0.'
  summary: The reviewed yeast record assigns Vps4 a role in multivesicular body sorting
    and transport from the prevacuolar compartment.
  snapshot_sha256: 1c21ec9d43901eb7299891de3aecd4f1cc9756e005906c44ccc47152fce1a509
  accessed_at: '2026-12-28T21:00:53.699121Z'
  support: supports
- evidence_id: pho8-study-strains
  reference: PMID:19298366
  kind: primary_source
  locator: Experimental Procedures, yeast strains. Compare Figures 1, 2, 6 and 7.
  summary: WQY11 carries the pep4 disruption in CM100. CM102 and CM103 are the respective
    zrc1 and cot1 single mutants in that background. CM137 carries both disruptions.
  snapshot_sha256: 405f7a0fa293b9476b3f55649f47e22b5cb3f422a72cc1620b9e212aaf988f42
  accessed_at: '2026-12-28T21:00:53.699121Z'
  support: context_only
- evidence_id: pho8-study-precursor
  reference: PMID:19298366
  kind: primary_source
  locator: Results on Pho8 turnover, Figure 2A–C. Compare Figure 1A.
  summary: After shutting off expression, Pho8 signal declined faster at low zinc.
    In pep4 cells, the authors detected only precursor, with little change across
    zinc levels. They note that several proteases depend on Pep4 for maturation.
  snapshot_sha256: 405f7a0fa293b9476b3f55649f47e22b5cb3f422a72cc1620b9e212aaf988f42
  accessed_at: '2026-12-28T21:00:53.699121Z'
  support: supports
- evidence_id: pho8-study-pellet
  reference: PMID:2676517
  kind: primary_source
  locator: Figure 3, p. 2243, and Figures 5–6, pp. 2244–2245.
  summary: Mature Pho8 in SEY2101 and precursor in the pep4 derivative both partitioned
    into the membrane pellet. The mature form retained its N terminus. The authors
    inferred processing at the C terminus.
  snapshot_sha256: 45ceb6665c451e5ade4b47ccd3c5fa349cfdf665cf588176c151c186d639d564
  accessed_at: '2026-12-28T21:00:53.699121Z'
  support: supports
- evidence_id: pho8-study-bypass
  reference: PMID:19298366
  kind: primary_source
  locator: Results and Figure 8A–B, full-length Pho8 and Pho8ΔC22. The two plots in
    B have different scales.
  summary: Deleting the 22 C-terminal residues removed the inhibitory segment. The
    shortened protein gave zinc-responsive phosphatase activity in pep4 cells, where
    the full-length construct gave little activity. The pep4 signal for the shortened
    protein remained below that in wild type.
  snapshot_sha256: 405f7a0fa293b9476b3f55649f47e22b5cb3f422a72cc1620b9e212aaf988f42
  accessed_at: '2026-12-28T21:00:53.699121Z'
  support: supports
- evidence_id: pho8-study-truncated
  reference: PMID:19298366
  kind: primary_source
  locator: Figure 8C, pPHO8-ΔC22. Compare Figure 6A.
  summary: The C-terminal deletion retained a strong response to zinc. In zinc-replete
    cells loss of both Zrc1 and Cot1 still reduced the activity of this construct.
    Loss of Msc2 and Zrg17 together had little effect in cells retaining Zrc1 and
    Cot1.
  snapshot_sha256: 405f7a0fa293b9476b3f55649f47e22b5cb3f422a72cc1620b9e212aaf988f42
  accessed_at: '2026-12-28T21:00:53.699121Z'
  support: supports
- evidence_id: pho8-study-pair
  reference: PMID:19298366
  kind: primary_source
  locator: Results and Figure 6A–B, pGAL1-PHO8. Compare the single, double and quadruple
    mutants.
  summary: With ample zinc, either single mutant retained near-control activity. The
    authors report about 30% of control activity in the zrc1 cot1 double mutant. Additional
    loss of Msc2 and Zrg17 did not eliminate the residual activity.
  snapshot_sha256: 405f7a0fa293b9476b3f55649f47e22b5cb3f422a72cc1620b9e212aaf988f42
  accessed_at: '2026-12-28T21:00:53.699121Z'
  support: supports
- evidence_id: pho8-study-normalized
  reference: PMID:19298366
  kind: primary_source
  locator: Figure 7A–C, expression adjustment and normalization to m1 plus m2.
  summary: Under zinc-replete conditions, the double mutant showed lower activity
    than wild type after adjustment for mature Pho8. Zinc plus pyrithione raised normalized
    activity toward the wild-type value. The analysis combined both mature forms.
  snapshot_sha256: 405f7a0fa293b9476b3f55649f47e22b5cb3f422a72cc1620b9e212aaf988f42
  accessed_at: '2026-12-28T21:00:53.699121Z'
  support: supports
- evidence_id: pho8-study-nterm
  reference: PMID:19298366
  kind: primary_source
  locator: Figure 9A–C and E, Pho8ΔN60 and Pho8ΔN60ΔC22.
  summary: The ΔN60 reporter retains the C-terminal inhibitory region. With zinc and
    nitrogen present, the construct lacking both termini showed more activity than
    ΔN60. The authors could not resolve a processed ΔN60 band on the blot after nitrogen
    withdrawal.
  snapshot_sha256: 405f7a0fa293b9476b3f55649f47e22b5cb3f422a72cc1620b9e212aaf988f42
  accessed_at: '2026-12-28T21:00:53.699121Z'
  support: supports
- evidence_id: pho8-study-withdrawal
  reference: PMID:19298366
  kind: primary_source
  locator: Figure 9C–D and Results on cytosolic Pho8ΔN60ΔC22.
  summary: The doubly truncated reporter had appreciable initial activity in both
    backgrounds in panel D. Nitrogen withdrawal increased activity in wild type. The
    zrc1 cot1 mutant lacked this increase. The test did not identify the active compartment
    of each molecule.
  snapshot_sha256: 405f7a0fa293b9476b3f55649f47e22b5cb3f422a72cc1620b9e212aaf988f42
  accessed_at: '2026-12-28T21:00:53.699121Z'
  support: supports
- evidence_id: pho8-study-reporter
  reference: PMID:19298366
  kind: primary_source
  locator: Experimental Procedures, alkaline phosphatase activity assay. Compare Figures
    6–9.
  summary: The alkaline phosphatase readout used p-nitrophenyl phosphate in permeabilized
    cells. It does not measure dephosphorylation of a pterin or zinc occupancy of
    either mature form.
  snapshot_sha256: 405f7a0fa293b9476b3f55649f47e22b5cb3f422a72cc1620b9e212aaf988f42
  accessed_at: '2026-12-28T21:00:53.699121Z'
  support: context_only
- evidence_id: pho8-study-total
  reference: PMID:10856230
  kind: primary_source
  locator: Figure 8A (cdd305f8), CM100–107, ZRT3-positive and zrt3 backgrounds.
  summary: Atomic absorption measurements showed less cell-associated zinc in each
    single mutant and the lowest amounts with both ZRC1 and COT1 disrupted. The additional
    accumulation seen on loss of ZRT3 largely disappeared in the double transporter
    mutant.
  snapshot_sha256: 55395808cdb43cfa9e43ed086d2c278e40ea1543a7a763ffade3e2cdbdca655f
  accessed_at: '2026-12-28T21:00:53.699121Z'
  support: supports
- evidence_id: pho8-study-vesicles
  reference: PMID:12161436
  kind: primary_source
  locator: '#/resultList/result/0/abstractText, vacuolar membrane vesicles.'
  summary: The authors measured a ZRC1-dependent zinc transport activity in yeast
    vacuolar membrane vesicles. They also measured residual transport independent
    of both Zrc1 and Cot1. The vesicle assay does not assign this residual component
    to Cot1.
  snapshot_sha256: f097cda482f02e82e691dcbe0c7ca56f53d4d165bb15c86584c082a26ba08ed7
  accessed_at: '2026-12-28T21:00:53.699121Z'
  support: supports
- evidence_id: pho8-study-storage
  reference: PMID:17526722
  kind: primary_source
  locator: '#/resultList/result/0/abstractText, fractionation and X-ray microanalysis.'
  summary: The authors report a joint requirement for Zrc1 and Cot1 in vacuolar zinc
    uptake during steady growth. Other transporters contributed when cells received
    zinc after zinc limitation.
  snapshot_sha256: a6f4c05c632296469aaab630dd8f27166c3e23a32bc188872e75da79da69b0ac
  accessed_at: '2026-12-28T21:00:53.699121Z'
  support: supports
- evidence_id: pho8-study-endogenous
  reference: PMID:25902403
  kind: primary_source
  locator: Materials and methods, yeast strains and Pho8 assays. Compare Figure 5B–C.
  summary: The study used the SEY6210 background for Figure 5. The fluorigenic assay
    measured endogenous soluble Pho8. The authors separately assayed an engineered
    Pho8Δ60 reporter in strains from a different background.
  snapshot_sha256: 6ce227e33cd092924800f94d52a2e82d8e421956a82f8c08aa1b57bbd9847aef
  accessed_at: '2026-12-28T21:00:53.699121Z'
  support: supports
- evidence_id: pho8-study-mutants
  reference: DOI:10.7554/eLife.07736.023
  kind: primary_source
  locator: Blatt1, A4–B16 and A40–B40. Compare the strain exceptions in the article
    methods.
  summary: MBY3 and MBY4 carry vps4 disruptions in SEY6210 and SEY6210.1, respectively.
    TVY614 carries pep4, prc1 and prb1 disruptions in SEY6210. Rows 15–16 list the
    separate PHO8Δ60 reporter strains. The table alone does not assign a single vps4
    isolate to each panel.
  snapshot_sha256: 65be7093dfcf038b2500cb062cdc8075dcadf20f89a73ed8aa6ed7170e6e187b
  accessed_at: '2026-12-28T21:00:53.699121Z'
  support: context_only
- evidence_id: pho8-study-triple
  reference: PMID:25902403
  kind: primary_source
  locator: Figure 5B, lane 1, and Figure 5C, left group.
  summary: The pep4 prb1 prc1 triple mutant retained precursor. The authors detected
    neither maturation nor soluble activity. This comparison removes three peptidases
    together.
  snapshot_sha256: 6ce227e33cd092924800f94d52a2e82d8e421956a82f8c08aa1b57bbd9847aef
  accessed_at: '2026-12-28T21:00:53.699121Z'
  support: supports
- evidence_id: pho8-study-processing
  reference: PMID:25902403
  kind: primary_source
  locator: Figure 5B, lanes 2–5, and Results on the production of soluble Pho8.
  summary: Cells lacking Vps4 still formed mature membrane Pho8. During starvation
    the soluble band increased much less than in wild type. The authors attribute
    release of soluble Pho8 to a second, unidentified proteolytic activity in the
    vacuole.
  snapshot_sha256: 6ce227e33cd092924800f94d52a2e82d8e421956a82f8c08aa1b57bbd9847aef
  accessed_at: '2026-12-28T21:00:53.699121Z'
  support: supports
- evidence_id: pho8-study-activity
  reference: PMID:25902403
  kind: primary_source
  locator: Figure 5C, rich medium and three hours of starvation. Compare the atg8
    and atg5 controls.
  summary: Within three hours, soluble Pho8 activity rose at least fivefold in wild
    type and roughly twofold from a lower baseline in the vps4 mutant. Both autophagy
    mutants retained an early increase. The values are relative activities, with four
    replicates.
  snapshot_sha256: 6ce227e33cd092924800f94d52a2e82d8e421956a82f8c08aa1b57bbd9847aef
  accessed_at: '2026-12-28T21:00:53.699121Z'
  support: supports
- evidence_id: pho8-study-sorting-control
  reference: PMID:25902403
  kind: primary_source
  locator: Figure 5D and legend, Figure 5 supplement 1C and Results on Vps10 overexpression.
  summary: Extra Vps10 raised soluble Pho8 activity in vps4 cells to about 80% of
    the control in rich medium. A large deficit remained after three hours of starvation.
    The control in panels D and E carried a multicopy VPS10 plasmid in a vps10 deletion
    strain.
  snapshot_sha256: 6ce227e33cd092924800f94d52a2e82d8e421956a82f8c08aa1b57bbd9847aef
  accessed_at: '2026-12-28T21:00:53.699121Z'
  support: context_only
- evidence_id: pho8-study-tagged
  reference: PMID:25902403
  kind: primary_source
  locator: Figure 5E, Pep4-GFP and FM4-64, rich medium and four hours of starvation.
    See also Results on hydrolase sorting.
  summary: Pep4-GFP signal occupied the vacuole lumen in the control. In vps4 cells
    the authors detected the fusion in both the vacuole lumen and class E compartments.
    Delivery to the vacuole persisted.
  snapshot_sha256: 6ce227e33cd092924800f94d52a2e82d8e421956a82f8c08aa1b57bbd9847aef
  accessed_at: '2026-12-28T21:00:53.699121Z'
  support: supports
- evidence_id: pho8-study-pho8-ratio
  reference: DOI:10.7554/eLife.07736.019
  kind: primary_source
  locator: Sheet1, A1–H4 and A2496–H2496. Compare Figure 5A.
  summary: The PHO8 row (YDR481C) reports normalized log2 starvation-to-rich ratios
    of 0.683483 in wild type and 0.163591 in vps4 cells. The row lists five and four
    unique peptides, respectively. Neither significance column is marked. These measurements
    pool Pho8 forms.
  snapshot_sha256: f5a5226938c509568f4b40059391f01674ed1a973ed45903a3ea0cb356d93f6e
  accessed_at: '2026-12-28T21:00:53.699121Z'
  support: context_only
- evidence_id: pho8-study-pep4-ratio
  reference: DOI:10.7554/eLife.07736.019
  kind: primary_source
  locator: Sheet1, A1–H4 and A2563–H2563. Compare Figure 5A.
  summary: The PEP4 row (YPL154C) gives normalized log2 starvation-to-rich ratios
    of 0.962266 in wild type and 0.370322 in vps4 cells, with 14 and 11 unique peptides.
    Only the wild-type change is marked significant. The flags concern changes within
    each genotype.
  snapshot_sha256: f5a5226938c509568f4b40059391f01674ed1a973ed45903a3ea0cb356d93f6e
  accessed_at: '2026-12-28T21:00:53.699121Z'
  support: context_only
- reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9473/2741694/d68521af809e/nihms141593f2.jpg
  locator: PMID:19298366, Figure 2A–C. Compare the three Pho8 bands with the Pgk1
    loading control.
  summary: The pep4 lanes retain one upper band across zinc conditions. The chase
    and the steady-state comparison test different effects. Loss of the precursor
    band can reflect maturation as well as degradation.
  kind: primary_source
  snapshot_sha256: a72fd5281184b6691af895c47a14078dbe2b2808f54a3bd2d46b6c8646231aea
  evidence_id: pho8-check-precursor
  support: context_only
  accessed_at: '2026-12-28T21:00:53.699121Z'
- reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9473/2741694/883ee89d0b5e/nihms141593f6.jpg
  locator: PMID:19298366, Figure 6A and B. The panels compare activity in the indicated
    genotypes.
  summary: The high-zinc bars for the single mutants lie close to wild type. The double
    and quadruple mutants retain measurable activity across the upper range. The panel
    gives no evidence of direct binding between a transporter and Pho8.
  kind: primary_source
  snapshot_sha256: 7abbbd398b9c3ce4aee7a04096608568209c554b2c28fbc6849a8eef74472043
  evidence_id: pho8-check-double
  support: context_only
  accessed_at: '2026-12-28T21:00:53.699121Z'
- reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9473/2741694/2dde1260e143/nihms141593f8.jpg
  locator: PMID:19298366, Figure 8A–C. Compare the scales in panel B and the transporter
    pairs in C.
  summary: The pep4 axis in B runs to 50 and the wild-type axis to 250. Removing the
    tail permits zinc-responsive activity in pep4 cells without restoring the wild-type
    magnitude. The transmembrane region remains in this construct.
  kind: primary_source
  snapshot_sha256: 903a6574b948730545e346a0a895c1aa53ad85b788ab07539751a47ac58ec1d9
  evidence_id: pho8-check-tail
  support: context_only
  accessed_at: '2026-12-28T21:00:53.699121Z'
- reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a5e9/203372/8a3e2eb3fca6/cdd305f8.jpg
  locator: PMID:10856230, Figure 8A and B. Compare the two ZRT3 backgrounds.
  summary: Panel A measures zinc per cell number. In each ZRT3 background the double
    mutant has less cell-associated zinc than either single mutant. Panel B measures
    a transcriptional response. Neither reports occupancy of Pho8.
  kind: primary_source
  snapshot_sha256: f96514e3875736318e30ac25c263e481cea531a2db389bbec44d38c1127d55bf
  evidence_id: pho8-check-cells
  support: context_only
  accessed_at: '2026-12-28T21:00:53.699121Z'
- reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC4424281.1/elife07736f005.jpg
  locator: PMID:25902403, Figure 5B–E. Compare bands p, m and s with the three time
    points in panel C.
  summary: The mutant retains the mature membrane band while wild type accumulates
    a strong soluble band. The plot puts wild type in rich medium at one. The fold
    changes compare each genotype with its own baseline. The Pep4 fusion images at
    four hours are separate from the three-hour protein comparison.
  kind: primary_source
  snapshot_sha256: 5201dbf8321cf71fa348e36265a0697ec7feaf780b725adc988bd00788b359d1
  evidence_id: pho8-check-soluble
  support: context_only
  accessed_at: '2026-12-28T21:00:53.699121Z'
- reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC4424281.1/elife07736fs005.jpg
  locator: PMID:25902403, Figure 5 supplement 1A–C, particularly the Pho8 series in
    C.
  summary: The authors distinguish precursor, mature and soluble Pho8 on the blot.
    The Vps10 comparison also examines other hydrolases. The sorting reporter in B
    uses a Prc1 signal and cannot itself localize Pho8.
  kind: primary_source
  snapshot_sha256: 1d8b76929f186653458e7289eadd2f35fd5451e95cf8dd712fe8551486cb79e4
  evidence_id: pho8-check-control
  support: context_only
  accessed_at: '2026-12-28T21:00:53.699121Z'
- reference: PMID:19298366
  locator: Figure 7B–C, paired blots and activities after expression adjustment.
  summary: The high-zinc bar for the double mutant is still lower after normalization.
    The ionophore narrows that difference. This does not separate m1 from m2 or measure
    metal on either form.
  kind: primary_source
  snapshot_sha256: 405f7a0fa293b9476b3f55649f47e22b5cb3f422a72cc1620b9e212aaf988f42
  evidence_id: pho8-check-ionophore
  support: context_only
  accessed_at: '2026-12-28T21:00:53.699121Z'
- reference: PMID:19298366
  locator: Figure 9A–E, including time zero in D and the mobility controls in E.
  summary: The double transporter mutant starts above wild type in panel D. The distinguishing
    observation is the increase after nitrogen withdrawal in wild type. The reporter
    lacks 60 N-terminal and 22 C-terminal residues. No identity with a native soluble
    form follows.
  kind: primary_source
  snapshot_sha256: 405f7a0fa293b9476b3f55649f47e22b5cb3f422a72cc1620b9e212aaf988f42
  evidence_id: pho8-check-cytosol
  support: context_only
  accessed_at: '2026-12-28T21:00:53.699121Z'
- reference: BiGG:iMM904
  locator: Reactions 73, 1319 and 1320, genes 338, 648 and 651. Compare the charged
    molecules with the two GO-CAM balances.
  summary: The net AKP1 balance equals the sum of the two model hydrolyses plus cytosolic
    diphosphate hydrolysis. Only AKP1 lists PHO8. The other two gene rules identify
    IPP1 and PPA2. This algebra does not identify a pterin substrate of any of the
    three proteins.
  kind: database
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  evidence_id: pho8-check-balances
  support: context_only
  accessed_at: '2026-12-28T21:00:53.699121Z'
- reference: PMID:12221287
  locator: GCHI assay methods, endogenous hydrolysis and added alkaline phosphatase.
    Compare the yeast extract assay with the isolated plant protein.
  summary: The yeast extract observation can accommodate multiple enzymes. The added
    phosphatase acted after oxidation. None of the zinc, sorting or cleavage comparisons
    identifies the enzyme acting on the original yeast product.
  kind: primary_source
  snapshot_sha256: 4cbb66224eb4089d300df0e162bed1823d81d2a414490fd0fc3e17d00dd6ccfe
  evidence_id: pho8-check-extract
  support: context_only
  accessed_at: '2026-12-28T21:00:53.699121Z'
- kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/397 and #/reactions/396, metabolites, lower and upper bounds
    and annotations for DNTPPA and DNMPPA.'
  summary: The reconstruction includes a two-step route alongside AKP1. DNTPPA produces
    the monophosphate and diphosphate. DNMPPA consumes the monophosphate and yields
    free dihydroneopterin and orthophosphate. Both balances match the corresponding
    GO-CAM hydrolyses.
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  evidence_id: pho8-model-split
  support: context_only
  accessed_at: '2026-12-28T21:00:53.699121Z'
- kind: database
  reference: BiGG:iMM904
  locator: '#/metabolites/412 and the dhpmp_c coefficients in reactions 397 and 396.'
  summary: The shared model species is cytosolic dhpmp_c, with formula C9H12N5O7P
    and charge −2. The list of cross-references includes CHEBI:58762. Agreement of
    the formula and charge cannot establish the intermediate in a yeast cell.
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  evidence_id: pho8-model-intermediate
  support: context_only
  accessed_at: '2026-12-28T21:00:53.699121Z'
- kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/397/gene_reaction_rule, #/reactions/396/gene_reaction_rule,
    #/genes/126 and #/reactions/73.'
  summary: DNTPPA has a blank gene rule. DNMPPA lists YDL100C, named GET3 with synonym
    ARR4 and SGD identifier S000002258. The separate AKP1 rule assigns YDR481C. These
    are reconstruction choices. They do not name the two anonymous GO-CAM protein
    instances.
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  evidence_id: pho8-model-rules
  support: context_only
  accessed_at: '2026-12-28T21:00:53.699121Z'
- kind: authority
  reference: UniProtKB:Q12154
  locator: 'Reviewed entry 212, #/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/45
    and #/comments/0.'
  summary: Q12154 maps GET3, also named ARR4, to YDL100C and SGD S000002258 in S288C.
    The entry describes an ATPase involved in delivering tail-anchored proteins to
    the endoplasmic reticulum.
  snapshot_sha256: 335bcfb7efc1db7f4faba9797a9651e495f3d777a878499d5a1f61b84ff2e0b8
  evidence_id: pho8-model-identity
  support: context_only
  accessed_at: '2026-12-28T21:00:53.699121Z'
- kind: primary_source
  reference: PMID:23610396
  locator: PMC3651441, final paragraph of the Introduction, Results on Figures 2 and
    5 and ATPase assay methods.
  summary: The authors measured hydrolysis of ATP by yeast Get3, including a comparison
    with the Get3–Sbh1 complex. The radiolabeled substrate was ATP. These measurements
    cannot establish or exclude hydrolysis of dihydroneopterin monophosphate.
  snapshot_sha256: 8997c061d9d80ee50b5880867db718b28ec150715eda08ec3e786ffeff7af277
  evidence_id: pho8-model-substrate
  support: context_only
  accessed_at: '2026-12-28T21:00:53.699121Z'
- evidence_id: fol2-separate
  kind: database
  reference: BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json
  locator: 'BiGG iND750 JSON, #/reactions/665 and #/reactions/664, metabolites, bounds
    and gene_reaction_rule.'
  summary: The cytosolic DNTPPA equation releases diphosphate and the monophosphate
    intermediate. Its gene rule is empty. DNMPPA consumes the monophosphate, releasing
    orthophosphate and free dihydroneopterin. Only DNMPPA lists YDL100C.
  snapshot_sha256: 878997a0a205e9a559642142c5085dcbd1d1e05b116c60032783e539b6ea39dd
  support: supports
  accessed_at: '2026-12-29T03:14:08.289076Z'
- evidence_id: fol2-gene
  kind: database
  reference: BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json
  locator: 'BiGG iND750 JSON, #/genes/239 and #/metabolites/658. Compare #/reactions/664.'
  summary: The model names YDL100C as GET3 with synonym ARR4 and SGD identifier S000002258.
    The DNMPPA substrate dhpmp_c has formula C9H12N5O7P and includes a cross-reference
    to CHEBI:58762. These annotations do not establish a substrate of the yeast protein.
  snapshot_sha256: 878997a0a205e9a559642142c5085dcbd1d1e05b116c60032783e539b6ea39dd
  support: supports
  accessed_at: '2026-12-29T03:14:08.289076Z'
- evidence_id: fol2-net
  kind: database
  reference: BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json
  locator: 'BiGG iND750 JSON, #/reactions/487 and #/genes/241. Compare #/reactions/664
    and #/reactions/665.'
  summary: AKP1 consumes the triphosphate and three waters, producing free dihydroneopterin,
    three orthophosphates and two protons. It names YDR481C, or PHO8. The two separate
    reactions give this balance only after adding hydrolysis of the released diphosphate.
  snapshot_sha256: 878997a0a205e9a559642142c5085dcbd1d1e05b116c60032783e539b6ea39dd
  support: supports
  accessed_at: '2026-12-29T03:14:08.289076Z'
- evidence_id: fol2-double-mutant
  kind: primary_source
  reference: PMID:41091082 https://pmc.ncbi.nlm.nih.gov/articles/PMC12687453/
  locator: Vashist et al., p. 1609, Figure 1B and Results directly below the panel.
    Tetrad methods on p. 1621.
  summary: On medium containing folinic acid, W303 spores lacking FOL2 alone formed
    smaller colonies than wild type. Spores also lacking OPT1 showed no visible growth
    on day three. The authors report tiny colonies on day six.
  snapshot_sha256: b9f8ed77d39abf12ec5b024ecc529fb22d87d4b4c9cf75f6ffcac86e440f6b53
  support: supports
  accessed_at: '2026-12-29T03:14:08.289076Z'
- evidence_id: fol2-tetrads
  kind: primary_source
  reference: DOI:10.1042/BCJ20253359 https://pmc-oa-opendata.s3.amazonaws.com/PMC12687453.1/bcj-482-21-BCJ20253359-s001.docx
  locator: Supplementary Table S3, the W303 diploid row. Table S6, strains ABC6515
    and ABC6516.
  summary: The W303 cross yielded 32 tetrads. Six were parental ditypes, 20 were tetratypes
    and six were nonparental ditypes. The table counts genotype classes. The three
    examples in Figure 1B do not provide a quantitative estimate of colony size for
    all spores.
  snapshot_sha256: 9f5ece6c902ee2511014effe7b4b6c4fe182a3b8be0d87b2a88039880f2c841d
  support: supports
  accessed_at: '2026-12-29T03:14:08.289076Z'
- evidence_id: fol2-complement
  kind: primary_source
  reference: PMID:41091082 https://pmc.ncbi.nlm.nih.gov/articles/PMC12687453/
  locator: Printed p. 1611, Figure 3C and preceding Results paragraph. Compare A and
    B.
  summary: The BY4742 fol2 deletion strain carrying TEF-OPT1 grew better than the
    vector control on supplied folinic acid, methyltetrahydrofolate and folic acid.
    The authors could not measure folic acid uptake directly because of its low solubility.
  snapshot_sha256: b9f8ed77d39abf12ec5b024ecc529fb22d87d4b4c9cf75f6ffcac86e440f6b53
  support: supports
  accessed_at: '2026-12-29T03:14:08.289076Z'
- evidence_id: fol2-intracellular
  kind: primary_source
  reference: PMID:41091082 https://pmc.ncbi.nlm.nih.gov/articles/PMC12687453/
  locator: Printed p. 1611, Figure 3A and B, legend, Results on pp. 1610–1611 and
    Transport experiments on p. 1622.
  summary: In opt1 deletion cells given folinic acid, the five-minute peak area for
    intracellular folinic acid was about 40,000 cpm with TEF-OPT1 and 4,000 cpm with
    empty vector. These are estimates from the plotted means. This comparison used
    a different strain from the fol2 growth assay.
  snapshot_sha256: b9f8ed77d39abf12ec5b024ecc529fb22d87d4b4c9cf75f6ffcac86e440f6b53
  support: context_only
  accessed_at: '2026-12-29T03:14:08.289076Z'
- evidence_id: fol2-direction
  kind: database
  reference: BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json
  locator: 'BiGG iND750 JSON, #/reactions/665 and #/reactions/664, annotation/rhea,
    metabolites and lower_bound.'
  summary: Both reaction entries cross-reference both directions in Rhea. The signed
    coefficients and zero lower bounds select triphosphate hydrolysis as in RHEA:25303
    and monophosphate hydrolysis as in RHEA:25308. The latter runs opposite to the
    master equation.
  snapshot_sha256: 878997a0a205e9a559642142c5085dcbd1d1e05b116c60032783e539b6ea39dd
  support: supports
  accessed_at: '2026-12-29T03:14:08.289076Z'
- evidence_id: fol2-product
  kind: database
  reference: BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json
  locator: 'BiGG iMM904 JSON, #/reactions/397/metabolites and #/reactions/396/metabolites.
    Compare #/metabolites/412.'
  summary: The coefficient of dhpmp_c is +1 in DNTPPA and −1 in DNMPPA. The other
    phosphorus product of DNTPPA is ppi_c. DNMPPA releases pi_c. No coefficient here
    distinguishes one bifunctional phosphatase from two enzymes.
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  accessed_at: '2026-12-29T03:14:08.289076Z'
- evidence_id: fol2-compartment
  kind: database
  reference: BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json
  locator: 'BiGG iND750 JSON, #/compartments/c, #/metabolites/417, 658 and 412 and
    #/reactions/665, 664 and 487.'
  summary: The model assigns the triphosphate, monophosphate and free dihydroneopterin
    to the cytosol. All participants in DNTPPA, DNMPPA and AKP1 use that compartment.
    The model assignments do not locate the hydrolytic activity measured in yeast
    extracts.
  snapshot_sha256: 878997a0a205e9a559642142c5085dcbd1d1e05b116c60032783e539b6ea39dd
  support: supports
  accessed_at: '2026-12-29T03:14:08.289076Z'
- evidence_id: fol2-ions
  kind: primary_source
  reference: DOI:10.1042/BCJ20253359 https://pmc-oa-opendata.s3.amazonaws.com/PMC12687453.1/bcj-482-21-BCJ20253359-s001.docx
  locator: Supplementary Table S4, metabolite rows and Q1/Q3 columns.
  summary: The table assigns distinct parent and product ions to folinic acid and
    methyltetrahydrofolate. It includes a folic acid transition. Listing that transition
    does not show uptake of folic acid in the cells used for Figure 3.
  snapshot_sha256: 9f5ece6c902ee2511014effe7b4b6c4fe182a3b8be0d87b2a88039880f2c841d
  support: context_only
  accessed_at: '2026-12-29T03:14:08.289076Z'
- evidence_id: fol2-screen
  kind: primary_source
  reference: DOI:10.1042/BCJ20253359 https://pmc-oa-opendata.s3.amazonaws.com/PMC12687453.1/bcj-482-21-BCJ20253359-s001.docx
  locator: Supplementary Table 1, data rows 27, 76 and 80. Table S6, ABC1530, ABC6349,
    ABC6363 and ABC1481.
  summary: The 80 rows list 79 distinct systematic identifiers. MMP1 occurs twice
    as YLL061W. Both entries correspond to parental strain ABC1530 and the two derived
    strains have different numbers. The sole OPT1 entry lists YJL212C. The rows cannot
    establish 80 distinct loci.
  snapshot_sha256: 9f5ece6c902ee2511014effe7b4b6c4fe182a3b8be0d87b2a88039880f2c841d
  support: context_only
  accessed_at: '2026-12-29T03:14:08.289076Z'
- evidence_id: fol2-frequencies
  kind: primary_source
  reference: DOI:10.1042/BCJ20253359 https://pmc-oa-opendata.s3.amazonaws.com/PMC12687453.1/bcj-482-21-BCJ20253359-s001.docx
  locator: Supplementary Table 2, both BY4741 rows. Compare Figure S1 caption and
    p. 1608 of the main article.
  summary: Among the colonies examined, 17 of 21 in wild type and none of 68 in the
    opt1 deletion showed folate auxotrophy. The wild-type fraction is about 81% from
    the counts. The table prints about 85%. The comparison scores a growth phenotype
    and leaves integration sites unverified.
  snapshot_sha256: 9f5ece6c902ee2511014effe7b4b6c4fe182a3b8be0d87b2a88039880f2c841d
  support: context_only
  accessed_at: '2026-12-29T03:14:08.289076Z'
- evidence_id: fol2-alleles
  kind: primary_source
  reference: DOI:10.1042/BCJ20253359 https://pmc-oa-opendata.s3.amazonaws.com/PMC12687453.1/bcj-482-21-BCJ20253359-s001.docx
  locator: Supplementary Table S6, ABC6480, ABC1481, ABC6515 and ABC6516. Table S8,
    first row and mutants beginning with pA179G.
  summary: The strain list separates the BY4742 fol2 deletion, the BY4741 YJL212C
    deletion and the W303 cross. The mutant plasmids specify a His-Hgt1-HA construct.
    The labels in Figure 3 do not resolve the tag on the tested TEF-OPT1 plasmid.
  snapshot_sha256: 9f5ece6c902ee2511014effe7b4b6c4fe182a3b8be0d87b2a88039880f2c841d
  support: context_only
  accessed_at: '2026-12-29T03:14:08.289076Z'
- evidence_id: fol2-separate-assays
  kind: primary_source
  reference: PMID:41091082 https://pmc.ncbi.nlm.nih.gov/articles/PMC12687453/
  locator: Figures 1B and 3A–C, substrate names and strain backgrounds.
  summary: Folinic acid supports a route around the FOL2 requirement. These assays
    do not measure uptake of dihydroneopterin, removal of phosphate from its triphosphate
    or the supply of endogenous substrate to Fol1.
  snapshot_sha256: b9f8ed77d39abf12ec5b024ecc529fb22d87d4b4c9cf75f6ffcac86e440f6b53
  support: context_only
  accessed_at: '2026-12-29T03:14:08.289076Z'
- evidence_id: fol1-transfer-entry
  kind: database
  reference: BiGG:DHNPTtm https://bigg.ucsd.edu/api/v2/universal/reactions/DHNPTtm
  locator: Universal reaction DHNPTtm, bigg_id, models_containing_reaction, metabolites
    and reaction_string.
  summary: BiGG lists iND750 and iMM904 for S. cerevisiae S288C. The two terms are
    one dihydroneopterin in c and one in m with opposite signs. The equation contains
    neither a second solute nor an energy donor.
  snapshot_sha256: 2975676a77993871baab9e20ccc6ba88621323b105f633f110656353f0f9e726
  support: supports
  accessed_at: '2026-12-29T08:35:35.802867Z'
- evidence_id: fol1-transfer-nd
  kind: database
  reference: BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json
  locator: iND750 JSON, reactions[646], compartments.c and compartments.m, metabolites[412]
    and [612].
  summary: DHNPTtm takes one dhnpt_c from the cytosol and gives one dhnpt_m in mitochondria
    in the written direction. Both have formula C9H13N5O4. Bounds of −999999 and 999999
    allow reverse flow. The gene rule is empty.
  snapshot_sha256: 878997a0a205e9a559642142c5085dcbd1d1e05b116c60032783e539b6ea39dd
  support: supports
  accessed_at: '2026-12-29T08:35:35.802867Z'
- evidence_id: fol1-transfer-mm
  kind: database
  reference: BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json
  locator: iMM904 JSON, reactions[367], compartments.c and compartments.m, metabolites[407]
    and [408].
  summary: The signed terms for DHNPTtm are −1 dhnpt_c and +1 dhnpt_m. Both are neutral
    with the same formula. The bounds extend from −999999 to 999999. The model leaves
    the gene rule empty.
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  accessed_at: '2026-12-29T08:35:35.802867Z'
- evidence_id: fol1-transfer-species
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: SBML listOfSpecies, s_0343 and s_0344, compartment, fbc chemicalFormula
    and charge, and ChEBI links. See listOfCompartments, c and m.
  summary: The cytoplasmic and mitochondrial species both map to 7,8-dihydroneopterin
    (CHEBI:17001), with formula C9H13N5O4 and charge zero. Phosphorylated forms have
    separate identifiers.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-29T08:35:35.802867Z'
- evidence_id: fol1-transfer-exchange
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: SBML r_1738, notes, annotation, reactant, product and flux bounds. See
    parameters FB1N1000 and FB5N1000.
  summary: The reversible reaction links s_0343 to s_0344 at unit stoichiometry and
    cites BiGG DHNPTtm. The flux bounds are −1000 and 1000. The confidence level is
    0 and the reaction lacks a gene product association.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-29T08:35:35.802867Z'
- evidence_id: fol1-transfer-method
  kind: primary_source
  reference: PMID:39134886 https://pmc.ncbi.nlm.nih.gov/articles/PMC11450192/
  locator: Methods, Curation of transporter annotations. Discussion, paragraph beginning
    “From a mathematical perspective”.
  summary: The authors used TCDB, SGD, UniProt and KEGG for transporter curation.
    They explain why feasible model fluxes can differ from biological fluxes. The
    methods supply no substrate uptake measurement for DHNPTtm.
  snapshot_sha256: 2569d7fecc88d906692b175ec754899a25b643667c02efd9350f73cba4b72369
  support: context_only
  accessed_at: '2026-12-29T08:35:35.802867Z'
- evidence_id: fol1-transfer-branch
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: SBML r_1744 and r_0348, notes, gene product associations and the species
    s_0346, s_0345 and s_0343.
  summary: The model releases diphosphate from the triphosphate in r_1744. This reaction
    has confidence 0 and no gene rule. The monophosphate s_0345 supplies r_0348, which
    assigns YDL100C to release of phosphate and free s_0343 in c.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-29T08:35:35.802867Z'
- evidence_id: fol1-transfer-net
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: SBML r_0188, fbc gene product association and lists of reactants and products.
    Compare r_0348 and r_1738.
  summary: The model assigns YDR481C to the conversion of s_0346 and three waters
    to s_0343, two protons and three phosphates in c. Its product enters the same
    modeled pool as the product of r_0348.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-29T08:35:35.802867Z'
- evidence_id: fol1-transfer-mono
  kind: database
  reference: BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json
  locator: iMM904 JSON, reactions[396], [367] and [366], metabolites and lower_bound.
  summary: DNMPPA produces one dhnpt_c. The forward direction of DHNPTtm converts
    that pool to dhnpt_m, which DHNPAm consumes. The phosphatase and aldolase have
    zero lower bounds. Only the transport reaction in this sequence is reversible.
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  accessed_at: '2026-12-29T08:35:35.802867Z'
- evidence_id: fol1-transfer-akp
  kind: database
  reference: BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json
  locator: iND750 JSON, reactions[487], [646] and [645], metabolites and gene_reaction_rule.
  summary: AKP1 with gene rule YDR481C releases dhnpt_c. The forward direction of
    the unassigned DHNPTtm supplies dhnpt_m to DHNPAm with gene rule YNL256W. This
    route requires access to substrate on the cytosolic side.
  snapshot_sha256: 878997a0a205e9a559642142c5085dcbd1d1e05b116c60032783e539b6ea39dd
  support: supports
  accessed_at: '2026-12-29T08:35:35.802867Z'
- evidence_id: fol1-transfer-balance
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: SBML listOfReactions, all species references to s_0343 and s_0344 in r_0188,
    r_0348, r_1738 and r_0347.
  summary: The only sources of s_0343 outside the exchange are r_0188 and r_0348.
    The only other reaction using s_0344 is forward aldolase r_0347. At steady state
    the model therefore requires net import equal to the aldolase flux if that flux
    is positive.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-29T08:35:35.802867Z'
- evidence_id: fol1-transfer-ald
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: SBML r_0347, YNL256W, reactant s_0344 and products s_0148 and s_0777. Compare
    r_1738.
  summary: The mitochondrial aldolase assigned to FOL1 uses free 7,8-dihydroneopterin
    and produces a hydroxymethylpterin and glycolaldehyde. Its only substrate is the
    mitochondrial species on the product side of the written transport equation.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-29T08:35:35.802867Z'
- evidence_id: fol1-transfer-kin
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: SBML r_0017 and r_0347, gene product YNL256W and metabolites s_0148, s_0437,
    s_0006 and s_0424.
  summary: The model places the kinase in mitochondria with the aldolase. It takes
    s_0148 and ATP and produces the activated pterin, AMP and a proton. The model
    uses the 4-ol form of the intermediate (CHEBI:17083).
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-29T08:35:35.802867Z'
- evidence_id: fol1-transfer-aldold
  kind: database
  reference: BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json
  locator: iND750 JSON, reactions[645] and [942], metabolites and gene_reaction_rule.
  summary: The model assigns DHNPAm and HPPKm to YNL256W. Both use the mitochondrial
    pool 2ahhmp_m. DHNPAm also releases h_m. This proton term is specific to the model
    comparison.
  snapshot_sha256: 878997a0a205e9a559642142c5085dcbd1d1e05b116c60032783e539b6ea39dd
  support: supports
  accessed_at: '2026-12-29T08:35:35.802867Z'
- evidence_id: fol1-transfer-kinold
  kind: database
  reference: BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json
  locator: iMM904 JSON, reactions[366] and [930], gene_reaction_rule and metabolites.
  summary: DHNPAm produces 2ahhmp_m. HPPKm consumes this intermediate and atp_m and
    releases 2ahhmd_m, amp_m and h_m. Both reactions carry YNL256W. The common compartment
    is m.
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  accessed_at: '2026-12-29T08:35:35.802867Z'
- evidence_id: fol1-transfer-synth
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: SBML r_0017, r_0351 and r_0350, lists of reactants and products and annotations
    on s_0006 and s_0148.
  summary: The activated product s_0006 (CHEBI:57602) enters r_0351 with aminobenzoate,
    releasing diphosphate. The separate entry r_0350 uses unactivated s_0148 with
    aminobenzoate and releases water. All three reactions carry YNL256W.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-29T08:35:35.802867Z'
- evidence_id: fol1-transfer-later
  kind: primary_source
  reference: PMID:15169867 https://pmc.ncbi.nlm.nih.gov/articles/PMC491839/
  locator: Discussion, paragraph beginning “What are the implications” on the localization
    of Fol1p. Compare Figure 1 and Table 3.
  summary: The authors speculate about movement of dihydropteroate or folate derivatives
    after the Fol1 reactions. Their proposal concerns downstream compounds. The extract
    activities do not measure mitochondrial uptake of the free aldolase substrate.
  snapshot_sha256: 5303b1a517fdf4b6fa0e80173641c7a9d97e30c338b9009b661c8f8dac1267a8
  support: context_only
  accessed_at: '2026-12-29T08:35:35.802867Z'
- evidence_id: fol1-transfer-release
  kind: database
  reference: yeast912 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.1.2/model/yeast-GEM.xml
  locator: Yeast-GEM v9.1.2 SBML, R_r_0017, 0188, 0347, 0348, 0350, 0351, 0524, 1738
    and 1744. Compare the same nine reactions in v9.0.2.
  summary: The two releases agree on all nine sets of signed species, flux bounds,
    reversibility and gene rules after accounting for SBML identifier prefixes. R_r_1738
    still has confidence 0 and no gene assignment. The releases share model history.
  snapshot_sha256: 1d107f1d5508324ff82b05bb4c974b41711cdf1599733aabe92ace150ea4808f
  support: context_only
  accessed_at: '2026-12-29T08:35:35.802867Z'
- evidence_id: pterin-route-pool
  kind: primary_source
  reference: PMID:14576278 https://pmc.ncbi.nlm.nih.gov/articles/PMC263752/
  locator: PMC263752, Results on Figure 1C and the combined list in Table 1.
  summary: The authors combined several separation methods, including analyses of
    material released with salt or trypsin. Their list of 750 proteins does not specify
    the contributing fractions for each identification.
  snapshot_sha256: 24adfb6301d721444abda53dc601d23d0edec13dd7300d7fb54524f7885ad127
  support: context_only
  accessed_at: '2026-12-30T00:49:40.860064Z'
- evidence_id: pterin-route-sickrow
  kind: primary_source
  reference: DOI:10.1073/pnas.2135385100 https://sgd-prod-upload.s3.amazonaws.com:443/S000251698/14576278.zip
  locator: Supplementary Table 1, row 167 counting the header. Compare row 647.
  summary: YNL256w (FOL1) has 17.6% sequence coverage and a predicted mass of 97,675
    Da. The mention of FOL2 in the description at row 647 concerns the region next
    to YGR266w. It is not an identification of Fol2.
  snapshot_sha256: d1339dd1935e2e21f54ee46c8d5871b04440b0002e4c67680259311b35423f6b
  support: supports
  accessed_at: '2026-12-30T00:49:40.860064Z'
- evidence_id: pterin-route-lc
  kind: primary_source
  reference: PMID:16823961 https://sgd-prod-upload.s3.amazonaws.com:443/S000253824/16823961.zip
  locator: Tables 2, 5 and 6, PDF pp. 28, 44, 47 and 64. The column headers on p.
    44 apply to the continuation on p. 47.
  summary: YNL256w appears in the last column of Table 5, for proteins identified
    only by two-dimensional liquid chromatography. The tables list 93,119 Da and two
    predicted transmembrane domains. They do not establish membrane insertion or the
    position of active sites.
  snapshot_sha256: fdcfea79f2a6343a14e5c021810cf182bbc5c857470eb446f2e243cfa01e01f3
  support: supports
  accessed_at: '2026-12-30T00:49:40.860064Z'
- evidence_id: pterin-route-cross
  kind: primary_source
  reference: PMID:16407407 https://sgd-prod-upload.s3.amazonaws.com:443/S000253292/16407407.zip
  locator: Table3.pdf, headings on p. 1 and YNL256w on p. 13.
  summary: The YNL256w row marks the earlier Sickmann survey. The outer membrane column
    is blank. This comparison supplies no additional detection of Fol1 in the outer
    membrane.
  snapshot_sha256: ee17d1ed525d821f31089b88b6ad6329cf5f0ec8c2b4cb7fe4bbcc70a25853f1
  support: context_only
  accessed_at: '2026-12-30T00:49:40.860064Z'
- evidence_id: pterin-route-sequence
  kind: database
  reference: UniProtKB:P53848 https://rest.uniprot.org/uniprotkb/P53848.json
  locator: Reviewed Fol1 entry, sequence.length, sequence.molWeight and sequence.value.
    Compare the X96722.1 translation CAA65488.1.
  summary: The present 824-residue sequence has a calculated mass of 93,120 Da. The
    last 824 residues of the historical 864-residue translation match it exactly.
    The mass columns in the two proteomic lists cannot determine which amino terminus
    was present.
  snapshot_sha256: e5acc32c05acc49e183bee643c92fc1cf2b4206eea73e3c97fb3e6460082af7d
  support: context_only
  accessed_at: '2026-12-30T00:49:40.860064Z'
- evidence_id: pterin-route-strain
  kind: primary_source
  reference: PMID:31323700 https://doi.org/10.1111/febs.15007
  locator: Table 2 on p. 339, RJY5323. Figure 5A and B, p. 334, lane 3. Methods on
    chromosomal tagging.
  summary: RJY5323 carries FOL2 tagged at the C terminus with mCherry and the GFP-Sec63
    plasmid pJK59. The immunoblot shows an anti-mCherry band in the Fol2 lane. The
    images concern this fusion.
  snapshot_sha256: df859b4f6405ebcfe6a2a72472129cd116f7ef4d44f334465e201f78bd0187a6
  support: supports
  accessed_at: '2026-12-30T00:49:40.860064Z'
- evidence_id: pterin-route-image
  kind: primary_source
  reference: PMID:31323700 https://doi.org/10.1111/febs.15007
  locator: Results on p. 333, Figure 5D on p. 334 and discussion on p. 337.
  summary: Fluorescence from Fol2-mCherry was enriched in the nucleus. The authors
    also detected a weaker cytoplasmic signal. GFP-Sec63 outlines the nuclear envelope
    and labels the continuous endoplasmic reticulum.
  snapshot_sha256: df859b4f6405ebcfe6a2a72472129cd116f7ef4d44f334465e201f78bd0187a6
  support: supports
  accessed_at: '2026-12-30T00:49:40.860064Z'
- evidence_id: pterin-route-proximity
  kind: primary_source
  reference: PMID:31323700 https://doi.org/10.1111/febs.15007
  locator: Figures 3 and 4, Table 2 strains RJY5156, RJY5157 and RJY5158, and discussion
    of the matrix cutoff.
  summary: Separate experiments used a matrix reporter or an APEX2 fusion to histone
    Htb1. Cytosolic labeling served as a comparison. The matrix filter missed seven
    positive controls. Proximity to the histone reporter does not demonstrate chromatin
    binding.
  snapshot_sha256: df859b4f6405ebcfe6a2a72472129cd116f7ef4d44f334465e201f78bd0187a6
  support: context_only
  accessed_at: '2026-12-30T00:49:40.860064Z'
- evidence_id: pterin-route-frac2
  kind: primary_source
  reference: DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip
  locator: Table S1, proteins_R11R12R13R14, row 1580, columns A–I. Table S2, proteinGroups_R16_APEX_mito,
    row 254, columns A–F and AC.
  summary: The Fol2 group P51601 has six Htb1 and seven cytosolic peptides in R11
    and R12. R13 and R14 list zero. The separate R16 group has six peptides and fails
    the matrix cutoff. These counts do not measure the relative sizes of the pools.
  snapshot_sha256: 4bd7bbfdc2826c0e0fae3c34f54afce420ae6516a8e59792e1668de14baae132
  support: context_only
  accessed_at: '2026-12-30T00:49:40.860064Z'
- evidence_id: pterin-route-nuc2
  kind: primary_source
  reference: DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip
  locator: Table S2, proteinGroups_R18_APEX_chrom, row 2, columns A–J and Z.
  summary: The FOL2 group P51601 passed the chromatin filter with log₂ heavy to light
    and heavy to medium ratios of 5.802 and 2.321. The table classifies it as a positive
    control. This is a proximity measurement with a different reporter from Fol2-mCherry.
  snapshot_sha256: 4bd7bbfdc2826c0e0fae3c34f54afce420ae6516a8e59792e1668de14baae132
  support: context_only
  accessed_at: '2026-12-30T00:49:40.860064Z'
- evidence_id: pterin-route-frac1
  kind: primary_source
  reference: DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip
  locator: Table S1, proteins_R11R12R13R14, row 1730, columns A–I and L–O. Table S2,
    proteinGroups_R16_APEX_mito, 1,444 data rows.
  summary: The FOL1 group P53848 has two peptides with 2.9% coverage in the cytosolic
    R12 sample and zero in R11, R13 and R14. No R16 group lists P53848. These differences
    limit the comparison between the cytosol and matrix.
  snapshot_sha256: 4bd7bbfdc2826c0e0fae3c34f54afce420ae6516a8e59792e1668de14baae132
  support: context_only
  accessed_at: '2026-12-30T00:49:40.860064Z'
- evidence_id: pterin-route-nuc1
  kind: primary_source
  reference: DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip
  locator: Table S2, proteinGroups_R18_APEX_chrom, row 366, columns A–D and Z. Compare
    row 2.
  summary: The Fol1 group repeats P53848 three times and falls below the histone proximity
    cutoff. The Fol2 group passes. The Fol1 result does not exclude a nuclear pool.
  snapshot_sha256: 4bd7bbfdc2826c0e0fae3c34f54afce420ae6516a8e59792e1668de14baae132
  support: context_only
  accessed_at: '2026-12-30T00:49:40.860064Z'
- evidence_id: pterin-route-pho
  kind: primary_source
  reference: DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip
  locator: Table S1, proteins_R11R12R13R14, row 242, columns A–I. Table S2, proteinGroups_R18_APEX_chrom,
    row 1407, columns A–J and Z.
  summary: Pho8 (P11491) has one peptide in R11 and three in R12. Its R18 group lacks
    numeric ratios. The presence of Pho8 and Fol2 in the same labeling lists does
    not show that Fol2 product reaches the active site of Pho8.
  snapshot_sha256: 4bd7bbfdc2826c0e0fae3c34f54afce420ae6516a8e59792e1668de14baae132
  support: context_only
  accessed_at: '2026-12-30T00:49:40.860064Z'
- evidence_id: pterin-route-ind
  kind: database
  reference: BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json
  locator: BiGG JSON, reactions[645], [653], [785] and [942] (zero-based). Inspect
    all occurrences of 2ahhmp_m and 2ahhmd_m.
  summary: DHNPAm supplies 2ahhmp_m to either HPPKm or DHPSm. HPPKm uses ATP to make
    2ahhmd_m. Only FOLD3m consumes that diphosphate. DHPSm combines the unactivated
    intermediate with 4abz_m and releases water. All four reactions have the YNL256W
    gene rule.
  snapshot_sha256: 878997a0a205e9a559642142c5085dcbd1d1e05b116c60032783e539b6ea39dd
  support: supports
  accessed_at: '2026-12-30T00:49:40.860064Z'
- evidence_id: pterin-route-imm
  kind: database
  reference: BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json
  locator: BiGG JSON, reactions[366], [377], [930] and [978] (zero-based), bounds
    and coefficients.
  summary: The four YNL256W reactions run forward in the model. DHPSm and FOLD3m both
    consume 4abz_m and produce dhpt_m. DHPSm takes the free product of DHNPAm, whereas
    FOLD3m takes the diphosphate from HPPKm and releases ppi_m.
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  accessed_at: '2026-12-30T00:49:40.860064Z'
- evidence_id: pterin-route-net
  kind: database
  reference: BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json
  locator: Sum HPPKm and FOLD3m, then subtract DHPSm. Compare coefficients, formulas
    and charges in the mitochondrial compartment.
  summary: Cancellation leaves ATP plus water on the input side and AMP, diphosphate
    and a proton on the output side. The difference conserves atoms and charge. This
    comparison describes the extra ATP cost of the activated route in the model.
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  accessed_at: '2026-12-30T00:49:40.860064Z'
- evidence_id: pterin-route-steady
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: Yeast9 SBML, all reactant and product lists containing s_0148 or s_0006.
    See r_0347, r_0017, r_0350 and r_0351.
  summary: At steady state the sole source and sink of s_0006 require equal flux through
    r_0017 and r_0351. Product s_0148 from r_0347 can instead feed r_0350. This equation
    omits activation. All four reactions have the same YNL256W gene association.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-30T00:49:40.860064Z'
- evidence_id: pterin-route-ucsd
  kind: database
  reference: UCSD iND750 reaction table https://systemsbiology.ucsd.edu/sites/systemsbiology.ucsd.edu/files/Attachments/Images/InSilicoOrganisms/yeast/iND750_network.pdf
  locator: Indexed table, Folate Metabolism and Transport, Mitochondrial. Selected
    rows in local reading.
  summary: The indexed DNTPPA and DHNPTtm rows lack an ORF. DNMPPA lists YDL100C and
    AKP1 lists YDR481C. The indexed kinase row repeats the free substrate code. I
    used the explicit BiGG JSON pools for stoichiometry. The digest covers selected
    indexed fields, not the original PDF.
  snapshot_sha256: c9679835cb77d28c75ac605a877895d81028ac98a1531f3724eb92d4bc6bc52d
  support: context_only
  accessed_at: '2026-12-30T00:49:40.860064Z'
- evidence_id: pterin-route-coupled
  kind: primary_source
  reference: PMID:17134675 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A17134675+AND+SRC%3AMED&format=json&resultType=core
  locator: Europe PMC core record, author abstract.
  summary: The assay follows a reduction downstream of the synthase. The abstract
    does not specify a yeast construct or distinguish direct use of the free intermediate
    from use of the diphosphate. I did not use it as yeast-specific support.
  snapshot_sha256: e5b89c61f920847a6f4edc2f1d4c0bbe30205cb0c8cedc3dd565016d007e307c
  support: context_only
  accessed_at: '2026-12-30T00:49:40.860064Z'
- evidence_id: fol1-matrix-split
  kind: primary_source
  reference: PMID:41400464 https://pmc-oa-opendata.s3.amazonaws.com/PMC12707816.1/PMC12707816.1.xml
  locator: Introduction, final paragraph, and Results, construction of the diploid
    BiG Mito-Split library, Figure 1.
  summary: The nuclear gene encoded a C-terminal 3×GFP11 fusion. The GFP1–10 fragment
    was encoded in mitochondrial DNA and made in the matrix. A fluorescent signal
    requires the tagged end to reach that fragment and avoids complementation in the
    cytosol before import.
  snapshot_sha256: 05a93a4f1a1e85eafba0153bf2b76d93db18a2650b057bf635dd50a846bd68ca
  support: supports
  accessed_at: '2026-12-30T04:37:08.271544Z'
- evidence_id: fol1-matrix-control
  kind: primary_source
  reference: PMID:41400464 https://pmc-oa-opendata.s3.amazonaws.com/PMC12707816.1/PMC12707816.1.xml
  locator: Results, Figure 2, and Methods, secondary imaging and quantification of
    543 selected strains, 123 controls and 102 additional strains.
  summary: The authors identified mitochondrial objects with mCherry, measured GFP
    within them and standardized the median signal against nonfluorescent controls.
    They classed scores above five standard deviations as confident. A score does
    not measure the fraction of an enzyme in the matrix.
  snapshot_sha256: 05a93a4f1a1e85eafba0153bf2b76d93db18a2650b057bf635dd50a846bd68ca
  support: supports
  accessed_at: '2026-12-30T04:37:08.271544Z'
- evidence_id: fol1-matrix-well
  kind: primary_source
  reference: DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx
  locator: Supplementary file 1, Data, A166:R166, columns H–M in header order. See
    Legend, rows 9–19.
  summary: YNL256W (FOL1), plate 1 well F09, scored 13.69 in glucose log phase, 12.52
    in stationary phase, 5.53 in phosphate depletion, 7.17 with DTT, 10.01 during
    nitrogen starvation and 7.45 on oleate. The row records six scores above five
    and an OBSERVED call.
  snapshot_sha256: 79c44e69d3c172ee54ce22648c2d4309633a23c16a6911234c4f14837a4ef6e8
  support: supports
  accessed_at: '2026-12-30T04:37:08.271544Z'
- evidence_id: fol1-matrix-limits
  kind: primary_source
  reference: PMID:41400464 https://pmc-oa-opendata.s3.amazonaws.com/PMC12707816.1/PMC12707816.1.xml
  locator: Results, Figure 5B and comparison of 23 inner membrane proteins, and Discussion,
    paragraph on translocation intermediates.
  summary: The screen detected seven inner membrane proteins whose C termini were
    expected to face the intermembrane space. The authors consider transient access
    during sorting. A positive signal need not identify the final orientation of the
    protein.
  snapshot_sha256: 05a93a4f1a1e85eafba0153bf2b76d93db18a2650b057bf635dd50a846bd68ca
  support: supports
  accessed_at: '2026-12-30T04:37:08.271544Z'
- evidence_id: fol1-matrix-predict
  kind: primary_source
  reference: DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx
  locator: Supplementary file 1, Data, AB166:AE166, and Legend, rows 29–32.
  summary: The highest predicted mitochondrial targeting score for Fol1 was 0.688
    at the annotated start and 0.9569 at a start 40 codons upstream. These are sequence
    predictions. The fluorescence measurement does not distinguish start sites.
  snapshot_sha256: 79c44e69d3c172ee54ce22648c2d4309633a23c16a6911234c4f14837a4ef6e8
  support: supports
  accessed_at: '2026-12-30T04:37:08.271544Z'
- evidence_id: fol1-matrix-regions
  kind: database
  reference: UniProtKB:P53848 https://rest.uniprot.org/uniprotkb/P53848.json
  locator: Reviewed P53848, sequence length and Region features DHNA 1, DHNA 2, HPPK
    and DHPS.
  summary: The 824-residue reference assigns residues 22–144 and 147–284 to aldolase
    regions, 295–466 to kinase and 506–824 to synthase. A C-terminal tag follows the
    synthase region. The aldolase and kinase are farther from the tag.
  snapshot_sha256: e5acc32c05acc49e183bee643c92fc1cf2b4206eea73e3c97fb3e6460082af7d
  support: supports
  accessed_at: '2026-12-30T04:37:08.271544Z'
- evidence_id: fol1-matrix-starts
  kind: primary_source
  reference: PMID:32710835 https://compbio.mit.edu/publications/Eisenberg_CellSystems_20.pdf
  locator: Figure 6H–I and Results on FOL1, p. 154. STAR Methods, yeast strains and
    GFP constructs.
  summary: In SK1 yeast the authors identified an upstream in-frame GUG, the annotated
    AUG and a second AUG at Met20. Initiation profiles varied by condition. The Fol1-GFP
    blot did not separate the three products by size.
  snapshot_sha256: 61e578f9cfb468cd36d682722cf7418f314dce77c01148db61a257c69ec87d4d
  support: supports
  accessed_at: '2026-12-30T04:37:08.271544Z'
- evidence_id: fol1-matrix-length
  kind: primary_source
  reference: DOI:10.1016/j.cels.2020.06.011 https://sgd-prod-upload.s3.amazonaws.com:443/S000276938/32710835.zip
  locator: Tables S2 and S4, mmc3.xlsx row 5353 and mmc5.xlsx row 191, Sheet1. Compare
    columns A–K and M–S in Table S4.
  summary: The annotated YNL256W call encodes 824 residues. Table S4 lists a GTG extension
    with 840 residues in total and 16 before the annotated start. The extension score
    is 0.664. The table also records evidence for translation at the annotated AUG.
  snapshot_sha256: 74260429c5e7ed60da9610eef765dab4afade4884c6c645ebcc47c0150365de9
  support: supports
  accessed_at: '2026-12-30T04:37:08.271544Z'
- evidence_id: fol1-matrix-bands
  kind: primary_source
  reference: PMID:32710835 https://compbio.mit.edu/publications/Eisenberg_CellSystems_20.pdf
  locator: Figure 6E–I, p. 154. Compare Fol1-GFP, α-tubulin and the transcript panel.
  summary: Fol1-GFP was detectable with an upstream stop and either M1A or M20A, leaving
    the other AUG available. With both AUGs changed and no upstream stop, the protein
    and transcript signals fell. Loss of UPF1 partially restored both. These measurements
    concern expression.
  snapshot_sha256: 61e578f9cfb468cd36d682722cf7418f314dce77c01148db61a257c69ec87d4d
  support: supports
  accessed_at: '2026-12-30T04:37:08.271544Z'
- evidence_id: fol1-matrix-repeat
  kind: primary_source
  reference: DOI:10.1016/j.cels.2020.06.011 https://sgd-prod-upload.s3.amazonaws.com:443/S000276938/32710835.zip
  locator: Supplementary Figure S5E–F, mmc1.pdf pp. 7–8, and Table S5, mmc6.xlsx rows
    27, 30, 34–36 and 39–41.
  summary: Table S5 lists the TRP1-integrated Fol1 reporters. In the replicate blot,
    ustop-M1A gave a weaker GFP band than ustop-M20A. The double mutant gave a clearer
    band with UPF1 deleted. The blot cannot quantify the relative amounts of native
    isoforms.
  snapshot_sha256: 74260429c5e7ed60da9610eef765dab4afade4884c6c645ebcc47c0150365de9
  support: supports
  accessed_at: '2026-12-30T04:37:08.271544Z'
- evidence_id: fol1-matrix-peptide
  kind: primary_source
  reference: PMID:32710835 https://compbio.mit.edu/publications/Eisenberg_CellSystems_20.pdf
  locator: Figure 4A, p. 151, FOL1 row and caption. STAR Methods, analysis of meiotic
    mass spectrometry data, p. e5.
  summary: Reanalysis of meiotic mass spectra assigned VIASSLINK to positions 1–9
    of the Fol1 extension. The search used Trypsin/P and included predicted protein
    extensions. The peptide provides evidence for sequence upstream of the annotated
    start. It does not locate that protein within the cell.
  snapshot_sha256: 61e578f9cfb468cd36d682722cf7418f314dce77c01148db61a257c69ec87d4d
  support: supports
  accessed_at: '2026-12-30T04:37:08.271544Z'
- evidence_id: fol1-matrix-older
  kind: database
  reference: NCBIProtein:CAA65488.1 https://www.ebi.ac.uk/ena/browser/view/X96722.1
  locator: ENA X96722.1, chromosome XIV, CDS 9626..12220 and translation CAA65488.1,
    residues 24–41 and 60. Coordinates are one-based.
  summary: The historical CDS starts at ATG 9626. GTG 9698 is 16 codons before ATG
    9746, which corresponds to current Met1. ATG 9803 corresponds to Met20. The peptide
    VIASSLINK also occurs at positions 25–33 of the historical translation, immediately
    after Lys24. The peptide alone cannot distinguish these upstream starts.
  snapshot_sha256: c840d0e5b2dccd27c484c02aa52884b48f072eedcb8c8279b238f4856ef1ba87
  support: supports
  accessed_at: '2026-12-30T04:37:08.271544Z'
- evidence_id: fol1-matrix-images
  kind: database
  reference: biad-fol1 https://www.ebi.ac.uk/biostudies/api/v1/studies/S-BIAD2409/files?search=YNL256W&offset=0&limit=200
  locator: BioImage Archive S-BIAD2409, file manifest for YNL256W, plate 1, well F9,
    number 129.
  summary: All 84 entries refer to FOL1. The manifest lists GFP, mCherry and transmitted
    light at 28 positions across the six conditions. I checked the well assignment
    and used the published measurements.
  snapshot_sha256: e4c77a95a35a6b234edbaa33e92570a2149b2e924a7e4b9c5a142604003b98ea
  support: context_only
  accessed_at: '2026-12-30T04:37:08.271544Z'
- evidence_id: fol1-matrix-roster
  kind: primary_source
  reference: DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip
  locator: Table S8, S. cerevisiae Data, YNL256W row 2860, columns G–J. Compare the
    split GFP workbook, Data S166.
  summary: G, I and J are empty. The 12.363133 in H belongs to a separate assay. The
    NOT FOUND entry in the comparison column of the split GFP workbook cannot be interpreted
    as a measured negative.
  snapshot_sha256: 37bd180671ba15e99b08e3855bcdaf74580fcd2e54266a616aff7c1d295063a7
  support: context_only
  accessed_at: '2026-12-30T04:37:08.271544Z'
- evidence_id: fol1-matrix-archive
  kind: database
  reference: tis-archive https://www.yeastgenome.org/backend/reference/32710835
  locator: SGD S000276938, supplement metadata for PMID 32710835.
  summary: The SGD entry identifies the 7,984,166-byte supplement archive for this
    article. The individual tables and replicate figure belong to the same study.
  snapshot_sha256: c6e8205bdef62ac9454ed24396e07cc0e58ed6c5ba7072aa6935714bf044b835
  support: context_only
  accessed_at: '2026-12-30T04:37:08.271544Z'
- evidence_id: fol1-matrix-methods
  kind: primary_source
  reference: tis-xml https://pmc-oa-opendata.s3.amazonaws.com/PMC7508262.1/PMC7508262.1.xml
  locator: PMC7508262, STAR Methods, strain background and peptide identification.
  summary: The reporters were studied in SK1. The MaxQuant 1.6.0.16 search used Trypsin/P,
    1% peptide and protein false discovery rates and a 2014_09 S288C database supplemented
    with predicted sequences.
  snapshot_sha256: 0bb4fa7598c5fa5a0f6f9f41fb5f98948157aa37752c92260fa442dd19a23d85
  support: context_only
  accessed_at: '2026-12-30T04:37:08.271544Z'
- evidence_id: get3-pterin-gene
  kind: database
  reference: Entrez:851458 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&id=851458&rettype=xml
  locator: Entrezgene_track-info, Entrezgene_source, Gene-ref_locus, Gene-ref_locus-tag,
    Gene-ref_syn, SGD Dbtag and the nested RefSeq Gene-commentary accessions and versions.
  summary: Gene 851458 in S288C (taxon 559292) is GET3, alias ARR4, locus YDL100C
    and SGD S000002258. The transcript NM_001180159.1 links to NP_010183.1. Several
    Swiss-Prot identifiers appear in the record.
  snapshot_sha256: 4b00117b1cef4c313604539c64f0e525ee60171f7a50629411adada193f6ffbd
  support: supports
  accessed_at: '2026-12-30T11:34:10.586071Z'
- evidence_id: get3-pterin-product
  kind: database
  reference: UniProtKB:Q12154 https://rest.uniprot.org/uniprotkb/Q12154.json
  locator: 'Reviewed entry 212, #/genes/0, #/organism/taxonId, #/sequence/length and
    #/uniProtKBCrossReferences at indices 5, 42 and 45.'
  summary: The 354-residue S288C entry Q12154 names GET3, ARR4 and YDL100C. It links
    GeneID 851458 and SGD S000002258 to the same RefSeq pair, NP_010183.1 and NM_001180159.1.
  snapshot_sha256: 335bcfb7efc1db7f4faba9797a9651e495f3d777a878499d5a1f61b84ff2e0b8
  support: supports
  accessed_at: '2026-12-30T11:34:10.586071Z'
- evidence_id: get3-pterin-ind
  kind: database
  reference: BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json
  locator: '#/genes/239, #/reactions/664 and 665, #/metabolites/658 and #/reactions/487.'
  summary: YDL100C maps to GET3 and GeneID 851458. The model assigns it to DNMPPA,
    which consumes dhpmp_c and water and releases dhnpt_c and phosphate. The substrate
    links to CHEBI:58762. DNTPPA lacks a gene rule. AKP1 has a different rule, YDR481C.
  snapshot_sha256: 878997a0a205e9a559642142c5085dcbd1d1e05b116c60032783e539b6ea39dd
  support: supports
  accessed_at: '2026-12-30T11:34:10.586071Z'
- evidence_id: get3-pterin-imm
  kind: database
  reference: BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json
  locator: '#/genes/126, #/reactions/396 and 397, #/metabolites/412 and #/reactions/73.'
  summary: DNMPPA assigns YDL100C to the same forward reaction with the same four
    cytosolic metabolites. The substrate has charge −2. The reaction links to Rhea
    25306 through 25309. The gene rule concerns only the monophosphate step.
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  accessed_at: '2026-12-30T11:34:10.586071Z'
- evidence_id: get3-pterin-yeast
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: Yeast9 v9.0.2 SBML, r_0348 and r_1744, notes, reactants, products and fbc
    gene product associations.
  summary: The model assigns YDL100C to r_0348 with confidence level 2. Its reactants
    are s_0345 and water. The preceding r_1744 produces s_0345, has confidence level
    0 and lacks a gene rule. These levels describe model annotations.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-30T11:34:10.586071Z'
- evidence_id: get3-pterin-ester
  kind: database
  reference: RHEA:25306 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142 RDF, master 25306, directional reaction 25308, status and equation.
    Compare the participant with compound 5512.
  summary: Direction 25308 consumes water and 7,8-dihydroneopterin 3′-phosphate and
    releases dihydroneopterin and phosphate. Cleavage of this ester differs from removal
    of the terminal phosphate of ATP.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-30T11:34:10.586071Z'
- evidence_id: get3-pterin-atp
  kind: primary_source
  reference: PMID:23610396 https://pmc.ncbi.nlm.nih.gov/articles/PMC3651441/
  locator: PMC3651441, ATPase Assays, Figures 2 and 5 and the Get3/Sbh1 kinetic comparisons.
  summary: The ATPase assay used ATP labeled on the terminal phosphate. The investigators
    separated products by thin-layer chromatography and quantified the radiolabel
    by autoradiography. The comparisons of yeast Get3 with and without Sbh1 did not
    test the pterin ester.
  snapshot_sha256: 8997c061d9d80ee50b5880867db718b28ec150715eda08ec3e786ffeff7af277
  support: context_only
  accessed_at: '2026-12-30T11:34:10.586071Z'
- evidence_id: get3-pterin-redox
  kind: primary_source
  reference: PMID:25242142 https://pubmed.ncbi.nlm.nih.gov/25242142/
  locator: Figure 2A and 2C, page 119, and Experimental Procedures, ATPase activity.
  summary: The coupled assay measured ATPase activity. Relative to reduced Get3, the
    oxidized preparation retained less than 10% activity. After treatment with DTT,
    zinc and MgATP the bar reached about 60%. These are estimates from the figure
    and concern ATP alone.
  snapshot_sha256: 2a0e99dcdf5a54a3dadf2e570de426d23f49cdf80d99cf1192db7122f41d7f05
  support: context_only
  accessed_at: '2026-12-30T11:34:10.586071Z'
- evidence_id: get3-pterin-pool
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8 https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM4_ESM.xlsx
  locator: Supplementary Data 1, sheet A row 3641, A–C and sheet B row 4047, A–G and
    M.
  summary: Q12154 is GET3, YDL100C. The mean cytosolic fraction was 0.6683 with a
    standard deviation of 0.0157 across six maps. The mean noncytosolic fraction was
    0.3317. The reference annotation was ambiguous.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  accessed_at: '2026-12-30T11:34:10.586071Z'
- evidence_id: get3-pterin-classifier
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8 https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM4_ESM.xlsx
  locator: Supplementary Data 1, sheet C row 595 and sheet F row 54, A–F.
  summary: Both tables list Q12154 with an ER assignment in the very high confidence
    category. Sheet F repeats the prediction. The two entries describe one analysis.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  accessed_at: '2026-12-30T11:34:10.586071Z'
- evidence_id: get3-pterin-methods
  kind: primary_source
  reference: PMID:41330938 https://pubmed.ncbi.nlm.nih.gov/41330938/
  locator: Results on steady-state maps and Figure 1. Methods on yeast strains, cytosolic
    pool analysis and compartment classification.
  summary: The six unperturbed maps came from three pairs of measurements in W303-derived
    yeast. The pool estimate includes the final supernatant. The classifier compares
    six organelle fractions and excludes that supernatant. A high ER score can therefore
    coexist with substantial cytosolic recovery.
  snapshot_sha256: 40e548d5bca26c46d3fb4facf256c81a840314e065823a2c62e6334fab8c28bd
  support: supports
  accessed_at: '2026-12-30T11:34:10.586071Z'
- evidence_id: get3-pterin-image
  kind: primary_source
  reference: PMID:25242142 https://pubmed.ncbi.nlm.nih.gov/25242142/
  locator: Figure 6A, page 124, upper row of the get3 deletion panel and corresponding
    Results.
  summary: Wild-type GFP-tagged Get3 showed diffuse cytosolic fluorescence in the
    30 °C control. Foci appeared after four hours at 37 °C with 1 mM copper sulfate.
    Temperature and copper exposure changed together.
  snapshot_sha256: 2a0e99dcdf5a54a3dadf2e570de426d23f49cdf80d99cf1192db7122f41d7f05
  support: supports
  accessed_at: '2026-12-30T11:34:10.586071Z'
- evidence_id: get3-pterin-control
  kind: primary_source
  reference: PMID:25242142 https://pubmed.ncbi.nlm.nih.gov/25242142/
  locator: Figure 6B, page 124, upper row of the get1 get2 get3 deletion panel. Compare
    Figure 6A and the surrounding Results.
  summary: In the strain also lacking Get1 and Get2, the wild-type reporter showed
    foci even in the control. The paper uses both GFP-Get3 and Get3-GFP in the text.
    The images do not establish an exact fusion junction or catalytic activity.
  snapshot_sha256: 2a0e99dcdf5a54a3dadf2e570de426d23f49cdf80d99cf1192db7122f41d7f05
  support: context_only
  accessed_at: '2026-12-30T11:34:10.586071Z'
- evidence_id: ipp1-pterin-identity
  kind: database
  reference: UniProtKB:P00817 https://rest.uniprot.org/uniprotkb/P00817.json
  locator: Entry 237, genes[0], organism, sequence and uniProtKBCrossReferences indices
    5, 38 and 41.
  summary: The 287-residue S288C protein P00817 corresponds to IPP1, YBR011C, SGD
    S000000215 and GeneID 852296. The entry links RefSeq NP_009565.1. PPA1 is an alias
    of IPP1.
  snapshot_sha256: 895fdde13ab3a29ce26204f9252466a1b7402340363595c478befbedbb890833
  support: supports
  accessed_at: '2026-12-30T16:45:43.761148Z'
- evidence_id: ipp1-pterin-reaction
  kind: database
  reference: UniProtKB:P00817 https://rest.uniprot.org/uniprotkb/P00817.json
  locator: Entry 237, comments[0], reaction and reactionCrossReferences.
  summary: The reviewed entry assigns EC 3.6.1.1 and Rhea 24576 to Ipp1. One diphosphate
    and water give two phosphates and one hydron in the displayed orientation.
  snapshot_sha256: 895fdde13ab3a29ce26204f9252466a1b7402340363595c478befbedbb890833
  support: supports
  accessed_at: '2026-12-30T16:45:43.761148Z'
- evidence_id: ipp1-pterin-metal
  kind: database
  reference: UniProtKB:P00817 https://rest.uniprot.org/uniprotkb/P00817.json
  locator: Entry 237, comments[1].cofactors[0] and comments[4].subcellularLocations.
  summary: The entry lists magnesium, CHEBI:18420, with the similarity code ECO:0000250.
    It places Ipp1 in the cytoplasm. The cofactor annotation does not determine the
    number of bound ions.
  snapshot_sha256: 895fdde13ab3a29ce26204f9252466a1b7402340363595c478befbedbb890833
  support: supports
  accessed_at: '2026-12-30T16:45:43.761148Z'
- evidence_id: ipp1-pterin-rhs
  kind: database
  reference: RHEA:24577 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142, 24577 products, side 24576_R, contains2 and contains1, compounds
    5518 and 3249.
  summary: The directed hydrolysis produces two hydrogenphosphates (CHEBI:43474) and
    one hydron (CHEBI:15378). These coefficients refer to the specified ionic forms.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-30T16:45:43.761148Z'
- evidence_id: ipp1-pterin-lhs
  kind: database
  reference: RHEA:24577 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142, 24576 directionalReaction 24577, substrates 24576_L, contains1,
    compounds 2106 and 1283.
  summary: The substrate side contains one diphosphate(3−), CHEBI:33019, and one water,
    CHEBI:15377. The hydrolysis consumes free diphosphate without a pterin moiety.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-30T16:45:43.761148Z'
- evidence_id: ipp1-pterin-control
  kind: primary_source
  reference: PMID:23479727 https://pubmed.ncbi.nlm.nih.gov/23479727/
  locator: Experimental Procedures, p. 13083, strains and Cell Extracts and Enzymatic
    Assays.
  summary: YPC3 derives from W303-1a and has a galactose-regulated IPP1 promoter.
    The authors measured phosphate release from inorganic diphosphate and subtracted
    the activity remaining with fluoride. The subtracted fraction was below 5% in
    controls.
  snapshot_sha256: 0485453a314f78c93277f64b51312d3417d1f654e46cdd15a3398c00da424fe6
  support: supports
  accessed_at: '2026-12-30T16:45:43.761148Z'
- evidence_id: ipp1-pterin-depletion
  kind: primary_source
  reference: PMID:23479727 https://pubmed.ncbi.nlm.nih.gov/23479727/
  locator: Results on Ipp1 depletion, p. 13084 and Figure 1A–B on p. 13085.
  summary: After transfer from galactose to glucose, Ipp1 immunoreactivity and diphosphate
    hydrolysis fell. Both glucose series in panel B still show activity above zero
    at six hours despite the text describing loss of detectable activity by then.
  snapshot_sha256: 0485453a314f78c93277f64b51312d3417d1f654e46cdd15a3398c00da424fe6
  support: supports
  accessed_at: '2026-12-30T16:45:43.761148Z'
- evidence_id: ipp1-pterin-pools
  kind: primary_source
  reference: PMID:23479727 https://pubmed.ncbi.nlm.nih.gov/23479727/
  locator: Quantitation of Metabolites and Results, p. 13084, 24 hour measurements.
  summary: The reported diphosphate contents in YPC3 were 0.31, 0.31, 0.21 and 0.02
    nmol per million cells in standard glucose, restricted glucose, glycerol and galactose
    respectively. The measurements combine diphosphate from multiple sources.
  snapshot_sha256: 0485453a314f78c93277f64b51312d3417d1f654e46cdd15a3398c00da424fe6
  support: supports
  accessed_at: '2026-12-30T16:45:43.761148Z'
- evidence_id: ipp1-pterin-form
  kind: primary_source
  reference: PMID:1317797 https://pubmed.ncbi.nlm.nih.gov/1317797/
  locator: Experimental Procedures on p. 463 and Initial rates of pyrophosphate hydrolysis
    on p. 465.
  summary: Baykov and Shestakov purified the enzyme from baker’s yeast and monitored
    hydrolysis of magnesium pyrophosphate photometrically. This preparation followed
    Michaelis–Menten kinetics. They distinguish a second form with different kinetics.
  snapshot_sha256: 59c425261df51495345ce6e0e646e078c7cc867d57e25a7db8d095b44fe24019
  support: supports
  accessed_at: '2026-12-30T16:45:43.761148Z'
- evidence_id: ipp1-pterin-rates
  kind: primary_source
  reference: PMID:1317797 https://pubmed.ncbi.nlm.nih.gov/1317797/
  locator: Figure 3 and Table 1, p. 465, free magnesium and apparent catalytic constant
    columns.
  summary: At 0.05, 0.5 and 50 mM free magnesium the reported apparent catalytic constants
    were 354 ± 32, 349 ± 14 and 205 ± 5 per second. The table places predictions from
    the kinetic scheme in parentheses.
  snapshot_sha256: 59c425261df51495345ce6e0e646e078c7cc867d57e25a7db8d095b44fe24019
  support: supports
  accessed_at: '2026-12-30T16:45:43.761148Z'
- evidence_id: ipp1-pterin-reverse
  kind: primary_source
  reference: PMID:1317797 https://pubmed.ncbi.nlm.nih.gov/1317797/
  locator: Figures 1 and 2 on p. 464 and Figure 7 on p. 466.
  summary: The authors also measured formation of diphosphate from phosphate. They
    fitted parallel routes involving three or four magnesium ions. The model does
    not specify an invariant magnesium count for the cellular enzyme.
  snapshot_sha256: 59c425261df51495345ce6e0e646e078c7cc867d57e25a7db8d095b44fe24019
  support: context_only
  accessed_at: '2026-12-30T16:45:43.761148Z'
- evidence_id: ipp1-pterin-specificity
  kind: primary_source
  reference: PMID:14898026 https://pubmed.ncbi.nlm.nih.gov/14898026/
  locator: The Enzymatic Properties of Crystalline Pyrophosphatase, p. 435, section
    1.
  summary: With magnesium the crystalline baker’s yeast preparation hydrolyzed sodium
    or potassium pyrophosphate to orthophosphate. The authors reported no hydrolysis
    of ADP, ATP or thiamine diphosphate under the conditions examined.
  snapshot_sha256: dc5b28153b678f767f524cebf45e6d22a8dab1528a34684240c127074e632948
  support: supports
  accessed_at: '2026-12-30T16:45:43.761148Z'
- evidence_id: ipp1-pterin-short
  kind: primary_source
  reference: PMID:14898026 https://pubmed.ncbi.nlm.nih.gov/14898026/
  locator: Page 435, specificity, last paragraph.
  summary: After one or two crystallizations, the specific activity on the inorganic
    polyphosphates tested was below 1% of that on pyrophosphate. It declined with
    recrystallization. Kunitz attributed this activity to contamination.
  snapshot_sha256: dc5b28153b678f767f524cebf45e6d22a8dab1528a34684240c127074e632948
  support: context_only
  accessed_at: '2026-12-30T16:45:43.761148Z'
- evidence_id: ipp1-pterin-oxygen
  kind: primary_source
  reference: PMID:6143570 https://pubmed.ncbi.nlm.nih.gov/6143570/
  locator: Indexed abstract, single turnover of inorganic pyrophosphate in oxygen-18
    water.
  summary: Each mole of diphosphate hydrolyzed gave one mole of phosphate containing
    one oxygen-18 and one mole containing only oxygen-16. This places one oxygen from
    water in one of the two phosphate products.
  snapshot_sha256: 296235a8972b0ff5852b793c394e1f8c491709b5128eab311b396901240c79c8
  support: supports
  accessed_at: '2026-12-30T16:45:43.761148Z'
- evidence_id: ipp1-pterin-thiol
  kind: primary_source
  reference: PMID:6143570 https://pubmed.ncbi.nlm.nih.gov/6143570/
  locator: Indexed abstract, stereochemical experiment and interpretation.
  summary: Inversion was observed with labeled ATPγS. The authors combined this result
    with the separate diphosphate experiment to argue for direct transfer to water.
    Only the latter experiment used inorganic diphosphate.
  snapshot_sha256: 296235a8972b0ff5852b793c394e1f8c491709b5128eab311b396901240c79c8
  support: context_only
  accessed_at: '2026-12-30T16:45:43.761148Z'
- evidence_id: ipp1-pterin-order
  kind: primary_source
  reference: PMID:11279052 https://pubmed.ncbi.nlm.nih.gov/11279052/
  locator: Indexed abstract, phosphate and water oxygen exchange and interpretation.
  summary: The authors followed five isotope forms of phosphate during oxygen exchange.
    They infer that water attacks the phosphorus at subsite P2 and that the phosphate
    containing the incoming oxygen leaves second.
  snapshot_sha256: 0a24ff4d0072224460795116286fe4205f2dcd4fc173bf050759889f2ee912c0
  support: supports
  accessed_at: '2026-12-30T16:45:43.761148Z'
- evidence_id: ipp1-pterin-specific
  kind: primary_source
  reference: PMID:12169093 https://pubmed.ncbi.nlm.nih.gov/12169093/
  locator: Indexed abstract, comparison of ATP and tripolyphosphate hydrolysis and
    yeast ATP binding.
  summary: The study compared magnesium, manganese, zinc and cobalt. The S. cerevisiae
    enzyme had low affinity for ATP with magnesium. The authors relate activity on
    bulkier substrates to binding of the terminal phosphate at subsite P2.
  snapshot_sha256: b218743da10aaca6c0b6d594928dc27d8aca144fc5f01e05b613d1691897c8da
  support: context_only
  accessed_at: '2026-12-30T16:45:43.761148Z'
- evidence_id: ipp1-pterin-local
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8 https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM4_ESM.xlsx
  locator: Supplementary Data 1, sheet A row 47, sheet B rows 48 and 869, columns
    A–G and M, and sheet C row 191.
  summary: P00817 is IPP1, YBR011C. Across six maps the mean cytosolic fractions of
    Ipp1 and Ppa2 were 0.9376 and 0 respectively. The standard deviation for Ipp1
    was 0.0025. The classifier assigned Ipp1 to the cytosol.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  accessed_at: '2026-12-30T16:45:43.761148Z'
- evidence_id: ipp1-pterin-method
  kind: primary_source
  reference: PMID:41330938 https://pubmed.ncbi.nlm.nih.gov/41330938/
  locator: Steady-state maps, Figure 1a and Methods on strain and cytosolic pools.
  summary: In the W303-derived SSY122 strain the authors separated six sedimenting
    fractions and a supernatant. The six steady-state maps comprise three biological
    pairs. Recovery of protein in a fraction does not locate the hydrolysis of a particular
    substrate molecule.
  snapshot_sha256: 40e548d5bca26c46d3fb4facf256c81a840314e065823a2c62e6334fab8c28bd
  support: context_only
  accessed_at: '2026-12-30T16:45:43.761148Z'
- evidence_id: ipp1-pterin-ind
  kind: database
  reference: BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json
  locator: Zero-based reactions 487, 664, 665, 1089 and 1090 and gene 558.
  summary: DNTPPA releases ppi_c and dhpmp_c. DNMPPA consumes dhpmp_c. PPA, assigned
    to YBR011C (IPP1), consumes ppi_c and water and releases two pi_c and one h_c.
    Adding these three reactions reproduces AKP1 exactly. PPAm uses mitochondrial
    metabolites.
  snapshot_sha256: 878997a0a205e9a559642142c5085dcbd1d1e05b116c60032783e539b6ea39dd
  support: supports
  accessed_at: '2026-12-30T16:45:43.761148Z'
- evidence_id: ipp1-pterin-indpool
  kind: database
  reference: BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json
  locator: All reactions containing ppi_c or dhpmp_c, including ORPT at zero-based
    index 323.
  summary: Only DNTPPA and DNMPPA contain dhpmp_c. In contrast, 71 reactions contain
    ppi_c. Both PPA and the displayed orientation of reversible ORPT consume this
    diphosphate. An entry in this pool does not establish a unique source or sink.
  snapshot_sha256: 878997a0a205e9a559642142c5085dcbd1d1e05b116c60032783e539b6ea39dd
  support: supports
  accessed_at: '2026-12-30T16:45:43.761148Z'
- evidence_id: ipp1-pterin-imm
  kind: database
  reference: BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json
  locator: Zero-based reactions 73, 396, 397, 1319 and 1320 and gene 648.
  summary: DNTPPA releases ppi_c and dhpmp_c. DNMPPA consumes dhpmp_c. PPA, assigned
    to YBR011C (IPP1), consumes ppi_c and water and releases two pi_c and one h_c.
    Adding these three reactions reproduces AKP1 exactly. PPAm uses mitochondrial
    metabolites.
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  accessed_at: '2026-12-30T16:45:43.761148Z'
- evidence_id: ipp1-pterin-immpool
  kind: database
  reference: BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json
  locator: All reactions containing ppi_c or dhpmp_c, including ORPT at zero-based
    index 1243.
  summary: Only DNTPPA and DNMPPA contain dhpmp_c. In contrast, 73 reactions contain
    ppi_c. Both PPA and the displayed orientation of reversible ORPT consume this
    diphosphate. An entry in this pool does not establish a unique source or sink.
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  accessed_at: '2026-12-30T16:45:43.761148Z'
- evidence_id: ipp1-pterin-gem
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: Yeast-GEM v9.0.2 SBML, r_0188, r_0348, r_0568 and r_1744, species references
    and gene associations.
  summary: The sum of r_1744, r_0348 and r_0568 equals r_0188. The first row lacks
    a gene. The next two name YDL100C and YBR011C. Only the net row names YDR481C.
    All four use the cytoplasmic compartment.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-30T16:45:43.761148Z'
- evidence_id: ipp1-pterin-movement
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: Yeast-GEM v9.0.2 SBML, r_0568, r_0569 and r_2032, bounds, notes and gene
    associations.
  summary: The model distinguishes YBR011C acting on s_0633 from YMR267W acting on
    mitochondrial s_0636. Both hydrolyses have confidence 3. Reversible diphosphate
    transport between those pools has confidence 0 and lacks a gene assignment.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: context_only
  accessed_at: '2026-12-30T16:45:43.761148Z'
- evidence_id: ipp1-pterin-fit
  kind: primary_source
  reference: PMID:1317797 https://pubmed.ncbi.nlm.nih.gov/1317797/
  locator: Page 465, Table 1, ten magnesium levels and Figure 3.
  summary: The ten rows account for 108 rate measurements. At 0.05 and 50 mM free
    magnesium the values in parentheses, 367 and 206 per second, come from the fitted
    scheme. The estimates from individual curves were 354 and 205 per second.
  snapshot_sha256: 59c425261df51495345ce6e0e646e078c7cc867d57e25a7db8d095b44fe24019
  support: context_only
  accessed_at: '2026-12-30T16:45:43.761148Z'
- evidence_id: ipp1-pterin-ratio
  kind: primary_source
  reference: PMID:23479727 https://pubmed.ncbi.nlm.nih.gov/23479727/
  locator: Results, p. 13084, YPC3 diphosphate after 24 hours.
  summary: Dividing the rounded means by the galactose mean gives about 15.5 times
    as much diphosphate in either glucose condition and 10.5 times as much in glycerol.
    These ratios describe the whole cellular pool. Growth conditions also differ.
  snapshot_sha256: 0485453a314f78c93277f64b51312d3417d1f654e46cdd15a3398c00da424fe6
  support: context_only
  accessed_at: '2026-12-30T16:45:43.761148Z'
- evidence_id: ipp1-pterin-affinity
  kind: primary_source
  reference: PMID:11279052 https://pubmed.ncbi.nlm.nih.gov/11279052/
  locator: Indexed abstract, P1 and P2 substitutions and assay readout.
  summary: With manganese or cobalt the P2 substitutions Y93F and K56R reduced apparent
    phosphate affinity more than R78K and K193R at P1. The authors inferred binding
    from inhibition of ATP hydrolysis at a concentration below the ATP Michaelis constant.
  snapshot_sha256: 0a24ff4d0072224460795116286fe4205f2dcd4fc173bf050759889f2ee912c0
  support: context_only
  accessed_at: '2026-12-30T16:45:43.761148Z'
- evidence_id: ipp1-pterin-pool902
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: SBML v9.0.2, all reactions with species s_0633 and s_0345.
  summary: The model contains 85 reactions involving cytosolic diphosphate and only
    two involving the pterin monophosphate. The latter must have equal flux at steady
    state. Diphosphate balance alone imposes no such equality between the pterin cleavage
    and Ipp1.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: context_only
  accessed_at: '2026-12-30T16:45:43.761148Z'
- evidence_id: ipp1-pterin-pool912
  kind: database
  reference: yeast912 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.1.2/model/yeast-GEM.xml
  locator: Yeast-GEM v9.1.2 SBML, R_r_1744, R_r_0348, R_r_0568 and R_r_0188, all occurrences
    of s_0633.
  summary: The later version retains the four equations and gene rules. The number
    of reactions involving cytosolic diphosphate falls to 81. Within the bounds, replacing
    a unit of the net reaction with one of each component reaction conserves the balance
    of every species.
  snapshot_sha256: 1d107f1d5508324ff82b05bb4c974b41711cdf1599733aabe92ace150ea4808f
  support: context_only
  accessed_at: '2026-12-30T16:45:43.761148Z'
- evidence_id: pho8-ap3-apm3
  kind: authority
  reference: UniProtKB:P38153 https://rest.uniprot.org/uniprotkb/P38153.json
  locator: 'UniProtKB P38153, #/organism/taxonId, #/genes/0 and #/uniProtKBCrossReferences/26.'
  summary: The reviewed S288C entry identifies APM3 at YBR288C as P38153 and links
    it to SGD S000000492. This identifies the reference protein without assigning
    its exact sequence to other strains.
  accessed_at: '2026-12-31T02:10:27.018708Z'
  snapshot_sha256: 5a5f98d41481f222cc3cf5fc2d9c33f1f3125ebe78c83434edb0da471644fd3f
  support: supports
- evidence_id: pho8-ap3-aps3
  kind: authority
  reference: UniProtKB:P47064 https://rest.uniprot.org/uniprotkb/P47064.json
  locator: 'UniProtKB P47064, #/organism/taxonId, #/genes/0 and #/uniProtKBCrossReferences/23.'
  summary: The reviewed S288C entry identifies APS3 at YJL024C as P47064 and links
    it to SGD S000003561. This identifies the reference protein without assigning
    its exact sequence to other strains.
  accessed_at: '2026-12-31T02:10:27.018708Z'
  snapshot_sha256: 30e13a06345665f57d0811f35a946a4651f5a900917401e0c9f65994274666b6
  support: supports
- evidence_id: pho8-ap3-vps45
  kind: authority
  reference: UniProtKB:P38932 https://rest.uniprot.org/uniprotkb/P38932.json
  locator: 'UniProtKB P38932, #/organism/taxonId, #/genes/0 and #/uniProtKBCrossReferences/21.'
  summary: The reviewed S288C entry identifies VPS45 at YGL095C as P38932 and links
    it to SGD S000003063. This identifies the reference protein without assigning
    its exact sequence to other strains.
  accessed_at: '2026-12-31T02:10:27.018708Z'
  snapshot_sha256: ab56fb4a23977ae13ced1a5021470bb4e464b52761f11c6f60b3a03e0d44f9f7
  support: supports
- evidence_id: pho8-ap3-pair
  kind: primary_source
  reference: PMID:9412470 https://pmc.ncbi.nlm.nih.gov/articles/PMC2132655/
  locator: Table I, Plasmids and Figures 3A, 4 and 5.
  summary: SL1652 and SL1653 each carry the APM3 deletion. In Figures 3A and 4 the
    control is SL1652 with the centromeric APM3 plasmid pDS24. The microscopy in Figure
    5 uses SL1653 with and without that plasmid.
  accessed_at: '2026-12-31T02:10:27.018708Z'
  snapshot_sha256: 8041940e49f3e3e81aeed823c03752e63cd1cfcacf10af8951e3933014559d61
  support: supports
- evidence_id: pho8-ap3-chase
  kind: primary_source
  reference: PMID:9412470 https://pmc.ncbi.nlm.nih.gov/articles/PMC2132655/
  locator: Figure 3A and Results, transport and processing of alkaline phosphatase.
  summary: The authors report a precursor processing half-time of about 6 minutes
    in the complemented control and about 45 minutes in cells lacking Apm3. The latter
    estimate averages five experiments. A smaller band near 66 kDa predominated in
    the mutant after 120 minutes.
  accessed_at: '2026-12-31T02:10:27.018708Z'
  snapshot_sha256: 8041940e49f3e3e81aeed823c03752e63cd1cfcacf10af8951e3933014559d61
  support: supports
- evidence_id: pho8-ap3-steady
  kind: primary_source
  reference: PMID:9412470 https://pmc.ncbi.nlm.nih.gov/articles/PMC2132655/
  locator: Figure 3B and Table I, steady-state blot.
  summary: The pho8 deletion lane lacks the bands. Precursor accumulated in each of
    the four AP-3 subunit deletion strains, including SL1652 and the aps3 mutant LRB739.
    Mature and smaller forms remained detectable. The separate apm3 pep4 prb1 lane
    shows only precursor.
  accessed_at: '2026-12-31T02:10:27.018708Z'
  snapshot_sha256: 8041940e49f3e3e81aeed823c03752e63cd1cfcacf10af8951e3933014559d61
  support: supports
- evidence_id: pho8-ap3-fraction
  kind: primary_source
  reference: PMID:9412470 https://pmc.ncbi.nlm.nih.gov/articles/PMC2132655/
  locator: Figure 4 and Results, fractionation of alkaline phosphatase.
  summary: In the apm3 mutant, the precursor sedimented at 100,000 × g and the mature
    form mainly at 13,000 × g. The smaller form, labeled *ALP, remained in the 100,000
    × g supernatant. These are fractions of lysed cells.
  accessed_at: '2026-12-31T02:10:27.018708Z'
  snapshot_sha256: 8041940e49f3e3e81aeed823c03752e63cd1cfcacf10af8951e3933014559d61
  support: supports
- evidence_id: pho8-ap3-rim
  kind: primary_source
  reference: PMID:9412470 https://pmc.ncbi.nlm.nih.gov/articles/PMC2132655/
  locator: Figure 5, paired alkaline phosphatase and vacuolar ATPase images.
  summary: Pho8 staining followed the vacuolar ATPase at the vacuole rim in complemented
    SL1653. Without Apm3 most Pho8 staining appeared in small puncta. The ATPase still
    outlined the vacuole. The antibody images do not resolve the individual bands.
  accessed_at: '2026-12-31T02:10:27.018708Z'
  snapshot_sha256: 8041940e49f3e3e81aeed823c03752e63cd1cfcacf10af8951e3933014559d61
  support: supports
- evidence_id: pho8-ap3-condition
  kind: primary_source
  reference: PMID:9412470 https://pmc.ncbi.nlm.nih.gov/articles/PMC2132655/
  locator: Table I and Figure 7B, strain pair and temperature shift.
  summary: SL1904 lacks APM3. SL2956 also carries the temperature-sensitive vps45-13
    allele. The authors shifted both cultures to 37 °C before labeling. They report
    similar processing at 25 °C in the text without showing that control.
  accessed_at: '2026-12-31T02:10:27.018708Z'
  snapshot_sha256: 8041940e49f3e3e81aeed823c03752e63cd1cfcacf10af8951e3933014559d61
  support: supports
- evidence_id: pho8-ap3-delay
  kind: primary_source
  reference: PMID:9412470 https://pmc.ncbi.nlm.nih.gov/articles/PMC2132655/
  locator: Figure 7B and Results, partial rerouting through the Vps pathway.
  summary: At 37 °C precursor persisted longer in the double mutant. The smaller band
    appeared later but remained detectable. The authors left the compartment of this
    processing unresolved.
  accessed_at: '2026-12-31T02:10:27.018708Z'
  snapshot_sha256: 8041940e49f3e3e81aeed823c03752e63cd1cfcacf10af8951e3933014559d61
  support: supports
- evidence_id: pho8-ap3-alternate
  kind: primary_source
  reference: PMID:9412470 https://pmc.ncbi.nlm.nih.gov/articles/PMC2132655/
  locator: Figure 7A and Results, partial rerouting through the Vps pathway.
  summary: In a separate apm3 deletion strain, the authors found similar processing
    kinetics with end4-1 and with END4 complementation. This comparison tested a possible
    route through the cell surface.
  accessed_at: '2026-12-31T02:10:27.018708Z'
  snapshot_sha256: 8041940e49f3e3e81aeed823c03752e63cd1cfcacf10af8951e3933014559d61
  support: context_only
- evidence_id: pho8-ap3-release
  kind: primary_source
  reference: PMID:9412470 https://pmc.ncbi.nlm.nih.gov/articles/PMC2132655/
  locator: Figure 4 and Results, fractionation, read with Figure 7B.
  summary: The authors suggest that cleavage near the membrane could release a soluble
    fragment from a fragile compartment during fractionation. The smaller band alone
    does not locate the protein in the cytosol of intact cells.
  accessed_at: '2026-12-31T02:10:27.018708Z'
  snapshot_sha256: 8041940e49f3e3e81aeed823c03752e63cd1cfcacf10af8951e3933014559d61
  support: context_only
- evidence_id: pho8-ap3-tag
  kind: primary_source
  reference: PMID:35417721 https://pmc.ncbi.nlm.nih.gov/articles/PMC9074372/
  locator: Key resources table, ZSY200, ZSY243 and ZSY248, strain construction and
    Figure 3E–F.
  summary: The BY4742 derivative ZSY200 lacks APS3. Its derivatives ZSY243 and ZSY248
    carry the vector control and APS3 with a C-terminal Flag tag, respectively. The
    rescue construct included 133 bases upstream of APS3 and integrated at his3.
  accessed_at: '2026-12-31T02:10:27.018708Z'
  snapshot_sha256: d263b86906d9d05ce0c39b93f37fbb8a455d6fc0a114a0c61892401e2a0fdbb2
  support: supports
- evidence_id: pho8-ap3-rescue
  kind: primary_source
  reference: PMID:35417721 https://pmc.ncbi.nlm.nih.gov/articles/PMC9074372/
  locator: Figure 3F, immunoblots beneath the plot, and accompanying Results.
  summary: In unheated samples, the endogenous Pho8 precursor accumulated in the deletion
    and empty vector lanes. The mature band predominated in the wild type and the
    tagged Aps3 rescue. The authors included Flag and PGK blots. The reported significance
    tests concern survival, not band intensities.
  accessed_at: '2026-12-31T02:10:27.018708Z'
  snapshot_sha256: d263b86906d9d05ce0c39b93f37fbb8a455d6fc0a114a0c61892401e2a0fdbb2
  support: supports
- evidence_id: pterin-nudix-docking
  kind: primary_source
  reference: PMID:40597586 https://pmc-oa-opendata.s3.amazonaws.com/PMC12210691.1/PMC12210691.1.xml
  locator: Methods, Molecular docking for substrate identification, and Results, substrate
    preferences of the newly identified subfamilies, Figure 6.
  summary: Pasterny et al. modeled two representatives per new fungal subfamily with
    twelve ligands including dihydroneopterin triphosphate. They report conservation
    of residues associated with its hydrolysis in group B, but their docking favored
    other substrates. The calculations did not measure phosphate release.
  accessed_at: '2026-12-31T02:10:27.018708Z'
  snapshot_sha256: 5d6e18ae603bde714bfb105503e9e0c2208a4356d986f5b3dce4ab64aeeae142
  support: context_only
- evidence_id: pterin-nudix-s288c
  kind: primary_source
  reference: PMID:40597586 https://pmc-oa-opendata.s3.amazonaws.com/PMC12210691.1/12864_2025_11778_MOESM1_ESM.xlsx
  locator: Supplementary material 1, S1 row 5 and S2 columns A–Z, especially C2:D21.
  summary: The 183 assemblies include S288C, GCA_000146045.2, taxon 559292. None of
    the 754 protein entries listed for new subfamilies A through M names S. cerevisiae.
    Group B lists 20 proteins with 19 distinct organism labels. This list does not
    cover all known NUDIX families.
  accessed_at: '2026-12-31T02:10:27.018708Z'
  snapshot_sha256: b122d741320d258bccdf38204245bf8d783d73c376fd94f36678082838f7e9e0
  support: context_only
- evidence_id: fol-construct-fol1
  kind: authority
  reference: Entrez:855465 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&id=855465&rettype=xml
  locator: Gene 855465, Gene-track, BioSource, Gene-ref, SGD and UniProtKB/Swiss-Prot
    Dbtags and nested RefSeq Gene-commentary accessions and versions.
  summary: The S288C gene FOL1 at YNL256W links to SGD S000005200 and UniProtKB P53848.
    The transcript NM_001183094.1 specifies NP_014143.2.
  accessed_at: '2026-12-31T09:01:01.685533Z'
  snapshot_sha256: 9fede31ad86029986d1a59fc74a0820131d99d14965f7529b4753df537da1060
  support: supports
- evidence_id: fol-construct-fol1ref
  kind: authority
  reference: UniProtKB:P53848 https://rest.uniprot.org/uniprotkb/P53848.json
  locator: P53848, genes[0], organism, sequence and cross-references 5, 19 and 22
    in the reviewed entry.
  summary: The 824-residue S288C product of YNL256W links to GeneID 855465, SGD S000005200
    and the RefSeq pair NM_001183094.1 and NP_014143.2. The length refers to the reference
    protein.
  accessed_at: '2026-12-31T09:01:01.685533Z'
  snapshot_sha256: e5acc32c05acc49e183bee643c92fc1cf2b4206eea73e3c97fb3e6460082af7d
  support: supports
- evidence_id: fol-construct-fol2
  kind: authority
  reference: Entrez:853183 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&id=853183&rettype=xml
  locator: Gene 853183, Gene-track, BioSource, Gene-ref, SGD and UniProtKB/Swiss-Prot
    Dbtags and nested RefSeq Gene-commentary accessions and versions.
  summary: The S288C gene FOL2 at YGR267C links to SGD S000003499 and UniProtKB P51601.
    The transcript NM_001181396.1 specifies NP_011783.1.
  accessed_at: '2026-12-31T09:01:01.685533Z'
  snapshot_sha256: e89634aeff51968482b749c85cee3e51fb2fc915a50b7509cc6409a101e40ef8
  support: supports
- evidence_id: fol-construct-fol2ref
  kind: authority
  reference: UniProtKB:P51601 https://rest.uniprot.org/uniprotkb/P51601.json
  locator: P51601, genes[0], organism, sequence and cross-references 8, 21 and 24
    in the reviewed entry.
  summary: The 243-residue S288C product of YGR267C links to GeneID 853183, SGD S000003499
    and the RefSeq pair NM_001181396.1 and NP_011783.1. The length refers to the reference
    protein.
  accessed_at: '2026-12-31T09:01:01.685533Z'
  snapshot_sha256: 35d54ed6387b24c1408684175006ea1d1434811940b812d8ee8abd62a69776dc
  support: supports
- evidence_id: fol-construct-fol2study
  kind: primary_source
  reference: PMID:8573145 https://pubmed.ncbi.nlm.nih.gov/8573145/
  locator: Indexed abstract, chromosome VII sequence, transcript and gene replacement.
  summary: The authors placed FOL2 on the right arm of chromosome VII and reported
    a major transcript of about 1,000 nucleotides encoding a 243-residue protein.
    Gene replacement eliminated detectable GTP cyclohydrolase I activity.
  accessed_at: '2026-12-31T09:01:01.685533Z'
  snapshot_sha256: 46a8f06212799be2c75918068336fd1689211f0ab4078c7d80096c721efc1780
  support: supports
- evidence_id: fol-construct-historical
  kind: authority
  reference: NCBIProtein:CAA65488.1 https://www.ebi.ac.uk/ena/browser/view/X96722.1
  locator: X96722.1, cosmid 14-4, CDS 9626–12220 and CAA65488.1 residues 1–864. Compare
    P53848 sequence version 2.
  summary: The historical translation starts at 9626. The AUG corresponding to current
    Met1 begins at 9746, 120 bases later. Historical residues 41–864 match the entire
    824-residue reference. Position 2 of the historical protein lies outside that
    reference.
  accessed_at: '2026-12-31T09:01:01.685533Z'
  snapshot_sha256: c840d0e5b2dccd27c484c02aa52884b48f072eedcb8c8279b238f4856ef1ba87
  support: supports
- evidence_id: fol-construct-insert
  kind: primary_source
  reference: PMID:15169867 https://pmc.ncbi.nlm.nih.gov/articles/PMC491839/
  locator: Methods, FOL1 Overexpression in Yeast. Table 2, primers 327 and 328 for
    pUG15. Compare X96722.1 bases 9626–9643 and 12200–12220.
  summary: The authors amplified the pUG15 insert from a subclone of cosmid 14-4.
    The last 18 bases of primer 327 match the historical coding start. The last 21
    bases of primer 328 match the reverse complement of the other end through the
    stop codon. The design includes all 40 upstream codons.
  accessed_at: '2026-12-31T09:01:01.685533Z'
  snapshot_sha256: 5303b1a517fdf4b6fa0e80173641c7a9d97e30c338b9009b661c8f8dac1267a8
  support: supports
- evidence_id: fol-construct-bacterial
  kind: primary_source
  reference: PMID:15169867 https://pmc.ncbi.nlm.nih.gov/articles/PMC491839/
  locator: Methods, FOL1 Expression in E. coli. Table 2, primer 346 for pSH50. Compare
    X96722.1 bases 9626–9643.
  summary: The authors transferred the pSH50 insert to pSH51 for expression in XL1Blue.
    The final 18 bases of primer 346 differ from the historical start at base four.
    The NcoI junction predicts GTA instead of ATA, hence Val instead of Ile at historical
    residue 2. This is a prediction from the primer.
  accessed_at: '2026-12-31T09:01:01.685533Z'
  snapshot_sha256: 5303b1a517fdf4b6fa0e80173641c7a9d97e30c338b9009b661c8f8dac1267a8
  support: supports
- evidence_id: fol-construct-segregant
  kind: primary_source
  reference: PMID:15169867 https://pmc.ncbi.nlm.nih.gov/articles/PMC491839/
  locator: Methods, disruption in CEN.PK2 and FOL1 Overexpression in Yeast. Table
    1, CEN.HE4 and YUG3. Table 3 and its strain descriptions.
  summary: The CEN.HE4 disruption retained the first 357 coding bases. The authors
    selected G418-resistant, Trp-positive segregants for YUG3. Table 1 lists pUG15
    without a chromosomal disruption for YUG3. Table 3 labels the sample FOL1 plus
    plasmid. The chromosomal contribution remains uncertain.
  accessed_at: '2026-12-31T09:01:01.685533Z'
  snapshot_sha256: 5303b1a517fdf4b6fa0e80173641c7a9d97e30c338b9009b661c8f8dac1267a8
  support: supports
- evidence_id: fol-construct-microscopy
  kind: primary_source
  reference: PMID:15169867 https://pmc.ncbi.nlm.nih.gov/articles/PMC491839/
  locator: Methods, electron microscopy, pUG16 construction. Figure 6a–c. Compare
    the pUG15 construction and Table 2.
  summary: The N-terminal GFP fusion in CEN.PK2 used the FOL1 fragment from pUG15.
    Its design places GFP ahead of the historical extension. The same insert also
    supplied the yeast overexpression plasmid. This comparison concerns the design
    of the reporter.
  accessed_at: '2026-12-31T09:01:01.685533Z'
  snapshot_sha256: 5303b1a517fdf4b6fa0e80173641c7a9d97e30c338b9009b661c8f8dac1267a8
  support: supports
- evidence_id: fol-construct-extract
  kind: primary_source
  reference: PMID:15169867 https://pmc.ncbi.nlm.nih.gov/articles/PMC491839/
  locator: Table 3, DHNA, HPPK and DHPS columns, and the yeast and bacterial expression
    assignments below the table.
  summary: The pUG15 sample had aldolase, kinase and synthase activities of 61.7,
    43.8 and 60 nmol per mg per hour. The corresponding XL1Blue values with pSH51
    were 364.0, 310.7 and 1714. The two hosts also differed in baseline activity.
    The comparison does not isolate an effect of the second codon.
  accessed_at: '2026-12-31T09:01:01.685533Z'
  snapshot_sha256: 5303b1a517fdf4b6fa0e80173641c7a9d97e30c338b9009b661c8f8dac1267a8
  support: supports
- evidence_id: pterin-balance-net
  kind: database
  reference: BiGG:AKP1 https://bigg.ucsd.edu/api/v2/models/iMM904/reactions/AKP1
  locator: AKP1, metabolites, bigg_id and stoichiometry for ahdt, h2o, dhnpt, h and
    pi in c.
  summary: The net conversion consumes one dihydroneopterin triphosphate and three
    waters. It yields one free dihydroneopterin, two hydrons and three phosphates.
    The equation specifies no intermediate.
  accessed_at: '2026-12-31T13:10:52.476565Z'
  snapshot_sha256: cd48cfae46b2219672a794693158471f983e6e9a016ff6e49a6f19dcd0d8818b
  support: supports
- evidence_id: pterin-balance-early
  kind: database
  reference: BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json
  locator: Zero-based reaction rows 487, 665, 664 and 1089, AKP1, DNTPPA, DNMPPA and
    PPA. Compare metabolites and gene_reaction_rule.
  summary: DNTPPA forms one dhpmp_c and one ppi_c. DNMPPA consumes the former and
    PPA consumes the latter. Adding the three equations gives AKP1. The gene rules
    assign YDL100C to DNMPPA, YBR011C to PPA and YDR481C to AKP1. DNTPPA has no gene
    rule.
  accessed_at: '2026-12-31T13:10:52.476565Z'
  snapshot_sha256: 878997a0a205e9a559642142c5085dcbd1d1e05b116c60032783e539b6ea39dd
  support: supports
- evidence_id: pterin-balance-late
  kind: database
  reference: BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json
  locator: Zero-based reaction rows 73, 397, 396 and 1319, AKP1, DNTPPA, DNMPPA and
    PPA. Compare metabolites and gene_reaction_rule.
  summary: DNTPPA forms one dhpmp_c and one ppi_c. DNMPPA consumes the former and
    PPA consumes the latter. Adding the three equations gives AKP1. The gene rules
    assign YDL100C to DNMPPA, YBR011C to PPA and YDR481C to AKP1. DNTPPA has no gene
    rule.
  accessed_at: '2026-12-31T13:10:52.476565Z'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
- evidence_id: pterin-balance-gem
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: Yeast-GEM v9.0.2, SBML reactions r_1744, r_0348, r_0568 and r_0188. Compare
    species s_0345, s_0633 and s_1322.
  summary: The two products of r_1744 include the linear monophosphate and diphosphate.
    The former supplies r_0348 and the latter supplies r_0568. These rows yield one
    and two phosphates, respectively. Their sum with r_1744 gives r_0188 without specifying
    which product reacts first.
  accessed_at: '2026-12-31T13:10:52.476565Z'
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
- evidence_id: pterin-balance-go
  kind: database
  reference: gomodel:YeastPathways_PWY-6147 https://current.geneontology.org/products/json/noctua-models-json.tgz
  locator: YeastPathways_PWY-6147.json, zero-based facts 2, 3, 5, 10, 17, 20 and 25.
    See also individuals ending in 0919 and 0922.
  summary: The first reaction feeds the second through a shared CHEBI:58762 individual.
    Both protein individuals have the generic protein type. The diphosphate output
    at fact 2 uses the acid CHEBI:29888. The charged equation here follows Rhea.
  accessed_at: '2026-12-31T13:10:52.476565Z'
  snapshot_sha256: 7a6999245e9265f2167d6e47c7565adb17433ad26611f1a877dc79564279523b
  support: supports
- evidence_id: pterin-balance-control
  kind: primary_source
  reference: PMID:12221287 https://pmc.ncbi.nlm.nih.gov/articles/PMC129472/
  locator: GCHI Assays, bracketed hydrolysis control. Results, Figure 3E and the cyclization
    test.
  summary: Yeast extract hydrolyzed triphosphate during the assay. The authors distinguished
    this effect from later phosphatase treatment. High pH can convert residual substrate
    to a resistant cyclic monophosphate. That product does not establish a free linear
    monophosphate in yeast.
  accessed_at: '2026-12-31T13:10:52.476565Z'
  snapshot_sha256: 4cbb66224eb4089d300df0e162bed1823d81d2a414490fd0fc3e17d00dd6ccfe
  support: supports
- evidence_id: pterin-balance-first
  kind: database
  reference: RHEA:25302 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 25303, substrates 25302_L and products 25302_R. Unit coefficients
    on all five contains1 links.
  summary: One triphosphate (CHEBI:58462) and water yield the linear monophosphate
    (CHEBI:58762), diphosphate (CHEBI:33019) and a hydron. This direction retains
    one phosphorus atom on the pterin.
  accessed_at: '2026-12-31T13:10:52.476565Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: pterin-balance-second
  kind: database
  reference: RHEA:25306 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 25308, substrates 25306_R and products 25306_L, four contains1 links.
  summary: In the hydrolytic direction the linear monophosphate and one water yield
    7,8-dihydroneopterin (CHEBI:17001) and one hydrogenphosphate (CHEBI:43474). This
    step consumes no free diphosphate.
  accessed_at: '2026-12-31T13:10:52.476565Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: pterin-balance-water
  kind: primary_source
  reference: PMID:6143570 https://pubmed.ncbi.nlm.nih.gov/6143570/
  locator: Abstract, single-turnover experiment in H₂¹⁸O, following the ATPγS stereochemistry
    experiment.
  summary: One turnover with inorganic diphosphate yielded one phosphate carrying
    a single oxygen-18 and one with only oxygen-16. The configuration experiment used
    a sulfur analog of ATP. The single turnover counts both phosphate products of
    diphosphate hydrolysis.
  accessed_at: '2026-12-31T13:10:52.476565Z'
  snapshot_sha256: 296235a8972b0ff5852b793c394e1f8c491709b5128eab311b396901240c79c8
  support: supports
- evidence_id: pterin-balance-order
  kind: primary_source
  reference: PMID:11279052 https://pubmed.ncbi.nlm.nih.gov/11279052/
  locator: Abstract, phosphate isotopomer time course during phosphate and water exchange.
  summary: The authors inferred that the phosphate containing oxygen from water leaves
    after the other phosphate. This order concerns two products at one active site.
    It does not order the two hydrolyses downstream of pterin cleavage.
  accessed_at: '2026-12-31T13:10:52.476565Z'
  snapshot_sha256: 0a24ff4d0072224460795116286fe4205f2dcd4fc173bf050759889f2ee912c0
  support: context_only
- evidence_id: pterin-balance-entry
  kind: database
  reference: UniProtKB:P00817 https://rest.uniprot.org/uniprotkb/P00817.json
  locator: S288C organism, primary accession, genes[0] and comments[0], reaction and
    Rhea cross-reference.
  summary: P00817 identifies IPP1 at YBR011C. The entry assigns diphosphate hydrolysis
    to the Rhea 24576 family. It does not establish which yeast protein formed diphosphate
    in the older assay.
  accessed_at: '2026-12-31T13:10:52.476565Z'
  snapshot_sha256: 895fdde13ab3a29ce26204f9252466a1b7402340363595c478befbedbb890833
  support: supports
- evidence_id: pterin-balance-prep
  kind: primary_source
  reference: PMID:1317797 https://pubmed.ncbi.nlm.nih.gov/1317797/
  locator: Page 463, abstract and Materials and methods, pyrophosphatase preparation.
    Page 465, comparison with the other enzyme form.
  summary: The authors purified inorganic pyrophosphatase from baker’s yeast. They
    distinguish this preparation from one with different kinetics. Their description
    does not identify a strain or link the preparation to an S288C sequence.
  accessed_at: '2026-12-31T13:10:52.476565Z'
  snapshot_sha256: 59c425261df51495345ce6e0e646e078c7cc867d57e25a7db8d095b44fe24019
  support: context_only
- evidence_id: pterin-balance-coupling
  kind: primary_source
  reference: PMID:1317797 https://pubmed.ncbi.nlm.nih.gov/1317797/
  locator: Page 464, Figure 1 and discussion of the two-step assay for synthesis in
    the medium.
  summary: ATP sulfurylase trapped newly formed diphosphate as ATP. The second assay
    used luciferase to measure ATP. Removing free diphosphate in the first assay allowed
    ATP to accumulate beyond the equilibrium amount of diphosphate.
  accessed_at: '2026-12-31T13:10:52.476565Z'
  snapshot_sha256: 59c425261df51495345ce6e0e646e078c7cc867d57e25a7db8d095b44fe24019
  support: supports
- evidence_id: pterin-balance-dependence
  kind: primary_source
  reference: PMID:1317797 https://pubmed.ncbi.nlm.nih.gov/1317797/
  locator: Pages 464–465, Figure 2 and the paragraph immediately preceding initial
    rates of hydrolysis.
  summary: The synthesis rate scaled with pyrophosphatase concentration. The dependence
    on phosphate was sigmoidal, consistent with two phosphates as substrates. Neither
    the curve nor the ATP readout counts protons.
  accessed_at: '2026-12-31T13:10:52.476565Z'
  snapshot_sha256: 59c425261df51495345ce6e0e646e078c7cc867d57e25a7db8d095b44fe24019
  support: supports
- evidence_id: pterin-balance-solution
  kind: primary_source
  reference: PMID:1317797 https://pubmed.ncbi.nlm.nih.gov/1317797/
  locator: Page 466, Figure 6 and equilibrium of pyrophosphate synthesis in solution.
  summary: In a separate equilibrium measurement the authors quantified diphosphate
    after quenching. They estimated that less than 2% of the total was enzyme bound
    under those conditions. The analysis used 50 measurements. This provides evidence
    for product in solution independently of the initial-rate experiment.
  accessed_at: '2026-12-31T13:10:52.476565Z'
  snapshot_sha256: 59c425261df51495345ce6e0e646e078c7cc867d57e25a7db8d095b44fe24019
  support: supports
- evidence_id: pterin-balance-forward
  kind: database
  reference: RHEA:24577 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: RDF 24577, substrates 24576_L, contains1 for Compound_2106 and Compound_1283.
    Products 24576_R, contains2 for Compound_5518 and contains1 for Compound_3249.
  summary: One diphosphate trianion and one water give two hydrogenphosphates and
    one hydron. Both sides have three hydrogen, eight oxygen and two phosphorus atoms,
    with total charge −3.
  accessed_at: '2026-12-31T13:10:52.476565Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: pterin-balance-reverse
  kind: database
  reference: RHEA:24578 https://www.rhea-db.org/rhea/24578
  locator: RDF 24578, substrates 24576_R and products 24576_L. Compare contains2 for
    Compound_5518 with contains1 for Compound_3249, Compound_2106 and Compound_1283.
  summary: The reverse equation consumes two hydrogenphosphates and a hydron and releases
    one diphosphate trianion and one water. The hydron and water terms reflect the
    chosen molecular forms. They are not measurements of transport or solvent exchange.
  accessed_at: '2026-12-31T13:10:52.476565Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: fol1-recovery-reuse
  kind: primary_source
  reference: PMID:38636458 https://pmc.ncbi.nlm.nih.gov/articles/PMC11075746/
  locator: Results P11 and STAR Methods P75, initiation profiling. See reference 6
    and Eisenberg et al. (2020), Figure 6H–I.
  summary: Higdon and colleagues reanalyzed initiation profiles from the earlier SK1
    study to find internal starts. These two analyses share data. The second call
    for FOL1 does not independently replicate the first.
  accessed_at: '2026-12-31T20:50:18.336457Z'
  snapshot_sha256: 5ea6125cc5ef672a9ddbf0ca410ad4ed4a83e00e238a9ceb3167914870fb8bdf
  support: supports
- evidence_id: fol1-recovery-offset
  kind: primary_source
  reference: PMID:38636458 https://pmc.ncbi.nlm.nih.gov/articles/PMC11075746/
  locator: Linked Table S1, mmc2.xlsx, Sheet 1, row 313, columns A–L and header row
    2. See STAR Methods P75.
  summary: The YNL256W entry has an in-frame ATG 19 codons after the annotated start
    and ten time points with a call. This places the internal start at Met20. The
    TSS field reads NA and does not establish an alternative transcript.
  accessed_at: '2026-12-31T20:50:18.336457Z'
  snapshot_sha256: 5ea6125cc5ef672a9ddbf0ca410ad4ed4a83e00e238a9ceb3167914870fb8bdf
  support: supports
- evidence_id: fol1-recovery-scores
  kind: primary_source
  reference: DOI:10.1016/j.cels.2024.03.005 https://ars.els-cdn.com/content/image/1-s2.0-S2405471224000905-mmc6.xlsx
  locator: Table S5, mmc6.xlsx, Sheet1, A113:Z113, headers in row 1. Join to Table
    S1 by YNL256W_806aa_ATG.
  summary: DeepLoc scores for mitochondria and cytoplasm are 0.9194 and 0.0582 for
    the annotated form, respectively. For the shorter form they are 0.0597 and 0.6632.
    These values predict localization from sequence. They do not measure the distribution
    of either product in cells.
  accessed_at: '2026-12-31T20:50:18.336457Z'
  snapshot_sha256: 3831961c2caa78846e4321f2629e13e455f8d7968ad585ee45f71cd9b05c16b1
  support: supports
- evidence_id: fol1-recovery-regions
  kind: database
  reference: UniProtKB:P53848 https://rest.uniprot.org/uniprotkb/P53848.json
  locator: 'Reviewed entry 209, #/sequence, version 2, and #/features/3 through #/features/6.'
  summary: The S288C reference has methionines at positions 1 and 20. A start at Met20
    would retain both annotated aldolase regions at 22–144 and 147–284, the kinase
    at 295–466 and the synthase at 506–824. Retaining these regions does not establish
    catalytic activity.
  accessed_at: '2026-12-31T20:50:18.336457Z'
  snapshot_sha256: e5acc32c05acc49e183bee643c92fc1cf2b4206eea73e3c97fb3e6460082af7d
  support: supports
- evidence_id: fol1-recovery-capture
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: PMC12317151, Figure 1G and paragraphs Par17 and Par50, APEX comparison
    and mass spectrometry.
  summary: The authors recovered biotinylated proteins on streptavidin before digestion.
    Peptides identify sequence present in the recovered material. Their positions
    do not locate the biotin label, the active site relative to a membrane or a processing
    site.
  accessed_at: '2026-12-31T20:50:18.336457Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: fol1-recovery-runs
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: Data availability, PRIDE PXD057245, txt.zip, txt/summary.txt lines 14–25
    and 38–49, Experiment and Raw file. See txt/parameters.txt, Match between runs.
  summary: Each of the S1 and S2 wild-type series has four matrix, four intermembrane
    space and four mock runs. Matching between runs was enabled. Counts here use only
    identifications marked By MS/MS in each run and keep the two series distinct.
  accessed_at: '2026-12-31T20:50:18.336457Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: fol1-recovery-map
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: PRIDE PXD057245, txt.zip, txt/proteinGroups.txt line 1597, group 1595,
    and txt/peptides.txt, Protein group IDs, Start position and End position.
  summary: All 58 unique peptide assignments for FOL1 group P53848 align to the reviewed
    sequence. Three start before Met20. Peptide 14538 covers residues 4–12, peptide
    9625 covers 13–21 and peptide 9626 covers 13–27. The last two share a start position.
  accessed_at: '2026-12-31T20:50:18.336457Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: fol1-recovery-matrix
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: PRIDE PXD057245, txt.zip, txt/peptides.txt lines 14540, 9627 and 9628,
    Identification type columns for S1_WT_MATRIX and S2_WT_MATRIX, runs 1–4.
  summary: Tandem mass spectra identified residues 4–12 in five matrix runs, 13–21
    in five and 13–27 in one. Counting each run once, at least one of these three
    peptides occurs by direct identification in four of four runs in each series.
    All three peptides contain sequence missing from a Met20 product.
  accessed_at: '2026-12-31T20:50:18.336457Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: fol1-recovery-control
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: PRIDE PXD057245, txt.zip, txt/peptides.txt, group 1595, lines 14540, 9627
    and 9628 versus the other 55 rows. S1 and S2 WT_IMS and WT control columns 1–4.
  summary: None of the three peptides with sequence before Met20 was identified in
    the eight intermembrane space runs or the eight mock runs. Other Fol1 peptides
    had direct identifications in six intermembrane space runs and two mock runs.
    These controls do not establish exclusive localization.
  accessed_at: '2026-12-31T20:50:18.336457Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: fol1-recovery-proteinGroups
  kind: primary_source
  reference: PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245
  locator: txt.zip, txt/proteinGroups.txt, line 1597, id 1595, Protein IDs and Peptide
    IDs.
  summary: The group contains P53848 alone. Its 58 peptide IDs match the 58 rows assigned
    to FOL1. A unique match to the protein does not imply a unique initiation site.
  accessed_at: '2026-12-31T20:50:18.336457Z'
  snapshot_sha256: c7259cf8cba97866fe0c0514c9d0f6a174025360a40b274a73879cf21b015c75
  support: supports
- evidence_id: fol1-recovery-peptides
  kind: primary_source
  reference: PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245
  locator: txt.zip, txt/peptides.txt, group 1595. Compare the three intervals starting
    before Met20 with the remaining 55, by Identification type.
  summary: Matrix runs 1–4 yielded 8, 13, 15 and 16 direct peptide identifications
    in S1 and 26, 29, 31 and 38 in S2. Counts for the three early intervals alone
    were 1, 1, 2 and 1 in S1 and 1, 1, 2 and 2 in S2. No control had an identification
    at those intervals.
  accessed_at: '2026-12-31T20:50:18.336457Z'
  snapshot_sha256: 1c9a90530e0e5352da4f976f4a7ed9936eb3aa89f25c41e8ec58baa03fbf5d21
  support: supports
- evidence_id: fol1-recovery-summary
  kind: primary_source
  reference: PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245
  locator: txt.zip, txt/summary.txt, Experiment and Raw file columns, lines 14–25
    and 38–49.
  summary: The deposited wild-type samples fall into S1 and S2. In each series suffixes
    MATRIX and IMS designate the two reporters. The four wild-type runs without either
    suffix are the mock comparison. I counted runs separately within each series.
  accessed_at: '2026-12-31T20:50:18.336457Z'
  snapshot_sha256: 2f4eb5f748b158348196b530f6040a9ac4148a45b470cfbb80cef933fbff1563
  support: supports
- evidence_id: fol1-recovery-parameters
  kind: primary_source
  reference: PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245
  locator: txt.zip, txt/parameters.txt, Version and Match between runs.
  summary: MaxQuant 2.6.4.0 had matching enabled. For residues 4–12 the search reported
    five matrix runs with tandem spectra and three by matching. The corresponding
    counts were five and one for 13–21 and one and one for 13–27. I excluded the matches
    when testing coverage in each run.
  accessed_at: '2026-12-31T20:50:18.336457Z'
  snapshot_sha256: 2af280327bf287109488cd2ea531b62e0e13d55b996175c0cc92bf71a6143b0f
  support: supports
- evidence_id: fol1-recovery-S1
  kind: primary_source
  reference: PMID:38636458 https://ars.els-cdn.com/content/image/1-s2.0-S2405471224000905-mmc2.xlsx
  locator: Table S1, mmc2.xlsx, Sheet 1, row 313, columns A–L and header row 2.
  summary: The locus YNL256W, the 19-codon offset and ten reported calls identify
    the entry for the internal start. The same identifier links the initiation call
    to the two DeepLoc predictions in Table S5. I used the offset for numbering and
    drew no conclusion about mature protein length.
  accessed_at: '2026-12-31T20:50:18.336457Z'
  snapshot_sha256: 3756683f66572a8d1f67511bb24425fd76462963bdd7ba0b7a4cc0469505f469
  support: supports
- evidence_id: fol1-recovery-index
  kind: database
  reference: PMID:38636458 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A38636458+AND+SRC%3AMED&resultType=core&format=json
  locator: Europe PMC MED record, pmid, doi and pmcid.
  summary: PMID:38636458, DOI:10.1016/j.cels.2024.03.005 and PMC11075746 identify
    one study. The manuscript and its linked workbooks provide different parts of
    the same analysis.
  accessed_at: '2026-12-31T20:50:18.336457Z'
  snapshot_sha256: 898c7914ffc26227ad901c26f74eb6cbce5d9adbd0987cec00e619e31e3efbab
  support: context_only
- evidence_id: prb1-activation-identity
  kind: database
  reference: UniProtKB:P09232 https://rest.uniprot.org/uniprotkb/P09232.json
  locator: '#/genes/0, #/organism/taxonId, #/proteinDescription and #/uniProtKBCrossReferences/25.'
  summary: The reviewed S288C entry identifies PRB1 at YEL060C as SGD S000000786.
    The recommended name is Cerevisin and the alternative names include vacuolar protease
    B.
  accessed_at: '2027-01-01T02:29:33.559195Z'
  snapshot_sha256: 4a212517a985c4a140efa97717fd043fbf660076596828e0de2fc7aa817a4b39
  support: supports
- evidence_id: prb1-activation-location
  kind: database
  reference: UniProtKB:P09232 https://rest.uniprot.org/uniprotkb/P09232.json
  locator: '#/comments/2/subcellularLocations/0/location, SL-0272.'
  summary: The reviewed entry places Prb1 in the vacuole. This annotation alone does
    not distinguish the processing intermediates.
  accessed_at: '2027-01-01T02:29:33.559195Z'
  snapshot_sha256: 4a212517a985c4a140efa97717fd043fbf660076596828e0de2fc7aa817a4b39
  support: supports
- evidence_id: prb1-activation-order
  kind: primary_source
  reference: PMID:2645294 https://pmc.ncbi.nlm.nih.gov/articles/PMC2115423/
  locator: Figures 9A–B and 10A, pp. 317–318, and discussion of vacuolar processing
    on p. 322.
  summary: In the pulse chase, the 40 kDa form of protease B preceded a short-lived
    37–38 kDa intermediate and the mature 31 kDa protein. An antibody to the mature
    amino terminus recognized both the 40 and 31 kDa forms. The comparison supports
    processing toward the carboxyl end without mapping a scissile bond.
  accessed_at: '2027-01-01T02:29:33.559195Z'
  snapshot_sha256: b97ea44ac84a260cb11e8b03eff52ce826b6821c15dd346c0b25c08994deb2cb
  support: supports
- evidence_id: prb1-activation-cross
  kind: primary_source
  reference: PMID:2645294 https://pmc.ncbi.nlm.nih.gov/articles/PMC2115423/
  locator: Figure 11 and accompanying text on p. 319, BJ3496 × BJ52. See also the
    discussion on p. 322.
  summary: The prb1-628 strain BJ52 accumulated a 37 kDa band alongside mature-size
    protein. Only the 40 kDa species was detected in the pep4 prb1 double mutant.
    The pep4 block precedes the step slowed by prb1-628. Similar migration alone does
    not identify the mutant band with the transient intermediate.
  accessed_at: '2027-01-01T02:29:33.559195Z'
  snapshot_sha256: b97ea44ac84a260cb11e8b03eff52ce826b6821c15dd346c0b25c08994deb2cb
  support: supports
- evidence_id: prb1-activation-pep
  kind: primary_source
  reference: PMID:2645294 https://pmc.ncbi.nlm.nih.gov/articles/PMC2115423/
  locator: Discussion, p. 322, paragraphs on processing of the 40 kDa precursor and
    other PEP mutants.
  summary: The authors assign the usual transition from 40 to 37 kDa to the PEP4 product,
    protease A. They discuss other genes affecting maturation and leave the enzyme
    for the final step uncertain.
  accessed_at: '2027-01-01T02:29:33.559195Z'
  snapshot_sha256: b97ea44ac84a260cb11e8b03eff52ce826b6821c15dd346c0b25c08994deb2cb
  support: supports
- evidence_id: prb1-activation-donors
  kind: primary_source
  reference: PMID:15286284 https://faculty.washington.edu/merza/assets/papers/04merz_wickner_pnas.pdf
  locator: Introduction and Materials and Methods, pp. 11548–11549, strains, plasmids
    and vacuole preparations.
  summary: BJ3505 lacks functional Pep4 and Prb1 and supplies the PHO8 precursor.
    The pho8 deletion strain DKY6281 supplies vacuolar proteases. Its derivatives
    AMY45, AMY47 and AMY49 carry the empty vector, extra PRB1 and extra PEP4, respectively.
  accessed_at: '2027-01-01T02:29:33.559195Z'
  snapshot_sha256: dbf005697f2b9f30193c337b0772ad784819cd53edaed12c69e51e301026edfd
  support: supports
- evidence_id: prb1-activation-readout
  kind: primary_source
  reference: PMID:15286284 https://faculty.washington.edu/merza/assets/papers/04merz_wickner_pnas.pdf
  locator: Materials and Methods, p. 11549, alkaline phosphatase assay and definition
    of units.
  summary: The authors measured release of p-nitrophenolate from p-nitrophenyl phosphate.
    The lysate rate measures how quickly active Pho8 appears. It does not count precursor
    cleavages or measure a pterin reaction.
  accessed_at: '2027-01-01T02:29:33.559195Z'
  snapshot_sha256: dbf005697f2b9f30193c337b0772ad784819cd53edaed12c69e51e301026edfd
  support: supports
- evidence_id: prb1-activation-inhibitors
  kind: primary_source
  reference: PMID:15286284 https://faculty.washington.edu/merza/assets/papers/04merz_wickner_pnas.pdf
  locator: Figure 1A–B and Results, pp. 11549–11550, inhibitor addition before or
    after incubation.
  summary: PMSF inhibited activation in intact vacuole reactions and lysates. The
    membrane-impermeant Prb1 inhibitor IB2 blocked activation only in lysates. Addition
    at the end preserved activity. The protection in intact vacuoles places the sensitive
    activation step inside the vacuole.
  accessed_at: '2027-01-01T02:29:33.559195Z'
  snapshot_sha256: dbf005697f2b9f30193c337b0772ad784819cd53edaed12c69e51e301026edfd
  support: supports
- evidence_id: prb1-activation-pepstatin
  kind: primary_source
  reference: PMID:15286284 https://faculty.washington.edu/merza/assets/papers/04merz_wickner_pnas.pdf
  locator: Figure 1B and Results, pp. 11549–11550, protease inhibition in dilute lysates.
  summary: Pepstatin A did not block Pho8 activation in lysates that already contained
    active proteases. A prior role for Pep4 in Prb1 maturation can account for dependence
    on Pep4 in cells without requiring Pep4 to act directly on Pho8 during the assay.
  accessed_at: '2027-01-01T02:29:33.559195Z'
  snapshot_sha256: dbf005697f2b9f30193c337b0772ad784819cd53edaed12c69e51e301026edfd
  support: supports
- evidence_id: prb1-activation-rates
  kind: primary_source
  reference: PMID:15286284 https://faculty.washington.edu/merza/assets/papers/04merz_wickner_pnas.pdf
  locator: Results, p. 11550, paragraph comparing DKY6281 derivatives. See the separate
    examples in Figure 2 insets.
  summary: With extra Prb1, the rate of appearance of Pho8 activity in detergent lysates
    was 0.064 ± 0.018 units/min versus 0.020 ± 0.004 with vector alone (means ± SD,
    five experiments). Extra Pep4 gave 0.021 ± 0.005 units/min in three experiments.
  accessed_at: '2027-01-01T02:29:33.559195Z'
  snapshot_sha256: dbf005697f2b9f30193c337b0772ad784819cd53edaed12c69e51e301026edfd
  support: supports
- evidence_id: prb1-activation-intact
  kind: primary_source
  reference: PMID:15286284 https://faculty.washington.edu/merza/assets/papers/04merz_wickner_pnas.pdf
  locator: Figure 2A–B and insets, p. 11551, and accompanying Results on p. 11550.
  summary: Extra Prb1 accelerated activation in dilute lysates from the same preparations.
    The time courses for fusion of intact vacuoles were similar with and without extra
    Prb1, including after synchronized docking. Reporter activation did not set the
    observed fusion rate.
  accessed_at: '2027-01-01T02:29:33.559195Z'
  snapshot_sha256: dbf005697f2b9f30193c337b0772ad784819cd53edaed12c69e51e301026edfd
  support: supports
- evidence_id: prb1-activation-residual
  kind: primary_source
  reference: PMID:15286284 https://faculty.washington.edu/merza/assets/papers/04merz_wickner_pnas.pdf
  locator: Results, p. 11550, text immediately below Figure 1. The deletion and complementation
    results are reported without plots.
  summary: The authors report that BY4742 vacuoles lacking Prb1 typically retained
    about a quarter of parental Pho8 activity. They also report rescue by extra PEP4
    in the pep4 prb1 prc1 mutant BJ2168. They propose a slower route independent of
    Prb1. The residual activity does not identify its protease.
  accessed_at: '2027-01-01T02:29:33.559195Z'
  snapshot_sha256: dbf005697f2b9f30193c337b0772ad784819cd53edaed12c69e51e301026edfd
  support: supports
- evidence_id: prb1-activation-merz-index
  kind: database
  reference: PMID:15286284 https://europepmc.org/article/MED/15286284
  locator: Europe PMC MED record, id, doi, title and pageInfo.
  summary: The cell-free fusion study is PMID:15286284, DOI:10.1073/pnas.0404583101,
    pp. 11548–11553. Figures 1 and 2 and the accompanying results provide the activation
    evidence.
  accessed_at: '2027-01-01T02:29:33.559195Z'
  snapshot_sha256: b4034ace5a1cfe94207cb8bcd39a3529ae6a74b9f180f87e7523468731fc9936
  support: supports
- evidence_id: prb1-activation-prb-index
  kind: database
  reference: PMID:2645294 https://europepmc.org/article/MED/2645294
  locator: Europe PMC MED record, id, pmcid, doi, title and pageInfo.
  summary: The protease B processing study is PMID:2645294, DOI:10.1083/jcb.108.2.309,
    PMC2115423. The pulse chase and genetic cross are distinct experiments in that
    paper.
  accessed_at: '2027-01-01T02:29:33.559195Z'
  snapshot_sha256: e77ea1e8f558c4d4b26bd3116ca17ab1403b9e3c2db35fe0eff6900b5fcc6b06
  support: supports
- evidence_id: prb1-activation-fusion-index
  kind: database
  reference: PMID:17664431 https://europepmc.org/article/MED/17664431
  locator: Europe PMC MED record, abstractText, description of the standard fusion
    assay.
  summary: Jun and Wickner identify the standard reporter as pro-Pho8 in protease-deficient
    vacuoles and describe a separate split beta-lactamase assay. Recovery of activity
    reports content mixing. The abstract gives no evidence of pterin turnover.
  accessed_at: '2027-01-01T02:29:33.559195Z'
  snapshot_sha256: e4af3ee0ce1676922f6c11ef4662393f17dd7b894f926cb99c55c9523362665f
  support: supports
- evidence_id: pho8-reporter-precursor
  kind: primary_source
  reference: PMID:7741731 https://europepmc.org/article/MED/7741731
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, sentences 2–4.'
  summary: Noda et al. describe an inactive modified alkaline phosphatase precursor
    in the cytosol. During starvation, processing and activity appeared together and
    the mature form localized to the vacuole. Disruption of APG1 abolished both readouts
    in that experiment.
  accessed_at: '2027-01-01T08:52:23.383842Z'
  snapshot_sha256: b57f7cdd8e961d7b3870f95f085a9ae6e4af40d01c1bd8e972523e835449f366
  support: supports
- evidence_id: pho8-reporter-background
  kind: primary_source
  reference: DOI:10.7554/eLife.07736.023 https://pmc-oa-opendata.s3.amazonaws.com/PMC4424281.1/elife07736s007.xlsx
  locator: Supplementary file 7, Blatt1, A9–B17. Compare the strain exceptions in
    the article methods.
  summary: YCK804, DTY530 and DTY529 carry PHO8Δ60 and a disruption of PHO13. DTY530
    also lacks VPS4 and DTY529 lacks ATG8. Only YCK804 names BY4742 in these three
    rows. The table lists separate vps4 and atg8 mutants in the SEY6210 series.
  accessed_at: '2027-01-01T08:52:23.383842Z'
  snapshot_sha256: 65be7093dfcf038b2500cb062cdc8075dcadf20f89a73ed8aa6ed7170e6e187b
  support: supports
- evidence_id: pho8-reporter-methods
  kind: primary_source
  reference: PMID:25902403 https://pmc-oa-opendata.s3.amazonaws.com/PMC4424281.1/PMC4424281.1.xml
  locator: Materials and methods, strain backgrounds and the two Pho8 assays. Compare
    Figures 3D and 5C.
  summary: The authors distinguish the Pho8Δ60 reporter in BY strains from the fluorigenic
    assay for endogenous soluble Pho8 in the SEY6210 series. The comparisons use different
    strain backgrounds and sampling times.
  accessed_at: '2027-01-01T08:52:23.383842Z'
  snapshot_sha256: 6ce227e33cd092924800f94d52a2e82d8e421956a82f8c08aa1b57bbd9847aef
  support: supports
- evidence_id: pho8-reporter-contrast
  kind: primary_source
  reference: PMID:25902403 https://pmc-oa-opendata.s3.amazonaws.com/PMC4424281.1/PMC4424281.1.xml
  locator: Figure 3D and Results, autophagy in ESCRT mutants. Read together with the
    eight-replicate figure legend.
  summary: After four hours of starvation, mean Pho8Δ60 activity in wild type and
    the vps4 mutant exceeded 400% of the wild-type value in rich medium. In the atg8
    mutant the mean stayed near its starting level. The common denominator differs
    from each mutant’s own baseline.
  accessed_at: '2027-01-01T08:52:23.383842Z'
  snapshot_sha256: 6ce227e33cd092924800f94d52a2e82d8e421956a82f8c08aa1b57bbd9847aef
  support: supports
- evidence_id: pho8-reporter-time
  kind: primary_source
  reference: PMID:25902403 https://pmc-oa-opendata.s3.amazonaws.com/PMC4424281.1/PMC4424281.1.xml
  locator: Figure 1, figure supplement 1C and legend, six replicates. Compare the
    normalization in Figure 3D.
  summary: The time course sets wild-type Pho8Δ60 activity at 20 hours to 100%. The
    atg8 mutant gave a small signal at 20 hours, about a tenth of the wild-type value
    by inspection. The early comparison does not imply zero signal at all times.
  accessed_at: '2027-01-01T08:52:23.383842Z'
  snapshot_sha256: 6ce227e33cd092924800f94d52a2e82d8e421956a82f8c08aa1b57bbd9847aef
  support: supports
- evidence_id: pho8-reporter-native
  kind: primary_source
  reference: PMID:25902403 https://pmc-oa-opendata.s3.amazonaws.com/PMC4424281.1/PMC4424281.1.xml
  locator: Figure 5C, endogenous soluble Pho8 at 0, 3 and 18 hours, four replicates.
    Compare the Results on vacuolar activity.
  summary: At three hours the atg8 mutant retained a large rise in soluble Pho8 activity,
    while the vps4 mutant showed a smaller rise. At 18 hours the atg8 and atg5 means
    were both between 3 and 4 on the plot, compared with just over 8 in wild type.
    The plot uses the starting wild-type activity as its reference.
  accessed_at: '2027-01-01T08:52:23.383842Z'
  snapshot_sha256: 6ce227e33cd092924800f94d52a2e82d8e421956a82f8c08aa1b57bbd9847aef
  support: supports
- evidence_id: pho8-reporter-reporter-fig3
  kind: primary_source
  reference: DOI:10.7554/eLife.07736.007 https://pmc-oa-opendata.s3.amazonaws.com/PMC4424281.1/elife07736f003.jpg
  locator: Figure 3D, rich medium and four hours of starvation.
  summary: The rich-medium vps4 mean starts above the wild-type reference. Both means
    exceed 400% on the common scale after starvation. The four-hour vps4 mean is about
    three times its own starting value by inspection.
  accessed_at: '2027-01-01T08:52:23.383842Z'
  snapshot_sha256: 28581de204d4ad426b9b702e6f1d538a283decfa26cdf24e262facbfbf986eb1
  support: supports
- evidence_id: pho8-reporter-reporter-fig1s1
  kind: primary_source
  reference: DOI:10.7554/eLife.07736.004 https://pmc-oa-opendata.s3.amazonaws.com/PMC4424281.1/elife07736fs001.jpg
  locator: Figure 1, figure supplement 1C, time course from rich medium through 20
    hours.
  summary: The early atg8 values lie near baseline, while a small signal is visible
    at 20 hours. The denominator here is the late wild-type value. Percentages from
    this panel and Figure 3D cannot be combined into one time course.
  accessed_at: '2027-01-01T08:52:23.383842Z'
  snapshot_sha256: 4de643e4bedc144119542b9062ea1b285ec0a5d723c04c37c7ad60ad3cd5e965
  support: supports
- evidence_id: pterin-products-substrate
  kind: primary_source
  reference: PMID:38888337 https://pmc.ncbi.nlm.nih.gov/articles/PMC11267939/
  locator: PMC11267939, Results s2-3 and s2-4, Figures 5A–C and 6A. See Methods s4-2
    and s4-5 to s4-7.
  summary: Recombinant E. coli FolE produced the substrate for the purified L. reuteri
    enzyme. The triphosphate signal at m/z 493.989 appeared with FolE. The HPLC peak
    near 5.4 minutes decreased upon addition of Lreu_1276. Both proteins carried an
    N-terminal His tag.
  accessed_at: '2027-01-01T14:32:16.464000Z'
  snapshot_sha256: 9051197e1587f5873223184d35310610a815fc3c508873800d30e87f24bf72ca
  support: context_only
- evidence_id: pterin-products-control
  kind: primary_source
  reference: PMID:38888337 https://pmc.ncbi.nlm.nih.gov/articles/PMC11267939/
  locator: PMC11267939, Discussion s3, paragraph on manganese and spontaneous degradation.
    Compare Figure 6A and Methods s4-7.
  summary: The authors observed loss of dihydroneopterin triphosphate in manganese
    without detectable monophosphate at the sampled times up to five hours. Monophosphate
    appeared with Lreu_1276. Substrate loss alone would be ambiguous in this system.
  accessed_at: '2027-01-01T14:32:16.464000Z'
  snapshot_sha256: 9051197e1587f5873223184d35310610a815fc3c508873800d30e87f24bf72ca
  support: context_only
- evidence_id: pterin-products-product
  kind: primary_source
  reference: PMID:38888337 https://pmc.ncbi.nlm.nih.gov/articles/PMC11267939/
  locator: PMC11267939, Results s2-4, Figure 6A–C and Methods s4-7.
  summary: With purified L. reuteri Lreu_1276, a new HPLC peak near 6.6 minutes matched
    the monophosphate standard. A separate LC-MS comparison showed a prominent signal
    at m/z 334.056 near 6.7 minutes with the enzyme. These measurements identify the
    pterin product and leave the inorganic product undetermined.
  accessed_at: '2027-01-01T14:32:16.464000Z'
  snapshot_sha256: 9051197e1587f5873223184d35310610a815fc3c508873800d30e87f24bf72ca
  support: context_only
- evidence_id: pterin-products-inorganic
  kind: primary_source
  reference: PMID:38888337 https://pmc.ncbi.nlm.nih.gov/articles/PMC11267939/
  locator: PMC11267939, Methods s4-11, quantification of pyrophosphate and phosphate.
  summary: In the Lreu_1276 experiment, a coupled assay measured free diphosphate
    through NADPH formation at 340 nm. A separate colorimetric assay measured free
    orthophosphate at 620 nm against a phosphate calibration curve.
  accessed_at: '2027-01-01T14:32:16.464000Z'
  snapshot_sha256: 9051197e1587f5873223184d35310610a815fc3c508873800d30e87f24bf72ca
  support: context_only
- evidence_id: pterin-products-yield
  kind: primary_source
  reference: PMID:38888337 https://pmc.ncbi.nlm.nih.gov/articles/PMC11267939/
  locator: PMC11267939, Results s2-7, reaction stoichiometry and reaction mechanism.
    Compare Methods s4-11.
  summary: With 107 µM triphosphate, the authors report 106 ± 1 µM monophosphate and
    88 ± 6 µM diphosphate for L. reuteri Lreu_1276. They detected no free phosphate
    production. This supports diphosphate release in the bacterial assay, with less
    diphosphate recovered than monophosphate.
  accessed_at: '2027-01-01T14:32:16.464000Z'
  snapshot_sha256: 9051197e1587f5873223184d35310610a815fc3c508873800d30e87f24bf72ca
  support: context_only
- evidence_id: pterin-products-cyclic
  kind: primary_source
  reference: PMID:12221287 https://pmc.ncbi.nlm.nih.gov/articles/PMC129472/
  locator: PMC129472, GCHI assays sec6, preparation of standards, and Results sec11,
    Figure 3D–E and accompanying text.
  summary: The authors oxidized the FolE product before preparing the cyclic standard.
    The oxidized tomato enzyme product also gave a peak matching cyclic neopterin
    monophosphate after alkaline treatment. The wild-type yeast trace in panel D shows
    processed neopterin. Panel E tests the tomato enzyme.
  accessed_at: '2027-01-01T14:32:16.464000Z'
  snapshot_sha256: 4cbb66224eb4089d300df0e162bed1823d81d2a414490fd0fc3e17d00dd6ccfe
  support: supports
- evidence_id: pterin-products-lreu-f5
  kind: primary_source
  reference: PMID:38888337 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/38fd/11267939/3812d3687e34/aem.00814-24.f005.jpg
  locator: Figure 5A–C, E. coli FolE substrate preparation, traces with and without
    enzyme.
  summary: The new peak in the red HPLC trace is near 5.4 minutes. The extracted mass
    trace in panel C peaks near 7.7 minutes. Panel B lacks that peak. The plots use
    different separation methods.
  accessed_at: '2027-01-01T14:32:16.464000Z'
  snapshot_sha256: 6ac9c4bfe6d6fb05c54cb8ce9f00954c570545f54602d78758c14874036e151b
  support: context_only
- evidence_id: pterin-products-lreu-f6
  kind: primary_source
  reference: PMID:38888337 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/38fd/11267939/53a4e98369af/aem.00814-24.f006.jpg
  locator: Figure 6A–C, Lreu_1276, standard and enzyme controls.
  summary: The red HPLC trace overlaps the monophosphate standard near 6.6 minutes.
    The mass trace in panel C has a large peak near 6.7 minutes. The small signal
    in the control in panel B occurs earlier, near six minutes.
  accessed_at: '2027-01-01T14:32:16.464000Z'
  snapshot_sha256: 3ccef4ee3438d322ed7d3dd057cfee91b58ee680dba39a135a90b84c5c5c37e1
  support: context_only
- evidence_id: pterin-products-rhea
  kind: database
  reference: RHEA:25303
  locator: Rhea 142 RDF, rh:25303, rh:citation, rh:substrates and rh:products. Follow
    rh:contains1 on rh:25302_L and rh:25302_R to the five compound accessions.
  summary: The approved direction cites PMID 38888337. It assigns dihydroneopterin
    triphosphate and water as inputs, and the linear monophosphate, diphosphate and
    one hydron as outputs. The citation concerns a bacterial catalyst.
  accessed_at: '2027-01-01T14:32:16.464000Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: pterin-routing-early
  kind: database
  reference: RHEA:17473 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142, direction 17474, sides 17473_L and 17473_R. Compare the compound
    formulas for CHEBI:37565 and CHEBI:58462.
  summary: GTP and the pterin product each contain three phosphorus atoms. Water,
    formate and the hydron contain none. All three phosphorus atoms therefore remain
    on the pterin in this equation.
  accessed_at: '2027-01-01T20:55:34.251565Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: pterin-routing-pools
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: Yeast9 SBML, products of r_1744 and r_0351. Compare the compartment attributes
    of s_0633 and s_0636 and the substrates of r_0350.
  summary: The proposed triphosphate cleavage releases cytosolic diphosphate (s_0633).
    The synthase reaction with activated pterin releases mitochondrial diphosphate
    (s_0636). The alternative synthase reaction uses the unactivated pterin and releases
    water instead.
  accessed_at: '2027-01-01T20:55:34.251565Z'
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
- evidence_id: pterin-routing-mono
  kind: database
  reference: RHEA:25306 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142, 25308, substrates on 25306_R and products on 25306_L. Compare
    the formulas for CHEBI:58762, CHEBI:17001 and CHEBI:43474.
  summary: In the hydrolysis direction the monophosphate supplies one phosphorus atom.
    It occurs in the phosphate product. Free dihydroneopterin has formula C9H13N5O4.
    The right-to-left direction of the master record matches the forward arrow on
    the yeast activity.
  accessed_at: '2027-01-01T20:55:34.251565Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: pterin-routing-transport
  kind: database
  reference: BiGG:DHNPTtm https://bigg.ucsd.edu/api/v2/universal/reactions/DHNPTtm
  locator: Universal reaction DHNPTtm, metabolites[0] and metabolites[1], bigg_id,
    compartment_bigg_id and stoichiometry.
  summary: The signed coefficients for dhnpt are −1 in c and +1 in m. Thus the written
    direction withdraws one molecule from the cytosolic pool for each molecule it
    adds to the mitochondrial pool.
  accessed_at: '2027-01-01T20:55:34.251565Z'
  snapshot_sha256: 2975676a77993871baab9e20ccc6ba88621323b105f633f110656353f0f9e726
  support: supports
- evidence_id: pterin-routing-uptake
  kind: database
  reference: BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json
  locator: Model JSON, reactions DHNPTtm and DHNPAm, metabolites dhnpt_c and dhnpt_m,
    formula and compartment.
  summary: Both entries for dihydroneopterin have formula C9H13N5O4. DHNPTtm adds
    one dhnpt_m in the import direction and DHNPAm consumes one. The exchange carries
    no phosphorus.
  accessed_at: '2027-01-01T20:55:34.251565Z'
  snapshot_sha256: 878997a0a205e9a559642142c5085dcbd1d1e05b116c60032783e539b6ea39dd
  support: supports
- evidence_id: pterin-routing-uptake2
  kind: database
  reference: BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json
  locator: Model JSON, dhnpt_c and dhnpt_m formulas, DHNPTtm and DHNPAm metabolite
    coefficients and lower and upper bounds.
  summary: Reversible transport links two forms of C9H13N5O4 in different compartments.
    Import of one molecule supplies the amount consumed by one forward aldolase reaction.
    Neither reaction transfers a phosphate group.
  accessed_at: '2027-01-01T20:55:34.251565Z'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
- evidence_id: pterin-routing-aldolase
  kind: database
  reference: RHEA:10540 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142, reaction 10541, sides 10540_L and 10540_R, formulas for CHEBI:17001,
    CHEBI:44841 and CHEBI:17071.
  summary: The nine carbons of free dihydroneopterin partition between the seven-carbon
    pterin and two-carbon glycolaldehyde. All three compounds lack phosphorus. The
    aldolase product therefore enters the kinase reaction without a phosphate group.
  accessed_at: '2027-01-01T20:55:34.251565Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: pterin-routing-donor
  kind: database
  reference: RHEA:11412 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142, direction 11413, contains1 on 11412_L and 11412_R. Compare the
    formulas of CHEBI:30616, CHEBI:456215, CHEBI:44841 and CHEBI:72950.
  summary: Only ATP supplies phosphorus on the input side. AMP accounts for one of
    its three phosphorus atoms and pterin diphosphate accounts for the other two.
    The equation gives no free diphosphate at this step.
  accessed_at: '2027-01-01T20:55:34.251565Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: pterin-routing-release
  kind: database
  reference: RHEA:19949 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142, direction 19950, sides 19949_L and 19949_R. Check the phosphorus
    counts of CHEBI:72950, CHEBI:17836, CHEBI:17839 and CHEBI:33019.
  summary: The pterin substrate supplies both phosphorus atoms in the synthase reaction.
    They leave together in one free diphosphate. Neither 4-aminobenzoate nor the dihydropteroate
    product contains phosphorus.
  accessed_at: '2027-01-01T20:55:34.251565Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: pterin-routing-arrows
  kind: database
  reference: gomodel:YeastPathways_PWY-6147 https://current.geneontology.org/products/json/noctua-models-json.tgz
  locator: ./YeastPathways_PWY-6147.json, individuals 18–22, rdfs:label. Compare facts
    10/14/21/38, 23/27/32/35/37, 18/19/34, 2/17/25/28/33 and 0/9/15/16/24 respectively.
    Indices start at zero.
  summary: All five labels point from left to right. The 22 input and output roles
    agree after normalizing two acid forms to their trianions. The equation on individual
    18 describes removal of the single phosphate ester despite the phosphorus anhydride
    activity type.
  accessed_at: '2027-01-01T20:55:34.251565Z'
  snapshot_sha256: 7a6999245e9265f2167d6e47c7565adb17433ad26611f1a877dc79564279523b
  support: supports
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The record retains 46 participants, ten reactions, 118 edges, 42 predictions,
    118 references and two protein mappings. Nine molecular reactions have explicit
    directions. The tenth node is the neighboring tetrahydrofolate process. The AKP1
    mechanism retains 16 links and 64 evidence entries.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
  evidence_ids:
  - native
  - pterin-location-fol2-recovery
  - pterin-location-design
  - pterin-location-fol2-shared
  - pterin-location-comparison
  - pterin-location-fol2-score
  - pterin-location-profiling
  - pterin-location-fol1-recovery
  - pterin-location-fol1-classifier
  - pterin-location-fol1-consensus
  - pterin-location-core-assignment
  - pterin-location-fol1-score
  - pterin-location-pho8-recovery
  - pterin-location-pho8-classifier
  - pterin-location-marker
  - pterin-location-fol1-ratios
  - pterin-location-grouped
  - pterin-location-summary-table
  - pterin-location-formulas
  - pterin-location-assignment
  - pterin-location-strain
  - pterin-location-results
  - pterin-location-fol2-ratios
  - pterin-location-training
  - pterin-location-fol2-comparison
  - pterin-location-fol1-comparison
  - pterin-location-pho8-score
  - pterin-location-pho8-comparison
  - pterin-location-pho8-depletion
  - pterin-location-mitochondrial-ratios
  - pterin-location-markers
  - pterin-location-profile-scores
  - pterin-location-map-input
  - pterin-location-bait
  - pterin-location-protein-list
  - pterin-location-measured-profiles
  - pterin-location-training-set
  - pterin-location-filtered
  - pterin-location-assay-list
  - pterin-location-sample-assignment
  - pterin-location-sample-integrity
  - pterin-assay-strains
  - pterin-assay-rescue
  - pterin-assay-rate
  - pterin-assay-gtp
  - pterin-assay-hydrolysis
  - pterin-assay-cyclization
  - pterin-assay-workup
  - pterin-assay-spike
  - pterin-assay-wt
  - pterin-assay-tomato
  - pterin-assay-neopterin
  - pterin-assay-hydroxymethyl
  - pterin-assay-conditions
  - pterin-assay-formyl
  - pterin-assay-extracts
  - pterin-assay-chromatograms
  - pterin-assay-genotypes
  - pterin-assay-plate
  - pterin-assay-folio
  - pterin-assay-chebi
  - pterin-assay-equations
  - pterin-assay-rules
  - pterin-assay-ipp
  - pterin-assay-timing
  - pho8-study-pep4
  - pho8-study-zrc1
  - pho8-study-cot1
  - pho8-study-vps4
  - pho8-study-protease
  - pho8-study-zrc-membrane
  - pho8-study-cot-membrane
  - pho8-study-sorting
  - pho8-study-strains
  - pho8-study-precursor
  - pho8-study-pellet
  - pho8-study-bypass
  - pho8-study-truncated
  - pho8-study-pair
  - pho8-study-normalized
  - pho8-study-nterm
  - pho8-study-withdrawal
  - pho8-study-reporter
  - pho8-study-total
  - pho8-study-vesicles
  - pho8-study-storage
  - pho8-study-endogenous
  - pho8-study-mutants
  - pho8-study-triple
  - pho8-study-processing
  - pho8-study-activity
  - pho8-study-sorting-control
  - pho8-study-tagged
  - pho8-study-pho8-ratio
  - pho8-study-pep4-ratio
  - pho8-check-precursor
  - pho8-check-double
  - pho8-check-tail
  - pho8-check-cells
  - pho8-check-soluble
  - pho8-check-control
  - pho8-check-ionophore
  - pho8-check-cytosol
  - pho8-check-balances
  - pho8-check-extract
  - pho8-model-split
  - pho8-model-intermediate
  - pho8-model-rules
  - pho8-model-identity
  - pho8-model-substrate
  - fol2-separate
  - fol2-gene
  - fol2-net
  - fol2-double-mutant
  - fol2-tetrads
  - fol2-complement
  - fol2-intracellular
  - fol2-direction
  - fol2-product
  - fol2-compartment
  - fol2-ions
  - fol2-screen
  - fol2-frequencies
  - fol2-alleles
  - fol2-separate-assays
  - fol1-transfer-entry
  - fol1-transfer-nd
  - fol1-transfer-mm
  - fol1-transfer-species
  - fol1-transfer-exchange
  - fol1-transfer-method
  - fol1-transfer-branch
  - fol1-transfer-net
  - fol1-transfer-mono
  - fol1-transfer-akp
  - fol1-transfer-balance
  - fol1-transfer-ald
  - fol1-transfer-kin
  - fol1-transfer-aldold
  - fol1-transfer-kinold
  - fol1-transfer-synth
  - fol1-transfer-later
  - fol1-transfer-release
  - pterin-route-pool
  - pterin-route-sickrow
  - pterin-route-lc
  - pterin-route-cross
  - pterin-route-sequence
  - pterin-route-strain
  - pterin-route-image
  - pterin-route-proximity
  - pterin-route-frac2
  - pterin-route-nuc2
  - pterin-route-frac1
  - pterin-route-nuc1
  - pterin-route-pho
  - pterin-route-ind
  - pterin-route-imm
  - pterin-route-net
  - pterin-route-steady
  - pterin-route-ucsd
  - pterin-route-coupled
  - fol1-matrix-split
  - fol1-matrix-control
  - fol1-matrix-well
  - fol1-matrix-limits
  - fol1-matrix-predict
  - fol1-matrix-regions
  - fol1-matrix-starts
  - fol1-matrix-length
  - fol1-matrix-bands
  - fol1-matrix-repeat
  - fol1-matrix-peptide
  - fol1-matrix-older
  - fol1-matrix-images
  - fol1-matrix-roster
  - fol1-matrix-archive
  - fol1-matrix-methods
  - get3-pterin-gene
  - get3-pterin-product
  - get3-pterin-ind
  - get3-pterin-imm
  - get3-pterin-yeast
  - get3-pterin-ester
  - get3-pterin-atp
  - get3-pterin-redox
  - get3-pterin-pool
  - get3-pterin-classifier
  - get3-pterin-methods
  - get3-pterin-image
  - get3-pterin-control
  - ipp1-pterin-identity
  - ipp1-pterin-reaction
  - ipp1-pterin-metal
  - ipp1-pterin-rhs
  - ipp1-pterin-lhs
  - ipp1-pterin-control
  - ipp1-pterin-depletion
  - ipp1-pterin-pools
  - ipp1-pterin-form
  - ipp1-pterin-rates
  - ipp1-pterin-reverse
  - ipp1-pterin-specificity
  - ipp1-pterin-short
  - ipp1-pterin-oxygen
  - ipp1-pterin-thiol
  - ipp1-pterin-order
  - ipp1-pterin-specific
  - ipp1-pterin-local
  - ipp1-pterin-method
  - ipp1-pterin-ind
  - ipp1-pterin-indpool
  - ipp1-pterin-imm
  - ipp1-pterin-immpool
  - ipp1-pterin-gem
  - ipp1-pterin-movement
  - ipp1-pterin-fit
  - ipp1-pterin-ratio
  - ipp1-pterin-affinity
  - ipp1-pterin-pool902
  - ipp1-pterin-pool912
  - pho8-ap3-apm3
  - pho8-ap3-aps3
  - pho8-ap3-vps45
  - pho8-ap3-pair
  - pho8-ap3-chase
  - pho8-ap3-steady
  - pho8-ap3-fraction
  - pho8-ap3-rim
  - pho8-ap3-condition
  - pho8-ap3-delay
  - pho8-ap3-alternate
  - pho8-ap3-release
  - pho8-ap3-tag
  - pho8-ap3-rescue
  - pterin-nudix-docking
  - pterin-nudix-s288c
  - fol-construct-fol1
  - fol-construct-fol1ref
  - fol-construct-fol2
  - fol-construct-fol2ref
  - fol-construct-fol2study
  - fol-construct-historical
  - pterin-balance-net
  - pterin-balance-go
  - pterin-balance-first
  - pterin-balance-second
  - pterin-balance-forward
  - pterin-balance-reverse
  - fol1-recovery-reuse
  - fol1-recovery-offset
  - fol1-recovery-scores
  - fol1-recovery-regions
  - fol1-recovery-S1
  - fol1-recovery-index
  - fol1-recovery-capture
  - fol1-recovery-runs
  - fol1-recovery-map
  - fol1-recovery-matrix
  - fol1-recovery-control
  - fol1-recovery-proteinGroups
  - fol1-recovery-peptides
  - fol1-recovery-summary
  - fol1-recovery-parameters
  - prb1-activation-identity
  - prb1-activation-location
  - prb1-activation-order
  - prb1-activation-cross
  - prb1-activation-pep
  - prb1-activation-prb-index
  - prb1-activation-donors
  - prb1-activation-readout
  - prb1-activation-inhibitors
  - prb1-activation-pepstatin
  - prb1-activation-rates
  - prb1-activation-intact
  - prb1-activation-residual
  - prb1-activation-merz-index
  - prb1-activation-fusion-index
  - pho8-reporter-precursor
  - pho8-reporter-background
  - pho8-reporter-methods
  - pho8-reporter-contrast
  - pho8-reporter-time
  - pho8-reporter-reporter-fig3
  - pho8-reporter-reporter-fig1s1
  - pho8-reporter-native
  - pterin-products-rhea
  - pterin-routing-arrows
  - pterin-routing-mono
  - pterin-routing-transport
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The first proposed cleavage releases diphosphate from a GTP-derived triphosphate.
    Free dihydroneopterin supplies no phosphorus to the kinase. In the activated route,
    the synthase releases diphosphate that the kinase supplied from ATP.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
  evidence_ids:
  - native
  - pterin-location-fol2-recovery
  - pterin-location-design
  - pterin-location-fol2-shared
  - pterin-location-comparison
  - pterin-location-fol2-score
  - pterin-location-profiling
  - pterin-location-fol1-recovery
  - pterin-location-fol1-classifier
  - pterin-location-fol1-consensus
  - pterin-location-core-assignment
  - pterin-location-fol1-score
  - pterin-location-pho8-recovery
  - pterin-location-pho8-classifier
  - pterin-location-marker
  - pterin-location-fol1-ratios
  - pterin-location-grouped
  - pterin-location-summary-table
  - pterin-location-formulas
  - pterin-location-assignment
  - pterin-location-strain
  - pterin-location-results
  - pterin-location-fol2-ratios
  - pterin-location-training
  - pterin-location-fol2-comparison
  - pterin-location-fol1-comparison
  - pterin-location-pho8-score
  - pterin-location-pho8-comparison
  - pterin-location-pho8-depletion
  - pterin-location-mitochondrial-ratios
  - pterin-location-markers
  - pterin-location-profile-scores
  - pterin-location-map-input
  - pterin-location-bait
  - pterin-location-protein-list
  - pterin-location-measured-profiles
  - pterin-location-training-set
  - pterin-location-filtered
  - pterin-location-assay-list
  - pterin-location-sample-assignment
  - pterin-location-sample-integrity
  - pterin-assay-strains
  - pterin-assay-rescue
  - pterin-assay-rate
  - pterin-assay-gtp
  - pterin-assay-hydrolysis
  - pterin-assay-cyclization
  - pterin-assay-workup
  - pterin-assay-spike
  - pterin-assay-wt
  - pterin-assay-tomato
  - pterin-assay-neopterin
  - pterin-assay-hydroxymethyl
  - pterin-assay-conditions
  - pterin-assay-formyl
  - pterin-assay-extracts
  - pterin-assay-chromatograms
  - pterin-assay-genotypes
  - pterin-assay-plate
  - pterin-assay-folio
  - pterin-assay-chebi
  - pterin-assay-equations
  - pterin-assay-rules
  - pterin-assay-ipp
  - pterin-assay-timing
  - pho8-study-pep4
  - pho8-study-zrc1
  - pho8-study-cot1
  - pho8-study-vps4
  - pho8-study-protease
  - pho8-study-zrc-membrane
  - pho8-study-cot-membrane
  - pho8-study-sorting
  - pho8-study-strains
  - pho8-study-precursor
  - pho8-study-pellet
  - pho8-study-bypass
  - pho8-study-truncated
  - pho8-study-pair
  - pho8-study-normalized
  - pho8-study-nterm
  - pho8-study-withdrawal
  - pho8-study-reporter
  - pho8-study-total
  - pho8-study-vesicles
  - pho8-study-storage
  - pho8-study-endogenous
  - pho8-study-mutants
  - pho8-study-triple
  - pho8-study-processing
  - pho8-study-activity
  - pho8-study-sorting-control
  - pho8-study-tagged
  - pho8-study-pho8-ratio
  - pho8-study-pep4-ratio
  - pho8-check-precursor
  - pho8-check-double
  - pho8-check-tail
  - pho8-check-cells
  - pho8-check-soluble
  - pho8-check-control
  - pho8-check-ionophore
  - pho8-check-cytosol
  - pho8-check-balances
  - pho8-check-extract
  - pho8-model-split
  - pho8-model-intermediate
  - pho8-model-rules
  - pho8-model-identity
  - pho8-model-substrate
  - fol2-separate
  - fol2-gene
  - fol2-net
  - fol2-double-mutant
  - fol2-tetrads
  - fol2-complement
  - fol2-intracellular
  - fol2-direction
  - fol2-product
  - fol2-compartment
  - fol2-ions
  - fol2-screen
  - fol2-frequencies
  - fol2-alleles
  - fol2-separate-assays
  - fol1-transfer-entry
  - fol1-transfer-nd
  - fol1-transfer-mm
  - fol1-transfer-species
  - fol1-transfer-exchange
  - fol1-transfer-method
  - fol1-transfer-branch
  - fol1-transfer-net
  - fol1-transfer-mono
  - fol1-transfer-akp
  - fol1-transfer-balance
  - fol1-transfer-ald
  - fol1-transfer-kin
  - fol1-transfer-aldold
  - fol1-transfer-kinold
  - fol1-transfer-synth
  - fol1-transfer-later
  - fol1-transfer-release
  - pterin-route-pool
  - pterin-route-sickrow
  - pterin-route-lc
  - pterin-route-cross
  - pterin-route-sequence
  - pterin-route-strain
  - pterin-route-image
  - pterin-route-proximity
  - pterin-route-frac2
  - pterin-route-nuc2
  - pterin-route-frac1
  - pterin-route-nuc1
  - pterin-route-pho
  - pterin-route-ind
  - pterin-route-imm
  - pterin-route-net
  - pterin-route-steady
  - pterin-route-ucsd
  - pterin-route-coupled
  - fol1-matrix-split
  - fol1-matrix-control
  - fol1-matrix-well
  - fol1-matrix-limits
  - fol1-matrix-predict
  - fol1-matrix-regions
  - fol1-matrix-starts
  - fol1-matrix-length
  - fol1-matrix-bands
  - fol1-matrix-repeat
  - fol1-matrix-peptide
  - fol1-matrix-older
  - fol1-matrix-images
  - fol1-matrix-roster
  - fol1-matrix-archive
  - fol1-matrix-methods
  - get3-pterin-gene
  - get3-pterin-product
  - get3-pterin-ind
  - get3-pterin-imm
  - get3-pterin-yeast
  - get3-pterin-ester
  - get3-pterin-atp
  - get3-pterin-redox
  - get3-pterin-pool
  - get3-pterin-classifier
  - get3-pterin-methods
  - get3-pterin-image
  - get3-pterin-control
  - ipp1-pterin-identity
  - ipp1-pterin-reaction
  - ipp1-pterin-metal
  - ipp1-pterin-rhs
  - ipp1-pterin-lhs
  - ipp1-pterin-control
  - ipp1-pterin-depletion
  - ipp1-pterin-pools
  - ipp1-pterin-form
  - ipp1-pterin-rates
  - ipp1-pterin-reverse
  - ipp1-pterin-specificity
  - ipp1-pterin-short
  - ipp1-pterin-oxygen
  - ipp1-pterin-thiol
  - ipp1-pterin-order
  - ipp1-pterin-specific
  - ipp1-pterin-local
  - ipp1-pterin-method
  - ipp1-pterin-ind
  - ipp1-pterin-indpool
  - ipp1-pterin-imm
  - ipp1-pterin-immpool
  - ipp1-pterin-gem
  - ipp1-pterin-movement
  - ipp1-pterin-fit
  - ipp1-pterin-ratio
  - ipp1-pterin-affinity
  - ipp1-pterin-pool902
  - ipp1-pterin-pool912
  - pho8-ap3-apm3
  - pho8-ap3-aps3
  - pho8-ap3-vps45
  - pho8-ap3-pair
  - pho8-ap3-chase
  - pho8-ap3-steady
  - pho8-ap3-fraction
  - pho8-ap3-rim
  - pho8-ap3-condition
  - pho8-ap3-delay
  - pho8-ap3-alternate
  - pho8-ap3-release
  - pho8-ap3-tag
  - pho8-ap3-rescue
  - pterin-nudix-docking
  - pterin-nudix-s288c
  - fol-construct-fol1
  - fol-construct-fol1ref
  - fol-construct-fol2
  - fol-construct-fol2ref
  - fol-construct-fol2study
  - fol-construct-historical
  - fol-construct-insert
  - fol-construct-bacterial
  - fol-construct-segregant
  - fol-construct-microscopy
  - fol-construct-extract
  - yeast-fol1-downstream-assay
  - fol1-separate-assays
  - folate-synthase-activity
  - pterin-balance-net
  - pterin-balance-early
  - pterin-balance-late
  - pterin-balance-gem
  - pterin-balance-go
  - pterin-balance-control
  - pterin-balance-first
  - pterin-balance-second
  - pterin-balance-water
  - pterin-balance-order
  - pterin-balance-entry
  - pterin-balance-prep
  - pterin-balance-coupling
  - pterin-balance-dependence
  - pterin-balance-solution
  - pterin-balance-forward
  - pterin-balance-reverse
  - fol1-recovery-reuse
  - fol1-recovery-offset
  - fol1-recovery-scores
  - fol1-recovery-regions
  - fol1-recovery-S1
  - fol1-recovery-index
  - fol1-recovery-capture
  - fol1-recovery-runs
  - fol1-recovery-map
  - fol1-recovery-matrix
  - fol1-recovery-control
  - fol1-recovery-proteinGroups
  - fol1-recovery-peptides
  - fol1-recovery-summary
  - fol1-recovery-parameters
  - folate-matrix-group
  - folate-matrix-proximity
  - prb1-activation-identity
  - prb1-activation-location
  - prb1-activation-order
  - prb1-activation-cross
  - prb1-activation-pep
  - prb1-activation-prb-index
  - prb1-activation-donors
  - prb1-activation-readout
  - prb1-activation-inhibitors
  - prb1-activation-pepstatin
  - prb1-activation-rates
  - prb1-activation-intact
  - prb1-activation-residual
  - prb1-activation-merz-index
  - prb1-activation-fusion-index
  - pho8-reporter-precursor
  - pho8-reporter-background
  - pho8-reporter-methods
  - pho8-reporter-contrast
  - pho8-reporter-time
  - pho8-reporter-reporter-fig3
  - pho8-reporter-reporter-fig1s1
  - pho8-reporter-native
  - pterin-products-substrate
  - pterin-products-control
  - pterin-products-product
  - pterin-products-inorganic
  - pterin-products-yield
  - pterin-products-cyclic
  - pterin-products-lreu-f5
  - pterin-products-lreu-f6
  - pterin-products-rhea
  - pterin-directional-rhea
  - pterin-routing-early
  - pterin-routing-pools
  - pterin-routing-mono
  - pterin-routing-transport
  - pterin-routing-uptake
  - pterin-routing-uptake2
  - pterin-routing-aldolase
  - pterin-routing-donor
  - pterin-routing-release
  - pterin-routing-arrows
  - fol1-donor-boundary
  dimensions:
  - name: evidence_tier
    value: Reaction direction and experimental readout
    definition: The source arrows and formula balances specify reactants and products.
      The yeast extract assays measured processed pterins or followed labeled aminobenzoate.
      They did not trace phosphate through the pathway.
    evidence_ids:
    - pterin-routing-arrows
    - pterin-routing-early
    - pterin-routing-mono
    - pterin-routing-donor
    - pterin-assay-hydrolysis
    - pterin-assay-workup
    - pterin-assay-spike
    - pterin-assay-folio
    - fol1-donor-boundary
    - folate-synthase-activity
  - name: taxon_condition
    value: S288C models and yeast extracts
    definition: The reconstructions divide the pterins and diphosphate between compartments.
      Extract assays cannot demonstrate transport in intact yeast. The earlier bacterial
      result does not establish a yeast catalyst.
    evidence_ids:
    - pterin-routing-pools
    - pterin-assay-hydrolysis
    - pterin-assay-workup
    - pterin-assay-spike
    - pterin-assay-folio
    - fol1-donor-boundary
    - folate-synthase-activity
    - pterin-products-rhea
  - name: source_object
    value: Reversible exchange of free dihydroneopterin
    definition: The input and output refer to the same unphosphorylated compound.
      Unit coefficients describe one molecule changing compartments. No carrier assignment
      follows from the transport bounds.
    evidence_ids:
    - pterin-routing-transport
    - pterin-routing-uptake
    - pterin-routing-uptake2
    - fol1-transfer-species
    - fol1-transfer-balance
  - name: component_role
    value: Phosphorus from GTP and ATP
    definition: The proposed early hydrolyses remove all three phosphorus atoms from
      the GTP-derived pterin. The aldolase supplies a phosphorus-free substrate to
      the kinase. The activated pterin carries two phosphorus atoms from ATP into
      the neighboring synthase reaction.
    evidence_ids:
    - pterin-routing-early
    - pterin-routing-mono
    - pterin-routing-aldolase
    - pterin-routing-donor
    - pterin-routing-release
    - pterin-routing-pools
    - pterin-directional-rhea
    - pterin-balance-net
    - pterin-balance-early
    - pterin-balance-late
    - fol1-transfer-kin
    - fol1-transfer-synth
  details: The five arrows agree with all 22 source inputs and outputs. For monophosphate
    hydrolysis, the forward arrow on the yeast activity corresponds to Rhea 25308,
    which reads the master equation from right to left. Hydrolysis of the first diphosphate
    by Ipp1 would give the same overall phosphate yield as the single AKP1 equation.
    The three models connect free dihydroneopterin to the aldolase by reversible exchange.
    In the kinase route, one ATP supplies two phosphorus atoms to the activated pterin
    and one to AMP. The following synthase reaction releases both pterin phosphorus
    atoms as diphosphate. The alternative model route bypasses the kinase. The synthase
    assay supplied activated pterin and cannot establish use of that alternative in
    cells.
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: The five equation directions and the transport balance establish which
    compounds the models connect. A bulk diphosphate measurement could include release
    during dihydropteroate synthesis. The yeast extract study did not trace the phosphate
    groups or assign the early cleavages to specific enzymes. The bacterial comparison
    cannot supply those yeast assignments.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
  evidence_ids:
  - native
  - pterin-location-fol2-recovery
  - pterin-location-design
  - pterin-location-fol2-shared
  - pterin-location-comparison
  - pterin-location-fol2-score
  - pterin-location-profiling
  - pterin-location-fol1-recovery
  - pterin-location-fol1-classifier
  - pterin-location-fol1-consensus
  - pterin-location-core-assignment
  - pterin-location-fol1-score
  - pterin-location-pho8-recovery
  - pterin-location-pho8-classifier
  - pterin-location-marker
  - pterin-location-fol1-ratios
  - pterin-location-grouped
  - pterin-location-summary-table
  - pterin-location-formulas
  - pterin-location-assignment
  - pterin-location-strain
  - pterin-location-results
  - pterin-location-fol2-ratios
  - pterin-location-training
  - pterin-location-fol2-comparison
  - pterin-location-fol1-comparison
  - pterin-location-pho8-score
  - pterin-location-pho8-comparison
  - pterin-location-pho8-depletion
  - pterin-location-mitochondrial-ratios
  - pterin-location-markers
  - pterin-location-profile-scores
  - pterin-location-map-input
  - pterin-location-bait
  - pterin-location-protein-list
  - pterin-location-measured-profiles
  - pterin-location-training-set
  - pterin-location-filtered
  - pterin-location-assay-list
  - pterin-location-sample-assignment
  - pterin-location-sample-integrity
  - predecessor
  - pterin-assay-strains
  - pterin-assay-rescue
  - pterin-assay-rate
  - pterin-assay-gtp
  - pterin-assay-hydrolysis
  - pterin-assay-cyclization
  - pterin-assay-workup
  - pterin-assay-spike
  - pterin-assay-wt
  - pterin-assay-tomato
  - pterin-assay-neopterin
  - pterin-assay-hydroxymethyl
  - pterin-assay-conditions
  - pterin-assay-formyl
  - pterin-assay-extracts
  - pterin-assay-chromatograms
  - pterin-assay-genotypes
  - pterin-assay-plate
  - pterin-assay-folio
  - pterin-assay-chebi
  - pterin-assay-equations
  - pterin-assay-rules
  - pterin-assay-ipp
  - pterin-assay-timing
  - pho8-study-pep4
  - pho8-study-zrc1
  - pho8-study-cot1
  - pho8-study-vps4
  - pho8-study-protease
  - pho8-study-zrc-membrane
  - pho8-study-cot-membrane
  - pho8-study-sorting
  - pho8-study-strains
  - pho8-study-precursor
  - pho8-study-pellet
  - pho8-study-bypass
  - pho8-study-truncated
  - pho8-study-pair
  - pho8-study-normalized
  - pho8-study-nterm
  - pho8-study-withdrawal
  - pho8-study-reporter
  - pho8-study-total
  - pho8-study-vesicles
  - pho8-study-storage
  - pho8-study-endogenous
  - pho8-study-mutants
  - pho8-study-triple
  - pho8-study-processing
  - pho8-study-activity
  - pho8-study-sorting-control
  - pho8-study-tagged
  - pho8-study-pho8-ratio
  - pho8-study-pep4-ratio
  - pho8-check-precursor
  - pho8-check-double
  - pho8-check-tail
  - pho8-check-cells
  - pho8-check-soluble
  - pho8-check-control
  - pho8-check-ionophore
  - pho8-check-cytosol
  - pho8-check-balances
  - pho8-check-extract
  - pho8-model-split
  - pho8-model-intermediate
  - pho8-model-rules
  - pho8-model-identity
  - pho8-model-substrate
  - fol2-separate
  - fol2-gene
  - fol2-net
  - fol2-double-mutant
  - fol2-tetrads
  - fol2-complement
  - fol2-intracellular
  - fol2-direction
  - fol2-product
  - fol2-compartment
  - fol2-ions
  - fol2-screen
  - fol2-frequencies
  - fol2-alleles
  - fol2-separate-assays
  - fol1-transfer-nd
  - fol1-transfer-mm
  - fol1-transfer-species
  - fol1-transfer-exchange
  - fol1-transfer-method
  - fol1-transfer-branch
  - fol1-transfer-net
  - fol1-transfer-mono
  - fol1-transfer-akp
  - fol1-transfer-balance
  - fol1-transfer-ald
  - fol1-transfer-kin
  - fol1-transfer-aldold
  - fol1-transfer-kinold
  - fol1-transfer-synth
  - fol1-transfer-later
  - fol1-transfer-release
  - pterin-route-pool
  - pterin-route-sickrow
  - pterin-route-lc
  - pterin-route-cross
  - pterin-route-sequence
  - pterin-route-strain
  - pterin-route-image
  - pterin-route-proximity
  - pterin-route-frac2
  - pterin-route-nuc2
  - pterin-route-frac1
  - pterin-route-nuc1
  - pterin-route-pho
  - pterin-route-ind
  - pterin-route-imm
  - pterin-route-net
  - pterin-route-steady
  - pterin-route-ucsd
  - pterin-route-coupled
  - fol1-matrix-split
  - fol1-matrix-control
  - fol1-matrix-well
  - fol1-matrix-limits
  - fol1-matrix-predict
  - fol1-matrix-regions
  - fol1-matrix-starts
  - fol1-matrix-length
  - fol1-matrix-bands
  - fol1-matrix-repeat
  - fol1-matrix-peptide
  - fol1-matrix-older
  - fol1-matrix-images
  - fol1-matrix-roster
  - fol1-matrix-archive
  - fol1-matrix-methods
  - get3-pterin-gene
  - get3-pterin-product
  - get3-pterin-ind
  - get3-pterin-imm
  - get3-pterin-yeast
  - get3-pterin-ester
  - get3-pterin-atp
  - get3-pterin-redox
  - get3-pterin-pool
  - get3-pterin-classifier
  - get3-pterin-methods
  - get3-pterin-image
  - get3-pterin-control
  - ipp1-pterin-identity
  - ipp1-pterin-reaction
  - ipp1-pterin-metal
  - ipp1-pterin-rhs
  - ipp1-pterin-lhs
  - ipp1-pterin-control
  - ipp1-pterin-depletion
  - ipp1-pterin-pools
  - ipp1-pterin-form
  - ipp1-pterin-rates
  - ipp1-pterin-reverse
  - ipp1-pterin-specificity
  - ipp1-pterin-short
  - ipp1-pterin-oxygen
  - ipp1-pterin-thiol
  - ipp1-pterin-order
  - ipp1-pterin-specific
  - ipp1-pterin-local
  - ipp1-pterin-method
  - ipp1-pterin-ind
  - ipp1-pterin-indpool
  - ipp1-pterin-imm
  - ipp1-pterin-immpool
  - ipp1-pterin-gem
  - ipp1-pterin-movement
  - ipp1-pterin-fit
  - ipp1-pterin-ratio
  - ipp1-pterin-affinity
  - ipp1-pterin-pool902
  - ipp1-pterin-pool912
  - pho8-ap3-apm3
  - pho8-ap3-aps3
  - pho8-ap3-vps45
  - pho8-ap3-pair
  - pho8-ap3-chase
  - pho8-ap3-steady
  - pho8-ap3-fraction
  - pho8-ap3-rim
  - pho8-ap3-condition
  - pho8-ap3-delay
  - pho8-ap3-alternate
  - pho8-ap3-release
  - pho8-ap3-tag
  - pho8-ap3-rescue
  - pterin-nudix-docking
  - pterin-nudix-s288c
  - pho8-chains
  - pho8-purified-soluble
  - pho8-soluble-band
  - pho8-access-hypotheses
  - yeast-fol1-downstream-assay
  - fol1-separate-assays
  - folate-synthase-activity
  - fol-construct-insert
  - fol-construct-extract
  - fol-construct-segregant
  - pterin-balance-net
  - pterin-balance-early
  - pterin-balance-late
  - pterin-balance-gem
  - pterin-balance-go
  - pterin-balance-control
  - pterin-balance-first
  - pterin-balance-second
  - pterin-balance-water
  - pterin-balance-order
  - pterin-balance-entry
  - pterin-balance-prep
  - pterin-balance-coupling
  - pterin-balance-dependence
  - pterin-balance-solution
  - pterin-balance-forward
  - pterin-balance-reverse
  - fol1-recovery-reuse
  - fol1-recovery-offset
  - fol1-recovery-scores
  - fol1-recovery-regions
  - fol1-recovery-S1
  - fol1-recovery-index
  - fol1-recovery-capture
  - fol1-recovery-runs
  - fol1-recovery-map
  - fol1-recovery-matrix
  - fol1-recovery-control
  - fol1-recovery-proteinGroups
  - fol1-recovery-peptides
  - fol1-recovery-summary
  - fol1-recovery-parameters
  - folate-matrix-group
  - folate-matrix-proximity
  - prb1-activation-identity
  - prb1-activation-location
  - prb1-activation-order
  - prb1-activation-cross
  - prb1-activation-pep
  - prb1-activation-prb-index
  - prb1-activation-donors
  - prb1-activation-readout
  - prb1-activation-inhibitors
  - prb1-activation-pepstatin
  - prb1-activation-rates
  - prb1-activation-intact
  - prb1-activation-residual
  - prb1-activation-merz-index
  - prb1-activation-fusion-index
  - pho8-reporter-precursor
  - pho8-reporter-background
  - pho8-reporter-methods
  - pho8-reporter-contrast
  - pho8-reporter-time
  - pho8-reporter-reporter-fig3
  - pho8-reporter-reporter-fig1s1
  - pho8-reporter-native
  - pterin-products-substrate
  - pterin-products-control
  - pterin-products-product
  - pterin-products-inorganic
  - pterin-products-yield
  - pterin-products-cyclic
  - pterin-products-lreu-f5
  - pterin-products-lreu-f6
  - pterin-products-rhea
  - pterin-directional-rhea
  - pterin-routing-early
  - pterin-routing-pools
  - pterin-routing-mono
  - pterin-routing-transport
  - pterin-routing-uptake
  - pterin-routing-uptake2
  - pterin-routing-aldolase
  - pterin-routing-donor
  - pterin-routing-release
  - pterin-routing-arrows
  - fol1-donor-boundary
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: All 118 pathway links and 16 detailed mechanism links reach their evidence.
    The export preserves 1,268 direct and 128 endpoint evidence entries. Five reaction
    nodes gained direction and the two transport edges gained unit coefficients. All
    20,997 other pathway edges are unchanged.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
  evidence_ids:
  - projection
findings:
- finding_id: phosphatase-catalysts
  issue_key: pterin-diphosphate-yeast-20261212-phosphatase-catalysts
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The yeast phosphate-removal sequence and its physiological catalyst assignment
    remain unresolved
  description: Yeast extracts hydrolyzed the triphosphate during the assay. The analytical
    phosphatase was added after oxidation. The experiments do not distinguish release
    of diphosphate from sequential release of orthophosphate or show that free monophosphate
    accumulates. The enzyme or enzymes responsible in yeast remain unknown.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
  field_paths:
  - mechanistic_edges[id=edge-004]
  - mechanistic_edges[id=edge-006]
  - mechanistic_edges[id=edge-021]
  - mechanistic_edges[id=edge-035]
  - mechanistic_edges[id=edge-040]
  - mechanistic_edges[id=edge-027]
  - mechanistic_edges[id=edge-002]
  - mechanistic_edges[id=edge-005]
  - mechanistic_edges[id=edge-012]
  - mechanistic_edges[id=edge-013]
  - mechanistic_edges[id=edge-032]
  - mechanistic_edges[id=edge-003]
  - mechanistic_edges[id=edge-011]
  - mechanistic_edges[id=edge-015]
  - mechanistic_edges[id=edge-022]
  - mechanistic_edges[id=edge-026]
  - mechanistic_edges[id=edge-039]
  - mechanistic_edges[id=akp1-triphosphate]
  - mechanistic_edges[id=akp1-water]
  - mechanistic_edges[id=akp1-free-dihydroneopterin]
  - mechanistic_edges[id=akp1-protons]
  - mechanistic_edges[id=akp1-orthophosphate]
  - mechanistic_edges[id=fol2-to-akp1]
  - mechanistic_edges[id=akp1-to-fol1]
  - mechanistic_edges[id=akp1-folate-membership]
  - mechanistic_edges[id=pho8-reference-product]
  - mechanistic_edges[id=pho8-vacuole-membrane]
  - mechanistic_edges[id=pho8-soluble-cytoplasm]
  - mechanistic_edges[id=pho8-m2-lumen]
  - mechanistic_edges[id=pho8-akp1]
  - mechanistic_edges[id=akp1-cytosol]
  - mechanistic_edges[id=edge-007]
  - mechanistic_edges[id=fol1-inner-membrane]
  - mechanistic_edges[id=fol1-cytosol-under-stress]
  - mechanistic_edges[id=fol2-cytosolic-pool]
  - mechanistic_edges[id=fol2-vacuole-profile]
  - mechanistic_edges[id=fol1-basal-cytosol]
  - mechanistic_edges[id=fol1-nuclear-profile]
  - mechanistic_edges[id=pho8-vacuole-associated-pool]
  - mechanistic_edges[id=edge-023]
  - mechanistic_edges[id=edge-030]
  - mechanistic_edges[id=edge-038]
  - mechanistic_edges[id=edge-036]
  - mechanistic_edges[id=edge-018]
  - mechanistic_edges[id=edge-001]
  - references[id=PMID:12221287]
  - mechanistic_edges[id=pep4-pho8-processing]
  - mechanistic_edges[id=pep4-vacuole-lumen]
  - mechanistic_edges[id=vps4-pep4-sorting]
  - mechanistic_edges[id=vps4-pho8-soluble-activity]
  - mechanistic_edges[id=zrc1-vacuole-membrane]
  - mechanistic_edges[id=zrc1-vacuolar-zinc]
  - mechanistic_edges[id=zrc1-pho8-activity]
  - mechanistic_edges[id=cot1-vacuole-membrane]
  - mechanistic_edges[id=cot1-vacuolar-zinc]
  - mechanistic_edges[id=cot1-pho8-activity]
  - mechanistic_edges[id=pho8-zinc-activity]
  - references[id=PMID:25902403]
  - references[id=PMID:10856230]
  - references[id=PMID:12161436]
  - references[id=PMID:17526722]
  - references[id=DOI:10.7554/eLife.07736.019]
  - references[id=DOI:10.7554/eLife.07736.023]
  - references[id=UniProtKB:P07267]
  - references[id=UniProtKB:P20107]
  - references[id=UniProtKB:P32798]
  - references[id=UniProtKB:P52917]
  - references[id=PMID:19298366]
  - references[id=BiGG:iND750]
  - references[id=UniProtKB:Q12154]
  - references[id=PMID:23610396]
  - references[id=PMID:41091082]
  - references[id=DOI:10.1042/BCJ20253359]
  - reactions[id=BiGG:DHNPTtm]
  - participants[id=GO:0005739]
  - mechanistic_edges[id=fol1-diphosphate-to-thf]
  - mechanistic_edges[id=dhnpt-transport-input]
  - mechanistic_edges[id=dhnpt-transport-output]
  - mechanistic_edges[id=monophosphate-route-to-dhnpt-transport]
  - mechanistic_edges[id=akp1-to-dhnpt-transport]
  - mechanistic_edges[id=dhnpt-transport-to-fol1]
  - mechanistic_edges[id=fol1-aldolase-mitochondrion]
  - mechanistic_edges[id=fol1-kinase-mitochondrion]
  - references[id=BiGG:DHNPTtm]
  - references[id=DOI:10.5281/zenodo.14210050]
  - references[id=PMID:39134886]
  - mechanistic_edges[id=fol2-mcherry-nucleus]
  - mechanistic_edges[id=fol2-mcherry-cytoplasm]
  - references[id=PMID:14576278]
  - references[id=DOI:10.1073/pnas.2135385100]
  - references[id=PMID:16823961]
  - references[id=PMID:16407407]
  - references[id=PMID:31323700]
  - references[id=DOI:10.1111/febs.15007]
  - mechanistic_edges[id=edge-031]
  - mechanistic_edges[id=edge-041]
  - mechanistic_edges[id=fol1-c-terminus-matrix]
  - references[id=PMID:41400464]
  - references[id=DOI:10.7554/eLife.98889]
  - references[id=PMID:32710835]
  - references[id=DOI:10.1016/j.cels.2020.06.011]
  - mechanistic_edges[id=get3-reference-product]
  - mechanistic_edges[id=get3-cytosolic-pool]
  - mechanistic_edges[id=get3-predicted-monophosphate-hydrolysis]
  - references[id=PMID:25242142]
  - references[id=Entrez:851458]
  - mechanistic_edges[id=ipp1-catalysis]
  - mechanistic_edges[id=ipp1-magnesium]
  - mechanistic_edges[id=ipp1-cytosol]
  - mechanistic_edges[id=ipp1-hydrolysis-site]
  - mechanistic_edges[id=ipp1-diphosphate]
  - mechanistic_edges[id=ipp1-water]
  - mechanistic_edges[id=ipp1-phosphates]
  - mechanistic_edges[id=ipp1-hydron]
  - mechanistic_edges[id=pterin-diphosphate-to-ipp1]
  - mechanistic_edges[id=edge-029]
  - references[id=UniProtKB:P00817]
  - references[id=RHEA:24577]
  - references[id=PMID:23479727]
  - references[id=PMID:1317797]
  - references[id=PMID:14898026]
  - references[id=PMID:6143570]
  - references[id=PMID:11279052]
  - references[id=PMID:12169093]
  - reactions[id=RHEA:24577]
  - participants[id=UniProtKB:P00817]
  - mechanistic_edges[id=apm3-pho8-delivery]
  - mechanistic_edges[id=aps3-pho8-processing]
  - mechanistic_edges[id=vps45-pho8-processing-without-apm3]
  - participants[id=UniProtKB:P38153]
  - participants[id=UniProtKB:P47064]
  - participants[id=UniProtKB:P38932]
  - references[id=UniProtKB:P38153]
  - references[id=UniProtKB:P47064]
  - references[id=UniProtKB:P38932]
  - references[id=PMID:9412470]
  - references[id=PMID:35417721]
  - mechanistic_edges[id=location-6a03828d3d37]
  - mechanistic_edges[id=fol1-diphosphate-use]
  - mechanistic_edges[id=fol2-gene-product]
  - mechanistic_edges[id=fol1-gene-product]
  - participants[id=Entrez:855465]
  - references[id=Entrez:855465]
  - participants[id=Entrez:853183]
  - references[id=Entrez:853183]
  - mechanistic_edges[id=ipp1-reverse-assignment]
  - mechanistic_edges[id=yeast-diphosphate-formation-phosphates]
  - mechanistic_edges[id=yeast-diphosphate-formation-hydron]
  - mechanistic_edges[id=yeast-diphosphate-formation-diphosphate]
  - mechanistic_edges[id=yeast-diphosphate-formation-water]
  - reactions[id=RHEA:24578]
  - references[id=RHEA:24578]
  - reaction_mechanisms[key=pterin-phosphate-balance]
  - mechanistic_edges[id=fol1-mitochondrial-pool]
  - mechanistic_edges[id=fol1-aldolase-cytosol]
  - references[id=PMID:38636458]
  - references[id=DOI:10.1016/j.cels.2024.03.005]
  - mechanistic_edges[id=pep4-prb1-processing]
  - mechanistic_edges[id=prb1-pho8-activation]
  - mechanistic_edges[id=prb1-vacuole]
  - participants[id=UniProtKB:P09232]
  - references[id=PMID:15286284]
  - references[id=PMID:2645294]
  - references[id=UniProtKB:P09232]
  - references[id=PMID:7741731]
  - references[id=PMID:38888337]
  - mechanistic_edges[id=edge-017]
  - mechanistic_edges[id=edge-016]
  - reactions[id=gomodel:DIHYDRONEOPTERIN-MONO-P-DEPHOS-RXN]
  - reactions[id=gomodel:GTP-CYCLOHYDRO-I-RXN]
  - reactions[id=gomodel:H2NEOPTERINALDOL-RXN]
  - reactions[id=gomodel:H2NEOPTERINP3PYROPHOSPHOHYDRO-RXN]
  - reactions[id=gomodel:H2PTERIDINEPYROPHOSPHOKIN-RXN]
  evidence_ids:
  - native
  - predecessor
  - yeast-model-conversion
  - sgd-phosphatase-holes
  - yeast-fol1-schematic
  - yeast-fol1-downstream-assay
  - pterin-directional-rhea
  - pterin-bigg-net
  - fol1-separate-assays
  - fol1-hppk-dosage
  - fol1-bifunctional-enzyme
  - folate-import
  - folate-yeast-gaps
  - folate-unresolved-arrow
  - folate-net-balance
  - folate-triphosphate-hydrolysis
  - folate-ester-hydrolysis
  - folate-triphosphate
  - folate-monophosphate
  - folate-diphosphate-ion
  - folate-phosphate-ion
  - folate-aldol-substrate
  - folate-aldol-equation
  - folate-fol2-annotation
  - folate-fol1-regions
  - folate-fractionation
  - folate-matrix-proximity
  - pho8-gene
  - pho8-reference
  - pho8-chains
  - pho8-substrates
  - pho8-membrane-term
  - pho8-interior-term
  - pho8-model-gene
  - pho8-compartment
  - pho8-bounds
  - pho8-stoichiometry
  - pho8-clone
  - pho8-membrane
  - pho8-strain
  - pho8-purified-soluble
  - pho8-sugar-assay
  - pho8-vacuolar-enrichment
  - pho8-access-hypotheses
  - pho8-metal-recovery
  - pho8-soluble-band
  - pho8-zinc-readout
  - pho8-universal
  - pho8-panel-1
  - pterin-location-fol2-recovery
  - pterin-location-design
  - pterin-location-fol2-shared
  - pterin-location-comparison
  - pterin-location-fol2-score
  - pterin-location-profiling
  - pterin-location-fol1-recovery
  - pterin-location-fol1-classifier
  - pterin-location-fol1-consensus
  - pterin-location-core-assignment
  - pterin-location-fol1-score
  - pterin-location-pho8-recovery
  - pterin-location-pho8-classifier
  - pterin-location-marker
  - pterin-location-fol1-ratios
  - pterin-location-grouped
  - pterin-location-summary-table
  - pterin-location-formulas
  - pterin-location-assignment
  - pterin-location-strain
  - pterin-location-results
  - pterin-location-fol2-ratios
  - pterin-location-training
  - pterin-location-fol2-comparison
  - pterin-location-fol1-comparison
  - pterin-location-pho8-score
  - pterin-location-pho8-comparison
  - pterin-location-pho8-depletion
  - pterin-location-mitochondrial-ratios
  - pterin-location-markers
  - pterin-location-profile-scores
  - pterin-location-map-input
  - pterin-location-bait
  - pterin-location-protein-list
  - pterin-location-measured-profiles
  - pterin-location-training-set
  - pterin-location-filtered
  - pterin-location-assay-list
  - pterin-location-sample-assignment
  - pterin-location-sample-integrity
  - pterin-assay-strains
  - pterin-assay-rescue
  - pterin-assay-rate
  - pterin-assay-gtp
  - pterin-assay-hydrolysis
  - pterin-assay-cyclization
  - pterin-assay-workup
  - pterin-assay-spike
  - pterin-assay-wt
  - pterin-assay-tomato
  - pterin-assay-neopterin
  - pterin-assay-hydroxymethyl
  - pterin-assay-conditions
  - pterin-assay-formyl
  - pterin-assay-extracts
  - pterin-assay-chromatograms
  - pterin-assay-genotypes
  - pterin-assay-plate
  - pterin-assay-folio
  - pterin-assay-chebi
  - pterin-assay-equations
  - pterin-assay-rules
  - pterin-assay-ipp
  - pterin-assay-timing
  - pho8-study-pep4
  - pho8-study-zrc1
  - pho8-study-cot1
  - pho8-study-vps4
  - pho8-study-protease
  - pho8-study-zrc-membrane
  - pho8-study-cot-membrane
  - pho8-study-sorting
  - pho8-study-strains
  - pho8-study-precursor
  - pho8-study-pellet
  - pho8-study-bypass
  - pho8-study-truncated
  - pho8-study-pair
  - pho8-study-normalized
  - pho8-study-nterm
  - pho8-study-withdrawal
  - pho8-study-reporter
  - pho8-study-total
  - pho8-study-vesicles
  - pho8-study-storage
  - pho8-study-endogenous
  - pho8-study-mutants
  - pho8-study-triple
  - pho8-study-processing
  - pho8-study-activity
  - pho8-study-sorting-control
  - pho8-study-tagged
  - pho8-study-pho8-ratio
  - pho8-study-pep4-ratio
  - pho8-check-precursor
  - pho8-check-double
  - pho8-check-tail
  - pho8-check-cells
  - pho8-check-soluble
  - pho8-check-control
  - pho8-check-ionophore
  - pho8-check-cytosol
  - pho8-check-balances
  - pho8-check-extract
  - pho8-model-split
  - pho8-model-intermediate
  - pho8-model-rules
  - pho8-model-identity
  - pho8-model-substrate
  - fol2-separate
  - fol2-gene
  - fol2-net
  - fol2-double-mutant
  - fol2-tetrads
  - fol2-complement
  - fol2-intracellular
  - fol2-direction
  - fol2-product
  - fol2-compartment
  - fol2-ions
  - fol2-screen
  - fol2-frequencies
  - fol2-alleles
  - fol2-separate-assays
  - fol1-transfer-entry
  - fol1-transfer-nd
  - fol1-transfer-mm
  - fol1-transfer-species
  - fol1-transfer-exchange
  - fol1-transfer-method
  - fol1-transfer-branch
  - fol1-transfer-net
  - fol1-transfer-mono
  - fol1-transfer-akp
  - fol1-transfer-balance
  - fol1-transfer-ald
  - fol1-transfer-kin
  - fol1-transfer-aldold
  - fol1-transfer-kinold
  - fol1-transfer-synth
  - fol1-transfer-later
  - fol1-transfer-release
  - pterin-route-pool
  - pterin-route-sickrow
  - pterin-route-lc
  - pterin-route-cross
  - pterin-route-sequence
  - pterin-route-strain
  - pterin-route-image
  - pterin-route-proximity
  - pterin-route-frac2
  - pterin-route-nuc2
  - pterin-route-frac1
  - pterin-route-nuc1
  - pterin-route-pho
  - pterin-route-ucsd
  - fol1-matrix-split
  - fol1-matrix-control
  - fol1-matrix-well
  - fol1-matrix-limits
  - fol1-matrix-predict
  - fol1-matrix-regions
  - fol1-matrix-starts
  - fol1-matrix-length
  - fol1-matrix-bands
  - fol1-matrix-repeat
  - fol1-matrix-peptide
  - fol1-matrix-older
  - get3-pterin-gene
  - get3-pterin-product
  - get3-pterin-ind
  - get3-pterin-imm
  - get3-pterin-yeast
  - get3-pterin-ester
  - get3-pterin-atp
  - get3-pterin-redox
  - get3-pterin-pool
  - get3-pterin-classifier
  - get3-pterin-methods
  - get3-pterin-image
  - get3-pterin-control
  - ipp1-pterin-identity
  - ipp1-pterin-reaction
  - ipp1-pterin-metal
  - ipp1-pterin-rhs
  - ipp1-pterin-lhs
  - ipp1-pterin-control
  - ipp1-pterin-depletion
  - ipp1-pterin-pools
  - ipp1-pterin-form
  - ipp1-pterin-rates
  - ipp1-pterin-reverse
  - ipp1-pterin-specificity
  - ipp1-pterin-short
  - ipp1-pterin-oxygen
  - ipp1-pterin-thiol
  - ipp1-pterin-order
  - ipp1-pterin-specific
  - ipp1-pterin-local
  - ipp1-pterin-method
  - ipp1-pterin-ind
  - ipp1-pterin-indpool
  - ipp1-pterin-imm
  - ipp1-pterin-immpool
  - ipp1-pterin-gem
  - ipp1-pterin-movement
  - ipp1-pterin-fit
  - ipp1-pterin-ratio
  - ipp1-pterin-affinity
  - ipp1-pterin-pool902
  - ipp1-pterin-pool912
  - pho8-ap3-apm3
  - pho8-ap3-aps3
  - pho8-ap3-vps45
  - pho8-ap3-pair
  - pho8-ap3-chase
  - pho8-ap3-steady
  - pho8-ap3-fraction
  - pho8-ap3-rim
  - pho8-ap3-condition
  - pho8-ap3-delay
  - pho8-ap3-alternate
  - pho8-ap3-release
  - pho8-ap3-tag
  - pho8-ap3-rescue
  - pterin-nudix-docking
  - pterin-nudix-s288c
  - fol-construct-fol1
  - fol-construct-fol1ref
  - fol-construct-fol2
  - fol-construct-fol2ref
  - fol-construct-fol2study
  - fol-construct-historical
  - fol-construct-insert
  - fol-construct-bacterial
  - fol-construct-segregant
  - fol-construct-microscopy
  - fol-construct-extract
  - folate-synthase-activity
  - pterin-balance-net
  - pterin-balance-early
  - pterin-balance-late
  - pterin-balance-gem
  - pterin-balance-go
  - pterin-balance-control
  - pterin-balance-first
  - pterin-balance-second
  - pterin-balance-water
  - pterin-balance-order
  - pterin-balance-entry
  - pterin-balance-prep
  - pterin-balance-coupling
  - pterin-balance-dependence
  - pterin-balance-solution
  - pterin-balance-forward
  - pterin-balance-reverse
  - fol1-recovery-reuse
  - fol1-recovery-offset
  - fol1-recovery-scores
  - fol1-recovery-regions
  - fol1-recovery-S1
  - fol1-recovery-index
  - fol1-recovery-capture
  - fol1-recovery-runs
  - fol1-recovery-map
  - fol1-recovery-matrix
  - fol1-recovery-control
  - fol1-recovery-proteinGroups
  - fol1-recovery-peptides
  - fol1-recovery-summary
  - fol1-recovery-parameters
  - folate-matrix-group
  - prb1-activation-identity
  - prb1-activation-location
  - prb1-activation-order
  - prb1-activation-cross
  - prb1-activation-pep
  - prb1-activation-prb-index
  - prb1-activation-donors
  - prb1-activation-readout
  - prb1-activation-inhibitors
  - prb1-activation-pepstatin
  - prb1-activation-rates
  - prb1-activation-intact
  - prb1-activation-residual
  - prb1-activation-merz-index
  - prb1-activation-fusion-index
  - pho8-reporter-precursor
  - pho8-reporter-background
  - pho8-reporter-methods
  - pho8-reporter-contrast
  - pho8-reporter-time
  - pho8-reporter-reporter-fig3
  - pho8-reporter-reporter-fig1s1
  - pho8-reporter-native
  - pterin-products-substrate
  - pterin-products-control
  - pterin-products-product
  - pterin-products-inorganic
  - pterin-products-yield
  - pterin-products-cyclic
  - pterin-products-lreu-f5
  - pterin-products-lreu-f6
  - pterin-products-rhea
  - pterin-routing-early
  - pterin-routing-pools
  - pterin-routing-mono
  - pterin-routing-transport
  - pterin-routing-uptake
  - pterin-routing-uptake2
  - pterin-routing-aldolase
  - pterin-routing-donor
  - pterin-routing-release
  - pterin-routing-arrows
  - fol1-donor-boundary
  normalization_reason: The organism-specific inferred assignments are now labeled
    predictions. The unresolved conversion remains internal to the selected route.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T202311Z-pterin-diphosphate-yeast-causal-graph
    finding_id: phosphatase-catalysts
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-yeast-fol2-evidence
    finding_id: phosphatase-catalysts
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-yeast-folate-anonymous-phosphatase-predictions
    finding_id: phosphatase-catalysts
  - repository: CultureBotAI/PathwayMech
    review_id: 20261218T044944Z-yeast-fol1-aldolase-kinase-evidence
    finding_id: phosphatase-catalysts
  - repository: CultureBotAI/PathwayMech
    review_id: 20261219T193648Z-yeast-pterin-phosphate-and-fol1-topology
    finding_id: phosphatase-catalysts
  - repository: CultureBotAI/PathwayMech
    review_id: 20261220T103054Z-yeast-pho8-forms-and-pterin-phosphate-balance
    finding_id: phosphatase-catalysts
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T082346Z-yeast-pterin-hydrolysis-and-vacuole-evidence
    finding_id: phosphatase-catalysts
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T162117Z-yeast-pterin-hydrolysis
    finding_id: phosphatase-catalysts
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T210053Z-yeast-pho8-maturation
    finding_id: phosphatase-catalysts
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T031408Z-yeast-fol2-opt1
    finding_id: phosphatase-catalysts
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T083535Z-yeast-fol1-compartments
    finding_id: phosphatase-catalysts
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T004940Z-yeast-fol2-proximity
    finding_id: phosphatase-catalysts
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T043708Z-yeast-fol1-matrix-access
    finding_id: phosphatase-catalysts
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T113410Z-yeast-get3-pterin
    finding_id: phosphatase-catalysts
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T164543Z-yeast-ipp1-pterin
    finding_id: phosphatase-catalysts
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T021027Z-yeast-pho8-ap3
    finding_id: phosphatase-catalysts
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T090102Z-yeast-fol1-fol2
    finding_id: phosphatase-catalysts
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T131053Z-yeast-pterin-phosphates
    finding_id: phosphatase-catalysts
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T205019Z-yeast-fol1-matrix
    finding_id: phosphatase-catalysts
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T022934Z-yeast-prb1-pho8
    finding_id: phosphatase-catalysts
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T085224Z-yeast-pho8-reporter
    finding_id: phosphatase-catalysts
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T143217Z-yeast-pterin-phosphate-products
    finding_id: phosphatase-catalysts
  disposition_reason: The five equation directions and the transport balance establish
    which compounds the models connect. A bulk diphosphate measurement could include
    release during dihydropteroate synthesis. The yeast extract study did not trace
    the phosphate groups or assign the early cleavages to specific enzymes. The bacterial
    comparison cannot supply those yeast assignments.
actions:
- action_id: resolve-phosphatase-catalysts
  description: Look for yeast measurements distinguishing diphosphate release and
    monophosphate turnover from the net balance. Check enzyme identity, processing
    state, compartment and access to the pterin substrate. Keep the Pho8 prediction
    specific to the net model until direct evidence identifies a step.
  finding_ids:
  - phosphatase-catalysts
  target_ids:
  - gomodel:YeastPathways_PWY-6147
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect exact original-source evidence and preserve organism, chemical and construct
    scope.
  - Save supported changes through native history and a successor scientific assessment;
    do not infer source absence from failed retrieval.
limitations:
- The 1996 and 1999 primary evidence inspected for knockout and rescue comes from
  the complete author abstracts. The FY1679 accession documents the cloned genomic
  sequence. It does not establish which strain supplied the knockout cells.
- The 2007 971/6a fol2:HIS3 rescue experiment measures growth after alternative pterin
  supply. It does not identify the protein responsible for a salvage reaction or either
  model phosphatase.
- The 2003 ATCC 201388 study scored cytoplasm and nucleus for the chromosomal Fol2-GFP
  fusion. The separate LoQAtE study scored cytosol in its own backgrounds. The observations
  locate tagged protein, while upstream reaction compartments in the model remain
  computational.
- The measured Fol1 reaction used a free, purchased substrate in extracts. It does
  not establish endogenous production, transfer to Fol1, a hydrolytic compartment
  or a physiological phosphate-product spectrum.
- No yeast measurement in the reviewed material establishes the reduced monophosphate,
  the order of release, the number of proteins, spontaneous hydrolysis, or a substrate-specific
  PHO8 or GET3 assignment. A single pathway arrow or lumped net reaction leaves all
  of these questions open.
- The earlier uncertainty about Fol1 activity compartments, mitochondrial membrane
  side and transport persists.
- Yeast Fol1 magnesium occupancy and any module-specific metal requirement remain
  unresolved. Absence of a metal in 2BMB does not exclude activity with magnesium.
- The coupled activity and dimer assignment were evaluated from the Berglez et al.
  abstract. The identity of the purified activity preparation with the deposited crystallographic
  construct has not been established.
- The deposited polymer comparison excludes 17 construct residues. It does not imply
  coverage by resolved atoms of every position or identity of the full historical
  864-residue ORF to the 824-residue reference.
- The 243-residue FY1679 translations agree with P51601. The cited UniProt function
  submission names C836. These records do not identify the knockout parent or measure
  yeast zinc binding. The human paper numbers a histidine differently from the structure
  and reviewed human sequence.
- The 864-residue genomic translation contains the entire current reference after
  a 40-residue extension. The cosmid name is shared with the assay report. The partial
  W303-1A transcript covers 85 residues and the start-site table omits YNL256W. Neither
  establishes the N terminus of the assayed protein.
- The model and the yeast extract assays support the aldolase to kinase connection.
  The kinase methods omit ATP from the listed mixture. Glycolaldehyde and AMP were
  not separate assay readouts. The synthase assay supplied the diphosphate directly
  and retained measurable activity in the deletion extract.
- The peripheral inner membrane assignment combines fractionation, classification
  and proximity to a matrix probe. The second set of extraction counts is blank and
  one WT intermembrane signal is missing. The chromosomal reporter was below threshold
  in control cells. The stress calls do not show mitochondrial export.
- The formal phosphate-removal model conserves atoms and charge. This check cannot
  distinguish the two physiological routes or demonstrate a phosphate balance in cells.
  The adjacent tetrahydrofolate pathway is represented only at the receiving boundary.
- The reaction and gene rule in the yeast reconstruction are model assumptions. The
  same five metabolite terms occur in the universal entry, whose arrow differs. Chemical
  balance does not establish pathway flux.
- The 1989 paper uses SEY2108 in two legends and lists SEY2109 in the methods. The
  membrane fractionation names its own pair of strains. The proposed luminal release
  of m2 comes from the 2009 Results. The supplementary fractionation figure was unavailable.
  The m2 band, the sequenced soluble protein and the engineered truncations cannot
  be treated as identical.
- Plankert et al. report 45-fold vacuolar enrichment in the text and 17 in Table 2.
  Table 1 also contains a ratio inconsistent with the specific activities in its heat-treatment
  row. The zinc recovery experiment concerns a sugar phosphate. No pterin activity,
  copper cofactor assignment or native metal occupancy follows from it.
- The Kaneko and Song comparisons use their indexed abstracts. The full Plankert article
  was inspected under institutional access. Its checksum and page locators distinguish
  it from the public abstract.
- Cytosolic recovery after disruption can include protein released from organelles.
  The two classifiers used Pho8 as a training marker. Their agreement does not independently
  establish membrane topology.
- The numerical assay IDs in PXD060102 resolve the reversed fraction labels in Primary
  analysis. The deposit names Bj3505 and BY4741, while Tabelle1 names BY4742. The
  comparison supports a protein group, with no estimate specific to an individual
  form or to BY4742. The raw mass spectra were not reprocessed.
- The earlier nuclear classification of Fol1 conflicts with mitochondrial evidence.
  The later mitochondrial consensus leaves the membrane unresolved. Neither the recovered
  cytosol fraction nor the reporter observations assign catalysis to a compartment.
- The two genotype lists and Figure 3A agree on the mutant. The wild-type strain suffix
  in Figure 3B conflicts with that designation. Use the displayed control labels for
  the extract comparison.
- The authors report hydrolysis in the yeast extract in the assay methods. They did
  not isolate the endogenous enzyme or quantify its products independently. The direct
  triphosphate comparison used the separated tomato enzyme.
- The monophosphate spike controls analytical recovery. Cyclization under alkaline
  conditions does not demonstrate formation of the modeled linear phosphate. The in
  vivo phosphate-removal sequence remains uncertain.
- Growth supported by the supplied compounds cannot distinguish transport, chemical
  reduction in the medium and enzymatic conversion inside the cell. The yeast and
  bacterial plates are separate experiments.
- The Ipp1 measurement used inorganic diphosphate in a different strain. The six-hour
  activity and fraction descriptions differ between the plot, legend and text. No
  pterin flux through Ipp1 is implied by the model sum.
- The deletion of 22 C-terminal residues bypasses a processing requirement. It does
  not determine the native cleavage site. The two panels comparing pep4 and wild type
  use different vertical scales.
- The pep4 mutation affects several proteases. The second study removed three proteases
  together. Neither experiment resolves the enzyme that releases soluble Pho8 or establishes
  that the soluble bands across studies have identical termini.
- The zinc transporter single mutants retain substantial Pho8 activity. Joint loss
  reduces activity even after correction for mature protein abundance. This genetic
  effect does not establish direct transfer of zinc to Pho8 or identify the metal
  content of either mature form.
- Two zinc studies were available at abstract scope. They distinguish vesicle transport,
  steady-state storage and resupply after limitation. The additional whole-cell measurements
  cannot specify the free zinc concentration in the vacuole.
- The four-hour Pep4-GFP images and the three-hour soluble activity comparison have
  different readouts. Figure 5D and E use a VPS10-complemented control. The proteomics
  flags concern changes within each genotype. The table does not test a difference
  between those changes.
- The engineered Pho8ΔN60 reporter and its additional tail deletion differ from the
  protein purified from yeast with its first 62 residues missing. The endogenous soluble
  activity assay does not localize that purified form or demonstrate access to the
  modeled pterin.
- The YDL100C assignment comes from the gene rule for DNMPPA. The GET3 synonym ARR4
  and the SGD identifier agree across the model and the reference protein. The independent
  ATPase study neither demonstrates nor excludes a second substrate.
- The iND750 comparison uses the public BiGG JSON. I could not verify the original
  publication supplement. Agreement with iMM904 is agreement between reconstructions.
  Neither model measured intracellular phosphate release or identified the two GO-CAM
  proteins.
- The W303 tetrad counts describe segregation. Three representative tetrads illustrate
  growth. The BY4742 complementation assay and the intracellular measurements in opt1
  deletion cells used different strains. The figure labels leave the protein tag unspecified.
- Peak areas at five minutes are estimates from Figure 3A. The mass spectrometry table
  lists a transition for folic acid, but the authors report that its low solubility
  prevented direct uptake measurement. The folic acid result concerns growth.
- Table S1 lists 80 rows for 79 distinct loci. Two MMP1 derivatives share a parent.
  In Table S2 the wild-type count gives 17 of 21, about 81%, where the table reports
  about 85%. Neither discrepancy changes the tetrad counts in Table S3.
- The targeted searches for yeast pterin activity of Get3, Pho13, Phm8 and Sdt1 did
  not establish a catalyst. This search cannot exclude other sources or an additional
  substrate for any of these proteins.
- BiGG lists DHNPTtm in both S288C reconstructions. Yeast9 links r_1738 to the same
  identifier. The shared annotation and agreement between software releases do not
  constitute independent experimental replication.
- At steady state, the mitochondrial free pool in each model has one exchange and
  one sink. Consumption requires net import under these constraints. The bounds alone
  permit both directions and do not show that the pathway carries flux.
- Neither r_1738 nor DHNPTtm specifies a carrier, a separate membrane step or an energy
  source. The confidence level of zero in Yeast9 is a model field. It is not a measured
  probability of transport.
- The two transported pools match CHEBI:17001. Yeast9 uses CHEBI:17083 and CHEBI:57602
  for later products, while the Rhea equations use CHEBI:44841 and CHEBI:72950. The
  BiGG aldolase reactions include an additional proton. The location comparisons do
  not replace the Rhea equations.
- The Fol1 paper discusses possible movement of downstream compounds. Extract assays,
  a peripheral membrane assignment and recovery in a cytosolic fraction do not identify
  the compartment of catalysis. A cytosolic route might avoid import.
- The Fol2-mCherry fusion in RJY5323 and the chromosomal GFP fusion from the earlier
  collection differ. The histone labeling used a third reporter. A nuclear signal
  does not locate GTP turnover. R18 treats Fol2 as a positive control and lacks usable
  ratios for Pho8.
- The Sickmann and Reinders surveys list different predicted masses for YNL256W. Neither
  mass identifies an amino terminus. The Zahedi comparison marks the earlier survey
  only. The R16 list has no P53848 group and its cutoff missed seven controls. These
  observations do not exclude a Fol1 pool.
- The balance calculation uses the charges in iMM904 and Yeast9. The iND750 JSON supplies
  formulas without charge fields for these species. The extra ATP cost is a difference
  between model equations. It does not measure flux or establish a physiological kinase
  bypass.
- I could inspect an indexed rendering of the UCSD reaction table. Its kinase line
  may contain a transcription error. Direct retrieval of the original PDF failed,
  so the indexed fields cannot establish an error in the publication.
- Only the abstract of PMID 17134675 was verified. Its coupled endpoint cannot identify
  which substrate the yeast synthase accepts in cells.
- The split GFP assay can trap a transient encounter in the matrix. It cannot resolve
  native topology, accessibility of the earlier catalytic domains or the fraction
  of Fol1 in any compartment. I did not remeasure the deposited images.
- The 40-residue extension used for the targeting prediction and the 16-residue GUG
  extension in the SK1 study are distinct. The upstream peptide after Lys24 in the
  older sequence cannot choose between the two starts.
- The SK1 reporters leave alternative initiation sites available. Changing both AUGs
  also affected transcript abundance. A weaker GFP band cannot establish a smaller
  native pool in a particular compartment.
- The two studies used different constructs. Neither identified the translation start
  of the molecule that complemented GFP or measured transport of the pterin substrate.
- The S288C identifiers and RefSeq pair establish the reference product. The organelle
  maps used W303-derived yeast. They do not establish an identical sequence for every
  tested strain.
- The organelle classifier excludes the final supernatant. Its ER call does not measure
  the fraction of total Get3 bound to the ER. The soluble fraction can include protein
  released during preparation.
- The microscopy panels compare different genetic backgrounds. The stress comparison
  changes both temperature and copper exposure. The exact fusion junction is unresolved.
- The three model assignments may share an annotation history. Agreement on YDL100C
  gives no independent activity measurement. The standard added before incubation
  cannot establish release of monophosphate from the triphosphate.
- The S288C protein entry supplies the reference sequence. The depletion and fractionation
  experiments used distinct W303 derivatives. The historical purified enzymes lack
  strain-specific sequence assignments.
- The single-turnover oxygen experiment used diphosphate. The separate stereochemical
  test used ATPγS. The isotope, exchange and metal comparison papers were available
  here as indexed abstracts only.
- The six-hour points in both glucose series appear above zero in Figure 1B despite
  the wording in the text. Neither total cellular diphosphate nor extract activity
  identifies the fraction derived from pterin.
- The two Yeast-GEM versions share model history. The balance calculation tests stoichiometric
  equivalence within the flux bounds. It cannot measure flux or establish mitochondrial
  transport.
- Ipp1 localization and hydrolysis are supported separately. Their combination with
  a particular source of diphosphate remains a prediction. None of the Ipp1 assays
  establishes that Get3 or Pho8 acts on the pterin.
- The Stepp study calls the smaller species soluble and proposes luminal release.
  The fractionation distinguishes sedimentation behavior after lysis. It does not
  establish the compartment of cleavage or exact fragment termini.
- The vps45-13 comparison tests residual processing in the absence of Apm3. The authors
  report the permissive temperature comparison without showing the data. No general
  requirement for Vps45 in normal Pho8 processing follows.
- The Aps3 rescue uses a tagged construct at his3. Figure 3F measures Pho8 by immunoblot
  in unheated samples. Its significance tests apply to survival. None of these experiments
  measures pterin conversion.
- The S288C entry is in the assembly inventory of the NUDIX study. The list of proteins
  in the thirteen newly described subfamilies is narrower. It cannot exclude another
  yeast enzyme or identify a substrate by sequence similarity.
- The pUG15 boundaries follow from the reported primers and cosmid sequence. The alignment
  does not establish where translation began in the protein fraction responsible for
  activity.
- The predicted Ile to Val substitution concerns historical residue 2. It is upstream
  of the current reference start. I could not confirm the sequence of the expressed
  pSH51 product or an effect of this codon on activity.
- The authors selected G418-resistant, Trp-positive segregants for YUG3. Its strain
  entry lists the plasmid and omits a chromosomal disruption. The relative contributions
  of plasmid and chromosome cannot be recovered from the activity table.
- The pUG16 reporter places GFP ahead of the extension. Its localization cannot establish
  which endogenous start directs Fol1 to mitochondria.
- The three-step decomposition is one way to reproduce the net equation. Its intermediate
  identities remain proposed for yeast.
- The single-turnover experiment used free diphosphate. Its oxygen balance cannot
  establish which pterin bond broke first.
- The reverse assay measured a purified baker’s yeast preparation and gives no estimate
  of net cellular synthesis or of a contribution from the S288C protein.
- The shared catalog returned incomplete lookups for two older oxygen-exchange papers.
  Neither paper contributes to this assessment.
- I checked the deposited peptide assignments against the reference sequence. I did
  not rescore spectra or estimate abundance from identification counts.
- The three intervals distinguish material extending upstream of Met20. They cannot
  distinguish Met1 from an earlier start or exclude a mixture containing the short
  form.
- The controls contain other Fol1 peptides. The lack of an early peptide in those
  runs cannot establish the absence of a longer protein outside the matrix.
- The targeting scores are predictions. Cytosol fractionation does not distinguish
  initiation sites. The split reporter reads the tagged end of the protein.
- I could not verify the Fol1-specific row of the separate NatB study. I did not use
  the database annotation of N-terminal modification to assign the initiation site
  of the matrix-associated population.
- Band migration and recognition by an antibody to the amino terminus support the
  order of Prb1 processing. They do not specify the exact cleavage sites or establish
  that the BJ52 band is identical to the transient intermediate.
- The 3.2-fold comparison uses the reported means in detergent. The individual examples
  in Figure 2 use separate preparations. The comparison does not measure a rate of
  proteolysis or a change in intact vacuole fusion.
- Merz and Wickner describe residual activity and complementation in the text without
  displaying the underlying data. A slower route remains plausible. Its protease is
  unresolved.
- The later fusion study is used here only for the identity of the reporter and the
  distinction between readouts in its abstract. Neither the earlier nor the later
  fusion assay identifies a pterin substrate.
- The Noda et al. abstract establishes precursor location and the APG1 comparison.
  I could not check the full report for deletion boundaries, strain details or an
  activity detection limit.
- The two reporter plots use different controls. Their approximate bar heights do
  not give raw enzyme activities. The two reporter panels use different sample sizes.
- Endogenous soluble Pho8 and the engineered reporter were measured in different strain
  backgrounds at different times. Neither assay identifies the N terminus of native
  soluble Pho8 or its access to dihydroneopterin triphosphate.
- The bacterial study reports less diphosphate than monophosphate. The measurements
  support the identity of the released product but do not establish quantitative recovery
  or exclude a small amount of orthophosphate below detection.
- The pterin ion masses do not identify the inorganic product or establish a phosphate
  position on their own. The yeast study did not monitor both reduced pterins alongside
  free diphosphate and orthophosphate.
- The phosphorus counts follow from the equations. The yeast experiments did not distinguish
  diphosphate released during pterin cleavage from diphosphate released by dihydropteroate
  synthase or other enzymes.
- A unit transport coefficient specifies the model exchange. It cannot determine the
  physiological direction, the carrier, or how much aldolase activity occurs on either
  side of the mitochondrial membranes.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20270101T143217Z-yeast-pterin-phosphate-products
  relationship: The preceding review distinguished the products of bacterial cleavage
    from the yeast assay readout. This review follows the phosphate groups on both
    sides of the proposed transport step.
notes:
- I checked the five GO-CAM directions against the material roles and balanced Rhea
  equations. I also compared the three models with the yeast extract methods and the
  prior bacterial comparison.
- This self-review retains the earlier evidence, recommendations and open catalyst
  finding. The other pathway records remain outside its scope.
```
