# How does yeast Yah1 help build the kind of cluster it needs to carry electrons?

- Review: 20270101T230707Z-yeast-yah1-cluster
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2027-01-01T23:06:57.916612Z
- Finished UTC: 2027-01-01T23:07:07.238672Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Mature Yah1 helps assemble a new iron–sulfur cluster on Isu1. Newly imported Yah1 instead receives a cluster. Binding studies and the separate labeling experiments support these two roles. They leave the immediate electron acceptor during assembly and the C1 hydroxylation sequence unresolved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: The complete yeast ubiquinol-6 record, its six exact mappings, detailed C1 mechanism and rendered links. I checked the scaffold assay, binding controls, mitochondrial reporters and how each relates to delivery of electrons by mature Yah1.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 43ad7eb99af6ff36b254029c1ba707954de84590.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| WikiPathways:WP287 | data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml | maintained | Ubiquinol-6 biosynthesis from 4-hydroxybenzoate |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | WikiPathways:WP287 | Rendered all 330 records. |
| just sssom-export | passed | True | WikiPathways:WP287 | All source mappings agree with the earlier export. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/m5-yah1-cluster-0101/kgx | passed | True | WikiPathways:WP287 | The independently exported 21,126 edges and 6,877 nodes match the page downloads. |
| just lint | passed | True | WikiPathways:WP287 | Ruff checks passed. |
| just validate-strict | passed | True | WikiPathways:WP287 | The closed schema validated 330 records. |
| just check-identifiers | passed | True | WikiPathways:WP287 | All identifier and label policies passed for 330 records. |
| just validate-history | passed | True | WikiPathways:WP287 | History checks passed for all record events. |
| just check-pages | passed | True | WikiPathways:WP287 | All 330 records agree with the generated pages. |
| just validate | passed | True | WikiPathways:WP287 | Project validation passed for all 330 records. |
| just test | passed | True | WikiPathways:WP287 | 8527 passed, 3 skipped, 22 warnings. |
| git diff --check | passed | True | WikiPathways:WP287 | The curation commit passed whitespace checks. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: WikiPathways:WP287.

The record has 82 participants, 18 reaction or process nodes, 287 edges including 42 predictions and 160 references. The six protein mappings match their S288C cross-references.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: WikiPathways:WP287.

The cluster on the added ferredoxin contributes little to the signal from the new cluster on the scaffold. Isu1 binds reduced Yah1 preferentially. The yeast experiments on imported apo-Yah1 instead track acquisition of a cluster.

The standard assay followed a signal at 431 nm. The spectrum resembled the loaded scaffold, and reduced Yah1 alone gave little signal. Omitting Yah1 left only background activity. Dithiothreitol allowed delayed synthesis and released sulfide even without iron. The delayed recovery of synthesis does not establish that cells bypass Yah1. In yeast mitochondria the isotope experiments measured label on protein. They did not follow a single cluster through all the steps from assembly to the reduction of Coq6.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: WikiPathways:WP287.

The reconstitution tests assembly on a scaffold. Neither the chemical bypass nor the binding and labeling experiments distinguish the proposed C1 routes in yeast.

### Native and generated graph agreement

representation: supported. Targets: WikiPathways:WP287.

All 287 pathway links and eight detailed links resolve. The graph export preserves 2,559 direct and 388 endpoint evidence entries. The detailed mechanism retains 94 evidence entries. The other 20,839 exported edges are unchanged.

## Findings

### c1-mechanism: The route between the methoxylated acid and the hexaprenyl diol remains unresolved in yeast

major / open / confirmed; issue key: ubiquinol-20261213-c1-mechanism.

Yeast can form a C1-oxygenated product without prior C5 substitution under conditions that impair C5 modification. The corresponding reaction sequence during ordinary Q6 synthesis remains unresolved. The evidence does not identify the native immediate C1 substrate or establish release of a free methoxyphenol.

Disposition: The experiments distinguish cluster acquisition from the electron donor role of mature Yah1. They do not trace those electrons into the C1 reaction, identify the native C1 substrate, order the oxygenations or establish release of a free six-unit phenol. The C1 finding remains open.

## Recommended Actions And Acceptance Checks

### resolve-native-c1

Seek primary yeast evidence identifying the immediate substrate and product at C1, including chain length, C5 substitution and redox state. Distinguish release of a six-unit phenol from coupled oxygenation and identify the carrier separately from upstream NADPH supply. Require direct activity evidence to distinguish catalysis from loss of complex assembly.

- Retain original source and distinguish yeast protein assays from ancestral or heterologous inferences.
- Document exact substrate, product, electron donor and construct; do not infer step order from pathway layout.
- Apply supported changes through native history and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 82 participants, 18 reaction or process nodes, 287 edges including 42 predictions and 160 references. The six protein mappings match their S288C cross-references. |
| predecessor | reviews/structured/20270101T181954Z-yeast-coq-ferredoxin/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The previous review showed why ferredoxin regeneration makes the two proposed C1 balances agree. It left the identity of the immediate C1 donor open. |
| projection | pages/records/WikiPathways_WP287.html; Rendered record, graph links, C1 mechanism, index, browser, map, source mappings and graph downloads. | supports | All 287 pathway links and eight detailed links resolve. The graph export preserves 2,559 direct and 388 endpoint evidence entries. The detailed mechanism retains 94 evidence entries. The other 20,839 exported edges are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-yah1-cluster-0101-application.json; Application report, identifiers, source digests and history. | supports | The update links mature Yah1, iron and cysteine to cluster assembly. It qualifies the supply of reduced ferredoxin as a prediction and revises the descriptions of the cluster product and possible Pos5 contribution. |
| methoxy-mitochondrial-conversion | PMID:7028108; Authors’ abstract, sentences 1–4. Compound isolated from S. cerevisiae mutant 26H; the separate mitochondrial conversion experiment reports yeast and rat preparations. | supports | The authors isolated carboxylated methoxyhexaprenylbenzoic acid from 26H and reported its conversion to ubiquinone-6 in a separate yeast mitochondrial preparation. |
| d273-dihydroxy-product | PMID:6296069; Sippel et al., p. 1057, Yeast Strains and Media, and p. 1058, Results, right column. D273-10B cells received uniformly radiolabeled 4-hydroxybenzoate. The purified metabolite had UV maxima at 217 and 253 nm and a molecular ion at m/z 562. | supports | The purified D273-10B compound derived from labeled 4-hydroxybenzoate had UV maxima at 217 and 253 nm and a molecular ion at m/z 562. The m/z 518 signal was a fragment of that compound. |
| ncyc74-mitochondrial-phenol | PMID:620805; Methods §§2.2–2.4, pp. 249–250. Table 1 and Results §3.3, p. 251. Figure 1, p. 252. | supports | A labeled lipid matched 6-methoxy-2-hexaprenylphenol by repeated TLC. The HHB-preloading experiment demonstrated its appearance along with labeled quinones. |
| ncyc74-strain-authority | https://www.ncyc.co.uk/catalogue/saccharomyces-cerevisiae-74; NCYC 74 heading, species, equivalent strain designations and Details. | supports | The named NCYC 74 deposit is S. cerevisiae with equivalent deposits ATCC 9080 and CBS 2354. |
| wp287-ring-series | WikiPathways:WP287; Interactions id646fb25b, id55520bdd, id74367dd4 and id1105b8d9. Shared graph nodes ca84f, aff04 and f8109. | supports | The arrows share the methoxy acid, phenol and diol in that order. This establishes diagram continuity. All three transfers remain predictions in yeast. |
| methoxy-acid-product | RHEA:14121; Rhea 142, directional 14122, products of 14121_R. | supports | The O-methylation produces CHEBI:57916. The physiological fate of that compound is a separate question. |
| c1-formal-loss | RHEA:44769; Rhea 142, directional 44769, 44768_L and 44768_R. | supports | The formal loss of carbon dioxide consumes one proton and yields CHEBI:1109. The Rhea equation does not establish the yeast enzyme. |
| c1-nucleotide-model | RHEA:44773; Rhea 142, directional 44773, 44772_L and 44772_R. | supports | The diagram uses the equation with NADPH, oxygen and one proton. The ring product is CHEBI:61472. |
| c1-ferredoxin-model | RHEA:81280; Rhea 142, directional 81280, 81279_L and 81279_R. | supports | Two reduced ferredoxins and two protons enter this alternative equation. Both formal hydroxylations connect the same phenol and diol. |
| diol-acceptor | RHEA:44752; Rhea 142, directional 44753, 44752_L and 44752_R. | supports | The C-methylation uses CHEBI:61472 with S-adenosyl-L-methionine and forms CHEBI:61473. |
| yeast-coq4-in-hosts | PMID:38295803; Figs. 3A–F and 4B–E, plasmid construction, Discussion and limitations. | supports | Yeast COQ4 partly restored Q8 in two bacterial backgrounds. In another host, the synthetic yeast sequence supported longer-chain quinones without the ring methoxy group. The authors report unsuccessful purified protein assays. |
| ancestral-c1-comparison | PMID:38425362; Figs. 1b, 3b–d and 4a–d. Follow 3, 4a and 4b. | supports | The reconstitution supports separate phenol and diol formation with reconstructed tetrapod enzymes and a monoprenyl substrate. Yeast hexaprenyl flux cannot be read from this comparison. |
| coq6-mbp-flavin | PMID:26808124; Fig. 1A–B and Results on purification, flavin spectroscopy and the soluble analog tests. | supports | FAD was present in the tetrameric MBP fusion. The reduced pyridine nucleotides failed to reduce that flavin. The assays leave the C1 catalyst and carrier open. |
| coq8-reference | UniProtKB:P27697; UniProtKB 2026_04, results[0], genes, organism, sequence, SGD cross-reference, comments[3]. | supports | The reviewed reference protein from S288C is Coq8, also called Abc1. The matrix-side annotation allows a peripheral association. It cannot determine the distribution of every tagged form. |
| coq8-organization | PMID:18801050; Table 1, Figs. 1, 3c and 4, pp. 1267–1273. | supports | In two yeast mutant backgrounds Coq3-cMyc shifted to lower apparent mass. Supplemental Q6 restored respiration without restoring high-mass Coq3. Coq9 remained detectable at high mass in BS12-1B. The tagged location and phosphatase experiments have distinct readouts. |
| coq8-complex-rescue | PMID:27499294; PMC5012427, Results and legends for Figs. 3K and 4A–B, D–E. | supports | The wild-type yeast protein rescued complex Q abundance where K134H failed. The truncated enzyme gave no detectable phosphorylation of COQ mixtures in trans. The binding study used bacterial lipids carrying eight prenyl units. |
| coq8-ring-tracer | PMID:29198567; PMC5819996, strain description, Results and Fig. 6A–G legend, yeast lipid LC-MS methods. | supports | BY4742 cells expressing Coq8 V202C,M303C showed a decrease in newly synthesized Q6 and a rise in labeled PPHB6 upon inhibition. The figure legend assigns lipid measurements to F and G despite a panel D reference in Methods. |
| coq8-abc1-mutants | PMID:11279158; Table I, Figs. 1, 2, 6 and 7 and accompanying Results, pp. 18162–18166. | supports | Both CH130-A1 and FYΔABC1 showed a labeled peak in the HHB region and lacked the Q6 peak. Genetic complementation used CH130-E1. Abc1-HA cofractionated with mitochondria in W303ΔABC1, but insolubility limited interpretation within the organelle. |
| q6-prenyl-donor-series | RHEA:44504; Rhea 142, 44504 directionalReaction 44505. See status, equation, substrates 44504_L and products 44504_R. / Rhea 142 RDF. 44504 directionalReaction 44505, products 44504_R, contains1 Participant_44504_compound_9514, compound Compound_9514, accession and name. Check formula, charge and polymerizationIndex. | supports | The approved forward equation is an all-trans-polyprenyl diphosphate + 4-hydroxybenzoate =&gt; a 4-hydroxy-3-(all-trans-polyprenyl)benzoate + diphosphate. 44505 lists a 4-hydroxy-3-(all-trans-polyprenyl)benzoate (POLYMER:9514) on the product side with coefficient 1. The formula contains a variable number of C5H8 units. The equation leaves the chain length open. |
| q6-c5-carrier-balance | RHEA:20361; Rhea 142, 20361 directionalReaction 20362. See status, equation, substrates 20361_L and products 20361_R. / Rhea 142 RDF. 20361 directionalReaction 20362, substrates 20361_L, contains2 Participant_20361_compound_10001, compound Compound_10001, accession and name. Follow reactivePart to Compound_10001_rp1, formula and charge. / Rhea 142 RDF. 20361 directionalReaction 20362, products 20361_R, contains2 Participant_20361_compound_10000, compound Compound_10000, accession and name. Follow reactivePart to Compound_10000_rp1, formula and charge. | supports | The approved forward equation is 4-hydroxy-3-(all-trans-hexaprenyl)benzoate + 2 reduced [2Fe-2S]-[ferredoxin] + O2 + 2 H(+) =&gt; 3,4-dihydroxy-5-(all-trans-hexaprenyl)benzoate + 2 oxidized [2Fe-2S]-[ferredoxin] + H2O. 20362 lists reduced [2Fe-2S]-[ferredoxin] (GENERIC:10001) on the substrate side with coefficient 2. The redox center is Fe2S2 with charge +1. The unchanged polypeptide cancels between the two sides. 20362 lists oxidized [2Fe-2S]-[ferredoxin] (GENERIC:10000) on the product side with coefficient 2. The redox center is Fe2S2 with charge +2. The unchanged polypeptide cancels between the two sides. |
| q6-acid-methylation | RHEA:14121; Rhea 142, 14121 directionalReaction 14122. See status, equation, substrates 14121_L and products 14121_R. | supports | The approved forward equation is 3,4-dihydroxy-5-(all-trans-hexaprenyl)benzoate + S-adenosyl-L-methionine =&gt; 4-hydroxy-3-methoxy-5-(all-trans-hexaprenyl)benzoate + S-adenosyl-L-homocysteine + H(+). |
| q6-c-methylation | RHEA:44752; Rhea 142, 44752 directionalReaction 44753. See status, equation, substrates 44752_L and products 44752_R. | supports | The approved forward equation is 2-methoxy-6-(all-trans-hexaprenyl)benzene-1,4-diol + S-adenosyl-L-methionine =&gt; 5-methoxy-2-methyl-3-(all-trans-hexaprenyl)benzene-1,4-diol + S-adenosyl-L-homocysteine + H(+). |
| q6-c6-carrier-balance | RHEA:50908; Rhea 142, 50908 directionalReaction 50909. See status, equation, substrates 50908_L and products 50908_R. / Rhea 142 RDF. 50908 directionalReaction 50909, substrates 50908_L, contains1 Participant_50908_compound_1304, compound Compound_1304, accession and name. | supports | The approved forward equation is a 5-methoxy-2-methyl-3-(all-trans-polyprenyl)benzene-1,4-diol + AH2 + O2 =&gt; a 3-demethylubiquinol + A + H2O. 50909 lists AH2 (CHEBI:17499) on the substrate side with coefficient 1. The paired symbols AH2 and A stand for an unspecified hydrogen donor and its acceptor form. |
| q6-terminal-quinol | RHEA:44400; Rhea 142, 44400 directionalReaction 44401. See status, equation, substrates 44400_L and products 44400_R. | supports | The approved forward equation is 3-demethylubiquinol-6 + S-adenosyl-L-methionine =&gt; ubiquinol-6 + S-adenosyl-L-homocysteine + H(+). |
| q6-benzoate-ion | CHEBI:17879; #/selected_rows/CHEBI:17879, #/selected_rows/CHEBI:30763. See rdfs:label and, where present, chemrof:generalized_empirical_formula and chemrof:charge. | supports | CHEBI:17879 denotes 4-hydroxybenzoate (C7H5O3, charge -1). CHEBI:30763 denotes 4-hydroxybenzoic acid (C7H6O3, charge 0). |
| q6-diphosphate-ion | CHEBI:33019; #/selected_rows/CHEBI:33019. See rdfs:label and, where present, chemrof:generalized_empirical_formula and chemrof:charge. | supports | CHEBI:33019 denotes diphosphate(3-) (HO7P2, charge -3). |
| q6-hydrogen-pair | CHEBI:13193; #/selected_rows/CHEBI:13193, #/selected_rows/CHEBI:17499. See rdfs:label and, where present, chemrof:generalized_empirical_formula and chemrof:charge. | supports | CHEBI:13193 denotes hydrogen acceptor (A, charge 0). CHEBI:17499 denotes hydrogen donor (H2A, charge 0). |
| q6-ddmq-pair | CHEBI:27752; #/selected_rows/CHEBI:27752, #/selected_rows/CHEBI:61472. See rdfs:label and, where present, chemrof:generalized_empirical_formula and chemrof:charge. | supports | CHEBI:27752 denotes 2-hexaprenyl-6-methoxy-1,4-benzoquinone (C37H54O3, charge 0). CHEBI:61472 denotes all-trans-6-methoxy-2-hexaprenylhydroquinone (C37H56O3, charge 0). |
| q6-dmq-pair | CHEBI:28711; #/selected_rows/CHEBI:28711, #/selected_rows/CHEBI:61473. See rdfs:label and, where present, chemrof:generalized_empirical_formula and chemrof:charge. | supports | CHEBI:28711 denotes 2-hexaprenyl-6-methoxy-3-methyl-1,4-benzoquinone (C38H56O3, charge 0). CHEBI:61473 denotes all-trans-5-methoxy-2-methyl-3-hexaprenylhydroquinone (C38H58O3, charge 0). |
| q6-quinone-pair | CHEBI:52971; #/selected_rows/CHEBI:52971, #/selected_rows/CHEBI:52970. See rdfs:label and, where present, chemrof:generalized_empirical_formula and chemrof:charge. | supports | CHEBI:52971 denotes ubiquinone-6 (C39H58O4, charge 0). CHEBI:52970 denotes ubiquinol-6 (C39H60O4, charge 0). |
| q6-magnesium | CHEBI:18420; #/selected_rows/CHEBI:18420. See rdfs:label and, where present, chemrof:generalized_empirical_formula and chemrof:charge. | supports | CHEBI:18420 denotes magnesium(2+) (Mg, charge 2). |
| q6-zinc | CHEBI:29105; #/selected_rows/CHEBI:29105. See rdfs:label and, where present, chemrof:generalized_empirical_formula and chemrof:charge. | supports | CHEBI:29105 denotes zinc(2+) (Zn, charge 2). |
| q6-manganese | CHEBI:29035; #/selected_rows/CHEBI:29035. See rdfs:label and, where present, chemrof:generalized_empirical_formula and chemrof:charge. | supports | CHEBI:29035 denotes manganese(2+) (Mn, charge 2). |
| q6-membrane-term | GO:0031314; #/results/0/id, name, aspect and definition/text | supports | The term covers surface-associated components of the mitochondrial inner membrane that do not insert into the hydrophobic region. |
| q6-complex-term | GO:0110142; #/results/0/id, name, definition/text and aspect | supports | The eukaryotic assembly includes Coq3, Coq4, Coq5, Coq6, Coq7 and Coq9 on the matrix face of the inner mitochondrial membrane. The definition gives no copy numbers. |
| coq2-membrane-identity | UniProtKB:P32378; #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/20 / #/comments/4/subcellularLocations/0 | supports | COQ2 at YNR041C is the S288C gene for P32378. The reviewed protein record links it to SGD:S000005324. This reference identity leaves strain and construct differences open. The reviewed record lists a matrix-facing inner membrane location. The multi-pass topology is assigned by rule MF_03189. |
| coq3-activity-annotations | UniProtKB:P27680; #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/21 / #/comments/1/reaction / #/comments/3/reaction / #/comments/4 | supports | COQ3 at YOL096C is the S288C gene for P27680. The reviewed protein record links it to SGD:S000005456. This reference identity leaves strain and construct differences open. P27680 carries the activity annotation RHEA:14121. The record cites HAMAP-Rule MF_03190 (ECO:0000255), PubMed 10419476 (ECO:0000269). 3,4-dihydroxy-5-(all-trans-hexaprenyl)benzoate + S-adenosyl-L-methionine = 4-hydroxy-3-methoxy-5-(all-trans-hexaprenyl)benzoate + S-adenosyl-L-homocysteine + H(+). P27680 carries the activity annotation RHEA:44400. The record cites HAMAP-Rule MF_03190 (ECO:0000255), PubMed 10419476 (ECO:0000269). 3-demethylubiquinol-6 + S-adenosyl-L-methionine = ubiquinol-6 + S-adenosyl-L-homocysteine + H(+). The cofactor annotation for Mg(2+) (CHEBI:18420) cites HAMAP-Rule MF_03190 (ECO:0000255). |
| coq4-c1-family-rule | UniProtKB:O13525; #/comments/1/reaction / #/features/2, #/features/3, #/features/4, #/features/5, #/sequence/value | supports | O13525 carries the activity annotation RHEA:44768. The only evidence on this reaction is HAMAP rule MF_03111 (ECO:0000255). 4-hydroxy-3-methoxy-5-(all-trans-hexaprenyl)benzoate + H(+) = 2-methoxy-6-(all-trans-hexaprenyl)phenol + CO2. His210, Asp211, His214 and Glu226 in S288C are annotated as zinc sites. All four assignments use MF_03111, the same family rule as the cofactor comment. |
| coq5-identity | UniProtKB:P49017; #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/23 / #/comments/4/subcellularLocations/0 | supports | COQ5 at YML110C is the S288C gene for P49017. The reviewed protein record links it to SGD:S000004578. This reference identity leaves strain and construct differences open. The P49017 entry places the protein peripherally on the matrix side of the mitochondrial inner membrane. |
| coq6-c1-family-rule | UniProtKB:P53318; #/comments/2/reaction / #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/22 / #/comments/8/subcellularLocations/0 | supports | P53318 carries the activity annotation RHEA:81279. The only evidence on this reaction is HAMAP rule MF_03193 (ECO:0000255). 2-methoxy-6-(all-trans-hexaprenyl)phenol + 2 reduced [2Fe-2S]-[ferredoxin] + O2 + 2 H(+) = 2-methoxy-6-(all-trans-hexaprenyl)benzene-1,4-diol + 2 oxidized [2Fe-2S]-[ferredoxin] + H2O. COQ6 at YGR255C is the S288C gene for P53318. The reviewed protein record links it to SGD:S000003487. This reference identity leaves strain and construct differences open. The P53318 entry places the protein peripherally on the matrix side of the mitochondrial inner membrane. |
| coq7-s288c-sites | UniProtKB:P41735; #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/24 / #/sequence/value, #/features/7, #/features/8 / #/sequence/value, #/features/10, #/features/11, #/features/12, #/features/13, #/features/14, #/features/15 | supports | CAT5 at YOR125C is the S288C gene for P41735. The reviewed protein record links it to SGD:S000005651. This reference identity leaves strain and construct differences open. The S288C sequence has glutamate at position 194. Rule MF_03194 assigns that position to the predicted iron sites. The E194K experiment does not measure metal occupancy. The S288C reference has Ser20, Ser28 and Thr32. The entry lists phosphorylation at these positions and linked mutagenesis. The reference sequence cannot verify the exact sequence of an assay plasmid. |
| coq9-s288c-sites | UniProtKB:Q05779; #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/17, #/sequence/length / #/sequence/value, #/genes/0 / #/comments/0 | supports | The 260-residue S288C entry Q05779 represents COQ9 (YLR201C, SGD:S000004191, GeneID 850898). The sequence is a reference for taxon 559292. The studies specify their own yeast strains and alleles. S288C Coq9 contains Glu55, Arg107, Gln151 and Gln256. The original TS19 and coq9-1 experiments used different yeast strains and alleles. The reviewed entry assigns participation in Q synthesis. It labels the mechanistic proposal of membrane deformation and direct presentation to Coq7 as inferred by similarity. |
| coq10-reference | UniProtKB:Q08058; #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/19, #/uniProtKBCrossReferences/16, #/sequence/length / #/comments/0, #/comments/1 | supports | The 207-residue S288C entry Q08058 represents COQ10 (YOL008W, SGD:S000005368, GeneID 854154). The sequence is a reference for taxon 559292. The studies specify their own yeast strains and alleles. The reviewed entry describes a requirement for Q function in respiration and interaction with Q. It treats chaperone activity or transport to respiratory complexes as possible roles. |
| coq11-reference | UniProtKB:Q05892; #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/17, #/uniProtKBCrossReferences/14, #/sequence/length / #/comments/0, #/comments/2, #/comments/4 | supports | The 277-residue S288C entry Q05892 represents COQ11 (YLR290C, SGD:S000004281, GeneID 850997). The sequence is a reference for taxon 559292. The studies specify their own yeast strains and alleles. The entry describes Coq11 as a component of the CoQ enzyme assembly and also as associated with the mitochondrial ribosome. The MIOREX name refers to the latter context. Loss of COQ11 impairs new Q synthesis. |
| ptc7-reference | UniProtKB:P38797; #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/17, #/sequence/length / #/comments/0, #/comments/8, #/comments/9 | supports | The 343-residue S288C entry P38797 represents PTC7 (YHR076W, SGD:S000001118, GeneID 856475). The sequence is a reference for taxon 559292. The studies specify their own yeast strains and alleles. The function comment describes Coq7 dephosphorylation. The disruption comment reports reduced Coq7 phosphorylation after PTC7 loss, opposite to the cited Figure 6 staining. The caution records conflicting Q phenotypes. |
| coq4-import-abstract | PMID:11469793; PubmedArticleSet/PubmedArticle/MedlineCitation/Article/Abstract/AbstractText, antiserum localization and mitochondrial import. | supports | The authors report peripheral Coq4 association with the inner membrane on the matrix side and membrane potential-dependent import. |
| coq4-substitutions | PMID:19022396; Figure 1, conserved motif and first Results paragraphs on yeast coq4 alleles. / Methods on Coq3 O-methyltransferase and Results accompanying Figure 2. / Figures 4A and 6A and the gel filtration and native electrophoresis Results. | supports | The authors propose an HDxxH motif followed by eleven residues and glutamate. E226K in coq4-1 changes that final position. The coq4-2 allele instead substitutes lysine at Glu121. Mitochondria from coq4-1 retained activity of 6.0 versus 9.8 pmol methyl groups per mg mitochondrial protein per hour in the wild type. The assay used a farnesylated quinone analog with NADH, DTT and zinc. Coq3 protein and methylation activity shifted in coq4-1 extracts. The native gels show redistribution of Coq3 toward lower mass in coq4-1 and coq4-2 compared with W303-1B. A small high-mass signal persisted in coq4-1 on longer exposure. |
| coq5-respiratory-rescue | PMID:9083048; Europe PMC resultList.result[0].abstractText, respiratory complementation in yeast and in the ubiE mutant. | supports | Cloned COQ5 restored respiratory growth in yeast and complemented the respiratory defect of an E. coli ubiE mutant. The authors infer a methyltransferase role from the genetic comparison. |
| coq5-allele-series | PMID:14701817; Europe PMC resultList.result[0].abstractText, allele comparisons for coq5-2, coq5-5 and coq5-3. / Europe PMC resultList.result[0].abstractText, Coq3 and Coq4 in the null and the four coq5 alleles. / Europe PMC resultList.result[0].abstractText, yeast submitochondrial localization. | supports | Yeast COQ5 rescued the tested mutants. The bacterial homolog rescued only coq5-2 and coq5-5, which retained Coq5 protein near wild-type levels. The G304D mutant retained measurable mitochondrial C-methyltransferase activity despite much lower Coq5 abundance. Coq3 and Coq4 were detected in the parent and coq5-2 and coq5-5 strains. Neither was detected in the coq5 null or in the coq5-3 and coq5-4 strains. The last two alleles encode G304D and a stop at residue 93 respectively. The authors report that Coq5 associates peripherally with the mitochondrial inner membrane on the matrix side. |
| coq5-methyl-acceptor | PMID:9083049; JBC 272, pp. 9186–9187, C-Methylation Assays and Figure 7A–C. / JBC 272, pp. 9185–9187, mitochondrial C-methyltransferase assay and Figures 6 and 7. / JBC 272, pp. 9187–9188, Discussion of NADH, freezing and autoxidation. | supports | A radiolabeled product co-eluted with farnesylated DMQ in assays with W303–1B mitochondria. Activity fell to background in the coq5 null carrying YEp13 and returned with pG17/T1. The authors report 0.05 and 0.38 pmol per mg protein per hour for the parent and rescue respectively. The yeast assay supplied oxidized 2-methoxy-6-farnesyl-1,4-benzoquinone (compound 3) and methyl-labeled S-adenosylmethionine. The DMQ standard (compound 6) and Q3 eluted in fractions 16 and 18 respectively. Omitting mitochondria or the acceptor removed activity. NADH increased product formation 2.3-fold in fresh mitochondrial preparations. The authors proposed reduction of the added quinone before methyl transfer and attributed recovery of the product as quinone to autoxidation. |
| yah1-depletion-lipid | PMID:20534343; HAL manuscript pp. 11–12, Figure 5A–C and legend. / HAL manuscript pp. 16–17, Discussion of C5 and C6 hydroxylation and Figure 7 model. | supports | Under Yah1 depletion the compound at approximately 800 seconds gave a protonated ion at m/z 519.41962. The authors assigned a C5-unsubstituted hexaprenylhydroxyphenol. Adding 4-hydroxybenzoate increased that pool, whereas pABA favored the amino analog. Depletion blocked an earlier hydroxylation. The authors explicitly left open whether the same reductant system serves Coq7. Their proposal for Coq6 at C1 was a model. |
| coq3-yeast-acid-control | PMID:10777520; Figure 1, p. 12382, Methyltransferase Activities, p. 12384 and Figure 6A, p. 12385. / Table I, Figure 1, Figure 3 legend, yeast transformation on p. 12383 and Figure 6 legend on p. 12385. / Figure 6B–C and associated Results, p. 12385. / Quinone quantification on pp. 12383–12384, Figure 5A–B and Results on p. 12385. | supports | The yeast COQ3 arm gave a radioactive peak in fractions 8–9 for the methylated product of 3,4-dihydroxy-5-farnesylbenzoic acid. The methods subtract background at the expected product peak using the vector control. Compound 2 retains its carboxyl group. In JM45 lacking COQ3, pRS12A2-Sma supplies single-copy yeast COQ3. The sequence alignment identifies yeast P27680. Figure 6 uses squares for the yeast gene and triangles for pAH01 vector. The two human constructs have separate symbols. Yeast COQ3 gave a labeled product in fractions 16–17 from demethyl-Q3. The authors report about 30-fold greater activity with this late analog than with the early acid. Panel C used a third substrate, a farnesylated phenol. Electrochemical HPLC resolved Q6H2 and Q6 using standards. With the yeast COQ3 plasmid most Q was reduced in both glycerol and dextrose cultures. The deletion control had no detectable Q. Error bars report three injections. This comparison did not trace the ring precursor. |
| coq7-integrants | PMID:16624818; Table 2, WtCoq7, E194KCoq7, E194KCoq7:pNMQ71 and null rows, and Figure 4. / Table 1, construction of integrants and Results before Figure 3. / Figures 5–6 and 8, Results on mitochondrial protein abundance and blue native gels. | supports | In galactose cultures the wild-type integrant contained Q6 and DMQ6 at 27.1 and 0.92 pmol per mg wet pellet. E194K had undetectable Q6 and 8.61 DMQ6. Neither was detected in the null. With yeast COQ7 on pNMQ71, E194K had 12.7 Q6. Values are means of three injections. The authors introduced the E194K or wild-type COQ7 allele at the COQ7 locus in the JM43 deletion background. This comparison avoids other possible defects in the original chemically induced mutant. The coq7 deletion depressed Coq3 and Coq4 more than E194K. A high-mass fraction containing Coq3 persisted in the E194K strain. Added Q6 restored a high-mass Coq3 species even in the absence of Coq7. |
| coq5-ring-label | PMID:22593570; Printed pp. 23575–23576, Figure 5C, 13C6-4-HB trace at 4.57 min, and accompanying Results. / Printed p. 23575, Results identifying the purified compound in the coq5 mutant, and Figure 5B–C. / Figures 5A and 6A–B, yeast coq7 deletion with excess Coq8, Results and electrochemical detection methods. | supports | A W303 coq5 deletion carrying p4HN4 for Coq8 overexpression gave the 553.4 to 159.0 transition assigned to ring-labeled DDMQ6 after two hours with labeled 4-hydroxybenzoate. The panel includes the no-plasmid comparison and separate pABA traces. The purified unlabeled compound gave a protonated ion at m/z 547.4150, close to 547.4151 calculated for C37H55O3+. Panel B compares pFL44 carrying COQ8 with vector alone by electrochemical detection. Panel C uses a different COQ8 plasmid and mass spectrometry. In W303 coq7 deletion cells with pFL44 expressing Coq8, 4-hydroxybenzoate gave DMQ6. The 2,4-dihydroxybenzoate bypass yielded Q6 and respiratory growth. The electrochemical method oxidizes lipids before separation. |
| dmq6-supplementation | PMID:19002377; Figures 6–7 and Discussion on pulse incubation. Compare Table 1 with the Figure 6 legend. / Figure 8 and Results on overexpression of ABC1/COQ8 and COQ4 in the coq7 null. | supports | The coq7 null produced a labeled DMQ6 peak from [14C]4-hydroxybenzoate with added Q6. The authors did not detect this peak without the supplement in that assay. Strain designations vary, so the comparison is given by genotype. Extra copies of ABC1/COQ8 promoted accumulation of DMQ6 in the absence of Coq7. Overexpression of COQ4 gave a smaller effect. |
| dmq6-isotope-sensitivity | PMID:24406904; Figure 8 (F8), 42 h comparison and Results on exogenous Q6 and late intermediates. / Results associated with Figure 8, paragraphs on contaminating DMQ6 and the sensitivity of LC-MS/MS. / Results section 3.3 and Figures 4–5. / Section 3.1, Figure 2A–B, fractionation of untagged Coq2 and Coq7. | supports | After feeding ring-labeled 4-hydroxybenzoate to coq7 deletion cells, the labeled DMQ6 signal at 4.56 min gave the 567.0 to 173.0 transition. Peak area relative to Q4 was 0.0665 without added Q6 and 0.215 with Q6. These are signal ratios. The Q6 supplement contained some DMQ6. Label in the newly synthesized ring distinguished endogenous product. The authors could detect a small signal even without supplementation by extracting more cells. Extra Coq8 restored high-mass Coq4 and Coq9 species in coq3, coq5 and coq6 null cells. In the coq7 null it restored high-mass Coq4 but Coq9 migrated at low mass. The coq4 deletion did not yield the same high-mass assembly. Both proteins remained in the pellet after sonication. Carbonate released Coq7 like Atp2, whereas Coq2 remained with the integral membrane marker. Both resisted protease in mitoplasts until detergent was added. |
| coq9-topology-and-recovery | PMID:17391640; Sub-mitochondrial Localization of Coq9p and Figure 1A–B, JM43. / Figure 4A–B, native electrophoresis of wild-type digitonin extracts. / Table 1 and Figure 5, immunoprecipitation from W303ΔCOQ9/ST8. | supports | Untagged Coq9 remained membrane-associated after sonication and entered the supernatant after alkaline extraction. Protease protection placed the protein on the matrix side. Coq3, Coq4 and Coq9 migrated above the 669 kDa marker. Coq5 and Abc1/Coq8 were not detected in that mass range. The size estimate derives from migration relative to other proteins. The integrated Coq9-HA protein brought down Coq4, Coq5, Coq6 and Coq7. The authors did not detect Coq3 or Coq8 in that pull-down and noted loss of Coq8 during incubation. Antibody and tag omission controls were negative. |
| coq-complex-purifications | PMID:25631044; Figure 3, CNAP3 and W303 lanes, and Results listing the recovered proteins. / Figure 2B and Results on the three-hour labeling experiment. / Figure 9 and associated Results, CA-1 versus W303. / Table 1, Figure 7C and G and corresponding Results, BY4741 ylr290c deletion. | supports | Tandem purification of Coq3-CNAP from digitonin extracts recovered Coq4, Coq5, Coq6, Coq7 and Coq9. Atp2 and Mdh1 were undetectable in eluates. The authors distinguish tagged Coq3 from a nonspecific band. New Q6 from ring-labeled 4-hydroxybenzoate was similar to wild type for CNAP3 and CNAP6 but only 70% of wild type for CNAP9. The measurement summed quinone and quinol, with two biological samples and two injections each. Coq4, Coq5 and Coq7 were recovered with YLR290C-CNAP. Coq7 gave a weak signal reproduced in independent blots. Neither Atp2 nor Mdh1 was detected in the eluate. After three hours the deletion produced 6.1% of wild-type labeled Q6 from 4-hydroxybenzoate, summing both redox forms. Labeled HHB increased. The 4.5% value was from pABA. Each comparison used two biological samples with duplicate injections. |
| coq9-temperature-allele | PMID:26008578; Section on sequencing TS19 and Figure 4A–C, reconstruction in W303 lacking COQ9. / Figures 5B–E and 6 and Results on temperature-dependent abundance. | supports | TS19 contains two upstream changes and E55G, R107G and Q256L. The three amino acid replacements together recapitulated the temperature-sensitive phenotype. The two upstream changes did not affect the growth test. In TS19, Coq4 and Coq7 tended to decrease at 37 °C despite stable transcript levels. Coq6 and Coq7 at that temperature were quantifiable in only one of two blots. Figure 7 used labeled pABA. |
| coq9-human-rescue | PMID:28736527; Figures 1 and 2D, lipid methods and Results on labeled Q6. / Figure 3 and accompanying Results on the W303 TS19 mitochondrial immunoblots. | supports | In TS19, human COQ9 and multicopy yeast COQ8 increased labeled Q6 from 4-hydroxybenzoate at 25 °C. Only human COQ9 increased this signal at 37 °C. The 12.5-hour assay summed both redox states. Human COQ9 failed to rescue glycerol growth in the null even with excess Coq8. In TS19 cells, Coq4, Coq6 and Coq7 declined at the higher temperature despite increased mutant Coq9. Human COQ9 increased their abundance at 25 °C. Atp2 served as a loading control. |
| coq8-tetrapod-comparison | PMID:42525751; Figure 1A, construct methods, Results on COQ3 phosphorylation and Figures 2 and 4–5. | supports | The reconstitution used ancestral tetrapod enzymes and short-chain lipids. The authors found that phosphorylation of COQ3 required high concentrations of TetCOQ8B. The lipid binding and extraction assays used reconstructed proteins. |
| coq10-stage-dependence | PMID:23270816; Table 1, Figure 8A–E and Results on growth stage in W303. / Figure 9E, Results on plasmid rescue and comparison with late logarithmic growth. | supports | In early logarithmic growth the coq10 deletion incorporated nearly 80% less labeled precursor into Q6 than wild type, with 4-hydroxybenzoate and pABA tested separately. Labeled HHB rose. Intermediate comparisons were relative because standards were lacking. The Q6 difference narrowed later. After three hours of early log labeling, overexpression of yeast COQ10 raised new Q6 from 4-hydroxybenzoate by 39% relative to the deletion control. The reported increase with pABA was 110%. Extra COQ8 also increased synthesis. None restored wild-type output in this early comparison. |
| coq10-coq11-compensation | PMID:32205446; Figure 4A–B, Table 1 and stable isotope labeling methods. / Figure 5A–E, Q6 in cells and purified mitochondria and mitochondrial mass controls. / Figure 2A–C, respiratory plates and oxygen consumption Results. / Figure 7A–B and Results on two-dimensional native gels. | supports | Both single deletions reduced new Q6 in a four-hour 13C6-4-hydroxybenzoate pulse in galactose medium. Removing COQ11 in the coq10 deletion raised new whole-cell Q6 only slightly. The total pool remained below wild type. Compared with the coq10 single deletion, the double mutant had five times as much mitochondrial Q6 per unit of mitochondrial protein. Three measures gave comparable mitochondrial mass across strains. Whole-cell amounts remained below wild type. Additional deletion of COQ11 restored growth on respiratory medium and oxygen consumption in the coq10 mutant. Maximal respiration in the double deletion reached the wild-type level. Large assemblies marked by Coq4 and Coq9 were depleted in the coq10 deletion. Removing COQ11 as well restored much of the high-mass signal, with smaller species still detectable. |
| ptc7-phosphate-release | PMID:23940037; Figure 5E–F, Results on in vitro dephosphorylation and the phosphate-release method. / Table 1, Figure 6A–B and accompanying Results on Coq7-V5. / Table 2, COQ7-AAA plasmids, and Results discussing Figure 6B. / Table 1 and Figure 2, mitochondrial quinone measurements in BY4742. | supports | The authors measured bound label separately from radioactive phosphate released into the supernatant. GST-Ptc7 dephosphorylated labeled GST-Coq7. BSA served as a negative control and human PP2C as a phosphatase comparator. BY4742 cells lacking PTC7 showed stronger Coq7 phosphorylation by Pro-Q staining than wild type or the AAA comparison. The V5 signal covered a broader range on two-dimensional gels. The authors discuss additional possible modifications. The plasmid descriptions list S20A, S28A and S32A, whereas the discussion of the Coq7-V5 spots identifies the third position as threonine. The release experiment did not resolve individual phosphosites. The authors report decreased mitochondrial Q6 in the ptc7 deletion after five days on glucose or glycerol and recovery with PTC7 complementation. |
| ptc7-independent-deletion | PMID:28076776; Results on respiratory growth and oxygen consumption, Figure 1D–E and text referring to Figure S1C. / Figure 1B–C, phosphatase activity and Methods on recombinant Ptc7. | supports | The authors report impaired respiratory growth and oxygen consumption but no detectable coenzyme Q defect in their deletion strain. The Q comparison is taken from the main text. Recombinant Ptc7 lacking 38 N-terminal residues favored Mn2+ over Mg2+ in the pNPP assay. Mutagenesis of conserved aspartates abolished activity. The substrate in this comparison was a small phosphate ester. |
| ptc7-isoform-comparison | PMID:28739803; Figure 9A–D and Results on Ptc7 isoforms. / Table 1 and Figure 9A–C, BY-derived strains and isotope experiment. / Figure 10C–D and analysis of CoQ6 and intermediates. | supports | Relative to expression of both forms, exclusive spliced expression increased Q6 production and exclusive nonspliced expression decreased it. The deletion gave no significant change. Coq7 abundance did not differ significantly. The nonspliced product appeared more abundant. The genomic HA construct TJY7114 expressed both forms. TJY7116 expressed only the spliced product and TJY7118 only the nonspliced product. TJY7142 lacked PTC7. The three-hour pulse used ring-labeled 4-hydroxybenzoate and three biological replicates. New HHB, DMQ6 and Q6 were higher with the spliced form than with the nonspliced form. Ratios of intermediate to end product were comparable. The method oxidized hydroquinones before mass spectrometry. |
| coq7-phosphosite-models | PMID:28357388; Table 1, Figure 1A and E–F, Results on Coq7 variants and Methods on Q6 quantification. | supports | In the BY4741 coq7 deletion, pAAA raised mitochondrial Q6 and pDED lowered it compared with pNMQ7. Both reduced coupled respiratory activities. The alleles model different phosphorylation states. |
| q6-pos5-phenotype | PMID:41926382; Figure 4B–C, Results on budding yeast, Table 1 and CoQ extraction and measurement. / Results on mitochondrial targeting, precursor supplementation and discussion of Pos5. | supports | The authors report about one fifth as much Q6 in the S. cerevisiae pos5 deletion as in wild type. MK1601 and BY4741 differ in mating type and auxotrophies. The general method lists Q6 as an internal standard without specifying an exception for this Q6 comparison. The kinase targeting and precursor rescue experiments concern CoQ10 in S. pombe. The study does not localize an NADPH-dependent reaction in the budding yeast Q6 pathway. |
| q6-gpml-roles | WikiPathways:WP287; WP287_r20261010185255. DataNodes b9cc2, ca84f, aff04, a9a and f8109. Conversion id55520bdd, conversion id74367dd4 with anchor eae01 and catalysis arrow id2a2637f6. | supports | The diagram separates carboxyl loss and oxygenation at C1. Its Coq6 arrow at C1 is withheld because native yeast catalysis remains unverified. The benzoate label points to the free acid. Grouped donor and acceptor nodes do not specify stoichiometry. |
| q6-protein-mappings | https://rest.uniprot.org/uniprotkb/stream; UniProtKB proteome, #/results/2200, 767, 3413, 1807 and 2021, primaryAccession, organism, genes and SGD cross-references. | supports | The five original S288C entries for COQ6, COQ3, COQ2, CAT5 and COQ5 agree with the mapped yeast identities P53318, P27680, P32378, P41735 and P49017. Experimental strains and constructs require separate checks. |
| pos5-identity | https://rest.uniprot.org/uniprotkb/Q06892.json; Q06892, entry 182, #/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/20, #/comments/0 and #/comments/1/reaction. | supports | POS5, YPL188W in S288C, encodes a kinase that can produce NADPH from NADH. This does not establish direct electron transfer to a Q6 pathway enzyme. |
| q6-order-scheme | PMID:38295803; PMC7616408, Figure 1A, upper and lower routes between nP-HB and the methoxylated hydroquinone. See the F1 legend and EMS198315-f001.jpg. / PMC7616408, Figure 1A and color key in the F1 legend, EMS198315-f001.jpg. / PMC7616408, Figure 1A, upper branch and legend on the illustrated redox states. | supports | For yeast the side chain has six units. The lower route places Coq6 and Coq3 before carboxyl loss and C1 oxygenation. The upper route places these enzymes after both C1 changes. Red question marks indicate unresolved steps on both routes. The two Coq6 arrows lead to products hydroxylated at C5. The orange yeast labels Yah1 and Arh1 sit beside those arrows. Neither arrow takes the methoxyphenol as substrate. The authors draw ring intermediates in reduced form and show a possible quinone counterpart above the unmethylated diol. The scheme does not measure a redox ratio or the state delivered to Coq5. |
| q6-order-coq4-rule | UniProtKB:O13525; #/comments/0/texts/0 and #/comments/1/reaction/evidences/0. See HAMAP MF_03111, Saccharomyces catalytic activity. / #/comments/2/cofactors/0 and its cited rule MF_03111, Features, From COQ4_HUMAN (Q9Y3A0). | supports | The function comment qualifies the carboxy-lyase assignment by similarity. The separate reaction field cites the family rule alone. The PubMed evidence on organization of the complex does not attach to that reaction field. The zinc annotation cites the same rule as the predicted decarboxylation. The template for the four zinc features in that rule is the human protein, at positions 163, 164, 167 and 179. Those are not coordinates in the yeast protein. |
| q6-order-coq6-rule | UniProtKB:P53318; #/comments/0/texts/0 and #/comments/1–2/reaction/evidences. See HAMAP MF_03193, Saccharomyces catalytic activities. | supports | The function comment describes electron transfer from NADPH through Arh1 and Yah1. The C5 reaction includes a yeast paper among its evidence. The C1 reaction carries only the family rule and specifies reduced ferredoxin. |
| q6-order-first-model | PMID:15792955; Figure 1, p. 20232 and last Discussion paragraph on p. 20237. | supports | This historical scheme assigns the acid decarboxylation to an unknown protein. The authors infer a structural role for Coq4 and leave its possible enzymatic activity and the subunit ratios unresolved. |
| q6-order-early-coq6 | PMID:15548532; Figure 1 and legend, p. 2677. Follow the lower branch with six isoprene units and the arrow after the methoxyphenol. | supports | The 2005 yeast scheme assigns Coq6 to hydroxylation after the methoxyphenol. The first ring hydroxylation and the preceding carboxyl loss are marked as unknown. The scheme is explicitly proposed. |
| q6-order-later-coq6 | PMID:22593570; Figure 1, path 1 and legend, p. 23573. Follow 4-HB through HHB to DDMQ6H2. | supports | The later yeast scheme places Coq6 with Arh1 and Yah1 on the initial C5 hydroxylation. Both arrows between the methoxylated acid and reduced DDMQ6 are labeled as unknown. The legend identifies intermediates drawn without detection in this study. |
| q6-order-proxy | PMID:15792955; pp. 20232–20234, methyltransferase assay, Figure 3A and first Results paragraph. | supports | The assay used a farnesyl analog of demethyl-Q with reducing agents and methyl-labeled AdoMet. The authors describe methylation of the quinol and monitored radiolabeled Q3 after extraction. This is a proxy for the final methylation, with three prenyl units. |
| q6-order-fraction | PMID:15792955; Figure 4A–B and pp. 20235–20236, Coq3 activity and protein fractionation. / Figures 4C and 5A–B, pp. 20235–20236. See also the calibration description on p. 20234. | supports | The main activity peak was in fraction 19. Coq3, Coq4 and Coq6 overlapped in the high-mass region. A second, smaller activity peak in fractions 26–27 contained Coq3. Coq4 and Coq6 did not share the full Coq3 distribution. DMQ6 was enriched in fractions containing Coq3. Fraction 19 gave the DMQ6 and Q6 fragments at m/z 167.2 and 197.0 respectively. The Q6 profile was broader. The authors quantified DMQ6 in Q6 equivalents. |
| q6-order-native | PMID:15792955; Figure 6A–C and adjacent Results, p. 20236. Wild type, coq3-null and cor1-null lanes. | supports | High-mass Coq4 was present in wild type and the cor1 deletion but absent in the coq3 deletion. High-mass Rip1 was lost in both deletions. Loss of the respiratory assembly alone did not reproduce the Coq4 pattern. |
| q6-order-avidin | PMID:15792955; Figure 7C, p. 20237, avidin bead lanes 5–6 versus inputs 1–4 and nonbound lanes 7–8. See Results on p. 20236. / Table I, p. 20233 and Figure 7A–C legend, p. 20237. | supports | Coq4 accompanied biotin-tagged Coq3 on avidin beads in lane 6. The untagged control in lane 5 lacked the corresponding band. The paper reports growth rescue by the fusion without showing the growth data. The mitochondrial localization panel used JM45 derivatives. The capture panel instead compared W303-1A with CC303 carrying pBT3-1. Table I places CC303 in W303-1B with disrupted COQ3. The tagged and untagged capture samples therefore differ in background as well. |
| q6-order-tag | PMID:15792955; Figure 7A–B, p. 20237. Cytochrome c1 control in A and native gel in B. | supports | Biotin-tagged Coq3 was detectable with purified mitochondria in the single-copy and multicopy JM45 comparisons. Its native migration resembled that of untagged Coq3. These panels alone do not determine membrane orientation. |
| q6-order-deletions | PMID:15548532; Table I, p. 2677 and Figure 2 legend, p. 2678, W303 strains and lane key. / Figure 2, p. 2678, mitochondrial immunoblots and accompanying Results. Compare W, the numbered lanes and A and C. | supports | W denotes W303-1A. Lanes 1–8 identify the corresponding coq disruptions. The table assigns CC303 (coq3) and the coq7 disruption to W303-1B backgrounds, despite the W303-1A prefix on the coq7 strain name. The series is not a single matched background. Coq3, Coq4 and Coq6 decreased to different extents across the deletion series. Coq1 and Coq5 persisted in the other deletions. The atp2 and cor1 respiratory controls retained the three sensitive proteins. Cytochrome c was present across the panel. |
| q6-order-coq8 | PMID:15548532; Figure 2, p. 2678, W and lane 8. Coq3, Coq4 and Coq6 rows. | supports | Coq3 remained detectable in the coq8 deletion. Coq4 and Coq6 signals were weaker than in W. These observations refer to total material in the mitochondrial preparation, without resolving native assemblies. |
| q6-order-coq8-mass | PMID:18801050; Figure 3c and legend, p. 1271, and Discussion, p. 1272. The upper four Coq3-cMyc rows distinguish strain and supplement. | supports | In the W303 coq8 deletion, tagged Coq3 was visible at lower mass. Added Q6 did not restore its high-mass signal. The wild-type and BS12-1B comparison used different strain backgrounds. |
| q6-order-preparations | PMID:24406904; PMC3959571.1, Introduction, paragraph citing references 17, 20 and 21 on protein recovery. | supports | The authors distinguish earlier losses of Coq3 from later recovery of the protein in preparations made with protease and phosphatase inhibitors. This discussion concerns abundance. It does not assert recovery of catalytic activity or assembly. |
| q6-order-coq4-loss | PMID:15548532; Figure 2, p. 2678, lane 4 versus W and the respiratory controls. | supports | The coq4 disruption retained detectable Coq3. Its Coq6 signal was much weaker than in W. This comparison concerns the disruption rather than a substitution in Coq4. |
| q6-order-coq7-allele | PMID:16624818; PMC3066048, Figure 5 mitochondrial immunoblots and Results on steady-state levels. Compare the matched loading pairs for JM43, Δ, E194K and WtCoq7. | supports | The Coq3 and Coq4 signals were weak in the deletion and stronger in E194K. The Coq6 signal fell in both mutants. The parent and the wild-type integrant retained strong bands. The authors report little effect on Coq1, Coq5 or the respiratory controls. |
| q6-order-coq7-response | PMID:16624818; PMC3066048, Figure 6, last four lanes and Results on exogenous Q6. See footnote 3 for the definition of Q. | supports | Adding ubiquinone-6 to the JM43 coq7 deletion increased the mitochondrial Coq3 and Coq4 bands while Coq7 remained absent. The E194K pair did not show a comparable recovery of mutant Coq7. The panel does not assay Coq6. |
| q6-order-coq7-mass | PMID:16624818; PMC3066048, Figure 8A–D and Results on two-dimensional native gels. | supports | High-mass Coq3 was present in JM43 and E194K, lost in the deletion and detectable again with exogenous Q6. High-mass Rip1 was detectable in both deletion preparations. These experiments distinguish distribution from the abundance readout in Figure 6. |
| q6-order-coq7-loss | PMID:15548532; Figure 2, p. 2678, W and lane 7. Coq3, Coq4 and Coq6 rows. | supports | All three signals were lower in mitochondria from the coq7 deletion than in W. This comparison did not include an E194K integrant. |
| q6-order-coq5-loss | PMID:15548532; Figure 2, p. 2678, W and lane 5, and the corresponding Results and Discussion on p. 2680. | supports | The coq5 deletion gave particularly weak Coq3 and Coq4 signals. The authors distinguish these mitochondrial observations from results for point mutants retaining Coq5 protein. |
| q6-order-coq3-recovery | PMID:22593570; pp. 23572–23575, immunoblot methods, Results on mitochondrial abundance and Figure 3A, Coq3 and Coq1 rows. | supports | The W303 mitochondrial blots retained Coq3 in the coq5 and coq6 deletions both with and without extra Coq8. The authors discuss earlier results with protease and phosphatase inhibitors. This experiment did not compare the inhibitors side by side. |
| q6-order-coq8-mitochondria | PMID:22593570; Figure 3A and legend, p. 23575. Compare the Coq4, Coq7 and Coq9 rows against Coq1. / Results on Coq6 immunoreactivity, p. 23574 and Figure 3B, p. 23575, minus and plus p4HN4 pairs. | supports | Mitochondria from W303 coq5 and coq6 deletions showed stronger Coq4, Coq7 and Coq9 signals with extra Coq8. Without extra Coq8, the coq6 deletion retained a weak Coq4 band. Coq1 served as a loading control. Coq6 increased in the coq3, coq4 and coq7 deletions with extra Coq8 but remained below wild type. The authors used isolated mitochondria because the antibody also recognized unrelated proteins in whole-cell extracts. |
| q6-order-supplement | PMID:24406904; PMC3959571.1, Results on exogenous Q6, Figure 7 and Discussion of mutants without a response. / PMC3959571.1, Results on Figure 7, paragraph on the coq6 null mutant. | supports | Added Q6 increased Coq4 in coq3, coq6 and coq7 deletions, and Coq9 in those three and the coq4 deletion. The coq1, coq2, coq5 and coq8 deletions showed no clear change in the Coq4, Coq7 and Coq9 indicators. Wild-type mitochondrial protein levels showed little change. The authors report the clearest increases for Coq4, Coq7 and Coq9 after Q6 addition in yeast lacking Coq6. Figure 7 measured cell extracts against a solvent control, without fractionating mitochondria. |
| q6-order-coq8-extracts | PMID:22593570; Table 1 on p. 23573, Table 2 and Figure 2A–B on p. 23574, Results on steady-state levels. / Figure 2A–B, p. 23574, Coq9 rows, and Results immediately below Table 2. | supports | Whole-cell lysates were compared with and without multicopy COQ8 on p4HN4. Extra Coq8 increased Coq4 in coq3 and coq7 cells and Coq7 in coq3 and coq4 cells. The coq9 deletion did not show these recoveries. The legend uses W303-1B as control despite a W303-1A entry in Table 1. Extra Coq8 increased Coq9 in coq3, coq4, coq5 and coq7 deletions. It did not increase Coq9 in the coq1 and coq2 deletions. Panel B omits a Coq4 row. |
| q6-order-coq8-variant | PMID:22593570; Figure 4, p. 23575, whole-cell lysates, Coq7 and Coq9 rows and accompanying Results. | supports | In coq6 cells, wild-type Coq8 restored Coq7 and Coq9. In coq7 cells it restored Coq9. The G130D comparison lacked these effects. The mutant accumulated less than overexpressed wild type, so the panel alone cannot assign a direct phosphorylation target. |
| q6-order-coq3-loss | PMID:15548532; Figure 2, p. 2678, Coq4 and Coq6 rows in W and lanes 3, A and C. | supports | In mitochondria from the coq3 disruption, both the Coq4 and Coq6 signals were lower than in W and the two respiratory controls. These denaturing blots measure abundance in the preparation separately from native complex size. |
| q6-order-coq6-loss | PMID:15548532; Figure 2, p. 2678, W and lane 6. Coq4, Coq5 and cytochrome c rows. | supports | Coq4 remained detectable at lower intensity in the coq6 deletion. Coq5 and cytochrome c remained prominent. The blot does not determine why Coq4 abundance changed. |
| q6-order-controls | PMID:24406904; PMC3959571.1, Results on Figure 7. Atp2, Mdh1 and Rip1 controls. / PMC3959571.1, Figure 7 legend and Results on exogenous Q6. | supports | Supplementation increased three other mitochondrial protein signals in the deletion strains. The authors consider a general protective effect. Direct association of Q6 with a particular Coq protein was not measured by these blots. The paired conditions compared added Q6 with its solvent. The blots used cell extracts and total protein staining. They did not measure mitochondrial import of the supplement, its redox state inside cells or binding to a Coq protein. |
| q6-order-coq1-response | PMID:15548532; Results, p. 2679, Figure 5 on p. 2680, lanes W, Δ and Q6, and Discussion on p. 2681. | supports | Adding Q6 to a W303-1A coq1 deletion increased the Coq3 signal. The authors describe little effect on Coq4 or Coq6 in this background. |
| q6-order-decarboxylation | RHEA:44769; Rhea 142, 44768 directionalReaction 44769. See status, equation, substrates 44768_L and products 44768_R. | supports | The approved forward equation is 4-hydroxy-3-methoxy-5-(all-trans-hexaprenyl)benzoate + H(+) =&gt; 2-methoxy-6-(all-trans-hexaprenyl)phenol + CO2. |
| q6-order-nadph | RHEA:44773; Rhea 142, 44772 directionalReaction 44773. See status, equation, substrates 44772_L and products 44772_R. | supports | The approved forward equation is 2-methoxy-6-(all-trans-hexaprenyl)phenol + NADPH + O2 + H(+) =&gt; 2-methoxy-6-(all-trans-hexaprenyl)benzene-1,4-diol + NADP(+) + H2O. |
| q6-order-ferredoxin | RHEA:81280; Rhea release 142, 81279 directionalReaction 81280, substrates 81279_L, contains2 Participant_81279_compound_10001, compound Compound_10001, accession and name. See also Compound_10001_rp1, formula and charge. / Rhea release 142, 81279 directionalReaction 81280, products 81279_R, contains2 Participant_81279_compound_10000, compound Compound_10000, accession and name. See also Compound_10000_rp1, formula and charge. | supports | The substrates of 81280 include reduced [2Fe-2S]-[ferredoxin] (GENERIC:10001) with coefficient 2. The reactive center has formula Fe2S2 and charge +1. The generic component represents the whole ferredoxin without specifying a yeast protein. The products of 81280 include oxidized [2Fe-2S]-[ferredoxin] (GENERIC:10000) with coefficient 2. The reactive center has formula Fe2S2 and charge +2. The generic component represents the whole ferredoxin without specifying a yeast protein. |
| q6-order-phenol | RHEA:81280; Rhea release 142, 81279 directionalReaction 81280, substrates 81279_L, contains1 Participant_81279_compound_10996, compound Compound_10996, accession and name. / Rhea release 142, 81279 directionalReaction 81280, substrates 81279_L, contains1 Participant_81279_compound_1198, compound Compound_1198, accession and name. / Rhea release 142, 81279 directionalReaction 81280, substrates 81279_L, contains2 Participant_81279_compound_3249, compound Compound_3249, accession and name. | supports | The substrates of 81280 include 2-methoxy-6-(all-trans-hexaprenyl)phenol (CHEBI:1109) with coefficient 1. The substrates of 81280 include O2 (CHEBI:15379) with coefficient 1. The substrates of 81280 include H(+) (CHEBI:15378) with coefficient 2. |
| q6-order-diol | RHEA:81280; Rhea release 142, 81279 directionalReaction 81280, products 81279_R, contains1 Participant_81279_compound_6403, compound Compound_6403, accession and name. / Rhea release 142, 81279 directionalReaction 81280, products 81279_R, contains1 Participant_81279_compound_1283, compound Compound_1283, accession and name. | supports | The products of 81280 include 2-methoxy-6-(all-trans-hexaprenyl)benzene-1,4-diol (CHEBI:61472) with coefficient 1. The products of 81280 include H2O (CHEBI:15377) with coefficient 1. |
| q6-order-lyase | https://hamap.expasy.org/rule/MF_03111; HAMAP MF_03111, catalytic activity for Saccharomyces, followed by the feature template. | supports | The rule places Coq4 on Rhea 44768 with the six-unit acid, a proton, phenol and carbon dioxide. The zinc annotations refer to the human template. This is the source of the yeast prediction. |
| q6-order-hydroxylase | https://hamap.expasy.org/rule/MF_03193; HAMAP MF_03193, Saccharomyces catalytic activities, Rhea 20361 and 81279. | supports | The two hydroxylations differ in both substrate and position. The phenol reaction uses two reduced ferredoxins. The rule does not demonstrate yeast Coq6 activity at C1. |
| q6-order-sgd | https://pathway.yeastgenome.org/YEAST/NEW-IMAGE?detail-level=1&amp;object=PWY3O-19&amp;type=PATHWAY; YeastCyc PWY3O-19, About This Pathway, discussion of Ozeir et al. and the C1 step. | supports | The pathway authors distinguish support for Coq6 at C5 from uncertainty at C1. A ring without its C5 substituent in a mutant cannot establish release of a methoxylated phenol along the wild-type route. |
| q6-order-pathways | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9c5b/7616408/b32cbd596c3c/EMS198315-f001.jpg; PMC7616408, Figure 1A, routes above and below the six-unit precursor in yeast. | supports | The two schemes differ in the placement of Coq6 and Coq3 relative to the C1 transformations. The yeast reductase and ferredoxin labels sit beside the C5 arrows. Both orders retain question marks. |
| q6-order-abstract-15792955 | https://europepmc.org/article/MED/15792955; Europe PMC, MED 15792955, indexed abstract of the yeast complex study. | supports | The indexed abstract describes coelution, co-precipitation and DMQ6 enrichment. The complete paper separates those measurements from turnover of a three-unit analog. |
| q6-order-abstract-15548532 | https://europepmc.org/article/MED/15548532; Europe PMC, MED 15548532, indexed abstract of the yeast complex study. | supports | The indexed abstract identifies Coq3, Coq4 and Coq6 as sensitive to the deletion panel. The individual lanes and strain assignments were checked in the original article. |
| q6-order-panel-5 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1376/3066048/a89b730c9201/nihms276723f5.jpg; PMC3066048, Figure 5 and legend, JM43 and derivatives. | supports | Coq3 and Coq4 signals are stronger with E194K than in the deletion. Both mutants have weak Coq6. The controls allow comparison of mitochondrial protein levels. |
| q6-order-panel-6 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1376/3066048/87b6bc7e289a/nihms276723f6.jpg; PMC3066048, Figure 6 and legend, JM43 and derivatives. | supports | Q6 supplementation increased the Coq3 and Coq4 signals in the deletion. There is no Coq6 row in this panel. |
| q6-order-panel-8 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1376/3066048/6f689ca968b2/nihms276723f8.jpg; PMC3066048, Figure 8 and legend, JM43 and derivatives. | supports | Native gels show high-mass Coq3 in JM43, the E194K strain and the supplemented deletion. The deletion without Q6 lacks that high-mass signal. |
| q6-redox-yah1-phenols | PMID:20534343; HAL PDF p. 33, Figure 5A–C, paired chromatograms, structures and peak-area inset. Compare with the separate peaks in Figure 2 on p. 30. | supports | The authors distinguish the earlier aminophenol peak from the later hydroxyphenol. In Yah1-depleted cells 4-hydroxybenzoate favored accumulation of the latter. These profiles do not measure electron transfer or identify a catalyst by themselves. |
| q6-redox-monomer-fad | PMID:38141230; Publisher PDF, p. 9, first column, paragraph continuing the Coq6 characterization from p. 8. | supports | After removal of the MBP tag, Coq6 lacking residues 1–24 behaved as a 48 kDa monomer. The spectrum included maxima at 382 and 449 nm. The authors report 0.85 mole of FAD per mole of this protein. |
| q6-redox-yah1-iron-sulfur | PMID:38141230; Publisher PDF, p. 9, first column, two paragraphs describing recombinant Yah1 and the iron, sulfur and spectral measurements. | supports | Untagged Yah1 lacking residues 1–57 behaved as a 13 kDa monomer. The authors measured 1.7 ± 0.2 iron and 2.1 ± 0.2 sulfur atoms per chain. Its absorbance bands at 341, 414 and 457 nm were characteristic of an oxidized [2Fe-2S] center. |
| q6-redox-reduction-controls | PMID:38141230; Publisher PDF, p. 9, electron transfer section, both columns, and p. 10, Figure 7A, solid, dashed and dotted spectra. | supports | Coq6 showed no detectable flavin reduction with NADPH alone. The added human reductase gave its own spectral change but no subsequent loss of the Coq6 band around 450 nm. Separate reduction by dithionite established that the Coq6 flavin was redox active. |
| q6-redox-yah1-flavin-response | PMID:38141230; Publisher PDF, p. 9, second column, and p. 10, Figure 7B, arrow near 450 nm and time series in the legend. | supports | After addition of yeast Yah1 to the mixture of Coq6, NADPH and human reductase, absorbance around 450 nm fell in two phases. The authors assigned the change to reduction of Coq6-bound FAD. The experiment followed flavin reduction without a ring substrate. |
| q6-redox-yah1-oxidation | PMID:38141230; Publisher PDF, p. 9, second column, discussion of the isosbestic point, and p. 10, Figure 7C, data and fit. | supports | Mixing pre-reduced yeast Yah1 with oxidized yeast Coq6 gave a fast rise and a slower increase in absorbance at 508 nm. At this wavelength the FAD redox transition does not change absorbance. The signal therefore follows reoxidation of the Yah1 cluster in the two-protein assay. |
| q6-redox-two-electron-scheme | PMID:38141230; Publisher PDF, p. 9, second column, interpretation of Figure 7B–C, and p. 10, Figure 7D. | supports | The authors assign electron transfer from the reduced [2Fe-2S] center of Yah1 to Coq6-bound FAD. The scheme depicts two one-electron transfers per flavin reduction. Neither trace counts transfers per hydroxylated ring. |
| q6-redox-reductase-substitution | PMID:38141230; Publisher PDF, p. 9, first column before the electron transfer section, and p. 10, Figure 7 legend and Strains and Plasmids. | supports | The authors used human adrenodoxin reductase in place of yeast Arh1. The yeast partners were Coq6 lacking residues 1–24 and Yah1 lacking residues 1–57. The generic labels in panel D do not identify a measured reaction of the yeast reductase. |
| q6-redox-yah1-function | UniProtKB:Q12184; #/comments/0/texts/0 | supports | The function annotation describes a requirement for Yah1 in coenzyme Q production. It treats delivery to Coq6 as possible and cites PMID 20534343 and 21944752 for this role. |
| q6-redox-yah1-gene | Entrez:855824; Entrezgene_track-info/Gene-track, Entrezgene_source/BioSource, Entrezgene_gene/Gene-ref and Gene-commentary accession, version and Swiss-Prot links. | supports | Live Gene 855824 identifies YAH1 (YPL252C) in S. cerevisiae S288C and SGD:S000006173. Its transcript NM_001184066.1 encodes NP_015071.1. The Swiss-Prot links include Q12184. |
| q6-redox-yah1-identity | UniProtKB:Q12184; #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/19, #/uniProtKBCrossReferences/22, #/uniProtKBCrossReferences/4, #/secondaryAccessions | supports | The reviewed 172-residue entry Q12184 for YAH1 (YPL252C) in S. cerevisiae S288C links GeneID 855824, SGD:S000006173 and NP_015071.1 with NM_001184066.1. The other Swiss-Prot accessions in the Gene record are secondary accessions of Q12184. |
| q6-redox-arh1-gene | Entrez:851982; Entrezgene_track-info/Gene-track, Entrezgene_source/BioSource, Entrezgene_gene/Gene-ref and Gene-commentary accession, version and Swiss-Prot links. | supports | Live Gene 851982 identifies ARH1 (YDR376W) in S. cerevisiae S288C and SGD:S000002784. Its transcript NM_001180684.3 encodes NP_010664.3. The Swiss-Prot links include P48360. |
| q6-redox-arh1-identity | UniProtKB:P48360; #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/17, #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/6, #/secondaryAccessions | supports | The reviewed 493-residue entry P48360 for ARH1 (YDR376W) in S. cerevisiae S288C links GeneID 851982, SGD:S000002784 and NP_010664.3 with NM_001180684.3. The other Swiss-Prot accessions in the Gene record are secondary accessions of P48360. |
| q6-redox-yah1-targeting | PMID:10375636; Europe PMC MED, resultList.result[0].abstractText, ORF identification and targeting result. | supports | The authors identify YAH1 with YPL252C and report targeting of its product to the mitochondrial matrix. The abstract does not specify the preparation used to establish targeting. |
| q6-redox-yah1-location | UniProtKB:Q12184; #/comments/3/subcellularLocations/0/location | supports | The reviewed location is mitochondrial matrix (SL-0170). The experimental references are PMID 10375636 and 10655482. |
| q6-redox-arh1-fractionation | PMID:9727014; Europe PMC MED, resultList.result[0].abstractText, subcellular fractionation and electron acceptor in the reductase assay. | supports | Fractionation places Arh1 at the yeast mitochondrial inner membrane. The reported reduction experiment used bovine adrenodoxin. It cannot establish electron transfer to yeast Yah1. |
| q6-redox-arh1-location | UniProtKB:P48360; #/comments/4/subcellularLocations/0/location, #/comments/4/subcellularLocations/0/topology | supports | Arh1 maps to the mitochondrial inner membrane (SL-0168) with three experimental citations including PMID 9727014. The peripheral topology annotation has ECO:0000305. |
| q6-redox-yah1-complementation | PMID:20534343; HAL PDF p. 7, Results on mitochondrial ferredoxin, and p. 30, Figure 2A–B. Compare the vector and YAH1 traces in panel B. | supports | Repression of YAH1 strongly lowered Q6 and DMQ6. The cells remained viable. A YAH1 plasmid restored the Q6 signal and removed the extra peak near 610 seconds. Panel A used unequal amounts of cells. Panel B compares equivalent amounts. |
| q6-redox-arh1-depletion | PMID:20534343; HAL PDF p. 8, Results on Gal-ARH1, and p. 30, Figure 2C–D with the legend on p. 26. Compare Por1, Arh1 and Yah1 bands and the Q6 peak. | supports | Arh1 became undetectable, while the Yah1 signal fell only slightly and the porin control remained visible. The Gal-ARH1 and Gal-YAH1 mitochondrial extracts both showed little Q6 and an additional electroactive peak relative to wild type. |
| q6-redox-gal-strains | PMID:20534343; HAL PDF p. 42, Table S1, W303, Gal-YAH1 and Gal-ARH1 rows. See also the Figure 2 legend on PDF p. 26. | supports | Both conditional strains used for the depletion comparisons have a W303 background. Figure 2 separates the whole-cell lipid measurements in A and B from mitochondrial immunostaining and lipid measurements in C and D. |
| q6-redox-arh1-function | UniProtKB:P48360; #/comments/0/texts/0 | supports | The function annotation describes electron donation from NADPH to adrenodoxin. It identifies a requirement for Arh1 in coenzyme Q synthesis and suggests a contribution to the Coq6 reaction. |
| q6-redox-early-yah1-model | PMID:20534343; HAL PDF pp. 17–18 and 28, Discussion and legend, and p. 35, Figure 7, paths 3 and 4. | supports | The scheme places the Yah1 and Arh1 requirement at the first ring hydroxylation in path 3, with the oxygenase unidentified. Path 4 places Coq6 at a different position. These are historical proposals. |
| q6-redox-mbp-comparison | PMID:26808124; Results, Purification and Characterization of Coq6p, Fig. 1A–B and the reported HPLC comparison with a commercial standard in Fig. S2. | supports | The separated tetrameric N-terminal MBP fusion contained FAD by HPLC coelution. The reported spectra had bands at 370 and 446 nm. The authors estimated 85% occupancy per monomer in this fraction. Tag removal caused aggregation. |
| q6-redox-coq6-flavin-annotation | UniProtKB:P53318; #/comments/5 | supports | The cofactor annotation for FAD (CHEBI:57692) cites HAMAP-Rule MF_03193 (ECO:0000255), PubMed 26808124 (ECO:0000269). |
| q6-redox-yah1-cluster | UniProtKB:Q12184; #/comments/1/cofactors/0, #/comments/1/note/texts/0 | supports | The reviewed entry identifies CHEBI:190135 as the Yah1 cofactor. The annotation specifies one cluster and gives PMID 25358379 for that count. |
| q6-redox-cluster-child | CHEBI:190135; #/entries/CHEBI:190135 | supports | ChEBI 255 lists [2Fe-2S] cluster as a related synonym of di-mu-sulfido-diiron and places it under the Fe2S2 iron-sulfur cluster class CHEBI:49601. The class alone does not specify the redox state in each assay. |
| q6-redox-arh1-fad-rule | UniProtKB:P48360; #/comments/2/cofactors/0 | supports | Arh1 carries an FAD annotation for CHEBI:57692 by similarity to P08165 (ECO:0000250). This entry gives no direct cofactor measurement for yeast Arh1. |
| q6-redox-transfer-definition | GO:0009055; #/entries/GO:0009055 | supports | GO defines electron transfer activity as directed electron movement between molecular entities. Here the endpoints are a ferredoxin center and an enzyme-bound flavin. |
| q6-redox-c5-phenol | PMID:21944752; Figure 2A–B, HPLC–electrochemical detection of yeast lipid extracts, and Table S1, EUROSCARF coq6 deletion. The 4-hydroxybenzoate treatments are shown separately from p-aminobenzoate. | supports | With 4-hydroxybenzoate, 3-hexaprenyl-4-hydroxyphenol accumulated in the coq6 deletion overexpressing Coq8 and in cells expressing inactive Coq6 G386A/N388D. This intermediate has a C1 hydroxyl and lacks the C5 hydroxyl. |
| q6-redox-c5-bypass | PMID:21944752; Figure 3A, HPLC of coq6 deletion cells overexpressing Coq8, and Figure 3B, lactate/glycerol growth of the indicated transformants. | supports | Vanillate restored Q6 accumulation in the Coq8-overexpressing deletion. Vanillate and 3,4-dihydroxybenzoate supported respiratory growth in the Coq8-overexpressing and inactive-Coq6 backgrounds. |
| q6-redox-coq6-abundance | PMID:21944752; Figure 4A, Gal-YAH1 COQ6-3HA immunoblot with Anc2 control, and Figure 4C–D, respiratory growth and electron acceptor assays. | supports | Yah1 depletion preserved the Coq6-3HA signal. Human Fdx2 restored part of the succinate-dependent DPIP reduction. Substantial restoration of succinate-to-cytochrome-c activity in the Fdx2 preparation depended on vanillate supplementation. |
| q6-redox-c5-annotation | UniProtKB:P53318; #/comments/1/reaction | supports | P53318 carries the activity annotation RHEA:20361. The record cites HAMAP-Rule MF_03193 (ECO:0000255), PubMed 21944752 (ECO:0000269). 4-hydroxy-3-(all-trans-hexaprenyl)benzoate + 2 reduced [2Fe-2S]-[ferredoxin] + O2 + 2 H(+) = 3,4-dihydroxy-5-(all-trans-hexaprenyl)benzoate + 2 oxidized [2Fe-2S]-[ferredoxin] + H2O. |
| q6-redox-cluster-parent | https://www.ebi.ac.uk/chebi/searchId.do?chebiId=CHEBI:49601; ChEBI 255, #/entries/CHEBI:49601, rdfs:label and IAO:0000115. | supports | The broader class specifies two iron and two sulfur atoms. The more specific child CHEBI:190135 matches the reviewed Yah1 cofactor cross-reference. |
| q6-redox-med | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A38141230+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1; Europe PMC MED 38141230, #/resultList/result/0/abstractText. | supports | The abstract distinguishes the in vitro chain containing AdxR, Yah1 and Coq6 from the in vivo requirements for Yah1 and Arh1. The Results identify the reductase used for the in vitro spectrum as human. |
| q6-pos5-identity | UniProtKB:Q06892; #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/17 and /20, #/comments/1/reaction and #/comments/1/physiologicalReactions/0. | supports | The S288C entry maps POS5 (YPL188W) to GeneID 855913 and SGD S000006109. It assigns the NADH kinase reaction RHEA:12260 and selects RHEA:12261 for its physiological direction. The reference entry does not identify the assayed allele. |
| q6-pos5-sequence | UniProtKB:Q06892; #/sequence/value, residue 180, and #/features/3, Sequence conflict. | context_only | Residue 180 of the 414-residue reference sequence is serine. The reviewed entry records leucine at that position in CAA59017. |
| q6-pos5-clone | PMID:12727869; Materials and methods, pp. 2021–2022, plasmid construction, DNA sequencing and recombinant protein purification. Figure 4A, lane 7. | supports | The bacterial expression construct pCO100 spans the yeast POS5 coding region. The authors refolded the protein and estimated partial proteolysis in 10–20% of the preparation. They report an S180L change on sequencing POS5 and complementation by that allele without assigning a separate sequence to each preparation. |
| q6-pos5-test | PMID:12727869; Results on NADH kinase specificity, p. 2017, and Figure 4A–B, p. 2019. | supports | With ATP as phosphate donor, recombinant yeast Pos5 gave about 50 times as much kinase activity with NADH as with NAD⁺. The chicken liver control preferred NAD⁺. The ratio describes this preparation and comparison. |
| q6-pos5-readout | PMID:12727869; Materials and methods, p. 2022, two stages of the NAD⁺ and NADH kinase assays. | supports | The first stage paired ATP with either NADH or NAD⁺. After separate treatments, a cycling assay followed MTT reduction at 570 nm against NADPH and NADP⁺ standards. This readout estimates phosphorylated nicotinamide nucleotides. It does not measure ADP or proton release. |
| q6-pos5-loss | PMID:12727869; Results on the three yeast kinase homologs, p. 2017, and Figure 4C, p. 2019. | supports | Mitochondrial extracts from the pos5 deletion showed a large loss of NADH kinase activity with little change in NAD⁺ kinase activity. Deleting UTR1 or YEL041W had little effect on either activity. |
| q6-pos5-fusion | PMID:12727869; Results, pp. 2016–2017, Figure 2A–C and plasmid construction on pp. 2021–2022. | supports | Plasmid pCO101 expressed a C-terminal Pos5–GFP fusion from the POS5 promoter. It complemented the hyperoxia and glycerol growth defects of the pos5 deletion strain CO205. The authors used BY4741 for localization. |
| q6-pos5-matrix | PMID:12727869; Results on Pos5 localization, pp. 2016–2017, Figure 2B–C and legend. | supports | In BY4741 the fusion gave a mitochondrial signal. On subfractionation it followed Mas2 in the matrix and separated from the intermembrane space marker cytochrome b2. |
| q6-pos5-binding | PMID:21730068; Abstract, NADH complex and comparison of Pos5 with the Arg293His variant. | context_only | The study reports yeast Pos5 bound to NADH at 2.0 Å resolution. Substitution of His for Arg293 lowered the reported NADH to NAD⁺ kinase activity ratio from 8.6 to 2.1. These values come from a separate study. |
| q6-pos5-cif | DOI:10.2210/pdb3afo/pdb; 3AFO mmCIF, _entity_poly.pdbx_seq_one_letter_code_can, _struct_ref_seq alignments 1–2 and _atom_site author chains A and B, residues 180 and 1001. | context_only | The 388-residue polymer matches Q06892 residues 27–414. Both author chains model Ser180 and the reduced dinucleotide NAI. These coordinates identify an NADH complex and leave the kinetics of the earlier Pos5 preparation separate. |
| q6-pos5-equation | RHEA:12261; Rhea 142 RDF, master 12260, directional reaction 12261, substrates 12260_L and products 12260_R. Follow contains1, compound and accession. | supports | The forward equation assigns one each of NADH(2−) and ATP(4−) to the left and one each of ADP(3−), NADPH(4−) and H⁺ to the right. Rhea marks this direction as chemically balanced. |
| q6-pos5-biogenesis | PMID:20889970; Abstract, comparison of the two acceptor proteins and isolated wild-type and pos5 deletion mitochondria. | supports | The study distinguishes [2Fe-2S] ferredoxin from [4Fe-4S] aconitase. Mitochondria lacking Pos5 were inefficient at incorporating new clusters into imported ferredoxin and endogenous aconitase. |
| q6-pos5-apo | DOI:10.1074/jbc.M110.178947; Experimental Procedures, preparation of ferredoxin precursor, import and cluster labeling. Results on imported apoferredoxin preceding Figure 3. | supports | The authors expressed the yeast Yah1 precursor with a C-terminal His₆ tag in bacteria and supplied denatured apoprotein to isolated yeast mitochondria. They distinguished import of the precursor from subsequent incorporation of labeled sulfur into its cluster. |
| q6-pos5-chase | DOI:10.1074/jbc.M110.178947; Results, two-stage experiment with imported ferredoxin, Figure 3B, lanes 2 and 4. | supports | After import of the Yah1 precursor, adding NADH during the sulfur-labeling stage enhanced the signal on Yah1. The investigators also followed endogenous aconitase. This comparison separates the NADH response from the initial import step. |
| q6-pos5-reporter | DOI:10.1074/jbc.M110.178947; Results, cluster biogenesis in imported ferredoxin, Figure 6B, lanes 1–2 and 3–4. | supports | In the combined import and assembly assay, mitochondria from low-oxygen cultures lacking POS5 showed very little sulfur-35 labeling of imported Yah1 compared with wild type, with or without added iron. The experiment does not independently quantify import in the two strains. |
| q6-pos5-model | DOI:10.1074/jbc.M110.178947; Discussion of Arh1 and Yah1 and the hypothesis accompanying Figure 9, right panel. | context_only | The authors propose that NADPH made by Pos5 supports a reductase involved in iron use for cluster synthesis. They discuss Arh1 and Yah1 as candidates, acknowledge NADH use by recombinant Arh1 and leave the recipient of reducing equivalents unresolved. |
| q6-pos5-assembly | GO:0044571; #/entries/GO:0044571, rdfs:label and IAO:0000115. | supports | The assembly term covers incorporation of two iron and two sulfur atoms into a cluster. Its definition does not identify a scaffold or an acceptor protein. |
| q6-pos5-maturation | GO:0051604; #/entries/GO:0051604, IAO:0000115. Compare #/entries/GO:0106034, owl:deprecated and IAO:0100001. | supports | GO defines maturation in terms of attaining protein function. The obsolete term for maturation by transfer of a [2Fe-2S] cluster points to GO:0051604. The experimental scope here is cluster acquisition by imported Yah1. |
| q6-pos5-plot | DOI:10.1371/journal.pone.0346295.g004; Figure 4B–C, bar labels and left axes compared with the diamond symbols and right axes. | supports | Both panels show less Q6 in the pos5 deletion culture than in the wild-type culture. Panel B gives micrograms per OD₆₀₀ unit despite the per-cell wording of the legend. Panel C gives micrograms per 50 mL. The diamonds use the separate optical density axis. |
| q6-pos5-background | PMID:41926382; Table 1, BY4741 and MK1601. Figure 4 legend and Results on the S. cerevisiae strains. Compare the CoQ extraction and measurement methods. | supports | The reported Q6 level in the deletion is about one fifth of wild type. BY4741 carries MATa and met15Δ0, whereas MK1601 carries MATα, lys2Δ0 and pos5::kanMX4. The general assay description names Q6 as an internal standard without explaining its use for this analyte. |
| q6-pos5-boundary | PMID:41926382; Results on targeting and supplementation in S. pombe compared with Figure 4 on S. cerevisiae. | context_only | The targeting and precursor experiments follow Q10 in fission yeast. The budding yeast comparison measures Q6 abundance without tracing NADPH to a ring reaction. |
| q6-pos5-termnadh | RHEA:12261; Rhea 142 RDF, 12261, 12260_L, contains1 for Participant_12260_compound_1650, Compound_1650 and its accession. | supports | The substrate side assigns coefficient one to CHEBI:57945 (NADH(2-)). |
| q6-pos5-termatp | RHEA:12261; Rhea 142 RDF, 12261, 12260_L, contains1 for Participant_12260_compound_6372, Compound_6372 and its accession. | supports | The substrate side assigns coefficient one to CHEBI:30616 (ATP(4-)). |
| q6-pos5-termadp | RHEA:12261; Rhea 142 RDF, 12261, 12260_R, contains1 for Participant_12260_compound_2710, Compound_2710 and its accession. | supports | The product side assigns coefficient one to CHEBI:456216 (ADP(3-)). |
| q6-pos5-termnadph | RHEA:12261; Rhea 142 RDF, 12261, 12260_R, contains1 for Participant_12260_compound_3438, Compound_3438 and its accession. | supports | The product side assigns coefficient one to CHEBI:57783 (NADPH(4-)). |
| q6-pos5-termhydron | RHEA:12261; Rhea 142 RDF, 12261, 12260_R, contains1 for Participant_12260_compound_3249, Compound_3249 and its accession. | supports | The product side assigns coefficient one to CHEBI:15378 (hydron). |
| q6-pos5-coq4-tracer | DOI:10.1128/aac.01265-26; PMID 43226778. Publisher text for Figure 5, especially panel G, and the accompanying Results. The digest covers three selected browser passages about S. cerevisiae. | context_only | The authors report accumulation of newly labeled hexaprenylhydroxybenzoate in the untreated coq4 deletion strain. The whole-cell measurements distinguish this early intermediate from DMQ6 and Q6. They do not identify an immediate substrate or product of Coq4 at C1. |
| q6-pool-identity | PMID:6296069; Sippel et al., p. 1057, Yeast Strains and Media and footnote 1. Page 1058, Table I, 3,4-DHHB column and the compound identification in Studies in the Chemostat. | supports | The wild type was D273-10B. The authors identified the lipid isolated at 5% glucose as 3,4-dihydroxy-5-hexaprenylbenzoate. They reported absorbance maxima at 217 and 253 nm, a molecular ion at m/z 562 and a fragment at m/z 518 after loss of the carboxyl group. |
| q6-pool-series | PMID:6296069; Page 1058, Table I, columns for glucose, Q-6 and 3,4-DHHB. Figure 2 on p. 1059 identifies the three series. | supports | At 1, 2, 3, 4 and 5% glucose in the chemostat medium, the reported 3,4-DHHB contents were 0, 28, 50, 78 and 140 µg/g dry weight. The corresponding ubiquinone-6 contents were 180, 160, 140, 110 and 80 µg/g dry weight. |
| q6-pool-dmq | PMID:6296069; Page 1059, Figure 2, filled circles and squares. See the DMQ-6 comparison in Studies in the Chemostat on p. 1058. | supports | Demethoxyubiquinone-6 decreased alongside ubiquinone-6 as medium glucose increased. The authors report that the amount of demethoxyubiquinone-6 averaged 32 ± 5% of the ubiquinone-6 amount across glucose concentrations. The dispersion is a standard deviation. |
| q6-pool-model | PMID:6296069; Page 1059, Figure 3, structures on either side of the first O-methylation arrow. See also p. 1060, Discussion, first paragraph. | context_only | The proposed control point lies between 3,4-DHHB and 3-MHHB. The authors could not detect 3-MHHB in wild-type yeast, so they could not measure whether this methylated product decreased across the proposed control point. |
| q6-pool-addback | PMID:6296069; Page 1059, Table II, first three rows and legend. Read with Studies in Protoplasts, first paragraph. | supports | After six hours, the 1% and 10% glucose conditions gave ubiquinone-6 contents of 175 and 70 µg/g dry weight and 3,4-DHHB contents of 0 and 150 µg/g. With added cAMP in the 10% glucose condition, the corresponding values were 180 and 0 µg/g. |
| q6-pool-controls | PMID:6296069; Page 1059, Table II, rows for 10% glucose with cAMP, 5′-AMP or cGMP. Each supplement was tested at 1.2 mM. | supports | In protoplasts, the ubiquinone-6 and 3,4-DHHB values in µg/g dry weight were 180 and 0 with cAMP, 100 and 100 with 5′-AMP, and 80 and 140 with cGMP. |
| q6-pool-synthesis | PMID:6296069; Page 1059, Table II, cAMP row and final row with cycloheximide. See the adjacent leucine incorporation result. | supports | The reported ubiquinone-6 and 3,4-DHHB values with cAMP were unchanged with cycloheximide present. In the parallel measurement, cycloheximide suppressed protein synthesis by 98% as judged by labeled leucine incorporation. |
| q6-pool-fractions | PMID:6296069; Page 1060, Table III, mitochondria, cell-free system and cytosol plus mitochondria rows. The legend defines the normalization against mitochondrial Q-6 concentrations. | supports | With cAMP, mitochondria alone showed 0% reversal of repression, compared with 80% in the cell-free preparation and 80% with cytosol plus mitochondria. The percentages express recovery of the difference in ubiquinone-6 content between repressed and derepressed mitochondria. |
| q6-pool-heat | PMID:6296069; Page 1059, Figure 4 and legend, open and filled circles. See p. 1060, Results, paragraph below Table III. | supports | The cell-free response to cAMP was lost when the cytosolic fraction was heated before reconstitution. The readout was recovery of ubiquinone-6 content. The experiment did not identify the cytosolic factor. |
| q6-pool-names | PMID:19002377; PMC3070445.1, article/body, Figure 1 caption, first two sentences. | context_only | The pathway drawing distinguishes HHB, the product of prenylation of 4-hydroxybenzoate, from DHHB, the product with a second hydroxyl group on the ring. |
| q6-pool-citation | PMID:19002377; PMC3070445.1, article/body, Discussion, paragraph on control by hydroxylation of DMQ6, citation 46. See article/back, reference 46 and the names in Figure 1. | context_only | The Discussion identifies HHB as the metabolite that increased at higher glucose. Reference 46 points to Sippel et al. (1983). The later article attributes the glucose series to that earlier study. |
| q6-pool-growth | PMID:19002377; PMC3070445.1, article/body, Figure 3 caption and the associated Results comparing YPG and YPD. See the first four sentences of the Discussion paragraph on control by hydroxylation of DMQ6. | context_only | The authors followed ubiquinone-6 and demethoxyubiquinone-6 over time in CEN.PK2–1C. In YPD the Q6 to DMQ6 ratio fell from 4.4 to 2.0 over ten hours and rose to 5.0 by 24 hours. DMQ6 remained high in YPG at 24 and 48 hours. The figure reports replicate injections and samples from the same culture. |
| q6-check-abstract | PMID:7025893; PubMed XML, MedlineCitation/Article/Abstract. Compare the E3-24 labeling experiment with the separate X963-18C comparison. | context_only | The abstract describes isolation of 3,4-DHHB from E3-24. It attributes conversion of this intermediate into ubiquinone-6 after methionine restoration to a different strain, X963-18C. This report is held out of the graph pending examination of the published correction. |
| q6-check-correction | DOI:10.1021/bi00528a605; Crossref, message.title, author, DOI, volume, issue and page. Biochemistry 20 (25), p. 7328. | context_only | The correction names the article about 3,4-dihydroxy-5-hexaprenylbenzoic acid. The metadata identify the paper and page without giving the correction text. They do not establish which result or statement was affected. |
| q6-check-rescue-origin | PMID:18474229; PMC4345104, author manuscript, Methods P13 and P19–P20 and Results P26. | context_only | The deletion background was BY4741 COQ4::KanMX6. The authors compared the pYES2.1 vector with plasmids supplying yeast or human COQ4. Methods specify genomic DNA for the intronless yeast gene despite the collective use of cDNA in Results. |
| q6-check-rescue-growth | DOI:10.1016/j.bbrc.2008.04.172; PMC4345104, Figure 3A–B, deposited image nihms544874f3.jpg. Compare the empty vector, yeast COQ4, human COQ4 and BY4741. | context_only | Both complemented strains grew on glycerol plates. In liquid medium the human construct lagged behind the yeast construct. The vector control remained near the baseline. These comparisons concern whole-cell growth. |
| q6-check-rescue-lipids | DOI:10.1016/j.bbrc.2008.04.172; PMC4345104, Figure 3C, deposited image nihms544874f3.jpg. Black bars show Q6 and open bars show DMQ6. The caption specifies mitochondrial lipid extracts and HPLC with electrochemical detection. | context_only | The panel shows both quinones in the two complemented strains and no visible bars for the empty vector. For each compound the yeast construct lies below BY4741 and above the human construct. The plot does not measure conversion of a particular ring intermediate. |
| q6-check-rescue-extent | PMID:18474229; PMC4345104, Results P27 and Figure 3C caption, last two sentences. | context_only | The authors describe similar DMQ levels in complemented and wild-type cells. The legend reports means and standard deviations for at least three determinations. The negative result with human isoform 2 is reported without displayed data. |
| q6-coq9-seq | UniProtKB:Q05779 https://www.uniprot.org/uniprotkb/Q05779/entry; #/sequence/value and #/genes/0, one-based positions 185, 188 and 189. | supports | The 260-residue yeast reference protein has Asp185, Trp188 and Tyr189. The W188D and W188K substitutions change the same yeast position in different ways. The human Trp240 numbering belongs to another protein. |
| q6-coq9-stop | UniProtKB:P53318 https://rest.uniprot.org/uniprotkb/P53318.json; #/sequence/value and #/genes/0, one-based position 469 through the C terminus. | supports | The 479-residue yeast Coq6 sequence has methionine at position 469. A stop there would remove the last eleven residues. The reference sequence is used for numbering. |
| q6-coq9-trace | PMID:22593570 https://doi.org/10.1074/jbc.M112.360354; Figure 8A and Results, pp. 23577 and 23579. Compare the BY4742 coq9 deletion with vector or pFL44 expressing Coq8. | supports | With extra Coq8 and 4-hydroxybenzoate the authors assigned closely eluting peaks to DMQ6 and oxidized 3-hexaprenyl-4-hydroxyphenol (4-HP). The vector trace lacks comparable peaks. The pABA trace includes separate nitrogen-containing products. |
| q6-coq9-early | PMID:22593570 https://doi.org/10.1074/jbc.M112.360354; Figure 8B and D and Results, pp. 23577 and 23579. Compare the two labeled ring sources and the coq6 reference with p4HN4. | supports | In coq9 cells with extra Coq8, ring-labeled 4-hydroxybenzoate gave a 525.4 to 129.0 signal at 2.66 min matching the coq6 comparison for 4-HP. The peak near 2.86 min with labeled pABA is separate. The assigned 4-HP ring has a C1 oxygen and lacks the C5 methoxy group. |
| q6-coq9-late | PMID:22593570 https://doi.org/10.1074/jbc.M112.360354; Figure 8C and E, p. 23579. Compare the coq9 and coq7 deletion traces with extra Coq8. | supports | The 567.6 to 173.0 transition at 4.86 min identifies ring-labeled DMQ6 from 4-hydroxybenzoate in both backgrounds. The imino compound from pABA gives a different transition. Detection of both 4-HP and DMQ6 in the coq9 comparison does not establish conversion of one into the other. |
| q6-coq9-bypass | PMID:22593570 https://doi.org/10.1074/jbc.M112.360354; Results on the coq9 deletion, p. 23577, and Discussion following Figure 8, p. 23579. | supports | With extra Coq8 in coq9 cells the authors report that vanillic acid increased DMQ6 accumulation without detectable Q6. They also describe poor recovery of several Coq proteins. The result leaves open both loss of enzyme activity and disruption of the assembly. |
| q6-coq9-single | PMID:26260787 https://europepmc.org/article/MED/26260787; Figure 4A, C and E, pp. 24145–24146. Inspect the traces and growth panel for supplied 4-hydroxybenzoate. | supports | Coq6 M469X lacks the final eleven residues. In cells lacking endogenous Coq6 and retaining Coq9, this construct supported respiratory growth and a Q6 peak with 4-hydroxybenzoate. The response to pABA differed. |
| q6-coq9-double | PMID:26260787 https://europepmc.org/article/MED/26260787; Figure 5A, p. 24147, and Results on p. 24146. Compare the two solid traces with 4-hydroxybenzoate. | supports | In the coq6 coq9 double deletion with extra Coq8, full-length yeast Coq6 gave both 4-HP6 and DMQ6. With Coq6 M469X, 4-HP6 remained detectable and DMQ6 fell below detection. The chromatograms represent four independent experiments. |
| q6-coq9-blot | PMID:26260787 https://europepmc.org/article/MED/26260787; Figure 5B and legend, p. 24147. Compare lanes 1–2 with lanes 3–4 and the Anc2 and Por1 controls. | supports | Both full-length and truncated Coq6 were detected in mitochondria. The authors describe comparable amounts with and without Coq9. The double deletion also carried pCOQ8. The product difference cannot be attributed to complete loss of the truncated protein. |
| q6-coq9-genetics | PMID:25339443 https://pmc.ncbi.nlm.nih.gov/articles/PMC4226113/; Figure 5B and Results on yeast genetic complementation. | supports | Wild-type yeast Coq9 and S59A restored respiratory growth in the deletion background. The authors scored W188D as intermediate and W188K as severely impaired. Growth alone cannot identify the affected reaction. |
| q6-coq9-ratio | PMID:25339443 https://pmc.ncbi.nlm.nih.gov/articles/PMC4226113/; Figure 6G and accompanying Results. Approximate values read from the bars for respiring yeast. | supports | DMQ6 divided by the sum of DMQ6 and Q6 was about 0.14 with wild-type yeast Coq9 and 0.46, 0.39 and 0.39 with D185K, W188D and Y189K, respectively. Neither lipid was detected with empty vector. That control has no defined ratio. |
| q6-coq9-human | PMID:25339443 https://pmc.ncbi.nlm.nih.gov/articles/PMC4226113/; Figure 6B–G, co-purification, thermal stability and lipid measurements. | context_only | The binding and thermal stability experiments used human proteins. The yeast experiment used the fraction of DMQ6 in two measured quinone pools as a proxy for the Coq7 reaction. It did not measure substrate transfer between the yeast proteins. |
| q6-coq9-flag | PMID:30661980 https://pmc-oa-opendata.s3.amazonaws.com/PMC6386619.1/PMC6386619.1.xml; Figure 6A–B and legend, STAR Methods on yeast strains and genetic complementation. | supports | The authors compared C-terminally FLAG-tagged yeast Coq9 W188K and a deletion of the last 28 residues (Δα10) with tagged wild type. Both variants failed to restore respiratory growth to coq9 deletion cells despite growth under fermentative conditions. |
| q6-coq9-rescue | PMID:30661980 https://pmc-oa-opendata.s3.amazonaws.com/PMC6386619.1/PMC6386619.1.xml; Figure 6C and legend. Compare the paired growth rates in the coq9 deletion expressing additional Coq8-FLAG. | supports | Extra Coq8 partly rescued W188K. With 2,4-dihydroxybenzoate, its mean respiratory growth rate rose from about 0.013 to 0.023 OD600 units per hour. The Δα10 comparison remained near zero. This chemical bypass tests a growth phenotype. |
| q6-coq9-wild | PMID:30661980 https://pmc-oa-opendata.s3.amazonaws.com/PMC6386619.1/PMC6386619.1.xml; Figure 6D–F, legends and STAR Methods, analysis of PPAB, CoQ and DMQ. | supports | The respiratory growth, lipid and protein comparisons used wild-type yeast overexpressing Coq9 variants. The lipid methods specify BY4742. The paper compares each variant against tagged wild-type Coq9. Panels E and F mark changes with absolute log2 difference above one and P below 0.05, n = 3. |
| q6-coq9-pool | PMID:30661980 https://pmc-oa-opendata.s3.amazonaws.com/PMC6386619.1/PMC6386619.1.xml; Figure 6E, targeted mass spectrometry in wild-type yeast. Compare the black and light gray bars. | supports | The CoQ signal fell by about four log2 units with Δα10. The decrease with W188K did not meet the figure threshold. DMQ also decreased with Δα10. Accumulation of the amino precursor PPAB concerns the pABA branch. |
| q6-coq9-lipids | PMID:30661980 https://pmc-oa-opendata.s3.amazonaws.com/PMC6386619.1/PMC6386619.1.xml; Results on yeast Coq9 lipid ligands and STAR Methods on Coq9p-FLAG immunopurification. | supports | Lipid analysis compared a tagged yeast Coq9 preparation with whole-cell lysate. The authors warn of nonspecific lipid recovery. The binding comparison with the conserved tryptophan substitution used a different expression system. |
| q6-coq9-enrich | DOI:10.1016/j.molcel.2018.11.033 https://ars.els-cdn.com/content/image/1-s2.0-S1097276518310037-mmc3.xlsx; Yeast lipid enrichment, rows 3–6, columns I–T. Compare the three normalized peak areas per group and the criteria in Description, row 9. | supports | The mean normalized signal in the yeast pull-down relative to lysate was 6.15 for DMQ6, 3.95 for HHB6 and 1.46 for CoQ6. Only DMQ6 and HHB6 of these three met both criteria for enrichment. These ratios do not measure binding affinity. |
| q6-coq9-scales | DOI:10.1016/j.molcel.2018.11.033 https://ars.els-cdn.com/content/image/1-s2.0-S1097276518310037-mmc3.xlsx; Yeast proteomics, columns D–R, rows 28, 151, 187, 201, 986 and 2502. See Description, rows 19–24. | context_only | Subtracting the means of log2 intensities reproduces both fold-change columns. Equal-variance two-sided tests reproduce column O on raw intensities and column R on logged intensities. Using either scale leaves the same six-protein classification under the joint Figure 6F criteria. |
| q6-coq9-coq3 | DOI:10.1016/j.molcel.2018.11.033 https://ars.els-cdn.com/content/image/1-s2.0-S1097276518310037-mmc3.xlsx; Yeast proteomics, row 201, columns A–R. Compare the corresponding summary in T–AB, rows 4–9. | supports | P27680 identifies Coq3. The change relative to tagged wild type was −0.47 log2 units for W188K and −1.35 for Δα10. Only the latter met both thresholds. |
| q6-coq9-coq4 | DOI:10.1016/j.molcel.2018.11.033 https://ars.els-cdn.com/content/image/1-s2.0-S1097276518310037-mmc3.xlsx; Yeast proteomics, row 187, columns A–R. Compare the corresponding summary in T–AB, rows 4–9. | supports | O13525 identifies Coq4. The change was −0.55 log2 units for W188K and −1.08 for Δα10. The Δα10 result met both thresholds. The assay measures protein abundance and cannot assign a C1 reaction. |
| q6-coq9-coq6 | DOI:10.1016/j.molcel.2018.11.033 https://ars.els-cdn.com/content/image/1-s2.0-S1097276518310037-mmc3.xlsx; Yeast proteomics, row 151, columns A–R. Compare the corresponding summary in T–AB, rows 4–9. | supports | P53318 identifies Coq6. The change was −0.90 log2 units for W188K and −2.01 for Δα10. Both P values were below 0.05. Only the Δα10 effect exceeded one log2 unit in magnitude. |
| q6-coq9-coq7 | DOI:10.1016/j.molcel.2018.11.033 https://ars.els-cdn.com/content/image/1-s2.0-S1097276518310037-mmc3.xlsx; Yeast proteomics, row 28, columns A–R. Compare the corresponding summary in T–AB, rows 4–9. | supports | P41735 identifies Cat5 (Coq7). The change was −1.36 log2 units for W188K and −3.52 for Δα10. Both met the Figure 6F criteria. Coq7 abundance fell more than any of the other five proteins in both comparisons. |
| q6-coq9-controls | DOI:10.1016/j.molcel.2018.11.033 https://ars.els-cdn.com/content/image/1-s2.0-S1097276518310037-mmc3.xlsx; Yeast proteomics, rows 986 and 2502, columns A–R. See the Figure 6F legend for the combined thresholds. | context_only | For Coq8 and Coq5 the Δα10 effects were −0.57 and −0.94 log2 units, respectively. Neither exceeded the fold-change cutoff. Among the six complex proteins in the plot, only Coq7 passed both thresholds for W188K. |
| q6-coq9-panel5 | PMID:25339443 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/22be/4226113/29bde72d84de/pnas.1413128111fig05.jpg; Figure 5B, phenotype key and right column for the conserved patch. | context_only | The yeast screen distinguishes intermediate growth with W188D from the more severe W188K result. These substitutions cannot be pooled when interpreting the later lipid and protein experiments. |
| q6-coq9-panel6 | PMID:25339443 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/22be/4226113/a12a80e2ab54/pnas.1413128111fig06.jpg; Figure 6D–G, compare bar labels across species. | context_only | D185K, W188D and Y189K are the yeast substitutions in the lipid ratio panel. The binding and melt comparisons include the human positions D237, W240 and Y241. The empty-vector yeast sample gives no ratio estimate. |
| q6-coq9-growth | PMID:30661980 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9257/6386619/b6af6d5066de/nihms-1515511-f0007.jpg; Figure 6B–F, comparison of the host backgrounds and bars with significance marks. | context_only | Extra Coq8 and the Coq7 bypass improved growth for W188K in the deletion strain. The protein and pool comparisons used a wild-type host. Their marked changes differ for the two variants. |
| q6-coq9-tag | PMID:30661980 https://ars.els-cdn.com/content/image/1-s2.0-S1097276518310037-mmc1.pdf; Supplemental Information, Table S1 and Figure S1C–D. | context_only | The yeast affinity purification construct has a C-terminal LDLE linker and FLAG tag. The supplement distinguishes full-length yeast proteins from truncated human preparations. Lipid enrichment compares the immunoprecipitate with lysate. |
| q6-coq9-caption | PMID:30661980 https://ars.els-cdn.com/content/image/1-s2.0-S1097276518310037-mmc1.pdf; Supplemental Information, Figure S6D and legend on PDF pages 11–12. | context_only | The caption assigns the extended lipid series to yeast lacking COQ9 and uses the wild-type Coq9 plasmid with empty vector as the normalization control. Its 4-HP and DMQ symbols represent different intermediates. |
| q6-coq9-methods | PMID:30661980 https://pmc-oa-opendata.s3.amazonaws.com/PMC6386619.1/PMC6386619.1.xml; STAR Methods, extended CoQ intermediate detection, Figure S6D. | context_only | The methods instead name WT BY4742 and a medium containing pABA. The plasmid labels do not settle the host genotype. These data cannot be assigned to the labeled 4-hydroxybenzoate comparison. |
| q6-coq9-normalization | DOI:10.1016/j.molcel.2018.11.033 https://ars.els-cdn.com/content/image/1-s2.0-S1097276518310037-mmc3.xlsx; Yeast CoQ intermediates, rows 1–6 and 7–30, columns D–AF. | context_only | The sheet records reduced 4-HP and oxidized DMQ and CoQ6. Division by CoQ10 and then by the mean of rows 13–15 reproduces all 216 relative peak areas. Each analyte has its own denominator. |
| q6-coq9-profiles | DOI:10.1016/j.molcel.2018.11.033 https://ars.els-cdn.com/content/image/1-s2.0-S1097276518310037-mmc3.xlsx; Yeast CoQ intermediates, columns X, AE and AF, mean of rows 22–24 versus 28–30. | context_only | With additional Coq8 the mean relative 4-HP, DMQ and CoQ6 signals were 15.27, 0.039 and 0.0025 with Δα10 and 8.66, 1.54 and 0.049 with W188K. These are descriptive ratios within the disputed strain series. |
| q6-coq4-order-genotype | PMID:38295803 https://europepmc.org/article/MED/38295803; Yeast strains and growth conditions, yeast complementation assay and Results citing Figure S2E. | context_only | The W303 coq4 deletion carried pRS423-yCOQ8. The complementation test compared human COQ4 and its D164A variant. The authors report that D164A failed to restore respiratory growth. |
| q6-coq4-order-yeast | DOI:10.1101/2023.11.13.566839 https://pmc-oa-opendata.s3.amazonaws.com/PMC10680789.1/media-1.pdf; Figure S2E, p. 2. Compare the three columns on YPD, SM Glu and YPGly. | context_only | Yeast cells lacking Coq4 and overexpressing Coq8 grew on the glucose plates with empty vector, human COQ4 or human COQ4 D164A. On glycerol only the wild-type human construct supported growth across the dilution series. The panel measures growth and does not measure Q6 or metal binding. |
| q6-coq4-order-identity | PMID:38295803 https://europepmc.org/article/MED/38295803; Plasmid construction, Results for Figure 3B–C and Methods on CoQ8 labelling in E. coli. | supports | The yeast COQ4 sequence came from W303. In E. coli lacking UbiD the authors report Q8 at 18% of wild type with yeast COQ4 and 14% with human COQ4. The double deletion used pTrc-yCOQ4 or pBAD-hCOQ4 for the tracer experiment. |
| q6-coq4-order-control | PMID:38014142 https://pmc-oa-opendata.s3.amazonaws.com/PMC10680789.1/PMC10680789.1.pdf; Figure 3B–C, p. 17. Compare the broken concentration axis in B with the normalized peak areas in C. | supports | In the E. coli ubiD deletion, the strain expressing yeast COQ4 had more Q8 than the vector control. In a separate panel only yeast COQ4 raised the Q8 signal significantly among the yeast genes tested. COQ3, COQ5, COQ6 and COQ9 gave signals close to the vector control. |
| q6-coq4-order-tracer | PMID:38014142 https://pmc-oa-opendata.s3.amazonaws.com/PMC10680789.1/PMC10680789.1.pdf; Figure 3D–F, p. 17. Labels over the three stacked bars in F and the isotope key. | supports | With seven-carbon-labeled 4-hydroxybenzoate, the six-carbon-labeled fraction of Q8 was 76% in wild-type E. coli and 68% or 75% in the ubiD ubiH double deletion expressing yeast or human COQ4, respectively. The product label does not establish when C1 acquired oxygen. |
| q6-coq4-order-single | DOI:10.1101/2023.11.13.566839 https://pmc-oa-opendata.s3.amazonaws.com/PMC10680789.1/media-1.pdf; Figure S3A–B, p. 3. Compare UbiH with the vector, yeast COQ4 and human constructs in the ubiH single deletion. | supports | UbiH restored respiratory growth and Q8 in the E. coli ubiH deletion. The yeast and human COQ4 constructs did not. All groups grew on the fermentation plate. The comparison concerns a strain that retains bacterial decarboxylase activity. |
| q6-coq4-order-oxygen | DOI:10.1101/2023.11.13.566839 https://pmc-oa-opendata.s3.amazonaws.com/PMC10680789.1/media-1.pdf; Figure S3C, p. 3. Read each pair of oxygen conditions within the same background. | context_only | With yeast COQ4, Q8 in the ubiD single and ubiD ubiH double deletions was evident in air and close to baseline without oxygen. Wild-type E. coli retained a Q8 signal without oxygen. The panel does not measure oxygen incorporation or identify the electron donor. |
| q6-coq4-order-peaks | PMID:38014142 https://pmc-oa-opendata.s3.amazonaws.com/PMC10680789.1/PMC10680789.1.pdf; Figure 4C–E, p. 18. Compare the aligned peak positions in the nine- and ten-unit traces in strain 405. | context_only | In C. glutamicum, yeast COQ4 yielded the two benzoquinone peaks in C. The phenol peaks with UbiX and UbiD in E lack matching peaks in the yeast COQ4 traces. The later ten-unit signal near 9.7 min also appears in the vector control. These compounds lack the C5 methoxy group. |
| q6-coq4-order-first | DOI:10.1101/2023.11.13.566839 https://pmc-oa-opendata.s3.amazonaws.com/PMC10680789.1/media-1.pdf; Figure S4, p. 4, upper route in pink and caption defining R. | supports | The authors propose that Coq4 can replace the carboxyl group of prenylated 4-hydroxybenzoate with a hydroxyl group before Coq6 and Coq3 act at C5. R represents six prenyl units for yeast. The scheme depicts a net conversion. |
| q6-coq4-order-second | DOI:10.1101/2023.11.13.566839 https://pmc-oa-opendata.s3.amazonaws.com/PMC10680789.1/media-1.pdf; Figure S4, p. 4, lower route in gray. Follow the two arrows after the Coq6 product. | supports | In the alternative order Coq3 methylates the dihydroxy acid before Coq4 acts. A single arrow labeled COQ4 connects the methoxylated acid to the methoxylated benzene-1,4-diol. The authors do not draw a free methoxyphenol between them. |
| q6-coq4-order-converge | DOI:10.1101/2023.11.13.566839 https://pmc-oa-opendata.s3.amazonaws.com/PMC10680789.1/media-1.pdf; Figure S4, p. 4, point of convergence immediately before the Coq5 arrow. | supports | Both proposed routes reach the same reduced ring before Coq5. The upper route reaches it through Coq3 and the lower through Coq4. This scheme does not distinguish the routes by a measured transfer of substrate to Coq5. |
| q6-coq4-order-metal | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9c5b/7616408/b9e698bccd27/EMS198315-f002.jpg; PMC7616408, Figure 2A–B. | context_only | The zinc-treated wild-type human protein retained substantially more zinc than D164A. The spectra compare the apo and zinc preparations within each construct. The panels contain no yeast Coq4 measurement. |
| q6-coq4-order-image-three | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9c5b/7616408/cb15af2b7942/EMS198315-f003.jpg; PMC7616408, deposited EMS198315-f003.jpg and associated caption. | context_only | The caption describes E. coli growth and Q8. The JPEG instead contains five panels with pathway structures, electrochromatograms and nine- and ten-unit compounds. It cannot verify the tracer bars. |
| q6-coq4-order-image-four | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9c5b/7616408/5f5701e19677/EMS198315-f004.jpg; PMC7616408, deposited EMS198315-f004.jpg and associated caption. | context_only | The five panels agree with the C. glutamicum caption and preprint Figure 4. Removing application metadata and comments gives the same encoded image data as the file labeled Figure 3. The full file hashes differ. |
| q6-coq4-order-label | PMID:38014142 https://pmc-oa-opendata.s3.amazonaws.com/PMC10680789.1/PMC10680789.1.pdf; Figure 3F on p. 17. Stacked bars and legend. | context_only | The black outlines enclose two isotopic pools. The percentages above the bars refer to labeled Q8. The values 76%, 68% and 75% do not give the percentage of wild-type Q8 restored. Panel B instead compares amounts in the single deletion. |
| q6-coq4-order-positions | PMID:38014142 https://pmc-oa-opendata.s3.amazonaws.com/PMC10680789.1/PMC10680789.1.pdf; Figure 4E on p. 18. Ten-unit phenol trace. | context_only | The prominent UbiX-D peak lies near 9 min. A later signal near 9.7 min also occurs with the vector. Treating the later signal as the diagnostic phenol would change the interpretation of this comparison. |
| q6-coq4-order-substrate | DOI:10.1101/2023.11.13.566839 https://pmc-oa-opendata.s3.amazonaws.com/PMC10680789.1/media-1.pdf; Figure S4 on p. 4. Compare both branches with the C1 steps of WP287. | context_only | The lower branch keeps the methoxylated acid in the diagram but replaces the two arrows through methoxyphenol with one net arrow. The upper branch acts on the acid before modification at C5. One arrow in a proposal cannot resolve individual chemical steps. |
| q6-carbon-identity | PMID:7625838 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A7625838+AND+SRC%3AMED&amp;format=json&amp;resultType=core; Indexed abstract, comparison with standards and derivatization of 3-hexaprenyl-4-hydroxybenzoic acid. | supports | The authors used retention times and electron ionization mass spectra to compare yeast lipids with synthetic standards. They stabilized the early acid as methyl esters during analysis. The analytical derivatives do not establish a methylation reaction in yeast. |
| q6-carbon-growth | PMID:7625838 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A7625838+AND+SRC%3AMED&amp;format=json&amp;resultType=core; Indexed abstract, wild-type S. cerevisiae, comparison of exponential and stationary phases. | supports | The prenylated acid accounted for 81% of the radioactive lipids in exponential growth. In stationary phase it accounted for 38% and coenzyme Q for 62%. These percentages describe recovered radioactivity. |
| q6-carbon-carboxyl | PMID:8621692 https://www.biochemistry.ucla.edu/Faculty/CClarke/pdf/2995.pdf; Table I and Figure 2A–B, pp. 2996–2997. Results on C97, p. 2998. | supports | In C97 (coq7-1), fractions 24–26 contained the prenylated hydroxybenzoate peak with either carboxyl-labeled or uniformly labeled 4-hydroxybenzoate. The fraction 8 peak appeared only with uniform labeling. A Q6 standard would elute in fraction 6. |
| q6-carbon-separation | PMID:8621692 https://www.biochemistry.ucla.edu/Faculty/CClarke/pdf/2995.pdf; Figure 3 and Results on purification of the radioactive quinone, p. 2998. | supports | The authors separated the early acid before a second chromatography step. The NM101 coq7-1 extract and the complemented JM43 deletion both gave labeled material in fractions 14–15. Only the complemented strain gave a prominent peak with the Q6 standard in fractions 9–10. |
| q6-carbon-mass | PMID:8621692 https://www.biochemistry.ucla.edu/Faculty/CClarke/pdf/2995.pdf; Results on electron ionization spectra, p. 2998. Figure 4, p. 2999. | supports | In NM101 fraction 14, ions at m/z 560.423 and 562.439 and fragments at 167 and 205 supported the DMQ6 assignment. The complemented JM43 fraction 10 contained Q6 with an ion at m/z 590.434 and fragments at 197 and 235. The authors identify the 446.1 signal as contamination. |
| q6-carbon-allele | PMID:8621692 https://www.biochemistry.ucla.edu/Faculty/CClarke/pdf/2995.pdf; Table I, p. 2996. Results on disruption and sequencing of NM101, p. 3000, and Figure 6A. | supports | C97 and its derivative NM101 carry coq7-1. The authors identified a Gly104 to Asp substitution in NM101 using a 272-residue translation. The deletion in the same background interrupted the COQ7 coding region. |
| q6-carbon-number | PMID:16624818 https://europepmc.org/article/MED/16624818; Figure 2 legend, translation start and NM101 entry. See also Table 1. | context_only | The later annotation starts at the second in-frame initiation codon and excludes 39 residues. The authors identify the NM101 coq7-1 substitution formerly called G104D as G65D. They distinguish it from E194K, previously numbered E233K. |
| q6-carbon-sequence | UniProtKB:P41735 https://rest.uniprot.org/uniprotkb/P41735.json; #/sequence and #/uniProtKBCrossReferences/24. Compare the entry for PMID 8621692 in #/references. | context_only | The S288C CAT5 reference P41735 maps to SGD:S000005651. It has 233 residues, with glycine at 65, asparagine at 104 and glutamate at 194. The reference supports the revised numbering without establishing the entire sequence in the experimental strains. |
| q6-carbon-loss | PMID:8621692 https://www.biochemistry.ucla.edu/Faculty/CClarke/pdf/2995.pdf; Results on the COQ7 disruptions, p. 3000, and Figure 7, p. 3003. | supports | The NM101 extract contained a distinct radioactive DMQ peak. Disrupting COQ7 in NM101 removed the detectable peak. The FY250 deletion also lacked that peak in this assay. These comparisons concern detectability under the reported conditions. |
| q6-carbon-integrated | PMID:16624818 https://europepmc.org/article/MED/16624818; Tables 1 and 2, JM43 deletion, WtCoq7, E194KCoq7 and E194KCoq7 with pNMQ71. | supports | The integrated wild-type and E194K strains contained 0.92 and 8.61 pmol DMQ6 per mg wet pellet in galactose. Q6 was 27.1 in the wild type and undetectable with E194K. Supplying yeast COQ7 on pNMQ71 restored Q6 to 12.7. Both quinones were undetectable in the deletion. The means describe three injections. |
| q6-carbon-trace | PMID:24406904 https://pubmed.ncbi.nlm.nih.gov/24406904/; Figure 8 and accompanying Results, labeled product in the coq7 null with and without added Q6. | supports | With more material and sensitive tandem mass spectrometry the authors detected a small amount of newly synthesized DMQ6 in the unsupplemented deletion. Ring labeling distinguished this signal from DMQ6 in the supplement. Adding Q6 increased the labeled product. |
| q6-carbon-pulse | PMID:5166547 https://pmc.ncbi.nlm.nih.gov/articles/PMC1176963/; Page 337, separate S. cerevisiae labeling experiment (c), above Table 5. Discussion, p. 338. | supports | Uniformly labeled 4-hydroxybenzoate gave 16,400 dpm in the demethoxyubiquinones and 44,720 dpm in the ubiquinones. The authors detected no labeled methoxyprenylphenol in this yeast experiment and allowed for intermediates below detection. |
| q6-carbon-chase | PMID:5166547 https://pmc.ncbi.nlm.nih.gov/articles/PMC1176963/; Table 5, p. 337, S. cerevisiae rows, total radioactivity columns and legend. | supports | The authors analyzed one batch after labeling and a second after a chase with unlabeled 4-hydroxybenzoate. DMQ6 radioactivity fell from 195,000 to 20,475 dpm and ubiquinone radioactivity rose from 121,200 to 307,000 dpm. The product row pools ubiquinones. |
| q6-carbon-species | PMID:5166547 https://pmc.ncbi.nlm.nih.gov/articles/PMC1176963/; Table 3, p. 335, S. cerevisiae row. Compare Table 5 and the interpretation on pp. 337–338. | supports | The yeast survey identified 66 mg Q6 and 1.5 mg DMQ6 and also detected Q5 and Q4. The authors interpreted the chase as evidence that DMQ6 precedes Q6. The pooled product count cannot be assigned entirely to Q6. |
| q6-carbon-mito | PMID:620805 https://pubmed.ncbi.nlm.nih.gov/620805/; Section 3.3 and Figure 1 on pp. 251–252. Compare the two stages and the four traces. | supports | After the authors removed unused labeled 4-hydroxybenzoate, radioactivity in the prenylated acid declined as label increased in the DMQ6 and Q6 fractions. The NCYC 74 mitochondrial preparation also gave a labeled phenol fraction. The experiment did not follow isolated phenol into either quinone. |
| q6-carbon-method | PMID:8621692 https://www.biochemistry.ucla.edu/Faculty/CClarke/pdf/2995.pdf; Figure 2, p. 2997, compared with Figure 3 and Results, p. 2998. | context_only | The first separation compares two labels in C97. The mass spectra follow another separation of NM101 and complemented JM43. Fraction 8 of C97 was not the sample used for the fraction 14 spectrum. |
| q6-carbon-abundance | PMID:8621692 https://www.biochemistry.ucla.edu/Faculty/CClarke/pdf/2995.pdf; Quantitation on p. 2996 and Figure 4 discussion on p. 2999. | context_only | The estimates of 109 and 159 ng DMQ per g wet weight in NM101 and complemented JM43 used a Q6 standard. The mutant peak does not show that DMQ exceeded the amount in the complemented strain. The backgrounds also differ. |
| q6-carbon-balance | PMID:5166547 https://pmc.ncbi.nlm.nih.gov/articles/PMC1176963/; Table 5, p. 337, yeast rows, subtraction of published totals. | context_only | The DMQ6 decrease was 174,525 dpm. The ubiquinone increase was 185,800 dpm. The 11,275 dpm difference and the use of separate batches preclude an exact recovery estimate. |
| q6-carbon-scope | PMID:5166547 https://pmc.ncbi.nlm.nih.gov/articles/PMC1176963/; Page 337, experiment (c) and Table 5. Page 338, Table 6 and Discussion. | context_only | The separate labeling screen and the pulse and chase used different yeast samples. Table 6 concerns Aspergillus flavus with a different side chain. Its interpretation cannot establish the yeast phenol sequence. |
| q6-carbon-retention | PMID:7625838 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A7625838+AND+SRC%3AMED&amp;format=json&amp;resultType=core; Indexed abstract, paragraph describing stabilization and comparison with synthetic standards. | context_only | The preparations included a methyl ester and a derivative methylated on the phenolic oxygen. These workup products must be distinguished from the additional ring substituent on the methoxylated precursor proposed for C1 processing. |
| q6-redox-mn | CHEBI:29035 https://www.ebi.ac.uk/chebi/CHEBI:29035; #/selected_rows/CHEBI:29035, definition, formula and charge | supports | This entry is the divalent manganese ion, the species specified for the yeast exposure. The elemental measurements do not distinguish oxidation states. |
| q6-redox-cat | UniProtKB:P41735 https://rest.uniprot.org/uniprotkb/P41735.json; #/genes/0, #/uniProtKBCrossReferences/24 and #/sequence/value, residues 20, 28, 32, 111 and 114 | supports | The S288C CAT5 gene, also called COQ7, maps to SGD S000005651. The 233-residue protein has Ser20, Ser28, Thr32, Val111 and Ser114. This checks the reference positions only. |
| q6-redox-coq9 | UniProtKB:Q05779 https://www.uniprot.org/uniprotkb/Q05779/entry; #/genes/0, #/organism/taxonId and #/uniProtKBCrossReferences/20 | supports | The yeast COQ9 gene at YLR201C maps to SGD S000004191 in the S288C record for Q05779. |
| q6-redox-dm | CHEBI:28711 https://www.ebi.ac.uk/chebi/CHEBI:28711; #/selected_rows/CHEBI:28711, label, formula and charge | supports | The six-unit quinone has formula C38H56O3 and charge zero. The corresponding quinol has two additional hydrogens. |
| q6-redox-q6 | CHEBI:52971 https://www.ebi.ac.uk/chebi/CHEBI:52971; #/selected_rows/CHEBI:52971, label, formula and charge | supports | Ubiquinone-6 is the neutral quinone with formula C39H58O4. The corresponding reduced form is ubiquinol-6. |
| q6-redox-series | PMID:36229432 https://pubmed.ncbi.nlm.nih.gov/36229432/; pp. 2 and 4, Figure 2d–i and Results on Pmr1 variants. Page 8, Yeast strains and genetics. | supports | The strains derive from BY4741. Loss of Pmr1 or the Q783A substitution affecting manganese transport lowered Q6 and increased DMQ6. The D53A comparison did not reproduce the large changes. Added manganese also lowered Q6 and increased DMQ6 in wild type. |
| q6-redox-assay | PMID:36229432 https://pubmed.ncbi.nlm.nih.gov/36229432/; p. 10, Determination of quinone content, yeast paragraph and reference 71. Figures 2d–i and 3e–h. | supports | The authors analyzed extracted whole-cell lipids by HPLC with electrochemical detection, citing the method of Ozeir et al. The chromatograms identify Q6 and DMQ6. The reported pool sizes cannot distinguish synthesis from turnover. |
| q6-redox-oxidation | PMID:26260787 https://europepmc.org/article/MED/26260787; p. 24142, right column, lipid extraction and reversed-phase HPLC, immediately before the electrochemical detection settings. | context_only | A guard cell oxidized hydroquinones before chromatographic separation. This procedure combines signals from material already oxidized and material oxidized during analysis. It cannot establish the redox state transferred between enzymes. |
| q6-redox-genetic | DOI:10.1038/s41467-022-33641-x https://pmc-oa-opendata.s3.amazonaws.com/PMC9563070.1/41467_2022_33641_MOESM6_ESM.zip; Fig2_source_data.xlsx, sheets E and F, group and fold columns. Means within each group, four values each. | supports | With each wild-type mean set to one, Q6 and DMQ6 averaged 0.91 and 1.28 for D53A, 0.17 and 3.37 for Q783A, and 0.14 and 3.64 for the pmr1 deletion. The panels normalize each lipid separately. |
| q6-redox-dose | DOI:10.1038/s41467-022-33641-x https://pmc-oa-opendata.s3.amazonaws.com/PMC9563070.1/41467_2022_33641_MOESM6_ESM.zip; Fig2_source_data.xlsx, sheets H and I, group and fold columns. Four values per group in each sheet. | supports | At 5 and 10 mM added manganese, Q6 averaged 0.57 and 0.11 relative to the untreated mean. DMQ6 averaged 5.97 and 3.89 relative to its own control. The larger DMQ6 increase occurred at the lower concentration. |
| q6-redox-rescue | PMID:36229432 https://pubmed.ncbi.nlm.nih.gov/36229432/; pp. 4–5, Figures 2a–b and 3c, e–h, including the vector controls. | supports | Separate expression of COQ7 restored respiratory growth in the pmr1 deletion. IAH1 from the same library fragment did not. Extra Coq7 raised Q6 in the deletion and in manganese-treated wild type. Mitochondrial manganese remained elevated in the deletion. |
| q6-redox-pools | DOI:10.1038/s41467-022-33641-x https://pmc-oa-opendata.s3.amazonaws.com/PMC9563070.1/41467_2022_33641_MOESM6_ESM.zip; Fig3_source_data.xlsx, sheets F and H, four observations per group. Sheet C, Mn rows for pmr1 EMPTY and pmr1 COQ7. | supports | In the deletion, Q6 means were 0.052 with vector and 2.96 with extra Coq7. In manganese-treated wild type they were 0.61 and 2.72. Each panel uses its own untreated wild-type vector mean. The deletion retained about seven times the control mitochondrial manganese with either plasmid. |
| q6-redox-assembly | PMID:36229432 https://pubmed.ncbi.nlm.nih.gov/36229432/; p. 4, Results on Coq7 stability and p. 7, Figure 5a–d. Compare the mitochondrial blots with and without additional Coq7. | supports | In the pmr1 deletion the Coq6, Coq7 and Coq9 signals declined, while Coq5 remained detectable near the control level. Extra Coq7 restored the Coq6 and Coq9 signals. The bands report abundance and cannot establish direct protein binding. |
| q6-redox-blot | DOI:10.1038/s41467-022-33641-x https://pmc-oa-opendata.s3.amazonaws.com/PMC9563070.1/41467_2022_33641_MOESM6_ESM.zip; Fig5_source_data.xlsx, sheet B, three values per protein and background. Compare the detection annotation in Figure 5b. | supports | The deletion means relative to wild type were 1.08 for Coq5, 0.19 for Coq6 and 0.15 for Coq9. All three Coq7 entries are zero. The plot marks the signal as undetected, so these entries do not establish absence of the protein. |
| q6-redox-purified | PMID:36229432 https://pubmed.ncbi.nlm.nih.gov/36229432/; pp. 5 and 7, Figure 5h–j and legend. Page 11, Coq7 activity measurements. | supports | The authors purified FLAG-tagged Coq7 from yeast coexpressing Coq9. They monitored NADH oxidation with 2-methoxy-5-methyl-1,4-benzoquinone. The soluble substrate lacks a hexaprenyl chain. The assay did not identify a hydroxylated six-unit product. |
| q6-redox-metal | DOI:10.1038/s41467-022-33641-x https://pmc-oa-opendata.s3.amazonaws.com/PMC9563070.1/41467_2022_33641_MOESM6_ESM.zip; Fig5_source_data.xlsx, sheets I and J. Nine Mn/Fe ratios and three relative activities per group. | supports | The mean Mn/Fe ratios were 0.008 in wild type, 0.117 in the deletion and 0.523 in treated wild type. The corresponding relative NADH oxidation rates averaged 1.00, 0.55 and 0.32. The worksheets do not identify which metal occupied each site. |
| q6-redox-doseconflict | PMID:36229432 https://pubmed.ncbi.nlm.nih.gov/36229432/; p. 7, Figure 5i–j legend, compared with the deposited Figure 5 workbook, sheets I and J. | context_only | The legend specifies 5 mM for both treated groups. Sheet I identifies the manganese treatment as 10 mM. Sheet J gives no dose. The treated samples cannot support a quantitative relation between metal occupancy and turnover at one concentration. |
| q6-redox-bypass | PMID:36229432 https://pubmed.ncbi.nlm.nih.gov/36229432/; p. 5, Results on bypass of Coq7 function, and p. 7, Figure 5k–l. | supports | The hydroxylated ring precursor restored respiratory growth of the pmr1 deletion but failed to rescue the coq7 deletion under the same conditions. The authors propose that residual Coq7 supports complex assembly. The comparison did not quantify the hydroxylation product. |
| q6-redox-variants | PMID:26497406 https://pubmed.ncbi.nlm.nih.gov/26497406/; Indexed abstract, results for V111G/S114A and S114E and the proposed loop model. Organism in the MeSH headings. | supports | The yeast Coq7 variants V111G/S114A and S114E accumulated DMQ6 and had less Q6. The authors report a respiratory defect at the nonpermissive temperature. A glutamate substitution does not demonstrate phosphorylation at Ser114. |
| q6-redox-sites | PMID:21812761 https://pubmed.ncbi.nlm.nih.gov/21812761/; Indexed abstract, recombinant kinase assays, the alanine substitutions and the isolated mitochondrial comparison. | context_only | The candidate sites are Ser20, Ser28 and Thr32. The triple alanine replacement abolished detectable phosphorylation of recombinant Coq7 in the reported assay. This result does not by itself assign each site or identify an endogenous kinase. |
| q6-redox-cycle | PMID:21812761 https://pubmed.ncbi.nlm.nih.gov/21812761/; Indexed abstract, final statements on metabolic state, Q6 abundance and the DMQ6 to Q6 ratio. | supports | Coq7 phosphorylation declined with induction of respiratory metabolism. The alanine substitutions increased Q6 and the negatively charged replacements decreased it. The ratio of DMQ6 to Q6 changed as well. These comparisons do not measure purified enzyme turnover. |
| q6-redox-historical | PMID:15078893 https://pubmed.ncbi.nlm.nih.gov/15078893/; Indexed abstract, list of the three COQ7 variants and summary of the respiration comparisons. | context_only | The older study names E233K, L237Stop and P175Stop and describes yeast with DMQ6 but no Q6. The abstract alone does not assign an individual lipid measurement to each allele. Its residue numbers cannot be applied directly to the 233-residue S288C entry. |
| q6-redox-channeling | PMID:42373663 https://doi.org/10.1038/s41467-026-74806-2; Figure 1b–d, Methods on reagents and protein expression, Discussion point iii and reference 56. | context_only | The study uses ancestral tetrapod proteins and soluble monoprenyl compounds. The scheme assigns C1 decarboxylation to COQ4 and hydroxylation to COQ6. The yeast comparison cites earlier Coq8 work. This model cannot establish release of a six-unit phenol in yeast. |
| coq8-hydrolysis | RHEA:13066 https://www.rhea-db.org/rhea/13066; Rhea 142 RDF, 13065 directionalReaction 13066. Check 13066 equation, substrates, products and the two contains1 lists on 13065_L and 13065_R. | supports | The forward reaction consumes one ATP and one water and yields one ADP, one phosphate and one hydron. The sum of charges is −4 on each side. The equation does not specify the enzyme. |
| coq8-left | RHEA:13066 https://www.rhea-db.org/rhea/13066; 13065_L, Participant_13065_compound_6372 and Participant_13065_compound_1283, compound and accession. | supports | Compound_6372 is ATP(4-) (CHEBI:30616). Compound_1283 is water (CHEBI:15377). Both occur on the substrate side of 13066. |
| coq8-right | RHEA:13066 https://www.rhea-db.org/rhea/13066; 13065_R, participants for compounds 2710, 5518 and 3249, accession, formula and charge. | supports | The products are ADP(3-) (CHEBI:456216), hydrogenphosphate (CHEBI:43474) and a hydron (CHEBI:15378). The phosphate entry has formula HO4P and charge −2. |
| coq8-pi | CHEBI:43474 https://www.ebi.ac.uk/chebi/searchId.do?chebiId=CHEBI:43474; ChEBI 255, CHEBI:43474, rdfs:label, chemrof:charge, chemrof:generalized_empirical_formula and conjugate base relation. | supports | Hydrogenphosphate has charge −2 and formula HO4P. It is the conjugate base of CHEBI:18367. The reaction uses this specific ionic form for the inorganic phosphate pool. |
| coq8-cl | CHEBI:62237 https://www.ebi.ac.uk/chebi/searchId.do?chebiId=CHEBI:62237; ChEBI 255, CHEBI:62237, rdfs:label, rdfs:subClassOf, chemrof:charge and chemrof:generalized_empirical_formula. | supports | The dianion has the general formula C13H16O17P2R4 and parent CHEBI:76529. It preserves a cardiolipin class without specifying the four acyl chains. |
| coq8-sequence | UniProtKB:P27697 https://rest.uniprot.org/uniprotkb/search?query=%28organism_id%3A559292%29+AND+%28reviewed%3Atrue%29+AND+%28gene_exact%3AYGL119W%29&amp;format=json; UniProtKB 2026_04, P27697, results[0], genes, organism, sequence and entryAudit. Sequence version 1, positions numbered from the initial methionine. | supports | The S288C COQ8 reference sequence has 501 residues. It contains Lys134 and Gln137 in the KxGQ motif, Ala197, Val202, Met303 and Asp365. These positions use precursor numbering. |
| coq8-cleavage | PMID:27499294 https://pubmed.ncbi.nlm.nih.gov/27499294/; PMC5012427, Results on the mature yeast protein preceding Figure 3F and Methods, In Vitro Kinase and ATPase Assays. | supports | The authors expressed the yeast protein lacking residues 1–41 in E. coli. They removed the His-MBP tag by TEV cleavage and subtractive purification. The ATPase assay used Coq8NΔ41 and measured phosphate formation over a range of ATP concentrations. |
| coq8-pi-panel | DOI:10.1016/j.molcel.2016.06.030 https://ars.els-cdn.com/content/image/1-s2.0-S109727651630288X-gr4.jpg; Figure 4A, left and right plots for Coq8NΔ41. Compare PMID:27499294, Figure 4A legend and Results on the KxGQ motif. | supports | The plot of phosphate production gives higher turnover for A197G than for the wild-type construct. K134H and A197G,K134H gave lower values than wild type, near the D365N comparison. The plotted endpoints are turnover and catalytic efficiency. |
| coq8-abundance | DOI:10.1016/j.molcel.2016.06.030 https://ars.els-cdn.com/content/image/1-s2.0-S109727651630288X-gr4.jpg; Figure 4B, yeast LC-MS/MS comparison, Coq4p group and dagger legend. Compare the separate in vitro assay in panel A. | supports | Only wild-type COQ8 complementation gave a detected Coq4 signal in this comparison. The plot marks the empty, D365N, K134H and A197G comparisons as undetected. It reports protein abundance, without measuring decarboxylation. |
| coq8-foreign | DOI:10.1016/j.molcel.2016.06.030 https://ars.els-cdn.com/content/image/1-s2.0-S109727651630288X-gr4.jpg; Figure 4D–E, MBP-Coq8NΔ41 co-purifying lipids. Compare PMID:27499294, Results on E. coli lipids and Figure 4 legend. | supports | Octaprenylhydroxybenzoate and octaprenylphenol co-purified with recombinant yeast Coq8 in bacterial preparations. The co-purifying phenol and acid carry eight prenyl units. The experiment does not trace a six-unit acid into a yeast phenol. |
| coq8-alternative | PMID:27499294 https://pubmed.ncbi.nlm.nih.gov/27499294/; PMC5012427, text with Figures 3F–K and 4A–B, especially the discussion of A197G and possible phosphate acceptors. | supports | The authors distinguish cis autophosphorylation from ATP hydrolysis. K134H enhances the former and reduces the latter. A197G enhances isolated ATPase activity despite poorer function in yeast. A physiological acceptor other than water remains possible. |
| coq8-membrane | PMID:29198567 https://pubmed.ncbi.nlm.nih.gov/29198567/; PMC5819996, Results on mature COQ8, Figure 3B–C, yeast Coq8pNΔ41 groups. Compare Figure 3 legend and ADP-Glo method. | supports | The recombinant yeast construct starts at residue 42 and retains the membrane segment. It associated with PC/PE/CL liposomes. With these vesicles the wild-type protein gave more ADP than without vesicles. D365N stayed near background. |
| coq8-adp | PMID:29198567 https://pubmed.ncbi.nlm.nih.gov/29198567/; PMC5819996, ADP-Glo method and Figures 3C, 4A and 6D. Compare the separate Cytophos method. | supports | The luminescence assay used an ADP/ATP standard curve and included magnesium. It reports ADP formation. The authors used a separate colorimetric assay calibrated with free phosphate to test hydrolysis. |
| coq8-phosphate | PMID:29198567 https://pubmed.ncbi.nlm.nih.gov/29198567/; PMC5819996, Figure 2E, yeast Coq8pNΔ41 group, legend and Cytophos ATPase assay. Compare the human construct in Figure 2B. | supports | The yeast group shows increased phosphate release with 2-alkylphenols plus detergent for wild type and A197G. D365N remained near background. The assay tested analogs and did not identify a physiological yeast ligand. |
| coq8-mixtures | PMID:29198567 https://pubmed.ncbi.nlm.nih.gov/29198567/; PMC5819996, Liposomes method and Results for Figure 4A–B. PC is phosphatidylcholine, PE is phosphatidylethanolamine and CL is cardiolipin. | supports | The PC/CL and PC/PE/CL vesicles each contained 10 mol% cardiolipin. The panel also compared PC alone and PC mixtures with other lipids. The formulations included a fluorescent marker lipid. |
| coq8-activation | DOI:10.1016/j.chembiol.2017.11.001 https://ars.els-cdn.com/content/image/1-s2.0-S2451945617303963-gr4.jpg; Figure 4A, Coq8pNΔ41 groups at left, PC, PC/PE, PC/CL and PC/PE/CL bars. Compare PMID:29198567, ADP-Glo method. | supports | Both cardiolipin mixtures increased ATP conversion to ADP by wild-type yeast Coq8 compared with PC or PC/PE. A197G also responded, whereas D365N showed little conversion. The groups at right concern human COQ8A. |
| coq8-binding | DOI:10.1016/j.chembiol.2017.11.001 https://ars.els-cdn.com/content/image/1-s2.0-S2451945617303963-gr4.jpg; Figure 4A and B, wild-type yeast Coq8pNΔ41. Compare the PC/CDP-DAG and PC/CL bars across the two panels. | supports | The PC/CDP-diacylglycerol vesicles showed substantial protein association but considerably less ATP conversion than PC/cardiolipin vesicles. The flotation signal alone does not establish activation. |
| coq8-selective | PMID:29198567 https://pubmed.ncbi.nlm.nih.gov/29198567/; PMC5819996, Figure 6B–D, Results on Coq8p-AS and assay legend. Compare the PC/CL groups and the no-protein control. | supports | With PC/CL vesicles, CMK reduced ADP formation by Coq8pNΔ41 V202C,M303C to near background. The wild-type construct retained activity. The authors report covalent modification of Cys202 in the sensitive variant. |
| coq8-tracer | PMID:29198567 https://pubmed.ncbi.nlm.nih.gov/29198567/; PMC5819996, Figure 6E–G, panels F and G at 2, 4 and 6 hours. Compare Experimental Model and Subject Details and the Results on Coq8p-AS. | supports | In BY4742 derivatives expressing the sensitive allele, CMK suppressed labeled Q6 and increased labeled PPHB6 at each sampled time relative to the untreated comparison. Wild-type complementation retained labeled Q6 with CMK. The six labeled carbons are in the aromatic ring. |
| coq8-alleles | PMID:29198567 https://pubmed.ncbi.nlm.nih.gov/29198567/; PMC5819996, Figure 2C–E, W303 complementation and the separate yeast Coq8pNΔ41 phosphate assay. | supports | A197G yielded less cellular Q6 than wild type despite the strong phosphate signal in the assay with analogs. K134H and the A197G,K134H combination gave no visible Q6 bar. The comparisons do not establish the identity of the endogenous phosphate acceptor. |
| coq8-r2 | PMID:29198567 https://ars.els-cdn.com/content/image/1-s2.0-S2451945617303963-gr2.jpg; Figure 2A–E, W303 yeast complementation in C and D and yeast phosphate measurements in E. | context_only | Panels A and B concern human protein. The yeast A197G variant yielded less cellular Q6 despite a strong phosphate signal with the analogs in the separate assay. |
| coq8-r3 | PMID:29198567 https://ars.els-cdn.com/content/image/1-s2.0-S2451945617303963-gr3.jpg; Figure 3B–C, yeast and human protein groups in flotation and ADP assays. | context_only | The vesicles containing phosphatidylcholine, phosphatidylethanolamine and cardiolipin enriched yeast Coq8 lacking residues 1–41 in the top fraction and increased ADP production by the wild type. D365N showed little activity. Human constructs have different truncations. |
| coq8-r6 | PMID:29198567 https://ars.els-cdn.com/content/image/1-s2.0-S2451945617303963-gr6.jpg; Figure 6D and E–G, vesicle assays and ring tracing at 2, 4 and 6 hours. | context_only | The inhibitor spared wild-type ADP production and reduced that of V202C,M303C to near background. In the sensitive yeast strain, labeled PPHB6 increased and labeled Q6 remained low with inhibitor relative to the untreated culture at all three times. These measurements span several steps. |
| coq8-r-xml | PMID:29198567 https://pmc-oa-opendata.s3.amazonaws.com/PMC5819996.1/PMC5819996.1.xml; PMC5819996.1, Figures 4G–H and 6, ADP assay and tracer methods. | context_only | The growth comparison on glucose and glycerol in 4H uses yeast R120A,K124A,K127A. The flotation comparison in 4G uses human R262A,R265A,K269A. The paper distinguishes the vesicle assay from the whole-cell experiment with ring-labeled precursor. |
| coq8-s3 | PMID:27499294 https://ars.els-cdn.com/content/image/1-s2.0-S109727651630288X-gr3.jpg; Figure 3F–K, protein labeling comparisons with Figure 4A. | context_only | The labeling experiments support cis autophosphorylation. The A197G,K134H protein showed strong labeling despite low release of inorganic phosphate in the separate assay. |
| coq8-s-xml | PMID:27499294 https://pmc-oa-opendata.s3.amazonaws.com/PMC5012427.1/PMC5012427.1.xml; PMC5012427.1, In Vitro Kinase and ATPase Assays and Figure 4D–E. | context_only | The authors removed the purification tag for the ATPase assay. The co-purifying octaprenyl lipids were recovered with an MBP fusion expressed in E. coli. The bacterial lipids do not identify a yeast C1 intermediate. |
| coq-domain-strain | PMID:30674579 https://pmc.ncbi.nlm.nih.gov/articles/PMC6446851/; PMC6446851, Methods s11, paragraphs 1–2, W303, cassettes, TRP1 and pRS424. | supports | The yeast strains derive from W303. The authors tagged proteins at their C termini with yEGFP, integrated COQ6 constructs at TRP1 and used a multicopy pRS424 plasmid carrying COQ8 with its own promoter for the overexpression comparisons. |
| coq-domain-reporter | PMID:30674579 https://pmc.ncbi.nlm.nih.gov/articles/PMC6446851/; PMC6446851, Figures 3A, 4A and 4D, legends and channels. Methods s21. | supports | The assay scored mitochondrial domains of Coq9-yEGFP expressed from its endogenous locus. The red marker identified mitochondria. Percentages indicate cells with domains, reported as means with SEM from three experiments with more than 70 cells. |
| coq-domain-deletions | PMID:30674579 https://pmc.ncbi.nlm.nih.gov/articles/PMC6446851/; PMC6446851, Figure 3A–C, WT, Δcoq6 and Δcoq8 columns and Results s06. | supports | The percentage of cells with Coq9-yEGFP domains was 77.3 in wild type, 0.7 in the coq6 deletion and 0.6 in the coq8 deletion. The authors reported similar reporter expression in these strains despite the change in distribution. |
| coq-domain-stability | PMID:30674579 https://pmc.ncbi.nlm.nih.gov/articles/PMC6446851/; PMC6446851, Figure 3A–C, Δcoq4 image, Δ4 lanes and bars. Figure 5A, Δcoq4 column in both rows. | supports | In cells lacking Coq4 the Coq9-yEGFP signal fell in the blot normalized to G6PDH and in the fluorescence assay. Domain frequency is marked ND in the deletion series and with either pRS424 or pRS424:COQ8. The figures give no percentage for these cells. |
| coq-domain-bypass | PMID:30674579 https://pmc.ncbi.nlm.nih.gov/articles/PMC6446851/; PMC6446851, Figure 4A, percentages beneath the three pairs of images. Results s07, paragraph 2. | supports | Without and with vanillic acid, Coq9 domains occurred in 6.9% and 68.0% of cells expressing Coq6 G386A N388D. The corresponding values were 0.6% and 1.0% for empty vector and 92.3% and 94.5% for wild-type Coq6 in the coq6 deletion background. |
| coq-domain-amount | PMID:30674579 https://pmc.ncbi.nlm.nih.gov/articles/PMC6446851/; PMC6446851, Figure 4B–C, anti-GFP and G6PDH blots and corrected total fluorescence, legend and Results s07. | supports | The reporter remained detectable across the six conditions. The authors found no significant change in total Coq9-yEGFP fluorescence with vanillic acid within any of the three groups. This comparison distinguishes redistribution from an increase in total reporter. |
| coq-domain-gel | DOI:10.1083/jcb.201808044 https://pmc-oa-opendata.s3.amazonaws.com/PMC6446851.1/JCB_201808044_sm.pdf; Supplement p. S22, Figure S4, both native blots, lanes 1–5. Compare PMID 30674579, Results s07, paragraph 3. | supports | In two mitochondrial preparations a Coq9 signal near the lower mass markers was more evident with wild-type Coq6 or with the double mutant plus vanillic acid. The authors assign a species above 100 kDa. The gel does not establish its composition or identify it with a visible domain. |
| coq-domain-identity | PMID:30674579 https://pmc.ncbi.nlm.nih.gov/articles/PMC6446851/; PMC6446851, Figure 4D legend, Results s07, paragraph 4, and Methods s11, paragraph 2. | supports | The figure and Results identify the sensitive Coq8 as V202C M303C on a 2-µm plasmid in cells lacking COQ8. The plasmid list instead says M202C. The comparison is attributed to the reported sensitive allele without assuming that the plasmid sequence was verified. |
| coq-domain-early | PMID:30674579 https://pmc.ncbi.nlm.nih.gov/articles/PMC6446851/; PMC6446851, Figure 4D, left panels at 0.5 h, control and CMK rows. | supports | At 30 minutes, 34.4% of cells with sensitive Coq8 had Coq9 domains without CMK and 9.6% had them with CMK. For wild-type Coq8 the corresponding values were 46.5% and 46.9%. |
| coq-domain-late | PMID:30674579 https://pmc.ncbi.nlm.nih.gov/articles/PMC6446851/; PMC6446851, Figure 4D, right panels at 2 h, control and CMK rows. | supports | At two hours the fraction with Coq9 domains fell from 38.5% without CMK to 1.5% with CMK in the sensitive strain. Wild-type Coq8 gave 49.9% and 49.8%. Both empty-vector groups were at 0.4%. |
| coq-domain-pool | DOI:10.1083/jcb.201808044 https://pmc-oa-opendata.s3.amazonaws.com/PMC6446851.1/JCB_201808044_sm.pdf; Supplement p. S21, Figure S3E–G, sensitive Coq8, paired CMK comparisons at 0.5 and 2 h. | supports | The normalized CoQ signal stayed near the control at 30 minutes and declined by two hours. PPHB6 was above control at two hours. The bars summarize two experiments on relative lipid abundance. These measurements do not track incorporation of a labeled precursor. |
| coq-domain-rescue | PMID:30674579 https://pmc.ncbi.nlm.nih.gov/articles/PMC6446851/; PMC6446851, Figure 5A, Coq9-yEGFP, pRS424 versus pRS424:COQ8. | supports | Additional COQ8 raised the percentage of cells with Coq9 domains from zero to 69.0, 81.2 and 60.6 in the coq5, coq6 and coq7 deletions, respectively. The coq1, coq2 and coq3 deletions remained below 1%. The assay did not measure restoration of Q6 synthesis. |
| coq-domain-coq4 | PMID:30674579 https://pmc.ncbi.nlm.nih.gov/articles/PMC6446851/; PMC6446851, Figure 5B, left group, Coq4-yEGFP, pRS424 versus pRS424:COQ8. | supports | In cells lacking Coq9, additional COQ8 increased the percentage with Coq4-yEGFP domains from 0.0 to 18.2. The coq1 deletion gave 1.5 and 2.1. This reporter was scored in wild type and these two deletion backgrounds. |
| coq-domain-coq6 | PMID:30674579 https://pmc.ncbi.nlm.nih.gov/articles/PMC6446851/; PMC6446851, Figure 5B, right group, Coq6-yEGFP, pRS424 versus pRS424:COQ8. | supports | With additional COQ8 the percentage of cells with Coq6-yEGFP domains rose from 1.7 to 69.1 in the coq5 deletion, 1.3 to 86.4 in the coq8 deletion and 1.2 to 64.9 in the coq9 deletion. The coq1 deletion gave 1.8 and 1.6. |
| coq-domain-allele | PMID:29198567 https://pubmed.ncbi.nlm.nih.gov/29198567/; Reidenbach et al., Results describing design of Coq8p-AS, Figures 5D and 6A–D. | context_only | The earlier study describes changing the Met303 gatekeeper and introducing Cys at position 202 in place of Val. The authors tested V202C,M303C. Their biochemical construct lacked the first 41 residues. The assays cannot independently verify the plasmid in the imaging study. |
| coq-domain-sequence | UniProtKB:P27697 https://rest.uniprot.org/uniprotkb/search?query=%28organism_id%3A559292%29+AND+%28reviewed%3Atrue%29+AND+%28gene_exact%3AYGL119W%29&amp;format=json; Reviewed S288C entry P27697, results[0].sequence.value, residues 202 and 303, numbered from the initiator. | context_only | The yeast reference sequence has Val202 and Met303. This agrees with the starting residues in the Figure 4D designation and conflicts with the initial Met in the plasmid list. The reference sequence comes from S288C. |
| coq-domain-jcb-fig3 | PMID:30674579 https://pmc-oa-opendata.s3.amazonaws.com/PMC6446851.1/JCB_201808044_Fig3.jpg; Figure 3A–C, WT and deletion series. | supports | The coq4 deletion is marked ND and the blot has little reporter signal. The coq6 and coq8 deletions still show Coq9-yEGFP. A loss of detectable reporter and a low fraction of cells with puncta have different interpretations. |
| coq-domain-jcb-fig4 | PMID:30674579 https://pmc-oa-opendata.s3.amazonaws.com/PMC6446851.1/JCB_201808044_Fig4.jpg; Figure 4A–D, paired percentages below the images and the reporter controls. | supports | Vanillic acid increased the Coq6 mutant response by 61.1 percentage points. With sensitive Coq8 the CMK differences were −24.8 and −37.0 points at 0.5 and 2 hours. The two-hour wild-type difference was −0.1 point. Each difference uses its own time and strain control. |
| coq-domain-jcb-fig5 | PMID:30674579 https://pmc-oa-opendata.s3.amazonaws.com/PMC6446851.1/JCB_201808044_Fig5.jpg; Figure 5A–B, vector and multicopy comparisons for all three reporters. | supports | The Coq4 panel shows wild type, the coq1 deletion and the coq9 deletion only. The Coq6 panel also shows coq5 and coq8 deletions. I limited the Coq4 conclusion to the groups displayed despite the broader statement in the Results. |
| coq-domain-oxygen | PMID:26260787 https://europepmc.org/article/MED/26260787; Ozeir et al., Figure 2A–C, printed p. 24144, and Results, p. 24143, W303 mass spectra. | supports | With oxygen-18 gas and 4-hydroxybenzoate the main Q6 ion was at m/z 614.3. The p-aminobenzoate controls gave 608.3 in labeled water and 616.3 under labeled gas. The authors report no labeling with 4-hydroxybenzoate in labeled water. Three retained heavy oxygens cannot establish the order of incorporation. |
| coq-domain-alternative | PMID:26260787 https://europepmc.org/article/MED/26260787; Ozeir et al., Figure 3F and legend, p. 24145. Compare peaks with the Results on p. 24144. | supports | In the Coq6 G386A N388D comparison the 4-hydroxybenzoate trace shows 4-HP6 and the 3,4-dihydroxybenzoate trace shows Q6. The latter precursor already supplies a hydroxyl group. The separate imaging experiment supplied vanillic acid. Neither experiment tracks release of a methoxyphenol. |
| coq4-tracer-identity | CHEBI:74460 https://www.ebi.ac.uk/chebi/CHEBI:74460; ChEBI 255, identities, CHEBI:74460, label, related synonym, formula and InChIKey. | supports | ChEBI lists clioquinol as a related synonym of 5-chloro-7-iodoquinolin-8-ol. The neutral compound has formula C9H5ClINO and InChIKey QCDFBFJGMNKBDO-UHFFFAOYSA-N. |
| coq4-tracer-pools | CHEBI:74460 https://www.ebi.ac.uk/chebi/CHEBI:74460; ChEBI 255, identities, CHEBI:28711, CHEBI:61473, CHEBI:52971 and CHEBI:52970, labels and formulae. | supports | The quinones DMQ6 and Q6 have formulae C38H56O3 and C39H58O4. Their corresponding reduced forms each have two more hydrogens. The measured quinone pools cannot specify the redox state at an enzyme active site. |
| coq4-tracer-early | CHEBI:74460 https://www.ebi.ac.uk/chebi/CHEBI:74460; ChEBI 255, identities, CHEBI:84492 and CHEBI:57916, labels, charges and formulae. | supports | The HHB node denotes the singly charged benzoate C37H53O3 with a six-unit prenyl chain. The methoxylated acid anion C38H55O4 is a different intermediate. |
| coq4-tracer-tracer | PMID:43226778 https://journals.asm.org/doi/full/10.1128/aac.01265-26; Results, Clioquinol blocks CoQ synthesis, first paragraph and Figure 5 legend. | supports | Lohse and colleagues measured incorporation from ring-labeled 4-hydroxybenzoate into lipids in whole S. cerevisiae cells over five hours. Tandem mass spectrometry distinguished labeled and unlabeled pools. The six labeled ring carbons exclude the carboxyl carbon. |
| coq4-tracer-controls | PMID:43226778 https://journals.asm.org/doi/full/10.1128/aac.01265-26; Figure 5 legend, experimental comparisons, panel definitions and error bars. | supports | The authors describe triplicate cultures, an ethanol control for the precursor and a DMSO control for clioquinol. They report means and standard deviations. Panels C and F sum the two isotopic pools of Q6 and DMQ6. Panel G reports labeled HHB only. |
| coq4-tracer-hhb | PMID:43226778 https://journals.asm.org/doi/full/10.1128/aac.01265-26; Results following Figure 5, panel G comparison with the untreated control. | supports | Clioquinol treatment increased accumulation of ring-labeled 3-hexaprenyl-4-hydroxybenzoic acid. The endpoint shows that the early prenylated acid still formed. Its abundance also depends on onward consumption. |
| coq4-tracer-deletion | PMID:43226778 https://journals.asm.org/doi/full/10.1128/aac.01265-26; Results following Figure 5, panel G comparison with the coq4 deletion. | supports | Yeast lacking COQ4 also accumulated ring-labeled HHB in the absence of clioquinol. This comparison identifies a common pool response. It does not identify HHB as a direct substrate of Coq4. |
| coq4-tracer-dmq | PMID:43226778 https://journals.asm.org/doi/full/10.1128/aac.01265-26; Figure 5D–F and first paragraph following the legend. | supports | With clioquinol, the authors observed less newly labeled DMQ6 and less total DMQ6. The unlabeled DMQ6 pool increased relative to the untreated control. These changes have opposite signs for the two isotope classes. |
| coq4-tracer-q | PMID:43226778 https://journals.asm.org/doi/full/10.1128/aac.01265-26; Figure 5A–C and results immediately preceding the legend. | supports | The authors report a 300-fold reduction in newly labeled Q6 with clioquinol and a decrease in total Q6. The unlabeled fraction exceeded 99% with treatment and accounted for 12% in the control. A change in fraction alone cannot establish turnover. |
| coq4-tracer-interpretation | PMID:43226778 https://journals.asm.org/doi/full/10.1128/aac.01265-26; Results following Figure 5, interpretation of the three measured lipid pools. | context_only | The authors propose impairment of the CoQ biosynthetic complex. Accumulation of labeled HHB together with lower labeled DMQ6 and Q6 points to impaired processing before the late Coq7 reaction. These endpoints do not identify a molecular target. |
| q6-hydroquinone-constitution | PubChem:4561 https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/4561/property/Title,IUPACName,MolecularFormula,InChIKey/JSON; PropertyTable.Properties[0], CID, IUPACName, MolecularFormula and InChIKey. | supports | CID 4561 has one six-unit prenyl chain on benzene-1,4-diol. Its formula is C36H54O2 and its InChIKey is GYXOFGKCNHUEPR-UHFFFAOYSA-N. It leaves double bond geometry unspecified. The 1,2-diol is a different compound with the same formula. |
| q6-hydroquinone-mass | PMID:20534343 https://europepmc.org/article/MED/20534343; Results, Gal-YAH1 extracts, Figure 5A–C and discussion of Figure S3, manuscript pp. 11–12. | supports | The purified 800 s peak gave a protonated ion at m/z 519.41962. Fragmentation supported a hexaprenyl chain. The authors used the optical spectrum and mutant comparisons to assign 3-hexaprenyl-4-hydroxyphenol (4-HP). Mass alone cannot place the hydroxyl groups. |
| q6-hydroquinone-feeding | PMID:20534343 https://europepmc.org/article/MED/20534343; Figure 5C and corresponding Results, separate precursor additions. | supports | In Yah1-depleted cells, added 4-hydroxybenzoate increased the hydroxyphenol and decreased the aminophenol. Adding para-aminobenzoate had the opposite effect. The pool shifts do not identify the enzyme that installs the oxygen at C1. |
| q6-hydroquinone-ion | PMID:21944752 https://europepmc.org/article/MED/21944752; Results on Figure 2A and B. Figure S1C and Table S1. | supports | With 4-hydroxybenzoate, 4-HP appeared in cells lacking Coq6 with extra Coq8 and in cells expressing Coq6 G386A N388D. The authors report the transition 519.3 to 123 without showing the mass spectra. The structure drawn in Figure 2A has hydroxyls opposite one another. |
| q6-hydroquinone-spectrum | PMID:21944752 https://europepmc.org/article/MED/21944752; Figure S1B and legend, purified 4-HP and 4-AP. | supports | With precolumn potentials of +550 and −500 mV, the reported maxima for oxidized and reduced 4-HP were 248 and 294 nm. The corresponding maxima for the amino analog were 257 and 301 nm. These spectra distinguish the isolated compounds under imposed redox conditions. |
| q6-hydroquinone-tracer | PMID:22593570 https://doi.org/10.1074/jbc.M112.360354; Figure 8B and D, labeled 4-hydroxybenzoate versus labeled para-aminobenzoate, and Figure 5 labeling protocol. | supports | With extra Coq8, the coq6 and coq9 deletions both gave a 525.4 to 129.0 transition at 2.66 min after feeding ring-labeled 4-hydroxybenzoate. The 2.86 min signal in the other feeding condition coincides with the labeled aminophenol transition at 524.4 to 128.0. |
| q6-hydroquinone-guard | PMID:22593570 https://doi.org/10.1074/jbc.M112.360354; Experimental Procedures, HPLC-ECD and separate RP-HPLC-MS/MS sections. Figure 8A–C. | context_only | A guard cell at +650 mV oxidized hydroquinones before electrochemical analysis. Panel A labels the oxidized form of 4-HP. The mass spectrometry trace in B depicts the diol. The two methods cannot determine the ratio of these forms in intact mitochondria. |
| q6-hydroquinone-labeled | PMID:22593570 https://doi.org/10.1074/jbc.M112.360354; Figures 1 and 8B–C. Ring numbering and the coq9 deletion with extra Coq8. | supports | The assigned 4-HP retains the six labeled ring carbons and has oxygen at C1 without a C5 substituent. The same background also produced labeled DMQ6. Neither peak establishes that one compound becomes the other. |
| q6-hydroquinone-flxStrain | PMID:21944752 https://europepmc.org/article/MED/21944752; Figure 2C and legend, supplemental Table S1. | context_only | The FLX1 deletion carried FLX1::kanMX4. The comparison included an episomal FAD1 construct. Cells grew on glucose with or without 100 µM added precursor. The traces represent extracts from 4 mg of mutant cells and 1 mg of wild-type cells. |
| q6-hydroquinone-flxPool | PMID:21944752 https://europepmc.org/article/MED/21944752; Figure 2C, separate 4-HB and pABA traces, and corresponding Results. | supports | Yeast lacking Flx1 had markedly less Q6. The authors assigned the accumulating peak with 4-hydroxybenzoate to 4-HP and the earlier peak with para-aminobenzoate to 4-AP. The mutant still formed a ring product with a C1 oxygen despite poor C5 modification. |
| q6-hydroquinone-rescue | PMID:21944752 https://europepmc.org/article/MED/21944752; Figure 2C, flx1 deletion with and without episomal FAD1 in the 4-HB condition. | supports | Extra Fad1 restored a large Q6 peak in the FLX1 deletion. The authors still detected 4-HP. The nearby DMQ6 and 4-HP peaks and the unequal loads for the wild-type and mutant traces preclude a quantitative estimate of complete rescue. |
| q6-hydroquinone-residual | PMID:21944752 https://europepmc.org/article/MED/21944752; Figure S4B, Gal-YAH1 with episomal FAD1 or vector, and Discussion. | supports | In the separate 24 h glucose experiment with 1 mM 4-hydroxybenzoate, extra Fad1 did not restore Q6 synthesis in Yah1-depleted cells. The traces show residual Q6 and a prominent 4-HP peak. The experiment used a different strain and precursor concentration from Figure 2C. |
| q6-hydroquinone-bypass | PMID:21944752 https://europepmc.org/article/MED/21944752; Figure S3A and D, legend and Results on vanillic acid. | supports | With 1 mM vanillic acid, which already carries a methoxy group, Q6 in the FLX1 deletion reached about 70% of the wild-type level on the same medium. The authors normalized the chromatographic measurements with Q4 and reported standard deviations for three replicates. |
| q6-hydroquinone-fadId | UniProtKB:P38913 https://rest.uniprot.org/uniprotkb/P38913.json; Reviewed entry, genes[0], sequence, SGD cross-reference and catalytic activity. | supports | P38913 is the 306-residue S288C Fad1 protein from YDL045C, SGD S000002203. The reviewed entry links FAD synthesis to RHEA:17237 and assigns RHEA:17238 as the physiological direction. |
| q6-hydroquinone-flxId | UniProtKB:P40464 https://rest.uniprot.org/uniprotkb/P40464.json; Reviewed entry, genes[0], sequence, SGD cross-reference and comments on location and function. | supports | P40464 maps the 311-residue S288C Flx1 protein to YIL134W and SGD S000001396. The entry annotates a mitochondrial inner membrane protein and proposes import of FAD. The direction of this annotation differs from a study of isolated mitochondria. |
| q6-hydroquinone-flxGenetics | PMID:8631763 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=8631763&amp;retmode=xml; PubMed abstract, G178 complementation, flavin pools and membrane vesicles. | supports | FLX1 mutations accounted for the low mitochondrial FAD to FMN ratio in G178 mutants. Membrane vesicles from wild-type cells showed more efficient FAD flux. The proposed import model relied in part on the inability to detect mitochondrial FAD synthetase activity. |
| q6-hydroquinone-export | PMID:14555654 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=14555654&amp;retmode=xml; PubMed abstract, coupled mitochondria from the flx1 deletion and wild type. | supports | Mitochondria lacking Flx1 lost FAD export while retaining uptake of riboflavin, FAD and FMN and synthesis of FAD from riboflavin. The authors also found less succinate dehydrogenase flavoprotein. This experiment did not measure FAD loading of Coq6. |
| q6-hydroquinone-synthetase | PMID:7799934 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=7799934&amp;retmode=xml; PubMed abstract, multicopy suppression and activity in S. cerevisiae. | supports | Extra copies of FAD1 partially corrected the respiratory defect in group G178 by extragenic suppression. Yeast carrying the multicopy plasmid had more FAD synthetase activity. The authors assigned the adenylation of FMN to Fad1. |
| q6-hydroquinone-fractions | PMID:34575116 https://pmc-oa-opendata.s3.amazonaws.com/PMC8470081.1/PMC8470081.1.xml; Methods, K26 strain. Results on natural Fad1p, Figure 3a. | supports | After 5 h of growth, native Fad1 was detectable in cytoplasmic fractions of CEN.PK113-13D. The mitochondrial fraction gave a clear signal on ethanol and a weaker one on glycerol. The authors described a low signal on glucose and none on galactose. Some actin accompanied the mitochondrial fraction. |
| q6-hydroquinone-dual | UniProtKB:P38913 https://rest.uniprot.org/uniprotkb/P38913.json; Comments on subcellular location, cytosol SL-0091 and mitochondrion SL-0173. | context_only | The entry cites the native fractionation study for both cytosolic and mitochondrial pools of Fad1. These annotations do not quantify either pool in the glucose-grown FLX1 deletion. |
| q6-hydroquinone-equation | RHEA:17238 https://www.rhea-db.org/rhea/17238; Directional reaction 17238, master 17237, left and right participants and coefficients. | supports | FMN(3−), ATP(4−) and one hydron yield FAD(3−) and diphosphate(3−). All coefficients are one. Both sides carry charge −6. The equation specifies ionic forms for the graph. The assay does not independently measure proton transfer. |
| q6-hydroquinone-fmn | RHEA:17238 https://www.rhea-db.org/rhea/17238; Rhea RDF side 17237_L, contains1 and compound accession CHEBI:58210. | supports | The input side contains one CHEBI:58210 with formula C17H18N4O9P and charge -3. The reviewed yeast Fad1 reaction uses the same compound identifier. |
| q6-hydroquinone-atp | RHEA:17238 https://www.rhea-db.org/rhea/17238; Rhea RDF side 17237_L, contains1 and compound accession CHEBI:30616. | supports | The input side contains one CHEBI:30616 with formula C10H12N5O13P3 and charge -4. The reviewed yeast Fad1 reaction uses the same compound identifier. |
| q6-hydroquinone-proton | RHEA:17238 https://www.rhea-db.org/rhea/17238; Rhea RDF side 17237_L, contains1 and compound accession CHEBI:15378. | supports | The input side contains one CHEBI:15378 with formula H and charge 1. The reviewed yeast Fad1 reaction uses the same compound identifier. |
| q6-hydroquinone-product | RHEA:17238 https://www.rhea-db.org/rhea/17238; Rhea RDF side 17237_R, contains1 and compound accession CHEBI:57692. | supports | The output side contains one CHEBI:57692 with formula C27H30N9O15P2 and charge -3. The reviewed yeast Fad1 reaction uses the same compound identifier. |
| q6-hydroquinone-ppi | RHEA:17238 https://www.rhea-db.org/rhea/17238; Rhea RDF side 17237_R, contains1 and compound accession CHEBI:33019. | supports | The output side contains one CHEBI:33019 with formula HO7P2 and charge -3. The reviewed yeast Fad1 reaction uses the same compound identifier. |
| q6-hydroquinone-dual-fig3 | https://pmc-oa-opendata.s3.amazonaws.com/PMC8470081.1/life-11-00967-g003.jpg; Bruni et al. Figure 3a and b. Mito, Cyt and Sphero lanes. | context_only | The ethanol mitochondrial lane has a clear Fad1 band. Actin is detectable in mitochondrial lanes. The galactose mitochondrial lane lacks a distinct Fad1 band despite high succinate dehydrogenase activity in the lower panel. The activity comparison measures another protein. |
| q6-hydroquinone-5353837 | https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/5353837/property/Title,IUPACName,MolecularFormula,InChIKey/JSON; CID 5353837, IUPACName and InChIKey. | context_only | This 1,4-diol shares the connectivity of CID 4561 but assigns five E double bonds. The mass, ring label and absorbance comparisons do not independently determine that geometry. |
| q6-hydroquinone-10459220 | https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/10459220/property/Title,IUPACName,MolecularFormula,InChIKey/JSON; CID 10459220, MolecularFormula and IUPACName. | context_only | The chain with specified E geometry also occurs on a 1,4-dione. Its formula is C36H52O2. The yeast mass assigned to the reduced compound cannot establish the abundance of the dione in cells. |
| q6-hydroquinone-85148760 | https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/85148760/property/Title,IUPACName,MolecularFormula,InChIKey/JSON; CID 85148760, MolecularFormula and IUPACName. | context_only | The corresponding 1,4-dione without specified chain geometry has two fewer hydrogens than CID 4561. Oxidation in the guard cell prevents using peak area to infer the original redox distribution. |
| q6-hydroquinone-5280824 | https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/5280824/property/Title,IUPACName,MolecularFormula,InChIKey/JSON; CID 5280824, IUPACName and InChIKey. | context_only | This record matches the ChEBI 1107 key LXZAKEGPNJYZBT-LSRIWWPWSA-N. It describes a 1,2-diol, which places the hydroxyls on adjacent ring carbons. The 4-HP structure in the yeast figures places them opposite one another. |
| q6-hydroquinone-440790 | https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/440790/property/Title,IUPACName,MolecularFormula,InChIKey/JSON; CID 440790, IUPACName and MolecularFormula. | context_only | Removing the double bond stereochemistry from the 1,2-diol still gives a different ring substitution pattern. It shares formula C36H54O2 with the 1,4-diol. |
| q6-hydroquinone-57346794 | https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/57346794/property/Title,IUPACName,MolecularFormula,InChIKey/JSON; CID 57346794, Title, IUPACName and InChIKey. | context_only | The title Hexaprenylhydroquinone can mislead. This record has two ether-linked and four carbon-linked short prenyl groups. The original yeast report supports a single six-unit chain. |
| grx5-yah1-identity | UniProtKB:Q02784 https://rest.uniprot.org/uniprotkb/Q02784.json; UniProtKB Q02784, genes, organism, SGD cross-reference and transit peptide feature. | supports | The reviewed S288C record identifies GRX5 as YPL059W, SGD S000005980. It assigns residues 1–29 of the 150-residue precursor to a mitochondrial targeting peptide. The feature cites PMID 11950925. |
| grx5-yah1-tag | PMID:11950925 https://doi.org/10.1091/mbc.01-10-0517; Table 1, MML235, and Plasmids, p. 1110. Figure 2C and caption, p. 1113. | supports | The authors integrated a GRX5 construct under its own promoter in W303-1B. The construct carried three C-terminal HA epitopes. They used anti-HA to detect Grx5 in fractions from MML235. |
| grx5-yah1-matrix | PMID:11950925 https://doi.org/10.1091/mbc.01-10-0517; Figure 2A and C and accompanying results on pp. 1113–1114. | supports | The full-length construct gave a Grx5 signal in the matrix fraction. Removing the first eight residues shifted the signal to the postmitochondrial supernatant. Independent N-terminal sequencing of overproduced mature Grx5 placed the start at residue 30. |
| grx5-yah1-markers | PMID:11950925 https://doi.org/10.1091/mbc.01-10-0517; Figure 2C, lane labels and legend on p. 1113. | context_only | The matrix markers were pyruvate and α-ketoglutarate dehydrogenases. Cytochrome b₂ marked the intermembrane space. The displayed marker lanes concern MML266, the targeting mutant. The authors report similar results for MML235. |
| grx5-yah1-depletion | PMID:40074084 https://pmc.ncbi.nlm.nih.gov/articles/PMC12004709/; Experimental procedures, yeast strains and growth conditions. Results for Figures 1 and 3. | supports | The authors replaced the native GRX5 or ISA1 promoter with the GAL1 promoter in BY4741. They isolated mitochondria after growth under repressing conditions. The comparisons concern depletion of the endogenous proteins. |
| grx5-yah1-strains | DOI:10.1016/j.jbc.2025.108391 https://pmc-oa-opendata.s3.amazonaws.com/PMC12004709.1/mmc1.pdf; Table S1, p. 9, DP 547, DP 3505 and DP 3504. | context_only | The strain table assigns DP 547 to wild-type BY4741, DP 3505 to Gal-Grx5 and DP 3504 to Gal-Isa1. The promoter replacements affect separate strains. |
| grx5-yah1-precursor | PMID:40074084 https://pmc.ncbi.nlm.nih.gov/articles/PMC12004709/; Experimental procedures, mitochondrial precursor proteins. Results preceding Figure 3. | supports | The authors expressed full-length Yah1 with its targeting sequence and a C-terminal His₆ tag in bacteria. They used urea-solubilized apoprotein for import. Endogenous Yah1 labeling was below detection in this assay. |
| grx5-yah1-label | PMID:40074084 https://pmc.ncbi.nlm.nih.gov/articles/PMC12004709/; Figure 3A, lanes 1–6, and accompanying results on loading of imported ferredoxin. | supports | After addition of either amount of the Yah1 precursor, wild-type yeast mitochondria gave a strong sulfur-35 signal in the band assigned to mature Yah1. Grx5-depleted mitochondria gave a much weaker signal. The band depended on addition of the precursor. |
| grx5-yah1-isa | PMID:40074084 https://pmc.ncbi.nlm.nih.gov/articles/PMC12004709/; Figure 3B, lanes 2–3 and 5–6, compared with Figure 3A. | supports | Isa1 depletion left strong labeling of imported Yah1 despite severely reduced labeling of endogenous aconitase. Grx5 depletion impaired both signals. The two reporters acquire different classes of iron–sulfur cluster. |
| grx5-yah1-stage | PMID:40074084 https://pmc.ncbi.nlm.nih.gov/articles/PMC12004709/; Results for Figure 3 and proposed trafficking scheme in Figure 8B. | context_only | The authors place Grx5 upstream of cluster acquisition by mitochondrial Yah1. The arrow from Grx5 to Yah1 in the scheme proposes a route. The labeling experiment does not isolate a transfer between purified Grx5 and Yah1. |
| grx5-yah1-potential | DOI:10.1016/j.jbc.2025.108391 https://pmc-oa-opendata.s3.amazonaws.com/PMC12004709.1/mmc1.pdf; Figure S6, p. 7, lanes 1–3 and printed relative intensities. | supports | With precursor present, valinomycin and CCCP reduced the relative Yah1 signal from 100 to 1 and 3, respectively. The corresponding aconitase signals were 100, 95 and 88. Loss of precursor import can therefore suppress Yah1 labeling despite continued cluster assembly on aconitase. |
| grx5-yah1-recipe | DOI:10.1016/j.jbc.2025.108391 https://pmc-oa-opendata.s3.amazonaws.com/PMC12004709.1/mmc1.pdf; Figure S6, p. 7, precursor and nucleotide conditions. | supports | The mitochondrial assay used the His₆-tagged Yah1 precursor, sulfur-35 from cysteine, iron, ATP, GTP and NADH. GTP was present at 1 mM in every lane. This control varied membrane potential, so it cannot establish nucleotide dependence on its own. |
| grx5-yah1-gtp | PMID:18029354 https://pubmed.ncbi.nlm.nih.gov/18029354/; Abstract, final sentences on import of purified apoferredoxin and the proposed common step. | supports | Amutha and colleagues report GTP-dependent cluster acquisition by purified apoferredoxin after import into isolated yeast mitochondria. They suggest a step shared with aconitase maturation. The abstract does not identify the immediate GTP user. |
| grx5-yah1-grximport | DOI:10.1016/j.jbc.2025.108391 https://pmc-oa-opendata.s3.amazonaws.com/PMC12004709.1/mmc1.pdf; Figure S5, p. 6, mature Grx5 signal in lanes 1–6. | context_only | Mitochondria from both preparations processed radiolabeled Grx5 precursor. The mature Grx5 signal was weaker in depleted mitochondria at each time. This test followed Grx5 protein and supplies no measurement of how much Yah1 entered those mitochondria. |
| grx5-yah1-fraction | PMID:40074084 https://pmc.ncbi.nlm.nih.gov/articles/PMC12004709/; Experimental procedures, cytoplasmic apoproteins, and Figure 7A. | context_only | Adding Grx5 precursor increased labeling of the cytoplasmic Yah1 reporter lacking 60 N-terminal residues. The authors analyzed the supernatant after removing mitochondria. This rescue concerns a different reporter from the mitochondrial pellet assay. |
| grx5-yah1-grx5-f3 | PMID:40074084 https://pmc-oa-opendata.s3.amazonaws.com/PMC12004709.1/gr3.jpg; Figure 3, printed intensities for Yah1 in panels A and B. | context_only | At the two precursor amounts the wild-type and Grx5-depleted lanes read 75 and 100 versus 5 and 10. In panel B the wild-type and Isa1-depleted lanes read 65 and 100 versus 95 and 120. These are relative signal intensities within each panel. |
| grx5-yah1-grx5-f7 | PMID:40074084 https://pmc-oa-opendata.s3.amazonaws.com/PMC12004709.1/gr7.jpg; Figure 7A, supernatants in lanes 1–3. | context_only | The truncated reporter intensities are 0 without reporter, 34 with reporter and 100 with reporter plus Grx5 precursor. All three lanes used cytoplasm and mitochondria depleted of Grx5. The restored signal is in the supernatant. |
| grx5-yah1-grx5-f8 | PMID:40074084 https://pmc-oa-opendata.s3.amazonaws.com/PMC12004709.1/gr8.jpg; Figure 8A, mitochondrial [2Fe-2S] column, and Figure 8B. | context_only | The summary rates the Grx5 depletion response at one plus and the Isa1 depletion response at four. The Isa2 and Iba57 entries are marked ND in this column. Panel B depicts a proposed transfer to Yah1. |
| coq4-rescue-deletion | PMID:18474229 https://pmc.ncbi.nlm.nih.gov/articles/PMC4345104/; PMC4345104, Methods P13 and P19–P20, Results P26. | supports | The authors used BY4741 COQ4::KanMX6 and compared empty pYES2.1 with the yeast and human COQ4 constructs. Methods identify genomic DNA as the source of the intronless yeast gene. The recombinant genes were expressed in galactose before transfer to glycerol medium. |
| coq4-rescue-assay | PMID:18474229 https://pmc.ncbi.nlm.nih.gov/articles/PMC4345104/; PMC4345104, Figure 3C caption and Methods P20. | supports | The authors extracted lipids from mitochondria of cells grown on glycerol. They separated and quantified the quinones by HPLC with electrochemical detection. The caption reports means and standard deviations from at least three determinations. |
| coq4-rescue-growth | DOI:10.1016/j.bbrc.2008.04.172 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b850/4345104/9c6c380b5e53/nihms544874f3.jpg; PMC4345104, Figure 3A and B, glycerol plates and liquid growth curves. | supports | Both yeast and human COQ4 supported colony growth. In liquid medium the yeast construct rose above the human construct, and the empty vector remained near baseline. The curves report optical density at 660 nm. |
| coq4-rescue-q | DOI:10.1016/j.bbrc.2008.04.172 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b850/4345104/9c6c380b5e53/nihms544874f3.jpg; PMC4345104, Figure 3C, black Q6 bars, pmol per mg protein. | supports | The Q6 bar for the yeast COQ4 construct lies below BY4741 and above the human construct. The empty vector has no visible Q6 bar. This comparison measures the mitochondrial pool and gives no detection limit. |
| coq4-rescue-dmq | DOI:10.1016/j.bbrc.2008.04.172 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b850/4345104/9c6c380b5e53/nihms544874f3.jpg; PMC4345104, Figure 3C, open DMQ6 bars, pmol per mg protein. | supports | The DMQ6 bar is highest for BY4741, lower for the yeast COQ4 construct and lower again for the human construct. There is no visible DMQ6 bar for the empty vector. The graph does not measure the rate of DMQ6 formation. |
| coq4-rescue-extent | PMID:18474229 https://pmc.ncbi.nlm.nih.gov/articles/PMC4345104/; PMC4345104, Results P27 and Figure 3C caption. | context_only | The authors describe DMQ levels in the complemented strains as similar to wild type. They report no complementation by human isoform 2 and show no data for that comparison. The caption gives no equivalence test. |
| coq4-rescue-strain | hdl:11577/3469813 https://hdl.handle.net/11577/3469813; Sections 3.3.2–3.3.3 and Figure 3.5 caption, W303 MATa comparison. | supports | Calderan reports difficulty reproducing the earlier GAL expression result. In W303 lacking COQ4, yeast COQ4 on low-copy pCM189 rescued respiratory growth. Human COQ4 on the same vector did not. The controls included the parent, the deletion and the empty vector. |
| coq4-rescue-junction | hdl:11577/3469813 https://hdl.handle.net/11577/3469813; Section 3.3.3, description of yMTShCOQ4 across the page break and Figure 3.5 caption. | context_only | The hybrid fused yeast Coq4 residues 1–86 to human COQ4 residues 42–265. The hybrid alone did not restore growth on glycerol in the W303 deletion. |
| coq4-rescue-extra | hdl:11577/3469813 https://hdl.handle.net/11577/3469813; Section 3.3.4 and Figure 3.6A–B caption. | supports | With extra yeast Coq8 from pRS423, the hybrid partially restored respiratory growth. Human COQ4 without the yeast targeting segment still failed. Yeast Coq4 served as a positive control. The assembly diagram in panel A is a model. |
| coq4-rescue-termini | hdl:20.500.12608/122118 https://hdl.handle.net/20.500.12608/122118; English abstract, comparison of five yeast–human COQ4 hybrids. | context_only | Crivellari reports that replacing the human C terminus with the yeast segment prevented complementation. A yeast N terminus allowed partial rescue. A revised junction retaining a complete human helical domain restored respiratory growth without extra Coq8. The abstract gives no residue numbers. |
| coq4-rescue-plasmids | PMID:38295803 https://europepmc.org/article/MED/38295803; PMC7616408, plasmid construction, yeast complementation assay and Key Resources Table, pCM189 entries. | context_only | The W303 deletion carried pRS423-yCOQ8. The authors name pCM189_COQ4 from Mero et al. as the parent of pCM189_COQ4D164A. Those entries do not specify the N-terminal junction. They cannot identify this construct with a particular thesis hybrid. |
| coq1-chain-gene | UniProtKB:P18900 https://rest.uniprot.org/uniprotkb/P18900.json; P18900, #/genes/0, #/organism/taxonId, #/sequence/length and #/uniProtKBCrossReferences/21. | supports | The reviewed S288C protein has 473 residues. COQ1 at YBR003W maps to SGD S000000207. The entry identifies the yeast reference sequence. The fusion construct came from another strain. |
| coq1-chain-role | UniProtKB:P18900 https://rest.uniprot.org/uniprotkb/P18900.json; P18900, #/comments/0, #/comments/2 and #/comments/4. | supports | The entry assigns Coq1 to polyisoprenoid chain assembly for ubiquinone and places it peripherally on the matrix side of the mitochondrial inner membrane. The function comment gives a range of chain lengths across species. |
| coq1-chain-metal | UniProtKB:P18900 https://rest.uniprot.org/uniprotkb/P18900.json; P18900, #/comments/1/cofactors/0 and #/comments/1/note. | context_only | UniProt lists magnesium and proposes two ions per subunit with ECO:0000250. This annotation rests on sequence similarity. |
| coq1-chain-in | RHEA:27559 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142, 27560 substrates, 27559_L, contains3 and contains1. | supports | Compound 4425 supplies three isopentenyl diphosphates (CHEBI:128769). Compound 1582 supplies one (2E,6E)-farnesyl diphosphate (CHEBI:175763). These coefficients describe the complete elongation. |
| coq1-chain-out | RHEA:27559 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142, 27560 products, 27559_R, contains1 and contains3. | supports | The equation yields one all-trans-hexaprenyl diphosphate (compound 4469, CHEBI:58179) and three diphosphates (compound 2106, CHEBI:33019). The equation does not specify free intermediate pools. |
| coq1-chain-ipp | CHEBI:128769 https://www.ebi.ac.uk/chebi/CHEBI:128769; ChEBI 255, CHEBI:128769, label, empirical formula and charge. | supports | The five-carbon isopentenyl diphosphate ion has formula C5H9O7P2 and charge −3. Three such units supply the additional fifteen carbons. |
| coq1-chain-fpp | CHEBI:175763 https://www.ebi.ac.uk/chebi/CHEBI:175763; ChEBI 255, CHEBI:175763, label, empirical formula and charge. | supports | The 2-trans,6-trans isomer of farnesyl diphosphate has formula C15H25O7P2 and charge −3. Together with three isopentenyl diphosphates it balances the products at C30H52O28P8 and total charge −12. |
| coq1-chain-fusion | PMID:18540885 https://ir.lib.shimane-u.ac.jp/52614/files/255; Results on COQ1 cDNA, p. 6, and plasmid construction and expression, pp. 15–16. | supports | The authors sequenced COQ1 cDNA from S. cerevisiae W3031A. They expressed full-length Coq1 with a GST tag from pGEX-COQ1 in E. coli. KO229 carries a disruption of the bacterial ispB gene. |
| coq1-chain-assay | PMID:18540885 https://ir.lib.shimane-u.ac.jp/52614/files/255; Materials, p. 14, synthase assay, p. 17, and Figure 7B legend, p. 26. | supports | The crude extract assay supplied all-E-farnesyl diphosphate and radiolabeled isopentenyl diphosphate in the presence of magnesium. The authors hydrolyzed the products with acid phosphatase before separating the labeled alcohols by reversed-phase thin-layer chromatography. |
| coq1-chain-lane | PMID:18540885 https://ir.lib.shimane-u.ac.jp/52614/files/255; Figure 7B, lanes 1, 2 and 4 on p. 33, with Results on pp. 10–11. | supports | The main product in the KO229 extract expressing GST-Coq1 alone was the C30 alcohol after hydrolysis. The DH5α control gave a C40 band and DH5α expressing the fusion showed both. The C30 readout distinguishes chain length without measuring intact diphosphate. |
| coq1-chain-hosts | PMID:18540885 https://ir.lib.shimane-u.ac.jp/52614/files/255; Figure 7A and 7B, legend and Results on the Coq1–Dps1 pair. | context_only | In fission yeast LA1 expressing both budding yeast Coq1 and fission yeast Dps1, the authors detected a C50 alcohol after hydrolysis. This mixed preparation differs from the single yeast protein expressed in the bacterial comparison. The faint C50 band is in Figure 7B lane 3, cited as Figure 8B in the Results. |
| coq1-chain-mutants | PMID:2198286 https://pubmed.ncbi.nlm.nih.gov/2198286/; Results on the mutant screen, p. 13160, compared with Figure 2B,C and its caption. | context_only | The Results assign C33 to loss of aromatic transfer (B) and C296 to loss of chain elongation with residual diprenyl product (C). The plotted profiles match those product descriptions. The caption labels B as C296 and C as C33. Separate complementation experiments distinguish the two defects. |
| coq1-chain-restore | PMID:2198286 https://pubmed.ncbi.nlm.nih.gov/2198286/; Figure 3A–C, Figure 4 and Results on C296-LH3 complementation, p. 13160. | supports | The C296-LH3 membrane fraction yielded a diprenyl hydroxybenzoate. With the yeast genomic insert in pG3/T1, the six-unit aromatic product reappeared and the cells regained growth on glycerol. The authors mapped complementation to a fragment with a 473-residue open reading frame. |
| coq1-chain-coupled | PMID:2198286 https://pubmed.ncbi.nlm.nih.gov/2198286/; Figure 1B,D on p. 13159 and Discussion on p. 13162. | supports | With geranyl diphosphate and labeled 4-hydroxybenzoate, omission of isopentenyl diphosphate left the short product. The authors suggest coupling because they did not observe a triprenyl aromatic product in this experiment. They did not isolate a channel between the enzymes. |
| coq1-chain-second | PMID:1740455 https://pubmed.ncbi.nlm.nih.gov/1740455/; Figure 5A–C and Results on the C33 transformant, p. 4132. | supports | Wild-type mitochondrial membranes gave two labeled aromatic products. C33-U1 lacked both peaks. C33-U1/ST4 carrying the COQ2 fragment recovered both. The separate short-chain product distinguishes aromatic transfer from the requirement for chain elongation. |
| coq1-chain-fraction | PMID:15548532 https://doi.org/10.1074/jbc.M411527200; Figure 3a,b, p. 2678, fractionation and marker immunoblots. | supports | Coq1 followed purified yeast mitochondria. After swelling and sonication, it remained in the membrane pellet with cytochrome c1. Cytochrome b2 entered the intermembrane space fraction and the soluble matrix marker Hsp60 entered the supernatant. |
| coq1-chain-surface | PMID:15548532 https://doi.org/10.1074/jbc.M411527200; Figure 3c,d and Results on submitochondrial localization, p. 2678. | supports | Coq1 was protected from proteinase K in mitoplasts until detergent was added. Alkaline carbonate released Coq1 and the peripheral ATP synthase beta subunit, while cytochrome c1 remained in the pellet. These comparisons support a peripheral location facing the matrix. |
| coq1-chain-loss | PMID:15548532 https://doi.org/10.1074/jbc.M411527200; Figure 2 and Results, p. 2678, lanes W, 1, A and C. | supports | Deleting COQ1 in W303-1A reduced mitochondrial Coq3, Coq4 and Coq6 signals while Coq5 persisted. The respiratory controls lacking Atp2 or Cor1 retained the three signals. Respiratory deficiency alone does not explain the pattern. |
| coq1-chain-plasmids | PMID:15548532 https://doi.org/10.1074/jbc.M411527200; Table II and Results, p. 2679, Figure 5, lanes sc, sH and mH, and Discussion, p. 2680. | supports | The authors compared a low-copy COQ1 plasmid with low-copy and multicopy HA-tagged versions under the ADH1 promoter. The multicopy tagged construct increased Coq3, Coq4 and Coq6 signals over the low-copy tagged form. More Coq1 protein did not restore the complete wild-type pattern. |
| coq1-chain-replace | PMID:15548532 https://doi.org/10.1074/jbc.M411527200; Table II, Figure 5, lanes 5, 7, 8, 9 and 10, and Discussion on p. 2680. | supports | In the coq1 deletion, alternative prenyl synthases partly restored the other proteins. Among these replacements, pYD11 (Q10) gave the strongest Coq3 and Coq4 recovery and pYH7 (Q7) the strongest Coq6 recovery. The authors consider both the amounts and chain lengths of the lipids. |
| coq1-chain-added | PMID:15548532 https://doi.org/10.1074/jbc.M411527200; Figure 5, lanes W, Δ and Q6, pp. 2679–2680. | supports | Supplying Q6 to the coq1 deletion increased Coq3 with little effect on Coq4 or Coq6. The supplementation comparison differs from replacing the missing synthase with one that makes another chain length. |
| coq1-chain-ispb | PMID:8765142 https://pubmed.ncbi.nlm.nih.gov/8765142/; Abstract, mitochondrial targeting of bacterial IspB in yeast with or without functional COQ1. | supports | S. cerevisiae expressing targeted bacterial IspB made Q8 alongside Q6. In the COQ1-defective background the authors detected octaprenyl diphosphate synthase activity and reported only Q8. Growth on a nonfermentable carbon source recovered. |
| coq1-chain-range | PMID:9708911 https://pubmed.ncbi.nlm.nih.gov/9708911/; Abstract, expression of alternate prenyl diphosphate synthases in a S. cerevisiae COQ1 mutant. | supports | The replacements yielded yeast producing quinones spanning five to ten isoprene units. The authors report the best function for Q6 but also functional substitution by other lengths. Growth alone cannot identify the quinone species. |
| oct1-gene | Entrez:853724 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&amp;id=853724&amp;rettype=xml; Gene 853724, Gene-track, BioSource, Gene-ref, SGD and Swiss-Prot Dbtags and the nested RefSeq accession versions. | supports | The S288C gene OCT1 at YKL134C links to SGD S000001617 and UniProtKB P35999. Transcript NM_001179700.2 specifies NP_012788.2. |
| oct1-oct | UniProtKB:P35999 https://rest.uniprot.org/uniprotkb/P35999.json; P35999, genes[0], organism, sequence and UniProtKB cross-references 4, 16 and 19. | supports | The reviewed 772-residue precursor from S288C links YKL134C to NP_012788.2, GeneID 853724 and SGD S000001617. Its sequence contains histidine at position 558. |
| oct1-matrix | UniProtKB:P35999 https://rest.uniprot.org/uniprotkb/P35999.json; P35999, comments[4], subcellularLocations[0], SL-0170. Compare comments[1], EC 3.4.24.59. | supports | The entry places Oct1 in the mitochondrial matrix. It describes release of an N-terminal octapeptide during a second processing step on a subset of imported proteins. |
| oct1-activesite | UniProtKB:P35999 https://rest.uniprot.org/uniprotkb/P35999.json; P35999, features[3] and [8], position 558. Compare comments[2]. | supports | The H558R variant lacks proteolytic activity in the curated mutagenesis result. A sequence rule assigns His558 as a zinc ligand. The cofactor annotation relies on similarity. The mutation alone cannot establish the identity of the metal in the peptide assay. |
| oct1-go | GO:0034982 https://amigo.geneontology.org/amigo/term/GO:0034982; GO:0034982 and GO:0005759, rdfs:label, IAO:0000115 and ontology namespace. | supports | Mitochondrial protein processing covers peptide cleavage of mitochondrial proteins. The matrix is the space enclosed by the inner membrane. These definitions distinguish the processing event from localization of the product. |
| oct1-ref5 | UniProtKB:P49017 https://rest.uniprot.org/uniprotkb/P49017.json; P49017, genes[0], sequence 20–35 and features[0–1], MF_03191 and PRO_0000193361. | supports | The 307-residue Coq5 sequence has Phe23 and Lys31. A family rule predicts a targeting segment through residue 19 and the chain entry starts at residue 20. The tagged yeast preparations give different termini. |
| oct1-ref4 | UniProtKB:O13525 https://www.uniprot.org/uniprotkb/O13525/entry; O13525, sequence 11–26 and features[0–1], MF_03111 and PRO_0000006035. | supports | The rule-based targeting segment of the 335-residue Coq4 precursor ends at 10. The entry starts the chain at 11. The best matching sequence from tagged yeast Coq4 starts farther into the protein at Leu22. |
| oct1-tag | PMID:29220658 https://pmc.ncbi.nlm.nih.gov/articles/PMC5730362/; Figure 3A–C and STAR Methods, cloning of COQ1–10 and immunoprecipitation for Edman sequencing. | supports | The authors overexpressed individual C-terminal FLAG fusions from p416 under the GPD promoter. They isolated each tagged protein from wild type and the oct1 deletion and sequenced the N terminus of an excised band. |
| oct1-coq4 | DOI:10.1016/j.molcel.2017.11.023 https://doi.org/10.1016/j.molcel.2017.11.023; Table S4, Edman Results, rows 8–9, columns C and G–I. Figures S3B and 3B. | supports | The authors assign LILPA to both Coq4 bands in BY4742 and its oct1 deletion. Some cycles give alternative calls. The assigned sequence occurs once in the reference portion of the fusion, at Leu22. This experiment shows no eight-residue shift for Coq4. |
| oct1-coq5 | DOI:10.1016/j.molcel.2017.11.023 https://doi.org/10.1016/j.molcel.2017.11.023; Table S4, Edman Results, rows 10–11, columns C and G–I. Figures S3C and 3C. | supports | The best matches in tagged Coq5 start at Lys31 in BY4742 and Phe23 in the oct1 deletion. The calls include two unresolved cycles in wild type and one in the deletion. Each assigned stretch occurs once in the reference sequence. The intervening segment spans residues 23–30. |
| oct1-mutant | DOI:10.1016/j.molcel.2017.11.023 https://doi.org/10.1016/j.molcel.2017.11.023; Table S4, Edman Results, row 22, columns B–D and G–I. Figure S4A–B. | supports | The BY4742 sample contains Coq5-F23A with a C-terminal FLAG tag. Mixed Edman signals fit two starts, Ala23 and Lys31. The authors mark the longer form as primary. The sequencing table does not quantify the proportions. |
| oct1-peptides | DOI:10.1016/j.molcel.2017.11.023 https://doi.org/10.1016/j.molcel.2017.11.023; Figure S3F, supplemental PDF p. 5, and Figure 3D. Compare P49017 residues 23–32. | supports | The intact peptide spans Coq5 residues 23–32. The shorter peptide starts at Thr24 because it lacks Phe23. Both extend through Glu32. These peptides differ from the full-length F23A construct used in yeast. |
| oct1-recombinant | PMID:29220658 https://pmc.ncbi.nlm.nih.gov/articles/PMC5730362/; Figure 3D and STAR Methods, pVP68K cloning, expression and purification of recombinant Oct1. | supports | The authors expressed full-length yeast Oct1 and H558R in bacteria. They describe TEV cleavage followed by removal of the His-MBP tag. The cloning and expression descriptions disagree on the tag orientation, so the final recombinant termini remain uncertain. |
| oct1-activity | PMID:29220658 https://pmc.ncbi.nlm.nih.gov/articles/PMC5730362/; Figure 3D, grouped bars, and STAR Methods, fluorescence assay and subtraction of the no-enzyme control. | supports | Purified Oct1 cleaved the intact Coq5 peptide more readily than the peptide lacking Phe23. The H558R preparation gave no positive activity above background with either peptide. The signal reports separation of fluorophore and quencher. It does not identify the cleavage bond. |
| oct1-reporter | PMID:29220658 https://pmc.ncbi.nlm.nih.gov/articles/PMC5730362/; Figure 4A–B, anti-FLAG, Cit1 and actin panels. Compare the Coq5 processing results. | supports | Both tagged Coq5 forms showed mitochondrial staining. In the separate abundance comparison, F23A in wild type and unmodified-sequence Coq5 in the oct1 deletion each gave less FLAG signal relative to actin than tagged wild-type Coq5 in the parent. |
| oct1-chase | PMID:29220658 https://pmc.ncbi.nlm.nih.gov/articles/PMC5730362/; Figure 4E–F and STAR Methods, cycloheximide chase and quantification of Coq5 relative to VDAC. | supports | Endogenous Coq5 declined faster without OCT1. The panel reports half-lives near 99 minutes in the deletion and 304 minutes in wild type. The latter estimate extends beyond the 180-minute series. The authors normalized each of four biological replicates to its own starting ratio. |
| oct1-thermal | DOI:10.1016/j.molcel.2017.11.023 https://doi.org/10.1016/j.molcel.2017.11.023; Figure S4E and legend, supplemental PDF p. 6. | supports | Both purified Coq5 constructs melted near 43 °C. One retained the octapeptide and one lacked it. Both retained a serine from tag removal. These bacterial preparations do not reproduce the yeast turnover measurement. |
| oct1-rescue | PMID:29220658 https://pmc.ncbi.nlm.nih.gov/articles/PMC5730362/; Figures 4C–D and STAR Methods, COQ5 cloning, growth measurements and targeted lipid analysis. | supports | F23A supported less respiratory growth than wild-type COQ5 in the coq5 deletion. The authors specify the native-promoter p316 plasmid for growth in Figure 4C. Its use for the lipid measurements in panel D is unclear. |
| oct1-lipids | PMID:29220658 https://pmc.ncbi.nlm.nih.gov/articles/PMC5730362/; Figure 4D, F23A and empty vector relative to wild-type rescue, and targeted lipid analysis. | supports | The F23A rescue gave lower CoQ and demethoxy-CoQ signals than wild-type rescue. The early prenylated hydroxybenzoate showed no comparable decrease. In the empty-vector control the authors marked both late lipids undetected. These pool measurements do not determine the redox state at methyl transfer. |
| oct1-scheme | DOI:10.1016/j.molcel.2017.11.023 https://doi.org/10.1016/j.molcel.2017.11.023; Figure S4D, supplemental PDF p. 6, structures on either side of the question marks and the Coq5 arrow. | supports | The diagram leaves the conversion of a methoxylated benzoate into the ring diol unresolved. It places Coq5 methylation after that gap. The depicted diol and the downstream lipid measurements cannot distinguish a free phenol intermediate from a coupled C1 reaction. |
| oct1-screen | DOI:10.1016/j.molcel.2017.11.023 https://doi.org/10.1016/j.molcel.2017.11.023; Table S1, Strain Information, YKL134C. Column M of KO vs WT Resp, ΔLFQ and p-Value sheets, rows 5 and 2333. | supports | In respiratory cultures the log2 changes on OCT1 deletion were −2.11 for Coq5 and +0.11 for Coq4. The respective nominal P values were 0.0094 and 0.64. This comparison supports lower Coq5 abundance. It cannot establish equivalence for Coq4. |
| oct1-screenlipids | DOI:10.1016/j.molcel.2017.11.023 https://doi.org/10.1016/j.molcel.2017.11.023; Table S1, column M in KO vs WT Resp, ΔLFQ and p-Value sheets, rows 4091, 4112–4113 and 4143. | supports | Relative to wild type, the oct1 deletion gave log2 changes of +1.09 for 4-hydroxybenzoic acid, +2.07 for HHB6 and −6.91 for Q6. Both DMQ6 cells are blank. They give neither a concentration nor a detection limit. |
| oct1-condition | DOI:10.1016/j.molcel.2017.11.023 https://doi.org/10.1016/j.molcel.2017.11.023; Table S1, column M in KO vs WT Ferm, ΔLFQ and p-Value sheets, rows 4, 2104, 3922–3923 and 3953. Compare the respiratory sheets. | supports | With fermentation the log2 changes for Coq5, HHB6 and Q6 were −0.79, +0.64 and −3.14. The DMQ6 entries are blank. The changes for the three measured species are smaller in magnitude than in respiratory cultures. |
| oct1-hhb | PMID:29220658 https://pmc.ncbi.nlm.nih.gov/articles/PMC5730362/; Figure 2D–H and corresponding description of the Δoct1 strain. Compare Figure 4D. | supports | In the deletion screen the authors identify HHB as 3-hexaprenyl-4-hydroxybenzoate. It accumulated when OCT1 was absent while Q6 decreased. A change in the pool can reflect altered consumption or synthesis. The screen does not show Oct1 acting on HHB. |
| ermes-mdm10 | UniProtKB:P18409 https://www.uniprot.org/uniprotkb/P18409/entry; #/results/478/primaryAccession, organism/taxonId, proteinDescription/recommendedName and uniProtKBCrossReferences/0. | supports | The reviewed yeast entry P18409 identifies MDM10 (Mitochondrial distribution and morphology protein 10, SGD:S000000008) in S288C, taxon 559292. This entry supplies a reference identity for the protein. The W303 measurements concern the strains in the cited experiments. |
| ermes-mdm12 | UniProtKB:Q92328 https://www.uniprot.org/uniprotkb/Q92328/entry; #/results/3177/primaryAccession, organism/taxonId, proteinDescription/recommendedName and uniProtKBCrossReferences/0. | supports | The reviewed yeast entry Q92328 identifies MDM12 (Mitochondrial distribution and morphology protein 12, SGD:S000005369) in S288C, taxon 559292. This entry supplies a reference identity for the protein. The W303 measurements concern the strains in the cited experiments. |
| ermes-mdm34 | UniProtKB:P53083 https://www.uniprot.org/uniprotkb/P53083/entry; #/results/2109/primaryAccession, organism/taxonId, proteinDescription/recommendedName and uniProtKBCrossReferences/0. | supports | The reviewed yeast entry P53083 identifies MDM34 (Mitochondrial distribution and morphology protein 34, SGD:S000003187) in S288C, taxon 559292. This entry supplies a reference identity for the protein. The W303 measurements concern the strains in the cited experiments. |
| ermes-mmm1 | UniProtKB:P41800 https://www.uniprot.org/uniprotkb/P41800/entry; #/results/1808/primaryAccession, organism/taxonId, proteinDescription/recommendedName and uniProtKBCrossReferences/0. | supports | The reviewed yeast entry P41800 identifies MMM1 (Maintenance of mitochondrial morphology protein 1, SGD:S000003929) in S288C, taxon 559292. This entry supplies a reference identity for the protein. The W303 measurements concern the strains in the cited experiments. |
| ermes-positions | UniProtKB:Q08058 https://www.uniprot.org/uniprotkb/Q08058/entry; #/primaryAccession, genes/0, organism/taxonId and sequence/value, counting the initiating methionine as residue 1. | supports | The S288C Coq10 sequence has Leu96, Arg147 and Asn149. The experimental names refer to substitutions at these positions. This check does not establish full sequence identity in W303. |
| ermes-early | PMID:23270816 https://pubmed.ncbi.nlm.nih.gov/23270816/; Table 1, W303ΔCOQ10 and PG140/ST3. Figures 8 and 9, early growth and plasmid comparisons. | supports | The W303 deletion used coq10::HIS3. It reduced early ring incorporation from 4-hydroxybenzoate into Q6. A multicopy COQ10 plasmid improved incorporation over the empty vector. Mdm12 abundance was not the readout in these experiments. |
| ermes-alleles | PMID:32205446 https://pubmed.ncbi.nlm.nih.gov/32205446/; Table 1, W303 and BY4742 rows for the COQ10 single and COQ10 COQ11 double deletions. | supports | The W303 single and double deletions used coq10::HIS3. Table 1 lists coq10::KanMX4 for the BY4742 single deletion and coq10::HIS3 for its double deletion. The marker must be checked separately for each comparison. |
| ermes-cassette | PMID:39343004 https://pmc.ncbi.nlm.nih.gov/articles/PMC11541779/; Table 1 and Experimental procedures, Yeast strains and growth medium. Figure 5A–C and accompanying Results. | supports | In the W303 coq10::HIS3 strain the authors detected abnormal transcripts overlapping the adjacent MDM12 region. Total MDM12 read counts showed no significant difference. Interference from the marker is a proposed explanation for the protein change. The mapping experiment did not test every deletion cassette. |
| ermes-loss | PMID:39343004 https://pmc.ncbi.nlm.nih.gov/articles/PMC11541779/; Figure 2A–D, W303 crude mitochondria. Compare Figure 4A–D, including the p values in D. | supports | The COQ10 deletion lowered Mdm12 and Mmm1 relative to Mdh1 in Figure 2. Both remained low in the double deletion with COQ11. Mdm10 was preserved. In Figure 4D the two deletion means for Mdm12 were again below wild type, but the indicated comparisons both had p = 0.1. |
| ermes-constructs | PMID:39343004 https://pmc.ncbi.nlm.nih.gov/articles/PMC11541779/; Table 1 and Results on Figure 3A–C, chromosomal alleles. Figure 4A–F, W303. | supports | The authors compared chromosomal L96S and a double stop at Arg147 and Asn149, abbreviated R147*. Both retained Mdm12, Mmm1 and Mdm10 near control levels. L96S gave a reduced Coq10 band. The blot did not detect Coq10 in R147*. These blots measure abundance of three ERMES proteins, without demonstrating intact tether function. |
| ermes-readthrough | PMID:39343004 https://pmc.ncbi.nlm.nih.gov/articles/PMC11541779/; Figures 4E–F and 5A–C. Compare the Results discussion of premature stops. | supports | R147* retained roughly half the wild-type COQ10 transcript signal but lacked a detectable Coq10 band. L96S retained transcript counts near wild type. Protein turnover and the activity of a possible undetected fragment remain uncertain. |
| ermes-plates | PMID:39343004 https://pmc.ncbi.nlm.nih.gov/articles/PMC11541779/; Figure 6, W303 and BY4742 on dextrose and glycerol. Table 1 and Results on respiratory growth. | supports | The deletion, L96S and R147* all impaired growth on glycerol. Removing COQ11 improved respiratory growth in each case in both genetic backgrounds. Plate growth does not measure the rate of Q6 formation. |
| ermes-tracer | PMID:39343004 https://pmc.ncbi.nlm.nih.gov/articles/PMC11541779/; Figure 7A–C and Experimental procedures, Analysis of de novo CoQ and CoQ-intermediates by stable isotope labeling. | supports | The five-hour pulse in galactose medium used ring-labeled p-aminobenzoate (pABA). The authors measured Q6 in whole-cell extracts with a Q4 internal standard and benzoquinone treatment. The experiment did not trace 4-hydroxybenzoate or measure the mitochondrial Q6 fraction separately. |
| ermes-ring | PMID:39343004 https://pmc.ncbi.nlm.nih.gov/articles/PMC11541779/; Figure 7B–C and Results on the R147* comparison. Bars show mean and SD for triplicates. | supports | The mean labeled Q6 signal in R147* exceeded the deletion mean and fell below wild type. R147* varied widely and Figure 7B shows no significance mark for that comparison with the deletion. L96S also retained detectable labeled Q6. The data do not demonstrate equal synthesis in R147* and wild type. |
| ermes-double | PMID:39343004 https://pmc.ncbi.nlm.nih.gov/articles/PMC11541779/; Figures 6 and 7B–C. Compare Figure 11, double mutants. | supports | Despite recovery of respiratory growth after COQ11 deletion, both double mutants carrying a COQ10 point allele produced less labeled Q6 from pABA than wild type in the plotted means. Growth rescue and assembly can therefore accompany a low whole-cell labeling signal. |
| ermes-paba | PMID:39343004 https://pmc.ncbi.nlm.nih.gov/articles/PMC11541779/; Figure 8A–B, middle panels. Compare Figure 7 and Results on L96S. | supports | With pABA the L96S mutant had a higher mean labeled hexaprenylaminobenzoate signal than the deletion, with p = 0.1, and a lower mean labeled DMQ6 signal. This early amino intermediate differs from the hydroxybenzoate product tracked in the other experiment. |
| ermes-protein | PMID:39343004 https://pmc.ncbi.nlm.nih.gov/articles/PMC11541779/; Figure 9A–C, W303 crude mitochondria. Compare Figure 4D–F. | supports | The R147* samples had less Coq3, Coq4, Coq6, Coq7 and Coq9 per Mdh1 than wild type despite preserved Mdm12. Coq5 and Coq8 did not show the same reduction. The steady-state blots cannot separate effects on protein synthesis, import or degradation. |
| ermes-l96 | PMID:39343004 https://pmc.ncbi.nlm.nih.gov/articles/PMC11541779/; Figure 9A–C and legend, especially wild-type normalization in B. | supports | L96S gave especially low Coq4, Coq7 and Coq9 signals. The bars in B carry significance marks relative to wild type. In C, the corresponding double mutants lacking COQ11 had means near wild type. The plots do not supply a pairwise test for every comparison between mutant strains. |
| ermes-rise | PMID:39343004 https://pmc.ncbi.nlm.nih.gov/articles/PMC11541779/; Figure 10A–B, W303. The Mdh1 loading control also appears in Figure 9A. | supports | Coq11 abundance relative to Mdh1 rose to about three times wild type in the deletion, about 2.7 times in L96S and about twice wild type in R147*. The coq11 deletion controls lacked the band. These protein measurements do not identify a transcriptional mechanism. |
| ermes-native | PMID:39343004 https://pmc.ncbi.nlm.nih.gov/articles/PMC11541779/; Figure 11 and Results on the Coq9 immunoblots after two-dimensional native and denaturing electrophoresis. | supports | The authors detected Coq9 in large assemblies with R147*. The signal was faint in L96S and the COQ10 deletion. L96S also had very little total Coq9. The gel cannot identify catalytic activity, direct binding or the fraction of each protein engaged in assembly. |
| ermes-native11 | PMID:39343004 https://pmc.ncbi.nlm.nih.gov/articles/PMC11541779/; Figures 9C and 11, COQ11 deletions in the L96S and R147* backgrounds. | supports | Loss of COQ11 restored a conspicuous Coq9 signal in larger assemblies in L96S. Assemblies were also visible with R147* alone and with R147* plus the deletion. Restored immunoreactivity can reflect changes in both the amount and the distribution of Coq9. |
| ermes-design | PMID:30937424 https://pmc.ncbi.nlm.nih.gov/articles/PMC6441334/; Figures 1 and 2, legends and Results on the complex. See also Figure 3 legend and Stable Isotope Labeling. | supports | The authors compared W303 with separate deletions of MMM1, MDM10, MDM12 and MDM34, which encode subunits of the ER–mitochondria encounter structure (ERMES). They studied cells grown on glycerol. A deletion can change mitochondrial organization as well as the named subunit. |
| ermes-abundance | PMID:30937424 https://pmc.ncbi.nlm.nih.gov/articles/PMC6441334/; Figure 1A–B and Results comparing COQ transcripts with mitochondrial Coq proteins. | supports | COQ4 RNA rose in all four deletion strains. Mitochondrial immunoblots retained Coq4, Coq5, Coq9 and Coq10 bands in all four, including mdm12. Transcript levels alone do not explain the distribution of the proteins across complexes. |
| ermes-gel | PMID:30937424 https://pmc.ncbi.nlm.nih.gov/articles/PMC6441334/; Figure 2A–B and legend. See Results on the migration of Coq4, Coq5 and Coq9. | supports | All four ERMES deletions weakened the large mitochondrial assemblies marked by Coq4, Coq5 and Coq9. More signal appeared in smaller species. A discrete Coq4 spot marked by an asterisk is nonspecific. This comparison addresses migration after solubilization. |
| ermes-pulse | PMID:30937424 https://pmc.ncbi.nlm.nih.gov/articles/PMC6441334/; Stable Isotope Labeling, Lipid Extractions and Analysis, Figure 3B–G. Blue bars and legend. | supports | W303 whole-cell extracts were analyzed after five hours with ring-labeled 4-hydroxybenzoate. The blue bars report that tracer per unit of culture optical density. Separate red bars report pABA labeling. The authors normalized peak signals with an internal Q4 standard. |
| ermes-oxidation | PMID:30937424 https://pmc.ncbi.nlm.nih.gov/articles/PMC6441334/; Lipid Extractions and Analysis of CoQ6 and CoQ6 Intermediates. Figures 3A and 4A–F. | supports | The extraction procedure used benzoquinone to oxidize hydroquinones before mass spectrometry. Quinone signals can therefore include material that had been reduced in cells. Mitochondrial measurements used protein as the denominator and unlabeled lipids. |
| ermes-hhb | PMID:30937424 https://pmc.ncbi.nlm.nih.gov/articles/PMC6441334/; Figure 3A and C, blue bars. Compare Figure 4E. | supports | Labeled hexaprenyl-hydroxybenzoate (HHB), the prenylated product of 4-hydroxybenzoate, rose in whole cells in all four deletions. Only the mdm34 deletion gave a marked increase in the separate mitochondrial HHB comparison. Label accumulation can reflect slower consumption as well as greater input. |
| ermes-whole | PMID:30937424 https://pmc.ncbi.nlm.nih.gov/articles/PMC6441334/; Figure 3B, 13C6-4HB arm, and legend. Compare the separate pABA arm. | supports | The mean whole-cell Q6 signal from labeled 4-hydroxybenzoate rose significantly with loss of Mdm10, Mdm12 or Mdm34. The largest increase was in mdm12. The mmm1 deletion lacked a significant increase. The pABA arm showed the same pattern for Q6. |
| ermes-late | PMID:30937424 https://pmc.ncbi.nlm.nih.gov/articles/PMC6441334/; Figure 3A, E and G, blue bars and legend. | supports | Labeled DDMQ6 rose in mdm10, mdm12 and mdm34 with the 4-hydroxybenzoate tracer. Labeled DMQ6 rose significantly in mdm10 and mdm12. The increase in DMQ6 seen for mdm34 with pABA was absent with the hydroxybenzoate tracer. The arrows in panel A leave the conversion to DDMQ6 unspecified. |
| ermes-mito | PMID:30937424 https://pmc.ncbi.nlm.nih.gov/articles/PMC6441334/; Figure 4A, WT and four ERMES deletions. Compare Figure 3B. | supports | Purified mitochondria from the mmm1, mdm10 and mdm12 deletions contained less Q6 per unit of mitochondrial protein. The mdm34 deletion was near wild type. The whole-cell pulse and this steady-state comparison cannot establish export or identify an extramitochondrial destination. |
| ermes-mitodmq | PMID:30937424 https://pmc.ncbi.nlm.nih.gov/articles/PMC6441334/; Figure 4C–D, unlabeled mitochondrial lipids and legend. | supports | DMQ6 per unit mitochondrial protein declined significantly in all four mutants. None of the four differences for DDMQ6 was significant. The experiment does not identify an immediate substrate of Coq4 or distinguish consumption from redistribution. |
| ermes-foci | PMID:30937424 https://pmc.ncbi.nlm.nih.gov/articles/PMC6441334/; Figure 5A–B and legend. Quantification uses Mdm34-mCherry puncta as the denominator. | supports | The authors scored 76% of the Mdm34 puncta near Coq6-GFP and 71% near Coq9-GFP in separate comparisons, each with 100 Mdm34 puncta. Proximity cannot establish binding, transport or membership of Mdm34 in the CoQ complex. |
| ermes-foci10 | PMID:30937424 https://pmc.ncbi.nlm.nih.gov/articles/PMC6441334/; Figure 5C–D and Results on Coq6-GFP intensity. Compare the separate measurement in B. | supports | In the COQ10 deletion comparison, 67% of control Mdm34-mCherry puncta were near Coq6-GFP versus 41% in the mutant. Coq6-GFP was weaker in the deletion strain. This comparison cannot separate altered reporter detection from a change in positioning. |
| ermes-domain | PMID:30674579 https://pmc.ncbi.nlm.nih.gov/articles/PMC6446851/; Results, CoQ domains at ER–mitochondria contacts. Figure 7A–D, JCB_201808044_Fig7.jpg. | supports | With endogenous Coq9-yoHalo and Tom71-yEGFP, 23.3% of mmm1-1 cells showed domains at room temperature versus 69.3% of controls. After two hours at 37 °C the corresponding values were 34.2% and 81.9%. The allele already affected mitochondrial morphology at room temperature. |
| ermes-amount | PMID:30674579 https://pmc.ncbi.nlm.nih.gov/articles/PMC6446851/; Figure 7E–G and legend, JCB_201808044_Fig7.jpg. Compare Results on mmm1-1. | supports | The mmm1-1 strain accumulated the prenylated hydroxybenzoate precursor at both temperatures. The authors reported no significant difference in total CoQ. Each temperature had its own wild-type normalization and the lipid panels show two independent experiments. |
| ermes-dd | CHEBI:27752 https://www.ebi.ac.uk/chebi/CHEBI:27752; #/selected_rows/CHEBI:27752 and #/selected_rows/CHEBI:61472, labels, charge and generalized empirical formula. | supports | ChEBI distinguishes the quinone CHEBI:27752 from its reduced partner CHEBI:61472. The neutral formulas are C37H54O3 and C37H56O3, respectively. The reduced molecule carries two additional hydrogen atoms. |
| ermes-dm | CHEBI:28711 https://www.ebi.ac.uk/chebi/CHEBI:28711; #/selected_rows/CHEBI:28711 and #/selected_rows/CHEBI:61473, labels, charge and generalized empirical formula. | supports | ChEBI distinguishes the quinone CHEBI:28711 from its reduced partner CHEBI:61473. The neutral formulas are C38H56O3 and C38H58O3, respectively. The reduced molecule carries two additional hydrogen atoms. |
| ermes-qq | CHEBI:52971 https://www.ebi.ac.uk/chebi/CHEBI:52971; #/selected_rows/CHEBI:52971 and #/selected_rows/CHEBI:52970, labels, charge and generalized empirical formula. | supports | ChEBI distinguishes the quinone CHEBI:52971 from its reduced partner CHEBI:52970. The neutral formulas are C39H58O4 and C39H60O4, respectively. The reduced molecule carries two additional hydrogen atoms. |
| ermes-complex | GO:0110142 https://www.ebi.ac.uk/QuickGO/term/GO:0110142; #/results/0/id, name, definition/text and aspect. | supports | The Gene Ontology definition includes Coq4, Coq5 and Coq9 in the eukaryotic ubiquinone biosynthesis complex on the matrix face of the mitochondrial inner membrane. |
| q6-ims-design | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; PMC12317151, Results Par16–Par17, Figures 1B–J and EV1, and Methods Par50. | supports | In isolated yeast mitochondria, the authors compared APEX probes in the matrix and intermembrane space with a control lacking the probe. Split GFP and protease protection checked probe targeting. The authors captured labeled proteins before digestion. Inner membrane proteins can favor either probe. |
| q6-ims-stress | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; PMC12317151, Results Par19, Figures 2E–F and EV3, and Discussion Par31. | supports | The authors report that some matrix proteins accumulate in the intermembrane space when cells lack Atp6 or the ATP synthase assembly factor Atp23. They examined the import of ribosomal protein Mrp17 in detail. The probe comparisons alone do not demonstrate that Coq proteins follow the same route. |
| q6-ims-key | DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, Description, rows 3–4, 12–14 and 18–29. See also PMC12317151, Methods Par54. | supports | MR10 lacks ATP6 and is compared with MR6. The atp23 deletion has a separate WT comparison. Su9 marks the matrix probe, IMS the intermembrane space probe. The difference in mean log2 signal is reported in the order given on each sheet. The paper describes adjustment for multiple testing. |
| q6-ims-direct | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; Data availability, PRIDE PXD057245, txt.zip, txt/summary.txt, Experiment and Raw file, and txt/parameters.txt, Match between runs. | supports | Series S1 compares atp23 with its wild type. S2 compares atp6 with its wild type. Each series has four runs per strain and probe condition. Matching was enabled. Counts of direct peptide identifications below use only the By MS/MS entries. |
| q6-ims-c4wt | DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, Normalized signal sum row 5, A–D and AC–AN. MR6 IMS - MR6 Su9 row 229, A–G. | supports | Coq4 (O13525, YDR204W) favored the matrix probe in wild-type MR6. The reported intermembrane space minus matrix log2 difference was −4.92. |
| q6-ims-c4ims | DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, MR10 IMS - MR6 IMS row 120 and atp23 IMS - WT IMS row 14, columns A–G. | supports | The intermembrane space signal for Coq4 increased in both deletion comparisons. The reported log2 differences were +3.52 for loss of Atp6 and +3.50 for loss of Atp23. Both reported P values were below 0.001. |
| q6-ims-c4mat | DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, MR10 Matrix - MR6 Matrix row 107 and atp23 Matrix - WT Matrix row 388, columns A–G. | supports | The matrix comparison for Coq4 gave a log2 difference of −1.16 with loss of Atp6 (P = 0.00262) and +0.36 with loss of Atp23 (P = 0.304). These are comparisons within one probe type. They do not measure the fraction of protein in each compartment. |
| q6-ims-c6wt | DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, Normalized signal sum row 1056, A–D and AC–AN. MR6 IMS - MR6 Su9 row 89, A–G. | supports | Coq6 (P53318, YGR255C) favored the matrix probe in wild-type MR6. The reported intermembrane space minus matrix log2 difference was −4.05. |
| q6-ims-c6ims | DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, MR10 IMS - MR6 IMS row 38 and atp23 IMS - WT IMS row 51, columns A–G. | supports | The intermembrane space signal for Coq6 increased in both deletion comparisons. The reported log2 differences were +3.12 for loss of Atp6 and +2.71 for loss of Atp23. Both reported P values were below 0.001. |
| q6-ims-c6mat | DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, MR10 Matrix - MR6 Matrix row 291 and atp23 Matrix - WT Matrix row 439, columns A–G. | supports | The matrix comparison for Coq6 gave a log2 difference of −0.63 with loss of Atp6 (P = 0.0734) and +0.28 with loss of Atp23 (P = 0.407). These are comparisons within one probe type. They do not measure the fraction of protein in each compartment. |
| q6-ims-arwt | DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, Normalized signal sum row 963, A–D and AC–AN. MR6 IMS - MR6 Su9 row 65, A–G. | supports | Arh1 (P48360, YDR376W) favored the matrix probe in wild-type MR6. The reported intermembrane space minus matrix log2 difference was −6.38. |
| q6-ims-arims | DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, MR10 IMS - MR6 IMS row 85 and atp23 IMS - WT IMS row 34, columns A–G. | supports | The intermembrane space signal for Arh1 increased in both deletion comparisons. The reported log2 differences were +3.66 for loss of Atp6 and +3.75 for loss of Atp23. Both reported P values were below 0.001. |
| q6-ims-armat | DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, MR10 Matrix - MR6 Matrix row 187 and atp23 Matrix - WT Matrix row 176, columns A–G. | supports | The matrix comparison for Arh1 gave a log2 difference of −1.09 with loss of Atp6 (P = 0.0187) and +0.87 with loss of Atp23 (P = 0.0558). These are comparisons within one probe type. They do not measure the fraction of protein in each compartment. |
| q6-ims-yawt | DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, Normalized signal sum row 1381, A–D and AC–AN. MR6 IMS - MR6 Su9 row 149, A–G. | supports | Yah1 (Q12184, YPL252C) favored the matrix probe in wild-type MR6. The reported intermembrane space minus matrix log2 difference was −4.49. |
| q6-ims-yaims | DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, MR10 IMS - MR6 IMS row 182 and atp23 IMS - WT IMS row 201, columns A–G. | supports | The intermembrane space signal for Yah1 increased in both deletion comparisons. The reported log2 differences were +2.11 for loss of Atp6 and +1.92 for loss of Atp23. Both reported P values were below 0.001. |
| q6-ims-yamat | DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, MR10 Matrix - MR6 Matrix row 537 and atp23 Matrix - WT Matrix row 584, columns A–G. | supports | The matrix comparison for Yah1 gave a log2 difference of −0.31 with loss of Atp6 (P = 0.478) and −0.17 with loss of Atp23 (P = 0.697). These are comparisons within one probe type. They do not measure the fraction of protein in each compartment. |
| q6-ims-missing | DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, Normalized signal sum, rows 5, 963 and 1056, MR6IMS, MR10IMS, WTIMS and atp23IMS columns. | supports | Only one of four MR6 intermembrane space values is numeric for Coq4 and two for Arh1. All four are numeric for Coq6. The other three groups have four values each for all three proteins. The reported contrasts cannot all be reconstructed by dropping missing values. |
| q6-ims-c4pep | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; PRIDE PXD057245, txt.zip, txt/proteinGroups.txt line 68 and txt/peptides.txt group 66, Identification type, IMS and mock columns. | supports | All 22 Coq4 peptide assignments match O13525. Direct identifications per intermembrane space run were 13, 12, 11 and 7 in the atp23 deletion versus 1, 0, 1 and 2 in its control. The atp6 deletion gave 8, 7, 7 and 7 versus 1, 1, 1 and 2. No mock run yielded a direct identification. |
| q6-ims-c6pep | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; PRIDE PXD057245, txt.zip, txt/proteinGroups.txt line 1561 and txt/peptides.txt group 1559, Identification type, IMS and mock columns. | supports | All 34 Coq6 peptide assignments match P53318. Direct identifications per intermembrane space run ranged from 13 to 21 without Atp23 and 2 to 5 in its control. Without Atp6 the range was 11 to 18 versus 2 to 9. Each mock run gave at most one direct identification. |
| q6-ims-quant | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; PRIDE PXD057245, txt.zip, txt/proteinGroups.txt, LFQ intensity columns for IMS in both series, lines 68 and 1561. Compare Dataset EV1, Normalized signal sum, rows 5 and 1056. | supports | Every positive Coq4 and Coq6 intermembrane space intensity in each mutant exceeds all positive values in its own control in both analyses. The sets of quantified values differ. For example, the search has one positive S1 wild-type value for Coq4, whereas the workbook has four WTIMS values. |
| q6-ims-yamock | DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, Normalized signal sum, row 1381, mock columns E–H, Q–T, AC–AF and AO–AR. | supports | Yah1 had a numeric signal without either APEX reporter in four of four atp23 samples and three of four MR10 samples. Both wild-type mock groups have NA in every replicate. Mutant recovery therefore includes a contribution that can occur without the intermembrane space probe. |
| q6-ims-yapep | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; PRIDE PXD057245, txt.zip, txt/proteinGroups.txt line 2052 and txt/peptides.txt group 2050, Identification type columns in both series. | supports | Only four unique peptides represent Yah1. All eight mutant mock runs gave direct identifications and one atp6 intermembrane space run gave none. The search output and the normalized protein table use different criteria for detection. |
| q6-ims-proteinGroups | PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245; txt.zip, txt/proteinGroups.txt lines 68, 1424, 1561 and 2052. Protein IDs, Unique peptides and LFQ intensity columns. | supports | The groups contain one accession each. The search reports 22 unique peptides for Coq4, 45 for Arh1, 34 for Coq6 and four for Yah1. The two sets of positive Coq4 intensities in wild-type intermembrane space samples differ from the quantified values in Dataset EV1. I did not substitute one table for the other. |
| q6-ims-peptides | PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245; txt.zip, txt/peptides.txt, groups 66, 1422, 1559 and 2050. Sequence, Start position, End position and Identification type. | supports | All 105 assignments match the reviewed sequences. The earliest Coq4 match begins at residue 43, after the Leu22 start found by sequencing a tagged protein. The earliest Coq6 peptide starts at 27. Neither position locates a cleavage site or shows that a particular segment carried the APEX label. |
| q6-ims-summary | PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245; txt.zip, txt/summary.txt, Raw file and Experiment columns. | supports | There are 48 runs in the comparison. S1 contains atp23 and its wild-type samples and S2 contains atp6 and its wild-type samples. Each set contains a matrix probe, an intermembrane space probe and a control without a reporter. I compared conditions within the deposited series. |
| q6-ims-parameters | PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245; txt.zip, txt/parameters.txt, Match between runs. Compare txt/peptides.txt, Identification type columns. | supports | Matching between runs was enabled. I counted only assignments with tandem mass spectra in the specified run. A peptide can meet this criterion without a positive protein intensity, and the two measures cannot substitute for one another. |
| q6-ims-yah1-span | PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245; txt.zip, txt/peptides.txt line 13348, peptide 13346, group 2050. Compare Q12184 and the construct in PMID:38141230, p. 9. | supports | Residues 54–62 of Yah1 occurred by direct identification in three S1 and four S2 wild-type matrix runs. This interval occurs once in Q12184. It contains four residues omitted by the reported 1–57 deletion in the electron transfer experiment. Recovery of the peptide does not locate the native N terminus. |
| q6-ims-yah1-transit | UniProtKB:Q12184 https://www.uniprot.org/uniprotkb/Q12184/entry; Reviewed entry 185, sequence version 1, #/features/0 and #/features/1, with #/sequence. | context_only | The 172-residue yeast reference predicts a targeting segment at residues 1–16 and a chain from 17 onward. This prediction and the experimental deletion of residues 1–57 have different boundaries. The peptide at 54–62 cannot establish processing after position 16. |
| q6-bypass-va | CHEBI:30816 https://www.ebi.ac.uk/chebi/CHEBI:30816; ChEBI 255, CHEBI:30816. See also the separate anion CHEBI:16632. | supports | Vanillic acid is 4-hydroxy-3-methoxybenzoic acid, C8H8O4, charge zero. The acid node denotes the supplement. The experiment does not establish its protonation state at the enzyme. |
| q6-bypass-dh | CHEBI:36062 https://www.ebi.ac.uk/chebi/CHEBI:36062; ChEBI 255, CHEBI:36062, name, structure, charge and formula. Compare CHEBI:36241. | supports | 3,4-Dihydroxybenzoic acid has two neighboring hydroxyl groups and formula C7H6O4. This neutral structure denotes the material added to the medium. Its anion has one fewer hydrogen. |
| q6-bypass-hb | CHEBI:30763 https://www.ebi.ac.uk/chebi/CHEBI:30763; ChEBI 255, CHEBI:30763 and CHEBI:17879, name, charge, structure and formula. | supports | The added 4-hydroxybenzoic acid is C7H6O3. The 4-hydroxybenzoate represented in the prenylation equation is C7H5O3 with charge −1. These entries distinguish a medium ingredient from a reaction participant. |
| q6-bypass-background | PMID:21944752 https://europepmc.org/article/MED/21944752; Table S1, Δcoq6 row. Figure 3A and B, transformants and media. | supports | The COQ6 deletion carries kanMX4 in a MATα strain with lys2Δ0. The authors supplied Coq8 on an episomal vector. A separate transformant expressed Coq6 G386A N388D from a centromeric vector. The two strains differ in whether Coq6 protein can be present. |
| q6-bypass-structure | PMID:21944752 https://europepmc.org/article/MED/21944752; Figure S3A and Results on bypass of the C5 hydroxylation defect. | supports | The three precursors retain the carboxyl group. At the site called C5 in the pathway, 4-hydroxybenzoic acid lacks a substituent, 3,4-dihydroxybenzoic acid carries a hydroxyl and vanillic acid carries a methoxy group. |
| q6-bypass-dose | PMID:21944752 https://europepmc.org/article/MED/21944752; Figure 3A, HPLC with electrochemical detection. Compare the four traces from 4 mg of cells each. | supports | In Δcoq6 cells with extra Coq8, 0.5 mM vanillic acid gave a larger Q6 peak than 0.1 mM. At 0.1 mM, 4-hydroxybenzoic acid gave a peak assigned to 4-HP and para-aminobenzoic acid gave 4-AP. Neither control showed the corresponding Q6 peak. |
| q6-bypass-vec | PMID:21944752 https://europepmc.org/article/MED/21944752; Figure S3B and legend, vector traces. Compare Figure 3A at 0.5 mM vanillic acid. | supports | With empty vector, the deletion gave no visible Q6 peak with or without 0.5 mM vanillic acid. The vector traces represent 8 mg of cells, twice the amount used in Figure 3A. The top trace in S3B with extra Coq8 used a different supplement. |
| q6-bypass-di | PMID:21944752 https://europepmc.org/article/MED/21944752; Figure S3B and legend, upper trace. See also Figure 3B. | supports | The 4 mg extract from Δcoq6 cells with extra Coq8 showed a Q6 peak after supplementation with 0.5 mM 3,4-dihydroxybenzoic acid. The comparison with vanillic acid in Figure 3A does not give a relative conversion rate. |
| q6-bypass-mutant | PMID:21944752 https://europepmc.org/article/MED/21944752; Figure S3C and legend, 3 mg extracts of the strain expressing Coq6 G386A N388D. | supports | The double substitution gave a 4-HP signal without added vanillic acid. Q6 appeared with 0.2 mM vanillic acid and the Q6 peak increased at 0.5 mM. The deletion with extra Coq8 is a separate test of recovery without Coq6. |
| q6-bypass-growth | PMID:21944752 https://europepmc.org/article/MED/21944752; Figure 3B, row order and glucose, lactate plus glycerol, and supplemented plates. | supports | All four transformants grew on glucose. The strain with extra Coq8 and the strain with Coq6 G386A N388D grew on lactate plus glycerol with either 1 mM vanillic acid or 1 mM 3,4-dihydroxybenzoic acid. The empty vector did not rescue respiratory growth on either plate. |
| q6-bypass-fixed | PMID:21944752 https://europepmc.org/article/MED/21944752; Figure 3C and legend. Black bars at 0, 1, 3, 5, 10 and 20 µM added 4-hydroxybenzoic acid. | supports | With 1 mM vanillic acid and extra Coq8 in Δcoq6 cells, the Q6 peak area fell from above 300 to below 25 across the series. It was below 40 by 5 µM added 4-hydroxybenzoic acid. These are visual bounds on the plotted signal with two replicates. |
| q6-bypass-opposite | PMID:21944752 https://europepmc.org/article/MED/21944752; Figure 3C, gray bars and axis. Results following Figure 3B. | supports | The 4-HP peak area rose from near zero to about 40 as added 4-hydroxybenzoic acid rose from 0 to 20 µM at fixed vanillic acid. The authors propose competition at prenylation. They did not assay purified Coq2 in this experiment. |
| q6-bypass-relative | PMID:21944752 https://europepmc.org/article/MED/21944752; Figure S3D, ordinate and legend. Q4 internal standard and three replicates. | supports | With 1 mM vanillic acid, Q6 reached about 80% of the wild-type value in Δcoq6 cells with extra Coq8 and about 70% in both the Gal-YAH1 and Δflx1 strains. Each bar compares the strain with wild type on the same medium. |
| q6-bypass-donor | PMID:21944752 https://europepmc.org/article/MED/21944752; Figure S4A, all six traces and legend. Results on Yah1 depletion. | supports | Glucose-grown Gal-YAH1 cells gave Q6 peaks with either 0.1 mM vanillic acid or 0.1 mM 3,4-dihydroxybenzoic acid. Both vector and extra Coq8 conditions gave these peaks. Repressing YAH1 does not remove its coding sequence. |
| q6-bypass-motif | UniProtKB:P53318 https://rest.uniprot.org/uniprotkb/P53318.json; P53318, sequence and SGD cross-reference 22. | supports | The 479-residue S288C reference maps to SGD:S000003487. It has Gly386 and Asn388. A stop at Phe455 removes the final 25 residues. A stop at Met469 removes eleven. Both positions lie in the sequence aligned in Figure 2B of Doimo et al. |
| q6-bypass-y07287 | PMID:24140869 https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3898990/fullTextXML; Materials and methods, yeast strains and cloning. Figure 2B–D. | supports | Y07287 is MATa with met15Δ0 and a kanMX4 replacement of YGR255c. The authors tested yeast COQ6 alleles using the endogenous promoter in Figure 2. This strain differs from the MATα lys2Δ0 strain used in the earlier bypass study. |
| q6-bypass-stop | PMID:24140869 https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3898990/fullTextXML; Figure 2B–D, yeast constructs, growth controls and mitochondrial Q6. | supports | The M469X bar is between 40% and 50% of the wild-type control. F455X and empty vector are marked undetectable. The M469X transformant grew on glycerol. The F455X and vector controls grew on glucose but lacked comparable glycerol growth. |
| q6-bypass-tail | PMID:24140869 https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3898990/fullTextXML; Figure 2A, B and D, yeast M469X and M469_hCOQ6_461-478. | supports | A separate construct appended the 18 residues of the human frameshift tail to the truncated yeast sequence. Its Q6 bar lies between 55% and 70% of control. The bar for this hybrid cannot be assigned to M469X alone. |
| q6-bypass-promoter | PMID:24140869 https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3898990/fullTextXML; Results on yeast alleles, paragraph accompanying Figure 2. | supports | With the strong CYC1 promoter the authors report respiratory complementation by every tested yeast allele except F455X. The supporting measurements are not shown. Figure 2D compares the endogenous promoter constructs. |
| q6-bypass-comparison | PMID:24140869 https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3898990/fullTextXML; Figure 3A and B, legend and corresponding Results. | supports | With vanillic acid the vector control lacked detectable Q6. The human isoforms gave about 20% and 11% of the yeast gene control in galactose with 1 mM vanillic acid. Panel A tests growth with 0.1 mM. Neither comparison measures turnover by a yeast mutant enzyme. |
| q6-bypass-omission | PMID:38425362 https://europepmc.org/article/MED/38425362; Figure 6 and accompanying Results, omission of COQ6 starting with compound 2. See Figure 1b for structures. | supports | In the reconstructed ancestral tetrapod system, supplying the monoprenyl substrate of COQ3 while omitting COQ6 yielded phenol 4a without detectable diol 4b. This bypasses the first hydroxylation in a system with one isoprene unit. The yeast experiment instead supplied an unprenylated acid and measured Q6. |
| q6-bypass-proposal | PMID:38295803 https://europepmc.org/article/MED/38295803; Discussion of Figure S4, path 2 and the unsuccessful tests with purified COQ4. | supports | The authors propose that yeast Coq4 could process a substrate already methylated at C5 because yeast can use vanillic acid. They report unsuccessful purified-protein assays with substrates including polyprenyl vanillic acid from yeast extracts. The substrate assignment is an inference. |
| q6-bypass-doimo2 | PMID:24140869 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/bb4e/3898990/607b06d2d95a/gr2.jpg; Doimo et al., Figure 2A–D. Compare the yeast sequences, paired dilution series and Q6 bars under the yeast promoter. | supports | The F455X and M469X stops have different effects. The hybrid column precedes the M469X column in panel D and has a higher bar. I used the labeled control scale to bracket the values. |
| q6-bypass-doimo3 | PMID:24140869 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/bb4e/3898990/5453a9a10a2e/gr3.jpg; Doimo et al., Figure 3A–C. Compare yeast COQ6, human isoforms and empty vector in panels A and B. | supports | In galactose with vanillic acid, the yeast gene defines the 100% Q6 reference. The empty vector is marked undetectable. Panel C tests growth of human alleles in the yeast host. It cannot establish a yeast variant’s catalytic rate. |
| q6-geranyl-trace | DOI:10.64898/2026.11.29.768455 https://doi.org/10.64898/2026.11.29.768455; Version 1 main PDF, printed p. 31, Figure 5G, bottom trace and GHQ standard. See Results lines 311–319. | supports | The ScCOQ4 extract with 3-geranyl-4-hydroxybenzoic acid gave a small peak near 4.7 min in the m/z 247 channel, aligned with geranylhydroquinone. The panel does not show the m/z 231 geranylphenol channel or an empty-vector trace for this comparison. |
| q6-geranyl-extract | DOI:10.64898/2026.11.29.768455 https://doi.org/10.64898/2026.11.29.768455; DC1, pp. 16–17, COQ4 ortholog assays. Figure S28 on p. 60, final pair of lanes and legend. | supports | The authors expressed yeast Coq4 in E. coli and tested clarified crude extract. The gel marks whole and soluble fractions for ScCOQ4. The four-hour comparison used a geranyl substrate, with two isoprene units. The gel provides no normalization to active enzyme. |
| q6-geranyl-alignment | DOI:10.64898/2026.11.29.768455 https://doi.org/10.64898/2026.11.29.768455; DC1, p. 63, Figure S31, bottom row of each sequence block. Compare UniProtKB O13525, sequence version 2. | supports | The displayed ScCOQ4 sequence matches all 335 residues of the yeast reference. This comparison identifies the protein sequence in the alignment. It does not specify the donor strain or independently verify the expressed clone. |
| q6-geranyl-contrast | DOI:10.64898/2026.11.29.768455 https://doi.org/10.64898/2026.11.29.768455; Version 1 main PDF, printed p. 32, Figure 6A and D. Compare the empty-vector and plant OpC4L traces in both ion channels. | supports | The bacterial empty-vector extract with the geranyl acid gave a geranylphenol peak near 7 min. The authors also detected this compound with crude OpC4L. The empty-vector control lacks a comparable geranylhydroquinone peak. These controls concern the plant protein comparison. |
| q6-geranyl-purified | DOI:10.64898/2026.11.29.768455 https://doi.org/10.64898/2026.11.29.768455; Version 1 main PDF, printed p. 32, Figure 6D, three bottom rows and legend. Results lines 388–394. | supports | Purified plant OpC4L with treated low-mass bacterial material and NADPH gave a geranylhydroquinone peak without a visible geranylphenol peak. The authors did not show the same two-channel test for purified yeast Coq4. |
| q6-geranyl-metal | DOI:10.64898/2026.11.29.768455 https://doi.org/10.64898/2026.11.29.768455; Version 1 main PDF, Figure 6D, four mutant rows. DC1, Figure S31, fourth sequence block and caption. | supports | The four plant substitutions H128A, D129A, H132A and E144A lost the geranylhydroquinone signal while retaining geranylphenol. The boxed columns align those positions with His210, Asp211, His214 and Glu226 in yeast. The panel tests the plant protein. |
| q6-geranyl-sites | UniProtKB:O13525 https://www.uniprot.org/uniprotkb/O13525/entry; O13525, sequence version 2 and four zinc-binding features. Compare DC1 Figure S31 of the COQ4-like enzyme preprint. | supports | The sequence has His210, Asp211, His214 and Glu226. All four zinc assignments use the same HAMAP rule, MF_03111. The alignment places Glu226 opposite Glu144 in the plant enzyme. |
| q6-geranyl-allele | PMID:19022396 https://doi.org/10.1016/j.bbalip.2008.10.006; Figure 1 and the coq4-1 sequence comparison. Compare the labeled lipid analysis in Figure 3 and the assembly analysis in Figures 4 and 6. | supports | The yeast coq4-1 mutation replaces Glu226 with lysine. The mutant lost labeled Q6 and showed altered high-mass complexes. This allele changes the last predicted zinc ligand and differs from the alanine substitution in the plant experiment. |
| q6-geranyl-units | DOI:10.64898/2026.11.29.768455 https://doi.org/10.64898/2026.11.29.768455; Version 1 main PDF, Figures 5G and 6E, geranyl side chain and GHQ structure. Compare the six-unit chain in Xie et al., Figure 8B. | supports | Geranylhydroquinone lacks a C5 methoxy group. Its side chain is four isoprene units shorter than that of the hexaprenyl hydroquinone in the yeast tracer study. Both distinctions matter when interpreting the proposal that yeast releases a six-unit methoxyphenol. |
| q6-geranyl-control | PMID:22593570 https://doi.org/10.1074/jbc.M112.360354; Figure 7A and legend, p. 23578. Compare the two supplements within each deletion background. | supports | Both deletions carried pFL44 for extra Coq8. The authors compared 100 µM vanillic acid and 100 µM 4-hydroxybenzoic acid with 4 mg of cells per trace. They used BY4741 for the COQ3 deletion and BY4742 for the COQ4 deletion. |
| q6-geranyl-dmq | PMID:22593570 https://doi.org/10.1074/jbc.M112.360354; Figure 7A, p. 23578, DMQ6 region near 800 s. Results on early intermediates, pp. 23576–23577. | supports | In yeast lacking Coq3, the trace with vanillic acid shows a distinct DMQ6 peak near 800 s that is missing from the 4-hydroxybenzoic acid trace. Neither trace from yeast lacking Coq4 shows a comparable peak. Q4 marks the internal standard. |
| q6-geranyl-early | PMID:22593570 https://doi.org/10.1074/jbc.M112.360354; Results, p. 23576, COQ4-deficient strains with labeled 4-hydroxybenzoate and the 3,4-dihydroxybenzoic acid supplement. | supports | The authors report labeled hexaprenylhydroxybenzoate but no detectable labeled dihydroxy acid in Coq4-deficient yeast. They also report no detectable dihydroxy intermediate in the supplemented COQ4 deletion with extra Coq8. The paper does not display these traces. |
| q6-geranyl-acid | PMID:22593570 https://doi.org/10.1074/jbc.M112.360354; Results, pp. 23576–23577, text spanning the page break after the vanillic acid comparison. | supports | In the COQ4 deletion with extra Coq8 the authors report no detectable prenylation product of vanillic acid. Figure 7A displays the DMQ6 comparison. The predicted methoxylated acid lacks a separate displayed trace. Its availability to a C1 enzyme remains uncertain. |
| q6-geranyl-amino | PMID:22593570 https://doi.org/10.1074/jbc.M112.360354; Figure 7C and legend, p. 23578, HMAB transition 576.0 to 180.0. Results on p. 23577. | supports | With 4-amino-3-methoxybenzoic acid the authors detected the prenylated amino compound near 3 min in both coq4-1 and wild type. This result cannot diagnose a specific C1 block in coq4-1. The amino compound differs from the methoxylated hydroxy acid. |
| q6-geranyl-tracer | PMID:22593570 https://doi.org/10.1074/jbc.M112.360354; Figure 8B, p. 23579, upper pair of traces. Compare the 525.4 to 129.0 transition at 2.66 min after ring-labeled 4-hydroxybenzoate. | supports | The COQ6 deletion with extra Coq8 shows a peak at 2.66 min for labeled 4-HP. The deletion without extra Coq8 lacks a comparable peak with the same labeled precursor. The COQ9 deletion with extra Coq8 also gives a peak at this retention time. |
| q6-geranyl-vectors | PMID:22593570 https://doi.org/10.1074/jbc.M112.360354; Figure 8 legend, p. 23579, and Figure 5 labeling methods on p. 23576. | supports | The tracer series in Figure 8B–E used p4HN4 for Coq8 overexpression. The electrochemical series in Figure 8A used pFL44 or empty vector in the BY4742 COQ9 deletion. These are separate experiments. |
| q6-geranyl-isotope | PMID:22593570 https://doi.org/10.1074/jbc.M112.360354; Figure 8B and D, p. 23579. Results on p. 23577, assignment of the later 525.4 to 129.0 signal. | supports | The authors attribute the peak at 2.86 min in the para-aminobenzoate series to the heavier isotope of labeled 4-aminophenol bearing the six-unit chain. It coincides with the 524.4 to 128.0 trace. The earlier 2.66 min peak identifies 4-HP in the 4-hydroxybenzoate series. |
| q6-geranyl-precursors | PMID:21944752 https://europepmc.org/article/MED/21944752; Figure 2A and B and legend, HAL manuscript pp. 29–30 and 34 of the PDF. | supports | The 4-HP traces use 4-hydroxybenzoate in the COQ6 deletion with extra Coq8 and in the G386A N388D comparison. The vector traces use para-aminobenzoate. These vector lanes cannot by themselves isolate the effect of extra Coq8 on the yield from 4-hydroxybenzoate. |
| q6-geranyl-diol | PubChem:4561 https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/4561/property/Title,IUPACName,MolecularFormula,InChIKey/JSON; PUG REST, CID 4561, molecular formula and IUPAC name. Compare the structure in Xie et al., Figure 8B. | supports | The C36H54O2 entry represents a 1,4-diol with a six-unit chain. Relative to geranylhydroquinone the extra four C5H8 units add 272 nominal mass units. The entry leaves alkene geometry unspecified. |
| q6-geranyl-vanillate | CHEBI:30816 https://www.ebi.ac.uk/chebi/CHEBI:30816; ChEBI 255, CHEBI:30816, name and structure. Compare the precursor labels in Xie et al., Figure 7A. | supports | Vanillic acid bears a methoxy group next to the ring hydroxyl. In the yeast pathway numbering this is the C5 substituent. The supplemented acid lacks the prenyl chain of the proposed C1 substrate. |
| q6-fd-direction | RHEA:20127 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea release 142 RDF, master 20125, directional reaction 20127, substrates and products. | supports | Direction 20127 consumes NADPH and reduces two oxidized [2Fe-2S] ferredoxins. It runs from 20125_R to 20125_L. Direction 20126 runs the other way. |
| q6-fd-fdox | RHEA:20127 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; 20125_R, contains2, Participant_20125_compound_10000, Compound_10000 and its reactivePart. | supports | Two oxidized ferredoxins enter the reaction. Each carries a [2Fe-2S] center with charge +2 (CHEBI:33737). The complete carrier is GENERIC:10000. |
| q6-fd-fdred | RHEA:20127 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; 20125_L, contains2, Participant_20125_compound_10001, Compound_10001 and its reactivePart. | supports | Two reduced ferredoxins leave the reaction. Each center has charge +1 (CHEBI:33738). The complete carrier is GENERIC:10001. |
| q6-fd-nadph | RHEA:20127 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; 20125_R, contains1, Compound_3438, accession and charge. | supports | One NADPH(4−) (CHEBI:57783) enters with the two oxidized carriers. |
| q6-fd-nadp | RHEA:20127 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; 20125_L, contains1, Compound_5188, accession and charge. | supports | The product side includes one NADP(3−) (CHEBI:58349). |
| q6-fd-proton | RHEA:20127 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; 20125_L, contains1, Compound_3249, accession and charge. | supports | One proton (CHEBI:15378) is released on reduction of the two carriers. |
| q6-fd-c5 | RHEA:20361 https://www.rhea-db.org/rhea/20361; Rhea 142 RDF, 20362 substrates 20361_L and products 20361_R, contains1 and contains2. | supports | Hydroxylation of one hexaprenylhydroxybenzoate at C5 consumes two reduced ferredoxins, one dioxygen and two protons. It returns two oxidized carriers and releases one water with the hydroxylated acid. |
| q6-fd-c1fd | RHEA:81280 https://www.rhea-db.org/rhea/81280; Rhea 142 RDF, 81279_L and 81279_R, contains1 and contains2 for 81280. | supports | In direction 81280 the methoxyphenol uses two reduced ferredoxins, one dioxygen and two protons. The products are the diol, two oxidized ferredoxins and one water. |
| q6-fd-c1net | RHEA:44773 https://www.rhea-db.org/rhea/44773; Rhea 142 RDF, 44772_L and 44772_R, contains1 for 44773. | supports | This direction consumes one methoxyphenol (CHEBI:1109), NADPH, dioxygen and a proton. It yields the diol (CHEBI:61472), NADP⁺ and water. Each coefficient is one. |
| q6-fd-arh | UniProtKB:P48360 https://rest.uniprot.org/uniprotkb/P48360.json; #/comments/0/texts/0 and #/comments/1/reaction, including reactionCrossReferences and evidences. | supports | The Arh1 entry proposes an electron supply role for Coq6. Its reversible reaction 42312 specifies adrenodoxin and refers to the study of recombinant Arh1. |
| q6-fd-model | UniProtKB:P53318 https://rest.uniprot.org/uniprotkb/P53318.json; #/comments/0/texts/0, #/comments/1/reaction and #/comments/2/reaction/evidences. | supports | The function comment routes electrons from NADPH through Arh1 and Yah1 to Coq6. The entry assigns ferredoxin to both ring hydroxylations. The C1 reaction cites the family rule MF_03193. |
| q6-fd-bovine | PMID:9727014 https://pubmed.ncbi.nlm.nih.gov/9727014/; Europe PMC MED abstract, recombinant Arh1 assays and apparent Michaelis constants. | supports | The cytochrome c assay supported electron transfer from NADPH and NADH by recombinant yeast Arh1. The abstract reports apparent Km values of 0.5 and 0.6 µM respectively and 0.1 µM for bovine adrenodoxin. This assay used a different acceptor from yeast Yah1. |
| q6-fd-depletion | PMID:20534343 https://europepmc.org/article/MED/20534343; HAL manuscript, PDF p. 8, Gal-ARH1 results and Figure 2C–D on PDF p. 30. | supports | Repressing ARH1 left little mitochondrial Q6. The Arh1 signal fell below detection while the Yah1 signal declined only slightly. The blot measures protein abundance. |
| q6-fd-position | PMID:20534343 https://europepmc.org/article/MED/20534343; HAL manuscript, PDF p. 17, Discussion on C1 and C5 hydroxylation, and Figure 7 on PDF p. 35. | supports | The authors infer that C1 hydroxylation can persist after depletion of Yah1 or Arh1 while C5 hydroxylation is impaired. The model concerns accumulation of the product lacking a C5 substituent. |
| q6-fd-replace | PMID:38141230 https://doi.org/10.1002/cbic.202300738; PDF pp. 1 and 9, choice of reductase and discussion preceding Figure 7. | supports | The authors could not prepare yeast Arh1 for the reduction experiments. They used human adrenodoxin reductase with yeast Yah1 and Coq6. |
| q6-fd-mix | PMID:38141230 https://doi.org/10.1002/cbic.202300738; PDF pp. 9–10, anaerobic reduction of Coq6, Figure 7A–B and legend. | supports | NADPH alone or with human adrenodoxin reductase failed to reduce Coq6-bound FAD. Adding yeast Yah1 produced a biphasic change at 450 nm. The faster phase accounted for 62% of the signal change. |
| q6-fd-return | PMID:38141230 https://doi.org/10.1002/cbic.202300738; PDF pp. 9–10, Yah1 redox titration and the separate trace in Figure 7C. | supports | Pre-reduced yeast Yah1 was reoxidized by Coq6. The authors monitored oxidation at 508 nm, where the Coq6 flavin transition did not change absorbance. The trace followed electron transfer without a ring substrate. |
| q6-fd-pos5 | PMID:12727869 https://pubmed.ncbi.nlm.nih.gov/12727869/; Results, p. 2017, recombinant kinase comparison, and Figure 4A–B on p. 2019. | supports | The recombinant Pos5 preparation had about 50 times as much kinase activity with NADH as with NAD⁺. This comparison measures phosphate transfer, leaving the subsequent use of NADPH untested. |
| q6-fd-supply | RHEA:12261 https://www.rhea-db.org/rhea/12261; Rhea 142 RDF, direction 12261 from 12260_L to 12260_R, contains1. | supports | Phosphorylating one NADH with ATP yields one NADPH, one ADP and one proton. |
| q6-isc-role | UniProtKB:Q12184 https://rest.uniprot.org/uniprotkb/Q12184.json; Q12184, Function, statements about ISU1 and iron–sulfur cluster synthesis. | supports | The yeast entry assigns Yah1 a role in assembling new clusters on Isu1. It identifies reduced Yah1 as the partner that delivers electrons. |
| q6-isc-holo | PMID:25358379 https://www.nature.com/articles/ncomms6013.pdf; Results, pp. 2–3 and Figure 1a–b. Compare the two spectra in b with the trace for reduced Yah1. | supports | The main reaction combined yeast Nfs1–Isd11, Yfh1 and Yah1 with human FDXR and the Isu1 scaffold from Chaetomium thermophilum. The product spectrum resembled that of reconstituted holo-CtIsu1. Reduced Yah1 contributed little to that signal. |
| q6-isc-omission | PMID:25358379 https://www.nature.com/articles/ncomms6013.pdf; Figure 1a and c, p. 3, and Results immediately below the figure. | supports | Without added dithiothreitol, leaving out Yah1, FDXR or NADPH reduced the 431 nm signal to the background seen on omission of Nfs1–Isd11 or Yfh1. |
| q6-isc-bypass | PMID:25358379 https://www.nature.com/articles/ncomms6013.pdf; Figure 1d and Results, p. 3. Compare the time courses with and without Yah1. | supports | Dithiothreitol allowed synthesis without Yah1. The reaction lagged at first but approached the complete reaction by 30 minutes. |
| q6-isc-sulfur | PMID:25358379 https://www.nature.com/articles/ncomms6013.pdf; Figure 3a–b, p. 6, and Results on acid-labile sulfur, p. 4. | supports | As Yah1 concentration rose, acid-labile sulfide and the cluster signal rose together and then leveled off. With dithiothreitol the assay yielded substantial sulfide even without iron. |
| q6-isc-materials | PMID:25358379 https://www.nature.com/articles/ncomms6013.pdf; Figure 1c, p. 3, and Methods, in vitro reconstitution on Isu1, p. 10. | supports | The investigators added ferrous chloride and started the reaction with cysteine. Omitting either iron or cysteine left the 431 nm trace close to baseline. |
| q6-isc-yeast | PMID:25358379 https://www.nature.com/articles/ncomms6013.pdf; Figure 4a, p. 7, and Results on coimmunoprecipitation, p. 4. | supports | Isu1 copurified with yeast Yah1 carrying a C-terminal TAP tag in isolated mitochondria. The Iba57-TAP and untagged controls did not recover comparable Isu1. The assay did not resolve Nfs1 from immunoglobulin heavy chain. |
| q6-isc-affinity | PMID:25358379 https://www.nature.com/articles/ncomms6013.pdf; Figure 4c, p. 7, and Results on thermophoresis, pp. 4–5. The vertical axis is reciprocal dissociation constant. | supports | CtIsu1 bound reduced Yah1 with a reported dissociation constant of 25 nM. Affinity for oxidized Yah1 was about 100 times lower. The scaffold in this titration came from C. thermophilum. |
| q6-isc-limit | PMID:25358379 https://www.nature.com/articles/ncomms6013.pdf; Discussion, p. 10, paragraphs on the electron acceptor and the mechanism of transfer. | supports | The authors consider more than one possible target for the electrons, including sulfur on Nfs1. The binding and synthesis measurements do not resolve the immediate acceptor. |
| q6-isc-fusion | PMID:35026224 https://pmc-oa-opendata.s3.amazonaws.com/PMC8888459.1/PMC8888459.1.xml; Results on Yah1 binding to the NIA complex, first paragraph following the Introduction and Figure 1. | supports | The authors fused GST to the C terminus of yeast Yah1. Tagged and untagged holo proteins gave similar visible circular dichroism spectra. The Nfs1–Isd11 preparation included acyl carrier protein from E. coli. |
| q6-isc-contact | PMID:35026224 https://pmc-oa-opendata.s3.amazonaws.com/PMC8888459.1/PMC8888459.1.xml; Figures 1C, 1G and 6A–D and Results on anaerobic binding of reduced Yah1. | supports | Chemically reduced Yah1–GST bound yeast Isu1 under anaerobic conditions. The aerobic assays did not detect that interaction with isolated Isu1. Replacing Asp128 and Asp131 with lysine preserved most of the Isu1 signal but greatly reduced binding to the Nfs1 complex. |
| q6-isc-reporter | PMID:10655482 https://pmc.ncbi.nlm.nih.gov/articles/PMC15518/; Materials and Methods, yeast strains, and Figure 3A–B. | supports | The authors placed YAH1 under a galactose-dependent promoter. In the mitochondrial reporter strains they replaced endogenous Leu1 with yeast Leu1 fused to the targeting sequence from Neurospora ATP synthase subunit 9. |
| q6-isc-iron | PMID:10655482 https://pmc.ncbi.nlm.nih.gov/articles/PMC15518/; Results on mitochondrial apoproteins and Figure 3B, upper and lower panels and immunoblot. | supports | Yah1 depletion reduced iron-55 recovered with mitochondrially targeted Leu1 by a factor of five to ten. Leu1 abundance remained stable and cellular iron uptake changed little. The readout measures incorporation into the reporter, without resolving the precursor cluster. |
| q6-isc-tracer | DOI:10.1074/jbc.M110.178947 https://pmc.ncbi.nlm.nih.gov/articles/PMC2998133/; Results for Figure 3B, lanes 2 and 4, second stage after import. PMC2998133, retained line 231. | supports | After import of Yah1 the authors supplied sulfur-35 in cysteine. NADH increased label on the imported protein. This experiment used no added iron, so the organelles could draw on iron already present. |
| q6-isc-ironuse | DOI:10.1074/jbc.M110.178947 https://pmc.ncbi.nlm.nih.gov/articles/PMC2998133/; Figure 6B, assay of imported ferredoxin, retained line 253. | supports | The mitochondrial assay supplied labeled cysteine and varied ferrous ascorbate. It followed label on imported Yah1 by native electrophoresis, without measuring the valence of the iron at the scaffold. |
| q6-isc-redox | RHEA:20127 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea release 142, master 20125, direction 20127, carrier participants 10000 and 10001. | supports | NADPH reduces two oxidized [2Fe-2S] ferredoxin equivalents. The equation names the carrier class and leaves the protein identities open. |
| q6-isc-cluster | GO:0044571 https://amigo.geneontology.org/amigo/term/GO:0044571; GO:0044571, IAO:0000115 in the 2026-07-26 ontology snapshot. | supports | Assembly incorporates two iron and two sulfur atoms into one cluster. The definition specifies neither the iron oxidation state nor the form of the sulfur donor. |

## Limits And Additional Notes

- The NCYC 74 phenol assignment rests on radio-TLC and rechromatography. Fig. 1 follows label from preaccumulated HHB. It does not follow isolated phenol into Q6, quantify flux in intact cells or identify the immediate C1 enzyme or donor.
- The methoxy experiment is available here through the authors’ original abstract. It identifies the source of the precursor and states the oxidized endpoint, but leaves the strain used to prepare those mitochondria unspecified. The D273-10B product was identified in a separate experiment. The reported m/z 518 fragment cannot establish an intermediate isolated from cells.
- The preprint is version 1. Its yeast assay used the geranyl C10 analog in bacterial crude extract. The plant isotope, metal, mutagenesis and purified-protein data are distinct. The 2026 ancestral H142A/H146A comparison and the 2024 human D164A complementation concern other proteins.
- The original Marbois Fig. 3 image and legend establish the relative HPLC peaks. The authors assigned the fraction-15 material by comparison with prior work. The 2001 COQ4 complementation result comes from the abstract of Belogrudov et al. (PMID:11469793). The separate COQ8 evidence comes from the archived full text and figures of Do et al. (PMID:11279158). Xie Fig. 7 and the 2026 supplementary figures were read as original PDF pages. The geranyl product call comes from the v1 main Results and Fig. 5G legend.
- The displayed yeast protein sequence matches O13525. The individual expression clone was not independently sequenced here.
- The isotope experiment measured intact oxidized Q6. Its mass shift counts oxygen atoms and supplies no individual site occupancy or reductant measurement. The HPLC mutant lipid differs from the methoxyphenol of the issued diagram. Its accumulation establishes a possible order in the tested mutant backgrounds.
- The Coq2 experiments retain other mitochondrial enzymes and do not count bound Mg. For yeast Coq3 the magnesium requirement remains a rule-based prediction. The yeast Coq7 measurements give total Mn/Fe ratios and an analog-dependent NADH oxidation rate; absolute Fe occupancy, valence and native hexaprenyl-product rates were not measured. Figure 5i labels external MnCl₂ at 5 mM while source-data sheet I labels the exposed group 10 mM.
- For Stefely and Reidenbach the evidence comes from NCBI archival article text and legends. The XML versions exclude figure images. The Reidenbach strain list identifies BY4742 for the analog-sensitive experiments and W303 for separate rescue assays.
- Do et al. use D273-10B in panel A and D273-10B/A1 in Table I and the Fig. 1 legend. The HHB call rests on coelution. The carboxyl-specific tracer result was reported without data.
- The Coq3 native gel comparisons span different yeast backgrounds. The proteins carry tags, which also affected Coq8 fractionation. Neither complex recovery nor a phosphatase-sensitive spot identifies a direct kinase substrate.
- The single-copy yeast COQ3 control supports methylation of a farnesylated acid and demethyl-Q3. The earlier carboxylated substrate result with rat COQ3 used a separate construct. The Coq5 assay supplied a shorter quinone. The redox forms in the yeast enzyme equations cannot be read directly from oxidized products after extraction.
- The earlier coq7 deletion study reported detectable labeled DMQ6 only after supplementation. A more sensitive analysis detected a small signal even without supplementation. The added Q6 contained DMQ6. The labeled signal distinguishes new synthesis from this contamination. Neither peak area nor Q6 equivalents give an absolute DMQ6 concentration.
- The Coq9 temperature-sensitive allele, the stop at Gln151 and the deletion are distinct. Coq7 detection in the first temperature series was limited. The deamination experiment used pABA. The separate human rescue study measured incorporation from 4-hydroxybenzoate in the temperature-sensitive strain.
- The Coq9 and Coq11 CNAP tags impaired labeling despite preserved respiratory growth. Complex purification and native migration support association. They do not assign a direct binding partner or lipid-transfer step. The two COQ11 deletion studies differ in strain, medium and labeling interval.
- The phosphatase paper disagrees with the PTC7 disruption annotation about Coq7 phosphorylation and differs internally at residue 32. Release of phosphate from a recombinant substrate does not establish a site-specific effect. The independent report of unchanged Q after PTC7 deletion comes from the main text. The supplemental Figure S1C was not inspected.
- The Pos5 comparison lists strains with different backgrounds and a Q6 internal standard without an explicit exception for the budding yeast measurement. Precursor rescue in fission yeast and reconstructed tetrapod protein assays cannot identify the immediate donor in budding yeast.
- The curator performed this self-review without independent or human sign-off.
- The two 2005 articles were checked in full locally. The capture samples differ in background and in the presence of the tag. Coelution, capture and loss of a high-mass band cannot resolve pairwise contacts, subunit counts or direct catalytic roles.
- The early and later W303 studies recovered different amounts of Coq3. The later study discusses preparation effects without isolating them. Added Q6, extra Coq8 and retention of a variant protein are different comparisons. The extract blots include changes in proteins outside the pathway.
- The family rules and the Rhea equations define possible reactions. The two ferredoxin components describe redox states of a generic carrier. They do not identify Yah1 at C1. Figure 1A places Yah1 and Arh1 at C5 and leaves C1 unresolved.
- The 2024 Coq6 and Yah1 proteins lack their targeting segments. The 508 nm trace follows the donor after pre-reduction. The flavin trace used a human reductase. The generic labels in Figure 7D and the interpretation naming Arh1 cannot substitute for an assay with yeast Arh1. Supplementary panels were not inspected.
- The two reported values of approximately 0.85 FAD per chain refer to different samples. The older experiment used a tetrameric MBP fusion and the later one a tag-cleaved monomer. Neither measures occupancy or oligomeric state in intact mitochondria.
- The W303 depletion controls, including the two conditional strain rows in Table S1, were checked against the HAL manuscript. Protein targeting and membrane fractionation were assessed from the Barros and Lacour abstracts and reviewed protein records. S288C identifiers anchor the proteins without establishing identity of the experimental strains.
- The C5 equation uses two formal ferredoxin equivalents. The measured spectra establish the direction of transfer without counting carrier events per hydroxylated substrate. The site of transfer and its coupling to the C5 reaction remain predictions. The Arh1 FAD annotation rests on similarity.
- The 2003 authors reported a functional S180L allele and partial proteolysis during purification. The NADH complex in 3AFO models Ser180. The kinetic comparisons cannot be pooled or assigned to this sequence difference.
- The His-tagged precursor experiment measures cluster acquisition on imported Yah1. Import and labeling were concurrent in the deletion comparison. The separate experiment with NADH after import does not determine the amount of imported protein in each genotype.
- The 2010 source consists of the indexed abstract and selected full-text passages, including the authors’ descriptions of Figures 3B and 6B. The assessment uses no densitometry from the images. The 2011 structure comparison uses the indexed abstract and original mmCIF.
- The Q6 plot uses optical density in panel B despite the per-cell description in the legend. The genetic backgrounds differ and the general method leaves the use of a Q6 internal standard unclear. The targeting and supplementation results concern fission yeast Q10.
- The additional 2026 tracer comparison uses the publisher’s Figure 5 text for budding yeast. The figure legend and accompanying result support the reported accumulation qualitatively. No image values were extracted.
- The glucose series measures steady-state amounts per dry weight. A zero in a table does not establish molecular absence. The graph uses D-glucose for the medium component measured with glucose oxidase and the anion for cAMP. The experiments do not resolve anomer or protonation state.
- The cAMP comparison used protoplasts. The fractionation study normalized the recovery of mitochondrial ubiquinone-6 to a difference between two pools. It did not measure an 80% yield of product or identify the cytosolic component.
- The later growth series followed two quinones in CEN.PK2–1C. It did not independently identify the precursor that accumulated in the earlier glucose series. Its Discussion and the original table name different lipids.
- The COQ4 complementation panels support recovery of mitochondrial quinones. The bar heights do not establish equality with wild type. The experiment cannot distinguish structural support of the complex from direct catalysis at C1.
- The text of the correction to the 1981 dihydroxybenzoate report was unavailable. Its abstract and correction metadata are context only. The separate mitochondrial conversion of the methoxylated acid comes from another article.
- The 4-HP peak and the methoxyphenol in the model differ in substitution. The detected form can also differ from the intracellular redox state. The two labeled products could arise along separate routes.
- The Coq6 M469X comparison changes both the COQ9 background and Coq8 expression. Detectable protein does not establish the catalytic competence of each preparation. The growth rescue and the DMQ6 fraction are indirect measures.
- Human structural and binding data cannot establish direct transfer in yeast. Enrichment with tagged yeast Coq9 may reflect lipid recovery with the complex. The proteomics P values match different intensity scales for the two variants. Both calculations give the same set of proteins passing the combined cutoffs.
- The Figure S6D strain discrepancy and the use of pABA preclude treating that series as a direct yeast 4-hydroxybenzoate tracer experiment. The spreadsheet and figures describe the same study.
- PMC7616408 provides the same image content for Figures 3 and 4. The Figure 3 comparison uses page 17 of the November 2023 preprint, with the conditions checked against the published Methods and Results. The published supplement was unavailable. Figures S2 to S4 refer to the preprint supplement.
- In Figure S2E the yeast cells also overexpressed Coq8. D164A is a human variant. Growth on glycerol cannot identify an immediate product or a metal bound by yeast Coq4.
- The Q8 isotope fractions concern E. coli. The phenol controls use nine- and ten-unit lipids in C. glutamicum. An undetected peak does not rule out an enzyme-bound or short-lived intermediate in either system.
- Both routes in Figure S4 are proposals. They agree on the product supplied to Coq5. The two C1 arrows in WP287 and the alternative electron carrier model do not establish release of the intervening phenol.
- The carboxyl and uniform tracer profiles in C97 used a different fractionation from the NM101 mass spectra. Loss of the label does not establish the immediate decarboxylation substrate, identify a catalyst or measure CO₂ evolution.
- The early acid percentages come from the indexed abstract of Poon et al. They are fractions of recovered radioactivity. The two methyl derivatives arose during analysis. No native methylation step follows from their detection.
- Table 5 of Ah Law et al. compares two batches of yeast. The product row includes more than one ubiquinone homologue and the recovered counts do not balance exactly. The chase supports relative order without specifying the redox state used by the native enzyme.
- The labeled phenol fraction in NCYC 74 mitochondria and the negative whole-cell phenol result in baker’s yeast involve different preparations and assays. The mold experiment with a longer, partially saturated side chain cannot resolve the yeast intermediate.
- The 39-residue numbering change reconciles the two reports of coq7-1. Sequence agreement at reference positions does not make NM101, JM43 and S288C isogenic. The different DMQ6 detection limits and the use of Q6 as a calibration standard prevent absolute comparisons between studies.
- The manganese study cites a method with precolumn oxidation. The paper does not report separate measurements of the redox forms at collection. Redox ratios cannot be reconstructed from the reported DMQ6 and Q6 totals.
- The two analytes have separate wild-type denominators. The DMQ6 increase was smaller at 10 mM than at 5 mM, although the decline in Q6 was larger. The normalized values cannot be subtracted to obtain a conversion yield.
- Figure 5i labels the treated sample as 5 mM in the legend and 10 mM in worksheet I. Worksheet J omits the dose. The metal and activity means support a qualitative comparison only. Each is from a preparation overexpressing tagged Coq7 with Coq9.
- Figure 5b denotes the Coq7 band as undetected. The three zeros in worksheet B cannot establish complete loss of protein. In Figure 3c, worksheet C has one undetected manganese value in wild type with extra Coq7. The deletion comparison uses the six reported numbers from the two deletion groups.
- The variant and phosphorylation studies were available as indexed abstracts. Reference sequence positions match the newer substitutions. S114E does not prove phosphorylation at Ser114, and the triple alanine construct cannot identify a single Ptc7 substrate site.
- The purified protein lacks residues 1–41. ADP formation alone cannot identify the phosphate acceptor. The phosphate assay supports hydrolysis in vitro. Its physiological contribution remains a prediction.
- Cardiolipin is represented as a class. The vesicle compositions and flotation experiments cannot resolve which acyl chains matter or establish turnover in intact mitochondria.
- W303 complementation and BY4742 inhibitor experiments used different genetic backgrounds. The inhibitor comparison depends on an engineered sensitive allele. Reduced Q6 in these experiments does not identify the impaired individual reaction.
- The tracer follows six ring carbons. The bacterial co-purification experiment recovered octaprenyl lipids. Neither measurement establishes the release of a six-unit yeast phenol or times the removal of the carboxyl carbon.
- The W303 experiments used fluorescent tags. A resolvable domain need not be one enzyme complex. Figure S4 detects Coq9 in detergent extracts and does not identify the proteins in each band.
- Figure 4D and Figure S3 name Coq8 V202C M303C. The Methods list M202C. The cited Reidenbach paper and S288C sequence support the figure labels, but the W303 plasmid sequence was not established.
- Figure S3 shows relative lipid abundances from two experiments. The earlier BY4742 comparison used a labeled precursor and measured new synthesis. The ring label does not follow the carboxyl group.
- Figure 5B displays fewer deletion strains for Coq4 than for Coq6. The coq4 deletion itself has a low Coq9 reporter signal in Figure 3 and no reported domain percentage in either Figure 3 or Figure 5.
- Ozeir Figure 2B and C label the smaller ions 597.2 and 599.2. The text gives 597.3 and 599.3 and describes both p-aminobenzoate ions as ammonium adducts. I used the unambiguous main peaks. Whole-product masses do not identify a single C1 step.
- The selected publisher text identifies S. cerevisiae. It does not establish the exact strain of the lipid assay. The separate W303 reporter series cannot supply that identity.
- The measurements come from the Figure 5 legend and Results. The original bar heights, raw peak areas and individual replicate values were unavailable for independent analysis. The reported Q6 decrease and isotope fractions come from the authors.
- Labeled HHB is an endpoint pool. The label follows the ring and excludes the carboxyl carbon. Neither the rate of HHB formation nor the time of carboxyl loss follows from this endpoint.
- An increase in the unlabeled fraction of Q6 does not establish a longer lifetime. Unlabeled DMQ6 rose while the total fell. Recovered quinones cannot identify the redox state at a catalytic site.
- A similar HHB response in the coq4 deletion does not establish that clioquinol binds Coq4. Effects on the complex or on other steps can also change these pools.
- The mass of 4-HP agrees with a C36H54O2 compound. Its ring assignment also depends on the precursor experiments, redox spectra and reported structures. Alkene geometry is unspecified.
- The electrochemical and mass spectrometry assays used separate preparations. The former deliberately oxidized hydroquinones. Neither gives the cellular ratio of reduced and oxidized 4-HP.
- The FLX1 deletion and Gal-YAH1 comparisons used different backgrounds and precursor concentrations. The FLX1 comparison used four times as much mutant as wild-type cell material. The traces do not quantify full recovery.
- A lower mitochondrial FAD to FMN ratio, lower flux across vesicles and loss of export in isolated mitochondria are distinct measurements. They do not establish one net transport direction during Q6 production.
- Mitochondrial recovery of Fad1 varied with carbon source. Some actin accompanied the mitochondrial fraction. The experiment did not trace FAD to Coq6 or measure its occupancy in the mutant.
- The C1 assignment in mutants constrains the possible order of ring modification. It does not establish the route in wild-type cells, a required 4-HP intermediate or release of a methoxyphenol.
- The mitochondrial band depends on import and cluster loading. In Figure S5 the mature Grx5 intensities at 15, 30 and 45 minutes were 90, 120 and 100 in controls versus 36, 40 and 43 after depletion. This control tracks Grx5 itself. It cannot normalize the amount of imported Yah1 in Figure 3.
- The abstract groups Isa1 and Isa2. Figure 8A marks the mitochondrial [2Fe-2S] assay for Isa2 as undetermined. Figure 3 tests Isa1. I restricted the comparison to Isa1 and did not treat the strong band as evidence for increased loading.
- Fractionation used a C-terminal HA tag on Grx5. The authors displayed marker blots for the targeting mutant and reported similar results for the full-length construct. Sequencing used overproduced Grx5 in a separate preparation.
- The GTP dependence comes from the Amutha et al. abstract. Figure S6 of the later study supplies GTP to every lane. Neither observation identifies a GTPase or the number of nucleotides used.
- The imported tagged precursor, the shortened cytoplasmic reporter and the purified electron donor in the Coq6 study are different preparations. These experiments leave the connection to C5 turnover indirect and cannot assign a C1 catalyst.
- The Casarin article and Figure 3 describe one experiment. The graph gives the order of the displayed means. No equivalence test or detection limit was identified in the caption or accompanying Results. An empty bar position cannot prove zero synthesis.
- The Calderan observations come from the extracted author text and figure captions. The original plates were unavailable for visual reassessment. The later Crivellari comparison comes from the public English abstract only. It does not specify the exact junction.
- The resource table in PMID 38295803 attributes pCM189_COQ4 to Mero et al. I could verify the abstract of PMID 33704555 but could not establish the insert sequence. I have not assigned either thesis hybrid to the D164A experiment.
- The Figure 2 caption in the 1990 study assigns B to C296 and C to C33. The Results assign them in the opposite order. The C296-LH3 rescue in Figure 3 and the separate C33-U1 rescue in the 1992 paper support the enzyme assignments without relying on the disputed labels.
- The fusion experiment used a crude bacterial extract. Phosphatase treatment preceded chromatography. Figure 7B lane 4 reports the C30 product with GST-Coq1. The faint C50 band under coexpression is in Figure 7B lane 3, referred to as Figure 8B in the Results. The fission yeast complex does not establish the assembly of native Coq1.
- The two Okada studies were assessed from their indexed abstracts. The chain substitution and growth comparisons do not assign a particular C1 substrate or yield. Neither the net reaction nor the aromatic labeling experiment establishes whether free C20 or C25 intermediates exist.
- The protein comparisons use steady-state immunoblots. The tagged and untagged COQ1 constructs differ in promoter or copy number. The foreign enzymes also change product supply. The comparisons cannot isolate a direct effect of chain length on stability, binding or catalytic rate.
- The wild-type Coq3 and Coq8 bands have no sequence match in Table S4. I restrict the terminal comparison to matched proteins. Several Coq4 and Coq5 cycles were ambiguous. The reported matches locate the observed forms without establishing that all endogenous proteins have those termini.
- The two cloning descriptions disagree on the orientation of the recombinant Oct1 tag. The authors describe tag removal. They did not establish the terminal residues of the purified enzyme or the precise cut with a fluorescence readout alone.
- The 304-minute wild-type half-life exceeds the three-hour chase. I treat it as a fitted estimate. The assay does not identify the degradation machinery or establish a rule for degradation based on the exposed residue.
- The authors identify the p316 construct for the growth comparison. The lipid panel does not resolve the promoter used in each strain or measure methyl transfer per Coq5 molecule. The F23A substitution could influence activity independently of its effect on processing.
- The two W303 deletion blots differ in the size and statistical support of the Mdm12 effect. Figure 2D shows a marked reduction. Figure 4D labels both deletion comparisons p = 0.1. Read overlap suggests a marker effect without identifying every molecular step. I do not transfer this result to every cassette or background.
- R147* denotes two stops. A negative Coq10 blot cannot establish complete absence of a truncated protein. Retained Mdm12, Mmm1 and Mdm10 abundance also cannot establish normal tether function.
- The mean Q6 labeling signal in R147* exceeded the deletion mean, with substantial variation and no significance mark in Figure 7B for this comparison. The variant pulse used pABA. It does not establish normal synthesis from 4-hydroxybenzoate.
- The ERMES pulse and mitochondrial measurements cannot establish transfer between membranes, feedback inhibition or retention at a contact site. The samples underwent oxidation. The assays cannot distinguish the original quinone and hydroquinone contributions.
- The conditional mmm1-1 cells already showed altered morphology at the permissive temperature. The lipid comparison used two independent experiments. A change in Coq9 clustering does not establish that Coq9 directly binds Mmm1.
- The shared catalog searches for the two articles remained incomplete. The figure lookups did not return verified objects. I inspected the full articles through the LBNL retrieval tool and the linked images in the PMC archive. CBORG tools were unavailable.
- APEX reports accessibility to a local probe. Changes in protein abundance, binding, membrane topology or import could each change the signal. The import experiments on Mrp17 cannot establish an identical route for the Coq proteins.
- The probe comparisons do not follow individual molecules. They cannot show movement from the matrix or identify the location of an intact Q complex.
- Missing control values limit the numerical comparison for Coq4 and Arh1. The workbook and the deposited search derive from the same experiment and do not provide independent replication.
- Yah1 was also detected in the mutant controls without either probe. I did not infer a second location for Yah1 or orient the active site of membrane-associated Arh1.
- The Yah1 peptide spanning residues 54–62 does not identify either end of the protein or show that the recovered molecule bore an iron–sulfur cluster. I checked the published search output without reassigning spectra.
- The main reduction paper specifies the recombinant Yah1 deletion. The separate supplement was unavailable to verify the cloned sequence. I did not assign that boundary to endogenous processing.
- The vanillic acid comparison spans Figure 3A and Figure S3B. The extracts represent 4 and 8 mg of cells. The upper trace of S3B used 3,4-dihydroxybenzoic acid. I compared detection qualitatively across those panels.
- The competition graph has two replicates. I read bounds from the published axis and checked the filled bar heights against the scale using the median across 11 pixels near each bar center. The study did not measure transport or competition with isolated Coq2, and the plotted signals cannot yield a binding constant.
- The feeding study did not trace the carboxyl carbon of vanillic acid. Recovery of Q6 with a methoxylated precursor cannot establish the sequence of modifications in unsupplemented yeast.
- The results with extra Coq8 permit a role in complex assembly. The strains carrying a Coq6 variant or a repressible YAH1 gene could retain residual activity. Human isoform rescue in a yeast host cannot establish the turnover of yeast Coq6.
- The truncation values are approximate ranges from Figure 2D. The strong-promoter result is reported without its underlying measurements. Protein stability and catalytic activity could both affect mitochondrial Q6.
- The LBNL resolver located the open Doimo article at Europe PMC. I inspected the linked figures from the PMC archive. The shared library lookup remained incomplete on retry and CBORG search tools were unavailable.
- The manuscript is a version 1 preprint. Figure 5G shows one product channel for the yeast extract. A missing channel cannot establish absence of geranylphenol.
- The purified plant reaction and the yeast extract differ in protein source and preparation. A transient or enzyme-bound intermediate could escape detection in either assay.
- The displayed yeast sequence matches O13525. The alignment cannot authenticate the expressed clone. The plant alanine substitution and yeast lysine substitution at the aligned glutamate may have different effects.
- The lack of a detectable prenylated acid in the COQ4 deletion is reported in the text. The figure compares DMQ6. It cannot distinguish failure of prenylation from rapid consumption, extraction losses or limited sensitivity.
- The tracer comparison supports a change in the labeled pool. It cannot measure the rate of an isolated step or identify the immediate electron donor.
- The Arh1 kinetic comparison is available here as an abstract. The apparent Michaelis constants concern a cytochrome c assay with bovine adrenodoxin.
- Two ferredoxin equivalents count two changes of oxidation state. The equation does not require two distinct Yah1 molecules.
- The calculated balance assumes a common carrier pool. It cannot establish the source of NADPH, the rate of regeneration or the immediate C1 electron donor.
- The affinity measurement used CtIsu1. The yeast scaffold binding assay used immobilized Yah1–GST. Its response cannot supply a yeast dissociation constant from the thermophilic protein measurement.
- Iron recovered with the targeted Leu1 reporter measures incorporation downstream of assembly. The experiment does not count iron atoms in the initial scaffold intermediate.
- The reconstitution substituted human FDXR. It does not establish the electron transfer rate for the yeast reductase or trace Pos5-derived NADPH to ferredoxin.
- I compared omission controls with the chemical bypass and checked the reciprocal scale in the affinity plot. The thermophoresis and binding results do not identify the immediate electron acceptor.
- The earlier protein mappings, C1 mechanism and ring reaction coefficients are unchanged. I checked the intervening identifier changes against the source revision of the previous review.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20270101T230707Z-yeast-yah1-cluster
kind: record
repository: CultureBotAI/PathwayMech
title: How does yeast Yah1 help build the kind of cluster it needs to carry electrons?
started_at: '2027-01-01T23:06:57.916612Z'
finished_at: '2027-01-01T23:07:07.238672Z'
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
summary: Mature Yah1 helps assemble a new iron–sulfur cluster on Isu1. Newly imported
  Yah1 instead receives a cluster. Binding studies and the separate labeling experiments
  support these two roles. They leave the immediate electron acceptor during assembly
  and the C1 hydroxylation sequence unresolved.
source:
  git_revision: 43ad7eb99af6ff36b254029c1ba707954de84590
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
  - path: data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml
    sha256: 51474711a112a46559f9255396ca767c42d830415cc8deb7da26e27d890e4582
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
  - path: history/records/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate/2027-01-01T224508Z-codex-2b5611.yaml
    sha256: 2ac3e29857f0ea8fa300eb72b60daa5fbfca101435b530f81866cb1c4fb753cb
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-yah1-cluster-0101-application.json
    sha256: 1db9b036cdccf06c3a3f4a976a57937aed2a390dd4e718c3aec40d0ae205e8a4
    role: context
  - path: reviews/structured/20270101T181954Z-yeast-coq-ferredoxin/review.yaml
    sha256: 66dc53a805d7e5ee94bb70f1f4ed7695f1c3d56a3cbd97989ae82d6d465ad311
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
- target_id: WikiPathways:WP287
  path: data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml
  label: Ubiquinol-6 biosynthesis from 4-hydroxybenzoate
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: The complete yeast ubiquinol-6 record, its six exact mappings, detailed
    C1 mechanism and rendered links. I checked the scaffold assay, binding controls,
    mitochondrial reporters and how each relates to delivery of electrons by mature
    Yah1.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - WikiPathways:WP287
checks:
- check_id: render-pages
  name: just render-pages
  command: just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: Rendered all 330 records.
  target_ids:
  - WikiPathways:WP287
- check_id: sssom-export
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All source mappings agree with the earlier export.
  target_ids:
  - WikiPathways:WP287
- check_id: kgx-export
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/m5-yah1-cluster-0101/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/m5-yah1-cluster-0101/kgx
  status: passed
  required: true
  exit_code: 0
  summary: The independently exported 21,126 edges and 6,877 nodes match the page
    downloads.
  target_ids:
  - WikiPathways:WP287
- check_id: lint
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Ruff checks passed.
  target_ids:
  - WikiPathways:WP287
- check_id: validate-strict
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: The closed schema validated 330 records.
  target_ids:
  - WikiPathways:WP287
- check_id: check-identifiers
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: All identifier and label policies passed for 330 records.
  target_ids:
  - WikiPathways:WP287
- check_id: validate-history
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: History checks passed for all record events.
  target_ids:
  - WikiPathways:WP287
- check_id: check-pages
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 330 records agree with the generated pages.
  target_ids:
  - WikiPathways:WP287
- check_id: validate
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Project validation passed for all 330 records.
  target_ids:
  - WikiPathways:WP287
- check_id: test
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8527 passed, 3 skipped, 22 warnings.
  target_ids:
  - WikiPathways:WP287
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: The curation commit passed whitespace checks.
  target_ids:
  - WikiPathways:WP287
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2027-01-01T23:07:05.528141Z'
  support: supports
  snapshot_sha256: 51474711a112a46559f9255396ca767c42d830415cc8deb7da26e27d890e4582
  summary: The record has 82 participants, 18 reaction or process nodes, 287 edges
    including 42 predictions and 160 references. The six protein mappings match their
    S288C cross-references.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20270101T181954Z-yeast-coq-ferredoxin/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2027-01-01T23:07:05.528141Z'
  support: context_only
  snapshot_sha256: 66dc53a805d7e5ee94bb70f1f4ed7695f1c3d56a3cbd97989ae82d6d465ad311
  summary: The previous review showed why ferredoxin regeneration makes the two proposed
    C1 balances agree. It left the identity of the immediate C1 donor open.
- evidence_id: projection
  kind: record_content
  reference: pages/records/WikiPathways_WP287.html
  locator: Rendered record, graph links, C1 mechanism, index, browser, map, source
    mappings and graph downloads.
  accessed_at: '2027-01-01T23:07:05.528141Z'
  support: supports
  summary: All 287 pathway links and eight detailed links resolve. The graph export
    preserves 2,559 direct and 388 endpoint evidence entries. The detailed mechanism
    retains 94 evidence entries. The other 20,839 exported edges are unchanged.
  snapshot_sha256: b5b8f45fdfacb2dea40fd85f1cbfdc2b5a1d79192c90be0270cd71e3c32e6d97
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/yeast-yah1-cluster-0101-application.json
  locator: Application report, identifiers, source digests and history.
  accessed_at: '2027-01-01T23:07:05.528141Z'
  support: supports
  snapshot_sha256: 1db9b036cdccf06c3a3f4a976a57937aed2a390dd4e718c3aec40d0ae205e8a4
  summary: The update links mature Yah1, iron and cysteine to cluster assembly. It
    qualifies the supply of reduced ferredoxin as a prediction and revises the descriptions
    of the cluster product and possible Pos5 contribution.
- evidence_id: methoxy-mitochondrial-conversion
  kind: primary_source
  reference: PMID:7028108
  locator: Authors’ abstract, sentences 1–4. Compound isolated from S. cerevisiae
    mutant 26H; the separate mitochondrial conversion experiment reports yeast and
    rat preparations.
  snapshot_sha256: aeb6c8b07a56228a7e2c31dd9f4559b33f4ef206da023f1a3f03377d578a17f3
  support: supports
  summary: The authors isolated carboxylated methoxyhexaprenylbenzoic acid from 26H
    and reported its conversion to ubiquinone-6 in a separate yeast mitochondrial
    preparation.
  accessed_at: '2026-12-16T01:16:52.572787Z'
- evidence_id: d273-dihydroxy-product
  kind: primary_source
  reference: PMID:6296069
  locator: Sippel et al., p. 1057, Yeast Strains and Media, and p. 1058, Results,
    right column. D273-10B cells received uniformly radiolabeled 4-hydroxybenzoate.
    The purified metabolite had UV maxima at 217 and 253 nm and a molecular ion at
    m/z 562.
  snapshot_sha256: b80543ef9a2c4bf58eadadd47f31baae0105bd3c8fbef78ea7b88fc883c38b1e
  support: supports
  summary: The purified D273-10B compound derived from labeled 4-hydroxybenzoate had
    UV maxima at 217 and 253 nm and a molecular ion at m/z 562. The m/z 518 signal
    was a fragment of that compound.
  accessed_at: '2026-12-16T01:16:52.572787Z'
- evidence_id: ncyc74-mitochondrial-phenol
  kind: primary_source
  reference: PMID:620805
  locator: Methods §§2.2–2.4, pp. 249–250. Table 1 and Results §3.3, p. 251. Figure
    1, p. 252.
  snapshot_sha256: f3569fdecf25e3f6c9a08f416055dbc251b1c42ee2b896b7fda8ed146cc10a4d
  support: supports
  summary: A labeled lipid matched 6-methoxy-2-hexaprenylphenol by repeated TLC. The
    HHB-preloading experiment demonstrated its appearance along with labeled quinones.
  accessed_at: '2026-12-16T01:16:52.572787Z'
- evidence_id: ncyc74-strain-authority
  kind: database
  reference: https://www.ncyc.co.uk/catalogue/saccharomyces-cerevisiae-74
  locator: NCYC 74 heading, species, equivalent strain designations and Details.
  snapshot_sha256: 2857d50ecc0a025ceb5c57e782a70ab1c9a966746a19810a50f32d8bff0d8428
  support: supports
  summary: The named NCYC 74 deposit is S. cerevisiae with equivalent deposits ATCC
    9080 and CBS 2354.
  accessed_at: '2026-12-16T01:16:52.572787Z'
- evidence_id: wp287-ring-series
  kind: database
  reference: WikiPathways:WP287
  locator: Interactions id646fb25b, id55520bdd, id74367dd4 and id1105b8d9. Shared
    graph nodes ca84f, aff04 and f8109.
  snapshot_sha256: 2fc6aa9557d828f6748300397208f8d3ce4a873d72f2f4937f162152a63230f1
  support: supports
  summary: The arrows share the methoxy acid, phenol and diol in that order. This
    establishes diagram continuity. All three transfers remain predictions in yeast.
  accessed_at: '2026-12-18T13:57:32.423908Z'
- evidence_id: methoxy-acid-product
  kind: database
  reference: RHEA:14121
  locator: Rhea 142, directional 14122, products of 14121_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The O-methylation produces CHEBI:57916. The physiological fate of that
    compound is a separate question.
  accessed_at: '2026-12-18T13:57:32.423908Z'
- evidence_id: c1-formal-loss
  kind: database
  reference: RHEA:44769
  locator: Rhea 142, directional 44769, 44768_L and 44768_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The formal loss of carbon dioxide consumes one proton and yields CHEBI:1109.
    The Rhea equation does not establish the yeast enzyme.
  accessed_at: '2026-12-18T13:57:32.423908Z'
- evidence_id: c1-nucleotide-model
  kind: database
  reference: RHEA:44773
  locator: Rhea 142, directional 44773, 44772_L and 44772_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The diagram uses the equation with NADPH, oxygen and one proton. The ring
    product is CHEBI:61472.
  accessed_at: '2026-12-18T13:57:32.423908Z'
- evidence_id: c1-ferredoxin-model
  kind: database
  reference: RHEA:81280
  locator: Rhea 142, directional 81280, 81279_L and 81279_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Two reduced ferredoxins and two protons enter this alternative equation.
    Both formal hydroxylations connect the same phenol and diol.
  accessed_at: '2026-12-18T13:57:32.423908Z'
- evidence_id: diol-acceptor
  kind: database
  reference: RHEA:44752
  locator: Rhea 142, directional 44753, 44752_L and 44752_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The C-methylation uses CHEBI:61472 with S-adenosyl-L-methionine and forms
    CHEBI:61473.
  accessed_at: '2026-12-18T13:57:32.423908Z'
- evidence_id: yeast-coq4-in-hosts
  kind: primary_source
  reference: PMID:38295803
  locator: Figs. 3A–F and 4B–E, plasmid construction, Discussion and limitations.
  snapshot_sha256: fb98a3f28ff2106d97a593225199ff5fdf50332e77fe90e21cea98644a98d4fa
  support: supports
  summary: Yeast COQ4 partly restored Q8 in two bacterial backgrounds. In another
    host, the synthetic yeast sequence supported longer-chain quinones without the
    ring methoxy group. The authors report unsuccessful purified protein assays.
  accessed_at: '2026-12-18T13:57:32.423908Z'
- evidence_id: ancestral-c1-comparison
  kind: primary_source
  reference: PMID:38425362
  locator: Figs. 1b, 3b–d and 4a–d. Follow 3, 4a and 4b.
  snapshot_sha256: 9023aa31b1a902c4f382f625f94b4b45cc5d67077b705a24d0b1fb0c9bf6f6a2
  support: supports
  summary: The reconstitution supports separate phenol and diol formation with reconstructed
    tetrapod enzymes and a monoprenyl substrate. Yeast hexaprenyl flux cannot be read
    from this comparison.
  accessed_at: '2026-12-18T13:57:32.423908Z'
- evidence_id: coq6-mbp-flavin
  kind: primary_source
  reference: PMID:26808124
  locator: Fig. 1A–B and Results on purification, flavin spectroscopy and the soluble
    analog tests.
  snapshot_sha256: f533f50fb233a47a6103ce2045061bdde74717d826f6c051e516dc2bad75ad56
  support: supports
  summary: FAD was present in the tetrameric MBP fusion. The reduced pyridine nucleotides
    failed to reduce that flavin. The assays leave the C1 catalyst and carrier open.
  accessed_at: '2026-12-18T13:57:32.423908Z'
- evidence_id: coq8-reference
  kind: database
  reference: UniProtKB:P27697
  locator: UniProtKB 2026_04, results[0], genes, organism, sequence, SGD cross-reference,
    comments[3].
  snapshot_sha256: 6db1f42338737c45a1565a0646c0fcbee119b7e663244be61048ae4ec7aaf2fa
  support: supports
  summary: The reviewed reference protein from S288C is Coq8, also called Abc1. The
    matrix-side annotation allows a peripheral association. It cannot determine the
    distribution of every tagged form.
  accessed_at: '2026-12-18T13:57:32.423908Z'
- evidence_id: coq8-organization
  kind: primary_source
  reference: PMID:18801050
  locator: Table 1, Figs. 1, 3c and 4, pp. 1267–1273.
  snapshot_sha256: 8ca5740a8c34395ff6b42fa79491ed58a4c515ad84573247dd1b7785a5d99962
  support: supports
  summary: In two yeast mutant backgrounds Coq3-cMyc shifted to lower apparent mass.
    Supplemental Q6 restored respiration without restoring high-mass Coq3. Coq9 remained
    detectable at high mass in BS12-1B. The tagged location and phosphatase experiments
    have distinct readouts.
  accessed_at: '2026-12-18T13:57:32.423908Z'
- evidence_id: coq8-complex-rescue
  kind: primary_source
  reference: PMID:27499294
  locator: PMC5012427, Results and legends for Figs. 3K and 4A–B, D–E.
  snapshot_sha256: e424a1983c9fbc767502cccf2825ffcfbb93720f7b51eb46cb572f18f0704360
  support: supports
  summary: The wild-type yeast protein rescued complex Q abundance where K134H failed.
    The truncated enzyme gave no detectable phosphorylation of COQ mixtures in trans.
    The binding study used bacterial lipids carrying eight prenyl units.
  accessed_at: '2026-12-18T13:57:32.423908Z'
- evidence_id: coq8-ring-tracer
  kind: primary_source
  reference: PMID:29198567
  locator: PMC5819996, strain description, Results and Fig. 6A–G legend, yeast lipid
    LC-MS methods.
  snapshot_sha256: 51119ec022c75286891552c45f988b47e50a06feb0bacd20ca81c237801671d8
  support: supports
  summary: BY4742 cells expressing Coq8 V202C,M303C showed a decrease in newly synthesized
    Q6 and a rise in labeled PPHB6 upon inhibition. The figure legend assigns lipid
    measurements to F and G despite a panel D reference in Methods.
  accessed_at: '2026-12-18T13:57:32.423908Z'
- evidence_id: coq8-abc1-mutants
  kind: primary_source
  reference: PMID:11279158
  locator: Table I, Figs. 1, 2, 6 and 7 and accompanying Results, pp. 18162–18166.
  snapshot_sha256: f5b2aa9f8d55031d5cf52c616e49544a256a76c48aa2b7a0b4af1def2bf16140
  support: supports
  summary: Both CH130-A1 and FYΔABC1 showed a labeled peak in the HHB region and lacked
    the Q6 peak. Genetic complementation used CH130-E1. Abc1-HA cofractionated with
    mitochondria in W303ΔABC1, but insolubility limited interpretation within the
    organelle.
  accessed_at: '2026-12-18T13:57:32.423908Z'
- evidence_id: q6-prenyl-donor-series
  kind: database
  reference: RHEA:44504
  locator: Rhea 142, 44504 directionalReaction 44505. See status, equation, substrates
    44504_L and products 44504_R. / Rhea 142 RDF. 44504 directionalReaction 44505,
    products 44504_R, contains1 Participant_44504_compound_9514, compound Compound_9514,
    accession and name. Check formula, charge and polymerizationIndex.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved forward equation is an all-trans-polyprenyl diphosphate +
    4-hydroxybenzoate => a 4-hydroxy-3-(all-trans-polyprenyl)benzoate + diphosphate.
    44505 lists a 4-hydroxy-3-(all-trans-polyprenyl)benzoate (POLYMER:9514) on the
    product side with coefficient 1. The formula contains a variable number of C5H8
    units. The equation leaves the chain length open.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: q6-c5-carrier-balance
  kind: database
  reference: RHEA:20361
  locator: Rhea 142, 20361 directionalReaction 20362. See status, equation, substrates
    20361_L and products 20361_R. / Rhea 142 RDF. 20361 directionalReaction 20362,
    substrates 20361_L, contains2 Participant_20361_compound_10001, compound Compound_10001,
    accession and name. Follow reactivePart to Compound_10001_rp1, formula and charge.
    / Rhea 142 RDF. 20361 directionalReaction 20362, products 20361_R, contains2 Participant_20361_compound_10000,
    compound Compound_10000, accession and name. Follow reactivePart to Compound_10000_rp1,
    formula and charge.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved forward equation is 4-hydroxy-3-(all-trans-hexaprenyl)benzoate
    + 2 reduced [2Fe-2S]-[ferredoxin] + O2 + 2 H(+) => 3,4-dihydroxy-5-(all-trans-hexaprenyl)benzoate
    + 2 oxidized [2Fe-2S]-[ferredoxin] + H2O. 20362 lists reduced [2Fe-2S]-[ferredoxin]
    (GENERIC:10001) on the substrate side with coefficient 2. The redox center is
    Fe2S2 with charge +1. The unchanged polypeptide cancels between the two sides.
    20362 lists oxidized [2Fe-2S]-[ferredoxin] (GENERIC:10000) on the product side
    with coefficient 2. The redox center is Fe2S2 with charge +2. The unchanged polypeptide
    cancels between the two sides.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: q6-acid-methylation
  kind: database
  reference: RHEA:14121
  locator: Rhea 142, 14121 directionalReaction 14122. See status, equation, substrates
    14121_L and products 14121_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved forward equation is 3,4-dihydroxy-5-(all-trans-hexaprenyl)benzoate
    + S-adenosyl-L-methionine => 4-hydroxy-3-methoxy-5-(all-trans-hexaprenyl)benzoate
    + S-adenosyl-L-homocysteine + H(+).
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: q6-c-methylation
  kind: database
  reference: RHEA:44752
  locator: Rhea 142, 44752 directionalReaction 44753. See status, equation, substrates
    44752_L and products 44752_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved forward equation is 2-methoxy-6-(all-trans-hexaprenyl)benzene-1,4-diol
    + S-adenosyl-L-methionine => 5-methoxy-2-methyl-3-(all-trans-hexaprenyl)benzene-1,4-diol
    + S-adenosyl-L-homocysteine + H(+).
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: q6-c6-carrier-balance
  kind: database
  reference: RHEA:50908
  locator: Rhea 142, 50908 directionalReaction 50909. See status, equation, substrates
    50908_L and products 50908_R. / Rhea 142 RDF. 50908 directionalReaction 50909,
    substrates 50908_L, contains1 Participant_50908_compound_1304, compound Compound_1304,
    accession and name.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved forward equation is a 5-methoxy-2-methyl-3-(all-trans-polyprenyl)benzene-1,4-diol
    + AH2 + O2 => a 3-demethylubiquinol + A + H2O. 50909 lists AH2 (CHEBI:17499) on
    the substrate side with coefficient 1. The paired symbols AH2 and A stand for
    an unspecified hydrogen donor and its acceptor form.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: q6-terminal-quinol
  kind: database
  reference: RHEA:44400
  locator: Rhea 142, 44400 directionalReaction 44401. See status, equation, substrates
    44400_L and products 44400_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved forward equation is 3-demethylubiquinol-6 + S-adenosyl-L-methionine
    => ubiquinol-6 + S-adenosyl-L-homocysteine + H(+).
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: q6-benzoate-ion
  kind: database
  reference: CHEBI:17879
  locator: '#/selected_rows/CHEBI:17879, #/selected_rows/CHEBI:30763. See rdfs:label
    and, where present, chemrof:generalized_empirical_formula and chemrof:charge.'
  snapshot_sha256: 4abe783f920ac71b24bcf98a430a0b671d6096bb96c88f26f399b948ba50eba6
  support: supports
  summary: CHEBI:17879 denotes 4-hydroxybenzoate (C7H5O3, charge -1). CHEBI:30763
    denotes 4-hydroxybenzoic acid (C7H6O3, charge 0).
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: q6-diphosphate-ion
  kind: database
  reference: CHEBI:33019
  locator: '#/selected_rows/CHEBI:33019. See rdfs:label and, where present, chemrof:generalized_empirical_formula
    and chemrof:charge.'
  snapshot_sha256: 4abe783f920ac71b24bcf98a430a0b671d6096bb96c88f26f399b948ba50eba6
  support: supports
  summary: CHEBI:33019 denotes diphosphate(3-) (HO7P2, charge -3).
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: q6-hydrogen-pair
  kind: database
  reference: CHEBI:13193
  locator: '#/selected_rows/CHEBI:13193, #/selected_rows/CHEBI:17499. See rdfs:label
    and, where present, chemrof:generalized_empirical_formula and chemrof:charge.'
  snapshot_sha256: 4abe783f920ac71b24bcf98a430a0b671d6096bb96c88f26f399b948ba50eba6
  support: supports
  summary: CHEBI:13193 denotes hydrogen acceptor (A, charge 0). CHEBI:17499 denotes
    hydrogen donor (H2A, charge 0).
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: q6-ddmq-pair
  kind: database
  reference: CHEBI:27752
  locator: '#/selected_rows/CHEBI:27752, #/selected_rows/CHEBI:61472. See rdfs:label
    and, where present, chemrof:generalized_empirical_formula and chemrof:charge.'
  snapshot_sha256: 4abe783f920ac71b24bcf98a430a0b671d6096bb96c88f26f399b948ba50eba6
  support: supports
  summary: CHEBI:27752 denotes 2-hexaprenyl-6-methoxy-1,4-benzoquinone (C37H54O3,
    charge 0). CHEBI:61472 denotes all-trans-6-methoxy-2-hexaprenylhydroquinone (C37H56O3,
    charge 0).
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: q6-dmq-pair
  kind: database
  reference: CHEBI:28711
  locator: '#/selected_rows/CHEBI:28711, #/selected_rows/CHEBI:61473. See rdfs:label
    and, where present, chemrof:generalized_empirical_formula and chemrof:charge.'
  snapshot_sha256: 4abe783f920ac71b24bcf98a430a0b671d6096bb96c88f26f399b948ba50eba6
  support: supports
  summary: CHEBI:28711 denotes 2-hexaprenyl-6-methoxy-3-methyl-1,4-benzoquinone (C38H56O3,
    charge 0). CHEBI:61473 denotes all-trans-5-methoxy-2-methyl-3-hexaprenylhydroquinone
    (C38H58O3, charge 0).
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: q6-quinone-pair
  kind: database
  reference: CHEBI:52971
  locator: '#/selected_rows/CHEBI:52971, #/selected_rows/CHEBI:52970. See rdfs:label
    and, where present, chemrof:generalized_empirical_formula and chemrof:charge.'
  snapshot_sha256: 4abe783f920ac71b24bcf98a430a0b671d6096bb96c88f26f399b948ba50eba6
  support: supports
  summary: CHEBI:52971 denotes ubiquinone-6 (C39H58O4, charge 0). CHEBI:52970 denotes
    ubiquinol-6 (C39H60O4, charge 0).
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: q6-magnesium
  kind: database
  reference: CHEBI:18420
  locator: '#/selected_rows/CHEBI:18420. See rdfs:label and, where present, chemrof:generalized_empirical_formula
    and chemrof:charge.'
  snapshot_sha256: 4abe783f920ac71b24bcf98a430a0b671d6096bb96c88f26f399b948ba50eba6
  support: supports
  summary: CHEBI:18420 denotes magnesium(2+) (Mg, charge 2).
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: q6-zinc
  kind: database
  reference: CHEBI:29105
  locator: '#/selected_rows/CHEBI:29105. See rdfs:label and, where present, chemrof:generalized_empirical_formula
    and chemrof:charge.'
  snapshot_sha256: 4abe783f920ac71b24bcf98a430a0b671d6096bb96c88f26f399b948ba50eba6
  support: supports
  summary: CHEBI:29105 denotes zinc(2+) (Zn, charge 2).
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: q6-manganese
  kind: database
  reference: CHEBI:29035
  locator: '#/selected_rows/CHEBI:29035. See rdfs:label and, where present, chemrof:generalized_empirical_formula
    and chemrof:charge.'
  snapshot_sha256: 4abe783f920ac71b24bcf98a430a0b671d6096bb96c88f26f399b948ba50eba6
  support: supports
  summary: CHEBI:29035 denotes manganese(2+) (Mn, charge 2).
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: q6-membrane-term
  kind: database
  reference: GO:0031314
  locator: '#/results/0/id, name, aspect and definition/text'
  snapshot_sha256: 69791bb861bebe52d877ee4a61bde5c1303d8b12d32bc5f953bf9475d3549f7c
  support: supports
  summary: The term covers surface-associated components of the mitochondrial inner
    membrane that do not insert into the hydrophobic region.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: q6-complex-term
  kind: database
  reference: GO:0110142
  locator: '#/results/0/id, name, definition/text and aspect'
  snapshot_sha256: 9d8d29a83d02b5e5838cc3a0bb11fe0d4ec84be1c38ca1ef9309a81549977fdb
  support: supports
  summary: The eukaryotic assembly includes Coq3, Coq4, Coq5, Coq6, Coq7 and Coq9
    on the matrix face of the inner mitochondrial membrane. The definition gives no
    copy numbers.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: coq2-membrane-identity
  kind: database
  reference: UniProtKB:P32378
  locator: '#/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/20 / #/comments/4/subcellularLocations/0'
  snapshot_sha256: 7a919aa992ee980ca90f0b8ae8a660c5aa0c701a6e30c6c4ec55d2a87bb22aa9
  support: supports
  summary: COQ2 at YNR041C is the S288C gene for P32378. The reviewed protein record
    links it to SGD:S000005324. This reference identity leaves strain and construct
    differences open. The reviewed record lists a matrix-facing inner membrane location.
    The multi-pass topology is assigned by rule MF_03189.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: coq3-activity-annotations
  kind: database
  reference: UniProtKB:P27680
  locator: '#/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/21 / #/comments/1/reaction
    / #/comments/3/reaction / #/comments/4'
  snapshot_sha256: a56a14e9d725b54fd0908ce57e123302eda3db0dafc6c39e6ba5adce61035f8e
  support: supports
  summary: COQ3 at YOL096C is the S288C gene for P27680. The reviewed protein record
    links it to SGD:S000005456. This reference identity leaves strain and construct
    differences open. P27680 carries the activity annotation RHEA:14121. The record
    cites HAMAP-Rule MF_03190 (ECO:0000255), PubMed 10419476 (ECO:0000269). 3,4-dihydroxy-5-(all-trans-hexaprenyl)benzoate
    + S-adenosyl-L-methionine = 4-hydroxy-3-methoxy-5-(all-trans-hexaprenyl)benzoate
    + S-adenosyl-L-homocysteine + H(+). P27680 carries the activity annotation RHEA:44400.
    The record cites HAMAP-Rule MF_03190 (ECO:0000255), PubMed 10419476 (ECO:0000269).
    3-demethylubiquinol-6 + S-adenosyl-L-methionine = ubiquinol-6 + S-adenosyl-L-homocysteine
    + H(+). The cofactor annotation for Mg(2+) (CHEBI:18420) cites HAMAP-Rule MF_03190
    (ECO:0000255).
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: coq4-c1-family-rule
  kind: database
  reference: UniProtKB:O13525
  locator: '#/comments/1/reaction / #/features/2, #/features/3, #/features/4, #/features/5,
    #/sequence/value'
  snapshot_sha256: 28d8cd8f948ce11859b50efec1e69ab32a3fe98e4363502453b07bb242cfa7a2
  support: supports
  summary: O13525 carries the activity annotation RHEA:44768. The only evidence on
    this reaction is HAMAP rule MF_03111 (ECO:0000255). 4-hydroxy-3-methoxy-5-(all-trans-hexaprenyl)benzoate
    + H(+) = 2-methoxy-6-(all-trans-hexaprenyl)phenol + CO2. His210, Asp211, His214
    and Glu226 in S288C are annotated as zinc sites. All four assignments use MF_03111,
    the same family rule as the cofactor comment.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: coq5-identity
  kind: database
  reference: UniProtKB:P49017
  locator: '#/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/23 / #/comments/4/subcellularLocations/0'
  snapshot_sha256: c9d115a6dc6c0eae1f598e73cdaa02f304089097c44f15d1160592ce03a4dd04
  support: supports
  summary: COQ5 at YML110C is the S288C gene for P49017. The reviewed protein record
    links it to SGD:S000004578. This reference identity leaves strain and construct
    differences open. The P49017 entry places the protein peripherally on the matrix
    side of the mitochondrial inner membrane.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: coq6-c1-family-rule
  kind: database
  reference: UniProtKB:P53318
  locator: '#/comments/2/reaction / #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/22
    / #/comments/8/subcellularLocations/0'
  snapshot_sha256: 0b89ae2d3d74009cefb2007ec97fb08da8b6e3d1f8c4c4ba627d070e0ff5e675
  support: supports
  summary: P53318 carries the activity annotation RHEA:81279. The only evidence on
    this reaction is HAMAP rule MF_03193 (ECO:0000255). 2-methoxy-6-(all-trans-hexaprenyl)phenol
    + 2 reduced [2Fe-2S]-[ferredoxin] + O2 + 2 H(+) = 2-methoxy-6-(all-trans-hexaprenyl)benzene-1,4-diol
    + 2 oxidized [2Fe-2S]-[ferredoxin] + H2O. COQ6 at YGR255C is the S288C gene for
    P53318. The reviewed protein record links it to SGD:S000003487. This reference
    identity leaves strain and construct differences open. The P53318 entry places
    the protein peripherally on the matrix side of the mitochondrial inner membrane.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: coq7-s288c-sites
  kind: database
  reference: UniProtKB:P41735
  locator: '#/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/24 / #/sequence/value,
    #/features/7, #/features/8 / #/sequence/value, #/features/10, #/features/11, #/features/12,
    #/features/13, #/features/14, #/features/15'
  snapshot_sha256: 82f684ecf89fb65ff4c03751163cc2bb31e65fa502e5e689b987cddc96385147
  support: supports
  summary: CAT5 at YOR125C is the S288C gene for P41735. The reviewed protein record
    links it to SGD:S000005651. This reference identity leaves strain and construct
    differences open. The S288C sequence has glutamate at position 194. Rule MF_03194
    assigns that position to the predicted iron sites. The E194K experiment does not
    measure metal occupancy. The S288C reference has Ser20, Ser28 and Thr32. The entry
    lists phosphorylation at these positions and linked mutagenesis. The reference
    sequence cannot verify the exact sequence of an assay plasmid.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: coq9-s288c-sites
  kind: database
  reference: UniProtKB:Q05779
  locator: '#/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/17,
    #/sequence/length / #/sequence/value, #/genes/0 / #/comments/0'
  snapshot_sha256: 3317688d98427d2f796e270d46573a413cc697a61db6172dccdacbe57bfe9dfe
  support: supports
  summary: The 260-residue S288C entry Q05779 represents COQ9 (YLR201C, SGD:S000004191,
    GeneID 850898). The sequence is a reference for taxon 559292. The studies specify
    their own yeast strains and alleles. S288C Coq9 contains Glu55, Arg107, Gln151
    and Gln256. The original TS19 and coq9-1 experiments used different yeast strains
    and alleles. The reviewed entry assigns participation in Q synthesis. It labels
    the mechanistic proposal of membrane deformation and direct presentation to Coq7
    as inferred by similarity.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: coq10-reference
  kind: database
  reference: UniProtKB:Q08058
  locator: '#/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/19, #/uniProtKBCrossReferences/16,
    #/sequence/length / #/comments/0, #/comments/1'
  snapshot_sha256: dffae4337849ded693f6287a99f1c0687f377a4f5b12e6c2dde5603d076ee817
  support: supports
  summary: The 207-residue S288C entry Q08058 represents COQ10 (YOL008W, SGD:S000005368,
    GeneID 854154). The sequence is a reference for taxon 559292. The studies specify
    their own yeast strains and alleles. The reviewed entry describes a requirement
    for Q function in respiration and interaction with Q. It treats chaperone activity
    or transport to respiratory complexes as possible roles.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: coq11-reference
  kind: database
  reference: UniProtKB:Q05892
  locator: '#/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/17, #/uniProtKBCrossReferences/14,
    #/sequence/length / #/comments/0, #/comments/2, #/comments/4'
  snapshot_sha256: 60f0dd19f4cda30b0910c935cd2c7e628a511a54242e4e48eb6eebc17c4e7dee
  support: supports
  summary: The 277-residue S288C entry Q05892 represents COQ11 (YLR290C, SGD:S000004281,
    GeneID 850997). The sequence is a reference for taxon 559292. The studies specify
    their own yeast strains and alleles. The entry describes Coq11 as a component
    of the CoQ enzyme assembly and also as associated with the mitochondrial ribosome.
    The MIOREX name refers to the latter context. Loss of COQ11 impairs new Q synthesis.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: ptc7-reference
  kind: database
  reference: UniProtKB:P38797
  locator: '#/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/17,
    #/sequence/length / #/comments/0, #/comments/8, #/comments/9'
  snapshot_sha256: 7cf932833cb04f70d52c1a4f22032198503668a3640ed9a9d60eebc541c97ae1
  support: supports
  summary: The 343-residue S288C entry P38797 represents PTC7 (YHR076W, SGD:S000001118,
    GeneID 856475). The sequence is a reference for taxon 559292. The studies specify
    their own yeast strains and alleles. The function comment describes Coq7 dephosphorylation.
    The disruption comment reports reduced Coq7 phosphorylation after PTC7 loss, opposite
    to the cited Figure 6 staining. The caution records conflicting Q phenotypes.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: coq4-import-abstract
  kind: primary_source
  reference: PMID:11469793
  locator: PubmedArticleSet/PubmedArticle/MedlineCitation/Article/Abstract/AbstractText,
    antiserum localization and mitochondrial import.
  snapshot_sha256: 090e16c370a0ef9c5f67a3c8fda2ca42d3d8f0616ddec85f5d3568b345ed067a
  support: supports
  summary: The authors report peripheral Coq4 association with the inner membrane
    on the matrix side and membrane potential-dependent import.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: coq4-substitutions
  kind: primary_source
  reference: PMID:19022396
  locator: Figure 1, conserved motif and first Results paragraphs on yeast coq4 alleles.
    / Methods on Coq3 O-methyltransferase and Results accompanying Figure 2. / Figures
    4A and 6A and the gel filtration and native electrophoresis Results.
  snapshot_sha256: 5a629e92d1e607fd1bbf524caa93157a8752406fca725db3145c546f66f93d9c
  support: supports
  summary: The authors propose an HDxxH motif followed by eleven residues and glutamate.
    E226K in coq4-1 changes that final position. The coq4-2 allele instead substitutes
    lysine at Glu121. Mitochondria from coq4-1 retained activity of 6.0 versus 9.8
    pmol methyl groups per mg mitochondrial protein per hour in the wild type. The
    assay used a farnesylated quinone analog with NADH, DTT and zinc. Coq3 protein
    and methylation activity shifted in coq4-1 extracts. The native gels show redistribution
    of Coq3 toward lower mass in coq4-1 and coq4-2 compared with W303-1B. A small
    high-mass signal persisted in coq4-1 on longer exposure.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: coq5-respiratory-rescue
  kind: primary_source
  reference: PMID:9083048
  locator: Europe PMC resultList.result[0].abstractText, respiratory complementation
    in yeast and in the ubiE mutant.
  snapshot_sha256: ee4fc6d1db46fb79707e25e74478759d39e185191bee85d0a3d6c4059d9a6aaf
  support: supports
  summary: Cloned COQ5 restored respiratory growth in yeast and complemented the respiratory
    defect of an E. coli ubiE mutant. The authors infer a methyltransferase role from
    the genetic comparison.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: coq5-allele-series
  kind: primary_source
  reference: PMID:14701817
  locator: Europe PMC resultList.result[0].abstractText, allele comparisons for coq5-2,
    coq5-5 and coq5-3. / Europe PMC resultList.result[0].abstractText, Coq3 and Coq4
    in the null and the four coq5 alleles. / Europe PMC resultList.result[0].abstractText,
    yeast submitochondrial localization.
  snapshot_sha256: 6880d6097dc1da1885dd5d2e8eab704afa3f06cda14fd02dd3e6626ebe4753ba
  support: supports
  summary: Yeast COQ5 rescued the tested mutants. The bacterial homolog rescued only
    coq5-2 and coq5-5, which retained Coq5 protein near wild-type levels. The G304D
    mutant retained measurable mitochondrial C-methyltransferase activity despite
    much lower Coq5 abundance. Coq3 and Coq4 were detected in the parent and coq5-2
    and coq5-5 strains. Neither was detected in the coq5 null or in the coq5-3 and
    coq5-4 strains. The last two alleles encode G304D and a stop at residue 93 respectively.
    The authors report that Coq5 associates peripherally with the mitochondrial inner
    membrane on the matrix side.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: coq5-methyl-acceptor
  kind: primary_source
  reference: PMID:9083049
  locator: JBC 272, pp. 9186–9187, C-Methylation Assays and Figure 7A–C. / JBC 272,
    pp. 9185–9187, mitochondrial C-methyltransferase assay and Figures 6 and 7. /
    JBC 272, pp. 9187–9188, Discussion of NADH, freezing and autoxidation.
  snapshot_sha256: 901d70efaa56c85f61e1c0a101b2d6fe5c837397c0125329e31508776730f54b
  support: supports
  summary: A radiolabeled product co-eluted with farnesylated DMQ in assays with W303–1B
    mitochondria. Activity fell to background in the coq5 null carrying YEp13 and
    returned with pG17/T1. The authors report 0.05 and 0.38 pmol per mg protein per
    hour for the parent and rescue respectively. The yeast assay supplied oxidized
    2-methoxy-6-farnesyl-1,4-benzoquinone (compound 3) and methyl-labeled S-adenosylmethionine.
    The DMQ standard (compound 6) and Q3 eluted in fractions 16 and 18 respectively.
    Omitting mitochondria or the acceptor removed activity. NADH increased product
    formation 2.3-fold in fresh mitochondrial preparations. The authors proposed reduction
    of the added quinone before methyl transfer and attributed recovery of the product
    as quinone to autoxidation.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: yah1-depletion-lipid
  kind: primary_source
  reference: PMID:20534343
  locator: HAL manuscript pp. 11–12, Figure 5A–C and legend. / HAL manuscript pp.
    16–17, Discussion of C5 and C6 hydroxylation and Figure 7 model.
  snapshot_sha256: 6a1d16eeaae9e992949e36aca0b72662bae7b0acfd63d3ea92d3edf3f94233ce
  support: supports
  summary: Under Yah1 depletion the compound at approximately 800 seconds gave a protonated
    ion at m/z 519.41962. The authors assigned a C5-unsubstituted hexaprenylhydroxyphenol.
    Adding 4-hydroxybenzoate increased that pool, whereas pABA favored the amino analog.
    Depletion blocked an earlier hydroxylation. The authors explicitly left open whether
    the same reductant system serves Coq7. Their proposal for Coq6 at C1 was a model.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: coq3-yeast-acid-control
  kind: primary_source
  reference: PMID:10777520
  locator: Figure 1, p. 12382, Methyltransferase Activities, p. 12384 and Figure 6A,
    p. 12385. / Table I, Figure 1, Figure 3 legend, yeast transformation on p. 12383
    and Figure 6 legend on p. 12385. / Figure 6B–C and associated Results, p. 12385.
    / Quinone quantification on pp. 12383–12384, Figure 5A–B and Results on p. 12385.
  snapshot_sha256: 0779e0f3d85b17273ccebbd45aedf937f7b322261efb559195364d2a05e5d3de
  support: supports
  summary: The yeast COQ3 arm gave a radioactive peak in fractions 8–9 for the methylated
    product of 3,4-dihydroxy-5-farnesylbenzoic acid. The methods subtract background
    at the expected product peak using the vector control. Compound 2 retains its
    carboxyl group. In JM45 lacking COQ3, pRS12A2-Sma supplies single-copy yeast COQ3.
    The sequence alignment identifies yeast P27680. Figure 6 uses squares for the
    yeast gene and triangles for pAH01 vector. The two human constructs have separate
    symbols. Yeast COQ3 gave a labeled product in fractions 16–17 from demethyl-Q3.
    The authors report about 30-fold greater activity with this late analog than with
    the early acid. Panel C used a third substrate, a farnesylated phenol. Electrochemical
    HPLC resolved Q6H2 and Q6 using standards. With the yeast COQ3 plasmid most Q
    was reduced in both glycerol and dextrose cultures. The deletion control had no
    detectable Q. Error bars report three injections. This comparison did not trace
    the ring precursor.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: coq7-integrants
  kind: primary_source
  reference: PMID:16624818
  locator: Table 2, WtCoq7, E194KCoq7, E194KCoq7:pNMQ71 and null rows, and Figure
    4. / Table 1, construction of integrants and Results before Figure 3. / Figures
    5–6 and 8, Results on mitochondrial protein abundance and blue native gels.
  snapshot_sha256: 2130f2b12e0b6ded241bed619e7692801c8cf6b52e2ac7c314e17ed7a0e57ab6
  support: supports
  summary: In galactose cultures the wild-type integrant contained Q6 and DMQ6 at
    27.1 and 0.92 pmol per mg wet pellet. E194K had undetectable Q6 and 8.61 DMQ6.
    Neither was detected in the null. With yeast COQ7 on pNMQ71, E194K had 12.7 Q6.
    Values are means of three injections. The authors introduced the E194K or wild-type
    COQ7 allele at the COQ7 locus in the JM43 deletion background. This comparison
    avoids other possible defects in the original chemically induced mutant. The coq7
    deletion depressed Coq3 and Coq4 more than E194K. A high-mass fraction containing
    Coq3 persisted in the E194K strain. Added Q6 restored a high-mass Coq3 species
    even in the absence of Coq7.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: coq5-ring-label
  kind: primary_source
  reference: PMID:22593570
  locator: Printed pp. 23575–23576, Figure 5C, 13C6-4-HB trace at 4.57 min, and accompanying
    Results. / Printed p. 23575, Results identifying the purified compound in the
    coq5 mutant, and Figure 5B–C. / Figures 5A and 6A–B, yeast coq7 deletion with
    excess Coq8, Results and electrochemical detection methods.
  snapshot_sha256: e4abc186d9c87a94f6e6a5538ef42b7551ca87955ea1510db43a27abca027db0
  support: supports
  summary: A W303 coq5 deletion carrying p4HN4 for Coq8 overexpression gave the 553.4
    to 159.0 transition assigned to ring-labeled DDMQ6 after two hours with labeled
    4-hydroxybenzoate. The panel includes the no-plasmid comparison and separate pABA
    traces. The purified unlabeled compound gave a protonated ion at m/z 547.4150,
    close to 547.4151 calculated for C37H55O3+. Panel B compares pFL44 carrying COQ8
    with vector alone by electrochemical detection. Panel C uses a different COQ8
    plasmid and mass spectrometry. In W303 coq7 deletion cells with pFL44 expressing
    Coq8, 4-hydroxybenzoate gave DMQ6. The 2,4-dihydroxybenzoate bypass yielded Q6
    and respiratory growth. The electrochemical method oxidizes lipids before separation.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: dmq6-supplementation
  kind: primary_source
  reference: PMID:19002377
  locator: Figures 6–7 and Discussion on pulse incubation. Compare Table 1 with the
    Figure 6 legend. / Figure 8 and Results on overexpression of ABC1/COQ8 and COQ4
    in the coq7 null.
  snapshot_sha256: 706b1af224cd03b10b17b27afce283bc9980825c4a43a62df9dd55b466ae6c2a
  support: supports
  summary: The coq7 null produced a labeled DMQ6 peak from [14C]4-hydroxybenzoate
    with added Q6. The authors did not detect this peak without the supplement in
    that assay. Strain designations vary, so the comparison is given by genotype.
    Extra copies of ABC1/COQ8 promoted accumulation of DMQ6 in the absence of Coq7.
    Overexpression of COQ4 gave a smaller effect.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: dmq6-isotope-sensitivity
  kind: primary_source
  reference: PMID:24406904
  locator: Figure 8 (F8), 42 h comparison and Results on exogenous Q6 and late intermediates.
    / Results associated with Figure 8, paragraphs on contaminating DMQ6 and the sensitivity
    of LC-MS/MS. / Results section 3.3 and Figures 4–5. / Section 3.1, Figure 2A–B,
    fractionation of untagged Coq2 and Coq7.
  snapshot_sha256: df650e50a998a4b0ab4de3dbc6f5944c5c0e373cda1ad8fcc0d13f479a40b70d
  support: supports
  summary: After feeding ring-labeled 4-hydroxybenzoate to coq7 deletion cells, the
    labeled DMQ6 signal at 4.56 min gave the 567.0 to 173.0 transition. Peak area
    relative to Q4 was 0.0665 without added Q6 and 0.215 with Q6. These are signal
    ratios. The Q6 supplement contained some DMQ6. Label in the newly synthesized
    ring distinguished endogenous product. The authors could detect a small signal
    even without supplementation by extracting more cells. Extra Coq8 restored high-mass
    Coq4 and Coq9 species in coq3, coq5 and coq6 null cells. In the coq7 null it restored
    high-mass Coq4 but Coq9 migrated at low mass. The coq4 deletion did not yield
    the same high-mass assembly. Both proteins remained in the pellet after sonication.
    Carbonate released Coq7 like Atp2, whereas Coq2 remained with the integral membrane
    marker. Both resisted protease in mitoplasts until detergent was added.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: coq9-topology-and-recovery
  kind: primary_source
  reference: PMID:17391640
  locator: Sub-mitochondrial Localization of Coq9p and Figure 1A–B, JM43. / Figure
    4A–B, native electrophoresis of wild-type digitonin extracts. / Table 1 and Figure
    5, immunoprecipitation from W303ΔCOQ9/ST8.
  snapshot_sha256: 821159566328c6d3b4b2329d6409b2bdb4f69e96df984121adb79a447e4f96fa
  support: supports
  summary: Untagged Coq9 remained membrane-associated after sonication and entered
    the supernatant after alkaline extraction. Protease protection placed the protein
    on the matrix side. Coq3, Coq4 and Coq9 migrated above the 669 kDa marker. Coq5
    and Abc1/Coq8 were not detected in that mass range. The size estimate derives
    from migration relative to other proteins. The integrated Coq9-HA protein brought
    down Coq4, Coq5, Coq6 and Coq7. The authors did not detect Coq3 or Coq8 in that
    pull-down and noted loss of Coq8 during incubation. Antibody and tag omission
    controls were negative.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: coq-complex-purifications
  kind: primary_source
  reference: PMID:25631044
  locator: Figure 3, CNAP3 and W303 lanes, and Results listing the recovered proteins.
    / Figure 2B and Results on the three-hour labeling experiment. / Figure 9 and
    associated Results, CA-1 versus W303. / Table 1, Figure 7C and G and corresponding
    Results, BY4741 ylr290c deletion.
  snapshot_sha256: c221267a8fde55701e66fb5ab79f8d9dcc609b246ab3ae5180e7529dc699a0c9
  support: supports
  summary: Tandem purification of Coq3-CNAP from digitonin extracts recovered Coq4,
    Coq5, Coq6, Coq7 and Coq9. Atp2 and Mdh1 were undetectable in eluates. The authors
    distinguish tagged Coq3 from a nonspecific band. New Q6 from ring-labeled 4-hydroxybenzoate
    was similar to wild type for CNAP3 and CNAP6 but only 70% of wild type for CNAP9.
    The measurement summed quinone and quinol, with two biological samples and two
    injections each. Coq4, Coq5 and Coq7 were recovered with YLR290C-CNAP. Coq7 gave
    a weak signal reproduced in independent blots. Neither Atp2 nor Mdh1 was detected
    in the eluate. After three hours the deletion produced 6.1% of wild-type labeled
    Q6 from 4-hydroxybenzoate, summing both redox forms. Labeled HHB increased. The
    4.5% value was from pABA. Each comparison used two biological samples with duplicate
    injections.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: coq9-temperature-allele
  kind: primary_source
  reference: PMID:26008578
  locator: Section on sequencing TS19 and Figure 4A–C, reconstruction in W303 lacking
    COQ9. / Figures 5B–E and 6 and Results on temperature-dependent abundance.
  snapshot_sha256: ef4e12b73aa91026b681a9d21489212dcb9d89127c7d4313d1182441bea5797f
  support: supports
  summary: TS19 contains two upstream changes and E55G, R107G and Q256L. The three
    amino acid replacements together recapitulated the temperature-sensitive phenotype.
    The two upstream changes did not affect the growth test. In TS19, Coq4 and Coq7
    tended to decrease at 37 °C despite stable transcript levels. Coq6 and Coq7 at
    that temperature were quantifiable in only one of two blots. Figure 7 used labeled
    pABA.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: coq9-human-rescue
  kind: primary_source
  reference: PMID:28736527
  locator: Figures 1 and 2D, lipid methods and Results on labeled Q6. / Figure 3 and
    accompanying Results on the W303 TS19 mitochondrial immunoblots.
  snapshot_sha256: e29adba06926d58fc2659080fc0659953f46551591d2ba25313e18450f3cf140
  support: supports
  summary: In TS19, human COQ9 and multicopy yeast COQ8 increased labeled Q6 from
    4-hydroxybenzoate at 25 °C. Only human COQ9 increased this signal at 37 °C. The
    12.5-hour assay summed both redox states. Human COQ9 failed to rescue glycerol
    growth in the null even with excess Coq8. In TS19 cells, Coq4, Coq6 and Coq7 declined
    at the higher temperature despite increased mutant Coq9. Human COQ9 increased
    their abundance at 25 °C. Atp2 served as a loading control.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: coq8-tetrapod-comparison
  kind: primary_source
  reference: PMID:42525751
  locator: Figure 1A, construct methods, Results on COQ3 phosphorylation and Figures
    2 and 4–5.
  snapshot_sha256: f073f99e7ffcd8ae5d6d76b6b0b970655393ac2971f242bbf192ce717521478a
  support: supports
  summary: The reconstitution used ancestral tetrapod enzymes and short-chain lipids.
    The authors found that phosphorylation of COQ3 required high concentrations of
    TetCOQ8B. The lipid binding and extraction assays used reconstructed proteins.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: coq10-stage-dependence
  kind: primary_source
  reference: PMID:23270816
  locator: Table 1, Figure 8A–E and Results on growth stage in W303. / Figure 9E,
    Results on plasmid rescue and comparison with late logarithmic growth.
  snapshot_sha256: 729605ec4e417c8d62eb56f8a5872bbe36a4dfdef4b4e00e8a2e4eedf91cdc3d
  support: supports
  summary: In early logarithmic growth the coq10 deletion incorporated nearly 80%
    less labeled precursor into Q6 than wild type, with 4-hydroxybenzoate and pABA
    tested separately. Labeled HHB rose. Intermediate comparisons were relative because
    standards were lacking. The Q6 difference narrowed later. After three hours of
    early log labeling, overexpression of yeast COQ10 raised new Q6 from 4-hydroxybenzoate
    by 39% relative to the deletion control. The reported increase with pABA was 110%.
    Extra COQ8 also increased synthesis. None restored wild-type output in this early
    comparison.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: coq10-coq11-compensation
  kind: primary_source
  reference: PMID:32205446
  locator: Figure 4A–B, Table 1 and stable isotope labeling methods. / Figure 5A–E,
    Q6 in cells and purified mitochondria and mitochondrial mass controls. / Figure
    2A–C, respiratory plates and oxygen consumption Results. / Figure 7A–B and Results
    on two-dimensional native gels.
  snapshot_sha256: 00158aca7468b59b21a70a372d97406ebd9428e027ec51370e884e3b8f00010e
  support: supports
  summary: Both single deletions reduced new Q6 in a four-hour 13C6-4-hydroxybenzoate
    pulse in galactose medium. Removing COQ11 in the coq10 deletion raised new whole-cell
    Q6 only slightly. The total pool remained below wild type. Compared with the coq10
    single deletion, the double mutant had five times as much mitochondrial Q6 per
    unit of mitochondrial protein. Three measures gave comparable mitochondrial mass
    across strains. Whole-cell amounts remained below wild type. Additional deletion
    of COQ11 restored growth on respiratory medium and oxygen consumption in the coq10
    mutant. Maximal respiration in the double deletion reached the wild-type level.
    Large assemblies marked by Coq4 and Coq9 were depleted in the coq10 deletion.
    Removing COQ11 as well restored much of the high-mass signal, with smaller species
    still detectable.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: ptc7-phosphate-release
  kind: primary_source
  reference: PMID:23940037
  locator: Figure 5E–F, Results on in vitro dephosphorylation and the phosphate-release
    method. / Table 1, Figure 6A–B and accompanying Results on Coq7-V5. / Table 2,
    COQ7-AAA plasmids, and Results discussing Figure 6B. / Table 1 and Figure 2, mitochondrial
    quinone measurements in BY4742.
  snapshot_sha256: 3ca84f18deef4f54168968c3dee9da95c471000f609b5f998374254b55f62605
  support: supports
  summary: The authors measured bound label separately from radioactive phosphate
    released into the supernatant. GST-Ptc7 dephosphorylated labeled GST-Coq7. BSA
    served as a negative control and human PP2C as a phosphatase comparator. BY4742
    cells lacking PTC7 showed stronger Coq7 phosphorylation by Pro-Q staining than
    wild type or the AAA comparison. The V5 signal covered a broader range on two-dimensional
    gels. The authors discuss additional possible modifications. The plasmid descriptions
    list S20A, S28A and S32A, whereas the discussion of the Coq7-V5 spots identifies
    the third position as threonine. The release experiment did not resolve individual
    phosphosites. The authors report decreased mitochondrial Q6 in the ptc7 deletion
    after five days on glucose or glycerol and recovery with PTC7 complementation.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: ptc7-independent-deletion
  kind: primary_source
  reference: PMID:28076776
  locator: Results on respiratory growth and oxygen consumption, Figure 1D–E and text
    referring to Figure S1C. / Figure 1B–C, phosphatase activity and Methods on recombinant
    Ptc7.
  snapshot_sha256: 38914b43be3e2c1453e02857ac97c157322f959460acc81a6d8b79b077776dfc
  support: supports
  summary: The authors report impaired respiratory growth and oxygen consumption but
    no detectable coenzyme Q defect in their deletion strain. The Q comparison is
    taken from the main text. Recombinant Ptc7 lacking 38 N-terminal residues favored
    Mn2+ over Mg2+ in the pNPP assay. Mutagenesis of conserved aspartates abolished
    activity. The substrate in this comparison was a small phosphate ester.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: ptc7-isoform-comparison
  kind: primary_source
  reference: PMID:28739803
  locator: Figure 9A–D and Results on Ptc7 isoforms. / Table 1 and Figure 9A–C, BY-derived
    strains and isotope experiment. / Figure 10C–D and analysis of CoQ6 and intermediates.
  snapshot_sha256: 13d60e603bbbaa0d139783d83b8e56205be14c7e09d733329ad0d894858a9b47
  support: supports
  summary: Relative to expression of both forms, exclusive spliced expression increased
    Q6 production and exclusive nonspliced expression decreased it. The deletion gave
    no significant change. Coq7 abundance did not differ significantly. The nonspliced
    product appeared more abundant. The genomic HA construct TJY7114 expressed both
    forms. TJY7116 expressed only the spliced product and TJY7118 only the nonspliced
    product. TJY7142 lacked PTC7. The three-hour pulse used ring-labeled 4-hydroxybenzoate
    and three biological replicates. New HHB, DMQ6 and Q6 were higher with the spliced
    form than with the nonspliced form. Ratios of intermediate to end product were
    comparable. The method oxidized hydroquinones before mass spectrometry.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: coq7-phosphosite-models
  kind: primary_source
  reference: PMID:28357388
  locator: Table 1, Figure 1A and E–F, Results on Coq7 variants and Methods on Q6
    quantification.
  snapshot_sha256: 7ab994d1aa02ad2755899df3c77ebb183f223a157d12aa36aa070e0e2e1ace08
  support: supports
  summary: In the BY4741 coq7 deletion, pAAA raised mitochondrial Q6 and pDED lowered
    it compared with pNMQ7. Both reduced coupled respiratory activities. The alleles
    model different phosphorylation states.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: q6-pos5-phenotype
  kind: primary_source
  reference: PMID:41926382
  locator: Figure 4B–C, Results on budding yeast, Table 1 and CoQ extraction and measurement.
    / Results on mitochondrial targeting, precursor supplementation and discussion
    of Pos5.
  snapshot_sha256: 091210353127d6f4b07a23687387915e3a7ad7f6dca467ca0c4b24b956405e1c
  support: supports
  summary: The authors report about one fifth as much Q6 in the S. cerevisiae pos5
    deletion as in wild type. MK1601 and BY4741 differ in mating type and auxotrophies.
    The general method lists Q6 as an internal standard without specifying an exception
    for this Q6 comparison. The kinase targeting and precursor rescue experiments
    concern CoQ10 in S. pombe. The study does not localize an NADPH-dependent reaction
    in the budding yeast Q6 pathway.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: q6-gpml-roles
  kind: database
  reference: WikiPathways:WP287
  locator: WP287_r20261010185255. DataNodes b9cc2, ca84f, aff04, a9a and f8109. Conversion
    id55520bdd, conversion id74367dd4 with anchor eae01 and catalysis arrow id2a2637f6.
  snapshot_sha256: 2fc6aa9557d828f6748300397208f8d3ce4a873d72f2f4937f162152a63230f1
  support: supports
  summary: The diagram separates carboxyl loss and oxygenation at C1. Its Coq6 arrow
    at C1 is withheld because native yeast catalysis remains unverified. The benzoate
    label points to the free acid. Grouped donor and acceptor nodes do not specify
    stoichiometry.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: q6-protein-mappings
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/stream
  locator: 'UniProtKB proteome, #/results/2200, 767, 3413, 1807 and 2021, primaryAccession,
    organism, genes and SGD cross-references.'
  snapshot_sha256: 1378282d22c5518215707964664b55946f468ba74a227a6ea1bbf27db69ddbc4
  support: supports
  summary: The five original S288C entries for COQ6, COQ3, COQ2, CAT5 and COQ5 agree
    with the mapped yeast identities P53318, P27680, P32378, P41735 and P49017. Experimental
    strains and constructs require separate checks.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: pos5-identity
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/Q06892.json
  locator: 'Q06892, entry 182, #/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/20,
    #/comments/0 and #/comments/1/reaction.'
  snapshot_sha256: 6641f231d137a650265907159b518cc808aa8322fd2927691ff6151af8183aa7
  support: supports
  summary: POS5, YPL188W in S288C, encodes a kinase that can produce NADPH from NADH.
    This does not establish direct electron transfer to a Q6 pathway enzyme.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: q6-order-scheme
  kind: primary_source
  reference: PMID:38295803
  locator: PMC7616408, Figure 1A, upper and lower routes between nP-HB and the methoxylated
    hydroquinone. See the F1 legend and EMS198315-f001.jpg. / PMC7616408, Figure 1A
    and color key in the F1 legend, EMS198315-f001.jpg. / PMC7616408, Figure 1A, upper
    branch and legend on the illustrated redox states.
  snapshot_sha256: fb98a3f28ff2106d97a593225199ff5fdf50332e77fe90e21cea98644a98d4fa
  support: supports
  summary: For yeast the side chain has six units. The lower route places Coq6 and
    Coq3 before carboxyl loss and C1 oxygenation. The upper route places these enzymes
    after both C1 changes. Red question marks indicate unresolved steps on both routes.
    The two Coq6 arrows lead to products hydroxylated at C5. The orange yeast labels
    Yah1 and Arh1 sit beside those arrows. Neither arrow takes the methoxyphenol as
    substrate. The authors draw ring intermediates in reduced form and show a possible
    quinone counterpart above the unmethylated diol. The scheme does not measure a
    redox ratio or the state delivered to Coq5.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-coq4-rule
  kind: database
  reference: UniProtKB:O13525
  locator: '#/comments/0/texts/0 and #/comments/1/reaction/evidences/0. See HAMAP
    MF_03111, Saccharomyces catalytic activity. / #/comments/2/cofactors/0 and its
    cited rule MF_03111, Features, From COQ4_HUMAN (Q9Y3A0).'
  snapshot_sha256: 28d8cd8f948ce11859b50efec1e69ab32a3fe98e4363502453b07bb242cfa7a2
  support: supports
  summary: The function comment qualifies the carboxy-lyase assignment by similarity.
    The separate reaction field cites the family rule alone. The PubMed evidence on
    organization of the complex does not attach to that reaction field. The zinc annotation
    cites the same rule as the predicted decarboxylation. The template for the four
    zinc features in that rule is the human protein, at positions 163, 164, 167 and
    179. Those are not coordinates in the yeast protein.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-coq6-rule
  kind: database
  reference: UniProtKB:P53318
  locator: '#/comments/0/texts/0 and #/comments/1–2/reaction/evidences. See HAMAP
    MF_03193, Saccharomyces catalytic activities.'
  snapshot_sha256: 0b89ae2d3d74009cefb2007ec97fb08da8b6e3d1f8c4c4ba627d070e0ff5e675
  support: supports
  summary: The function comment describes electron transfer from NADPH through Arh1
    and Yah1. The C5 reaction includes a yeast paper among its evidence. The C1 reaction
    carries only the family rule and specifies reduced ferredoxin.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-first-model
  kind: primary_source
  reference: PMID:15792955
  locator: Figure 1, p. 20232 and last Discussion paragraph on p. 20237.
  snapshot_sha256: 94afa8a0800d85376f9ea436d1decba73d3c0ea069c0696c1f4cf475d78f9485
  support: supports
  summary: This historical scheme assigns the acid decarboxylation to an unknown protein.
    The authors infer a structural role for Coq4 and leave its possible enzymatic
    activity and the subunit ratios unresolved.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-early-coq6
  kind: primary_source
  reference: PMID:15548532
  locator: Figure 1 and legend, p. 2677. Follow the lower branch with six isoprene
    units and the arrow after the methoxyphenol.
  snapshot_sha256: ead506b532a2dc986ab5d23af7c4df2d283f50624f7d5c99a8f36f385714f49f
  support: supports
  summary: The 2005 yeast scheme assigns Coq6 to hydroxylation after the methoxyphenol.
    The first ring hydroxylation and the preceding carboxyl loss are marked as unknown.
    The scheme is explicitly proposed.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-later-coq6
  kind: primary_source
  reference: PMID:22593570
  locator: Figure 1, path 1 and legend, p. 23573. Follow 4-HB through HHB to DDMQ6H2.
  snapshot_sha256: e4abc186d9c87a94f6e6a5538ef42b7551ca87955ea1510db43a27abca027db0
  support: supports
  summary: The later yeast scheme places Coq6 with Arh1 and Yah1 on the initial C5
    hydroxylation. Both arrows between the methoxylated acid and reduced DDMQ6 are
    labeled as unknown. The legend identifies intermediates drawn without detection
    in this study.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-proxy
  kind: primary_source
  reference: PMID:15792955
  locator: pp. 20232–20234, methyltransferase assay, Figure 3A and first Results paragraph.
  snapshot_sha256: 94afa8a0800d85376f9ea436d1decba73d3c0ea069c0696c1f4cf475d78f9485
  support: supports
  summary: The assay used a farnesyl analog of demethyl-Q with reducing agents and
    methyl-labeled AdoMet. The authors describe methylation of the quinol and monitored
    radiolabeled Q3 after extraction. This is a proxy for the final methylation, with
    three prenyl units.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-fraction
  kind: primary_source
  reference: PMID:15792955
  locator: Figure 4A–B and pp. 20235–20236, Coq3 activity and protein fractionation.
    / Figures 4C and 5A–B, pp. 20235–20236. See also the calibration description on
    p. 20234.
  snapshot_sha256: 94afa8a0800d85376f9ea436d1decba73d3c0ea069c0696c1f4cf475d78f9485
  support: supports
  summary: The main activity peak was in fraction 19. Coq3, Coq4 and Coq6 overlapped
    in the high-mass region. A second, smaller activity peak in fractions 26–27 contained
    Coq3. Coq4 and Coq6 did not share the full Coq3 distribution. DMQ6 was enriched
    in fractions containing Coq3. Fraction 19 gave the DMQ6 and Q6 fragments at m/z
    167.2 and 197.0 respectively. The Q6 profile was broader. The authors quantified
    DMQ6 in Q6 equivalents.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-native
  kind: primary_source
  reference: PMID:15792955
  locator: Figure 6A–C and adjacent Results, p. 20236. Wild type, coq3-null and cor1-null
    lanes.
  snapshot_sha256: 94afa8a0800d85376f9ea436d1decba73d3c0ea069c0696c1f4cf475d78f9485
  support: supports
  summary: High-mass Coq4 was present in wild type and the cor1 deletion but absent
    in the coq3 deletion. High-mass Rip1 was lost in both deletions. Loss of the respiratory
    assembly alone did not reproduce the Coq4 pattern.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-avidin
  kind: primary_source
  reference: PMID:15792955
  locator: Figure 7C, p. 20237, avidin bead lanes 5–6 versus inputs 1–4 and nonbound
    lanes 7–8. See Results on p. 20236. / Table I, p. 20233 and Figure 7A–C legend,
    p. 20237.
  snapshot_sha256: 94afa8a0800d85376f9ea436d1decba73d3c0ea069c0696c1f4cf475d78f9485
  support: supports
  summary: Coq4 accompanied biotin-tagged Coq3 on avidin beads in lane 6. The untagged
    control in lane 5 lacked the corresponding band. The paper reports growth rescue
    by the fusion without showing the growth data. The mitochondrial localization
    panel used JM45 derivatives. The capture panel instead compared W303-1A with CC303
    carrying pBT3-1. Table I places CC303 in W303-1B with disrupted COQ3. The tagged
    and untagged capture samples therefore differ in background as well.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-tag
  kind: primary_source
  reference: PMID:15792955
  locator: Figure 7A–B, p. 20237. Cytochrome c1 control in A and native gel in B.
  snapshot_sha256: 94afa8a0800d85376f9ea436d1decba73d3c0ea069c0696c1f4cf475d78f9485
  support: supports
  summary: Biotin-tagged Coq3 was detectable with purified mitochondria in the single-copy
    and multicopy JM45 comparisons. Its native migration resembled that of untagged
    Coq3. These panels alone do not determine membrane orientation.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-deletions
  kind: primary_source
  reference: PMID:15548532
  locator: Table I, p. 2677 and Figure 2 legend, p. 2678, W303 strains and lane key.
    / Figure 2, p. 2678, mitochondrial immunoblots and accompanying Results. Compare
    W, the numbered lanes and A and C.
  snapshot_sha256: ead506b532a2dc986ab5d23af7c4df2d283f50624f7d5c99a8f36f385714f49f
  support: supports
  summary: W denotes W303-1A. Lanes 1–8 identify the corresponding coq disruptions.
    The table assigns CC303 (coq3) and the coq7 disruption to W303-1B backgrounds,
    despite the W303-1A prefix on the coq7 strain name. The series is not a single
    matched background. Coq3, Coq4 and Coq6 decreased to different extents across
    the deletion series. Coq1 and Coq5 persisted in the other deletions. The atp2
    and cor1 respiratory controls retained the three sensitive proteins. Cytochrome
    c was present across the panel.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-coq8
  kind: primary_source
  reference: PMID:15548532
  locator: Figure 2, p. 2678, W and lane 8. Coq3, Coq4 and Coq6 rows.
  snapshot_sha256: ead506b532a2dc986ab5d23af7c4df2d283f50624f7d5c99a8f36f385714f49f
  support: supports
  summary: Coq3 remained detectable in the coq8 deletion. Coq4 and Coq6 signals were
    weaker than in W. These observations refer to total material in the mitochondrial
    preparation, without resolving native assemblies.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-coq8-mass
  kind: primary_source
  reference: PMID:18801050
  locator: Figure 3c and legend, p. 1271, and Discussion, p. 1272. The upper four
    Coq3-cMyc rows distinguish strain and supplement.
  snapshot_sha256: 8ca5740a8c34395ff6b42fa79491ed58a4c515ad84573247dd1b7785a5d99962
  support: supports
  summary: In the W303 coq8 deletion, tagged Coq3 was visible at lower mass. Added
    Q6 did not restore its high-mass signal. The wild-type and BS12-1B comparison
    used different strain backgrounds.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-preparations
  kind: primary_source
  reference: PMID:24406904
  locator: PMC3959571.1, Introduction, paragraph citing references 17, 20 and 21 on
    protein recovery.
  snapshot_sha256: df650e50a998a4b0ab4de3dbc6f5944c5c0e373cda1ad8fcc0d13f479a40b70d
  support: supports
  summary: The authors distinguish earlier losses of Coq3 from later recovery of the
    protein in preparations made with protease and phosphatase inhibitors. This discussion
    concerns abundance. It does not assert recovery of catalytic activity or assembly.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-coq4-loss
  kind: primary_source
  reference: PMID:15548532
  locator: Figure 2, p. 2678, lane 4 versus W and the respiratory controls.
  snapshot_sha256: ead506b532a2dc986ab5d23af7c4df2d283f50624f7d5c99a8f36f385714f49f
  support: supports
  summary: The coq4 disruption retained detectable Coq3. Its Coq6 signal was much
    weaker than in W. This comparison concerns the disruption rather than a substitution
    in Coq4.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-coq7-allele
  kind: primary_source
  reference: PMID:16624818
  locator: PMC3066048, Figure 5 mitochondrial immunoblots and Results on steady-state
    levels. Compare the matched loading pairs for JM43, Δ, E194K and WtCoq7.
  snapshot_sha256: 2130f2b12e0b6ded241bed619e7692801c8cf6b52e2ac7c314e17ed7a0e57ab6
  support: supports
  summary: The Coq3 and Coq4 signals were weak in the deletion and stronger in E194K.
    The Coq6 signal fell in both mutants. The parent and the wild-type integrant retained
    strong bands. The authors report little effect on Coq1, Coq5 or the respiratory
    controls.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-coq7-response
  kind: primary_source
  reference: PMID:16624818
  locator: PMC3066048, Figure 6, last four lanes and Results on exogenous Q6. See
    footnote 3 for the definition of Q.
  snapshot_sha256: 2130f2b12e0b6ded241bed619e7692801c8cf6b52e2ac7c314e17ed7a0e57ab6
  support: supports
  summary: Adding ubiquinone-6 to the JM43 coq7 deletion increased the mitochondrial
    Coq3 and Coq4 bands while Coq7 remained absent. The E194K pair did not show a
    comparable recovery of mutant Coq7. The panel does not assay Coq6.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-coq7-mass
  kind: primary_source
  reference: PMID:16624818
  locator: PMC3066048, Figure 8A–D and Results on two-dimensional native gels.
  snapshot_sha256: 2130f2b12e0b6ded241bed619e7692801c8cf6b52e2ac7c314e17ed7a0e57ab6
  support: supports
  summary: High-mass Coq3 was present in JM43 and E194K, lost in the deletion and
    detectable again with exogenous Q6. High-mass Rip1 was detectable in both deletion
    preparations. These experiments distinguish distribution from the abundance readout
    in Figure 6.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-coq7-loss
  kind: primary_source
  reference: PMID:15548532
  locator: Figure 2, p. 2678, W and lane 7. Coq3, Coq4 and Coq6 rows.
  snapshot_sha256: ead506b532a2dc986ab5d23af7c4df2d283f50624f7d5c99a8f36f385714f49f
  support: supports
  summary: All three signals were lower in mitochondria from the coq7 deletion than
    in W. This comparison did not include an E194K integrant.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-coq5-loss
  kind: primary_source
  reference: PMID:15548532
  locator: Figure 2, p. 2678, W and lane 5, and the corresponding Results and Discussion
    on p. 2680.
  snapshot_sha256: ead506b532a2dc986ab5d23af7c4df2d283f50624f7d5c99a8f36f385714f49f
  support: supports
  summary: The coq5 deletion gave particularly weak Coq3 and Coq4 signals. The authors
    distinguish these mitochondrial observations from results for point mutants retaining
    Coq5 protein.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-coq3-recovery
  kind: primary_source
  reference: PMID:22593570
  locator: pp. 23572–23575, immunoblot methods, Results on mitochondrial abundance
    and Figure 3A, Coq3 and Coq1 rows.
  snapshot_sha256: e4abc186d9c87a94f6e6a5538ef42b7551ca87955ea1510db43a27abca027db0
  support: supports
  summary: The W303 mitochondrial blots retained Coq3 in the coq5 and coq6 deletions
    both with and without extra Coq8. The authors discuss earlier results with protease
    and phosphatase inhibitors. This experiment did not compare the inhibitors side
    by side.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-coq8-mitochondria
  kind: primary_source
  reference: PMID:22593570
  locator: Figure 3A and legend, p. 23575. Compare the Coq4, Coq7 and Coq9 rows against
    Coq1. / Results on Coq6 immunoreactivity, p. 23574 and Figure 3B, p. 23575, minus
    and plus p4HN4 pairs.
  snapshot_sha256: e4abc186d9c87a94f6e6a5538ef42b7551ca87955ea1510db43a27abca027db0
  support: supports
  summary: Mitochondria from W303 coq5 and coq6 deletions showed stronger Coq4, Coq7
    and Coq9 signals with extra Coq8. Without extra Coq8, the coq6 deletion retained
    a weak Coq4 band. Coq1 served as a loading control. Coq6 increased in the coq3,
    coq4 and coq7 deletions with extra Coq8 but remained below wild type. The authors
    used isolated mitochondria because the antibody also recognized unrelated proteins
    in whole-cell extracts.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-supplement
  kind: primary_source
  reference: PMID:24406904
  locator: PMC3959571.1, Results on exogenous Q6, Figure 7 and Discussion of mutants
    without a response. / PMC3959571.1, Results on Figure 7, paragraph on the coq6
    null mutant.
  snapshot_sha256: df650e50a998a4b0ab4de3dbc6f5944c5c0e373cda1ad8fcc0d13f479a40b70d
  support: supports
  summary: Added Q6 increased Coq4 in coq3, coq6 and coq7 deletions, and Coq9 in those
    three and the coq4 deletion. The coq1, coq2, coq5 and coq8 deletions showed no
    clear change in the Coq4, Coq7 and Coq9 indicators. Wild-type mitochondrial protein
    levels showed little change. The authors report the clearest increases for Coq4,
    Coq7 and Coq9 after Q6 addition in yeast lacking Coq6. Figure 7 measured cell
    extracts against a solvent control, without fractionating mitochondria.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-coq8-extracts
  kind: primary_source
  reference: PMID:22593570
  locator: Table 1 on p. 23573, Table 2 and Figure 2A–B on p. 23574, Results on steady-state
    levels. / Figure 2A–B, p. 23574, Coq9 rows, and Results immediately below Table
    2.
  snapshot_sha256: e4abc186d9c87a94f6e6a5538ef42b7551ca87955ea1510db43a27abca027db0
  support: supports
  summary: Whole-cell lysates were compared with and without multicopy COQ8 on p4HN4.
    Extra Coq8 increased Coq4 in coq3 and coq7 cells and Coq7 in coq3 and coq4 cells.
    The coq9 deletion did not show these recoveries. The legend uses W303-1B as control
    despite a W303-1A entry in Table 1. Extra Coq8 increased Coq9 in coq3, coq4, coq5
    and coq7 deletions. It did not increase Coq9 in the coq1 and coq2 deletions. Panel
    B omits a Coq4 row.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-coq8-variant
  kind: primary_source
  reference: PMID:22593570
  locator: Figure 4, p. 23575, whole-cell lysates, Coq7 and Coq9 rows and accompanying
    Results.
  snapshot_sha256: e4abc186d9c87a94f6e6a5538ef42b7551ca87955ea1510db43a27abca027db0
  support: supports
  summary: In coq6 cells, wild-type Coq8 restored Coq7 and Coq9. In coq7 cells it
    restored Coq9. The G130D comparison lacked these effects. The mutant accumulated
    less than overexpressed wild type, so the panel alone cannot assign a direct phosphorylation
    target.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-coq3-loss
  kind: primary_source
  reference: PMID:15548532
  locator: Figure 2, p. 2678, Coq4 and Coq6 rows in W and lanes 3, A and C.
  snapshot_sha256: ead506b532a2dc986ab5d23af7c4df2d283f50624f7d5c99a8f36f385714f49f
  support: supports
  summary: In mitochondria from the coq3 disruption, both the Coq4 and Coq6 signals
    were lower than in W and the two respiratory controls. These denaturing blots
    measure abundance in the preparation separately from native complex size.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-coq6-loss
  kind: primary_source
  reference: PMID:15548532
  locator: Figure 2, p. 2678, W and lane 6. Coq4, Coq5 and cytochrome c rows.
  snapshot_sha256: ead506b532a2dc986ab5d23af7c4df2d283f50624f7d5c99a8f36f385714f49f
  support: supports
  summary: Coq4 remained detectable at lower intensity in the coq6 deletion. Coq5
    and cytochrome c remained prominent. The blot does not determine why Coq4 abundance
    changed.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-controls
  kind: primary_source
  reference: PMID:24406904
  locator: PMC3959571.1, Results on Figure 7. Atp2, Mdh1 and Rip1 controls. / PMC3959571.1,
    Figure 7 legend and Results on exogenous Q6.
  snapshot_sha256: df650e50a998a4b0ab4de3dbc6f5944c5c0e373cda1ad8fcc0d13f479a40b70d
  support: supports
  summary: Supplementation increased three other mitochondrial protein signals in
    the deletion strains. The authors consider a general protective effect. Direct
    association of Q6 with a particular Coq protein was not measured by these blots.
    The paired conditions compared added Q6 with its solvent. The blots used cell
    extracts and total protein staining. They did not measure mitochondrial import
    of the supplement, its redox state inside cells or binding to a Coq protein.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-coq1-response
  kind: primary_source
  reference: PMID:15548532
  locator: Results, p. 2679, Figure 5 on p. 2680, lanes W, Δ and Q6, and Discussion
    on p. 2681.
  snapshot_sha256: ead506b532a2dc986ab5d23af7c4df2d283f50624f7d5c99a8f36f385714f49f
  support: supports
  summary: Adding Q6 to a W303-1A coq1 deletion increased the Coq3 signal. The authors
    describe little effect on Coq4 or Coq6 in this background.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-decarboxylation
  kind: database
  reference: RHEA:44769
  locator: Rhea 142, 44768 directionalReaction 44769. See status, equation, substrates
    44768_L and products 44768_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved forward equation is 4-hydroxy-3-methoxy-5-(all-trans-hexaprenyl)benzoate
    + H(+) => 2-methoxy-6-(all-trans-hexaprenyl)phenol + CO2.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-nadph
  kind: database
  reference: RHEA:44773
  locator: Rhea 142, 44772 directionalReaction 44773. See status, equation, substrates
    44772_L and products 44772_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved forward equation is 2-methoxy-6-(all-trans-hexaprenyl)phenol
    + NADPH + O2 + H(+) => 2-methoxy-6-(all-trans-hexaprenyl)benzene-1,4-diol + NADP(+)
    + H2O.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-ferredoxin
  kind: database
  reference: RHEA:81280
  locator: Rhea release 142, 81279 directionalReaction 81280, substrates 81279_L,
    contains2 Participant_81279_compound_10001, compound Compound_10001, accession
    and name. See also Compound_10001_rp1, formula and charge. / Rhea release 142,
    81279 directionalReaction 81280, products 81279_R, contains2 Participant_81279_compound_10000,
    compound Compound_10000, accession and name. See also Compound_10000_rp1, formula
    and charge.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The substrates of 81280 include reduced [2Fe-2S]-[ferredoxin] (GENERIC:10001)
    with coefficient 2. The reactive center has formula Fe2S2 and charge +1. The generic
    component represents the whole ferredoxin without specifying a yeast protein.
    The products of 81280 include oxidized [2Fe-2S]-[ferredoxin] (GENERIC:10000) with
    coefficient 2. The reactive center has formula Fe2S2 and charge +2. The generic
    component represents the whole ferredoxin without specifying a yeast protein.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-phenol
  kind: database
  reference: RHEA:81280
  locator: Rhea release 142, 81279 directionalReaction 81280, substrates 81279_L,
    contains1 Participant_81279_compound_10996, compound Compound_10996, accession
    and name. / Rhea release 142, 81279 directionalReaction 81280, substrates 81279_L,
    contains1 Participant_81279_compound_1198, compound Compound_1198, accession and
    name. / Rhea release 142, 81279 directionalReaction 81280, substrates 81279_L,
    contains2 Participant_81279_compound_3249, compound Compound_3249, accession and
    name.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The substrates of 81280 include 2-methoxy-6-(all-trans-hexaprenyl)phenol
    (CHEBI:1109) with coefficient 1. The substrates of 81280 include O2 (CHEBI:15379)
    with coefficient 1. The substrates of 81280 include H(+) (CHEBI:15378) with coefficient
    2.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-diol
  kind: database
  reference: RHEA:81280
  locator: Rhea release 142, 81279 directionalReaction 81280, products 81279_R, contains1
    Participant_81279_compound_6403, compound Compound_6403, accession and name. /
    Rhea release 142, 81279 directionalReaction 81280, products 81279_R, contains1
    Participant_81279_compound_1283, compound Compound_1283, accession and name.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The products of 81280 include 2-methoxy-6-(all-trans-hexaprenyl)benzene-1,4-diol
    (CHEBI:61472) with coefficient 1. The products of 81280 include H2O (CHEBI:15377)
    with coefficient 1.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-lyase
  kind: database
  reference: https://hamap.expasy.org/rule/MF_03111
  locator: HAMAP MF_03111, catalytic activity for Saccharomyces, followed by the feature
    template.
  snapshot_sha256: 57304eb913b4df3e925ed9f2217c077503ff77dd3d881bb7cd1de0a9ed105c11
  support: supports
  summary: The rule places Coq4 on Rhea 44768 with the six-unit acid, a proton, phenol
    and carbon dioxide. The zinc annotations refer to the human template. This is
    the source of the yeast prediction.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-hydroxylase
  kind: database
  reference: https://hamap.expasy.org/rule/MF_03193
  locator: HAMAP MF_03193, Saccharomyces catalytic activities, Rhea 20361 and 81279.
  snapshot_sha256: 355b2a113f873b7ebc878c953927e375167419a0e63e8c717a24559f25094300
  support: supports
  summary: The two hydroxylations differ in both substrate and position. The phenol
    reaction uses two reduced ferredoxins. The rule does not demonstrate yeast Coq6
    activity at C1.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-sgd
  kind: database
  reference: https://pathway.yeastgenome.org/YEAST/NEW-IMAGE?detail-level=1&object=PWY3O-19&type=PATHWAY
  locator: YeastCyc PWY3O-19, About This Pathway, discussion of Ozeir et al. and the
    C1 step.
  snapshot_sha256: 95069fc7ff2995c31c0f6e4991d22572b15c557e043e943ba9e52634eb3d87a8
  support: supports
  summary: The pathway authors distinguish support for Coq6 at C5 from uncertainty
    at C1. A ring without its C5 substituent in a mutant cannot establish release
    of a methoxylated phenol along the wild-type route.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-pathways
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9c5b/7616408/b32cbd596c3c/EMS198315-f001.jpg
  locator: PMC7616408, Figure 1A, routes above and below the six-unit precursor in
    yeast.
  snapshot_sha256: c28457f6241abd744334702aa002c29c9bf99b40a684b248da491bfc5d1649fa
  support: supports
  summary: The two schemes differ in the placement of Coq6 and Coq3 relative to the
    C1 transformations. The yeast reductase and ferredoxin labels sit beside the C5
    arrows. Both orders retain question marks.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-abstract-15792955
  kind: primary_source
  reference: https://europepmc.org/article/MED/15792955
  locator: Europe PMC, MED 15792955, indexed abstract of the yeast complex study.
  snapshot_sha256: 21313b3752bb26161b715923a7d091bd86a5eda6327a21bd820cdb16e32043f1
  support: supports
  summary: The indexed abstract describes coelution, co-precipitation and DMQ6 enrichment.
    The complete paper separates those measurements from turnover of a three-unit
    analog.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-abstract-15548532
  kind: primary_source
  reference: https://europepmc.org/article/MED/15548532
  locator: Europe PMC, MED 15548532, indexed abstract of the yeast complex study.
  snapshot_sha256: be57e71df1e04fe06e55fca5da6f88bd5b921205239501781fa8fa1fc3dd983d
  support: supports
  summary: The indexed abstract identifies Coq3, Coq4 and Coq6 as sensitive to the
    deletion panel. The individual lanes and strain assignments were checked in the
    original article.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-panel-5
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1376/3066048/a89b730c9201/nihms276723f5.jpg
  locator: PMC3066048, Figure 5 and legend, JM43 and derivatives.
  snapshot_sha256: 10ef348c8f06085ca4bfe862b753018e6415b0c850019195c297e71ac3a24571
  support: supports
  summary: Coq3 and Coq4 signals are stronger with E194K than in the deletion. Both
    mutants have weak Coq6. The controls allow comparison of mitochondrial protein
    levels.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-panel-6
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1376/3066048/87b6bc7e289a/nihms276723f6.jpg
  locator: PMC3066048, Figure 6 and legend, JM43 and derivatives.
  snapshot_sha256: 98beb75082860bb8cba0aaf6afa7ba94a8fc39ad168638cc436a24e5a3e043d6
  support: supports
  summary: Q6 supplementation increased the Coq3 and Coq4 signals in the deletion.
    There is no Coq6 row in this panel.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-order-panel-8
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1376/3066048/6f689ca968b2/nihms276723f8.jpg
  locator: PMC3066048, Figure 8 and legend, JM43 and derivatives.
  snapshot_sha256: 679dd018841c93358c220083ff5b975717bd8cbb1fcd5309b6aafed93959d0e5
  support: supports
  summary: Native gels show high-mass Coq3 in JM43, the E194K strain and the supplemented
    deletion. The deletion without Q6 lacks that high-mass signal.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: q6-redox-yah1-phenols
  kind: primary_source
  reference: PMID:20534343
  locator: HAL PDF p. 33, Figure 5A–C, paired chromatograms, structures and peak-area
    inset. Compare with the separate peaks in Figure 2 on p. 30.
  snapshot_sha256: 6a1d16eeaae9e992949e36aca0b72662bae7b0acfd63d3ea92d3edf3f94233ce
  support: supports
  summary: The authors distinguish the earlier aminophenol peak from the later hydroxyphenol.
    In Yah1-depleted cells 4-hydroxybenzoate favored accumulation of the latter. These
    profiles do not measure electron transfer or identify a catalyst by themselves.
  accessed_at: '2026-12-28T08:23:46.716793Z'
- evidence_id: q6-redox-monomer-fad
  kind: primary_source
  reference: PMID:38141230
  locator: Publisher PDF, p. 9, first column, paragraph continuing the Coq6 characterization
    from p. 8.
  snapshot_sha256: 66ad5ee32e4485c5cca176e591916f1f4b012451ce639e75b7cdd657bcf3f9f2
  support: supports
  summary: After removal of the MBP tag, Coq6 lacking residues 1–24 behaved as a 48
    kDa monomer. The spectrum included maxima at 382 and 449 nm. The authors report
    0.85 mole of FAD per mole of this protein.
  accessed_at: '2026-12-28T08:23:46.718861Z'
- evidence_id: q6-redox-yah1-iron-sulfur
  kind: primary_source
  reference: PMID:38141230
  locator: Publisher PDF, p. 9, first column, two paragraphs describing recombinant
    Yah1 and the iron, sulfur and spectral measurements.
  snapshot_sha256: 66ad5ee32e4485c5cca176e591916f1f4b012451ce639e75b7cdd657bcf3f9f2
  support: supports
  summary: Untagged Yah1 lacking residues 1–57 behaved as a 13 kDa monomer. The authors
    measured 1.7 ± 0.2 iron and 2.1 ± 0.2 sulfur atoms per chain. Its absorbance bands
    at 341, 414 and 457 nm were characteristic of an oxidized [2Fe-2S] center.
  accessed_at: '2026-12-28T08:23:46.720430Z'
- evidence_id: q6-redox-reduction-controls
  kind: primary_source
  reference: PMID:38141230
  locator: Publisher PDF, p. 9, electron transfer section, both columns, and p. 10,
    Figure 7A, solid, dashed and dotted spectra.
  snapshot_sha256: 66ad5ee32e4485c5cca176e591916f1f4b012451ce639e75b7cdd657bcf3f9f2
  support: supports
  summary: Coq6 showed no detectable flavin reduction with NADPH alone. The added
    human reductase gave its own spectral change but no subsequent loss of the Coq6
    band around 450 nm. Separate reduction by dithionite established that the Coq6
    flavin was redox active.
  accessed_at: '2026-12-28T08:23:46.721889Z'
- evidence_id: q6-redox-yah1-flavin-response
  kind: primary_source
  reference: PMID:38141230
  locator: Publisher PDF, p. 9, second column, and p. 10, Figure 7B, arrow near 450
    nm and time series in the legend.
  snapshot_sha256: 66ad5ee32e4485c5cca176e591916f1f4b012451ce639e75b7cdd657bcf3f9f2
  support: supports
  summary: After addition of yeast Yah1 to the mixture of Coq6, NADPH and human reductase,
    absorbance around 450 nm fell in two phases. The authors assigned the change to
    reduction of Coq6-bound FAD. The experiment followed flavin reduction without
    a ring substrate.
  accessed_at: '2026-12-28T08:23:46.723330Z'
- evidence_id: q6-redox-yah1-oxidation
  kind: primary_source
  reference: PMID:38141230
  locator: Publisher PDF, p. 9, second column, discussion of the isosbestic point,
    and p. 10, Figure 7C, data and fit.
  snapshot_sha256: 66ad5ee32e4485c5cca176e591916f1f4b012451ce639e75b7cdd657bcf3f9f2
  support: supports
  summary: Mixing pre-reduced yeast Yah1 with oxidized yeast Coq6 gave a fast rise
    and a slower increase in absorbance at 508 nm. At this wavelength the FAD redox
    transition does not change absorbance. The signal therefore follows reoxidation
    of the Yah1 cluster in the two-protein assay.
  accessed_at: '2026-12-28T08:23:46.724785Z'
- evidence_id: q6-redox-two-electron-scheme
  kind: primary_source
  reference: PMID:38141230
  locator: Publisher PDF, p. 9, second column, interpretation of Figure 7B–C, and
    p. 10, Figure 7D.
  snapshot_sha256: 66ad5ee32e4485c5cca176e591916f1f4b012451ce639e75b7cdd657bcf3f9f2
  support: supports
  summary: The authors assign electron transfer from the reduced [2Fe-2S] center of
    Yah1 to Coq6-bound FAD. The scheme depicts two one-electron transfers per flavin
    reduction. Neither trace counts transfers per hydroxylated ring.
  accessed_at: '2026-12-28T08:23:46.726268Z'
- evidence_id: q6-redox-reductase-substitution
  kind: primary_source
  reference: PMID:38141230
  locator: Publisher PDF, p. 9, first column before the electron transfer section,
    and p. 10, Figure 7 legend and Strains and Plasmids.
  snapshot_sha256: 66ad5ee32e4485c5cca176e591916f1f4b012451ce639e75b7cdd657bcf3f9f2
  support: supports
  summary: The authors used human adrenodoxin reductase in place of yeast Arh1. The
    yeast partners were Coq6 lacking residues 1–24 and Yah1 lacking residues 1–57.
    The generic labels in panel D do not identify a measured reaction of the yeast
    reductase.
  accessed_at: '2026-12-28T08:23:46.727764Z'
- evidence_id: q6-redox-yah1-function
  kind: authority
  reference: UniProtKB:Q12184
  locator: '#/comments/0/texts/0'
  snapshot_sha256: 734f1aa1b74cdfbbe9c13d05ff553bd405cb258a41e05347037a25fb042ddc18
  support: supports
  summary: The function annotation describes a requirement for Yah1 in coenzyme Q
    production. It treats delivery to Coq6 as possible and cites PMID 20534343 and
    21944752 for this role.
  accessed_at: '2026-12-28T08:23:46.727815Z'
- evidence_id: q6-redox-yah1-gene
  kind: authority
  reference: Entrez:855824
  locator: Entrezgene_track-info/Gene-track, Entrezgene_source/BioSource, Entrezgene_gene/Gene-ref
    and Gene-commentary accession, version and Swiss-Prot links.
  snapshot_sha256: 102bd8320a0a201183b86bd7aea10e192cf1cc68575a338322ff3cd0917dcd33
  support: supports
  summary: Live Gene 855824 identifies YAH1 (YPL252C) in S. cerevisiae S288C and SGD:S000006173.
    Its transcript NM_001184066.1 encodes NP_015071.1. The Swiss-Prot links include
    Q12184.
  accessed_at: '2026-12-28T08:23:46.727924Z'
- evidence_id: q6-redox-yah1-identity
  kind: authority
  reference: UniProtKB:Q12184
  locator: '#/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/19, #/uniProtKBCrossReferences/22,
    #/uniProtKBCrossReferences/4, #/secondaryAccessions'
  snapshot_sha256: 734f1aa1b74cdfbbe9c13d05ff553bd405cb258a41e05347037a25fb042ddc18
  support: supports
  summary: The reviewed 172-residue entry Q12184 for YAH1 (YPL252C) in S. cerevisiae
    S288C links GeneID 855824, SGD:S000006173 and NP_015071.1 with NM_001184066.1.
    The other Swiss-Prot accessions in the Gene record are secondary accessions of
    Q12184.
  accessed_at: '2026-12-28T08:23:46.727958Z'
- evidence_id: q6-redox-arh1-gene
  kind: authority
  reference: Entrez:851982
  locator: Entrezgene_track-info/Gene-track, Entrezgene_source/BioSource, Entrezgene_gene/Gene-ref
    and Gene-commentary accession, version and Swiss-Prot links.
  snapshot_sha256: ef8f3fa947caa9c21acb676d9574eb95df8f3387658457f2dd96ac89b3ed1818
  support: supports
  summary: Live Gene 851982 identifies ARH1 (YDR376W) in S. cerevisiae S288C and SGD:S000002784.
    Its transcript NM_001180684.3 encodes NP_010664.3. The Swiss-Prot links include
    P48360.
  accessed_at: '2026-12-28T08:23:46.728111Z'
- evidence_id: q6-redox-arh1-identity
  kind: authority
  reference: UniProtKB:P48360
  locator: '#/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/17, #/uniProtKBCrossReferences/20,
    #/uniProtKBCrossReferences/6, #/secondaryAccessions'
  snapshot_sha256: 9d55110c7c9c12e4f7e5c6c890f2740530834aa05a2d9ca545c643a2f6fd32e1
  support: supports
  summary: The reviewed 493-residue entry P48360 for ARH1 (YDR376W) in S. cerevisiae
    S288C links GeneID 851982, SGD:S000002784 and NP_010664.3 with NM_001180684.3.
    The other Swiss-Prot accessions in the Gene record are secondary accessions of
    P48360.
  accessed_at: '2026-12-28T08:23:46.728147Z'
- evidence_id: q6-redox-yah1-targeting
  kind: primary_source
  reference: PMID:10375636
  locator: Europe PMC MED, resultList.result[0].abstractText, ORF identification and
    targeting result.
  snapshot_sha256: 5cb0d754317cbf090a6558491ef6e221b1dc1a475d4ef40f242c3a1c73e6d19e
  support: supports
  summary: The authors identify YAH1 with YPL252C and report targeting of its product
    to the mitochondrial matrix. The abstract does not specify the preparation used
    to establish targeting.
  accessed_at: '2026-12-28T08:23:46.728365Z'
- evidence_id: q6-redox-yah1-location
  kind: authority
  reference: UniProtKB:Q12184
  locator: '#/comments/3/subcellularLocations/0/location'
  snapshot_sha256: 734f1aa1b74cdfbbe9c13d05ff553bd405cb258a41e05347037a25fb042ddc18
  support: supports
  summary: The reviewed location is mitochondrial matrix (SL-0170). The experimental
    references are PMID 10375636 and 10655482.
  accessed_at: '2026-12-28T08:23:46.728430Z'
- evidence_id: q6-redox-arh1-fractionation
  kind: primary_source
  reference: PMID:9727014
  locator: Europe PMC MED, resultList.result[0].abstractText, subcellular fractionation
    and electron acceptor in the reductase assay.
  snapshot_sha256: bfde6fc7f333d31f33d90bedf2189391a33e6928acc6a8bea1a4ae9c46efedf7
  support: supports
  summary: Fractionation places Arh1 at the yeast mitochondrial inner membrane. The
    reported reduction experiment used bovine adrenodoxin. It cannot establish electron
    transfer to yeast Yah1.
  accessed_at: '2026-12-28T08:23:46.728680Z'
- evidence_id: q6-redox-arh1-location
  kind: authority
  reference: UniProtKB:P48360
  locator: '#/comments/4/subcellularLocations/0/location, #/comments/4/subcellularLocations/0/topology'
  snapshot_sha256: 9d55110c7c9c12e4f7e5c6c890f2740530834aa05a2d9ca545c643a2f6fd32e1
  support: supports
  summary: Arh1 maps to the mitochondrial inner membrane (SL-0168) with three experimental
    citations including PMID 9727014. The peripheral topology annotation has ECO:0000305.
  accessed_at: '2026-12-28T08:23:46.728739Z'
- evidence_id: q6-redox-yah1-complementation
  kind: primary_source
  reference: PMID:20534343
  locator: HAL PDF p. 7, Results on mitochondrial ferredoxin, and p. 30, Figure 2A–B.
    Compare the vector and YAH1 traces in panel B.
  snapshot_sha256: 6a1d16eeaae9e992949e36aca0b72662bae7b0acfd63d3ea92d3edf3f94233ce
  support: supports
  summary: Repression of YAH1 strongly lowered Q6 and DMQ6. The cells remained viable.
    A YAH1 plasmid restored the Q6 signal and removed the extra peak near 610 seconds.
    Panel A used unequal amounts of cells. Panel B compares equivalent amounts.
  accessed_at: '2026-12-28T08:23:46.729205Z'
- evidence_id: q6-redox-arh1-depletion
  kind: primary_source
  reference: PMID:20534343
  locator: HAL PDF p. 8, Results on Gal-ARH1, and p. 30, Figure 2C–D with the legend
    on p. 26. Compare Por1, Arh1 and Yah1 bands and the Q6 peak.
  snapshot_sha256: 6a1d16eeaae9e992949e36aca0b72662bae7b0acfd63d3ea92d3edf3f94233ce
  support: supports
  summary: Arh1 became undetectable, while the Yah1 signal fell only slightly and
    the porin control remained visible. The Gal-ARH1 and Gal-YAH1 mitochondrial extracts
    both showed little Q6 and an additional electroactive peak relative to wild type.
  accessed_at: '2026-12-28T08:23:46.729584Z'
- evidence_id: q6-redox-gal-strains
  kind: primary_source
  reference: PMID:20534343
  locator: HAL PDF p. 42, Table S1, W303, Gal-YAH1 and Gal-ARH1 rows. See also the
    Figure 2 legend on PDF p. 26.
  snapshot_sha256: 6a1d16eeaae9e992949e36aca0b72662bae7b0acfd63d3ea92d3edf3f94233ce
  support: supports
  summary: Both conditional strains used for the depletion comparisons have a W303
    background. Figure 2 separates the whole-cell lipid measurements in A and B from
    mitochondrial immunostaining and lipid measurements in C and D.
  accessed_at: '2026-12-28T08:23:46.729965Z'
- evidence_id: q6-redox-arh1-function
  kind: authority
  reference: UniProtKB:P48360
  locator: '#/comments/0/texts/0'
  snapshot_sha256: 9d55110c7c9c12e4f7e5c6c890f2740530834aa05a2d9ca545c643a2f6fd32e1
  support: supports
  summary: The function annotation describes electron donation from NADPH to adrenodoxin.
    It identifies a requirement for Arh1 in coenzyme Q synthesis and suggests a contribution
    to the Coq6 reaction.
  accessed_at: '2026-12-28T08:23:46.729995Z'
- evidence_id: q6-redox-early-yah1-model
  kind: primary_source
  reference: PMID:20534343
  locator: HAL PDF pp. 17–18 and 28, Discussion and legend, and p. 35, Figure 7, paths
    3 and 4.
  snapshot_sha256: 6a1d16eeaae9e992949e36aca0b72662bae7b0acfd63d3ea92d3edf3f94233ce
  support: supports
  summary: The scheme places the Yah1 and Arh1 requirement at the first ring hydroxylation
    in path 3, with the oxygenase unidentified. Path 4 places Coq6 at a different
    position. These are historical proposals.
  accessed_at: '2026-12-28T08:23:46.730355Z'
- evidence_id: q6-redox-mbp-comparison
  kind: primary_source
  reference: PMID:26808124
  locator: Results, Purification and Characterization of Coq6p, Fig. 1A–B and the
    reported HPLC comparison with a commercial standard in Fig. S2.
  snapshot_sha256: f533f50fb233a47a6103ce2045061bdde74717d826f6c051e516dc2bad75ad56
  support: supports
  summary: The separated tetrameric N-terminal MBP fusion contained FAD by HPLC coelution.
    The reported spectra had bands at 370 and 446 nm. The authors estimated 85% occupancy
    per monomer in this fraction. Tag removal caused aggregation.
  accessed_at: '2026-12-28T08:23:46.730920Z'
- evidence_id: q6-redox-coq6-flavin-annotation
  kind: authority
  reference: UniProtKB:P53318
  locator: '#/comments/5'
  snapshot_sha256: 0b89ae2d3d74009cefb2007ec97fb08da8b6e3d1f8c4c4ba627d070e0ff5e675
  support: supports
  summary: The cofactor annotation for FAD (CHEBI:57692) cites HAMAP-Rule MF_03193
    (ECO:0000255), PubMed 26808124 (ECO:0000269).
  accessed_at: '2026-12-28T08:23:46.731226Z'
- evidence_id: q6-redox-yah1-cluster
  kind: authority
  reference: UniProtKB:Q12184
  locator: '#/comments/1/cofactors/0, #/comments/1/note/texts/0'
  snapshot_sha256: 734f1aa1b74cdfbbe9c13d05ff553bd405cb258a41e05347037a25fb042ddc18
  support: supports
  summary: The reviewed entry identifies CHEBI:190135 as the Yah1 cofactor. The annotation
    specifies one cluster and gives PMID 25358379 for that count.
  accessed_at: '2026-12-28T08:23:46.731263Z'
- evidence_id: q6-redox-cluster-child
  kind: database
  reference: CHEBI:190135
  locator: '#/entries/CHEBI:190135'
  snapshot_sha256: 41e39256ee8f1d63c5895b9394c6b8caf0fb8e9caa77c2b13656d444cad1ed5b
  support: supports
  summary: ChEBI 255 lists [2Fe-2S] cluster as a related synonym of di-mu-sulfido-diiron
    and places it under the Fe2S2 iron-sulfur cluster class CHEBI:49601. The class
    alone does not specify the redox state in each assay.
  accessed_at: '2026-12-28T08:23:46.731463Z'
- evidence_id: q6-redox-arh1-fad-rule
  kind: authority
  reference: UniProtKB:P48360
  locator: '#/comments/2/cofactors/0'
  snapshot_sha256: 9d55110c7c9c12e4f7e5c6c890f2740530834aa05a2d9ca545c643a2f6fd32e1
  support: supports
  summary: Arh1 carries an FAD annotation for CHEBI:57692 by similarity to P08165
    (ECO:0000250). This entry gives no direct cofactor measurement for yeast Arh1.
  accessed_at: '2026-12-28T08:23:46.731502Z'
- evidence_id: q6-redox-transfer-definition
  kind: database
  reference: GO:0009055
  locator: '#/entries/GO:0009055'
  snapshot_sha256: ef56dc48f1e1fedef24e999540f53a4cd03b10f680cb97eeaae5f1fcaa2a6f5f
  support: supports
  summary: GO defines electron transfer activity as directed electron movement between
    molecular entities. Here the endpoints are a ferredoxin center and an enzyme-bound
    flavin.
  accessed_at: '2026-12-28T08:23:46.731704Z'
- evidence_id: q6-redox-c5-phenol
  kind: primary_source
  reference: PMID:21944752
  locator: Figure 2A–B, HPLC–electrochemical detection of yeast lipid extracts, and
    Table S1, EUROSCARF coq6 deletion. The 4-hydroxybenzoate treatments are shown
    separately from p-aminobenzoate.
  snapshot_sha256: 781082b10ca06d0c9e76fe494aab4c9f55e0e8720337bab27b561975523132dd
  support: supports
  summary: With 4-hydroxybenzoate, 3-hexaprenyl-4-hydroxyphenol accumulated in the
    coq6 deletion overexpressing Coq8 and in cells expressing inactive Coq6 G386A/N388D.
    This intermediate has a C1 hydroxyl and lacks the C5 hydroxyl.
  accessed_at: '2026-12-28T08:23:46.733743Z'
- evidence_id: q6-redox-c5-bypass
  kind: primary_source
  reference: PMID:21944752
  locator: Figure 3A, HPLC of coq6 deletion cells overexpressing Coq8, and Figure
    3B, lactate/glycerol growth of the indicated transformants.
  snapshot_sha256: 781082b10ca06d0c9e76fe494aab4c9f55e0e8720337bab27b561975523132dd
  support: supports
  summary: Vanillate restored Q6 accumulation in the Coq8-overexpressing deletion.
    Vanillate and 3,4-dihydroxybenzoate supported respiratory growth in the Coq8-overexpressing
    and inactive-Coq6 backgrounds.
  accessed_at: '2026-12-28T08:23:46.735015Z'
- evidence_id: q6-redox-coq6-abundance
  kind: primary_source
  reference: PMID:21944752
  locator: Figure 4A, Gal-YAH1 COQ6-3HA immunoblot with Anc2 control, and Figure 4C–D,
    respiratory growth and electron acceptor assays.
  snapshot_sha256: 781082b10ca06d0c9e76fe494aab4c9f55e0e8720337bab27b561975523132dd
  support: supports
  summary: Yah1 depletion preserved the Coq6-3HA signal. Human Fdx2 restored part
    of the succinate-dependent DPIP reduction. Substantial restoration of succinate-to-cytochrome-c
    activity in the Fdx2 preparation depended on vanillate supplementation.
  accessed_at: '2026-12-28T08:23:46.736209Z'
- evidence_id: q6-redox-c5-annotation
  kind: authority
  reference: UniProtKB:P53318
  locator: '#/comments/1/reaction'
  snapshot_sha256: 0b89ae2d3d74009cefb2007ec97fb08da8b6e3d1f8c4c4ba627d070e0ff5e675
  support: supports
  summary: P53318 carries the activity annotation RHEA:20361. The record cites HAMAP-Rule
    MF_03193 (ECO:0000255), PubMed 21944752 (ECO:0000269). 4-hydroxy-3-(all-trans-hexaprenyl)benzoate
    + 2 reduced [2Fe-2S]-[ferredoxin] + O2 + 2 H(+) = 3,4-dihydroxy-5-(all-trans-hexaprenyl)benzoate
    + 2 oxidized [2Fe-2S]-[ferredoxin] + H2O.
  accessed_at: '2026-12-28T08:23:46.736253Z'
- evidence_id: q6-redox-cluster-parent
  kind: database
  reference: https://www.ebi.ac.uk/chebi/searchId.do?chebiId=CHEBI:49601
  locator: 'ChEBI 255, #/entries/CHEBI:49601, rdfs:label and IAO:0000115.'
  snapshot_sha256: c6cb691461e6e409f7e34231ce793aeb1998a9c935d8f3012f24d514bc8a1b10
  support: supports
  summary: The broader class specifies two iron and two sulfur atoms. The more specific
    child CHEBI:190135 matches the reviewed Yah1 cofactor cross-reference.
  accessed_at: '2026-12-28T08:23:46.736549Z'
- evidence_id: q6-redox-med
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A38141230+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  locator: 'Europe PMC MED 38141230, #/resultList/result/0/abstractText.'
  snapshot_sha256: a4b6522d8f50955b91a8d2fb657a6259bfea004172351282f5ead53bfce98e10
  support: supports
  summary: The abstract distinguishes the in vitro chain containing AdxR, Yah1 and
    Coq6 from the in vivo requirements for Yah1 and Arh1. The Results identify the
    reductase used for the in vitro spectrum as human.
  accessed_at: '2026-12-28T08:23:46.736706Z'
- evidence_id: q6-pos5-identity
  kind: database
  reference: UniProtKB:Q06892
  locator: '#/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/17 and /20,
    #/comments/1/reaction and #/comments/1/physiologicalReactions/0.'
  summary: The S288C entry maps POS5 (YPL188W) to GeneID 855913 and SGD S000006109.
    It assigns the NADH kinase reaction RHEA:12260 and selects RHEA:12261 for its
    physiological direction. The reference entry does not identify the assayed allele.
  snapshot_sha256: 6641f231d137a650265907159b518cc808aa8322fd2927691ff6151af8183aa7
  support: supports
  accessed_at: '2026-12-28T12:06:46.354296Z'
- evidence_id: q6-pos5-sequence
  kind: database
  reference: UniProtKB:Q06892
  locator: '#/sequence/value, residue 180, and #/features/3, Sequence conflict.'
  summary: Residue 180 of the 414-residue reference sequence is serine. The reviewed
    entry records leucine at that position in CAA59017.
  snapshot_sha256: 6641f231d137a650265907159b518cc808aa8322fd2927691ff6151af8183aa7
  support: context_only
  accessed_at: '2026-12-28T12:06:46.354296Z'
- evidence_id: q6-pos5-clone
  kind: primary_source
  reference: PMID:12727869
  locator: Materials and methods, pp. 2021–2022, plasmid construction, DNA sequencing
    and recombinant protein purification. Figure 4A, lane 7.
  summary: The bacterial expression construct pCO100 spans the yeast POS5 coding region.
    The authors refolded the protein and estimated partial proteolysis in 10–20% of
    the preparation. They report an S180L change on sequencing POS5 and complementation
    by that allele without assigning a separate sequence to each preparation.
  snapshot_sha256: a997631043010ce8b8fa7b732e4562b77e407b194022db8e4547047a3c3bc2c8
  support: supports
  accessed_at: '2026-12-28T12:06:46.354296Z'
- evidence_id: q6-pos5-test
  kind: primary_source
  reference: PMID:12727869
  locator: Results on NADH kinase specificity, p. 2017, and Figure 4A–B, p. 2019.
  summary: With ATP as phosphate donor, recombinant yeast Pos5 gave about 50 times
    as much kinase activity with NADH as with NAD⁺. The chicken liver control preferred
    NAD⁺. The ratio describes this preparation and comparison.
  snapshot_sha256: a997631043010ce8b8fa7b732e4562b77e407b194022db8e4547047a3c3bc2c8
  support: supports
  accessed_at: '2026-12-28T12:06:46.354296Z'
- evidence_id: q6-pos5-readout
  kind: primary_source
  reference: PMID:12727869
  locator: Materials and methods, p. 2022, two stages of the NAD⁺ and NADH kinase
    assays.
  summary: The first stage paired ATP with either NADH or NAD⁺. After separate treatments,
    a cycling assay followed MTT reduction at 570 nm against NADPH and NADP⁺ standards.
    This readout estimates phosphorylated nicotinamide nucleotides. It does not measure
    ADP or proton release.
  snapshot_sha256: a997631043010ce8b8fa7b732e4562b77e407b194022db8e4547047a3c3bc2c8
  support: supports
  accessed_at: '2026-12-28T12:06:46.354296Z'
- evidence_id: q6-pos5-loss
  kind: primary_source
  reference: PMID:12727869
  locator: Results on the three yeast kinase homologs, p. 2017, and Figure 4C, p.
    2019.
  summary: Mitochondrial extracts from the pos5 deletion showed a large loss of NADH
    kinase activity with little change in NAD⁺ kinase activity. Deleting UTR1 or YEL041W
    had little effect on either activity.
  snapshot_sha256: a997631043010ce8b8fa7b732e4562b77e407b194022db8e4547047a3c3bc2c8
  support: supports
  accessed_at: '2026-12-28T12:06:46.354296Z'
- evidence_id: q6-pos5-fusion
  kind: primary_source
  reference: PMID:12727869
  locator: Results, pp. 2016–2017, Figure 2A–C and plasmid construction on pp. 2021–2022.
  summary: Plasmid pCO101 expressed a C-terminal Pos5–GFP fusion from the POS5 promoter.
    It complemented the hyperoxia and glycerol growth defects of the pos5 deletion
    strain CO205. The authors used BY4741 for localization.
  snapshot_sha256: a997631043010ce8b8fa7b732e4562b77e407b194022db8e4547047a3c3bc2c8
  support: supports
  accessed_at: '2026-12-28T12:06:46.354296Z'
- evidence_id: q6-pos5-matrix
  kind: primary_source
  reference: PMID:12727869
  locator: Results on Pos5 localization, pp. 2016–2017, Figure 2B–C and legend.
  summary: In BY4741 the fusion gave a mitochondrial signal. On subfractionation it
    followed Mas2 in the matrix and separated from the intermembrane space marker
    cytochrome b2.
  snapshot_sha256: a997631043010ce8b8fa7b732e4562b77e407b194022db8e4547047a3c3bc2c8
  support: supports
  accessed_at: '2026-12-28T12:06:46.354296Z'
- evidence_id: q6-pos5-binding
  kind: primary_source
  reference: PMID:21730068
  locator: Abstract, NADH complex and comparison of Pos5 with the Arg293His variant.
  summary: The study reports yeast Pos5 bound to NADH at 2.0 Å resolution. Substitution
    of His for Arg293 lowered the reported NADH to NAD⁺ kinase activity ratio from
    8.6 to 2.1. These values come from a separate study.
  snapshot_sha256: 3f6122742bc700c76fcdb52d061596271ed2e049310770c442c57812420fbecd
  support: context_only
  accessed_at: '2026-12-28T12:06:46.354296Z'
- evidence_id: q6-pos5-cif
  kind: database
  reference: DOI:10.2210/pdb3afo/pdb
  locator: 3AFO mmCIF, _entity_poly.pdbx_seq_one_letter_code_can, _struct_ref_seq
    alignments 1–2 and _atom_site author chains A and B, residues 180 and 1001.
  summary: The 388-residue polymer matches Q06892 residues 27–414. Both author chains
    model Ser180 and the reduced dinucleotide NAI. These coordinates identify an NADH
    complex and leave the kinetics of the earlier Pos5 preparation separate.
  snapshot_sha256: f04bdb763386847104baa2e042dd0bf44c5ad21fef1d64bfefd7e11298b3456c
  support: context_only
  accessed_at: '2026-12-28T12:06:46.354296Z'
- evidence_id: q6-pos5-equation
  kind: database
  reference: RHEA:12261
  locator: Rhea 142 RDF, master 12260, directional reaction 12261, substrates 12260_L
    and products 12260_R. Follow contains1, compound and accession.
  summary: The forward equation assigns one each of NADH(2−) and ATP(4−) to the left
    and one each of ADP(3−), NADPH(4−) and H⁺ to the right. Rhea marks this direction
    as chemically balanced.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-28T12:06:46.354296Z'
- evidence_id: q6-pos5-biogenesis
  kind: primary_source
  reference: PMID:20889970
  locator: Abstract, comparison of the two acceptor proteins and isolated wild-type
    and pos5 deletion mitochondria.
  summary: The study distinguishes [2Fe-2S] ferredoxin from [4Fe-4S] aconitase. Mitochondria
    lacking Pos5 were inefficient at incorporating new clusters into imported ferredoxin
    and endogenous aconitase.
  snapshot_sha256: 44f004292c526c257d9c8c74a604a3e6cf3d0204e8893435b9bd56dfda6e45d3
  support: supports
  accessed_at: '2026-12-28T12:06:46.354296Z'
- evidence_id: q6-pos5-apo
  kind: primary_source
  reference: DOI:10.1074/jbc.M110.178947
  locator: Experimental Procedures, preparation of ferredoxin precursor, import and
    cluster labeling. Results on imported apoferredoxin preceding Figure 3.
  summary: The authors expressed the yeast Yah1 precursor with a C-terminal His₆ tag
    in bacteria and supplied denatured apoprotein to isolated yeast mitochondria.
    They distinguished import of the precursor from subsequent incorporation of labeled
    sulfur into its cluster.
  snapshot_sha256: 89e2036a843f56c99ccf2b2d42e491887262b0b71f340427f85d0c9e11238eb6
  support: supports
  accessed_at: '2026-12-28T12:06:46.354296Z'
- evidence_id: q6-pos5-chase
  kind: primary_source
  reference: DOI:10.1074/jbc.M110.178947
  locator: Results, two-stage experiment with imported ferredoxin, Figure 3B, lanes
    2 and 4.
  summary: After import of the Yah1 precursor, adding NADH during the sulfur-labeling
    stage enhanced the signal on Yah1. The investigators also followed endogenous
    aconitase. This comparison separates the NADH response from the initial import
    step.
  snapshot_sha256: 89e2036a843f56c99ccf2b2d42e491887262b0b71f340427f85d0c9e11238eb6
  support: supports
  accessed_at: '2026-12-28T12:06:46.354296Z'
- evidence_id: q6-pos5-reporter
  kind: primary_source
  reference: DOI:10.1074/jbc.M110.178947
  locator: Results, cluster biogenesis in imported ferredoxin, Figure 6B, lanes 1–2
    and 3–4.
  summary: In the combined import and assembly assay, mitochondria from low-oxygen
    cultures lacking POS5 showed very little sulfur-35 labeling of imported Yah1 compared
    with wild type, with or without added iron. The experiment does not independently
    quantify import in the two strains.
  snapshot_sha256: 89e2036a843f56c99ccf2b2d42e491887262b0b71f340427f85d0c9e11238eb6
  support: supports
  accessed_at: '2026-12-28T12:06:46.354296Z'
- evidence_id: q6-pos5-model
  kind: primary_source
  reference: DOI:10.1074/jbc.M110.178947
  locator: Discussion of Arh1 and Yah1 and the hypothesis accompanying Figure 9, right
    panel.
  summary: The authors propose that NADPH made by Pos5 supports a reductase involved
    in iron use for cluster synthesis. They discuss Arh1 and Yah1 as candidates, acknowledge
    NADH use by recombinant Arh1 and leave the recipient of reducing equivalents unresolved.
  snapshot_sha256: 89e2036a843f56c99ccf2b2d42e491887262b0b71f340427f85d0c9e11238eb6
  support: context_only
  accessed_at: '2026-12-28T12:06:46.354296Z'
- evidence_id: q6-pos5-assembly
  kind: database
  reference: GO:0044571
  locator: '#/entries/GO:0044571, rdfs:label and IAO:0000115.'
  summary: The assembly term covers incorporation of two iron and two sulfur atoms
    into a cluster. Its definition does not identify a scaffold or an acceptor protein.
  snapshot_sha256: 39c1b70764dddb3100ff86ac374d7da1155d7744e636a4389b721df830ff033c
  support: supports
  accessed_at: '2026-12-28T12:06:46.354296Z'
- evidence_id: q6-pos5-maturation
  kind: database
  reference: GO:0051604
  locator: '#/entries/GO:0051604, IAO:0000115. Compare #/entries/GO:0106034, owl:deprecated
    and IAO:0100001.'
  summary: GO defines maturation in terms of attaining protein function. The obsolete
    term for maturation by transfer of a [2Fe-2S] cluster points to GO:0051604. The
    experimental scope here is cluster acquisition by imported Yah1.
  snapshot_sha256: 3151fccc0b03bd43f2aaa4c886aaa0f8f7327684fc4286de44c6954f12d358d7
  support: supports
  accessed_at: '2026-12-28T12:06:46.354296Z'
- evidence_id: q6-pos5-plot
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0346295.g004
  locator: Figure 4B–C, bar labels and left axes compared with the diamond symbols
    and right axes.
  summary: Both panels show less Q6 in the pos5 deletion culture than in the wild-type
    culture. Panel B gives micrograms per OD₆₀₀ unit despite the per-cell wording
    of the legend. Panel C gives micrograms per 50 mL. The diamonds use the separate
    optical density axis.
  snapshot_sha256: 8386d4205928a3ac47079ac08c9409a8455e04ea6b0b03c02728cad811c16da6
  support: supports
  accessed_at: '2026-12-28T12:06:46.354296Z'
- evidence_id: q6-pos5-background
  kind: primary_source
  reference: PMID:41926382
  locator: Table 1, BY4741 and MK1601. Figure 4 legend and Results on the S. cerevisiae
    strains. Compare the CoQ extraction and measurement methods.
  summary: The reported Q6 level in the deletion is about one fifth of wild type.
    BY4741 carries MATa and met15Δ0, whereas MK1601 carries MATα, lys2Δ0 and pos5::kanMX4.
    The general assay description names Q6 as an internal standard without explaining
    its use for this analyte.
  snapshot_sha256: 091210353127d6f4b07a23687387915e3a7ad7f6dca467ca0c4b24b956405e1c
  support: supports
  accessed_at: '2026-12-28T12:06:46.354296Z'
- evidence_id: q6-pos5-boundary
  kind: primary_source
  reference: PMID:41926382
  locator: Results on targeting and supplementation in S. pombe compared with Figure
    4 on S. cerevisiae.
  summary: The targeting and precursor experiments follow Q10 in fission yeast. The
    budding yeast comparison measures Q6 abundance without tracing NADPH to a ring
    reaction.
  snapshot_sha256: 091210353127d6f4b07a23687387915e3a7ad7f6dca467ca0c4b24b956405e1c
  support: context_only
  accessed_at: '2026-12-28T12:06:46.354296Z'
- evidence_id: q6-pos5-termnadh
  kind: database
  reference: RHEA:12261
  locator: Rhea 142 RDF, 12261, 12260_L, contains1 for Participant_12260_compound_1650,
    Compound_1650 and its accession.
  summary: The substrate side assigns coefficient one to CHEBI:57945 (NADH(2-)).
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-28T12:06:46.354296Z'
- evidence_id: q6-pos5-termatp
  kind: database
  reference: RHEA:12261
  locator: Rhea 142 RDF, 12261, 12260_L, contains1 for Participant_12260_compound_6372,
    Compound_6372 and its accession.
  summary: The substrate side assigns coefficient one to CHEBI:30616 (ATP(4-)).
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-28T12:06:46.354296Z'
- evidence_id: q6-pos5-termadp
  kind: database
  reference: RHEA:12261
  locator: Rhea 142 RDF, 12261, 12260_R, contains1 for Participant_12260_compound_2710,
    Compound_2710 and its accession.
  summary: The product side assigns coefficient one to CHEBI:456216 (ADP(3-)).
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-28T12:06:46.354296Z'
- evidence_id: q6-pos5-termnadph
  kind: database
  reference: RHEA:12261
  locator: Rhea 142 RDF, 12261, 12260_R, contains1 for Participant_12260_compound_3438,
    Compound_3438 and its accession.
  summary: The product side assigns coefficient one to CHEBI:57783 (NADPH(4-)).
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-28T12:06:46.354296Z'
- evidence_id: q6-pos5-termhydron
  kind: database
  reference: RHEA:12261
  locator: Rhea 142 RDF, 12261, 12260_R, contains1 for Participant_12260_compound_3249,
    Compound_3249 and its accession.
  summary: The product side assigns coefficient one to CHEBI:15378 (hydron).
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-28T12:06:46.354296Z'
- evidence_id: q6-pos5-coq4-tracer
  kind: primary_source
  reference: DOI:10.1128/aac.01265-26
  locator: PMID 43226778. Publisher text for Figure 5, especially panel G, and the
    accompanying Results. The digest covers three selected browser passages about
    S. cerevisiae.
  summary: The authors report accumulation of newly labeled hexaprenylhydroxybenzoate
    in the untreated coq4 deletion strain. The whole-cell measurements distinguish
    this early intermediate from DMQ6 and Q6. They do not identify an immediate substrate
    or product of Coq4 at C1.
  snapshot_sha256: 4a89e7a380a091cc1371a563b0c2009cad5d262fc596ac083a386f0091d32661
  support: context_only
  accessed_at: '2026-12-28T12:06:46.354296Z'
- evidence_id: q6-pool-identity
  kind: primary_source
  reference: PMID:6296069
  locator: Sippel et al., p. 1057, Yeast Strains and Media and footnote 1. Page 1058,
    Table I, 3,4-DHHB column and the compound identification in Studies in the Chemostat.
  summary: The wild type was D273-10B. The authors identified the lipid isolated at
    5% glucose as 3,4-dihydroxy-5-hexaprenylbenzoate. They reported absorbance maxima
    at 217 and 253 nm, a molecular ion at m/z 562 and a fragment at m/z 518 after
    loss of the carboxyl group.
  snapshot_sha256: b80543ef9a2c4bf58eadadd47f31baae0105bd3c8fbef78ea7b88fc883c38b1e
  support: supports
  accessed_at: '2026-12-28T19:32:06.511394Z'
- evidence_id: q6-pool-series
  kind: primary_source
  reference: PMID:6296069
  locator: Page 1058, Table I, columns for glucose, Q-6 and 3,4-DHHB. Figure 2 on
    p. 1059 identifies the three series.
  summary: At 1, 2, 3, 4 and 5% glucose in the chemostat medium, the reported 3,4-DHHB
    contents were 0, 28, 50, 78 and 140 µg/g dry weight. The corresponding ubiquinone-6
    contents were 180, 160, 140, 110 and 80 µg/g dry weight.
  snapshot_sha256: b80543ef9a2c4bf58eadadd47f31baae0105bd3c8fbef78ea7b88fc883c38b1e
  support: supports
  accessed_at: '2026-12-28T19:32:06.511394Z'
- evidence_id: q6-pool-dmq
  kind: primary_source
  reference: PMID:6296069
  locator: Page 1059, Figure 2, filled circles and squares. See the DMQ-6 comparison
    in Studies in the Chemostat on p. 1058.
  summary: Demethoxyubiquinone-6 decreased alongside ubiquinone-6 as medium glucose
    increased. The authors report that the amount of demethoxyubiquinone-6 averaged
    32 ± 5% of the ubiquinone-6 amount across glucose concentrations. The dispersion
    is a standard deviation.
  snapshot_sha256: b80543ef9a2c4bf58eadadd47f31baae0105bd3c8fbef78ea7b88fc883c38b1e
  support: supports
  accessed_at: '2026-12-28T19:32:06.511394Z'
- evidence_id: q6-pool-model
  kind: primary_source
  reference: PMID:6296069
  locator: Page 1059, Figure 3, structures on either side of the first O-methylation
    arrow. See also p. 1060, Discussion, first paragraph.
  summary: The proposed control point lies between 3,4-DHHB and 3-MHHB. The authors
    could not detect 3-MHHB in wild-type yeast, so they could not measure whether
    this methylated product decreased across the proposed control point.
  snapshot_sha256: b80543ef9a2c4bf58eadadd47f31baae0105bd3c8fbef78ea7b88fc883c38b1e
  support: context_only
  accessed_at: '2026-12-28T19:32:06.511394Z'
- evidence_id: q6-pool-addback
  kind: primary_source
  reference: PMID:6296069
  locator: Page 1059, Table II, first three rows and legend. Read with Studies in
    Protoplasts, first paragraph.
  summary: After six hours, the 1% and 10% glucose conditions gave ubiquinone-6 contents
    of 175 and 70 µg/g dry weight and 3,4-DHHB contents of 0 and 150 µg/g. With added
    cAMP in the 10% glucose condition, the corresponding values were 180 and 0 µg/g.
  snapshot_sha256: b80543ef9a2c4bf58eadadd47f31baae0105bd3c8fbef78ea7b88fc883c38b1e
  support: supports
  accessed_at: '2026-12-28T19:32:06.511394Z'
- evidence_id: q6-pool-controls
  kind: primary_source
  reference: PMID:6296069
  locator: Page 1059, Table II, rows for 10% glucose with cAMP, 5′-AMP or cGMP. Each
    supplement was tested at 1.2 mM.
  summary: In protoplasts, the ubiquinone-6 and 3,4-DHHB values in µg/g dry weight
    were 180 and 0 with cAMP, 100 and 100 with 5′-AMP, and 80 and 140 with cGMP.
  snapshot_sha256: b80543ef9a2c4bf58eadadd47f31baae0105bd3c8fbef78ea7b88fc883c38b1e
  support: supports
  accessed_at: '2026-12-28T19:32:06.511394Z'
- evidence_id: q6-pool-synthesis
  kind: primary_source
  reference: PMID:6296069
  locator: Page 1059, Table II, cAMP row and final row with cycloheximide. See the
    adjacent leucine incorporation result.
  summary: The reported ubiquinone-6 and 3,4-DHHB values with cAMP were unchanged
    with cycloheximide present. In the parallel measurement, cycloheximide suppressed
    protein synthesis by 98% as judged by labeled leucine incorporation.
  snapshot_sha256: b80543ef9a2c4bf58eadadd47f31baae0105bd3c8fbef78ea7b88fc883c38b1e
  support: supports
  accessed_at: '2026-12-28T19:32:06.511394Z'
- evidence_id: q6-pool-fractions
  kind: primary_source
  reference: PMID:6296069
  locator: Page 1060, Table III, mitochondria, cell-free system and cytosol plus mitochondria
    rows. The legend defines the normalization against mitochondrial Q-6 concentrations.
  summary: With cAMP, mitochondria alone showed 0% reversal of repression, compared
    with 80% in the cell-free preparation and 80% with cytosol plus mitochondria.
    The percentages express recovery of the difference in ubiquinone-6 content between
    repressed and derepressed mitochondria.
  snapshot_sha256: b80543ef9a2c4bf58eadadd47f31baae0105bd3c8fbef78ea7b88fc883c38b1e
  support: supports
  accessed_at: '2026-12-28T19:32:06.511394Z'
- evidence_id: q6-pool-heat
  kind: primary_source
  reference: PMID:6296069
  locator: Page 1059, Figure 4 and legend, open and filled circles. See p. 1060, Results,
    paragraph below Table III.
  summary: The cell-free response to cAMP was lost when the cytosolic fraction was
    heated before reconstitution. The readout was recovery of ubiquinone-6 content.
    The experiment did not identify the cytosolic factor.
  snapshot_sha256: b80543ef9a2c4bf58eadadd47f31baae0105bd3c8fbef78ea7b88fc883c38b1e
  support: supports
  accessed_at: '2026-12-28T19:32:06.511394Z'
- evidence_id: q6-pool-names
  kind: primary_source
  reference: PMID:19002377
  locator: PMC3070445.1, article/body, Figure 1 caption, first two sentences.
  summary: The pathway drawing distinguishes HHB, the product of prenylation of 4-hydroxybenzoate,
    from DHHB, the product with a second hydroxyl group on the ring.
  snapshot_sha256: 706b1af224cd03b10b17b27afce283bc9980825c4a43a62df9dd55b466ae6c2a
  support: context_only
  accessed_at: '2026-12-28T19:32:06.511394Z'
- evidence_id: q6-pool-citation
  kind: primary_source
  reference: PMID:19002377
  locator: PMC3070445.1, article/body, Discussion, paragraph on control by hydroxylation
    of DMQ6, citation 46. See article/back, reference 46 and the names in Figure 1.
  summary: The Discussion identifies HHB as the metabolite that increased at higher
    glucose. Reference 46 points to Sippel et al. (1983). The later article attributes
    the glucose series to that earlier study.
  snapshot_sha256: 706b1af224cd03b10b17b27afce283bc9980825c4a43a62df9dd55b466ae6c2a
  support: context_only
  accessed_at: '2026-12-28T19:32:06.511394Z'
- evidence_id: q6-pool-growth
  kind: primary_source
  reference: PMID:19002377
  locator: PMC3070445.1, article/body, Figure 3 caption and the associated Results
    comparing YPG and YPD. See the first four sentences of the Discussion paragraph
    on control by hydroxylation of DMQ6.
  summary: The authors followed ubiquinone-6 and demethoxyubiquinone-6 over time in
    CEN.PK2–1C. In YPD the Q6 to DMQ6 ratio fell from 4.4 to 2.0 over ten hours and
    rose to 5.0 by 24 hours. DMQ6 remained high in YPG at 24 and 48 hours. The figure
    reports replicate injections and samples from the same culture.
  snapshot_sha256: 706b1af224cd03b10b17b27afce283bc9980825c4a43a62df9dd55b466ae6c2a
  support: context_only
  accessed_at: '2026-12-28T19:32:06.511394Z'
- kind: primary_source
  reference: PMID:7025893
  locator: PubMed XML, MedlineCitation/Article/Abstract. Compare the E3-24 labeling
    experiment with the separate X963-18C comparison.
  summary: The abstract describes isolation of 3,4-DHHB from E3-24. It attributes
    conversion of this intermediate into ubiquinone-6 after methionine restoration
    to a different strain, X963-18C. This report is held out of the graph pending
    examination of the published correction.
  snapshot_sha256: eb0272dd69eedffb7629d309ec736205d6310f478ff810c178cbf1790dddb971
  evidence_id: q6-check-abstract
  accessed_at: '2026-12-28T19:32:06.511394Z'
  support: context_only
- kind: database
  reference: DOI:10.1021/bi00528a605
  locator: Crossref, message.title, author, DOI, volume, issue and page. Biochemistry
    20 (25), p. 7328.
  summary: The correction names the article about 3,4-dihydroxy-5-hexaprenylbenzoic
    acid. The metadata identify the paper and page without giving the correction text.
    They do not establish which result or statement was affected.
  snapshot_sha256: 74bf54063c1523c08718baeec9c8f9736fa7aa79a26d1e70f11d920f1d51bf7e
  evidence_id: q6-check-correction
  accessed_at: '2026-12-28T19:32:06.511394Z'
  support: context_only
- reference: PMID:18474229
  kind: primary_source
  locator: PMC4345104, author manuscript, Methods P13 and P19–P20 and Results P26.
  summary: The deletion background was BY4741 COQ4::KanMX6. The authors compared the
    pYES2.1 vector with plasmids supplying yeast or human COQ4. Methods specify genomic
    DNA for the intronless yeast gene despite the collective use of cDNA in Results.
  snapshot_sha256: 9067fe65375fdcd2945308c575e1509a4b470688a959de8cfaee5bbf8e4277c7
  evidence_id: q6-check-rescue-origin
  accessed_at: '2026-12-28T19:32:06.511394Z'
  support: context_only
- reference: DOI:10.1016/j.bbrc.2008.04.172
  kind: primary_source
  locator: PMC4345104, Figure 3A–B, deposited image nihms544874f3.jpg. Compare the
    empty vector, yeast COQ4, human COQ4 and BY4741.
  summary: Both complemented strains grew on glycerol plates. In liquid medium the
    human construct lagged behind the yeast construct. The vector control remained
    near the baseline. These comparisons concern whole-cell growth.
  snapshot_sha256: ed8f2bbb58860eb2479145a7d4480885e198c17a191847e9fbea21cfaa3d101d
  evidence_id: q6-check-rescue-growth
  accessed_at: '2026-12-28T19:32:06.511394Z'
  support: context_only
- reference: DOI:10.1016/j.bbrc.2008.04.172
  kind: primary_source
  locator: PMC4345104, Figure 3C, deposited image nihms544874f3.jpg. Black bars show
    Q6 and open bars show DMQ6. The caption specifies mitochondrial lipid extracts
    and HPLC with electrochemical detection.
  summary: The panel shows both quinones in the two complemented strains and no visible
    bars for the empty vector. For each compound the yeast construct lies below BY4741
    and above the human construct. The plot does not measure conversion of a particular
    ring intermediate.
  snapshot_sha256: ed8f2bbb58860eb2479145a7d4480885e198c17a191847e9fbea21cfaa3d101d
  evidence_id: q6-check-rescue-lipids
  accessed_at: '2026-12-28T19:32:06.511394Z'
  support: context_only
- reference: PMID:18474229
  kind: primary_source
  locator: PMC4345104, Results P27 and Figure 3C caption, last two sentences.
  summary: The authors describe similar DMQ levels in complemented and wild-type cells.
    The legend reports means and standard deviations for at least three determinations.
    The negative result with human isoform 2 is reported without displayed data.
  snapshot_sha256: 9067fe65375fdcd2945308c575e1509a4b470688a959de8cfaee5bbf8e4277c7
  evidence_id: q6-check-rescue-extent
  accessed_at: '2026-12-28T19:32:06.511394Z'
  support: context_only
- evidence_id: q6-coq9-seq
  kind: database
  reference: UniProtKB:Q05779 https://www.uniprot.org/uniprotkb/Q05779/entry
  locator: '#/sequence/value and #/genes/0, one-based positions 185, 188 and 189.'
  summary: The 260-residue yeast reference protein has Asp185, Trp188 and Tyr189.
    The W188D and W188K substitutions change the same yeast position in different
    ways. The human Trp240 numbering belongs to another protein.
  snapshot_sha256: 3317688d98427d2f796e270d46573a413cc697a61db6172dccdacbe57bfe9dfe
  support: supports
  accessed_at: '2026-12-28T22:29:19.935583Z'
- evidence_id: q6-coq9-stop
  kind: database
  reference: UniProtKB:P53318 https://rest.uniprot.org/uniprotkb/P53318.json
  locator: '#/sequence/value and #/genes/0, one-based position 469 through the C terminus.'
  summary: The 479-residue yeast Coq6 sequence has methionine at position 469. A stop
    there would remove the last eleven residues. The reference sequence is used for
    numbering.
  snapshot_sha256: 0b89ae2d3d74009cefb2007ec97fb08da8b6e3d1f8c4c4ba627d070e0ff5e675
  support: supports
  accessed_at: '2026-12-28T22:29:19.935583Z'
- evidence_id: q6-coq9-trace
  kind: primary_source
  reference: PMID:22593570 https://doi.org/10.1074/jbc.M112.360354
  locator: Figure 8A and Results, pp. 23577 and 23579. Compare the BY4742 coq9 deletion
    with vector or pFL44 expressing Coq8.
  summary: With extra Coq8 and 4-hydroxybenzoate the authors assigned closely eluting
    peaks to DMQ6 and oxidized 3-hexaprenyl-4-hydroxyphenol (4-HP). The vector trace
    lacks comparable peaks. The pABA trace includes separate nitrogen-containing products.
  snapshot_sha256: e4abc186d9c87a94f6e6a5538ef42b7551ca87955ea1510db43a27abca027db0
  support: supports
  accessed_at: '2026-12-28T22:29:19.935583Z'
- evidence_id: q6-coq9-early
  kind: primary_source
  reference: PMID:22593570 https://doi.org/10.1074/jbc.M112.360354
  locator: Figure 8B and D and Results, pp. 23577 and 23579. Compare the two labeled
    ring sources and the coq6 reference with p4HN4.
  summary: In coq9 cells with extra Coq8, ring-labeled 4-hydroxybenzoate gave a 525.4
    to 129.0 signal at 2.66 min matching the coq6 comparison for 4-HP. The peak near
    2.86 min with labeled pABA is separate. The assigned 4-HP ring has a C1 oxygen
    and lacks the C5 methoxy group.
  snapshot_sha256: e4abc186d9c87a94f6e6a5538ef42b7551ca87955ea1510db43a27abca027db0
  support: supports
  accessed_at: '2026-12-28T22:29:19.935583Z'
- evidence_id: q6-coq9-late
  kind: primary_source
  reference: PMID:22593570 https://doi.org/10.1074/jbc.M112.360354
  locator: Figure 8C and E, p. 23579. Compare the coq9 and coq7 deletion traces with
    extra Coq8.
  summary: The 567.6 to 173.0 transition at 4.86 min identifies ring-labeled DMQ6
    from 4-hydroxybenzoate in both backgrounds. The imino compound from pABA gives
    a different transition. Detection of both 4-HP and DMQ6 in the coq9 comparison
    does not establish conversion of one into the other.
  snapshot_sha256: e4abc186d9c87a94f6e6a5538ef42b7551ca87955ea1510db43a27abca027db0
  support: supports
  accessed_at: '2026-12-28T22:29:19.935583Z'
- evidence_id: q6-coq9-bypass
  kind: primary_source
  reference: PMID:22593570 https://doi.org/10.1074/jbc.M112.360354
  locator: Results on the coq9 deletion, p. 23577, and Discussion following Figure
    8, p. 23579.
  summary: With extra Coq8 in coq9 cells the authors report that vanillic acid increased
    DMQ6 accumulation without detectable Q6. They also describe poor recovery of several
    Coq proteins. The result leaves open both loss of enzyme activity and disruption
    of the assembly.
  snapshot_sha256: e4abc186d9c87a94f6e6a5538ef42b7551ca87955ea1510db43a27abca027db0
  support: supports
  accessed_at: '2026-12-28T22:29:19.935583Z'
- evidence_id: q6-coq9-single
  kind: primary_source
  reference: PMID:26260787 https://europepmc.org/article/MED/26260787
  locator: Figure 4A, C and E, pp. 24145–24146. Inspect the traces and growth panel
    for supplied 4-hydroxybenzoate.
  summary: Coq6 M469X lacks the final eleven residues. In cells lacking endogenous
    Coq6 and retaining Coq9, this construct supported respiratory growth and a Q6
    peak with 4-hydroxybenzoate. The response to pABA differed.
  snapshot_sha256: a56ef1b03c84448b49fe4986c026668618903eca4b328c4b7cdc28ba137e7359
  support: supports
  accessed_at: '2026-12-28T22:29:19.935583Z'
- evidence_id: q6-coq9-double
  kind: primary_source
  reference: PMID:26260787 https://europepmc.org/article/MED/26260787
  locator: Figure 5A, p. 24147, and Results on p. 24146. Compare the two solid traces
    with 4-hydroxybenzoate.
  summary: In the coq6 coq9 double deletion with extra Coq8, full-length yeast Coq6
    gave both 4-HP6 and DMQ6. With Coq6 M469X, 4-HP6 remained detectable and DMQ6
    fell below detection. The chromatograms represent four independent experiments.
  snapshot_sha256: a56ef1b03c84448b49fe4986c026668618903eca4b328c4b7cdc28ba137e7359
  support: supports
  accessed_at: '2026-12-28T22:29:19.935583Z'
- evidence_id: q6-coq9-blot
  kind: primary_source
  reference: PMID:26260787 https://europepmc.org/article/MED/26260787
  locator: Figure 5B and legend, p. 24147. Compare lanes 1–2 with lanes 3–4 and the
    Anc2 and Por1 controls.
  summary: Both full-length and truncated Coq6 were detected in mitochondria. The
    authors describe comparable amounts with and without Coq9. The double deletion
    also carried pCOQ8. The product difference cannot be attributed to complete loss
    of the truncated protein.
  snapshot_sha256: a56ef1b03c84448b49fe4986c026668618903eca4b328c4b7cdc28ba137e7359
  support: supports
  accessed_at: '2026-12-28T22:29:19.935583Z'
- evidence_id: q6-coq9-genetics
  kind: primary_source
  reference: PMID:25339443 https://pmc.ncbi.nlm.nih.gov/articles/PMC4226113/
  locator: Figure 5B and Results on yeast genetic complementation.
  summary: Wild-type yeast Coq9 and S59A restored respiratory growth in the deletion
    background. The authors scored W188D as intermediate and W188K as severely impaired.
    Growth alone cannot identify the affected reaction.
  snapshot_sha256: f4a2ad871b3815e3f0cc880c98d80cee76bb7b681beb00979a8cc3269ef43e3a
  support: supports
  accessed_at: '2026-12-28T22:29:19.935583Z'
- evidence_id: q6-coq9-ratio
  kind: primary_source
  reference: PMID:25339443 https://pmc.ncbi.nlm.nih.gov/articles/PMC4226113/
  locator: Figure 6G and accompanying Results. Approximate values read from the bars
    for respiring yeast.
  summary: DMQ6 divided by the sum of DMQ6 and Q6 was about 0.14 with wild-type yeast
    Coq9 and 0.46, 0.39 and 0.39 with D185K, W188D and Y189K, respectively. Neither
    lipid was detected with empty vector. That control has no defined ratio.
  snapshot_sha256: f4a2ad871b3815e3f0cc880c98d80cee76bb7b681beb00979a8cc3269ef43e3a
  support: supports
  accessed_at: '2026-12-28T22:29:19.935583Z'
- evidence_id: q6-coq9-human
  kind: primary_source
  reference: PMID:25339443 https://pmc.ncbi.nlm.nih.gov/articles/PMC4226113/
  locator: Figure 6B–G, co-purification, thermal stability and lipid measurements.
  summary: The binding and thermal stability experiments used human proteins. The
    yeast experiment used the fraction of DMQ6 in two measured quinone pools as a
    proxy for the Coq7 reaction. It did not measure substrate transfer between the
    yeast proteins.
  snapshot_sha256: f4a2ad871b3815e3f0cc880c98d80cee76bb7b681beb00979a8cc3269ef43e3a
  support: context_only
  accessed_at: '2026-12-28T22:29:19.935583Z'
- evidence_id: q6-coq9-flag
  kind: primary_source
  reference: PMID:30661980 https://pmc-oa-opendata.s3.amazonaws.com/PMC6386619.1/PMC6386619.1.xml
  locator: Figure 6A–B and legend, STAR Methods on yeast strains and genetic complementation.
  summary: The authors compared C-terminally FLAG-tagged yeast Coq9 W188K and a deletion
    of the last 28 residues (Δα10) with tagged wild type. Both variants failed to
    restore respiratory growth to coq9 deletion cells despite growth under fermentative
    conditions.
  snapshot_sha256: a5f8f37564a763b8c73161b045fd11d78782f770f41b766c15733ef36469dc45
  support: supports
  accessed_at: '2026-12-28T22:29:19.935583Z'
- evidence_id: q6-coq9-rescue
  kind: primary_source
  reference: PMID:30661980 https://pmc-oa-opendata.s3.amazonaws.com/PMC6386619.1/PMC6386619.1.xml
  locator: Figure 6C and legend. Compare the paired growth rates in the coq9 deletion
    expressing additional Coq8-FLAG.
  summary: Extra Coq8 partly rescued W188K. With 2,4-dihydroxybenzoate, its mean respiratory
    growth rate rose from about 0.013 to 0.023 OD600 units per hour. The Δα10 comparison
    remained near zero. This chemical bypass tests a growth phenotype.
  snapshot_sha256: a5f8f37564a763b8c73161b045fd11d78782f770f41b766c15733ef36469dc45
  support: supports
  accessed_at: '2026-12-28T22:29:19.935583Z'
- evidence_id: q6-coq9-wild
  kind: primary_source
  reference: PMID:30661980 https://pmc-oa-opendata.s3.amazonaws.com/PMC6386619.1/PMC6386619.1.xml
  locator: Figure 6D–F, legends and STAR Methods, analysis of PPAB, CoQ and DMQ.
  summary: The respiratory growth, lipid and protein comparisons used wild-type yeast
    overexpressing Coq9 variants. The lipid methods specify BY4742. The paper compares
    each variant against tagged wild-type Coq9. Panels E and F mark changes with absolute
    log2 difference above one and P below 0.05, n = 3.
  snapshot_sha256: a5f8f37564a763b8c73161b045fd11d78782f770f41b766c15733ef36469dc45
  support: supports
  accessed_at: '2026-12-28T22:29:19.935583Z'
- evidence_id: q6-coq9-pool
  kind: primary_source
  reference: PMID:30661980 https://pmc-oa-opendata.s3.amazonaws.com/PMC6386619.1/PMC6386619.1.xml
  locator: Figure 6E, targeted mass spectrometry in wild-type yeast. Compare the black
    and light gray bars.
  summary: The CoQ signal fell by about four log2 units with Δα10. The decrease with
    W188K did not meet the figure threshold. DMQ also decreased with Δα10. Accumulation
    of the amino precursor PPAB concerns the pABA branch.
  snapshot_sha256: a5f8f37564a763b8c73161b045fd11d78782f770f41b766c15733ef36469dc45
  support: supports
  accessed_at: '2026-12-28T22:29:19.935583Z'
- evidence_id: q6-coq9-lipids
  kind: primary_source
  reference: PMID:30661980 https://pmc-oa-opendata.s3.amazonaws.com/PMC6386619.1/PMC6386619.1.xml
  locator: Results on yeast Coq9 lipid ligands and STAR Methods on Coq9p-FLAG immunopurification.
  summary: Lipid analysis compared a tagged yeast Coq9 preparation with whole-cell
    lysate. The authors warn of nonspecific lipid recovery. The binding comparison
    with the conserved tryptophan substitution used a different expression system.
  snapshot_sha256: a5f8f37564a763b8c73161b045fd11d78782f770f41b766c15733ef36469dc45
  support: supports
  accessed_at: '2026-12-28T22:29:19.935583Z'
- evidence_id: q6-coq9-enrich
  kind: primary_source
  reference: DOI:10.1016/j.molcel.2018.11.033 https://ars.els-cdn.com/content/image/1-s2.0-S1097276518310037-mmc3.xlsx
  locator: Yeast lipid enrichment, rows 3–6, columns I–T. Compare the three normalized
    peak areas per group and the criteria in Description, row 9.
  summary: The mean normalized signal in the yeast pull-down relative to lysate was
    6.15 for DMQ6, 3.95 for HHB6 and 1.46 for CoQ6. Only DMQ6 and HHB6 of these three
    met both criteria for enrichment. These ratios do not measure binding affinity.
  snapshot_sha256: 4f45c331acfee66cb07085783019ef05011d1c1788cb692066b3e4afa33ebd1c
  support: supports
  accessed_at: '2026-12-28T22:29:19.935583Z'
- evidence_id: q6-coq9-scales
  kind: primary_source
  reference: DOI:10.1016/j.molcel.2018.11.033 https://ars.els-cdn.com/content/image/1-s2.0-S1097276518310037-mmc3.xlsx
  locator: Yeast proteomics, columns D–R, rows 28, 151, 187, 201, 986 and 2502. See
    Description, rows 19–24.
  summary: Subtracting the means of log2 intensities reproduces both fold-change columns.
    Equal-variance two-sided tests reproduce column O on raw intensities and column
    R on logged intensities. Using either scale leaves the same six-protein classification
    under the joint Figure 6F criteria.
  snapshot_sha256: 4f45c331acfee66cb07085783019ef05011d1c1788cb692066b3e4afa33ebd1c
  support: context_only
  accessed_at: '2026-12-28T22:29:19.935583Z'
- evidence_id: q6-coq9-coq3
  kind: primary_source
  reference: DOI:10.1016/j.molcel.2018.11.033 https://ars.els-cdn.com/content/image/1-s2.0-S1097276518310037-mmc3.xlsx
  locator: Yeast proteomics, row 201, columns A–R. Compare the corresponding summary
    in T–AB, rows 4–9.
  summary: P27680 identifies Coq3. The change relative to tagged wild type was −0.47
    log2 units for W188K and −1.35 for Δα10. Only the latter met both thresholds.
  snapshot_sha256: 4f45c331acfee66cb07085783019ef05011d1c1788cb692066b3e4afa33ebd1c
  support: supports
  accessed_at: '2026-12-28T22:29:19.935583Z'
- evidence_id: q6-coq9-coq4
  kind: primary_source
  reference: DOI:10.1016/j.molcel.2018.11.033 https://ars.els-cdn.com/content/image/1-s2.0-S1097276518310037-mmc3.xlsx
  locator: Yeast proteomics, row 187, columns A–R. Compare the corresponding summary
    in T–AB, rows 4–9.
  summary: O13525 identifies Coq4. The change was −0.55 log2 units for W188K and −1.08
    for Δα10. The Δα10 result met both thresholds. The assay measures protein abundance
    and cannot assign a C1 reaction.
  snapshot_sha256: 4f45c331acfee66cb07085783019ef05011d1c1788cb692066b3e4afa33ebd1c
  support: supports
  accessed_at: '2026-12-28T22:29:19.935583Z'
- evidence_id: q6-coq9-coq6
  kind: primary_source
  reference: DOI:10.1016/j.molcel.2018.11.033 https://ars.els-cdn.com/content/image/1-s2.0-S1097276518310037-mmc3.xlsx
  locator: Yeast proteomics, row 151, columns A–R. Compare the corresponding summary
    in T–AB, rows 4–9.
  summary: P53318 identifies Coq6. The change was −0.90 log2 units for W188K and −2.01
    for Δα10. Both P values were below 0.05. Only the Δα10 effect exceeded one log2
    unit in magnitude.
  snapshot_sha256: 4f45c331acfee66cb07085783019ef05011d1c1788cb692066b3e4afa33ebd1c
  support: supports
  accessed_at: '2026-12-28T22:29:19.935583Z'
- evidence_id: q6-coq9-coq7
  kind: primary_source
  reference: DOI:10.1016/j.molcel.2018.11.033 https://ars.els-cdn.com/content/image/1-s2.0-S1097276518310037-mmc3.xlsx
  locator: Yeast proteomics, row 28, columns A–R. Compare the corresponding summary
    in T–AB, rows 4–9.
  summary: P41735 identifies Cat5 (Coq7). The change was −1.36 log2 units for W188K
    and −3.52 for Δα10. Both met the Figure 6F criteria. Coq7 abundance fell more
    than any of the other five proteins in both comparisons.
  snapshot_sha256: 4f45c331acfee66cb07085783019ef05011d1c1788cb692066b3e4afa33ebd1c
  support: supports
  accessed_at: '2026-12-28T22:29:19.935583Z'
- evidence_id: q6-coq9-controls
  kind: primary_source
  reference: DOI:10.1016/j.molcel.2018.11.033 https://ars.els-cdn.com/content/image/1-s2.0-S1097276518310037-mmc3.xlsx
  locator: Yeast proteomics, rows 986 and 2502, columns A–R. See the Figure 6F legend
    for the combined thresholds.
  summary: For Coq8 and Coq5 the Δα10 effects were −0.57 and −0.94 log2 units, respectively.
    Neither exceeded the fold-change cutoff. Among the six complex proteins in the
    plot, only Coq7 passed both thresholds for W188K.
  snapshot_sha256: 4f45c331acfee66cb07085783019ef05011d1c1788cb692066b3e4afa33ebd1c
  support: context_only
  accessed_at: '2026-12-28T22:29:19.935583Z'
- evidence_id: q6-coq9-panel5
  kind: primary_source
  reference: PMID:25339443 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/22be/4226113/29bde72d84de/pnas.1413128111fig05.jpg
  locator: Figure 5B, phenotype key and right column for the conserved patch.
  summary: The yeast screen distinguishes intermediate growth with W188D from the
    more severe W188K result. These substitutions cannot be pooled when interpreting
    the later lipid and protein experiments.
  snapshot_sha256: c2795f509ddce7465bcbf6569ff107bbb8b9779750e2f9c915948eed79191747
  support: context_only
  accessed_at: '2026-12-28T22:29:19.935583Z'
- evidence_id: q6-coq9-panel6
  kind: primary_source
  reference: PMID:25339443 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/22be/4226113/a12a80e2ab54/pnas.1413128111fig06.jpg
  locator: Figure 6D–G, compare bar labels across species.
  summary: D185K, W188D and Y189K are the yeast substitutions in the lipid ratio panel.
    The binding and melt comparisons include the human positions D237, W240 and Y241.
    The empty-vector yeast sample gives no ratio estimate.
  snapshot_sha256: 5d4f253218a6a61d495a74e412bcab802f010e4e2053d1d8253f3972de4951a4
  support: context_only
  accessed_at: '2026-12-28T22:29:19.935583Z'
- evidence_id: q6-coq9-growth
  kind: primary_source
  reference: PMID:30661980 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9257/6386619/b6af6d5066de/nihms-1515511-f0007.jpg
  locator: Figure 6B–F, comparison of the host backgrounds and bars with significance
    marks.
  summary: Extra Coq8 and the Coq7 bypass improved growth for W188K in the deletion
    strain. The protein and pool comparisons used a wild-type host. Their marked changes
    differ for the two variants.
  snapshot_sha256: cc6763193058011dd16268e6ff20bc6d0c89c3321863288d4f0817d72f0cdfa9
  support: context_only
  accessed_at: '2026-12-28T22:29:19.935583Z'
- evidence_id: q6-coq9-tag
  kind: primary_source
  reference: PMID:30661980 https://ars.els-cdn.com/content/image/1-s2.0-S1097276518310037-mmc1.pdf
  locator: Supplemental Information, Table S1 and Figure S1C–D.
  summary: The yeast affinity purification construct has a C-terminal LDLE linker
    and FLAG tag. The supplement distinguishes full-length yeast proteins from truncated
    human preparations. Lipid enrichment compares the immunoprecipitate with lysate.
  snapshot_sha256: 2113c2606614a4d94b19ce29c55fef08320c2a1f00918a1f9db95cedb4d0e8aa
  support: context_only
  accessed_at: '2026-12-28T22:29:19.935583Z'
- evidence_id: q6-coq9-caption
  kind: primary_source
  reference: PMID:30661980 https://ars.els-cdn.com/content/image/1-s2.0-S1097276518310037-mmc1.pdf
  locator: Supplemental Information, Figure S6D and legend on PDF pages 11–12.
  summary: The caption assigns the extended lipid series to yeast lacking COQ9 and
    uses the wild-type Coq9 plasmid with empty vector as the normalization control.
    Its 4-HP and DMQ symbols represent different intermediates.
  snapshot_sha256: 2113c2606614a4d94b19ce29c55fef08320c2a1f00918a1f9db95cedb4d0e8aa
  support: context_only
  accessed_at: '2026-12-28T22:29:19.935583Z'
- evidence_id: q6-coq9-methods
  kind: primary_source
  reference: PMID:30661980 https://pmc-oa-opendata.s3.amazonaws.com/PMC6386619.1/PMC6386619.1.xml
  locator: STAR Methods, extended CoQ intermediate detection, Figure S6D.
  summary: The methods instead name WT BY4742 and a medium containing pABA. The plasmid
    labels do not settle the host genotype. These data cannot be assigned to the labeled
    4-hydroxybenzoate comparison.
  snapshot_sha256: a5f8f37564a763b8c73161b045fd11d78782f770f41b766c15733ef36469dc45
  support: context_only
  accessed_at: '2026-12-28T22:29:19.935583Z'
- evidence_id: q6-coq9-normalization
  kind: primary_source
  reference: DOI:10.1016/j.molcel.2018.11.033 https://ars.els-cdn.com/content/image/1-s2.0-S1097276518310037-mmc3.xlsx
  locator: Yeast CoQ intermediates, rows 1–6 and 7–30, columns D–AF.
  summary: The sheet records reduced 4-HP and oxidized DMQ and CoQ6. Division by CoQ10
    and then by the mean of rows 13–15 reproduces all 216 relative peak areas. Each
    analyte has its own denominator.
  snapshot_sha256: 4f45c331acfee66cb07085783019ef05011d1c1788cb692066b3e4afa33ebd1c
  support: context_only
  accessed_at: '2026-12-28T22:29:19.935583Z'
- evidence_id: q6-coq9-profiles
  kind: primary_source
  reference: DOI:10.1016/j.molcel.2018.11.033 https://ars.els-cdn.com/content/image/1-s2.0-S1097276518310037-mmc3.xlsx
  locator: Yeast CoQ intermediates, columns X, AE and AF, mean of rows 22–24 versus
    28–30.
  summary: With additional Coq8 the mean relative 4-HP, DMQ and CoQ6 signals were
    15.27, 0.039 and 0.0025 with Δα10 and 8.66, 1.54 and 0.049 with W188K. These are
    descriptive ratios within the disputed strain series.
  snapshot_sha256: 4f45c331acfee66cb07085783019ef05011d1c1788cb692066b3e4afa33ebd1c
  support: context_only
  accessed_at: '2026-12-28T22:29:19.935583Z'
- evidence_id: q6-coq4-order-genotype
  kind: primary_source
  reference: PMID:38295803 https://europepmc.org/article/MED/38295803
  locator: Yeast strains and growth conditions, yeast complementation assay and Results
    citing Figure S2E.
  summary: The W303 coq4 deletion carried pRS423-yCOQ8. The complementation test compared
    human COQ4 and its D164A variant. The authors report that D164A failed to restore
    respiratory growth.
  snapshot_sha256: fb98a3f28ff2106d97a593225199ff5fdf50332e77fe90e21cea98644a98d4fa
  support: context_only
  accessed_at: '2026-12-29T01:42:07.285219Z'
- evidence_id: q6-coq4-order-yeast
  kind: primary_source
  reference: DOI:10.1101/2023.11.13.566839 https://pmc-oa-opendata.s3.amazonaws.com/PMC10680789.1/media-1.pdf
  locator: Figure S2E, p. 2. Compare the three columns on YPD, SM Glu and YPGly.
  summary: Yeast cells lacking Coq4 and overexpressing Coq8 grew on the glucose plates
    with empty vector, human COQ4 or human COQ4 D164A. On glycerol only the wild-type
    human construct supported growth across the dilution series. The panel measures
    growth and does not measure Q6 or metal binding.
  snapshot_sha256: 581404c67968ccb2605af95b19044251ac280bd57c611750d7f1baf839f73706
  support: context_only
  accessed_at: '2026-12-29T01:42:07.285219Z'
- evidence_id: q6-coq4-order-identity
  kind: primary_source
  reference: PMID:38295803 https://europepmc.org/article/MED/38295803
  locator: Plasmid construction, Results for Figure 3B–C and Methods on CoQ8 labelling
    in E. coli.
  summary: The yeast COQ4 sequence came from W303. In E. coli lacking UbiD the authors
    report Q8 at 18% of wild type with yeast COQ4 and 14% with human COQ4. The double
    deletion used pTrc-yCOQ4 or pBAD-hCOQ4 for the tracer experiment.
  snapshot_sha256: fb98a3f28ff2106d97a593225199ff5fdf50332e77fe90e21cea98644a98d4fa
  support: supports
  accessed_at: '2026-12-29T01:42:07.285219Z'
- evidence_id: q6-coq4-order-control
  kind: primary_source
  reference: PMID:38014142 https://pmc-oa-opendata.s3.amazonaws.com/PMC10680789.1/PMC10680789.1.pdf
  locator: Figure 3B–C, p. 17. Compare the broken concentration axis in B with the
    normalized peak areas in C.
  summary: In the E. coli ubiD deletion, the strain expressing yeast COQ4 had more
    Q8 than the vector control. In a separate panel only yeast COQ4 raised the Q8
    signal significantly among the yeast genes tested. COQ3, COQ5, COQ6 and COQ9 gave
    signals close to the vector control.
  snapshot_sha256: ee0fa682d889998f4d8ccaba655664e1bf4b0cf3ba3abaaa1ec40bfe34364261
  support: supports
  accessed_at: '2026-12-29T01:42:07.285219Z'
- evidence_id: q6-coq4-order-tracer
  kind: primary_source
  reference: PMID:38014142 https://pmc-oa-opendata.s3.amazonaws.com/PMC10680789.1/PMC10680789.1.pdf
  locator: Figure 3D–F, p. 17. Labels over the three stacked bars in F and the isotope
    key.
  summary: With seven-carbon-labeled 4-hydroxybenzoate, the six-carbon-labeled fraction
    of Q8 was 76% in wild-type E. coli and 68% or 75% in the ubiD ubiH double deletion
    expressing yeast or human COQ4, respectively. The product label does not establish
    when C1 acquired oxygen.
  snapshot_sha256: ee0fa682d889998f4d8ccaba655664e1bf4b0cf3ba3abaaa1ec40bfe34364261
  support: supports
  accessed_at: '2026-12-29T01:42:07.285219Z'
- evidence_id: q6-coq4-order-single
  kind: primary_source
  reference: DOI:10.1101/2023.11.13.566839 https://pmc-oa-opendata.s3.amazonaws.com/PMC10680789.1/media-1.pdf
  locator: Figure S3A–B, p. 3. Compare UbiH with the vector, yeast COQ4 and human
    constructs in the ubiH single deletion.
  summary: UbiH restored respiratory growth and Q8 in the E. coli ubiH deletion. The
    yeast and human COQ4 constructs did not. All groups grew on the fermentation plate.
    The comparison concerns a strain that retains bacterial decarboxylase activity.
  snapshot_sha256: 581404c67968ccb2605af95b19044251ac280bd57c611750d7f1baf839f73706
  support: supports
  accessed_at: '2026-12-29T01:42:07.285219Z'
- evidence_id: q6-coq4-order-oxygen
  kind: primary_source
  reference: DOI:10.1101/2023.11.13.566839 https://pmc-oa-opendata.s3.amazonaws.com/PMC10680789.1/media-1.pdf
  locator: Figure S3C, p. 3. Read each pair of oxygen conditions within the same background.
  summary: With yeast COQ4, Q8 in the ubiD single and ubiD ubiH double deletions was
    evident in air and close to baseline without oxygen. Wild-type E. coli retained
    a Q8 signal without oxygen. The panel does not measure oxygen incorporation or
    identify the electron donor.
  snapshot_sha256: 581404c67968ccb2605af95b19044251ac280bd57c611750d7f1baf839f73706
  support: context_only
  accessed_at: '2026-12-29T01:42:07.285219Z'
- evidence_id: q6-coq4-order-peaks
  kind: primary_source
  reference: PMID:38014142 https://pmc-oa-opendata.s3.amazonaws.com/PMC10680789.1/PMC10680789.1.pdf
  locator: Figure 4C–E, p. 18. Compare the aligned peak positions in the nine- and
    ten-unit traces in strain 405.
  summary: In C. glutamicum, yeast COQ4 yielded the two benzoquinone peaks in C. The
    phenol peaks with UbiX and UbiD in E lack matching peaks in the yeast COQ4 traces.
    The later ten-unit signal near 9.7 min also appears in the vector control. These
    compounds lack the C5 methoxy group.
  snapshot_sha256: ee0fa682d889998f4d8ccaba655664e1bf4b0cf3ba3abaaa1ec40bfe34364261
  support: context_only
  accessed_at: '2026-12-29T01:42:07.285219Z'
- evidence_id: q6-coq4-order-first
  kind: primary_source
  reference: DOI:10.1101/2023.11.13.566839 https://pmc-oa-opendata.s3.amazonaws.com/PMC10680789.1/media-1.pdf
  locator: Figure S4, p. 4, upper route in pink and caption defining R.
  summary: The authors propose that Coq4 can replace the carboxyl group of prenylated
    4-hydroxybenzoate with a hydroxyl group before Coq6 and Coq3 act at C5. R represents
    six prenyl units for yeast. The scheme depicts a net conversion.
  snapshot_sha256: 581404c67968ccb2605af95b19044251ac280bd57c611750d7f1baf839f73706
  support: supports
  accessed_at: '2026-12-29T01:42:07.285219Z'
- evidence_id: q6-coq4-order-second
  kind: primary_source
  reference: DOI:10.1101/2023.11.13.566839 https://pmc-oa-opendata.s3.amazonaws.com/PMC10680789.1/media-1.pdf
  locator: Figure S4, p. 4, lower route in gray. Follow the two arrows after the Coq6
    product.
  summary: In the alternative order Coq3 methylates the dihydroxy acid before Coq4
    acts. A single arrow labeled COQ4 connects the methoxylated acid to the methoxylated
    benzene-1,4-diol. The authors do not draw a free methoxyphenol between them.
  snapshot_sha256: 581404c67968ccb2605af95b19044251ac280bd57c611750d7f1baf839f73706
  support: supports
  accessed_at: '2026-12-29T01:42:07.285219Z'
- evidence_id: q6-coq4-order-converge
  kind: primary_source
  reference: DOI:10.1101/2023.11.13.566839 https://pmc-oa-opendata.s3.amazonaws.com/PMC10680789.1/media-1.pdf
  locator: Figure S4, p. 4, point of convergence immediately before the Coq5 arrow.
  summary: Both proposed routes reach the same reduced ring before Coq5. The upper
    route reaches it through Coq3 and the lower through Coq4. This scheme does not
    distinguish the routes by a measured transfer of substrate to Coq5.
  snapshot_sha256: 581404c67968ccb2605af95b19044251ac280bd57c611750d7f1baf839f73706
  support: supports
  accessed_at: '2026-12-29T01:42:07.285219Z'
- evidence_id: q6-coq4-order-metal
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9c5b/7616408/b9e698bccd27/EMS198315-f002.jpg
  locator: PMC7616408, Figure 2A–B.
  summary: The zinc-treated wild-type human protein retained substantially more zinc
    than D164A. The spectra compare the apo and zinc preparations within each construct.
    The panels contain no yeast Coq4 measurement.
  snapshot_sha256: f8ad6385bbd22673d18feb3d4ec51962d7c6c2f18deb864c5a0629b6a5eef13d
  support: context_only
  accessed_at: '2026-12-29T01:42:07.285219Z'
- evidence_id: q6-coq4-order-image-three
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9c5b/7616408/cb15af2b7942/EMS198315-f003.jpg
  locator: PMC7616408, deposited EMS198315-f003.jpg and associated caption.
  summary: The caption describes E. coli growth and Q8. The JPEG instead contains
    five panels with pathway structures, electrochromatograms and nine- and ten-unit
    compounds. It cannot verify the tracer bars.
  snapshot_sha256: 75c84ec43b5b1d25ba756bcc3d0fae939d02ac86fe70f592c8bff94b4f19a47c
  support: context_only
  accessed_at: '2026-12-29T01:42:07.285219Z'
- evidence_id: q6-coq4-order-image-four
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9c5b/7616408/5f5701e19677/EMS198315-f004.jpg
  locator: PMC7616408, deposited EMS198315-f004.jpg and associated caption.
  summary: The five panels agree with the C. glutamicum caption and preprint Figure
    4. Removing application metadata and comments gives the same encoded image data
    as the file labeled Figure 3. The full file hashes differ.
  snapshot_sha256: 36e6040a7f03746b0fbe624f08be9dd551c47fd32d4572c3daa017d735ea7df4
  support: context_only
  accessed_at: '2026-12-29T01:42:07.285219Z'
- evidence_id: q6-coq4-order-label
  kind: primary_source
  reference: PMID:38014142 https://pmc-oa-opendata.s3.amazonaws.com/PMC10680789.1/PMC10680789.1.pdf
  locator: Figure 3F on p. 17. Stacked bars and legend.
  summary: The black outlines enclose two isotopic pools. The percentages above the
    bars refer to labeled Q8. The values 76%, 68% and 75% do not give the percentage
    of wild-type Q8 restored. Panel B instead compares amounts in the single deletion.
  snapshot_sha256: ee0fa682d889998f4d8ccaba655664e1bf4b0cf3ba3abaaa1ec40bfe34364261
  support: context_only
  accessed_at: '2026-12-29T01:42:07.285219Z'
- evidence_id: q6-coq4-order-positions
  kind: primary_source
  reference: PMID:38014142 https://pmc-oa-opendata.s3.amazonaws.com/PMC10680789.1/PMC10680789.1.pdf
  locator: Figure 4E on p. 18. Ten-unit phenol trace.
  summary: The prominent UbiX-D peak lies near 9 min. A later signal near 9.7 min
    also occurs with the vector. Treating the later signal as the diagnostic phenol
    would change the interpretation of this comparison.
  snapshot_sha256: ee0fa682d889998f4d8ccaba655664e1bf4b0cf3ba3abaaa1ec40bfe34364261
  support: context_only
  accessed_at: '2026-12-29T01:42:07.285219Z'
- evidence_id: q6-coq4-order-substrate
  kind: primary_source
  reference: DOI:10.1101/2023.11.13.566839 https://pmc-oa-opendata.s3.amazonaws.com/PMC10680789.1/media-1.pdf
  locator: Figure S4 on p. 4. Compare both branches with the C1 steps of WP287.
  summary: The lower branch keeps the methoxylated acid in the diagram but replaces
    the two arrows through methoxyphenol with one net arrow. The upper branch acts
    on the acid before modification at C5. One arrow in a proposal cannot resolve
    individual chemical steps.
  snapshot_sha256: 581404c67968ccb2605af95b19044251ac280bd57c611750d7f1baf839f73706
  support: context_only
  accessed_at: '2026-12-29T01:42:07.285219Z'
- evidence_id: q6-carbon-identity
  kind: primary_source
  reference: PMID:7625838 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A7625838+AND+SRC%3AMED&format=json&resultType=core
  locator: Indexed abstract, comparison with standards and derivatization of 3-hexaprenyl-4-hydroxybenzoic
    acid.
  summary: The authors used retention times and electron ionization mass spectra to
    compare yeast lipids with synthetic standards. They stabilized the early acid
    as methyl esters during analysis. The analytical derivatives do not establish
    a methylation reaction in yeast.
  snapshot_sha256: 534a70ccc1ee5cfa477461c762f078c4755abe374df02d9e19559f0758da2647
  support: supports
  accessed_at: '2026-12-29T05:20:02.542469Z'
- evidence_id: q6-carbon-growth
  kind: primary_source
  reference: PMID:7625838 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A7625838+AND+SRC%3AMED&format=json&resultType=core
  locator: Indexed abstract, wild-type S. cerevisiae, comparison of exponential and
    stationary phases.
  summary: The prenylated acid accounted for 81% of the radioactive lipids in exponential
    growth. In stationary phase it accounted for 38% and coenzyme Q for 62%. These
    percentages describe recovered radioactivity.
  snapshot_sha256: 534a70ccc1ee5cfa477461c762f078c4755abe374df02d9e19559f0758da2647
  support: supports
  accessed_at: '2026-12-29T05:20:02.542469Z'
- evidence_id: q6-carbon-carboxyl
  kind: primary_source
  reference: PMID:8621692 https://www.biochemistry.ucla.edu/Faculty/CClarke/pdf/2995.pdf
  locator: Table I and Figure 2A–B, pp. 2996–2997. Results on C97, p. 2998.
  summary: In C97 (coq7-1), fractions 24–26 contained the prenylated hydroxybenzoate
    peak with either carboxyl-labeled or uniformly labeled 4-hydroxybenzoate. The
    fraction 8 peak appeared only with uniform labeling. A Q6 standard would elute
    in fraction 6.
  snapshot_sha256: 99d6a25aadc59e45d64bb992fc49442a717d3bb4735b369654cfad749d79ba29
  support: supports
  accessed_at: '2026-12-29T05:20:02.542469Z'
- evidence_id: q6-carbon-separation
  kind: primary_source
  reference: PMID:8621692 https://www.biochemistry.ucla.edu/Faculty/CClarke/pdf/2995.pdf
  locator: Figure 3 and Results on purification of the radioactive quinone, p. 2998.
  summary: The authors separated the early acid before a second chromatography step.
    The NM101 coq7-1 extract and the complemented JM43 deletion both gave labeled
    material in fractions 14–15. Only the complemented strain gave a prominent peak
    with the Q6 standard in fractions 9–10.
  snapshot_sha256: 99d6a25aadc59e45d64bb992fc49442a717d3bb4735b369654cfad749d79ba29
  support: supports
  accessed_at: '2026-12-29T05:20:02.542469Z'
- evidence_id: q6-carbon-mass
  kind: primary_source
  reference: PMID:8621692 https://www.biochemistry.ucla.edu/Faculty/CClarke/pdf/2995.pdf
  locator: Results on electron ionization spectra, p. 2998. Figure 4, p. 2999.
  summary: In NM101 fraction 14, ions at m/z 560.423 and 562.439 and fragments at
    167 and 205 supported the DMQ6 assignment. The complemented JM43 fraction 10 contained
    Q6 with an ion at m/z 590.434 and fragments at 197 and 235. The authors identify
    the 446.1 signal as contamination.
  snapshot_sha256: 99d6a25aadc59e45d64bb992fc49442a717d3bb4735b369654cfad749d79ba29
  support: supports
  accessed_at: '2026-12-29T05:20:02.542469Z'
- evidence_id: q6-carbon-allele
  kind: primary_source
  reference: PMID:8621692 https://www.biochemistry.ucla.edu/Faculty/CClarke/pdf/2995.pdf
  locator: Table I, p. 2996. Results on disruption and sequencing of NM101, p. 3000,
    and Figure 6A.
  summary: C97 and its derivative NM101 carry coq7-1. The authors identified a Gly104
    to Asp substitution in NM101 using a 272-residue translation. The deletion in
    the same background interrupted the COQ7 coding region.
  snapshot_sha256: 99d6a25aadc59e45d64bb992fc49442a717d3bb4735b369654cfad749d79ba29
  support: supports
  accessed_at: '2026-12-29T05:20:02.542469Z'
- evidence_id: q6-carbon-number
  kind: primary_source
  reference: PMID:16624818 https://europepmc.org/article/MED/16624818
  locator: Figure 2 legend, translation start and NM101 entry. See also Table 1.
  summary: The later annotation starts at the second in-frame initiation codon and
    excludes 39 residues. The authors identify the NM101 coq7-1 substitution formerly
    called G104D as G65D. They distinguish it from E194K, previously numbered E233K.
  snapshot_sha256: 2130f2b12e0b6ded241bed619e7692801c8cf6b52e2ac7c314e17ed7a0e57ab6
  support: context_only
  accessed_at: '2026-12-29T05:20:02.542469Z'
- evidence_id: q6-carbon-sequence
  kind: database
  reference: UniProtKB:P41735 https://rest.uniprot.org/uniprotkb/P41735.json
  locator: '#/sequence and #/uniProtKBCrossReferences/24. Compare the entry for PMID
    8621692 in #/references.'
  summary: The S288C CAT5 reference P41735 maps to SGD:S000005651. It has 233 residues,
    with glycine at 65, asparagine at 104 and glutamate at 194. The reference supports
    the revised numbering without establishing the entire sequence in the experimental
    strains.
  snapshot_sha256: 82f684ecf89fb65ff4c03751163cc2bb31e65fa502e5e689b987cddc96385147
  support: context_only
  accessed_at: '2026-12-29T05:20:02.542469Z'
- evidence_id: q6-carbon-loss
  kind: primary_source
  reference: PMID:8621692 https://www.biochemistry.ucla.edu/Faculty/CClarke/pdf/2995.pdf
  locator: Results on the COQ7 disruptions, p. 3000, and Figure 7, p. 3003.
  summary: The NM101 extract contained a distinct radioactive DMQ peak. Disrupting
    COQ7 in NM101 removed the detectable peak. The FY250 deletion also lacked that
    peak in this assay. These comparisons concern detectability under the reported
    conditions.
  snapshot_sha256: 99d6a25aadc59e45d64bb992fc49442a717d3bb4735b369654cfad749d79ba29
  support: supports
  accessed_at: '2026-12-29T05:20:02.542469Z'
- evidence_id: q6-carbon-integrated
  kind: primary_source
  reference: PMID:16624818 https://europepmc.org/article/MED/16624818
  locator: Tables 1 and 2, JM43 deletion, WtCoq7, E194KCoq7 and E194KCoq7 with pNMQ71.
  summary: The integrated wild-type and E194K strains contained 0.92 and 8.61 pmol
    DMQ6 per mg wet pellet in galactose. Q6 was 27.1 in the wild type and undetectable
    with E194K. Supplying yeast COQ7 on pNMQ71 restored Q6 to 12.7. Both quinones
    were undetectable in the deletion. The means describe three injections.
  snapshot_sha256: 2130f2b12e0b6ded241bed619e7692801c8cf6b52e2ac7c314e17ed7a0e57ab6
  support: supports
  accessed_at: '2026-12-29T05:20:02.542469Z'
- evidence_id: q6-carbon-trace
  kind: primary_source
  reference: PMID:24406904 https://pubmed.ncbi.nlm.nih.gov/24406904/
  locator: Figure 8 and accompanying Results, labeled product in the coq7 null with
    and without added Q6.
  summary: With more material and sensitive tandem mass spectrometry the authors detected
    a small amount of newly synthesized DMQ6 in the unsupplemented deletion. Ring
    labeling distinguished this signal from DMQ6 in the supplement. Adding Q6 increased
    the labeled product.
  snapshot_sha256: df650e50a998a4b0ab4de3dbc6f5944c5c0e373cda1ad8fcc0d13f479a40b70d
  support: supports
  accessed_at: '2026-12-29T05:20:02.542469Z'
- evidence_id: q6-carbon-pulse
  kind: primary_source
  reference: PMID:5166547 https://pmc.ncbi.nlm.nih.gov/articles/PMC1176963/
  locator: Page 337, separate S. cerevisiae labeling experiment (c), above Table 5.
    Discussion, p. 338.
  summary: Uniformly labeled 4-hydroxybenzoate gave 16,400 dpm in the demethoxyubiquinones
    and 44,720 dpm in the ubiquinones. The authors detected no labeled methoxyprenylphenol
    in this yeast experiment and allowed for intermediates below detection.
  snapshot_sha256: 4ad9b9595f7cb3a060db7b7900437f3062016b4f4867093079a9fde0f9c63e12
  support: supports
  accessed_at: '2026-12-29T05:20:02.542469Z'
- evidence_id: q6-carbon-chase
  kind: primary_source
  reference: PMID:5166547 https://pmc.ncbi.nlm.nih.gov/articles/PMC1176963/
  locator: Table 5, p. 337, S. cerevisiae rows, total radioactivity columns and legend.
  summary: The authors analyzed one batch after labeling and a second after a chase
    with unlabeled 4-hydroxybenzoate. DMQ6 radioactivity fell from 195,000 to 20,475
    dpm and ubiquinone radioactivity rose from 121,200 to 307,000 dpm. The product
    row pools ubiquinones.
  snapshot_sha256: 4ad9b9595f7cb3a060db7b7900437f3062016b4f4867093079a9fde0f9c63e12
  support: supports
  accessed_at: '2026-12-29T05:20:02.542469Z'
- evidence_id: q6-carbon-species
  kind: primary_source
  reference: PMID:5166547 https://pmc.ncbi.nlm.nih.gov/articles/PMC1176963/
  locator: Table 3, p. 335, S. cerevisiae row. Compare Table 5 and the interpretation
    on pp. 337–338.
  summary: The yeast survey identified 66 mg Q6 and 1.5 mg DMQ6 and also detected
    Q5 and Q4. The authors interpreted the chase as evidence that DMQ6 precedes Q6.
    The pooled product count cannot be assigned entirely to Q6.
  snapshot_sha256: 4ad9b9595f7cb3a060db7b7900437f3062016b4f4867093079a9fde0f9c63e12
  support: supports
  accessed_at: '2026-12-29T05:20:02.542469Z'
- evidence_id: q6-carbon-mito
  kind: primary_source
  reference: PMID:620805 https://pubmed.ncbi.nlm.nih.gov/620805/
  locator: Section 3.3 and Figure 1 on pp. 251–252. Compare the two stages and the
    four traces.
  summary: After the authors removed unused labeled 4-hydroxybenzoate, radioactivity
    in the prenylated acid declined as label increased in the DMQ6 and Q6 fractions.
    The NCYC 74 mitochondrial preparation also gave a labeled phenol fraction. The
    experiment did not follow isolated phenol into either quinone.
  snapshot_sha256: f3569fdecf25e3f6c9a08f416055dbc251b1c42ee2b896b7fda8ed146cc10a4d
  support: supports
  accessed_at: '2026-12-29T05:20:02.542469Z'
- evidence_id: q6-carbon-method
  kind: primary_source
  reference: PMID:8621692 https://www.biochemistry.ucla.edu/Faculty/CClarke/pdf/2995.pdf
  locator: Figure 2, p. 2997, compared with Figure 3 and Results, p. 2998.
  summary: The first separation compares two labels in C97. The mass spectra follow
    another separation of NM101 and complemented JM43. Fraction 8 of C97 was not the
    sample used for the fraction 14 spectrum.
  snapshot_sha256: 99d6a25aadc59e45d64bb992fc49442a717d3bb4735b369654cfad749d79ba29
  support: context_only
  accessed_at: '2026-12-29T05:20:02.542469Z'
- evidence_id: q6-carbon-abundance
  kind: primary_source
  reference: PMID:8621692 https://www.biochemistry.ucla.edu/Faculty/CClarke/pdf/2995.pdf
  locator: Quantitation on p. 2996 and Figure 4 discussion on p. 2999.
  summary: The estimates of 109 and 159 ng DMQ per g wet weight in NM101 and complemented
    JM43 used a Q6 standard. The mutant peak does not show that DMQ exceeded the amount
    in the complemented strain. The backgrounds also differ.
  snapshot_sha256: 99d6a25aadc59e45d64bb992fc49442a717d3bb4735b369654cfad749d79ba29
  support: context_only
  accessed_at: '2026-12-29T05:20:02.542469Z'
- evidence_id: q6-carbon-balance
  kind: primary_source
  reference: PMID:5166547 https://pmc.ncbi.nlm.nih.gov/articles/PMC1176963/
  locator: Table 5, p. 337, yeast rows, subtraction of published totals.
  summary: The DMQ6 decrease was 174,525 dpm. The ubiquinone increase was 185,800
    dpm. The 11,275 dpm difference and the use of separate batches preclude an exact
    recovery estimate.
  snapshot_sha256: 4ad9b9595f7cb3a060db7b7900437f3062016b4f4867093079a9fde0f9c63e12
  support: context_only
  accessed_at: '2026-12-29T05:20:02.542469Z'
- evidence_id: q6-carbon-scope
  kind: primary_source
  reference: PMID:5166547 https://pmc.ncbi.nlm.nih.gov/articles/PMC1176963/
  locator: Page 337, experiment (c) and Table 5. Page 338, Table 6 and Discussion.
  summary: The separate labeling screen and the pulse and chase used different yeast
    samples. Table 6 concerns Aspergillus flavus with a different side chain. Its
    interpretation cannot establish the yeast phenol sequence.
  snapshot_sha256: 4ad9b9595f7cb3a060db7b7900437f3062016b4f4867093079a9fde0f9c63e12
  support: context_only
  accessed_at: '2026-12-29T05:20:02.542469Z'
- evidence_id: q6-carbon-retention
  kind: primary_source
  reference: PMID:7625838 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A7625838+AND+SRC%3AMED&format=json&resultType=core
  locator: Indexed abstract, paragraph describing stabilization and comparison with
    synthetic standards.
  summary: The preparations included a methyl ester and a derivative methylated on
    the phenolic oxygen. These workup products must be distinguished from the additional
    ring substituent on the methoxylated precursor proposed for C1 processing.
  snapshot_sha256: 534a70ccc1ee5cfa477461c762f078c4755abe374df02d9e19559f0758da2647
  support: context_only
  accessed_at: '2026-12-29T05:20:02.542469Z'
- evidence_id: q6-redox-mn
  kind: database
  reference: CHEBI:29035 https://www.ebi.ac.uk/chebi/CHEBI:29035
  locator: '#/selected_rows/CHEBI:29035, definition, formula and charge'
  summary: This entry is the divalent manganese ion, the species specified for the
    yeast exposure. The elemental measurements do not distinguish oxidation states.
  snapshot_sha256: 4abe783f920ac71b24bcf98a430a0b671d6096bb96c88f26f399b948ba50eba6
  support: supports
  accessed_at: '2026-12-29T14:57:47.988884Z'
- evidence_id: q6-redox-cat
  kind: database
  reference: UniProtKB:P41735 https://rest.uniprot.org/uniprotkb/P41735.json
  locator: '#/genes/0, #/uniProtKBCrossReferences/24 and #/sequence/value, residues
    20, 28, 32, 111 and 114'
  summary: The S288C CAT5 gene, also called COQ7, maps to SGD S000005651. The 233-residue
    protein has Ser20, Ser28, Thr32, Val111 and Ser114. This checks the reference
    positions only.
  snapshot_sha256: 82f684ecf89fb65ff4c03751163cc2bb31e65fa502e5e689b987cddc96385147
  support: supports
  accessed_at: '2026-12-29T14:57:47.988884Z'
- evidence_id: q6-redox-coq9
  kind: database
  reference: UniProtKB:Q05779 https://www.uniprot.org/uniprotkb/Q05779/entry
  locator: '#/genes/0, #/organism/taxonId and #/uniProtKBCrossReferences/20'
  summary: The yeast COQ9 gene at YLR201C maps to SGD S000004191 in the S288C record
    for Q05779.
  snapshot_sha256: 3317688d98427d2f796e270d46573a413cc697a61db6172dccdacbe57bfe9dfe
  support: supports
  accessed_at: '2026-12-29T14:57:47.988884Z'
- evidence_id: q6-redox-dm
  kind: database
  reference: CHEBI:28711 https://www.ebi.ac.uk/chebi/CHEBI:28711
  locator: '#/selected_rows/CHEBI:28711, label, formula and charge'
  summary: The six-unit quinone has formula C38H56O3 and charge zero. The corresponding
    quinol has two additional hydrogens.
  snapshot_sha256: 4abe783f920ac71b24bcf98a430a0b671d6096bb96c88f26f399b948ba50eba6
  support: supports
  accessed_at: '2026-12-29T14:57:47.988884Z'
- evidence_id: q6-redox-q6
  kind: database
  reference: CHEBI:52971 https://www.ebi.ac.uk/chebi/CHEBI:52971
  locator: '#/selected_rows/CHEBI:52971, label, formula and charge'
  summary: Ubiquinone-6 is the neutral quinone with formula C39H58O4. The corresponding
    reduced form is ubiquinol-6.
  snapshot_sha256: 4abe783f920ac71b24bcf98a430a0b671d6096bb96c88f26f399b948ba50eba6
  support: supports
  accessed_at: '2026-12-29T14:57:47.988884Z'
- evidence_id: q6-redox-series
  kind: primary_source
  reference: PMID:36229432 https://pubmed.ncbi.nlm.nih.gov/36229432/
  locator: pp. 2 and 4, Figure 2d–i and Results on Pmr1 variants. Page 8, Yeast strains
    and genetics.
  summary: The strains derive from BY4741. Loss of Pmr1 or the Q783A substitution
    affecting manganese transport lowered Q6 and increased DMQ6. The D53A comparison
    did not reproduce the large changes. Added manganese also lowered Q6 and increased
    DMQ6 in wild type.
  snapshot_sha256: 1258ce5d77b13d23144b02ef9616a7883206f8768ef0a1bfd256cc30e357fa2a
  support: supports
  accessed_at: '2026-12-29T14:57:47.988884Z'
- evidence_id: q6-redox-assay
  kind: primary_source
  reference: PMID:36229432 https://pubmed.ncbi.nlm.nih.gov/36229432/
  locator: p. 10, Determination of quinone content, yeast paragraph and reference
    71. Figures 2d–i and 3e–h.
  summary: The authors analyzed extracted whole-cell lipids by HPLC with electrochemical
    detection, citing the method of Ozeir et al. The chromatograms identify Q6 and
    DMQ6. The reported pool sizes cannot distinguish synthesis from turnover.
  snapshot_sha256: 1258ce5d77b13d23144b02ef9616a7883206f8768ef0a1bfd256cc30e357fa2a
  support: supports
  accessed_at: '2026-12-29T14:57:47.988884Z'
- evidence_id: q6-redox-oxidation
  kind: primary_source
  reference: PMID:26260787 https://europepmc.org/article/MED/26260787
  locator: p. 24142, right column, lipid extraction and reversed-phase HPLC, immediately
    before the electrochemical detection settings.
  summary: A guard cell oxidized hydroquinones before chromatographic separation.
    This procedure combines signals from material already oxidized and material oxidized
    during analysis. It cannot establish the redox state transferred between enzymes.
  snapshot_sha256: a56ef1b03c84448b49fe4986c026668618903eca4b328c4b7cdc28ba137e7359
  support: context_only
  accessed_at: '2026-12-29T14:57:47.988884Z'
- evidence_id: q6-redox-genetic
  kind: primary_source
  reference: DOI:10.1038/s41467-022-33641-x https://pmc-oa-opendata.s3.amazonaws.com/PMC9563070.1/41467_2022_33641_MOESM6_ESM.zip
  locator: Fig2_source_data.xlsx, sheets E and F, group and fold columns. Means within
    each group, four values each.
  summary: With each wild-type mean set to one, Q6 and DMQ6 averaged 0.91 and 1.28
    for D53A, 0.17 and 3.37 for Q783A, and 0.14 and 3.64 for the pmr1 deletion. The
    panels normalize each lipid separately.
  snapshot_sha256: 916fd22fe902a4bfd4a60ebfd7932989cd5fb231e1a8549f6d1520576753bfb2
  support: supports
  accessed_at: '2026-12-29T14:57:47.988884Z'
- evidence_id: q6-redox-dose
  kind: primary_source
  reference: DOI:10.1038/s41467-022-33641-x https://pmc-oa-opendata.s3.amazonaws.com/PMC9563070.1/41467_2022_33641_MOESM6_ESM.zip
  locator: Fig2_source_data.xlsx, sheets H and I, group and fold columns. Four values
    per group in each sheet.
  summary: At 5 and 10 mM added manganese, Q6 averaged 0.57 and 0.11 relative to the
    untreated mean. DMQ6 averaged 5.97 and 3.89 relative to its own control. The larger
    DMQ6 increase occurred at the lower concentration.
  snapshot_sha256: 916fd22fe902a4bfd4a60ebfd7932989cd5fb231e1a8549f6d1520576753bfb2
  support: supports
  accessed_at: '2026-12-29T14:57:47.988884Z'
- evidence_id: q6-redox-rescue
  kind: primary_source
  reference: PMID:36229432 https://pubmed.ncbi.nlm.nih.gov/36229432/
  locator: pp. 4–5, Figures 2a–b and 3c, e–h, including the vector controls.
  summary: Separate expression of COQ7 restored respiratory growth in the pmr1 deletion.
    IAH1 from the same library fragment did not. Extra Coq7 raised Q6 in the deletion
    and in manganese-treated wild type. Mitochondrial manganese remained elevated
    in the deletion.
  snapshot_sha256: 1258ce5d77b13d23144b02ef9616a7883206f8768ef0a1bfd256cc30e357fa2a
  support: supports
  accessed_at: '2026-12-29T14:57:47.988884Z'
- evidence_id: q6-redox-pools
  kind: primary_source
  reference: DOI:10.1038/s41467-022-33641-x https://pmc-oa-opendata.s3.amazonaws.com/PMC9563070.1/41467_2022_33641_MOESM6_ESM.zip
  locator: Fig3_source_data.xlsx, sheets F and H, four observations per group. Sheet
    C, Mn rows for pmr1 EMPTY and pmr1 COQ7.
  summary: In the deletion, Q6 means were 0.052 with vector and 2.96 with extra Coq7.
    In manganese-treated wild type they were 0.61 and 2.72. Each panel uses its own
    untreated wild-type vector mean. The deletion retained about seven times the control
    mitochondrial manganese with either plasmid.
  snapshot_sha256: 916fd22fe902a4bfd4a60ebfd7932989cd5fb231e1a8549f6d1520576753bfb2
  support: supports
  accessed_at: '2026-12-29T14:57:47.988884Z'
- evidence_id: q6-redox-assembly
  kind: primary_source
  reference: PMID:36229432 https://pubmed.ncbi.nlm.nih.gov/36229432/
  locator: p. 4, Results on Coq7 stability and p. 7, Figure 5a–d. Compare the mitochondrial
    blots with and without additional Coq7.
  summary: In the pmr1 deletion the Coq6, Coq7 and Coq9 signals declined, while Coq5
    remained detectable near the control level. Extra Coq7 restored the Coq6 and Coq9
    signals. The bands report abundance and cannot establish direct protein binding.
  snapshot_sha256: 1258ce5d77b13d23144b02ef9616a7883206f8768ef0a1bfd256cc30e357fa2a
  support: supports
  accessed_at: '2026-12-29T14:57:47.988884Z'
- evidence_id: q6-redox-blot
  kind: primary_source
  reference: DOI:10.1038/s41467-022-33641-x https://pmc-oa-opendata.s3.amazonaws.com/PMC9563070.1/41467_2022_33641_MOESM6_ESM.zip
  locator: Fig5_source_data.xlsx, sheet B, three values per protein and background.
    Compare the detection annotation in Figure 5b.
  summary: The deletion means relative to wild type were 1.08 for Coq5, 0.19 for Coq6
    and 0.15 for Coq9. All three Coq7 entries are zero. The plot marks the signal
    as undetected, so these entries do not establish absence of the protein.
  snapshot_sha256: 916fd22fe902a4bfd4a60ebfd7932989cd5fb231e1a8549f6d1520576753bfb2
  support: supports
  accessed_at: '2026-12-29T14:57:47.988884Z'
- evidence_id: q6-redox-purified
  kind: primary_source
  reference: PMID:36229432 https://pubmed.ncbi.nlm.nih.gov/36229432/
  locator: pp. 5 and 7, Figure 5h–j and legend. Page 11, Coq7 activity measurements.
  summary: The authors purified FLAG-tagged Coq7 from yeast coexpressing Coq9. They
    monitored NADH oxidation with 2-methoxy-5-methyl-1,4-benzoquinone. The soluble
    substrate lacks a hexaprenyl chain. The assay did not identify a hydroxylated
    six-unit product.
  snapshot_sha256: 1258ce5d77b13d23144b02ef9616a7883206f8768ef0a1bfd256cc30e357fa2a
  support: supports
  accessed_at: '2026-12-29T14:57:47.988884Z'
- evidence_id: q6-redox-metal
  kind: primary_source
  reference: DOI:10.1038/s41467-022-33641-x https://pmc-oa-opendata.s3.amazonaws.com/PMC9563070.1/41467_2022_33641_MOESM6_ESM.zip
  locator: Fig5_source_data.xlsx, sheets I and J. Nine Mn/Fe ratios and three relative
    activities per group.
  summary: The mean Mn/Fe ratios were 0.008 in wild type, 0.117 in the deletion and
    0.523 in treated wild type. The corresponding relative NADH oxidation rates averaged
    1.00, 0.55 and 0.32. The worksheets do not identify which metal occupied each
    site.
  snapshot_sha256: 916fd22fe902a4bfd4a60ebfd7932989cd5fb231e1a8549f6d1520576753bfb2
  support: supports
  accessed_at: '2026-12-29T14:57:47.988884Z'
- evidence_id: q6-redox-doseconflict
  kind: primary_source
  reference: PMID:36229432 https://pubmed.ncbi.nlm.nih.gov/36229432/
  locator: p. 7, Figure 5i–j legend, compared with the deposited Figure 5 workbook,
    sheets I and J.
  summary: The legend specifies 5 mM for both treated groups. Sheet I identifies the
    manganese treatment as 10 mM. Sheet J gives no dose. The treated samples cannot
    support a quantitative relation between metal occupancy and turnover at one concentration.
  snapshot_sha256: 1258ce5d77b13d23144b02ef9616a7883206f8768ef0a1bfd256cc30e357fa2a
  support: context_only
  accessed_at: '2026-12-29T14:57:47.988884Z'
- evidence_id: q6-redox-bypass
  kind: primary_source
  reference: PMID:36229432 https://pubmed.ncbi.nlm.nih.gov/36229432/
  locator: p. 5, Results on bypass of Coq7 function, and p. 7, Figure 5k–l.
  summary: The hydroxylated ring precursor restored respiratory growth of the pmr1
    deletion but failed to rescue the coq7 deletion under the same conditions. The
    authors propose that residual Coq7 supports complex assembly. The comparison did
    not quantify the hydroxylation product.
  snapshot_sha256: 1258ce5d77b13d23144b02ef9616a7883206f8768ef0a1bfd256cc30e357fa2a
  support: supports
  accessed_at: '2026-12-29T14:57:47.988884Z'
- evidence_id: q6-redox-variants
  kind: primary_source
  reference: PMID:26497406 https://pubmed.ncbi.nlm.nih.gov/26497406/
  locator: Indexed abstract, results for V111G/S114A and S114E and the proposed loop
    model. Organism in the MeSH headings.
  summary: The yeast Coq7 variants V111G/S114A and S114E accumulated DMQ6 and had
    less Q6. The authors report a respiratory defect at the nonpermissive temperature.
    A glutamate substitution does not demonstrate phosphorylation at Ser114.
  snapshot_sha256: 78f7e0db2ba33df8cef0668a3d0bbea982ee51c7518f7968d9545f31d7b52890
  support: supports
  accessed_at: '2026-12-29T14:57:47.988884Z'
- evidence_id: q6-redox-sites
  kind: primary_source
  reference: PMID:21812761 https://pubmed.ncbi.nlm.nih.gov/21812761/
  locator: Indexed abstract, recombinant kinase assays, the alanine substitutions
    and the isolated mitochondrial comparison.
  summary: The candidate sites are Ser20, Ser28 and Thr32. The triple alanine replacement
    abolished detectable phosphorylation of recombinant Coq7 in the reported assay.
    This result does not by itself assign each site or identify an endogenous kinase.
  snapshot_sha256: 80bbb876db42ebd14db9de20263ebe9ee813943ea0d7becae9db34eb119a5279
  support: context_only
  accessed_at: '2026-12-29T14:57:47.988884Z'
- evidence_id: q6-redox-cycle
  kind: primary_source
  reference: PMID:21812761 https://pubmed.ncbi.nlm.nih.gov/21812761/
  locator: Indexed abstract, final statements on metabolic state, Q6 abundance and
    the DMQ6 to Q6 ratio.
  summary: Coq7 phosphorylation declined with induction of respiratory metabolism.
    The alanine substitutions increased Q6 and the negatively charged replacements
    decreased it. The ratio of DMQ6 to Q6 changed as well. These comparisons do not
    measure purified enzyme turnover.
  snapshot_sha256: 80bbb876db42ebd14db9de20263ebe9ee813943ea0d7becae9db34eb119a5279
  support: supports
  accessed_at: '2026-12-29T14:57:47.988884Z'
- evidence_id: q6-redox-historical
  kind: primary_source
  reference: PMID:15078893 https://pubmed.ncbi.nlm.nih.gov/15078893/
  locator: Indexed abstract, list of the three COQ7 variants and summary of the respiration
    comparisons.
  summary: The older study names E233K, L237Stop and P175Stop and describes yeast
    with DMQ6 but no Q6. The abstract alone does not assign an individual lipid measurement
    to each allele. Its residue numbers cannot be applied directly to the 233-residue
    S288C entry.
  snapshot_sha256: 4efca11ad47acc791733d4fb98267778d1f0e92af5f8b18f4b99f902479df0fc
  support: context_only
  accessed_at: '2026-12-29T14:57:47.988884Z'
- evidence_id: q6-redox-channeling
  kind: primary_source
  reference: PMID:42373663 https://doi.org/10.1038/s41467-026-74806-2
  locator: Figure 1b–d, Methods on reagents and protein expression, Discussion point
    iii and reference 56.
  summary: The study uses ancestral tetrapod proteins and soluble monoprenyl compounds.
    The scheme assigns C1 decarboxylation to COQ4 and hydroxylation to COQ6. The yeast
    comparison cites earlier Coq8 work. This model cannot establish release of a six-unit
    phenol in yeast.
  snapshot_sha256: 643dce976bfdf170f4654930f36e07b5b7d2da420849ec0fc8038f451b4744bc
  support: context_only
  accessed_at: '2026-12-29T14:57:47.988884Z'
- evidence_id: coq8-hydrolysis
  kind: database
  reference: RHEA:13066 https://www.rhea-db.org/rhea/13066
  locator: Rhea 142 RDF, 13065 directionalReaction 13066. Check 13066 equation, substrates,
    products and the two contains1 lists on 13065_L and 13065_R.
  summary: The forward reaction consumes one ATP and one water and yields one ADP,
    one phosphate and one hydron. The sum of charges is −4 on each side. The equation
    does not specify the enzyme.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T19:30:02.240419Z'
- evidence_id: coq8-left
  kind: database
  reference: RHEA:13066 https://www.rhea-db.org/rhea/13066
  locator: 13065_L, Participant_13065_compound_6372 and Participant_13065_compound_1283,
    compound and accession.
  summary: Compound_6372 is ATP(4-) (CHEBI:30616). Compound_1283 is water (CHEBI:15377).
    Both occur on the substrate side of 13066.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T19:30:02.240419Z'
- evidence_id: coq8-right
  kind: database
  reference: RHEA:13066 https://www.rhea-db.org/rhea/13066
  locator: 13065_R, participants for compounds 2710, 5518 and 3249, accession, formula
    and charge.
  summary: The products are ADP(3-) (CHEBI:456216), hydrogenphosphate (CHEBI:43474)
    and a hydron (CHEBI:15378). The phosphate entry has formula HO4P and charge −2.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T19:30:02.240419Z'
- evidence_id: coq8-pi
  kind: database
  reference: CHEBI:43474 https://www.ebi.ac.uk/chebi/searchId.do?chebiId=CHEBI:43474
  locator: ChEBI 255, CHEBI:43474, rdfs:label, chemrof:charge, chemrof:generalized_empirical_formula
    and conjugate base relation.
  summary: Hydrogenphosphate has charge −2 and formula HO4P. It is the conjugate base
    of CHEBI:18367. The reaction uses this specific ionic form for the inorganic phosphate
    pool.
  snapshot_sha256: 05998f16b1178ee1a4bb774893ae8ee5f704a929c194bc4f5851855ed6475312
  support: supports
  accessed_at: '2026-12-29T19:30:02.240419Z'
- evidence_id: coq8-cl
  kind: database
  reference: CHEBI:62237 https://www.ebi.ac.uk/chebi/searchId.do?chebiId=CHEBI:62237
  locator: ChEBI 255, CHEBI:62237, rdfs:label, rdfs:subClassOf, chemrof:charge and
    chemrof:generalized_empirical_formula.
  summary: The dianion has the general formula C13H16O17P2R4 and parent CHEBI:76529.
    It preserves a cardiolipin class without specifying the four acyl chains.
  snapshot_sha256: 33fc7a74332700814c6284354539903484f029d7d02fa17085f725d68ee0c1dc
  support: supports
  accessed_at: '2026-12-29T19:30:02.240419Z'
- evidence_id: coq8-sequence
  kind: database
  reference: UniProtKB:P27697 https://rest.uniprot.org/uniprotkb/search?query=%28organism_id%3A559292%29+AND+%28reviewed%3Atrue%29+AND+%28gene_exact%3AYGL119W%29&format=json
  locator: UniProtKB 2026_04, P27697, results[0], genes, organism, sequence and entryAudit.
    Sequence version 1, positions numbered from the initial methionine.
  summary: The S288C COQ8 reference sequence has 501 residues. It contains Lys134
    and Gln137 in the KxGQ motif, Ala197, Val202, Met303 and Asp365. These positions
    use precursor numbering.
  snapshot_sha256: 6db1f42338737c45a1565a0646c0fcbee119b7e663244be61048ae4ec7aaf2fa
  support: supports
  accessed_at: '2026-12-29T19:30:02.240419Z'
- evidence_id: coq8-cleavage
  kind: primary_source
  reference: PMID:27499294 https://pubmed.ncbi.nlm.nih.gov/27499294/
  locator: PMC5012427, Results on the mature yeast protein preceding Figure 3F and
    Methods, In Vitro Kinase and ATPase Assays.
  summary: The authors expressed the yeast protein lacking residues 1–41 in E. coli.
    They removed the His-MBP tag by TEV cleavage and subtractive purification. The
    ATPase assay used Coq8NΔ41 and measured phosphate formation over a range of ATP
    concentrations.
  snapshot_sha256: e424a1983c9fbc767502cccf2825ffcfbb93720f7b51eb46cb572f18f0704360
  support: supports
  accessed_at: '2026-12-29T19:30:02.240419Z'
- evidence_id: coq8-pi-panel
  kind: primary_source
  reference: DOI:10.1016/j.molcel.2016.06.030 https://ars.els-cdn.com/content/image/1-s2.0-S109727651630288X-gr4.jpg
  locator: Figure 4A, left and right plots for Coq8NΔ41. Compare PMID:27499294, Figure
    4A legend and Results on the KxGQ motif.
  summary: The plot of phosphate production gives higher turnover for A197G than for
    the wild-type construct. K134H and A197G,K134H gave lower values than wild type,
    near the D365N comparison. The plotted endpoints are turnover and catalytic efficiency.
  snapshot_sha256: dbeb6773de456ca1419d606e7348c8abd58439796b127ddced182da84f99f352
  support: supports
  accessed_at: '2026-12-29T19:30:02.240419Z'
- evidence_id: coq8-abundance
  kind: primary_source
  reference: DOI:10.1016/j.molcel.2016.06.030 https://ars.els-cdn.com/content/image/1-s2.0-S109727651630288X-gr4.jpg
  locator: Figure 4B, yeast LC-MS/MS comparison, Coq4p group and dagger legend. Compare
    the separate in vitro assay in panel A.
  summary: Only wild-type COQ8 complementation gave a detected Coq4 signal in this
    comparison. The plot marks the empty, D365N, K134H and A197G comparisons as undetected.
    It reports protein abundance, without measuring decarboxylation.
  snapshot_sha256: dbeb6773de456ca1419d606e7348c8abd58439796b127ddced182da84f99f352
  support: supports
  accessed_at: '2026-12-29T19:30:02.240419Z'
- evidence_id: coq8-foreign
  kind: primary_source
  reference: DOI:10.1016/j.molcel.2016.06.030 https://ars.els-cdn.com/content/image/1-s2.0-S109727651630288X-gr4.jpg
  locator: Figure 4D–E, MBP-Coq8NΔ41 co-purifying lipids. Compare PMID:27499294, Results
    on E. coli lipids and Figure 4 legend.
  summary: Octaprenylhydroxybenzoate and octaprenylphenol co-purified with recombinant
    yeast Coq8 in bacterial preparations. The co-purifying phenol and acid carry eight
    prenyl units. The experiment does not trace a six-unit acid into a yeast phenol.
  snapshot_sha256: dbeb6773de456ca1419d606e7348c8abd58439796b127ddced182da84f99f352
  support: supports
  accessed_at: '2026-12-29T19:30:02.240419Z'
- evidence_id: coq8-alternative
  kind: primary_source
  reference: PMID:27499294 https://pubmed.ncbi.nlm.nih.gov/27499294/
  locator: PMC5012427, text with Figures 3F–K and 4A–B, especially the discussion
    of A197G and possible phosphate acceptors.
  summary: The authors distinguish cis autophosphorylation from ATP hydrolysis. K134H
    enhances the former and reduces the latter. A197G enhances isolated ATPase activity
    despite poorer function in yeast. A physiological acceptor other than water remains
    possible.
  snapshot_sha256: e424a1983c9fbc767502cccf2825ffcfbb93720f7b51eb46cb572f18f0704360
  support: supports
  accessed_at: '2026-12-29T19:30:02.240419Z'
- evidence_id: coq8-membrane
  kind: primary_source
  reference: PMID:29198567 https://pubmed.ncbi.nlm.nih.gov/29198567/
  locator: PMC5819996, Results on mature COQ8, Figure 3B–C, yeast Coq8pNΔ41 groups.
    Compare Figure 3 legend and ADP-Glo method.
  summary: The recombinant yeast construct starts at residue 42 and retains the membrane
    segment. It associated with PC/PE/CL liposomes. With these vesicles the wild-type
    protein gave more ADP than without vesicles. D365N stayed near background.
  snapshot_sha256: 51119ec022c75286891552c45f988b47e50a06feb0bacd20ca81c237801671d8
  support: supports
  accessed_at: '2026-12-29T19:30:02.240419Z'
- evidence_id: coq8-adp
  kind: primary_source
  reference: PMID:29198567 https://pubmed.ncbi.nlm.nih.gov/29198567/
  locator: PMC5819996, ADP-Glo method and Figures 3C, 4A and 6D. Compare the separate
    Cytophos method.
  summary: The luminescence assay used an ADP/ATP standard curve and included magnesium.
    It reports ADP formation. The authors used a separate colorimetric assay calibrated
    with free phosphate to test hydrolysis.
  snapshot_sha256: 51119ec022c75286891552c45f988b47e50a06feb0bacd20ca81c237801671d8
  support: supports
  accessed_at: '2026-12-29T19:30:02.240419Z'
- evidence_id: coq8-phosphate
  kind: primary_source
  reference: PMID:29198567 https://pubmed.ncbi.nlm.nih.gov/29198567/
  locator: PMC5819996, Figure 2E, yeast Coq8pNΔ41 group, legend and Cytophos ATPase
    assay. Compare the human construct in Figure 2B.
  summary: The yeast group shows increased phosphate release with 2-alkylphenols plus
    detergent for wild type and A197G. D365N remained near background. The assay tested
    analogs and did not identify a physiological yeast ligand.
  snapshot_sha256: 51119ec022c75286891552c45f988b47e50a06feb0bacd20ca81c237801671d8
  support: supports
  accessed_at: '2026-12-29T19:30:02.240419Z'
- evidence_id: coq8-mixtures
  kind: primary_source
  reference: PMID:29198567 https://pubmed.ncbi.nlm.nih.gov/29198567/
  locator: PMC5819996, Liposomes method and Results for Figure 4A–B. PC is phosphatidylcholine,
    PE is phosphatidylethanolamine and CL is cardiolipin.
  summary: The PC/CL and PC/PE/CL vesicles each contained 10 mol% cardiolipin. The
    panel also compared PC alone and PC mixtures with other lipids. The formulations
    included a fluorescent marker lipid.
  snapshot_sha256: 51119ec022c75286891552c45f988b47e50a06feb0bacd20ca81c237801671d8
  support: supports
  accessed_at: '2026-12-29T19:30:02.240419Z'
- evidence_id: coq8-activation
  kind: primary_source
  reference: DOI:10.1016/j.chembiol.2017.11.001 https://ars.els-cdn.com/content/image/1-s2.0-S2451945617303963-gr4.jpg
  locator: Figure 4A, Coq8pNΔ41 groups at left, PC, PC/PE, PC/CL and PC/PE/CL bars.
    Compare PMID:29198567, ADP-Glo method.
  summary: Both cardiolipin mixtures increased ATP conversion to ADP by wild-type
    yeast Coq8 compared with PC or PC/PE. A197G also responded, whereas D365N showed
    little conversion. The groups at right concern human COQ8A.
  snapshot_sha256: 1ccdb83aef8e236980ae8418cd95dee147351a85b5fd63e063a1484a29fbf3ca
  support: supports
  accessed_at: '2026-12-29T19:30:02.240419Z'
- evidence_id: coq8-binding
  kind: primary_source
  reference: DOI:10.1016/j.chembiol.2017.11.001 https://ars.els-cdn.com/content/image/1-s2.0-S2451945617303963-gr4.jpg
  locator: Figure 4A and B, wild-type yeast Coq8pNΔ41. Compare the PC/CDP-DAG and
    PC/CL bars across the two panels.
  summary: The PC/CDP-diacylglycerol vesicles showed substantial protein association
    but considerably less ATP conversion than PC/cardiolipin vesicles. The flotation
    signal alone does not establish activation.
  snapshot_sha256: 1ccdb83aef8e236980ae8418cd95dee147351a85b5fd63e063a1484a29fbf3ca
  support: supports
  accessed_at: '2026-12-29T19:30:02.240419Z'
- evidence_id: coq8-selective
  kind: primary_source
  reference: PMID:29198567 https://pubmed.ncbi.nlm.nih.gov/29198567/
  locator: PMC5819996, Figure 6B–D, Results on Coq8p-AS and assay legend. Compare
    the PC/CL groups and the no-protein control.
  summary: With PC/CL vesicles, CMK reduced ADP formation by Coq8pNΔ41 V202C,M303C
    to near background. The wild-type construct retained activity. The authors report
    covalent modification of Cys202 in the sensitive variant.
  snapshot_sha256: 51119ec022c75286891552c45f988b47e50a06feb0bacd20ca81c237801671d8
  support: supports
  accessed_at: '2026-12-29T19:30:02.240419Z'
- evidence_id: coq8-tracer
  kind: primary_source
  reference: PMID:29198567 https://pubmed.ncbi.nlm.nih.gov/29198567/
  locator: PMC5819996, Figure 6E–G, panels F and G at 2, 4 and 6 hours. Compare Experimental
    Model and Subject Details and the Results on Coq8p-AS.
  summary: In BY4742 derivatives expressing the sensitive allele, CMK suppressed labeled
    Q6 and increased labeled PPHB6 at each sampled time relative to the untreated
    comparison. Wild-type complementation retained labeled Q6 with CMK. The six labeled
    carbons are in the aromatic ring.
  snapshot_sha256: 51119ec022c75286891552c45f988b47e50a06feb0bacd20ca81c237801671d8
  support: supports
  accessed_at: '2026-12-29T19:30:02.240419Z'
- evidence_id: coq8-alleles
  kind: primary_source
  reference: PMID:29198567 https://pubmed.ncbi.nlm.nih.gov/29198567/
  locator: PMC5819996, Figure 2C–E, W303 complementation and the separate yeast Coq8pNΔ41
    phosphate assay.
  summary: A197G yielded less cellular Q6 than wild type despite the strong phosphate
    signal in the assay with analogs. K134H and the A197G,K134H combination gave no
    visible Q6 bar. The comparisons do not establish the identity of the endogenous
    phosphate acceptor.
  snapshot_sha256: 51119ec022c75286891552c45f988b47e50a06feb0bacd20ca81c237801671d8
  support: supports
  accessed_at: '2026-12-29T19:30:02.240419Z'
- evidence_id: coq8-r2
  kind: primary_source
  reference: PMID:29198567 https://ars.els-cdn.com/content/image/1-s2.0-S2451945617303963-gr2.jpg
  locator: Figure 2A–E, W303 yeast complementation in C and D and yeast phosphate
    measurements in E.
  summary: Panels A and B concern human protein. The yeast A197G variant yielded less
    cellular Q6 despite a strong phosphate signal with the analogs in the separate
    assay.
  snapshot_sha256: 9277ed4e7e26bdda61083136621155bf7479406499579ce0638dbcd42f04d922
  support: context_only
  accessed_at: '2026-12-29T19:30:02.240419Z'
- evidence_id: coq8-r3
  kind: primary_source
  reference: PMID:29198567 https://ars.els-cdn.com/content/image/1-s2.0-S2451945617303963-gr3.jpg
  locator: Figure 3B–C, yeast and human protein groups in flotation and ADP assays.
  summary: The vesicles containing phosphatidylcholine, phosphatidylethanolamine and
    cardiolipin enriched yeast Coq8 lacking residues 1–41 in the top fraction and
    increased ADP production by the wild type. D365N showed little activity. Human
    constructs have different truncations.
  snapshot_sha256: d7a79c060cff2d92318204c9d8e035c32c9514ea355297d6a1a5c8543f32ca3c
  support: context_only
  accessed_at: '2026-12-29T19:30:02.240419Z'
- evidence_id: coq8-r6
  kind: primary_source
  reference: PMID:29198567 https://ars.els-cdn.com/content/image/1-s2.0-S2451945617303963-gr6.jpg
  locator: Figure 6D and E–G, vesicle assays and ring tracing at 2, 4 and 6 hours.
  summary: The inhibitor spared wild-type ADP production and reduced that of V202C,M303C
    to near background. In the sensitive yeast strain, labeled PPHB6 increased and
    labeled Q6 remained low with inhibitor relative to the untreated culture at all
    three times. These measurements span several steps.
  snapshot_sha256: 7bdde419fb47ccde490031583eb51af742f5ab941fcb60e4ef6bfcc292da6820
  support: context_only
  accessed_at: '2026-12-29T19:30:02.240419Z'
- evidence_id: coq8-r-xml
  kind: primary_source
  reference: PMID:29198567 https://pmc-oa-opendata.s3.amazonaws.com/PMC5819996.1/PMC5819996.1.xml
  locator: PMC5819996.1, Figures 4G–H and 6, ADP assay and tracer methods.
  summary: The growth comparison on glucose and glycerol in 4H uses yeast R120A,K124A,K127A.
    The flotation comparison in 4G uses human R262A,R265A,K269A. The paper distinguishes
    the vesicle assay from the whole-cell experiment with ring-labeled precursor.
  snapshot_sha256: 03cb5f5cd287113b4fae327dbcbd6e6cef6e1e2ef50aa2be084cf9656bf8b20c
  support: context_only
  accessed_at: '2026-12-29T19:30:02.240419Z'
- evidence_id: coq8-s3
  kind: primary_source
  reference: PMID:27499294 https://ars.els-cdn.com/content/image/1-s2.0-S109727651630288X-gr3.jpg
  locator: Figure 3F–K, protein labeling comparisons with Figure 4A.
  summary: The labeling experiments support cis autophosphorylation. The A197G,K134H
    protein showed strong labeling despite low release of inorganic phosphate in the
    separate assay.
  snapshot_sha256: a9d5ef902823047f54dce620362a3744a33e495bf81e5f3ddd940cfa893619d7
  support: context_only
  accessed_at: '2026-12-29T19:30:02.240419Z'
- evidence_id: coq8-s-xml
  kind: primary_source
  reference: PMID:27499294 https://pmc-oa-opendata.s3.amazonaws.com/PMC5012427.1/PMC5012427.1.xml
  locator: PMC5012427.1, In Vitro Kinase and ATPase Assays and Figure 4D–E.
  summary: The authors removed the purification tag for the ATPase assay. The co-purifying
    octaprenyl lipids were recovered with an MBP fusion expressed in E. coli. The
    bacterial lipids do not identify a yeast C1 intermediate.
  snapshot_sha256: ce46df37b47ac06e46878dd487c43950c4998ee66a5bf4d7522b2af4a4fe4abe
  support: context_only
  accessed_at: '2026-12-29T19:30:02.240419Z'
- evidence_id: coq-domain-strain
  kind: primary_source
  reference: PMID:30674579 https://pmc.ncbi.nlm.nih.gov/articles/PMC6446851/
  locator: PMC6446851, Methods s11, paragraphs 1–2, W303, cassettes, TRP1 and pRS424.
  summary: The yeast strains derive from W303. The authors tagged proteins at their
    C termini with yEGFP, integrated COQ6 constructs at TRP1 and used a multicopy
    pRS424 plasmid carrying COQ8 with its own promoter for the overexpression comparisons.
  snapshot_sha256: 81eeb8c239f9644b328ef82347bf5cdf0d922f4e88cf729173e82dfa78b8dcbe
  support: supports
  accessed_at: '2026-12-30T03:00:20.986798Z'
- evidence_id: coq-domain-reporter
  kind: primary_source
  reference: PMID:30674579 https://pmc.ncbi.nlm.nih.gov/articles/PMC6446851/
  locator: PMC6446851, Figures 3A, 4A and 4D, legends and channels. Methods s21.
  summary: The assay scored mitochondrial domains of Coq9-yEGFP expressed from its
    endogenous locus. The red marker identified mitochondria. Percentages indicate
    cells with domains, reported as means with SEM from three experiments with more
    than 70 cells.
  snapshot_sha256: 81eeb8c239f9644b328ef82347bf5cdf0d922f4e88cf729173e82dfa78b8dcbe
  support: supports
  accessed_at: '2026-12-30T03:00:20.986798Z'
- evidence_id: coq-domain-deletions
  kind: primary_source
  reference: PMID:30674579 https://pmc.ncbi.nlm.nih.gov/articles/PMC6446851/
  locator: PMC6446851, Figure 3A–C, WT, Δcoq6 and Δcoq8 columns and Results s06.
  summary: The percentage of cells with Coq9-yEGFP domains was 77.3 in wild type,
    0.7 in the coq6 deletion and 0.6 in the coq8 deletion. The authors reported similar
    reporter expression in these strains despite the change in distribution.
  snapshot_sha256: 81eeb8c239f9644b328ef82347bf5cdf0d922f4e88cf729173e82dfa78b8dcbe
  support: supports
  accessed_at: '2026-12-30T03:00:20.986798Z'
- evidence_id: coq-domain-stability
  kind: primary_source
  reference: PMID:30674579 https://pmc.ncbi.nlm.nih.gov/articles/PMC6446851/
  locator: PMC6446851, Figure 3A–C, Δcoq4 image, Δ4 lanes and bars. Figure 5A, Δcoq4
    column in both rows.
  summary: In cells lacking Coq4 the Coq9-yEGFP signal fell in the blot normalized
    to G6PDH and in the fluorescence assay. Domain frequency is marked ND in the deletion
    series and with either pRS424 or pRS424:COQ8. The figures give no percentage for
    these cells.
  snapshot_sha256: 81eeb8c239f9644b328ef82347bf5cdf0d922f4e88cf729173e82dfa78b8dcbe
  support: supports
  accessed_at: '2026-12-30T03:00:20.986798Z'
- evidence_id: coq-domain-bypass
  kind: primary_source
  reference: PMID:30674579 https://pmc.ncbi.nlm.nih.gov/articles/PMC6446851/
  locator: PMC6446851, Figure 4A, percentages beneath the three pairs of images. Results
    s07, paragraph 2.
  summary: Without and with vanillic acid, Coq9 domains occurred in 6.9% and 68.0%
    of cells expressing Coq6 G386A N388D. The corresponding values were 0.6% and 1.0%
    for empty vector and 92.3% and 94.5% for wild-type Coq6 in the coq6 deletion background.
  snapshot_sha256: 81eeb8c239f9644b328ef82347bf5cdf0d922f4e88cf729173e82dfa78b8dcbe
  support: supports
  accessed_at: '2026-12-30T03:00:20.986798Z'
- evidence_id: coq-domain-amount
  kind: primary_source
  reference: PMID:30674579 https://pmc.ncbi.nlm.nih.gov/articles/PMC6446851/
  locator: PMC6446851, Figure 4B–C, anti-GFP and G6PDH blots and corrected total fluorescence,
    legend and Results s07.
  summary: The reporter remained detectable across the six conditions. The authors
    found no significant change in total Coq9-yEGFP fluorescence with vanillic acid
    within any of the three groups. This comparison distinguishes redistribution from
    an increase in total reporter.
  snapshot_sha256: 81eeb8c239f9644b328ef82347bf5cdf0d922f4e88cf729173e82dfa78b8dcbe
  support: supports
  accessed_at: '2026-12-30T03:00:20.986798Z'
- evidence_id: coq-domain-gel
  kind: primary_source
  reference: DOI:10.1083/jcb.201808044 https://pmc-oa-opendata.s3.amazonaws.com/PMC6446851.1/JCB_201808044_sm.pdf
  locator: Supplement p. S22, Figure S4, both native blots, lanes 1–5. Compare PMID
    30674579, Results s07, paragraph 3.
  summary: In two mitochondrial preparations a Coq9 signal near the lower mass markers
    was more evident with wild-type Coq6 or with the double mutant plus vanillic acid.
    The authors assign a species above 100 kDa. The gel does not establish its composition
    or identify it with a visible domain.
  snapshot_sha256: 0ac09ed205e8730db72b651352fb3e1f2c2f89098acf95d896740b97e8d7887b
  support: supports
  accessed_at: '2026-12-30T03:00:20.986798Z'
- evidence_id: coq-domain-identity
  kind: primary_source
  reference: PMID:30674579 https://pmc.ncbi.nlm.nih.gov/articles/PMC6446851/
  locator: PMC6446851, Figure 4D legend, Results s07, paragraph 4, and Methods s11,
    paragraph 2.
  summary: The figure and Results identify the sensitive Coq8 as V202C M303C on a
    2-µm plasmid in cells lacking COQ8. The plasmid list instead says M202C. The comparison
    is attributed to the reported sensitive allele without assuming that the plasmid
    sequence was verified.
  snapshot_sha256: 81eeb8c239f9644b328ef82347bf5cdf0d922f4e88cf729173e82dfa78b8dcbe
  support: supports
  accessed_at: '2026-12-30T03:00:20.986798Z'
- evidence_id: coq-domain-early
  kind: primary_source
  reference: PMID:30674579 https://pmc.ncbi.nlm.nih.gov/articles/PMC6446851/
  locator: PMC6446851, Figure 4D, left panels at 0.5 h, control and CMK rows.
  summary: At 30 minutes, 34.4% of cells with sensitive Coq8 had Coq9 domains without
    CMK and 9.6% had them with CMK. For wild-type Coq8 the corresponding values were
    46.5% and 46.9%.
  snapshot_sha256: 81eeb8c239f9644b328ef82347bf5cdf0d922f4e88cf729173e82dfa78b8dcbe
  support: supports
  accessed_at: '2026-12-30T03:00:20.986798Z'
- evidence_id: coq-domain-late
  kind: primary_source
  reference: PMID:30674579 https://pmc.ncbi.nlm.nih.gov/articles/PMC6446851/
  locator: PMC6446851, Figure 4D, right panels at 2 h, control and CMK rows.
  summary: At two hours the fraction with Coq9 domains fell from 38.5% without CMK
    to 1.5% with CMK in the sensitive strain. Wild-type Coq8 gave 49.9% and 49.8%.
    Both empty-vector groups were at 0.4%.
  snapshot_sha256: 81eeb8c239f9644b328ef82347bf5cdf0d922f4e88cf729173e82dfa78b8dcbe
  support: supports
  accessed_at: '2026-12-30T03:00:20.986798Z'
- evidence_id: coq-domain-pool
  kind: primary_source
  reference: DOI:10.1083/jcb.201808044 https://pmc-oa-opendata.s3.amazonaws.com/PMC6446851.1/JCB_201808044_sm.pdf
  locator: Supplement p. S21, Figure S3E–G, sensitive Coq8, paired CMK comparisons
    at 0.5 and 2 h.
  summary: The normalized CoQ signal stayed near the control at 30 minutes and declined
    by two hours. PPHB6 was above control at two hours. The bars summarize two experiments
    on relative lipid abundance. These measurements do not track incorporation of
    a labeled precursor.
  snapshot_sha256: 0ac09ed205e8730db72b651352fb3e1f2c2f89098acf95d896740b97e8d7887b
  support: supports
  accessed_at: '2026-12-30T03:00:20.986798Z'
- evidence_id: coq-domain-rescue
  kind: primary_source
  reference: PMID:30674579 https://pmc.ncbi.nlm.nih.gov/articles/PMC6446851/
  locator: PMC6446851, Figure 5A, Coq9-yEGFP, pRS424 versus pRS424:COQ8.
  summary: Additional COQ8 raised the percentage of cells with Coq9 domains from zero
    to 69.0, 81.2 and 60.6 in the coq5, coq6 and coq7 deletions, respectively. The
    coq1, coq2 and coq3 deletions remained below 1%. The assay did not measure restoration
    of Q6 synthesis.
  snapshot_sha256: 81eeb8c239f9644b328ef82347bf5cdf0d922f4e88cf729173e82dfa78b8dcbe
  support: supports
  accessed_at: '2026-12-30T03:00:20.986798Z'
- evidence_id: coq-domain-coq4
  kind: primary_source
  reference: PMID:30674579 https://pmc.ncbi.nlm.nih.gov/articles/PMC6446851/
  locator: PMC6446851, Figure 5B, left group, Coq4-yEGFP, pRS424 versus pRS424:COQ8.
  summary: In cells lacking Coq9, additional COQ8 increased the percentage with Coq4-yEGFP
    domains from 0.0 to 18.2. The coq1 deletion gave 1.5 and 2.1. This reporter was
    scored in wild type and these two deletion backgrounds.
  snapshot_sha256: 81eeb8c239f9644b328ef82347bf5cdf0d922f4e88cf729173e82dfa78b8dcbe
  support: supports
  accessed_at: '2026-12-30T03:00:20.986798Z'
- evidence_id: coq-domain-coq6
  kind: primary_source
  reference: PMID:30674579 https://pmc.ncbi.nlm.nih.gov/articles/PMC6446851/
  locator: PMC6446851, Figure 5B, right group, Coq6-yEGFP, pRS424 versus pRS424:COQ8.
  summary: With additional COQ8 the percentage of cells with Coq6-yEGFP domains rose
    from 1.7 to 69.1 in the coq5 deletion, 1.3 to 86.4 in the coq8 deletion and 1.2
    to 64.9 in the coq9 deletion. The coq1 deletion gave 1.8 and 1.6.
  snapshot_sha256: 81eeb8c239f9644b328ef82347bf5cdf0d922f4e88cf729173e82dfa78b8dcbe
  support: supports
  accessed_at: '2026-12-30T03:00:20.986798Z'
- evidence_id: coq-domain-allele
  kind: primary_source
  reference: PMID:29198567 https://pubmed.ncbi.nlm.nih.gov/29198567/
  locator: Reidenbach et al., Results describing design of Coq8p-AS, Figures 5D and
    6A–D.
  summary: The earlier study describes changing the Met303 gatekeeper and introducing
    Cys at position 202 in place of Val. The authors tested V202C,M303C. Their biochemical
    construct lacked the first 41 residues. The assays cannot independently verify
    the plasmid in the imaging study.
  snapshot_sha256: 51119ec022c75286891552c45f988b47e50a06feb0bacd20ca81c237801671d8
  support: context_only
  accessed_at: '2026-12-30T03:00:20.986798Z'
- evidence_id: coq-domain-sequence
  kind: database
  reference: UniProtKB:P27697 https://rest.uniprot.org/uniprotkb/search?query=%28organism_id%3A559292%29+AND+%28reviewed%3Atrue%29+AND+%28gene_exact%3AYGL119W%29&format=json
  locator: Reviewed S288C entry P27697, results[0].sequence.value, residues 202 and
    303, numbered from the initiator.
  summary: The yeast reference sequence has Val202 and Met303. This agrees with the
    starting residues in the Figure 4D designation and conflicts with the initial
    Met in the plasmid list. The reference sequence comes from S288C.
  snapshot_sha256: 6db1f42338737c45a1565a0646c0fcbee119b7e663244be61048ae4ec7aaf2fa
  support: context_only
  accessed_at: '2026-12-30T03:00:20.986798Z'
- evidence_id: coq-domain-jcb-fig3
  kind: primary_source
  reference: PMID:30674579 https://pmc-oa-opendata.s3.amazonaws.com/PMC6446851.1/JCB_201808044_Fig3.jpg
  locator: Figure 3A–C, WT and deletion series.
  summary: The coq4 deletion is marked ND and the blot has little reporter signal.
    The coq6 and coq8 deletions still show Coq9-yEGFP. A loss of detectable reporter
    and a low fraction of cells with puncta have different interpretations.
  snapshot_sha256: 9f0fce82f6a390b120be8a58b95c77b89d466417e2fbe44b3cca64ad46ae580b
  support: supports
  accessed_at: '2026-12-30T03:00:20.986798Z'
- evidence_id: coq-domain-jcb-fig4
  kind: primary_source
  reference: PMID:30674579 https://pmc-oa-opendata.s3.amazonaws.com/PMC6446851.1/JCB_201808044_Fig4.jpg
  locator: Figure 4A–D, paired percentages below the images and the reporter controls.
  summary: Vanillic acid increased the Coq6 mutant response by 61.1 percentage points.
    With sensitive Coq8 the CMK differences were −24.8 and −37.0 points at 0.5 and
    2 hours. The two-hour wild-type difference was −0.1 point. Each difference uses
    its own time and strain control.
  snapshot_sha256: a9742ec73a8c9da5f1842107c4309c8117361c0f8beabfbd3815ca4a030add80
  support: supports
  accessed_at: '2026-12-30T03:00:20.986798Z'
- evidence_id: coq-domain-jcb-fig5
  kind: primary_source
  reference: PMID:30674579 https://pmc-oa-opendata.s3.amazonaws.com/PMC6446851.1/JCB_201808044_Fig5.jpg
  locator: Figure 5A–B, vector and multicopy comparisons for all three reporters.
  summary: The Coq4 panel shows wild type, the coq1 deletion and the coq9 deletion
    only. The Coq6 panel also shows coq5 and coq8 deletions. I limited the Coq4 conclusion
    to the groups displayed despite the broader statement in the Results.
  snapshot_sha256: eae89894cbdefa3aea225544b942d1f5c54700ad4d58f403a558d125d485121f
  support: supports
  accessed_at: '2026-12-30T03:00:20.986798Z'
- evidence_id: coq-domain-oxygen
  kind: primary_source
  reference: PMID:26260787 https://europepmc.org/article/MED/26260787
  locator: Ozeir et al., Figure 2A–C, printed p. 24144, and Results, p. 24143, W303
    mass spectra.
  summary: With oxygen-18 gas and 4-hydroxybenzoate the main Q6 ion was at m/z 614.3.
    The p-aminobenzoate controls gave 608.3 in labeled water and 616.3 under labeled
    gas. The authors report no labeling with 4-hydroxybenzoate in labeled water. Three
    retained heavy oxygens cannot establish the order of incorporation.
  snapshot_sha256: a56ef1b03c84448b49fe4986c026668618903eca4b328c4b7cdc28ba137e7359
  support: supports
  accessed_at: '2026-12-30T03:00:20.986798Z'
- evidence_id: coq-domain-alternative
  kind: primary_source
  reference: PMID:26260787 https://europepmc.org/article/MED/26260787
  locator: Ozeir et al., Figure 3F and legend, p. 24145. Compare peaks with the Results
    on p. 24144.
  summary: In the Coq6 G386A N388D comparison the 4-hydroxybenzoate trace shows 4-HP6
    and the 3,4-dihydroxybenzoate trace shows Q6. The latter precursor already supplies
    a hydroxyl group. The separate imaging experiment supplied vanillic acid. Neither
    experiment tracks release of a methoxyphenol.
  snapshot_sha256: a56ef1b03c84448b49fe4986c026668618903eca4b328c4b7cdc28ba137e7359
  support: supports
  accessed_at: '2026-12-30T03:00:20.986798Z'
- evidence_id: coq4-tracer-identity
  kind: database
  reference: CHEBI:74460 https://www.ebi.ac.uk/chebi/CHEBI:74460
  locator: ChEBI 255, identities, CHEBI:74460, label, related synonym, formula and
    InChIKey.
  summary: ChEBI lists clioquinol as a related synonym of 5-chloro-7-iodoquinolin-8-ol.
    The neutral compound has formula C9H5ClINO and InChIKey QCDFBFJGMNKBDO-UHFFFAOYSA-N.
  snapshot_sha256: 991c9a08accb3b1918e886d097d8df9c6e25778245371807ed0e7e2841ec5856
  support: supports
  accessed_at: '2026-12-30T09:57:11.133949Z'
- evidence_id: coq4-tracer-pools
  kind: database
  reference: CHEBI:74460 https://www.ebi.ac.uk/chebi/CHEBI:74460
  locator: ChEBI 255, identities, CHEBI:28711, CHEBI:61473, CHEBI:52971 and CHEBI:52970,
    labels and formulae.
  summary: The quinones DMQ6 and Q6 have formulae C38H56O3 and C39H58O4. Their corresponding
    reduced forms each have two more hydrogens. The measured quinone pools cannot
    specify the redox state at an enzyme active site.
  snapshot_sha256: 991c9a08accb3b1918e886d097d8df9c6e25778245371807ed0e7e2841ec5856
  support: supports
  accessed_at: '2026-12-30T09:57:11.133949Z'
- evidence_id: coq4-tracer-early
  kind: database
  reference: CHEBI:74460 https://www.ebi.ac.uk/chebi/CHEBI:74460
  locator: ChEBI 255, identities, CHEBI:84492 and CHEBI:57916, labels, charges and
    formulae.
  summary: The HHB node denotes the singly charged benzoate C37H53O3 with a six-unit
    prenyl chain. The methoxylated acid anion C38H55O4 is a different intermediate.
  snapshot_sha256: 991c9a08accb3b1918e886d097d8df9c6e25778245371807ed0e7e2841ec5856
  support: supports
  accessed_at: '2026-12-30T09:57:11.133949Z'
- evidence_id: coq4-tracer-tracer
  kind: primary_source
  reference: PMID:43226778 https://journals.asm.org/doi/full/10.1128/aac.01265-26
  locator: Results, Clioquinol blocks CoQ synthesis, first paragraph and Figure 5
    legend.
  summary: Lohse and colleagues measured incorporation from ring-labeled 4-hydroxybenzoate
    into lipids in whole S. cerevisiae cells over five hours. Tandem mass spectrometry
    distinguished labeled and unlabeled pools. The six labeled ring carbons exclude
    the carboxyl carbon.
  snapshot_sha256: e899d8844a141020375e8431551eda98acba62ae3996b82f383108ddb9383770
  support: supports
  accessed_at: '2026-12-30T09:57:11.133949Z'
- evidence_id: coq4-tracer-controls
  kind: primary_source
  reference: PMID:43226778 https://journals.asm.org/doi/full/10.1128/aac.01265-26
  locator: Figure 5 legend, experimental comparisons, panel definitions and error
    bars.
  summary: The authors describe triplicate cultures, an ethanol control for the precursor
    and a DMSO control for clioquinol. They report means and standard deviations.
    Panels C and F sum the two isotopic pools of Q6 and DMQ6. Panel G reports labeled
    HHB only.
  snapshot_sha256: e899d8844a141020375e8431551eda98acba62ae3996b82f383108ddb9383770
  support: supports
  accessed_at: '2026-12-30T09:57:11.133949Z'
- evidence_id: coq4-tracer-hhb
  kind: primary_source
  reference: PMID:43226778 https://journals.asm.org/doi/full/10.1128/aac.01265-26
  locator: Results following Figure 5, panel G comparison with the untreated control.
  summary: Clioquinol treatment increased accumulation of ring-labeled 3-hexaprenyl-4-hydroxybenzoic
    acid. The endpoint shows that the early prenylated acid still formed. Its abundance
    also depends on onward consumption.
  snapshot_sha256: e899d8844a141020375e8431551eda98acba62ae3996b82f383108ddb9383770
  support: supports
  accessed_at: '2026-12-30T09:57:11.133949Z'
- evidence_id: coq4-tracer-deletion
  kind: primary_source
  reference: PMID:43226778 https://journals.asm.org/doi/full/10.1128/aac.01265-26
  locator: Results following Figure 5, panel G comparison with the coq4 deletion.
  summary: Yeast lacking COQ4 also accumulated ring-labeled HHB in the absence of
    clioquinol. This comparison identifies a common pool response. It does not identify
    HHB as a direct substrate of Coq4.
  snapshot_sha256: e899d8844a141020375e8431551eda98acba62ae3996b82f383108ddb9383770
  support: supports
  accessed_at: '2026-12-30T09:57:11.133949Z'
- evidence_id: coq4-tracer-dmq
  kind: primary_source
  reference: PMID:43226778 https://journals.asm.org/doi/full/10.1128/aac.01265-26
  locator: Figure 5D–F and first paragraph following the legend.
  summary: With clioquinol, the authors observed less newly labeled DMQ6 and less
    total DMQ6. The unlabeled DMQ6 pool increased relative to the untreated control.
    These changes have opposite signs for the two isotope classes.
  snapshot_sha256: e899d8844a141020375e8431551eda98acba62ae3996b82f383108ddb9383770
  support: supports
  accessed_at: '2026-12-30T09:57:11.133949Z'
- evidence_id: coq4-tracer-q
  kind: primary_source
  reference: PMID:43226778 https://journals.asm.org/doi/full/10.1128/aac.01265-26
  locator: Figure 5A–C and results immediately preceding the legend.
  summary: The authors report a 300-fold reduction in newly labeled Q6 with clioquinol
    and a decrease in total Q6. The unlabeled fraction exceeded 99% with treatment
    and accounted for 12% in the control. A change in fraction alone cannot establish
    turnover.
  snapshot_sha256: e899d8844a141020375e8431551eda98acba62ae3996b82f383108ddb9383770
  support: supports
  accessed_at: '2026-12-30T09:57:11.133949Z'
- evidence_id: coq4-tracer-interpretation
  kind: primary_source
  reference: PMID:43226778 https://journals.asm.org/doi/full/10.1128/aac.01265-26
  locator: Results following Figure 5, interpretation of the three measured lipid
    pools.
  summary: The authors propose impairment of the CoQ biosynthetic complex. Accumulation
    of labeled HHB together with lower labeled DMQ6 and Q6 points to impaired processing
    before the late Coq7 reaction. These endpoints do not identify a molecular target.
  snapshot_sha256: e899d8844a141020375e8431551eda98acba62ae3996b82f383108ddb9383770
  support: context_only
  accessed_at: '2026-12-30T09:57:11.133949Z'
- evidence_id: q6-hydroquinone-constitution
  kind: database
  reference: PubChem:4561 https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/4561/property/Title,IUPACName,MolecularFormula,InChIKey/JSON
  locator: PropertyTable.Properties[0], CID, IUPACName, MolecularFormula and InChIKey.
  summary: CID 4561 has one six-unit prenyl chain on benzene-1,4-diol. Its formula
    is C36H54O2 and its InChIKey is GYXOFGKCNHUEPR-UHFFFAOYSA-N. It leaves double
    bond geometry unspecified. The 1,2-diol is a different compound with the same
    formula.
  snapshot_sha256: b9d911a9b7fe558f161a48ac27229fc4ef3cd9641eb80974d16050f00cfdb226
  support: supports
  accessed_at: '2026-12-30T14:37:31.165096Z'
- evidence_id: q6-hydroquinone-mass
  kind: primary_source
  reference: PMID:20534343 https://europepmc.org/article/MED/20534343
  locator: Results, Gal-YAH1 extracts, Figure 5A–C and discussion of Figure S3, manuscript
    pp. 11–12.
  summary: The purified 800 s peak gave a protonated ion at m/z 519.41962. Fragmentation
    supported a hexaprenyl chain. The authors used the optical spectrum and mutant
    comparisons to assign 3-hexaprenyl-4-hydroxyphenol (4-HP). Mass alone cannot place
    the hydroxyl groups.
  snapshot_sha256: 6a1d16eeaae9e992949e36aca0b72662bae7b0acfd63d3ea92d3edf3f94233ce
  support: supports
  accessed_at: '2026-12-30T14:37:31.165096Z'
- evidence_id: q6-hydroquinone-feeding
  kind: primary_source
  reference: PMID:20534343 https://europepmc.org/article/MED/20534343
  locator: Figure 5C and corresponding Results, separate precursor additions.
  summary: In Yah1-depleted cells, added 4-hydroxybenzoate increased the hydroxyphenol
    and decreased the aminophenol. Adding para-aminobenzoate had the opposite effect.
    The pool shifts do not identify the enzyme that installs the oxygen at C1.
  snapshot_sha256: 6a1d16eeaae9e992949e36aca0b72662bae7b0acfd63d3ea92d3edf3f94233ce
  support: supports
  accessed_at: '2026-12-30T14:37:31.165096Z'
- evidence_id: q6-hydroquinone-ion
  kind: primary_source
  reference: PMID:21944752 https://europepmc.org/article/MED/21944752
  locator: Results on Figure 2A and B. Figure S1C and Table S1.
  summary: With 4-hydroxybenzoate, 4-HP appeared in cells lacking Coq6 with extra
    Coq8 and in cells expressing Coq6 G386A N388D. The authors report the transition
    519.3 to 123 without showing the mass spectra. The structure drawn in Figure 2A
    has hydroxyls opposite one another.
  snapshot_sha256: 781082b10ca06d0c9e76fe494aab4c9f55e0e8720337bab27b561975523132dd
  support: supports
  accessed_at: '2026-12-30T14:37:31.165096Z'
- evidence_id: q6-hydroquinone-spectrum
  kind: primary_source
  reference: PMID:21944752 https://europepmc.org/article/MED/21944752
  locator: Figure S1B and legend, purified 4-HP and 4-AP.
  summary: With precolumn potentials of +550 and −500 mV, the reported maxima for
    oxidized and reduced 4-HP were 248 and 294 nm. The corresponding maxima for the
    amino analog were 257 and 301 nm. These spectra distinguish the isolated compounds
    under imposed redox conditions.
  snapshot_sha256: 781082b10ca06d0c9e76fe494aab4c9f55e0e8720337bab27b561975523132dd
  support: supports
  accessed_at: '2026-12-30T14:37:31.165096Z'
- evidence_id: q6-hydroquinone-tracer
  kind: primary_source
  reference: PMID:22593570 https://doi.org/10.1074/jbc.M112.360354
  locator: Figure 8B and D, labeled 4-hydroxybenzoate versus labeled para-aminobenzoate,
    and Figure 5 labeling protocol.
  summary: With extra Coq8, the coq6 and coq9 deletions both gave a 525.4 to 129.0
    transition at 2.66 min after feeding ring-labeled 4-hydroxybenzoate. The 2.86
    min signal in the other feeding condition coincides with the labeled aminophenol
    transition at 524.4 to 128.0.
  snapshot_sha256: e4abc186d9c87a94f6e6a5538ef42b7551ca87955ea1510db43a27abca027db0
  support: supports
  accessed_at: '2026-12-30T14:37:31.165096Z'
- evidence_id: q6-hydroquinone-guard
  kind: primary_source
  reference: PMID:22593570 https://doi.org/10.1074/jbc.M112.360354
  locator: Experimental Procedures, HPLC-ECD and separate RP-HPLC-MS/MS sections.
    Figure 8A–C.
  summary: A guard cell at +650 mV oxidized hydroquinones before electrochemical analysis.
    Panel A labels the oxidized form of 4-HP. The mass spectrometry trace in B depicts
    the diol. The two methods cannot determine the ratio of these forms in intact
    mitochondria.
  snapshot_sha256: e4abc186d9c87a94f6e6a5538ef42b7551ca87955ea1510db43a27abca027db0
  support: context_only
  accessed_at: '2026-12-30T14:37:31.165096Z'
- evidence_id: q6-hydroquinone-labeled
  kind: primary_source
  reference: PMID:22593570 https://doi.org/10.1074/jbc.M112.360354
  locator: Figures 1 and 8B–C. Ring numbering and the coq9 deletion with extra Coq8.
  summary: The assigned 4-HP retains the six labeled ring carbons and has oxygen at
    C1 without a C5 substituent. The same background also produced labeled DMQ6. Neither
    peak establishes that one compound becomes the other.
  snapshot_sha256: e4abc186d9c87a94f6e6a5538ef42b7551ca87955ea1510db43a27abca027db0
  support: supports
  accessed_at: '2026-12-30T14:37:31.165096Z'
- evidence_id: q6-hydroquinone-flxStrain
  kind: primary_source
  reference: PMID:21944752 https://europepmc.org/article/MED/21944752
  locator: Figure 2C and legend, supplemental Table S1.
  summary: The FLX1 deletion carried FLX1::kanMX4. The comparison included an episomal
    FAD1 construct. Cells grew on glucose with or without 100 µM added precursor.
    The traces represent extracts from 4 mg of mutant cells and 1 mg of wild-type
    cells.
  snapshot_sha256: 781082b10ca06d0c9e76fe494aab4c9f55e0e8720337bab27b561975523132dd
  support: context_only
  accessed_at: '2026-12-30T14:37:31.165096Z'
- evidence_id: q6-hydroquinone-flxPool
  kind: primary_source
  reference: PMID:21944752 https://europepmc.org/article/MED/21944752
  locator: Figure 2C, separate 4-HB and pABA traces, and corresponding Results.
  summary: Yeast lacking Flx1 had markedly less Q6. The authors assigned the accumulating
    peak with 4-hydroxybenzoate to 4-HP and the earlier peak with para-aminobenzoate
    to 4-AP. The mutant still formed a ring product with a C1 oxygen despite poor
    C5 modification.
  snapshot_sha256: 781082b10ca06d0c9e76fe494aab4c9f55e0e8720337bab27b561975523132dd
  support: supports
  accessed_at: '2026-12-30T14:37:31.165096Z'
- evidence_id: q6-hydroquinone-rescue
  kind: primary_source
  reference: PMID:21944752 https://europepmc.org/article/MED/21944752
  locator: Figure 2C, flx1 deletion with and without episomal FAD1 in the 4-HB condition.
  summary: Extra Fad1 restored a large Q6 peak in the FLX1 deletion. The authors still
    detected 4-HP. The nearby DMQ6 and 4-HP peaks and the unequal loads for the wild-type
    and mutant traces preclude a quantitative estimate of complete rescue.
  snapshot_sha256: 781082b10ca06d0c9e76fe494aab4c9f55e0e8720337bab27b561975523132dd
  support: supports
  accessed_at: '2026-12-30T14:37:31.165096Z'
- evidence_id: q6-hydroquinone-residual
  kind: primary_source
  reference: PMID:21944752 https://europepmc.org/article/MED/21944752
  locator: Figure S4B, Gal-YAH1 with episomal FAD1 or vector, and Discussion.
  summary: In the separate 24 h glucose experiment with 1 mM 4-hydroxybenzoate, extra
    Fad1 did not restore Q6 synthesis in Yah1-depleted cells. The traces show residual
    Q6 and a prominent 4-HP peak. The experiment used a different strain and precursor
    concentration from Figure 2C.
  snapshot_sha256: 781082b10ca06d0c9e76fe494aab4c9f55e0e8720337bab27b561975523132dd
  support: supports
  accessed_at: '2026-12-30T14:37:31.165096Z'
- evidence_id: q6-hydroquinone-bypass
  kind: primary_source
  reference: PMID:21944752 https://europepmc.org/article/MED/21944752
  locator: Figure S3A and D, legend and Results on vanillic acid.
  summary: With 1 mM vanillic acid, which already carries a methoxy group, Q6 in the
    FLX1 deletion reached about 70% of the wild-type level on the same medium. The
    authors normalized the chromatographic measurements with Q4 and reported standard
    deviations for three replicates.
  snapshot_sha256: 781082b10ca06d0c9e76fe494aab4c9f55e0e8720337bab27b561975523132dd
  support: supports
  accessed_at: '2026-12-30T14:37:31.165096Z'
- evidence_id: q6-hydroquinone-fadId
  kind: database
  reference: UniProtKB:P38913 https://rest.uniprot.org/uniprotkb/P38913.json
  locator: Reviewed entry, genes[0], sequence, SGD cross-reference and catalytic activity.
  summary: P38913 is the 306-residue S288C Fad1 protein from YDL045C, SGD S000002203.
    The reviewed entry links FAD synthesis to RHEA:17237 and assigns RHEA:17238 as
    the physiological direction.
  snapshot_sha256: 2a6f1b9b4131ac9b9ca0402ef0c4565f30ba2c0c37c7bf75dcf7d722362a6bde
  support: supports
  accessed_at: '2026-12-30T14:37:31.165096Z'
- evidence_id: q6-hydroquinone-flxId
  kind: database
  reference: UniProtKB:P40464 https://rest.uniprot.org/uniprotkb/P40464.json
  locator: Reviewed entry, genes[0], sequence, SGD cross-reference and comments on
    location and function.
  summary: P40464 maps the 311-residue S288C Flx1 protein to YIL134W and SGD S000001396.
    The entry annotates a mitochondrial inner membrane protein and proposes import
    of FAD. The direction of this annotation differs from a study of isolated mitochondria.
  snapshot_sha256: 8e7cbe808f654262486e8db3db94e758d1df02560f50b01e048506314a3fed3f
  support: supports
  accessed_at: '2026-12-30T14:37:31.165096Z'
- evidence_id: q6-hydroquinone-flxGenetics
  kind: primary_source
  reference: PMID:8631763 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=8631763&retmode=xml
  locator: PubMed abstract, G178 complementation, flavin pools and membrane vesicles.
  summary: FLX1 mutations accounted for the low mitochondrial FAD to FMN ratio in
    G178 mutants. Membrane vesicles from wild-type cells showed more efficient FAD
    flux. The proposed import model relied in part on the inability to detect mitochondrial
    FAD synthetase activity.
  snapshot_sha256: bdf5046a409101c858ab7174690a7082135f33f188f6ea6e758f7d26a6ee6e49
  support: supports
  accessed_at: '2026-12-30T14:37:31.165096Z'
- evidence_id: q6-hydroquinone-export
  kind: primary_source
  reference: PMID:14555654 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=14555654&retmode=xml
  locator: PubMed abstract, coupled mitochondria from the flx1 deletion and wild type.
  summary: Mitochondria lacking Flx1 lost FAD export while retaining uptake of riboflavin,
    FAD and FMN and synthesis of FAD from riboflavin. The authors also found less
    succinate dehydrogenase flavoprotein. This experiment did not measure FAD loading
    of Coq6.
  snapshot_sha256: 084b9498134ad46111e748a2a87d7f8605f177f0f114360928d16607774500a0
  support: supports
  accessed_at: '2026-12-30T14:37:31.165096Z'
- evidence_id: q6-hydroquinone-synthetase
  kind: primary_source
  reference: PMID:7799934 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=7799934&retmode=xml
  locator: PubMed abstract, multicopy suppression and activity in S. cerevisiae.
  summary: Extra copies of FAD1 partially corrected the respiratory defect in group
    G178 by extragenic suppression. Yeast carrying the multicopy plasmid had more
    FAD synthetase activity. The authors assigned the adenylation of FMN to Fad1.
  snapshot_sha256: da8119470023d687cd53eb159c5f6ba02475f6689c3b6764e5d173c18970bdbd
  support: supports
  accessed_at: '2026-12-30T14:37:31.165096Z'
- evidence_id: q6-hydroquinone-fractions
  kind: primary_source
  reference: PMID:34575116 https://pmc-oa-opendata.s3.amazonaws.com/PMC8470081.1/PMC8470081.1.xml
  locator: Methods, K26 strain. Results on natural Fad1p, Figure 3a.
  summary: After 5 h of growth, native Fad1 was detectable in cytoplasmic fractions
    of CEN.PK113-13D. The mitochondrial fraction gave a clear signal on ethanol and
    a weaker one on glycerol. The authors described a low signal on glucose and none
    on galactose. Some actin accompanied the mitochondrial fraction.
  snapshot_sha256: 5190c5e7e202ffe88be0202182729e7c38d84e14bd27bb178fb7232fe64e242e
  support: supports
  accessed_at: '2026-12-30T14:37:31.165096Z'
- evidence_id: q6-hydroquinone-dual
  kind: database
  reference: UniProtKB:P38913 https://rest.uniprot.org/uniprotkb/P38913.json
  locator: Comments on subcellular location, cytosol SL-0091 and mitochondrion SL-0173.
  summary: The entry cites the native fractionation study for both cytosolic and mitochondrial
    pools of Fad1. These annotations do not quantify either pool in the glucose-grown
    FLX1 deletion.
  snapshot_sha256: 2a6f1b9b4131ac9b9ca0402ef0c4565f30ba2c0c37c7bf75dcf7d722362a6bde
  support: context_only
  accessed_at: '2026-12-30T14:37:31.165096Z'
- evidence_id: q6-hydroquinone-equation
  kind: database
  reference: RHEA:17238 https://www.rhea-db.org/rhea/17238
  locator: Directional reaction 17238, master 17237, left and right participants and
    coefficients.
  summary: FMN(3−), ATP(4−) and one hydron yield FAD(3−) and diphosphate(3−). All
    coefficients are one. Both sides carry charge −6. The equation specifies ionic
    forms for the graph. The assay does not independently measure proton transfer.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-30T14:37:31.165096Z'
- evidence_id: q6-hydroquinone-fmn
  kind: database
  reference: RHEA:17238 https://www.rhea-db.org/rhea/17238
  locator: Rhea RDF side 17237_L, contains1 and compound accession CHEBI:58210.
  summary: The input side contains one CHEBI:58210 with formula C17H18N4O9P and charge
    -3. The reviewed yeast Fad1 reaction uses the same compound identifier.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-30T14:37:31.165096Z'
- evidence_id: q6-hydroquinone-atp
  kind: database
  reference: RHEA:17238 https://www.rhea-db.org/rhea/17238
  locator: Rhea RDF side 17237_L, contains1 and compound accession CHEBI:30616.
  summary: The input side contains one CHEBI:30616 with formula C10H12N5O13P3 and
    charge -4. The reviewed yeast Fad1 reaction uses the same compound identifier.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-30T14:37:31.165096Z'
- evidence_id: q6-hydroquinone-proton
  kind: database
  reference: RHEA:17238 https://www.rhea-db.org/rhea/17238
  locator: Rhea RDF side 17237_L, contains1 and compound accession CHEBI:15378.
  summary: The input side contains one CHEBI:15378 with formula H and charge 1. The
    reviewed yeast Fad1 reaction uses the same compound identifier.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-30T14:37:31.165096Z'
- evidence_id: q6-hydroquinone-product
  kind: database
  reference: RHEA:17238 https://www.rhea-db.org/rhea/17238
  locator: Rhea RDF side 17237_R, contains1 and compound accession CHEBI:57692.
  summary: The output side contains one CHEBI:57692 with formula C27H30N9O15P2 and
    charge -3. The reviewed yeast Fad1 reaction uses the same compound identifier.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-30T14:37:31.165096Z'
- evidence_id: q6-hydroquinone-ppi
  kind: database
  reference: RHEA:17238 https://www.rhea-db.org/rhea/17238
  locator: Rhea RDF side 17237_R, contains1 and compound accession CHEBI:33019.
  summary: The output side contains one CHEBI:33019 with formula HO7P2 and charge
    -3. The reviewed yeast Fad1 reaction uses the same compound identifier.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-30T14:37:31.165096Z'
- evidence_id: q6-hydroquinone-dual-fig3
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC8470081.1/life-11-00967-g003.jpg
  locator: Bruni et al. Figure 3a and b. Mito, Cyt and Sphero lanes.
  summary: The ethanol mitochondrial lane has a clear Fad1 band. Actin is detectable
    in mitochondrial lanes. The galactose mitochondrial lane lacks a distinct Fad1
    band despite high succinate dehydrogenase activity in the lower panel. The activity
    comparison measures another protein.
  snapshot_sha256: 0db55e235473ecd8dafee05474377e95e30378ad563f85358a04949f7b22f0f2
  support: context_only
  accessed_at: '2026-12-30T14:37:31.165096Z'
- evidence_id: q6-hydroquinone-5353837
  kind: database
  reference: https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/5353837/property/Title,IUPACName,MolecularFormula,InChIKey/JSON
  locator: CID 5353837, IUPACName and InChIKey.
  summary: This 1,4-diol shares the connectivity of CID 4561 but assigns five E double
    bonds. The mass, ring label and absorbance comparisons do not independently determine
    that geometry.
  snapshot_sha256: bd8813faf8804d541ab170e812430ce2307cc90694f8e042db8da7c20f536de8
  support: context_only
  accessed_at: '2026-12-30T14:37:31.165096Z'
- evidence_id: q6-hydroquinone-10459220
  kind: database
  reference: https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/10459220/property/Title,IUPACName,MolecularFormula,InChIKey/JSON
  locator: CID 10459220, MolecularFormula and IUPACName.
  summary: The chain with specified E geometry also occurs on a 1,4-dione. Its formula
    is C36H52O2. The yeast mass assigned to the reduced compound cannot establish
    the abundance of the dione in cells.
  snapshot_sha256: 8477ec22f3f3d68cc43d797a41a58fe5e489ecda9ada043020eec43d83c9ba9e
  support: context_only
  accessed_at: '2026-12-30T14:37:31.165096Z'
- evidence_id: q6-hydroquinone-85148760
  kind: database
  reference: https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/85148760/property/Title,IUPACName,MolecularFormula,InChIKey/JSON
  locator: CID 85148760, MolecularFormula and IUPACName.
  summary: The corresponding 1,4-dione without specified chain geometry has two fewer
    hydrogens than CID 4561. Oxidation in the guard cell prevents using peak area
    to infer the original redox distribution.
  snapshot_sha256: 50af459fbe0c026036021060672b272cb1df5c23d35ad547cf5c5a62c143f19e
  support: context_only
  accessed_at: '2026-12-30T14:37:31.165096Z'
- evidence_id: q6-hydroquinone-5280824
  kind: database
  reference: https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/5280824/property/Title,IUPACName,MolecularFormula,InChIKey/JSON
  locator: CID 5280824, IUPACName and InChIKey.
  summary: This record matches the ChEBI 1107 key LXZAKEGPNJYZBT-LSRIWWPWSA-N. It
    describes a 1,2-diol, which places the hydroxyls on adjacent ring carbons. The
    4-HP structure in the yeast figures places them opposite one another.
  snapshot_sha256: cf8e5015ec63e21c39a7dbbf154f2a2474085108c857678f739ca7d0a2d90352
  support: context_only
  accessed_at: '2026-12-30T14:37:31.165096Z'
- evidence_id: q6-hydroquinone-440790
  kind: database
  reference: https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/440790/property/Title,IUPACName,MolecularFormula,InChIKey/JSON
  locator: CID 440790, IUPACName and MolecularFormula.
  summary: Removing the double bond stereochemistry from the 1,2-diol still gives
    a different ring substitution pattern. It shares formula C36H54O2 with the 1,4-diol.
  snapshot_sha256: e7e893da75093fda13fa9c8d06e891c088a02e1df32851a63ca9f2bedd451ad0
  support: context_only
  accessed_at: '2026-12-30T14:37:31.165096Z'
- evidence_id: q6-hydroquinone-57346794
  kind: database
  reference: https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/57346794/property/Title,IUPACName,MolecularFormula,InChIKey/JSON
  locator: CID 57346794, Title, IUPACName and InChIKey.
  summary: The title Hexaprenylhydroquinone can mislead. This record has two ether-linked
    and four carbon-linked short prenyl groups. The original yeast report supports
    a single six-unit chain.
  snapshot_sha256: 2b639ca0adf0ba382b9d4b824f1ab5839d32c1b590adbbc57a0d07c5fb60ab1c
  support: context_only
  accessed_at: '2026-12-30T14:37:31.165096Z'
- evidence_id: grx5-yah1-identity
  kind: database
  reference: UniProtKB:Q02784 https://rest.uniprot.org/uniprotkb/Q02784.json
  locator: UniProtKB Q02784, genes, organism, SGD cross-reference and transit peptide
    feature.
  summary: The reviewed S288C record identifies GRX5 as YPL059W, SGD S000005980. It
    assigns residues 1–29 of the 150-residue precursor to a mitochondrial targeting
    peptide. The feature cites PMID 11950925.
  snapshot_sha256: 13a1a8e18b8597439344c529256c0f1f13d9622a3a8abfda8cda2fd685acd34c
  support: supports
  accessed_at: '2026-12-30T19:20:12.940065Z'
- evidence_id: grx5-yah1-tag
  kind: primary_source
  reference: PMID:11950925 https://doi.org/10.1091/mbc.01-10-0517
  locator: Table 1, MML235, and Plasmids, p. 1110. Figure 2C and caption, p. 1113.
  summary: The authors integrated a GRX5 construct under its own promoter in W303-1B.
    The construct carried three C-terminal HA epitopes. They used anti-HA to detect
    Grx5 in fractions from MML235.
  snapshot_sha256: 5fc5e52b34fc1051805a2ae8d2dae76bbc98a4a0efdf6b711d822b8f1d7b7901
  support: supports
  accessed_at: '2026-12-30T19:20:12.940065Z'
- evidence_id: grx5-yah1-matrix
  kind: primary_source
  reference: PMID:11950925 https://doi.org/10.1091/mbc.01-10-0517
  locator: Figure 2A and C and accompanying results on pp. 1113–1114.
  summary: The full-length construct gave a Grx5 signal in the matrix fraction. Removing
    the first eight residues shifted the signal to the postmitochondrial supernatant.
    Independent N-terminal sequencing of overproduced mature Grx5 placed the start
    at residue 30.
  snapshot_sha256: 5fc5e52b34fc1051805a2ae8d2dae76bbc98a4a0efdf6b711d822b8f1d7b7901
  support: supports
  accessed_at: '2026-12-30T19:20:12.940065Z'
- evidence_id: grx5-yah1-markers
  kind: primary_source
  reference: PMID:11950925 https://doi.org/10.1091/mbc.01-10-0517
  locator: Figure 2C, lane labels and legend on p. 1113.
  summary: The matrix markers were pyruvate and α-ketoglutarate dehydrogenases. Cytochrome
    b₂ marked the intermembrane space. The displayed marker lanes concern MML266,
    the targeting mutant. The authors report similar results for MML235.
  snapshot_sha256: 5fc5e52b34fc1051805a2ae8d2dae76bbc98a4a0efdf6b711d822b8f1d7b7901
  support: context_only
  accessed_at: '2026-12-30T19:20:12.940065Z'
- evidence_id: grx5-yah1-depletion
  kind: primary_source
  reference: PMID:40074084 https://pmc.ncbi.nlm.nih.gov/articles/PMC12004709/
  locator: Experimental procedures, yeast strains and growth conditions. Results for
    Figures 1 and 3.
  summary: The authors replaced the native GRX5 or ISA1 promoter with the GAL1 promoter
    in BY4741. They isolated mitochondria after growth under repressing conditions.
    The comparisons concern depletion of the endogenous proteins.
  snapshot_sha256: c59a16740c07383ab80a35fba14b58125068d5e4ccb58f31024dec477fd675a7
  support: supports
  accessed_at: '2026-12-30T19:20:12.940065Z'
- evidence_id: grx5-yah1-strains
  kind: primary_source
  reference: DOI:10.1016/j.jbc.2025.108391 https://pmc-oa-opendata.s3.amazonaws.com/PMC12004709.1/mmc1.pdf
  locator: Table S1, p. 9, DP 547, DP 3505 and DP 3504.
  summary: The strain table assigns DP 547 to wild-type BY4741, DP 3505 to Gal-Grx5
    and DP 3504 to Gal-Isa1. The promoter replacements affect separate strains.
  snapshot_sha256: 319535175fa48ca0cfeddbabc430909d60645541cf5474d14cb59aba444dcf9f
  support: context_only
  accessed_at: '2026-12-30T19:20:12.940065Z'
- evidence_id: grx5-yah1-precursor
  kind: primary_source
  reference: PMID:40074084 https://pmc.ncbi.nlm.nih.gov/articles/PMC12004709/
  locator: Experimental procedures, mitochondrial precursor proteins. Results preceding
    Figure 3.
  summary: The authors expressed full-length Yah1 with its targeting sequence and
    a C-terminal His₆ tag in bacteria. They used urea-solubilized apoprotein for import.
    Endogenous Yah1 labeling was below detection in this assay.
  snapshot_sha256: c59a16740c07383ab80a35fba14b58125068d5e4ccb58f31024dec477fd675a7
  support: supports
  accessed_at: '2026-12-30T19:20:12.940065Z'
- evidence_id: grx5-yah1-label
  kind: primary_source
  reference: PMID:40074084 https://pmc.ncbi.nlm.nih.gov/articles/PMC12004709/
  locator: Figure 3A, lanes 1–6, and accompanying results on loading of imported ferredoxin.
  summary: After addition of either amount of the Yah1 precursor, wild-type yeast
    mitochondria gave a strong sulfur-35 signal in the band assigned to mature Yah1.
    Grx5-depleted mitochondria gave a much weaker signal. The band depended on addition
    of the precursor.
  snapshot_sha256: c59a16740c07383ab80a35fba14b58125068d5e4ccb58f31024dec477fd675a7
  support: supports
  accessed_at: '2026-12-30T19:20:12.940065Z'
- evidence_id: grx5-yah1-isa
  kind: primary_source
  reference: PMID:40074084 https://pmc.ncbi.nlm.nih.gov/articles/PMC12004709/
  locator: Figure 3B, lanes 2–3 and 5–6, compared with Figure 3A.
  summary: Isa1 depletion left strong labeling of imported Yah1 despite severely reduced
    labeling of endogenous aconitase. Grx5 depletion impaired both signals. The two
    reporters acquire different classes of iron–sulfur cluster.
  snapshot_sha256: c59a16740c07383ab80a35fba14b58125068d5e4ccb58f31024dec477fd675a7
  support: supports
  accessed_at: '2026-12-30T19:20:12.940065Z'
- evidence_id: grx5-yah1-stage
  kind: primary_source
  reference: PMID:40074084 https://pmc.ncbi.nlm.nih.gov/articles/PMC12004709/
  locator: Results for Figure 3 and proposed trafficking scheme in Figure 8B.
  summary: The authors place Grx5 upstream of cluster acquisition by mitochondrial
    Yah1. The arrow from Grx5 to Yah1 in the scheme proposes a route. The labeling
    experiment does not isolate a transfer between purified Grx5 and Yah1.
  snapshot_sha256: c59a16740c07383ab80a35fba14b58125068d5e4ccb58f31024dec477fd675a7
  support: context_only
  accessed_at: '2026-12-30T19:20:12.940065Z'
- evidence_id: grx5-yah1-potential
  kind: primary_source
  reference: DOI:10.1016/j.jbc.2025.108391 https://pmc-oa-opendata.s3.amazonaws.com/PMC12004709.1/mmc1.pdf
  locator: Figure S6, p. 7, lanes 1–3 and printed relative intensities.
  summary: With precursor present, valinomycin and CCCP reduced the relative Yah1
    signal from 100 to 1 and 3, respectively. The corresponding aconitase signals
    were 100, 95 and 88. Loss of precursor import can therefore suppress Yah1 labeling
    despite continued cluster assembly on aconitase.
  snapshot_sha256: 319535175fa48ca0cfeddbabc430909d60645541cf5474d14cb59aba444dcf9f
  support: supports
  accessed_at: '2026-12-30T19:20:12.940065Z'
- evidence_id: grx5-yah1-recipe
  kind: primary_source
  reference: DOI:10.1016/j.jbc.2025.108391 https://pmc-oa-opendata.s3.amazonaws.com/PMC12004709.1/mmc1.pdf
  locator: Figure S6, p. 7, precursor and nucleotide conditions.
  summary: The mitochondrial assay used the His₆-tagged Yah1 precursor, sulfur-35
    from cysteine, iron, ATP, GTP and NADH. GTP was present at 1 mM in every lane.
    This control varied membrane potential, so it cannot establish nucleotide dependence
    on its own.
  snapshot_sha256: 319535175fa48ca0cfeddbabc430909d60645541cf5474d14cb59aba444dcf9f
  support: supports
  accessed_at: '2026-12-30T19:20:12.940065Z'
- evidence_id: grx5-yah1-gtp
  kind: primary_source
  reference: PMID:18029354 https://pubmed.ncbi.nlm.nih.gov/18029354/
  locator: Abstract, final sentences on import of purified apoferredoxin and the proposed
    common step.
  summary: Amutha and colleagues report GTP-dependent cluster acquisition by purified
    apoferredoxin after import into isolated yeast mitochondria. They suggest a step
    shared with aconitase maturation. The abstract does not identify the immediate
    GTP user.
  snapshot_sha256: 13888dc817dc707d133f2798588618c56c36f657d6f8d2114375d903b9eceefa
  support: supports
  accessed_at: '2026-12-30T19:20:12.940065Z'
- evidence_id: grx5-yah1-grximport
  kind: primary_source
  reference: DOI:10.1016/j.jbc.2025.108391 https://pmc-oa-opendata.s3.amazonaws.com/PMC12004709.1/mmc1.pdf
  locator: Figure S5, p. 6, mature Grx5 signal in lanes 1–6.
  summary: Mitochondria from both preparations processed radiolabeled Grx5 precursor.
    The mature Grx5 signal was weaker in depleted mitochondria at each time. This
    test followed Grx5 protein and supplies no measurement of how much Yah1 entered
    those mitochondria.
  snapshot_sha256: 319535175fa48ca0cfeddbabc430909d60645541cf5474d14cb59aba444dcf9f
  support: context_only
  accessed_at: '2026-12-30T19:20:12.940065Z'
- evidence_id: grx5-yah1-fraction
  kind: primary_source
  reference: PMID:40074084 https://pmc.ncbi.nlm.nih.gov/articles/PMC12004709/
  locator: Experimental procedures, cytoplasmic apoproteins, and Figure 7A.
  summary: Adding Grx5 precursor increased labeling of the cytoplasmic Yah1 reporter
    lacking 60 N-terminal residues. The authors analyzed the supernatant after removing
    mitochondria. This rescue concerns a different reporter from the mitochondrial
    pellet assay.
  snapshot_sha256: c59a16740c07383ab80a35fba14b58125068d5e4ccb58f31024dec477fd675a7
  support: context_only
  accessed_at: '2026-12-30T19:20:12.940065Z'
- evidence_id: grx5-yah1-grx5-f3
  kind: primary_source
  reference: PMID:40074084 https://pmc-oa-opendata.s3.amazonaws.com/PMC12004709.1/gr3.jpg
  locator: Figure 3, printed intensities for Yah1 in panels A and B.
  summary: At the two precursor amounts the wild-type and Grx5-depleted lanes read
    75 and 100 versus 5 and 10. In panel B the wild-type and Isa1-depleted lanes read
    65 and 100 versus 95 and 120. These are relative signal intensities within each
    panel.
  snapshot_sha256: 88cbc3bd97cde6f33eb66f508f05c88000644ee7cc4c03824a343d4c0b9e087c
  support: context_only
  accessed_at: '2026-12-30T19:20:12.940065Z'
- evidence_id: grx5-yah1-grx5-f7
  kind: primary_source
  reference: PMID:40074084 https://pmc-oa-opendata.s3.amazonaws.com/PMC12004709.1/gr7.jpg
  locator: Figure 7A, supernatants in lanes 1–3.
  summary: The truncated reporter intensities are 0 without reporter, 34 with reporter
    and 100 with reporter plus Grx5 precursor. All three lanes used cytoplasm and
    mitochondria depleted of Grx5. The restored signal is in the supernatant.
  snapshot_sha256: aa97d15e481fadbd60dbbfa9d44c4c537288c9840e3d97d21897694613c69b5d
  support: context_only
  accessed_at: '2026-12-30T19:20:12.940065Z'
- evidence_id: grx5-yah1-grx5-f8
  kind: primary_source
  reference: PMID:40074084 https://pmc-oa-opendata.s3.amazonaws.com/PMC12004709.1/gr8.jpg
  locator: Figure 8A, mitochondrial [2Fe-2S] column, and Figure 8B.
  summary: The summary rates the Grx5 depletion response at one plus and the Isa1
    depletion response at four. The Isa2 and Iba57 entries are marked ND in this column.
    Panel B depicts a proposed transfer to Yah1.
  snapshot_sha256: 72fb19b88787f6aed0a3600004bf3984e20cbd3ac31758ab3d26b90b830bc75d
  support: context_only
  accessed_at: '2026-12-30T19:20:12.940065Z'
- evidence_id: coq4-rescue-deletion
  kind: primary_source
  reference: PMID:18474229 https://pmc.ncbi.nlm.nih.gov/articles/PMC4345104/
  locator: PMC4345104, Methods P13 and P19–P20, Results P26.
  summary: The authors used BY4741 COQ4::KanMX6 and compared empty pYES2.1 with the
    yeast and human COQ4 constructs. Methods identify genomic DNA as the source of
    the intronless yeast gene. The recombinant genes were expressed in galactose before
    transfer to glycerol medium.
  accessed_at: '2026-12-31T00:40:24.937390Z'
  snapshot_sha256: 9067fe65375fdcd2945308c575e1509a4b470688a959de8cfaee5bbf8e4277c7
  support: supports
- evidence_id: coq4-rescue-assay
  kind: primary_source
  reference: PMID:18474229 https://pmc.ncbi.nlm.nih.gov/articles/PMC4345104/
  locator: PMC4345104, Figure 3C caption and Methods P20.
  summary: The authors extracted lipids from mitochondria of cells grown on glycerol.
    They separated and quantified the quinones by HPLC with electrochemical detection.
    The caption reports means and standard deviations from at least three determinations.
  accessed_at: '2026-12-31T00:40:24.937390Z'
  snapshot_sha256: 9067fe65375fdcd2945308c575e1509a4b470688a959de8cfaee5bbf8e4277c7
  support: supports
- evidence_id: coq4-rescue-growth
  kind: primary_source
  reference: DOI:10.1016/j.bbrc.2008.04.172 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b850/4345104/9c6c380b5e53/nihms544874f3.jpg
  locator: PMC4345104, Figure 3A and B, glycerol plates and liquid growth curves.
  summary: Both yeast and human COQ4 supported colony growth. In liquid medium the
    yeast construct rose above the human construct, and the empty vector remained
    near baseline. The curves report optical density at 660 nm.
  accessed_at: '2026-12-31T00:40:24.937390Z'
  snapshot_sha256: ed8f2bbb58860eb2479145a7d4480885e198c17a191847e9fbea21cfaa3d101d
  support: supports
- evidence_id: coq4-rescue-q
  kind: primary_source
  reference: DOI:10.1016/j.bbrc.2008.04.172 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b850/4345104/9c6c380b5e53/nihms544874f3.jpg
  locator: PMC4345104, Figure 3C, black Q6 bars, pmol per mg protein.
  summary: The Q6 bar for the yeast COQ4 construct lies below BY4741 and above the
    human construct. The empty vector has no visible Q6 bar. This comparison measures
    the mitochondrial pool and gives no detection limit.
  accessed_at: '2026-12-31T00:40:24.937390Z'
  snapshot_sha256: ed8f2bbb58860eb2479145a7d4480885e198c17a191847e9fbea21cfaa3d101d
  support: supports
- evidence_id: coq4-rescue-dmq
  kind: primary_source
  reference: DOI:10.1016/j.bbrc.2008.04.172 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b850/4345104/9c6c380b5e53/nihms544874f3.jpg
  locator: PMC4345104, Figure 3C, open DMQ6 bars, pmol per mg protein.
  summary: The DMQ6 bar is highest for BY4741, lower for the yeast COQ4 construct
    and lower again for the human construct. There is no visible DMQ6 bar for the
    empty vector. The graph does not measure the rate of DMQ6 formation.
  accessed_at: '2026-12-31T00:40:24.937390Z'
  snapshot_sha256: ed8f2bbb58860eb2479145a7d4480885e198c17a191847e9fbea21cfaa3d101d
  support: supports
- evidence_id: coq4-rescue-extent
  kind: primary_source
  reference: PMID:18474229 https://pmc.ncbi.nlm.nih.gov/articles/PMC4345104/
  locator: PMC4345104, Results P27 and Figure 3C caption.
  summary: The authors describe DMQ levels in the complemented strains as similar
    to wild type. They report no complementation by human isoform 2 and show no data
    for that comparison. The caption gives no equivalence test.
  accessed_at: '2026-12-31T00:40:24.937390Z'
  snapshot_sha256: 9067fe65375fdcd2945308c575e1509a4b470688a959de8cfaee5bbf8e4277c7
  support: context_only
- evidence_id: coq4-rescue-strain
  kind: primary_source
  reference: hdl:11577/3469813 https://hdl.handle.net/11577/3469813
  locator: Sections 3.3.2–3.3.3 and Figure 3.5 caption, W303 MATa comparison.
  summary: Calderan reports difficulty reproducing the earlier GAL expression result.
    In W303 lacking COQ4, yeast COQ4 on low-copy pCM189 rescued respiratory growth.
    Human COQ4 on the same vector did not. The controls included the parent, the deletion
    and the empty vector.
  accessed_at: '2026-12-31T00:40:24.937390Z'
  snapshot_sha256: 0a831c738beef67475e09123df0951f0039c2865895d01cab95577912fe519dc
  support: supports
- evidence_id: coq4-rescue-junction
  kind: primary_source
  reference: hdl:11577/3469813 https://hdl.handle.net/11577/3469813
  locator: Section 3.3.3, description of yMTShCOQ4 across the page break and Figure
    3.5 caption.
  summary: The hybrid fused yeast Coq4 residues 1–86 to human COQ4 residues 42–265.
    The hybrid alone did not restore growth on glycerol in the W303 deletion.
  accessed_at: '2026-12-31T00:40:24.937390Z'
  snapshot_sha256: 0a831c738beef67475e09123df0951f0039c2865895d01cab95577912fe519dc
  support: context_only
- evidence_id: coq4-rescue-extra
  kind: primary_source
  reference: hdl:11577/3469813 https://hdl.handle.net/11577/3469813
  locator: Section 3.3.4 and Figure 3.6A–B caption.
  summary: With extra yeast Coq8 from pRS423, the hybrid partially restored respiratory
    growth. Human COQ4 without the yeast targeting segment still failed. Yeast Coq4
    served as a positive control. The assembly diagram in panel A is a model.
  accessed_at: '2026-12-31T00:40:24.937390Z'
  snapshot_sha256: 0a831c738beef67475e09123df0951f0039c2865895d01cab95577912fe519dc
  support: supports
- evidence_id: coq4-rescue-termini
  kind: primary_source
  reference: hdl:20.500.12608/122118 https://hdl.handle.net/20.500.12608/122118
  locator: English abstract, comparison of five yeast–human COQ4 hybrids.
  summary: Crivellari reports that replacing the human C terminus with the yeast segment
    prevented complementation. A yeast N terminus allowed partial rescue. A revised
    junction retaining a complete human helical domain restored respiratory growth
    without extra Coq8. The abstract gives no residue numbers.
  accessed_at: '2026-12-31T00:40:24.937390Z'
  snapshot_sha256: af4966334727dcb47a955959b427d4c7b8bc68f68b9d535be670d06277be881d
  support: context_only
- evidence_id: coq4-rescue-plasmids
  kind: primary_source
  reference: PMID:38295803 https://europepmc.org/article/MED/38295803
  locator: PMC7616408, plasmid construction, yeast complementation assay and Key Resources
    Table, pCM189 entries.
  summary: The W303 deletion carried pRS423-yCOQ8. The authors name pCM189_COQ4 from
    Mero et al. as the parent of pCM189_COQ4D164A. Those entries do not specify the
    N-terminal junction. They cannot identify this construct with a particular thesis
    hybrid.
  accessed_at: '2026-12-31T00:40:24.937390Z'
  snapshot_sha256: fb98a3f28ff2106d97a593225199ff5fdf50332e77fe90e21cea98644a98d4fa
  support: context_only
- evidence_id: coq1-chain-gene
  kind: authority
  reference: UniProtKB:P18900 https://rest.uniprot.org/uniprotkb/P18900.json
  locator: 'P18900, #/genes/0, #/organism/taxonId, #/sequence/length and #/uniProtKBCrossReferences/21.'
  summary: The reviewed S288C protein has 473 residues. COQ1 at YBR003W maps to SGD
    S000000207. The entry identifies the yeast reference sequence. The fusion construct
    came from another strain.
  accessed_at: '2026-12-31T04:27:55.238053Z'
  snapshot_sha256: b78d5977c2626c8b05fd5f00d063cecc9f3b5a87d738b3faeb55810482220b26
  support: supports
- evidence_id: coq1-chain-role
  kind: authority
  reference: UniProtKB:P18900 https://rest.uniprot.org/uniprotkb/P18900.json
  locator: 'P18900, #/comments/0, #/comments/2 and #/comments/4.'
  summary: The entry assigns Coq1 to polyisoprenoid chain assembly for ubiquinone
    and places it peripherally on the matrix side of the mitochondrial inner membrane.
    The function comment gives a range of chain lengths across species.
  accessed_at: '2026-12-31T04:27:55.238053Z'
  snapshot_sha256: b78d5977c2626c8b05fd5f00d063cecc9f3b5a87d738b3faeb55810482220b26
  support: supports
- evidence_id: coq1-chain-metal
  kind: authority
  reference: UniProtKB:P18900 https://rest.uniprot.org/uniprotkb/P18900.json
  locator: 'P18900, #/comments/1/cofactors/0 and #/comments/1/note.'
  summary: UniProt lists magnesium and proposes two ions per subunit with ECO:0000250.
    This annotation rests on sequence similarity.
  accessed_at: '2026-12-31T04:27:55.238053Z'
  snapshot_sha256: b78d5977c2626c8b05fd5f00d063cecc9f3b5a87d738b3faeb55810482220b26
  support: context_only
- evidence_id: coq1-chain-in
  kind: authority
  reference: RHEA:27559 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142, 27560 substrates, 27559_L, contains3 and contains1.
  summary: Compound 4425 supplies three isopentenyl diphosphates (CHEBI:128769). Compound
    1582 supplies one (2E,6E)-farnesyl diphosphate (CHEBI:175763). These coefficients
    describe the complete elongation.
  accessed_at: '2026-12-31T04:27:55.238053Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: coq1-chain-out
  kind: authority
  reference: RHEA:27559 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142, 27560 products, 27559_R, contains1 and contains3.
  summary: The equation yields one all-trans-hexaprenyl diphosphate (compound 4469,
    CHEBI:58179) and three diphosphates (compound 2106, CHEBI:33019). The equation
    does not specify free intermediate pools.
  accessed_at: '2026-12-31T04:27:55.238053Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: coq1-chain-ipp
  kind: authority
  reference: CHEBI:128769 https://www.ebi.ac.uk/chebi/CHEBI:128769
  locator: ChEBI 255, CHEBI:128769, label, empirical formula and charge.
  summary: The five-carbon isopentenyl diphosphate ion has formula C5H9O7P2 and charge
    −3. Three such units supply the additional fifteen carbons.
  accessed_at: '2026-12-31T04:27:55.238053Z'
  snapshot_sha256: 720daf2dc4e7b2234773bedfb0b113378967cdce28d2db817473c3cdb03211d5
  support: supports
- evidence_id: coq1-chain-fpp
  kind: authority
  reference: CHEBI:175763 https://www.ebi.ac.uk/chebi/CHEBI:175763
  locator: ChEBI 255, CHEBI:175763, label, empirical formula and charge.
  summary: The 2-trans,6-trans isomer of farnesyl diphosphate has formula C15H25O7P2
    and charge −3. Together with three isopentenyl diphosphates it balances the products
    at C30H52O28P8 and total charge −12.
  accessed_at: '2026-12-31T04:27:55.238053Z'
  snapshot_sha256: 720daf2dc4e7b2234773bedfb0b113378967cdce28d2db817473c3cdb03211d5
  support: supports
- evidence_id: coq1-chain-fusion
  kind: primary_source
  reference: PMID:18540885 https://ir.lib.shimane-u.ac.jp/52614/files/255
  locator: Results on COQ1 cDNA, p. 6, and plasmid construction and expression, pp.
    15–16.
  summary: The authors sequenced COQ1 cDNA from S. cerevisiae W3031A. They expressed
    full-length Coq1 with a GST tag from pGEX-COQ1 in E. coli. KO229 carries a disruption
    of the bacterial ispB gene.
  accessed_at: '2026-12-31T04:27:55.238053Z'
  snapshot_sha256: be86cf77f4dd136f2020a19e984e13e4c4455496e1e98d6ed7310fb3c83aa6dd
  support: supports
- evidence_id: coq1-chain-assay
  kind: primary_source
  reference: PMID:18540885 https://ir.lib.shimane-u.ac.jp/52614/files/255
  locator: Materials, p. 14, synthase assay, p. 17, and Figure 7B legend, p. 26.
  summary: The crude extract assay supplied all-E-farnesyl diphosphate and radiolabeled
    isopentenyl diphosphate in the presence of magnesium. The authors hydrolyzed the
    products with acid phosphatase before separating the labeled alcohols by reversed-phase
    thin-layer chromatography.
  accessed_at: '2026-12-31T04:27:55.238053Z'
  snapshot_sha256: be86cf77f4dd136f2020a19e984e13e4c4455496e1e98d6ed7310fb3c83aa6dd
  support: supports
- evidence_id: coq1-chain-lane
  kind: primary_source
  reference: PMID:18540885 https://ir.lib.shimane-u.ac.jp/52614/files/255
  locator: Figure 7B, lanes 1, 2 and 4 on p. 33, with Results on pp. 10–11.
  summary: The main product in the KO229 extract expressing GST-Coq1 alone was the
    C30 alcohol after hydrolysis. The DH5α control gave a C40 band and DH5α expressing
    the fusion showed both. The C30 readout distinguishes chain length without measuring
    intact diphosphate.
  accessed_at: '2026-12-31T04:27:55.238053Z'
  snapshot_sha256: be86cf77f4dd136f2020a19e984e13e4c4455496e1e98d6ed7310fb3c83aa6dd
  support: supports
- evidence_id: coq1-chain-hosts
  kind: primary_source
  reference: PMID:18540885 https://ir.lib.shimane-u.ac.jp/52614/files/255
  locator: Figure 7A and 7B, legend and Results on the Coq1–Dps1 pair.
  summary: In fission yeast LA1 expressing both budding yeast Coq1 and fission yeast
    Dps1, the authors detected a C50 alcohol after hydrolysis. This mixed preparation
    differs from the single yeast protein expressed in the bacterial comparison. The
    faint C50 band is in Figure 7B lane 3, cited as Figure 8B in the Results.
  accessed_at: '2026-12-31T04:27:55.238053Z'
  snapshot_sha256: be86cf77f4dd136f2020a19e984e13e4c4455496e1e98d6ed7310fb3c83aa6dd
  support: context_only
- evidence_id: coq1-chain-mutants
  kind: primary_source
  reference: PMID:2198286 https://pubmed.ncbi.nlm.nih.gov/2198286/
  locator: Results on the mutant screen, p. 13160, compared with Figure 2B,C and its
    caption.
  summary: The Results assign C33 to loss of aromatic transfer (B) and C296 to loss
    of chain elongation with residual diprenyl product (C). The plotted profiles match
    those product descriptions. The caption labels B as C296 and C as C33. Separate
    complementation experiments distinguish the two defects.
  accessed_at: '2026-12-31T04:27:55.238053Z'
  snapshot_sha256: b848b94a613e1ec816774972443c37032aaeb15112c7c6a2415fb776ff6248c8
  support: context_only
- evidence_id: coq1-chain-restore
  kind: primary_source
  reference: PMID:2198286 https://pubmed.ncbi.nlm.nih.gov/2198286/
  locator: Figure 3A–C, Figure 4 and Results on C296-LH3 complementation, p. 13160.
  summary: The C296-LH3 membrane fraction yielded a diprenyl hydroxybenzoate. With
    the yeast genomic insert in pG3/T1, the six-unit aromatic product reappeared and
    the cells regained growth on glycerol. The authors mapped complementation to a
    fragment with a 473-residue open reading frame.
  accessed_at: '2026-12-31T04:27:55.238053Z'
  snapshot_sha256: b848b94a613e1ec816774972443c37032aaeb15112c7c6a2415fb776ff6248c8
  support: supports
- evidence_id: coq1-chain-coupled
  kind: primary_source
  reference: PMID:2198286 https://pubmed.ncbi.nlm.nih.gov/2198286/
  locator: Figure 1B,D on p. 13159 and Discussion on p. 13162.
  summary: With geranyl diphosphate and labeled 4-hydroxybenzoate, omission of isopentenyl
    diphosphate left the short product. The authors suggest coupling because they
    did not observe a triprenyl aromatic product in this experiment. They did not
    isolate a channel between the enzymes.
  accessed_at: '2026-12-31T04:27:55.238053Z'
  snapshot_sha256: b848b94a613e1ec816774972443c37032aaeb15112c7c6a2415fb776ff6248c8
  support: supports
- evidence_id: coq1-chain-second
  kind: primary_source
  reference: PMID:1740455 https://pubmed.ncbi.nlm.nih.gov/1740455/
  locator: Figure 5A–C and Results on the C33 transformant, p. 4132.
  summary: Wild-type mitochondrial membranes gave two labeled aromatic products. C33-U1
    lacked both peaks. C33-U1/ST4 carrying the COQ2 fragment recovered both. The separate
    short-chain product distinguishes aromatic transfer from the requirement for chain
    elongation.
  accessed_at: '2026-12-31T04:27:55.238053Z'
  snapshot_sha256: a709855410e25cfb230f435c01002e0177815302f1bae6ec972757e2e4bd9d71
  support: supports
- evidence_id: coq1-chain-fraction
  kind: primary_source
  reference: PMID:15548532 https://doi.org/10.1074/jbc.M411527200
  locator: Figure 3a,b, p. 2678, fractionation and marker immunoblots.
  summary: Coq1 followed purified yeast mitochondria. After swelling and sonication,
    it remained in the membrane pellet with cytochrome c1. Cytochrome b2 entered the
    intermembrane space fraction and the soluble matrix marker Hsp60 entered the supernatant.
  accessed_at: '2026-12-31T04:27:55.238053Z'
  snapshot_sha256: ead506b532a2dc986ab5d23af7c4df2d283f50624f7d5c99a8f36f385714f49f
  support: supports
- evidence_id: coq1-chain-surface
  kind: primary_source
  reference: PMID:15548532 https://doi.org/10.1074/jbc.M411527200
  locator: Figure 3c,d and Results on submitochondrial localization, p. 2678.
  summary: Coq1 was protected from proteinase K in mitoplasts until detergent was
    added. Alkaline carbonate released Coq1 and the peripheral ATP synthase beta subunit,
    while cytochrome c1 remained in the pellet. These comparisons support a peripheral
    location facing the matrix.
  accessed_at: '2026-12-31T04:27:55.238053Z'
  snapshot_sha256: ead506b532a2dc986ab5d23af7c4df2d283f50624f7d5c99a8f36f385714f49f
  support: supports
- evidence_id: coq1-chain-loss
  kind: primary_source
  reference: PMID:15548532 https://doi.org/10.1074/jbc.M411527200
  locator: Figure 2 and Results, p. 2678, lanes W, 1, A and C.
  summary: Deleting COQ1 in W303-1A reduced mitochondrial Coq3, Coq4 and Coq6 signals
    while Coq5 persisted. The respiratory controls lacking Atp2 or Cor1 retained the
    three signals. Respiratory deficiency alone does not explain the pattern.
  accessed_at: '2026-12-31T04:27:55.238053Z'
  snapshot_sha256: ead506b532a2dc986ab5d23af7c4df2d283f50624f7d5c99a8f36f385714f49f
  support: supports
- evidence_id: coq1-chain-plasmids
  kind: primary_source
  reference: PMID:15548532 https://doi.org/10.1074/jbc.M411527200
  locator: Table II and Results, p. 2679, Figure 5, lanes sc, sH and mH, and Discussion,
    p. 2680.
  summary: The authors compared a low-copy COQ1 plasmid with low-copy and multicopy
    HA-tagged versions under the ADH1 promoter. The multicopy tagged construct increased
    Coq3, Coq4 and Coq6 signals over the low-copy tagged form. More Coq1 protein did
    not restore the complete wild-type pattern.
  accessed_at: '2026-12-31T04:27:55.238053Z'
  snapshot_sha256: ead506b532a2dc986ab5d23af7c4df2d283f50624f7d5c99a8f36f385714f49f
  support: supports
- evidence_id: coq1-chain-replace
  kind: primary_source
  reference: PMID:15548532 https://doi.org/10.1074/jbc.M411527200
  locator: Table II, Figure 5, lanes 5, 7, 8, 9 and 10, and Discussion on p. 2680.
  summary: In the coq1 deletion, alternative prenyl synthases partly restored the
    other proteins. Among these replacements, pYD11 (Q10) gave the strongest Coq3
    and Coq4 recovery and pYH7 (Q7) the strongest Coq6 recovery. The authors consider
    both the amounts and chain lengths of the lipids.
  accessed_at: '2026-12-31T04:27:55.238053Z'
  snapshot_sha256: ead506b532a2dc986ab5d23af7c4df2d283f50624f7d5c99a8f36f385714f49f
  support: supports
- evidence_id: coq1-chain-added
  kind: primary_source
  reference: PMID:15548532 https://doi.org/10.1074/jbc.M411527200
  locator: Figure 5, lanes W, Δ and Q6, pp. 2679–2680.
  summary: Supplying Q6 to the coq1 deletion increased Coq3 with little effect on
    Coq4 or Coq6. The supplementation comparison differs from replacing the missing
    synthase with one that makes another chain length.
  accessed_at: '2026-12-31T04:27:55.238053Z'
  snapshot_sha256: ead506b532a2dc986ab5d23af7c4df2d283f50624f7d5c99a8f36f385714f49f
  support: supports
- evidence_id: coq1-chain-ispb
  kind: primary_source
  reference: PMID:8765142 https://pubmed.ncbi.nlm.nih.gov/8765142/
  locator: Abstract, mitochondrial targeting of bacterial IspB in yeast with or without
    functional COQ1.
  summary: S. cerevisiae expressing targeted bacterial IspB made Q8 alongside Q6.
    In the COQ1-defective background the authors detected octaprenyl diphosphate synthase
    activity and reported only Q8. Growth on a nonfermentable carbon source recovered.
  accessed_at: '2026-12-31T04:27:55.238053Z'
  snapshot_sha256: 6aa46937784f70a28acf5fbe6c5e1ecbe2592fa8c383176380e5458abcbc49ef
  support: supports
- evidence_id: coq1-chain-range
  kind: primary_source
  reference: PMID:9708911 https://pubmed.ncbi.nlm.nih.gov/9708911/
  locator: Abstract, expression of alternate prenyl diphosphate synthases in a S.
    cerevisiae COQ1 mutant.
  summary: The replacements yielded yeast producing quinones spanning five to ten
    isoprene units. The authors report the best function for Q6 but also functional
    substitution by other lengths. Growth alone cannot identify the quinone species.
  accessed_at: '2026-12-31T04:27:55.238053Z'
  snapshot_sha256: 9c5bbd456bfa0b1326a059fe05205493f5c95181dec2ad7a8518fcccdb6671ec
  support: supports
- evidence_id: oct1-gene
  kind: authority
  reference: Entrez:853724 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&id=853724&rettype=xml
  locator: Gene 853724, Gene-track, BioSource, Gene-ref, SGD and Swiss-Prot Dbtags
    and the nested RefSeq accession versions.
  summary: The S288C gene OCT1 at YKL134C links to SGD S000001617 and UniProtKB P35999.
    Transcript NM_001179700.2 specifies NP_012788.2.
  accessed_at: '2026-12-31T10:18:21.748445Z'
  snapshot_sha256: f1763c1b0ce9da4386eb696471967e51343c21dd1abb79dff090d3fc89e6bde6
  support: supports
- evidence_id: oct1-oct
  kind: authority
  reference: UniProtKB:P35999 https://rest.uniprot.org/uniprotkb/P35999.json
  locator: P35999, genes[0], organism, sequence and UniProtKB cross-references 4,
    16 and 19.
  summary: The reviewed 772-residue precursor from S288C links YKL134C to NP_012788.2,
    GeneID 853724 and SGD S000001617. Its sequence contains histidine at position
    558.
  accessed_at: '2026-12-31T10:18:21.748445Z'
  snapshot_sha256: da153509fbacb18be8a1049587fce20133a9a28dc323829b0732c2d3449b6a76
  support: supports
- evidence_id: oct1-matrix
  kind: authority
  reference: UniProtKB:P35999 https://rest.uniprot.org/uniprotkb/P35999.json
  locator: P35999, comments[4], subcellularLocations[0], SL-0170. Compare comments[1],
    EC 3.4.24.59.
  summary: The entry places Oct1 in the mitochondrial matrix. It describes release
    of an N-terminal octapeptide during a second processing step on a subset of imported
    proteins.
  accessed_at: '2026-12-31T10:18:21.748445Z'
  snapshot_sha256: da153509fbacb18be8a1049587fce20133a9a28dc323829b0732c2d3449b6a76
  support: supports
- evidence_id: oct1-activesite
  kind: authority
  reference: UniProtKB:P35999 https://rest.uniprot.org/uniprotkb/P35999.json
  locator: P35999, features[3] and [8], position 558. Compare comments[2].
  summary: The H558R variant lacks proteolytic activity in the curated mutagenesis
    result. A sequence rule assigns His558 as a zinc ligand. The cofactor annotation
    relies on similarity. The mutation alone cannot establish the identity of the
    metal in the peptide assay.
  accessed_at: '2026-12-31T10:18:21.748445Z'
  snapshot_sha256: da153509fbacb18be8a1049587fce20133a9a28dc323829b0732c2d3449b6a76
  support: supports
- evidence_id: oct1-go
  kind: authority
  reference: GO:0034982 https://amigo.geneontology.org/amigo/term/GO:0034982
  locator: GO:0034982 and GO:0005759, rdfs:label, IAO:0000115 and ontology namespace.
  summary: Mitochondrial protein processing covers peptide cleavage of mitochondrial
    proteins. The matrix is the space enclosed by the inner membrane. These definitions
    distinguish the processing event from localization of the product.
  accessed_at: '2026-12-31T10:18:21.748445Z'
  snapshot_sha256: c4ead99109193a0ac77aac8f3b4b428b349c7bd4369fcb5c9a0b39c31664fa13
  support: supports
- evidence_id: oct1-ref5
  kind: authority
  reference: UniProtKB:P49017 https://rest.uniprot.org/uniprotkb/P49017.json
  locator: P49017, genes[0], sequence 20–35 and features[0–1], MF_03191 and PRO_0000193361.
  summary: The 307-residue Coq5 sequence has Phe23 and Lys31. A family rule predicts
    a targeting segment through residue 19 and the chain entry starts at residue 20.
    The tagged yeast preparations give different termini.
  accessed_at: '2026-12-31T10:18:21.748445Z'
  snapshot_sha256: c9d115a6dc6c0eae1f598e73cdaa02f304089097c44f15d1160592ce03a4dd04
  support: supports
- evidence_id: oct1-ref4
  kind: authority
  reference: UniProtKB:O13525 https://www.uniprot.org/uniprotkb/O13525/entry
  locator: O13525, sequence 11–26 and features[0–1], MF_03111 and PRO_0000006035.
  summary: The rule-based targeting segment of the 335-residue Coq4 precursor ends
    at 10. The entry starts the chain at 11. The best matching sequence from tagged
    yeast Coq4 starts farther into the protein at Leu22.
  accessed_at: '2026-12-31T10:18:21.748445Z'
  snapshot_sha256: 28d8cd8f948ce11859b50efec1e69ab32a3fe98e4363502453b07bb242cfa7a2
  support: supports
- evidence_id: oct1-tag
  kind: primary_source
  reference: PMID:29220658 https://pmc.ncbi.nlm.nih.gov/articles/PMC5730362/
  locator: Figure 3A–C and STAR Methods, cloning of COQ1–10 and immunoprecipitation
    for Edman sequencing.
  summary: The authors overexpressed individual C-terminal FLAG fusions from p416
    under the GPD promoter. They isolated each tagged protein from wild type and the
    oct1 deletion and sequenced the N terminus of an excised band.
  accessed_at: '2026-12-31T10:18:21.748445Z'
  snapshot_sha256: 6e62cef810de0a325013652ba766b441a9ccb97a5bb4d9c3c87bc37007cc932b
  support: supports
- evidence_id: oct1-coq4
  kind: primary_source
  reference: DOI:10.1016/j.molcel.2017.11.023 https://doi.org/10.1016/j.molcel.2017.11.023
  locator: Table S4, Edman Results, rows 8–9, columns C and G–I. Figures S3B and 3B.
  summary: The authors assign LILPA to both Coq4 bands in BY4742 and its oct1 deletion.
    Some cycles give alternative calls. The assigned sequence occurs once in the reference
    portion of the fusion, at Leu22. This experiment shows no eight-residue shift
    for Coq4.
  accessed_at: '2026-12-31T10:18:21.748445Z'
  snapshot_sha256: 2440d97a39bf9e0d51f618016d4dea22339199be37d75483a6ae80eba0e9d5f3
  support: supports
- evidence_id: oct1-coq5
  kind: primary_source
  reference: DOI:10.1016/j.molcel.2017.11.023 https://doi.org/10.1016/j.molcel.2017.11.023
  locator: Table S4, Edman Results, rows 10–11, columns C and G–I. Figures S3C and
    3C.
  summary: The best matches in tagged Coq5 start at Lys31 in BY4742 and Phe23 in the
    oct1 deletion. The calls include two unresolved cycles in wild type and one in
    the deletion. Each assigned stretch occurs once in the reference sequence. The
    intervening segment spans residues 23–30.
  accessed_at: '2026-12-31T10:18:21.748445Z'
  snapshot_sha256: 2440d97a39bf9e0d51f618016d4dea22339199be37d75483a6ae80eba0e9d5f3
  support: supports
- evidence_id: oct1-mutant
  kind: primary_source
  reference: DOI:10.1016/j.molcel.2017.11.023 https://doi.org/10.1016/j.molcel.2017.11.023
  locator: Table S4, Edman Results, row 22, columns B–D and G–I. Figure S4A–B.
  summary: The BY4742 sample contains Coq5-F23A with a C-terminal FLAG tag. Mixed
    Edman signals fit two starts, Ala23 and Lys31. The authors mark the longer form
    as primary. The sequencing table does not quantify the proportions.
  accessed_at: '2026-12-31T10:18:21.748445Z'
  snapshot_sha256: 2440d97a39bf9e0d51f618016d4dea22339199be37d75483a6ae80eba0e9d5f3
  support: supports
- evidence_id: oct1-peptides
  kind: primary_source
  reference: DOI:10.1016/j.molcel.2017.11.023 https://doi.org/10.1016/j.molcel.2017.11.023
  locator: Figure S3F, supplemental PDF p. 5, and Figure 3D. Compare P49017 residues
    23–32.
  summary: The intact peptide spans Coq5 residues 23–32. The shorter peptide starts
    at Thr24 because it lacks Phe23. Both extend through Glu32. These peptides differ
    from the full-length F23A construct used in yeast.
  accessed_at: '2026-12-31T10:18:21.748445Z'
  snapshot_sha256: 2440d97a39bf9e0d51f618016d4dea22339199be37d75483a6ae80eba0e9d5f3
  support: supports
- evidence_id: oct1-recombinant
  kind: primary_source
  reference: PMID:29220658 https://pmc.ncbi.nlm.nih.gov/articles/PMC5730362/
  locator: Figure 3D and STAR Methods, pVP68K cloning, expression and purification
    of recombinant Oct1.
  summary: The authors expressed full-length yeast Oct1 and H558R in bacteria. They
    describe TEV cleavage followed by removal of the His-MBP tag. The cloning and
    expression descriptions disagree on the tag orientation, so the final recombinant
    termini remain uncertain.
  accessed_at: '2026-12-31T10:18:21.748445Z'
  snapshot_sha256: 6e62cef810de0a325013652ba766b441a9ccb97a5bb4d9c3c87bc37007cc932b
  support: supports
- evidence_id: oct1-activity
  kind: primary_source
  reference: PMID:29220658 https://pmc.ncbi.nlm.nih.gov/articles/PMC5730362/
  locator: Figure 3D, grouped bars, and STAR Methods, fluorescence assay and subtraction
    of the no-enzyme control.
  summary: Purified Oct1 cleaved the intact Coq5 peptide more readily than the peptide
    lacking Phe23. The H558R preparation gave no positive activity above background
    with either peptide. The signal reports separation of fluorophore and quencher.
    It does not identify the cleavage bond.
  accessed_at: '2026-12-31T10:18:21.748445Z'
  snapshot_sha256: 6e62cef810de0a325013652ba766b441a9ccb97a5bb4d9c3c87bc37007cc932b
  support: supports
- evidence_id: oct1-reporter
  kind: primary_source
  reference: PMID:29220658 https://pmc.ncbi.nlm.nih.gov/articles/PMC5730362/
  locator: Figure 4A–B, anti-FLAG, Cit1 and actin panels. Compare the Coq5 processing
    results.
  summary: Both tagged Coq5 forms showed mitochondrial staining. In the separate abundance
    comparison, F23A in wild type and unmodified-sequence Coq5 in the oct1 deletion
    each gave less FLAG signal relative to actin than tagged wild-type Coq5 in the
    parent.
  accessed_at: '2026-12-31T10:18:21.748445Z'
  snapshot_sha256: 6e62cef810de0a325013652ba766b441a9ccb97a5bb4d9c3c87bc37007cc932b
  support: supports
- evidence_id: oct1-chase
  kind: primary_source
  reference: PMID:29220658 https://pmc.ncbi.nlm.nih.gov/articles/PMC5730362/
  locator: Figure 4E–F and STAR Methods, cycloheximide chase and quantification of
    Coq5 relative to VDAC.
  summary: Endogenous Coq5 declined faster without OCT1. The panel reports half-lives
    near 99 minutes in the deletion and 304 minutes in wild type. The latter estimate
    extends beyond the 180-minute series. The authors normalized each of four biological
    replicates to its own starting ratio.
  accessed_at: '2026-12-31T10:18:21.748445Z'
  snapshot_sha256: 6e62cef810de0a325013652ba766b441a9ccb97a5bb4d9c3c87bc37007cc932b
  support: supports
- evidence_id: oct1-thermal
  kind: primary_source
  reference: DOI:10.1016/j.molcel.2017.11.023 https://doi.org/10.1016/j.molcel.2017.11.023
  locator: Figure S4E and legend, supplemental PDF p. 6.
  summary: Both purified Coq5 constructs melted near 43 °C. One retained the octapeptide
    and one lacked it. Both retained a serine from tag removal. These bacterial preparations
    do not reproduce the yeast turnover measurement.
  accessed_at: '2026-12-31T10:18:21.748445Z'
  snapshot_sha256: 2440d97a39bf9e0d51f618016d4dea22339199be37d75483a6ae80eba0e9d5f3
  support: supports
- evidence_id: oct1-rescue
  kind: primary_source
  reference: PMID:29220658 https://pmc.ncbi.nlm.nih.gov/articles/PMC5730362/
  locator: Figures 4C–D and STAR Methods, COQ5 cloning, growth measurements and targeted
    lipid analysis.
  summary: F23A supported less respiratory growth than wild-type COQ5 in the coq5
    deletion. The authors specify the native-promoter p316 plasmid for growth in Figure
    4C. Its use for the lipid measurements in panel D is unclear.
  accessed_at: '2026-12-31T10:18:21.748445Z'
  snapshot_sha256: 6e62cef810de0a325013652ba766b441a9ccb97a5bb4d9c3c87bc37007cc932b
  support: supports
- evidence_id: oct1-lipids
  kind: primary_source
  reference: PMID:29220658 https://pmc.ncbi.nlm.nih.gov/articles/PMC5730362/
  locator: Figure 4D, F23A and empty vector relative to wild-type rescue, and targeted
    lipid analysis.
  summary: The F23A rescue gave lower CoQ and demethoxy-CoQ signals than wild-type
    rescue. The early prenylated hydroxybenzoate showed no comparable decrease. In
    the empty-vector control the authors marked both late lipids undetected. These
    pool measurements do not determine the redox state at methyl transfer.
  accessed_at: '2026-12-31T10:18:21.748445Z'
  snapshot_sha256: 6e62cef810de0a325013652ba766b441a9ccb97a5bb4d9c3c87bc37007cc932b
  support: supports
- evidence_id: oct1-scheme
  kind: primary_source
  reference: DOI:10.1016/j.molcel.2017.11.023 https://doi.org/10.1016/j.molcel.2017.11.023
  locator: Figure S4D, supplemental PDF p. 6, structures on either side of the question
    marks and the Coq5 arrow.
  summary: The diagram leaves the conversion of a methoxylated benzoate into the ring
    diol unresolved. It places Coq5 methylation after that gap. The depicted diol
    and the downstream lipid measurements cannot distinguish a free phenol intermediate
    from a coupled C1 reaction.
  accessed_at: '2026-12-31T10:18:21.748445Z'
  snapshot_sha256: 2440d97a39bf9e0d51f618016d4dea22339199be37d75483a6ae80eba0e9d5f3
  support: supports
- evidence_id: oct1-screen
  kind: primary_source
  reference: DOI:10.1016/j.molcel.2017.11.023 https://doi.org/10.1016/j.molcel.2017.11.023
  locator: Table S1, Strain Information, YKL134C. Column M of KO vs WT Resp, ΔLFQ
    and p-Value sheets, rows 5 and 2333.
  summary: In respiratory cultures the log2 changes on OCT1 deletion were −2.11 for
    Coq5 and +0.11 for Coq4. The respective nominal P values were 0.0094 and 0.64.
    This comparison supports lower Coq5 abundance. It cannot establish equivalence
    for Coq4.
  accessed_at: '2026-12-31T10:18:21.748445Z'
  snapshot_sha256: 2440d97a39bf9e0d51f618016d4dea22339199be37d75483a6ae80eba0e9d5f3
  support: supports
- evidence_id: oct1-screenlipids
  kind: primary_source
  reference: DOI:10.1016/j.molcel.2017.11.023 https://doi.org/10.1016/j.molcel.2017.11.023
  locator: Table S1, column M in KO vs WT Resp, ΔLFQ and p-Value sheets, rows 4091,
    4112–4113 and 4143.
  summary: Relative to wild type, the oct1 deletion gave log2 changes of +1.09 for
    4-hydroxybenzoic acid, +2.07 for HHB6 and −6.91 for Q6. Both DMQ6 cells are blank.
    They give neither a concentration nor a detection limit.
  accessed_at: '2026-12-31T10:18:21.748445Z'
  snapshot_sha256: 2440d97a39bf9e0d51f618016d4dea22339199be37d75483a6ae80eba0e9d5f3
  support: supports
- evidence_id: oct1-condition
  kind: primary_source
  reference: DOI:10.1016/j.molcel.2017.11.023 https://doi.org/10.1016/j.molcel.2017.11.023
  locator: Table S1, column M in KO vs WT Ferm, ΔLFQ and p-Value sheets, rows 4, 2104,
    3922–3923 and 3953. Compare the respiratory sheets.
  summary: With fermentation the log2 changes for Coq5, HHB6 and Q6 were −0.79, +0.64
    and −3.14. The DMQ6 entries are blank. The changes for the three measured species
    are smaller in magnitude than in respiratory cultures.
  accessed_at: '2026-12-31T10:18:21.748445Z'
  snapshot_sha256: 2440d97a39bf9e0d51f618016d4dea22339199be37d75483a6ae80eba0e9d5f3
  support: supports
- evidence_id: oct1-hhb
  kind: primary_source
  reference: PMID:29220658 https://pmc.ncbi.nlm.nih.gov/articles/PMC5730362/
  locator: Figure 2D–H and corresponding description of the Δoct1 strain. Compare
    Figure 4D.
  summary: In the deletion screen the authors identify HHB as 3-hexaprenyl-4-hydroxybenzoate.
    It accumulated when OCT1 was absent while Q6 decreased. A change in the pool can
    reflect altered consumption or synthesis. The screen does not show Oct1 acting
    on HHB.
  accessed_at: '2026-12-31T10:18:21.748445Z'
  snapshot_sha256: 6e62cef810de0a325013652ba766b441a9ccb97a5bb4d9c3c87bc37007cc932b
  support: supports
- evidence_id: ermes-mdm10
  kind: authority
  reference: UniProtKB:P18409 https://www.uniprot.org/uniprotkb/P18409/entry
  locator: '#/results/478/primaryAccession, organism/taxonId, proteinDescription/recommendedName
    and uniProtKBCrossReferences/0.'
  summary: The reviewed yeast entry P18409 identifies MDM10 (Mitochondrial distribution
    and morphology protein 10, SGD:S000000008) in S288C, taxon 559292. This entry
    supplies a reference identity for the protein. The W303 measurements concern the
    strains in the cited experiments.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: 1378282d22c5518215707964664b55946f468ba74a227a6ea1bbf27db69ddbc4
  support: supports
- evidence_id: ermes-mdm12
  kind: authority
  reference: UniProtKB:Q92328 https://www.uniprot.org/uniprotkb/Q92328/entry
  locator: '#/results/3177/primaryAccession, organism/taxonId, proteinDescription/recommendedName
    and uniProtKBCrossReferences/0.'
  summary: The reviewed yeast entry Q92328 identifies MDM12 (Mitochondrial distribution
    and morphology protein 12, SGD:S000005369) in S288C, taxon 559292. This entry
    supplies a reference identity for the protein. The W303 measurements concern the
    strains in the cited experiments.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: 1378282d22c5518215707964664b55946f468ba74a227a6ea1bbf27db69ddbc4
  support: supports
- evidence_id: ermes-mdm34
  kind: authority
  reference: UniProtKB:P53083 https://www.uniprot.org/uniprotkb/P53083/entry
  locator: '#/results/2109/primaryAccession, organism/taxonId, proteinDescription/recommendedName
    and uniProtKBCrossReferences/0.'
  summary: The reviewed yeast entry P53083 identifies MDM34 (Mitochondrial distribution
    and morphology protein 34, SGD:S000003187) in S288C, taxon 559292. This entry
    supplies a reference identity for the protein. The W303 measurements concern the
    strains in the cited experiments.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: 1378282d22c5518215707964664b55946f468ba74a227a6ea1bbf27db69ddbc4
  support: supports
- evidence_id: ermes-mmm1
  kind: authority
  reference: UniProtKB:P41800 https://www.uniprot.org/uniprotkb/P41800/entry
  locator: '#/results/1808/primaryAccession, organism/taxonId, proteinDescription/recommendedName
    and uniProtKBCrossReferences/0.'
  summary: The reviewed yeast entry P41800 identifies MMM1 (Maintenance of mitochondrial
    morphology protein 1, SGD:S000003929) in S288C, taxon 559292. This entry supplies
    a reference identity for the protein. The W303 measurements concern the strains
    in the cited experiments.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: 1378282d22c5518215707964664b55946f468ba74a227a6ea1bbf27db69ddbc4
  support: supports
- evidence_id: ermes-positions
  kind: authority
  reference: UniProtKB:Q08058 https://www.uniprot.org/uniprotkb/Q08058/entry
  locator: '#/primaryAccession, genes/0, organism/taxonId and sequence/value, counting
    the initiating methionine as residue 1.'
  summary: The S288C Coq10 sequence has Leu96, Arg147 and Asn149. The experimental
    names refer to substitutions at these positions. This check does not establish
    full sequence identity in W303.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: dffae4337849ded693f6287a99f1c0687f377a4f5b12e6c2dde5603d076ee817
  support: supports
- evidence_id: ermes-early
  kind: primary_source
  reference: PMID:23270816 https://pubmed.ncbi.nlm.nih.gov/23270816/
  locator: Table 1, W303ΔCOQ10 and PG140/ST3. Figures 8 and 9, early growth and plasmid
    comparisons.
  summary: The W303 deletion used coq10::HIS3. It reduced early ring incorporation
    from 4-hydroxybenzoate into Q6. A multicopy COQ10 plasmid improved incorporation
    over the empty vector. Mdm12 abundance was not the readout in these experiments.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: 729605ec4e417c8d62eb56f8a5872bbe36a4dfdef4b4e00e8a2e4eedf91cdc3d
  support: supports
- evidence_id: ermes-alleles
  kind: primary_source
  reference: PMID:32205446 https://pubmed.ncbi.nlm.nih.gov/32205446/
  locator: Table 1, W303 and BY4742 rows for the COQ10 single and COQ10 COQ11 double
    deletions.
  summary: The W303 single and double deletions used coq10::HIS3. Table 1 lists coq10::KanMX4
    for the BY4742 single deletion and coq10::HIS3 for its double deletion. The marker
    must be checked separately for each comparison.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: 00158aca7468b59b21a70a372d97406ebd9428e027ec51370e884e3b8f00010e
  support: supports
- evidence_id: ermes-cassette
  kind: primary_source
  reference: PMID:39343004 https://pmc.ncbi.nlm.nih.gov/articles/PMC11541779/
  locator: Table 1 and Experimental procedures, Yeast strains and growth medium. Figure
    5A–C and accompanying Results.
  summary: In the W303 coq10::HIS3 strain the authors detected abnormal transcripts
    overlapping the adjacent MDM12 region. Total MDM12 read counts showed no significant
    difference. Interference from the marker is a proposed explanation for the protein
    change. The mapping experiment did not test every deletion cassette.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: d3349eaf07dd3db7e9ae078d657dc835777640b61ab39e48d14e5d8fb2a0b893
  support: supports
- evidence_id: ermes-loss
  kind: primary_source
  reference: PMID:39343004 https://pmc.ncbi.nlm.nih.gov/articles/PMC11541779/
  locator: Figure 2A–D, W303 crude mitochondria. Compare Figure 4A–D, including the
    p values in D.
  summary: The COQ10 deletion lowered Mdm12 and Mmm1 relative to Mdh1 in Figure 2.
    Both remained low in the double deletion with COQ11. Mdm10 was preserved. In Figure
    4D the two deletion means for Mdm12 were again below wild type, but the indicated
    comparisons both had p = 0.1.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: d3349eaf07dd3db7e9ae078d657dc835777640b61ab39e48d14e5d8fb2a0b893
  support: supports
- evidence_id: ermes-constructs
  kind: primary_source
  reference: PMID:39343004 https://pmc.ncbi.nlm.nih.gov/articles/PMC11541779/
  locator: Table 1 and Results on Figure 3A–C, chromosomal alleles. Figure 4A–F, W303.
  summary: The authors compared chromosomal L96S and a double stop at Arg147 and Asn149,
    abbreviated R147*. Both retained Mdm12, Mmm1 and Mdm10 near control levels. L96S
    gave a reduced Coq10 band. The blot did not detect Coq10 in R147*. These blots
    measure abundance of three ERMES proteins, without demonstrating intact tether
    function.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: d3349eaf07dd3db7e9ae078d657dc835777640b61ab39e48d14e5d8fb2a0b893
  support: supports
- evidence_id: ermes-readthrough
  kind: primary_source
  reference: PMID:39343004 https://pmc.ncbi.nlm.nih.gov/articles/PMC11541779/
  locator: Figures 4E–F and 5A–C. Compare the Results discussion of premature stops.
  summary: R147* retained roughly half the wild-type COQ10 transcript signal but lacked
    a detectable Coq10 band. L96S retained transcript counts near wild type. Protein
    turnover and the activity of a possible undetected fragment remain uncertain.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: d3349eaf07dd3db7e9ae078d657dc835777640b61ab39e48d14e5d8fb2a0b893
  support: supports
- evidence_id: ermes-plates
  kind: primary_source
  reference: PMID:39343004 https://pmc.ncbi.nlm.nih.gov/articles/PMC11541779/
  locator: Figure 6, W303 and BY4742 on dextrose and glycerol. Table 1 and Results
    on respiratory growth.
  summary: The deletion, L96S and R147* all impaired growth on glycerol. Removing
    COQ11 improved respiratory growth in each case in both genetic backgrounds. Plate
    growth does not measure the rate of Q6 formation.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: d3349eaf07dd3db7e9ae078d657dc835777640b61ab39e48d14e5d8fb2a0b893
  support: supports
- evidence_id: ermes-tracer
  kind: primary_source
  reference: PMID:39343004 https://pmc.ncbi.nlm.nih.gov/articles/PMC11541779/
  locator: Figure 7A–C and Experimental procedures, Analysis of de novo CoQ and CoQ-intermediates
    by stable isotope labeling.
  summary: The five-hour pulse in galactose medium used ring-labeled p-aminobenzoate
    (pABA). The authors measured Q6 in whole-cell extracts with a Q4 internal standard
    and benzoquinone treatment. The experiment did not trace 4-hydroxybenzoate or
    measure the mitochondrial Q6 fraction separately.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: d3349eaf07dd3db7e9ae078d657dc835777640b61ab39e48d14e5d8fb2a0b893
  support: supports
- evidence_id: ermes-ring
  kind: primary_source
  reference: PMID:39343004 https://pmc.ncbi.nlm.nih.gov/articles/PMC11541779/
  locator: Figure 7B–C and Results on the R147* comparison. Bars show mean and SD
    for triplicates.
  summary: The mean labeled Q6 signal in R147* exceeded the deletion mean and fell
    below wild type. R147* varied widely and Figure 7B shows no significance mark
    for that comparison with the deletion. L96S also retained detectable labeled Q6.
    The data do not demonstrate equal synthesis in R147* and wild type.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: d3349eaf07dd3db7e9ae078d657dc835777640b61ab39e48d14e5d8fb2a0b893
  support: supports
- evidence_id: ermes-double
  kind: primary_source
  reference: PMID:39343004 https://pmc.ncbi.nlm.nih.gov/articles/PMC11541779/
  locator: Figures 6 and 7B–C. Compare Figure 11, double mutants.
  summary: Despite recovery of respiratory growth after COQ11 deletion, both double
    mutants carrying a COQ10 point allele produced less labeled Q6 from pABA than
    wild type in the plotted means. Growth rescue and assembly can therefore accompany
    a low whole-cell labeling signal.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: d3349eaf07dd3db7e9ae078d657dc835777640b61ab39e48d14e5d8fb2a0b893
  support: supports
- evidence_id: ermes-paba
  kind: primary_source
  reference: PMID:39343004 https://pmc.ncbi.nlm.nih.gov/articles/PMC11541779/
  locator: Figure 8A–B, middle panels. Compare Figure 7 and Results on L96S.
  summary: With pABA the L96S mutant had a higher mean labeled hexaprenylaminobenzoate
    signal than the deletion, with p = 0.1, and a lower mean labeled DMQ6 signal.
    This early amino intermediate differs from the hydroxybenzoate product tracked
    in the other experiment.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: d3349eaf07dd3db7e9ae078d657dc835777640b61ab39e48d14e5d8fb2a0b893
  support: supports
- evidence_id: ermes-protein
  kind: primary_source
  reference: PMID:39343004 https://pmc.ncbi.nlm.nih.gov/articles/PMC11541779/
  locator: Figure 9A–C, W303 crude mitochondria. Compare Figure 4D–F.
  summary: The R147* samples had less Coq3, Coq4, Coq6, Coq7 and Coq9 per Mdh1 than
    wild type despite preserved Mdm12. Coq5 and Coq8 did not show the same reduction.
    The steady-state blots cannot separate effects on protein synthesis, import or
    degradation.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: d3349eaf07dd3db7e9ae078d657dc835777640b61ab39e48d14e5d8fb2a0b893
  support: supports
- evidence_id: ermes-l96
  kind: primary_source
  reference: PMID:39343004 https://pmc.ncbi.nlm.nih.gov/articles/PMC11541779/
  locator: Figure 9A–C and legend, especially wild-type normalization in B.
  summary: L96S gave especially low Coq4, Coq7 and Coq9 signals. The bars in B carry
    significance marks relative to wild type. In C, the corresponding double mutants
    lacking COQ11 had means near wild type. The plots do not supply a pairwise test
    for every comparison between mutant strains.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: d3349eaf07dd3db7e9ae078d657dc835777640b61ab39e48d14e5d8fb2a0b893
  support: supports
- evidence_id: ermes-rise
  kind: primary_source
  reference: PMID:39343004 https://pmc.ncbi.nlm.nih.gov/articles/PMC11541779/
  locator: Figure 10A–B, W303. The Mdh1 loading control also appears in Figure 9A.
  summary: Coq11 abundance relative to Mdh1 rose to about three times wild type in
    the deletion, about 2.7 times in L96S and about twice wild type in R147*. The
    coq11 deletion controls lacked the band. These protein measurements do not identify
    a transcriptional mechanism.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: d3349eaf07dd3db7e9ae078d657dc835777640b61ab39e48d14e5d8fb2a0b893
  support: supports
- evidence_id: ermes-native
  kind: primary_source
  reference: PMID:39343004 https://pmc.ncbi.nlm.nih.gov/articles/PMC11541779/
  locator: Figure 11 and Results on the Coq9 immunoblots after two-dimensional native
    and denaturing electrophoresis.
  summary: The authors detected Coq9 in large assemblies with R147*. The signal was
    faint in L96S and the COQ10 deletion. L96S also had very little total Coq9. The
    gel cannot identify catalytic activity, direct binding or the fraction of each
    protein engaged in assembly.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: d3349eaf07dd3db7e9ae078d657dc835777640b61ab39e48d14e5d8fb2a0b893
  support: supports
- evidence_id: ermes-native11
  kind: primary_source
  reference: PMID:39343004 https://pmc.ncbi.nlm.nih.gov/articles/PMC11541779/
  locator: Figures 9C and 11, COQ11 deletions in the L96S and R147* backgrounds.
  summary: Loss of COQ11 restored a conspicuous Coq9 signal in larger assemblies in
    L96S. Assemblies were also visible with R147* alone and with R147* plus the deletion.
    Restored immunoreactivity can reflect changes in both the amount and the distribution
    of Coq9.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: d3349eaf07dd3db7e9ae078d657dc835777640b61ab39e48d14e5d8fb2a0b893
  support: supports
- evidence_id: ermes-design
  kind: primary_source
  reference: PMID:30937424 https://pmc.ncbi.nlm.nih.gov/articles/PMC6441334/
  locator: Figures 1 and 2, legends and Results on the complex. See also Figure 3
    legend and Stable Isotope Labeling.
  summary: The authors compared W303 with separate deletions of MMM1, MDM10, MDM12
    and MDM34, which encode subunits of the ER–mitochondria encounter structure (ERMES).
    They studied cells grown on glycerol. A deletion can change mitochondrial organization
    as well as the named subunit.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: 04511f02747147a16e46076bac7826f5364cc97ca3678a705de4db15b6327549
  support: supports
- evidence_id: ermes-abundance
  kind: primary_source
  reference: PMID:30937424 https://pmc.ncbi.nlm.nih.gov/articles/PMC6441334/
  locator: Figure 1A–B and Results comparing COQ transcripts with mitochondrial Coq
    proteins.
  summary: COQ4 RNA rose in all four deletion strains. Mitochondrial immunoblots retained
    Coq4, Coq5, Coq9 and Coq10 bands in all four, including mdm12. Transcript levels
    alone do not explain the distribution of the proteins across complexes.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: 04511f02747147a16e46076bac7826f5364cc97ca3678a705de4db15b6327549
  support: supports
- evidence_id: ermes-gel
  kind: primary_source
  reference: PMID:30937424 https://pmc.ncbi.nlm.nih.gov/articles/PMC6441334/
  locator: Figure 2A–B and legend. See Results on the migration of Coq4, Coq5 and
    Coq9.
  summary: All four ERMES deletions weakened the large mitochondrial assemblies marked
    by Coq4, Coq5 and Coq9. More signal appeared in smaller species. A discrete Coq4
    spot marked by an asterisk is nonspecific. This comparison addresses migration
    after solubilization.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: 04511f02747147a16e46076bac7826f5364cc97ca3678a705de4db15b6327549
  support: supports
- evidence_id: ermes-pulse
  kind: primary_source
  reference: PMID:30937424 https://pmc.ncbi.nlm.nih.gov/articles/PMC6441334/
  locator: Stable Isotope Labeling, Lipid Extractions and Analysis, Figure 3B–G. Blue
    bars and legend.
  summary: W303 whole-cell extracts were analyzed after five hours with ring-labeled
    4-hydroxybenzoate. The blue bars report that tracer per unit of culture optical
    density. Separate red bars report pABA labeling. The authors normalized peak signals
    with an internal Q4 standard.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: 04511f02747147a16e46076bac7826f5364cc97ca3678a705de4db15b6327549
  support: supports
- evidence_id: ermes-oxidation
  kind: primary_source
  reference: PMID:30937424 https://pmc.ncbi.nlm.nih.gov/articles/PMC6441334/
  locator: Lipid Extractions and Analysis of CoQ6 and CoQ6 Intermediates. Figures
    3A and 4A–F.
  summary: The extraction procedure used benzoquinone to oxidize hydroquinones before
    mass spectrometry. Quinone signals can therefore include material that had been
    reduced in cells. Mitochondrial measurements used protein as the denominator and
    unlabeled lipids.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: 04511f02747147a16e46076bac7826f5364cc97ca3678a705de4db15b6327549
  support: supports
- evidence_id: ermes-hhb
  kind: primary_source
  reference: PMID:30937424 https://pmc.ncbi.nlm.nih.gov/articles/PMC6441334/
  locator: Figure 3A and C, blue bars. Compare Figure 4E.
  summary: Labeled hexaprenyl-hydroxybenzoate (HHB), the prenylated product of 4-hydroxybenzoate,
    rose in whole cells in all four deletions. Only the mdm34 deletion gave a marked
    increase in the separate mitochondrial HHB comparison. Label accumulation can
    reflect slower consumption as well as greater input.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: 04511f02747147a16e46076bac7826f5364cc97ca3678a705de4db15b6327549
  support: supports
- evidence_id: ermes-whole
  kind: primary_source
  reference: PMID:30937424 https://pmc.ncbi.nlm.nih.gov/articles/PMC6441334/
  locator: Figure 3B, 13C6-4HB arm, and legend. Compare the separate pABA arm.
  summary: The mean whole-cell Q6 signal from labeled 4-hydroxybenzoate rose significantly
    with loss of Mdm10, Mdm12 or Mdm34. The largest increase was in mdm12. The mmm1
    deletion lacked a significant increase. The pABA arm showed the same pattern for
    Q6.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: 04511f02747147a16e46076bac7826f5364cc97ca3678a705de4db15b6327549
  support: supports
- evidence_id: ermes-late
  kind: primary_source
  reference: PMID:30937424 https://pmc.ncbi.nlm.nih.gov/articles/PMC6441334/
  locator: Figure 3A, E and G, blue bars and legend.
  summary: Labeled DDMQ6 rose in mdm10, mdm12 and mdm34 with the 4-hydroxybenzoate
    tracer. Labeled DMQ6 rose significantly in mdm10 and mdm12. The increase in DMQ6
    seen for mdm34 with pABA was absent with the hydroxybenzoate tracer. The arrows
    in panel A leave the conversion to DDMQ6 unspecified.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: 04511f02747147a16e46076bac7826f5364cc97ca3678a705de4db15b6327549
  support: supports
- evidence_id: ermes-mito
  kind: primary_source
  reference: PMID:30937424 https://pmc.ncbi.nlm.nih.gov/articles/PMC6441334/
  locator: Figure 4A, WT and four ERMES deletions. Compare Figure 3B.
  summary: Purified mitochondria from the mmm1, mdm10 and mdm12 deletions contained
    less Q6 per unit of mitochondrial protein. The mdm34 deletion was near wild type.
    The whole-cell pulse and this steady-state comparison cannot establish export
    or identify an extramitochondrial destination.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: 04511f02747147a16e46076bac7826f5364cc97ca3678a705de4db15b6327549
  support: supports
- evidence_id: ermes-mitodmq
  kind: primary_source
  reference: PMID:30937424 https://pmc.ncbi.nlm.nih.gov/articles/PMC6441334/
  locator: Figure 4C–D, unlabeled mitochondrial lipids and legend.
  summary: DMQ6 per unit mitochondrial protein declined significantly in all four
    mutants. None of the four differences for DDMQ6 was significant. The experiment
    does not identify an immediate substrate of Coq4 or distinguish consumption from
    redistribution.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: 04511f02747147a16e46076bac7826f5364cc97ca3678a705de4db15b6327549
  support: supports
- evidence_id: ermes-foci
  kind: primary_source
  reference: PMID:30937424 https://pmc.ncbi.nlm.nih.gov/articles/PMC6441334/
  locator: Figure 5A–B and legend. Quantification uses Mdm34-mCherry puncta as the
    denominator.
  summary: The authors scored 76% of the Mdm34 puncta near Coq6-GFP and 71% near Coq9-GFP
    in separate comparisons, each with 100 Mdm34 puncta. Proximity cannot establish
    binding, transport or membership of Mdm34 in the CoQ complex.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: 04511f02747147a16e46076bac7826f5364cc97ca3678a705de4db15b6327549
  support: supports
- evidence_id: ermes-foci10
  kind: primary_source
  reference: PMID:30937424 https://pmc.ncbi.nlm.nih.gov/articles/PMC6441334/
  locator: Figure 5C–D and Results on Coq6-GFP intensity. Compare the separate measurement
    in B.
  summary: In the COQ10 deletion comparison, 67% of control Mdm34-mCherry puncta were
    near Coq6-GFP versus 41% in the mutant. Coq6-GFP was weaker in the deletion strain.
    This comparison cannot separate altered reporter detection from a change in positioning.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: 04511f02747147a16e46076bac7826f5364cc97ca3678a705de4db15b6327549
  support: supports
- evidence_id: ermes-domain
  kind: primary_source
  reference: PMID:30674579 https://pmc.ncbi.nlm.nih.gov/articles/PMC6446851/
  locator: Results, CoQ domains at ER–mitochondria contacts. Figure 7A–D, JCB_201808044_Fig7.jpg.
  summary: With endogenous Coq9-yoHalo and Tom71-yEGFP, 23.3% of mmm1-1 cells showed
    domains at room temperature versus 69.3% of controls. After two hours at 37 °C
    the corresponding values were 34.2% and 81.9%. The allele already affected mitochondrial
    morphology at room temperature.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: 81eeb8c239f9644b328ef82347bf5cdf0d922f4e88cf729173e82dfa78b8dcbe
  support: supports
- evidence_id: ermes-amount
  kind: primary_source
  reference: PMID:30674579 https://pmc.ncbi.nlm.nih.gov/articles/PMC6446851/
  locator: Figure 7E–G and legend, JCB_201808044_Fig7.jpg. Compare Results on mmm1-1.
  summary: The mmm1-1 strain accumulated the prenylated hydroxybenzoate precursor
    at both temperatures. The authors reported no significant difference in total
    CoQ. Each temperature had its own wild-type normalization and the lipid panels
    show two independent experiments.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: 81eeb8c239f9644b328ef82347bf5cdf0d922f4e88cf729173e82dfa78b8dcbe
  support: supports
- evidence_id: ermes-dd
  kind: authority
  reference: CHEBI:27752 https://www.ebi.ac.uk/chebi/CHEBI:27752
  locator: '#/selected_rows/CHEBI:27752 and #/selected_rows/CHEBI:61472, labels, charge
    and generalized empirical formula.'
  summary: ChEBI distinguishes the quinone CHEBI:27752 from its reduced partner CHEBI:61472.
    The neutral formulas are C37H54O3 and C37H56O3, respectively. The reduced molecule
    carries two additional hydrogen atoms.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: 4abe783f920ac71b24bcf98a430a0b671d6096bb96c88f26f399b948ba50eba6
  support: supports
- evidence_id: ermes-dm
  kind: authority
  reference: CHEBI:28711 https://www.ebi.ac.uk/chebi/CHEBI:28711
  locator: '#/selected_rows/CHEBI:28711 and #/selected_rows/CHEBI:61473, labels, charge
    and generalized empirical formula.'
  summary: ChEBI distinguishes the quinone CHEBI:28711 from its reduced partner CHEBI:61473.
    The neutral formulas are C38H56O3 and C38H58O3, respectively. The reduced molecule
    carries two additional hydrogen atoms.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: 4abe783f920ac71b24bcf98a430a0b671d6096bb96c88f26f399b948ba50eba6
  support: supports
- evidence_id: ermes-qq
  kind: authority
  reference: CHEBI:52971 https://www.ebi.ac.uk/chebi/CHEBI:52971
  locator: '#/selected_rows/CHEBI:52971 and #/selected_rows/CHEBI:52970, labels, charge
    and generalized empirical formula.'
  summary: ChEBI distinguishes the quinone CHEBI:52971 from its reduced partner CHEBI:52970.
    The neutral formulas are C39H58O4 and C39H60O4, respectively. The reduced molecule
    carries two additional hydrogen atoms.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: 4abe783f920ac71b24bcf98a430a0b671d6096bb96c88f26f399b948ba50eba6
  support: supports
- evidence_id: ermes-complex
  kind: authority
  reference: GO:0110142 https://www.ebi.ac.uk/QuickGO/term/GO:0110142
  locator: '#/results/0/id, name, definition/text and aspect.'
  summary: The Gene Ontology definition includes Coq4, Coq5 and Coq9 in the eukaryotic
    ubiquinone biosynthesis complex on the matrix face of the mitochondrial inner
    membrane.
  accessed_at: '2026-12-31T15:57:53.940386Z'
  snapshot_sha256: 9d8d29a83d02b5e5838cc3a0bb11fe0d4ec84be1c38ca1ef9309a81549977fdb
  support: supports
- evidence_id: q6-ims-design
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: PMC12317151, Results Par16–Par17, Figures 1B–J and EV1, and Methods Par50.
  summary: In isolated yeast mitochondria, the authors compared APEX probes in the
    matrix and intermembrane space with a control lacking the probe. Split GFP and
    protease protection checked probe targeting. The authors captured labeled proteins
    before digestion. Inner membrane proteins can favor either probe.
  accessed_at: '2026-12-31T21:20:55.740162Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: q6-ims-stress
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: PMC12317151, Results Par19, Figures 2E–F and EV3, and Discussion Par31.
  summary: The authors report that some matrix proteins accumulate in the intermembrane
    space when cells lack Atp6 or the ATP synthase assembly factor Atp23. They examined
    the import of ribosomal protein Mrp17 in detail. The probe comparisons alone do
    not demonstrate that Coq proteins follow the same route.
  accessed_at: '2026-12-31T21:20:55.740162Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: q6-ims-key
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, Description, rows 3–4, 12–14 and 18–29. See also PMC12317151,
    Methods Par54.
  summary: MR10 lacks ATP6 and is compared with MR6. The atp23 deletion has a separate
    WT comparison. Su9 marks the matrix probe, IMS the intermembrane space probe.
    The difference in mean log2 signal is reported in the order given on each sheet.
    The paper describes adjustment for multiple testing.
  accessed_at: '2026-12-31T21:20:55.740162Z'
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
- evidence_id: q6-ims-direct
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: Data availability, PRIDE PXD057245, txt.zip, txt/summary.txt, Experiment
    and Raw file, and txt/parameters.txt, Match between runs.
  summary: Series S1 compares atp23 with its wild type. S2 compares atp6 with its
    wild type. Each series has four runs per strain and probe condition. Matching
    was enabled. Counts of direct peptide identifications below use only the By MS/MS
    entries.
  accessed_at: '2026-12-31T21:20:55.740162Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: q6-ims-c4wt
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, Normalized signal sum row 5, A–D and AC–AN. MR6 IMS - MR6
    Su9 row 229, A–G.
  summary: Coq4 (O13525, YDR204W) favored the matrix probe in wild-type MR6. The reported
    intermembrane space minus matrix log2 difference was −4.92.
  accessed_at: '2026-12-31T21:20:55.740162Z'
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
- evidence_id: q6-ims-c4ims
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, MR10 IMS - MR6 IMS row 120 and atp23 IMS - WT IMS row 14,
    columns A–G.
  summary: The intermembrane space signal for Coq4 increased in both deletion comparisons.
    The reported log2 differences were +3.52 for loss of Atp6 and +3.50 for loss of
    Atp23. Both reported P values were below 0.001.
  accessed_at: '2026-12-31T21:20:55.740162Z'
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
- evidence_id: q6-ims-c4mat
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, MR10 Matrix - MR6 Matrix row 107 and atp23 Matrix - WT Matrix
    row 388, columns A–G.
  summary: The matrix comparison for Coq4 gave a log2 difference of −1.16 with loss
    of Atp6 (P = 0.00262) and +0.36 with loss of Atp23 (P = 0.304). These are comparisons
    within one probe type. They do not measure the fraction of protein in each compartment.
  accessed_at: '2026-12-31T21:20:55.740162Z'
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
- evidence_id: q6-ims-c6wt
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, Normalized signal sum row 1056, A–D and AC–AN. MR6 IMS - MR6
    Su9 row 89, A–G.
  summary: Coq6 (P53318, YGR255C) favored the matrix probe in wild-type MR6. The reported
    intermembrane space minus matrix log2 difference was −4.05.
  accessed_at: '2026-12-31T21:20:55.740162Z'
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
- evidence_id: q6-ims-c6ims
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, MR10 IMS - MR6 IMS row 38 and atp23 IMS - WT IMS row 51, columns
    A–G.
  summary: The intermembrane space signal for Coq6 increased in both deletion comparisons.
    The reported log2 differences were +3.12 for loss of Atp6 and +2.71 for loss of
    Atp23. Both reported P values were below 0.001.
  accessed_at: '2026-12-31T21:20:55.740162Z'
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
- evidence_id: q6-ims-c6mat
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, MR10 Matrix - MR6 Matrix row 291 and atp23 Matrix - WT Matrix
    row 439, columns A–G.
  summary: The matrix comparison for Coq6 gave a log2 difference of −0.63 with loss
    of Atp6 (P = 0.0734) and +0.28 with loss of Atp23 (P = 0.407). These are comparisons
    within one probe type. They do not measure the fraction of protein in each compartment.
  accessed_at: '2026-12-31T21:20:55.740162Z'
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
- evidence_id: q6-ims-arwt
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, Normalized signal sum row 963, A–D and AC–AN. MR6 IMS - MR6
    Su9 row 65, A–G.
  summary: Arh1 (P48360, YDR376W) favored the matrix probe in wild-type MR6. The reported
    intermembrane space minus matrix log2 difference was −6.38.
  accessed_at: '2026-12-31T21:20:55.740162Z'
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
- evidence_id: q6-ims-arims
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, MR10 IMS - MR6 IMS row 85 and atp23 IMS - WT IMS row 34, columns
    A–G.
  summary: The intermembrane space signal for Arh1 increased in both deletion comparisons.
    The reported log2 differences were +3.66 for loss of Atp6 and +3.75 for loss of
    Atp23. Both reported P values were below 0.001.
  accessed_at: '2026-12-31T21:20:55.740162Z'
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
- evidence_id: q6-ims-armat
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, MR10 Matrix - MR6 Matrix row 187 and atp23 Matrix - WT Matrix
    row 176, columns A–G.
  summary: The matrix comparison for Arh1 gave a log2 difference of −1.09 with loss
    of Atp6 (P = 0.0187) and +0.87 with loss of Atp23 (P = 0.0558). These are comparisons
    within one probe type. They do not measure the fraction of protein in each compartment.
  accessed_at: '2026-12-31T21:20:55.740162Z'
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
- evidence_id: q6-ims-yawt
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, Normalized signal sum row 1381, A–D and AC–AN. MR6 IMS - MR6
    Su9 row 149, A–G.
  summary: Yah1 (Q12184, YPL252C) favored the matrix probe in wild-type MR6. The reported
    intermembrane space minus matrix log2 difference was −4.49.
  accessed_at: '2026-12-31T21:20:55.740162Z'
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
- evidence_id: q6-ims-yaims
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, MR10 IMS - MR6 IMS row 182 and atp23 IMS - WT IMS row 201,
    columns A–G.
  summary: The intermembrane space signal for Yah1 increased in both deletion comparisons.
    The reported log2 differences were +2.11 for loss of Atp6 and +1.92 for loss of
    Atp23. Both reported P values were below 0.001.
  accessed_at: '2026-12-31T21:20:55.740162Z'
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
- evidence_id: q6-ims-yamat
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, MR10 Matrix - MR6 Matrix row 537 and atp23 Matrix - WT Matrix
    row 584, columns A–G.
  summary: The matrix comparison for Yah1 gave a log2 difference of −0.31 with loss
    of Atp6 (P = 0.478) and −0.17 with loss of Atp23 (P = 0.697). These are comparisons
    within one probe type. They do not measure the fraction of protein in each compartment.
  accessed_at: '2026-12-31T21:20:55.740162Z'
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
- evidence_id: q6-ims-missing
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, Normalized signal sum, rows 5, 963 and 1056, MR6IMS, MR10IMS,
    WTIMS and atp23IMS columns.
  summary: Only one of four MR6 intermembrane space values is numeric for Coq4 and
    two for Arh1. All four are numeric for Coq6. The other three groups have four
    values each for all three proteins. The reported contrasts cannot all be reconstructed
    by dropping missing values.
  accessed_at: '2026-12-31T21:20:55.740162Z'
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
- evidence_id: q6-ims-c4pep
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: PRIDE PXD057245, txt.zip, txt/proteinGroups.txt line 68 and txt/peptides.txt
    group 66, Identification type, IMS and mock columns.
  summary: All 22 Coq4 peptide assignments match O13525. Direct identifications per
    intermembrane space run were 13, 12, 11 and 7 in the atp23 deletion versus 1,
    0, 1 and 2 in its control. The atp6 deletion gave 8, 7, 7 and 7 versus 1, 1, 1
    and 2. No mock run yielded a direct identification.
  accessed_at: '2026-12-31T21:20:55.740162Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: q6-ims-c6pep
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: PRIDE PXD057245, txt.zip, txt/proteinGroups.txt line 1561 and txt/peptides.txt
    group 1559, Identification type, IMS and mock columns.
  summary: All 34 Coq6 peptide assignments match P53318. Direct identifications per
    intermembrane space run ranged from 13 to 21 without Atp23 and 2 to 5 in its control.
    Without Atp6 the range was 11 to 18 versus 2 to 9. Each mock run gave at most
    one direct identification.
  accessed_at: '2026-12-31T21:20:55.740162Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: q6-ims-quant
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: PRIDE PXD057245, txt.zip, txt/proteinGroups.txt, LFQ intensity columns
    for IMS in both series, lines 68 and 1561. Compare Dataset EV1, Normalized signal
    sum, rows 5 and 1056.
  summary: Every positive Coq4 and Coq6 intermembrane space intensity in each mutant
    exceeds all positive values in its own control in both analyses. The sets of quantified
    values differ. For example, the search has one positive S1 wild-type value for
    Coq4, whereas the workbook has four WTIMS values.
  accessed_at: '2026-12-31T21:20:55.740162Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: q6-ims-yamock
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, Normalized signal sum, row 1381, mock columns E–H, Q–T, AC–AF
    and AO–AR.
  summary: Yah1 had a numeric signal without either APEX reporter in four of four
    atp23 samples and three of four MR10 samples. Both wild-type mock groups have
    NA in every replicate. Mutant recovery therefore includes a contribution that
    can occur without the intermembrane space probe.
  accessed_at: '2026-12-31T21:20:55.740162Z'
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
- evidence_id: q6-ims-yapep
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: PRIDE PXD057245, txt.zip, txt/proteinGroups.txt line 2052 and txt/peptides.txt
    group 2050, Identification type columns in both series.
  summary: Only four unique peptides represent Yah1. All eight mutant mock runs gave
    direct identifications and one atp6 intermembrane space run gave none. The search
    output and the normalized protein table use different criteria for detection.
  accessed_at: '2026-12-31T21:20:55.740162Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: q6-ims-proteinGroups
  kind: primary_source
  reference: PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245
  locator: txt.zip, txt/proteinGroups.txt lines 68, 1424, 1561 and 2052. Protein IDs,
    Unique peptides and LFQ intensity columns.
  summary: The groups contain one accession each. The search reports 22 unique peptides
    for Coq4, 45 for Arh1, 34 for Coq6 and four for Yah1. The two sets of positive
    Coq4 intensities in wild-type intermembrane space samples differ from the quantified
    values in Dataset EV1. I did not substitute one table for the other.
  accessed_at: '2026-12-31T21:20:55.740162Z'
  snapshot_sha256: c7259cf8cba97866fe0c0514c9d0f6a174025360a40b274a73879cf21b015c75
  support: supports
- evidence_id: q6-ims-peptides
  kind: primary_source
  reference: PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245
  locator: txt.zip, txt/peptides.txt, groups 66, 1422, 1559 and 2050. Sequence, Start
    position, End position and Identification type.
  summary: All 105 assignments match the reviewed sequences. The earliest Coq4 match
    begins at residue 43, after the Leu22 start found by sequencing a tagged protein.
    The earliest Coq6 peptide starts at 27. Neither position locates a cleavage site
    or shows that a particular segment carried the APEX label.
  accessed_at: '2026-12-31T21:20:55.740162Z'
  snapshot_sha256: 1c9a90530e0e5352da4f976f4a7ed9936eb3aa89f25c41e8ec58baa03fbf5d21
  support: supports
- evidence_id: q6-ims-summary
  kind: primary_source
  reference: PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245
  locator: txt.zip, txt/summary.txt, Raw file and Experiment columns.
  summary: There are 48 runs in the comparison. S1 contains atp23 and its wild-type
    samples and S2 contains atp6 and its wild-type samples. Each set contains a matrix
    probe, an intermembrane space probe and a control without a reporter. I compared
    conditions within the deposited series.
  accessed_at: '2026-12-31T21:20:55.740162Z'
  snapshot_sha256: 2f4eb5f748b158348196b530f6040a9ac4148a45b470cfbb80cef933fbff1563
  support: supports
- evidence_id: q6-ims-parameters
  kind: primary_source
  reference: PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245
  locator: txt.zip, txt/parameters.txt, Match between runs. Compare txt/peptides.txt,
    Identification type columns.
  summary: Matching between runs was enabled. I counted only assignments with tandem
    mass spectra in the specified run. A peptide can meet this criterion without a
    positive protein intensity, and the two measures cannot substitute for one another.
  accessed_at: '2026-12-31T21:20:55.740162Z'
  snapshot_sha256: 2af280327bf287109488cd2ea531b62e0e13d55b996175c0cc92bf71a6143b0f
  support: supports
- evidence_id: q6-ims-yah1-span
  kind: primary_source
  reference: PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245
  locator: txt.zip, txt/peptides.txt line 13348, peptide 13346, group 2050. Compare
    Q12184 and the construct in PMID:38141230, p. 9.
  summary: Residues 54–62 of Yah1 occurred by direct identification in three S1 and
    four S2 wild-type matrix runs. This interval occurs once in Q12184. It contains
    four residues omitted by the reported 1–57 deletion in the electron transfer experiment.
    Recovery of the peptide does not locate the native N terminus.
  accessed_at: '2026-12-31T21:20:55.740162Z'
  snapshot_sha256: 1c9a90530e0e5352da4f976f4a7ed9936eb3aa89f25c41e8ec58baa03fbf5d21
  support: supports
- evidence_id: q6-ims-yah1-transit
  kind: database
  reference: UniProtKB:Q12184 https://www.uniprot.org/uniprotkb/Q12184/entry
  locator: 'Reviewed entry 185, sequence version 1, #/features/0 and #/features/1,
    with #/sequence.'
  summary: The 172-residue yeast reference predicts a targeting segment at residues
    1–16 and a chain from 17 onward. This prediction and the experimental deletion
    of residues 1–57 have different boundaries. The peptide at 54–62 cannot establish
    processing after position 16.
  accessed_at: '2026-12-31T21:20:55.740162Z'
  snapshot_sha256: 734f1aa1b74cdfbbe9c13d05ff553bd405cb258a41e05347037a25fb042ddc18
  support: context_only
- evidence_id: q6-bypass-va
  kind: database
  reference: CHEBI:30816 https://www.ebi.ac.uk/chebi/CHEBI:30816
  locator: ChEBI 255, CHEBI:30816. See also the separate anion CHEBI:16632.
  summary: Vanillic acid is 4-hydroxy-3-methoxybenzoic acid, C8H8O4, charge zero.
    The acid node denotes the supplement. The experiment does not establish its protonation
    state at the enzyme.
  accessed_at: '2027-01-01T06:28:30.284692Z'
  snapshot_sha256: f60fe62f9865923292b593937346894fc6b6e4cd412eff74e087170c33c29941
  support: supports
- evidence_id: q6-bypass-dh
  kind: database
  reference: CHEBI:36062 https://www.ebi.ac.uk/chebi/CHEBI:36062
  locator: ChEBI 255, CHEBI:36062, name, structure, charge and formula. Compare CHEBI:36241.
  summary: 3,4-Dihydroxybenzoic acid has two neighboring hydroxyl groups and formula
    C7H6O4. This neutral structure denotes the material added to the medium. Its anion
    has one fewer hydrogen.
  accessed_at: '2027-01-01T06:28:30.284692Z'
  snapshot_sha256: f60fe62f9865923292b593937346894fc6b6e4cd412eff74e087170c33c29941
  support: supports
- evidence_id: q6-bypass-hb
  kind: database
  reference: CHEBI:30763 https://www.ebi.ac.uk/chebi/CHEBI:30763
  locator: ChEBI 255, CHEBI:30763 and CHEBI:17879, name, charge, structure and formula.
  summary: The added 4-hydroxybenzoic acid is C7H6O3. The 4-hydroxybenzoate represented
    in the prenylation equation is C7H5O3 with charge −1. These entries distinguish
    a medium ingredient from a reaction participant.
  accessed_at: '2027-01-01T06:28:30.284692Z'
  snapshot_sha256: f60fe62f9865923292b593937346894fc6b6e4cd412eff74e087170c33c29941
  support: supports
- evidence_id: q6-bypass-background
  kind: primary_source
  reference: PMID:21944752 https://europepmc.org/article/MED/21944752
  locator: Table S1, Δcoq6 row. Figure 3A and B, transformants and media.
  summary: The COQ6 deletion carries kanMX4 in a MATα strain with lys2Δ0. The authors
    supplied Coq8 on an episomal vector. A separate transformant expressed Coq6 G386A
    N388D from a centromeric vector. The two strains differ in whether Coq6 protein
    can be present.
  accessed_at: '2027-01-01T06:28:30.284692Z'
  snapshot_sha256: 781082b10ca06d0c9e76fe494aab4c9f55e0e8720337bab27b561975523132dd
  support: supports
- evidence_id: q6-bypass-structure
  kind: primary_source
  reference: PMID:21944752 https://europepmc.org/article/MED/21944752
  locator: Figure S3A and Results on bypass of the C5 hydroxylation defect.
  summary: The three precursors retain the carboxyl group. At the site called C5 in
    the pathway, 4-hydroxybenzoic acid lacks a substituent, 3,4-dihydroxybenzoic acid
    carries a hydroxyl and vanillic acid carries a methoxy group.
  accessed_at: '2027-01-01T06:28:30.284692Z'
  snapshot_sha256: 781082b10ca06d0c9e76fe494aab4c9f55e0e8720337bab27b561975523132dd
  support: supports
- evidence_id: q6-bypass-dose
  kind: primary_source
  reference: PMID:21944752 https://europepmc.org/article/MED/21944752
  locator: Figure 3A, HPLC with electrochemical detection. Compare the four traces
    from 4 mg of cells each.
  summary: In Δcoq6 cells with extra Coq8, 0.5 mM vanillic acid gave a larger Q6 peak
    than 0.1 mM. At 0.1 mM, 4-hydroxybenzoic acid gave a peak assigned to 4-HP and
    para-aminobenzoic acid gave 4-AP. Neither control showed the corresponding Q6
    peak.
  accessed_at: '2027-01-01T06:28:30.284692Z'
  snapshot_sha256: 781082b10ca06d0c9e76fe494aab4c9f55e0e8720337bab27b561975523132dd
  support: supports
- evidence_id: q6-bypass-vec
  kind: primary_source
  reference: PMID:21944752 https://europepmc.org/article/MED/21944752
  locator: Figure S3B and legend, vector traces. Compare Figure 3A at 0.5 mM vanillic
    acid.
  summary: With empty vector, the deletion gave no visible Q6 peak with or without
    0.5 mM vanillic acid. The vector traces represent 8 mg of cells, twice the amount
    used in Figure 3A. The top trace in S3B with extra Coq8 used a different supplement.
  accessed_at: '2027-01-01T06:28:30.284692Z'
  snapshot_sha256: 781082b10ca06d0c9e76fe494aab4c9f55e0e8720337bab27b561975523132dd
  support: supports
- evidence_id: q6-bypass-di
  kind: primary_source
  reference: PMID:21944752 https://europepmc.org/article/MED/21944752
  locator: Figure S3B and legend, upper trace. See also Figure 3B.
  summary: The 4 mg extract from Δcoq6 cells with extra Coq8 showed a Q6 peak after
    supplementation with 0.5 mM 3,4-dihydroxybenzoic acid. The comparison with vanillic
    acid in Figure 3A does not give a relative conversion rate.
  accessed_at: '2027-01-01T06:28:30.284692Z'
  snapshot_sha256: 781082b10ca06d0c9e76fe494aab4c9f55e0e8720337bab27b561975523132dd
  support: supports
- evidence_id: q6-bypass-mutant
  kind: primary_source
  reference: PMID:21944752 https://europepmc.org/article/MED/21944752
  locator: Figure S3C and legend, 3 mg extracts of the strain expressing Coq6 G386A
    N388D.
  summary: The double substitution gave a 4-HP signal without added vanillic acid.
    Q6 appeared with 0.2 mM vanillic acid and the Q6 peak increased at 0.5 mM. The
    deletion with extra Coq8 is a separate test of recovery without Coq6.
  accessed_at: '2027-01-01T06:28:30.284692Z'
  snapshot_sha256: 781082b10ca06d0c9e76fe494aab4c9f55e0e8720337bab27b561975523132dd
  support: supports
- evidence_id: q6-bypass-growth
  kind: primary_source
  reference: PMID:21944752 https://europepmc.org/article/MED/21944752
  locator: Figure 3B, row order and glucose, lactate plus glycerol, and supplemented
    plates.
  summary: All four transformants grew on glucose. The strain with extra Coq8 and
    the strain with Coq6 G386A N388D grew on lactate plus glycerol with either 1 mM
    vanillic acid or 1 mM 3,4-dihydroxybenzoic acid. The empty vector did not rescue
    respiratory growth on either plate.
  accessed_at: '2027-01-01T06:28:30.284692Z'
  snapshot_sha256: 781082b10ca06d0c9e76fe494aab4c9f55e0e8720337bab27b561975523132dd
  support: supports
- evidence_id: q6-bypass-fixed
  kind: primary_source
  reference: PMID:21944752 https://europepmc.org/article/MED/21944752
  locator: Figure 3C and legend. Black bars at 0, 1, 3, 5, 10 and 20 µM added 4-hydroxybenzoic
    acid.
  summary: With 1 mM vanillic acid and extra Coq8 in Δcoq6 cells, the Q6 peak area
    fell from above 300 to below 25 across the series. It was below 40 by 5 µM added
    4-hydroxybenzoic acid. These are visual bounds on the plotted signal with two
    replicates.
  accessed_at: '2027-01-01T06:28:30.284692Z'
  snapshot_sha256: 781082b10ca06d0c9e76fe494aab4c9f55e0e8720337bab27b561975523132dd
  support: supports
- evidence_id: q6-bypass-opposite
  kind: primary_source
  reference: PMID:21944752 https://europepmc.org/article/MED/21944752
  locator: Figure 3C, gray bars and axis. Results following Figure 3B.
  summary: The 4-HP peak area rose from near zero to about 40 as added 4-hydroxybenzoic
    acid rose from 0 to 20 µM at fixed vanillic acid. The authors propose competition
    at prenylation. They did not assay purified Coq2 in this experiment.
  accessed_at: '2027-01-01T06:28:30.284692Z'
  snapshot_sha256: 781082b10ca06d0c9e76fe494aab4c9f55e0e8720337bab27b561975523132dd
  support: supports
- evidence_id: q6-bypass-relative
  kind: primary_source
  reference: PMID:21944752 https://europepmc.org/article/MED/21944752
  locator: Figure S3D, ordinate and legend. Q4 internal standard and three replicates.
  summary: With 1 mM vanillic acid, Q6 reached about 80% of the wild-type value in
    Δcoq6 cells with extra Coq8 and about 70% in both the Gal-YAH1 and Δflx1 strains.
    Each bar compares the strain with wild type on the same medium.
  accessed_at: '2027-01-01T06:28:30.284692Z'
  snapshot_sha256: 781082b10ca06d0c9e76fe494aab4c9f55e0e8720337bab27b561975523132dd
  support: supports
- evidence_id: q6-bypass-donor
  kind: primary_source
  reference: PMID:21944752 https://europepmc.org/article/MED/21944752
  locator: Figure S4A, all six traces and legend. Results on Yah1 depletion.
  summary: Glucose-grown Gal-YAH1 cells gave Q6 peaks with either 0.1 mM vanillic
    acid or 0.1 mM 3,4-dihydroxybenzoic acid. Both vector and extra Coq8 conditions
    gave these peaks. Repressing YAH1 does not remove its coding sequence.
  accessed_at: '2027-01-01T06:28:30.284692Z'
  snapshot_sha256: 781082b10ca06d0c9e76fe494aab4c9f55e0e8720337bab27b561975523132dd
  support: supports
- evidence_id: q6-bypass-motif
  kind: database
  reference: UniProtKB:P53318 https://rest.uniprot.org/uniprotkb/P53318.json
  locator: P53318, sequence and SGD cross-reference 22.
  summary: The 479-residue S288C reference maps to SGD:S000003487. It has Gly386 and
    Asn388. A stop at Phe455 removes the final 25 residues. A stop at Met469 removes
    eleven. Both positions lie in the sequence aligned in Figure 2B of Doimo et al.
  accessed_at: '2027-01-01T06:28:30.284692Z'
  snapshot_sha256: 0b89ae2d3d74009cefb2007ec97fb08da8b6e3d1f8c4c4ba627d070e0ff5e675
  support: supports
- evidence_id: q6-bypass-y07287
  kind: primary_source
  reference: PMID:24140869 https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3898990/fullTextXML
  locator: Materials and methods, yeast strains and cloning. Figure 2B–D.
  summary: Y07287 is MATa with met15Δ0 and a kanMX4 replacement of YGR255c. The authors
    tested yeast COQ6 alleles using the endogenous promoter in Figure 2. This strain
    differs from the MATα lys2Δ0 strain used in the earlier bypass study.
  accessed_at: '2027-01-01T06:28:30.284692Z'
  snapshot_sha256: 121a94c414ec1db9e15376517d383d4d291d3e262f822fc89f0e85422d6a4a87
  support: supports
- evidence_id: q6-bypass-stop
  kind: primary_source
  reference: PMID:24140869 https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3898990/fullTextXML
  locator: Figure 2B–D, yeast constructs, growth controls and mitochondrial Q6.
  summary: The M469X bar is between 40% and 50% of the wild-type control. F455X and
    empty vector are marked undetectable. The M469X transformant grew on glycerol.
    The F455X and vector controls grew on glucose but lacked comparable glycerol growth.
  accessed_at: '2027-01-01T06:28:30.284692Z'
  snapshot_sha256: 121a94c414ec1db9e15376517d383d4d291d3e262f822fc89f0e85422d6a4a87
  support: supports
- evidence_id: q6-bypass-tail
  kind: primary_source
  reference: PMID:24140869 https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3898990/fullTextXML
  locator: Figure 2A, B and D, yeast M469X and M469_hCOQ6_461-478.
  summary: A separate construct appended the 18 residues of the human frameshift tail
    to the truncated yeast sequence. Its Q6 bar lies between 55% and 70% of control.
    The bar for this hybrid cannot be assigned to M469X alone.
  accessed_at: '2027-01-01T06:28:30.284692Z'
  snapshot_sha256: 121a94c414ec1db9e15376517d383d4d291d3e262f822fc89f0e85422d6a4a87
  support: supports
- evidence_id: q6-bypass-promoter
  kind: primary_source
  reference: PMID:24140869 https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3898990/fullTextXML
  locator: Results on yeast alleles, paragraph accompanying Figure 2.
  summary: With the strong CYC1 promoter the authors report respiratory complementation
    by every tested yeast allele except F455X. The supporting measurements are not
    shown. Figure 2D compares the endogenous promoter constructs.
  accessed_at: '2027-01-01T06:28:30.284692Z'
  snapshot_sha256: 121a94c414ec1db9e15376517d383d4d291d3e262f822fc89f0e85422d6a4a87
  support: supports
- evidence_id: q6-bypass-comparison
  kind: primary_source
  reference: PMID:24140869 https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3898990/fullTextXML
  locator: Figure 3A and B, legend and corresponding Results.
  summary: With vanillic acid the vector control lacked detectable Q6. The human isoforms
    gave about 20% and 11% of the yeast gene control in galactose with 1 mM vanillic
    acid. Panel A tests growth with 0.1 mM. Neither comparison measures turnover by
    a yeast mutant enzyme.
  accessed_at: '2027-01-01T06:28:30.284692Z'
  snapshot_sha256: 121a94c414ec1db9e15376517d383d4d291d3e262f822fc89f0e85422d6a4a87
  support: supports
- evidence_id: q6-bypass-omission
  kind: primary_source
  reference: PMID:38425362 https://europepmc.org/article/MED/38425362
  locator: Figure 6 and accompanying Results, omission of COQ6 starting with compound
    2. See Figure 1b for structures.
  summary: In the reconstructed ancestral tetrapod system, supplying the monoprenyl
    substrate of COQ3 while omitting COQ6 yielded phenol 4a without detectable diol
    4b. This bypasses the first hydroxylation in a system with one isoprene unit.
    The yeast experiment instead supplied an unprenylated acid and measured Q6.
  accessed_at: '2027-01-01T06:28:30.284692Z'
  snapshot_sha256: 9023aa31b1a902c4f382f625f94b4b45cc5d67077b705a24d0b1fb0c9bf6f6a2
  support: supports
- evidence_id: q6-bypass-proposal
  kind: primary_source
  reference: PMID:38295803 https://europepmc.org/article/MED/38295803
  locator: Discussion of Figure S4, path 2 and the unsuccessful tests with purified
    COQ4.
  summary: The authors propose that yeast Coq4 could process a substrate already methylated
    at C5 because yeast can use vanillic acid. They report unsuccessful purified-protein
    assays with substrates including polyprenyl vanillic acid from yeast extracts.
    The substrate assignment is an inference.
  accessed_at: '2027-01-01T06:28:30.284692Z'
  snapshot_sha256: fb98a3f28ff2106d97a593225199ff5fdf50332e77fe90e21cea98644a98d4fa
  support: supports
- evidence_id: q6-bypass-doimo2
  kind: primary_source
  reference: PMID:24140869 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/bb4e/3898990/607b06d2d95a/gr2.jpg
  locator: Doimo et al., Figure 2A–D. Compare the yeast sequences, paired dilution
    series and Q6 bars under the yeast promoter.
  summary: The F455X and M469X stops have different effects. The hybrid column precedes
    the M469X column in panel D and has a higher bar. I used the labeled control scale
    to bracket the values.
  accessed_at: '2027-01-01T06:28:30.284692Z'
  snapshot_sha256: 4c7349bd82b9709b476841a87ed2b17024a8c7335a21d8ea1a9b1f0b3572c61d
  support: supports
- evidence_id: q6-bypass-doimo3
  kind: primary_source
  reference: PMID:24140869 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/bb4e/3898990/5453a9a10a2e/gr3.jpg
  locator: Doimo et al., Figure 3A–C. Compare yeast COQ6, human isoforms and empty
    vector in panels A and B.
  summary: In galactose with vanillic acid, the yeast gene defines the 100% Q6 reference.
    The empty vector is marked undetectable. Panel C tests growth of human alleles
    in the yeast host. It cannot establish a yeast variant’s catalytic rate.
  accessed_at: '2027-01-01T06:28:30.284692Z'
  snapshot_sha256: 55f359bb82da4a03e335fc5a214a17b2bb17446dee27eb8862a116f99ea74099
  support: supports
- evidence_id: q6-geranyl-trace
  kind: primary_source
  reference: DOI:10.64898/2026.11.29.768455 https://doi.org/10.64898/2026.11.29.768455
  locator: Version 1 main PDF, printed p. 31, Figure 5G, bottom trace and GHQ standard.
    See Results lines 311–319.
  summary: The ScCOQ4 extract with 3-geranyl-4-hydroxybenzoic acid gave a small peak
    near 4.7 min in the m/z 247 channel, aligned with geranylhydroquinone. The panel
    does not show the m/z 231 geranylphenol channel or an empty-vector trace for this
    comparison.
  accessed_at: '2027-01-01T13:17:46.895994Z'
  snapshot_sha256: 2138c38ac58b457f8cff522f5f59360097540c4c22c371a0a225f622e5786e16
  support: supports
- evidence_id: q6-geranyl-extract
  kind: primary_source
  reference: DOI:10.64898/2026.11.29.768455 https://doi.org/10.64898/2026.11.29.768455
  locator: DC1, pp. 16–17, COQ4 ortholog assays. Figure S28 on p. 60, final pair of
    lanes and legend.
  summary: The authors expressed yeast Coq4 in E. coli and tested clarified crude
    extract. The gel marks whole and soluble fractions for ScCOQ4. The four-hour comparison
    used a geranyl substrate, with two isoprene units. The gel provides no normalization
    to active enzyme.
  accessed_at: '2027-01-01T13:17:46.895994Z'
  snapshot_sha256: 669dabdbb0e6eac4209d0c665c9bcd750ab2c9b2ac98889806dcb69d1e599310
  support: supports
- evidence_id: q6-geranyl-alignment
  kind: primary_source
  reference: DOI:10.64898/2026.11.29.768455 https://doi.org/10.64898/2026.11.29.768455
  locator: DC1, p. 63, Figure S31, bottom row of each sequence block. Compare UniProtKB
    O13525, sequence version 2.
  summary: The displayed ScCOQ4 sequence matches all 335 residues of the yeast reference.
    This comparison identifies the protein sequence in the alignment. It does not
    specify the donor strain or independently verify the expressed clone.
  accessed_at: '2027-01-01T13:17:46.895994Z'
  snapshot_sha256: 669dabdbb0e6eac4209d0c665c9bcd750ab2c9b2ac98889806dcb69d1e599310
  support: supports
- evidence_id: q6-geranyl-contrast
  kind: primary_source
  reference: DOI:10.64898/2026.11.29.768455 https://doi.org/10.64898/2026.11.29.768455
  locator: Version 1 main PDF, printed p. 32, Figure 6A and D. Compare the empty-vector
    and plant OpC4L traces in both ion channels.
  summary: The bacterial empty-vector extract with the geranyl acid gave a geranylphenol
    peak near 7 min. The authors also detected this compound with crude OpC4L. The
    empty-vector control lacks a comparable geranylhydroquinone peak. These controls
    concern the plant protein comparison.
  accessed_at: '2027-01-01T13:17:46.895994Z'
  snapshot_sha256: 2138c38ac58b457f8cff522f5f59360097540c4c22c371a0a225f622e5786e16
  support: supports
- evidence_id: q6-geranyl-purified
  kind: primary_source
  reference: DOI:10.64898/2026.11.29.768455 https://doi.org/10.64898/2026.11.29.768455
  locator: Version 1 main PDF, printed p. 32, Figure 6D, three bottom rows and legend.
    Results lines 388–394.
  summary: Purified plant OpC4L with treated low-mass bacterial material and NADPH
    gave a geranylhydroquinone peak without a visible geranylphenol peak. The authors
    did not show the same two-channel test for purified yeast Coq4.
  accessed_at: '2027-01-01T13:17:46.895994Z'
  snapshot_sha256: 2138c38ac58b457f8cff522f5f59360097540c4c22c371a0a225f622e5786e16
  support: supports
- evidence_id: q6-geranyl-metal
  kind: primary_source
  reference: DOI:10.64898/2026.11.29.768455 https://doi.org/10.64898/2026.11.29.768455
  locator: Version 1 main PDF, Figure 6D, four mutant rows. DC1, Figure S31, fourth
    sequence block and caption.
  summary: The four plant substitutions H128A, D129A, H132A and E144A lost the geranylhydroquinone
    signal while retaining geranylphenol. The boxed columns align those positions
    with His210, Asp211, His214 and Glu226 in yeast. The panel tests the plant protein.
  accessed_at: '2027-01-01T13:17:46.895994Z'
  snapshot_sha256: 2138c38ac58b457f8cff522f5f59360097540c4c22c371a0a225f622e5786e16
  support: supports
- evidence_id: q6-geranyl-sites
  kind: database
  reference: UniProtKB:O13525 https://www.uniprot.org/uniprotkb/O13525/entry
  locator: O13525, sequence version 2 and four zinc-binding features. Compare DC1
    Figure S31 of the COQ4-like enzyme preprint.
  summary: The sequence has His210, Asp211, His214 and Glu226. All four zinc assignments
    use the same HAMAP rule, MF_03111. The alignment places Glu226 opposite Glu144
    in the plant enzyme.
  accessed_at: '2027-01-01T13:17:46.895994Z'
  snapshot_sha256: 28d8cd8f948ce11859b50efec1e69ab32a3fe98e4363502453b07bb242cfa7a2
  support: supports
- evidence_id: q6-geranyl-allele
  kind: primary_source
  reference: PMID:19022396 https://doi.org/10.1016/j.bbalip.2008.10.006
  locator: Figure 1 and the coq4-1 sequence comparison. Compare the labeled lipid
    analysis in Figure 3 and the assembly analysis in Figures 4 and 6.
  summary: The yeast coq4-1 mutation replaces Glu226 with lysine. The mutant lost
    labeled Q6 and showed altered high-mass complexes. This allele changes the last
    predicted zinc ligand and differs from the alanine substitution in the plant experiment.
  accessed_at: '2027-01-01T13:17:46.895994Z'
  snapshot_sha256: 5a629e92d1e607fd1bbf524caa93157a8752406fca725db3145c546f66f93d9c
  support: supports
- evidence_id: q6-geranyl-units
  kind: primary_source
  reference: DOI:10.64898/2026.11.29.768455 https://doi.org/10.64898/2026.11.29.768455
  locator: Version 1 main PDF, Figures 5G and 6E, geranyl side chain and GHQ structure.
    Compare the six-unit chain in Xie et al., Figure 8B.
  summary: Geranylhydroquinone lacks a C5 methoxy group. Its side chain is four isoprene
    units shorter than that of the hexaprenyl hydroquinone in the yeast tracer study.
    Both distinctions matter when interpreting the proposal that yeast releases a
    six-unit methoxyphenol.
  accessed_at: '2027-01-01T13:17:46.895994Z'
  snapshot_sha256: 2138c38ac58b457f8cff522f5f59360097540c4c22c371a0a225f622e5786e16
  support: supports
- evidence_id: q6-geranyl-control
  kind: primary_source
  reference: PMID:22593570 https://doi.org/10.1074/jbc.M112.360354
  locator: Figure 7A and legend, p. 23578. Compare the two supplements within each
    deletion background.
  summary: Both deletions carried pFL44 for extra Coq8. The authors compared 100 µM
    vanillic acid and 100 µM 4-hydroxybenzoic acid with 4 mg of cells per trace. They
    used BY4741 for the COQ3 deletion and BY4742 for the COQ4 deletion.
  accessed_at: '2027-01-01T13:17:46.895994Z'
  snapshot_sha256: e4abc186d9c87a94f6e6a5538ef42b7551ca87955ea1510db43a27abca027db0
  support: supports
- evidence_id: q6-geranyl-dmq
  kind: primary_source
  reference: PMID:22593570 https://doi.org/10.1074/jbc.M112.360354
  locator: Figure 7A, p. 23578, DMQ6 region near 800 s. Results on early intermediates,
    pp. 23576–23577.
  summary: In yeast lacking Coq3, the trace with vanillic acid shows a distinct DMQ6
    peak near 800 s that is missing from the 4-hydroxybenzoic acid trace. Neither
    trace from yeast lacking Coq4 shows a comparable peak. Q4 marks the internal standard.
  accessed_at: '2027-01-01T13:17:46.895994Z'
  snapshot_sha256: e4abc186d9c87a94f6e6a5538ef42b7551ca87955ea1510db43a27abca027db0
  support: supports
- evidence_id: q6-geranyl-early
  kind: primary_source
  reference: PMID:22593570 https://doi.org/10.1074/jbc.M112.360354
  locator: Results, p. 23576, COQ4-deficient strains with labeled 4-hydroxybenzoate
    and the 3,4-dihydroxybenzoic acid supplement.
  summary: The authors report labeled hexaprenylhydroxybenzoate but no detectable
    labeled dihydroxy acid in Coq4-deficient yeast. They also report no detectable
    dihydroxy intermediate in the supplemented COQ4 deletion with extra Coq8. The
    paper does not display these traces.
  accessed_at: '2027-01-01T13:17:46.895994Z'
  snapshot_sha256: e4abc186d9c87a94f6e6a5538ef42b7551ca87955ea1510db43a27abca027db0
  support: supports
- evidence_id: q6-geranyl-acid
  kind: primary_source
  reference: PMID:22593570 https://doi.org/10.1074/jbc.M112.360354
  locator: Results, pp. 23576–23577, text spanning the page break after the vanillic
    acid comparison.
  summary: In the COQ4 deletion with extra Coq8 the authors report no detectable prenylation
    product of vanillic acid. Figure 7A displays the DMQ6 comparison. The predicted
    methoxylated acid lacks a separate displayed trace. Its availability to a C1 enzyme
    remains uncertain.
  accessed_at: '2027-01-01T13:17:46.895994Z'
  snapshot_sha256: e4abc186d9c87a94f6e6a5538ef42b7551ca87955ea1510db43a27abca027db0
  support: supports
- evidence_id: q6-geranyl-amino
  kind: primary_source
  reference: PMID:22593570 https://doi.org/10.1074/jbc.M112.360354
  locator: Figure 7C and legend, p. 23578, HMAB transition 576.0 to 180.0. Results
    on p. 23577.
  summary: With 4-amino-3-methoxybenzoic acid the authors detected the prenylated
    amino compound near 3 min in both coq4-1 and wild type. This result cannot diagnose
    a specific C1 block in coq4-1. The amino compound differs from the methoxylated
    hydroxy acid.
  accessed_at: '2027-01-01T13:17:46.895994Z'
  snapshot_sha256: e4abc186d9c87a94f6e6a5538ef42b7551ca87955ea1510db43a27abca027db0
  support: supports
- evidence_id: q6-geranyl-tracer
  kind: primary_source
  reference: PMID:22593570 https://doi.org/10.1074/jbc.M112.360354
  locator: Figure 8B, p. 23579, upper pair of traces. Compare the 525.4 to 129.0 transition
    at 2.66 min after ring-labeled 4-hydroxybenzoate.
  summary: The COQ6 deletion with extra Coq8 shows a peak at 2.66 min for labeled
    4-HP. The deletion without extra Coq8 lacks a comparable peak with the same labeled
    precursor. The COQ9 deletion with extra Coq8 also gives a peak at this retention
    time.
  accessed_at: '2027-01-01T13:17:46.895994Z'
  snapshot_sha256: e4abc186d9c87a94f6e6a5538ef42b7551ca87955ea1510db43a27abca027db0
  support: supports
- evidence_id: q6-geranyl-vectors
  kind: primary_source
  reference: PMID:22593570 https://doi.org/10.1074/jbc.M112.360354
  locator: Figure 8 legend, p. 23579, and Figure 5 labeling methods on p. 23576.
  summary: The tracer series in Figure 8B–E used p4HN4 for Coq8 overexpression. The
    electrochemical series in Figure 8A used pFL44 or empty vector in the BY4742 COQ9
    deletion. These are separate experiments.
  accessed_at: '2027-01-01T13:17:46.895994Z'
  snapshot_sha256: e4abc186d9c87a94f6e6a5538ef42b7551ca87955ea1510db43a27abca027db0
  support: supports
- evidence_id: q6-geranyl-isotope
  kind: primary_source
  reference: PMID:22593570 https://doi.org/10.1074/jbc.M112.360354
  locator: Figure 8B and D, p. 23579. Results on p. 23577, assignment of the later
    525.4 to 129.0 signal.
  summary: The authors attribute the peak at 2.86 min in the para-aminobenzoate series
    to the heavier isotope of labeled 4-aminophenol bearing the six-unit chain. It
    coincides with the 524.4 to 128.0 trace. The earlier 2.66 min peak identifies
    4-HP in the 4-hydroxybenzoate series.
  accessed_at: '2027-01-01T13:17:46.895994Z'
  snapshot_sha256: e4abc186d9c87a94f6e6a5538ef42b7551ca87955ea1510db43a27abca027db0
  support: supports
- evidence_id: q6-geranyl-precursors
  kind: primary_source
  reference: PMID:21944752 https://europepmc.org/article/MED/21944752
  locator: Figure 2A and B and legend, HAL manuscript pp. 29–30 and 34 of the PDF.
  summary: The 4-HP traces use 4-hydroxybenzoate in the COQ6 deletion with extra Coq8
    and in the G386A N388D comparison. The vector traces use para-aminobenzoate. These
    vector lanes cannot by themselves isolate the effect of extra Coq8 on the yield
    from 4-hydroxybenzoate.
  accessed_at: '2027-01-01T13:17:46.895994Z'
  snapshot_sha256: 781082b10ca06d0c9e76fe494aab4c9f55e0e8720337bab27b561975523132dd
  support: supports
- evidence_id: q6-geranyl-diol
  kind: database
  reference: PubChem:4561 https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/4561/property/Title,IUPACName,MolecularFormula,InChIKey/JSON
  locator: PUG REST, CID 4561, molecular formula and IUPAC name. Compare the structure
    in Xie et al., Figure 8B.
  summary: The C36H54O2 entry represents a 1,4-diol with a six-unit chain. Relative
    to geranylhydroquinone the extra four C5H8 units add 272 nominal mass units. The
    entry leaves alkene geometry unspecified.
  accessed_at: '2027-01-01T13:17:46.895994Z'
  snapshot_sha256: b9d911a9b7fe558f161a48ac27229fc4ef3cd9641eb80974d16050f00cfdb226
  support: supports
- evidence_id: q6-geranyl-vanillate
  kind: database
  reference: CHEBI:30816 https://www.ebi.ac.uk/chebi/CHEBI:30816
  locator: ChEBI 255, CHEBI:30816, name and structure. Compare the precursor labels
    in Xie et al., Figure 7A.
  summary: Vanillic acid bears a methoxy group next to the ring hydroxyl. In the yeast
    pathway numbering this is the C5 substituent. The supplemented acid lacks the
    prenyl chain of the proposed C1 substrate.
  accessed_at: '2027-01-01T13:17:46.895994Z'
  snapshot_sha256: f60fe62f9865923292b593937346894fc6b6e4cd412eff74e087170c33c29941
  support: supports
- evidence_id: q6-fd-direction
  kind: database
  reference: RHEA:20127 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea release 142 RDF, master 20125, directional reaction 20127, substrates
    and products.
  summary: Direction 20127 consumes NADPH and reduces two oxidized [2Fe-2S] ferredoxins.
    It runs from 20125_R to 20125_L. Direction 20126 runs the other way.
  accessed_at: '2027-01-01T18:19:53.514565Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: q6-fd-fdox
  kind: database
  reference: RHEA:20127 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: 20125_R, contains2, Participant_20125_compound_10000, Compound_10000 and
    its reactivePart.
  summary: Two oxidized ferredoxins enter the reaction. Each carries a [2Fe-2S] center
    with charge +2 (CHEBI:33737). The complete carrier is GENERIC:10000.
  accessed_at: '2027-01-01T18:19:53.514565Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: q6-fd-fdred
  kind: database
  reference: RHEA:20127 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: 20125_L, contains2, Participant_20125_compound_10001, Compound_10001 and
    its reactivePart.
  summary: Two reduced ferredoxins leave the reaction. Each center has charge +1 (CHEBI:33738).
    The complete carrier is GENERIC:10001.
  accessed_at: '2027-01-01T18:19:53.514565Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: q6-fd-nadph
  kind: database
  reference: RHEA:20127 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: 20125_R, contains1, Compound_3438, accession and charge.
  summary: One NADPH(4−) (CHEBI:57783) enters with the two oxidized carriers.
  accessed_at: '2027-01-01T18:19:53.514565Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: q6-fd-nadp
  kind: database
  reference: RHEA:20127 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: 20125_L, contains1, Compound_5188, accession and charge.
  summary: The product side includes one NADP(3−) (CHEBI:58349).
  accessed_at: '2027-01-01T18:19:53.514565Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: q6-fd-proton
  kind: database
  reference: RHEA:20127 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: 20125_L, contains1, Compound_3249, accession and charge.
  summary: One proton (CHEBI:15378) is released on reduction of the two carriers.
  accessed_at: '2027-01-01T18:19:53.514565Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: q6-fd-c5
  kind: database
  reference: RHEA:20361 https://www.rhea-db.org/rhea/20361
  locator: Rhea 142 RDF, 20362 substrates 20361_L and products 20361_R, contains1
    and contains2.
  summary: Hydroxylation of one hexaprenylhydroxybenzoate at C5 consumes two reduced
    ferredoxins, one dioxygen and two protons. It returns two oxidized carriers and
    releases one water with the hydroxylated acid.
  accessed_at: '2027-01-01T18:19:53.514565Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: q6-fd-c1fd
  kind: database
  reference: RHEA:81280 https://www.rhea-db.org/rhea/81280
  locator: Rhea 142 RDF, 81279_L and 81279_R, contains1 and contains2 for 81280.
  summary: In direction 81280 the methoxyphenol uses two reduced ferredoxins, one
    dioxygen and two protons. The products are the diol, two oxidized ferredoxins
    and one water.
  accessed_at: '2027-01-01T18:19:53.514565Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: q6-fd-c1net
  kind: database
  reference: RHEA:44773 https://www.rhea-db.org/rhea/44773
  locator: Rhea 142 RDF, 44772_L and 44772_R, contains1 for 44773.
  summary: This direction consumes one methoxyphenol (CHEBI:1109), NADPH, dioxygen
    and a proton. It yields the diol (CHEBI:61472), NADP⁺ and water. Each coefficient
    is one.
  accessed_at: '2027-01-01T18:19:53.514565Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: q6-fd-arh
  kind: database
  reference: UniProtKB:P48360 https://rest.uniprot.org/uniprotkb/P48360.json
  locator: '#/comments/0/texts/0 and #/comments/1/reaction, including reactionCrossReferences
    and evidences.'
  summary: The Arh1 entry proposes an electron supply role for Coq6. Its reversible
    reaction 42312 specifies adrenodoxin and refers to the study of recombinant Arh1.
  accessed_at: '2027-01-01T18:19:53.514565Z'
  snapshot_sha256: 9d55110c7c9c12e4f7e5c6c890f2740530834aa05a2d9ca545c643a2f6fd32e1
  support: supports
- evidence_id: q6-fd-model
  kind: database
  reference: UniProtKB:P53318 https://rest.uniprot.org/uniprotkb/P53318.json
  locator: '#/comments/0/texts/0, #/comments/1/reaction and #/comments/2/reaction/evidences.'
  summary: The function comment routes electrons from NADPH through Arh1 and Yah1
    to Coq6. The entry assigns ferredoxin to both ring hydroxylations. The C1 reaction
    cites the family rule MF_03193.
  accessed_at: '2027-01-01T18:19:53.514565Z'
  snapshot_sha256: 0b89ae2d3d74009cefb2007ec97fb08da8b6e3d1f8c4c4ba627d070e0ff5e675
  support: supports
- evidence_id: q6-fd-bovine
  kind: primary_source
  reference: PMID:9727014 https://pubmed.ncbi.nlm.nih.gov/9727014/
  locator: Europe PMC MED abstract, recombinant Arh1 assays and apparent Michaelis
    constants.
  summary: The cytochrome c assay supported electron transfer from NADPH and NADH
    by recombinant yeast Arh1. The abstract reports apparent Km values of 0.5 and
    0.6 µM respectively and 0.1 µM for bovine adrenodoxin. This assay used a different
    acceptor from yeast Yah1.
  accessed_at: '2027-01-01T18:19:53.514565Z'
  snapshot_sha256: bfde6fc7f333d31f33d90bedf2189391a33e6928acc6a8bea1a4ae9c46efedf7
  support: supports
- evidence_id: q6-fd-depletion
  kind: primary_source
  reference: PMID:20534343 https://europepmc.org/article/MED/20534343
  locator: HAL manuscript, PDF p. 8, Gal-ARH1 results and Figure 2C–D on PDF p. 30.
  summary: Repressing ARH1 left little mitochondrial Q6. The Arh1 signal fell below
    detection while the Yah1 signal declined only slightly. The blot measures protein
    abundance.
  accessed_at: '2027-01-01T18:19:53.514565Z'
  snapshot_sha256: 6a1d16eeaae9e992949e36aca0b72662bae7b0acfd63d3ea92d3edf3f94233ce
  support: supports
- evidence_id: q6-fd-position
  kind: primary_source
  reference: PMID:20534343 https://europepmc.org/article/MED/20534343
  locator: HAL manuscript, PDF p. 17, Discussion on C1 and C5 hydroxylation, and Figure
    7 on PDF p. 35.
  summary: The authors infer that C1 hydroxylation can persist after depletion of
    Yah1 or Arh1 while C5 hydroxylation is impaired. The model concerns accumulation
    of the product lacking a C5 substituent.
  accessed_at: '2027-01-01T18:19:53.514565Z'
  snapshot_sha256: 6a1d16eeaae9e992949e36aca0b72662bae7b0acfd63d3ea92d3edf3f94233ce
  support: supports
- evidence_id: q6-fd-replace
  kind: primary_source
  reference: PMID:38141230 https://doi.org/10.1002/cbic.202300738
  locator: PDF pp. 1 and 9, choice of reductase and discussion preceding Figure 7.
  summary: The authors could not prepare yeast Arh1 for the reduction experiments.
    They used human adrenodoxin reductase with yeast Yah1 and Coq6.
  accessed_at: '2027-01-01T18:19:53.514565Z'
  snapshot_sha256: 66ad5ee32e4485c5cca176e591916f1f4b012451ce639e75b7cdd657bcf3f9f2
  support: supports
- evidence_id: q6-fd-mix
  kind: primary_source
  reference: PMID:38141230 https://doi.org/10.1002/cbic.202300738
  locator: PDF pp. 9–10, anaerobic reduction of Coq6, Figure 7A–B and legend.
  summary: NADPH alone or with human adrenodoxin reductase failed to reduce Coq6-bound
    FAD. Adding yeast Yah1 produced a biphasic change at 450 nm. The faster phase
    accounted for 62% of the signal change.
  accessed_at: '2027-01-01T18:19:53.514565Z'
  snapshot_sha256: 66ad5ee32e4485c5cca176e591916f1f4b012451ce639e75b7cdd657bcf3f9f2
  support: supports
- evidence_id: q6-fd-return
  kind: primary_source
  reference: PMID:38141230 https://doi.org/10.1002/cbic.202300738
  locator: PDF pp. 9–10, Yah1 redox titration and the separate trace in Figure 7C.
  summary: Pre-reduced yeast Yah1 was reoxidized by Coq6. The authors monitored oxidation
    at 508 nm, where the Coq6 flavin transition did not change absorbance. The trace
    followed electron transfer without a ring substrate.
  accessed_at: '2027-01-01T18:19:53.514565Z'
  snapshot_sha256: 66ad5ee32e4485c5cca176e591916f1f4b012451ce639e75b7cdd657bcf3f9f2
  support: supports
- evidence_id: q6-fd-pos5
  kind: primary_source
  reference: PMID:12727869 https://pubmed.ncbi.nlm.nih.gov/12727869/
  locator: Results, p. 2017, recombinant kinase comparison, and Figure 4A–B on p.
    2019.
  summary: The recombinant Pos5 preparation had about 50 times as much kinase activity
    with NADH as with NAD⁺. This comparison measures phosphate transfer, leaving the
    subsequent use of NADPH untested.
  accessed_at: '2027-01-01T18:19:53.514565Z'
  snapshot_sha256: a997631043010ce8b8fa7b732e4562b77e407b194022db8e4547047a3c3bc2c8
  support: supports
- evidence_id: q6-fd-supply
  kind: database
  reference: RHEA:12261 https://www.rhea-db.org/rhea/12261
  locator: Rhea 142 RDF, direction 12261 from 12260_L to 12260_R, contains1.
  summary: Phosphorylating one NADH with ATP yields one NADPH, one ADP and one proton.
  accessed_at: '2027-01-01T18:19:53.514565Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: q6-isc-role
  kind: database
  reference: UniProtKB:Q12184 https://rest.uniprot.org/uniprotkb/Q12184.json
  locator: Q12184, Function, statements about ISU1 and iron–sulfur cluster synthesis.
  summary: The yeast entry assigns Yah1 a role in assembling new clusters on Isu1.
    It identifies reduced Yah1 as the partner that delivers electrons.
  accessed_at: '2027-01-01T23:07:05.528141Z'
  snapshot_sha256: 734f1aa1b74cdfbbe9c13d05ff553bd405cb258a41e05347037a25fb042ddc18
  support: supports
- evidence_id: q6-isc-holo
  kind: primary_source
  reference: PMID:25358379 https://www.nature.com/articles/ncomms6013.pdf
  locator: Results, pp. 2–3 and Figure 1a–b. Compare the two spectra in b with the
    trace for reduced Yah1.
  summary: The main reaction combined yeast Nfs1–Isd11, Yfh1 and Yah1 with human FDXR
    and the Isu1 scaffold from Chaetomium thermophilum. The product spectrum resembled
    that of reconstituted holo-CtIsu1. Reduced Yah1 contributed little to that signal.
  accessed_at: '2027-01-01T23:07:05.528141Z'
  snapshot_sha256: 63ede0c7aa97f25287c50debd490514245845e475e5bc080051ae1bdae1d028f
  support: supports
- evidence_id: q6-isc-omission
  kind: primary_source
  reference: PMID:25358379 https://www.nature.com/articles/ncomms6013.pdf
  locator: Figure 1a and c, p. 3, and Results immediately below the figure.
  summary: Without added dithiothreitol, leaving out Yah1, FDXR or NADPH reduced the
    431 nm signal to the background seen on omission of Nfs1–Isd11 or Yfh1.
  accessed_at: '2027-01-01T23:07:05.528141Z'
  snapshot_sha256: 63ede0c7aa97f25287c50debd490514245845e475e5bc080051ae1bdae1d028f
  support: supports
- evidence_id: q6-isc-bypass
  kind: primary_source
  reference: PMID:25358379 https://www.nature.com/articles/ncomms6013.pdf
  locator: Figure 1d and Results, p. 3. Compare the time courses with and without
    Yah1.
  summary: Dithiothreitol allowed synthesis without Yah1. The reaction lagged at first
    but approached the complete reaction by 30 minutes.
  accessed_at: '2027-01-01T23:07:05.528141Z'
  snapshot_sha256: 63ede0c7aa97f25287c50debd490514245845e475e5bc080051ae1bdae1d028f
  support: supports
- evidence_id: q6-isc-sulfur
  kind: primary_source
  reference: PMID:25358379 https://www.nature.com/articles/ncomms6013.pdf
  locator: Figure 3a–b, p. 6, and Results on acid-labile sulfur, p. 4.
  summary: As Yah1 concentration rose, acid-labile sulfide and the cluster signal
    rose together and then leveled off. With dithiothreitol the assay yielded substantial
    sulfide even without iron.
  accessed_at: '2027-01-01T23:07:05.528141Z'
  snapshot_sha256: 63ede0c7aa97f25287c50debd490514245845e475e5bc080051ae1bdae1d028f
  support: supports
- evidence_id: q6-isc-materials
  kind: primary_source
  reference: PMID:25358379 https://www.nature.com/articles/ncomms6013.pdf
  locator: Figure 1c, p. 3, and Methods, in vitro reconstitution on Isu1, p. 10.
  summary: The investigators added ferrous chloride and started the reaction with
    cysteine. Omitting either iron or cysteine left the 431 nm trace close to baseline.
  accessed_at: '2027-01-01T23:07:05.528141Z'
  snapshot_sha256: 63ede0c7aa97f25287c50debd490514245845e475e5bc080051ae1bdae1d028f
  support: supports
- evidence_id: q6-isc-yeast
  kind: primary_source
  reference: PMID:25358379 https://www.nature.com/articles/ncomms6013.pdf
  locator: Figure 4a, p. 7, and Results on coimmunoprecipitation, p. 4.
  summary: Isu1 copurified with yeast Yah1 carrying a C-terminal TAP tag in isolated
    mitochondria. The Iba57-TAP and untagged controls did not recover comparable Isu1.
    The assay did not resolve Nfs1 from immunoglobulin heavy chain.
  accessed_at: '2027-01-01T23:07:05.528141Z'
  snapshot_sha256: 63ede0c7aa97f25287c50debd490514245845e475e5bc080051ae1bdae1d028f
  support: supports
- evidence_id: q6-isc-affinity
  kind: primary_source
  reference: PMID:25358379 https://www.nature.com/articles/ncomms6013.pdf
  locator: Figure 4c, p. 7, and Results on thermophoresis, pp. 4–5. The vertical axis
    is reciprocal dissociation constant.
  summary: CtIsu1 bound reduced Yah1 with a reported dissociation constant of 25 nM.
    Affinity for oxidized Yah1 was about 100 times lower. The scaffold in this titration
    came from C. thermophilum.
  accessed_at: '2027-01-01T23:07:05.528141Z'
  snapshot_sha256: 63ede0c7aa97f25287c50debd490514245845e475e5bc080051ae1bdae1d028f
  support: supports
- evidence_id: q6-isc-limit
  kind: primary_source
  reference: PMID:25358379 https://www.nature.com/articles/ncomms6013.pdf
  locator: Discussion, p. 10, paragraphs on the electron acceptor and the mechanism
    of transfer.
  summary: The authors consider more than one possible target for the electrons, including
    sulfur on Nfs1. The binding and synthesis measurements do not resolve the immediate
    acceptor.
  accessed_at: '2027-01-01T23:07:05.528141Z'
  snapshot_sha256: 63ede0c7aa97f25287c50debd490514245845e475e5bc080051ae1bdae1d028f
  support: supports
- evidence_id: q6-isc-fusion
  kind: primary_source
  reference: PMID:35026224 https://pmc-oa-opendata.s3.amazonaws.com/PMC8888459.1/PMC8888459.1.xml
  locator: Results on Yah1 binding to the NIA complex, first paragraph following the
    Introduction and Figure 1.
  summary: The authors fused GST to the C terminus of yeast Yah1. Tagged and untagged
    holo proteins gave similar visible circular dichroism spectra. The Nfs1–Isd11
    preparation included acyl carrier protein from E. coli.
  accessed_at: '2027-01-01T23:07:05.528141Z'
  snapshot_sha256: 3515e9a0b5f81359fbd27af5944614ef26f2b46286d7eb32691850ef6bfbda71
  support: supports
- evidence_id: q6-isc-contact
  kind: primary_source
  reference: PMID:35026224 https://pmc-oa-opendata.s3.amazonaws.com/PMC8888459.1/PMC8888459.1.xml
  locator: Figures 1C, 1G and 6A–D and Results on anaerobic binding of reduced Yah1.
  summary: Chemically reduced Yah1–GST bound yeast Isu1 under anaerobic conditions.
    The aerobic assays did not detect that interaction with isolated Isu1. Replacing
    Asp128 and Asp131 with lysine preserved most of the Isu1 signal but greatly reduced
    binding to the Nfs1 complex.
  accessed_at: '2027-01-01T23:07:05.528141Z'
  snapshot_sha256: 3515e9a0b5f81359fbd27af5944614ef26f2b46286d7eb32691850ef6bfbda71
  support: supports
- evidence_id: q6-isc-reporter
  kind: primary_source
  reference: PMID:10655482 https://pmc.ncbi.nlm.nih.gov/articles/PMC15518/
  locator: Materials and Methods, yeast strains, and Figure 3A–B.
  summary: The authors placed YAH1 under a galactose-dependent promoter. In the mitochondrial
    reporter strains they replaced endogenous Leu1 with yeast Leu1 fused to the targeting
    sequence from Neurospora ATP synthase subunit 9.
  accessed_at: '2027-01-01T23:07:05.528141Z'
  snapshot_sha256: bd50f2ed50d77734bfdc28bcc3f33625e5be117b5f16e131ec1beb552baf7449
  support: supports
- evidence_id: q6-isc-iron
  kind: primary_source
  reference: PMID:10655482 https://pmc.ncbi.nlm.nih.gov/articles/PMC15518/
  locator: Results on mitochondrial apoproteins and Figure 3B, upper and lower panels
    and immunoblot.
  summary: Yah1 depletion reduced iron-55 recovered with mitochondrially targeted
    Leu1 by a factor of five to ten. Leu1 abundance remained stable and cellular iron
    uptake changed little. The readout measures incorporation into the reporter, without
    resolving the precursor cluster.
  accessed_at: '2027-01-01T23:07:05.528141Z'
  snapshot_sha256: bd50f2ed50d77734bfdc28bcc3f33625e5be117b5f16e131ec1beb552baf7449
  support: supports
- evidence_id: q6-isc-tracer
  kind: primary_source
  reference: DOI:10.1074/jbc.M110.178947 https://pmc.ncbi.nlm.nih.gov/articles/PMC2998133/
  locator: Results for Figure 3B, lanes 2 and 4, second stage after import. PMC2998133,
    retained line 231.
  summary: After import of Yah1 the authors supplied sulfur-35 in cysteine. NADH increased
    label on the imported protein. This experiment used no added iron, so the organelles
    could draw on iron already present.
  accessed_at: '2027-01-01T23:07:05.528141Z'
  snapshot_sha256: 89e2036a843f56c99ccf2b2d42e491887262b0b71f340427f85d0c9e11238eb6
  support: supports
- evidence_id: q6-isc-ironuse
  kind: primary_source
  reference: DOI:10.1074/jbc.M110.178947 https://pmc.ncbi.nlm.nih.gov/articles/PMC2998133/
  locator: Figure 6B, assay of imported ferredoxin, retained line 253.
  summary: The mitochondrial assay supplied labeled cysteine and varied ferrous ascorbate.
    It followed label on imported Yah1 by native electrophoresis, without measuring
    the valence of the iron at the scaffold.
  accessed_at: '2027-01-01T23:07:05.528141Z'
  snapshot_sha256: 89e2036a843f56c99ccf2b2d42e491887262b0b71f340427f85d0c9e11238eb6
  support: supports
- evidence_id: q6-isc-redox
  kind: database
  reference: RHEA:20127 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea release 142, master 20125, direction 20127, carrier participants 10000
    and 10001.
  summary: NADPH reduces two oxidized [2Fe-2S] ferredoxin equivalents. The equation
    names the carrier class and leaves the protein identities open.
  accessed_at: '2027-01-01T23:07:05.528141Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: q6-isc-cluster
  kind: database
  reference: GO:0044571 https://amigo.geneontology.org/amigo/term/GO:0044571
  locator: GO:0044571, IAO:0000115 in the 2026-07-26 ontology snapshot.
  summary: Assembly incorporates two iron and two sulfur atoms into one cluster. The
    definition specifies neither the iron oxidation state nor the form of the sulfur
    donor.
  accessed_at: '2027-01-01T23:07:05.528141Z'
  snapshot_sha256: 39c1b70764dddb3100ff86ac374d7da1155d7744e636a4389b721df830ff033c
  support: supports
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The record has 82 participants, 18 reaction or process nodes, 287 edges
    including 42 predictions and 160 references. The six protein mappings match their
    S288C cross-references.
  target_ids:
  - WikiPathways:WP287
  evidence_ids:
  - native
  - q6-redox-yah1-phenols
  - q6-redox-monomer-fad
  - q6-redox-yah1-iron-sulfur
  - q6-redox-reduction-controls
  - q6-redox-yah1-flavin-response
  - q6-redox-yah1-oxidation
  - q6-redox-two-electron-scheme
  - q6-redox-reductase-substitution
  - q6-redox-yah1-function
  - q6-redox-yah1-gene
  - q6-redox-yah1-identity
  - q6-redox-arh1-gene
  - q6-redox-arh1-identity
  - q6-redox-yah1-targeting
  - q6-redox-yah1-location
  - q6-redox-arh1-fractionation
  - q6-redox-arh1-location
  - q6-redox-yah1-complementation
  - q6-redox-arh1-depletion
  - q6-redox-gal-strains
  - q6-redox-arh1-function
  - q6-redox-early-yah1-model
  - q6-redox-mbp-comparison
  - q6-redox-coq6-flavin-annotation
  - q6-redox-yah1-cluster
  - q6-redox-cluster-child
  - q6-redox-arh1-fad-rule
  - q6-redox-transfer-definition
  - q6-redox-c5-phenol
  - q6-redox-c5-bypass
  - q6-redox-coq6-abundance
  - q6-redox-c5-annotation
  - q6-redox-cluster-parent
  - q6-redox-med
  - q6-pos5-identity
  - q6-pos5-sequence
  - q6-pos5-clone
  - q6-pos5-test
  - q6-pos5-readout
  - q6-pos5-loss
  - q6-pos5-fusion
  - q6-pos5-matrix
  - q6-pos5-binding
  - q6-pos5-cif
  - q6-pos5-equation
  - q6-pos5-biogenesis
  - q6-pos5-apo
  - q6-pos5-chase
  - q6-pos5-reporter
  - q6-pos5-model
  - q6-pos5-assembly
  - q6-pos5-maturation
  - q6-pos5-plot
  - q6-pos5-background
  - q6-pos5-boundary
  - q6-pos5-termnadh
  - q6-pos5-termatp
  - q6-pos5-termadp
  - q6-pos5-termnadph
  - q6-pos5-termhydron
  - q6-pos5-coq4-tracer
  - q6-pool-identity
  - q6-pool-series
  - q6-pool-dmq
  - q6-pool-model
  - q6-pool-addback
  - q6-pool-controls
  - q6-pool-synthesis
  - q6-pool-fractions
  - q6-pool-heat
  - q6-pool-names
  - q6-pool-citation
  - q6-pool-growth
  - q6-check-abstract
  - q6-check-correction
  - q6-check-rescue-origin
  - q6-check-rescue-growth
  - q6-check-rescue-lipids
  - q6-check-rescue-extent
  - q6-coq9-seq
  - q6-coq9-stop
  - q6-coq9-trace
  - q6-coq9-early
  - q6-coq9-late
  - q6-coq9-bypass
  - q6-coq9-single
  - q6-coq9-double
  - q6-coq9-blot
  - q6-coq9-genetics
  - q6-coq9-ratio
  - q6-coq9-human
  - q6-coq9-flag
  - q6-coq9-rescue
  - q6-coq9-wild
  - q6-coq9-pool
  - q6-coq9-lipids
  - q6-coq9-enrich
  - q6-coq9-scales
  - q6-coq9-coq3
  - q6-coq9-coq4
  - q6-coq9-coq6
  - q6-coq9-coq7
  - q6-coq9-controls
  - q6-coq9-panel5
  - q6-coq9-panel6
  - q6-coq9-growth
  - q6-coq9-tag
  - q6-coq9-caption
  - q6-coq9-methods
  - q6-coq9-normalization
  - q6-coq9-profiles
  - q6-coq4-order-genotype
  - q6-coq4-order-yeast
  - q6-coq4-order-identity
  - q6-coq4-order-control
  - q6-coq4-order-tracer
  - q6-coq4-order-single
  - q6-coq4-order-oxygen
  - q6-coq4-order-peaks
  - q6-coq4-order-first
  - q6-coq4-order-second
  - q6-coq4-order-converge
  - q6-coq4-order-metal
  - q6-coq4-order-image-three
  - q6-coq4-order-image-four
  - q6-coq4-order-label
  - q6-coq4-order-positions
  - q6-coq4-order-substrate
  - q6-carbon-identity
  - q6-carbon-growth
  - q6-carbon-carboxyl
  - q6-carbon-separation
  - q6-carbon-mass
  - q6-carbon-allele
  - q6-carbon-number
  - q6-carbon-sequence
  - q6-carbon-loss
  - q6-carbon-integrated
  - q6-carbon-trace
  - q6-carbon-pulse
  - q6-carbon-chase
  - q6-carbon-species
  - q6-carbon-mito
  - q6-carbon-method
  - q6-carbon-abundance
  - q6-carbon-balance
  - q6-carbon-scope
  - q6-carbon-retention
  - q6-redox-mn
  - q6-redox-cat
  - q6-redox-coq9
  - q6-redox-dm
  - q6-redox-q6
  - q6-redox-series
  - q6-redox-assay
  - q6-redox-oxidation
  - q6-redox-genetic
  - q6-redox-dose
  - q6-redox-rescue
  - q6-redox-pools
  - q6-redox-assembly
  - q6-redox-blot
  - q6-redox-purified
  - q6-redox-metal
  - q6-redox-doseconflict
  - q6-redox-bypass
  - q6-redox-variants
  - q6-redox-sites
  - q6-redox-cycle
  - q6-redox-historical
  - q6-redox-channeling
  - coq8-hydrolysis
  - coq8-left
  - coq8-right
  - coq8-pi
  - coq8-cl
  - coq8-sequence
  - coq8-cleavage
  - coq8-pi-panel
  - coq8-abundance
  - coq8-foreign
  - coq8-alternative
  - coq8-membrane
  - coq8-adp
  - coq8-phosphate
  - coq8-mixtures
  - coq8-activation
  - coq8-binding
  - coq8-selective
  - coq8-tracer
  - coq8-alleles
  - coq8-r2
  - coq8-r3
  - coq8-r6
  - coq8-r-xml
  - coq8-s3
  - coq8-s-xml
  - coq-domain-strain
  - coq-domain-reporter
  - coq-domain-deletions
  - coq-domain-stability
  - coq-domain-bypass
  - coq-domain-amount
  - coq-domain-gel
  - coq-domain-identity
  - coq-domain-early
  - coq-domain-late
  - coq-domain-pool
  - coq-domain-rescue
  - coq-domain-coq4
  - coq-domain-coq6
  - coq-domain-allele
  - coq-domain-sequence
  - coq-domain-jcb-fig3
  - coq-domain-jcb-fig4
  - coq-domain-jcb-fig5
  - coq-domain-oxygen
  - coq-domain-alternative
  - coq4-tracer-identity
  - coq4-tracer-pools
  - coq4-tracer-early
  - coq4-tracer-tracer
  - coq4-tracer-controls
  - coq4-tracer-hhb
  - coq4-tracer-deletion
  - coq4-tracer-dmq
  - coq4-tracer-q
  - coq4-tracer-interpretation
  - q6-hydroquinone-constitution
  - q6-hydroquinone-mass
  - q6-hydroquinone-feeding
  - q6-hydroquinone-ion
  - q6-hydroquinone-spectrum
  - q6-hydroquinone-tracer
  - q6-hydroquinone-guard
  - q6-hydroquinone-labeled
  - q6-hydroquinone-flxStrain
  - q6-hydroquinone-flxPool
  - q6-hydroquinone-rescue
  - q6-hydroquinone-residual
  - q6-hydroquinone-bypass
  - q6-hydroquinone-fadId
  - q6-hydroquinone-flxId
  - q6-hydroquinone-flxGenetics
  - q6-hydroquinone-export
  - q6-hydroquinone-synthetase
  - q6-hydroquinone-fractions
  - q6-hydroquinone-dual
  - q6-hydroquinone-equation
  - q6-hydroquinone-fmn
  - q6-hydroquinone-atp
  - q6-hydroquinone-proton
  - q6-hydroquinone-product
  - q6-hydroquinone-ppi
  - q6-hydroquinone-dual-fig3
  - q6-hydroquinone-5353837
  - q6-hydroquinone-10459220
  - q6-hydroquinone-85148760
  - q6-hydroquinone-5280824
  - q6-hydroquinone-440790
  - q6-hydroquinone-57346794
  - grx5-yah1-identity
  - grx5-yah1-tag
  - grx5-yah1-matrix
  - grx5-yah1-markers
  - grx5-yah1-depletion
  - grx5-yah1-strains
  - grx5-yah1-precursor
  - grx5-yah1-label
  - grx5-yah1-isa
  - grx5-yah1-stage
  - grx5-yah1-potential
  - grx5-yah1-recipe
  - grx5-yah1-gtp
  - grx5-yah1-grximport
  - grx5-yah1-fraction
  - grx5-yah1-grx5-f3
  - grx5-yah1-grx5-f7
  - grx5-yah1-grx5-f8
  - coq4-rescue-deletion
  - coq4-rescue-assay
  - coq4-rescue-growth
  - coq4-rescue-q
  - coq4-rescue-dmq
  - coq4-rescue-extent
  - coq4-rescue-strain
  - coq4-rescue-junction
  - coq4-rescue-extra
  - coq4-rescue-termini
  - coq4-rescue-plasmids
  - coq1-chain-gene
  - coq1-chain-role
  - coq1-chain-metal
  - coq1-chain-in
  - coq1-chain-out
  - coq1-chain-ipp
  - coq1-chain-fpp
  - coq1-chain-fusion
  - coq1-chain-assay
  - coq1-chain-lane
  - coq1-chain-hosts
  - coq1-chain-mutants
  - coq1-chain-restore
  - coq1-chain-coupled
  - coq1-chain-second
  - coq1-chain-fraction
  - coq1-chain-surface
  - coq1-chain-loss
  - coq1-chain-plasmids
  - coq1-chain-replace
  - coq1-chain-added
  - coq1-chain-ispb
  - coq1-chain-range
  - oct1-gene
  - oct1-oct
  - oct1-matrix
  - oct1-activesite
  - oct1-go
  - oct1-ref4
  - oct1-ref5
  - ermes-mdm10
  - ermes-mdm12
  - ermes-mdm34
  - ermes-mmm1
  - ermes-positions
  - ermes-complex
  - ermes-dd
  - ermes-dm
  - ermes-qq
  - q6-ims-design
  - q6-ims-stress
  - q6-ims-key
  - q6-ims-c4wt
  - q6-ims-c4ims
  - q6-ims-c4mat
  - q6-ims-c6wt
  - q6-ims-c6ims
  - q6-ims-c6mat
  - q6-ims-missing
  - q6-ims-direct
  - q6-ims-c4pep
  - q6-ims-c6pep
  - q6-ims-quant
  - q6-ims-proteinGroups
  - q6-ims-peptides
  - q6-ims-summary
  - q6-ims-parameters
  - q6-bypass-va
  - q6-bypass-dh
  - q6-bypass-hb
  - q6-bypass-structure
  - q6-bypass-background
  - q6-bypass-dose
  - q6-bypass-vec
  - q6-bypass-di
  - q6-bypass-mutant
  - q6-bypass-growth
  - q6-bypass-relative
  - q6-bypass-donor
  - q6-bypass-fixed
  - q6-bypass-opposite
  - q6-bypass-motif
  - q6-bypass-y07287
  - q6-bypass-stop
  - q6-bypass-tail
  - q6-bypass-promoter
  - q6-bypass-comparison
  - q6-bypass-doimo2
  - q6-bypass-doimo3
  - q6-bypass-omission
  - q6-bypass-proposal
  - q6-geranyl-trace
  - q6-geranyl-extract
  - q6-geranyl-contrast
  - q6-geranyl-purified
  - q6-geranyl-units
  - q6-geranyl-alignment
  - q6-geranyl-metal
  - q6-geranyl-sites
  - q6-geranyl-allele
  - q6-geranyl-control
  - q6-geranyl-dmq
  - q6-geranyl-early
  - q6-geranyl-acid
  - q6-geranyl-amino
  - q6-geranyl-vanillate
  - q6-geranyl-tracer
  - q6-geranyl-vectors
  - q6-geranyl-isotope
  - q6-geranyl-precursors
  - q6-geranyl-diol
  - q6-fd-direction
  - q6-fd-fdox
  - q6-fd-fdred
  - q6-fd-nadph
  - q6-fd-nadp
  - q6-fd-proton
  - q6-fd-c5
  - q6-fd-c1fd
  - q6-fd-c1net
  - q6-isc-cluster
  - q6-isc-role
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The cluster on the added ferredoxin contributes little to the signal from
    the new cluster on the scaffold. Isu1 binds reduced Yah1 preferentially. The yeast
    experiments on imported apo-Yah1 instead track acquisition of a cluster.
  target_ids:
  - WikiPathways:WP287
  evidence_ids:
  - native
  - q6-redox-yah1-phenols
  - q6-redox-monomer-fad
  - q6-redox-yah1-iron-sulfur
  - q6-redox-reduction-controls
  - q6-redox-yah1-flavin-response
  - q6-redox-yah1-oxidation
  - q6-redox-two-electron-scheme
  - q6-redox-reductase-substitution
  - q6-redox-yah1-function
  - q6-redox-yah1-gene
  - q6-redox-yah1-identity
  - q6-redox-arh1-gene
  - q6-redox-arh1-identity
  - q6-redox-yah1-targeting
  - q6-redox-yah1-location
  - q6-redox-arh1-fractionation
  - q6-redox-arh1-location
  - q6-redox-yah1-complementation
  - q6-redox-arh1-depletion
  - q6-redox-gal-strains
  - q6-redox-arh1-function
  - q6-redox-early-yah1-model
  - q6-redox-mbp-comparison
  - q6-redox-coq6-flavin-annotation
  - q6-redox-yah1-cluster
  - q6-redox-cluster-child
  - q6-redox-arh1-fad-rule
  - q6-redox-transfer-definition
  - q6-redox-c5-phenol
  - q6-redox-c5-bypass
  - q6-redox-coq6-abundance
  - q6-redox-c5-annotation
  - q6-redox-cluster-parent
  - q6-redox-med
  - q6-pos5-identity
  - q6-pos5-sequence
  - q6-pos5-clone
  - q6-pos5-test
  - q6-pos5-readout
  - q6-pos5-loss
  - q6-pos5-fusion
  - q6-pos5-matrix
  - q6-pos5-binding
  - q6-pos5-cif
  - q6-pos5-equation
  - q6-pos5-biogenesis
  - q6-pos5-apo
  - q6-pos5-chase
  - q6-pos5-reporter
  - q6-pos5-model
  - q6-pos5-assembly
  - q6-pos5-maturation
  - q6-pos5-plot
  - q6-pos5-background
  - q6-pos5-boundary
  - q6-pos5-termnadh
  - q6-pos5-termatp
  - q6-pos5-termadp
  - q6-pos5-termnadph
  - q6-pos5-termhydron
  - q6-pos5-coq4-tracer
  - q6-pool-identity
  - q6-pool-series
  - q6-pool-dmq
  - q6-pool-model
  - q6-pool-addback
  - q6-pool-controls
  - q6-pool-synthesis
  - q6-pool-fractions
  - q6-pool-heat
  - q6-pool-names
  - q6-pool-citation
  - q6-pool-growth
  - q6-check-abstract
  - q6-check-correction
  - q6-check-rescue-origin
  - q6-check-rescue-growth
  - q6-check-rescue-lipids
  - q6-check-rescue-extent
  - q6-coq9-seq
  - q6-coq9-stop
  - q6-coq9-trace
  - q6-coq9-early
  - q6-coq9-late
  - q6-coq9-bypass
  - q6-coq9-single
  - q6-coq9-double
  - q6-coq9-blot
  - q6-coq9-genetics
  - q6-coq9-ratio
  - q6-coq9-human
  - q6-coq9-flag
  - q6-coq9-rescue
  - q6-coq9-wild
  - q6-coq9-pool
  - q6-coq9-lipids
  - q6-coq9-enrich
  - q6-coq9-scales
  - q6-coq9-coq3
  - q6-coq9-coq4
  - q6-coq9-coq6
  - q6-coq9-coq7
  - q6-coq9-controls
  - q6-coq9-panel5
  - q6-coq9-panel6
  - q6-coq9-growth
  - q6-coq9-tag
  - q6-coq9-caption
  - q6-coq9-methods
  - q6-coq9-normalization
  - q6-coq9-profiles
  - q6-coq4-order-genotype
  - q6-coq4-order-yeast
  - q6-coq4-order-identity
  - q6-coq4-order-control
  - q6-coq4-order-tracer
  - q6-coq4-order-single
  - q6-coq4-order-oxygen
  - q6-coq4-order-peaks
  - q6-coq4-order-first
  - q6-coq4-order-second
  - q6-coq4-order-converge
  - q6-coq4-order-metal
  - q6-coq4-order-image-three
  - q6-coq4-order-image-four
  - q6-coq4-order-label
  - q6-coq4-order-positions
  - q6-coq4-order-substrate
  - q6-carbon-identity
  - q6-carbon-growth
  - q6-carbon-carboxyl
  - q6-carbon-separation
  - q6-carbon-mass
  - q6-carbon-allele
  - q6-carbon-number
  - q6-carbon-sequence
  - q6-carbon-loss
  - q6-carbon-integrated
  - q6-carbon-trace
  - q6-carbon-pulse
  - q6-carbon-chase
  - q6-carbon-species
  - q6-carbon-mito
  - q6-carbon-method
  - q6-carbon-abundance
  - q6-carbon-balance
  - q6-carbon-scope
  - q6-carbon-retention
  - q6-redox-mn
  - q6-redox-cat
  - q6-redox-coq9
  - q6-redox-dm
  - q6-redox-q6
  - q6-redox-series
  - q6-redox-assay
  - q6-redox-oxidation
  - q6-redox-genetic
  - q6-redox-dose
  - q6-redox-rescue
  - q6-redox-pools
  - q6-redox-assembly
  - q6-redox-blot
  - q6-redox-purified
  - q6-redox-metal
  - q6-redox-doseconflict
  - q6-redox-bypass
  - q6-redox-variants
  - q6-redox-sites
  - q6-redox-cycle
  - q6-redox-historical
  - q6-redox-channeling
  - coq8-hydrolysis
  - coq8-left
  - coq8-right
  - coq8-pi
  - coq8-cl
  - coq8-sequence
  - coq8-cleavage
  - coq8-pi-panel
  - coq8-abundance
  - coq8-foreign
  - coq8-alternative
  - coq8-membrane
  - coq8-adp
  - coq8-phosphate
  - coq8-mixtures
  - coq8-activation
  - coq8-binding
  - coq8-selective
  - coq8-tracer
  - coq8-alleles
  - coq8-r2
  - coq8-r3
  - coq8-r6
  - coq8-r-xml
  - coq8-s3
  - coq8-s-xml
  - coq-domain-strain
  - coq-domain-reporter
  - coq-domain-deletions
  - coq-domain-stability
  - coq-domain-bypass
  - coq-domain-amount
  - coq-domain-gel
  - coq-domain-identity
  - coq-domain-early
  - coq-domain-late
  - coq-domain-pool
  - coq-domain-rescue
  - coq-domain-coq4
  - coq-domain-coq6
  - coq-domain-allele
  - coq-domain-sequence
  - coq-domain-jcb-fig3
  - coq-domain-jcb-fig4
  - coq-domain-jcb-fig5
  - coq-domain-oxygen
  - coq-domain-alternative
  - coq4-tracer-identity
  - coq4-tracer-pools
  - coq4-tracer-early
  - coq4-tracer-tracer
  - coq4-tracer-controls
  - coq4-tracer-hhb
  - coq4-tracer-deletion
  - coq4-tracer-dmq
  - coq4-tracer-q
  - coq4-tracer-interpretation
  - q6-hydroquinone-constitution
  - q6-hydroquinone-mass
  - q6-hydroquinone-feeding
  - q6-hydroquinone-ion
  - q6-hydroquinone-spectrum
  - q6-hydroquinone-tracer
  - q6-hydroquinone-guard
  - q6-hydroquinone-labeled
  - q6-hydroquinone-flxStrain
  - q6-hydroquinone-flxPool
  - q6-hydroquinone-rescue
  - q6-hydroquinone-residual
  - q6-hydroquinone-bypass
  - q6-hydroquinone-fadId
  - q6-hydroquinone-flxId
  - q6-hydroquinone-flxGenetics
  - q6-hydroquinone-export
  - q6-hydroquinone-synthetase
  - q6-hydroquinone-fractions
  - q6-hydroquinone-dual
  - q6-hydroquinone-equation
  - q6-hydroquinone-fmn
  - q6-hydroquinone-atp
  - q6-hydroquinone-proton
  - q6-hydroquinone-product
  - q6-hydroquinone-ppi
  - q6-hydroquinone-dual-fig3
  - q6-hydroquinone-5353837
  - q6-hydroquinone-10459220
  - q6-hydroquinone-85148760
  - q6-hydroquinone-5280824
  - q6-hydroquinone-440790
  - q6-hydroquinone-57346794
  - grx5-yah1-identity
  - grx5-yah1-tag
  - grx5-yah1-matrix
  - grx5-yah1-markers
  - grx5-yah1-depletion
  - grx5-yah1-strains
  - grx5-yah1-precursor
  - grx5-yah1-label
  - grx5-yah1-isa
  - grx5-yah1-stage
  - grx5-yah1-potential
  - grx5-yah1-recipe
  - grx5-yah1-gtp
  - grx5-yah1-grximport
  - grx5-yah1-fraction
  - grx5-yah1-grx5-f3
  - grx5-yah1-grx5-f7
  - grx5-yah1-grx5-f8
  - coq4-rescue-deletion
  - coq4-rescue-assay
  - coq4-rescue-growth
  - coq4-rescue-q
  - coq4-rescue-dmq
  - coq4-rescue-extent
  - coq4-rescue-strain
  - coq4-rescue-junction
  - coq4-rescue-extra
  - coq4-rescue-termini
  - coq4-rescue-plasmids
  - coq1-chain-gene
  - coq1-chain-role
  - coq1-chain-metal
  - coq1-chain-in
  - coq1-chain-out
  - coq1-chain-ipp
  - coq1-chain-fpp
  - coq1-chain-fusion
  - coq1-chain-assay
  - coq1-chain-lane
  - coq1-chain-hosts
  - coq1-chain-mutants
  - coq1-chain-restore
  - coq1-chain-coupled
  - coq1-chain-second
  - coq1-chain-fraction
  - coq1-chain-surface
  - coq1-chain-loss
  - coq1-chain-plasmids
  - coq1-chain-replace
  - coq1-chain-added
  - coq1-chain-ispb
  - coq1-chain-range
  - oct1-gene
  - oct1-oct
  - oct1-matrix
  - oct1-activesite
  - oct1-go
  - oct1-ref4
  - oct1-ref5
  - oct1-tag
  - oct1-coq4
  - oct1-coq5
  - oct1-mutant
  - oct1-peptides
  - oct1-recombinant
  - oct1-activity
  - oct1-reporter
  - oct1-chase
  - oct1-thermal
  - oct1-rescue
  - oct1-lipids
  - oct1-scheme
  - oct1-screen
  - oct1-screenlipids
  - oct1-condition
  - oct1-hhb
  - coq5-identity
  - coq5-allele-series
  - coq5-methyl-acceptor
  - coq5-ring-label
  - q6-order-coq5-loss
  - ncyc74-mitochondrial-phenol
  - c1-formal-loss
  - c1-nucleotide-model
  - c1-ferredoxin-model
  - ancestral-c1-comparison
  - coq4-c1-family-rule
  - ermes-mdm10
  - ermes-mdm12
  - ermes-mdm34
  - ermes-mmm1
  - ermes-positions
  - ermes-complex
  - ermes-dd
  - ermes-dm
  - ermes-qq
  - ermes-early
  - ermes-alleles
  - ermes-cassette
  - ermes-loss
  - ermes-constructs
  - ermes-readthrough
  - ermes-plates
  - ermes-tracer
  - ermes-ring
  - ermes-double
  - ermes-paba
  - ermes-protein
  - ermes-l96
  - ermes-rise
  - ermes-native
  - ermes-native11
  - ermes-design
  - ermes-abundance
  - ermes-gel
  - ermes-pulse
  - ermes-oxidation
  - ermes-hhb
  - ermes-whole
  - ermes-late
  - ermes-mito
  - ermes-mitodmq
  - ermes-foci
  - ermes-foci10
  - ermes-domain
  - ermes-amount
  - coq10-reference
  - coq11-reference
  - coq10-stage-dependence
  - coq10-coq11-compensation
  - q6-ims-design
  - q6-ims-stress
  - q6-ims-key
  - q6-ims-c4wt
  - q6-ims-c4ims
  - q6-ims-c4mat
  - q6-ims-c6wt
  - q6-ims-c6ims
  - q6-ims-c6mat
  - q6-ims-missing
  - q6-ims-arwt
  - q6-ims-arims
  - q6-ims-armat
  - q6-ims-yawt
  - q6-ims-yaims
  - q6-ims-yamat
  - q6-ims-yamock
  - q6-ims-yapep
  - q6-ims-yah1-span
  - q6-ims-yah1-transit
  - q6-ims-direct
  - q6-ims-c4pep
  - q6-ims-c6pep
  - q6-ims-quant
  - q6-ims-proteinGroups
  - q6-ims-peptides
  - q6-ims-summary
  - q6-ims-parameters
  - coq4-import-abstract
  - coq6-c1-family-rule
  - q6-bypass-va
  - q6-bypass-dh
  - q6-bypass-hb
  - q6-bypass-structure
  - q6-bypass-background
  - q6-bypass-dose
  - q6-bypass-vec
  - q6-bypass-di
  - q6-bypass-mutant
  - q6-bypass-growth
  - q6-bypass-relative
  - q6-bypass-donor
  - q6-bypass-fixed
  - q6-bypass-opposite
  - q6-bypass-motif
  - q6-bypass-y07287
  - q6-bypass-stop
  - q6-bypass-tail
  - q6-bypass-promoter
  - q6-bypass-comparison
  - q6-bypass-doimo2
  - q6-bypass-doimo3
  - q6-bypass-omission
  - q6-bypass-proposal
  - q6-geranyl-trace
  - q6-geranyl-extract
  - q6-geranyl-contrast
  - q6-geranyl-purified
  - q6-geranyl-units
  - q6-geranyl-alignment
  - q6-geranyl-metal
  - q6-geranyl-sites
  - q6-geranyl-allele
  - q6-geranyl-control
  - q6-geranyl-dmq
  - q6-geranyl-early
  - q6-geranyl-acid
  - q6-geranyl-amino
  - q6-geranyl-vanillate
  - q6-geranyl-tracer
  - q6-geranyl-vectors
  - q6-geranyl-isotope
  - q6-geranyl-precursors
  - q6-geranyl-diol
  - coq4-substitutions
  - q6-fd-direction
  - q6-fd-fdox
  - q6-fd-fdred
  - q6-fd-nadph
  - q6-fd-nadp
  - q6-fd-proton
  - q6-fd-c5
  - q6-fd-c1fd
  - q6-fd-c1net
  - q6-fd-bovine
  - q6-fd-depletion
  - q6-fd-position
  - q6-fd-replace
  - q6-fd-mix
  - q6-fd-return
  - q6-fd-arh
  - q6-fd-model
  - q6-fd-pos5
  - q6-fd-supply
  - q6-isc-role
  - q6-isc-holo
  - q6-isc-omission
  - q6-isc-bypass
  - q6-isc-sulfur
  - q6-isc-limit
  - q6-isc-redox
  - q6-isc-yeast
  - q6-isc-affinity
  - q6-isc-fusion
  - q6-isc-contact
  - q6-isc-tracer
  - q6-isc-ironuse
  - q6-isc-reporter
  - q6-isc-iron
  - q6-isc-materials
  - q6-isc-cluster
  details: The standard assay followed a signal at 431 nm. The spectrum resembled
    the loaded scaffold, and reduced Yah1 alone gave little signal. Omitting Yah1
    left only background activity. Dithiothreitol allowed delayed synthesis and released
    sulfide even without iron. The delayed recovery of synthesis does not establish
    that cells bypass Yah1. In yeast mitochondria the isotope experiments measured
    label on protein. They did not follow a single cluster through all the steps from
    assembly to the reduction of Coq6.
  dimensions:
  - name: evidence_tier
    value: Synthesis, binding and tracer measurements
    definition: The spectrum reports cluster formation. The binding experiments distinguish
      association with the scaffold from recovery of the larger assembly complex.
      The iron and sulfur tracers used different acceptor proteins.
    evidence_ids:
    - q6-isc-role
    - q6-isc-holo
    - q6-isc-omission
    - q6-isc-bypass
    - q6-isc-sulfur
    - q6-isc-limit
    - q6-isc-redox
    - q6-isc-yeast
    - q6-isc-affinity
    - q6-isc-fusion
    - q6-isc-contact
    - q6-isc-tracer
    - q6-isc-ironuse
    - q6-isc-reporter
    - q6-isc-iron
    - q6-isc-materials
    - q6-isc-cluster
  - name: taxon_condition
    value: Scaffolds and reductases in the assays
    definition: The standard synthesis reaction used a thermophilic fungal scaffold
      and human reductase. The mitochondrial isolation and the anaerobic binding study
      also tested yeast Isu1. The latter study used a complex containing bacterial
      acyl carrier protein.
    evidence_ids:
    - q6-isc-yeast
    - q6-isc-affinity
    - q6-isc-fusion
    - q6-isc-contact
    - q6-isc-holo
    - q6-isc-omission
  - name: source_object
    value: Affinity tags and the mitochondrial reporter
    definition: The mitochondrial isolation used a TAP tag on Yah1. The separate binding
      assay used a GST fusion. In the iron tracer experiment a targeting peptide sent
      the Leu1 reporter to mitochondria.
    evidence_ids:
    - q6-isc-yeast
    - q6-isc-affinity
    - q6-isc-fusion
    - q6-isc-contact
    - q6-isc-reporter
    - q6-isc-iron
  - name: component_role
    value: A mature donor and an immature recipient
    definition: The graph distinguishes Yah1 that already carries a cluster from newly
      imported Yah1 awaiting one. The proposed reduction step could supply the former.
      No experiment traces its electrons to the C1 substrate.
    evidence_ids:
    - q6-isc-role
    - q6-isc-holo
    - q6-isc-omission
    - q6-isc-bypass
    - q6-isc-sulfur
    - q6-isc-limit
    - q6-isc-redox
    - q6-isc-tracer
    - q6-fd-mix
    - q6-fd-return
    - q6-fd-c1fd
    - q6-fd-c1net
    - q6-fd-depletion
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: The reconstitution tests assembly on a scaffold. Neither the chemical bypass
    nor the binding and labeling experiments distinguish the proposed C1 routes in
    yeast.
  target_ids:
  - WikiPathways:WP287
  evidence_ids:
  - native
  - q6-redox-yah1-phenols
  - q6-redox-monomer-fad
  - q6-redox-yah1-iron-sulfur
  - q6-redox-reduction-controls
  - q6-redox-yah1-flavin-response
  - q6-redox-yah1-oxidation
  - q6-redox-two-electron-scheme
  - q6-redox-reductase-substitution
  - q6-redox-yah1-function
  - q6-redox-yah1-gene
  - q6-redox-yah1-identity
  - q6-redox-arh1-gene
  - q6-redox-arh1-identity
  - q6-redox-yah1-targeting
  - q6-redox-yah1-location
  - q6-redox-arh1-fractionation
  - q6-redox-arh1-location
  - q6-redox-yah1-complementation
  - q6-redox-arh1-depletion
  - q6-redox-gal-strains
  - q6-redox-arh1-function
  - q6-redox-early-yah1-model
  - q6-redox-mbp-comparison
  - q6-redox-coq6-flavin-annotation
  - q6-redox-yah1-cluster
  - q6-redox-cluster-child
  - q6-redox-arh1-fad-rule
  - q6-redox-transfer-definition
  - q6-redox-c5-phenol
  - q6-redox-c5-bypass
  - q6-redox-coq6-abundance
  - q6-redox-c5-annotation
  - q6-redox-cluster-parent
  - q6-redox-med
  - predecessor
  - q6-pos5-identity
  - q6-pos5-sequence
  - q6-pos5-clone
  - q6-pos5-test
  - q6-pos5-readout
  - q6-pos5-loss
  - q6-pos5-fusion
  - q6-pos5-matrix
  - q6-pos5-binding
  - q6-pos5-cif
  - q6-pos5-equation
  - q6-pos5-biogenesis
  - q6-pos5-apo
  - q6-pos5-chase
  - q6-pos5-reporter
  - q6-pos5-model
  - q6-pos5-assembly
  - q6-pos5-maturation
  - q6-pos5-plot
  - q6-pos5-background
  - q6-pos5-boundary
  - q6-pos5-termnadh
  - q6-pos5-termatp
  - q6-pos5-termadp
  - q6-pos5-termnadph
  - q6-pos5-termhydron
  - q6-pos5-coq4-tracer
  - q6-pool-identity
  - q6-pool-series
  - q6-pool-dmq
  - q6-pool-model
  - q6-pool-addback
  - q6-pool-controls
  - q6-pool-synthesis
  - q6-pool-fractions
  - q6-pool-heat
  - q6-pool-names
  - q6-pool-citation
  - q6-pool-growth
  - q6-check-abstract
  - q6-check-correction
  - q6-check-rescue-origin
  - q6-check-rescue-growth
  - q6-check-rescue-lipids
  - q6-check-rescue-extent
  - q6-coq9-trace
  - q6-coq9-early
  - q6-coq9-late
  - q6-coq9-double
  - q6-coq9-blot
  - q6-coq9-coq4
  - q6-coq9-coq6
  - q6-coq9-wild
  - q6-coq9-enrich
  - q6-coq9-caption
  - q6-coq9-methods
  - q6-coq9-profiles
  - q6-order-phenol
  - q6-order-ferredoxin
  - q6-coq4-order-genotype
  - q6-coq4-order-yeast
  - q6-coq4-order-identity
  - q6-coq4-order-control
  - q6-coq4-order-tracer
  - q6-coq4-order-single
  - q6-coq4-order-oxygen
  - q6-coq4-order-peaks
  - q6-coq4-order-first
  - q6-coq4-order-second
  - q6-coq4-order-converge
  - q6-coq4-order-metal
  - q6-coq4-order-image-three
  - q6-coq4-order-image-four
  - q6-coq4-order-label
  - q6-coq4-order-positions
  - q6-coq4-order-substrate
  - q6-carbon-identity
  - q6-carbon-growth
  - q6-carbon-carboxyl
  - q6-carbon-separation
  - q6-carbon-mass
  - q6-carbon-allele
  - q6-carbon-number
  - q6-carbon-sequence
  - q6-carbon-loss
  - q6-carbon-integrated
  - q6-carbon-trace
  - q6-carbon-pulse
  - q6-carbon-chase
  - q6-carbon-species
  - q6-carbon-mito
  - q6-carbon-method
  - q6-carbon-abundance
  - q6-carbon-balance
  - q6-carbon-scope
  - q6-carbon-retention
  - q6-redox-mn
  - q6-redox-cat
  - q6-redox-coq9
  - q6-redox-dm
  - q6-redox-q6
  - q6-redox-series
  - q6-redox-assay
  - q6-redox-oxidation
  - q6-redox-genetic
  - q6-redox-dose
  - q6-redox-rescue
  - q6-redox-pools
  - q6-redox-assembly
  - q6-redox-blot
  - q6-redox-purified
  - q6-redox-metal
  - q6-redox-doseconflict
  - q6-redox-bypass
  - q6-redox-variants
  - q6-redox-sites
  - q6-redox-cycle
  - q6-redox-historical
  - q6-redox-channeling
  - coq8-abundance
  - coq8-foreign
  - coq8-alternative
  - coq8-selective
  - coq8-tracer
  - coq8-alleles
  - coq8-r2
  - coq8-r6
  - coq8-r-xml
  - coq8-s-xml
  - coq-domain-strain
  - coq-domain-reporter
  - coq-domain-deletions
  - coq-domain-stability
  - coq-domain-bypass
  - coq-domain-amount
  - coq-domain-gel
  - coq-domain-identity
  - coq-domain-early
  - coq-domain-late
  - coq-domain-pool
  - coq-domain-rescue
  - coq-domain-coq4
  - coq-domain-coq6
  - coq-domain-allele
  - coq-domain-sequence
  - coq-domain-jcb-fig3
  - coq-domain-jcb-fig4
  - coq-domain-jcb-fig5
  - coq-domain-oxygen
  - coq-domain-alternative
  - coq4-tracer-identity
  - coq4-tracer-pools
  - coq4-tracer-early
  - coq4-tracer-tracer
  - coq4-tracer-controls
  - coq4-tracer-hhb
  - coq4-tracer-deletion
  - coq4-tracer-dmq
  - coq4-tracer-q
  - coq4-tracer-interpretation
  - q6-hydroquinone-constitution
  - q6-hydroquinone-mass
  - q6-hydroquinone-feeding
  - q6-hydroquinone-ion
  - q6-hydroquinone-spectrum
  - q6-hydroquinone-tracer
  - q6-hydroquinone-guard
  - q6-hydroquinone-labeled
  - q6-hydroquinone-flxStrain
  - q6-hydroquinone-flxPool
  - q6-hydroquinone-rescue
  - q6-hydroquinone-residual
  - q6-hydroquinone-bypass
  - q6-hydroquinone-fadId
  - q6-hydroquinone-flxId
  - q6-hydroquinone-flxGenetics
  - q6-hydroquinone-export
  - q6-hydroquinone-synthetase
  - q6-hydroquinone-fractions
  - q6-hydroquinone-dual
  - q6-hydroquinone-equation
  - q6-hydroquinone-fmn
  - q6-hydroquinone-atp
  - q6-hydroquinone-proton
  - q6-hydroquinone-product
  - q6-hydroquinone-ppi
  - q6-hydroquinone-dual-fig3
  - q6-hydroquinone-5353837
  - q6-hydroquinone-10459220
  - q6-hydroquinone-85148760
  - q6-hydroquinone-5280824
  - q6-hydroquinone-440790
  - q6-hydroquinone-57346794
  - grx5-yah1-identity
  - grx5-yah1-tag
  - grx5-yah1-matrix
  - grx5-yah1-markers
  - grx5-yah1-depletion
  - grx5-yah1-strains
  - grx5-yah1-precursor
  - grx5-yah1-label
  - grx5-yah1-isa
  - grx5-yah1-stage
  - grx5-yah1-potential
  - grx5-yah1-recipe
  - grx5-yah1-gtp
  - grx5-yah1-grximport
  - grx5-yah1-fraction
  - grx5-yah1-grx5-f3
  - grx5-yah1-grx5-f7
  - grx5-yah1-grx5-f8
  - coq4-rescue-assay
  - coq4-rescue-q
  - coq4-rescue-dmq
  - coq4-rescue-strain
  - coq4-rescue-extra
  - coq4-rescue-termini
  - coq4-rescue-plasmids
  - coq1-chain-lane
  - coq1-chain-restore
  - coq1-chain-second
  - coq1-chain-loss
  - coq1-chain-replace
  - coq1-chain-added
  - coq1-chain-ispb
  - coq1-chain-range
  - coq5-identity
  - coq5-allele-series
  - coq5-methyl-acceptor
  - coq5-ring-label
  - q6-order-coq5-loss
  - ncyc74-mitochondrial-phenol
  - c1-formal-loss
  - c1-nucleotide-model
  - c1-ferredoxin-model
  - ancestral-c1-comparison
  - coq4-c1-family-rule
  - coq4-rescue-junction
  - oct1-rescue
  - oct1-lipids
  - oct1-scheme
  - oct1-screen
  - oct1-screenlipids
  - oct1-condition
  - oct1-hhb
  - oct1-coq4
  - oct1-coq5
  - oct1-mutant
  - oct1-chase
  - coq10-reference
  - coq11-reference
  - coq10-stage-dependence
  - coq10-coq11-compensation
  - ermes-design
  - ermes-abundance
  - ermes-gel
  - ermes-pulse
  - ermes-oxidation
  - ermes-hhb
  - ermes-whole
  - ermes-late
  - ermes-mito
  - ermes-mitodmq
  - ermes-foci
  - ermes-foci10
  - ermes-domain
  - ermes-amount
  - ermes-constructs
  - ermes-native
  - ermes-protein
  - ermes-l96
  - ermes-dd
  - ermes-dm
  - ermes-qq
  - q6-ims-design
  - q6-ims-stress
  - q6-ims-key
  - q6-ims-c4wt
  - q6-ims-c4ims
  - q6-ims-c4mat
  - q6-ims-c6wt
  - q6-ims-c6ims
  - q6-ims-c6mat
  - q6-ims-missing
  - q6-ims-arwt
  - q6-ims-arims
  - q6-ims-armat
  - q6-ims-yawt
  - q6-ims-yaims
  - q6-ims-yamat
  - q6-ims-yamock
  - q6-ims-yapep
  - q6-ims-yah1-span
  - q6-ims-yah1-transit
  - q6-ims-direct
  - q6-ims-c4pep
  - q6-ims-c6pep
  - q6-ims-quant
  - q6-ims-proteinGroups
  - q6-ims-peptides
  - q6-ims-summary
  - q6-ims-parameters
  - coq4-import-abstract
  - coq6-c1-family-rule
  - q6-bypass-va
  - q6-bypass-dh
  - q6-bypass-hb
  - q6-bypass-structure
  - q6-bypass-background
  - q6-bypass-dose
  - q6-bypass-vec
  - q6-bypass-di
  - q6-bypass-mutant
  - q6-bypass-growth
  - q6-bypass-relative
  - q6-bypass-donor
  - q6-bypass-fixed
  - q6-bypass-opposite
  - q6-bypass-motif
  - q6-bypass-y07287
  - q6-bypass-stop
  - q6-bypass-tail
  - q6-bypass-promoter
  - q6-bypass-comparison
  - q6-bypass-doimo2
  - q6-bypass-doimo3
  - q6-bypass-omission
  - q6-bypass-proposal
  - q6-coq9-single
  - q6-geranyl-trace
  - q6-geranyl-extract
  - q6-geranyl-contrast
  - q6-geranyl-purified
  - q6-geranyl-units
  - q6-geranyl-alignment
  - q6-geranyl-metal
  - q6-geranyl-sites
  - q6-geranyl-allele
  - q6-geranyl-control
  - q6-geranyl-dmq
  - q6-geranyl-early
  - q6-geranyl-acid
  - q6-geranyl-amino
  - q6-geranyl-vanillate
  - q6-geranyl-tracer
  - q6-geranyl-vectors
  - q6-geranyl-isotope
  - q6-geranyl-precursors
  - q6-geranyl-diol
  - coq4-substitutions
  - q6-fd-direction
  - q6-fd-fdox
  - q6-fd-fdred
  - q6-fd-nadph
  - q6-fd-nadp
  - q6-fd-proton
  - q6-fd-c5
  - q6-fd-c1fd
  - q6-fd-c1net
  - q6-fd-bovine
  - q6-fd-depletion
  - q6-fd-position
  - q6-fd-replace
  - q6-fd-mix
  - q6-fd-return
  - q6-fd-arh
  - q6-fd-model
  - q6-fd-pos5
  - q6-fd-supply
  - q6-isc-role
  - q6-isc-holo
  - q6-isc-omission
  - q6-isc-bypass
  - q6-isc-sulfur
  - q6-isc-limit
  - q6-isc-redox
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: All 287 pathway links and eight detailed links resolve. The graph export
    preserves 2,559 direct and 388 endpoint evidence entries. The detailed mechanism
    retains 94 evidence entries. The other 20,839 exported edges are unchanged.
  target_ids:
  - WikiPathways:WP287
  evidence_ids:
  - projection
findings:
- finding_id: c1-mechanism
  issue_key: ubiquinol-20261213-c1-mechanism
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The route between the methoxylated acid and the hexaprenyl diol remains unresolved
    in yeast
  description: Yeast can form a C1-oxygenated product without prior C5 substitution
    under conditions that impair C5 modification. The corresponding reaction sequence
    during ordinary Q6 synthesis remains unresolved. The evidence does not identify
    the native immediate C1 substrate or establish release of a free methoxyphenol.
  target_ids:
  - WikiPathways:WP287
  field_paths:
  - mechanistic_edges
  - description
  - references
  - mechanistic_edges[causal-review-11]
  - mechanistic_edges[causal-review-12]
  - mechanistic_edges[causal-review-17]
  - mechanistic_edges[causal-review-18]
  - mechanistic_edges[causal-review-19]
  - mechanistic_edges[causal-review-29]
  - mechanistic_edges[causal-review-30]
  - mechanistic_edges[causal-review-31]
  - mechanistic_edges[causal-review-42]
  - mechanistic_edges[causal-review-7]
  - mechanistic_edges[causal-review-8]
  - mechanistic_edges[yeast-c1-decarboxylation-model]
  - mechanistic_edges[yeast-c1-hydroxylation-model]
  - mechanistic_edges[q6-methoxybenzoate-to-c1-model]
  - mechanistic_edges[q6-phenol-between-c1-models]
  - mechanistic_edges[q6-c1-diol-to-methylation-model]
  - mechanistic_edges[yeast-coq4-phenol-model]
  - reaction_mechanisms
  - mechanistic_edges[yeast-coq3-coq4-assembly]
  - mechanistic_edges[yeast-yah1-electron-transfer]
  - mechanistic_edges[yeast-coq6-transfer-to-c5]
  - mechanistic_edges[yeast-coq6-transfer-reduced-coq6]
  - mechanistic_edges[curated-c5-input-10001]
  - mechanistic_edges[yeast-pos5-nadh-kinase]
  - mechanistic_edges[yeast-pos5-kinase-to-cluster]
  - mechanistic_edges[yeast-pos5-yah1-maturation]
  - mechanistic_edges[yeast-pos5-q6-contribution]
  - mechanistic_edges[yeast-yah1-maturation-to-transfer]
  - mechanistic_edges[causal-review-6]
  - mechanistic_edges[causal-review-9]
  - mechanistic_edges[causal-review-10]
  - mechanistic_edges[curated-material-handoff-2]
  - mechanistic_edges[yeast-mhhb-to-q6-product]
  - mechanistic_edges[yeast-q6-labeled-dmq6]
  - mechanistic_edges[yeast-q6-glucose-dhhb-pool]
  - mechanistic_edges[yeast-q6-glucose-dmq6-pool]
  - mechanistic_edges[yeast-q6-glucose-q6-pool]
  - mechanistic_edges[yeast-q6-camp-dhhb-pool]
  - mechanistic_edges[yeast-q6-camp-q6-pool]
  - mechanistic_edges[id=yeast-coq9-coq4-abundance]
  - mechanistic_edges[id=yeast-coq9-coq6-abundance]
  - mechanistic_edges[id=yeast-coq9-c5-dependence]
  - mechanistic_edges[id=yeast-coq9-c6-dependence]
  - mechanistic_edges[id=yeast-q6-labeled-dmq6]
  - mechanistic_edges[id=yeast-coq8-dmq6-pool]
  - mechanistic_edges[id=coq4-yeast-q6-output]
  - mechanistic_edges[id=yeast-coq4-zinc-prediction]
  - mechanistic_edges[id=yeast-coq4-phenol-model]
  - mechanistic_edges[id=yeast-c1-decarboxylation-model]
  - mechanistic_edges[id=yeast-c1-hydroxylation-model]
  - mechanistic_edges[id=q6-methoxybenzoate-to-c1-model]
  - mechanistic_edges[id=q6-phenol-between-c1-models]
  - mechanistic_edges[id=q6-c1-diol-to-methylation-model]
  - mechanistic_edges[id=causal-review-31]
  - references[id=PMID:38014142]
  - references[id=DOI:10.1101/2023.11.13.566839]
  - mechanistic_edges[id=causal-review-3]
  - mechanistic_edges[id=causal-review-4]
  - mechanistic_edges[id=causal-review-5]
  - mechanistic_edges[id=curated-material-handoff-1]
  - mechanistic_edges[id=q6-whole-cell-ring-input]
  - mechanistic_edges[id=causal-review-42]
  - mechanistic_edges[id=causal-review-8]
  - mechanistic_edges[id=causal-review-11]
  - mechanistic_edges[id=curated-material-handoff-3]
  - mechanistic_edges[id=yeast-mhhb-to-q6-product]
  - mechanistic_edges[id=yeast-q6-labeled-hhb]
  - mechanistic_edges[id=yeast-coq7-dmq6-pool]
  - mechanistic_edges[id=yeast-coq7-q6-pool]
  - references[id=PMID:8621692]
  - references[id=PMID:7625838]
  - references[id=PMID:5166547]
  - mechanistic_edges[id=causal-review-15]
  - mechanistic_edges[id=causal-review-16]
  - mechanistic_edges[id=causal-review-24]
  - mechanistic_edges[id=causal-review-38]
  - mechanistic_edges[id=cofactor-80d8170f8e3f]
  - mechanistic_edges[id=yeast-coq7-coq6-abundance]
  - mechanistic_edges[id=yeast-ptc7-coq7-phosphorylation]
  - mechanistic_edges[id=yeast-mn-dmq6-pool]
  - mechanistic_edges[id=yeast-mn-q6-pool]
  - mechanistic_edges[id=yeast-mn-coq7-activity]
  - mechanistic_edges[id=yeast-coq7-coq9-abundance]
  - references[id=DOI:10.1038/s41467-022-33641-x]
  - references[id=PMID:26497406]
  - references[id=PMID:21812761]
  - mechanistic_edges[id=yeast-coq8-q6-synthesis]
  - mechanistic_edges[id=yeast-coq8-coq4-abundance]
  - mechanistic_edges[id=yeast-coq8-pphb6-pool]
  - mechanistic_edges[id=yeast-coq8-hydrolysis-q6]
  - mechanistic_edges[id=yeast-coq4-coq9-reporter]
  - mechanistic_edges[id=yeast-coq6-coq9-domains]
  - mechanistic_edges[id=yeast-coq8-coq9-domains]
  - mechanistic_edges[id=yeast-coq8-coq4-domains]
  - mechanistic_edges[id=yeast-coq8-coq6-domains]
  - references[id=PMID:30674579]
  - references[id=DOI:10.1083/jcb.201808044]
  - mechanistic_edges[id=yeast-q6-oxygen-tracer]
  - references[id=PMID:26260787]
  - mechanistic_edges[id=yeast-clioquinol-hhb]
  - mechanistic_edges[id=yeast-clioquinol-dmq6]
  - mechanistic_edges[id=yeast-clioquinol-q6]
  - mechanistic_edges[id=yeast-coq4-hhb-pool]
  - participants[id=CHEBI:74460]
  - references[id=PMID:43226778]
  - references[id=CHEBI:74460]
  - mechanistic_edges[id=causal-review-23]
  - mechanistic_edges[id=yeast-yah1-q6-requirement]
  - mechanistic_edges[id=yeast-coq6-transfer-to-c5]
  - mechanistic_edges[id=yeast-coq9-pathway-support]
  - mechanistic_edges[id=yeast-q6-labeled-4hp]
  - mechanistic_edges[id=yeast-flx1-4hp]
  - mechanistic_edges[id=yeast-flx1-q6]
  - mechanistic_edges[id=yeast-fad1-flx1-rescue]
  - mechanistic_edges[id=yeast-fad1-mitochondria]
  - mechanistic_edges[id=yeast-fad1-cytosol]
  - mechanistic_edges[id=yeast-fad1-synthesis]
  - mechanistic_edges[id=yeast-fad1-fmn]
  - mechanistic_edges[id=yeast-fad1-atp]
  - mechanistic_edges[id=yeast-fad1-proton]
  - mechanistic_edges[id=yeast-fad1-product]
  - mechanistic_edges[id=yeast-fad1-ppi]
  - mechanistic_edges[id=yeast-fad1-coq6-supply]
  - participants[id=PubChem:4561]
  - participants[id=UniProtKB:P40464]
  - participants[id=UniProtKB:P38913]
  - participants[id=CHEBI:58210]
  - participants[id=GO:0005829]
  - references[id=PMID:14555654]
  - references[id=PMID:34575116]
  - references[id=PMID:7799934]
  - references[id=PMID:8631763]
  - references[id=PubChem:4561]
  - references[id=RHEA:17238]
  - references[id=UniProtKB:P38913]
  - references[id=UniProtKB:P40464]
  - reactions[id=RHEA:17238]
  - mechanistic_edges[id=yeast-grx5-yah1-maturation]
  - mechanistic_edges[id=yeast-yah1-maturation-to-transfer]
  - references[id=PMID:40074084]
  - mechanistic_edges[id=yeast-coq8-complex-organization]
  - mechanistic_edges[id=yeast-coq4-dmq6-pool]
  - mechanistic_edges[id=yeast-coq4-q6-pool]
  - references[id=PMID:18474229]
  - references[id=DOI:10.1016/j.bbrc.2008.04.172]
  - references[id=hdl:11577/3469813]
  - references[id=hdl:20.500.12608/122118]
  - mechanistic_edges[id=causal-review-26]
  - mechanistic_edges[id=causal-review-34]
  - mechanistic_edges[id=yeast-coq1-elongation]
  - mechanistic_edges[id=yeast-coq1-to-coq2]
  - mechanistic_edges[id=yeast-coq1-q6-biosynthesis]
  - mechanistic_edges[id=yeast-coq1-coq4-abundance]
  - mechanistic_edges[id=yeast-added-q6-coq4]
  - references[id=PMID:2198286]
  - references[id=PMID:1740455]
  - references[id=PMID:18540885]
  - references[id=PMID:15548532]
  - references[id=PMID:8765142]
  - references[id=PMID:9708911]
  - mechanistic_edges[id=causal-review-44]
  - mechanistic_edges[id=yeast-coq4-inner-face]
  - mechanistic_edges[id=yeast-coq5-inner-face]
  - mechanistic_edges[id=yeast-oct1-gene-product]
  - mechanistic_edges[id=yeast-oct1-matrix]
  - mechanistic_edges[id=yeast-oct1-coq5-processing]
  - mechanistic_edges[id=yeast-oct1-processing-matrix]
  - mechanistic_edges[id=yeast-oct1-coq5-input]
  - mechanistic_edges[id=yeast-oct1-coq5-output]
  - mechanistic_edges[id=yeast-oct1-coq5-stability]
  - mechanistic_edges[id=yeast-oct1-processing-to-q6]
  - mechanistic_edges[id=yeast-oct1-hhb-pool]
  - mechanistic_edges[id=yeast-oct1-q6-pool]
  - reactions[id=GO:0034982]
  - participants[id=Entrez:853724]
  - participants[id=UniProtKB:P35999]
  - references[id=Entrez:853724]
  - references[id=UniProtKB:P35999]
  - references[id=GO:0034982]
  - references[id=PMID:29220658]
  - references[id=DOI:10.1016/j.molcel.2017.11.023]
  - mechanistic_edges[id=yeast-coq10-new-q6]
  - mechanistic_edges[id=yeast-coq10-q-complex]
  - mechanistic_edges[id=yeast-coq11-new-q6]
  - mechanistic_edges[id=yeast-coq11-q-complex]
  - mechanistic_edges[id=yeast-mdm10-q-complex]
  - mechanistic_edges[id=yeast-mdm10-ddmq6-pool]
  - mechanistic_edges[id=yeast-mdm12-q-complex]
  - mechanistic_edges[id=yeast-mdm12-ddmq6-pool]
  - mechanistic_edges[id=yeast-mdm34-q-complex]
  - mechanistic_edges[id=yeast-mdm34-ddmq6-pool]
  - mechanistic_edges[id=yeast-mmm1-q-complex]
  - mechanistic_edges[id=yeast-coq10-coq4-abundance]
  - references[id=UniProtKB:P18409]
  - references[id=UniProtKB:Q92328]
  - references[id=UniProtKB:P53083]
  - references[id=UniProtKB:P41800]
  - references[id=PMID:39343004]
  - references[id=PMID:30937424]
  - mechanistic_edges[id=yeast-coq4-ims-prediction]
  - mechanistic_edges[id=yeast-coq6-ims-prediction]
  - mechanistic_edges[id=yeast-coq6-inner-face]
  - mechanistic_edges[id=yeast-arh1-inner-membrane]
  - mechanistic_edges[id=yeast-yah1-matrix]
  - mechanistic_edges[id=yeast-yah1-electron-transfer]
  - participants[id=GO:0005758]
  - references[id=PMID:40524011]
  - references[id=DOI:10.1038/s44318-025-00486-1]
  - mechanistic_edges[id=yeast-vanillic-acid-q6]
  - mechanistic_edges[id=yeast-dihydroxybenzoic-acid-q6]
  - mechanistic_edges[id=yeast-hydroxybenzoic-acid-q6-competition]
  - mechanistic_edges[id=yeast-hydroxybenzoic-acid-4hp]
  - mechanistic_edges[id=yeast-coq8-bypass-q6]
  - mechanistic_edges[id=yeast-coq6-tail-q6]
  - participants[id=CHEBI:30816]
  - participants[id=CHEBI:36062]
  - participants[id=CHEBI:30763]
  - references[id=PMID:24140869]
  - references[id=CHEBI:30816]
  - references[id=CHEBI:36062]
  - references[id=CHEBI:30763]
  - mechanistic_edges[id=yeast-vanillic-acid-dmq6]
  - mechanistic_edges[id=yeast-coq8-4hp-pool]
  - references[id=DOI:10.64898/2026.11.29.768455]
  - references[id=PMID:19022396]
  - references[id=PMID:21944752]
  - references[id=PMID:22593570]
  - references[id=UniProtKB:O13525]
  - mechanistic_edges[id=yeast-ferredoxin-reductase]
  - mechanistic_edges[id=yeast-ferredoxin-oxidized]
  - mechanistic_edges[id=yeast-ferredoxin-nadph]
  - mechanistic_edges[id=yeast-ferredoxin-reduced]
  - mechanistic_edges[id=yeast-ferredoxin-nadp]
  - mechanistic_edges[id=yeast-ferredoxin-proton]
  - mechanistic_edges[id=yeast-ferredoxin-supply-c5]
  - mechanistic_edges[id=yeast-ferredoxin-return-c5]
  - mechanistic_edges[id=causal-review-30]
  - mechanistic_edges[id=causal-review-29]
  - mechanistic_edges[id=causal-review-18]
  - references[id=PMID:12727869]
  - references[id=PMID:20534343]
  - references[id=PMID:38141230]
  - references[id=PMID:9727014]
  - references[id=RHEA:12261]
  - references[id=RHEA:20127]
  - references[id=RHEA:20361]
  - references[id=RHEA:44773]
  - references[id=RHEA:81280]
  - references[id=UniProtKB:P48360]
  - references[id=UniProtKB:P53318]
  - reactions[id=RHEA:20127]
  evidence_ids:
  - native
  - methoxy-mitochondrial-conversion
  - d273-dihydroxy-product
  - ncyc74-mitochondrial-phenol
  - ncyc74-strain-authority
  - predecessor
  - source-bindings
  - wp287-ring-series
  - methoxy-acid-product
  - c1-formal-loss
  - c1-nucleotide-model
  - c1-ferredoxin-model
  - diol-acceptor
  - yeast-coq4-in-hosts
  - ancestral-c1-comparison
  - coq6-mbp-flavin
  - coq8-reference
  - coq8-organization
  - coq8-complex-rescue
  - coq8-ring-tracer
  - coq8-abc1-mutants
  - q6-gpml-roles
  - coq4-c1-family-rule
  - coq6-c1-family-rule
  - coq4-substitutions
  - yah1-depletion-lipid
  - coq3-yeast-acid-control
  - coq5-ring-label
  - coq5-methyl-acceptor
  - q6-ddmq-pair
  - dmq6-isotope-sensitivity
  - q6-pos5-phenotype
  - pos5-identity
  - coq8-tetrapod-comparison
  - q6-order-scheme
  - q6-order-pathways
  - q6-order-lyase
  - q6-order-hydroxylase
  - q6-order-sgd
  - q6-order-coq4-rule
  - q6-order-coq6-rule
  - q6-order-first-model
  - q6-order-early-coq6
  - q6-order-later-coq6
  - q6-order-native
  - q6-order-avidin
  - q6-order-decarboxylation
  - q6-order-nadph
  - q6-order-ferredoxin
  - q6-order-phenol
  - q6-order-diol
  - q6-redox-yah1-oxidation
  - q6-redox-yah1-flavin-response
  - q6-redox-reduction-controls
  - q6-redox-reductase-substitution
  - q6-redox-two-electron-scheme
  - q6-redox-monomer-fad
  - q6-redox-arh1-depletion
  - q6-redox-early-yah1-model
  - q6-redox-yah1-phenols
  - q6-redox-c5-phenol
  - q6-redox-c5-bypass
  - q6-redox-coq6-abundance
  - q6-redox-c5-annotation
  - q6-pos5-identity
  - q6-pos5-sequence
  - q6-pos5-clone
  - q6-pos5-test
  - q6-pos5-readout
  - q6-pos5-loss
  - q6-pos5-fusion
  - q6-pos5-matrix
  - q6-pos5-binding
  - q6-pos5-cif
  - q6-pos5-equation
  - q6-pos5-biogenesis
  - q6-pos5-apo
  - q6-pos5-chase
  - q6-pos5-reporter
  - q6-pos5-model
  - q6-pos5-assembly
  - q6-pos5-maturation
  - q6-pos5-plot
  - q6-pos5-background
  - q6-pos5-boundary
  - q6-pos5-termnadh
  - q6-pos5-termatp
  - q6-pos5-termadp
  - q6-pos5-termnadph
  - q6-pos5-termhydron
  - q6-redox-cluster-child
  - q6-redox-yah1-iron-sulfur
  - q6-redox-yah1-cluster
  - q6-redox-yah1-complementation
  - q6-pos5-coq4-tracer
  - q6-pool-identity
  - q6-pool-series
  - q6-pool-dmq
  - q6-pool-model
  - q6-pool-addback
  - q6-pool-controls
  - q6-pool-synthesis
  - q6-pool-fractions
  - q6-pool-heat
  - q6-pool-names
  - q6-pool-citation
  - q6-pool-growth
  - q6-check-abstract
  - q6-check-correction
  - q6-check-rescue-origin
  - q6-check-rescue-growth
  - q6-check-rescue-lipids
  - q6-check-rescue-extent
  - q6-coq9-trace
  - q6-coq9-early
  - q6-coq9-late
  - q6-coq9-double
  - q6-coq9-blot
  - q6-coq9-coq4
  - q6-coq9-coq6
  - q6-coq9-wild
  - q6-coq9-enrich
  - q6-coq9-caption
  - q6-coq9-methods
  - q6-coq9-profiles
  - q6-coq4-order-genotype
  - q6-coq4-order-yeast
  - q6-coq4-order-identity
  - q6-coq4-order-control
  - q6-coq4-order-tracer
  - q6-coq4-order-single
  - q6-coq4-order-oxygen
  - q6-coq4-order-peaks
  - q6-coq4-order-first
  - q6-coq4-order-second
  - q6-coq4-order-converge
  - q6-coq4-order-metal
  - q6-coq4-order-image-three
  - q6-coq4-order-image-four
  - q6-coq4-order-label
  - q6-coq4-order-positions
  - q6-coq4-order-substrate
  - q6-carbon-identity
  - q6-carbon-growth
  - q6-carbon-carboxyl
  - q6-carbon-separation
  - q6-carbon-mass
  - q6-carbon-allele
  - q6-carbon-number
  - q6-carbon-sequence
  - q6-carbon-loss
  - q6-carbon-integrated
  - q6-carbon-trace
  - q6-carbon-pulse
  - q6-carbon-chase
  - q6-carbon-species
  - q6-carbon-mito
  - q6-carbon-method
  - q6-carbon-abundance
  - q6-carbon-balance
  - q6-carbon-scope
  - q6-carbon-retention
  - q6-redox-mn
  - q6-redox-cat
  - q6-redox-coq9
  - q6-redox-dm
  - q6-redox-q6
  - q6-redox-series
  - q6-redox-assay
  - q6-redox-oxidation
  - q6-redox-genetic
  - q6-redox-dose
  - q6-redox-rescue
  - q6-redox-pools
  - q6-redox-assembly
  - q6-redox-blot
  - q6-redox-purified
  - q6-redox-metal
  - q6-redox-doseconflict
  - q6-redox-bypass
  - q6-redox-variants
  - q6-redox-sites
  - q6-redox-cycle
  - q6-redox-historical
  - q6-redox-channeling
  - coq8-abundance
  - coq8-foreign
  - coq8-alternative
  - coq8-selective
  - coq8-tracer
  - coq8-alleles
  - coq8-r2
  - coq8-r6
  - coq8-r-xml
  - coq8-s-xml
  - coq-domain-strain
  - coq-domain-reporter
  - coq-domain-deletions
  - coq-domain-stability
  - coq-domain-bypass
  - coq-domain-amount
  - coq-domain-gel
  - coq-domain-identity
  - coq-domain-early
  - coq-domain-late
  - coq-domain-pool
  - coq-domain-rescue
  - coq-domain-coq4
  - coq-domain-coq6
  - coq-domain-allele
  - coq-domain-sequence
  - coq-domain-jcb-fig3
  - coq-domain-jcb-fig4
  - coq-domain-jcb-fig5
  - coq-domain-oxygen
  - coq-domain-alternative
  - coq4-tracer-identity
  - coq4-tracer-pools
  - coq4-tracer-early
  - coq4-tracer-tracer
  - coq4-tracer-controls
  - coq4-tracer-hhb
  - coq4-tracer-deletion
  - coq4-tracer-dmq
  - coq4-tracer-q
  - coq4-tracer-interpretation
  - q6-hydroquinone-constitution
  - q6-hydroquinone-mass
  - q6-hydroquinone-feeding
  - q6-hydroquinone-ion
  - q6-hydroquinone-spectrum
  - q6-hydroquinone-tracer
  - q6-hydroquinone-guard
  - q6-hydroquinone-labeled
  - q6-hydroquinone-flxStrain
  - q6-hydroquinone-flxPool
  - q6-hydroquinone-rescue
  - q6-hydroquinone-residual
  - q6-hydroquinone-bypass
  - q6-hydroquinone-fadId
  - q6-hydroquinone-flxId
  - q6-hydroquinone-flxGenetics
  - q6-hydroquinone-export
  - q6-hydroquinone-synthetase
  - q6-hydroquinone-fractions
  - q6-hydroquinone-dual
  - q6-hydroquinone-equation
  - q6-hydroquinone-fmn
  - q6-hydroquinone-atp
  - q6-hydroquinone-proton
  - q6-hydroquinone-product
  - q6-hydroquinone-ppi
  - q6-hydroquinone-dual-fig3
  - q6-hydroquinone-5353837
  - q6-hydroquinone-10459220
  - q6-hydroquinone-85148760
  - q6-hydroquinone-5280824
  - q6-hydroquinone-440790
  - q6-hydroquinone-57346794
  - grx5-yah1-label
  - grx5-yah1-stage
  - grx5-yah1-fraction
  - coq4-rescue-assay
  - coq4-rescue-q
  - coq4-rescue-dmq
  - coq4-rescue-strain
  - coq4-rescue-extra
  - coq4-rescue-termini
  - coq4-rescue-plasmids
  - coq1-chain-lane
  - coq1-chain-restore
  - coq1-chain-second
  - coq1-chain-loss
  - coq1-chain-replace
  - coq1-chain-added
  - coq1-chain-ispb
  - coq1-chain-range
  - oct1-gene
  - oct1-oct
  - oct1-matrix
  - oct1-activesite
  - oct1-go
  - oct1-ref4
  - oct1-ref5
  - oct1-tag
  - oct1-coq4
  - oct1-coq5
  - oct1-mutant
  - oct1-peptides
  - oct1-recombinant
  - oct1-activity
  - oct1-reporter
  - oct1-chase
  - oct1-thermal
  - oct1-rescue
  - oct1-lipids
  - oct1-scheme
  - oct1-screen
  - oct1-screenlipids
  - oct1-condition
  - oct1-hhb
  - coq5-identity
  - coq5-allele-series
  - q6-order-coq5-loss
  - coq4-rescue-junction
  - coq10-reference
  - coq11-reference
  - coq10-stage-dependence
  - coq10-coq11-compensation
  - ermes-dd
  - ermes-dm
  - ermes-pulse
  - ermes-late
  - ermes-oxidation
  - ermes-whole
  - ermes-mito
  - ermes-mitodmq
  - ermes-protein
  - ermes-native
  - ermes-gel
  - ermes-constructs
  - ermes-loss
  - q6-ims-design
  - q6-ims-stress
  - q6-ims-key
  - q6-ims-c4wt
  - q6-ims-c4ims
  - q6-ims-c4mat
  - q6-ims-c6wt
  - q6-ims-c6ims
  - q6-ims-c6mat
  - q6-ims-missing
  - q6-ims-arwt
  - q6-ims-arims
  - q6-ims-armat
  - q6-ims-yawt
  - q6-ims-yaims
  - q6-ims-yamat
  - q6-ims-yamock
  - q6-ims-yapep
  - q6-ims-yah1-span
  - q6-ims-yah1-transit
  - q6-ims-direct
  - q6-ims-c4pep
  - q6-ims-c6pep
  - q6-ims-quant
  - q6-ims-proteinGroups
  - q6-ims-peptides
  - q6-ims-summary
  - q6-ims-parameters
  - coq4-import-abstract
  - q6-redox-arh1-fractionation
  - q6-redox-yah1-targeting
  - q6-bypass-va
  - q6-bypass-dh
  - q6-bypass-hb
  - q6-bypass-structure
  - q6-bypass-background
  - q6-bypass-dose
  - q6-bypass-vec
  - q6-bypass-di
  - q6-bypass-mutant
  - q6-bypass-growth
  - q6-bypass-relative
  - q6-bypass-donor
  - q6-bypass-fixed
  - q6-bypass-opposite
  - q6-bypass-motif
  - q6-bypass-y07287
  - q6-bypass-stop
  - q6-bypass-tail
  - q6-bypass-promoter
  - q6-bypass-comparison
  - q6-bypass-doimo2
  - q6-bypass-doimo3
  - q6-bypass-omission
  - q6-bypass-proposal
  - q6-coq9-single
  - q6-geranyl-trace
  - q6-geranyl-extract
  - q6-geranyl-contrast
  - q6-geranyl-purified
  - q6-geranyl-units
  - q6-geranyl-alignment
  - q6-geranyl-metal
  - q6-geranyl-sites
  - q6-geranyl-allele
  - q6-geranyl-control
  - q6-geranyl-dmq
  - q6-geranyl-early
  - q6-geranyl-acid
  - q6-geranyl-amino
  - q6-geranyl-vanillate
  - q6-geranyl-tracer
  - q6-geranyl-vectors
  - q6-geranyl-isotope
  - q6-geranyl-precursors
  - q6-geranyl-diol
  - q6-fd-direction
  - q6-fd-fdox
  - q6-fd-fdred
  - q6-fd-nadph
  - q6-fd-nadp
  - q6-fd-proton
  - q6-fd-c5
  - q6-fd-c1fd
  - q6-fd-c1net
  - q6-fd-bovine
  - q6-fd-depletion
  - q6-fd-position
  - q6-fd-replace
  - q6-fd-mix
  - q6-fd-return
  - q6-fd-arh
  - q6-fd-model
  - q6-fd-pos5
  - q6-fd-supply
  - q6-isc-holo
  - q6-isc-limit
  - q6-isc-redox
  normalization_reason: The phenol’s chromatographic detection in yeast resolves its
    occurrence in an organelle preparation. The pathway-specific elementary reaction
    assignments remain open.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T210706Z-ubiquinol-yeast-causal-graph
    finding_id: c1-mechanism
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-ubiquinol-yeast-coq4-native-and-geranyl
    finding_id: c1-mechanism
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-yeast-q6-oxygen-c1-and-metals
    finding_id: c1-mechanism
  - repository: CultureBotAI/PathwayMech
    review_id: 20261216T011652Z-yeast-ncyc74-mitochondrial-methoxyphenol
    finding_id: c1-mechanism
  - repository: CultureBotAI/PathwayMech
    review_id: 20261218T135732Z-yeast-coq8-and-c1-transfers
    finding_id: c1-mechanism
  - repository: CultureBotAI/PathwayMech
    review_id: 20261219T193648Z-yeast-q6-intermediates-assembly-and-phosphorylation
    finding_id: c1-mechanism
  - repository: CultureBotAI/PathwayMech
    review_id: 20261220T103054Z-yeast-q6-assembly-and-c1-donor-comparison
    finding_id: c1-mechanism
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T082346Z-yeast-yah1-coq6-electron-transfer
    finding_id: c1-mechanism
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T120646Z-yeast-pos5-yah1
    finding_id: c1-mechanism
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T193206Z-yeast-q6-glucose-and-camp
    finding_id: c1-mechanism
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T222919Z-yeast-coq9-lipid-and-protein-effects
    finding_id: c1-mechanism
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T014207Z-yeast-coq4-reaction-order
    finding_id: c1-mechanism
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T052002Z-yeast-q6-carboxyl-label
    finding_id: c1-mechanism
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T145747Z-yeast-q6-redox
    finding_id: c1-mechanism
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T193002Z-yeast-coq8-atpase
    finding_id: c1-mechanism
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T030020Z-yeast-coq-domains
    finding_id: c1-mechanism
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T095711Z-yeast-coq4-tracer
    finding_id: c1-mechanism
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T143731Z-yeast-coq6-hydroquinone
    finding_id: c1-mechanism
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T192012Z-yeast-grx5-yah1
    finding_id: c1-mechanism
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T004025Z-yeast-coq4-complementation
    finding_id: c1-mechanism
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T042755Z-yeast-coq1-chain
    finding_id: c1-mechanism
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T101822Z-yeast-oct1-coq5
    finding_id: c1-mechanism
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T155754Z-yeast-coq10-mdm12
    finding_id: c1-mechanism
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T212056Z-yeast-coq4-proximity
    finding_id: c1-mechanism
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T062831Z-yeast-coq6-bypass
    finding_id: c1-mechanism
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T131748Z-yeast-coq4-geranyl
    finding_id: c1-mechanism
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T181954Z-yeast-coq-ferredoxin
    finding_id: c1-mechanism
  disposition_reason: The experiments distinguish cluster acquisition from the electron
    donor role of mature Yah1. They do not trace those electrons into the C1 reaction,
    identify the native C1 substrate, order the oxygenations or establish release
    of a free six-unit phenol. The C1 finding remains open.
actions:
- action_id: resolve-native-c1
  description: Seek primary yeast evidence identifying the immediate substrate and
    product at C1, including chain length, C5 substitution and redox state. Distinguish
    release of a six-unit phenol from coupled oxygenation and identify the carrier
    separately from upstream NADPH supply. Require direct activity evidence to distinguish
    catalysis from loss of complex assembly.
  finding_ids:
  - c1-mechanism
  target_ids:
  - WikiPathways:WP287
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain original source and distinguish yeast protein assays from ancestral or
    heterologous inferences.
  - Document exact substrate, product, electron donor and construct; do not infer
    step order from pathway layout.
  - Apply supported changes through native history and save a successor scientific
    review.
limitations:
- The NCYC 74 phenol assignment rests on radio-TLC and rechromatography. Fig. 1 follows
  label from preaccumulated HHB. It does not follow isolated phenol into Q6, quantify
  flux in intact cells or identify the immediate C1 enzyme or donor.
- The methoxy experiment is available here through the authors’ original abstract.
  It identifies the source of the precursor and states the oxidized endpoint, but
  leaves the strain used to prepare those mitochondria unspecified. The D273-10B product
  was identified in a separate experiment. The reported m/z 518 fragment cannot establish
  an intermediate isolated from cells.
- The preprint is version 1. Its yeast assay used the geranyl C10 analog in bacterial
  crude extract. The plant isotope, metal, mutagenesis and purified-protein data are
  distinct. The 2026 ancestral H142A/H146A comparison and the 2024 human D164A complementation
  concern other proteins.
- The original Marbois Fig. 3 image and legend establish the relative HPLC peaks.
  The authors assigned the fraction-15 material by comparison with prior work. The
  2001 COQ4 complementation result comes from the abstract of Belogrudov et al. (PMID:11469793).
  The separate COQ8 evidence comes from the archived full text and figures of Do et
  al. (PMID:11279158). Xie Fig. 7 and the 2026 supplementary figures were read as
  original PDF pages. The geranyl product call comes from the v1 main Results and
  Fig. 5G legend.
- The displayed yeast protein sequence matches O13525. The individual expression clone
  was not independently sequenced here.
- The isotope experiment measured intact oxidized Q6. Its mass shift counts oxygen
  atoms and supplies no individual site occupancy or reductant measurement. The HPLC
  mutant lipid differs from the methoxyphenol of the issued diagram. Its accumulation
  establishes a possible order in the tested mutant backgrounds.
- The Coq2 experiments retain other mitochondrial enzymes and do not count bound Mg.
  For yeast Coq3 the magnesium requirement remains a rule-based prediction. The yeast
  Coq7 measurements give total Mn/Fe ratios and an analog-dependent NADH oxidation
  rate; absolute Fe occupancy, valence and native hexaprenyl-product rates were not
  measured. Figure 5i labels external MnCl₂ at 5 mM while source-data sheet I labels
  the exposed group 10 mM.
- For Stefely and Reidenbach the evidence comes from NCBI archival article text and
  legends. The XML versions exclude figure images. The Reidenbach strain list identifies
  BY4742 for the analog-sensitive experiments and W303 for separate rescue assays.
- Do et al. use D273-10B in panel A and D273-10B/A1 in Table I and the Fig. 1 legend.
  The HHB call rests on coelution. The carboxyl-specific tracer result was reported
  without data.
- The Coq3 native gel comparisons span different yeast backgrounds. The proteins carry
  tags, which also affected Coq8 fractionation. Neither complex recovery nor a phosphatase-sensitive
  spot identifies a direct kinase substrate.
- The single-copy yeast COQ3 control supports methylation of a farnesylated acid and
  demethyl-Q3. The earlier carboxylated substrate result with rat COQ3 used a separate
  construct. The Coq5 assay supplied a shorter quinone. The redox forms in the yeast
  enzyme equations cannot be read directly from oxidized products after extraction.
- The earlier coq7 deletion study reported detectable labeled DMQ6 only after supplementation.
  A more sensitive analysis detected a small signal even without supplementation.
  The added Q6 contained DMQ6. The labeled signal distinguishes new synthesis from
  this contamination. Neither peak area nor Q6 equivalents give an absolute DMQ6 concentration.
- The Coq9 temperature-sensitive allele, the stop at Gln151 and the deletion are distinct.
  Coq7 detection in the first temperature series was limited. The deamination experiment
  used pABA. The separate human rescue study measured incorporation from 4-hydroxybenzoate
  in the temperature-sensitive strain.
- The Coq9 and Coq11 CNAP tags impaired labeling despite preserved respiratory growth.
  Complex purification and native migration support association. They do not assign
  a direct binding partner or lipid-transfer step. The two COQ11 deletion studies
  differ in strain, medium and labeling interval.
- The phosphatase paper disagrees with the PTC7 disruption annotation about Coq7 phosphorylation
  and differs internally at residue 32. Release of phosphate from a recombinant substrate
  does not establish a site-specific effect. The independent report of unchanged Q
  after PTC7 deletion comes from the main text. The supplemental Figure S1C was not
  inspected.
- The Pos5 comparison lists strains with different backgrounds and a Q6 internal standard
  without an explicit exception for the budding yeast measurement. Precursor rescue
  in fission yeast and reconstructed tetrapod protein assays cannot identify the immediate
  donor in budding yeast.
- The curator performed this self-review without independent or human sign-off.
- The two 2005 articles were checked in full locally. The capture samples differ in
  background and in the presence of the tag. Coelution, capture and loss of a high-mass
  band cannot resolve pairwise contacts, subunit counts or direct catalytic roles.
- The early and later W303 studies recovered different amounts of Coq3. The later
  study discusses preparation effects without isolating them. Added Q6, extra Coq8
  and retention of a variant protein are different comparisons. The extract blots
  include changes in proteins outside the pathway.
- The family rules and the Rhea equations define possible reactions. The two ferredoxin
  components describe redox states of a generic carrier. They do not identify Yah1
  at C1. Figure 1A places Yah1 and Arh1 at C5 and leaves C1 unresolved.
- The 2024 Coq6 and Yah1 proteins lack their targeting segments. The 508 nm trace
  follows the donor after pre-reduction. The flavin trace used a human reductase.
  The generic labels in Figure 7D and the interpretation naming Arh1 cannot substitute
  for an assay with yeast Arh1. Supplementary panels were not inspected.
- The two reported values of approximately 0.85 FAD per chain refer to different samples.
  The older experiment used a tetrameric MBP fusion and the later one a tag-cleaved
  monomer. Neither measures occupancy or oligomeric state in intact mitochondria.
- The W303 depletion controls, including the two conditional strain rows in Table
  S1, were checked against the HAL manuscript. Protein targeting and membrane fractionation
  were assessed from the Barros and Lacour abstracts and reviewed protein records.
  S288C identifiers anchor the proteins without establishing identity of the experimental
  strains.
- The C5 equation uses two formal ferredoxin equivalents. The measured spectra establish
  the direction of transfer without counting carrier events per hydroxylated substrate.
  The site of transfer and its coupling to the C5 reaction remain predictions. The
  Arh1 FAD annotation rests on similarity.
- The 2003 authors reported a functional S180L allele and partial proteolysis during
  purification. The NADH complex in 3AFO models Ser180. The kinetic comparisons cannot
  be pooled or assigned to this sequence difference.
- The His-tagged precursor experiment measures cluster acquisition on imported Yah1.
  Import and labeling were concurrent in the deletion comparison. The separate experiment
  with NADH after import does not determine the amount of imported protein in each
  genotype.
- The 2010 source consists of the indexed abstract and selected full-text passages,
  including the authors’ descriptions of Figures 3B and 6B. The assessment uses no
  densitometry from the images. The 2011 structure comparison uses the indexed abstract
  and original mmCIF.
- The Q6 plot uses optical density in panel B despite the per-cell description in
  the legend. The genetic backgrounds differ and the general method leaves the use
  of a Q6 internal standard unclear. The targeting and supplementation results concern
  fission yeast Q10.
- The additional 2026 tracer comparison uses the publisher’s Figure 5 text for budding
  yeast. The figure legend and accompanying result support the reported accumulation
  qualitatively. No image values were extracted.
- The glucose series measures steady-state amounts per dry weight. A zero in a table
  does not establish molecular absence. The graph uses D-glucose for the medium component
  measured with glucose oxidase and the anion for cAMP. The experiments do not resolve
  anomer or protonation state.
- The cAMP comparison used protoplasts. The fractionation study normalized the recovery
  of mitochondrial ubiquinone-6 to a difference between two pools. It did not measure
  an 80% yield of product or identify the cytosolic component.
- The later growth series followed two quinones in CEN.PK2–1C. It did not independently
  identify the precursor that accumulated in the earlier glucose series. Its Discussion
  and the original table name different lipids.
- The COQ4 complementation panels support recovery of mitochondrial quinones. The
  bar heights do not establish equality with wild type. The experiment cannot distinguish
  structural support of the complex from direct catalysis at C1.
- The text of the correction to the 1981 dihydroxybenzoate report was unavailable.
  Its abstract and correction metadata are context only. The separate mitochondrial
  conversion of the methoxylated acid comes from another article.
- The 4-HP peak and the methoxyphenol in the model differ in substitution. The detected
  form can also differ from the intracellular redox state. The two labeled products
  could arise along separate routes.
- The Coq6 M469X comparison changes both the COQ9 background and Coq8 expression.
  Detectable protein does not establish the catalytic competence of each preparation.
  The growth rescue and the DMQ6 fraction are indirect measures.
- Human structural and binding data cannot establish direct transfer in yeast. Enrichment
  with tagged yeast Coq9 may reflect lipid recovery with the complex. The proteomics
  P values match different intensity scales for the two variants. Both calculations
  give the same set of proteins passing the combined cutoffs.
- The Figure S6D strain discrepancy and the use of pABA preclude treating that series
  as a direct yeast 4-hydroxybenzoate tracer experiment. The spreadsheet and figures
  describe the same study.
- PMC7616408 provides the same image content for Figures 3 and 4. The Figure 3 comparison
  uses page 17 of the November 2023 preprint, with the conditions checked against
  the published Methods and Results. The published supplement was unavailable. Figures
  S2 to S4 refer to the preprint supplement.
- In Figure S2E the yeast cells also overexpressed Coq8. D164A is a human variant.
  Growth on glycerol cannot identify an immediate product or a metal bound by yeast
  Coq4.
- The Q8 isotope fractions concern E. coli. The phenol controls use nine- and ten-unit
  lipids in C. glutamicum. An undetected peak does not rule out an enzyme-bound or
  short-lived intermediate in either system.
- Both routes in Figure S4 are proposals. They agree on the product supplied to Coq5.
  The two C1 arrows in WP287 and the alternative electron carrier model do not establish
  release of the intervening phenol.
- The carboxyl and uniform tracer profiles in C97 used a different fractionation from
  the NM101 mass spectra. Loss of the label does not establish the immediate decarboxylation
  substrate, identify a catalyst or measure CO₂ evolution.
- The early acid percentages come from the indexed abstract of Poon et al. They are
  fractions of recovered radioactivity. The two methyl derivatives arose during analysis.
  No native methylation step follows from their detection.
- Table 5 of Ah Law et al. compares two batches of yeast. The product row includes
  more than one ubiquinone homologue and the recovered counts do not balance exactly.
  The chase supports relative order without specifying the redox state used by the
  native enzyme.
- The labeled phenol fraction in NCYC 74 mitochondria and the negative whole-cell
  phenol result in baker’s yeast involve different preparations and assays. The mold
  experiment with a longer, partially saturated side chain cannot resolve the yeast
  intermediate.
- The 39-residue numbering change reconciles the two reports of coq7-1. Sequence agreement
  at reference positions does not make NM101, JM43 and S288C isogenic. The different
  DMQ6 detection limits and the use of Q6 as a calibration standard prevent absolute
  comparisons between studies.
- The manganese study cites a method with precolumn oxidation. The paper does not
  report separate measurements of the redox forms at collection. Redox ratios cannot
  be reconstructed from the reported DMQ6 and Q6 totals.
- The two analytes have separate wild-type denominators. The DMQ6 increase was smaller
  at 10 mM than at 5 mM, although the decline in Q6 was larger. The normalized values
  cannot be subtracted to obtain a conversion yield.
- Figure 5i labels the treated sample as 5 mM in the legend and 10 mM in worksheet
  I. Worksheet J omits the dose. The metal and activity means support a qualitative
  comparison only. Each is from a preparation overexpressing tagged Coq7 with Coq9.
- Figure 5b denotes the Coq7 band as undetected. The three zeros in worksheet B cannot
  establish complete loss of protein. In Figure 3c, worksheet C has one undetected
  manganese value in wild type with extra Coq7. The deletion comparison uses the six
  reported numbers from the two deletion groups.
- The variant and phosphorylation studies were available as indexed abstracts. Reference
  sequence positions match the newer substitutions. S114E does not prove phosphorylation
  at Ser114, and the triple alanine construct cannot identify a single Ptc7 substrate
  site.
- The purified protein lacks residues 1–41. ADP formation alone cannot identify the
  phosphate acceptor. The phosphate assay supports hydrolysis in vitro. Its physiological
  contribution remains a prediction.
- Cardiolipin is represented as a class. The vesicle compositions and flotation experiments
  cannot resolve which acyl chains matter or establish turnover in intact mitochondria.
- W303 complementation and BY4742 inhibitor experiments used different genetic backgrounds.
  The inhibitor comparison depends on an engineered sensitive allele. Reduced Q6 in
  these experiments does not identify the impaired individual reaction.
- The tracer follows six ring carbons. The bacterial co-purification experiment recovered
  octaprenyl lipids. Neither measurement establishes the release of a six-unit yeast
  phenol or times the removal of the carboxyl carbon.
- The W303 experiments used fluorescent tags. A resolvable domain need not be one
  enzyme complex. Figure S4 detects Coq9 in detergent extracts and does not identify
  the proteins in each band.
- Figure 4D and Figure S3 name Coq8 V202C M303C. The Methods list M202C. The cited
  Reidenbach paper and S288C sequence support the figure labels, but the W303 plasmid
  sequence was not established.
- Figure S3 shows relative lipid abundances from two experiments. The earlier BY4742
  comparison used a labeled precursor and measured new synthesis. The ring label does
  not follow the carboxyl group.
- Figure 5B displays fewer deletion strains for Coq4 than for Coq6. The coq4 deletion
  itself has a low Coq9 reporter signal in Figure 3 and no reported domain percentage
  in either Figure 3 or Figure 5.
- Ozeir Figure 2B and C label the smaller ions 597.2 and 599.2. The text gives 597.3
  and 599.3 and describes both p-aminobenzoate ions as ammonium adducts. I used the
  unambiguous main peaks. Whole-product masses do not identify a single C1 step.
- The selected publisher text identifies S. cerevisiae. It does not establish the
  exact strain of the lipid assay. The separate W303 reporter series cannot supply
  that identity.
- The measurements come from the Figure 5 legend and Results. The original bar heights,
  raw peak areas and individual replicate values were unavailable for independent
  analysis. The reported Q6 decrease and isotope fractions come from the authors.
- Labeled HHB is an endpoint pool. The label follows the ring and excludes the carboxyl
  carbon. Neither the rate of HHB formation nor the time of carboxyl loss follows
  from this endpoint.
- An increase in the unlabeled fraction of Q6 does not establish a longer lifetime.
  Unlabeled DMQ6 rose while the total fell. Recovered quinones cannot identify the
  redox state at a catalytic site.
- A similar HHB response in the coq4 deletion does not establish that clioquinol binds
  Coq4. Effects on the complex or on other steps can also change these pools.
- The mass of 4-HP agrees with a C36H54O2 compound. Its ring assignment also depends
  on the precursor experiments, redox spectra and reported structures. Alkene geometry
  is unspecified.
- The electrochemical and mass spectrometry assays used separate preparations. The
  former deliberately oxidized hydroquinones. Neither gives the cellular ratio of
  reduced and oxidized 4-HP.
- The FLX1 deletion and Gal-YAH1 comparisons used different backgrounds and precursor
  concentrations. The FLX1 comparison used four times as much mutant as wild-type
  cell material. The traces do not quantify full recovery.
- A lower mitochondrial FAD to FMN ratio, lower flux across vesicles and loss of export
  in isolated mitochondria are distinct measurements. They do not establish one net
  transport direction during Q6 production.
- Mitochondrial recovery of Fad1 varied with carbon source. Some actin accompanied
  the mitochondrial fraction. The experiment did not trace FAD to Coq6 or measure
  its occupancy in the mutant.
- The C1 assignment in mutants constrains the possible order of ring modification.
  It does not establish the route in wild-type cells, a required 4-HP intermediate
  or release of a methoxyphenol.
- The mitochondrial band depends on import and cluster loading. In Figure S5 the mature
  Grx5 intensities at 15, 30 and 45 minutes were 90, 120 and 100 in controls versus
  36, 40 and 43 after depletion. This control tracks Grx5 itself. It cannot normalize
  the amount of imported Yah1 in Figure 3.
- The abstract groups Isa1 and Isa2. Figure 8A marks the mitochondrial [2Fe-2S] assay
  for Isa2 as undetermined. Figure 3 tests Isa1. I restricted the comparison to Isa1
  and did not treat the strong band as evidence for increased loading.
- Fractionation used a C-terminal HA tag on Grx5. The authors displayed marker blots
  for the targeting mutant and reported similar results for the full-length construct.
  Sequencing used overproduced Grx5 in a separate preparation.
- The GTP dependence comes from the Amutha et al. abstract. Figure S6 of the later
  study supplies GTP to every lane. Neither observation identifies a GTPase or the
  number of nucleotides used.
- The imported tagged precursor, the shortened cytoplasmic reporter and the purified
  electron donor in the Coq6 study are different preparations. These experiments leave
  the connection to C5 turnover indirect and cannot assign a C1 catalyst.
- The Casarin article and Figure 3 describe one experiment. The graph gives the order
  of the displayed means. No equivalence test or detection limit was identified in
  the caption or accompanying Results. An empty bar position cannot prove zero synthesis.
- The Calderan observations come from the extracted author text and figure captions.
  The original plates were unavailable for visual reassessment. The later Crivellari
  comparison comes from the public English abstract only. It does not specify the
  exact junction.
- The resource table in PMID 38295803 attributes pCM189_COQ4 to Mero et al. I could
  verify the abstract of PMID 33704555 but could not establish the insert sequence.
  I have not assigned either thesis hybrid to the D164A experiment.
- The Figure 2 caption in the 1990 study assigns B to C296 and C to C33. The Results
  assign them in the opposite order. The C296-LH3 rescue in Figure 3 and the separate
  C33-U1 rescue in the 1992 paper support the enzyme assignments without relying on
  the disputed labels.
- The fusion experiment used a crude bacterial extract. Phosphatase treatment preceded
  chromatography. Figure 7B lane 4 reports the C30 product with GST-Coq1. The faint
  C50 band under coexpression is in Figure 7B lane 3, referred to as Figure 8B in
  the Results. The fission yeast complex does not establish the assembly of native
  Coq1.
- The two Okada studies were assessed from their indexed abstracts. The chain substitution
  and growth comparisons do not assign a particular C1 substrate or yield. Neither
  the net reaction nor the aromatic labeling experiment establishes whether free C20
  or C25 intermediates exist.
- The protein comparisons use steady-state immunoblots. The tagged and untagged COQ1
  constructs differ in promoter or copy number. The foreign enzymes also change product
  supply. The comparisons cannot isolate a direct effect of chain length on stability,
  binding or catalytic rate.
- The wild-type Coq3 and Coq8 bands have no sequence match in Table S4. I restrict
  the terminal comparison to matched proteins. Several Coq4 and Coq5 cycles were ambiguous.
  The reported matches locate the observed forms without establishing that all endogenous
  proteins have those termini.
- The two cloning descriptions disagree on the orientation of the recombinant Oct1
  tag. The authors describe tag removal. They did not establish the terminal residues
  of the purified enzyme or the precise cut with a fluorescence readout alone.
- The 304-minute wild-type half-life exceeds the three-hour chase. I treat it as a
  fitted estimate. The assay does not identify the degradation machinery or establish
  a rule for degradation based on the exposed residue.
- The authors identify the p316 construct for the growth comparison. The lipid panel
  does not resolve the promoter used in each strain or measure methyl transfer per
  Coq5 molecule. The F23A substitution could influence activity independently of its
  effect on processing.
- The two W303 deletion blots differ in the size and statistical support of the Mdm12
  effect. Figure 2D shows a marked reduction. Figure 4D labels both deletion comparisons
  p = 0.1. Read overlap suggests a marker effect without identifying every molecular
  step. I do not transfer this result to every cassette or background.
- R147* denotes two stops. A negative Coq10 blot cannot establish complete absence
  of a truncated protein. Retained Mdm12, Mmm1 and Mdm10 abundance also cannot establish
  normal tether function.
- The mean Q6 labeling signal in R147* exceeded the deletion mean, with substantial
  variation and no significance mark in Figure 7B for this comparison. The variant
  pulse used pABA. It does not establish normal synthesis from 4-hydroxybenzoate.
- The ERMES pulse and mitochondrial measurements cannot establish transfer between
  membranes, feedback inhibition or retention at a contact site. The samples underwent
  oxidation. The assays cannot distinguish the original quinone and hydroquinone contributions.
- The conditional mmm1-1 cells already showed altered morphology at the permissive
  temperature. The lipid comparison used two independent experiments. A change in
  Coq9 clustering does not establish that Coq9 directly binds Mmm1.
- The shared catalog searches for the two articles remained incomplete. The figure
  lookups did not return verified objects. I inspected the full articles through the
  LBNL retrieval tool and the linked images in the PMC archive. CBORG tools were unavailable.
- APEX reports accessibility to a local probe. Changes in protein abundance, binding,
  membrane topology or import could each change the signal. The import experiments
  on Mrp17 cannot establish an identical route for the Coq proteins.
- The probe comparisons do not follow individual molecules. They cannot show movement
  from the matrix or identify the location of an intact Q complex.
- Missing control values limit the numerical comparison for Coq4 and Arh1. The workbook
  and the deposited search derive from the same experiment and do not provide independent
  replication.
- Yah1 was also detected in the mutant controls without either probe. I did not infer
  a second location for Yah1 or orient the active site of membrane-associated Arh1.
- The Yah1 peptide spanning residues 54–62 does not identify either end of the protein
  or show that the recovered molecule bore an iron–sulfur cluster. I checked the published
  search output without reassigning spectra.
- The main reduction paper specifies the recombinant Yah1 deletion. The separate supplement
  was unavailable to verify the cloned sequence. I did not assign that boundary to
  endogenous processing.
- The vanillic acid comparison spans Figure 3A and Figure S3B. The extracts represent
  4 and 8 mg of cells. The upper trace of S3B used 3,4-dihydroxybenzoic acid. I compared
  detection qualitatively across those panels.
- The competition graph has two replicates. I read bounds from the published axis
  and checked the filled bar heights against the scale using the median across 11
  pixels near each bar center. The study did not measure transport or competition
  with isolated Coq2, and the plotted signals cannot yield a binding constant.
- The feeding study did not trace the carboxyl carbon of vanillic acid. Recovery of
  Q6 with a methoxylated precursor cannot establish the sequence of modifications
  in unsupplemented yeast.
- The results with extra Coq8 permit a role in complex assembly. The strains carrying
  a Coq6 variant or a repressible YAH1 gene could retain residual activity. Human
  isoform rescue in a yeast host cannot establish the turnover of yeast Coq6.
- The truncation values are approximate ranges from Figure 2D. The strong-promoter
  result is reported without its underlying measurements. Protein stability and catalytic
  activity could both affect mitochondrial Q6.
- The LBNL resolver located the open Doimo article at Europe PMC. I inspected the
  linked figures from the PMC archive. The shared library lookup remained incomplete
  on retry and CBORG search tools were unavailable.
- The manuscript is a version 1 preprint. Figure 5G shows one product channel for
  the yeast extract. A missing channel cannot establish absence of geranylphenol.
- The purified plant reaction and the yeast extract differ in protein source and preparation.
  A transient or enzyme-bound intermediate could escape detection in either assay.
- The displayed yeast sequence matches O13525. The alignment cannot authenticate the
  expressed clone. The plant alanine substitution and yeast lysine substitution at
  the aligned glutamate may have different effects.
- The lack of a detectable prenylated acid in the COQ4 deletion is reported in the
  text. The figure compares DMQ6. It cannot distinguish failure of prenylation from
  rapid consumption, extraction losses or limited sensitivity.
- The tracer comparison supports a change in the labeled pool. It cannot measure the
  rate of an isolated step or identify the immediate electron donor.
- The Arh1 kinetic comparison is available here as an abstract. The apparent Michaelis
  constants concern a cytochrome c assay with bovine adrenodoxin.
- Two ferredoxin equivalents count two changes of oxidation state. The equation does
  not require two distinct Yah1 molecules.
- The calculated balance assumes a common carrier pool. It cannot establish the source
  of NADPH, the rate of regeneration or the immediate C1 electron donor.
- The affinity measurement used CtIsu1. The yeast scaffold binding assay used immobilized
  Yah1–GST. Its response cannot supply a yeast dissociation constant from the thermophilic
  protein measurement.
- Iron recovered with the targeted Leu1 reporter measures incorporation downstream
  of assembly. The experiment does not count iron atoms in the initial scaffold intermediate.
- The reconstitution substituted human FDXR. It does not establish the electron transfer
  rate for the yeast reductase or trace Pos5-derived NADPH to ferredoxin.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20270101T181954Z-yeast-coq-ferredoxin
  relationship: The preceding review tested the redox balance of C1 and C5 hydroxylation.
    This review examines how the ferredoxin itself acquires its cofactor and contributes
    to new cluster assembly.
notes:
- I compared omission controls with the chemical bypass and checked the reciprocal
  scale in the affinity plot. The thermophoresis and binding results do not identify
  the immediate electron acceptor.
- The earlier protein mappings, C1 mechanism and ring reaction coefficients are unchanged.
  I checked the intervening identifier changes against the source revision of the
  previous review.
```
