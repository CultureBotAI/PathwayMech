# Scientific successor review of tryptophan degradation

- Review: 20261220T064742Z-yeast-tryptophan-uptake-and-carbon-fate
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-20T06:47:38.145371Z
- Finished UTC: 2026-12-20T06:47:42.800012Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Yeast acquired tryptophan and recovered labeled carbon in tryptophol. The graph distinguishes uptake capacity, compartment assignments and substrate-specific turnover. The three Pdc candidates and six individual NADH reductase assignments remain open.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d43be58d4df23bb77e2734c4fa28136b65197f7e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-214 | data/pathways/tryptophan-degradation.yaml | maintained | tryptophan degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/kgx | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-214 | 8448 passed, 3 skipped, 22 warnings in 8875.89s (2:27:55) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-214 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-214.

Yeast acquired tryptophan and recovered labeled carbon in tryptophol. The graph distinguishes uptake capacity, compartment assignments and substrate-specific turnover. The three Pdc candidates and six individual NADH reductase assignments remain open.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-214.

Tat1 and Tat2 contribute to tryptophan uptake in a background-dependent manner. Extra Tat2, Bap2 or Bap3 raised uptake in M4238. Labeled tryptophol was recovered outside the cell. The substrate comparisons support Aro8, Aro9 and Aro10. The uptake curves, matched vector controls and localization reporters have distinct scopes. Tat2 distribution changed with external tryptophan. The structure of Aro8 resolves an adduct in chain D and gives no uniform PLP count. The model permits mitochondrial access and extracellular release. The feeding results identify the direction of reduction without identifying a carrier or donor.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: gomodel:YeastPathways_PWY3O-214.

Retain the resolved aminotransferase finding. Keep both isozyme findings open. Neither the uptake comparisons, cofactor counts nor bulk labeling isolates an individual alternative decarboxylase or reductase in its native compartment.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-214.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### aminotransferase: Verify exact aromatic aminotransferase substrate pairs

major / resolved / confirmed; issue key: tryptophan-20261212-aminotransferase.

The resolved substrate pairs are tryptophan with 2-oxoglutarate for Aro8 and with phenylpyruvate for Aro9. The assignments combine the enzyme and genetic comparisons. Carrier uptake, reporter localization and Aro8 cofactor binding address separate questions.

Disposition: Keep the pair-specific finding resolved. The model gives a reversible 2-oxoglutarate reaction. The phenylpyruvate evidence for Aro9 comes from the biochemical and genetic results. The link from a specific transported pool to either enzyme remains a prediction.

### pdc-decarboxylase: Individual Pdc substrate assignments remain unresolved for indole-3-pyruvate

major / open / confirmed; issue key: tryptophan-20261212-pdc-decarboxylase.

Recombinant Aro10 used indole-3-pyruvate. The yeast PDC preparation had unspecified isozyme composition. The genetic comparison removed the three Pdc proteins together. The model places all three in a gene rule with Aro10.

Disposition: Keep Pdc1, Pdc5 and Pdc6 open. Neither the variant structures nor the reporter locations assign conversion of indole-3-pyruvate to an individual Pdc protein. The coefficients count modeled magnesium and thiamine diphosphate sites per chain.

### aldehyde-reductase: Identify the yeast reductase and cofactor pair for indole-3-acetaldehyde

major / open / confirmed; issue key: tryptophan-20261212-aldehyde-reductase.

The feeding and tracer studies support formation of tryptophol. They do not assign the six individual NADH reductions. The model permits mitochondrial aldehyde entry and alcohol return for Adh3 and includes Adh4 in a cytosolic gene rule despite its mitochondrial protein annotation.

Disposition: Keep all six individual reductase assignments open. The Adh1 structure has two zinc sites per chain. Purified Adh4 responded to zinc and showed no activation by iron. Neither result identifies the aldehyde substrate in these cells. Extracellular recovery leaves the exit mechanism and any mitochondrial contribution unresolved.

## Recommended Actions And Acceptance Checks

### resolve-aminotransferase

Retain the two matched amino acceptor assignments with their original preparation limits. Keep the undetected intermediate in the isotope study distinct from the product observed in the enzyme assays.

- Identify primary evidence for each exact enzyme and material pair.
- Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
- Verify direction, cofactor, construct and compartmental scope.

### resolve-pdc-decarboxylase

Retain the family-level biochemical evidence on the three substrate edges. Verify each gene-specific enzyme assignment with a preparation of known identity and a direct indolepyruvate assay.

- Identify primary evidence for each exact enzyme and material pair.
- Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
- Verify direction, cofactor, construct and compartmental scope.

### resolve-aldehyde-reductase

Seek published forward measurements of indole-3-acetaldehyde reduction for each named yeast protein with the donor specified. Keep the prior qualitative whole-cell comparison separate.

- Identify primary evidence for each exact enzyme and material pair.
- Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
- Verify direction, cofactor, construct and compartmental scope.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/tryptophan-degradation.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 215 top-level edges and 67 references. Tat1 and Tat2 contribute to tryptophan uptake in a background-dependent manner. Extra Tat2, Bap2 or Bap3 raised uptake in M4238. Labeled tryptophol was recovered outside the cell. The substrate comparisons support Aro8, Aro9 and Aro10. |
| predecessor | reviews/structured/20261219T005553Z-yeast-tryptophan-cofactor-and-zinc-response/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Retain the resolved aminotransferase finding. Keep both isozyme findings open. Neither the uptake comparisons, cofactor counts nor bulk labeling isolates an individual alternative decarboxylase or reductase in its native compartment. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-214; .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-projection-reading.json and .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. The source mappings are unchanged. The primary and auxiliary source files are distinguished by their checksums. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-cohort-1220-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | Tat1 and Tat2 contribute to tryptophan uptake in a background-dependent manner. Extra Tat2, Bap2 or Bap3 raised uptake in M4238. Labeled tryptophol was recovered outside the cell. The substrate comparisons support Aro8, Aro9 and Aro10. |
| tryptophol-trace | PMID:12499363; Dickinson et al. (2003), pp. 8030–8031, wild-type Results and Figs. 4 and 5 on p. 8032. | supports | The culture supernatant of IWD72 supplied labeled tryptophan showed tryptophol C1 and C2 resonances at 61.8 and 27.3 ppm. No indolepyruvate signal appeared. The paper presents the intermediates in a pathway model. |
| tryptophol-genetics | PMID:12499363; Table I on p. 8029, growth comparison on p. 8031, and Fig. 6 and Table III on p. 8033. Compare ethanol rows and both tryptophol columns. | supports | IWD72, YSH5.127.17C and 55.2.1 yielded 7.1, 4.9 and 3.0 µg tryptophol per million cells. ESH380w yielded zero in both columns. Strain 56.9.2 gave 1 µg/mL despite a displayed value of 0.0 per million cells. Growth differed among strains. |
| alcohol-panel | PMID:12499363; Dickinson et al. (2003), Table I, p. 8029, Table IV, p. 8033, and first paragraph on p. 8034. | context_only | The measured product in Table IV is isoamyl alcohol from leucine. Other single amino acid results were grouped in the text. The authors could not recover a haploid defective in all six genes. The table cannot resolve an individual tryptophan reductase or donor. |
| tryptophan-kradolfer | PMID:6763508 https://link.springer.com/content/pdf/10.1007/BF00415010.pdf; Original publisher PDF pp. 242–247, strain and cell-extract preparation, transaminase assays, chromatographic separation, Fig. 3A–D and Table 3 including both acceptor footnotes. Figure 3 and Table 3 pixels read. | supports | Wild-type X2180-series extracts were separated by DEAE chromatography. Constitutive peak I yielded apparent Km values for tryptophan and tyrosine of 6 and 0.3 mM with 0.75 mM 2-oxoglutarate. Induced peak II yielded 0.4 mM for tryptophan with 0.2 mM phenylpyruvate. Fig. 3D shows tyrosine turnover with pyruvate in the second peak after growth on phenylalanine. This peak had no detected 2-oxoglutarate turnover. The enzyme names were biochemical assignments before molecular cloning. |
| tryptophan-urrestarazu | PMID:9491082 https://link.springer.com/content/pdf/10.1007/s004380050643.pdf; Original publisher PDF pp. 231–234, preparation, assay readouts, Tables 1–4, genotype and growth conditions. Tables 2 and 4 pixels read. | supports | Cell-free native extracts were desalted and assayed at 30 °C. Table 2 identifies 3962c-derived aro8 mutants MG3100 and MG3101 separately from isogenic wild-type comparator Σ1278b. Tryptophan/2-oxoglutarate activity was strongly reduced in both mutants, with radioactive indolepyruvate measured. Table 4 associates tyrosine/2-oxoglutarate product formation with ARO8 and induced tryptophan/phenylpyruvate activity with ARO9 in tetrad 30151. |
| tryptophan-iraqui | PMID:9491083 https://link.springer.com/content/pdf/10.1007/s004380050644.pdf; Original publisher PDF pp. 239–243, plasmid construction, cloning/sequence, complementation and Table 2. Table 2 pixels read. | supports | S288C YCp50 genomic-library transformants T451 and T458 complemented 26704c (aro8-2 aro9-1 ura3). After growth on urea plus tryptophan, Trp/phenylpyruvate activity was 158, 1, 11 and 166 nmol/min/mg in Σ1278b, 26704c, T451 and T458, respectively. The genomic-library donor is distinct from the Σ1278b fragments used for the independent sequencing work. There is no tyrosine/pyruvate measurement in the T458 assay. |
| scpdc-indolepyruvate | PMID:12752452 https://doi.org/10.1046/j.1432-1033.2003.03602.x; Schütz et al. original Wiley PDF. Printed pp. 2322 and 2324, enzyme definitions and assays. Printed p. 2327, Fig. 5 data and fitted curve with accompanying Results. Discussion p. 2329. | supports | The yeast PDC comparison measured a sigmoidal substrate response and an S0.5 of 0.7 mM. The reported kcat was 3.81 ± 0.24 per second. Coupling used horse liver alcohol dehydrogenase. Neither the S. cerevisiae enzyme abbreviation nor the sequence comparison establishes the Pdc isozyme composition. |
| rosazza-yeast-aldehyde-feeding | PMID:4580197 https://doi.org/10.1128/am.26.1.98-105.1973; Original journal scans. Printed p. 99, strain identity and methods. Printed p. 101, Table 3 I-Acetald row and footnote. Printed pp. 102–103, methods continuation and yeast comparison. | supports | Duplicate 48-hour fermentations with indole-3-acetaldehyde had tryptophol ++++ and indole-3-acetic acid + in the authors’ shared TLC table for S. cerevisiae NRRL Y-2034 and Z. priorianus SP-WISC 22. The authors attribute the direction to both species and give no individual isozyme or cofactor measurement. |
| pdc5-thdp-extracts | PMID:2185016; Printed pp. 617–620, Table 1b, Fig. 5 and p. 620 Discussion, “Pyruvate decarboxylase structure”. The discussion reports the ThDP comparison as data not shown. | supports | The authors compared the Pdc1 and Pdc5 activities in reciprocal-deletion yeast extracts and reported no detectable difference in apparent affinity for thiamin diphosphate. They did not give numerical ThDP values or determine bound cofactor stoichiometry. |
| aro80-identity | UniProtKB:Q04052; Version 176, results[0], genes, organism, sequence, GeneID and SGD links and comments[0–1]. | supports | Reviewed Q04052 maps to YDR421W in S288C. Its nuclear annotation agrees with microscopy of a separate fusion. |
| aro9-gene | Entrez:856539; Gene-track_geneid and Gene-ref locus, locus tag and SGD database entry. | supports | The transcriptional target ARO9 maps to YHR137W and SGD S000001179. |
| aro10-gene | Entrez:851987; Gene-track_geneid and Gene-ref locus, locus tag and SGD database entry. | supports | The transcriptional target ARO10 maps to YDR380W and SGD S000002788. |
| aro9-reaction | UniProtKB:P38840; Version 182, genes[0], GeneID in cross-reference 16 (zero-based) and comments[1].reaction. | supports | The S288C protein maps to ARO9. Its generic RHEA:17533 assignment does not establish 2-oxoglutarate use in the native inducible fraction. |
| aro10-reaction | UniProtKB:Q06408; Version 195, genes[0], GeneID in cross-reference 15 (zero-based) and comments[3].reaction. | supports | The reference protein maps to ARO10. The RHEA:18017 assignment specifies an aldehyde and carbon dioxide as the products. The recombinant assay provides the substrate test. |
| recombinant-aro10 | PMID:21501384; Purification and activity assay methods and Table 1, indole-3-pyruvate row. | supports | Recombinant ScPPDC-His turned over the aromatic keto acid in the coupled assay. The tagged Aro10 result gives no individual Pdc substrate assignment. The coupling enzyme cannot identify the native reductase. |
| aro80-loss-and-rescue | PMID:10207060; PMC84129, Table 5 and Figs. 5 and 6. Compare 23346c, 30701a, 30312d and the complemented extract. | supports | The ARO9 reporter and both transcript responses depended on ARO80 in the tryptophan comparison. Complementation restored much of the extract activity with tryptophan and phenylpyruvate. Growth on tryptophan as nitrogen source and alcohol formation are separate phenotypes. |
| aro80-tags | PMID:23651256; Lee and Hahn, Figs. 1C–E, 6A–B and 7A–B, Table 1 and methods, pp. 1122, 1128–1129 and 1132. | supports | EGFP–Aro80 remained nuclear. HA chromatin immunoprecipitation covered both promoters. TAP RNA measurements covered both genes, with promoter occupancy tested at ARO9 and a control. Tryptophan induction occurred under different nitrogen conditions. |
| aromatic-regulation | PMID:16618799; PMC1472474, Table 1, Figs. 4A–B and 5C–G, Methods and Results on nitrogen and density. | supports | High ammonium reduced the tryptophol signal. In low ammonium the aro80 mutant retained a weaker signal than wild type. Tryptophol induced both ARO9 and ARO10 in an ARO80-dependent response. The promoter replacement and panel F concern ARO9. |
| carbon-to-alcohol | PMID:16618799; PMC1472474, Figs. 3C and 5A. Strain, thin-layer chromatography and HPLC methods. | supports | The labeled tryptophan experiment identified extracellular tryptophol by comparison with a standard. The double mutant received supplemental tyrosine and phenylalanine. The proline time course used a separate HPLC readout. |
| aro8-direction | UniProtKB:P53090; Version 192, comments[1].reaction, RHEA:17533. | supports | The current individual entry places 2-oxoglutarate on the input side and glutamate on the output side. This checks the direction independently of the historical batch locator. |
| terminal-orientation | RHEA:14873; Release 142 RDF, directional reaction 14875. | supports | The selected reverse equation consumes the aldehyde, NADH and a proton and gives tryptophol and NAD⁺. It does not select a yeast reductase. |
| adh1-identity | Entrez:854068; S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag and Gene-ref_db. Compare the reviewed protein record. | supports | ADH1 at YOL086C is the coding gene linked to SGD S000005446. The reviewed P00330 sequence entry identifies the same gene and protein. The experimental strain backgrounds differ. |
| adh3-identity | Entrez:855107; S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag and Gene-ref_db. Compare the reviewed protein record. | supports | ADH3 at YMR083W is the coding gene linked to SGD S000004688. The reviewed P07246 sequence entry identifies the same gene and protein. The experimental strain backgrounds differ. |
| adh4-identity | Entrez:852636; S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag and Gene-ref_db. Compare the reviewed protein record. | supports | ADH4 at YGL256W is the coding gene linked to SGD S000003225. The reviewed P10127 sequence entry identifies the same gene and protein. The experimental strain backgrounds differ. |
| zap1-identity | UniProtKB:P47043; Entry version 197, results[0], organism, genes[0] and uniProtKBCrossReferences at indices 17 and 20. | supports | Zap1 is the S288C protein at YJL056C, GeneID 853390 and SGD S000003592. The reference identity is independent of the constructs used in the laboratory measurements. |
| pdc1-d28a-sites | DOI:10.2210/pdb2vk1/pdb; 2VK1, _entity_poly, _entity_src_gen, _struct_ref_seq, _atom_site and _struct_conn. | supports | Each D28A Pdc1 chain has a magnesium ion beside thiamine diphosphate. Four further substitutions distinguish the polymer from S288C P06169. |
| pdc1-e477q-sites | DOI:10.2210/pdb2vk8/pdb; 2VK8, _entity_poly, _entity_src_gen, _struct_ref_seq, _atom_site and _struct_conn. | supports | The E477Q model also places magnesium next to thiamine diphosphate in all four chains. Three further differences from P06169 are present. |
| pdc1-preparations | PMID:19246454; Overall Structures, Table 1, variant provenance and coordinate deposit statement. | supports | The two recombinant variants support the cofactor contacts. The authors discuss possible thiazolium ring damage in the E477Q crystal. These structures cannot establish the wild-type response to tryptophan breakdown products. |
| pdc-template | PMID:10651824; pp. 862–863, purification and structure refinement. | supports | For the WS34/70 preparation the authors adjusted a Pdc1 template to the density without the sequence of the source gene. |
| pdc-sample | DOI:10.2210/pdb1qpb/pdb; 1QPB, _entity_src_nat, _struct_ref, _struct_ref_seq_dif and _pdbx_nonpoly_scheme. | supports | The two chains of the brewer’s yeast enzyme are from S. pastorianus. Alignment to P06169 cannot establish the preparation as S288C Pdc1. |
| adh1-zinc-sites | DOI:10.2210/pdb4w6z/pdb; 4W6Z, _entity_src_gen, _struct_ref_seq, _atom_site and _struct_conn, chains A–D. | supports | The YEP13 yeast construct matches residues 2–348 of P00330. Zinc 401 has a trifluoroethanol contact in two chains and a Glu67 contact in the other two. Zinc 402 has four cysteine ligands in each chain. These contacts do not establish aldehyde specificity. |
| adh4-annotation | UniProtKB:P10127; Version 194, comments[3].cofactors[0–1] and note.texts[0]. | supports | Both metal annotations cite the same article. The note limits the iron proposal to a possible alternative under zinc limitation. |
| adh4-metal-comparison | PMID:3282541; Europe PMC MED record, resultList.result[0].abstractText, sentences 1–3 and final sentence. | supports | Zinc activated the purified, overexpressed yeast Adh4 preparation. Ferrous ions did not activate it. The abstract leaves metal occupancy in zinc-limited cells unresolved. |
| adh-zinc-response | PMID:17139254; pp. 5727–5733, Figs. 1–7, strain comparisons and Discussion. | supports | In zinc-limited cells Zap1 supports repression of ADH1 and ADH3 and induction of ADH4. ADH1 promoter changes and the tagged Zap1 chromatin comparison support the ZRR1 mechanism. Disrupting ZAP1 relieved repression of ADH3 RNA while Adh3-HA remained low. The paper proposes iron binding by Adh4 as one possible explanation for induction. |
| trp-aro8-construct | DOI:10.2210/pdb4je5/pdb; 4JE5 PDBx/mmCIF, _atom_site model 1. See also _entity_poly, _struct_ref_seq, _struct_ref_seq_dif and _entity_src_gen. | supports | The four deposited polymer sequences have a GHM extension preceding an exact match to residues 1–500 of P53090. The deposit specifies taxon 559292. The publication identifies the DNA as yeast genomic DNA without naming a donor strain. |
| trp-aro8-state | DOI:10.2210/pdb4je5/pdb; 4JE5 PDBx/mmCIF, _atom_site model 1. Author identifiers A PLP601, B and C PMP1000, D LLP305, and C Tyr105. | supports | Chain D models the Lys305 adduct LLP. Its OP1 is 2.57 Å from Tyr105 OH of chain C. Chains B and C model pyridoxamine phosphate. Chain A models PLP, with the chemical form left uncertain in the paper. |
| trp-aro8-density | PMID:23893908; Cofactor binding, Fig. 2A–B, and Cloning, overexpression and purification. | supports | The authors see the linkage to Lys305 clearly only in subunit D. They favor PMP in B and C, and leave the chemical form in A unresolved. Crystal packing could account for the asymmetry. The structural preparation had its N-terminal histidine tag removed. |
| trp-pdc1-d28a | DOI:10.2210/pdb2vk1/pdb; 2VK1 PDBx/mmCIF, _atom_site model 1. MG 601 in author chains A–D, label_asym_id F, J, N and R. / 2VK1 PDBx/mmCIF, _atom_site model 1. TPP 600 in author chains A–D, label_asym_id E, I, M and Q. | supports | The D28A model contains one MG per Pdc1 chain. Each of the four metal atoms has modeled occupancy 1.00. Each chain has one 26-atom TPP model. All 104 TPP atom records have occupancy 1.00. |
| trp-pdc1-e477q | DOI:10.2210/pdb2vk8/pdb; 2VK8 PDBx/mmCIF, _atom_site model 1. MG 1565 in author chains A–D, label_asym_id F, I, L and O. / 2VK8 PDBx/mmCIF, _atom_site model 1. TPP 1564, label_asym_id E, H, K and N. C2 atom IDs 17303, 17336, 17369 and 17402. | supports | The E477Q model contains one MG per Pdc1 chain. Each of the four metal atoms has modeled occupancy 1.00. One 26-atom TPP is modeled per chain. Occupancy of C2 is 0.06, 0.05, 0.03 and 0.09 in chains A–D, respectively. The other TPP atoms have occupancy 1.00. This local difference cannot be read as loss of the entire cofactor. |
| trp-adh1-metal | DOI:10.2210/pdb4w6z/pdb; 4W6Z PDBx/mmCIF, _atom_site model 1. ZN 401 and ZN 402 in author chains A–D, label_asym_id E/F, I/J, L/M and P/Q. | supports | There are eight zinc atoms at modeled occupancy 1.00 across four Adh1 chains. The coefficient counts two sites per chain. |
| trp-adh4-metals | UniProtKB:P10127; #/comments/3/cofactors/0/cofactorCrossReference, #/comments/3/cofactors/0/evidences/0, #/comments/3/note/texts/0 / #/comments/3/cofactors/1/cofactorCrossReference, #/comments/3/cofactors/1/evidences/0, #/comments/3/note/texts/0 | supports | The Zn²⁺ item names CHEBI:29105 and cites the purified Adh4 study, PMID 3282541. The note distinguishes zinc from a possible iron alternative. The Fe²⁺ item points to CHEBI:29033 and cites PMID 3282541 with ECO:0000269. The note proposes iron binding under zinc limitation. The evidence code alone does not establish that binding occurred. |
| trp-adh4-location | UniProtKB:P10127; /comments/7/subcellularLocations | supports | P10127 has location annotation SL-0173. |
| trp-adh3-location | PMID:24150937; Sheet1, A518 and B518, then F, K, P, U, V and AA on row 518. Headers in row 1. | supports | YMR083W corresponds to ADH3. The calls for control, DTT, peroxide, starvation, Pup2-DAmP and MA3 are mitochondria, mitochondria, mitochondria, mitochondria, mitochondria and mitochondria, respectively. |
| trp-pdc6-reporter | PMID:24150937; Sheet1, A1041 and B1041, then F, K, P, U, V and AA on row 1041. Headers in row 1. | supports | YGR087C corresponds to PDC6. The calls for control, DTT, peroxide, starvation, Pup2-DAmP and MA3 are nucleus, nucleus, nucleus, nucleus, nucleus and nucleus, respectively. |
| trp-pdc1-reporter | PMID:24150937; Sheet1, A207 and B207, then F, K, P, U, V and AA on row 207. Headers in row 1. | supports | YLR044C corresponds to PDC1. The calls for control, DTT, peroxide, starvation, Pup2-DAmP and MA3 are cytosol, cytosol, nucleus, cytosol, cytosol and cytosol, respectively. |
| trp-aro10-reporter | PMID:24150937; Sheet1, A614 and B614, then F, K, P, U, V and AA on row 614. Headers in row 1. | supports | YDR380W corresponds to ARO10. The calls for control, DTT, peroxide, starvation, Pup2-DAmP and MA3 are cytosol, cytosol, cytosol, cytosol, cytosol and cytosol, respectively. |
| trp-aro8-reporter | PMID:24150937; Sheet1, A403 and B403, then F, K, P, U, V and AA on row 403. Headers in row 1. | supports | YGL202W corresponds to ARO8. The calls for control, DTT, peroxide, starvation, Pup2-DAmP and MA3 are cytosol, cytosol, cytosol, nucleus, cytosol and cytosol, respectively. |
| trp-aro9-reporter | PMID:24150937; Sheet1, A637 and B637, then F, K, P, U, V and AA on row 637. Headers in row 1. | supports | YHR137W corresponds to ARO9. The calls for control, DTT, peroxide, starvation, Pup2-DAmP and MA3 are cytosol, cytosol, cytosol, cytosol, cytosol and cytosol, respectively. |
| trp-atlas-construct | DOI:10.1093/nar/gkt933; Advance access p. 1, Introduction, GFP library paragraph. | supports | The atlas used the yeast GFP collection with proteins tagged at their C termini and expressed under their natural promoters. |
| trp-atlas-score | DOI:10.1083/jcb.201301120; pp. 839 and 847–848, GFP library, Image analysis and Detection of autofluorescence. | supports | GFP was integrated at the chromosomal locus. Locations were assigned manually. The detection threshold was the untagged mean plus 2.58 standard deviations for the condition, with exceptions for recognizable signals other than cytosol or ambiguous calls. |
| trp-aro9-pair | PMID:6763508; Kradolfer et al. 1982, pp. 243, 245–247. Materials and methods, Enzyme assays; Results, Characterization of a constitutive and an inducible aromatic amino transferase activity; Fig. 3 and Table 3 (including footnotes). | supports | Fig. 3B resolves an inducible DEAE peak II with tryptophan/phenylpyruvate. Table 3 gives an apparent tryptophan Km of 0.4 mM with 0.2 mM phenylpyruvate. The induced peak showed no detected tryptophan/2-oxoglutarate activity. |
| trp-aro8-pair | PMID:9491082; Urrestarazu et al. 1998, pp. 231–234. Materials and methods, Enzyme assays; Tables 1–4, with donor, acceptor, growth medium and genotype columns. | supports | Table 2, rows 4 and 6 report Trp/2-oxoglutarate activities in Σ1278b, MG3100 (aro8-1) and MG3101 (aro8-2) of 11, &lt;0.5 and 1 on urea and 14, &lt;0.5 and 1 on urea plus Trp, in nmol/min/mg. The assay measured radioactive indolepyruvate. |
| trp-model-transamination | BiGG:iMM904; #/reactions/1489, #/genes/552, #/genes/553, #/metabolites/1132, #/metabolites/232, #/metabolites/675, #/metabolites/624 | supports | The reversible TRPTA equation uses tryptophan and 2-oxoglutarate to form indolepyruvate and glutamate in cytosol. Its ARO8 or ARO9 rule does not distinguish acceptors. Phenylpyruvate is absent from this equation. |
| trp-model-keto-acid | BiGG:iMM904; #/reactions/907, #/metabolites/675, #/metabolites/657, #/metabolites/623, #/metabolites/387 | supports | The forward INDPYRD equation takes one cytosolic indolepyruvate and a proton to one indole-3-acetaldehyde and one CO₂. The model allows the reverse as well. The bounds are independent of measurements of yeast turnover. |
| trp-model-substrate | BiGG:iMM904; #/metabolites/1132, #/metabolites/1137, #/compartments/c, #/compartments/e | supports | The extracellular and cytosolic trp__L entries specify L-tryptophan, formula C11H12N2O2, charge zero, with CHEBI:57912 among their cross-references. |
| trp-model-proton | BiGG:iMM904; #/metabolites/657, #/metabolites/660, #/metabolites/668 | supports | h_c, h_e and h_m each have formula H, charge +1 and a CHEBI:15378 cross-reference. The compartment codes distinguish cytosol, extracellular space and mitochondria. |
| trp-decarboxylase | DOI:10.1046/j.1432-1033.2003.03602.x; Schütz et al., p. 2324, Enzyme assays. Printed p. 2327, yeast ScPDC Results and Fig. 5, substrate series and fitted curve. | supports | The S. cerevisiae PDC preparation turned over indolepyruvate with sigmoidal kinetics (S0.5 0.7 mM, kcat 3.81 ± 0.24 per second). Horse liver alcohol dehydrogenase coupled the assay to NADH oxidation. The assayed yeast Pdc isozyme composition was unspecified. |
| trp-aro10-activity | PMID:21501384; Printed p1845 Table1, Trp row; pp1844 and1850 construct/assay methods | supports | Table1 records turnover of indole-3-pyruvate (Km 0.03 mM, kcat 5.4 s^-1) by purified ScPPDC-His. |
| trp-pdc-comparison | PMID:12499363; Table I, p. 8029, strain genotypes. Fig. 6 and Table III, p. 8033, ethanol rows and both tryptophol columns. See the growth comparison on p. 8031. | supports | On ethanol, GC-MS gave 7.1 µg tryptophol per million cells for IWD72, 4.9 for YSH5.127.17C (pdc1 pdc5 pdc6) and 3.0 for 55.2.1 (ydr380w). ESH380w (all four disruptions) gave zero in both columns. The strains differed in growth and background. This comparison cannot isolate a single Pdc isozyme. With all three PDC genes disrupted, JRD815–1.2 (also ydl080c) yielded 289 µg/mL tryptophol. Strain 56.9.2 (also ydl080c and ydr380w) yielded 1 µg/mL even though its normalized result is printed as 0.0 µg per million cells. |
| trp-tracer | PMID:16618799; Chen and Fink, Table 1, Fig. 3C, TrpOH lanes, and methods on strains and thin-layer chromatography. / Chen and Fink, Fig. 5A, squares, caption and Results on cell density. | supports | After separate exposure to L-[3-¹⁴C]tryptophan, wild-type Σ1278b-derived cells yielded a radioactive spot matching the tryptophol standard in conditioned medium. The aro8 aro9 sample gave a much weaker signal. The mutant received extra tyrosine and phenylalanine. In a separate HPLC time course with proline as the sole nitrogen source, extracellular tryptophol accumulated as the yeast culture grew and reached its highest level in stationary phase. |
| trp-aldehyde-assay | PMID:4580197; Printed p. 99, Cultures and general growth procedures; p. 101, Table 3, I-Acetald row and footnote; pp. 102–103, Results and Discussion of precursor feeding. | supports | Rosazza et al. fed indole-3-acetaldehyde to S. cerevisiae NRRL Y-2034 and Z. priorianus SP-WISC 22. The joint qualitative table scores tryptophol ++++ and indole-3-acetic acid + after 48 h. Duplicate cultures received 0.5 mg substrate per mL and samples were examined by thin-layer chromatography. The study did not identify the reductase or measure its cofactor. |
| trp-tat1-gene | Entrez:852361; Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version. | supports | NCBI Gene assigns TAT1 (YBR069C, SGD S000000273) to S. cerevisiae S288C, taxon 559292. It lists transcript NM_001178417.1 and protein NP_009625.1. Its Swiss-Prot cross-reference is P38085. |
| trp-tat1-protein | UniProtKB:P38085; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/24, #/uniProtKBCrossReferences/6 | supports | The S288C TAT1 entry links YBR069C to GeneID 852361, SGD S000000273 and RefSeq NP_009625.1 on NM_001178417.1. The reviewed protein has 619 residues. |
| trp-tat2-gene | Entrez:854139; Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version. | supports | NCBI Gene assigns TAT2 (YOL020W, SGD S000005380) to S. cerevisiae S288C, taxon 559292. It lists transcript NM_001183274.1 and protein NP_014622.1. Its Swiss-Prot cross-reference is P38967. |
| trp-tat2-protein | UniProtKB:P38967; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/24, #/uniProtKBCrossReferences/27, #/uniProtKBCrossReferences/8 | supports | The S288C TAT2 entry links YOL020W to GeneID 854139, SGD S000005380 and RefSeq NP_014622.1 on NM_001183274.1. The reviewed protein has 592 residues. |
| trp-tat1-membrane | UniProtKB:P38085; #/comments/1/subcellularLocations/0, #/uniProtKBCrossReferences/39 / #/comments/0/texts/0, #/uniProtKBCrossReferences/41, #/uniProtKBCrossReferences/46 | supports | The location comment identifies a multipass membrane protein. The specific plasma membrane assignment for Tat1 comes from the SGD cross-reference to GO:0005886 with direct assay evidence. The reviewed entry assigns high affinity for tyrosine and low affinity for tryptophan. SGD lists genetic interaction evidence for low-affinity tryptophan transport and mutant phenotype evidence for tyrosine transport. |
| trp-tat2-membrane | UniProtKB:P38967; #/comments/1/subcellularLocations/0, #/uniProtKBCrossReferences/42 / #/comments/0/texts/0, #/uniProtKBCrossReferences/45, #/uniProtKBCrossReferences/47 | supports | The location comment identifies a multipass membrane protein. The specific plasma membrane assignment for Tat2 comes from the SGD cross-reference to GO:0005886 with direct assay evidence. The reviewed entry assigns high-affinity tryptophan transport and also names tyrosine. The direct assay annotation covers aromatic amino acids as a class. The high-affinity tryptophan activity term uses mutant phenotype evidence. |
| trp-tat1-reporter | PMID:24150937; Sheet1, A644 and B644, then F, K, P, U, V and AA on row 644. Headers in row 1. | supports | YBR069C corresponds to TAT1. The calls for control, DTT, peroxide, starvation, Pup2-DAmP and MA3 are cell periphery, cell periphery, cell periphery, cytosol, cell periphery and cell periphery, respectively. |
| trp-tat2-reporter | PMID:24150937; Sheet1, A1062 and B1062, then F, K, P, U, V and AA on row 1062. Headers in row 1. | supports | YOL020W corresponds to TAT2. The calls for control, DTT, peroxide, starvation, Pup2-DAmP and MA3 are cell periphery, cell periphery, punctate, cell periphery, cell periphery and cell periphery, respectively. |
| trp-tat-construct | PMID:14560004; PMC207609, sec6, Plasmid construction, and Table 2 (t2), p3HA-TAT1c and p3HA-TAT2c. | supports | The methods describe N-terminal triple-HA fusions expressed from their respective promoters in YCplac33. Table 2 lists the TAT2 promoter for p3HA-TAT1c and the TAT1 promoter for p3HA-TAT2c. The discrepancy prevents a firm promoter assignment. |
| trp-tat-markers | PMID:14560004; PMC207609, sec22, Subcellular localization, and Fig. 6A legend. | supports | The authors compared 11 sucrose gradient fractions from wild-type cells bearing either tagged construct. They identify Pma1 as a plasma membrane marker, Pep12 as endosomal, Vps10 as Golgi and ALP as vacuolar. |
| trp-tat-location | PMID:14560004; PMC207609, sec22, paragraph interpreting Fig. 6A. | supports | The authors place most tagged Tat1 at the plasma membrane and most tagged Tat2 on internal membranes, with a smaller Tat2 pool at the plasma membrane. |
| trp-tat1-blot | DOI:10.1128/mcb.23.21.7566-7584.2003; PMC207609, f6, panel A, Tat1 and Pma1 rows. Panel B, wild-type P13 and P100. | supports | The strong Tat1 bands are at the dense end of the gradient near Pma1. The wild-type Tat1 and Pma1 bands in panel B are both stronger in P13 than in P100. |
| trp-tat2-blot | DOI:10.1128/mcb.23.21.7566-7584.2003; PMC207609, f6, panel A, Tat2, Pep12, Vps10, ALP and Pma1 rows. Panel B, wild-type pair. | supports | The Tat2 signal spans several lighter fractions with Pep12 and partly overlaps Vps10 and ALP. It is weak at the dense Pma1 end. Both wild-type fractions show Tat2 in panel B. |
| trp-tat2-fusion | PMID:12810702; PMC2172991, tbl1, KUY121 row, sec3, paragraph 2 and Fig. 2 caption. | supports | KUY121 is a tat2 deletion derivative of YPH500. C-terminal triple-HA and GFP fusions expressed from the TAT2 promoter on a single-copy plasmid each supported growth at low tryptophan. The localization comparison in Fig. 3 used the HA fusion. |
| trp-tat2-periphery | PMID:12810702; PMC2172991, sec3, concluding paragraphs and Fig. 3D caption. | supports | The KUY121 transformant showed peripheral staining after two hours at low tryptophan following a shift from high tryptophan. The authors interpret this pattern as plasma membrane targeting. |
| trp-tat2-endosome | PMID:12810702; PMC2172991, sec3, paragraph 3 and Fig. 3B caption. | supports | At high external tryptophan, tagged Tat2 colocalized with the late endosome marker Pep12 in puncta near vacuoles. The authors identify this site as the prevacuolar compartment. They did not see plasma membrane staining in this condition. |
| trp-tat-disruptions | PMID:7523855; PMC359189, p. 6598, Table 1, and p. 6603, Fig. 6 legend. | supports | MH338-2a is the TAT1 TAT2 reference. The comparison includes AS1-3c with tat1::URA3, AS2-1c with tat2::URA3 and AS11-1a with both disruptions. These are whole-cell comparisons in the MH338-2a background. |
| trp-tat-uptake | PMID:7523855; PMC359189, p. 6598, Amino acid import studies, and p. 6603, Fig. 6. | supports | Uptake was measured in log-phase cells grown in YPD. Tritiated L-tryptophan, L-tyrosine and L-histidine were assayed separately. The plots show representative time courses normalized to optical density. They do not measure proton movement. |
| trp-tat-substrate | PMID:7523855; PMC359189, pp. 6602–6603, Results on tryptophan import and Fig. 6, left and right panels. | supports | Disrupting TAT2 sharply reduced tryptophan uptake. Loss of TAT1 caused a smaller decrease. The double disruption brought uptake near baseline. Histidine uptake persisted. The authors describe Tat1 as a second system with lower affinity or capacity. |
| trp-tat-gene-list | PMID:10654085; pp. 318 and 320, Strains and media, plasmid provenance, Table 1 (cluster I) and TAT1 sequence comparison. PDF pages 2 and 4. | supports | The study maps TAT1 to YBR069C, TAT2 to YOL020W, BAP2 to YBR068C, BAP3 to YDR046C and AGP1 to YCL025C. The donor M4054 is described as isogenic to S288C and is the parent of M4238. The TAT1 sequence agreed with the 1994 report. Page 318 prints the same plasmid numbers for TAT1 and TAT2, so those numbers cannot distinguish the two constructs. |
| trp-tat-ratios | PMID:10654085; p. 321, Table 2, TAT1 and TAT2 rows, Trp and Tyr. Compare Results on p. 320 and the discussion across pp. 324–325. PDF pages 4, 5, 8 and 9. | supports | The TAT2 ratios of 14 for tryptophan and 15 for tyrosine are both bold, indicating significant increases. The TAT1 row shows BO for tryptophan and an unmarked 1.3 for tyrosine. The authors discuss sensitivity as a possible explanation for the tyrosine result. |
| trp-expression-assay | PMID:10654085; pp. 318–321, strain description, Amino-acid uptake, Results and Table 2, host description and notes a–c. PDF pages 2–5. | supports | The aromatic uptake comparisons used separate multicopy constructs with a constitutive TPI1 promoter in M4238 (ssy1 gap1). The control was the same host with empty vector. Proline supplied nitrogen. The authors measured accumulation of labeled amino acids in whole cells. This assay does not measure proton flux. |
| trp-expression-control | PMID:10654085; p. 321, Table 2, Trp and Tyr columns, absolute and relative reference rows, bold type and notes b and c. PDF page 5. | supports | The reference rates were 0.48 for tryptophan and 0.92 for tyrosine in nmol per minute per mg dry weight. Each relevant test entry averages two measurements from independent clones. The authors report up to 50% variation below one in the absolute units. BO denotes a value below one and cannot establish zero uptake. |
| trp-permease-ratios | PMID:10654085; p. 321, Table 2, BAP2, BAP3 and AGP1 rows, Trp and Tyr columns. Compare p. 317, abstract, and pp. 324–325, Aromatic amino acids. PDF pages 1, 5, 8 and 9. | supports | Significant uptake ratios for tryptophan and tyrosine were 7.2 and 18 for BAP2 and 13 and 23 for BAP3. AGP1 gave 2.1 for tyrosine but BO for tryptophan. One sentence in the discussion groups Agp1 with carriers of all three aromatic substrates. The table and abstract do not establish increased tryptophan uptake by Agp1. The authors distinguish capacity from use in a competing mixture. |
| trp-permease-abstract | DOI:10.1007/s002940050506; #/resultList/result/0/abstractText | supports | The abstract identifies Bap2, Bap3 and Tat2 as carriers for both tyrosine and tryptophan. The list for Agp1 includes tyrosine. The authors studied overexpression of 15 different permease genes. |
| trp-surface-equation | BiGG:TRPt2r; #/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction | supports | TRPt2r balances one extracellular L-tryptophan and one extracellular proton against one of each in the cytosol. Its model list includes iMM904 for S288C. |
| trp-surface-alias | BiGG:TRPt2r; #/bigg_id, #/old_identifiers, #/metabolites | supports | TRPt2 and TRPt6 are historical identifiers of TRPt2r. The current reaction has extracellular and cytosolic pools. The aliases do not identify independent modes of uptake. |
| trp-model-surface | BiGG:iMM904; #/reactions/1493, #/genes/29, #/genes/366, #/genes/369, #/genes/24, #/genes/28 | supports | TRPt2r allows uptake of one L-tryptophan together with one proton into cytosol, or the reverse. Its alternatives are TAT1, GAP1, TAT2, BAP2 and BAP3. The gene rule does not rank their contributions. |
| trp-bap2-gene | Entrez:852360; Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version. | supports | NCBI Gene assigns BAP2 (YBR068C, SGD S000000272) to S. cerevisiae S288C, taxon 559292. It lists transcript NM_001178416.4 and protein NP_009624.4. Its Swiss-Prot cross-reference is P38084. |
| trp-bap2-protein | UniProtKB:P38084; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/18, #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/3 | supports | The S288C BAP2 entry links YBR068C to GeneID 852360, SGD S000000272 and RefSeq NP_009624.4 on NM_001178416.4. The reviewed protein has 609 residues. |
| trp-bap2-activity | UniProtKB:P38084; #/comments/2/subcellularLocations/0, #/uniProtKBCrossReferences/35 / #/comments/0/texts/0, #/uniProtKBCrossReferences/36 | supports | UniProtKB places Bap2 in the cell membrane with a multipass topology. The plasma membrane term GO:0005886 carries SGD direct assay evidence. The Bap2 function comment includes tyrosine and tryptophan in addition to the branched-chain substrates. The transmembrane activity term is less specific. |
| trp-bap2-reporter | PMID:24150937; Sheet1, row 5144, columns A, B, F, K, P, U, V and AA. Compare header row 1. | supports | YBR068C identifies BAP2. The control, DTT, peroxide, starvation, Pup2-DAmP and MA3 calls are below threshold, cytosol, cytosol, cytosol, below threshold and below threshold, respectively. |
| trp-bap3-gene | Entrez:851616; Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version. | supports | NCBI Gene assigns BAP3 (YDR046C, SGD S000002453) to S. cerevisiae S288C, taxon 559292. It lists transcript NM_001180354.3 and protein NP_010331.3. Its Swiss-Prot cross-reference is P41815. |
| trp-bap3-protein | UniProtKB:P41815; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/18, #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/4 | supports | The S288C BAP3 entry links YDR046C to GeneID 851616, SGD S000002453 and RefSeq NP_010331.3 on NM_001180354.3. The reviewed protein has 604 residues. |
| trp-bap3-activity | UniProtKB:P41815; #/comments/1/subcellularLocations/0, #/uniProtKBCrossReferences/33, #/uniProtKBCrossReferences/34, #/uniProtKBCrossReferences/35 / #/comments/0/texts/0, #/uniProtKBCrossReferences/36 | supports | The reviewed comment identifies a multipass membrane protein. The high-throughput annotations include endoplasmic reticulum and mitochondrion. None of these entries localizes uptake of an aromatic amino acid. The Bap3 substrate list includes both tyrosine and tryptophan. The SGD direct assay term denotes amino acid transport in general. |
| trp-bap3-reporter | PMID:24150937; Sheet1, row 680, columns A, B, F, K, P, U, V and AA. Compare header row 1. | supports | YDR046C identifies BAP3. The control, DTT, peroxide, starvation, Pup2-DAmP and MA3 calls are vacuole membrane, vacuole membrane, punctate, vacuole, vacuole membrane and vacuole membrane, respectively. |
| trp-model-release | BiGG:iMM904; #/reactions/905, #/metabolites/669, #/metabolites/671 | supports | IND3ETHt allows one tryptophol to move from cytosol to extracellular space or in reverse. The gene rule is empty. The bounds alone cannot establish how extracellular tryptophol accumulated. |
| trp-model-cytosol | BiGG:iMM904; #/reactions/116, #/metabolites/623, #/metabolites/669, #/metabolites/657, #/metabolites/847, #/metabolites/860 | supports | ALCD26xi uses one cytosolic indole-3-acetaldehyde, one NADH and one proton to form one tryptophol and one NAD⁺. The lower bound is zero. The signed terms specify alcohol formation despite the aldehyde dehydrogenase label. |
| trp-model-matrix | BiGG:iMM904; #/reactions/117, #/genes/25, #/metabolites/629, #/metabolites/673, #/metabolites/668, #/metabolites/848, #/metabolites/862 | supports | ALCD26xim assigns YMR083W (ADH3) to mitochondrial reduction of indole-3-acetaldehyde with NADH and a proton to tryptophol and NAD⁺. All coefficients are one. The lower bound is zero. |
| trp-model-aldehyde | BiGG:iMM904; #/reactions/988, #/metabolites/623, #/metabolites/629 | supports | ID3ACALDtm allows transfer of one indole-3-acetaldehyde between cytosol and mitochondria. Its label proposes diffusion. The rule has no gene and gives no permeability measurement. |
| trp-model-alcohol | BiGG:iMM904; #/reactions/906, #/metabolites/669, #/metabolites/673 | supports | IND3ETHtm is written from cytosol to mitochondria with unit coefficients. Its negative lower bound permits return of mitochondrial tryptophol to cytosol. The gene rule is empty. |
| trp-model-adh4 | BiGG:iMM904; #/reactions/116, #/genes/17, #/genes/8, #/genes/13, #/genes/18, #/genes/3 | supports | The cytosolic ALCD26xi rule gives ADH4, SFA1, ADH2, ADH5 and ADH1 as alternatives. Including ADH4 in this rule does not demonstrate a cytosolic Adh4 pool. |
| trp-model-pdc | BiGG:iMM904; #/reactions/907, #/genes/88, #/genes/84, #/genes/79, #/genes/92 | supports | INDPYRD gives PDC5, PDC1, PDC6 and ARO10 as alternative genes. A single gene rule cannot identify the active isozyme in an untyped yeast preparation. |
| trp-model-indoles | BiGG:iMM904; #/metabolites/623, #/metabolites/629, #/metabolites/669, #/metabolites/673, #/metabolites/671 | supports | The cytosolic and mitochondrial id3acald entries have formula C10H9NO and list CHEBI:18086. The ind3eth entries in these compartments and outside the cell have formula C10H11NO and list CHEBI:17890. All five charges are zero. |
| trp-indole-carbon | PMID:12499363; Dickinson et al. (2003), pp. 8030–8031, Tryptophan Catabolism in a Wild-type Strain. Fig. 4, p. 8032, substrate and T1/T2 assignments. Fig. 5 shows the proposed intermediates. | supports | The labeled tryptophol resonances in IWD72 supernatant were assigned to C1 at 61.8 ppm and C2 at 27.3 ppm. They identify the alcohol derived from tryptophan. The spectrum does not identify the reductase, the electron donor or the compartment. |
| trp-aldehyde-transfer | BiGG:ID3ACALDtm; #/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction | supports | ID3ACALDtm has one cytosolic indole-3-acetaldehyde as reactant and one mitochondrial molecule as product. The model list includes iMM904 for S288C. |
| trp-alcohol-transfer | BiGG:IND3ETHtm; #/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction | supports | IND3ETHtm has one cytosolic tryptophol on the left and one mitochondrial molecule on the right. Return to the cytosol uses the reverse direction. |
| trp-alcohol-release | BiGG:IND3ETHt; #/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction | supports | IND3ETHt places one tryptophol in cytosol on the left and one outside the cell on the right. The signed terms and compartment codes distinguish this reaction from IND3ETHtm. |
| trp-tat-medium | PMID:14560004; PMC207609, Table 1 (t1), sec10, sec25 and Table 5 footnote. | supports | YPH499 derivatives FAC37 and FAB306 lack TAT1 and TAT2, respectively. The uptake test used labeled L-tryptophan. The Table 5 comparison used SD medium without tyrosine or phenylalanine. Each mutant retained the other permease. |
| trp-tat-rates | PMID:14560004; PMC207609, Table 5 (t5), 0.1 MPa column and footnote. | supports | Mean uptake in pmol per 10⁷ cells per minute was 3.75 ± 0.69 in the wild type, 2.40 ± 0.56 without Tat1 and 3.76 ± 0.62 without Tat2. Values are means ± SD across 6, 5 and 11 experiments, respectively. The single-mutant rates are not additive contributions. |
| trp-pdc1-crystal-source | PMID:19246454; Results, Overall Structures, Table 1, acknowledgments and coordinate deposit statement. | supports | The D28A and E477Q Pdc1 models each have one thiamine diphosphate and one Mg²⁺ per modeled subunit. The authors discuss possible damage to the E477Q thiazolium ring. The crystal models do not measure cofactor occupancy in wild-type cells. |
| trp-adh4-metal-assay | PMID:3282541; resultList.result[0].abstractText, first two sentences and final sentence. | supports | The authors purified Adh4 after multicopy ADH4 expression in S. cerevisiae. Zinc activated the enzyme. Ferrous ions did not activate it in that experiment. |
| trp-model-version | https://bigg.ucsd.edu/api/v2/database_version; BiGG Models version response, bigg_models_version, api_version and last_updated. | supports | The database reports version 1.6.0, API v2, last updated 2019-10-31. The signed metabolite entries in four universal reactions agree with iMM904 for S288C. The individual model bounds determine which directions are available. |

## Limits And Additional Notes

- The amino acceptors were added to assay mixtures. Intracellular flux, isozyme dominance and compartmental metabolite transport remain unresolved.
- The 1982 X2180-series fractions were partially purified. The identity of each historical assayed polypeptide at sequence resolution remains unverified. Whole-cell complementation and PLP structural evidence retain distinct scopes.
- The PDC, ADH and compartmental findings retain the primary-source and preparation limits documented in the predecessor.
- The original paper identifies the substrate response of a yeast PDC preparation and leaves its strain and isozyme composition unspecified. The coupled assay measures NADH consumption and does not establish yeast reductase identity, direct CO2 measurements or in vivo flux.
- Table 3 jointly scores cultures of two named yeast strains. It gives no strain-separated numerical yield, reductase identity, donor measurement or flux partition. Indolepyruvate alone generated acid in the medium control. The input for the terminal reaction comes from the separate indoleacetaldehyde feeding row.
- The endpoint spectrum does not give a turnover rate, amino acceptor or electron donor. No indolepyruvate signal was detected under these conditions. The five-gene strain gave a small volumetric value despite the rounded normalized entry.
- The S288C database entries identify the reference genes and proteins. The transcription, localization and tracer studies used different strains and constructs. The assays reviewed here do not establish direct ligand binding to Aro80.
- Whole-cell labeling and extract assays answer different questions. The extracellular alcohol signal cannot distinguish the competing amino acceptors or assign a reductase.
- The upstream zinc response and the metal assignments do not allocate aldehyde reduction among the enzymes. In the zap1 mutant, recovery of ADH3 RNA during zinc limitation did not restore the Adh3-HA signal to its zinc-replete level.
- The recombinant Pdc1 and Adh1 structures establish modeled contacts. They do not measure wild-type intracellular occupancy, kinetic rates for the pathway intermediates or transport between compartments.
- The MH338-2a disruptions and the M4238 expression panel concern different backgrounds. The latter measures capacity relative to a vector control. The original Springer PDF identifies M4054 as the donor and parent of M4238. It repeats a pair of plasmid numbers for TAT1 and TAT2. The gene rows and ORFs distinguish these assignments. The PDF and MED abstract describe a single study.
- Table 2 shows a significant AGP1 increase for tyrosine and a below-threshold entry for tryptophan. The abstract and table do not substantiate the broader claim for Agp1 in the aromatic amino acid discussion. The Bap2 results show capacity under this comparison. Competition and medium composition limit extrapolation.
- The gradient study gives inconsistent promoter assignments for the N-terminal fusions. Its original blot and article count as one study. The C-terminal Tat2 fusion in the shift experiment and the atlas GFP reporters are distinct. Localization of Bap3 at the vacuole does not identify a vacuolar uptake mechanism.
- The model specifies proton coefficients. The amino acid uptake measurements do not establish these ratios or pair a particular carrier with an aminotransferase. An annotation of a protein compartment cannot establish the location of turnover.
- The YPH499 deletion comparison in SD medium shows little effect of TAT2 loss, unlike the MH338-2a curves. Medium, strain background and the presence of another transporter limit extrapolation. The measured rates are not additive carrier contributions.
- The reconstruction supplies the three transfers of aldehyde or alcohol. It does not demonstrate movement across a mitochondrial membrane or identify a tryptophol exporter. The proposed return uses the reverse of the displayed reversible equation.
- The deletion comparisons differ by genetic background and medium. External tryptophan affected the localization of tagged Tat2. Extracellular tryptophol does not establish mitochondrial transfer or identify the three candidate Pdc or six reductase activities.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T064742Z-yeast-tryptophan-uptake-and-carbon-fate
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of tryptophan degradation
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
summary: Yeast acquired tryptophan and recovered labeled carbon in tryptophol. The
  graph distinguishes uptake capacity, compartment assignments and substrate-specific
  turnover. The three Pdc candidates and six individual NADH reductase assignments
  remain open.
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
  - path: data/pathways/tryptophan-degradation.yaml
    sha256: f339eef3fa606331e0a8ea7440ba2b5dcedb9ee63a239f2757e350a6fc6b01ff
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-cohort-1220-application.json
    sha256: 8dd572bc34606a744d042302d941f459822e375b3062a409fd2669ac90398245
    role: context
  - path: reviews/structured/20261219T005553Z-yeast-tryptophan-cofactor-and-zinc-response/review.yaml
    sha256: 1959c6d14e27f176a08a0c070ad35645def207847a764862336b25197211c4f5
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
- target_id: gomodel:YeastPathways_PWY3O-214
  path: data/pathways/tryptophan-degradation.yaml
  label: tryptophan degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tryptophan-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-214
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
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 8875.89s (2:27:55)
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/tryptophan-degradation.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: supports
  snapshot_sha256: f339eef3fa606331e0a8ea7440ba2b5dcedb9ee63a239f2757e350a6fc6b01ff
  summary: The record has 215 top-level edges and 67 references. Tat1 and Tat2 contribute
    to tryptophan uptake in a background-dependent manner. Extra Tat2, Bap2 or Bap3
    raised uptake in M4238. Labeled tryptophol was recovered outside the cell. The
    substrate comparisons support Aro8, Aro9 and Aro10.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261219T005553Z-yeast-tryptophan-cofactor-and-zinc-response/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: context_only
  snapshot_sha256: 1959c6d14e27f176a08a0c070ad35645def207847a764862336b25197211c4f5
  summary: Retain the resolved aminotransferase finding. Keep both isozyme findings
    open. Neither the uptake comparisons, cofactor counts nor bulk labeling isolates
    an individual alternative decarboxylase or reductase in its native compartment.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-214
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
  summary: Tat1 and Tat2 contribute to tryptophan uptake in a background-dependent
    manner. Extra Tat2, Bap2 or Bap3 raised uptake in M4238. Labeled tryptophol was
    recovered outside the cell. The substrate comparisons support Aro8, Aro9 and Aro10.
- evidence_id: tryptophol-trace
  kind: primary_source
  reference: PMID:12499363
  locator: Dickinson et al. (2003), pp. 8030–8031, wild-type Results and Figs. 4 and
    5 on p. 8032.
  snapshot_sha256: b6eec732ccb9d79d674fd56319e2afbee91888ffcd84e9693c422a747f304148
  summary: The culture supernatant of IWD72 supplied labeled tryptophan showed tryptophol
    C1 and C2 resonances at 61.8 and 27.3 ppm. No indolepyruvate signal appeared.
    The paper presents the intermediates in a pathway model.
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: supports
- evidence_id: tryptophol-genetics
  kind: primary_source
  reference: PMID:12499363
  locator: Table I on p. 8029, growth comparison on p. 8031, and Fig. 6 and Table
    III on p. 8033. Compare ethanol rows and both tryptophol columns.
  snapshot_sha256: b6eec732ccb9d79d674fd56319e2afbee91888ffcd84e9693c422a747f304148
  summary: IWD72, YSH5.127.17C and 55.2.1 yielded 7.1, 4.9 and 3.0 µg tryptophol per
    million cells. ESH380w yielded zero in both columns. Strain 56.9.2 gave 1 µg/mL
    despite a displayed value of 0.0 per million cells. Growth differed among strains.
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: supports
- evidence_id: alcohol-panel
  kind: primary_source
  reference: PMID:12499363
  locator: Dickinson et al. (2003), Table I, p. 8029, Table IV, p. 8033, and first
    paragraph on p. 8034.
  snapshot_sha256: b6eec732ccb9d79d674fd56319e2afbee91888ffcd84e9693c422a747f304148
  summary: The measured product in Table IV is isoamyl alcohol from leucine. Other
    single amino acid results were grouped in the text. The authors could not recover
    a haploid defective in all six genes. The table cannot resolve an individual tryptophan
    reductase or donor.
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: context_only
- evidence_id: tryptophan-kradolfer
  kind: primary_source
  reference: PMID:6763508 https://link.springer.com/content/pdf/10.1007/BF00415010.pdf
  locator: Original publisher PDF pp. 242–247, strain and cell-extract preparation,
    transaminase assays, chromatographic separation, Fig. 3A–D and Table 3 including
    both acceptor footnotes. Figure 3 and Table 3 pixels read.
  support: supports
  snapshot_sha256: 6c76e1d662961351d50f9aa9c345e237f83db1575b7995f0c486f8011bc4e374
  summary: Wild-type X2180-series extracts were separated by DEAE chromatography.
    Constitutive peak I yielded apparent Km values for tryptophan and tyrosine of
    6 and 0.3 mM with 0.75 mM 2-oxoglutarate. Induced peak II yielded 0.4 mM for tryptophan
    with 0.2 mM phenylpyruvate. Fig. 3D shows tyrosine turnover with pyruvate in the
    second peak after growth on phenylalanine. This peak had no detected 2-oxoglutarate
    turnover. The enzyme names were biochemical assignments before molecular cloning.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: tryptophan-urrestarazu
  kind: primary_source
  reference: PMID:9491082 https://link.springer.com/content/pdf/10.1007/s004380050643.pdf
  locator: Original publisher PDF pp. 231–234, preparation, assay readouts, Tables
    1–4, genotype and growth conditions. Tables 2 and 4 pixels read.
  support: supports
  snapshot_sha256: 6d45544f16cd9e2317c52944b870fd6e8617bffd0dd255373247b5f438c3976d
  summary: Cell-free native extracts were desalted and assayed at 30 °C. Table 2 identifies
    3962c-derived aro8 mutants MG3100 and MG3101 separately from isogenic wild-type
    comparator Σ1278b. Tryptophan/2-oxoglutarate activity was strongly reduced in
    both mutants, with radioactive indolepyruvate measured. Table 4 associates tyrosine/2-oxoglutarate
    product formation with ARO8 and induced tryptophan/phenylpyruvate activity with
    ARO9 in tetrad 30151.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: tryptophan-iraqui
  kind: primary_source
  reference: PMID:9491083 https://link.springer.com/content/pdf/10.1007/s004380050644.pdf
  locator: Original publisher PDF pp. 239–243, plasmid construction, cloning/sequence,
    complementation and Table 2. Table 2 pixels read.
  support: supports
  snapshot_sha256: a2580461a26c00ea98363eee6be904b47d8d88259618300b52b5529dd5d719e3
  summary: S288C YCp50 genomic-library transformants T451 and T458 complemented 26704c
    (aro8-2 aro9-1 ura3). After growth on urea plus tryptophan, Trp/phenylpyruvate
    activity was 158, 1, 11 and 166 nmol/min/mg in Σ1278b, 26704c, T451 and T458,
    respectively. The genomic-library donor is distinct from the Σ1278b fragments
    used for the independent sequencing work. There is no tyrosine/pyruvate measurement
    in the T458 assay.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: scpdc-indolepyruvate
  kind: primary_source
  reference: PMID:12752452 https://doi.org/10.1046/j.1432-1033.2003.03602.x
  locator: Schütz et al. original Wiley PDF. Printed pp. 2322 and 2324, enzyme definitions
    and assays. Printed p. 2327, Fig. 5 data and fitted curve with accompanying Results.
    Discussion p. 2329.
  support: supports
  snapshot_sha256: d78b9d03b23ea4748f34ba0c10dfd42bcbb64a404ac6721ffd293cd8cd54f0af
  summary: The yeast PDC comparison measured a sigmoidal substrate response and an
    S0.5 of 0.7 mM. The reported kcat was 3.81 ± 0.24 per second. Coupling used horse
    liver alcohol dehydrogenase. Neither the S. cerevisiae enzyme abbreviation nor
    the sequence comparison establishes the Pdc isozyme composition.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: rosazza-yeast-aldehyde-feeding
  kind: primary_source
  reference: PMID:4580197 https://doi.org/10.1128/am.26.1.98-105.1973
  locator: Original journal scans. Printed p. 99, strain identity and methods. Printed
    p. 101, Table 3 I-Acetald row and footnote. Printed pp. 102–103, methods continuation
    and yeast comparison.
  support: supports
  snapshot_sha256: 7b375ef9a063f475943ee191987b8027241809d4eca03463b13bd999ad9ab284
  summary: Duplicate 48-hour fermentations with indole-3-acetaldehyde had tryptophol
    ++++ and indole-3-acetic acid + in the authors’ shared TLC table for S. cerevisiae
    NRRL Y-2034 and Z. priorianus SP-WISC 22. The authors attribute the direction
    to both species and give no individual isozyme or cofactor measurement.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pdc5-thdp-extracts
  kind: primary_source
  reference: PMID:2185016
  locator: Printed pp. 617–620, Table 1b, Fig. 5 and p. 620 Discussion, “Pyruvate
    decarboxylase structure”. The discussion reports the ThDP comparison as data not
    shown.
  snapshot_sha256: e437935c3360bcad4aa7dd012d4726fcfce3c61dc43f0c60e17531d966345428
  support: supports
  summary: The authors compared the Pdc1 and Pdc5 activities in reciprocal-deletion
    yeast extracts and reported no detectable difference in apparent affinity for
    thiamin diphosphate. They did not give numerical ThDP values or determine bound
    cofactor stoichiometry.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: aro80-identity
  kind: database
  reference: UniProtKB:Q04052
  locator: Version 176, results[0], genes, organism, sequence, GeneID and SGD links
    and comments[0–1].
  snapshot_sha256: a951c3dc66bac398bafb47c12ee8096d3231d7629b806276ddab568a63772715
  support: supports
  summary: Reviewed Q04052 maps to YDR421W in S288C. Its nuclear annotation agrees
    with microscopy of a separate fusion.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: aro9-gene
  kind: database
  reference: Entrez:856539
  locator: Gene-track_geneid and Gene-ref locus, locus tag and SGD database entry.
  snapshot_sha256: ace14a4016d5bfaace1b61fc48540211fecb44ab19d3f6afbd40013533a5e18c
  support: supports
  summary: The transcriptional target ARO9 maps to YHR137W and SGD S000001179.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: aro10-gene
  kind: database
  reference: Entrez:851987
  locator: Gene-track_geneid and Gene-ref locus, locus tag and SGD database entry.
  snapshot_sha256: 8b9cf162e6269ab077d9a969639cf2e6eef6509ddb7056f9352287376331ecaa
  support: supports
  summary: The transcriptional target ARO10 maps to YDR380W and SGD S000002788.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: aro9-reaction
  kind: database
  reference: UniProtKB:P38840
  locator: Version 182, genes[0], GeneID in cross-reference 16 (zero-based) and comments[1].reaction.
  snapshot_sha256: db97944e1b16b95368760e5bfbcf21623bac54b211bbaa04b0680cfa14fce498
  support: supports
  summary: The S288C protein maps to ARO9. Its generic RHEA:17533 assignment does
    not establish 2-oxoglutarate use in the native inducible fraction.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: aro10-reaction
  kind: database
  reference: UniProtKB:Q06408
  locator: Version 195, genes[0], GeneID in cross-reference 15 (zero-based) and comments[3].reaction.
  snapshot_sha256: 41a56dcad0fc2bb4d17dfcf27f81f3b99f97de6bf9af99a8d3ca3c924e13fb0e
  support: supports
  summary: The reference protein maps to ARO10. The RHEA:18017 assignment specifies
    an aldehyde and carbon dioxide as the products. The recombinant assay provides
    the substrate test.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: recombinant-aro10
  kind: primary_source
  reference: PMID:21501384
  locator: Purification and activity assay methods and Table 1, indole-3-pyruvate
    row.
  snapshot_sha256: b2218c8443aa7db44eca4661531a3aa883a7c1beff95eff56aefb27ad1f44003
  support: supports
  summary: Recombinant ScPPDC-His turned over the aromatic keto acid in the coupled
    assay. The tagged Aro10 result gives no individual Pdc substrate assignment. The
    coupling enzyme cannot identify the native reductase.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: aro80-loss-and-rescue
  kind: primary_source
  reference: PMID:10207060
  locator: PMC84129, Table 5 and Figs. 5 and 6. Compare 23346c, 30701a, 30312d and
    the complemented extract.
  snapshot_sha256: 910ddc5bf391ac7f44a9062f022d5c48d02ee0300f91516d8bf06c496c337b75
  support: supports
  summary: The ARO9 reporter and both transcript responses depended on ARO80 in the
    tryptophan comparison. Complementation restored much of the extract activity with
    tryptophan and phenylpyruvate. Growth on tryptophan as nitrogen source and alcohol
    formation are separate phenotypes.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: aro80-tags
  kind: primary_source
  reference: PMID:23651256
  locator: Lee and Hahn, Figs. 1C–E, 6A–B and 7A–B, Table 1 and methods, pp. 1122,
    1128–1129 and 1132.
  snapshot_sha256: 45795340dd4d969f2f845a652c7bf85349c70a4e1a191e8adab3c82012ac5751
  support: supports
  summary: EGFP–Aro80 remained nuclear. HA chromatin immunoprecipitation covered both
    promoters. TAP RNA measurements covered both genes, with promoter occupancy tested
    at ARO9 and a control. Tryptophan induction occurred under different nitrogen
    conditions.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: aromatic-regulation
  kind: primary_source
  reference: PMID:16618799
  locator: PMC1472474, Table 1, Figs. 4A–B and 5C–G, Methods and Results on nitrogen
    and density.
  snapshot_sha256: 1672e6dc0d7f9eb7b1daa1fceba6ce7d3348e98ad37401e400dfd6d6327a1c49
  support: supports
  summary: High ammonium reduced the tryptophol signal. In low ammonium the aro80
    mutant retained a weaker signal than wild type. Tryptophol induced both ARO9 and
    ARO10 in an ARO80-dependent response. The promoter replacement and panel F concern
    ARO9.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: carbon-to-alcohol
  kind: primary_source
  reference: PMID:16618799
  locator: PMC1472474, Figs. 3C and 5A. Strain, thin-layer chromatography and HPLC
    methods.
  snapshot_sha256: 1672e6dc0d7f9eb7b1daa1fceba6ce7d3348e98ad37401e400dfd6d6327a1c49
  support: supports
  summary: The labeled tryptophan experiment identified extracellular tryptophol by
    comparison with a standard. The double mutant received supplemental tyrosine and
    phenylalanine. The proline time course used a separate HPLC readout.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: aro8-direction
  kind: database
  reference: UniProtKB:P53090
  locator: Version 192, comments[1].reaction, RHEA:17533.
  snapshot_sha256: 891761af8ccc6b7221edbfc2c68c14f57d1da70eac968b8a192a30e0677c9ac7
  support: supports
  summary: The current individual entry places 2-oxoglutarate on the input side and
    glutamate on the output side. This checks the direction independently of the historical
    batch locator.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: terminal-orientation
  kind: database
  reference: RHEA:14873
  locator: Release 142 RDF, directional reaction 14875.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The selected reverse equation consumes the aldehyde, NADH and a proton
    and gives tryptophol and NAD⁺. It does not select a yeast reductase.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: adh1-identity
  kind: database
  reference: Entrez:854068
  locator: S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag
    and Gene-ref_db. Compare the reviewed protein record.
  snapshot_sha256: 18249641d038adc539d09128963bf2664b16fc14e607edbdb8c374558a161c41
  support: supports
  summary: ADH1 at YOL086C is the coding gene linked to SGD S000005446. The reviewed
    P00330 sequence entry identifies the same gene and protein. The experimental strain
    backgrounds differ.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh3-identity
  kind: database
  reference: Entrez:855107
  locator: S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag
    and Gene-ref_db. Compare the reviewed protein record.
  snapshot_sha256: 1a9107f8fd3ec593c77dbdb68dc71119795c468f16cc51b373c8467876feff5a
  support: supports
  summary: ADH3 at YMR083W is the coding gene linked to SGD S000004688. The reviewed
    P07246 sequence entry identifies the same gene and protein. The experimental strain
    backgrounds differ.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh4-identity
  kind: database
  reference: Entrez:852636
  locator: S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag
    and Gene-ref_db. Compare the reviewed protein record.
  snapshot_sha256: 7634b834852e774baadb94cd58c14d45fecf5fe22936eda09e158f1fb2512abf
  support: supports
  summary: ADH4 at YGL256W is the coding gene linked to SGD S000003225. The reviewed
    P10127 sequence entry identifies the same gene and protein. The experimental strain
    backgrounds differ.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: zap1-identity
  kind: database
  reference: UniProtKB:P47043
  locator: Entry version 197, results[0], organism, genes[0] and uniProtKBCrossReferences
    at indices 17 and 20.
  snapshot_sha256: 09be15e84384dbd762e8d2506341cbe066e48fe4620be5b68b95e6961a5d7c18
  support: supports
  summary: Zap1 is the S288C protein at YJL056C, GeneID 853390 and SGD S000003592.
    The reference identity is independent of the constructs used in the laboratory
    measurements.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc1-d28a-sites
  kind: database
  reference: DOI:10.2210/pdb2vk1/pdb
  locator: 2VK1, _entity_poly, _entity_src_gen, _struct_ref_seq, _atom_site and _struct_conn.
  snapshot_sha256: 04b95bc7c726cf5c075fc34a16e575f9e56770b22fb4d2114f044e8be7dcebe8
  support: supports
  summary: Each D28A Pdc1 chain has a magnesium ion beside thiamine diphosphate. Four
    further substitutions distinguish the polymer from S288C P06169.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc1-e477q-sites
  kind: database
  reference: DOI:10.2210/pdb2vk8/pdb
  locator: 2VK8, _entity_poly, _entity_src_gen, _struct_ref_seq, _atom_site and _struct_conn.
  snapshot_sha256: 36e3dbfc317e405d16e356e29af02011a54a0446b5f8429f313bf1e1b7672e8c
  support: supports
  summary: The E477Q model also places magnesium next to thiamine diphosphate in all
    four chains. Three further differences from P06169 are present.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc1-preparations
  kind: primary_source
  reference: PMID:19246454
  locator: Overall Structures, Table 1, variant provenance and coordinate deposit
    statement.
  snapshot_sha256: 06182d62588fcfae1d3c878b066c8b5772e5758b7152e157834af161e89f1586
  support: supports
  summary: The two recombinant variants support the cofactor contacts. The authors
    discuss possible thiazolium ring damage in the E477Q crystal. These structures
    cannot establish the wild-type response to tryptophan breakdown products.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc-template
  kind: primary_source
  reference: PMID:10651824
  locator: pp. 862–863, purification and structure refinement.
  snapshot_sha256: 314207e7f508e3a27a00abb5922b9af2489adb786f5063b4cbcc94d0df8bba7f
  support: supports
  summary: For the WS34/70 preparation the authors adjusted a Pdc1 template to the
    density without the sequence of the source gene.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc-sample
  kind: database
  reference: DOI:10.2210/pdb1qpb/pdb
  locator: 1QPB, _entity_src_nat, _struct_ref, _struct_ref_seq_dif and _pdbx_nonpoly_scheme.
  snapshot_sha256: a6039180bd0a7a3c60ad4b906b59bfa52454d58afc5d818792147368c0d8b101
  support: supports
  summary: The two chains of the brewer’s yeast enzyme are from S. pastorianus. Alignment
    to P06169 cannot establish the preparation as S288C Pdc1.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh1-zinc-sites
  kind: database
  reference: DOI:10.2210/pdb4w6z/pdb
  locator: 4W6Z, _entity_src_gen, _struct_ref_seq, _atom_site and _struct_conn, chains
    A–D.
  snapshot_sha256: 9fc8fa837e5f640361b44e60c155540a5e538f807eb3a966cc243a58b7385fd9
  support: supports
  summary: The YEP13 yeast construct matches residues 2–348 of P00330. Zinc 401 has
    a trifluoroethanol contact in two chains and a Glu67 contact in the other two.
    Zinc 402 has four cysteine ligands in each chain. These contacts do not establish
    aldehyde specificity.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh4-annotation
  kind: database
  reference: UniProtKB:P10127
  locator: Version 194, comments[3].cofactors[0–1] and note.texts[0].
  snapshot_sha256: e17b4a3281a77859f6716fb9072a8282ceffe3efb7ebbaf208589f1c18573cfd
  support: supports
  summary: Both metal annotations cite the same article. The note limits the iron
    proposal to a possible alternative under zinc limitation.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh4-metal-comparison
  kind: primary_source
  reference: PMID:3282541
  locator: Europe PMC MED record, resultList.result[0].abstractText, sentences 1–3
    and final sentence.
  snapshot_sha256: f343184bdada32aef4b019227f62210134871b15694c4c6e10d3b61c093746e2
  support: supports
  summary: Zinc activated the purified, overexpressed yeast Adh4 preparation. Ferrous
    ions did not activate it. The abstract leaves metal occupancy in zinc-limited
    cells unresolved.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh-zinc-response
  kind: primary_source
  reference: PMID:17139254
  locator: pp. 5727–5733, Figs. 1–7, strain comparisons and Discussion.
  snapshot_sha256: ae512eab8a40af958b3340f4c53851334dec17f1df263deab6634db08a856355
  support: supports
  summary: In zinc-limited cells Zap1 supports repression of ADH1 and ADH3 and induction
    of ADH4. ADH1 promoter changes and the tagged Zap1 chromatin comparison support
    the ZRR1 mechanism. Disrupting ZAP1 relieved repression of ADH3 RNA while Adh3-HA
    remained low. The paper proposes iron binding by Adh4 as one possible explanation
    for induction.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: trp-aro8-construct
  kind: primary_source
  reference: DOI:10.2210/pdb4je5/pdb
  locator: 4JE5 PDBx/mmCIF, _atom_site model 1. See also _entity_poly, _struct_ref_seq,
    _struct_ref_seq_dif and _entity_src_gen.
  snapshot_sha256: 5014dc570887452c1863e52659689e4acd3c86f644598cac68d7cc92faf55b6e
  support: supports
  summary: The four deposited polymer sequences have a GHM extension preceding an
    exact match to residues 1–500 of P53090. The deposit specifies taxon 559292. The
    publication identifies the DNA as yeast genomic DNA without naming a donor strain.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-aro8-state
  kind: primary_source
  reference: DOI:10.2210/pdb4je5/pdb
  locator: 4JE5 PDBx/mmCIF, _atom_site model 1. Author identifiers A PLP601, B and
    C PMP1000, D LLP305, and C Tyr105.
  snapshot_sha256: 5014dc570887452c1863e52659689e4acd3c86f644598cac68d7cc92faf55b6e
  support: supports
  summary: Chain D models the Lys305 adduct LLP. Its OP1 is 2.57 Å from Tyr105 OH
    of chain C. Chains B and C model pyridoxamine phosphate. Chain A models PLP, with
    the chemical form left uncertain in the paper.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-aro8-density
  kind: primary_source
  reference: PMID:23893908
  locator: Cofactor binding, Fig. 2A–B, and Cloning, overexpression and purification.
  snapshot_sha256: dfad1e7d5a929eabb946ceb3f91436a326c303a18c37514764dca31e7d823fc8
  support: supports
  summary: The authors see the linkage to Lys305 clearly only in subunit D. They favor
    PMP in B and C, and leave the chemical form in A unresolved. Crystal packing could
    account for the asymmetry. The structural preparation had its N-terminal histidine
    tag removed.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-pdc1-d28a
  kind: primary_source
  reference: DOI:10.2210/pdb2vk1/pdb
  locator: 2VK1 PDBx/mmCIF, _atom_site model 1. MG 601 in author chains A–D, label_asym_id
    F, J, N and R. / 2VK1 PDBx/mmCIF, _atom_site model 1. TPP 600 in author chains
    A–D, label_asym_id E, I, M and Q.
  snapshot_sha256: 04b95bc7c726cf5c075fc34a16e575f9e56770b22fb4d2114f044e8be7dcebe8
  support: supports
  summary: The D28A model contains one MG per Pdc1 chain. Each of the four metal atoms
    has modeled occupancy 1.00. Each chain has one 26-atom TPP model. All 104 TPP
    atom records have occupancy 1.00.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-pdc1-e477q
  kind: primary_source
  reference: DOI:10.2210/pdb2vk8/pdb
  locator: 2VK8 PDBx/mmCIF, _atom_site model 1. MG 1565 in author chains A–D, label_asym_id
    F, I, L and O. / 2VK8 PDBx/mmCIF, _atom_site model 1. TPP 1564, label_asym_id
    E, H, K and N. C2 atom IDs 17303, 17336, 17369 and 17402.
  snapshot_sha256: 36e3dbfc317e405d16e356e29af02011a54a0446b5f8429f313bf1e1b7672e8c
  support: supports
  summary: The E477Q model contains one MG per Pdc1 chain. Each of the four metal
    atoms has modeled occupancy 1.00. One 26-atom TPP is modeled per chain. Occupancy
    of C2 is 0.06, 0.05, 0.03 and 0.09 in chains A–D, respectively. The other TPP
    atoms have occupancy 1.00. This local difference cannot be read as loss of the
    entire cofactor.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-adh1-metal
  kind: primary_source
  reference: DOI:10.2210/pdb4w6z/pdb
  locator: 4W6Z PDBx/mmCIF, _atom_site model 1. ZN 401 and ZN 402 in author chains
    A–D, label_asym_id E/F, I/J, L/M and P/Q.
  snapshot_sha256: 9fc8fa837e5f640361b44e60c155540a5e538f807eb3a966cc243a58b7385fd9
  support: supports
  summary: There are eight zinc atoms at modeled occupancy 1.00 across four Adh1 chains.
    The coefficient counts two sites per chain.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-adh4-metals
  kind: authority
  reference: UniProtKB:P10127
  locator: '#/comments/3/cofactors/0/cofactorCrossReference, #/comments/3/cofactors/0/evidences/0,
    #/comments/3/note/texts/0 / #/comments/3/cofactors/1/cofactorCrossReference, #/comments/3/cofactors/1/evidences/0,
    #/comments/3/note/texts/0'
  snapshot_sha256: e17b4a3281a77859f6716fb9072a8282ceffe3efb7ebbaf208589f1c18573cfd
  support: supports
  summary: The Zn²⁺ item names CHEBI:29105 and cites the purified Adh4 study, PMID
    3282541. The note distinguishes zinc from a possible iron alternative. The Fe²⁺
    item points to CHEBI:29033 and cites PMID 3282541 with ECO:0000269. The note proposes
    iron binding under zinc limitation. The evidence code alone does not establish
    that binding occurred.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-adh4-location
  kind: authority
  reference: UniProtKB:P10127
  locator: /comments/7/subcellularLocations
  snapshot_sha256: e17b4a3281a77859f6716fb9072a8282ceffe3efb7ebbaf208589f1c18573cfd
  support: supports
  summary: P10127 has location annotation SL-0173.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-adh3-location
  kind: database
  reference: PMID:24150937
  locator: Sheet1, A518 and B518, then F, K, P, U, V and AA on row 518. Headers in
    row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: YMR083W corresponds to ADH3. The calls for control, DTT, peroxide, starvation,
    Pup2-DAmP and MA3 are mitochondria, mitochondria, mitochondria, mitochondria,
    mitochondria and mitochondria, respectively.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-pdc6-reporter
  kind: database
  reference: PMID:24150937
  locator: Sheet1, A1041 and B1041, then F, K, P, U, V and AA on row 1041. Headers
    in row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: YGR087C corresponds to PDC6. The calls for control, DTT, peroxide, starvation,
    Pup2-DAmP and MA3 are nucleus, nucleus, nucleus, nucleus, nucleus and nucleus,
    respectively.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-pdc1-reporter
  kind: database
  reference: PMID:24150937
  locator: Sheet1, A207 and B207, then F, K, P, U, V and AA on row 207. Headers in
    row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: YLR044C corresponds to PDC1. The calls for control, DTT, peroxide, starvation,
    Pup2-DAmP and MA3 are cytosol, cytosol, nucleus, cytosol, cytosol and cytosol,
    respectively.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-aro10-reporter
  kind: database
  reference: PMID:24150937
  locator: Sheet1, A614 and B614, then F, K, P, U, V and AA on row 614. Headers in
    row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: YDR380W corresponds to ARO10. The calls for control, DTT, peroxide, starvation,
    Pup2-DAmP and MA3 are cytosol, cytosol, cytosol, cytosol, cytosol and cytosol,
    respectively.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-aro8-reporter
  kind: database
  reference: PMID:24150937
  locator: Sheet1, A403 and B403, then F, K, P, U, V and AA on row 403. Headers in
    row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: YGL202W corresponds to ARO8. The calls for control, DTT, peroxide, starvation,
    Pup2-DAmP and MA3 are cytosol, cytosol, cytosol, nucleus, cytosol and cytosol,
    respectively.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-aro9-reporter
  kind: database
  reference: PMID:24150937
  locator: Sheet1, A637 and B637, then F, K, P, U, V and AA on row 637. Headers in
    row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: YHR137W corresponds to ARO9. The calls for control, DTT, peroxide, starvation,
    Pup2-DAmP and MA3 are cytosol, cytosol, cytosol, cytosol, cytosol and cytosol,
    respectively.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-atlas-construct
  kind: primary_source
  reference: DOI:10.1093/nar/gkt933
  locator: Advance access p. 1, Introduction, GFP library paragraph.
  snapshot_sha256: cd7208baef193038737d86f83a5c589d8fdda3ca52aceeccb7fb0471a4eb86ca
  support: supports
  summary: The atlas used the yeast GFP collection with proteins tagged at their C
    termini and expressed under their natural promoters.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-atlas-score
  kind: primary_source
  reference: DOI:10.1083/jcb.201301120
  locator: pp. 839 and 847–848, GFP library, Image analysis and Detection of autofluorescence.
  snapshot_sha256: 8474d94c7a20cbd3a05ebaaa753dd867c61c2d24bf764e9a37e2438155876f3c
  support: supports
  summary: GFP was integrated at the chromosomal locus. Locations were assigned manually.
    The detection threshold was the untagged mean plus 2.58 standard deviations for
    the condition, with exceptions for recognizable signals other than cytosol or
    ambiguous calls.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-aro9-pair
  kind: primary_source
  reference: PMID:6763508
  locator: Kradolfer et al. 1982, pp. 243, 245–247. Materials and methods, Enzyme
    assays; Results, Characterization of a constitutive and an inducible aromatic
    amino transferase activity; Fig. 3 and Table 3 (including footnotes).
  snapshot_sha256: 6c76e1d662961351d50f9aa9c345e237f83db1575b7995f0c486f8011bc4e374
  support: supports
  summary: Fig. 3B resolves an inducible DEAE peak II with tryptophan/phenylpyruvate.
    Table 3 gives an apparent tryptophan Km of 0.4 mM with 0.2 mM phenylpyruvate.
    The induced peak showed no detected tryptophan/2-oxoglutarate activity.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-aro8-pair
  kind: primary_source
  reference: PMID:9491082
  locator: Urrestarazu et al. 1998, pp. 231–234. Materials and methods, Enzyme assays;
    Tables 1–4, with donor, acceptor, growth medium and genotype columns.
  snapshot_sha256: 6d45544f16cd9e2317c52944b870fd6e8617bffd0dd255373247b5f438c3976d
  support: supports
  summary: Table 2, rows 4 and 6 report Trp/2-oxoglutarate activities in Σ1278b, MG3100
    (aro8-1) and MG3101 (aro8-2) of 11, <0.5 and 1 on urea and 14, <0.5 and 1 on urea
    plus Trp, in nmol/min/mg. The assay measured radioactive indolepyruvate.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-model-transamination
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/1489, #/genes/552, #/genes/553, #/metabolites/1132, #/metabolites/232,
    #/metabolites/675, #/metabolites/624'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: The reversible TRPTA equation uses tryptophan and 2-oxoglutarate to form
    indolepyruvate and glutamate in cytosol. Its ARO8 or ARO9 rule does not distinguish
    acceptors. Phenylpyruvate is absent from this equation.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-model-keto-acid
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/907, #/metabolites/675, #/metabolites/657, #/metabolites/623,
    #/metabolites/387'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: The forward INDPYRD equation takes one cytosolic indolepyruvate and a proton
    to one indole-3-acetaldehyde and one CO₂. The model allows the reverse as well.
    The bounds are independent of measurements of yeast turnover.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-model-substrate
  kind: database
  reference: BiGG:iMM904
  locator: '#/metabolites/1132, #/metabolites/1137, #/compartments/c, #/compartments/e'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: The extracellular and cytosolic trp__L entries specify L-tryptophan, formula
    C11H12N2O2, charge zero, with CHEBI:57912 among their cross-references.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-model-proton
  kind: database
  reference: BiGG:iMM904
  locator: '#/metabolites/657, #/metabolites/660, #/metabolites/668'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: h_c, h_e and h_m each have formula H, charge +1 and a CHEBI:15378 cross-reference.
    The compartment codes distinguish cytosol, extracellular space and mitochondria.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-decarboxylase
  kind: primary_source
  reference: DOI:10.1046/j.1432-1033.2003.03602.x
  locator: Schütz et al., p. 2324, Enzyme assays. Printed p. 2327, yeast ScPDC Results
    and Fig. 5, substrate series and fitted curve.
  snapshot_sha256: d78b9d03b23ea4748f34ba0c10dfd42bcbb64a404ac6721ffd293cd8cd54f0af
  support: supports
  summary: The S. cerevisiae PDC preparation turned over indolepyruvate with sigmoidal
    kinetics (S0.5 0.7 mM, kcat 3.81 ± 0.24 per second). Horse liver alcohol dehydrogenase
    coupled the assay to NADH oxidation. The assayed yeast Pdc isozyme composition
    was unspecified.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-aro10-activity
  kind: primary_source
  reference: PMID:21501384
  locator: Printed p1845 Table1, Trp row; pp1844 and1850 construct/assay methods
  snapshot_sha256: b2218c8443aa7db44eca4661531a3aa883a7c1beff95eff56aefb27ad1f44003
  support: supports
  summary: Table1 records turnover of indole-3-pyruvate (Km 0.03 mM, kcat 5.4 s^-1)
    by purified ScPPDC-His.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-pdc-comparison
  kind: primary_source
  reference: PMID:12499363
  locator: Table I, p. 8029, strain genotypes. Fig. 6 and Table III, p. 8033, ethanol
    rows and both tryptophol columns. See the growth comparison on p. 8031.
  snapshot_sha256: b6eec732ccb9d79d674fd56319e2afbee91888ffcd84e9693c422a747f304148
  support: supports
  summary: On ethanol, GC-MS gave 7.1 µg tryptophol per million cells for IWD72, 4.9
    for YSH5.127.17C (pdc1 pdc5 pdc6) and 3.0 for 55.2.1 (ydr380w). ESH380w (all four
    disruptions) gave zero in both columns. The strains differed in growth and background.
    This comparison cannot isolate a single Pdc isozyme. With all three PDC genes
    disrupted, JRD815–1.2 (also ydl080c) yielded 289 µg/mL tryptophol. Strain 56.9.2
    (also ydl080c and ydr380w) yielded 1 µg/mL even though its normalized result is
    printed as 0.0 µg per million cells.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-tracer
  kind: primary_source
  reference: PMID:16618799
  locator: Chen and Fink, Table 1, Fig. 3C, TrpOH lanes, and methods on strains and
    thin-layer chromatography. / Chen and Fink, Fig. 5A, squares, caption and Results
    on cell density.
  snapshot_sha256: 1672e6dc0d7f9eb7b1daa1fceba6ce7d3348e98ad37401e400dfd6d6327a1c49
  support: supports
  summary: After separate exposure to L-[3-¹⁴C]tryptophan, wild-type Σ1278b-derived
    cells yielded a radioactive spot matching the tryptophol standard in conditioned
    medium. The aro8 aro9 sample gave a much weaker signal. The mutant received extra
    tyrosine and phenylalanine. In a separate HPLC time course with proline as the
    sole nitrogen source, extracellular tryptophol accumulated as the yeast culture
    grew and reached its highest level in stationary phase.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-aldehyde-assay
  kind: primary_source
  reference: PMID:4580197
  locator: Printed p. 99, Cultures and general growth procedures; p. 101, Table 3,
    I-Acetald row and footnote; pp. 102–103, Results and Discussion of precursor feeding.
  snapshot_sha256: 7b375ef9a063f475943ee191987b8027241809d4eca03463b13bd999ad9ab284
  support: supports
  summary: Rosazza et al. fed indole-3-acetaldehyde to S. cerevisiae NRRL Y-2034 and
    Z. priorianus SP-WISC 22. The joint qualitative table scores tryptophol ++++ and
    indole-3-acetic acid + after 48 h. Duplicate cultures received 0.5 mg substrate
    per mL and samples were examined by thin-layer chromatography. The study did not
    identify the reductase or measure its cofactor.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-tat1-gene
  kind: authority
  reference: Entrez:852361
  locator: Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag,
    Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version.
  snapshot_sha256: c0fa2d0e4eaeef7cdd54354ff50a4df84b2fa90373b6da20619fb935e5419c14
  support: supports
  summary: NCBI Gene assigns TAT1 (YBR069C, SGD S000000273) to S. cerevisiae S288C,
    taxon 559292. It lists transcript NM_001178417.1 and protein NP_009625.1. Its
    Swiss-Prot cross-reference is P38085.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-tat1-protein
  kind: authority
  reference: UniProtKB:P38085
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/21,
    #/uniProtKBCrossReferences/24, #/uniProtKBCrossReferences/6'
  snapshot_sha256: aef64ef3eaf2713e97a4101a84119873201608f35599cacd9911bfe609b7a985
  support: supports
  summary: The S288C TAT1 entry links YBR069C to GeneID 852361, SGD S000000273 and
    RefSeq NP_009625.1 on NM_001178417.1. The reviewed protein has 619 residues.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-tat2-gene
  kind: authority
  reference: Entrez:854139
  locator: Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag,
    Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version.
  snapshot_sha256: 8986301606f70d796c87e6d137bf873963f6edaa9fe803d139344e1993259b7b
  support: supports
  summary: NCBI Gene assigns TAT2 (YOL020W, SGD S000005380) to S. cerevisiae S288C,
    taxon 559292. It lists transcript NM_001183274.1 and protein NP_014622.1. Its
    Swiss-Prot cross-reference is P38967.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-tat2-protein
  kind: authority
  reference: UniProtKB:P38967
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/24,
    #/uniProtKBCrossReferences/27, #/uniProtKBCrossReferences/8'
  snapshot_sha256: fde4862a303ca7ebdc9a0514a85bdd59524ab4b8cf1878bf5ac6fbdc8dc26249
  support: supports
  summary: The S288C TAT2 entry links YOL020W to GeneID 854139, SGD S000005380 and
    RefSeq NP_014622.1 on NM_001183274.1. The reviewed protein has 592 residues.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-tat1-membrane
  kind: authority
  reference: UniProtKB:P38085
  locator: '#/comments/1/subcellularLocations/0, #/uniProtKBCrossReferences/39 / #/comments/0/texts/0,
    #/uniProtKBCrossReferences/41, #/uniProtKBCrossReferences/46'
  snapshot_sha256: aef64ef3eaf2713e97a4101a84119873201608f35599cacd9911bfe609b7a985
  support: supports
  summary: The location comment identifies a multipass membrane protein. The specific
    plasma membrane assignment for Tat1 comes from the SGD cross-reference to GO:0005886
    with direct assay evidence. The reviewed entry assigns high affinity for tyrosine
    and low affinity for tryptophan. SGD lists genetic interaction evidence for low-affinity
    tryptophan transport and mutant phenotype evidence for tyrosine transport.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-tat2-membrane
  kind: authority
  reference: UniProtKB:P38967
  locator: '#/comments/1/subcellularLocations/0, #/uniProtKBCrossReferences/42 / #/comments/0/texts/0,
    #/uniProtKBCrossReferences/45, #/uniProtKBCrossReferences/47'
  snapshot_sha256: fde4862a303ca7ebdc9a0514a85bdd59524ab4b8cf1878bf5ac6fbdc8dc26249
  support: supports
  summary: The location comment identifies a multipass membrane protein. The specific
    plasma membrane assignment for Tat2 comes from the SGD cross-reference to GO:0005886
    with direct assay evidence. The reviewed entry assigns high-affinity tryptophan
    transport and also names tyrosine. The direct assay annotation covers aromatic
    amino acids as a class. The high-affinity tryptophan activity term uses mutant
    phenotype evidence.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-tat1-reporter
  kind: database
  reference: PMID:24150937
  locator: Sheet1, A644 and B644, then F, K, P, U, V and AA on row 644. Headers in
    row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: YBR069C corresponds to TAT1. The calls for control, DTT, peroxide, starvation,
    Pup2-DAmP and MA3 are cell periphery, cell periphery, cell periphery, cytosol,
    cell periphery and cell periphery, respectively.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-tat2-reporter
  kind: database
  reference: PMID:24150937
  locator: Sheet1, A1062 and B1062, then F, K, P, U, V and AA on row 1062. Headers
    in row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: YOL020W corresponds to TAT2. The calls for control, DTT, peroxide, starvation,
    Pup2-DAmP and MA3 are cell periphery, cell periphery, punctate, cell periphery,
    cell periphery and cell periphery, respectively.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-tat-construct
  kind: primary_source
  reference: PMID:14560004
  locator: PMC207609, sec6, Plasmid construction, and Table 2 (t2), p3HA-TAT1c and
    p3HA-TAT2c.
  snapshot_sha256: e7bfe7a618cda75505a09b85c987db28e9d27b80f645754eb9e7f14fe60eade3
  support: supports
  summary: The methods describe N-terminal triple-HA fusions expressed from their
    respective promoters in YCplac33. Table 2 lists the TAT2 promoter for p3HA-TAT1c
    and the TAT1 promoter for p3HA-TAT2c. The discrepancy prevents a firm promoter
    assignment.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-tat-markers
  kind: primary_source
  reference: PMID:14560004
  locator: PMC207609, sec22, Subcellular localization, and Fig. 6A legend.
  snapshot_sha256: e7bfe7a618cda75505a09b85c987db28e9d27b80f645754eb9e7f14fe60eade3
  support: supports
  summary: The authors compared 11 sucrose gradient fractions from wild-type cells
    bearing either tagged construct. They identify Pma1 as a plasma membrane marker,
    Pep12 as endosomal, Vps10 as Golgi and ALP as vacuolar.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-tat-location
  kind: primary_source
  reference: PMID:14560004
  locator: PMC207609, sec22, paragraph interpreting Fig. 6A.
  snapshot_sha256: e7bfe7a618cda75505a09b85c987db28e9d27b80f645754eb9e7f14fe60eade3
  support: supports
  summary: The authors place most tagged Tat1 at the plasma membrane and most tagged
    Tat2 on internal membranes, with a smaller Tat2 pool at the plasma membrane.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-tat1-blot
  kind: primary_source
  reference: DOI:10.1128/mcb.23.21.7566-7584.2003
  locator: PMC207609, f6, panel A, Tat1 and Pma1 rows. Panel B, wild-type P13 and
    P100.
  snapshot_sha256: a802c3632060a527da1e0409295d686154de82715ba55634723ee979ee997850
  support: supports
  summary: The strong Tat1 bands are at the dense end of the gradient near Pma1. The
    wild-type Tat1 and Pma1 bands in panel B are both stronger in P13 than in P100.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-tat2-blot
  kind: primary_source
  reference: DOI:10.1128/mcb.23.21.7566-7584.2003
  locator: PMC207609, f6, panel A, Tat2, Pep12, Vps10, ALP and Pma1 rows. Panel B,
    wild-type pair.
  snapshot_sha256: a802c3632060a527da1e0409295d686154de82715ba55634723ee979ee997850
  support: supports
  summary: The Tat2 signal spans several lighter fractions with Pep12 and partly overlaps
    Vps10 and ALP. It is weak at the dense Pma1 end. Both wild-type fractions show
    Tat2 in panel B.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-tat2-fusion
  kind: primary_source
  reference: PMID:12810702
  locator: PMC2172991, tbl1, KUY121 row, sec3, paragraph 2 and Fig. 2 caption.
  snapshot_sha256: a2e6f138ee649581acf7860d81f2eb2d7176e6225439d8d26a4d50ba058c9421
  support: supports
  summary: KUY121 is a tat2 deletion derivative of YPH500. C-terminal triple-HA and
    GFP fusions expressed from the TAT2 promoter on a single-copy plasmid each supported
    growth at low tryptophan. The localization comparison in Fig. 3 used the HA fusion.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-tat2-periphery
  kind: primary_source
  reference: PMID:12810702
  locator: PMC2172991, sec3, concluding paragraphs and Fig. 3D caption.
  snapshot_sha256: a2e6f138ee649581acf7860d81f2eb2d7176e6225439d8d26a4d50ba058c9421
  support: supports
  summary: The KUY121 transformant showed peripheral staining after two hours at low
    tryptophan following a shift from high tryptophan. The authors interpret this
    pattern as plasma membrane targeting.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-tat2-endosome
  kind: primary_source
  reference: PMID:12810702
  locator: PMC2172991, sec3, paragraph 3 and Fig. 3B caption.
  snapshot_sha256: a2e6f138ee649581acf7860d81f2eb2d7176e6225439d8d26a4d50ba058c9421
  support: supports
  summary: At high external tryptophan, tagged Tat2 colocalized with the late endosome
    marker Pep12 in puncta near vacuoles. The authors identify this site as the prevacuolar
    compartment. They did not see plasma membrane staining in this condition.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-tat-disruptions
  kind: primary_source
  reference: PMID:7523855
  locator: PMC359189, p. 6598, Table 1, and p. 6603, Fig. 6 legend.
  snapshot_sha256: bef124dd300e27b11398ec59d1f2aa810e027cb81d0ccdb5a757f2038a474f62
  support: supports
  summary: MH338-2a is the TAT1 TAT2 reference. The comparison includes AS1-3c with
    tat1::URA3, AS2-1c with tat2::URA3 and AS11-1a with both disruptions. These are
    whole-cell comparisons in the MH338-2a background.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-tat-uptake
  kind: primary_source
  reference: PMID:7523855
  locator: PMC359189, p. 6598, Amino acid import studies, and p. 6603, Fig. 6.
  snapshot_sha256: bef124dd300e27b11398ec59d1f2aa810e027cb81d0ccdb5a757f2038a474f62
  support: supports
  summary: Uptake was measured in log-phase cells grown in YPD. Tritiated L-tryptophan,
    L-tyrosine and L-histidine were assayed separately. The plots show representative
    time courses normalized to optical density. They do not measure proton movement.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-tat-substrate
  kind: primary_source
  reference: PMID:7523855
  locator: PMC359189, pp. 6602–6603, Results on tryptophan import and Fig. 6, left
    and right panels.
  snapshot_sha256: bef124dd300e27b11398ec59d1f2aa810e027cb81d0ccdb5a757f2038a474f62
  support: supports
  summary: Disrupting TAT2 sharply reduced tryptophan uptake. Loss of TAT1 caused
    a smaller decrease. The double disruption brought uptake near baseline. Histidine
    uptake persisted. The authors describe Tat1 as a second system with lower affinity
    or capacity.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-tat-gene-list
  kind: primary_source
  reference: PMID:10654085
  locator: pp. 318 and 320, Strains and media, plasmid provenance, Table 1 (cluster
    I) and TAT1 sequence comparison. PDF pages 2 and 4.
  snapshot_sha256: 316e5da1c243f8f82ae32dabb230397c6940f434031d7c0fb60ed624539fb593
  support: supports
  summary: The study maps TAT1 to YBR069C, TAT2 to YOL020W, BAP2 to YBR068C, BAP3
    to YDR046C and AGP1 to YCL025C. The donor M4054 is described as isogenic to S288C
    and is the parent of M4238. The TAT1 sequence agreed with the 1994 report. Page
    318 prints the same plasmid numbers for TAT1 and TAT2, so those numbers cannot
    distinguish the two constructs.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-tat-ratios
  kind: primary_source
  reference: PMID:10654085
  locator: p. 321, Table 2, TAT1 and TAT2 rows, Trp and Tyr. Compare Results on p.
    320 and the discussion across pp. 324–325. PDF pages 4, 5, 8 and 9.
  snapshot_sha256: 316e5da1c243f8f82ae32dabb230397c6940f434031d7c0fb60ed624539fb593
  support: supports
  summary: The TAT2 ratios of 14 for tryptophan and 15 for tyrosine are both bold,
    indicating significant increases. The TAT1 row shows BO for tryptophan and an
    unmarked 1.3 for tyrosine. The authors discuss sensitivity as a possible explanation
    for the tyrosine result.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-expression-assay
  kind: primary_source
  reference: PMID:10654085
  locator: pp. 318–321, strain description, Amino-acid uptake, Results and Table 2,
    host description and notes a–c. PDF pages 2–5.
  snapshot_sha256: 316e5da1c243f8f82ae32dabb230397c6940f434031d7c0fb60ed624539fb593
  support: supports
  summary: The aromatic uptake comparisons used separate multicopy constructs with
    a constitutive TPI1 promoter in M4238 (ssy1 gap1). The control was the same host
    with empty vector. Proline supplied nitrogen. The authors measured accumulation
    of labeled amino acids in whole cells. This assay does not measure proton flux.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-expression-control
  kind: primary_source
  reference: PMID:10654085
  locator: p. 321, Table 2, Trp and Tyr columns, absolute and relative reference rows,
    bold type and notes b and c. PDF page 5.
  snapshot_sha256: 316e5da1c243f8f82ae32dabb230397c6940f434031d7c0fb60ed624539fb593
  support: supports
  summary: The reference rates were 0.48 for tryptophan and 0.92 for tyrosine in nmol
    per minute per mg dry weight. Each relevant test entry averages two measurements
    from independent clones. The authors report up to 50% variation below one in the
    absolute units. BO denotes a value below one and cannot establish zero uptake.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-permease-ratios
  kind: primary_source
  reference: PMID:10654085
  locator: p. 321, Table 2, BAP2, BAP3 and AGP1 rows, Trp and Tyr columns. Compare
    p. 317, abstract, and pp. 324–325, Aromatic amino acids. PDF pages 1, 5, 8 and
    9.
  snapshot_sha256: 316e5da1c243f8f82ae32dabb230397c6940f434031d7c0fb60ed624539fb593
  support: supports
  summary: Significant uptake ratios for tryptophan and tyrosine were 7.2 and 18 for
    BAP2 and 13 and 23 for BAP3. AGP1 gave 2.1 for tyrosine but BO for tryptophan.
    One sentence in the discussion groups Agp1 with carriers of all three aromatic
    substrates. The table and abstract do not establish increased tryptophan uptake
    by Agp1. The authors distinguish capacity from use in a competing mixture.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-permease-abstract
  kind: primary_source
  reference: DOI:10.1007/s002940050506
  locator: '#/resultList/result/0/abstractText'
  snapshot_sha256: 5cc7a918772478a9967ddbf5cd68794e509bd4ccd8bcd4d16204d94b2f7e395d
  support: supports
  summary: The abstract identifies Bap2, Bap3 and Tat2 as carriers for both tyrosine
    and tryptophan. The list for Agp1 includes tyrosine. The authors studied overexpression
    of 15 different permease genes.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-surface-equation
  kind: database
  reference: BiGG:TRPt2r
  locator: '#/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction'
  snapshot_sha256: dbfb91ac35b8317922ab7b5bd8da824bb3db21cc03d992c586fa13f526093bbc
  support: supports
  summary: TRPt2r balances one extracellular L-tryptophan and one extracellular proton
    against one of each in the cytosol. Its model list includes iMM904 for S288C.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-surface-alias
  kind: database
  reference: BiGG:TRPt2r
  locator: '#/bigg_id, #/old_identifiers, #/metabolites'
  snapshot_sha256: dbfb91ac35b8317922ab7b5bd8da824bb3db21cc03d992c586fa13f526093bbc
  support: supports
  summary: TRPt2 and TRPt6 are historical identifiers of TRPt2r. The current reaction
    has extracellular and cytosolic pools. The aliases do not identify independent
    modes of uptake.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-model-surface
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/1493, #/genes/29, #/genes/366, #/genes/369, #/genes/24, #/genes/28'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: TRPt2r allows uptake of one L-tryptophan together with one proton into
    cytosol, or the reverse. Its alternatives are TAT1, GAP1, TAT2, BAP2 and BAP3.
    The gene rule does not rank their contributions.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-bap2-gene
  kind: authority
  reference: Entrez:852360
  locator: Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag,
    Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version.
  snapshot_sha256: 61e34a814ac89ab241dcf74162fab569e41a98018bd38bf1e55ff35c83f6d6ad
  support: supports
  summary: NCBI Gene assigns BAP2 (YBR068C, SGD S000000272) to S. cerevisiae S288C,
    taxon 559292. It lists transcript NM_001178416.4 and protein NP_009624.4. Its
    Swiss-Prot cross-reference is P38084.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-bap2-protein
  kind: authority
  reference: UniProtKB:P38084
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/18,
    #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/3'
  snapshot_sha256: e328a1bd31ef335fa52c7a5d2d863582521524f2f4b945e3a1bda67db055de06
  support: supports
  summary: The S288C BAP2 entry links YBR068C to GeneID 852360, SGD S000000272 and
    RefSeq NP_009624.4 on NM_001178416.4. The reviewed protein has 609 residues.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-bap2-activity
  kind: authority
  reference: UniProtKB:P38084
  locator: '#/comments/2/subcellularLocations/0, #/uniProtKBCrossReferences/35 / #/comments/0/texts/0,
    #/uniProtKBCrossReferences/36'
  snapshot_sha256: e328a1bd31ef335fa52c7a5d2d863582521524f2f4b945e3a1bda67db055de06
  support: supports
  summary: UniProtKB places Bap2 in the cell membrane with a multipass topology. The
    plasma membrane term GO:0005886 carries SGD direct assay evidence. The Bap2 function
    comment includes tyrosine and tryptophan in addition to the branched-chain substrates.
    The transmembrane activity term is less specific.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-bap2-reporter
  kind: database
  reference: PMID:24150937
  locator: Sheet1, row 5144, columns A, B, F, K, P, U, V and AA. Compare header row
    1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: YBR068C identifies BAP2. The control, DTT, peroxide, starvation, Pup2-DAmP
    and MA3 calls are below threshold, cytosol, cytosol, cytosol, below threshold
    and below threshold, respectively.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-bap3-gene
  kind: authority
  reference: Entrez:851616
  locator: Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag,
    Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version.
  snapshot_sha256: e0f34a1d5809745de6a70a8435651c7974a8c958662338aa0cf1d8c765cd31db
  support: supports
  summary: NCBI Gene assigns BAP3 (YDR046C, SGD S000002453) to S. cerevisiae S288C,
    taxon 559292. It lists transcript NM_001180354.3 and protein NP_010331.3. Its
    Swiss-Prot cross-reference is P41815.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-bap3-protein
  kind: authority
  reference: UniProtKB:P41815
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/18,
    #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/4'
  snapshot_sha256: a414cd5bd55c787ecd7c60769f368dc141cb6c31bf5c7d734f8fe72503e3e074
  support: supports
  summary: The S288C BAP3 entry links YDR046C to GeneID 851616, SGD S000002453 and
    RefSeq NP_010331.3 on NM_001180354.3. The reviewed protein has 604 residues.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-bap3-activity
  kind: authority
  reference: UniProtKB:P41815
  locator: '#/comments/1/subcellularLocations/0, #/uniProtKBCrossReferences/33, #/uniProtKBCrossReferences/34,
    #/uniProtKBCrossReferences/35 / #/comments/0/texts/0, #/uniProtKBCrossReferences/36'
  snapshot_sha256: a414cd5bd55c787ecd7c60769f368dc141cb6c31bf5c7d734f8fe72503e3e074
  support: supports
  summary: The reviewed comment identifies a multipass membrane protein. The high-throughput
    annotations include endoplasmic reticulum and mitochondrion. None of these entries
    localizes uptake of an aromatic amino acid. The Bap3 substrate list includes both
    tyrosine and tryptophan. The SGD direct assay term denotes amino acid transport
    in general.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-bap3-reporter
  kind: database
  reference: PMID:24150937
  locator: Sheet1, row 680, columns A, B, F, K, P, U, V and AA. Compare header row
    1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: YDR046C identifies BAP3. The control, DTT, peroxide, starvation, Pup2-DAmP
    and MA3 calls are vacuole membrane, vacuole membrane, punctate, vacuole, vacuole
    membrane and vacuole membrane, respectively.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-model-release
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/905, #/metabolites/669, #/metabolites/671'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: IND3ETHt allows one tryptophol to move from cytosol to extracellular space
    or in reverse. The gene rule is empty. The bounds alone cannot establish how extracellular
    tryptophol accumulated.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-model-cytosol
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/116, #/metabolites/623, #/metabolites/669, #/metabolites/657,
    #/metabolites/847, #/metabolites/860'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: ALCD26xi uses one cytosolic indole-3-acetaldehyde, one NADH and one proton
    to form one tryptophol and one NAD⁺. The lower bound is zero. The signed terms
    specify alcohol formation despite the aldehyde dehydrogenase label.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-model-matrix
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/117, #/genes/25, #/metabolites/629, #/metabolites/673, #/metabolites/668,
    #/metabolites/848, #/metabolites/862'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: ALCD26xim assigns YMR083W (ADH3) to mitochondrial reduction of indole-3-acetaldehyde
    with NADH and a proton to tryptophol and NAD⁺. All coefficients are one. The lower
    bound is zero.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-model-aldehyde
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/988, #/metabolites/623, #/metabolites/629'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: ID3ACALDtm allows transfer of one indole-3-acetaldehyde between cytosol
    and mitochondria. Its label proposes diffusion. The rule has no gene and gives
    no permeability measurement.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-model-alcohol
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/906, #/metabolites/669, #/metabolites/673'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: IND3ETHtm is written from cytosol to mitochondria with unit coefficients.
    Its negative lower bound permits return of mitochondrial tryptophol to cytosol.
    The gene rule is empty.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-model-adh4
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/116, #/genes/17, #/genes/8, #/genes/13, #/genes/18, #/genes/3'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: The cytosolic ALCD26xi rule gives ADH4, SFA1, ADH2, ADH5 and ADH1 as alternatives.
    Including ADH4 in this rule does not demonstrate a cytosolic Adh4 pool.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-model-pdc
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/907, #/genes/88, #/genes/84, #/genes/79, #/genes/92'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: INDPYRD gives PDC5, PDC1, PDC6 and ARO10 as alternative genes. A single
    gene rule cannot identify the active isozyme in an untyped yeast preparation.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-model-indoles
  kind: database
  reference: BiGG:iMM904
  locator: '#/metabolites/623, #/metabolites/629, #/metabolites/669, #/metabolites/673,
    #/metabolites/671'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: The cytosolic and mitochondrial id3acald entries have formula C10H9NO and
    list CHEBI:18086. The ind3eth entries in these compartments and outside the cell
    have formula C10H11NO and list CHEBI:17890. All five charges are zero.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-indole-carbon
  kind: primary_source
  reference: PMID:12499363
  locator: Dickinson et al. (2003), pp. 8030–8031, Tryptophan Catabolism in a Wild-type
    Strain. Fig. 4, p. 8032, substrate and T1/T2 assignments. Fig. 5 shows the proposed
    intermediates.
  snapshot_sha256: b6eec732ccb9d79d674fd56319e2afbee91888ffcd84e9693c422a747f304148
  support: supports
  summary: The labeled tryptophol resonances in IWD72 supernatant were assigned to
    C1 at 61.8 ppm and C2 at 27.3 ppm. They identify the alcohol derived from tryptophan.
    The spectrum does not identify the reductase, the electron donor or the compartment.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-aldehyde-transfer
  kind: database
  reference: BiGG:ID3ACALDtm
  locator: '#/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction'
  snapshot_sha256: 3ac39ad27f74aeada2a1389128d8733ba8294628d54a0a4edf1a1b07ea7f4a8c
  support: supports
  summary: ID3ACALDtm has one cytosolic indole-3-acetaldehyde as reactant and one
    mitochondrial molecule as product. The model list includes iMM904 for S288C.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-alcohol-transfer
  kind: database
  reference: BiGG:IND3ETHtm
  locator: '#/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction'
  snapshot_sha256: 6befa1586e1a50d212adbf511d875c559bdfb758e761c5bcd8a8dedd4a9b2fc3
  support: supports
  summary: IND3ETHtm has one cytosolic tryptophol on the left and one mitochondrial
    molecule on the right. Return to the cytosol uses the reverse direction.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-alcohol-release
  kind: database
  reference: BiGG:IND3ETHt
  locator: '#/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction'
  snapshot_sha256: 64dddcb8c2995adb2be1ea29b729b2b2295ce03996b5af8b76db567bf726868e
  support: supports
  summary: IND3ETHt places one tryptophol in cytosol on the left and one outside the
    cell on the right. The signed terms and compartment codes distinguish this reaction
    from IND3ETHtm.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-tat-medium
  kind: primary_source
  reference: PMID:14560004
  locator: PMC207609, Table 1 (t1), sec10, sec25 and Table 5 footnote.
  snapshot_sha256: e7bfe7a618cda75505a09b85c987db28e9d27b80f645754eb9e7f14fe60eade3
  support: supports
  summary: YPH499 derivatives FAC37 and FAB306 lack TAT1 and TAT2, respectively. The
    uptake test used labeled L-tryptophan. The Table 5 comparison used SD medium without
    tyrosine or phenylalanine. Each mutant retained the other permease.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-tat-rates
  kind: primary_source
  reference: PMID:14560004
  locator: PMC207609, Table 5 (t5), 0.1 MPa column and footnote.
  snapshot_sha256: e7bfe7a618cda75505a09b85c987db28e9d27b80f645754eb9e7f14fe60eade3
  support: supports
  summary: Mean uptake in pmol per 10⁷ cells per minute was 3.75 ± 0.69 in the wild
    type, 2.40 ± 0.56 without Tat1 and 3.76 ± 0.62 without Tat2. Values are means
    ± SD across 6, 5 and 11 experiments, respectively. The single-mutant rates are
    not additive contributions.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-pdc1-crystal-source
  kind: primary_source
  reference: PMID:19246454
  locator: Results, Overall Structures, Table 1, acknowledgments and coordinate deposit
    statement.
  snapshot_sha256: 06182d62588fcfae1d3c878b066c8b5772e5758b7152e157834af161e89f1586
  support: supports
  summary: The D28A and E477Q Pdc1 models each have one thiamine diphosphate and one
    Mg²⁺ per modeled subunit. The authors discuss possible damage to the E477Q thiazolium
    ring. The crystal models do not measure cofactor occupancy in wild-type cells.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-adh4-metal-assay
  kind: primary_source
  reference: PMID:3282541
  locator: resultList.result[0].abstractText, first two sentences and final sentence.
  snapshot_sha256: f343184bdada32aef4b019227f62210134871b15694c4c6e10d3b61c093746e2
  support: supports
  summary: The authors purified Adh4 after multicopy ADH4 expression in S. cerevisiae.
    Zinc activated the enzyme. Ferrous ions did not activate it in that experiment.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trp-model-version
  kind: database
  reference: https://bigg.ucsd.edu/api/v2/database_version
  locator: BiGG Models version response, bigg_models_version, api_version and last_updated.
  snapshot_sha256: 8c4e51728ae57c9727c2a00040f313d5e4a0d85948886cf7970e4ae03f7fff63
  support: supports
  summary: The database reports version 1.6.0, API v2, last updated 2019-10-31. The
    signed metabolite entries in four universal reactions agree with iMM904 for S288C.
    The individual model bounds determine which directions are available.
  accessed_at: '2026-12-20T06:47:42.800012Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Yeast acquired tryptophan and recovered labeled carbon in tryptophol. The
    graph distinguishes uptake capacity, compartment assignments and substrate-specific
    turnover. The three Pdc candidates and six individual NADH reductase assignments
    remain open.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  evidence_ids:
  - native
  - trp-aro8-construct
  - trp-aro8-state
  - trp-aro8-density
  - trp-pdc1-d28a
  - trp-pdc1-e477q
  - trp-adh1-metal
  - trp-adh4-metals
  - trp-adh4-location
  - trp-adh3-location
  - trp-pdc6-reporter
  - trp-pdc1-reporter
  - trp-aro10-reporter
  - trp-aro8-reporter
  - trp-aro9-reporter
  - trp-atlas-construct
  - trp-atlas-score
  - trp-aro9-pair
  - trp-aro8-pair
  - trp-model-transamination
  - trp-model-keto-acid
  - trp-model-substrate
  - trp-model-proton
  - trp-decarboxylase
  - trp-aro10-activity
  - trp-pdc-comparison
  - trp-tracer
  - trp-aldehyde-assay
  - trp-tat1-gene
  - trp-tat1-protein
  - trp-tat2-gene
  - trp-tat2-protein
  - trp-tat1-membrane
  - trp-tat2-membrane
  - trp-tat1-reporter
  - trp-tat2-reporter
  - trp-tat-construct
  - trp-tat-markers
  - trp-tat-location
  - trp-tat1-blot
  - trp-tat2-blot
  - trp-tat2-fusion
  - trp-tat2-periphery
  - trp-tat2-endosome
  - trp-tat-disruptions
  - trp-tat-uptake
  - trp-tat-substrate
  - trp-tat-gene-list
  - trp-tat-ratios
  - trp-expression-assay
  - trp-expression-control
  - trp-permease-ratios
  - trp-permease-abstract
  - trp-surface-equation
  - trp-surface-alias
  - trp-model-surface
  - trp-bap2-gene
  - trp-bap2-protein
  - trp-bap2-activity
  - trp-bap2-reporter
  - trp-bap3-gene
  - trp-bap3-protein
  - trp-bap3-activity
  - trp-bap3-reporter
  - trp-model-release
  - trp-model-cytosol
  - trp-model-matrix
  - trp-model-aldehyde
  - trp-model-alcohol
  - trp-model-adh4
  - trp-model-pdc
  - trp-model-indoles
  - trp-indole-carbon
  - trp-aldehyde-transfer
  - trp-alcohol-transfer
  - trp-alcohol-release
  - trp-tat-medium
  - trp-tat-rates
  - trp-pdc1-crystal-source
  - trp-adh4-metal-assay
  - trp-model-version
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Tat1 and Tat2 contribute to tryptophan uptake in a background-dependent
    manner. Extra Tat2, Bap2 or Bap3 raised uptake in M4238. Labeled tryptophol was
    recovered outside the cell. The substrate comparisons support Aro8, Aro9 and Aro10.
    The uptake curves, matched vector controls and localization reporters have distinct
    scopes. Tat2 distribution changed with external tryptophan. The structure of Aro8
    resolves an adduct in chain D and gives no uniform PLP count. The model permits
    mitochondrial access and extracellular release. The feeding results identify the
    direction of reduction without identifying a carrier or donor.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  evidence_ids:
  - native
  - trp-aro8-construct
  - trp-aro8-state
  - trp-aro8-density
  - trp-pdc1-d28a
  - trp-pdc1-e477q
  - trp-adh1-metal
  - trp-adh4-metals
  - trp-adh4-location
  - trp-adh3-location
  - trp-pdc6-reporter
  - trp-pdc1-reporter
  - trp-aro10-reporter
  - trp-aro8-reporter
  - trp-aro9-reporter
  - trp-atlas-construct
  - trp-atlas-score
  - trp-aro9-pair
  - trp-aro8-pair
  - trp-model-transamination
  - trp-model-keto-acid
  - trp-model-substrate
  - trp-model-proton
  - trp-decarboxylase
  - trp-aro10-activity
  - trp-pdc-comparison
  - trp-tracer
  - trp-aldehyde-assay
  - trp-tat1-gene
  - trp-tat1-protein
  - trp-tat2-gene
  - trp-tat2-protein
  - trp-tat1-membrane
  - trp-tat2-membrane
  - trp-tat1-reporter
  - trp-tat2-reporter
  - trp-tat-construct
  - trp-tat-markers
  - trp-tat-location
  - trp-tat1-blot
  - trp-tat2-blot
  - trp-tat2-fusion
  - trp-tat2-periphery
  - trp-tat2-endosome
  - trp-tat-disruptions
  - trp-tat-uptake
  - trp-tat-substrate
  - trp-tat-gene-list
  - trp-tat-ratios
  - trp-expression-assay
  - trp-expression-control
  - trp-permease-ratios
  - trp-permease-abstract
  - trp-surface-equation
  - trp-surface-alias
  - trp-model-surface
  - trp-bap2-gene
  - trp-bap2-protein
  - trp-bap2-activity
  - trp-bap2-reporter
  - trp-bap3-gene
  - trp-bap3-protein
  - trp-bap3-activity
  - trp-bap3-reporter
  - trp-model-release
  - trp-model-cytosol
  - trp-model-matrix
  - trp-model-aldehyde
  - trp-model-alcohol
  - trp-model-adh4
  - trp-model-pdc
  - trp-model-indoles
  - trp-indole-carbon
  - trp-aldehyde-transfer
  - trp-alcohol-transfer
  - trp-alcohol-release
  - trp-tat-medium
  - trp-tat-rates
  - trp-pdc1-crystal-source
  - trp-adh4-metal-assay
  - trp-model-version
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: Retain the resolved aminotransferase finding. Keep both isozyme findings
    open. Neither the uptake comparisons, cofactor counts nor bulk labeling isolates
    an individual alternative decarboxylase or reductase in its native compartment.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  evidence_ids:
  - native
  - trp-aro8-construct
  - trp-aro8-state
  - trp-aro8-density
  - trp-pdc1-d28a
  - trp-pdc1-e477q
  - trp-adh1-metal
  - trp-adh4-metals
  - trp-adh4-location
  - trp-adh3-location
  - trp-pdc6-reporter
  - trp-pdc1-reporter
  - trp-aro10-reporter
  - trp-aro8-reporter
  - trp-aro9-reporter
  - trp-atlas-construct
  - trp-atlas-score
  - trp-aro9-pair
  - trp-aro8-pair
  - trp-model-transamination
  - trp-model-keto-acid
  - trp-model-substrate
  - trp-model-proton
  - trp-decarboxylase
  - trp-aro10-activity
  - trp-pdc-comparison
  - trp-tracer
  - trp-aldehyde-assay
  - trp-tat1-gene
  - trp-tat1-protein
  - trp-tat2-gene
  - trp-tat2-protein
  - trp-tat1-membrane
  - trp-tat2-membrane
  - trp-tat1-reporter
  - trp-tat2-reporter
  - trp-tat-construct
  - trp-tat-markers
  - trp-tat-location
  - trp-tat1-blot
  - trp-tat2-blot
  - trp-tat2-fusion
  - trp-tat2-periphery
  - trp-tat2-endosome
  - trp-tat-disruptions
  - trp-tat-uptake
  - trp-tat-substrate
  - trp-tat-gene-list
  - trp-tat-ratios
  - trp-expression-assay
  - trp-expression-control
  - trp-permease-ratios
  - trp-permease-abstract
  - trp-surface-equation
  - trp-surface-alias
  - trp-model-surface
  - trp-bap2-gene
  - trp-bap2-protein
  - trp-bap2-activity
  - trp-bap2-reporter
  - trp-bap3-gene
  - trp-bap3-protein
  - trp-bap3-activity
  - trp-bap3-reporter
  - trp-model-release
  - trp-model-cytosol
  - trp-model-matrix
  - trp-model-aldehyde
  - trp-model-alcohol
  - trp-model-adh4
  - trp-model-pdc
  - trp-model-indoles
  - trp-indole-carbon
  - trp-aldehyde-transfer
  - trp-alcohol-transfer
  - trp-alcohol-release
  - trp-tat-medium
  - trp-tat-rates
  - trp-pdc1-crystal-source
  - trp-adh4-metal-assay
  - trp-model-version
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  evidence_ids:
  - projection
findings:
- finding_id: aminotransferase
  issue_key: tryptophan-20261212-aminotransferase
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Verify exact aromatic aminotransferase substrate pairs
  description: The resolved substrate pairs are tryptophan with 2-oxoglutarate for
    Aro8 and with phenylpyruvate for Aro9. The assignments combine the enzyme and
    genetic comparisons. Carrier uptake, reporter localization and Aro8 cofactor binding
    address separate questions.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  field_paths:
  - mechanistic_edges[id=edge-087]
  - mechanistic_edges[id=edge-043]
  - mechanistic_edges[id=edge-061]
  - mechanistic_edges[id=edge-079]
  - mechanistic_edges[id=cofactor-46a0dec0bfb8]
  - mechanistic_edges[id=aro9-encodes-enzyme]
  - mechanistic_edges[id=trp-uptake-to-aro8]
  - mechanistic_edges[id=trp-uptake-to-aro9]
  evidence_ids:
  - native
  - tryptophol-trace
  - tryptophan-kradolfer
  - tryptophan-urrestarazu
  - tryptophan-iraqui
  - scpdc-indolepyruvate
  - rosazza-yeast-aldehyde-feeding
  - pdc5-thdp-extracts
  - predecessor
  - source-bindings
  - aro9-gene
  - aro9-reaction
  - aro80-loss-and-rescue
  - aro80-tags
  - aro8-direction
  - trp-aro8-pair
  - trp-aro9-pair
  - trp-aro8-state
  - trp-aro8-construct
  - trp-aro8-density
  - trp-aro8-reporter
  - trp-aro9-reporter
  - trp-model-transamination
  - trp-surface-equation
  - trp-tat-substrate
  normalization_reason: The non-detection in the IWD72 supernatant is compatible with
    the direct aminotransferase assays in other preparations. It does not invalidate
    the previously supported amino acceptor assignments.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tryptophan-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001035Z-tryptophan-ehrlich-yeast-causal-graph
    finding_id: aminotransferase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-tryptophan-ehrlich-primary-aminotransferases
    finding_id: aminotransferase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-tryptophan-degradation-evidence-levels
    finding_id: aminotransferase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261217T093311Z-tryptophan-yeast-isotope-evidence
    finding_id: aminotransferase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261218T172636Z-yeast-tryptophol-aro80-regulation
    finding_id: aminotransferase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261219T005553Z-yeast-tryptophan-cofactor-and-zinc-response
    finding_id: aminotransferase
  disposition_reason: Keep the pair-specific finding resolved. The model gives a reversible
    2-oxoglutarate reaction. The phenylpyruvate evidence for Aro9 comes from the biochemical
    and genetic results. The link from a specific transported pool to either enzyme
    remains a prediction.
- finding_id: pdc-decarboxylase
  issue_key: tryptophan-20261212-pdc-decarboxylase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Individual Pdc substrate assignments remain unresolved for indole-3-pyruvate
  description: Recombinant Aro10 used indole-3-pyruvate. The yeast PDC preparation
    had unspecified isozyme composition. The genetic comparison removed the three
    Pdc proteins together. The model places all three in a gene rule with Aro10.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  field_paths:
  - mechanistic_edges[id=edge-037]
  - mechanistic_edges[id=edge-082]
  - mechanistic_edges[id=edge-085]
  - mechanistic_edges[id=edge-038]
  - mechanistic_edges[id=edge-045]
  - mechanistic_edges[id=edge-053]
  - mechanistic_edges[id=edge-081]
  - mechanistic_edges[id=cofactor-81ce8a7e7be7]
  - mechanistic_edges[id=cofactor-5cf6d8babbe2]
  - mechanistic_edges[id=pdc6-gfp-nucleus]
  - mechanistic_edges[id=pdc1-gfp-cytosol]
  - mechanistic_edges[id=aro10-encodes-enzyme]
  evidence_ids:
  - native
  - tryptophol-genetics
  - tryptophol-trace
  - tryptophan-kradolfer
  - tryptophan-urrestarazu
  - tryptophan-iraqui
  - scpdc-indolepyruvate
  - rosazza-yeast-aldehyde-feeding
  - pdc5-thdp-extracts
  - predecessor
  - source-bindings
  - aro10-gene
  - aro10-reaction
  - recombinant-aro10
  - aromatic-regulation
  - aro80-identity
  - aro80-tags
  - carbon-to-alcohol
  - pdc1-d28a-sites
  - pdc1-e477q-sites
  - pdc1-preparations
  - pdc-template
  - pdc-sample
  - trp-model-keto-acid
  - trp-decarboxylase
  - trp-aro10-activity
  - trp-pdc-comparison
  - trp-pdc1-d28a
  - trp-pdc1-e477q
  - trp-pdc1-crystal-source
  - trp-pdc1-reporter
  - trp-pdc6-reporter
  - trp-aro10-reporter
  - trp-model-pdc
  normalization_reason: The triple mutant removes the three Pdc activities together.
    The comparison with ESH380w constrains a shared contribution with Aro10, while
    the independent purified Aro10 and mixed PDC measurements retain different protein
    resolutions.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tryptophan-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001035Z-tryptophan-ehrlich-yeast-causal-graph
    finding_id: pdc-decarboxylase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-tryptophan-ehrlich-primary-aminotransferases
    finding_id: pdc-decarboxylase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-tryptophan-degradation-evidence-levels
    finding_id: pdc-decarboxylase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261217T093311Z-tryptophan-yeast-isotope-evidence
    finding_id: pdc-decarboxylase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261218T172636Z-yeast-tryptophol-aro80-regulation
    finding_id: pdc-decarboxylase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261219T005553Z-yeast-tryptophan-cofactor-and-zinc-response
    finding_id: pdc-decarboxylase
  disposition_reason: Keep Pdc1, Pdc5 and Pdc6 open. Neither the variant structures
    nor the reporter locations assign conversion of indole-3-pyruvate to an individual
    Pdc protein. The coefficients count modeled magnesium and thiamine diphosphate
    sites per chain.
- finding_id: aldehyde-reductase
  issue_key: tryptophan-20261212-aldehyde-reductase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Identify the yeast reductase and cofactor pair for indole-3-acetaldehyde
  description: The feeding and tracer studies support formation of tryptophol. They
    do not assign the six individual NADH reductions. The model permits mitochondrial
    aldehyde entry and alcohol return for Adh3 and includes Adh4 in a cytosolic gene
    rule despite its mitochondrial protein annotation.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  field_paths:
  - mechanistic_edges[id=edge-007]
  - mechanistic_edges[id=edge-012]
  - mechanistic_edges[id=edge-017]
  - mechanistic_edges[id=edge-035]
  - mechanistic_edges[id=edge-036]
  - mechanistic_edges[id=edge-066]
  - mechanistic_edges[id=edge-051]
  - mechanistic_edges[id=edge-055]
  - mechanistic_edges[id=edge-008]
  - mechanistic_edges[id=edge-026]
  - mechanistic_edges[id=edge-057]
  - mechanistic_edges[id=edge-060]
  - mechanistic_edges[id=edge-084]
  - mechanistic_edges[id=cofactor-d020d7cd99ba]
  - mechanistic_edges[id=cofactor-a5e2dcd48dc5]
  - mechanistic_edges[id=cofactor-ae583f346b28]
  - mechanistic_edges[id=adh3-gfp-mitochondria]
  - mechanistic_edges[id=adh1-to-tryptophol-release]
  - mechanistic_edges[id=adh2-to-tryptophol-release]
  - mechanistic_edges[id=adh3-to-alcohol-return]
  - mechanistic_edges[id=adh5-to-tryptophol-release]
  - mechanistic_edges[id=alcohol-return-to-extracellular-release]
  - mechanistic_edges[id=decarboxylation-to-aldehyde-transfer-1]
  - mechanistic_edges[id=decarboxylation-to-aldehyde-transfer-2]
  - mechanistic_edges[id=decarboxylation-to-aldehyde-transfer-3]
  - mechanistic_edges[id=decarboxylation-to-aldehyde-transfer-4]
  - mechanistic_edges[id=mitochondrial-aldehyde-to-adh3]
  - mechanistic_edges[id=sfa1-to-tryptophol-release]
  evidence_ids:
  - native
  - tryptophol-trace
  - alcohol-panel
  - tryptophan-kradolfer
  - tryptophan-urrestarazu
  - tryptophan-iraqui
  - scpdc-indolepyruvate
  - rosazza-yeast-aldehyde-feeding
  - pdc5-thdp-extracts
  - predecessor
  - source-bindings
  - carbon-to-alcohol
  - aromatic-regulation
  - terminal-orientation
  - adh1-identity
  - adh3-identity
  - adh4-identity
  - zap1-identity
  - adh-zinc-response
  - adh1-zinc-sites
  - adh4-metal-comparison
  - adh4-annotation
  - trp-aldehyde-assay
  - trp-tracer
  - trp-adh3-location
  - trp-adh4-location
  - trp-adh4-metal-assay
  - trp-adh4-metals
  - trp-adh1-metal
  - trp-indole-carbon
  - trp-model-cytosol
  - trp-model-matrix
  - trp-model-adh4
  - trp-model-aldehyde
  - trp-model-alcohol
  - trp-aldehyde-transfer
  - trp-alcohol-transfer
  - trp-alcohol-release
  - trp-model-release
  normalization_reason: The isotope experiment and the previous precursor feeding
    study establish distinct whole-cell endpoints. Neither experiment identifies a
    reductase. No tryptophan-specific yield was tabulated for an isolated ADH or Sfa1
    preparation.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tryptophan-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001035Z-tryptophan-ehrlich-yeast-causal-graph
    finding_id: aldehyde-reductase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-tryptophan-ehrlich-primary-aminotransferases
    finding_id: aldehyde-reductase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-tryptophan-degradation-evidence-levels
    finding_id: aldehyde-reductase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261217T093311Z-tryptophan-yeast-isotope-evidence
    finding_id: aldehyde-reductase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261218T172636Z-yeast-tryptophol-aro80-regulation
    finding_id: aldehyde-reductase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261219T005553Z-yeast-tryptophan-cofactor-and-zinc-response
    finding_id: aldehyde-reductase
  disposition_reason: Keep all six individual reductase assignments open. The Adh1
    structure has two zinc sites per chain. Purified Adh4 responded to zinc and showed
    no activation by iron. Neither result identifies the aldehyde substrate in these
    cells. Extracellular recovery leaves the exit mechanism and any mitochondrial
    contribution unresolved.
actions:
- action_id: resolve-aminotransferase
  description: Retain the two matched amino acceptor assignments with their original
    preparation limits. Keep the undetected intermediate in the isotope study distinct
    from the product observed in the enzyme assays.
  finding_ids:
  - aminotransferase
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tryptophan-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Identify primary evidence for each exact enzyme and material pair.
  - Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
  - Verify direction, cofactor, construct and compartmental scope.
- action_id: resolve-pdc-decarboxylase
  description: Retain the family-level biochemical evidence on the three substrate
    edges. Verify each gene-specific enzyme assignment with a preparation of known
    identity and a direct indolepyruvate assay.
  finding_ids:
  - pdc-decarboxylase
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tryptophan-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Identify primary evidence for each exact enzyme and material pair.
  - Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
  - Verify direction, cofactor, construct and compartmental scope.
- action_id: resolve-aldehyde-reductase
  description: Seek published forward measurements of indole-3-acetaldehyde reduction
    for each named yeast protein with the donor specified. Keep the prior qualitative
    whole-cell comparison separate.
  finding_ids:
  - aldehyde-reductase
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tryptophan-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Identify primary evidence for each exact enzyme and material pair.
  - Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
  - Verify direction, cofactor, construct and compartmental scope.
limitations:
- The amino acceptors were added to assay mixtures. Intracellular flux, isozyme dominance
  and compartmental metabolite transport remain unresolved.
- The 1982 X2180-series fractions were partially purified. The identity of each historical
  assayed polypeptide at sequence resolution remains unverified. Whole-cell complementation
  and PLP structural evidence retain distinct scopes.
- The PDC, ADH and compartmental findings retain the primary-source and preparation
  limits documented in the predecessor.
- The original paper identifies the substrate response of a yeast PDC preparation
  and leaves its strain and isozyme composition unspecified. The coupled assay measures
  NADH consumption and does not establish yeast reductase identity, direct CO2 measurements
  or in vivo flux.
- Table 3 jointly scores cultures of two named yeast strains. It gives no strain-separated
  numerical yield, reductase identity, donor measurement or flux partition. Indolepyruvate
  alone generated acid in the medium control. The input for the terminal reaction
  comes from the separate indoleacetaldehyde feeding row.
- The endpoint spectrum does not give a turnover rate, amino acceptor or electron
  donor. No indolepyruvate signal was detected under these conditions. The five-gene
  strain gave a small volumetric value despite the rounded normalized entry.
- The S288C database entries identify the reference genes and proteins. The transcription,
  localization and tracer studies used different strains and constructs. The assays
  reviewed here do not establish direct ligand binding to Aro80.
- Whole-cell labeling and extract assays answer different questions. The extracellular
  alcohol signal cannot distinguish the competing amino acceptors or assign a reductase.
- The upstream zinc response and the metal assignments do not allocate aldehyde reduction
  among the enzymes. In the zap1 mutant, recovery of ADH3 RNA during zinc limitation
  did not restore the Adh3-HA signal to its zinc-replete level.
- The recombinant Pdc1 and Adh1 structures establish modeled contacts. They do not
  measure wild-type intracellular occupancy, kinetic rates for the pathway intermediates
  or transport between compartments.
- The MH338-2a disruptions and the M4238 expression panel concern different backgrounds.
  The latter measures capacity relative to a vector control. The original Springer
  PDF identifies M4054 as the donor and parent of M4238. It repeats a pair of plasmid
  numbers for TAT1 and TAT2. The gene rows and ORFs distinguish these assignments.
  The PDF and MED abstract describe a single study.
- Table 2 shows a significant AGP1 increase for tyrosine and a below-threshold entry
  for tryptophan. The abstract and table do not substantiate the broader claim for
  Agp1 in the aromatic amino acid discussion. The Bap2 results show capacity under
  this comparison. Competition and medium composition limit extrapolation.
- The gradient study gives inconsistent promoter assignments for the N-terminal fusions.
  Its original blot and article count as one study. The C-terminal Tat2 fusion in
  the shift experiment and the atlas GFP reporters are distinct. Localization of Bap3
  at the vacuole does not identify a vacuolar uptake mechanism.
- The model specifies proton coefficients. The amino acid uptake measurements do not
  establish these ratios or pair a particular carrier with an aminotransferase. An
  annotation of a protein compartment cannot establish the location of turnover.
- The YPH499 deletion comparison in SD medium shows little effect of TAT2 loss, unlike
  the MH338-2a curves. Medium, strain background and the presence of another transporter
  limit extrapolation. The measured rates are not additive carrier contributions.
- The reconstruction supplies the three transfers of aldehyde or alcohol. It does
  not demonstrate movement across a mitochondrial membrane or identify a tryptophol
  exporter. The proposed return uses the reverse of the displayed reversible equation.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261219T005553Z-yeast-tryptophan-cofactor-and-zinc-response
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The deletion comparisons differ by genetic background and medium. External tryptophan
  affected the localization of tagged Tat2. Extracellular tryptophol does not establish
  mitochondrial transfer or identify the three candidate Pdc or six reductase activities.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
