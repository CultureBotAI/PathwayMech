# Scientific successor review of 6-hydroxymethyl-dihydropterin diphosphate biosynthesis I

- Review: 20261219T193648Z-yeast-pterin-phosphate-and-fol1-topology
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-19T19:36:39.777014Z
- Finished UTC: 2026-12-19T19:36:48.045728Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Fol2 supplies the triphosphate. Separate Fol1 assays connect free dihydroneopterin to the diphosphate used by the neighboring synthase. The two phosphate-removal activities between Fol2 and Fol1 remain predictions. The integrated localization evidence favors peripheral association of Fol1 with the mitochondrial inner membrane.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 72cfde9bc0b505a3137f7a9daad36336b17de24c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-6147 | data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml | maintained | 6-hydroxymethyl-dihydropterin diphosphate biosynthesis I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-6147 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-6147 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-q6-salvage-and-pterin-release-1219/kgx | passed | True | gomodel:YeastPathways_PWY-6147 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY-6147 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-6147 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-6147 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-6147 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-6147 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY-6147 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY-6147 | 8448 passed, 3 skipped, 22 warnings in 9804.33s (2:43:24) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-6147 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY-6147.

Fol2 supplies the triphosphate. Separate Fol1 assays connect free dihydroneopterin to the diphosphate used by the neighboring synthase. The two phosphate-removal activities between Fol2 and Fol1 remain predictions. The integrated localization evidence favors peripheral association of Fol1 with the mitochondrial inner membrane.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY-6147.

Gene replacement supports Fol2 activity. Two genomic translations match the reviewed reference. In extracts, loss of Fol1 reduced both aldolase and kinase activities below detection. The historical Fol1 translation and the crystallographic segment now have an explicit correspondence to the current protein. A shared reduced diphosphate connects kinase output with synthase input. Distinct reporter, fractionation and accessibility measurements constrain protein location. All 41 imported facts and both SGD mappings were checked. The two cytosolic Fol1 activity assignments remain excluded. Two charged products correct neutral source forms. Five balanced equations account for 22 material terms and four intermediate transfers. The neighboring S288C model and Rhea direction 19950 agree on diphosphate use after charge normalization. Coordinate checks distinguish the support for the two predicted metal assignments.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: gomodel:YeastPathways_PWY-6147.

Keep the phosphate-removal finding open. The two unnamed GO-CAM proteins, their locations, pathway memberships and the three transfers involving them remain predictions. The article suggests Pho8 for the whole interval. The model gene rule cannot identify a catalyst for either individual step.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-6147.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### phosphatase-catalysts: The yeast phosphate-removal sequence and its physiological catalyst assignment remain unresolved

major / open / confirmed; issue key: pterin-diphosphate-yeast-20261212-phosphatase-catalysts.

The SGD pathway holes and the GO-CAM import leave both proteins unnamed. The diphosphate-releasing reaction followed by monophosphate hydrolysis differs from the iMM904 Pho8 balance by one diphosphate hydrolysis. A single arrow in the yeast study allows one or more phosphatases. Fol2 activity and the downstream Fol1 assay with free substrate do not identify the physiological intermediate, phosphate products, catalyst count or site of conversion. The imported anhydride classification conflicts with the second equation.

Disposition: The pathway scheme leaves the conversion open. The two GO-CAM hydrolysis activities and the single BiGG net reaction have different phosphate products. Neither measurement on Fol1 tested that interval.

## Recommended Actions And Acceptance Checks

### resolve-phosphatase-catalysts

Look for yeast evidence that discriminates a monophosphate intermediate from a net conversion and identifies phosphate versus diphosphate among the products. Check the preparation, physiological catalyst assignment and cellular location. Keep the Pho8 model rule separate from evidence for either individual activity.

- Inspect exact original-source evidence and preserve organism, chemical and construct scope.
- Save supported changes through native history and a successor scientific assessment; do not infer source absence from failed retrieval.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 49 top-level edges and 46 references. Gene replacement supports Fol2 activity. Two genomic translations match the reviewed reference. In extracts, loss of Fol1 reduced both aldolase and kinase activities below detection. The historical Fol1 translation and the crystallographic segment now have an explicit correspondence to the current protein. A shared reduced diphosphate connects kinase output with synthase input. Distinct reporter, fractionation and accessibility measurements constrain protein location. |
| predecessor | reviews/structured/20261218T044944Z-yeast-fol1-aldolase-kinase-evidence/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Keep the phosphate-removal finding open. The two unnamed GO-CAM proteins, their locations, pathway memberships and the three transfers involving them remain predictions. The article suggests Pho8 for the whole interval. The model gene rule cannot identify a catalyst for either individual step. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY-6147; .temp/causal-graphs-2026-12-10/yeast-q6-salvage-and-pterin-release-1219/final-projection-reading.json and .temp/causal-graphs-2026-12-10/yeast-q6-salvage-and-pterin-release-1219/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. All protein mappings are unchanged. The source checksums distinguish individual deposits, reports and supplementary tables. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-q6-salvage-and-pterin-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | Gene replacement supports Fol2 activity. Two genomic translations match the reviewed reference. In extracts, loss of Fol1 reduced both aldolase and kinase activities below detection. The historical Fol1 translation and the crystallographic segment now have an explicit correspondence to the current protein. A shared reduced diphosphate connects kinase output with synthase input. Distinct reporter, fractionation and accessibility measurements constrain protein location. |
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
- The product of the kinase and the substrate of the adjacent synthase agree. This comparison leaves the earlier phosphate-removal reactions unresolved.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T193648Z-yeast-pterin-phosphate-and-fol1-topology
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of 6-hydroxymethyl-dihydropterin diphosphate biosynthesis
  I
started_at: '2026-12-19T19:36:39.777014Z'
finished_at: '2026-12-19T19:36:48.045728Z'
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
summary: Fol2 supplies the triphosphate. Separate Fol1 assays connect free dihydroneopterin
  to the diphosphate used by the neighboring synthase. The two phosphate-removal activities
  between Fol2 and Fol1 remain predictions. The integrated localization evidence favors
  peripheral association of Fol1 with the mitochondrial inner membrane.
source:
  git_revision: 72cfde9bc0b505a3137f7a9daad36336b17de24c
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: e9a3d84886a22044cb2af32762564a6ab1893b7fc80712492c6d07f0c40ad5c0
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 3f9493386d434a06340b941ecccd715020923b31badfeb9eb91a05c33ee390d1
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 8659ab87d67df7cee4371c3f5dc5e7ad83d57d854efc5349fe640140c968762d
    role: context
  - path: data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml
    sha256: a352dd3e5ac71d284323cbb3d5d76ed760810e7dcf7ecabd38cdb10e1e9f406e
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-q6-salvage-and-pterin-application.json
    sha256: 4963ac4061992a8ae958b54f2f9610e44d398de544af21484fd38216154eeb26
    role: context
  - path: reviews/structured/20261218T044944Z-yeast-fol1-aldolase-kinase-evidence/review.yaml
    sha256: 40174050ee733de0e36dea9948c6797dfa52aae504e7921898b484563910ad4a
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
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY-6147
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
  - gomodel:YeastPathways_PWY-6147
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-q6-salvage-and-pterin-release-1219/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-q6-salvage-and-pterin-release-1219/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 9804.33s (2:43:24)
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-19T19:36:48.045728Z'
  support: supports
  snapshot_sha256: a352dd3e5ac71d284323cbb3d5d76ed760810e7dcf7ecabd38cdb10e1e9f406e
  summary: The record has 49 top-level edges and 46 references. Gene replacement supports
    Fol2 activity. Two genomic translations match the reviewed reference. In extracts,
    loss of Fol1 reduced both aldolase and kinase activities below detection. The
    historical Fol1 translation and the crystallographic segment now have an explicit
    correspondence to the current protein. A shared reduced diphosphate connects kinase
    output with synthase input. Distinct reporter, fractionation and accessibility
    measurements constrain protein location.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261218T044944Z-yeast-fol1-aldolase-kinase-evidence/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-19T19:36:48.045728Z'
  support: context_only
  snapshot_sha256: 40174050ee733de0e36dea9948c6797dfa52aae504e7921898b484563910ad4a
  summary: Keep the phosphate-removal finding open. The two unnamed GO-CAM proteins,
    their locations, pathway memberships and the three transfers involving them remain
    predictions. The article suggests Pho8 for the whole interval. The model gene
    rule cannot identify a catalyst for either individual step.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY-6147
  locator: .temp/causal-graphs-2026-12-10/yeast-q6-salvage-and-pterin-release-1219/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/yeast-q6-salvage-and-pterin-release-1219/final-output-checks.json
  accessed_at: '2026-12-19T19:36:48.045728Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. All protein mappings are unchanged. The source checksums distinguish individual
    deposits, reports and supplementary tables.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/yeast-q6-salvage-and-pterin-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-19T19:36:48.045728Z'
  support: supports
  snapshot_sha256: 4963ac4061992a8ae958b54f2f9610e44d398de544af21484fd38216154eeb26
  summary: Gene replacement supports Fol2 activity. Two genomic translations match
    the reviewed reference. In extracts, loss of Fol1 reduced both aldolase and kinase
    activities below detection. The historical Fol1 translation and the crystallographic
    segment now have an explicit correspondence to the current protein. A shared reduced
    diphosphate connects kinase output with synthase input. Distinct reporter, fractionation
    and accessibility measurements constrain protein location.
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
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Fol2 supplies the triphosphate. Separate Fol1 assays connect free dihydroneopterin
    to the diphosphate used by the neighboring synthase. The two phosphate-removal
    activities between Fol2 and Fol1 remain predictions. The integrated localization
    evidence favors peripheral association of Fol1 with the mitochondrial inner membrane.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
  evidence_ids:
  - native
  - folate-aldol-equation
  - folate-kinase-equation
  - folate-gtp-equation
  - folate-triphosphate-hydrolysis
  - folate-ester-hydrolysis
  - folate-synthase-equation
  - folate-gene-replacement
  - folate-complementation
  - folate-bypass
  - folate-gfp-collection
  - folate-gfp-scoring
  - folate-atlas-methods
  - folate-atlas-proteins
  - folate-net-balance
  - folate-two-domain-reference
  - folate-coupled-readout
  - folate-synthase-activity
  - folate-diphosphate-ion
  - folate-diphosphate-acid
  - folate-pterin-acid
  - folate-pterin-ion
  - folate-triphosphate
  - folate-monophosphate
  - folate-aldol-substrate
  - folate-kinase-substrate
  - folate-phosphate-ion
  - folate-zinc-ion
  - folate-receiver
  - folate-inner-membrane-term
  - folate-matrix-group
  - folate-accessibility-methods
  - folate-fractionation
  - folate-integrated-methods
  - folate-matrix-proximity
  - folate-proximity-methods
  - folate-fol2-mapping
  - folate-human-site
  - folate-human-structure
  - folate-human-numbering
  - folate-extended-translation
  - folate-fol1-regions
  - folate-fol2-annotation
  - folate-first-translation
  - folate-partial-transcript
  - folate-start-sites
  - folate-import
  - folate-authority-batch
  - folate-yeast-gaps
  - folate-unresolved-arrow
  - folate-raw-fractionation
  - folate-raw-accessibility
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Gene replacement supports Fol2 activity. Two genomic translations match
    the reviewed reference. In extracts, loss of Fol1 reduced both aldolase and kinase
    activities below detection. The historical Fol1 translation and the crystallographic
    segment now have an explicit correspondence to the current protein. A shared reduced
    diphosphate connects kinase output with synthase input. Distinct reporter, fractionation
    and accessibility measurements constrain protein location. All 41 imported facts
    and both SGD mappings were checked. The two cytosolic Fol1 activity assignments
    remain excluded. Two charged products correct neutral source forms. Five balanced
    equations account for 22 material terms and four intermediate transfers. The neighboring
    S288C model and Rhea direction 19950 agree on diphosphate use after charge normalization.
    Coordinate checks distinguish the support for the two predicted metal assignments.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
  evidence_ids:
  - native
  - folate-aldol-equation
  - folate-kinase-equation
  - folate-gtp-equation
  - folate-triphosphate-hydrolysis
  - folate-ester-hydrolysis
  - folate-synthase-equation
  - folate-gene-replacement
  - folate-complementation
  - folate-bypass
  - folate-gfp-collection
  - folate-gfp-scoring
  - folate-atlas-methods
  - folate-atlas-proteins
  - folate-net-balance
  - folate-two-domain-reference
  - folate-coupled-readout
  - folate-synthase-activity
  - folate-diphosphate-ion
  - folate-diphosphate-acid
  - folate-pterin-acid
  - folate-pterin-ion
  - folate-triphosphate
  - folate-monophosphate
  - folate-aldol-substrate
  - folate-kinase-substrate
  - folate-phosphate-ion
  - folate-zinc-ion
  - folate-receiver
  - folate-inner-membrane-term
  - folate-matrix-group
  - folate-accessibility-methods
  - folate-fractionation
  - folate-integrated-methods
  - folate-matrix-proximity
  - folate-proximity-methods
  - folate-fol2-mapping
  - folate-human-site
  - folate-human-structure
  - folate-human-numbering
  - folate-extended-translation
  - folate-fol1-regions
  - folate-fol2-annotation
  - folate-first-translation
  - folate-partial-transcript
  - folate-start-sites
  - folate-import
  - folate-authority-batch
  - folate-yeast-gaps
  - folate-unresolved-arrow
  - folate-raw-fractionation
  - folate-raw-accessibility
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: Keep the phosphate-removal finding open. The two unnamed GO-CAM proteins,
    their locations, pathway memberships and the three transfers involving them remain
    predictions. The article suggests Pho8 for the whole interval. The model gene
    rule cannot identify a catalyst for either individual step.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
  evidence_ids:
  - native
  - folate-aldol-equation
  - folate-kinase-equation
  - folate-gtp-equation
  - folate-triphosphate-hydrolysis
  - folate-ester-hydrolysis
  - folate-synthase-equation
  - folate-gene-replacement
  - folate-complementation
  - folate-bypass
  - folate-gfp-collection
  - folate-gfp-scoring
  - folate-atlas-methods
  - folate-atlas-proteins
  - folate-net-balance
  - folate-two-domain-reference
  - folate-coupled-readout
  - folate-synthase-activity
  - folate-diphosphate-ion
  - folate-diphosphate-acid
  - folate-pterin-acid
  - folate-pterin-ion
  - folate-triphosphate
  - folate-monophosphate
  - folate-aldol-substrate
  - folate-kinase-substrate
  - folate-phosphate-ion
  - folate-zinc-ion
  - folate-receiver
  - folate-inner-membrane-term
  - folate-matrix-group
  - folate-accessibility-methods
  - folate-fractionation
  - folate-integrated-methods
  - folate-matrix-proximity
  - folate-proximity-methods
  - folate-fol2-mapping
  - folate-human-site
  - folate-human-structure
  - folate-human-numbering
  - folate-extended-translation
  - folate-fol1-regions
  - folate-fol2-annotation
  - folate-first-translation
  - folate-partial-transcript
  - folate-start-sites
  - folate-import
  - folate-authority-batch
  - folate-yeast-gaps
  - folate-unresolved-arrow
  - folate-raw-fractionation
  - folate-raw-accessibility
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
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
  description: The SGD pathway holes and the GO-CAM import leave both proteins unnamed.
    The diphosphate-releasing reaction followed by monophosphate hydrolysis differs
    from the iMM904 Pho8 balance by one diphosphate hydrolysis. A single arrow in
    the yeast study allows one or more phosphatases. Fol2 activity and the downstream
    Fol1 assay with free substrate do not identify the physiological intermediate,
    phosphate products, catalyst count or site of conversion. The imported anhydride
    classification conflicts with the second equation.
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
  disposition_reason: The pathway scheme leaves the conversion open. The two GO-CAM
    hydrolysis activities and the single BiGG net reaction have different phosphate
    products. Neither measurement on Fol1 tested that interval.
actions:
- action_id: resolve-phosphatase-catalysts
  description: Look for yeast evidence that discriminates a monophosphate intermediate
    from a net conversion and identifies phosphate versus diphosphate among the products.
    Check the preparation, physiological catalyst assignment and cellular location.
    Keep the Pho8 model rule separate from evidence for either individual activity.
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
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261218T044944Z-yeast-fol1-aldolase-kinase-evidence
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The product of the kinase and the substrate of the adjacent synthase agree. This
  comparison leaves the earlier phosphate-removal reactions unresolved.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
