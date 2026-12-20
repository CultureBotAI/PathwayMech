# Scientific successor review of inosine-5'-phosphate biosynthesis II

- Review: 20261220T064742Z-yeast-imp-lyase-and-expression
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-20T06:47:38.145371Z
- Finished UTC: 2026-12-20T06:47:42.800012Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Yeast Ade1, Ade13, Ade16 and Ade17 connect CAIR to IMP. The expression data distinguish ADE16 from three adenine-responsive genes. Five proposed responses to SAICAR or AICAR remain predictions. Evidence from yeast leaves the bacterial assignment unresolved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d43be58d4df23bb77e2734c4fa28136b65197f7e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-6124 | data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml | maintained | inosine-5'-phosphate biosynthesis II |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:PWY-6124 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:PWY-6124 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/kgx | passed | True | MetaCyc:PWY-6124 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:PWY-6124 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:PWY-6124 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-6124 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-6124 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-6124 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:PWY-6124 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:PWY-6124 | 8448 passed, 3 skipped, 22 warnings in 8875.89s (2:27:55) |
| git diff --check | passed | True | MetaCyc:PWY-6124 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:PWY-6124.

Yeast Ade1, Ade13, Ade16 and Ade17 connect CAIR to IMP. The expression data distinguish ADE16 from three adenine-responsive genes. Five proposed responses to SAICAR or AICAR remain predictions. Evidence from yeast leaves the bacterial assignment unresolved.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:PWY-6124.

The yeast gene and protein records agree on all four loci. Reporter comparisons support activation of ADE1, ADE13 and ADE17 by Bas1 and Pho2. Adenine reduced reporter output for all three genes. Endogenous RNA and protein comparisons distinguish ADE17 from ADE16. The ADE1 promoter retains Bas1 under repression. Greater recovery on derepression depends on Pho2. Tagged Bas1 remained predominantly nuclear. The purified enzyme assays distinguish the two terminal reactions from changes in protein abundance. The enzyme study and chemical equations support the SAICAR assignment despite the sugar discrepancy in 2CNV. The primary assay description establishes that the reported lyase activities measure conversion of adenylosuccinate to AMP. Mutant complementation and metabolite measurements support a role for Ade13 in SAICAR consumption. MetaCyc and Rhea allocate the first two proton coefficients differently but agree on their sum.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: MetaCyc:PWY-6124.

Keep the organism-specific finding open. The added evidence concerns yeast gene products, yeast regulation and the formal ionic equations. It cannot establish the corresponding downstream activities or flux in another organism.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:PWY-6124.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### bacterial-downstream-evidence-gap: Yeast downstream evidence leaves the earlier organism-specific gap open

major / open / confirmed; issue key: imp-20261211-treponema-downstream-scope.

The yeast measurements distinguish SAICAR formation and consumption, the two terminal activities and gene regulation. They do not establish downstream catalysis in the bacterial example. Pathway membership and balanced equations alone cannot resolve that assignment.

## Recommended Actions And Acceptance Checks

### verify-bacterial-downstream-route

Keep the unresolved organism-specific assignment explicit. Require matching evidence before changing the original finding. Keep the yeast observations separate.

- Distinguish exact Treponema strain/protein evidence from generic reaction classes and eukaryotic native source taxonomy.
- Inspect primary methods and source identity for any claimed downstream enzyme or pathway-level evidence.
- Reassess native graph, regenerate projections, pass required checks and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 66 top-level edges and 47 references. The yeast gene and protein records agree on all four loci. Reporter comparisons support activation of ADE1, ADE13 and ADE17 by Bas1 and Pho2. Adenine reduced reporter output for all three genes. Endogenous RNA and protein comparisons distinguish ADE17 from ADE16. The ADE1 promoter retains Bas1 under repression. Greater recovery on derepression depends on Pho2. Tagged Bas1 remained predominantly nuclear. The purified enzyme assays distinguish the two terminal reactions from changes in protein abundance. |
| predecessor | reviews/structured/20261218T112621Z-yeast-imp-downstream-activities/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Keep the organism-specific finding open. The added evidence concerns yeast gene products, yeast regulation and the formal ionic equations. It cannot establish the corresponding downstream activities or flux in another organism. |
| projection | Final generated record page and KGX export for MetaCyc:PWY-6124; .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-projection-reading.json and .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. The record has no source mappings in either revision. The primary and auxiliary source files are distinguished by their checksums. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-cohort-1220-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The yeast gene and protein records agree on all four loci. Reporter comparisons support activation of ADE1, ADE13 and ADE17 by Bas1 and Pho2. Adenine reduced reporter output for all three genes. Endogenous RNA and protein comparisons distinguish ADE17 from ADE16. The ADE1 promoter retains Bas1 under repression. Greater recovery on derepression depends on Pho2. Tagged Bas1 remained predominantly nuclear. The purified enzyme assays distinguish the two terminal reactions from changes in protein abundance. |
| yeast-scope | MetaCyc:PWY-6124; MetaCyc 22.5 native pathway, species TAX-4932, range and ADE16/ADE17 discussion. | supports | The source names Saccharomyces cerevisiae and both bifunctional enzymes. It defines a shared route downstream of CAIR. Its species list alone cannot establish the yeast carboxylation mechanism. |
| ade2-annotation | UniProtKB:P21264; UniProtKB 2026_04, results[4], comments[0] and [3] and cross-references 56, 60 and 62. | supports | The reaction annotation is RHEA:10792 without an experimental code. The same entry has ATP-grasp, PurK and class I PurE signatures. The reaction annotation alone cannot distinguish the two routes. |
| ade2-abstract | https://ipae.uran.ru/sites/default/files/publications/ipae/1384_2000_ModernProblemsRadiobiologyRadioecologyEvolution.pdf#page=84; Tribunskih and Alenin (2000), printed p. 83, original proceedings PDF page 84, central paragraph. | supports | The authors report an ATP- and bicarbonate-dependent yeast K domain and identify its product as N⁵-carboxy-AIR. They infer a PurE-like C-terminal activity. This abstract supplies no detailed data table. No single-step carboxylation is assigned to yeast. |
| ade1-reference | UniProtKB:P27616; UniProtKB 2026_04, results[2], YAR015W, 306 residues, comments[0] and [1]. | supports | The gene product is mapped to RHEA:22628. The catalytic annotation cites the gene paper with ECO:0000269. The two sources are related. |
| ade1-expression | PMID:1756975; Indexed abstract in the MED reply, result[2], coding sequence and expression. | supports | The complemented ADE1 gene encodes 306 residues. Expression under the PHO5 promoter produced yeast SAICAR synthetase. This source supports identity and expression. It does not provide the constants used here. |
| saicar-enzyme | PMID:2684279; Indexed abstract in the substrate study collection, result[1], sentences 2–4. | supports | The purified yeast preparation gave separate CAIR, ATP and aspartic acid constants. AIR and AICAR were competitive inhibitors. The abstract leaves the source strain, inhibition constants and cellular effect unspecified. |
| saicar-analogues | PMID:1420588; Indexed abstract in the substrate study collection, result[0], analogue results. | supports | Activity with a deoxy substrate and aspartate analogues is distinct from any proposed use of malate in cells. The record retains the canonical substrates. |
| ade13-reference | UniProtKB:Q05911; UniProtKB 2026_04, results[3], YLR359W, comments[0], [1] and [3]. | supports | Separate catalytic annotations identify adenylosuccinate cleavage and SAICAR cleavage. The assignment for SAICAR lacks a reaction-specific experimental code. Its protein edge uses enables. |
| ade13-pools | PMID:19528318; Figs. 1A and 2A–C, pp. 1400–1401 and chromatography on p. 1405. | supports | Four ade13 alleles gave increasing SAICAR pools while AICAR was undetectable. The combined blocks and histidine branch complicate any flux interpretation. The measurements support involvement of Ade13 without isolating its forward turnover. |
| ade13-reverse | PMID:30478173; Figs. 1A–C and 2B–F, pp. 806–807. | supports | Douillet et al. label these nucleotides ZMP and SZMP. Loss of ADE13 prevented detectable SZMP after riboside feeding. Loss of FUM1 increased fumarate and SZMP while lowering ZMP. These are reverse-direction comparisons in a distinct genetic background. |
| ade16-reference | UniProtKB:P54113; UniProtKB 2026_04, results[0], YLR028C, comments[1], [2] and [8]. | supports | The 591-residue S288C protein has both catalytic annotations. Both assignments and its cytosolic annotation cite the same 2000 article. |
| ade17-reference | UniProtKB:P38009; UniProtKB 2026_04, results[1], YMR120C, comments[1], [2], [8] and [9]. | supports | The 592-residue S288C protein has both catalytic annotations and the cytosolic and adenine response annotations. These describe different kinds of evidence from the 2000 paper. |
| isozyme-disruption | PMID:9143321; Indexed abstract in the MED reply, result[1], lengths and disruption phenotype. | supports | Either gene supported growth without adenine. The double disruptant lacked detectable IMP production in the assay. The 1997 paper proposed the cyclohydrolase function. |
| terminal-assays | PMID:10877846; Materials, p. 20920. Fig. 1 and Enzyme Assays, p. 20921. Fig. 2 and Results, p. 20923. Table III, p. 20924. | supports | The 2000 study separates formyl transfer and IMP formation from FAICAR. The 298 nm assay used mixed (6R,6S) donor. The 248 nm assay established cyclization for both proteins. Table III and the text reverse their numerical rate assignments. |
| terminal-preparations | PMID:10877846; Table I and Figs. 2–3, pp. 20922–20924. | supports | His fusions from DAY4 sequences were purified from heterologous expression. GroEL and GroES coexpression applied to Ade16. Cross-linking supports homodimers in the preparations. Yeast complementation was separate. |
| terminal-localization | PMID:10877846; Table I and Figs. 5–8, pp. 20922 and 20925–20926. Results on p. 20924. | supports | Use the .1 strain suffix for the coupled fraction assays. ATY4 and ATY5 contained the c-Myc constructs for microscopy and immunoblotting. Adenine reduced tagged Ade17 abundance. The assays do not establish inhibition of enzyme activity by adenine. |
| frame-air-carboxylation | MetaCyc:AIRCARBOXY-RXN; Reaction AIRCARBOXY-RXN, left and right participants and coefficients, ec-number, reaction-direction and dblink to RHEA | supports | The physical left side lists CAIR with a proton coefficient of two. The pathway runs right to left and releases those protons. The corresponding Rhea ions require one proton on the product side. The frame links to RHEA:10794. |
| equation-air-carboxylation | RHEA:10794; Rhea 142 RDF, rh:10794 equation, substrates, products and isChemicallyBalanced | supports | The approved equation for AIR carboxylation is 5-amino-1-(5-phospho-beta-D-ribosyl)imidazole + CO2 =&gt; 5-amino-1-(5-phospho-D-ribosyl)imidazole-4-carboxylate + H(+). Both sides have the same formal charge and atom counts for the selected chemical forms. |
| family-air-carboxylation | RHEA:10792; Rhea 142 RDF, rh:10792 ec, directionalReaction, bidirectionalReaction and rh:10794 substrates and products | supports | The approved family 10792 assigns EC 4.1.1.21. RHEA:10794 is a directional member. This graph uses RHEA:10794 with substrates on the right side of the family equation. |
| frame-saicar-synthesis | MetaCyc:SAICARSYN-RXN; Reaction SAICARSYN-RXN, left and right participants and coefficients, ec-number, reaction-direction and dblink to RHEA | supports | The frame lists ATP, L-aspartate and CAIR on the left and SAICAR, ADP, phosphate and one proton on the right. The proton has no multiplier. The Rhea ionic representation instead releases two. The frame links to RHEA:22628. |
| equation-saicar-synthesis | RHEA:22629; Rhea 142 RDF, rh:22629 equation, substrates, products and isChemicallyBalanced | supports | The approved equation for SAICAR synthesis is 5-amino-1-(5-phospho-D-ribosyl)imidazole-4-carboxylate + L-aspartate + ATP =&gt; (2S)-2-[5-amino-1-(5-phospho-beta-D-ribosyl)imidazole-4-carboxamido]succinate + ADP + phosphate + 2 H(+). Both sides have the same formal charge and atom counts for the selected chemical forms. |
| family-saicar-synthesis | RHEA:22628; Rhea 142 RDF, rh:22628 ec, directionalReaction, bidirectionalReaction and rh:22629 substrates and products | supports | The approved family 22628 assigns EC 6.3.2.6. This is the undirected identifier. This graph uses RHEA:22629 with substrates on the left side of the family equation. |
| frame-saicar-lyase | MetaCyc:AICARSYN-RXN; Reaction AICARSYN-RXN, left and right participants and coefficients, ec-number, reaction-direction and dblink to RHEA | supports | The reversible frame places SAICAR on the left and fumarate and AICAR on the right. The IMP pathway uses cleavage. This frame does not describe the other adenylosuccinate lyase substrate. The frame links to RHEA:23923. |
| equation-saicar-lyase | RHEA:23921; Rhea 142 RDF, rh:23921 equation, substrates, products and isChemicallyBalanced | supports | The approved equation for SAICAR cleavage is (2S)-2-[5-amino-1-(5-phospho-beta-D-ribosyl)imidazole-4-carboxamido]succinate =&gt; 5-amino-1-(5-phospho-beta-D-ribosyl)imidazole-4-carboxamide + fumarate. Both sides have the same formal charge and atom counts for the selected chemical forms. |
| family-saicar-lyase | RHEA:23920; Rhea 142 RDF, rh:23920 ec, directionalReaction, bidirectionalReaction and rh:23921 substrates and products | supports | The approved family 23920 assigns EC 4.3.2.2. RHEA:23923 is a bidirectional member. This graph uses RHEA:23921 with substrates on the left side of the family equation. |
| frame-aicar-formylation | MetaCyc:AICARTRANSFORM-RXN; Reaction AICARTRANSFORM-RXN, left and right participants and coefficients, ec-number, reaction-direction and dblink to RHEA | supports | The two folate participants are FORMYL-THF-GLU-N and THF-GLU-N. The reversible reaction uses classes with variable chain length. Rhea specifies monoglutamates for the represented reaction. The frame links to RHEA:22195. |
| equation-aicar-formylation | RHEA:22193; Rhea 142 RDF, rh:22193 equation, substrates, products and isChemicallyBalanced | supports | The approved equation for AICAR formylation is (6R)-10-formyltetrahydrofolate + 5-amino-1-(5-phospho-beta-D-ribosyl)imidazole-4-carboxamide =&gt; 5-formamido-1-(5-phospho-D-ribosyl)imidazole-4-carboxamide + (6S)-5,6,7,8-tetrahydrofolate. Both sides have the same formal charge and atom counts for the selected chemical forms. |
| family-aicar-formylation | RHEA:22192; Rhea 142 RDF, rh:22192 ec, directionalReaction, bidirectionalReaction and rh:22193 substrates and products | supports | The approved family 22192 assigns EC 2.1.2.3. RHEA:22195 is a bidirectional member. This graph uses RHEA:22193 with substrates on the left side of the family equation. |
| frame-faicar-cyclization | MetaCyc:IMPCYCLOHYDROLASE-RXN; Reaction IMPCYCLOHYDROLASE-RXN, left and right participants and coefficients, ec-number, reaction-direction and dblink to RHEA | supports | The reversible frame puts IMP and water on the left and the formamido intermediate on the right. Right-to-left use yields IMP and water. The enzyme name does not specify the pathway direction. The frame links to RHEA:18448. |
| equation-faicar-cyclization | RHEA:18447; Rhea 142 RDF, rh:18447 equation, substrates, products and isChemicallyBalanced | supports | The approved equation for FAICAR cyclization is 5-formamido-1-(5-phospho-D-ribosyl)imidazole-4-carboxamide =&gt; IMP + H2O. Both sides have the same formal charge and atom counts for the selected chemical forms. |
| family-faicar-cyclization | RHEA:18445; Rhea 142 RDF, rh:18445 ec, directionalReaction, bidirectionalReaction and rh:18447 substrates and products | supports | The approved family 18445 assigns EC 3.5.4.10. RHEA:18448 is a bidirectional member. This graph uses RHEA:18447 with substrates on the right side of the family equation. |
| yeast-scope-and-activity | MetaCyc:PWY-6124; Pathway/species, taxonomic-range and evidence, including Publication/title and pubmed-id / Pathway/comment, paragraph naming YLR028C and YMR120C, last two sentences and source links | supports | The species fields name human and S. cerevisiae and the range is eukaryotic. The EV-EXP-IDA citation, PMID:9500840, names a different fungus in the title. This pathway-level code cannot establish the first reaction in the listed yeast or support the bacterial sequence. The source identifies ADE16 and ADE17 as the two yeast genes for the terminal bifunctional enzyme. It attributes about 90% of activity to Ade17, citing the 1997 and 2000 reports. The comment does not distinguish matched activities from protein abundance. |
| rhea-orientations | https://ftp.expasy.org/databases/rhea/tsv/rhea-directions.tsv; RHEA_ID_MASTER rows 10792, 22628, 23920, 22192 and 18445. Compare the LR, RL and BI columns. | supports | The corresponding identifiers in the selected pathway direction are 10794, 22629, 23921, 22193 and 18447. The last three families have bidirectional identifiers 23923, 22195 and 18448. The pathway orders the reactions. The identifier table alone supplies no direction of cellular flux. |
| ade1-s288c-locus | Entrez:851272; Entrezgene-Set/Entrezgene, Gene-track_geneid, Entrezgene_type, Entrezgene_source and Entrezgene_gene/Gene-ref including Gene-ref_db / Entrezgene_locus/Gene-commentary, nested Gene-commentary_products for the transcript and translation, Gene-commentary_accession and Gene-commentary_version | supports | Gene 851272 is the protein-coding S288C locus ADE1 (YAR015W) in taxon 559292. It links to SGD S000000070. The ADE1 record pairs transcript NM_001178216.1 with protein NP_009409.1. These are the S288C reference products. |
| ade13-s288c-locus | Entrez:851073; Entrezgene-Set/Entrezgene, Gene-track_geneid, Entrezgene_type, Entrezgene_source and Entrezgene_gene/Gene-ref including Gene-ref_db / Entrezgene_locus/Gene-commentary, nested Gene-commentary_products for the transcript and translation, Gene-commentary_accession and Gene-commentary_version | supports | Gene 851073 is the protein-coding S288C locus ADE13 (YLR359W) in taxon 559292. It links to SGD S000004351. BRA1 and BRA8 are synonyms. The ADE13 record pairs transcript NM_001182248.1 with protein NP_013463.1. These are the S288C reference products. |
| ade16-s288c-locus | Entrez:850715; Entrezgene-Set/Entrezgene, Gene-track_geneid, Entrezgene_type, Entrezgene_source and Entrezgene_gene/Gene-ref including Gene-ref_db / Entrezgene_locus/Gene-commentary, nested Gene-commentary_products for the transcript and translation, Gene-commentary_accession and Gene-commentary_version | supports | Gene 850715 is the protein-coding S288C locus ADE16 (YLR028C) in taxon 559292. It links to SGD S000004018. The ADE16 record pairs transcript NM_001181915.1 with protein NP_013128.1. These are the S288C reference products. |
| ade17-s288c-locus | Entrez:855149; Entrezgene-Set/Entrezgene, Gene-track_geneid, Entrezgene_type, Entrezgene_source and Entrezgene_gene/Gene-ref including Gene-ref_db / Entrezgene_locus/Gene-commentary, nested Gene-commentary_products for the transcript and translation, Gene-commentary_accession and Gene-commentary_version | supports | Gene 855149 is the protein-coding S288C locus ADE17 (YMR120C) in taxon 559292. It links to SGD S000004727. The ADE17 record pairs transcript NM_001182621.1 with protein NP_013839.1. These are the S288C reference products. |
| ade1-deposit-mapping | UniProtKB:P27616; #/results/2/primaryAccession, #/results/2/organism/taxonId, #/results/2/genes/0, #/results/2/uniProtKBCrossReferences/24, #/results/2/uniProtKBCrossReferences/27, #/results/2/uniProtKBCrossReferences/6 / #/results/2/features/3, #/results/2/uniProtKBCrossReferences/10, #/results/2/uniProtKBCrossReferences/11, #/results/2/uniProtKBCrossReferences/12 | supports | P27616 lists ADE1, YAR015W and taxon 559292. Its GeneID and SGD cross-references are 851272 and S000000070. RefSeq pairs protein NP_009409.1 with NM_001178216.1. The three chain A mappings span residues 2–306. The current sequence has Glu185. The sequence conflict feature lists glycine as the alternative in earlier sources. A conflict annotation alone does not establish an engineered substitution. |
| ade13-locus-products | UniProtKB:Q05911; #/results/3/primaryAccession, #/results/3/organism/taxonId, #/results/3/genes/0, #/results/3/uniProtKBCrossReferences/16, #/results/3/uniProtKBCrossReferences/19, #/results/3/uniProtKBCrossReferences/4 | supports | Q05911 lists ADE13, YLR359W and taxon 559292. Its GeneID and SGD cross-references are 851073 and S000004351. RefSeq pairs protein NP_013463.1 with NM_001182248.1. |
| ade16-locus-products | UniProtKB:P54113; #/results/0/primaryAccession, #/results/0/organism/taxonId, #/results/0/genes/0, #/results/0/uniProtKBCrossReferences/19, #/results/0/uniProtKBCrossReferences/22, #/results/0/uniProtKBCrossReferences/5 | supports | P54113 lists ADE16, YLR028C and taxon 559292. Its GeneID and SGD cross-references are 850715 and S000004018. RefSeq pairs protein NP_013128.1 with NM_001181915.1. |
| ade17-locus-products | UniProtKB:P38009; #/results/1/primaryAccession, #/results/1/organism/taxonId, #/results/1/genes/0, #/results/1/uniProtKBCrossReferences/15, #/results/1/uniProtKBCrossReferences/18, #/results/1/uniProtKBCrossReferences/3 | supports | P38009 lists ADE17, YMR120C and taxon 559292. Its GeneID and SGD cross-references are 855149 and S000004727. RefSeq pairs protein NP_013839.1 with NM_001182621.1. |
| bas1-reference-location | UniProtKB:P22035; #/primaryAccession, #/organism/taxonId, #/genes/0, #/sequence/length, #/uniProtKBCrossReferences/19, #/uniProtKBCrossReferences/16 / #/comments/2/subcellularLocations/0/location, #/uniProtKBCrossReferences/31 | supports | P22035 identifies the 811-residue S288C reference for BAS1 (YKR099W, SGD S000001807, GeneID 853974). The reviewed location is nucleus. The GO:0005634 reference reports an SGD direct assay annotation citing PMID:9705508. The condition comparison comes from the separate microscopy study. |
| pho2-bas2-identity | UniProtKB:P07269; #/primaryAccession, #/organism/taxonId, #/genes/0, #/sequence/length, #/uniProtKBCrossReferences/22, #/uniProtKBCrossReferences/19 | supports | P07269 identifies the 559-residue S288C reference for PHO2 (YDL106C, SGD S000002264, GeneID 851452). The entry lists BAS2 and GRF10 as synonyms for PHO2. |
| ade1-aicar-alternatives | DOI:10.2210/pdb2cnq/pdb; PDB 2CNQ, entity_src_nat, struct_ref_seq, entity_poly, pdbx_unobs_or_zero_occ_residues and pdbx_struct_assembly / PDB 2CNQ, entity, pdbx_nonpoly_scheme and atom_site, AMZ 1308, chain A / PDB 2CNQ, atom_site, ligand positions AMZ 1309 and AMP 1310, label_alt_id, occupancy and Cartn coordinates / PDB 2CNQ, pdbx_nonpoly_scheme and atom_site, chain A, ADP 1307 and 1311, MG 1314 | supports | The natural source is S. cerevisiae, strain unspecified. The deposit describes a monomer. Chain A has an acetyl group in position 1 and maps to P27616 residues 2–306. Positions 166, 167, 168, 306 have no coordinates. The sequence mapping is more extensive than the observed model. Component AMZ denotes the carboxamide ribonucleotide. AMZ 1308 has unit occupancy and its OP1 is 2.63 Å from the Ser128 side-chain oxygen in this model. The separate kinetic experiment establishes competitive inhibition. AMZ 1309 has alternate ID A and AMP 1310 has alternate ID B. Their phosphate phosphorus positions differ by only 0.07 Å. The two partially occupied models describe alternatives. Counting both as simultaneous binding would overstate the structure. ADP 1307 and magnesium 1314 have unit occupancy. The ADP O1B and Mg coordinates are 1.96 Å apart. ADP 1311 has partial occupancies. This model cannot establish either a second ADP product or an obligate metal requirement. |
| ade1-aspartate-sites | DOI:10.2210/pdb2cnu/pdb; PDB 2CNU, entity_src_nat, struct_ref_seq, entity_poly, pdbx_unobs_or_zero_occ_residues and pdbx_struct_assembly / PDB 2CNU, pdbx_nonpoly_scheme and atom_site, chain A, ASP 1308–1310 | supports | The natural source is S. cerevisiae, strain unspecified. The deposit describes a monomer. Chain A has an acetyl group in position 1 and maps to P27616 residues 2–306. Positions 167, 168, 169 have no coordinates. The sequence mapping is more extensive than the observed model. The deposited model contains three aspartate positions. ASP 1308 has two alternative conformers at 0.50 occupancy each. ASP 1309 and 1310 have occupancies of 0.70 and 0.35. These positions do not give the number consumed per reaction. |
| ade1-sugar-conflict | DOI:10.2210/pdb2cnv/pdb; PDB 2CNV, entity_src_nat, struct_ref_seq, entity_poly, pdbx_unobs_or_zero_occ_residues and pdbx_struct_assembly / PDB 2CNV, struct_ref_seq_dif at 185, entity_poly and atom_site, chain A / PDB 2CNV, struct.title, chem_comp.name for SSS and atom_site, SSS 1308 | supports | The natural source is S. cerevisiae, strain unspecified. The deposit describes a monomer. Chain A has an acetyl group in position 1 and maps to P27616 residues 2–306. Positions 165, 166, 167, 168, 169, 170 have no coordinates. The sequence mapping is more extensive than the observed model. The deposit marks Glu185 as a conflict against glycine. Its Glu matches the current P27616 sequence at that position. The full aligned segment agrees with the current reference, without establishing the experimental strain. The title names SAICAR. The component for SSS 1308 specifies a beta-D-arabinofuranosyl group, and several atoms have partial occupancy. This stereochemical description differs from the ribosyl product in the reaction. The title cannot resolve the discrepancy. |
| isozyme-measurements | PMID:10877846; Table I, p. 20922, and Results, Expression of Yeast Ade16p and Ade17p, p. 20923. / Figure 6A–B, p. 20925, fitted lines for c-Myc-Ade16 and c-Myc-Ade17, and Discussion, p. 20926 / Figures 7 and 8, p. 20926, and Results on adenine repression, pp. 20924–20925 | supports | Expression of either His-tagged gene product in ATY3.1 rescued adenine auxotrophy of the ade16 ade17 double deletion. This test supports function in yeast and is separate from the two purified enzyme assays. The slopes are 4.49 × 10⁴ and 1.88 × 10⁵ for tagged Ade16 and Ade17, respectively. Their ratio is about 4.2. The separate estimate of about 90% in the Discussion concerns transformylase activity and cites earlier work. These are different measurements. The tagged Ade17 signal decreased after adenine addition whereas the Ade16 comparison showed no similar response. The exposures needed to detect the weaker bands saturated the stronger ones, limiting the fold estimate. The panels measure protein abundance. |
| yeast-reporter-ratios | PMID:1495962; Table 1, p. 6747, ADE1–lacZ and ADE3–lacZ rows and footnote, and Plasmids, p. 6746 / Table 2, p. 6747, ADE1–lacZ (M), BAS1/bas1 columns and footnote / Table 2, p. 6747, ADE1–lacZ (M), BAS2/bas2 columns and footnote / Figure 4A–B and legend, p. 6749, and Table 3 | supports | The multicopy ADE1–lacZ fusion in PLY122 gave 286 units without and 16 with adenine, a repression factor of 17.9. The ADE3 reporter gave 371 and 300 units. The comparison measures expression of a fusion containing the ADE1 promoter and amino-terminal coding sequence. The ratio of wild type to bas1-2 for the multicopy ADE1 reporter was 33.5 without adenine and 8.3 with adenine. L3079 and L3080 were the isogenic pair. Values in parentheses are mutant activities, not ratios. For the same ADE1 reporter the wild-type to bas2-2 ratios were 26.8 without and 3.6 with adenine. L3079 and L3081 were compared. These are ratios across genotypes at each adenine level. Figure 4B places the ADE1 sequence among potential Bas1 sites found by comparison. The promoter substitutions in Table 3 tested ADE2. They do not establish a necessary ADE1 nucleotide or identify a Pho2 site. |
| protein-and-transcript-comparisons | PMID:9822821; Table 1, p. 560, ADE13–lacZ row and six column headers, and Plasmids and Yeast strains, p. 564 / Table 1, p. 560, ADE17–lacZ row and six column headers, and Plasmids and Yeast strains, p. 564 / Figure 3 with ACT1 controls and Results, p. 560, and Northern blots, p. 564 / Results, p. 560, paragraph on the ADE13 spot, and Enzymatic assays, p. 564 | supports | With and without adenine, respectively, the ADE13 reporter gave 15 and 59 units in L3079, 5 and 12 in L3080 (bas1-2), and 10 and 12 in L3081 (bas2-2). The construct used an ADE13 segment including upstream and coding sequence. With and without adenine, respectively, ADE17–lacZ gave 221 and 1724 units in L3079, 7 and 6 in L3080 (bas1-2), and 3 and 7 in L3081 (bas2-2). This was an ADE17 reporter with upstream sequence. Figure 3 tests the endogenous transcript. The ADE17 transcript signal decreased with adenine and was undetectable in either bas mutant. The authors report no comparable effect for ADE16. They used separate probe hybridizations. The two panels do not provide a common quantitative scale. The authors report 9.4 and 37.1 units of lyase activity in wild-type yeast with and without adenine, respectively. The method cites Guetsova et al. (1997). This comparison concerns regulation of activity and does not establish SAICAR specificity. |
| lyase-assay-substrate | PMID:9335580; Materials and Methods, Adenylosuccinate lyase enzymatic assay, web text L1598–1615 | supports | The substrate designated AMPS is adenylosuccinate monophosphate. The authors follow its conversion to AMP. This identifies the assay used by the two later studies citing this method. It does not measure SAICAR cleavage. |
| ade13-complementation-and-response | PMID:11689683; PMC99957, Table 1, strains 206, 211 and 242, Figure 2 and Results under the first heading / PMC99957, Table 2, no-plasmid columns for Y1259, Y1260 and Y1261 and rightmost Y1261 columns / PMC99957, Figure 4A, ADE1 reporter, Y1168 and comparison strain, and Figure 4B–C controls / PMC99957, Figure 10A–B and Results concerning in vitro interaction | supports | Strains 206, 211 and 242 carry bra5-2, bra2-3 and bra4-2, respectively. The authors mapped the mutations to ADE13. Introducing ADE13 lowered the elevated ADE1–lacZ signal in each compared with the empty vector. PLY122 was the wild-type comparator. With low and high adenine, respectively, ADE1–lacZ activities were 541 and 198 in ade13, 252 and 21 in wild type and 37 and 22 in ade2 ade13. In the double mutant, ADE2 complementation raised the high-adenine value to 165. The low-adenine conditions differ across the two parts of the table. In a bas1 ade5,7 background, a covalent Bas1–Bas2 fusion drove the ADE1 reporter under both adenine conditions. Bas1 alone did not restore induction there. A separate LexA reporter and protein controls test the interaction model. The forced fusion is distinct from the native proteins. The authors found no cooperative binding increase or supershift attributable to SAICAR or AICAR with the purified GST–HA–Bas1 and Bas2 preparations and ADE5,7 probes. These probes do not represent ADE1, ADE13 or ADE17. The test limits a simple direct interaction model. |
| ade13-genotype-and-activity | PMID:15744050; PMC1449729, Table 1, strains 206, 211 and 242, and Figure 7E legend / PMC1449729, Figure 7E activity labels at right, Table 1 and Methods, Adenylosuccinate lyase assay / PMC1449729, Table 1 compared with Figure 3B–C and Figure 7C legends | supports | The same strain numbers are listed as 206 (ade13-52), 211 (ade13-23) and 242 (ade13-42). These names connect the earlier complementation groups to the activity comparisons. Allele numbers do not denote amino acid positions. Relative lyase activities were below 1% in ade13-52, 32% in ade13-23 and 11% in ade13-42, with PLY122 at 100%. The method refers to Guetsova et al. (1997). The panel gives activity relative to wild type for the comparison substrate. Table 1 gives Y1976 as ade2 ade13-12 but Figure 3 describes it as ade2 ade3. Y1164 is ade8 ade16 ade17 in Table 1 and Figure 2, while the Figure 7C legend substitutes ade3. The triple-mutant comparison in Figure 3 uses Y1977 and Y1981, avoiding Y1976. |
| histidine-source-inference | PMID:15744050; PMC1449729, Figure 3A–B, Table 1 and Results on activation of ADE genes / PMC1449729, Figure 3C, ADE17 and ACT1 bands, Figure 3 caption and Table 1 / PMC1449729, Figures 2 and 4A–C, Table 1 and Results on the histidine and IMP pathways / PMC1449729, Figure 4D, lane labels and ADE17/ACT1 values, strain list in the legend and Table 1 | supports | The ADE1–lacZ reporter was high in triple-mutant progeny Y1977 and Y1981 (ade2 ade3 ade13-12), including with adenine. The parental ade2 ade13 strain Y1261 had low activity. The genetic comparison was designed to allow AICAR production from histidine biosynthesis while limiting both routes to SAICAR. With adenine, the printed ADE17/ACT1 ratios were 1.0 for wild type, 1.2 for the ade2 ade13 parent and 3.6 for Y1977 (ade2 ade3 ade13-12). This is a normalized RNA signal. Neither AICAR nor residual SAICAR was quantified in this panel. ADE1–lacZ remained high in ade8 ade16 ade17 compared with ade8. In the ade3 series, blocking either source of AICAR reduced reporter output, while the combined ade3 ade5,7 his1 block nearly abolished it. These are genetic comparisons, not an isolated addition of AICAR. With adenine, ADE17/ACT1 was 4.0 in ade3 and 0.6 in ade3 ade5,7 his1. The introductory phrase of the panel D legend repeats a different genotype. The lane labels and the listed strains identify the combined block. These observations support a contribution from both routes. |
| bas1-nuclear-staining-and-promoters | PMID:16215179; PMC1265903, Strains and media, RR376 and RR377, and Figures 1, 2 and 4 / PMC1265903, Figure 1A–C, both rows, and Results on localization / PMC1265903, Figure 2C and Table 3, ADE1 row and notes a–b / PMC1265903, Figure 4, ADE1 row, both genotypes, and Results on Pho2 independence | supports | RR376 carries a chromosomal C-terminal Bas1–Myc13 fusion in the AY854 background. RR377 also lacks PHO2. The tag allowed microscopy and promoter immunoprecipitation. The untagged expression comparisons used separate strains. Anti-Myc staining of Bas1–Myc13 overlapped the DAPI-stained nuclei both with and without adenine. The authors describe the signal as predominantly nuclear in each condition. Their untagged control is reported in the text. Bas1–Myc13 associated with the ADE1 promoter under both conditions. Without versus with adenine the normalized ChIP ratios were 2.7 using POL1 and 2.4 using ARN1. These ratios compare DNA recovery. They are distinct from the reporter induction ratios. Bas1–Myc13 at ADE1 remained detectable without Pho2. The ratio of recovery without versus with adenine fell from 2.4 with PHO2 to 1.2 in the deletion. Basal association and the increase on derepression have different requirements. |
| pho2-promoter-and-controls | PMID:16215179; PMC1265903, Strains and media, PHO2 tagging, and Figures 5 and 6 / PMC1265903, Figure 5, right column ADE1 and ADE16, with Results under Pho2 binding / PMC1265903, Figures 2C and 5, ADE16 lanes, and corresponding Results | supports | Figure 5 identifies JRY134 expressing Pho2–HA3. The three HA epitopes were at the C terminus. The BAS1 comparison in Figure 6 used RR409 and RR412 and assayed the ADE5,7 promoter. Its result cannot establish the same dependence at ADE1. The anti-HA experiment shows stronger Pho2 recovery at ADE1 without adenine. The printed ratios are 86 at ADE1 and 1 at ADE16. The legend calls the ratio Bas1 in one sentence, but the construct, antibody and Results identify Pho2. The ratios concern DNA recovery. The authors report no detectable promoter association of Bas1–Myc13 or Pho2–HA3 at ADE16. In both experiments the ADE16 input lanes were visible. These observations do not exclude regulation under other conditions. |
| ade13-metabolites-and-transcripts | PMID:19528318; Fig. 2A, p. 1401, metabolite rows and legend. Measurement method on p. 1405. / Figure 1B, p. 1400, ADE1 row, ade13-42 versus wild type, with color key and Figure 2A, p. 1401 / Figure 1B, p. 1400, ADE13 row, ade13-42 versus wild type, with color key and Figure 2A, p. 1401 / Figure 1B, p. 1400, ADE17 row, ade13-42 versus wild type, with color key and Figure 2A, p. 1401 | supports | Yeast ade13-23, -42, -52 and -81 accumulated 33, 100, 133 and 302 µM SAICAR respectively. AICAR was undetectable across those lanes. Both metabolites were undetectable in wild type. The figure gives a detection threshold in the 10–20 µM range. The ADE1 row is in the sixfold to below tenfold induction class in ade13-42. This strain had measurable SAICAR and undetectable AICAR. The array estimates a transcript ratio relative to wild type. It cannot assign the response to one metabolite by itself. The ADE13 row is in the fourfold to below sixfold induction class in ade13-42. This strain had measurable SAICAR and undetectable AICAR. The array estimates a transcript ratio relative to wild type. It cannot assign the response to one metabolite by itself. The ADE17 row is in the more than tenfold induction class in ade13-42. This strain had measurable SAICAR and undetectable AICAR. The array estimates a transcript ratio relative to wild type. It cannot assign the response to one metabolite by itself. |
| ade17-promoter-comparisons | PMID:19528318; Figure 3C, p. 1402, Bas1–GFP, ADE17 and IME2 columns and legend / Figure 3A, p. 1402, Pho2–HA, ADE17 and IME2 columns and legend / Figures 1B and 3, pp. 1400 and 1402, ADE17 row and ADE17 promoter bars | supports | The tagged Bas1 signal at the ADE17 promoter increased in the ade16 ade17 comparison. IME2 and an untagged control were included. Promoter recovery in this background cannot be interpreted as production of a functional Ade17 protein. The ADE17 promoter gave greater recovery with Pho2–HA in the ade16 ade17 background. The signal exceeded the untagged comparison. IME2 did not show the same increase. The assay measures association with promoter DNA. The expression matrix marks the ADE17 comparisons involving its deletion as nonrelevant. The separate ChIP panel still tests the promoter. A black matrix cell is neither a zero transcript measurement nor a negative regulation result. |
| metabolite-selection-and-readouts | PMID:19528318; Fig. 1A and Results, p. 1400, and Fig. 2C, p. 1401. / Fig. 2B and legend, p. 1401, ade16 ade17 and ade16 ade17 ade1 ade13 lanes. / Figure 5A–B, p. 1403, LexA–Pho2 with Bas1–VP16, Pho4–VP16 or controls / Figure 6A–D and legend, p. 1404, plus Results on AICAR binding, p. 1403 | supports | The scheme shows AICAR production from histidine biosynthesis as well as from SAICAR. In the ade16 ade17 background the ade8 block left detectable AICAR, whereas adding his1 to that block put both measured intermediates below detection. Pool sizes alone cannot quantify flux from SAICAR. With both ADE16 and ADE17 disrupted, the plotted intracellular concentrations were 1600 µM AICAR and 280 µM SAICAR. Additional loss of ADE1 and ADE13 left 65 µM AICAR and undetectable SAICAR. The paired losses do not isolate a single enzyme. The LexA–Pho2 and Bas1–VP16 reporter increased in both the ade16 ade17 and ade13-42 comparisons. The Pho4–VP16 reporter increased in the former only. The assay monitors fusion-dependent interaction signals. It does not assign a target promoter or demonstrate ligand binding. An AICAR resin retained Pho2. In the mixed sample of independently purified tagged proteins it retained His₆–Pho2 but not GST–Bas1. The yeast extract comparison used Bas1–VP16. These experiments do not measure promoter output, prove binding of SAICAR or identify the cellular binding constant. |

## Limits And Additional Notes

- This is an agent self-review. It carries no independent or human approval.
- The yeast evidence starts at CAIR consumption. The conference abstract on yeast Ade2 is a scope check. It does not supply detailed measurements for both domains.
- The indexed SAICAR synthetase abstracts describe distinct preparations. In vitro competitive inhibition does not establish regulation in living yeast. The Ade13 studies measure metabolite pools in cells. They do not directly quantify forward cleavage by purified enzyme.
- The mixed folate preparation does not establish the exclusive physiological stereoisomer or chain length. Table III and the Results disagree about which purified isozyme gave each cyclohydrolase rate.
- S288C identifiers represent gene products. The gene expression, activity, fractionation, microscopy and mutant studies used different strains and constructs. No complete strain-specific flux or interspecies transfer of evidence is implied.
- The structure titles and sequence alignments do not identify the experimental strains. In 2CNQ two partially occupied nucleotide assignments overlap. The SSS component in 2CNV specifies an arabinofuranosyl group. Neither the ligand count nor the proximity of magnesium determines a reaction coefficient.
- The 1997 lyase methods are preserved as a numbered text excerpt. The reported percentages concern adenylosuccinate. The estimates of the isozyme contributions concern transformylase activity. The immunoblot calibration estimates an abundance ratio and saturation limits the time series.
- The 2005 Genetics paper has conflicting strain labels for Y1976 and Y1164. The paired Y1977 and Y1981 comparisons and the ADE17 lane labels are separately identifiable. The Pho2 promoter figure in the other 2005 paper names Bas1 once in the legend. The anti-HA assay and strain identify Pho2.
- The mutant comparisons do not isolate a single signal. The ADE13 transcript comparison involves a mutant allele. In strains lacking ADE17, the retained promoter can be assayed but its expression matrix cells are marked nonrelevant. No DNA contact at ADE13 or direct activation of the three promoters by metabolite binding is established.
- The yeast activity measurement used adenylosuccinate. Metabolite measurements and complementation support the separate SAICAR assignment. Promoter recovery and gene expression have different readouts, especially in strains lacking ADE17.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T064742Z-yeast-imp-lyase-and-expression
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of inosine-5'-phosphate biosynthesis II
started_at: '2026-12-20T06:47:38.145371Z'
finished_at: '2026-12-20T06:47:42.800012Z'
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
summary: Yeast Ade1, Ade13, Ade16 and Ade17 connect CAIR to IMP. The expression data
  distinguish ADE16 from three adenine-responsive genes. Five proposed responses to
  SAICAR or AICAR remain predictions. Evidence from yeast leaves the bacterial assignment
  unresolved.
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
  - path: data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml
    sha256: 577868a4e7b0287d67ecdd62a4b9740e06586e2bc8ccbc648961392306e9826f
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-cohort-1220-application.json
    sha256: 8dd572bc34606a744d042302d941f459822e375b3062a409fd2669ac90398245
    role: context
  - path: reviews/structured/20261218T112621Z-yeast-imp-downstream-activities/review.yaml
    sha256: eb73d2527ac3d1c091367c256246ff5df114eb2265db14cb350baab7ed05e9fa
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
- target_id: MetaCyc:PWY-6124
  path: data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml
  label: inosine-5'-phosphate biosynthesis II
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-6124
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
  - MetaCyc:PWY-6124
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6124
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6124
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6124
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6124
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6124
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6124
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6124
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6124
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 8875.89s (2:27:55)
  target_ids:
  - MetaCyc:PWY-6124
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-6124
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: supports
  snapshot_sha256: 577868a4e7b0287d67ecdd62a4b9740e06586e2bc8ccbc648961392306e9826f
  summary: The record has 66 top-level edges and 47 references. The yeast gene and
    protein records agree on all four loci. Reporter comparisons support activation
    of ADE1, ADE13 and ADE17 by Bas1 and Pho2. Adenine reduced reporter output for
    all three genes. Endogenous RNA and protein comparisons distinguish ADE17 from
    ADE16. The ADE1 promoter retains Bas1 under repression. Greater recovery on derepression
    depends on Pho2. Tagged Bas1 remained predominantly nuclear. The purified enzyme
    assays distinguish the two terminal reactions from changes in protein abundance.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261218T112621Z-yeast-imp-downstream-activities/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: context_only
  snapshot_sha256: eb73d2527ac3d1c091367c256246ff5df114eb2265db14cb350baab7ed05e9fa
  summary: Keep the organism-specific finding open. The added evidence concerns yeast
    gene products, yeast regulation and the formal ionic equations. It cannot establish
    the corresponding downstream activities or flux in another organism.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:PWY-6124
  locator: .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-output-checks.json
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. The record has no source mappings in either revision. The primary and
    auxiliary source files are distinguished by their checksums.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-evidence-cohort-1220-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: supports
  snapshot_sha256: 8dd572bc34606a744d042302d941f459822e375b3062a409fd2669ac90398245
  summary: The yeast gene and protein records agree on all four loci. Reporter comparisons
    support activation of ADE1, ADE13 and ADE17 by Bas1 and Pho2. Adenine reduced
    reporter output for all three genes. Endogenous RNA and protein comparisons distinguish
    ADE17 from ADE16. The ADE1 promoter retains Bas1 under repression. Greater recovery
    on derepression depends on Pho2. Tagged Bas1 remained predominantly nuclear. The
    purified enzyme assays distinguish the two terminal reactions from changes in
    protein abundance.
- evidence_id: yeast-scope
  kind: database
  reference: MetaCyc:PWY-6124
  locator: MetaCyc 22.5 native pathway, species TAX-4932, range and ADE16/ADE17 discussion.
  snapshot_sha256: 969176738687da57e6302f686b8e791bc28f3d82e47e77c8815011fcd1b2c322
  support: supports
  summary: The source names Saccharomyces cerevisiae and both bifunctional enzymes.
    It defines a shared route downstream of CAIR. Its species list alone cannot establish
    the yeast carboxylation mechanism.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: ade2-annotation
  kind: database
  reference: UniProtKB:P21264
  locator: UniProtKB 2026_04, results[4], comments[0] and [3] and cross-references
    56, 60 and 62.
  snapshot_sha256: f652f5f1598ff9e2e1d436600f507adc4d36c939701cc364f46f725367313ab9
  support: supports
  summary: The reaction annotation is RHEA:10792 without an experimental code. The
    same entry has ATP-grasp, PurK and class I PurE signatures. The reaction annotation
    alone cannot distinguish the two routes.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: ade2-abstract
  kind: primary_source
  reference: https://ipae.uran.ru/sites/default/files/publications/ipae/1384_2000_ModernProblemsRadiobiologyRadioecologyEvolution.pdf#page=84
  locator: Tribunskih and Alenin (2000), printed p. 83, original proceedings PDF page
    84, central paragraph.
  snapshot_sha256: c553b5fc339c0617e2e56d25a1583db460df146e777c705cb11c9035807cfca9
  support: supports
  summary: The authors report an ATP- and bicarbonate-dependent yeast K domain and
    identify its product as N⁵-carboxy-AIR. They infer a PurE-like C-terminal activity.
    This abstract supplies no detailed data table. No single-step carboxylation is
    assigned to yeast.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: ade1-reference
  kind: database
  reference: UniProtKB:P27616
  locator: UniProtKB 2026_04, results[2], YAR015W, 306 residues, comments[0] and [1].
  snapshot_sha256: f652f5f1598ff9e2e1d436600f507adc4d36c939701cc364f46f725367313ab9
  support: supports
  summary: The gene product is mapped to RHEA:22628. The catalytic annotation cites
    the gene paper with ECO:0000269. The two sources are related.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: ade1-expression
  kind: primary_source
  reference: PMID:1756975
  locator: Indexed abstract in the MED reply, result[2], coding sequence and expression.
  snapshot_sha256: 53d8ab2bf8dcc33d95e13f84a5fe5c304de4a8824c990a418e5f125a2812ad5a
  support: supports
  summary: The complemented ADE1 gene encodes 306 residues. Expression under the PHO5
    promoter produced yeast SAICAR synthetase. This source supports identity and expression.
    It does not provide the constants used here.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: saicar-enzyme
  kind: primary_source
  reference: PMID:2684279
  locator: Indexed abstract in the substrate study collection, result[1], sentences
    2–4.
  snapshot_sha256: b9c5fb827abf28f91644f4110448bdd57de0de1fb7df4a796bc2a2a795789078
  support: supports
  summary: The purified yeast preparation gave separate CAIR, ATP and aspartic acid
    constants. AIR and AICAR were competitive inhibitors. The abstract leaves the
    source strain, inhibition constants and cellular effect unspecified.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: saicar-analogues
  kind: primary_source
  reference: PMID:1420588
  locator: Indexed abstract in the substrate study collection, result[0], analogue
    results.
  snapshot_sha256: b9c5fb827abf28f91644f4110448bdd57de0de1fb7df4a796bc2a2a795789078
  support: supports
  summary: Activity with a deoxy substrate and aspartate analogues is distinct from
    any proposed use of malate in cells. The record retains the canonical substrates.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: ade13-reference
  kind: database
  reference: UniProtKB:Q05911
  locator: UniProtKB 2026_04, results[3], YLR359W, comments[0], [1] and [3].
  snapshot_sha256: f652f5f1598ff9e2e1d436600f507adc4d36c939701cc364f46f725367313ab9
  support: supports
  summary: Separate catalytic annotations identify adenylosuccinate cleavage and SAICAR
    cleavage. The assignment for SAICAR lacks a reaction-specific experimental code.
    Its protein edge uses enables.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: ade13-pools
  kind: primary_source
  reference: PMID:19528318
  locator: Figs. 1A and 2A–C, pp. 1400–1401 and chromatography on p. 1405.
  snapshot_sha256: dcf96bd5c93d5417e2c3b580d5fb4df87383515e0468792ae7467403946e9744
  support: supports
  summary: Four ade13 alleles gave increasing SAICAR pools while AICAR was undetectable.
    The combined blocks and histidine branch complicate any flux interpretation. The
    measurements support involvement of Ade13 without isolating its forward turnover.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: ade13-reverse
  kind: primary_source
  reference: PMID:30478173
  locator: Figs. 1A–C and 2B–F, pp. 806–807.
  snapshot_sha256: 3876ba9a93d8fff6ea600695a9282c11c9115c727e865792d5ce55c85435b02b
  support: supports
  summary: Douillet et al. label these nucleotides ZMP and SZMP. Loss of ADE13 prevented
    detectable SZMP after riboside feeding. Loss of FUM1 increased fumarate and SZMP
    while lowering ZMP. These are reverse-direction comparisons in a distinct genetic
    background.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: ade16-reference
  kind: database
  reference: UniProtKB:P54113
  locator: UniProtKB 2026_04, results[0], YLR028C, comments[1], [2] and [8].
  snapshot_sha256: f652f5f1598ff9e2e1d436600f507adc4d36c939701cc364f46f725367313ab9
  support: supports
  summary: The 591-residue S288C protein has both catalytic annotations. Both assignments
    and its cytosolic annotation cite the same 2000 article.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: ade17-reference
  kind: database
  reference: UniProtKB:P38009
  locator: UniProtKB 2026_04, results[1], YMR120C, comments[1], [2], [8] and [9].
  snapshot_sha256: f652f5f1598ff9e2e1d436600f507adc4d36c939701cc364f46f725367313ab9
  support: supports
  summary: The 592-residue S288C protein has both catalytic annotations and the cytosolic
    and adenine response annotations. These describe different kinds of evidence from
    the 2000 paper.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: isozyme-disruption
  kind: primary_source
  reference: PMID:9143321
  locator: Indexed abstract in the MED reply, result[1], lengths and disruption phenotype.
  snapshot_sha256: 53d8ab2bf8dcc33d95e13f84a5fe5c304de4a8824c990a418e5f125a2812ad5a
  support: supports
  summary: Either gene supported growth without adenine. The double disruptant lacked
    detectable IMP production in the assay. The 1997 paper proposed the cyclohydrolase
    function.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: terminal-assays
  kind: primary_source
  reference: PMID:10877846
  locator: Materials, p. 20920. Fig. 1 and Enzyme Assays, p. 20921. Fig. 2 and Results,
    p. 20923. Table III, p. 20924.
  snapshot_sha256: 09b40c81288c9cb13b8673aa34c95ef735efd8193bf716a074ce7194397ad0cd
  support: supports
  summary: The 2000 study separates formyl transfer and IMP formation from FAICAR.
    The 298 nm assay used mixed (6R,6S) donor. The 248 nm assay established cyclization
    for both proteins. Table III and the text reverse their numerical rate assignments.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: terminal-preparations
  kind: primary_source
  reference: PMID:10877846
  locator: Table I and Figs. 2–3, pp. 20922–20924.
  snapshot_sha256: 09b40c81288c9cb13b8673aa34c95ef735efd8193bf716a074ce7194397ad0cd
  support: supports
  summary: His fusions from DAY4 sequences were purified from heterologous expression.
    GroEL and GroES coexpression applied to Ade16. Cross-linking supports homodimers
    in the preparations. Yeast complementation was separate.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: terminal-localization
  kind: primary_source
  reference: PMID:10877846
  locator: Table I and Figs. 5–8, pp. 20922 and 20925–20926. Results on p. 20924.
  snapshot_sha256: 09b40c81288c9cb13b8673aa34c95ef735efd8193bf716a074ce7194397ad0cd
  support: supports
  summary: Use the .1 strain suffix for the coupled fraction assays. ATY4 and ATY5
    contained the c-Myc constructs for microscopy and immunoblotting. Adenine reduced
    tagged Ade17 abundance. The assays do not establish inhibition of enzyme activity
    by adenine.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: frame-air-carboxylation
  kind: database
  reference: MetaCyc:AIRCARBOXY-RXN
  locator: Reaction AIRCARBOXY-RXN, left and right participants and coefficients,
    ec-number, reaction-direction and dblink to RHEA
  snapshot_sha256: 4dff07333ece7ab3f41f8d4f39f4bbaf305c61626330d69aa68c763cd58519c3
  support: supports
  summary: The physical left side lists CAIR with a proton coefficient of two. The
    pathway runs right to left and releases those protons. The corresponding Rhea
    ions require one proton on the product side. The frame links to RHEA:10794.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: equation-air-carboxylation
  kind: database
  reference: RHEA:10794
  locator: Rhea 142 RDF, rh:10794 equation, substrates, products and isChemicallyBalanced
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved equation for AIR carboxylation is 5-amino-1-(5-phospho-beta-D-ribosyl)imidazole
    + CO2 => 5-amino-1-(5-phospho-D-ribosyl)imidazole-4-carboxylate + H(+). Both sides
    have the same formal charge and atom counts for the selected chemical forms.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: family-air-carboxylation
  kind: database
  reference: RHEA:10792
  locator: Rhea 142 RDF, rh:10792 ec, directionalReaction, bidirectionalReaction and
    rh:10794 substrates and products
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved family 10792 assigns EC 4.1.1.21. RHEA:10794 is a directional
    member. This graph uses RHEA:10794 with substrates on the right side of the family
    equation.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: frame-saicar-synthesis
  kind: database
  reference: MetaCyc:SAICARSYN-RXN
  locator: Reaction SAICARSYN-RXN, left and right participants and coefficients, ec-number,
    reaction-direction and dblink to RHEA
  snapshot_sha256: 08a310242c04f8070c86fa09f6d819a63684cd7e8515fc236bcd85fc0f4e1b83
  support: supports
  summary: The frame lists ATP, L-aspartate and CAIR on the left and SAICAR, ADP,
    phosphate and one proton on the right. The proton has no multiplier. The Rhea
    ionic representation instead releases two. The frame links to RHEA:22628.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: equation-saicar-synthesis
  kind: database
  reference: RHEA:22629
  locator: Rhea 142 RDF, rh:22629 equation, substrates, products and isChemicallyBalanced
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved equation for SAICAR synthesis is 5-amino-1-(5-phospho-D-ribosyl)imidazole-4-carboxylate
    + L-aspartate + ATP => (2S)-2-[5-amino-1-(5-phospho-beta-D-ribosyl)imidazole-4-carboxamido]succinate
    + ADP + phosphate + 2 H(+). Both sides have the same formal charge and atom counts
    for the selected chemical forms.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: family-saicar-synthesis
  kind: database
  reference: RHEA:22628
  locator: Rhea 142 RDF, rh:22628 ec, directionalReaction, bidirectionalReaction and
    rh:22629 substrates and products
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved family 22628 assigns EC 6.3.2.6. This is the undirected identifier.
    This graph uses RHEA:22629 with substrates on the left side of the family equation.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: frame-saicar-lyase
  kind: database
  reference: MetaCyc:AICARSYN-RXN
  locator: Reaction AICARSYN-RXN, left and right participants and coefficients, ec-number,
    reaction-direction and dblink to RHEA
  snapshot_sha256: afe04434113ff27ac4d3f3dfaa8aeef3386e3be7e2594555c3341baa5342fb86
  support: supports
  summary: The reversible frame places SAICAR on the left and fumarate and AICAR on
    the right. The IMP pathway uses cleavage. This frame does not describe the other
    adenylosuccinate lyase substrate. The frame links to RHEA:23923.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: equation-saicar-lyase
  kind: database
  reference: RHEA:23921
  locator: Rhea 142 RDF, rh:23921 equation, substrates, products and isChemicallyBalanced
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved equation for SAICAR cleavage is (2S)-2-[5-amino-1-(5-phospho-beta-D-ribosyl)imidazole-4-carboxamido]succinate
    => 5-amino-1-(5-phospho-beta-D-ribosyl)imidazole-4-carboxamide + fumarate. Both
    sides have the same formal charge and atom counts for the selected chemical forms.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: family-saicar-lyase
  kind: database
  reference: RHEA:23920
  locator: Rhea 142 RDF, rh:23920 ec, directionalReaction, bidirectionalReaction and
    rh:23921 substrates and products
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved family 23920 assigns EC 4.3.2.2. RHEA:23923 is a bidirectional
    member. This graph uses RHEA:23921 with substrates on the left side of the family
    equation.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: frame-aicar-formylation
  kind: database
  reference: MetaCyc:AICARTRANSFORM-RXN
  locator: Reaction AICARTRANSFORM-RXN, left and right participants and coefficients,
    ec-number, reaction-direction and dblink to RHEA
  snapshot_sha256: 05ad09a027cc0f8654c4be2663d760e92ea8e0355271c3c4d5bd660a209cf830
  support: supports
  summary: The two folate participants are FORMYL-THF-GLU-N and THF-GLU-N. The reversible
    reaction uses classes with variable chain length. Rhea specifies monoglutamates
    for the represented reaction. The frame links to RHEA:22195.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: equation-aicar-formylation
  kind: database
  reference: RHEA:22193
  locator: Rhea 142 RDF, rh:22193 equation, substrates, products and isChemicallyBalanced
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved equation for AICAR formylation is (6R)-10-formyltetrahydrofolate
    + 5-amino-1-(5-phospho-beta-D-ribosyl)imidazole-4-carboxamide => 5-formamido-1-(5-phospho-D-ribosyl)imidazole-4-carboxamide
    + (6S)-5,6,7,8-tetrahydrofolate. Both sides have the same formal charge and atom
    counts for the selected chemical forms.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: family-aicar-formylation
  kind: database
  reference: RHEA:22192
  locator: Rhea 142 RDF, rh:22192 ec, directionalReaction, bidirectionalReaction and
    rh:22193 substrates and products
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved family 22192 assigns EC 2.1.2.3. RHEA:22195 is a bidirectional
    member. This graph uses RHEA:22193 with substrates on the left side of the family
    equation.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: frame-faicar-cyclization
  kind: database
  reference: MetaCyc:IMPCYCLOHYDROLASE-RXN
  locator: Reaction IMPCYCLOHYDROLASE-RXN, left and right participants and coefficients,
    ec-number, reaction-direction and dblink to RHEA
  snapshot_sha256: 16374322f627c6249b5058b5aa45baaf88a0a16fc3f8f23c2da98f983c7c6b80
  support: supports
  summary: The reversible frame puts IMP and water on the left and the formamido intermediate
    on the right. Right-to-left use yields IMP and water. The enzyme name does not
    specify the pathway direction. The frame links to RHEA:18448.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: equation-faicar-cyclization
  kind: database
  reference: RHEA:18447
  locator: Rhea 142 RDF, rh:18447 equation, substrates, products and isChemicallyBalanced
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved equation for FAICAR cyclization is 5-formamido-1-(5-phospho-D-ribosyl)imidazole-4-carboxamide
    => IMP + H2O. Both sides have the same formal charge and atom counts for the selected
    chemical forms.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: family-faicar-cyclization
  kind: database
  reference: RHEA:18445
  locator: Rhea 142 RDF, rh:18445 ec, directionalReaction, bidirectionalReaction and
    rh:18447 substrates and products
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved family 18445 assigns EC 3.5.4.10. RHEA:18448 is a bidirectional
    member. This graph uses RHEA:18447 with substrates on the right side of the family
    equation.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: yeast-scope-and-activity
  kind: database
  reference: MetaCyc:PWY-6124
  locator: Pathway/species, taxonomic-range and evidence, including Publication/title
    and pubmed-id / Pathway/comment, paragraph naming YLR028C and YMR120C, last two
    sentences and source links
  snapshot_sha256: 969176738687da57e6302f686b8e791bc28f3d82e47e77c8815011fcd1b2c322
  support: supports
  summary: The species fields name human and S. cerevisiae and the range is eukaryotic.
    The EV-EXP-IDA citation, PMID:9500840, names a different fungus in the title.
    This pathway-level code cannot establish the first reaction in the listed yeast
    or support the bacterial sequence. The source identifies ADE16 and ADE17 as the
    two yeast genes for the terminal bifunctional enzyme. It attributes about 90%
    of activity to Ade17, citing the 1997 and 2000 reports. The comment does not distinguish
    matched activities from protein abundance.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: rhea-orientations
  kind: database
  reference: https://ftp.expasy.org/databases/rhea/tsv/rhea-directions.tsv
  locator: RHEA_ID_MASTER rows 10792, 22628, 23920, 22192 and 18445. Compare the LR,
    RL and BI columns.
  snapshot_sha256: deae1911da372c70ee8fc97992809c7923e63b288a8702fc4396edcb2633fb04
  support: supports
  summary: The corresponding identifiers in the selected pathway direction are 10794,
    22629, 23921, 22193 and 18447. The last three families have bidirectional identifiers
    23923, 22195 and 18448. The pathway orders the reactions. The identifier table
    alone supplies no direction of cellular flux.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ade1-s288c-locus
  kind: authority
  reference: Entrez:851272
  locator: Entrezgene-Set/Entrezgene, Gene-track_geneid, Entrezgene_type, Entrezgene_source
    and Entrezgene_gene/Gene-ref including Gene-ref_db / Entrezgene_locus/Gene-commentary,
    nested Gene-commentary_products for the transcript and translation, Gene-commentary_accession
    and Gene-commentary_version
  snapshot_sha256: 7486770956e565de375db583f3961208c782f48c209c812ccd5adceccbfd3224
  support: supports
  summary: Gene 851272 is the protein-coding S288C locus ADE1 (YAR015W) in taxon 559292.
    It links to SGD S000000070. The ADE1 record pairs transcript NM_001178216.1 with
    protein NP_009409.1. These are the S288C reference products.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ade13-s288c-locus
  kind: authority
  reference: Entrez:851073
  locator: Entrezgene-Set/Entrezgene, Gene-track_geneid, Entrezgene_type, Entrezgene_source
    and Entrezgene_gene/Gene-ref including Gene-ref_db / Entrezgene_locus/Gene-commentary,
    nested Gene-commentary_products for the transcript and translation, Gene-commentary_accession
    and Gene-commentary_version
  snapshot_sha256: 47f24c10524e3997f1609f0ab5b872bcde17c49dfa8410308d2c7c9d37f85c8a
  support: supports
  summary: Gene 851073 is the protein-coding S288C locus ADE13 (YLR359W) in taxon
    559292. It links to SGD S000004351. BRA1 and BRA8 are synonyms. The ADE13 record
    pairs transcript NM_001182248.1 with protein NP_013463.1. These are the S288C
    reference products.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ade16-s288c-locus
  kind: authority
  reference: Entrez:850715
  locator: Entrezgene-Set/Entrezgene, Gene-track_geneid, Entrezgene_type, Entrezgene_source
    and Entrezgene_gene/Gene-ref including Gene-ref_db / Entrezgene_locus/Gene-commentary,
    nested Gene-commentary_products for the transcript and translation, Gene-commentary_accession
    and Gene-commentary_version
  snapshot_sha256: 3d2d11f50a6c1e11db53f2dd9870c39de81757409f2619e27ac1a5a5995b6891
  support: supports
  summary: Gene 850715 is the protein-coding S288C locus ADE16 (YLR028C) in taxon
    559292. It links to SGD S000004018. The ADE16 record pairs transcript NM_001181915.1
    with protein NP_013128.1. These are the S288C reference products.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ade17-s288c-locus
  kind: authority
  reference: Entrez:855149
  locator: Entrezgene-Set/Entrezgene, Gene-track_geneid, Entrezgene_type, Entrezgene_source
    and Entrezgene_gene/Gene-ref including Gene-ref_db / Entrezgene_locus/Gene-commentary,
    nested Gene-commentary_products for the transcript and translation, Gene-commentary_accession
    and Gene-commentary_version
  snapshot_sha256: c487f991ba8c4468b1453ef701559423b53206b404b0ff192afdad3484c62075
  support: supports
  summary: Gene 855149 is the protein-coding S288C locus ADE17 (YMR120C) in taxon
    559292. It links to SGD S000004727. The ADE17 record pairs transcript NM_001182621.1
    with protein NP_013839.1. These are the S288C reference products.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ade1-deposit-mapping
  kind: authority
  reference: UniProtKB:P27616
  locator: '#/results/2/primaryAccession, #/results/2/organism/taxonId, #/results/2/genes/0,
    #/results/2/uniProtKBCrossReferences/24, #/results/2/uniProtKBCrossReferences/27,
    #/results/2/uniProtKBCrossReferences/6 / #/results/2/features/3, #/results/2/uniProtKBCrossReferences/10,
    #/results/2/uniProtKBCrossReferences/11, #/results/2/uniProtKBCrossReferences/12'
  snapshot_sha256: f652f5f1598ff9e2e1d436600f507adc4d36c939701cc364f46f725367313ab9
  support: supports
  summary: P27616 lists ADE1, YAR015W and taxon 559292. Its GeneID and SGD cross-references
    are 851272 and S000000070. RefSeq pairs protein NP_009409.1 with NM_001178216.1.
    The three chain A mappings span residues 2–306. The current sequence has Glu185.
    The sequence conflict feature lists glycine as the alternative in earlier sources.
    A conflict annotation alone does not establish an engineered substitution.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ade13-locus-products
  kind: authority
  reference: UniProtKB:Q05911
  locator: '#/results/3/primaryAccession, #/results/3/organism/taxonId, #/results/3/genes/0,
    #/results/3/uniProtKBCrossReferences/16, #/results/3/uniProtKBCrossReferences/19,
    #/results/3/uniProtKBCrossReferences/4'
  snapshot_sha256: f652f5f1598ff9e2e1d436600f507adc4d36c939701cc364f46f725367313ab9
  support: supports
  summary: Q05911 lists ADE13, YLR359W and taxon 559292. Its GeneID and SGD cross-references
    are 851073 and S000004351. RefSeq pairs protein NP_013463.1 with NM_001182248.1.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ade16-locus-products
  kind: authority
  reference: UniProtKB:P54113
  locator: '#/results/0/primaryAccession, #/results/0/organism/taxonId, #/results/0/genes/0,
    #/results/0/uniProtKBCrossReferences/19, #/results/0/uniProtKBCrossReferences/22,
    #/results/0/uniProtKBCrossReferences/5'
  snapshot_sha256: f652f5f1598ff9e2e1d436600f507adc4d36c939701cc364f46f725367313ab9
  support: supports
  summary: P54113 lists ADE16, YLR028C and taxon 559292. Its GeneID and SGD cross-references
    are 850715 and S000004018. RefSeq pairs protein NP_013128.1 with NM_001181915.1.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ade17-locus-products
  kind: authority
  reference: UniProtKB:P38009
  locator: '#/results/1/primaryAccession, #/results/1/organism/taxonId, #/results/1/genes/0,
    #/results/1/uniProtKBCrossReferences/15, #/results/1/uniProtKBCrossReferences/18,
    #/results/1/uniProtKBCrossReferences/3'
  snapshot_sha256: f652f5f1598ff9e2e1d436600f507adc4d36c939701cc364f46f725367313ab9
  support: supports
  summary: P38009 lists ADE17, YMR120C and taxon 559292. Its GeneID and SGD cross-references
    are 855149 and S000004727. RefSeq pairs protein NP_013839.1 with NM_001182621.1.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: bas1-reference-location
  kind: authority
  reference: UniProtKB:P22035
  locator: '#/primaryAccession, #/organism/taxonId, #/genes/0, #/sequence/length,
    #/uniProtKBCrossReferences/19, #/uniProtKBCrossReferences/16 / #/comments/2/subcellularLocations/0/location,
    #/uniProtKBCrossReferences/31'
  snapshot_sha256: d4916dbd26d247211ad54455df0888454a10c106e0ea80fbacf021618cc3de2c
  support: supports
  summary: P22035 identifies the 811-residue S288C reference for BAS1 (YKR099W, SGD
    S000001807, GeneID 853974). The reviewed location is nucleus. The GO:0005634 reference
    reports an SGD direct assay annotation citing PMID:9705508. The condition comparison
    comes from the separate microscopy study.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: pho2-bas2-identity
  kind: authority
  reference: UniProtKB:P07269
  locator: '#/primaryAccession, #/organism/taxonId, #/genes/0, #/sequence/length,
    #/uniProtKBCrossReferences/22, #/uniProtKBCrossReferences/19'
  snapshot_sha256: f5a084ae9348cf9e3ff2d0031ed68e4f62cd0eb64f1cd114dc89f38ba6a2fae7
  support: supports
  summary: P07269 identifies the 559-residue S288C reference for PHO2 (YDL106C, SGD
    S000002264, GeneID 851452). The entry lists BAS2 and GRF10 as synonyms for PHO2.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ade1-aicar-alternatives
  kind: primary_source
  reference: DOI:10.2210/pdb2cnq/pdb
  locator: PDB 2CNQ, entity_src_nat, struct_ref_seq, entity_poly, pdbx_unobs_or_zero_occ_residues
    and pdbx_struct_assembly / PDB 2CNQ, entity, pdbx_nonpoly_scheme and atom_site,
    AMZ 1308, chain A / PDB 2CNQ, atom_site, ligand positions AMZ 1309 and AMP 1310,
    label_alt_id, occupancy and Cartn coordinates / PDB 2CNQ, pdbx_nonpoly_scheme
    and atom_site, chain A, ADP 1307 and 1311, MG 1314
  snapshot_sha256: a811b04cd95ad8f6b915f0f62befb88c14433937597a83522e10a1ebe318f5ab
  support: supports
  summary: The natural source is S. cerevisiae, strain unspecified. The deposit describes
    a monomer. Chain A has an acetyl group in position 1 and maps to P27616 residues
    2–306. Positions 166, 167, 168, 306 have no coordinates. The sequence mapping
    is more extensive than the observed model. Component AMZ denotes the carboxamide
    ribonucleotide. AMZ 1308 has unit occupancy and its OP1 is 2.63 Å from the Ser128
    side-chain oxygen in this model. The separate kinetic experiment establishes competitive
    inhibition. AMZ 1309 has alternate ID A and AMP 1310 has alternate ID B. Their
    phosphate phosphorus positions differ by only 0.07 Å. The two partially occupied
    models describe alternatives. Counting both as simultaneous binding would overstate
    the structure. ADP 1307 and magnesium 1314 have unit occupancy. The ADP O1B and
    Mg coordinates are 1.96 Å apart. ADP 1311 has partial occupancies. This model
    cannot establish either a second ADP product or an obligate metal requirement.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ade1-aspartate-sites
  kind: primary_source
  reference: DOI:10.2210/pdb2cnu/pdb
  locator: PDB 2CNU, entity_src_nat, struct_ref_seq, entity_poly, pdbx_unobs_or_zero_occ_residues
    and pdbx_struct_assembly / PDB 2CNU, pdbx_nonpoly_scheme and atom_site, chain
    A, ASP 1308–1310
  snapshot_sha256: c8d5a02bdd40db6da9c1cc4f4b241901d4a17631b9cd452d40441686c9a48e5c
  support: supports
  summary: The natural source is S. cerevisiae, strain unspecified. The deposit describes
    a monomer. Chain A has an acetyl group in position 1 and maps to P27616 residues
    2–306. Positions 167, 168, 169 have no coordinates. The sequence mapping is more
    extensive than the observed model. The deposited model contains three aspartate
    positions. ASP 1308 has two alternative conformers at 0.50 occupancy each. ASP
    1309 and 1310 have occupancies of 0.70 and 0.35. These positions do not give the
    number consumed per reaction.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ade1-sugar-conflict
  kind: primary_source
  reference: DOI:10.2210/pdb2cnv/pdb
  locator: PDB 2CNV, entity_src_nat, struct_ref_seq, entity_poly, pdbx_unobs_or_zero_occ_residues
    and pdbx_struct_assembly / PDB 2CNV, struct_ref_seq_dif at 185, entity_poly and
    atom_site, chain A / PDB 2CNV, struct.title, chem_comp.name for SSS and atom_site,
    SSS 1308
  snapshot_sha256: 8e26718267293e745c78ea7a1ab1deb889d98c56eaa5687d3236f05ea1281523
  support: supports
  summary: The natural source is S. cerevisiae, strain unspecified. The deposit describes
    a monomer. Chain A has an acetyl group in position 1 and maps to P27616 residues
    2–306. Positions 165, 166, 167, 168, 169, 170 have no coordinates. The sequence
    mapping is more extensive than the observed model. The deposit marks Glu185 as
    a conflict against glycine. Its Glu matches the current P27616 sequence at that
    position. The full aligned segment agrees with the current reference, without
    establishing the experimental strain. The title names SAICAR. The component for
    SSS 1308 specifies a beta-D-arabinofuranosyl group, and several atoms have partial
    occupancy. This stereochemical description differs from the ribosyl product in
    the reaction. The title cannot resolve the discrepancy.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: isozyme-measurements
  kind: primary_source
  reference: PMID:10877846
  locator: Table I, p. 20922, and Results, Expression of Yeast Ade16p and Ade17p,
    p. 20923. / Figure 6A–B, p. 20925, fitted lines for c-Myc-Ade16 and c-Myc-Ade17,
    and Discussion, p. 20926 / Figures 7 and 8, p. 20926, and Results on adenine repression,
    pp. 20924–20925
  snapshot_sha256: 09b40c81288c9cb13b8673aa34c95ef735efd8193bf716a074ce7194397ad0cd
  support: supports
  summary: Expression of either His-tagged gene product in ATY3.1 rescued adenine
    auxotrophy of the ade16 ade17 double deletion. This test supports function in
    yeast and is separate from the two purified enzyme assays. The slopes are 4.49
    × 10⁴ and 1.88 × 10⁵ for tagged Ade16 and Ade17, respectively. Their ratio is
    about 4.2. The separate estimate of about 90% in the Discussion concerns transformylase
    activity and cites earlier work. These are different measurements. The tagged
    Ade17 signal decreased after adenine addition whereas the Ade16 comparison showed
    no similar response. The exposures needed to detect the weaker bands saturated
    the stronger ones, limiting the fold estimate. The panels measure protein abundance.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: yeast-reporter-ratios
  kind: primary_source
  reference: PMID:1495962
  locator: Table 1, p. 6747, ADE1–lacZ and ADE3–lacZ rows and footnote, and Plasmids,
    p. 6746 / Table 2, p. 6747, ADE1–lacZ (M), BAS1/bas1 columns and footnote / Table
    2, p. 6747, ADE1–lacZ (M), BAS2/bas2 columns and footnote / Figure 4A–B and legend,
    p. 6749, and Table 3
  snapshot_sha256: 8f079773248e7431168c6d943eed476fc63a2e238ed5bd328567809a04da8a8f
  support: supports
  summary: The multicopy ADE1–lacZ fusion in PLY122 gave 286 units without and 16
    with adenine, a repression factor of 17.9. The ADE3 reporter gave 371 and 300
    units. The comparison measures expression of a fusion containing the ADE1 promoter
    and amino-terminal coding sequence. The ratio of wild type to bas1-2 for the multicopy
    ADE1 reporter was 33.5 without adenine and 8.3 with adenine. L3079 and L3080 were
    the isogenic pair. Values in parentheses are mutant activities, not ratios. For
    the same ADE1 reporter the wild-type to bas2-2 ratios were 26.8 without and 3.6
    with adenine. L3079 and L3081 were compared. These are ratios across genotypes
    at each adenine level. Figure 4B places the ADE1 sequence among potential Bas1
    sites found by comparison. The promoter substitutions in Table 3 tested ADE2.
    They do not establish a necessary ADE1 nucleotide or identify a Pho2 site.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: protein-and-transcript-comparisons
  kind: primary_source
  reference: PMID:9822821
  locator: Table 1, p. 560, ADE13–lacZ row and six column headers, and Plasmids and
    Yeast strains, p. 564 / Table 1, p. 560, ADE17–lacZ row and six column headers,
    and Plasmids and Yeast strains, p. 564 / Figure 3 with ACT1 controls and Results,
    p. 560, and Northern blots, p. 564 / Results, p. 560, paragraph on the ADE13 spot,
    and Enzymatic assays, p. 564
  snapshot_sha256: 4814c11ca1c10e4ec167d383407d06896b651495f3fb0d5aa228febf8593e2de
  support: supports
  summary: With and without adenine, respectively, the ADE13 reporter gave 15 and
    59 units in L3079, 5 and 12 in L3080 (bas1-2), and 10 and 12 in L3081 (bas2-2).
    The construct used an ADE13 segment including upstream and coding sequence. With
    and without adenine, respectively, ADE17–lacZ gave 221 and 1724 units in L3079,
    7 and 6 in L3080 (bas1-2), and 3 and 7 in L3081 (bas2-2). This was an ADE17 reporter
    with upstream sequence. Figure 3 tests the endogenous transcript. The ADE17 transcript
    signal decreased with adenine and was undetectable in either bas mutant. The authors
    report no comparable effect for ADE16. They used separate probe hybridizations.
    The two panels do not provide a common quantitative scale. The authors report
    9.4 and 37.1 units of lyase activity in wild-type yeast with and without adenine,
    respectively. The method cites Guetsova et al. (1997). This comparison concerns
    regulation of activity and does not establish SAICAR specificity.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: lyase-assay-substrate
  kind: primary_source
  reference: PMID:9335580
  locator: Materials and Methods, Adenylosuccinate lyase enzymatic assay, web text
    L1598–1615
  snapshot_sha256: 4869bee8915bad4a52c67c52c0a70ff87b2e2931c293cbafe0f7481528c48860
  support: supports
  summary: The substrate designated AMPS is adenylosuccinate monophosphate. The authors
    follow its conversion to AMP. This identifies the assay used by the two later
    studies citing this method. It does not measure SAICAR cleavage.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ade13-complementation-and-response
  kind: primary_source
  reference: PMID:11689683
  locator: PMC99957, Table 1, strains 206, 211 and 242, Figure 2 and Results under
    the first heading / PMC99957, Table 2, no-plasmid columns for Y1259, Y1260 and
    Y1261 and rightmost Y1261 columns / PMC99957, Figure 4A, ADE1 reporter, Y1168
    and comparison strain, and Figure 4B–C controls / PMC99957, Figure 10A–B and Results
    concerning in vitro interaction
  snapshot_sha256: 952faa9660305faff56010f0c0021cb92ce660e5f01c9f2c3eee62cce5de28dc
  support: supports
  summary: Strains 206, 211 and 242 carry bra5-2, bra2-3 and bra4-2, respectively.
    The authors mapped the mutations to ADE13. Introducing ADE13 lowered the elevated
    ADE1–lacZ signal in each compared with the empty vector. PLY122 was the wild-type
    comparator. With low and high adenine, respectively, ADE1–lacZ activities were
    541 and 198 in ade13, 252 and 21 in wild type and 37 and 22 in ade2 ade13. In
    the double mutant, ADE2 complementation raised the high-adenine value to 165.
    The low-adenine conditions differ across the two parts of the table. In a bas1
    ade5,7 background, a covalent Bas1–Bas2 fusion drove the ADE1 reporter under both
    adenine conditions. Bas1 alone did not restore induction there. A separate LexA
    reporter and protein controls test the interaction model. The forced fusion is
    distinct from the native proteins. The authors found no cooperative binding increase
    or supershift attributable to SAICAR or AICAR with the purified GST–HA–Bas1 and
    Bas2 preparations and ADE5,7 probes. These probes do not represent ADE1, ADE13
    or ADE17. The test limits a simple direct interaction model.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ade13-genotype-and-activity
  kind: primary_source
  reference: PMID:15744050
  locator: PMC1449729, Table 1, strains 206, 211 and 242, and Figure 7E legend / PMC1449729,
    Figure 7E activity labels at right, Table 1 and Methods, Adenylosuccinate lyase
    assay / PMC1449729, Table 1 compared with Figure 3B–C and Figure 7C legends
  snapshot_sha256: 06792d960174bd940c9f5fccc8a2e8f77f7888f899410348e8588253718e3965
  support: supports
  summary: The same strain numbers are listed as 206 (ade13-52), 211 (ade13-23) and
    242 (ade13-42). These names connect the earlier complementation groups to the
    activity comparisons. Allele numbers do not denote amino acid positions. Relative
    lyase activities were below 1% in ade13-52, 32% in ade13-23 and 11% in ade13-42,
    with PLY122 at 100%. The method refers to Guetsova et al. (1997). The panel gives
    activity relative to wild type for the comparison substrate. Table 1 gives Y1976
    as ade2 ade13-12 but Figure 3 describes it as ade2 ade3. Y1164 is ade8 ade16 ade17
    in Table 1 and Figure 2, while the Figure 7C legend substitutes ade3. The triple-mutant
    comparison in Figure 3 uses Y1977 and Y1981, avoiding Y1976.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: histidine-source-inference
  kind: primary_source
  reference: PMID:15744050
  locator: PMC1449729, Figure 3A–B, Table 1 and Results on activation of ADE genes
    / PMC1449729, Figure 3C, ADE17 and ACT1 bands, Figure 3 caption and Table 1 /
    PMC1449729, Figures 2 and 4A–C, Table 1 and Results on the histidine and IMP pathways
    / PMC1449729, Figure 4D, lane labels and ADE17/ACT1 values, strain list in the
    legend and Table 1
  snapshot_sha256: 06792d960174bd940c9f5fccc8a2e8f77f7888f899410348e8588253718e3965
  support: supports
  summary: The ADE1–lacZ reporter was high in triple-mutant progeny Y1977 and Y1981
    (ade2 ade3 ade13-12), including with adenine. The parental ade2 ade13 strain Y1261
    had low activity. The genetic comparison was designed to allow AICAR production
    from histidine biosynthesis while limiting both routes to SAICAR. With adenine,
    the printed ADE17/ACT1 ratios were 1.0 for wild type, 1.2 for the ade2 ade13 parent
    and 3.6 for Y1977 (ade2 ade3 ade13-12). This is a normalized RNA signal. Neither
    AICAR nor residual SAICAR was quantified in this panel. ADE1–lacZ remained high
    in ade8 ade16 ade17 compared with ade8. In the ade3 series, blocking either source
    of AICAR reduced reporter output, while the combined ade3 ade5,7 his1 block nearly
    abolished it. These are genetic comparisons, not an isolated addition of AICAR.
    With adenine, ADE17/ACT1 was 4.0 in ade3 and 0.6 in ade3 ade5,7 his1. The introductory
    phrase of the panel D legend repeats a different genotype. The lane labels and
    the listed strains identify the combined block. These observations support a contribution
    from both routes.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: bas1-nuclear-staining-and-promoters
  kind: primary_source
  reference: PMID:16215179
  locator: PMC1265903, Strains and media, RR376 and RR377, and Figures 1, 2 and 4
    / PMC1265903, Figure 1A–C, both rows, and Results on localization / PMC1265903,
    Figure 2C and Table 3, ADE1 row and notes a–b / PMC1265903, Figure 4, ADE1 row,
    both genotypes, and Results on Pho2 independence
  snapshot_sha256: d2ebc6595ded6321d4d78a6c79dd06ee55b32fdfb1d27aa753cbdff8a2bc03c6
  support: supports
  summary: RR376 carries a chromosomal C-terminal Bas1–Myc13 fusion in the AY854 background.
    RR377 also lacks PHO2. The tag allowed microscopy and promoter immunoprecipitation.
    The untagged expression comparisons used separate strains. Anti-Myc staining of
    Bas1–Myc13 overlapped the DAPI-stained nuclei both with and without adenine. The
    authors describe the signal as predominantly nuclear in each condition. Their
    untagged control is reported in the text. Bas1–Myc13 associated with the ADE1
    promoter under both conditions. Without versus with adenine the normalized ChIP
    ratios were 2.7 using POL1 and 2.4 using ARN1. These ratios compare DNA recovery.
    They are distinct from the reporter induction ratios. Bas1–Myc13 at ADE1 remained
    detectable without Pho2. The ratio of recovery without versus with adenine fell
    from 2.4 with PHO2 to 1.2 in the deletion. Basal association and the increase
    on derepression have different requirements.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: pho2-promoter-and-controls
  kind: primary_source
  reference: PMID:16215179
  locator: PMC1265903, Strains and media, PHO2 tagging, and Figures 5 and 6 / PMC1265903,
    Figure 5, right column ADE1 and ADE16, with Results under Pho2 binding / PMC1265903,
    Figures 2C and 5, ADE16 lanes, and corresponding Results
  snapshot_sha256: d2ebc6595ded6321d4d78a6c79dd06ee55b32fdfb1d27aa753cbdff8a2bc03c6
  support: supports
  summary: Figure 5 identifies JRY134 expressing Pho2–HA3. The three HA epitopes were
    at the C terminus. The BAS1 comparison in Figure 6 used RR409 and RR412 and assayed
    the ADE5,7 promoter. Its result cannot establish the same dependence at ADE1.
    The anti-HA experiment shows stronger Pho2 recovery at ADE1 without adenine. The
    printed ratios are 86 at ADE1 and 1 at ADE16. The legend calls the ratio Bas1
    in one sentence, but the construct, antibody and Results identify Pho2. The ratios
    concern DNA recovery. The authors report no detectable promoter association of
    Bas1–Myc13 or Pho2–HA3 at ADE16. In both experiments the ADE16 input lanes were
    visible. These observations do not exclude regulation under other conditions.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ade13-metabolites-and-transcripts
  kind: primary_source
  reference: PMID:19528318
  locator: Fig. 2A, p. 1401, metabolite rows and legend. Measurement method on p.
    1405. / Figure 1B, p. 1400, ADE1 row, ade13-42 versus wild type, with color key
    and Figure 2A, p. 1401 / Figure 1B, p. 1400, ADE13 row, ade13-42 versus wild type,
    with color key and Figure 2A, p. 1401 / Figure 1B, p. 1400, ADE17 row, ade13-42
    versus wild type, with color key and Figure 2A, p. 1401
  snapshot_sha256: dcf96bd5c93d5417e2c3b580d5fb4df87383515e0468792ae7467403946e9744
  support: supports
  summary: Yeast ade13-23, -42, -52 and -81 accumulated 33, 100, 133 and 302 µM SAICAR
    respectively. AICAR was undetectable across those lanes. Both metabolites were
    undetectable in wild type. The figure gives a detection threshold in the 10–20
    µM range. The ADE1 row is in the sixfold to below tenfold induction class in ade13-42.
    This strain had measurable SAICAR and undetectable AICAR. The array estimates
    a transcript ratio relative to wild type. It cannot assign the response to one
    metabolite by itself. The ADE13 row is in the fourfold to below sixfold induction
    class in ade13-42. This strain had measurable SAICAR and undetectable AICAR. The
    array estimates a transcript ratio relative to wild type. It cannot assign the
    response to one metabolite by itself. The ADE17 row is in the more than tenfold
    induction class in ade13-42. This strain had measurable SAICAR and undetectable
    AICAR. The array estimates a transcript ratio relative to wild type. It cannot
    assign the response to one metabolite by itself.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ade17-promoter-comparisons
  kind: primary_source
  reference: PMID:19528318
  locator: Figure 3C, p. 1402, Bas1–GFP, ADE17 and IME2 columns and legend / Figure
    3A, p. 1402, Pho2–HA, ADE17 and IME2 columns and legend / Figures 1B and 3, pp.
    1400 and 1402, ADE17 row and ADE17 promoter bars
  snapshot_sha256: dcf96bd5c93d5417e2c3b580d5fb4df87383515e0468792ae7467403946e9744
  support: supports
  summary: The tagged Bas1 signal at the ADE17 promoter increased in the ade16 ade17
    comparison. IME2 and an untagged control were included. Promoter recovery in this
    background cannot be interpreted as production of a functional Ade17 protein.
    The ADE17 promoter gave greater recovery with Pho2–HA in the ade16 ade17 background.
    The signal exceeded the untagged comparison. IME2 did not show the same increase.
    The assay measures association with promoter DNA. The expression matrix marks
    the ADE17 comparisons involving its deletion as nonrelevant. The separate ChIP
    panel still tests the promoter. A black matrix cell is neither a zero transcript
    measurement nor a negative regulation result.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: metabolite-selection-and-readouts
  kind: primary_source
  reference: PMID:19528318
  locator: Fig. 1A and Results, p. 1400, and Fig. 2C, p. 1401. / Fig. 2B and legend,
    p. 1401, ade16 ade17 and ade16 ade17 ade1 ade13 lanes. / Figure 5A–B, p. 1403,
    LexA–Pho2 with Bas1–VP16, Pho4–VP16 or controls / Figure 6A–D and legend, p. 1404,
    plus Results on AICAR binding, p. 1403
  snapshot_sha256: dcf96bd5c93d5417e2c3b580d5fb4df87383515e0468792ae7467403946e9744
  support: supports
  summary: The scheme shows AICAR production from histidine biosynthesis as well as
    from SAICAR. In the ade16 ade17 background the ade8 block left detectable AICAR,
    whereas adding his1 to that block put both measured intermediates below detection.
    Pool sizes alone cannot quantify flux from SAICAR. With both ADE16 and ADE17 disrupted,
    the plotted intracellular concentrations were 1600 µM AICAR and 280 µM SAICAR.
    Additional loss of ADE1 and ADE13 left 65 µM AICAR and undetectable SAICAR. The
    paired losses do not isolate a single enzyme. The LexA–Pho2 and Bas1–VP16 reporter
    increased in both the ade16 ade17 and ade13-42 comparisons. The Pho4–VP16 reporter
    increased in the former only. The assay monitors fusion-dependent interaction
    signals. It does not assign a target promoter or demonstrate ligand binding. An
    AICAR resin retained Pho2. In the mixed sample of independently purified tagged
    proteins it retained His₆–Pho2 but not GST–Bas1. The yeast extract comparison
    used Bas1–VP16. These experiments do not measure promoter output, prove binding
    of SAICAR or identify the cellular binding constant.
  accessed_at: '2026-12-20T06:47:42.800012Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Yeast Ade1, Ade13, Ade16 and Ade17 connect CAIR to IMP. The expression
    data distinguish ADE16 from three adenine-responsive genes. Five proposed responses
    to SAICAR or AICAR remain predictions. Evidence from yeast leaves the bacterial
    assignment unresolved.
  target_ids:
  - MetaCyc:PWY-6124
  evidence_ids:
  - native
  - frame-air-carboxylation
  - equation-air-carboxylation
  - family-air-carboxylation
  - frame-saicar-synthesis
  - equation-saicar-synthesis
  - family-saicar-synthesis
  - frame-saicar-lyase
  - equation-saicar-lyase
  - family-saicar-lyase
  - frame-aicar-formylation
  - equation-aicar-formylation
  - family-aicar-formylation
  - frame-faicar-cyclization
  - equation-faicar-cyclization
  - family-faicar-cyclization
  - yeast-scope-and-activity
  - rhea-orientations
  - ade1-s288c-locus
  - ade13-s288c-locus
  - ade16-s288c-locus
  - ade17-s288c-locus
  - ade1-deposit-mapping
  - ade13-locus-products
  - ade16-locus-products
  - ade17-locus-products
  - bas1-reference-location
  - pho2-bas2-identity
  - ade1-aicar-alternatives
  - ade1-aspartate-sites
  - ade1-sugar-conflict
  - isozyme-measurements
  - yeast-reporter-ratios
  - protein-and-transcript-comparisons
  - lyase-assay-substrate
  - ade13-complementation-and-response
  - ade13-genotype-and-activity
  - histidine-source-inference
  - bas1-nuclear-staining-and-promoters
  - pho2-promoter-and-controls
  - ade13-metabolites-and-transcripts
  - ade17-promoter-comparisons
  - metabolite-selection-and-readouts
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The yeast gene and protein records agree on all four loci. Reporter comparisons
    support activation of ADE1, ADE13 and ADE17 by Bas1 and Pho2. Adenine reduced
    reporter output for all three genes. Endogenous RNA and protein comparisons distinguish
    ADE17 from ADE16. The ADE1 promoter retains Bas1 under repression. Greater recovery
    on derepression depends on Pho2. Tagged Bas1 remained predominantly nuclear. The
    purified enzyme assays distinguish the two terminal reactions from changes in
    protein abundance. The enzyme study and chemical equations support the SAICAR
    assignment despite the sugar discrepancy in 2CNV. The primary assay description
    establishes that the reported lyase activities measure conversion of adenylosuccinate
    to AMP. Mutant complementation and metabolite measurements support a role for
    Ade13 in SAICAR consumption. MetaCyc and Rhea allocate the first two proton coefficients
    differently but agree on their sum.
  target_ids:
  - MetaCyc:PWY-6124
  evidence_ids:
  - native
  - frame-air-carboxylation
  - equation-air-carboxylation
  - family-air-carboxylation
  - frame-saicar-synthesis
  - equation-saicar-synthesis
  - family-saicar-synthesis
  - frame-saicar-lyase
  - equation-saicar-lyase
  - family-saicar-lyase
  - frame-aicar-formylation
  - equation-aicar-formylation
  - family-aicar-formylation
  - frame-faicar-cyclization
  - equation-faicar-cyclization
  - family-faicar-cyclization
  - yeast-scope-and-activity
  - rhea-orientations
  - ade1-s288c-locus
  - ade13-s288c-locus
  - ade16-s288c-locus
  - ade17-s288c-locus
  - ade1-deposit-mapping
  - ade13-locus-products
  - ade16-locus-products
  - ade17-locus-products
  - bas1-reference-location
  - pho2-bas2-identity
  - ade1-aicar-alternatives
  - ade1-aspartate-sites
  - ade1-sugar-conflict
  - isozyme-measurements
  - yeast-reporter-ratios
  - protein-and-transcript-comparisons
  - lyase-assay-substrate
  - ade13-complementation-and-response
  - ade13-genotype-and-activity
  - histidine-source-inference
  - bas1-nuclear-staining-and-promoters
  - pho2-promoter-and-controls
  - ade13-metabolites-and-transcripts
  - ade17-promoter-comparisons
  - metabolite-selection-and-readouts
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: Keep the organism-specific finding open. The added evidence concerns yeast
    gene products, yeast regulation and the formal ionic equations. It cannot establish
    the corresponding downstream activities or flux in another organism.
  target_ids:
  - MetaCyc:PWY-6124
  evidence_ids:
  - native
  - frame-air-carboxylation
  - equation-air-carboxylation
  - family-air-carboxylation
  - frame-saicar-synthesis
  - equation-saicar-synthesis
  - family-saicar-synthesis
  - frame-saicar-lyase
  - equation-saicar-lyase
  - family-saicar-lyase
  - frame-aicar-formylation
  - equation-aicar-formylation
  - family-aicar-formylation
  - frame-faicar-cyclization
  - equation-faicar-cyclization
  - family-faicar-cyclization
  - yeast-scope-and-activity
  - rhea-orientations
  - ade1-s288c-locus
  - ade13-s288c-locus
  - ade16-s288c-locus
  - ade17-s288c-locus
  - ade1-deposit-mapping
  - ade13-locus-products
  - ade16-locus-products
  - ade17-locus-products
  - bas1-reference-location
  - pho2-bas2-identity
  - ade1-aicar-alternatives
  - ade1-aspartate-sites
  - ade1-sugar-conflict
  - isozyme-measurements
  - yeast-reporter-ratios
  - protein-and-transcript-comparisons
  - lyase-assay-substrate
  - ade13-complementation-and-response
  - ade13-genotype-and-activity
  - histidine-source-inference
  - bas1-nuclear-staining-and-promoters
  - pho2-promoter-and-controls
  - ade13-metabolites-and-transcripts
  - ade17-promoter-comparisons
  - metabolite-selection-and-readouts
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - MetaCyc:PWY-6124
  evidence_ids:
  - projection
findings:
- finding_id: bacterial-downstream-evidence-gap
  issue_key: imp-20261211-treponema-downstream-scope
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Yeast downstream evidence leaves the earlier organism-specific gap open
  description: The yeast measurements distinguish SAICAR formation and consumption,
    the two terminal activities and gene regulation. They do not establish downstream
    catalysis in the bacterial example. Pathway membership and balanced equations
    alone cannot resolve that assignment.
  target_ids:
  - MetaCyc:PWY-6124
  field_paths:
  - taxa
  - mechanistic_edges
  evidence_ids:
  - native
  - predecessor
  - source-bindings
  - yeast-scope
  - ade2-annotation
  - ade2-abstract
  - ade1-reference
  - ade1-expression
  - saicar-enzyme
  - saicar-analogues
  - ade13-reference
  - ade13-pools
  - ade13-reverse
  - ade16-reference
  - ade17-reference
  - isozyme-disruption
  - terminal-assays
  - terminal-preparations
  - terminal-localization
  - yeast-scope-and-activity
  - rhea-orientations
  - ade1-sugar-conflict
  - ade13-complementation-and-response
  - lyase-assay-substrate
  - ade13-genotype-and-activity
  - ade13-metabolites-and-transcripts
  - isozyme-measurements
  normalization_reason: A directly verified first enzyme and formally valid pathway
    chemistry do not complete the requested organism-specific causal graph.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261211T231435Z-imp-bacteria-ii-causal-graph
    finding_id: bacterial-downstream-evidence-gap
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T043718Z-imp-entry-evidence-evidence-followup
    finding_id: bacterial-downstream-evidence-gap
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-imp-pure-primary-supplement-evidence-followup
    finding_id: bacterial-downstream-evidence-gap
  - repository: CultureBotAI/PathwayMech
    review_id: 20261218T112621Z-yeast-imp-downstream-activities
    finding_id: bacterial-downstream-evidence-gap
actions:
- action_id: verify-bacterial-downstream-route
  description: Keep the unresolved organism-specific assignment explicit. Require
    matching evidence before changing the original finding. Keep the yeast observations
    separate.
  finding_ids:
  - bacterial-downstream-evidence-gap
  target_ids:
  - MetaCyc:PWY-6124
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Distinguish exact Treponema strain/protein evidence from generic reaction classes
    and eukaryotic native source taxonomy.
  - Inspect primary methods and source identity for any claimed downstream enzyme
    or pathway-level evidence.
  - Reassess native graph, regenerate projections, pass required checks and save a
    successor scientific review.
limitations:
- This is an agent self-review. It carries no independent or human approval.
- The yeast evidence starts at CAIR consumption. The conference abstract on yeast
  Ade2 is a scope check. It does not supply detailed measurements for both domains.
- The indexed SAICAR synthetase abstracts describe distinct preparations. In vitro
  competitive inhibition does not establish regulation in living yeast. The Ade13
  studies measure metabolite pools in cells. They do not directly quantify forward
  cleavage by purified enzyme.
- The mixed folate preparation does not establish the exclusive physiological stereoisomer
  or chain length. Table III and the Results disagree about which purified isozyme
  gave each cyclohydrolase rate.
- S288C identifiers represent gene products. The gene expression, activity, fractionation,
  microscopy and mutant studies used different strains and constructs. No complete
  strain-specific flux or interspecies transfer of evidence is implied.
- The structure titles and sequence alignments do not identify the experimental strains.
  In 2CNQ two partially occupied nucleotide assignments overlap. The SSS component
  in 2CNV specifies an arabinofuranosyl group. Neither the ligand count nor the proximity
  of magnesium determines a reaction coefficient.
- The 1997 lyase methods are preserved as a numbered text excerpt. The reported percentages
  concern adenylosuccinate. The estimates of the isozyme contributions concern transformylase
  activity. The immunoblot calibration estimates an abundance ratio and saturation
  limits the time series.
- The 2005 Genetics paper has conflicting strain labels for Y1976 and Y1164. The paired
  Y1977 and Y1981 comparisons and the ADE17 lane labels are separately identifiable.
  The Pho2 promoter figure in the other 2005 paper names Bas1 once in the legend.
  The anti-HA assay and strain identify Pho2.
- The mutant comparisons do not isolate a single signal. The ADE13 transcript comparison
  involves a mutant allele. In strains lacking ADE17, the retained promoter can be
  assayed but its expression matrix cells are marked nonrelevant. No DNA contact at
  ADE13 or direct activation of the three promoters by metabolite binding is established.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261218T112621Z-yeast-imp-downstream-activities
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The yeast activity measurement used adenylosuccinate. Metabolite measurements and
  complementation support the separate SAICAR assignment. Promoter recovery and gene
  expression have different readouts, especially in strains lacking ADE17.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
