# Scientific successor review of tryptophan degradation

- Review: 20261220T142727Z-yeast-tryptophan-uptake-and-mitochondrial-pools
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-20T14:27:24.464482Z
- Finished UTC: 2026-12-20T14:27:27.728749Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In budding yeast, Gap1 supported tryptophan uptake during nitrogen starvation. Ssy1 was required for the AGP1 reporter response. Agp1 transport remains a prediction. Loss of ARO8 increased the whole-cell tryptophan pool and ARO10 expression in separate comparisons. The individual Pdc and reductase assignments remain unresolved. Adh3 has a soluble matrix pool. The inner membrane assignment remains a prediction.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 1c3acf1ff5986cb256ab0688b427ebef99a26d6b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-214 | data/pathways/tryptophan-degradation.yaml | maintained | tryptophan degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-expression-and-mitochondrial-localization-1220/kgx | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-214 | 8448 passed, 3 skipped, 22 warnings in 8208.11s (2:16:48) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-214 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-214.

In budding yeast, Gap1 supported tryptophan uptake during nitrogen starvation. Ssy1 was required for the AGP1 reporter response. Agp1 transport remains a prediction. Loss of ARO8 increased the whole-cell tryptophan pool and ARO10 expression in separate comparisons. The individual Pdc and reductase assignments remain unresolved. Adh3 has a soluble matrix pool. The inner membrane assignment remains a prediction.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-214.

The S288C loci and protein links agree with the assignments for Aro8, Gap1 and Agp1. The Gcn4 disruption reduced ARO8 reporter expression. Rapamycin increased recruitment of tagged Gat1 and Gln3 at ARO9 and ARO10. Removing Aro80 nearly abolished the Gat1 increase and left residual Gln3 enrichment. These measurements complement the gene deletion data. Compared the internal and external tryptophan responses, uptake studies and the transporter gene rule. Checked 19 array samples and five probe assignments, recalculated the ARO10 expression ratio and checked 4,678 tryptophan Z scores and adjusted P values. The atlas and promoter studies used different constructs. The prior tracer, purified enzyme and partial fraction results retain their original scope. Checked the original latency controls, the alkali fractions, the ADH3 import comparisons and the solubility and proximity tables. Compared the protein assignments with the yeast locus records and reporter calls.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: gomodel:YeastPathways_PWY3O-214.

Keep the amino acceptor finding resolved. Retain both major findings. The three Pdc alternatives lack isozyme-specific turnover evidence. The six terminal reductions lack enzyme-specific forward measurements. The new regulation and pool comparisons do not resolve those steps.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-214.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### aminotransferase: Verify exact aromatic aminotransferase substrate pairs

major / resolved / confirmed; issue key: tryptophan-20261212-aminotransferase.

The enzyme assays and genetics support tryptophan with 2-oxoglutarate for Aro8 and with phenylpyruvate for Aro9. The ARO8 coding assignment agrees with the S288C clone. Free tryptophan was higher after ARO8 loss in two studies. The pool, reporter and kynurenine comparisons do not establish either amino acceptor or the contribution of each carrier. The Tat1 fractionation result concerns the site of entry. It does not identify which enzyme receives imported tryptophan.

Disposition: Keep the pair-specific finding resolved. The model gives a reversible 2-oxoglutarate reaction. The phenylpyruvate evidence for Aro9 comes from the biochemical and genetic results. The link from a specific transported pool to either enzyme remains a prediction.

### pdc-decarboxylase: Individual Pdc substrate assignments remain unresolved for indole-3-pyruvate

major / open / confirmed; issue key: tryptophan-20261212-pdc-decarboxylase.

Purified tagged Aro10 used indole-3-pyruvate. The additional transcript and promoter comparisons are specific to ARO10 expression. The separate yeast pyruvate decarboxylase preparation had unspecified isozyme composition. The genetic comparison removed all three Pdc proteins together. Neither the model alternatives nor the whole-cell measurements distinguish individual Pdc activities.

Disposition: Keep Pdc1, Pdc5 and Pdc6 open. Neither the variant structures nor the reporter locations assign conversion of indole-3-pyruvate to an individual Pdc protein. The coefficients count modeled magnesium and thiamine diphosphate sites per chain.

### aldehyde-reductase: Identify the yeast reductase and cofactor pair for indole-3-acetaldehyde

major / open / confirmed; issue key: tryptophan-20261212-aldehyde-reductase.

Whole-cell tracer and precursor-feeding studies support tryptophol formation. The dehydrogenase panel measured a different alcohol. The six individual reductions of indole-3-acetaldehyde with NADH remain provisional. The Adh3 branch requires unverified transfers. Adh3 import and matrix activity were measured with other substrates or readouts. The proteome map places mitochondrial Adh4 in the matrix. Its use in the modeled cytosolic reaction remains uncertain.

Disposition: Keep all six individual reductase assignments open. The Adh1 structure has two zinc sites per chain. Purified Adh4 responded to zinc and showed no activation by iron. Neither result identifies the aldehyde substrate in these cells. Extracellular recovery leaves the exit mechanism and any mitochondrial contribution unresolved.

## Recommended Actions And Acceptance Checks

### resolve-aminotransferase

Retain the substrate assignments within the original preparation limits. Keep carrier-to-enzyme transfers as predictions and distinguish kynurenine metabolism from the tryptophol pathway.

- Identify primary evidence for each exact enzyme and material pair.
- Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
- Verify direction, cofactor, construct and compartmental scope.

### resolve-pdc-decarboxylase

Keep the three individual Pdc assignments provisional. Look for a primary indole-3-pyruvate measurement tied to the identity of each Pdc preparation. Keep reporter signals and transcript ratios separate from catalytic rates.

- Identify primary evidence for each exact enzyme and material pair.
- Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
- Verify direction, cofactor, construct and compartmental scope.

### resolve-aldehyde-reductase

Retain the whole-cell conversion separately from the proposed enzyme assignments. Seek published measurements of indole-3-acetaldehyde reduction tied to each protein and electron donor. Verify the proposed compartment transfers independently.

- Identify primary evidence for each exact enzyme and material pair.
- Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
- Verify direction, cofactor, construct and compartmental scope.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/tryptophan-degradation.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 237 top-level edges and 96 references. The S288C loci and protein links agree with the assignments for Aro8, Gap1 and Agp1. The Gcn4 disruption reduced ARO8 reporter expression. Rapamycin increased recruitment of tagged Gat1 and Gln3 at ARO9 and ARO10. Removing Aro80 nearly abolished the Gat1 increase and left residual Gln3 enrichment. These measurements complement the gene deletion data. |
| predecessor | reviews/structured/20261220T064742Z-yeast-tryptophan-uptake-and-carbon-fate/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Keep the amino acceptor finding resolved. Retain both major findings. The three Pdc alternatives lack isozyme-specific turnover evidence. The six terminal reductions lack enzyme-specific forward measurements. The new regulation and pool comparisons do not resolve those steps. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-214; .temp/causal-graphs-2026-12-10/yeast-expression-and-mitochondrial-localization-1220/final-projection-reading.json and .temp/causal-graphs-2026-12-10/yeast-expression-and-mitochondrial-localization-1220/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. The source mappings are unchanged. The primary and auxiliary source files are distinguished by their checksums. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-expression-and-mitochondrial-localization-1220-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The S288C loci and protein links agree with the assignments for Aro8, Gap1 and Agp1. The Gcn4 disruption reduced ARO8 reporter expression. Rapamycin increased recruitment of tagged Gat1 and Gln3 at ARO9 and ARO10. Removing Aro80 nearly abolished the Gat1 increase and left residual Gln3 enrichment. These measurements complement the gene deletion data. |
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
| trp-pool-branch-chemistry | PMID:28939805; Discussion, first and second paragraphs on kynurenine aminotransferase activity and indolepyruvate. | supports | The authors distinguish formation of kynurenic acid from kynurenine from the separate aromatic aminotransferase reaction producing indolepyruvate from tryptophan. The latter assignment refers to earlier work. |
| trp-pool-branch-growth | DOI:10.1038/s41598-017-12392-6; Supplementary Figure S4A–B, page 5, and Figure S5, page 6. | supports | The ARO9 plasmid improved double-mutant growth in the tryptophan comparison. The separate diagram links tryptophan to indolepyruvate via Aro9 or Aro8. The growth assay and diagram leave the amino acceptor unspecified. |
| trp-pool-screen-design | PMID:27693354; STAR Methods, Strain Quality Management, Robust Estimation of Summary Statistics and Identification of Altered Metabolic Profiles, and Estimation of Intracellular Concentration. / Figure S5B legend, collection 1 and collection 2. STAR Methods, Yeast and Quality Control and Completeness. | supports | Of the deletion strains, 4,678 contributed profiles. The per-analyte Z tests use a robust estimate for the screened population with Benjamini–Hochberg adjustment. Concentrations use a population estimate of cell volume. These are neither matched pairs of cultures nor compartment-specific measurements. The main screen used a prototrophic derivative of the BY4741 deletion collection in minimal medium. A second collection served for selected comparisons. The Table S3 values refer to the main screen. |
| trp-pool-screen-reference | DOI:10.1016/j.cell.2016.09.007; Table S3, Overview, B2:B6 and robust_summary_statistics, A19:D19. | supports | The robust reference mean for tryptophan is 0.038978 mM and the standard deviation is 0.004993 mM. The normalized intracellular estimates in mM differ from the raw extract measurements in micromolar units. |
| trp-pool-aro8-pool | DOI:10.1016/j.cell.2016.09.007; Table S3, mmc3.xls. Compare data_raw, columns C–E and W, rows 1839 and 4338, with intracellular_concentration_mM, Z-score and p_value_Z-test, A1586:B1586 and T1586 in each sheet. | supports | The ARO8 deletion (YGL202W) has an estimated whole-cell free tryptophan concentration of 0.11746 mM. The reported Z score is 15.719 and the adjusted P value is 1.751e-52. The two extract rows have different batch codes. The analysis reports one normalized value for this locus. |
| trp-pool-aro9-pool | DOI:10.1016/j.cell.2016.09.007; Table S3, mmc3.xls. Compare data_raw, columns C–E and W, row 183, with intracellular_concentration_mM, Z-score and p_value_Z-test, A2012:B2012 and T2012 in each sheet. | supports | The ARO9 deletion (YHR137W) has an estimated whole-cell free tryptophan concentration of 0.04101 mM. The reported Z score is 0.407 and the adjusted P value is 0.9984. |
| trp-pool-aro8-chemostat | PMID:24733517; Page 40, Figure 4, Trp bars, legend and paragraph on intracellular pools. Page 37, Intracellular metabolites analysis. | supports | In steady-state chemostats the authors report 1.9-fold higher intracellular tryptophan in IMY081 (aro8Δ) than in CEN.PK113-7D. The overall amino acid pool rose 2.3-fold. The comparison used biological duplicates and dry-weight normalization. |
| trp-pool-aro8-locus | Entrez:852672; Gene-track_geneid, Entrezgene_source, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db, Gene-ref_syn and Entrezgene_locus, Gene-commentary_accession and Dbtag. | supports | NCBI Gene 852672 records ARO8 at YGL202W in S288C, with SGD S000003170. The transcript NM_001181067.1 links to NP_011313.1. The Swiss-Prot links include P53090. |
| trp-pool-aro8-protein | UniProtKB:P53090; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/23, #/uniProtKBCrossReferences/5, #/secondaryAccessions/0 | supports | The reviewed S288C entry for ARO8 links YGL202W to GeneID 852672, SGD S000003170 and NP_011313.1 on NM_001181067.1. The reference protein has 500 residues. D6VTV2 is a secondary accession for this entry. |
| trp-pool-aro8-clone | PMID:9491083; Pages 239–242, subcloning of ARO8, Figure 1A–B and Cloning and sequencing of the ARO8 gene of Σ1278b. / Page 241, Table 2, phenylalanine and tryptophan rows. | supports | The S288C insert from T451 restored aromatic aminotransferase I activity in the double mutant. The authors assigned complementation to the 500-codon ORF corresponding to YGL202W. They report the sequenced Σ1278b fragment as identical to the chromosome VII reference in this region. T451 gave 111 with phenylalanine and 2-oxoglutarate on ammonia and 11 with tryptophan and phenylpyruvate after induction. T458 gave 6 and 166, respectively, in nmol per minute per mg protein. This table does not assay tryptophan with 2-oxoglutarate. |
| trp-pool-gcn4 | UniProtKB:P03069; #/results/0/genes/0, #/results/0/organism/taxonId, #/results/0/sequence/length, #/results/0/uniProtKBCrossReferences/219, #/results/0/uniProtKBCrossReferences/222, #/results/0/uniProtKBCrossReferences/25 / #/results/0/comments/3/subcellularLocations/0 and #/results/0/uniProtKBCrossReferences/239. | supports | The reviewed S288C entry for GCN4 links YEL009C to GeneID 856709, SGD S000000735 and NP_010907.3 on NM_001178824.3. The reference protein has 281 residues. The reviewed Gcn4 entry lists the nucleus. The SGD annotation to GO:0005634 carries direct assay evidence. |
| trp-pool-gcn4-design | PMID:9491083; Pages 239–240, Table 1 and Chromosomal replacement of GCN4. / Page 240, Construction of the YCpARO8-lacZ and YCpARO9-lacZ fusion genes. Page 244, Table 3, notes a and c. | supports | IHI120 carries the gcn4 disruption in the Σ1278b family of strains. LEU2 replaces the region corresponding to the activation domain. The paper does not establish accumulation of a truncated protein. The low-copy ARO8 and ARO9 reporters contain upstream sequence and part of the coding region fused to lacZ. The readout is β-galactosidase activity in nmol per minute per mg protein, averaged over at least three independent experiments. |
| trp-pool-gcn4-result | PMID:9491083; Page 244, Table 3A, 23346c and IHI120, and Expression of ARO8. | supports | In ammonia medium the ARO8 reporter gave 60 in control 23346c and 23 in IHI120. With aminotriazole the values were 171 and 22, respectively. The upstream sequence contains a near match to a Gcn4 motif. These results do not measure binding. |
| trp-pool-aro9-locus | Entrez:856539; Entrezgene_gene/Gene-ref, Gene-ref_locus, Gene-ref_locus-tag and the SGD entry in Gene-ref_db. See also Gene-track_geneid. | supports | NCBI Gene 856539 is ARO9 at YHR137W. Its SGD identifier is S000001179. |
| trp-pool-aro9-design | PMID:9491083; Pages 239–240, Table 1, 30283b and 23346c, Figure 1C and Construction of the aro8Δ mutant. | supports | The authors compare the ura3 control 23346c with 30283b carrying aro8Δ1–1. This allele removes an internal segment of ARO8. It differs from the two aro8 alleles used for the extract comparisons in the companion paper. |
| trp-pool-aro9-reporter | PMID:9491083; Page 244, Table 3B, ammonia and urea rows for 23346c and 30283b. Page 245, Expression of ARO9. / Page 244, Table 3B, ammonia plus Trp and urea plus Trp. | supports | Without added tryptophan the ARO9 reporter gave at most 10 on either nitrogen source in 23346c and 260 on ammonia and 326 on urea in 30283b. The authors propose endogenous tryptophan or a related metabolite as an inducer. This comparison does not identify the signal. With added tryptophan the ARO9 reporter rose to 251 on ammonia and 2,500 on urea in 23346c. In 30283b lacking Aro8 function, the corresponding activities were 325 and 4,030. |
| trp-pool-aro9-transcripts | PMID:24733517; Page 39, Characterization of an aro8Δ strain, and p. 42, Figure 6 and discussion of strain dependence. | supports | The authors report high basal ARO9 expression in ammonium-grown CEN.PK113-7D and no differential ARO9 transcript signal in IMY081. The earlier reporter response in a different background need not generalize to this comparison. |
| trp-pool-aro10-locus | Entrez:851987; Entrezgene_gene/Gene-ref, Gene-ref_locus, Gene-ref_locus-tag and the SGD entry in Gene-ref_db. See also Gene-track_geneid. | supports | NCBI Gene 851987 is ARO10 at YDR380W. Its SGD identifier is S000002788. |
| trp-pool-aro10-reporter | PMID:24733517; Pages 38–39, Verification of SGA results and Table 4, ammonium column. Compare the text with the means in the table. / Page 39, Table 4, CEN.PK113-5D background, ammonium column and table note. | supports | In BY4741-derived strains, ARO10 reporter fluorescence was 29 for IMY079 and 176 for IMY065 (aro8Δ). In CEN.PK113-5D derivatives, IME185 and IMZ437 gave 26 and 165. These ratios of means are 6.07 and 6.35. The text reports eightfold. The ARO10 promoter reporter gave 165 in IMZ437 (aro8Δ), 15 in IMZ461 (aro80Δ) and 16 in IMZ458 (aro8Δ aro80Δ). These are fluorescence means from three biological replicates. The assay did not measure decarboxylase activity. |
| trp-pool-aro10-nitrogen | PMID:24733517; Page 39, Table 4, reference and aro8Δ rows in both backgrounds. Ammonium and phenylalanine columns and table note. | supports | On ammonium and phenylalanine, respectively, the ARO10 reporter gave 29 and 260 in IMY079, 176 and 253 in IMY065, 26 and 230 in IME185 and 165 and 260 in IMZ437. The lower signal on ammonium was less pronounced in both aro8Δ strains. Replacing ammonium with an aromatic inducer changes both variables. |
| trp-pool-aro10-transcripts | PMID:24733517; Pages 37 and 39, Transcriptome data analysis and chemostat results. Page 42, Figure 6, legend and broken vertical axis. | supports | The authors report 2.1-fold higher ARO10 transcript in IMY081 than in the reference. The figure combines the aro8Δ chemostat measurements with CEN.PK113-7D data attributed to GSE6405. The microarrays and the plasmid reporters differ in strain, assay and culture context. |
| trp-pool-microarray-legend | PMID:24733517; Pages 36–37, Transcriptome data analysis. Page 42, Figure 6, last sentence of the legend. | supports | The legend attributes both reference conditions to GSE6405. Its matrix identifies the phenylalanine group. GSE52256 contains both the deletion pair and a reference pair. Their within-series comparison does not establish which reference samples supplied the black bars in Figure 6. |
| trp-pool-microarray-design | DOI:10.1002/yea.3015; GSE52256, lines 6, 31–32, 40–43, 54–55 and 69. ARO8 probe 5223_at at line 4568. GPL90 annotation line 4527. | supports | The first two columns are CEN.PK113-7D samples BK6 and BK9. The other two are GRO41 and GRO42, CEN.PK113-5D derivatives with ura3-52, aro8Δ and pRS316. Mean ARO8 signal fell from 910.2 to 4.95. The genotypes differ in more than ARO8. |
| trp-pool-microarray-aro9 | DOI:10.1002/yea.3015; GSE52256, line 3731, probe 4386_at, GSM1261979–GSM1261982. GPL90 line 3690, YHR137W, GeneID 856539. | supports | ARO9 signals were 608.8 and 605.9 for the two reference samples and 505.3 and 490.7 for the deletion samples. The ratio of group means is 498.0 divided by 607.35, or 0.82. This is a descriptive contrast. The study did not call ARO9 differentially expressed. |
| trp-pool-microarray-aro10 | DOI:10.1002/yea.3015; GSE52256, line 5422, probe 6077_at, GSM1261979–GSM1261982. GPL90 line 5381, YDR380W, GeneID 851987. | supports | ARO10 signals were 77.9 and 107.6 in the reference pair and 204.0 and 182.7 in the deletion pair. The ratio of group means is 193.35 divided by 92.75, about 2.08. It agrees with the reported 2.1-fold change. These are deposited measurements from the same study. |
| trp-pool-reference-columns | PMID:17419774; GSE6405, lines 6–7, 16, 33–34, 42, 67 and 82. GSM147756–GSM147758 at lines 3744 and 5435. | supports | The summary mentions six nitrogen sources. The 15 sample titles identify three each with asparagine, proline, leucine, phenylalanine and methionine. The phenylalanine means are 1836.9 for ARO9 and 1996.3 for ARO10. No column in this matrix is labeled ammonium. |
| trp-pool-gat1 | UniProtKB:P43574; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/17, #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/4 / #/comments/1/subcellularLocations/0 and #/uniProtKBCrossReferences/32–33. | supports | The reviewed S288C entry for GAT1 links YFL021W to GeneID 850523, SGD S000001873 and NP_116632.1 on NM_001179945.1. The reference protein has 510 residues. The Gat1 entry lists the nucleus with ECO:0000305. SGD direct assay annotations cover both the cytoplasm and the nucleus. |
| trp-pool-gln3 | UniProtKB:P18494; #/results/0/genes/0, #/results/0/organism/taxonId, #/results/0/sequence/length, #/results/0/uniProtKBCrossReferences/17, #/results/0/uniProtKBCrossReferences/20, #/results/0/uniProtKBCrossReferences/4 / #/results/0/comments/2/subcellularLocations/0 and #/results/0/uniProtKBCrossReferences/33–34. | supports | The reviewed S288C entry for GLN3 links YER040W to GeneID 856763, SGD S000000842 and NP_010958.3 on NM_001178931.3. The reference protein has 730 residues. SGD direct assay annotations in the Gln3 record cover both cytosol and nucleus. A nuclear annotation does not imply constitutive nuclear residence. |
| trp-pool-gata-design | PMID:23651256; Page 1120, Introduction, opening paragraph on nitrogen catabolite repression. / Page 1124, Figure 2A and legend. Page 1132, Table 1 and Yeast strains, media and culture conditions. | supports | The paper uses Gat1 and Nil1 for the same yeast GATA activator. It distinguishes this factor from Gln3. The single deletion strains derive from BY4741. JHY201 lacks both GLN3 and GAT1. Figure 2A reports mRNA relative to ENO1 in rich medium with or without rapamycin, averaged over three independent experiments. |
| trp-pool-gat1-transcripts | PMID:23651256; Page 1124, Figure 2A–B, upper pair of plots, treated bars. Results on page 1123. / Page 1124, Figure 2A–B, middle pair of plots, treated bars. Results on page 1123. | supports | The ARO9 signal after rapamycin was lower in gat1Δ than in wild type. The gln3Δ gat1Δ double mutant retained a response. The residual increase was nearly lost in the additional gap1 deletion. The data allow an indirect contribution through amino acid entry. The ARO10 signal after rapamycin was lower in gat1Δ than in wild type. The gln3Δ gat1Δ double mutant retained a response. The residual increase was nearly lost in the additional gap1 deletion. The data allow an indirect contribution through amino acid entry. |
| trp-pool-gln3-transcripts | PMID:23651256; Page 1124, Figure 2A–B, upper pair of plots, treated bars. Results on page 1123. / Page 1124, Figure 2A–B, middle pair of plots, treated bars. Results on page 1123. | supports | The ARO9 signal after rapamycin was lower in gln3Δ than in wild type. The gln3Δ gat1Δ double mutant retained a response. The residual increase was nearly lost in the additional gap1 deletion. The data allow an indirect contribution through amino acid entry. The ARO10 signal after rapamycin was lower in gln3Δ than in wild type. The gln3Δ gat1Δ double mutant retained a response. The residual increase was nearly lost in the additional gap1 deletion. The data allow an indirect contribution through amino acid entry. |
| trp-pool-gat1-constructs | PMID:23651256; Page 1132, Table 1, JHY206 and JHY207, and strain methods. Page 1126, Figure 4A legend. | supports | JHY206 and JHY207 express genomic Gat1-TAP in ARO80 and aro80Δ backgrounds, respectively. The tagged strains served for chromatin immunoprecipitation. The expression series tests separate deletion strains. |
| trp-pool-gln3-constructs | PMID:23651256; Page 1132, Table 1, JHY208 and JHY209, and strain methods. Page 1126, Figure 4B legend. | supports | JHY208 and JHY209 express genomic Gln3-TAP in ARO80 and aro80Δ backgrounds, respectively. The tagged strains served for chromatin immunoprecipitation. The expression series tests separate deletion strains. |
| trp-pool-gat1-occupancy | PMID:23651256; Page 1126, Figure 4A, ARO9, GAP1 and CTT1 promoter groups. Page 1127, Figure 5B. / Page 1126, Figure 4A, ARO10, GAP1 and CTT1 promoter groups. Page 1127, Figure 5B. | supports | Gat1-TAP enrichment at the ARO9 promoter rose after rapamycin. In aro80Δ the increase was nearly absent. GAP1 retained enrichment and CTT1 was the negative control. In a separate minimal-medium comparison recruitment was evident with and without added tryptophan. Gat1-TAP enrichment at the ARO10 promoter rose after rapamycin. In aro80Δ the increase was nearly absent. GAP1 retained enrichment and CTT1 was the negative control. In a separate minimal-medium comparison recruitment was evident with and without added tryptophan. |
| trp-pool-gln3-occupancy | PMID:23651256; Page 1126, Figure 4B, ARO9, GAP1 and CTT1 promoter groups. Page 1127, Figure 5C. / Page 1126, Figure 4B, ARO10, GAP1 and CTT1 promoter groups. Page 1127, Figure 5C. | supports | Gln3-TAP enrichment at the ARO9 promoter rose after rapamycin. In aro80Δ the increase was smaller but remained detectable. GAP1 retained enrichment and CTT1 was the negative control. In a separate minimal-medium comparison recruitment was evident with and without added tryptophan. Gln3-TAP enrichment at the ARO10 promoter rose after rapamycin. In aro80Δ the increase was smaller but remained detectable. GAP1 retained enrichment and CTT1 was the negative control. In a separate minimal-medium comparison recruitment was evident with and without added tryptophan. |
| trp-pool-gata-urea | PMID:10207060; PMC84129, Table 6, rows 1 and 10–12, urea with tryptophan and table footnote. / PMC84129, Table 6, rows 1 and 10–12, ammonia with tryptophan, and the paragraph comparing single and double mutants. | supports | ARO9-lacZ activities in nmol per minute per mg were 2,500 for 23346c, 2,125 for 30505b (gln3Δ), 3,625 for SBS21 (nil1Δ) and 390 for 32164c (double deletion). Each single mutant retained strong expression. This assay used a plasmid reporter. On ammonia with tryptophan the reporter gave 175 in 23346c, 720 in 30505b, 280 in SBS21 and 300 in 32164c. The single gln3 deletion increased the signal. The double deletion did not suppress it in this condition. |
| trp-pool-gata-element | PMID:10207060; PMC84129, Table 7, all three reporter pairs on proline with tryptophan. | supports | The intact ARO9 reporter gave 2,260 in 23346c and 450 in the double mutant. The reporter lacking the aromatic induction element gave 47 and 25. A separate fusion of that element to a CYC1 reporter gave 6,480 and 1,808. The reporter data do not identify direct DNA contacts. |
| trp-pool-agp1-locus | Entrez:850333; Gene-track_geneid, Entrezgene_source, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db, Gene-ref_syn and Entrezgene_locus, Gene-commentary_accession and Dbtag. | supports | NCBI Gene 850333 records AGP1 at YCL025C in S288C, with SGD S000000530. The transcript NM_001178671.1 links to NP_009905.3. The Swiss-Prot links include P25376. WAP1 is a synonym of AGP1. |
| trp-pool-agp1-protein | UniProtKB:P25376; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/23, #/uniProtKBCrossReferences/3 / #/comments/0/texts/0 and #/genes/0/orderedLocusNames/0. | supports | The reviewed S288C entry for AGP1 links YCL025C to GeneID 850333, SGD S000000530 and NP_009905.3 on NM_001178671.1. The reference protein has 633 residues. The reviewed entry maps Agp1 to YCL025C. Its substrate list includes tyrosine and phenylalanine. It does not assign tryptophan in this list. |
| trp-pool-gap1-locus | Entrez:853912; Gene-track_geneid, Entrezgene_source, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db, Gene-ref_syn and Entrezgene_locus, Gene-commentary_accession and Dbtag. | supports | NCBI Gene 853912 records GAP1 at YKR039W in S288C, with SGD S000001747. The transcript NM_001179829.3 links to NP_012965.3. The Swiss-Prot links include P19145. |
| trp-pool-gap1-protein | UniProtKB:P19145; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/23, #/uniProtKBCrossReferences/26, #/uniProtKBCrossReferences/5, #/secondaryAccessions/0 / #/comments/0/texts/0 and #/genes/0/orderedLocusNames/0. | supports | The reviewed S288C entry for GAP1 links YKR039W to GeneID 853912, SGD S000001747 and NP_012965.3 on NM_001179829.3. The reference protein has 602 residues. D6VXA2 is a secondary accession for this entry. The reviewed entry assigns uptake of naturally occurring L-amino acids to the general amino acid permease at YKR039W. It does not partition tryptophan flux between importers. |
| trp-pool-ssy1-protein | UniProtKB:Q03770; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/16, #/uniProtKBCrossReferences/19, #/uniProtKBCrossReferences/3 | supports | The reviewed S288C entry for SSY1 links YDR160W to GeneID 851738, SGD S000002567 and NP_010444.1 on NM_001180467.1. The reference protein has 852 residues. |
| trp-pool-ssy1-reporter | PMID:9891035; PMC116030, Table 2, lines 1 and 6 and footnote. / PMC116030, Table 1, strains 23344c and 32501c. Table 2, footnote a. Compare Figures 5 and 7, strain numbers in the legends. | supports | Without added tryptophan the AGP1 reporter was at most 2. With tryptophan the value was 1,246 in 23344c and at most 2 in ssy1Δ. The footnote gives 30501c for the mutant, whereas Table 1 lists 32501c. These are β-galactosidase activities in nmol per minute per mg protein from the low-copy YCpAGP1-lacZ reporter. Table 2 compares a low-copy AGP1-lacZ reporter in 23344c and an ssy1 deletion strain numbered 30501c in the footnote. Table 1 and the two figure legends give 32501c for an ssy1 deletion. The mutant genotype in Table 2 supports the comparison. The exact strain number is uncertain. |
| trp-pool-external-signal | PMID:9891035; PMC116030, Table 4, lines 1 and 2 with footnote and adjacent Results. / PMC116030, Table 4, line 3 and footnote. | supports | With urea alone, intracellular tryptophan was 0.15 in 23346c and 10 in RE1 (trp2 feedback mutant), in nmol per mg dry weight. The ARO9 reporter rose from at most 2 to 93. The AGP1 reporter was at most 2 in both. This comparison separates endogenous accumulation from extracellular addition. In 30622a (gap1-92 agp1-1), intracellular tryptophan rose from 0.09 to 12 nmol per mg dry weight after external addition. AGP1 and ARO9 reporter activities rose from at most 2 to 560 and 80, respectively. The allele pair is distinct from the double deletion used for initial uptake rates. |
| trp-pool-external-scope | PMID:9891035; PMC116030, Results introducing Table 4 and discussion immediately following the intracellular tryptophan comparison. | supports | The authors distinguish induction of AGP1 by external amino acids from the response of ARO9 to the intracellular pool. They propose an external sensing role for Ssy1. The reporters do not establish direct ligand binding. |
| trp-pool-carrier-reporters | PMID:10207060; PMC84129, Table 4, all four strains and table footnote. | supports | With urea and tryptophan, ARO9-lacZ activity was 2,046 in 23346c, 1,900 in 30629c (gap1Δ), 3,085 in 30637a (wap1Δ) and 478 in 30633c (double deletion). With ammonia and tryptophan the values were 129, 281, 300 and 102. Units are nmol per minute per mg protein. |
| trp-pool-branch-method | PMID:28939805; Methods, Extraction of KYN and KA and LC/MS quantification. Table 1 and Figure 2B–C legend. | supports | The authors measured intracellular kynurenine and kynurenic acid in yeast extracts. The methods name the aro9Δ single mutant and the double mutant. Table 1 lists the BY4741-derived double mutant but omits a separate aro9Δ row. The figure and supplementary comparison used different LC/MS platforms. |
| trp-pool-branch-metabolites | PMID:28939805; Figure 2B–C, bars, caption and strain labels. Compare Figure S3 on page 4 of the supplement. | supports | With wild type set to 1, kynurenic acid was 0.22 in aro9Δ and 0.04 in aro8Δ aro9Δ. Kynurenine was 1.5 and 9.1, respectively. The figure reports n = 3. Neither measurement tracks the carbon of tryptophan into tryptophol. |
| trp-pool-branch-supplement | DOI:10.1038/s41598-017-12392-6; Supplementary Figure S3, page 4, fourth and fifth groups in both panels. | supports | The kynurenine bars for aro9Δ and aro8Δ aro9Δ are both between 1 and 2 relative to wild type. Both kynurenic acid bars lie below 1. The double mutant does not show the large kynurenine elevation seen in the main figure. These are visual intervals from a separate series. |
| trp-pool-gap1-design | PMID:24852066; PMC4285233, Experimental procedures, Strains and growth media, opening paragraph. Compare the legend to Figure 1B and F. | supports | The authors describe 21.983c (gap1Δ ura3-52), isogenic to Σ1278b, with empty pFL38 or YCpGAP1 for regular transport assays. Panel B labels the comparison wild type and gap1Δ. Panel F distinguishes the wild-type protein from two cysteine substitutions. Separate GFP fusions served for microscopy. |
| trp-pool-gap1-uptake | PMID:24852066; PMC4285233, Results, first transport comparison, Figure 1B, rightmost pair and legend. Original image mmi0093-0213-f1.jpg. / PMC4285233, Figure 1A–C, Results and Experimental procedures, Transport assays and Reproducibility of the results. | supports | In nitrogen-starved cells, the L-tryptophan bar for wild type lies between 10 and 15 and the gap1Δ bar below 2 nmol per minute per mg protein. These are visual intervals. The authors attribute most uptake to Gap1 under this condition. The study distinguishes initial uptake from the trehalase response and growth. The Results describe radiolabeled tryptophan, but the tracer list in Transport assays does not specify its isotope. The transport error bars represent biological standard deviations. |
| trp-pool-agp1-time-course | PMID:10207060; PMC84129, Results paragraph between Tables 3 and 4, labeled tryptophan accumulation and naming of WAP1. | supports | In urea-grown gap1Δ cells, labeled tryptophan uptake developed after substrate addition. The gap1Δ ycl025Δ-1 double mutant retained very low uptake. The report names YCL025c as WAP1 and describes the time courses without showing the data. This does not isolate transport by purified Wap1. |
| trp-pool-agp1-initial | PMID:9891035; PMC116030, Table 3, lines 5, 6 and 17 and footnote. Results on Agp1 specificity. | supports | The same strain numbers 30629c and 30633c gave initial labeled tryptophan uptake rates of 2 and 2 nmol per minute per mg protein after induction with citrulline. Phenylalanine rates were 16 and 3, and tyrosine rates were 5 and 1. This assay resolved no tryptophan contribution from Agp1. |
| trp-pool-carrier-model | BiGG:iMM904; #/reactions/1493, #/genes/29, #/genes/366, #/genes/369, #/genes/24, #/genes/28 | supports | TRPt2r allows uptake of one L-tryptophan together with one proton into cytosol, or the reverse. Its alternatives are TAT1, GAP1, TAT2, BAP2 and BAP3. The gene rule does not rank their contributions. |
| trp-pool-carrier-chemistry | BiGG:TRPt2r; #/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction | supports | TRPt2r balances one extracellular L-tryptophan and one extracellular proton against one of each in the cytosol. Its model list includes iMM904 for S288C. |
| trp-pool-carrier-constructs | PMID:10654085; pp. 318 and 320, Strains and media, plasmid provenance, Table 1 (cluster I) and TAT1 sequence comparison. PDF pages 2 and 4. / pp. 318–321, strain description, Amino-acid uptake, Results and Table 2, host description and notes a–c. PDF pages 2–5. | supports | The study maps TAT1 to YBR069C, TAT2 to YOL020W, BAP2 to YBR068C, BAP3 to YDR046C and AGP1 to YCL025C. The donor M4054 is described as isogenic to S288C and is the parent of M4238. The TAT1 sequence agreed with the 1994 report. Page 318 prints the same plasmid numbers for TAT1 and TAT2, so those numbers cannot distinguish the two constructs. The aromatic uptake comparisons used separate multicopy constructs with a constitutive TPI1 promoter in M4238 (ssy1 gap1). The control was the same host with empty vector. Proline supplied nitrogen. The authors measured accumulation of labeled amino acids in whole cells. This assay does not measure proton flux. |
| trp-pool-carrier-rates | PMID:10654085; p. 321, Table 2, Trp and Tyr columns, absolute and relative reference rows, bold type and notes b and c. PDF page 5. / p. 321, Table 2, BAP2, BAP3 and AGP1 rows, Trp and Tyr columns. Compare p. 317, abstract, and pp. 324–325, Aromatic amino acids. PDF pages 1, 5, 8 and 9. | supports | The reference rates were 0.48 for tryptophan and 0.92 for tyrosine in nmol per minute per mg dry weight. Each relevant test entry averages two measurements from independent clones. The authors report up to 50% variation below one in the absolute units. BO denotes a value below one and cannot establish zero uptake. Significant uptake ratios for tryptophan and tyrosine were 7.2 and 18 for BAP2 and 13 and 23 for BAP3. AGP1 gave 2.1 for tyrosine but BO for tryptophan. One sentence in the discussion groups Agp1 with carriers of all three aromatic substrates. The table and abstract do not establish increased tryptophan uptake by Agp1. The authors distinguish capacity from use in a competing mixture. |
| trp-pool-agp1-site | UniProtKB:P25376; #/comments/2/subcellularLocations/0 and #/uniProtKBCrossReferences/36 and /38. | supports | The Agp1 entry has a cell membrane comment by similarity. SGD annotates plasma membrane with direct assay evidence and endoplasmic reticulum from a high-throughput assay. |
| trp-pool-gap1-site | UniProtKB:P19145; #/comments/1/subcellularLocations and #/uniProtKBCrossReferences/46. | supports | The Gap1 entry reports cell and endoplasmic reticulum membranes. The plasma membrane annotation GO:0005886 carries SGD direct assay evidence. |
| trp-pool-carrier-atlas | PMID:24150937; Sheet1, row 1363, columns A, B, F, K, P, U, V and AA. Compare header row 1. / Sheet1, row 5083, columns A, B, F, K, P, U, V and AA. Compare header row 1. | supports | YCL025C identifies AGP1. The control, DTT, peroxide, starvation, Pup2-DAmP and MA3 calls are punctate, punctate, punctate, punctate, punctate and punctate, respectively. YKR039W identifies GAP1. The control, DTT, peroxide, starvation, Pup2-DAmP and MA3 calls are below threshold, cytosol, cytosol, cytosol, below threshold and below threshold, respectively. |
| trp-pool-gfp-design | DOI:10.1093/nar/gkt933; Advance access p. 1, Introduction, GFP library paragraph. | supports | The atlas used the yeast GFP collection with proteins tagged at their C termini and expressed under their natural promoters. |
| trp-pool-gfp-scoring | DOI:10.1083/jcb.201301120; pp. 839 and 847–848, GFP library, Image analysis and Detection of autofluorescence. | supports | GFP was integrated at the chromosomal locus. Locations were assigned manually. The detection threshold was the untagged mean plus 2.58 standard deviations for the condition, with exceptions for recognizable signals other than cytosol or ambiguous calls. |
| trp-pool-factor-atlas | PMID:24150937; Sheet1, row 3042, columns A, B, F, K, P, U, V and AA. Compare header row 1. / Sheet1, row 1976, columns A, B, F, K, P, U, V and AA. Compare header row 1. / Sheet1, row 4115, columns A, B, F, K, P, U, V and AA. Compare header row 1. | supports | YEL009C identifies GCN4. The control, DTT, peroxide, starvation, Pup2-DAmP and MA3 calls are nucleus, nucleus, nucleus, nucleus, nucleus and nucleus, respectively. YER040W identifies GLN3. The control, DTT, peroxide, starvation, Pup2-DAmP and MA3 calls are nucleus, nucleus, nucleus, nucleus, nucleus and nucleus, respectively. YFL021W identifies GAT1. The control, DTT, peroxide, starvation, Pup2-DAmP and MA3 calls are below threshold, cytosol, cytosol, cytosol, below threshold and below threshold, respectively. |
| trp-pool-probe-map | https://ftp.ncbi.nlm.nih.gov/geo/platforms/GPLnnn/GPL90/annot/GPL90.annot.gz; GPL90.annot.gz, line 28 and lines 3690, 4527, 4696, 5331 and 5381. ID, Gene symbol, Gene ID and Platform_ORF. | supports | The five probe sets 4386_at, 5223_at, 5392_at, 6027_at and 6077_at uniquely identify ARO9, ARO8, ACT1, ARO80 and ARO10, respectively, within this annotation. The two matrices share this platform. Their rows were compared by probe, without pooling separately processed series. |
| trp-pool-supplement-image | https://pmc-oa-opendata.s3.amazonaws.com/PMC5610271.1/41598_2017_12392_Fig2_HTML.jpg; Original Figure 2B–C, aro9Δ and aro8Δ aro9Δ, metabolites relative to wild type. | supports | Both mutants show a kynurenic acid deficit. The double mutant has a large kynurenine peak in the main figure. The supplementary comparison comes from a different analytical series and shows a much smaller change. The main image and article are one observation. |
| trp-pool-med-9891035 | https://europepmc.org/article/MED/9891035; Europe PMC MED JSON, #/resultList/result/0, pmid, doi, title and abstractText. | supports | The authors distinguish an external tryptophan signal from accumulation in the cell. The strain number discrepancy appears in the full article. The abstract and full article represent one study. |
| trp-pool-med-24852066 | https://europepmc.org/article/MED/24852066; Europe PMC MED JSON, #/resultList/result/0, pmid, doi, title and abstractText. | supports | The authors identify L-tryptophan as a Gap1 substrate and distinguish transport from the signaling response. The visual intervals come from the separate full figure. The abstract and full article represent one study. |
| trp-pool-med-24733517 | https://europepmc.org/article/MED/24733517; Europe PMC MED JSON, #/resultList/result/0, pmid, doi, title and abstractText. | supports | The record describes a change in intracellular amino acid composition after loss of ARO8. The individual tryptophan and reporter values come from the full paper. The abstract and full article represent one study. |
| trp-pool-gap1-agp1 | DOI:10.1016/j.cell.2016.09.007; Table S3, intracellular_concentration_mM, Z-score, p_value_Z-test and data_raw. GAP1 A2699:B2699 and T2699, raw W826. AGP1 A433:B433 and T433, raw W505. | supports | The GAP1 deletion (YKR039W) gave 0.03648 mM whole-cell free tryptophan, Z = -0.501, adjusted P = 0.9984. The AGP1 deletion (YCL025C) gave 0.04704 mM whole-cell free tryptophan, Z = 1.614, adjusted P = 0.6865. The screen does not measure transport or conversion rates. |
| trp-pool-tat1-tat2 | DOI:10.1016/j.cell.2016.09.007; Table S3, intracellular_concentration_mM, Z-score, p_value_Z-test and data_raw. TAT1 A227:B227 and T227, raw W3718. TAT2 A3897:B3897 and T3897, raw W2804. | supports | The TAT1 deletion (YBR069C) gave 0.03879 mM whole-cell free tryptophan, Z = -0.038, adjusted P = 0.9984. The TAT2 deletion (YOL020W) gave 0.03477 mM whole-cell free tryptophan, Z = -0.843, adjusted P = 0.9984. The screen does not measure transport or conversion rates. |
| trp-pool-bap2-bap3 | DOI:10.1016/j.cell.2016.09.007; Table S3, intracellular_concentration_mM, Z-score, p_value_Z-test and data_raw. BAP2 A226:B226 and T226, raw W3707. BAP3 A762:B762 and T762, raw W4039. | supports | The BAP2 deletion (YBR068C) gave 0.04520 mM whole-cell free tryptophan, Z = 1.246, adjusted P = 0.8647. The BAP3 deletion (YDR046C) gave 0.04037 mM whole-cell free tryptophan, Z = 0.279, adjusted P = 0.9984. The screen does not measure transport or conversion rates. |
| trp-pool-gcn4-screen | DOI:10.1016/j.cell.2016.09.007; Table S3, intracellular_concentration_mM, Z-score, p_value_Z-test and data_raw. GCN4 A1155:B1155 and T1155, raw W5057. | supports | The GCN4 deletion (YEL009C) gave 0.05819 mM whole-cell free tryptophan, Z = 3.848, adjusted P = 0.009765. The screen does not measure transport or conversion rates. |
| trp-pool-gata-screen | DOI:10.1016/j.cell.2016.09.007; Table S3, intracellular_concentration_mM, Z-score, p_value_Z-test and data_raw. GAT1 A1372:B1372 and T1372, raw W2020. GLN3 A1233:B1233 and T1233, raw W1337. | supports | The GAT1 deletion (YFL021W) gave 0.04568 mM whole-cell free tryptophan, Z = 1.342, adjusted P = 0.8378. The GLN3 deletion (YER040W) gave 0.04438 mM whole-cell free tryptophan, Z = 1.081, adjusted P = 0.9366. The screen does not measure transport or conversion rates. |
| trp-pool-decarboxylase-screen | DOI:10.1016/j.cell.2016.09.007; Table S3, intracellular_concentration_mM, Z-score, p_value_Z-test and data_raw. ARO80 A1048:B1048 and T1048, raw W5121. ARO10 A1019:B1019 and T1019, raw W5150. | supports | The ARO80 deletion (YDR421W) gave 0.03651 mM whole-cell free tryptophan, Z = -0.494, adjusted P = 0.9984. The ARO10 deletion (YDR380W) gave 0.03551 mM whole-cell free tryptophan, Z = -0.695, adjusted P = 0.9984. The screen does not measure transport or conversion rates. |
| local-kinetics | PMID:3546317; Europe PMC resultList.result[0].abstractText, cloned wild-type yeast ADH forms and the comparison with ethanol and butanol. | supports | The three cloned S. cerevisiae isozymes showed mainly ordered kinetics with ethanol. Adh2 had lower Michaelis and inhibition constants for ethanol. The longer-chain alcohol comparison with a substituted Adh1 does not establish the native Adh3 substrate range. |
| local-ndi1-control | PMID:10940011; PMC111347, Tables 1 and 6 with footnote a. Results on residual mitochondrial activity just before Table 6. | supports | CEN.PK209-1B lacks NDI1 and CEN.PK289-2B lacks ADH3 and NDI1. The reported latency is the difference after and before disruption of washed mitochondria. Table 6 presents one preparation per strain. The authors describe similar results with an independent preparation. |
| local-residual | PMID:10940011; PMC111347, Table 6, before, after and latency rows. Compare Results on alcohol dehydrogenase in the double mutant. | supports | Without NDI1, latent ethanol oxidation was 1.09 ± 0.03 with ADH3 and 0.31 ± 0.01 without it, in µmol per minute per mg mitochondrial protein. The corresponding pentanol activities were 0.06 ± 0.01 and below 0.01. Residual ethanol activity precludes assigning all mitochondrial activity to Adh3. |
| local-adh3-map | DOI:10.1038/s41467-017-00359-0; Supplementary Data 5, A2:Q2 and A16:Q16. Compare Supplementary Data 2, A7:E7 and S7, AF7, AS7, BF7, BS7, CF7, CS7 and DF7. | supports | ADH3 at YMR083W had mean supernatant to pellet ratios of 22.8749 after sonication and 24.6079 after carbonate. Its whole-yeast to mitochondrial ratio was 0.5795. G16 and Q16 mark soluble and matrix. The soluble, peripheral and integral scores were 0.9625, 0.0002 and 0. O16 is blank. |
| local-probe-comparison | PMID:40524011; PMC12317151, initial Results on APEX localization, Figure 1G–J and Figure EV1, especially panel C. | supports | The wild-type comparison used separate matrix and intermembrane space probes and a control without APEX. Mass spectrometry followed affinity recovery of labeled proteins. Inner membrane proteins showed mixed patterns depending on topology. Preferential labeling indicates proximity but cannot establish solubility. |
| local-adh3-proximity | DOI:10.1038/s44318-025-00486-1; Dataset EV1, Description A12:B20, Normalized signal sum A105:D105 and AC105:AN105, MR6 IMS - MR6 Su9 A175:G175 and MR6 Matrix - MR6 mock A74:G74. | supports | For Adh3 (P07246, YMR083W, S000004688), the log₂ difference for the intermembrane space probe minus matrix probe was −3.9566. Matrix probe minus mock was +4.5412. Both agree with differences of mean log₂ signals from four values per group in wild-type MR6. |
| local-adh4-map | DOI:10.1038/s41467-017-00359-0; Supplementary Data 5, A2:Q2 and A17:Q17. Compare Supplementary Data 2, A679:E679 and S679, AF679, AS679, BF679, BS679, CF679, CS679 and DF679. | supports | ADH4 at YGL256W had ratios of 6.2547 after sonication and 15.532 after carbonate. The latter mean uses two defined ratios. G17 and Q17 mark soluble and matrix. The soluble score is 0.9585. The whole-yeast to mitochondrial ratio is 9.0745, so the assignment need not apply to all cellular Adh4. |
| local-adh4-proximity | DOI:10.1038/s44318-025-00486-1; Dataset EV1, Description A12:B20, Normalized signal sum A183:D183 and AC183:AN183, MR6 IMS - MR6 Su9 A294:G294 and MR6 Matrix - MR6 mock, column A. | supports | For Adh4 (P10127, YGL256W, S000003225), the reported intermembrane space minus matrix log₂ difference is −4.9883. One intermembrane space value is missing. The available values alone yield −4.9740. All four mock signals are missing and there is no separate matrix versus mock result for Adh4. |
| local-matrix-annotation | UniProtKB:P07246; #/comments/9/subcellularLocations/0/location and #/uniProtKBCrossReferences/36, including the evidence lists. | supports | The matrix annotation SL-0170 cites PMIDs 1101965, 2188098 and 2943982. The SGD link to GO:0005759 cites PMID 3550419. These links identify sources, which address differing aspects of localization and import. |
| local-activity-latency | PMID:3550419; PMC365069, p. 298, Tables 1 and 2 with footnotes and Results describing the plasmid series in 900-17-1A. | supports | In the YEpADH3-9 comparison, 94% of ADH activity copurified with mitochondria and disruption unmasked activity sevenfold. Fumarase recovery was 76%. With YEpADH2, only 0.4% of ADH activity copurified with mitochondria. These are activity fractions, distinct from the earlier antigen measurements. |
| local-matrix-retention | PMID:3550419; PMC365069, pp. 298–299, Figure 5, Table 2 and Results on matrix localization and the m77 comparison. | supports | The intermembrane space marker was released while wild-type Adh3 activity remained with mitoplasts. The authors used this retention together with latency to infer a matrix location. They discuss possible binding outside the matrix for a modified precursor, m77, whose latency was only twofold. |
| local-precursor | PMID:3550419; PMC365069, p. 297, Figures 2–4 and Results on precursor and mature forms. Figure 4, lanes b–d. | supports | In cells expressing wild-type ADH3 from a plasmid, the larger band visible during labeling disappeared during the chase while the mature band persisted. The time course supports processing in yeast. The gel cannot establish the precise first residue of the mature protein. |
| local-antigen-strain | PMID:2937632; PMC1166709, pp. 161–162, initial Results, Table I note and discussion of the single genomic copy. Compare p. 163, Figure 3 caption. | supports | The Table I strain 900-17 lacked cytosolic Adh1 and Adh2 and carried intact ADH3 on a plasmid. The authors mention similar localization at genomic dosage without showing those data. The fusion assays used a different recipient, 900-17-1A, lacking all three isozymes. |
| local-antigen | PMID:2937632; PMC1166709, pp. 161–162, first Results subsection, Figure 1 and Table I A and B with footnotes. | supports | In strain 900-17 carrying YEpADH3-9, 68% of Adh3 antigen fractionated with mitochondria, compared with 66% for citrate synthase and 2% for hexokinase. After outer membrane disruption, 99% of Adh3 remained with mitoplasts versus 94% for citrate synthase and 44% for cytochrome b₂. |
| local-nad-latency | PMID:2937632; PMC1166709, pp. 161–162, Table I C and text on NAD⁺ accessibility. Page 165, final methods paragraph. | supports | Ethanol-dependent NAD⁺ reduction gave 94 mU per mg mitochondrial protein with intact mitochondria and 2,220 after solubilization. The authors interpret this latency as localization on the matrix side of the inner membrane. |
| local-alkali | PMID:2937632; PMC1166709, p. 162, Table I D and last paragraph in the left column, read with the final paragraph of p. 161. | supports | After alkali treatment 95% of Adh3 antigen was in the supernatant. For the integral membrane control cytochrome c₁, 90% was in the pellet. The authors leave two possibilities open, soluble matrix protein or loose association with the matrix face of the inner membrane. |
| local-precursor-entry | UniProtKB:P07246; #/features/0 and #/features/1 including locations, #/sequence/value positions 25–26 and #/sequence/length. | supports | The S288C entry assigns residues 1–24 of the 375-residue precursor to a transit peptide and starts the chain at Gln25. The next residue is Ser26. The transit feature cites PMID 2188098. |
| local-cleavage-proposal | PMID:2943982; PMC369115, Discussion on p. 3032, comparison to Adh1 and Adh2, proposed cleavage and N-terminal extension. | supports | The authors described a 27-residue extension relative to Adh1 and Adh2. Ser26 was a proposed mature N terminus, inferred from comparison with other proteins. The alignment length is not a measurement of the cleaved segment. |
| local-import | PMID:2188098; PMC360641, p. 2803, initial Results and controls, p. 2804, Figure 1A, WT lanes, and p. 2806, Discussion. | supports | The protected product from wild-type precursor in isolated yeast mitochondria migrated as a mature species. The authors report loss of protection after mitochondrial lysis without showing the control. Their analysis distinguishes translocation into the matrix from removal of the presequence. |
| local-mature | PMID:2188098; PMC360641, pp. 2805–2806, Mature amino terminus of ADH III and Figure 4 with the following interpretation. | supports | Direct sequencing of the purified wild-type enzyme was unsuccessful. Radiolabel peaks in cycles 4 and 5 for alanine and cycle 6 for isoleucine placed the start of the matrix protease product at Gln25 in vitro. The authors explicitly leave the in vivo start unconfirmed. |
| local-map-design | PMID:28819139; PMC5561175, Quantitative mapping of mitochondrial proteins, Figure 1 and Methods on yeast strains, sample preparation and statistical classification. | supports | The study of YPH499 derivatives used two biological replicates with label reversal. Sonication separated soluble protein from the membrane fraction. Carbonate also released peripheral proteins. Classification used both ratios. The class scores do not give the fraction of protein present at each site. |
| local-class-design | PMID:28819139; PMC5561175, Integrating a map of submitochondrial protein distribution, Figure 4f and Methods on inner and outer membrane assignment. | supports | The study integrated the fractionation results with outer membrane and intermembrane space reference proteomes. Solubility and matrix assignment are distinct results. Direct comparison of membrane fractions concerned integral proteins. |
| local-early-isozyme | PMID:1101965; Europe PMC resultList.result[0].abstractText, comparison of isolated mitochondria with total cellular activity. | supports | The authors assigned the activity in their isolated mitochondria to Adh3 and estimated at most 10% of total cellular activity in mitochondria. Electrophoresis resolved five sub-bands. The abstract does not localize them to a mitochondrial subcompartment. |
| local-atlas-design | DOI:10.1093/nar/gkt933; Advance access p. 1, Introduction, GFP library paragraph. | supports | The atlas used the yeast GFP collection with proteins tagged at their C termini and expressed under their natural promoters. |
| local-atlas-scoring | DOI:10.1083/jcb.201301120; pp. 839 and 847–848, GFP library, Image analysis and Detection of autofluorescence. | supports | GFP was integrated at the chromosomal locus. Locations were assigned manually. The detection threshold was the untagged mean plus 2.58 standard deviations for the condition, with exceptions for recognizable signals other than cytosol or ambiguous calls. |
| local-adh3-atlas | PMID:24150937; Sheet1, A518 and B518, then F, K, P, U, V and AA on row 518. Headers in row 1. | supports | YMR083W corresponds to ADH3. The calls for control, DTT, peroxide, starvation, Pup2-DAmP and MA3 are mitochondria, mitochondria, mitochondria, mitochondria, mitochondria and mitochondria, respectively. |
| local-membrane-annotation | UniProtKB:P07246; #/comments/9/subcellularLocations/1/location and #/uniProtKBCrossReferences/35, including both evidence lists. | supports | UniProtKB assigns SL-0168 and GO:0005743. Both cite only PMID 2937632 for this location. The two fields repeat one interpretation of the same experiment. |
| local-contamination | PMID:28819139; PMC5561175, Identification of novel mitochondrial proteins, Figure 3 and comparison of yeast to mitochondrial abundance. | supports | The authors discuss co-isolation of proteins from other compartments and multiple localization. Lower whole-yeast to mitochondrial ratios indicate mitochondrial enrichment. The ratio alone cannot localize a protein within mitochondria. |
| local-ambiguous | DOI:10.1038/s41467-017-00359-0; Supplementary Data 5, A2:Q2 and A14:Q15. Compare the class flags in G–J to the model scores in K–M. | supports | ADH1 and ADH2 both carry the ambiguous flag in J and no compartment flag in N–Q. Their whole-yeast to mitochondrial ratios are 18.8 and 31.0. Their recovery in the preparation alone does not confirm mitochondrial residence. |
| local-adh1-proximity | DOI:10.1038/s44318-025-00486-1; Dataset EV1, Normalized signal sum A16:D16 and AC16:AN16, MR6 IMS - MR6 Su9 A286:G286 and MR6 Matrix - MR6 mock A102:G102. | supports | For Adh1, the intermembrane space versus matrix log₂ difference was +4.4123. Matrix versus mock was −4.9651. This contrasts with Adh3. Relative enrichment over the matrix probe alone cannot distinguish the intermembrane space from material outside mitochondria. |
| local-sites | UniProtKB:P07246; #/features/2 and #/features/6 through #/features/12, ligand, location and evidence for each feature. | supports | All eight zinc-binding site features, at precursor positions 71, 94, 95, 125, 128, 131, 139 and 181, trace to P00330. Eight annotated positions do not imply eight ions or establish occupancy in yeast. |
| local-conservation | PMID:2943982; PMC369115, p. 3032, Table 5 and first paragraph beneath it. | supports | The Adh3 sequence conserved the sites compared with yeast Adh1 for the active site, cofactor and noncatalytic zinc. The comparison does not measure bound zinc in purified Adh3. |
| local-linkage | PMID:2943982; PMC369115, pp. 3027 and 3029, disruption results, Figure 5 and Integration of the cloned gene at the ADH3 locus. | supports | The disrupted locus gave the expected DNA fragment shift. After crossing strain 900-17-101a with SF4-1B, all spores lacked Adh3 activity. The authors identify ADH3 as the structural gene for the third yeast isozyme. |
| local-adh3-activity | PMID:2943982; PMC369115, p. 3027, Table 3, activity columns for glucose and glycerol-lactate. | supports | In 900-17-1A the two activities were below 2 and below 3 mU per mg protein. With YEpADH3-9 in the same recipient they were 580 and 1,900, respectively. Strain 301.10a with chromosomal ADH3 gave 150 and 450. The plasmid comparison does not measure native abundance. |
| local-adh3-ha | PMID:17139254; Fig. 7F, p. 5732, and ADH3 expression results, p. 5731. Compare WT, ABY71 and ABY74. | supports | The authors tagged Adh3 at its C terminus with three HA epitopes. Adh3-HA was prominent in the zinc-replete samples and weak during zinc limitation even in the zap1 mutant. |
| local-fusion | PMID:2937632; PMC1166709, pp. 162–163, Figures 1–3 and Table II, mitochondrial and cytosolic columns. | supports | The intact Adh3 construct gave 78% mitochondrial and 21% cytosolic antigen. Replacing the first 28 residues in the Adh1/3 or Adh2/3 fusion shifted these percentages to 5 and 92 or 8 and 89, respectively. The Adh3/2 fusion containing the first 48 Adh3 residues gave 80% mitochondrial antigen. |
| local-fusion-latency | PMID:2937632; PMC1166709, p. 163, Table III and notes. Compare Figure 1 and the separate assay in Table I C. | supports | In the fusion series the mitochondrial fraction showed 34-fold unmasking for intact Adh3 and 55-fold for Adh3/2. This series used a different detergent from Table I. Targeting of a chimera does not establish membrane attachment of native Adh3. |
| local-tat1-map | DOI:10.1038/s41467-017-00359-0; Supplementary Data 5, A2:Q2 and A806:Q806. Compare the individual ratios in Supplementary Data 2, row 998, and Supplementary Data 4, first sheet A157:D157 and individual datasets MQ, row 158. | supports | For Tat1 (YBR069C), I806 and O806 mark integral protein and inner membrane. The integral score is 0.9179. The whole-yeast to mitochondrial ratio is 1.2880. The supernatant to pellet means are 0.1848 and 0.4984. Only one carbonate ratio was available. |
| local-tat1-depletion | PMID:28819139; PMC5561175, Figure 4a–c and Methods on identification of integral inner and outer membrane proteins. Compare Supplementary Data 4, individual datasets MQ, A158:AE158. | supports | The study inferred inner membrane location from depletion in the outer membrane relative to total membranes. For Tat1 the three outer membrane intensities read zero. Relative values of 0, 0.0001 and 0 give a mean of 0.0000333. This comparison does not isolate Tat1 in a purified inner membrane fraction. |
| local-tat1-entry | UniProtKB:P38085; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/24, #/uniProtKBCrossReferences/6 | supports | The S288C TAT1 entry links YBR069C to GeneID 852361, SGD S000000273 and RefSeq NP_009625.1 on NM_001178417.1. The reviewed protein has 619 residues. |
| local-tat1-design | PMID:14560004; PMC207609, sec6, Plasmid construction, and Table 2 (t2), p3HA-TAT1c and p3HA-TAT2c. | supports | The methods describe N-terminal triple-HA fusions expressed from their respective promoters in YCplac33. Table 2 lists the TAT2 promoter for p3HA-TAT1c and the TAT1 promoter for p3HA-TAT2c. The discrepancy prevents a firm promoter assignment. |
| local-tat1-fraction | PMID:14560004; PMC207609, sec22, Subcellular localization, and Fig. 6A legend. | supports | The authors compared 11 sucrose gradient fractions from wild-type cells bearing either tagged construct. They identify Pma1 as a plasma membrane marker, Pep12 as endosomal, Vps10 as Golgi and ALP as vacuolar. |
| local-tat1-blot | DOI:10.1128/mcb.23.21.7566-7584.2003; PMC207609, f6, panel A, Tat1 and Pma1 rows. Panel B, wild-type P13 and P100. | supports | The strong Tat1 bands are at the dense end of the gradient near Pma1. The wild-type Tat1 and Pma1 bands in panel B are both stronger in P13 than in P100. |
| local-tat1-conclusion | PMID:14560004; PMC207609, sec22, paragraph interpreting Fig. 6A. | supports | The authors place most tagged Tat1 at the plasma membrane and most tagged Tat2 on internal membranes, with a smaller Tat2 pool at the plasma membrane. |
| local-tat1-atlas | PMID:24150937; Sheet1, A644 and B644, then F, K, P, U, V and AA on row 644. Headers in row 1. | supports | YBR069C corresponds to TAT1. The calls for control, DTT, peroxide, starvation, Pup2-DAmP and MA3 are cell periphery, cell periphery, cell periphery, cytosol, cell periphery and cell periphery, respectively. |
| local-adh4-entry | UniProtKB:P10127; #/genes/0, #/uniProtKBCrossReferences/19 and #/comments/7/subcellularLocations/0/location. | supports | P10127 is the ADH4 product at YGL256W, SGD S000003225. The location annotation SL-0173 gives the organelle. It does not distinguish matrix from other mitochondrial compartments. |
| local-solubility-repeats | https://pmc-oa-opendata.s3.amazonaws.com/PMC5561175.1/41467_2017_359_MOESM4_ESM.xlsx; Supplementary Data 2, rows 7, 679 and 998. See row 3 for ratios in S, AF, AS, BF, BS, CF, CS and DF and unique peptide counts in L, Y, AL, AY, BL, BY, CL and CY. | supports | Adh3 had 15 to 33 unique peptides in each of the eight measurements. Direction-corrected means reproduce 22.8749 after sonication and 24.6079 after carbonate. Adh4 has two defined carbonate ratios and Tat1 has one. Undefined values were omitted from the corresponding checks. |
| local-med-2937632 | https://europepmc.org/article/MED/2937632; Europe PMC MED JSON, #/resultList/result/0. See title, pmid, doi and abstractText. | supports | The abstract describes a location inside the inner membrane. The full text clarifies that the authors mean the matrix side and leave attachment open. The abstract and article report the same study. |
| local-med-10940011 | https://europepmc.org/article/MED/10940011; Europe PMC MED JSON, #/resultList/result/0. See title, pmid, doi and abstractText. | supports | The authors report residual alcohol dehydrogenase activity without ADH3 and NDI1. The substrate-specific values are in Table 6. The abstract and article report the same study. |
| local-med-2188098 | https://europepmc.org/article/MED/2188098; Europe PMC MED JSON, #/resultList/result/0. See title, pmid, doi and abstractText. | supports | The authors identify Gln25 as the start of mature wild-type Adh3. The full paper limits the direct determination to material processed in vitro. The abstract and article report the same study. |
| local-med-2943982 | https://europepmc.org/article/MED/2943982; Europe PMC MED JSON, #/resultList/result/0. See title, pmid, doi and abstractText. | supports | The authors identify the structural gene by integration and distinguish a sequence extension from the rest of the protein. The abstract and article report the same study. |
| local-med-3550419 | https://europepmc.org/article/MED/3550419; Europe PMC MED JSON, #/resultList/result/0. See title, pmid, doi and abstractText. | supports | The authors report a larger Adh3 precursor and its conversion to a smaller form in yeast. Matrix assignment in the paper uses latency and fractionation together. The abstract and article report the same study. |
| local-membrane-repeats | https://pmc-oa-opendata.s3.amazonaws.com/PMC5561175.1/41467_2017_359_MOESM6_ESM.xlsx; Supplementary Data 4, first sheet A157:D157 and individual datasets MQ, headers and A158:AE158. | supports | Tat1 has two, three and two unique peptides in the three comparisons. All three total membrane intensities are positive. The reported outer membrane intensities and ratio counts read zero. The three relative values in L, U and AD are 0, 0.0001 and 0. The mean is consistent with the summary sheet. This contrast cannot exclude material from nonmitochondrial membranes. |

## Limits And Additional Notes

- The Gap1 comparison used nitrogen-starved cells. The Figure 1B values are visual intervals. The Agp1 studies differ in induction and timing. One describes uptake without showing the time course, another reports equal initial rates and a third gives a result below its reporting threshold.
- The ssy1 deletion strain is 30501c in the Table 2 footnote and 32501c in Table 1 and two legends. The result concerns reporter induction. It does not establish direct binding or transport of tryptophan by Ssy1.
- The ARO10 reporter means give about sixfold differences on ammonium, while the text reports eightfold. The separate transcript ratio is 2.08 within GSE52256. The GSE6405 matrix lacks an ammonium-labeled column despite the Figure 6 attribution. The reference samples for the plotted bars remain uncertain.
- The ARO9 reporter results depend on nitrogen source and background. The deletion comparisons do not prove direct repression by Aro8. The Gcn4 motif is not a binding measurement. The GFP, TAP and promoter fusions report distinct properties.
- Deletion-screen estimates use the screened population as reference. The six single carrier deletions did not give a significant tryptophan shift after correction. That does not exclude substrate uptake. The GCN4 deletion affected the free pool without identifying the intermediates responsible.
- The double mutant had a much larger kynurenine signal in the main experiment than in the supplementary series. The two platforms and the growth comparison cannot quantify flux to tryptophol. Source images, matrices, articles and their abstracts are linked representations of the same studies.
- Adh3 latency, retention, import and fractionation support a soluble matrix pool. Alkali released 95% of the antigen. Loose association with the inner membrane is possible. Neither membrane integration nor the fraction bound in vivo is established.
- The ADH3 deletion in an ndi1 background left about 28% of the latent ethanol oxidation signal in the tabulated preparation. The two strains do not identify the source of the remaining activity. The tagged reporters, modified precursors and native protein have different evidential scopes.
- The solubility and proximity scores classify relative enrichment. Missing intensities limit the comparisons. The article, supplementary tables, figures and indexed abstract of each study count as one study.
- The Adh4 classification applies to the mitochondrial preparation. A high whole-cell to mitochondrial ratio and incomplete probe controls limit its interpretation. A cytosolic pool remains possible. Neither location by itself verifies an aldehyde transfer or a reductase assignment.
- Tat1 followed the plasma membrane marker. Its inner membrane assignment in the proteome map depends on relative depletion in the outer membrane comparison. The data do not establish a mitochondrial tryptophan transport step.
- The nitrogen-starvation comparison supports Gap1 transport. Induction of the AGP1 reporter requires Ssy1, but the uptake experiments disagree about Agp1. A whole-cell tryptophan increase and a separate ARO10 expression change cannot specify which enzyme reduces the aldehyde.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T142727Z-yeast-tryptophan-uptake-and-mitochondrial-pools
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of tryptophan degradation
started_at: '2026-12-20T14:27:24.464482Z'
finished_at: '2026-12-20T14:27:27.728749Z'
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
summary: In budding yeast, Gap1 supported tryptophan uptake during nitrogen starvation.
  Ssy1 was required for the AGP1 reporter response. Agp1 transport remains a prediction.
  Loss of ARO8 increased the whole-cell tryptophan pool and ARO10 expression in separate
  comparisons. The individual Pdc and reductase assignments remain unresolved. Adh3
  has a soluble matrix pool. The inner membrane assignment remains a prediction.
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
  - path: data/pathways/tryptophan-degradation.yaml
    sha256: 6f8ccac5e8d7eadfe76dc847d55279d927724134b33d0cb892a5b8be334ed7cb
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-expression-and-mitochondrial-localization-1220-application.json
    sha256: 3457769b95c8f7dad3140e877bae65b77ea980857ff9d762d7d716183a4f306c
    role: context
  - path: reviews/structured/20261220T064742Z-yeast-tryptophan-uptake-and-carbon-fate/review.yaml
    sha256: 88f9bebb98d57979c90938c8498cc83e522894f5c0c2ac3fc42b1c76ce2f3eaf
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
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-expression-and-mitochondrial-localization-1220/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-expression-and-mitochondrial-localization-1220/kgx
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
  summary: 8448 passed, 3 skipped, 22 warnings in 8208.11s (2:16:48)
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
  accessed_at: '2026-12-20T14:27:27.728749Z'
  support: supports
  snapshot_sha256: 6f8ccac5e8d7eadfe76dc847d55279d927724134b33d0cb892a5b8be334ed7cb
  summary: The record has 237 top-level edges and 96 references. The S288C loci and
    protein links agree with the assignments for Aro8, Gap1 and Agp1. The Gcn4 disruption
    reduced ARO8 reporter expression. Rapamycin increased recruitment of tagged Gat1
    and Gln3 at ARO9 and ARO10. Removing Aro80 nearly abolished the Gat1 increase
    and left residual Gln3 enrichment. These measurements complement the gene deletion
    data.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261220T064742Z-yeast-tryptophan-uptake-and-carbon-fate/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-20T14:27:27.728749Z'
  support: context_only
  snapshot_sha256: 88f9bebb98d57979c90938c8498cc83e522894f5c0c2ac3fc42b1c76ce2f3eaf
  summary: Keep the amino acceptor finding resolved. Retain both major findings. The
    three Pdc alternatives lack isozyme-specific turnover evidence. The six terminal
    reductions lack enzyme-specific forward measurements. The new regulation and pool
    comparisons do not resolve those steps.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-214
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
  summary: The S288C loci and protein links agree with the assignments for Aro8, Gap1
    and Agp1. The Gcn4 disruption reduced ARO8 reporter expression. Rapamycin increased
    recruitment of tagged Gat1 and Gln3 at ARO9 and ARO10. Removing Aro80 nearly abolished
    the Gat1 increase and left residual Gln3 enrichment. These measurements complement
    the gene deletion data.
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
- evidence_id: trp-pool-branch-chemistry
  kind: primary_source
  reference: PMID:28939805
  locator: Discussion, first and second paragraphs on kynurenine aminotransferase
    activity and indolepyruvate.
  snapshot_sha256: 48285947a10a5ae2c34d726049e1fe4a51c8174b910df2157cbfed973da0de56
  support: supports
  summary: The authors distinguish formation of kynurenic acid from kynurenine from
    the separate aromatic aminotransferase reaction producing indolepyruvate from
    tryptophan. The latter assignment refers to earlier work.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-branch-growth
  kind: primary_source
  reference: DOI:10.1038/s41598-017-12392-6
  locator: Supplementary Figure S4A–B, page 5, and Figure S5, page 6.
  snapshot_sha256: 52c1774e1edd32b93cde7eadc081a8aca6b1d61021340abc837d8bfa09ce0257
  support: supports
  summary: The ARO9 plasmid improved double-mutant growth in the tryptophan comparison.
    The separate diagram links tryptophan to indolepyruvate via Aro9 or Aro8. The
    growth assay and diagram leave the amino acceptor unspecified.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-screen-design
  kind: primary_source
  reference: PMID:27693354
  locator: STAR Methods, Strain Quality Management, Robust Estimation of Summary Statistics
    and Identification of Altered Metabolic Profiles, and Estimation of Intracellular
    Concentration. / Figure S5B legend, collection 1 and collection 2. STAR Methods,
    Yeast and Quality Control and Completeness.
  snapshot_sha256: 2ec61144bb52b7f173756c1e8cd84197c951ad05a176425abd369c3d9652127a
  support: supports
  summary: Of the deletion strains, 4,678 contributed profiles. The per-analyte Z
    tests use a robust estimate for the screened population with Benjamini–Hochberg
    adjustment. Concentrations use a population estimate of cell volume. These are
    neither matched pairs of cultures nor compartment-specific measurements. The main
    screen used a prototrophic derivative of the BY4741 deletion collection in minimal
    medium. A second collection served for selected comparisons. The Table S3 values
    refer to the main screen.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-screen-reference
  kind: primary_source
  reference: DOI:10.1016/j.cell.2016.09.007
  locator: Table S3, Overview, B2:B6 and robust_summary_statistics, A19:D19.
  snapshot_sha256: a7fcb4bc8aa5e394e7f6e2b99e327eaa88fa04111ab5602fc7cb3445f653802e
  support: supports
  summary: The robust reference mean for tryptophan is 0.038978 mM and the standard
    deviation is 0.004993 mM. The normalized intracellular estimates in mM differ
    from the raw extract measurements in micromolar units.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-aro8-pool
  kind: primary_source
  reference: DOI:10.1016/j.cell.2016.09.007
  locator: Table S3, mmc3.xls. Compare data_raw, columns C–E and W, rows 1839 and
    4338, with intracellular_concentration_mM, Z-score and p_value_Z-test, A1586:B1586
    and T1586 in each sheet.
  snapshot_sha256: a7fcb4bc8aa5e394e7f6e2b99e327eaa88fa04111ab5602fc7cb3445f653802e
  support: supports
  summary: The ARO8 deletion (YGL202W) has an estimated whole-cell free tryptophan
    concentration of 0.11746 mM. The reported Z score is 15.719 and the adjusted P
    value is 1.751e-52. The two extract rows have different batch codes. The analysis
    reports one normalized value for this locus.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-aro9-pool
  kind: primary_source
  reference: DOI:10.1016/j.cell.2016.09.007
  locator: Table S3, mmc3.xls. Compare data_raw, columns C–E and W, row 183, with
    intracellular_concentration_mM, Z-score and p_value_Z-test, A2012:B2012 and T2012
    in each sheet.
  snapshot_sha256: a7fcb4bc8aa5e394e7f6e2b99e327eaa88fa04111ab5602fc7cb3445f653802e
  support: supports
  summary: The ARO9 deletion (YHR137W) has an estimated whole-cell free tryptophan
    concentration of 0.04101 mM. The reported Z score is 0.407 and the adjusted P
    value is 0.9984.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-aro8-chemostat
  kind: primary_source
  reference: PMID:24733517
  locator: Page 40, Figure 4, Trp bars, legend and paragraph on intracellular pools.
    Page 37, Intracellular metabolites analysis.
  snapshot_sha256: fdb20aea4ce8d56f2fee68e6ca7d8df0b0359597733b41b43d5249b64b2c61ce
  support: supports
  summary: In steady-state chemostats the authors report 1.9-fold higher intracellular
    tryptophan in IMY081 (aro8Δ) than in CEN.PK113-7D. The overall amino acid pool
    rose 2.3-fold. The comparison used biological duplicates and dry-weight normalization.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-aro8-locus
  kind: database
  reference: Entrez:852672
  locator: Gene-track_geneid, Entrezgene_source, Gene-ref_locus, Gene-ref_locus-tag,
    Gene-ref_db, Gene-ref_syn and Entrezgene_locus, Gene-commentary_accession and
    Dbtag.
  snapshot_sha256: 9aa8a70d7630ebccaadf3cba551d95eda1a379efa0cd9d7f514a617129b494a3
  support: supports
  summary: NCBI Gene 852672 records ARO8 at YGL202W in S288C, with SGD S000003170.
    The transcript NM_001181067.1 links to NP_011313.1. The Swiss-Prot links include
    P53090.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-aro8-protein
  kind: database
  reference: UniProtKB:P53090
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/20,
    #/uniProtKBCrossReferences/23, #/uniProtKBCrossReferences/5, #/secondaryAccessions/0'
  snapshot_sha256: 891761af8ccc6b7221edbfc2c68c14f57d1da70eac968b8a192a30e0677c9ac7
  support: supports
  summary: The reviewed S288C entry for ARO8 links YGL202W to GeneID 852672, SGD S000003170
    and NP_011313.1 on NM_001181067.1. The reference protein has 500 residues. D6VTV2
    is a secondary accession for this entry.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-aro8-clone
  kind: primary_source
  reference: PMID:9491083
  locator: Pages 239–242, subcloning of ARO8, Figure 1A–B and Cloning and sequencing
    of the ARO8 gene of Σ1278b. / Page 241, Table 2, phenylalanine and tryptophan
    rows.
  snapshot_sha256: a2580461a26c00ea98363eee6be904b47d8d88259618300b52b5529dd5d719e3
  support: supports
  summary: The S288C insert from T451 restored aromatic aminotransferase I activity
    in the double mutant. The authors assigned complementation to the 500-codon ORF
    corresponding to YGL202W. They report the sequenced Σ1278b fragment as identical
    to the chromosome VII reference in this region. T451 gave 111 with phenylalanine
    and 2-oxoglutarate on ammonia and 11 with tryptophan and phenylpyruvate after
    induction. T458 gave 6 and 166, respectively, in nmol per minute per mg protein.
    This table does not assay tryptophan with 2-oxoglutarate.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-gcn4
  kind: database
  reference: UniProtKB:P03069
  locator: '#/results/0/genes/0, #/results/0/organism/taxonId, #/results/0/sequence/length,
    #/results/0/uniProtKBCrossReferences/219, #/results/0/uniProtKBCrossReferences/222,
    #/results/0/uniProtKBCrossReferences/25 / #/results/0/comments/3/subcellularLocations/0
    and #/results/0/uniProtKBCrossReferences/239.'
  snapshot_sha256: 89bde6dbcd6f7352be47f79d2ff6fa3974ecd9af6474bd784067c44ab6e5baa0
  support: supports
  summary: The reviewed S288C entry for GCN4 links YEL009C to GeneID 856709, SGD S000000735
    and NP_010907.3 on NM_001178824.3. The reference protein has 281 residues. The
    reviewed Gcn4 entry lists the nucleus. The SGD annotation to GO:0005634 carries
    direct assay evidence.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-gcn4-design
  kind: primary_source
  reference: PMID:9491083
  locator: Pages 239–240, Table 1 and Chromosomal replacement of GCN4. / Page 240,
    Construction of the YCpARO8-lacZ and YCpARO9-lacZ fusion genes. Page 244, Table
    3, notes a and c.
  snapshot_sha256: a2580461a26c00ea98363eee6be904b47d8d88259618300b52b5529dd5d719e3
  support: supports
  summary: IHI120 carries the gcn4 disruption in the Σ1278b family of strains. LEU2
    replaces the region corresponding to the activation domain. The paper does not
    establish accumulation of a truncated protein. The low-copy ARO8 and ARO9 reporters
    contain upstream sequence and part of the coding region fused to lacZ. The readout
    is β-galactosidase activity in nmol per minute per mg protein, averaged over at
    least three independent experiments.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-gcn4-result
  kind: primary_source
  reference: PMID:9491083
  locator: Page 244, Table 3A, 23346c and IHI120, and Expression of ARO8.
  snapshot_sha256: a2580461a26c00ea98363eee6be904b47d8d88259618300b52b5529dd5d719e3
  support: supports
  summary: In ammonia medium the ARO8 reporter gave 60 in control 23346c and 23 in
    IHI120. With aminotriazole the values were 171 and 22, respectively. The upstream
    sequence contains a near match to a Gcn4 motif. These results do not measure binding.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-aro9-locus
  kind: database
  reference: Entrez:856539
  locator: Entrezgene_gene/Gene-ref, Gene-ref_locus, Gene-ref_locus-tag and the SGD
    entry in Gene-ref_db. See also Gene-track_geneid.
  snapshot_sha256: ace14a4016d5bfaace1b61fc48540211fecb44ab19d3f6afbd40013533a5e18c
  support: supports
  summary: NCBI Gene 856539 is ARO9 at YHR137W. Its SGD identifier is S000001179.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-aro9-design
  kind: primary_source
  reference: PMID:9491083
  locator: Pages 239–240, Table 1, 30283b and 23346c, Figure 1C and Construction of
    the aro8Δ mutant.
  snapshot_sha256: a2580461a26c00ea98363eee6be904b47d8d88259618300b52b5529dd5d719e3
  support: supports
  summary: The authors compare the ura3 control 23346c with 30283b carrying aro8Δ1–1.
    This allele removes an internal segment of ARO8. It differs from the two aro8
    alleles used for the extract comparisons in the companion paper.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-aro9-reporter
  kind: primary_source
  reference: PMID:9491083
  locator: Page 244, Table 3B, ammonia and urea rows for 23346c and 30283b. Page 245,
    Expression of ARO9. / Page 244, Table 3B, ammonia plus Trp and urea plus Trp.
  snapshot_sha256: a2580461a26c00ea98363eee6be904b47d8d88259618300b52b5529dd5d719e3
  support: supports
  summary: Without added tryptophan the ARO9 reporter gave at most 10 on either nitrogen
    source in 23346c and 260 on ammonia and 326 on urea in 30283b. The authors propose
    endogenous tryptophan or a related metabolite as an inducer. This comparison does
    not identify the signal. With added tryptophan the ARO9 reporter rose to 251 on
    ammonia and 2,500 on urea in 23346c. In 30283b lacking Aro8 function, the corresponding
    activities were 325 and 4,030.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-aro9-transcripts
  kind: primary_source
  reference: PMID:24733517
  locator: Page 39, Characterization of an aro8Δ strain, and p. 42, Figure 6 and discussion
    of strain dependence.
  snapshot_sha256: fdb20aea4ce8d56f2fee68e6ca7d8df0b0359597733b41b43d5249b64b2c61ce
  support: supports
  summary: The authors report high basal ARO9 expression in ammonium-grown CEN.PK113-7D
    and no differential ARO9 transcript signal in IMY081. The earlier reporter response
    in a different background need not generalize to this comparison.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-aro10-locus
  kind: database
  reference: Entrez:851987
  locator: Entrezgene_gene/Gene-ref, Gene-ref_locus, Gene-ref_locus-tag and the SGD
    entry in Gene-ref_db. See also Gene-track_geneid.
  snapshot_sha256: 8b9cf162e6269ab077d9a969639cf2e6eef6509ddb7056f9352287376331ecaa
  support: supports
  summary: NCBI Gene 851987 is ARO10 at YDR380W. Its SGD identifier is S000002788.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-aro10-reporter
  kind: primary_source
  reference: PMID:24733517
  locator: Pages 38–39, Verification of SGA results and Table 4, ammonium column.
    Compare the text with the means in the table. / Page 39, Table 4, CEN.PK113-5D
    background, ammonium column and table note.
  snapshot_sha256: fdb20aea4ce8d56f2fee68e6ca7d8df0b0359597733b41b43d5249b64b2c61ce
  support: supports
  summary: In BY4741-derived strains, ARO10 reporter fluorescence was 29 for IMY079
    and 176 for IMY065 (aro8Δ). In CEN.PK113-5D derivatives, IME185 and IMZ437 gave
    26 and 165. These ratios of means are 6.07 and 6.35. The text reports eightfold.
    The ARO10 promoter reporter gave 165 in IMZ437 (aro8Δ), 15 in IMZ461 (aro80Δ)
    and 16 in IMZ458 (aro8Δ aro80Δ). These are fluorescence means from three biological
    replicates. The assay did not measure decarboxylase activity.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-aro10-nitrogen
  kind: primary_source
  reference: PMID:24733517
  locator: Page 39, Table 4, reference and aro8Δ rows in both backgrounds. Ammonium
    and phenylalanine columns and table note.
  snapshot_sha256: fdb20aea4ce8d56f2fee68e6ca7d8df0b0359597733b41b43d5249b64b2c61ce
  support: supports
  summary: On ammonium and phenylalanine, respectively, the ARO10 reporter gave 29
    and 260 in IMY079, 176 and 253 in IMY065, 26 and 230 in IME185 and 165 and 260
    in IMZ437. The lower signal on ammonium was less pronounced in both aro8Δ strains.
    Replacing ammonium with an aromatic inducer changes both variables.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-aro10-transcripts
  kind: primary_source
  reference: PMID:24733517
  locator: Pages 37 and 39, Transcriptome data analysis and chemostat results. Page
    42, Figure 6, legend and broken vertical axis.
  snapshot_sha256: fdb20aea4ce8d56f2fee68e6ca7d8df0b0359597733b41b43d5249b64b2c61ce
  support: supports
  summary: The authors report 2.1-fold higher ARO10 transcript in IMY081 than in the
    reference. The figure combines the aro8Δ chemostat measurements with CEN.PK113-7D
    data attributed to GSE6405. The microarrays and the plasmid reporters differ in
    strain, assay and culture context.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-microarray-legend
  kind: primary_source
  reference: PMID:24733517
  locator: Pages 36–37, Transcriptome data analysis. Page 42, Figure 6, last sentence
    of the legend.
  snapshot_sha256: fdb20aea4ce8d56f2fee68e6ca7d8df0b0359597733b41b43d5249b64b2c61ce
  support: supports
  summary: The legend attributes both reference conditions to GSE6405. Its matrix
    identifies the phenylalanine group. GSE52256 contains both the deletion pair and
    a reference pair. Their within-series comparison does not establish which reference
    samples supplied the black bars in Figure 6.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-microarray-design
  kind: primary_source
  reference: DOI:10.1002/yea.3015
  locator: GSE52256, lines 6, 31–32, 40–43, 54–55 and 69. ARO8 probe 5223_at at line
    4568. GPL90 annotation line 4527.
  snapshot_sha256: ab46df619cde3b3522d77abd09800308784ebed505e0daa84ca39907d3f37809
  support: supports
  summary: The first two columns are CEN.PK113-7D samples BK6 and BK9. The other two
    are GRO41 and GRO42, CEN.PK113-5D derivatives with ura3-52, aro8Δ and pRS316.
    Mean ARO8 signal fell from 910.2 to 4.95. The genotypes differ in more than ARO8.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-microarray-aro9
  kind: primary_source
  reference: DOI:10.1002/yea.3015
  locator: GSE52256, line 3731, probe 4386_at, GSM1261979–GSM1261982. GPL90 line 3690,
    YHR137W, GeneID 856539.
  snapshot_sha256: ab46df619cde3b3522d77abd09800308784ebed505e0daa84ca39907d3f37809
  support: supports
  summary: ARO9 signals were 608.8 and 605.9 for the two reference samples and 505.3
    and 490.7 for the deletion samples. The ratio of group means is 498.0 divided
    by 607.35, or 0.82. This is a descriptive contrast. The study did not call ARO9
    differentially expressed.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-microarray-aro10
  kind: primary_source
  reference: DOI:10.1002/yea.3015
  locator: GSE52256, line 5422, probe 6077_at, GSM1261979–GSM1261982. GPL90 line 5381,
    YDR380W, GeneID 851987.
  snapshot_sha256: ab46df619cde3b3522d77abd09800308784ebed505e0daa84ca39907d3f37809
  support: supports
  summary: ARO10 signals were 77.9 and 107.6 in the reference pair and 204.0 and 182.7
    in the deletion pair. The ratio of group means is 193.35 divided by 92.75, about
    2.08. It agrees with the reported 2.1-fold change. These are deposited measurements
    from the same study.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-reference-columns
  kind: primary_source
  reference: PMID:17419774
  locator: GSE6405, lines 6–7, 16, 33–34, 42, 67 and 82. GSM147756–GSM147758 at lines
    3744 and 5435.
  snapshot_sha256: 54480bcd360c19132e3bfd85e6dc2fcced4a1b6cba3ec71d9ac950658acac2ef
  support: supports
  summary: The summary mentions six nitrogen sources. The 15 sample titles identify
    three each with asparagine, proline, leucine, phenylalanine and methionine. The
    phenylalanine means are 1836.9 for ARO9 and 1996.3 for ARO10. No column in this
    matrix is labeled ammonium.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-gat1
  kind: database
  reference: UniProtKB:P43574
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/17,
    #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/4 / #/comments/1/subcellularLocations/0
    and #/uniProtKBCrossReferences/32–33.'
  snapshot_sha256: 84a84fec747191d758a8706b9115e84fd8b140f93ea7b6cca8cd4f100ee550b3
  support: supports
  summary: The reviewed S288C entry for GAT1 links YFL021W to GeneID 850523, SGD S000001873
    and NP_116632.1 on NM_001179945.1. The reference protein has 510 residues. The
    Gat1 entry lists the nucleus with ECO:0000305. SGD direct assay annotations cover
    both the cytoplasm and the nucleus.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-gln3
  kind: database
  reference: UniProtKB:P18494
  locator: '#/results/0/genes/0, #/results/0/organism/taxonId, #/results/0/sequence/length,
    #/results/0/uniProtKBCrossReferences/17, #/results/0/uniProtKBCrossReferences/20,
    #/results/0/uniProtKBCrossReferences/4 / #/results/0/comments/2/subcellularLocations/0
    and #/results/0/uniProtKBCrossReferences/33–34.'
  snapshot_sha256: bfd5b82234ddef5424983154aa82e37e0bd65628d6c08ef5ae05b7ae1dcdd695
  support: supports
  summary: The reviewed S288C entry for GLN3 links YER040W to GeneID 856763, SGD S000000842
    and NP_010958.3 on NM_001178931.3. The reference protein has 730 residues. SGD
    direct assay annotations in the Gln3 record cover both cytosol and nucleus. A
    nuclear annotation does not imply constitutive nuclear residence.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-gata-design
  kind: primary_source
  reference: PMID:23651256
  locator: Page 1120, Introduction, opening paragraph on nitrogen catabolite repression.
    / Page 1124, Figure 2A and legend. Page 1132, Table 1 and Yeast strains, media
    and culture conditions.
  snapshot_sha256: 45795340dd4d969f2f845a652c7bf85349c70a4e1a191e8adab3c82012ac5751
  support: supports
  summary: The paper uses Gat1 and Nil1 for the same yeast GATA activator. It distinguishes
    this factor from Gln3. The single deletion strains derive from BY4741. JHY201
    lacks both GLN3 and GAT1. Figure 2A reports mRNA relative to ENO1 in rich medium
    with or without rapamycin, averaged over three independent experiments.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-gat1-transcripts
  kind: primary_source
  reference: PMID:23651256
  locator: Page 1124, Figure 2A–B, upper pair of plots, treated bars. Results on page
    1123. / Page 1124, Figure 2A–B, middle pair of plots, treated bars. Results on
    page 1123.
  snapshot_sha256: 45795340dd4d969f2f845a652c7bf85349c70a4e1a191e8adab3c82012ac5751
  support: supports
  summary: The ARO9 signal after rapamycin was lower in gat1Δ than in wild type. The
    gln3Δ gat1Δ double mutant retained a response. The residual increase was nearly
    lost in the additional gap1 deletion. The data allow an indirect contribution
    through amino acid entry. The ARO10 signal after rapamycin was lower in gat1Δ
    than in wild type. The gln3Δ gat1Δ double mutant retained a response. The residual
    increase was nearly lost in the additional gap1 deletion. The data allow an indirect
    contribution through amino acid entry.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-gln3-transcripts
  kind: primary_source
  reference: PMID:23651256
  locator: Page 1124, Figure 2A–B, upper pair of plots, treated bars. Results on page
    1123. / Page 1124, Figure 2A–B, middle pair of plots, treated bars. Results on
    page 1123.
  snapshot_sha256: 45795340dd4d969f2f845a652c7bf85349c70a4e1a191e8adab3c82012ac5751
  support: supports
  summary: The ARO9 signal after rapamycin was lower in gln3Δ than in wild type. The
    gln3Δ gat1Δ double mutant retained a response. The residual increase was nearly
    lost in the additional gap1 deletion. The data allow an indirect contribution
    through amino acid entry. The ARO10 signal after rapamycin was lower in gln3Δ
    than in wild type. The gln3Δ gat1Δ double mutant retained a response. The residual
    increase was nearly lost in the additional gap1 deletion. The data allow an indirect
    contribution through amino acid entry.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-gat1-constructs
  kind: primary_source
  reference: PMID:23651256
  locator: Page 1132, Table 1, JHY206 and JHY207, and strain methods. Page 1126, Figure
    4A legend.
  snapshot_sha256: 45795340dd4d969f2f845a652c7bf85349c70a4e1a191e8adab3c82012ac5751
  support: supports
  summary: JHY206 and JHY207 express genomic Gat1-TAP in ARO80 and aro80Δ backgrounds,
    respectively. The tagged strains served for chromatin immunoprecipitation. The
    expression series tests separate deletion strains.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-gln3-constructs
  kind: primary_source
  reference: PMID:23651256
  locator: Page 1132, Table 1, JHY208 and JHY209, and strain methods. Page 1126, Figure
    4B legend.
  snapshot_sha256: 45795340dd4d969f2f845a652c7bf85349c70a4e1a191e8adab3c82012ac5751
  support: supports
  summary: JHY208 and JHY209 express genomic Gln3-TAP in ARO80 and aro80Δ backgrounds,
    respectively. The tagged strains served for chromatin immunoprecipitation. The
    expression series tests separate deletion strains.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-gat1-occupancy
  kind: primary_source
  reference: PMID:23651256
  locator: Page 1126, Figure 4A, ARO9, GAP1 and CTT1 promoter groups. Page 1127, Figure
    5B. / Page 1126, Figure 4A, ARO10, GAP1 and CTT1 promoter groups. Page 1127, Figure
    5B.
  snapshot_sha256: 45795340dd4d969f2f845a652c7bf85349c70a4e1a191e8adab3c82012ac5751
  support: supports
  summary: Gat1-TAP enrichment at the ARO9 promoter rose after rapamycin. In aro80Δ
    the increase was nearly absent. GAP1 retained enrichment and CTT1 was the negative
    control. In a separate minimal-medium comparison recruitment was evident with
    and without added tryptophan. Gat1-TAP enrichment at the ARO10 promoter rose after
    rapamycin. In aro80Δ the increase was nearly absent. GAP1 retained enrichment
    and CTT1 was the negative control. In a separate minimal-medium comparison recruitment
    was evident with and without added tryptophan.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-gln3-occupancy
  kind: primary_source
  reference: PMID:23651256
  locator: Page 1126, Figure 4B, ARO9, GAP1 and CTT1 promoter groups. Page 1127, Figure
    5C. / Page 1126, Figure 4B, ARO10, GAP1 and CTT1 promoter groups. Page 1127, Figure
    5C.
  snapshot_sha256: 45795340dd4d969f2f845a652c7bf85349c70a4e1a191e8adab3c82012ac5751
  support: supports
  summary: Gln3-TAP enrichment at the ARO9 promoter rose after rapamycin. In aro80Δ
    the increase was smaller but remained detectable. GAP1 retained enrichment and
    CTT1 was the negative control. In a separate minimal-medium comparison recruitment
    was evident with and without added tryptophan. Gln3-TAP enrichment at the ARO10
    promoter rose after rapamycin. In aro80Δ the increase was smaller but remained
    detectable. GAP1 retained enrichment and CTT1 was the negative control. In a separate
    minimal-medium comparison recruitment was evident with and without added tryptophan.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-gata-urea
  kind: primary_source
  reference: PMID:10207060
  locator: PMC84129, Table 6, rows 1 and 10–12, urea with tryptophan and table footnote.
    / PMC84129, Table 6, rows 1 and 10–12, ammonia with tryptophan, and the paragraph
    comparing single and double mutants.
  snapshot_sha256: 910ddc5bf391ac7f44a9062f022d5c48d02ee0300f91516d8bf06c496c337b75
  support: supports
  summary: ARO9-lacZ activities in nmol per minute per mg were 2,500 for 23346c, 2,125
    for 30505b (gln3Δ), 3,625 for SBS21 (nil1Δ) and 390 for 32164c (double deletion).
    Each single mutant retained strong expression. This assay used a plasmid reporter.
    On ammonia with tryptophan the reporter gave 175 in 23346c, 720 in 30505b, 280
    in SBS21 and 300 in 32164c. The single gln3 deletion increased the signal. The
    double deletion did not suppress it in this condition.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-gata-element
  kind: primary_source
  reference: PMID:10207060
  locator: PMC84129, Table 7, all three reporter pairs on proline with tryptophan.
  snapshot_sha256: 910ddc5bf391ac7f44a9062f022d5c48d02ee0300f91516d8bf06c496c337b75
  support: supports
  summary: The intact ARO9 reporter gave 2,260 in 23346c and 450 in the double mutant.
    The reporter lacking the aromatic induction element gave 47 and 25. A separate
    fusion of that element to a CYC1 reporter gave 6,480 and 1,808. The reporter data
    do not identify direct DNA contacts.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-agp1-locus
  kind: database
  reference: Entrez:850333
  locator: Gene-track_geneid, Entrezgene_source, Gene-ref_locus, Gene-ref_locus-tag,
    Gene-ref_db, Gene-ref_syn and Entrezgene_locus, Gene-commentary_accession and
    Dbtag.
  snapshot_sha256: 68d1cfb8b3cf77ca9ea2e7efeacf51529dcbd1e862f893b0f0c17801d70ae3ad
  support: supports
  summary: NCBI Gene 850333 records AGP1 at YCL025C in S288C, with SGD S000000530.
    The transcript NM_001178671.1 links to NP_009905.3. The Swiss-Prot links include
    P25376. WAP1 is a synonym of AGP1.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-agp1-protein
  kind: database
  reference: UniProtKB:P25376
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/20,
    #/uniProtKBCrossReferences/23, #/uniProtKBCrossReferences/3 / #/comments/0/texts/0
    and #/genes/0/orderedLocusNames/0.'
  snapshot_sha256: 3339e018ca12c2e6e3b9fa000177ad0e92c6f96cf22e56f048b6402f93dbee83
  support: supports
  summary: The reviewed S288C entry for AGP1 links YCL025C to GeneID 850333, SGD S000000530
    and NP_009905.3 on NM_001178671.1. The reference protein has 633 residues. The
    reviewed entry maps Agp1 to YCL025C. Its substrate list includes tyrosine and
    phenylalanine. It does not assign tryptophan in this list.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-gap1-locus
  kind: database
  reference: Entrez:853912
  locator: Gene-track_geneid, Entrezgene_source, Gene-ref_locus, Gene-ref_locus-tag,
    Gene-ref_db, Gene-ref_syn and Entrezgene_locus, Gene-commentary_accession and
    Dbtag.
  snapshot_sha256: 48514ef5e132d3b0b24f9e5f9f536dd2e25825a9c5f01be96b3b77091e31ee3f
  support: supports
  summary: NCBI Gene 853912 records GAP1 at YKR039W in S288C, with SGD S000001747.
    The transcript NM_001179829.3 links to NP_012965.3. The Swiss-Prot links include
    P19145.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-gap1-protein
  kind: database
  reference: UniProtKB:P19145
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/23,
    #/uniProtKBCrossReferences/26, #/uniProtKBCrossReferences/5, #/secondaryAccessions/0
    / #/comments/0/texts/0 and #/genes/0/orderedLocusNames/0.'
  snapshot_sha256: 613ad0fee7275f98edde0b2b8e24fd50791a0f2ee0813169e628a55c8ca04172
  support: supports
  summary: The reviewed S288C entry for GAP1 links YKR039W to GeneID 853912, SGD S000001747
    and NP_012965.3 on NM_001179829.3. The reference protein has 602 residues. D6VXA2
    is a secondary accession for this entry. The reviewed entry assigns uptake of
    naturally occurring L-amino acids to the general amino acid permease at YKR039W.
    It does not partition tryptophan flux between importers.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-ssy1-protein
  kind: database
  reference: UniProtKB:Q03770
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/16,
    #/uniProtKBCrossReferences/19, #/uniProtKBCrossReferences/3'
  snapshot_sha256: 4c8b63ce25bf910bca84528a0d7fdc6d182ce913c3e761eaf8ddcdf57de29bf7
  support: supports
  summary: The reviewed S288C entry for SSY1 links YDR160W to GeneID 851738, SGD S000002567
    and NP_010444.1 on NM_001180467.1. The reference protein has 852 residues.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-ssy1-reporter
  kind: primary_source
  reference: PMID:9891035
  locator: PMC116030, Table 2, lines 1 and 6 and footnote. / PMC116030, Table 1, strains
    23344c and 32501c. Table 2, footnote a. Compare Figures 5 and 7, strain numbers
    in the legends.
  snapshot_sha256: d51fd1d9ee0974ae44e444aca872cff8dd0a1788d736ea533646762e314850c6
  support: supports
  summary: Without added tryptophan the AGP1 reporter was at most 2. With tryptophan
    the value was 1,246 in 23344c and at most 2 in ssy1Δ. The footnote gives 30501c
    for the mutant, whereas Table 1 lists 32501c. These are β-galactosidase activities
    in nmol per minute per mg protein from the low-copy YCpAGP1-lacZ reporter. Table
    2 compares a low-copy AGP1-lacZ reporter in 23344c and an ssy1 deletion strain
    numbered 30501c in the footnote. Table 1 and the two figure legends give 32501c
    for an ssy1 deletion. The mutant genotype in Table 2 supports the comparison.
    The exact strain number is uncertain.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-external-signal
  kind: primary_source
  reference: PMID:9891035
  locator: PMC116030, Table 4, lines 1 and 2 with footnote and adjacent Results. /
    PMC116030, Table 4, line 3 and footnote.
  snapshot_sha256: d51fd1d9ee0974ae44e444aca872cff8dd0a1788d736ea533646762e314850c6
  support: supports
  summary: With urea alone, intracellular tryptophan was 0.15 in 23346c and 10 in
    RE1 (trp2 feedback mutant), in nmol per mg dry weight. The ARO9 reporter rose
    from at most 2 to 93. The AGP1 reporter was at most 2 in both. This comparison
    separates endogenous accumulation from extracellular addition. In 30622a (gap1-92
    agp1-1), intracellular tryptophan rose from 0.09 to 12 nmol per mg dry weight
    after external addition. AGP1 and ARO9 reporter activities rose from at most 2
    to 560 and 80, respectively. The allele pair is distinct from the double deletion
    used for initial uptake rates.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-external-scope
  kind: primary_source
  reference: PMID:9891035
  locator: PMC116030, Results introducing Table 4 and discussion immediately following
    the intracellular tryptophan comparison.
  snapshot_sha256: d51fd1d9ee0974ae44e444aca872cff8dd0a1788d736ea533646762e314850c6
  support: supports
  summary: The authors distinguish induction of AGP1 by external amino acids from
    the response of ARO9 to the intracellular pool. They propose an external sensing
    role for Ssy1. The reporters do not establish direct ligand binding.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-carrier-reporters
  kind: primary_source
  reference: PMID:10207060
  locator: PMC84129, Table 4, all four strains and table footnote.
  snapshot_sha256: 910ddc5bf391ac7f44a9062f022d5c48d02ee0300f91516d8bf06c496c337b75
  support: supports
  summary: With urea and tryptophan, ARO9-lacZ activity was 2,046 in 23346c, 1,900
    in 30629c (gap1Δ), 3,085 in 30637a (wap1Δ) and 478 in 30633c (double deletion).
    With ammonia and tryptophan the values were 129, 281, 300 and 102. Units are nmol
    per minute per mg protein.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-branch-method
  kind: primary_source
  reference: PMID:28939805
  locator: Methods, Extraction of KYN and KA and LC/MS quantification. Table 1 and
    Figure 2B–C legend.
  snapshot_sha256: 48285947a10a5ae2c34d726049e1fe4a51c8174b910df2157cbfed973da0de56
  support: supports
  summary: The authors measured intracellular kynurenine and kynurenic acid in yeast
    extracts. The methods name the aro9Δ single mutant and the double mutant. Table
    1 lists the BY4741-derived double mutant but omits a separate aro9Δ row. The figure
    and supplementary comparison used different LC/MS platforms.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-branch-metabolites
  kind: primary_source
  reference: PMID:28939805
  locator: Figure 2B–C, bars, caption and strain labels. Compare Figure S3 on page
    4 of the supplement.
  snapshot_sha256: 48285947a10a5ae2c34d726049e1fe4a51c8174b910df2157cbfed973da0de56
  support: supports
  summary: With wild type set to 1, kynurenic acid was 0.22 in aro9Δ and 0.04 in aro8Δ
    aro9Δ. Kynurenine was 1.5 and 9.1, respectively. The figure reports n = 3. Neither
    measurement tracks the carbon of tryptophan into tryptophol.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-branch-supplement
  kind: primary_source
  reference: DOI:10.1038/s41598-017-12392-6
  locator: Supplementary Figure S3, page 4, fourth and fifth groups in both panels.
  snapshot_sha256: 52c1774e1edd32b93cde7eadc081a8aca6b1d61021340abc837d8bfa09ce0257
  support: supports
  summary: The kynurenine bars for aro9Δ and aro8Δ aro9Δ are both between 1 and 2
    relative to wild type. Both kynurenic acid bars lie below 1. The double mutant
    does not show the large kynurenine elevation seen in the main figure. These are
    visual intervals from a separate series.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-gap1-design
  kind: primary_source
  reference: PMID:24852066
  locator: PMC4285233, Experimental procedures, Strains and growth media, opening
    paragraph. Compare the legend to Figure 1B and F.
  snapshot_sha256: d4af73b87f891b5b69f2c6dc567b44d98e5520289b28f43d18be951996c454f9
  support: supports
  summary: The authors describe 21.983c (gap1Δ ura3-52), isogenic to Σ1278b, with
    empty pFL38 or YCpGAP1 for regular transport assays. Panel B labels the comparison
    wild type and gap1Δ. Panel F distinguishes the wild-type protein from two cysteine
    substitutions. Separate GFP fusions served for microscopy.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-gap1-uptake
  kind: primary_source
  reference: PMID:24852066
  locator: PMC4285233, Results, first transport comparison, Figure 1B, rightmost pair
    and legend. Original image mmi0093-0213-f1.jpg. / PMC4285233, Figure 1A–C, Results
    and Experimental procedures, Transport assays and Reproducibility of the results.
  snapshot_sha256: d4af73b87f891b5b69f2c6dc567b44d98e5520289b28f43d18be951996c454f9
  support: supports
  summary: In nitrogen-starved cells, the L-tryptophan bar for wild type lies between
    10 and 15 and the gap1Δ bar below 2 nmol per minute per mg protein. These are
    visual intervals. The authors attribute most uptake to Gap1 under this condition.
    The study distinguishes initial uptake from the trehalase response and growth.
    The Results describe radiolabeled tryptophan, but the tracer list in Transport
    assays does not specify its isotope. The transport error bars represent biological
    standard deviations.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-agp1-time-course
  kind: primary_source
  reference: PMID:10207060
  locator: PMC84129, Results paragraph between Tables 3 and 4, labeled tryptophan
    accumulation and naming of WAP1.
  snapshot_sha256: 910ddc5bf391ac7f44a9062f022d5c48d02ee0300f91516d8bf06c496c337b75
  support: supports
  summary: In urea-grown gap1Δ cells, labeled tryptophan uptake developed after substrate
    addition. The gap1Δ ycl025Δ-1 double mutant retained very low uptake. The report
    names YCL025c as WAP1 and describes the time courses without showing the data.
    This does not isolate transport by purified Wap1.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-agp1-initial
  kind: primary_source
  reference: PMID:9891035
  locator: PMC116030, Table 3, lines 5, 6 and 17 and footnote. Results on Agp1 specificity.
  snapshot_sha256: d51fd1d9ee0974ae44e444aca872cff8dd0a1788d736ea533646762e314850c6
  support: supports
  summary: The same strain numbers 30629c and 30633c gave initial labeled tryptophan
    uptake rates of 2 and 2 nmol per minute per mg protein after induction with citrulline.
    Phenylalanine rates were 16 and 3, and tyrosine rates were 5 and 1. This assay
    resolved no tryptophan contribution from Agp1.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-carrier-model
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/1493, #/genes/29, #/genes/366, #/genes/369, #/genes/24, #/genes/28'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: TRPt2r allows uptake of one L-tryptophan together with one proton into
    cytosol, or the reverse. Its alternatives are TAT1, GAP1, TAT2, BAP2 and BAP3.
    The gene rule does not rank their contributions.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-carrier-chemistry
  kind: database
  reference: BiGG:TRPt2r
  locator: '#/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction'
  snapshot_sha256: dbfb91ac35b8317922ab7b5bd8da824bb3db21cc03d992c586fa13f526093bbc
  support: supports
  summary: TRPt2r balances one extracellular L-tryptophan and one extracellular proton
    against one of each in the cytosol. Its model list includes iMM904 for S288C.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-carrier-constructs
  kind: primary_source
  reference: PMID:10654085
  locator: pp. 318 and 320, Strains and media, plasmid provenance, Table 1 (cluster
    I) and TAT1 sequence comparison. PDF pages 2 and 4. / pp. 318–321, strain description,
    Amino-acid uptake, Results and Table 2, host description and notes a–c. PDF pages
    2–5.
  snapshot_sha256: 316e5da1c243f8f82ae32dabb230397c6940f434031d7c0fb60ed624539fb593
  support: supports
  summary: The study maps TAT1 to YBR069C, TAT2 to YOL020W, BAP2 to YBR068C, BAP3
    to YDR046C and AGP1 to YCL025C. The donor M4054 is described as isogenic to S288C
    and is the parent of M4238. The TAT1 sequence agreed with the 1994 report. Page
    318 prints the same plasmid numbers for TAT1 and TAT2, so those numbers cannot
    distinguish the two constructs. The aromatic uptake comparisons used separate
    multicopy constructs with a constitutive TPI1 promoter in M4238 (ssy1 gap1). The
    control was the same host with empty vector. Proline supplied nitrogen. The authors
    measured accumulation of labeled amino acids in whole cells. This assay does not
    measure proton flux.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-carrier-rates
  kind: primary_source
  reference: PMID:10654085
  locator: p. 321, Table 2, Trp and Tyr columns, absolute and relative reference rows,
    bold type and notes b and c. PDF page 5. / p. 321, Table 2, BAP2, BAP3 and AGP1
    rows, Trp and Tyr columns. Compare p. 317, abstract, and pp. 324–325, Aromatic
    amino acids. PDF pages 1, 5, 8 and 9.
  snapshot_sha256: 316e5da1c243f8f82ae32dabb230397c6940f434031d7c0fb60ed624539fb593
  support: supports
  summary: The reference rates were 0.48 for tryptophan and 0.92 for tyrosine in nmol
    per minute per mg dry weight. Each relevant test entry averages two measurements
    from independent clones. The authors report up to 50% variation below one in the
    absolute units. BO denotes a value below one and cannot establish zero uptake.
    Significant uptake ratios for tryptophan and tyrosine were 7.2 and 18 for BAP2
    and 13 and 23 for BAP3. AGP1 gave 2.1 for tyrosine but BO for tryptophan. One
    sentence in the discussion groups Agp1 with carriers of all three aromatic substrates.
    The table and abstract do not establish increased tryptophan uptake by Agp1. The
    authors distinguish capacity from use in a competing mixture.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-agp1-site
  kind: database
  reference: UniProtKB:P25376
  locator: '#/comments/2/subcellularLocations/0 and #/uniProtKBCrossReferences/36
    and /38.'
  snapshot_sha256: 3339e018ca12c2e6e3b9fa000177ad0e92c6f96cf22e56f048b6402f93dbee83
  support: supports
  summary: The Agp1 entry has a cell membrane comment by similarity. SGD annotates
    plasma membrane with direct assay evidence and endoplasmic reticulum from a high-throughput
    assay.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-gap1-site
  kind: database
  reference: UniProtKB:P19145
  locator: '#/comments/1/subcellularLocations and #/uniProtKBCrossReferences/46.'
  snapshot_sha256: 613ad0fee7275f98edde0b2b8e24fd50791a0f2ee0813169e628a55c8ca04172
  support: supports
  summary: The Gap1 entry reports cell and endoplasmic reticulum membranes. The plasma
    membrane annotation GO:0005886 carries SGD direct assay evidence.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-carrier-atlas
  kind: primary_source
  reference: PMID:24150937
  locator: Sheet1, row 1363, columns A, B, F, K, P, U, V and AA. Compare header row
    1. / Sheet1, row 5083, columns A, B, F, K, P, U, V and AA. Compare header row
    1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: YCL025C identifies AGP1. The control, DTT, peroxide, starvation, Pup2-DAmP
    and MA3 calls are punctate, punctate, punctate, punctate, punctate and punctate,
    respectively. YKR039W identifies GAP1. The control, DTT, peroxide, starvation,
    Pup2-DAmP and MA3 calls are below threshold, cytosol, cytosol, cytosol, below
    threshold and below threshold, respectively.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-gfp-design
  kind: primary_source
  reference: DOI:10.1093/nar/gkt933
  locator: Advance access p. 1, Introduction, GFP library paragraph.
  snapshot_sha256: cd7208baef193038737d86f83a5c589d8fdda3ca52aceeccb7fb0471a4eb86ca
  support: supports
  summary: The atlas used the yeast GFP collection with proteins tagged at their C
    termini and expressed under their natural promoters.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-gfp-scoring
  kind: primary_source
  reference: DOI:10.1083/jcb.201301120
  locator: pp. 839 and 847–848, GFP library, Image analysis and Detection of autofluorescence.
  snapshot_sha256: 8474d94c7a20cbd3a05ebaaa753dd867c61c2d24bf764e9a37e2438155876f3c
  support: supports
  summary: GFP was integrated at the chromosomal locus. Locations were assigned manually.
    The detection threshold was the untagged mean plus 2.58 standard deviations for
    the condition, with exceptions for recognizable signals other than cytosol or
    ambiguous calls.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-factor-atlas
  kind: primary_source
  reference: PMID:24150937
  locator: Sheet1, row 3042, columns A, B, F, K, P, U, V and AA. Compare header row
    1. / Sheet1, row 1976, columns A, B, F, K, P, U, V and AA. Compare header row
    1. / Sheet1, row 4115, columns A, B, F, K, P, U, V and AA. Compare header row
    1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: YEL009C identifies GCN4. The control, DTT, peroxide, starvation, Pup2-DAmP
    and MA3 calls are nucleus, nucleus, nucleus, nucleus, nucleus and nucleus, respectively.
    YER040W identifies GLN3. The control, DTT, peroxide, starvation, Pup2-DAmP and
    MA3 calls are nucleus, nucleus, nucleus, nucleus, nucleus and nucleus, respectively.
    YFL021W identifies GAT1. The control, DTT, peroxide, starvation, Pup2-DAmP and
    MA3 calls are below threshold, cytosol, cytosol, cytosol, below threshold and
    below threshold, respectively.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-probe-map
  kind: database
  reference: https://ftp.ncbi.nlm.nih.gov/geo/platforms/GPLnnn/GPL90/annot/GPL90.annot.gz
  locator: GPL90.annot.gz, line 28 and lines 3690, 4527, 4696, 5331 and 5381. ID,
    Gene symbol, Gene ID and Platform_ORF.
  snapshot_sha256: b6f4ffe7d97bb2af64cff3e7799b1cb530475ad97ac489cf1230819eda2e4586
  support: supports
  summary: The five probe sets 4386_at, 5223_at, 5392_at, 6027_at and 6077_at uniquely
    identify ARO9, ARO8, ACT1, ARO80 and ARO10, respectively, within this annotation.
    The two matrices share this platform. Their rows were compared by probe, without
    pooling separately processed series.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-supplement-image
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5610271.1/41598_2017_12392_Fig2_HTML.jpg
  locator: Original Figure 2B–C, aro9Δ and aro8Δ aro9Δ, metabolites relative to wild
    type.
  snapshot_sha256: 7406770fb71a396b484ad378a4ed73a43a23063d7c8f3209be660cb01c07d9db
  support: supports
  summary: Both mutants show a kynurenic acid deficit. The double mutant has a large
    kynurenine peak in the main figure. The supplementary comparison comes from a
    different analytical series and shows a much smaller change. The main image and
    article are one observation.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-med-9891035
  kind: primary_source
  reference: https://europepmc.org/article/MED/9891035
  locator: 'Europe PMC MED JSON, #/resultList/result/0, pmid, doi, title and abstractText.'
  snapshot_sha256: 5ca0d0eaffeb59d93cdbbe8d9878e622d209cbad7580560f0f1e887dc6a59a99
  support: supports
  summary: The authors distinguish an external tryptophan signal from accumulation
    in the cell. The strain number discrepancy appears in the full article. The abstract
    and full article represent one study.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-med-24852066
  kind: primary_source
  reference: https://europepmc.org/article/MED/24852066
  locator: 'Europe PMC MED JSON, #/resultList/result/0, pmid, doi, title and abstractText.'
  snapshot_sha256: 1ed5ca15c05ae0e7764b1de099c859505c72b635cd66ad8d625d7394f5bf672d
  support: supports
  summary: The authors identify L-tryptophan as a Gap1 substrate and distinguish transport
    from the signaling response. The visual intervals come from the separate full
    figure. The abstract and full article represent one study.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-med-24733517
  kind: primary_source
  reference: https://europepmc.org/article/MED/24733517
  locator: 'Europe PMC MED JSON, #/resultList/result/0, pmid, doi, title and abstractText.'
  snapshot_sha256: eb35f1444b43fd802d4c909a4369dea56b9d8f99c920a3f3683b12e7246a4779
  support: supports
  summary: The record describes a change in intracellular amino acid composition after
    loss of ARO8. The individual tryptophan and reporter values come from the full
    paper. The abstract and full article represent one study.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-gap1-agp1
  kind: primary_source
  reference: DOI:10.1016/j.cell.2016.09.007
  locator: Table S3, intracellular_concentration_mM, Z-score, p_value_Z-test and data_raw.
    GAP1 A2699:B2699 and T2699, raw W826. AGP1 A433:B433 and T433, raw W505.
  snapshot_sha256: a7fcb4bc8aa5e394e7f6e2b99e327eaa88fa04111ab5602fc7cb3445f653802e
  support: supports
  summary: The GAP1 deletion (YKR039W) gave 0.03648 mM whole-cell free tryptophan,
    Z = -0.501, adjusted P = 0.9984. The AGP1 deletion (YCL025C) gave 0.04704 mM whole-cell
    free tryptophan, Z = 1.614, adjusted P = 0.6865. The screen does not measure transport
    or conversion rates.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-tat1-tat2
  kind: primary_source
  reference: DOI:10.1016/j.cell.2016.09.007
  locator: Table S3, intracellular_concentration_mM, Z-score, p_value_Z-test and data_raw.
    TAT1 A227:B227 and T227, raw W3718. TAT2 A3897:B3897 and T3897, raw W2804.
  snapshot_sha256: a7fcb4bc8aa5e394e7f6e2b99e327eaa88fa04111ab5602fc7cb3445f653802e
  support: supports
  summary: The TAT1 deletion (YBR069C) gave 0.03879 mM whole-cell free tryptophan,
    Z = -0.038, adjusted P = 0.9984. The TAT2 deletion (YOL020W) gave 0.03477 mM whole-cell
    free tryptophan, Z = -0.843, adjusted P = 0.9984. The screen does not measure
    transport or conversion rates.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-bap2-bap3
  kind: primary_source
  reference: DOI:10.1016/j.cell.2016.09.007
  locator: Table S3, intracellular_concentration_mM, Z-score, p_value_Z-test and data_raw.
    BAP2 A226:B226 and T226, raw W3707. BAP3 A762:B762 and T762, raw W4039.
  snapshot_sha256: a7fcb4bc8aa5e394e7f6e2b99e327eaa88fa04111ab5602fc7cb3445f653802e
  support: supports
  summary: The BAP2 deletion (YBR068C) gave 0.04520 mM whole-cell free tryptophan,
    Z = 1.246, adjusted P = 0.8647. The BAP3 deletion (YDR046C) gave 0.04037 mM whole-cell
    free tryptophan, Z = 0.279, adjusted P = 0.9984. The screen does not measure transport
    or conversion rates.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-gcn4-screen
  kind: primary_source
  reference: DOI:10.1016/j.cell.2016.09.007
  locator: Table S3, intracellular_concentration_mM, Z-score, p_value_Z-test and data_raw.
    GCN4 A1155:B1155 and T1155, raw W5057.
  snapshot_sha256: a7fcb4bc8aa5e394e7f6e2b99e327eaa88fa04111ab5602fc7cb3445f653802e
  support: supports
  summary: The GCN4 deletion (YEL009C) gave 0.05819 mM whole-cell free tryptophan,
    Z = 3.848, adjusted P = 0.009765. The screen does not measure transport or conversion
    rates.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-gata-screen
  kind: primary_source
  reference: DOI:10.1016/j.cell.2016.09.007
  locator: Table S3, intracellular_concentration_mM, Z-score, p_value_Z-test and data_raw.
    GAT1 A1372:B1372 and T1372, raw W2020. GLN3 A1233:B1233 and T1233, raw W1337.
  snapshot_sha256: a7fcb4bc8aa5e394e7f6e2b99e327eaa88fa04111ab5602fc7cb3445f653802e
  support: supports
  summary: The GAT1 deletion (YFL021W) gave 0.04568 mM whole-cell free tryptophan,
    Z = 1.342, adjusted P = 0.8378. The GLN3 deletion (YER040W) gave 0.04438 mM whole-cell
    free tryptophan, Z = 1.081, adjusted P = 0.9366. The screen does not measure transport
    or conversion rates.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: trp-pool-decarboxylase-screen
  kind: primary_source
  reference: DOI:10.1016/j.cell.2016.09.007
  locator: Table S3, intracellular_concentration_mM, Z-score, p_value_Z-test and data_raw.
    ARO80 A1048:B1048 and T1048, raw W5121. ARO10 A1019:B1019 and T1019, raw W5150.
  snapshot_sha256: a7fcb4bc8aa5e394e7f6e2b99e327eaa88fa04111ab5602fc7cb3445f653802e
  support: supports
  summary: The ARO80 deletion (YDR421W) gave 0.03651 mM whole-cell free tryptophan,
    Z = -0.494, adjusted P = 0.9984. The ARO10 deletion (YDR380W) gave 0.03551 mM
    whole-cell free tryptophan, Z = -0.695, adjusted P = 0.9984. The screen does not
    measure transport or conversion rates.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-kinetics
  kind: primary_source
  reference: PMID:3546317
  locator: Europe PMC resultList.result[0].abstractText, cloned wild-type yeast ADH
    forms and the comparison with ethanol and butanol.
  snapshot_sha256: e9f47289e8b4e21df6e4950ced1645a46f456c1533bec8a44740b13221e3756d
  support: supports
  summary: The three cloned S. cerevisiae isozymes showed mainly ordered kinetics
    with ethanol. Adh2 had lower Michaelis and inhibition constants for ethanol. The
    longer-chain alcohol comparison with a substituted Adh1 does not establish the
    native Adh3 substrate range.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-ndi1-control
  kind: primary_source
  reference: PMID:10940011
  locator: PMC111347, Tables 1 and 6 with footnote a. Results on residual mitochondrial
    activity just before Table 6.
  snapshot_sha256: ab833ac00171d0296ee20ce8af14c152b8afe3fa65540edc7ef3719cce5035a3
  support: supports
  summary: CEN.PK209-1B lacks NDI1 and CEN.PK289-2B lacks ADH3 and NDI1. The reported
    latency is the difference after and before disruption of washed mitochondria.
    Table 6 presents one preparation per strain. The authors describe similar results
    with an independent preparation.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-residual
  kind: primary_source
  reference: PMID:10940011
  locator: PMC111347, Table 6, before, after and latency rows. Compare Results on
    alcohol dehydrogenase in the double mutant.
  snapshot_sha256: ab833ac00171d0296ee20ce8af14c152b8afe3fa65540edc7ef3719cce5035a3
  support: supports
  summary: Without NDI1, latent ethanol oxidation was 1.09 ± 0.03 with ADH3 and 0.31
    ± 0.01 without it, in µmol per minute per mg mitochondrial protein. The corresponding
    pentanol activities were 0.06 ± 0.01 and below 0.01. Residual ethanol activity
    precludes assigning all mitochondrial activity to Adh3.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh3-map
  kind: primary_source
  reference: DOI:10.1038/s41467-017-00359-0
  locator: Supplementary Data 5, A2:Q2 and A16:Q16. Compare Supplementary Data 2,
    A7:E7 and S7, AF7, AS7, BF7, BS7, CF7, CS7 and DF7.
  snapshot_sha256: b31619df13a0b0b321f9f0e38b425e83f87534ad8ca1c7d454a356eb78f1d1f7
  support: supports
  summary: ADH3 at YMR083W had mean supernatant to pellet ratios of 22.8749 after
    sonication and 24.6079 after carbonate. Its whole-yeast to mitochondrial ratio
    was 0.5795. G16 and Q16 mark soluble and matrix. The soluble, peripheral and integral
    scores were 0.9625, 0.0002 and 0. O16 is blank.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-probe-comparison
  kind: primary_source
  reference: PMID:40524011
  locator: PMC12317151, initial Results on APEX localization, Figure 1G–J and Figure
    EV1, especially panel C.
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
  summary: The wild-type comparison used separate matrix and intermembrane space probes
    and a control without APEX. Mass spectrometry followed affinity recovery of labeled
    proteins. Inner membrane proteins showed mixed patterns depending on topology.
    Preferential labeling indicates proximity but cannot establish solubility.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh3-proximity
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1
  locator: Dataset EV1, Description A12:B20, Normalized signal sum A105:D105 and AC105:AN105,
    MR6 IMS - MR6 Su9 A175:G175 and MR6 Matrix - MR6 mock A74:G74.
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
  summary: For Adh3 (P07246, YMR083W, S000004688), the log₂ difference for the intermembrane
    space probe minus matrix probe was −3.9566. Matrix probe minus mock was +4.5412.
    Both agree with differences of mean log₂ signals from four values per group in
    wild-type MR6.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh4-map
  kind: primary_source
  reference: DOI:10.1038/s41467-017-00359-0
  locator: Supplementary Data 5, A2:Q2 and A17:Q17. Compare Supplementary Data 2,
    A679:E679 and S679, AF679, AS679, BF679, BS679, CF679, CS679 and DF679.
  snapshot_sha256: b31619df13a0b0b321f9f0e38b425e83f87534ad8ca1c7d454a356eb78f1d1f7
  support: supports
  summary: ADH4 at YGL256W had ratios of 6.2547 after sonication and 15.532 after
    carbonate. The latter mean uses two defined ratios. G17 and Q17 mark soluble and
    matrix. The soluble score is 0.9585. The whole-yeast to mitochondrial ratio is
    9.0745, so the assignment need not apply to all cellular Adh4.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh4-proximity
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1
  locator: Dataset EV1, Description A12:B20, Normalized signal sum A183:D183 and AC183:AN183,
    MR6 IMS - MR6 Su9 A294:G294 and MR6 Matrix - MR6 mock, column A.
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
  summary: For Adh4 (P10127, YGL256W, S000003225), the reported intermembrane space
    minus matrix log₂ difference is −4.9883. One intermembrane space value is missing.
    The available values alone yield −4.9740. All four mock signals are missing and
    there is no separate matrix versus mock result for Adh4.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-matrix-annotation
  kind: database
  reference: UniProtKB:P07246
  locator: '#/comments/9/subcellularLocations/0/location and #/uniProtKBCrossReferences/36,
    including the evidence lists.'
  snapshot_sha256: b5b0b572319caff70d91d2eb95aa313a57a626868dd9c416ab818ba6bba6ef35
  support: supports
  summary: The matrix annotation SL-0170 cites PMIDs 1101965, 2188098 and 2943982.
    The SGD link to GO:0005759 cites PMID 3550419. These links identify sources, which
    address differing aspects of localization and import.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-activity-latency
  kind: primary_source
  reference: PMID:3550419
  locator: PMC365069, p. 298, Tables 1 and 2 with footnotes and Results describing
    the plasmid series in 900-17-1A.
  snapshot_sha256: 168bab7b24ce812fdd8f9578aafe54ccc90469e501e4fe43d7abf23b4e774866
  support: supports
  summary: In the YEpADH3-9 comparison, 94% of ADH activity copurified with mitochondria
    and disruption unmasked activity sevenfold. Fumarase recovery was 76%. With YEpADH2,
    only 0.4% of ADH activity copurified with mitochondria. These are activity fractions,
    distinct from the earlier antigen measurements.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-matrix-retention
  kind: primary_source
  reference: PMID:3550419
  locator: PMC365069, pp. 298–299, Figure 5, Table 2 and Results on matrix localization
    and the m77 comparison.
  snapshot_sha256: 168bab7b24ce812fdd8f9578aafe54ccc90469e501e4fe43d7abf23b4e774866
  support: supports
  summary: The intermembrane space marker was released while wild-type Adh3 activity
    remained with mitoplasts. The authors used this retention together with latency
    to infer a matrix location. They discuss possible binding outside the matrix for
    a modified precursor, m77, whose latency was only twofold.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-precursor
  kind: primary_source
  reference: PMID:3550419
  locator: PMC365069, p. 297, Figures 2–4 and Results on precursor and mature forms.
    Figure 4, lanes b–d.
  snapshot_sha256: 168bab7b24ce812fdd8f9578aafe54ccc90469e501e4fe43d7abf23b4e774866
  support: supports
  summary: In cells expressing wild-type ADH3 from a plasmid, the larger band visible
    during labeling disappeared during the chase while the mature band persisted.
    The time course supports processing in yeast. The gel cannot establish the precise
    first residue of the mature protein.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-antigen-strain
  kind: primary_source
  reference: PMID:2937632
  locator: PMC1166709, pp. 161–162, initial Results, Table I note and discussion of
    the single genomic copy. Compare p. 163, Figure 3 caption.
  snapshot_sha256: ec446198ab54e2eefc78b09a0e09c9563fcac72c6184a9344649e8aaf05e5e4f
  support: supports
  summary: The Table I strain 900-17 lacked cytosolic Adh1 and Adh2 and carried intact
    ADH3 on a plasmid. The authors mention similar localization at genomic dosage
    without showing those data. The fusion assays used a different recipient, 900-17-1A,
    lacking all three isozymes.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-antigen
  kind: primary_source
  reference: PMID:2937632
  locator: PMC1166709, pp. 161–162, first Results subsection, Figure 1 and Table I
    A and B with footnotes.
  snapshot_sha256: ec446198ab54e2eefc78b09a0e09c9563fcac72c6184a9344649e8aaf05e5e4f
  support: supports
  summary: In strain 900-17 carrying YEpADH3-9, 68% of Adh3 antigen fractionated with
    mitochondria, compared with 66% for citrate synthase and 2% for hexokinase. After
    outer membrane disruption, 99% of Adh3 remained with mitoplasts versus 94% for
    citrate synthase and 44% for cytochrome b₂.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-nad-latency
  kind: primary_source
  reference: PMID:2937632
  locator: PMC1166709, pp. 161–162, Table I C and text on NAD⁺ accessibility. Page
    165, final methods paragraph.
  snapshot_sha256: ec446198ab54e2eefc78b09a0e09c9563fcac72c6184a9344649e8aaf05e5e4f
  support: supports
  summary: Ethanol-dependent NAD⁺ reduction gave 94 mU per mg mitochondrial protein
    with intact mitochondria and 2,220 after solubilization. The authors interpret
    this latency as localization on the matrix side of the inner membrane.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-alkali
  kind: primary_source
  reference: PMID:2937632
  locator: PMC1166709, p. 162, Table I D and last paragraph in the left column, read
    with the final paragraph of p. 161.
  snapshot_sha256: ec446198ab54e2eefc78b09a0e09c9563fcac72c6184a9344649e8aaf05e5e4f
  support: supports
  summary: After alkali treatment 95% of Adh3 antigen was in the supernatant. For
    the integral membrane control cytochrome c₁, 90% was in the pellet. The authors
    leave two possibilities open, soluble matrix protein or loose association with
    the matrix face of the inner membrane.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-precursor-entry
  kind: database
  reference: UniProtKB:P07246
  locator: '#/features/0 and #/features/1 including locations, #/sequence/value positions
    25–26 and #/sequence/length.'
  snapshot_sha256: b5b0b572319caff70d91d2eb95aa313a57a626868dd9c416ab818ba6bba6ef35
  support: supports
  summary: The S288C entry assigns residues 1–24 of the 375-residue precursor to a
    transit peptide and starts the chain at Gln25. The next residue is Ser26. The
    transit feature cites PMID 2188098.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-cleavage-proposal
  kind: primary_source
  reference: PMID:2943982
  locator: PMC369115, Discussion on p. 3032, comparison to Adh1 and Adh2, proposed
    cleavage and N-terminal extension.
  snapshot_sha256: 9b58e2c2410a2f68c0a34d69148f0931afdea8a0dd3fee4d94cd5fa425e3216d
  support: supports
  summary: The authors described a 27-residue extension relative to Adh1 and Adh2.
    Ser26 was a proposed mature N terminus, inferred from comparison with other proteins.
    The alignment length is not a measurement of the cleaved segment.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-import
  kind: primary_source
  reference: PMID:2188098
  locator: PMC360641, p. 2803, initial Results and controls, p. 2804, Figure 1A, WT
    lanes, and p. 2806, Discussion.
  snapshot_sha256: 1d6dcbbd7e33c76f50449210107eb7e4ac4e2e9aa9faa2f195593506c392c0af
  support: supports
  summary: The protected product from wild-type precursor in isolated yeast mitochondria
    migrated as a mature species. The authors report loss of protection after mitochondrial
    lysis without showing the control. Their analysis distinguishes translocation
    into the matrix from removal of the presequence.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-mature
  kind: primary_source
  reference: PMID:2188098
  locator: PMC360641, pp. 2805–2806, Mature amino terminus of ADH III and Figure 4
    with the following interpretation.
  snapshot_sha256: 1d6dcbbd7e33c76f50449210107eb7e4ac4e2e9aa9faa2f195593506c392c0af
  support: supports
  summary: Direct sequencing of the purified wild-type enzyme was unsuccessful. Radiolabel
    peaks in cycles 4 and 5 for alanine and cycle 6 for isoleucine placed the start
    of the matrix protease product at Gln25 in vitro. The authors explicitly leave
    the in vivo start unconfirmed.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-map-design
  kind: primary_source
  reference: PMID:28819139
  locator: PMC5561175, Quantitative mapping of mitochondrial proteins, Figure 1 and
    Methods on yeast strains, sample preparation and statistical classification.
  snapshot_sha256: 25bbbde34f60fcc7a047ba8fcdd8971f4ea9c76acaf3827007613aad3d21b2df
  support: supports
  summary: The study of YPH499 derivatives used two biological replicates with label
    reversal. Sonication separated soluble protein from the membrane fraction. Carbonate
    also released peripheral proteins. Classification used both ratios. The class
    scores do not give the fraction of protein present at each site.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-class-design
  kind: primary_source
  reference: PMID:28819139
  locator: PMC5561175, Integrating a map of submitochondrial protein distribution,
    Figure 4f and Methods on inner and outer membrane assignment.
  snapshot_sha256: 25bbbde34f60fcc7a047ba8fcdd8971f4ea9c76acaf3827007613aad3d21b2df
  support: supports
  summary: The study integrated the fractionation results with outer membrane and
    intermembrane space reference proteomes. Solubility and matrix assignment are
    distinct results. Direct comparison of membrane fractions concerned integral proteins.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-early-isozyme
  kind: primary_source
  reference: PMID:1101965
  locator: Europe PMC resultList.result[0].abstractText, comparison of isolated mitochondria
    with total cellular activity.
  snapshot_sha256: dd55afb55e945f8b9f7bdc23655d52f5efa0dbac01f251a113e28048dbec4543
  support: supports
  summary: The authors assigned the activity in their isolated mitochondria to Adh3
    and estimated at most 10% of total cellular activity in mitochondria. Electrophoresis
    resolved five sub-bands. The abstract does not localize them to a mitochondrial
    subcompartment.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-atlas-design
  kind: primary_source
  reference: DOI:10.1093/nar/gkt933
  locator: Advance access p. 1, Introduction, GFP library paragraph.
  snapshot_sha256: cd7208baef193038737d86f83a5c589d8fdda3ca52aceeccb7fb0471a4eb86ca
  support: supports
  summary: The atlas used the yeast GFP collection with proteins tagged at their C
    termini and expressed under their natural promoters.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-atlas-scoring
  kind: primary_source
  reference: DOI:10.1083/jcb.201301120
  locator: pp. 839 and 847–848, GFP library, Image analysis and Detection of autofluorescence.
  snapshot_sha256: 8474d94c7a20cbd3a05ebaaa753dd867c61c2d24bf764e9a37e2438155876f3c
  support: supports
  summary: GFP was integrated at the chromosomal locus. Locations were assigned manually.
    The detection threshold was the untagged mean plus 2.58 standard deviations for
    the condition, with exceptions for recognizable signals other than cytosol or
    ambiguous calls.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh3-atlas
  kind: primary_source
  reference: PMID:24150937
  locator: Sheet1, A518 and B518, then F, K, P, U, V and AA on row 518. Headers in
    row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: YMR083W corresponds to ADH3. The calls for control, DTT, peroxide, starvation,
    Pup2-DAmP and MA3 are mitochondria, mitochondria, mitochondria, mitochondria,
    mitochondria and mitochondria, respectively.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-membrane-annotation
  kind: database
  reference: UniProtKB:P07246
  locator: '#/comments/9/subcellularLocations/1/location and #/uniProtKBCrossReferences/35,
    including both evidence lists.'
  snapshot_sha256: b5b0b572319caff70d91d2eb95aa313a57a626868dd9c416ab818ba6bba6ef35
  support: supports
  summary: UniProtKB assigns SL-0168 and GO:0005743. Both cite only PMID 2937632 for
    this location. The two fields repeat one interpretation of the same experiment.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-contamination
  kind: primary_source
  reference: PMID:28819139
  locator: PMC5561175, Identification of novel mitochondrial proteins, Figure 3 and
    comparison of yeast to mitochondrial abundance.
  snapshot_sha256: 25bbbde34f60fcc7a047ba8fcdd8971f4ea9c76acaf3827007613aad3d21b2df
  support: supports
  summary: The authors discuss co-isolation of proteins from other compartments and
    multiple localization. Lower whole-yeast to mitochondrial ratios indicate mitochondrial
    enrichment. The ratio alone cannot localize a protein within mitochondria.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-ambiguous
  kind: primary_source
  reference: DOI:10.1038/s41467-017-00359-0
  locator: Supplementary Data 5, A2:Q2 and A14:Q15. Compare the class flags in G–J
    to the model scores in K–M.
  snapshot_sha256: b31619df13a0b0b321f9f0e38b425e83f87534ad8ca1c7d454a356eb78f1d1f7
  support: supports
  summary: ADH1 and ADH2 both carry the ambiguous flag in J and no compartment flag
    in N–Q. Their whole-yeast to mitochondrial ratios are 18.8 and 31.0. Their recovery
    in the preparation alone does not confirm mitochondrial residence.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh1-proximity
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1
  locator: Dataset EV1, Normalized signal sum A16:D16 and AC16:AN16, MR6 IMS - MR6
    Su9 A286:G286 and MR6 Matrix - MR6 mock A102:G102.
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
  summary: For Adh1, the intermembrane space versus matrix log₂ difference was +4.4123.
    Matrix versus mock was −4.9651. This contrasts with Adh3. Relative enrichment
    over the matrix probe alone cannot distinguish the intermembrane space from material
    outside mitochondria.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-sites
  kind: database
  reference: UniProtKB:P07246
  locator: '#/features/2 and #/features/6 through #/features/12, ligand, location
    and evidence for each feature.'
  snapshot_sha256: b5b0b572319caff70d91d2eb95aa313a57a626868dd9c416ab818ba6bba6ef35
  support: supports
  summary: All eight zinc-binding site features, at precursor positions 71, 94, 95,
    125, 128, 131, 139 and 181, trace to P00330. Eight annotated positions do not
    imply eight ions or establish occupancy in yeast.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-conservation
  kind: primary_source
  reference: PMID:2943982
  locator: PMC369115, p. 3032, Table 5 and first paragraph beneath it.
  snapshot_sha256: 9b58e2c2410a2f68c0a34d69148f0931afdea8a0dd3fee4d94cd5fa425e3216d
  support: supports
  summary: The Adh3 sequence conserved the sites compared with yeast Adh1 for the
    active site, cofactor and noncatalytic zinc. The comparison does not measure bound
    zinc in purified Adh3.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-linkage
  kind: primary_source
  reference: PMID:2943982
  locator: PMC369115, pp. 3027 and 3029, disruption results, Figure 5 and Integration
    of the cloned gene at the ADH3 locus.
  snapshot_sha256: 9b58e2c2410a2f68c0a34d69148f0931afdea8a0dd3fee4d94cd5fa425e3216d
  support: supports
  summary: The disrupted locus gave the expected DNA fragment shift. After crossing
    strain 900-17-101a with SF4-1B, all spores lacked Adh3 activity. The authors identify
    ADH3 as the structural gene for the third yeast isozyme.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh3-activity
  kind: primary_source
  reference: PMID:2943982
  locator: PMC369115, p. 3027, Table 3, activity columns for glucose and glycerol-lactate.
  snapshot_sha256: 9b58e2c2410a2f68c0a34d69148f0931afdea8a0dd3fee4d94cd5fa425e3216d
  support: supports
  summary: In 900-17-1A the two activities were below 2 and below 3 mU per mg protein.
    With YEpADH3-9 in the same recipient they were 580 and 1,900, respectively. Strain
    301.10a with chromosomal ADH3 gave 150 and 450. The plasmid comparison does not
    measure native abundance.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh3-ha
  kind: primary_source
  reference: PMID:17139254
  locator: Fig. 7F, p. 5732, and ADH3 expression results, p. 5731. Compare WT, ABY71
    and ABY74.
  snapshot_sha256: ae512eab8a40af958b3340f4c53851334dec17f1df263deab6634db08a856355
  support: supports
  summary: The authors tagged Adh3 at its C terminus with three HA epitopes. Adh3-HA
    was prominent in the zinc-replete samples and weak during zinc limitation even
    in the zap1 mutant.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-fusion
  kind: primary_source
  reference: PMID:2937632
  locator: PMC1166709, pp. 162–163, Figures 1–3 and Table II, mitochondrial and cytosolic
    columns.
  snapshot_sha256: ec446198ab54e2eefc78b09a0e09c9563fcac72c6184a9344649e8aaf05e5e4f
  support: supports
  summary: The intact Adh3 construct gave 78% mitochondrial and 21% cytosolic antigen.
    Replacing the first 28 residues in the Adh1/3 or Adh2/3 fusion shifted these percentages
    to 5 and 92 or 8 and 89, respectively. The Adh3/2 fusion containing the first
    48 Adh3 residues gave 80% mitochondrial antigen.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-fusion-latency
  kind: primary_source
  reference: PMID:2937632
  locator: PMC1166709, p. 163, Table III and notes. Compare Figure 1 and the separate
    assay in Table I C.
  snapshot_sha256: ec446198ab54e2eefc78b09a0e09c9563fcac72c6184a9344649e8aaf05e5e4f
  support: supports
  summary: In the fusion series the mitochondrial fraction showed 34-fold unmasking
    for intact Adh3 and 55-fold for Adh3/2. This series used a different detergent
    from Table I. Targeting of a chimera does not establish membrane attachment of
    native Adh3.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-tat1-map
  kind: primary_source
  reference: DOI:10.1038/s41467-017-00359-0
  locator: Supplementary Data 5, A2:Q2 and A806:Q806. Compare the individual ratios
    in Supplementary Data 2, row 998, and Supplementary Data 4, first sheet A157:D157
    and individual datasets MQ, row 158.
  snapshot_sha256: b31619df13a0b0b321f9f0e38b425e83f87534ad8ca1c7d454a356eb78f1d1f7
  support: supports
  summary: For Tat1 (YBR069C), I806 and O806 mark integral protein and inner membrane.
    The integral score is 0.9179. The whole-yeast to mitochondrial ratio is 1.2880.
    The supernatant to pellet means are 0.1848 and 0.4984. Only one carbonate ratio
    was available.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-tat1-depletion
  kind: primary_source
  reference: PMID:28819139
  locator: PMC5561175, Figure 4a–c and Methods on identification of integral inner
    and outer membrane proteins. Compare Supplementary Data 4, individual datasets
    MQ, A158:AE158.
  snapshot_sha256: 25bbbde34f60fcc7a047ba8fcdd8971f4ea9c76acaf3827007613aad3d21b2df
  support: supports
  summary: The study inferred inner membrane location from depletion in the outer
    membrane relative to total membranes. For Tat1 the three outer membrane intensities
    read zero. Relative values of 0, 0.0001 and 0 give a mean of 0.0000333. This comparison
    does not isolate Tat1 in a purified inner membrane fraction.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-tat1-entry
  kind: database
  reference: UniProtKB:P38085
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/21,
    #/uniProtKBCrossReferences/24, #/uniProtKBCrossReferences/6'
  snapshot_sha256: aef64ef3eaf2713e97a4101a84119873201608f35599cacd9911bfe609b7a985
  support: supports
  summary: The S288C TAT1 entry links YBR069C to GeneID 852361, SGD S000000273 and
    RefSeq NP_009625.1 on NM_001178417.1. The reviewed protein has 619 residues.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-tat1-design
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
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-tat1-fraction
  kind: primary_source
  reference: PMID:14560004
  locator: PMC207609, sec22, Subcellular localization, and Fig. 6A legend.
  snapshot_sha256: e7bfe7a618cda75505a09b85c987db28e9d27b80f645754eb9e7f14fe60eade3
  support: supports
  summary: The authors compared 11 sucrose gradient fractions from wild-type cells
    bearing either tagged construct. They identify Pma1 as a plasma membrane marker,
    Pep12 as endosomal, Vps10 as Golgi and ALP as vacuolar.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-tat1-blot
  kind: primary_source
  reference: DOI:10.1128/mcb.23.21.7566-7584.2003
  locator: PMC207609, f6, panel A, Tat1 and Pma1 rows. Panel B, wild-type P13 and
    P100.
  snapshot_sha256: a802c3632060a527da1e0409295d686154de82715ba55634723ee979ee997850
  support: supports
  summary: The strong Tat1 bands are at the dense end of the gradient near Pma1. The
    wild-type Tat1 and Pma1 bands in panel B are both stronger in P13 than in P100.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-tat1-conclusion
  kind: primary_source
  reference: PMID:14560004
  locator: PMC207609, sec22, paragraph interpreting Fig. 6A.
  snapshot_sha256: e7bfe7a618cda75505a09b85c987db28e9d27b80f645754eb9e7f14fe60eade3
  support: supports
  summary: The authors place most tagged Tat1 at the plasma membrane and most tagged
    Tat2 on internal membranes, with a smaller Tat2 pool at the plasma membrane.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-tat1-atlas
  kind: primary_source
  reference: PMID:24150937
  locator: Sheet1, A644 and B644, then F, K, P, U, V and AA on row 644. Headers in
    row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: YBR069C corresponds to TAT1. The calls for control, DTT, peroxide, starvation,
    Pup2-DAmP and MA3 are cell periphery, cell periphery, cell periphery, cytosol,
    cell periphery and cell periphery, respectively.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh4-entry
  kind: database
  reference: UniProtKB:P10127
  locator: '#/genes/0, #/uniProtKBCrossReferences/19 and #/comments/7/subcellularLocations/0/location.'
  snapshot_sha256: e17b4a3281a77859f6716fb9072a8282ceffe3efb7ebbaf208589f1c18573cfd
  support: supports
  summary: P10127 is the ADH4 product at YGL256W, SGD S000003225. The location annotation
    SL-0173 gives the organelle. It does not distinguish matrix from other mitochondrial
    compartments.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-solubility-repeats
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5561175.1/41467_2017_359_MOESM4_ESM.xlsx
  locator: Supplementary Data 2, rows 7, 679 and 998. See row 3 for ratios in S, AF,
    AS, BF, BS, CF, CS and DF and unique peptide counts in L, Y, AL, AY, BL, BY, CL
    and CY.
  snapshot_sha256: 92817f80b8f41954a4379cd073a50efe3e829756663eedf792f718545d518a6b
  support: supports
  summary: Adh3 had 15 to 33 unique peptides in each of the eight measurements. Direction-corrected
    means reproduce 22.8749 after sonication and 24.6079 after carbonate. Adh4 has
    two defined carbonate ratios and Tat1 has one. Undefined values were omitted from
    the corresponding checks.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-med-2937632
  kind: primary_source
  reference: https://europepmc.org/article/MED/2937632
  locator: 'Europe PMC MED JSON, #/resultList/result/0. See title, pmid, doi and abstractText.'
  snapshot_sha256: 4423547d732c58763bf0903789f1ab23b7e8953728ef226ca6cf4433a3367a74
  support: supports
  summary: The abstract describes a location inside the inner membrane. The full text
    clarifies that the authors mean the matrix side and leave attachment open. The
    abstract and article report the same study.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-med-10940011
  kind: primary_source
  reference: https://europepmc.org/article/MED/10940011
  locator: 'Europe PMC MED JSON, #/resultList/result/0. See title, pmid, doi and abstractText.'
  snapshot_sha256: d198648f9c199ba25c30fa60162678fcf51c5623174af970b43fb28f84d65215
  support: supports
  summary: The authors report residual alcohol dehydrogenase activity without ADH3
    and NDI1. The substrate-specific values are in Table 6. The abstract and article
    report the same study.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-med-2188098
  kind: primary_source
  reference: https://europepmc.org/article/MED/2188098
  locator: 'Europe PMC MED JSON, #/resultList/result/0. See title, pmid, doi and abstractText.'
  snapshot_sha256: 77cf7c9d31bdf879ae2f33e149a474a0fb96ab4227dad18b1cbd4015683f8a86
  support: supports
  summary: The authors identify Gln25 as the start of mature wild-type Adh3. The full
    paper limits the direct determination to material processed in vitro. The abstract
    and article report the same study.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-med-2943982
  kind: primary_source
  reference: https://europepmc.org/article/MED/2943982
  locator: 'Europe PMC MED JSON, #/resultList/result/0. See title, pmid, doi and abstractText.'
  snapshot_sha256: 7d785c2ce00ca4f232cbb5f7a3d72014fad97a98f16f17e943c37fcec8e0909b
  support: supports
  summary: The authors identify the structural gene by integration and distinguish
    a sequence extension from the rest of the protein. The abstract and article report
    the same study.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-med-3550419
  kind: primary_source
  reference: https://europepmc.org/article/MED/3550419
  locator: 'Europe PMC MED JSON, #/resultList/result/0. See title, pmid, doi and abstractText.'
  snapshot_sha256: b1c30eed0466bd4f7ee34dc838f8f4f73c7d7fd220f50fdc27629f7b8e87f9ac
  support: supports
  summary: The authors report a larger Adh3 precursor and its conversion to a smaller
    form in yeast. Matrix assignment in the paper uses latency and fractionation together.
    The abstract and article report the same study.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-membrane-repeats
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5561175.1/41467_2017_359_MOESM6_ESM.xlsx
  locator: Supplementary Data 4, first sheet A157:D157 and individual datasets MQ,
    headers and A158:AE158.
  snapshot_sha256: bd00afb977bd5ce92b9fcc09f8d79fe0b18d7d6735c4343ca54c9131819b3000
  support: supports
  summary: Tat1 has two, three and two unique peptides in the three comparisons. All
    three total membrane intensities are positive. The reported outer membrane intensities
    and ratio counts read zero. The three relative values in L, U and AD are 0, 0.0001
    and 0. The mean is consistent with the summary sheet. This contrast cannot exclude
    material from nonmitochondrial membranes.
  accessed_at: '2026-12-20T14:27:27.728749Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: In budding yeast, Gap1 supported tryptophan uptake during nitrogen starvation.
    Ssy1 was required for the AGP1 reporter response. Agp1 transport remains a prediction.
    Loss of ARO8 increased the whole-cell tryptophan pool and ARO10 expression in
    separate comparisons. The individual Pdc and reductase assignments remain unresolved.
    Adh3 has a soluble matrix pool. The inner membrane assignment remains a prediction.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  evidence_ids:
  - native
  - trp-pool-branch-chemistry
  - trp-pool-branch-growth
  - trp-pool-screen-design
  - trp-pool-screen-reference
  - trp-pool-aro8-pool
  - trp-pool-aro9-pool
  - trp-pool-aro8-chemostat
  - trp-pool-aro8-locus
  - trp-pool-aro8-protein
  - trp-pool-aro8-clone
  - trp-pool-gcn4
  - trp-pool-gcn4-design
  - trp-pool-gcn4-result
  - trp-pool-aro9-locus
  - trp-pool-aro9-design
  - trp-pool-aro9-reporter
  - trp-pool-aro9-transcripts
  - trp-pool-aro10-locus
  - trp-pool-aro10-reporter
  - trp-pool-aro10-nitrogen
  - trp-pool-aro10-transcripts
  - trp-pool-microarray-legend
  - trp-pool-microarray-design
  - trp-pool-microarray-aro9
  - trp-pool-microarray-aro10
  - trp-pool-reference-columns
  - trp-pool-gat1
  - trp-pool-gln3
  - trp-pool-gata-design
  - trp-pool-gat1-transcripts
  - trp-pool-gln3-transcripts
  - trp-pool-gat1-constructs
  - trp-pool-gln3-constructs
  - trp-pool-gat1-occupancy
  - trp-pool-gln3-occupancy
  - trp-pool-gata-urea
  - trp-pool-gata-element
  - trp-pool-agp1-locus
  - trp-pool-agp1-protein
  - trp-pool-gap1-locus
  - trp-pool-gap1-protein
  - trp-pool-ssy1-protein
  - trp-pool-ssy1-reporter
  - trp-pool-external-signal
  - trp-pool-external-scope
  - trp-pool-carrier-reporters
  - trp-pool-branch-method
  - trp-pool-branch-metabolites
  - trp-pool-branch-supplement
  - trp-pool-gap1-design
  - trp-pool-gap1-uptake
  - trp-pool-agp1-time-course
  - trp-pool-agp1-initial
  - trp-pool-carrier-model
  - trp-pool-carrier-chemistry
  - trp-pool-carrier-constructs
  - trp-pool-carrier-rates
  - trp-pool-agp1-site
  - trp-pool-gap1-site
  - trp-pool-carrier-atlas
  - trp-pool-gfp-design
  - trp-pool-gfp-scoring
  - trp-pool-factor-atlas
  - trp-pool-probe-map
  - trp-pool-supplement-image
  - trp-pool-med-9891035
  - trp-pool-med-24852066
  - trp-pool-med-24733517
  - trp-pool-gap1-agp1
  - trp-pool-tat1-tat2
  - trp-pool-bap2-bap3
  - trp-pool-gcn4-screen
  - trp-pool-gata-screen
  - trp-pool-decarboxylase-screen
  - local-kinetics
  - local-ndi1-control
  - local-residual
  - local-adh3-map
  - local-probe-comparison
  - local-adh3-proximity
  - local-adh4-map
  - local-adh4-proximity
  - local-matrix-annotation
  - local-activity-latency
  - local-matrix-retention
  - local-precursor
  - local-antigen-strain
  - local-antigen
  - local-nad-latency
  - local-alkali
  - local-precursor-entry
  - local-cleavage-proposal
  - local-import
  - local-mature
  - local-map-design
  - local-class-design
  - local-early-isozyme
  - local-atlas-design
  - local-atlas-scoring
  - local-adh3-atlas
  - local-membrane-annotation
  - local-contamination
  - local-ambiguous
  - local-adh1-proximity
  - local-sites
  - local-conservation
  - local-linkage
  - local-adh3-activity
  - local-adh3-ha
  - local-fusion
  - local-fusion-latency
  - local-tat1-map
  - local-tat1-depletion
  - local-tat1-entry
  - local-tat1-design
  - local-tat1-fraction
  - local-tat1-blot
  - local-tat1-conclusion
  - local-tat1-atlas
  - local-adh4-entry
  - local-solubility-repeats
  - local-med-2937632
  - local-med-10940011
  - local-med-2188098
  - local-med-2943982
  - local-med-3550419
  - local-membrane-repeats
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The S288C loci and protein links agree with the assignments for Aro8, Gap1
    and Agp1. The Gcn4 disruption reduced ARO8 reporter expression. Rapamycin increased
    recruitment of tagged Gat1 and Gln3 at ARO9 and ARO10. Removing Aro80 nearly abolished
    the Gat1 increase and left residual Gln3 enrichment. These measurements complement
    the gene deletion data. Compared the internal and external tryptophan responses,
    uptake studies and the transporter gene rule. Checked 19 array samples and five
    probe assignments, recalculated the ARO10 expression ratio and checked 4,678 tryptophan
    Z scores and adjusted P values. The atlas and promoter studies used different
    constructs. The prior tracer, purified enzyme and partial fraction results retain
    their original scope. Checked the original latency controls, the alkali fractions,
    the ADH3 import comparisons and the solubility and proximity tables. Compared
    the protein assignments with the yeast locus records and reporter calls.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  evidence_ids:
  - native
  - trp-pool-branch-chemistry
  - trp-pool-branch-growth
  - trp-pool-screen-design
  - trp-pool-screen-reference
  - trp-pool-aro8-pool
  - trp-pool-aro9-pool
  - trp-pool-aro8-chemostat
  - trp-pool-aro8-locus
  - trp-pool-aro8-protein
  - trp-pool-aro8-clone
  - trp-pool-gcn4
  - trp-pool-gcn4-design
  - trp-pool-gcn4-result
  - trp-pool-aro9-locus
  - trp-pool-aro9-design
  - trp-pool-aro9-reporter
  - trp-pool-aro9-transcripts
  - trp-pool-aro10-locus
  - trp-pool-aro10-reporter
  - trp-pool-aro10-nitrogen
  - trp-pool-aro10-transcripts
  - trp-pool-microarray-legend
  - trp-pool-microarray-design
  - trp-pool-microarray-aro9
  - trp-pool-microarray-aro10
  - trp-pool-reference-columns
  - trp-pool-gat1
  - trp-pool-gln3
  - trp-pool-gata-design
  - trp-pool-gat1-transcripts
  - trp-pool-gln3-transcripts
  - trp-pool-gat1-constructs
  - trp-pool-gln3-constructs
  - trp-pool-gat1-occupancy
  - trp-pool-gln3-occupancy
  - trp-pool-gata-urea
  - trp-pool-gata-element
  - trp-pool-agp1-locus
  - trp-pool-agp1-protein
  - trp-pool-gap1-locus
  - trp-pool-gap1-protein
  - trp-pool-ssy1-protein
  - trp-pool-ssy1-reporter
  - trp-pool-external-signal
  - trp-pool-external-scope
  - trp-pool-carrier-reporters
  - trp-pool-branch-method
  - trp-pool-branch-metabolites
  - trp-pool-branch-supplement
  - trp-pool-gap1-design
  - trp-pool-gap1-uptake
  - trp-pool-agp1-time-course
  - trp-pool-agp1-initial
  - trp-pool-carrier-model
  - trp-pool-carrier-chemistry
  - trp-pool-carrier-constructs
  - trp-pool-carrier-rates
  - trp-pool-agp1-site
  - trp-pool-gap1-site
  - trp-pool-carrier-atlas
  - trp-pool-gfp-design
  - trp-pool-gfp-scoring
  - trp-pool-factor-atlas
  - trp-pool-probe-map
  - trp-pool-supplement-image
  - trp-pool-med-9891035
  - trp-pool-med-24852066
  - trp-pool-med-24733517
  - trp-pool-gap1-agp1
  - trp-pool-tat1-tat2
  - trp-pool-bap2-bap3
  - trp-pool-gcn4-screen
  - trp-pool-gata-screen
  - trp-pool-decarboxylase-screen
  - local-kinetics
  - local-ndi1-control
  - local-residual
  - local-adh3-map
  - local-probe-comparison
  - local-adh3-proximity
  - local-adh4-map
  - local-adh4-proximity
  - local-matrix-annotation
  - local-activity-latency
  - local-matrix-retention
  - local-precursor
  - local-antigen-strain
  - local-antigen
  - local-nad-latency
  - local-alkali
  - local-precursor-entry
  - local-cleavage-proposal
  - local-import
  - local-mature
  - local-map-design
  - local-class-design
  - local-early-isozyme
  - local-atlas-design
  - local-atlas-scoring
  - local-adh3-atlas
  - local-membrane-annotation
  - local-contamination
  - local-ambiguous
  - local-adh1-proximity
  - local-sites
  - local-conservation
  - local-linkage
  - local-adh3-activity
  - local-adh3-ha
  - local-fusion
  - local-fusion-latency
  - local-tat1-map
  - local-tat1-depletion
  - local-tat1-entry
  - local-tat1-design
  - local-tat1-fraction
  - local-tat1-blot
  - local-tat1-conclusion
  - local-tat1-atlas
  - local-adh4-entry
  - local-solubility-repeats
  - local-med-2937632
  - local-med-10940011
  - local-med-2188098
  - local-med-2943982
  - local-med-3550419
  - local-membrane-repeats
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: Keep the amino acceptor finding resolved. Retain both major findings. The
    three Pdc alternatives lack isozyme-specific turnover evidence. The six terminal
    reductions lack enzyme-specific forward measurements. The new regulation and pool
    comparisons do not resolve those steps.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  evidence_ids:
  - native
  - trp-pool-branch-chemistry
  - trp-pool-branch-growth
  - trp-pool-screen-design
  - trp-pool-screen-reference
  - trp-pool-aro8-pool
  - trp-pool-aro9-pool
  - trp-pool-aro8-chemostat
  - trp-pool-aro8-locus
  - trp-pool-aro8-protein
  - trp-pool-aro8-clone
  - trp-pool-gcn4
  - trp-pool-gcn4-design
  - trp-pool-gcn4-result
  - trp-pool-aro9-locus
  - trp-pool-aro9-design
  - trp-pool-aro9-reporter
  - trp-pool-aro9-transcripts
  - trp-pool-aro10-locus
  - trp-pool-aro10-reporter
  - trp-pool-aro10-nitrogen
  - trp-pool-aro10-transcripts
  - trp-pool-microarray-legend
  - trp-pool-microarray-design
  - trp-pool-microarray-aro9
  - trp-pool-microarray-aro10
  - trp-pool-reference-columns
  - trp-pool-gat1
  - trp-pool-gln3
  - trp-pool-gata-design
  - trp-pool-gat1-transcripts
  - trp-pool-gln3-transcripts
  - trp-pool-gat1-constructs
  - trp-pool-gln3-constructs
  - trp-pool-gat1-occupancy
  - trp-pool-gln3-occupancy
  - trp-pool-gata-urea
  - trp-pool-gata-element
  - trp-pool-agp1-locus
  - trp-pool-agp1-protein
  - trp-pool-gap1-locus
  - trp-pool-gap1-protein
  - trp-pool-ssy1-protein
  - trp-pool-ssy1-reporter
  - trp-pool-external-signal
  - trp-pool-external-scope
  - trp-pool-carrier-reporters
  - trp-pool-branch-method
  - trp-pool-branch-metabolites
  - trp-pool-branch-supplement
  - trp-pool-gap1-design
  - trp-pool-gap1-uptake
  - trp-pool-agp1-time-course
  - trp-pool-agp1-initial
  - trp-pool-carrier-model
  - trp-pool-carrier-chemistry
  - trp-pool-carrier-constructs
  - trp-pool-carrier-rates
  - trp-pool-agp1-site
  - trp-pool-gap1-site
  - trp-pool-carrier-atlas
  - trp-pool-gfp-design
  - trp-pool-gfp-scoring
  - trp-pool-factor-atlas
  - trp-pool-probe-map
  - trp-pool-supplement-image
  - trp-pool-med-9891035
  - trp-pool-med-24852066
  - trp-pool-med-24733517
  - trp-pool-gap1-agp1
  - trp-pool-tat1-tat2
  - trp-pool-bap2-bap3
  - trp-pool-gcn4-screen
  - trp-pool-gata-screen
  - trp-pool-decarboxylase-screen
  - local-kinetics
  - local-ndi1-control
  - local-residual
  - local-adh3-map
  - local-probe-comparison
  - local-adh3-proximity
  - local-adh4-map
  - local-adh4-proximity
  - local-matrix-annotation
  - local-activity-latency
  - local-matrix-retention
  - local-precursor
  - local-antigen-strain
  - local-antigen
  - local-nad-latency
  - local-alkali
  - local-precursor-entry
  - local-cleavage-proposal
  - local-import
  - local-mature
  - local-map-design
  - local-class-design
  - local-early-isozyme
  - local-atlas-design
  - local-atlas-scoring
  - local-adh3-atlas
  - local-membrane-annotation
  - local-contamination
  - local-ambiguous
  - local-adh1-proximity
  - local-sites
  - local-conservation
  - local-linkage
  - local-adh3-activity
  - local-adh3-ha
  - local-fusion
  - local-fusion-latency
  - local-tat1-map
  - local-tat1-depletion
  - local-tat1-entry
  - local-tat1-design
  - local-tat1-fraction
  - local-tat1-blot
  - local-tat1-conclusion
  - local-tat1-atlas
  - local-adh4-entry
  - local-solubility-repeats
  - local-med-2937632
  - local-med-10940011
  - local-med-2188098
  - local-med-2943982
  - local-med-3550419
  - local-membrane-repeats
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
  description: The enzyme assays and genetics support tryptophan with 2-oxoglutarate
    for Aro8 and with phenylpyruvate for Aro9. The ARO8 coding assignment agrees with
    the S288C clone. Free tryptophan was higher after ARO8 loss in two studies. The
    pool, reporter and kynurenine comparisons do not establish either amino acceptor
    or the contribution of each carrier. The Tat1 fractionation result concerns the
    site of entry. It does not identify which enzyme receives imported tryptophan.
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
  - mechanistic_edges[id=aro8-encodes-enzyme]
  - mechanistic_edges[id=edge-086]
  - mechanistic_edges[id=edge-047]
  - mechanistic_edges[id=gap1-trp-entry]
  - mechanistic_edges[id=agp1-trp-entry]
  - mechanistic_edges[id=tat1-plasma-membrane]
  - mechanistic_edges[id=tat1-mitochondrial-membrane-candidate]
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
  - trp-pool-aro8-locus
  - trp-pool-aro8-protein
  - trp-pool-aro8-clone
  - trp-pool-aro9-locus
  - trp-pool-aro9-reporter
  - trp-pool-aro8-pool
  - trp-pool-aro9-pool
  - trp-pool-aro8-chemostat
  - trp-pool-screen-design
  - trp-pool-screen-reference
  - trp-pool-branch-growth
  - trp-pool-branch-chemistry
  - trp-pool-branch-metabolites
  - trp-pool-branch-supplement
  - trp-pool-carrier-reporters
  - trp-pool-gap1-uptake
  - trp-pool-agp1-time-course
  - trp-pool-agp1-initial
  - trp-pool-carrier-rates
  - local-tat1-map
  - local-tat1-depletion
  - local-tat1-entry
  - local-tat1-fraction
  - local-tat1-blot
  - local-tat1-conclusion
  - local-tat1-atlas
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261220T064742Z-yeast-tryptophan-uptake-and-carbon-fate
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
  description: Purified tagged Aro10 used indole-3-pyruvate. The additional transcript
    and promoter comparisons are specific to ARO10 expression. The separate yeast
    pyruvate decarboxylase preparation had unspecified isozyme composition. The genetic
    comparison removed all three Pdc proteins together. Neither the model alternatives
    nor the whole-cell measurements distinguish individual Pdc activities.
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
  - mechanistic_edges[id=aro8-influences-aro10-expression]
  - mechanistic_edges[id=gat1-regulates-aro10]
  - mechanistic_edges[id=gln3-regulates-aro10]
  - mechanistic_edges[id=ammonium-regulates-aro10]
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
  - trp-pool-aro10-locus
  - trp-pool-aro10-reporter
  - trp-pool-aro10-nitrogen
  - trp-pool-aro10-transcripts
  - trp-pool-microarray-design
  - trp-pool-microarray-aro10
  - trp-pool-microarray-legend
  - trp-pool-reference-columns
  - trp-pool-probe-map
  - trp-pool-gat1-transcripts
  - trp-pool-gln3-transcripts
  - trp-pool-gat1-occupancy
  - trp-pool-gln3-occupancy
  - trp-pool-decarboxylase-screen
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261220T064742Z-yeast-tryptophan-uptake-and-carbon-fate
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
  description: Whole-cell tracer and precursor-feeding studies support tryptophol
    formation. The dehydrogenase panel measured a different alcohol. The six individual
    reductions of indole-3-acetaldehyde with NADH remain provisional. The Adh3 branch
    requires unverified transfers. Adh3 import and matrix activity were measured with
    other substrates or readouts. The proteome map places mitochondrial Adh4 in the
    matrix. Its use in the modeled cytosolic reaction remains uncertain.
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
  - mechanistic_edges[id=yeast-tryptophol-input]
  - mechanistic_edges[id=location-36703d5e93fc]
  - mechanistic_edges[id=location-b5d74d4cb0f4]
  - mechanistic_edges[id=location-c3e54c00840d]
  - mechanistic_edges[id=adh4-matrix-candidate]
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
  - trp-pool-branch-method
  - trp-pool-branch-metabolites
  - trp-pool-branch-supplement
  - trp-pool-aro8-pool
  - trp-pool-aro9-pool
  - trp-pool-screen-reference
  - trp-pool-screen-design
  - local-kinetics
  - local-ndi1-control
  - local-residual
  - local-adh3-map
  - local-adh3-proximity
  - local-matrix-retention
  - local-alkali
  - local-import
  - local-membrane-annotation
  - local-adh3-atlas
  - local-adh4-map
  - local-adh4-proximity
  - local-adh4-entry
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261220T064742Z-yeast-tryptophan-uptake-and-carbon-fate
    finding_id: aldehyde-reductase
  disposition_reason: Keep all six individual reductase assignments open. The Adh1
    structure has two zinc sites per chain. Purified Adh4 responded to zinc and showed
    no activation by iron. Neither result identifies the aldehyde substrate in these
    cells. Extracellular recovery leaves the exit mechanism and any mitochondrial
    contribution unresolved.
actions:
- action_id: resolve-aminotransferase
  description: Retain the substrate assignments within the original preparation limits.
    Keep carrier-to-enzyme transfers as predictions and distinguish kynurenine metabolism
    from the tryptophol pathway.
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
  description: Keep the three individual Pdc assignments provisional. Look for a primary
    indole-3-pyruvate measurement tied to the identity of each Pdc preparation. Keep
    reporter signals and transcript ratios separate from catalytic rates.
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
  description: Retain the whole-cell conversion separately from the proposed enzyme
    assignments. Seek published measurements of indole-3-acetaldehyde reduction tied
    to each protein and electron donor. Verify the proposed compartment transfers
    independently.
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
- The Gap1 comparison used nitrogen-starved cells. The Figure 1B values are visual
  intervals. The Agp1 studies differ in induction and timing. One describes uptake
  without showing the time course, another reports equal initial rates and a third
  gives a result below its reporting threshold.
- The ssy1 deletion strain is 30501c in the Table 2 footnote and 32501c in Table 1
  and two legends. The result concerns reporter induction. It does not establish direct
  binding or transport of tryptophan by Ssy1.
- The ARO10 reporter means give about sixfold differences on ammonium, while the text
  reports eightfold. The separate transcript ratio is 2.08 within GSE52256. The GSE6405
  matrix lacks an ammonium-labeled column despite the Figure 6 attribution. The reference
  samples for the plotted bars remain uncertain.
- The ARO9 reporter results depend on nitrogen source and background. The deletion
  comparisons do not prove direct repression by Aro8. The Gcn4 motif is not a binding
  measurement. The GFP, TAP and promoter fusions report distinct properties.
- Deletion-screen estimates use the screened population as reference. The six single
  carrier deletions did not give a significant tryptophan shift after correction.
  That does not exclude substrate uptake. The GCN4 deletion affected the free pool
  without identifying the intermediates responsible.
- The double mutant had a much larger kynurenine signal in the main experiment than
  in the supplementary series. The two platforms and the growth comparison cannot
  quantify flux to tryptophol. Source images, matrices, articles and their abstracts
  are linked representations of the same studies.
- Adh3 latency, retention, import and fractionation support a soluble matrix pool.
  Alkali released 95% of the antigen. Loose association with the inner membrane is
  possible. Neither membrane integration nor the fraction bound in vivo is established.
- The ADH3 deletion in an ndi1 background left about 28% of the latent ethanol oxidation
  signal in the tabulated preparation. The two strains do not identify the source
  of the remaining activity. The tagged reporters, modified precursors and native
  protein have different evidential scopes.
- The solubility and proximity scores classify relative enrichment. Missing intensities
  limit the comparisons. The article, supplementary tables, figures and indexed abstract
  of each study count as one study.
- The Adh4 classification applies to the mitochondrial preparation. A high whole-cell
  to mitochondrial ratio and incomplete probe controls limit its interpretation. A
  cytosolic pool remains possible. Neither location by itself verifies an aldehyde
  transfer or a reductase assignment.
- Tat1 followed the plasma membrane marker. Its inner membrane assignment in the proteome
  map depends on relative depletion in the outer membrane comparison. The data do
  not establish a mitochondrial tryptophan transport step.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261220T064742Z-yeast-tryptophan-uptake-and-carbon-fate
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The nitrogen-starvation comparison supports Gap1 transport. Induction of the AGP1
  reporter requires Ssy1, but the uptake experiments disagree about Agp1. A whole-cell
  tryptophan increase and a separate ARO10 expression change cannot specify which
  enzyme reduces the aldehyde.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
