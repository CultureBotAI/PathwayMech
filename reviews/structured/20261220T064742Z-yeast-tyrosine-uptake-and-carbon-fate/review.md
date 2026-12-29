# Scientific successor review of L-tyrosine degradation III

- Review: 20261220T064742Z-yeast-tyrosine-uptake-and-carbon-fate
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-20T06:47:38.145371Z
- Finished UTC: 2026-12-20T06:47:42.800012Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Yeast acquired tyrosine and recovered labeled carbon in tyrosol. The graph distinguishes uptake capacity, compartment assignments and substrate-specific turnover. The three Pdc candidates and five individual NADH reductase assignments remain open.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d43be58d4df23bb77e2734c4fa28136b65197f7e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-4108 | data/pathways/l-tyrosine-degradation-iii.yaml | maintained | L-tyrosine degradation III |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/kgx | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-4108 | 8448 passed, 3 skipped, 22 warnings in 8875.89s (2:27:55) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-4108 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-4108.

Yeast acquired tyrosine and recovered labeled carbon in tyrosol. The graph distinguishes uptake capacity, compartment assignments and substrate-specific turnover. The three Pdc candidates and five individual NADH reductase assignments remain open.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-4108.

Tat1 loss eliminated detectable tyrosine uptake in MH338-2a. Extra Tat2, Bap2, Bap3 or Agp1 raised uptake in M4238. The vacuolar uptake and release evidence distinguishes the two directions. The substrate comparisons support Aro8, Aro9 and Aro10. The uptake curves, matched vector controls and localization reporters have distinct scopes. Tat2 distribution changed with external tryptophan. The structure of Aro8 resolves an adduct in chain D and gives no uniform PLP count. The vacuolar equations and the biosynthetic aminotransferase bounds require separate interpretation.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: gomodel:YeastPathways_PWY3O-4108.

Retain the resolved aminotransferase finding. Keep both isozyme findings open. Neither the uptake comparisons, cofactor counts nor bulk labeling isolates an individual alternative decarboxylase or reductase in its native compartment.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-4108.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### aminotransferase: Verify exact aromatic aminotransferase substrate pairs

major / resolved / confirmed; issue key: tyrosine-20261212-aminotransferase.

The resolved substrate pairs are tyrosine with 2-oxoglutarate for Aro8 and with pyruvate for Aro9. The assignments combine the enzyme and genetic comparisons. Carrier uptake, reporter localization and Aro8 cofactor binding address separate questions.

Disposition: Keep the pair-specific finding resolved. The model permits tyrosine synthesis only at the three transaminase steps examined. The additional Aro8 abstract supports tyrosine use. The inducible fraction data distinguish pyruvate from the generic 2-oxoglutarate assignment. The link from a specific transported pool to either enzyme remains a prediction.

### pdc-decarboxylase: Individual Pdc substrate assignments remain unresolved for 4-hydroxyphenylpyruvate

major / open / confirmed; issue key: tyrosine-20261212-pdc-decarboxylase.

Recombinant Aro10 used 4-hydroxyphenylpyruvate. Strain 5 preparations released carbon dioxide. The complemented culture produced tyrosol, but its separate extract assays used other substrates. The reconstruction includes an oxygen-dependent homogentisate reaction that cannot supply this aldehyde.

Disposition: Keep Pdc1, Pdc5 and Pdc6 open. Neither the variant structures nor the reporter locations assign conversion of 4-hydroxyphenylpyruvate to an individual Pdc protein. The coefficients count modeled magnesium and thiamine diphosphate sites per chain.

### aldehyde-reductase: NADH-linked aldehyde reduction is demonstrated at preparation level and the contributions of the five ADH isozymes remain open

major / open / confirmed; issue key: tyrosine-20261212-aldehyde-reductase.

The extract and crystalline preparation oxidized NADH with 4-hydroxyphenylacetaldehyde. Neither identifies the active isozyme. The mixed phenol readout can include aldehyde. Tyrosol recovered in tracer studies cannot establish the contributions of the five proteins or show mitochondrial access for Adh3 or Adh4.

Disposition: Keep all five individual reductase assignments open. The Adh1 structure has two zinc sites per chain. Purified Adh4 responded to zinc and showed no activation by iron. Neither result identifies the aldehyde substrate in these cells. The precursor and product signals did not distinguish subcellular pools.

## Recommended Actions And Acceptance Checks

### resolve-aminotransferase

Retain the resolved pair-specific Aro8 and Aro9 findings and their strain and acceptor qualifiers.

- Identify primary evidence for each exact enzyme and material pair.
- Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
- Verify direction, cofactor, construct and compartmental scope.

### resolve-pdc-decarboxylase

Identify primary para-hydroxyphenylpyruvate assays with a sequence-identified Pdc1, Pdc5 or Pdc6, and check the reaction products and exact enzyme preparation.

- Identify primary evidence for each exact enzyme and material pair.
- Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
- Verify direction, cofactor, construct and compartmental scope.

### resolve-aldehyde-reductase

Seek individually identified yeast ADH preparations measuring forward 4-hydroxyphenylacetaldehyde reduction, tyrosol output and coenzyme use. Keep any native mitochondrial contribution contingent on substrate access.

- Identify primary evidence for each exact enzyme and material pair.
- Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
- Verify direction, cofactor, construct and compartmental scope.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/l-tyrosine-degradation-iii.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 199 top-level edges and 85 references. Tat1 loss eliminated detectable tyrosine uptake in MH338-2a. Extra Tat2, Bap2, Bap3 or Agp1 raised uptake in M4238. The vacuolar uptake and release evidence distinguishes the two directions. The substrate comparisons support Aro8, Aro9 and Aro10. |
| predecessor | reviews/structured/20261219T005553Z-yeast-tyrosine-cofactor-and-zinc-response/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Retain the resolved aminotransferase finding. Keep both isozyme findings open. Neither the uptake comparisons, cofactor counts nor bulk labeling isolates an individual alternative decarboxylase or reductase in its native compartment. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4108; .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-projection-reading.json and .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. The source mappings are unchanged. The primary and auxiliary source files are distinguished by their checksums. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-cohort-1220-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | Tat1 loss eliminated detectable tyrosine uptake in MH338-2a. Extra Tat2, Bap2, Bap3 or Agp1 raised uptake in M4238. The vacuolar uptake and release evidence distinguishes the two directions. The substrate comparisons support Aro8, Aro9 and Aro10. |
| tyrosine-kradolfer | PMID:6763508 https://link.springer.com/content/pdf/10.1007/BF00415010.pdf; Original publisher PDF pp. 242–247, strain and cell-extract preparation, transaminase assays, chromatographic separation, Fig. 3A–D and Table 3 including both acceptor footnotes. Figure 3 and Table 3 pixels read. | supports | Wild-type X2180-series extracts were separated by DEAE chromatography. Constitutive peak I yielded apparent Km values for tryptophan and tyrosine of 6 and 0.3 mM with 0.75 mM 2-oxoglutarate. Induced peak II yielded 0.4 mM for tryptophan with 0.2 mM phenylpyruvate. Fig. 3D shows tyrosine turnover with pyruvate in the second peak after growth on phenylalanine. This peak had no detected 2-oxoglutarate turnover. The enzyme names were biochemical assignments before molecular cloning. |
| tyrosine-urrestarazu | PMID:9491082 https://link.springer.com/content/pdf/10.1007/s004380050643.pdf; Original publisher PDF pp. 231–234, preparation, assay readouts, Tables 1–4, genotype and growth conditions. Tables 2 and 4 pixels read. | supports | Cell-free native extracts were desalted and assayed at 30 °C. Table 2 identifies 3962c-derived aro8 mutants MG3100 and MG3101 separately from isogenic wild-type comparator Σ1278b. Tryptophan/2-oxoglutarate activity was strongly reduced in both mutants, with radioactive indolepyruvate measured. Table 4 associates tyrosine/2-oxoglutarate product formation with ARO8 and induced tryptophan/phenylpyruvate activity with ARO9 in tetrad 30151. |
| tyrosine-iraqui | PMID:9491083 https://link.springer.com/content/pdf/10.1007/s004380050644.pdf; Original publisher PDF pp. 239–243, plasmid construction, cloning/sequence, complementation and Table 2. Table 2 pixels read. | supports | S288C YCp50 genomic-library transformants T451 and T458 complemented 26704c (aro8-2 aro9-1 ura3). After growth on urea plus tryptophan, Trp/phenylpyruvate activity was 158, 1, 11 and 166 nmol/min/mg in Σ1278b, 26704c, T451 and T458, respectively. The genomic-library donor is distinct from the Σ1278b fragments used for the independent sequencing work. There is no tyrosine/pyruvate measurement in the T458 assay. |
| strain5-ketoacid | PMID:13546168; Printed pp. 210 and 215–216, strain, aromatic ketoacid, Figure 5 and caption. | supports | The strain 5 extract released CO₂ on addition of 4-hydroxyphenylpyruvate. This experiment did not identify the PDC isozyme. |
| strain5-aldehyde | PMID:13546168; Printed pp. 214–215, coupled tyrosine balance and isolation of the aromatic aldehyde derivative. | supports | The extract formed glutamate, carbon dioxide and aldehyde from tyrosine with 2-oxoglutarate. A separate isolation produced a crystalline 2,4-dinitrophenylhydrazone of the aromatic aldehyde. |
| strain5-nadh | PMID:13546168; Printed pp. 215–217, aldehyde reduction, Table 6, Figure 6 and caption. | supports | The aldehyde lowered reduced DPN absorbance in extract. Washed cells had residual aldehyde in the ether-extractable phenol measurement. The paper reports a reverse reaction with oxidized DPN in extract. |
| purified-carboxylase | PMID:13856344; Printed p. 571, Table 4, rows 7 and 8, and footnote. | supports | The purified preparation gave zero measured CO₂ in the lower-protein, shorter assay. It yielded 4.8 µmol CO₂ in the higher-protein, longer assay. No aldehyde recovery was reported for these rows. |
| crystalline-adh | PMID:13856344; Printed pp. 568–569, 572 and 575, Figure 3 filled triangles, accompanying text and reverse test. | supports | Commercial crystalline yeast alcohol dehydrogenase showed aldehyde-dependent NADH oxidation. The reverse tyrosol test was negative under the reported conditions. The source did not identify a specific yeast ADH gene. |
| ime677-tyrosol | PMID:34584841; Article XML p0145 and p0210; Table 1, Figure 6A.II and Table 6, pOH2PE yield. | supports | IME677 accumulated 0.15 mM extracellular tyrosol. It expressed ScPDC1 in a CEN.PK-derived strain lacking all four chromosomal decarboxylase genes tested. Neither of the two bacterial replacements yielded detectable tyrosol in the reported bioreactor comparison. |
| ime667-extract | PMID:34584841; Table 1, IME667 and IME677; Methods p0155 and Figure 4. | supports | The distinct extract comparison tested IME667 with pyruvate and phenylpyruvate. Exact 4-hydroxyphenylpyruvate turnover by purified ScPdc1 was outside that assay. |
| pdc5-thdp-extracts | PMID:2185016; Printed pp. 617–620, Table 1b, Fig. 5 and p. 620 Discussion, “Pyruvate decarboxylase structure”. The discussion reports the ThDP comparison as data not shown. | supports | The authors compared the Pdc1 and Pdc5 activities in reciprocal-deletion yeast extracts and reported no detectable difference in apparent affinity for thiamin diphosphate. They did not give numerical ThDP values or determine bound cofactor stoichiometry. |
| aro80-identity | UniProtKB:Q04052; Version 176, results[0], genes, organism, sequence, GeneID and SGD links and comments[0–1]. | supports | Reviewed Q04052 maps to YDR421W in S288C. Its nuclear annotation agrees with microscopy of a separate fusion. |
| aro9-gene | Entrez:856539; Gene-track_geneid and Gene-ref locus, locus tag and SGD database entry. | supports | The transcriptional target ARO9 maps to YHR137W and SGD S000001179. |
| aro10-gene | Entrez:851987; Gene-track_geneid and Gene-ref locus, locus tag and SGD database entry. | supports | The transcriptional target ARO10 maps to YDR380W and SGD S000002788. |
| aro9-reaction | UniProtKB:P38840; Version 182, genes[0], GeneID in cross-reference 16 (zero-based) and comments[1].reaction. | supports | The S288C protein maps to ARO9. Its generic RHEA:17533 assignment does not establish 2-oxoglutarate use in the native inducible fraction. |
| aro10-reaction | UniProtKB:Q06408; Version 195, genes[0], GeneID in cross-reference 15 (zero-based) and comments[6].reaction. | supports | The reference protein maps to ARO10. The RHEA:18697 assignment specifies an aldehyde and carbon dioxide as the products. The recombinant assay provides the substrate test. |
| recombinant-aro10 | PMID:21501384; Purification and activity assay methods and Table 1, 4-hydroxyphenylpyruvate row. | supports | Recombinant ScPPDC-His turned over the aromatic keto acid in the coupled assay. The tagged Aro10 result gives no individual Pdc substrate assignment. The coupling enzyme cannot identify the native reductase. |
| aro80-loss-and-rescue | PMID:10207060; PMC84129, Table 5 and Figs. 5 and 6. Compare 23346c, 30701a, 30312d and the complemented extract. | supports | The ARO9 reporter and both transcript responses depended on ARO80 in the tryptophan comparison. Complementation restored much of the extract activity with tryptophan and phenylpyruvate. Growth on tyrosine as nitrogen source and alcohol formation are separate phenotypes. |
| aro80-tags | PMID:23651256; Lee and Hahn, Figs. 1C–E, 6A–B and 7A–B, Table 1 and methods, pp. 1122, 1128–1129 and 1132. | supports | EGFP–Aro80 remained nuclear. HA chromatin immunoprecipitation covered both promoters. TAP RNA measurements covered both genes, with promoter occupancy tested at ARO9 and a control. Tryptophan induction occurred under different nitrogen conditions. |
| aromatic-regulation | PMID:16618799; PMC1472474, Table 1, Figs. 4A–B and 5C–G, Methods and Results on nitrogen and density. | supports | High ammonium reduced the tyrosol signal. In low ammonium the aro80 mutant retained a weaker signal than wild type. Tryptophol induced both ARO9 and ARO10 in an ARO80-dependent response. The promoter replacement and panel F concern ARO9. |
| carbon-to-alcohol | PMID:16618799; PMC1472474, Figs. 3C and 5A. Strain, thin-layer chromatography and HPLC methods. | supports | The labeled tyrosine experiment identified extracellular tyrosol by comparison with a standard. The double mutant received supplemental tyrosine and phenylalanine. The proline time course used a separate HPLC readout. |
| red-fruit-carbon | PMID:34891088; Gallardo-Fernández et al., sections 2.1–2.5, Tables 1B and 2B, Figs. 1B, 2B and 4B. | supports | The authors reported labeled tyrosol in Red Fruit yeast after adding ring-labeled tyrosine. The printed mass difference is 0.99515. The 4-HPAA standard is the acid, so it cannot establish the aldehyde step. |
| adh1-identity | Entrez:854068; S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag and Gene-ref_db. Compare the reviewed protein record. | supports | ADH1 at YOL086C is the coding gene linked to SGD S000005446. The reviewed P00330 sequence entry identifies the same gene and protein. The experimental strain backgrounds differ. |
| adh3-identity | Entrez:855107; S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag and Gene-ref_db. Compare the reviewed protein record. | supports | ADH3 at YMR083W is the coding gene linked to SGD S000004688. The reviewed P07246 sequence entry identifies the same gene and protein. The experimental strain backgrounds differ. |
| adh4-identity | Entrez:852636; S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag and Gene-ref_db. Compare the reviewed protein record. | supports | ADH4 at YGL256W is the coding gene linked to SGD S000003225. The reviewed P10127 sequence entry identifies the same gene and protein. The experimental strain backgrounds differ. |
| zap1-identity | UniProtKB:P47043; Entry version 197, results[0], organism, genes[0] and uniProtKBCrossReferences at indices 17 and 20. | supports | Zap1 is the S288C protein at YJL056C, GeneID 853390 and SGD S000003592. The reference identity is independent of the constructs used in the laboratory measurements. |
| pdc1-d28a-sites | DOI:10.2210/pdb2vk1/pdb; 2VK1, _entity_poly, _entity_src_gen, _struct_ref_seq, _atom_site and _struct_conn. | supports | Each D28A Pdc1 chain has a magnesium ion beside thiamine diphosphate. Four further substitutions distinguish the polymer from S288C P06169. |
| pdc1-e477q-sites | DOI:10.2210/pdb2vk8/pdb; 2VK8, _entity_poly, _entity_src_gen, _struct_ref_seq, _atom_site and _struct_conn. | supports | The E477Q model also places magnesium next to thiamine diphosphate in all four chains. Three further differences from P06169 are present. |
| pdc1-preparations | PMID:19246454; Overall Structures, Table 1, variant provenance and coordinate deposit statement. | supports | The two recombinant variants support the cofactor contacts. The authors discuss possible thiazolium ring damage in the E477Q crystal. These structures cannot establish the wild-type response to tyrosine breakdown products. |
| pdc-template | PMID:10651824; pp. 862–863, purification and structure refinement. | supports | For the WS34/70 preparation the authors adjusted a Pdc1 template to the density without the sequence of the source gene. |
| pdc-sample | DOI:10.2210/pdb1qpb/pdb; 1QPB, _entity_src_nat, _struct_ref, _struct_ref_seq_dif and _pdbx_nonpoly_scheme. | supports | The two chains of the brewer’s yeast enzyme are from S. pastorianus. Alignment to P06169 cannot establish the preparation as S288C Pdc1. |
| adh1-zinc-sites | DOI:10.2210/pdb4w6z/pdb; 4W6Z, _entity_src_gen, _struct_ref_seq, _atom_site and _struct_conn, chains A–D. | supports | The YEP13 yeast construct matches residues 2–348 of P00330. Zinc 401 has a trifluoroethanol contact in two chains and a Glu67 contact in the other two. Zinc 402 has four cysteine ligands in each chain. These contacts do not establish aldehyde specificity. |
| adh4-annotation | UniProtKB:P10127; Version 194, comments[3].cofactors[0–1] and note.texts[0]. | supports | Both metal annotations cite the same article. The note limits the iron proposal to a possible alternative under zinc limitation. |
| adh4-metal-comparison | PMID:3282541; Europe PMC MED record, resultList.result[0].abstractText, sentences 1–3 and final sentence. | supports | Zinc activated the purified, overexpressed yeast Adh4 preparation. Ferrous ions did not activate it. The abstract leaves metal occupancy in zinc-limited cells unresolved. |
| adh-zinc-response | PMID:17139254; pp. 5727–5733, Figs. 1–7, strain comparisons and Discussion. | supports | In zinc-limited cells Zap1 supports repression of ADH1 and ADH3 and induction of ADH4. ADH1 promoter changes and the tagged Zap1 chromatin comparison support the ZRR1 mechanism. Disrupting ZAP1 relieved repression of ADH3 RNA while Adh3-HA remained low. The paper proposes iron binding by Adh4 as one possible explanation for induction. |
| tyr-aro8-construct | DOI:10.2210/pdb4je5/pdb; 4JE5 PDBx/mmCIF, _atom_site model 1. See also _entity_poly, _struct_ref_seq, _struct_ref_seq_dif and _entity_src_gen. | supports | The four deposited polymer sequences have a GHM extension preceding an exact match to residues 1–500 of P53090. The deposit specifies taxon 559292. The publication identifies the DNA as yeast genomic DNA without naming a donor strain. |
| tyr-aro8-state | DOI:10.2210/pdb4je5/pdb; 4JE5 PDBx/mmCIF, _atom_site model 1. Author identifiers A PLP601, B and C PMP1000, D LLP305, and C Tyr105. | supports | Chain D models the Lys305 adduct LLP. Its OP1 is 2.57 Å from Tyr105 OH of chain C. Chains B and C model pyridoxamine phosphate. Chain A models PLP, with the chemical form left uncertain in the paper. |
| tyr-aro8-density | PMID:23893908; Cofactor binding, Fig. 2A–B, and Cloning, overexpression and purification. | supports | The authors see the linkage to Lys305 clearly only in subunit D. They favor PMP in B and C, and leave the chemical form in A unresolved. Crystal packing could account for the asymmetry. The structural preparation had its N-terminal histidine tag removed. |
| tyr-pdc1-d28a | DOI:10.2210/pdb2vk1/pdb; 2VK1 PDBx/mmCIF, _atom_site model 1. MG 601 in author chains A–D, label_asym_id F, J, N and R. / 2VK1 PDBx/mmCIF, _atom_site model 1. TPP 600 in author chains A–D, label_asym_id E, I, M and Q. | supports | The D28A model contains one MG per Pdc1 chain. Each of the four metal atoms has modeled occupancy 1.00. Each chain has one 26-atom TPP model. All 104 TPP atom records have occupancy 1.00. |
| tyr-pdc1-e477q | DOI:10.2210/pdb2vk8/pdb; 2VK8 PDBx/mmCIF, _atom_site model 1. MG 1565 in author chains A–D, label_asym_id F, I, L and O. / 2VK8 PDBx/mmCIF, _atom_site model 1. TPP 1564, label_asym_id E, H, K and N. C2 atom IDs 17303, 17336, 17369 and 17402. | supports | The E477Q model contains one MG per Pdc1 chain. Each of the four metal atoms has modeled occupancy 1.00. One 26-atom TPP is modeled per chain. Occupancy of C2 is 0.06, 0.05, 0.03 and 0.09 in chains A–D, respectively. The other TPP atoms have occupancy 1.00. This local difference cannot be read as loss of the entire cofactor. |
| tyr-adh1-metal | DOI:10.2210/pdb4w6z/pdb; 4W6Z PDBx/mmCIF, _atom_site model 1. ZN 401 and ZN 402 in author chains A–D, label_asym_id E/F, I/J, L/M and P/Q. | supports | There are eight zinc atoms at modeled occupancy 1.00 across four Adh1 chains. The coefficient counts two sites per chain. |
| tyr-adh4-metals | UniProtKB:P10127; #/comments/3/cofactors/0/cofactorCrossReference, #/comments/3/cofactors/0/evidences/0, #/comments/3/note/texts/0 / #/comments/3/cofactors/1/cofactorCrossReference, #/comments/3/cofactors/1/evidences/0, #/comments/3/note/texts/0 | supports | The Zn²⁺ item names CHEBI:29105 and cites the purified Adh4 study, PMID 3282541. The note distinguishes zinc from a possible iron alternative. The Fe²⁺ item points to CHEBI:29033 and cites PMID 3282541 with ECO:0000269. The note proposes iron binding under zinc limitation. The evidence code alone does not establish that binding occurred. |
| tyr-adh4-location | UniProtKB:P10127; /comments/7/subcellularLocations | supports | P10127 has location annotation SL-0173. |
| tyr-adh3-location | PMID:24150937; Sheet1, A518 and B518, then F, K, P, U, V and AA on row 518. Headers in row 1. | supports | YMR083W corresponds to ADH3. The calls for control, DTT, peroxide, starvation, Pup2-DAmP and MA3 are mitochondria, mitochondria, mitochondria, mitochondria, mitochondria and mitochondria, respectively. |
| tyr-pdc6-reporter | PMID:24150937; Sheet1, A1041 and B1041, then F, K, P, U, V and AA on row 1041. Headers in row 1. | supports | YGR087C corresponds to PDC6. The calls for control, DTT, peroxide, starvation, Pup2-DAmP and MA3 are nucleus, nucleus, nucleus, nucleus, nucleus and nucleus, respectively. |
| tyr-pdc1-reporter | PMID:24150937; Sheet1, A207 and B207, then F, K, P, U, V and AA on row 207. Headers in row 1. | supports | YLR044C corresponds to PDC1. The calls for control, DTT, peroxide, starvation, Pup2-DAmP and MA3 are cytosol, cytosol, nucleus, cytosol, cytosol and cytosol, respectively. |
| tyr-aro10-reporter | PMID:24150937; Sheet1, A614 and B614, then F, K, P, U, V and AA on row 614. Headers in row 1. | supports | YDR380W corresponds to ARO10. The calls for control, DTT, peroxide, starvation, Pup2-DAmP and MA3 are cytosol, cytosol, cytosol, cytosol, cytosol and cytosol, respectively. |
| tyr-aro8-reporter | PMID:24150937; Sheet1, A403 and B403, then F, K, P, U, V and AA on row 403. Headers in row 1. | supports | YGL202W corresponds to ARO8. The calls for control, DTT, peroxide, starvation, Pup2-DAmP and MA3 are cytosol, cytosol, cytosol, nucleus, cytosol and cytosol, respectively. |
| tyr-aro9-reporter | PMID:24150937; Sheet1, A637 and B637, then F, K, P, U, V and AA on row 637. Headers in row 1. | supports | YHR137W corresponds to ARO9. The calls for control, DTT, peroxide, starvation, Pup2-DAmP and MA3 are cytosol, cytosol, cytosol, cytosol, cytosol and cytosol, respectively. |
| tyr-atlas-construct | DOI:10.1093/nar/gkt933; Advance access p. 1, Introduction, GFP library paragraph. | supports | The atlas used the yeast GFP collection with proteins tagged at their C termini and expressed under their natural promoters. |
| tyr-atlas-score | DOI:10.1083/jcb.201301120; pp. 839 and 847–848, GFP library, Image analysis and Detection of autofluorescence. | supports | GFP was integrated at the chromosomal locus. Locations were assigned manually. The detection threshold was the untagged mean plus 2.58 standard deviations for the condition, with exceptions for recognizable signals other than cytosol or ambiguous calls. |
| tyr-aro9-pair | PMID:6763508; Kradolfer et al. 1982, pp. 243, 245–247. Materials and methods, Enzyme assays; Results, Characterization of a constitutive and an inducible aromatic amino transferase activity; Fig. 3 and Table 3 (including footnotes). | supports | Fig. 3D resolves an inducible second activity peak for tyrosine/pyruvate after growth on phenylalanine. The assay supplied 1 mM L-tyrosine, 10 mM pyruvate and 0.1 mM PLP at pH 8.0 and 30 °C. The Results report no detectable 2-oxoglutarate activity in peak II. |
| tyr-aro8-pair | PMID:9491082; Urrestarazu et al. 1998, pp. 231–234. Materials and methods, Enzyme assays; Tables 1–4, with donor, acceptor, growth medium and genotype columns. | supports | Table 4, experiment 5 reports Tyr/2-oxoglutarate activities of 17, 2, 2 and 17 nmol/min/mg in 30151a (ARO8 aro9), b (aro8 aro9), c (aro8 ARO9) and d (ARO8 ARO9). The assay converted product 4-hydroxyphenylpyruvate to 4-hydroxybenzaldehyde for measurement at 331 nm. |
| tyr-model-transamination | BiGG:iMM904; #/reactions/1502, #/genes/552, #/genes/553, #/genes/143, #/metabolites/33, #/metabolites/624, #/metabolites/1178, #/metabolites/232 | supports | TYRTAi consumes 4-hydroxyphenylpyruvate and glutamate and produces tyrosine and 2-oxoglutarate. Its nonnegative bounds allow synthesis only. The ARO8, ARO9 and AAT2 rule therefore cannot establish tyrosine breakdown or a catabolic amino acceptor. |
| tyr-model-keto-acid | BiGG:iMM904; #/metabolites/33, #/reactions/71, #/reactions/81, #/reactions/91, #/reactions/1233, #/reactions/1246, #/reactions/1502 | supports | The six reactions containing 34hpp_c include two transfers, two prephenate reactions, TYRTAi and 34HPPOR. The last produces homogentisate and CO₂ with oxygen. None gives the aldehyde. The model therefore cannot support a Pdc assignment for this conversion. |
| tyr-model-substrate | BiGG:iMM904; #/metabolites/1178, #/metabolites/1179, #/metabolites/1181, #/compartments/c, #/compartments/e, #/compartments/v | supports | Cytosolic, extracellular and vacuolar tyr__L are separate pools. Each corresponds to L-tyrosine, formula C9H11NO3, charge zero, with CHEBI:58315 among the cross-references. |
| tyr-model-proton | BiGG:iMM904; #/metabolites/657, #/metabolites/660, #/metabolites/674 | supports | h_c, h_e and h_v each have formula H, charge +1 and a CHEBI:15378 cross-reference. The three compartment codes distinguish cytosol, extracellular space and vacuole. |
| tyr-decarboxylase | PMID:13546168; Printed pp. 215–216, intermediate tests and Figure 5, filled symbols. | supports | Strain 5 cell-free extract released CO₂ after addition of 4-hydroxyphenylpyruvate. The authors attributed most of the ether-extractable phenol to the aromatic aldehyde. |
| tyr-aro10-activity | PMID:21501384; Printed p1845 Table1, Tyr row; pp1844 and1850 construct/assay methods | supports | Table1 records turnover of 4-hydroxyphenylpyruvate (Km 0.09 mM, kcat 11 s^-1) by purified ScPPDC-His. |
| tyr-pdc-comparison | PMID:34584841; Table 1, IME667 and IME677; Methods p0155, Figure 4 and Figure 6 captions. / Table 1, IME677; analytical methods p0145; results p0210, Figure 6A.II and Table 6, pOH2PE yield row. | supports | The separate cell-extract assays included IME667 expressing ScPDC1. The substrates were pyruvate and phenylpyruvate. The tyrosol result came from whole cells of IME677, in the CEN.PK-derived IMX2668 background. The ScPDC1-complemented IME677 culture produced 0.15 mM extracellular p-hydroxyphenylethanol. The overall yield was 1.29 ± 0.04 mmol/mol glucose. The two bacterial replacement strains had no detectable tyrosol in the reported bioreactor comparison. |
| tyr-tracer | PMID:16618799; Chen and Fink, Table 1, Fig. 3C, TyrOH lanes, and methods on strains and thin-layer chromatography. / Chen and Fink, Fig. 5A, triangles, caption and Results on cell density. | supports | After separate exposure to L-[U-¹⁴C]tyrosine, wild-type Σ1278b-derived cells yielded a radioactive spot matching the tyrosol standard in conditioned medium. The aro8 aro9 sample gave a much weaker signal. The mutant received extra tyrosine and phenylalanine. Unlabeled tyrosine could dilute the tracer. In a separate HPLC time course with proline as the sole nitrogen source, extracellular tyrosol accumulated as the yeast culture grew and reached its highest level in stationary phase. |
| tyr-aldehyde-assay | PMID:13546168; Printed pp. 215–217, aldehyde reduction Results, Figure 6 with caption and reverse-reaction observation on p. 216. | supports | Addition of aromatic aldehyde oxidized reduced DPN (NADH) in the strain 5 extract. Figure 6 followed absorbance at 340 nm. The extract also oxidized tyrosol with oxidized DPN in a separate reverse test. |
| tyr-tat1-gene | Entrez:852361; Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version. | supports | NCBI Gene assigns TAT1 (YBR069C, SGD S000000273) to S. cerevisiae S288C, taxon 559292. It lists transcript NM_001178417.1 and protein NP_009625.1. Its Swiss-Prot cross-reference is P38085. |
| tyr-tat1-protein | UniProtKB:P38085; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/24, #/uniProtKBCrossReferences/6 | supports | The S288C TAT1 entry links YBR069C to GeneID 852361, SGD S000000273 and RefSeq NP_009625.1 on NM_001178417.1. The reviewed protein has 619 residues. |
| tyr-tat2-gene | Entrez:854139; Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version. | supports | NCBI Gene assigns TAT2 (YOL020W, SGD S000005380) to S. cerevisiae S288C, taxon 559292. It lists transcript NM_001183274.1 and protein NP_014622.1. Its Swiss-Prot cross-reference is P38967. |
| tyr-tat2-protein | UniProtKB:P38967; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/24, #/uniProtKBCrossReferences/27, #/uniProtKBCrossReferences/8 | supports | The S288C TAT2 entry links YOL020W to GeneID 854139, SGD S000005380 and RefSeq NP_014622.1 on NM_001183274.1. The reviewed protein has 592 residues. |
| tyr-tat1-membrane | UniProtKB:P38085; #/comments/1/subcellularLocations/0, #/uniProtKBCrossReferences/39 / #/comments/0/texts/0, #/uniProtKBCrossReferences/41, #/uniProtKBCrossReferences/46 | supports | The location comment identifies a multipass membrane protein. The specific plasma membrane assignment for Tat1 comes from the SGD cross-reference to GO:0005886 with direct assay evidence. The reviewed entry assigns high affinity for tyrosine and low affinity for tryptophan. SGD lists genetic interaction evidence for low-affinity tryptophan transport and mutant phenotype evidence for tyrosine transport. |
| tyr-tat2-membrane | UniProtKB:P38967; #/comments/1/subcellularLocations/0, #/uniProtKBCrossReferences/42 / #/comments/0/texts/0, #/uniProtKBCrossReferences/45, #/uniProtKBCrossReferences/47 | supports | The location comment identifies a multipass membrane protein. The specific plasma membrane assignment for Tat2 comes from the SGD cross-reference to GO:0005886 with direct assay evidence. The reviewed entry assigns high-affinity tryptophan transport and also names tyrosine. The direct assay annotation covers aromatic amino acids as a class. The high-affinity tryptophan activity term uses mutant phenotype evidence. |
| tyr-tat1-reporter | PMID:24150937; Sheet1, A644 and B644, then F, K, P, U, V and AA on row 644. Headers in row 1. | supports | YBR069C corresponds to TAT1. The calls for control, DTT, peroxide, starvation, Pup2-DAmP and MA3 are cell periphery, cell periphery, cell periphery, cytosol, cell periphery and cell periphery, respectively. |
| tyr-tat2-reporter | PMID:24150937; Sheet1, A1062 and B1062, then F, K, P, U, V and AA on row 1062. Headers in row 1. | supports | YOL020W corresponds to TAT2. The calls for control, DTT, peroxide, starvation, Pup2-DAmP and MA3 are cell periphery, cell periphery, punctate, cell periphery, cell periphery and cell periphery, respectively. |
| tyr-tat-construct | PMID:14560004; PMC207609, sec6, Plasmid construction, and Table 2 (t2), p3HA-TAT1c and p3HA-TAT2c. | supports | The methods describe N-terminal triple-HA fusions expressed from their respective promoters in YCplac33. Table 2 lists the TAT2 promoter for p3HA-TAT1c and the TAT1 promoter for p3HA-TAT2c. The discrepancy prevents a firm promoter assignment. |
| tyr-tat-markers | PMID:14560004; PMC207609, sec22, Subcellular localization, and Fig. 6A legend. | supports | The authors compared 11 sucrose gradient fractions from wild-type cells bearing either tagged construct. They identify Pma1 as a plasma membrane marker, Pep12 as endosomal, Vps10 as Golgi and ALP as vacuolar. |
| tyr-tat-location | PMID:14560004; PMC207609, sec22, paragraph interpreting Fig. 6A. | supports | The authors place most tagged Tat1 at the plasma membrane and most tagged Tat2 on internal membranes, with a smaller Tat2 pool at the plasma membrane. |
| tyr-tat1-blot | DOI:10.1128/mcb.23.21.7566-7584.2003; PMC207609, f6, panel A, Tat1 and Pma1 rows. Panel B, wild-type P13 and P100. | supports | The strong Tat1 bands are at the dense end of the gradient near Pma1. The wild-type Tat1 and Pma1 bands in panel B are both stronger in P13 than in P100. |
| tyr-tat2-blot | DOI:10.1128/mcb.23.21.7566-7584.2003; PMC207609, f6, panel A, Tat2, Pep12, Vps10, ALP and Pma1 rows. Panel B, wild-type pair. | supports | The Tat2 signal spans several lighter fractions with Pep12 and partly overlaps Vps10 and ALP. It is weak at the dense Pma1 end. Both wild-type fractions show Tat2 in panel B. |
| tyr-tat2-fusion | PMID:12810702; PMC2172991, tbl1, KUY121 row, sec3, paragraph 2 and Fig. 2 caption. | supports | KUY121 is a tat2 deletion derivative of YPH500. C-terminal triple-HA and GFP fusions expressed from the TAT2 promoter on a single-copy plasmid each supported growth at low tryptophan. The localization comparison in Fig. 3 used the HA fusion. |
| tyr-tat2-periphery | PMID:12810702; PMC2172991, sec3, concluding paragraphs and Fig. 3D caption. | supports | The KUY121 transformant showed peripheral staining after two hours at low tryptophan following a shift from high tryptophan. The authors interpret this pattern as plasma membrane targeting. |
| tyr-tat2-endosome | PMID:12810702; PMC2172991, sec3, paragraph 3 and Fig. 3B caption. | supports | At high external tryptophan, tagged Tat2 colocalized with the late endosome marker Pep12 in puncta near vacuoles. The authors identify this site as the prevacuolar compartment. They did not see plasma membrane staining in this condition. |
| tyr-tat-disruptions | PMID:7523855; PMC359189, p. 6598, Table 1, and p. 6603, Fig. 6 legend. | supports | MH338-2a is the TAT1 TAT2 reference. The comparison includes AS1-3c with tat1::URA3, AS2-1c with tat2::URA3 and AS11-1a with both disruptions. These are whole-cell comparisons in the MH338-2a background. |
| tyr-tat-uptake | PMID:7523855; PMC359189, p. 6598, Amino acid import studies, and p. 6603, Fig. 6. | supports | Uptake was measured in log-phase cells grown in YPD. Tritiated L-tryptophan, L-tyrosine and L-histidine were assayed separately. The plots show representative time courses normalized to optical density. They do not measure proton movement. |
| tyr-tat-substrate | PMID:7523855; PMC359189, pp. 6602–6603, Results on tyrosine uptake and Fig. 6, middle and right panels. | supports | The tyrosine curve for AS2-1c resembles the reference. Uptake fell to baseline in AS1-3c and AS11-1a. The legend notes overlapping circles. Histidine uptake persisted. The authors assign tyrosine uptake in this comparison to Tat1. |
| tyr-tat-gene-list | PMID:10654085; pp. 318 and 320, Strains and media, plasmid provenance, Table 1 (cluster I) and TAT1 sequence comparison. PDF pages 2 and 4. | supports | The study maps TAT1 to YBR069C, TAT2 to YOL020W, BAP2 to YBR068C, BAP3 to YDR046C and AGP1 to YCL025C. The donor M4054 is described as isogenic to S288C and is the parent of M4238. The TAT1 sequence agreed with the 1994 report. Page 318 prints the same plasmid numbers for TAT1 and TAT2, so those numbers cannot distinguish the two constructs. |
| tyr-tat-ratios | PMID:10654085; p. 321, Table 2, TAT1 and TAT2 rows, Trp and Tyr. Compare Results on p. 320 and the discussion across pp. 324–325. PDF pages 4, 5, 8 and 9. | supports | The TAT2 ratios of 14 for tryptophan and 15 for tyrosine are both bold, indicating significant increases. The TAT1 row shows BO for tryptophan and an unmarked 1.3 for tyrosine. The authors discuss sensitivity as a possible explanation for the tyrosine result. |
| tyr-expression-assay | PMID:10654085; pp. 318–321, strain description, Amino-acid uptake, Results and Table 2, host description and notes a–c. PDF pages 2–5. | supports | The aromatic uptake comparisons used separate multicopy constructs with a constitutive TPI1 promoter in M4238 (ssy1 gap1). The control was the same host with empty vector. Proline supplied nitrogen. The authors measured accumulation of labeled amino acids in whole cells. This assay does not measure proton flux. |
| tyr-expression-control | PMID:10654085; p. 321, Table 2, Trp and Tyr columns, absolute and relative reference rows, bold type and notes b and c. PDF page 5. | supports | The reference rates were 0.48 for tryptophan and 0.92 for tyrosine in nmol per minute per mg dry weight. Each relevant test entry averages two measurements from independent clones. The authors report up to 50% variation below one in the absolute units. BO denotes a value below one and cannot establish zero uptake. |
| tyr-permease-ratios | PMID:10654085; p. 321, Table 2, BAP2, BAP3 and AGP1 rows, Trp and Tyr columns. Compare p. 317, abstract, and pp. 324–325, Aromatic amino acids. PDF pages 1, 5, 8 and 9. | supports | Significant uptake ratios for tryptophan and tyrosine were 7.2 and 18 for BAP2 and 13 and 23 for BAP3. AGP1 gave 2.1 for tyrosine but BO for tryptophan. One sentence in the discussion groups Agp1 with carriers of all three aromatic substrates. The table and abstract do not establish increased tryptophan uptake by Agp1. The authors distinguish capacity from use in a competing mixture. |
| tyr-permease-abstract | DOI:10.1007/s002940050506; #/resultList/result/0/abstractText | supports | The abstract identifies Bap2, Bap3 and Tat2 as carriers for both tyrosine and tryptophan. The list for Agp1 includes tyrosine. The authors studied overexpression of 15 different permease genes. |
| tyr-surface-equation | BiGG:TYRt2r; #/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction | supports | TYRt2r balances one extracellular L-tyrosine and one extracellular proton against one of each in the cytosol. Its model list includes iMM904 for S288C. |
| tyr-surface-alias | BiGG:TYRt2r; #/bigg_id, #/old_identifiers, #/metabolites | supports | TYRt6 is an old identifier of TYRt2r. The latter has extracellular and cytosolic pools. The current TYRt6 identifier denotes a different reaction at the vacuole. |
| tyr-model-surface | BiGG:iMM904; #/reactions/1515, #/genes/29, #/genes/366, #/genes/364, #/genes/24, #/genes/369, #/genes/28 | supports | TYRt2r permits uptake of one L-tyrosine and one proton from outside the cell into cytosol, or the reverse. The alternatives are TAT1, GAP1, AGP1, BAP2, TAT2 and BAP3. The rule repeats YCL025C (AGP1). This repetition does not indicate a second copy in a complex. |
| tyr-bap2-gene | Entrez:852360; Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version. | supports | NCBI Gene assigns BAP2 (YBR068C, SGD S000000272) to S. cerevisiae S288C, taxon 559292. It lists transcript NM_001178416.4 and protein NP_009624.4. Its Swiss-Prot cross-reference is P38084. |
| tyr-bap2-protein | UniProtKB:P38084; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/18, #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/3 | supports | The S288C BAP2 entry links YBR068C to GeneID 852360, SGD S000000272 and RefSeq NP_009624.4 on NM_001178416.4. The reviewed protein has 609 residues. |
| tyr-bap2-activity | UniProtKB:P38084; #/comments/2/subcellularLocations/0, #/uniProtKBCrossReferences/35 / #/comments/0/texts/0, #/uniProtKBCrossReferences/36 | supports | UniProtKB places Bap2 in the cell membrane with a multipass topology. The plasma membrane term GO:0005886 carries SGD direct assay evidence. The Bap2 function comment includes tyrosine and tryptophan in addition to the branched-chain substrates. The transmembrane activity term is less specific. |
| tyr-bap2-reporter | PMID:24150937; Sheet1, row 5144, columns A, B, F, K, P, U, V and AA. Compare header row 1. | supports | YBR068C identifies BAP2. The control, DTT, peroxide, starvation, Pup2-DAmP and MA3 calls are below threshold, cytosol, cytosol, cytosol, below threshold and below threshold, respectively. |
| tyr-bap3-gene | Entrez:851616; Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version. | supports | NCBI Gene assigns BAP3 (YDR046C, SGD S000002453) to S. cerevisiae S288C, taxon 559292. It lists transcript NM_001180354.3 and protein NP_010331.3. Its Swiss-Prot cross-reference is P41815. |
| tyr-bap3-protein | UniProtKB:P41815; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/18, #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/4 | supports | The S288C BAP3 entry links YDR046C to GeneID 851616, SGD S000002453 and RefSeq NP_010331.3 on NM_001180354.3. The reviewed protein has 604 residues. |
| tyr-bap3-activity | UniProtKB:P41815; #/comments/1/subcellularLocations/0, #/uniProtKBCrossReferences/33, #/uniProtKBCrossReferences/34, #/uniProtKBCrossReferences/35 / #/comments/0/texts/0, #/uniProtKBCrossReferences/36 | supports | The reviewed comment identifies a multipass membrane protein. The high-throughput annotations include endoplasmic reticulum and mitochondrion. None of these entries localizes uptake of an aromatic amino acid. The Bap3 substrate list includes both tyrosine and tryptophan. The SGD direct assay term denotes amino acid transport in general. |
| tyr-bap3-reporter | PMID:24150937; Sheet1, row 680, columns A, B, F, K, P, U, V and AA. Compare header row 1. | supports | YDR046C identifies BAP3. The control, DTT, peroxide, starvation, Pup2-DAmP and MA3 calls are vacuole membrane, vacuole membrane, punctate, vacuole, vacuole membrane and vacuole membrane, respectively. |
| tyr-aro8-screen | PMID:21982920; Europe PMC core record, resultList.result[0].abstractText, substrate screen and pH profiles. | supports | The Aro8 substrate screen includes L-tyrosine. The authors report a decrease in the tyrosine specificity constant below a pKa of 7.0 ± 0.1. The abstract discusses 2-oxoadipate separately and does not establish the acceptor used in the segregant assay. |
| tyr-model-organelles | BiGG:iMM904; #/reactions/1503, #/reactions/1504, #/genes/146, #/genes/143, #/metabolites/34, #/metabolites/37, #/metabolites/1180, #/metabolites/1182, #/compartments/m, #/compartments/x | supports | TYRTAim and TYRTAip place the biosynthetic reaction in mitochondria and peroxisomes and name AAT1 and AAT2, respectively. Neither allows the reverse direction or assigns a catabolic reaction to Aro8 or Aro9 in those compartments. |
| tyr-strain5-comparison | PMID:13546168; PMC1196540, p. 214, Table 3, concentration series for 2-oxoglutarate and adjacent text. | supports | With 1 µmol tyrosine, increasing 2-oxoglutarate from zero to 10 µmol raised the ether-extractable phenol reading from 0.05 to 0.45 µmol. The reading was 0.34 µmol at both 12.5 and 25 µmol. The coupled extract measurement cannot establish the affinity of an individual enzyme. |
| tyr-strain5-phenol | PMID:13546168; PMC1196540, pp. 210 and 212–213, estimation of ether-extractable phenols and Table 1. | supports | Washed strain 5 cells with glucose and tyrosine gave 3.8 µmol as tyrosol equivalents. Omission of tyrosine, glucose or both gave 1.1, 0.5 and 0.3 µmol, respectively. The phenol method assumes the aldehyde has the same color response as the alcohol. |
| tyr-strain5-tyramine | PMID:13546168; PMC1196540, pp. 215–216, tyramine comparison and Table 5, washed cells and extracts. | supports | With glucose, washed cells retained 9.8 of 10 µmol tyramine. The extract with tyramine and 2-oxoglutarate gave 0.91 µmol phenol equivalents versus 0.78 without tyramine and 4.16 with tyrosine. The authors found no evidence for a free tyramine intermediate in these tests. |
| tyr-strain5-aldehyde | PMID:13546168; Printed pp. 214–215, Table 4 and isolation of the 2,4-dinitrophenylhydrazone. | supports | After addition of tyrosine and 2-oxoglutarate to the cell-free preparation, the authors isolated the aromatic aldehyde as its recrystallized 2,4-dinitrophenylhydrazone. They reported a melting range of 179–180 °C and elemental analysis. |
| tyr-aldehyde-crystalline | PMID:13856344; Printed pp. 568–569, preparations; p. 572, Figure 3, filled triangles and Results; p. 575, Discussion. | supports | Commercial crystalline yeast alcohol dehydrogenase showed a fall in NADH absorbance at 340 nm after aromatic aldehyde addition. The text names 4-hydroxyphenylacetaldehyde. Tyrosol oxidation with NAD⁺ was undetectable in this crystalline preparation. Its isozyme composition was unspecified. |
| tyr-aldehyde-co2 | PMID:13856344; Printed p. 571, Table 4, experiments 7 and 8 with footnote, and Results pp. 571–572. | supports | With 10 µmol 4-hydroxyphenylpyruvate, the strain 5 carboxylase preparation yielded zero measured CO₂ at 0.694 mg protein after 30 min and 4.8 µmol CO₂ at 4 mg after 60 min. The aldehyde-recovery entries are blank. The preparation was not assigned to a PDC gene. |
| tyr-vba2-gene | Entrez:852596; Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version. | supports | NCBI Gene assigns VBA2 (YBR293W, SGD S000000497) to S. cerevisiae S288C, taxon 559292. It lists transcript NM_001178641.3 and protein NP_009852.3. Its Swiss-Prot cross-reference is P38358. |
| tyr-vba2-protein | UniProtKB:P38358; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/19, #/uniProtKBCrossReferences/22, #/uniProtKBCrossReferences/4 | supports | The S288C VBA2 entry links YBR293W to GeneID 852596, SGD S000000497 and RefSeq NP_009852.3 on NM_001178641.3. The reviewed protein has 474 residues. |
| tyr-vba2-reporter | PMID:24150937; Sheet1, A2962 and B2962, then F, K, P, U, V and AA on row 2962. Headers in row 1. | supports | YBR293W corresponds to VBA2. The calls for control, DTT, peroxide, starvation, Pup2-DAmP and MA3 are below threshold, cytosol, cytosol, cytosol, below threshold and below threshold, respectively. |
| tyr-vba2-activity | UniProtKB:P38358; #/comments/1/subcellularLocations/0, #/uniProtKBCrossReferences/34, #/uniProtKBCrossReferences/35 / #/comments/0/texts/0, #/uniProtKBCrossReferences/36 | supports | The location comment assigns Vba2 to the vacuolar membrane by similarity. SGD assigns the fungal vacuole membrane by direct assay and endoplasmic reticulum by high-throughput assay. These annotations allow more than one location. UniProtKB cites PMID 15572352 for a smaller contribution to vacuolar tyrosine uptake than to uptake of three basic amino acids. The GO activity term covers basic amino acids and cannot by itself establish tyrosine as a substrate. |
| tyr-vba2-single | PMID:15572352; p. 4854, Results on mutants and Fig. 4A–D legend. PDF page 4. | supports | In the comparison with BY4741, vacuolar membrane vesicles from cells lacking VBA2 (YBR293W) showed a smaller decrease in tyrosine uptake (D) than in histidine, arginine and lysine uptake (A–C). The authors report no tyrosine impairment for loss of VBA3. |
| tyr-vba2-pairs | PMID:15572352; pp. 4854–4855, Results on combinations and Fig. 5D legend. PDF pages 4 and 5. | supports | The text reports a large decline in tyrosine uptake with loss of VBA1 and VBA2. Panel D compares ATP-dependent tyrosine uptake across the parent, single, pair and triple mutants. Initial rates within one minute were averaged across three independent experiments. |
| tyr-vba2-limit | PMID:15572352; p. 4855, Discussion of VBA substrate assignments. PDF page 5. | supports | The authors assign Vba2p a role in tyrosine transport. The mutant vesicle comparisons leave open the activity of Vba2p in isolation and the proton stoichiometry of tyrosine uptake. |
| tyr-avt1-gene | Entrez:853457; Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version. | supports | NCBI Gene assigns AVT1 (YJR001W, SGD S000003761) to S. cerevisiae S288C, taxon 559292. It lists transcript NM_001181658.1 and protein NP_012534.1. Its Swiss-Prot cross-reference is P47082. |
| tyr-avt1-protein | UniProtKB:P47082; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/18, #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/4 | supports | The S288C AVT1 entry links YJR001W to GeneID 853457, SGD S000003761 and RefSeq NP_012534.1 on NM_001181658.1. The reviewed protein has 602 residues. |
| tyr-avt1-reporter | PMID:24150937; Sheet1, A2073 and B2073, then F, K, P, U, V and AA on row 2073. Headers in row 1. | supports | YJR001W corresponds to AVT1. The calls for control, DTT, peroxide, starvation, Pup2-DAmP and MA3 are below threshold, cytosol, cytosol, cytosol, below threshold and below threshold, respectively. |
| tyr-avt1-location | DOI:10.1080/09168451.2014.998621; Fig. 1C and localization paragraph, pp. 783–784. Indexed lines 389–394 continued at 328–329. | supports | In cells lacking AVT1, AVT3 and AVT4, an N-terminal GFP fusion to Avt1 under the ADH promoter overlapped FM4-64 at the vacuolar membrane. |
| tyr-avt1-activity | UniProtKB:P47082; #/comments/3/subcellularLocations/0, #/uniProtKBCrossReferences/36, #/uniProtKBCrossReferences/37 / #/comments/0/texts/0, #/uniProtKBCrossReferences/41 | supports | The reviewed entry places Avt1 at the vacuolar membrane and cites PMIDs 11274162 and 25747199. The cross-references include the fungal membrane term GO:0000329 and GO:0005774. The entry describes proton exchange during vacuolar amino acid import. The specific L-tyrosine transporter assignment GO:0005302 carries SGD mutant phenotype evidence. |
| tyr-avt3-gene | Entrez:853710; Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version. | supports | NCBI Gene assigns AVT3 (YKL146W, SGD S000001629) to S. cerevisiae S288C, taxon 559292. It lists transcript NM_001179712.1 and protein NP_012776.1. Its Swiss-Prot cross-reference is P36062. |
| tyr-avt3-protein | UniProtKB:P36062; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/17, #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/4 | supports | The S288C AVT3 entry links YKL146W to GeneID 853710, SGD S000001629 and RefSeq NP_012776.1 on NM_001179712.1. The reviewed protein has 692 residues. |
| tyr-avt3-reporter | PMID:24150937; Sheet1, A3002 and B3002, then F, K, P, U, V and AA on row 3002. Headers in row 1. | supports | YKL146W corresponds to AVT3. The calls for control, DTT, peroxide, starvation, Pup2-DAmP and MA3 are below threshold, cytosol, cytosol, cytosol, below threshold and below threshold, respectively. |
| tyr-avt3-activity | UniProtKB:P36062; #/comments/2/subcellularLocations/0, #/uniProtKBCrossReferences/33, #/uniProtKBCrossReferences/34 / #/comments/0/texts/0, #/uniProtKBCrossReferences/37, #/uniProtKBCrossReferences/38 | supports | The reviewed Avt3 entry cites PMID 11274162 for vacuolar membrane localization. The fungal vacuole membrane term uses mutant phenotype evidence. GO:0005774 uses phylogenetic inference. The Avt3 function comment includes tyrosine among large neutral amino acids exported from the vacuole to cytoplasm. Mutant phenotypes support the SGD annotations for L-tyrosine transport and vacuolar amino acid export. |
| tyr-avt4-gene | Entrez:855622; Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version. | supports | NCBI Gene assigns AVT4 (YNL101W, SGD S000005045) to S. cerevisiae S288C, taxon 559292. It lists transcript NM_001182939.1 and protein NP_014298.1. Its Swiss-Prot cross-reference is P50944. |
| tyr-avt4-protein | UniProtKB:P50944; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/17, #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/4 | supports | The S288C AVT4 entry links YNL101W to GeneID 855622, SGD S000005045 and RefSeq NP_014298.1 on NM_001182939.1. The reviewed protein has 713 residues. |
| tyr-avt4-reporter | PMID:24150937; Sheet1, A2687 and B2687, then F, K, P, U, V and AA on row 2687. Headers in row 1. | supports | YNL101W corresponds to AVT4. The calls for control, DTT, peroxide, starvation, Pup2-DAmP and MA3 are below threshold, cytosol, cytosol, cytosol, below threshold and below threshold, respectively. |
| tyr-avt4-activity | UniProtKB:P50944; #/comments/1/subcellularLocations/0, #/uniProtKBCrossReferences/33, #/uniProtKBCrossReferences/34 / #/comments/0/texts/0, #/uniProtKBCrossReferences/38, #/uniProtKBCrossReferences/39 | supports | The reviewed Avt4 entry cites PMID 11274162 for vacuolar membrane localization. The fungal vacuole membrane term uses mutant phenotype evidence. GO:0005774 uses phylogenetic inference. The Avt4 function comment includes tyrosine among large neutral amino acids exported from the vacuole to cytoplasm. Mutant phenotypes support the SGD annotations for L-tyrosine transport and vacuolar amino acid export. |
| tyr-avt4-contact | UniProtKB:P50944; #/uniProtKBCrossReferences/35 | supports | SGD also places Avt4 at a vacuole–mitochondrion contact site by direct assay. This observation does not identify a route into mitochondria. |
| tyr-avt-fusions | DOI:10.1080/09168451.2014.910095; Table 1, Materials and methods and Fig. 2 legend. Indexed lines 74–76, 83, 101–105 and 267. | supports | STY3828 lacks AVT3 and AVT4. The authors compared this double mutant bearing vector with separate plasmids expressing N-terminal GFP fusions of Avt3 or Avt4 from the GPD promoter. |
| tyr-avt-localization | DOI:10.1080/09168451.2014.910095; Fig. 1A–B and Results for the vacuolar fraction. Indexed lines 147–151. | supports | Both N-terminal GFP fusions localized to the vacuolar membrane. Either reduced neutral amino acid levels in the double mutant. The paper reports greater expression than from native promoters. |
| tyr-avt-scope | DOI:10.1080/09168451.2014.910095; Results on efflux, Figs. 2 and 3. Indexed lines 152–156 and 267. | supports | The release assay measured alanine, valine and proline. The inhibitor comparison used alanine. Neither comparison supplies a tyrosine-specific transport rate or proton ratio. |
| tyr-storage-equation | BiGG:TYRt6; #/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction | supports | TYRt6 exchanges one cytosolic L-tyrosine for one vacuolar proton. The universal reaction lists S288C iMM904 and uses a reversible arrow. The separate iMM904 bounds determine the direction selected here. |
| tyr-model-storage | BiGG:iMM904; #/reactions/1516, #/genes/103, #/genes/133 | supports | TYRt6 assigns YBR293W (VBA2) or YJR001W (AVT1) to import of one cytosolic L-tyrosine into the vacuole with export of one proton. The lower bound is zero. |
| tyr-avt-uptake | PMID:11274162; Europe PMC MED JSON, resultList.result[0].abstractText, Avt1 and the list of neutral substrates. | supports | The authors identify an Avt1 requirement for transport of large neutral amino acids into the yeast vacuole. Tyrosine is named in the uptake list. |
| tyr-avt-atp | PMID:11274162; Europe PMC MED JSON, resultList.result[0].abstractText, ATP dependence and nigericin. | supports | The ATP requirement and loss of transport with nigericin concern Avt1 and Avt6. This comparison cannot establish proton coupling of Avt3 or Avt4. |
| tyr-avt-antiport | PMID:25747199; Europe PMC MED JSON, resultList.result[0].abstractText, vesicle uptake and acidification. | supports | Loss of AVT1 in an exporter mutant eliminated ATP-dependent uptake of isoleucine and histidine. Either substrate reduced vesicle acidification in an Avt1-dependent manner. This supports antiport without a tyrosine-specific coupling measurement. |
| tyr-release-equation | BiGG:TYRt7; #/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction | supports | TYRt7 places one L-tyrosine and one proton in the vacuole on the left and one of each in cytosol on the right. The model list includes iMM904. |
| tyr-avt-efflux | PMID:11274162; Europe PMC MED JSON, resultList.result[0].abstractText, efflux and comparison to system h. | supports | The authors attribute tyrosine efflux from the vacuole to Avt3 and Avt4. They distinguish this pair from Avt6, which exports acidic amino acids. The abstract gives no separate tyrosine rates for the two carriers. |
| tyr-agp1-gene | Entrez:850333; Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version. | supports | NCBI Gene assigns AGP1 (YCL025C, SGD S000000530) to S. cerevisiae S288C, taxon 559292. It lists transcript NM_001178671.1 and protein NP_009905.3. Its Swiss-Prot cross-reference is P25376. |
| tyr-agp1-protein | UniProtKB:P25376; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/23, #/uniProtKBCrossReferences/3 | supports | The S288C AGP1 entry links YCL025C to GeneID 850333, SGD S000000530 and RefSeq NP_009905.3 on NM_001178671.1. The reviewed protein has 633 residues. |
| tyr-agp1-reporter | PMID:24150937; Sheet1, row 1363, columns A, B, F, K, P, U, V and AA. Compare header row 1. | supports | YCL025C identifies AGP1. The control, DTT, peroxide, starvation, Pup2-DAmP and MA3 calls are punctate, punctate, punctate, punctate, punctate and punctate, respectively. |
| tyr-agp1-activity | UniProtKB:P25376; #/comments/2/subcellularLocations/0, #/uniProtKBCrossReferences/36, #/uniProtKBCrossReferences/38 / #/comments/0/texts/0, #/uniProtKBCrossReferences/39 | supports | The plasma membrane annotation GO:0005886 has SGD direct assay support. The cell membrane comment is by similarity. The endoplasmic reticulum term derives from high-throughput evidence. The reviewed Agp1 substrate list includes tyrosine. The SGD direct assay term covers amino acid transmembrane transport in general. |
| tyr-pdc1-crystal-source | PMID:19246454; Results, Overall Structures, Table 1, acknowledgments and coordinate deposit statement. | supports | The D28A and E477Q Pdc1 models each have one thiamine diphosphate and one Mg²⁺ per modeled subunit. The authors discuss possible damage to the E477Q thiazolium ring. The crystal models do not measure cofactor occupancy in wild-type cells. |
| tyr-adh4-metal-assay | PMID:3282541; resultList.result[0].abstractText, first two sentences and final sentence. | supports | The authors purified Adh4 after multicopy ADH4 expression in S. cerevisiae. Zinc activated the enzyme. Ferrous ions did not activate it in that experiment. |
| tyr-model-version | https://bigg.ucsd.edu/api/v2/database_version; BiGG Models version response, bigg_models_version, api_version and last_updated. | supports | The database reports version 1.6.0, API v2, last updated 2019-10-31. The signed metabolite entries in three universal reactions agree with iMM904 for S288C. The individual model bounds determine which directions are available. |
| tyr-sekito-abstract | PMID:25036121; Europe PMC MED, resultList.result[0].abstractText, final two sentences. | supports | The abstract distinguishes effects on basic amino acid pools from vesicle release of neutral amino acids dependent on Avt3 or Avt4. The substrate list and construct details come from the indexed text of the same study. |

## Limits And Additional Notes

- The 1958 strain 5 and the 2021 CEN.PK-derived strains have distinct provenance from the S288C reference entries.
- The 1958 phenol assay counts residual aldehyde. The 1960 crystalline preparation has unspecified isozyme composition and its absorbance assay follows NADH. The two reports distinguish reverse activity by preparation.
- The 2021 Pdc1-complemented culture supports whole-cell tyrosol production in an engineered glucose-grown system. Its separate extract assay tested pyruvate and unsubstituted phenylpyruvate.
- The historical carboxylase preparation did not identify a PDC gene or report an aldehyde recovery for its aromatic ketoacid assay. The native contributions of the modeled isozymes and the mitochondrial connections remain unresolved.
- The S288C database entries identify the reference genes and proteins. The transcription, localization and tracer studies used different strains and constructs. The assays reviewed here do not establish direct ligand binding to Aro80.
- Supplemental tyrosine could dilute the double-mutant tracer. The Red Fruit assignments follow the published tables and figures. The tabulated mass shift is inconsistent with a single carbon-13 substitution and the raw spectra were not independently reanalyzed.
- The upstream zinc response and the metal assignments do not allocate aldehyde reduction among the enzymes. In the zap1 mutant, recovery of ADH3 RNA during zinc limitation did not restore the Adh3-HA signal to its zinc-replete level.
- The recombinant Pdc1 and Adh1 structures establish modeled contacts. They do not measure wild-type intracellular occupancy, kinetic rates for the pathway intermediates or transport between compartments.
- The MH338-2a disruptions and the M4238 expression panel concern different backgrounds. The latter measures capacity relative to a vector control. The original Springer PDF identifies M4054 as the donor and parent of M4238. It repeats a pair of plasmid numbers for TAT1 and TAT2. The gene rows and ORFs distinguish these assignments. The PDF and MED abstract describe a single study.
- Table 2 shows a significant AGP1 increase for tyrosine and a below-threshold entry for tryptophan. The abstract and table do not substantiate the broader claim for Agp1 in the aromatic amino acid discussion. The Bap2 results show capacity under this comparison. Competition and medium composition limit extrapolation.
- The gradient study gives inconsistent promoter assignments for the N-terminal fusions. Its original blot and article count as one study. The C-terminal Tat2 fusion in the shift experiment and the atlas GFP reporters are distinct. Localization of Bap3 at the vacuole does not identify a vacuolar uptake mechanism.
- The model specifies proton coefficients. The amino acid uptake measurements do not establish these ratios or pair a particular carrier with an aminotransferase. An annotation of a protein compartment cannot establish the location of turnover.
- The Russnak abstract explicitly groups Avt3 with Avt4 for tyrosine efflux. It supplies no separate rates. The later tagged assays used other substrates. The Vba2 comparison uses vesicles from mutants. Combined losses cannot be attributed to Vba2 alone.
- The Tone, Sekito and Shimazu results include indexed text and legends. The publisher plots could not be read directly. The tyrosine screen of Aro8 was checked at abstract level. The historical phenol and tyramine controls were checked against the original scans.
- Loss of Tat1 and increased Tat2 expression were tested in different backgrounds. Tyrosine uptake and release at the vacuole do not establish a proton ratio or identify the source of carbon in tyrosol. Three Pdc and five reductase assignments remain open.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T064742Z-yeast-tyrosine-uptake-and-carbon-fate
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of L-tyrosine degradation III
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
summary: Yeast acquired tyrosine and recovered labeled carbon in tyrosol. The graph
  distinguishes uptake capacity, compartment assignments and substrate-specific turnover.
  The three Pdc candidates and five individual NADH reductase assignments remain open.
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
  - path: data/pathways/l-tyrosine-degradation-iii.yaml
    sha256: aa6968930addb4afded49996edc3c65140a504136dea86e61c7b628c02921703
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-cohort-1220-application.json
    sha256: 8dd572bc34606a744d042302d941f459822e375b3062a409fd2669ac90398245
    role: context
  - path: reviews/structured/20261219T005553Z-yeast-tyrosine-cofactor-and-zinc-response/review.yaml
    sha256: 8d32448788f6a71e7ae9d8041bd7308926583a4190015e871a7b5966e2059c1b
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
- target_id: gomodel:YeastPathways_PWY3O-4108
  path: data/pathways/l-tyrosine-degradation-iii.yaml
  label: L-tyrosine degradation III
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tyrosine-degradation-iii.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-4108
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
  - gomodel:YeastPathways_PWY3O-4108
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 8875.89s (2:27:55)
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/l-tyrosine-degradation-iii.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: supports
  snapshot_sha256: aa6968930addb4afded49996edc3c65140a504136dea86e61c7b628c02921703
  summary: The record has 199 top-level edges and 85 references. Tat1 loss eliminated
    detectable tyrosine uptake in MH338-2a. Extra Tat2, Bap2, Bap3 or Agp1 raised
    uptake in M4238. The vacuolar uptake and release evidence distinguishes the two
    directions. The substrate comparisons support Aro8, Aro9 and Aro10.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261219T005553Z-yeast-tyrosine-cofactor-and-zinc-response/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: context_only
  snapshot_sha256: 8d32448788f6a71e7ae9d8041bd7308926583a4190015e871a7b5966e2059c1b
  summary: Retain the resolved aminotransferase finding. Keep both isozyme findings
    open. Neither the uptake comparisons, cofactor counts nor bulk labeling isolates
    an individual alternative decarboxylase or reductase in its native compartment.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4108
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
  summary: Tat1 loss eliminated detectable tyrosine uptake in MH338-2a. Extra Tat2,
    Bap2, Bap3 or Agp1 raised uptake in M4238. The vacuolar uptake and release evidence
    distinguishes the two directions. The substrate comparisons support Aro8, Aro9
    and Aro10.
- evidence_id: tyrosine-kradolfer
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
- evidence_id: tyrosine-urrestarazu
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
- evidence_id: tyrosine-iraqui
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
- evidence_id: strain5-ketoacid
  kind: primary_source
  reference: PMID:13546168
  locator: Printed pp. 210 and 215–216, strain, aromatic ketoacid, Figure 5 and caption.
  summary: The strain 5 extract released CO₂ on addition of 4-hydroxyphenylpyruvate.
    This experiment did not identify the PDC isozyme.
  support: supports
  snapshot_sha256: 4337192ea814b16a6bd05e841a087c6d087dabd70de5c9b01842445602a49397
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: strain5-aldehyde
  kind: primary_source
  reference: PMID:13546168
  locator: Printed pp. 214–215, coupled tyrosine balance and isolation of the aromatic
    aldehyde derivative.
  summary: The extract formed glutamate, carbon dioxide and aldehyde from tyrosine
    with 2-oxoglutarate. A separate isolation produced a crystalline 2,4-dinitrophenylhydrazone
    of the aromatic aldehyde.
  support: supports
  snapshot_sha256: ee8ed818455beb25d1bc51fb9c50c89ca31271c829db7984e1fc2fcc7ef4217c
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: strain5-nadh
  kind: primary_source
  reference: PMID:13546168
  locator: Printed pp. 215–217, aldehyde reduction, Table 6, Figure 6 and caption.
  summary: The aldehyde lowered reduced DPN absorbance in extract. Washed cells had
    residual aldehyde in the ether-extractable phenol measurement. The paper reports
    a reverse reaction with oxidized DPN in extract.
  support: supports
  snapshot_sha256: 5e921d3c4f1b6065614e82a531793c3334ae989cfba21409820bee3ce0689cd4
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: purified-carboxylase
  kind: primary_source
  reference: PMID:13856344
  locator: Printed p. 571, Table 4, rows 7 and 8, and footnote.
  summary: The purified preparation gave zero measured CO₂ in the lower-protein, shorter
    assay. It yielded 4.8 µmol CO₂ in the higher-protein, longer assay. No aldehyde
    recovery was reported for these rows.
  support: supports
  snapshot_sha256: 21e1f1888818f0ab57cd36a6c7044b784ecc38537aa6566345f4c6d8d920ea86
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: crystalline-adh
  kind: primary_source
  reference: PMID:13856344
  locator: Printed pp. 568–569, 572 and 575, Figure 3 filled triangles, accompanying
    text and reverse test.
  summary: Commercial crystalline yeast alcohol dehydrogenase showed aldehyde-dependent
    NADH oxidation. The reverse tyrosol test was negative under the reported conditions.
    The source did not identify a specific yeast ADH gene.
  support: supports
  snapshot_sha256: 6b30151a540c5ef5a677125d45cf7764559bbc3877b2561bff79540df34c77c7
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ime677-tyrosol
  kind: primary_source
  reference: PMID:34584841
  locator: Article XML p0145 and p0210; Table 1, Figure 6A.II and Table 6, pOH2PE
    yield.
  summary: IME677 accumulated 0.15 mM extracellular tyrosol. It expressed ScPDC1 in
    a CEN.PK-derived strain lacking all four chromosomal decarboxylase genes tested.
    Neither of the two bacterial replacements yielded detectable tyrosol in the reported
    bioreactor comparison.
  support: supports
  snapshot_sha256: f1223a03bb18667ce08f682a5d7b491e9272222696358310b457275d4aacd1f7
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ime667-extract
  kind: primary_source
  reference: PMID:34584841
  locator: Table 1, IME667 and IME677; Methods p0155 and Figure 4.
  summary: The distinct extract comparison tested IME667 with pyruvate and phenylpyruvate.
    Exact 4-hydroxyphenylpyruvate turnover by purified ScPdc1 was outside that assay.
  support: supports
  snapshot_sha256: f1223a03bb18667ce08f682a5d7b491e9272222696358310b457275d4aacd1f7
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
  locator: Version 195, genes[0], GeneID in cross-reference 15 (zero-based) and comments[6].reaction.
  snapshot_sha256: 41a56dcad0fc2bb4d17dfcf27f81f3b99f97de6bf9af99a8d3ca3c924e13fb0e
  support: supports
  summary: The reference protein maps to ARO10. The RHEA:18697 assignment specifies
    an aldehyde and carbon dioxide as the products. The recombinant assay provides
    the substrate test.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: recombinant-aro10
  kind: primary_source
  reference: PMID:21501384
  locator: Purification and activity assay methods and Table 1, 4-hydroxyphenylpyruvate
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
    tryptophan and phenylpyruvate. Growth on tyrosine as nitrogen source and alcohol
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
  summary: High ammonium reduced the tyrosol signal. In low ammonium the aro80 mutant
    retained a weaker signal than wild type. Tryptophol induced both ARO9 and ARO10
    in an ARO80-dependent response. The promoter replacement and panel F concern ARO9.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: carbon-to-alcohol
  kind: primary_source
  reference: PMID:16618799
  locator: PMC1472474, Figs. 3C and 5A. Strain, thin-layer chromatography and HPLC
    methods.
  snapshot_sha256: 1672e6dc0d7f9eb7b1daa1fceba6ce7d3348e98ad37401e400dfd6d6327a1c49
  support: supports
  summary: The labeled tyrosine experiment identified extracellular tyrosol by comparison
    with a standard. The double mutant received supplemental tyrosine and phenylalanine.
    The proline time course used a separate HPLC readout.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: red-fruit-carbon
  kind: primary_source
  reference: PMID:34891088
  locator: Gallardo-Fernández et al., sections 2.1–2.5, Tables 1B and 2B, Figs. 1B,
    2B and 4B.
  snapshot_sha256: 83dfd12a301af8628ce069bff969d5db7415ac5f3c58d94df1affc5aba99dfc6
  support: supports
  summary: The authors reported labeled tyrosol in Red Fruit yeast after adding ring-labeled
    tyrosine. The printed mass difference is 0.99515. The 4-HPAA standard is the acid,
    so it cannot establish the aldehyde step.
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
    cannot establish the wild-type response to tyrosine breakdown products.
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
- evidence_id: tyr-aro8-construct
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
- evidence_id: tyr-aro8-state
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
- evidence_id: tyr-aro8-density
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
- evidence_id: tyr-pdc1-d28a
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
- evidence_id: tyr-pdc1-e477q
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
- evidence_id: tyr-adh1-metal
  kind: primary_source
  reference: DOI:10.2210/pdb4w6z/pdb
  locator: 4W6Z PDBx/mmCIF, _atom_site model 1. ZN 401 and ZN 402 in author chains
    A–D, label_asym_id E/F, I/J, L/M and P/Q.
  snapshot_sha256: 9fc8fa837e5f640361b44e60c155540a5e538f807eb3a966cc243a58b7385fd9
  support: supports
  summary: There are eight zinc atoms at modeled occupancy 1.00 across four Adh1 chains.
    The coefficient counts two sites per chain.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-adh4-metals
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
- evidence_id: tyr-adh4-location
  kind: authority
  reference: UniProtKB:P10127
  locator: /comments/7/subcellularLocations
  snapshot_sha256: e17b4a3281a77859f6716fb9072a8282ceffe3efb7ebbaf208589f1c18573cfd
  support: supports
  summary: P10127 has location annotation SL-0173.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-adh3-location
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
- evidence_id: tyr-pdc6-reporter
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
- evidence_id: tyr-pdc1-reporter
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
- evidence_id: tyr-aro10-reporter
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
- evidence_id: tyr-aro8-reporter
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
- evidence_id: tyr-aro9-reporter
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
- evidence_id: tyr-atlas-construct
  kind: primary_source
  reference: DOI:10.1093/nar/gkt933
  locator: Advance access p. 1, Introduction, GFP library paragraph.
  snapshot_sha256: cd7208baef193038737d86f83a5c589d8fdda3ca52aceeccb7fb0471a4eb86ca
  support: supports
  summary: The atlas used the yeast GFP collection with proteins tagged at their C
    termini and expressed under their natural promoters.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-atlas-score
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
- evidence_id: tyr-aro9-pair
  kind: primary_source
  reference: PMID:6763508
  locator: Kradolfer et al. 1982, pp. 243, 245–247. Materials and methods, Enzyme
    assays; Results, Characterization of a constitutive and an inducible aromatic
    amino transferase activity; Fig. 3 and Table 3 (including footnotes).
  snapshot_sha256: 6c76e1d662961351d50f9aa9c345e237f83db1575b7995f0c486f8011bc4e374
  support: supports
  summary: Fig. 3D resolves an inducible second activity peak for tyrosine/pyruvate
    after growth on phenylalanine. The assay supplied 1 mM L-tyrosine, 10 mM pyruvate
    and 0.1 mM PLP at pH 8.0 and 30 °C. The Results report no detectable 2-oxoglutarate
    activity in peak II.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-aro8-pair
  kind: primary_source
  reference: PMID:9491082
  locator: Urrestarazu et al. 1998, pp. 231–234. Materials and methods, Enzyme assays;
    Tables 1–4, with donor, acceptor, growth medium and genotype columns.
  snapshot_sha256: 6d45544f16cd9e2317c52944b870fd6e8617bffd0dd255373247b5f438c3976d
  support: supports
  summary: Table 4, experiment 5 reports Tyr/2-oxoglutarate activities of 17, 2, 2
    and 17 nmol/min/mg in 30151a (ARO8 aro9), b (aro8 aro9), c (aro8 ARO9) and d (ARO8
    ARO9). The assay converted product 4-hydroxyphenylpyruvate to 4-hydroxybenzaldehyde
    for measurement at 331 nm.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-model-transamination
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/1502, #/genes/552, #/genes/553, #/genes/143, #/metabolites/33,
    #/metabolites/624, #/metabolites/1178, #/metabolites/232'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: TYRTAi consumes 4-hydroxyphenylpyruvate and glutamate and produces tyrosine
    and 2-oxoglutarate. Its nonnegative bounds allow synthesis only. The ARO8, ARO9
    and AAT2 rule therefore cannot establish tyrosine breakdown or a catabolic amino
    acceptor.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-model-keto-acid
  kind: database
  reference: BiGG:iMM904
  locator: '#/metabolites/33, #/reactions/71, #/reactions/81, #/reactions/91, #/reactions/1233,
    #/reactions/1246, #/reactions/1502'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: The six reactions containing 34hpp_c include two transfers, two prephenate
    reactions, TYRTAi and 34HPPOR. The last produces homogentisate and CO₂ with oxygen.
    None gives the aldehyde. The model therefore cannot support a Pdc assignment for
    this conversion.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-model-substrate
  kind: database
  reference: BiGG:iMM904
  locator: '#/metabolites/1178, #/metabolites/1179, #/metabolites/1181, #/compartments/c,
    #/compartments/e, #/compartments/v'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: Cytosolic, extracellular and vacuolar tyr__L are separate pools. Each corresponds
    to L-tyrosine, formula C9H11NO3, charge zero, with CHEBI:58315 among the cross-references.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-model-proton
  kind: database
  reference: BiGG:iMM904
  locator: '#/metabolites/657, #/metabolites/660, #/metabolites/674'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: h_c, h_e and h_v each have formula H, charge +1 and a CHEBI:15378 cross-reference.
    The three compartment codes distinguish cytosol, extracellular space and vacuole.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-decarboxylase
  kind: primary_source
  reference: PMID:13546168
  locator: Printed pp. 215–216, intermediate tests and Figure 5, filled symbols.
  snapshot_sha256: 1de8246d1f590aa5f6b8b8921333966bce1c047a5b096113f2812b1d48f7c8f0
  support: supports
  summary: Strain 5 cell-free extract released CO₂ after addition of 4-hydroxyphenylpyruvate.
    The authors attributed most of the ether-extractable phenol to the aromatic aldehyde.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-aro10-activity
  kind: primary_source
  reference: PMID:21501384
  locator: Printed p1845 Table1, Tyr row; pp1844 and1850 construct/assay methods
  snapshot_sha256: b2218c8443aa7db44eca4661531a3aa883a7c1beff95eff56aefb27ad1f44003
  support: supports
  summary: Table1 records turnover of 4-hydroxyphenylpyruvate (Km 0.09 mM, kcat 11
    s^-1) by purified ScPPDC-His.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-pdc-comparison
  kind: primary_source
  reference: PMID:34584841
  locator: Table 1, IME667 and IME677; Methods p0155, Figure 4 and Figure 6 captions.
    / Table 1, IME677; analytical methods p0145; results p0210, Figure 6A.II and Table
    6, pOH2PE yield row.
  snapshot_sha256: f1223a03bb18667ce08f682a5d7b491e9272222696358310b457275d4aacd1f7
  support: supports
  summary: The separate cell-extract assays included IME667 expressing ScPDC1. The
    substrates were pyruvate and phenylpyruvate. The tyrosol result came from whole
    cells of IME677, in the CEN.PK-derived IMX2668 background. The ScPDC1-complemented
    IME677 culture produced 0.15 mM extracellular p-hydroxyphenylethanol. The overall
    yield was 1.29 ± 0.04 mmol/mol glucose. The two bacterial replacement strains
    had no detectable tyrosol in the reported bioreactor comparison.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-tracer
  kind: primary_source
  reference: PMID:16618799
  locator: Chen and Fink, Table 1, Fig. 3C, TyrOH lanes, and methods on strains and
    thin-layer chromatography. / Chen and Fink, Fig. 5A, triangles, caption and Results
    on cell density.
  snapshot_sha256: 1672e6dc0d7f9eb7b1daa1fceba6ce7d3348e98ad37401e400dfd6d6327a1c49
  support: supports
  summary: After separate exposure to L-[U-¹⁴C]tyrosine, wild-type Σ1278b-derived
    cells yielded a radioactive spot matching the tyrosol standard in conditioned
    medium. The aro8 aro9 sample gave a much weaker signal. The mutant received extra
    tyrosine and phenylalanine. Unlabeled tyrosine could dilute the tracer. In a separate
    HPLC time course with proline as the sole nitrogen source, extracellular tyrosol
    accumulated as the yeast culture grew and reached its highest level in stationary
    phase.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-aldehyde-assay
  kind: primary_source
  reference: PMID:13546168
  locator: Printed pp. 215–217, aldehyde reduction Results, Figure 6 with caption
    and reverse-reaction observation on p. 216.
  snapshot_sha256: 1de8246d1f590aa5f6b8b8921333966bce1c047a5b096113f2812b1d48f7c8f0
  support: supports
  summary: Addition of aromatic aldehyde oxidized reduced DPN (NADH) in the strain
    5 extract. Figure 6 followed absorbance at 340 nm. The extract also oxidized tyrosol
    with oxidized DPN in a separate reverse test.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-tat1-gene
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
- evidence_id: tyr-tat1-protein
  kind: authority
  reference: UniProtKB:P38085
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/21,
    #/uniProtKBCrossReferences/24, #/uniProtKBCrossReferences/6'
  snapshot_sha256: aef64ef3eaf2713e97a4101a84119873201608f35599cacd9911bfe609b7a985
  support: supports
  summary: The S288C TAT1 entry links YBR069C to GeneID 852361, SGD S000000273 and
    RefSeq NP_009625.1 on NM_001178417.1. The reviewed protein has 619 residues.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-tat2-gene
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
- evidence_id: tyr-tat2-protein
  kind: authority
  reference: UniProtKB:P38967
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/24,
    #/uniProtKBCrossReferences/27, #/uniProtKBCrossReferences/8'
  snapshot_sha256: fde4862a303ca7ebdc9a0514a85bdd59524ab4b8cf1878bf5ac6fbdc8dc26249
  support: supports
  summary: The S288C TAT2 entry links YOL020W to GeneID 854139, SGD S000005380 and
    RefSeq NP_014622.1 on NM_001183274.1. The reviewed protein has 592 residues.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-tat1-membrane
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
- evidence_id: tyr-tat2-membrane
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
- evidence_id: tyr-tat1-reporter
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
- evidence_id: tyr-tat2-reporter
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
- evidence_id: tyr-tat-construct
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
- evidence_id: tyr-tat-markers
  kind: primary_source
  reference: PMID:14560004
  locator: PMC207609, sec22, Subcellular localization, and Fig. 6A legend.
  snapshot_sha256: e7bfe7a618cda75505a09b85c987db28e9d27b80f645754eb9e7f14fe60eade3
  support: supports
  summary: The authors compared 11 sucrose gradient fractions from wild-type cells
    bearing either tagged construct. They identify Pma1 as a plasma membrane marker,
    Pep12 as endosomal, Vps10 as Golgi and ALP as vacuolar.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-tat-location
  kind: primary_source
  reference: PMID:14560004
  locator: PMC207609, sec22, paragraph interpreting Fig. 6A.
  snapshot_sha256: e7bfe7a618cda75505a09b85c987db28e9d27b80f645754eb9e7f14fe60eade3
  support: supports
  summary: The authors place most tagged Tat1 at the plasma membrane and most tagged
    Tat2 on internal membranes, with a smaller Tat2 pool at the plasma membrane.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-tat1-blot
  kind: primary_source
  reference: DOI:10.1128/mcb.23.21.7566-7584.2003
  locator: PMC207609, f6, panel A, Tat1 and Pma1 rows. Panel B, wild-type P13 and
    P100.
  snapshot_sha256: a802c3632060a527da1e0409295d686154de82715ba55634723ee979ee997850
  support: supports
  summary: The strong Tat1 bands are at the dense end of the gradient near Pma1. The
    wild-type Tat1 and Pma1 bands in panel B are both stronger in P13 than in P100.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-tat2-blot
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
- evidence_id: tyr-tat2-fusion
  kind: primary_source
  reference: PMID:12810702
  locator: PMC2172991, tbl1, KUY121 row, sec3, paragraph 2 and Fig. 2 caption.
  snapshot_sha256: a2e6f138ee649581acf7860d81f2eb2d7176e6225439d8d26a4d50ba058c9421
  support: supports
  summary: KUY121 is a tat2 deletion derivative of YPH500. C-terminal triple-HA and
    GFP fusions expressed from the TAT2 promoter on a single-copy plasmid each supported
    growth at low tryptophan. The localization comparison in Fig. 3 used the HA fusion.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-tat2-periphery
  kind: primary_source
  reference: PMID:12810702
  locator: PMC2172991, sec3, concluding paragraphs and Fig. 3D caption.
  snapshot_sha256: a2e6f138ee649581acf7860d81f2eb2d7176e6225439d8d26a4d50ba058c9421
  support: supports
  summary: The KUY121 transformant showed peripheral staining after two hours at low
    tryptophan following a shift from high tryptophan. The authors interpret this
    pattern as plasma membrane targeting.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-tat2-endosome
  kind: primary_source
  reference: PMID:12810702
  locator: PMC2172991, sec3, paragraph 3 and Fig. 3B caption.
  snapshot_sha256: a2e6f138ee649581acf7860d81f2eb2d7176e6225439d8d26a4d50ba058c9421
  support: supports
  summary: At high external tryptophan, tagged Tat2 colocalized with the late endosome
    marker Pep12 in puncta near vacuoles. The authors identify this site as the prevacuolar
    compartment. They did not see plasma membrane staining in this condition.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-tat-disruptions
  kind: primary_source
  reference: PMID:7523855
  locator: PMC359189, p. 6598, Table 1, and p. 6603, Fig. 6 legend.
  snapshot_sha256: bef124dd300e27b11398ec59d1f2aa810e027cb81d0ccdb5a757f2038a474f62
  support: supports
  summary: MH338-2a is the TAT1 TAT2 reference. The comparison includes AS1-3c with
    tat1::URA3, AS2-1c with tat2::URA3 and AS11-1a with both disruptions. These are
    whole-cell comparisons in the MH338-2a background.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-tat-uptake
  kind: primary_source
  reference: PMID:7523855
  locator: PMC359189, p. 6598, Amino acid import studies, and p. 6603, Fig. 6.
  snapshot_sha256: bef124dd300e27b11398ec59d1f2aa810e027cb81d0ccdb5a757f2038a474f62
  support: supports
  summary: Uptake was measured in log-phase cells grown in YPD. Tritiated L-tryptophan,
    L-tyrosine and L-histidine were assayed separately. The plots show representative
    time courses normalized to optical density. They do not measure proton movement.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-tat-substrate
  kind: primary_source
  reference: PMID:7523855
  locator: PMC359189, pp. 6602–6603, Results on tyrosine uptake and Fig. 6, middle
    and right panels.
  snapshot_sha256: bef124dd300e27b11398ec59d1f2aa810e027cb81d0ccdb5a757f2038a474f62
  support: supports
  summary: The tyrosine curve for AS2-1c resembles the reference. Uptake fell to baseline
    in AS1-3c and AS11-1a. The legend notes overlapping circles. Histidine uptake
    persisted. The authors assign tyrosine uptake in this comparison to Tat1.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-tat-gene-list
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
- evidence_id: tyr-tat-ratios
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
- evidence_id: tyr-expression-assay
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
- evidence_id: tyr-expression-control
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
- evidence_id: tyr-permease-ratios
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
- evidence_id: tyr-permease-abstract
  kind: primary_source
  reference: DOI:10.1007/s002940050506
  locator: '#/resultList/result/0/abstractText'
  snapshot_sha256: 5cc7a918772478a9967ddbf5cd68794e509bd4ccd8bcd4d16204d94b2f7e395d
  support: supports
  summary: The abstract identifies Bap2, Bap3 and Tat2 as carriers for both tyrosine
    and tryptophan. The list for Agp1 includes tyrosine. The authors studied overexpression
    of 15 different permease genes.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-surface-equation
  kind: database
  reference: BiGG:TYRt2r
  locator: '#/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction'
  snapshot_sha256: 09fc56e7b51cc72de70f2f1d4a4785290702307b8ef7afc0b2deaee1f5b951cc
  support: supports
  summary: TYRt2r balances one extracellular L-tyrosine and one extracellular proton
    against one of each in the cytosol. Its model list includes iMM904 for S288C.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-surface-alias
  kind: database
  reference: BiGG:TYRt2r
  locator: '#/bigg_id, #/old_identifiers, #/metabolites'
  snapshot_sha256: 09fc56e7b51cc72de70f2f1d4a4785290702307b8ef7afc0b2deaee1f5b951cc
  support: supports
  summary: TYRt6 is an old identifier of TYRt2r. The latter has extracellular and
    cytosolic pools. The current TYRt6 identifier denotes a different reaction at
    the vacuole.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-model-surface
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/1515, #/genes/29, #/genes/366, #/genes/364, #/genes/24, #/genes/369,
    #/genes/28'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: TYRt2r permits uptake of one L-tyrosine and one proton from outside the
    cell into cytosol, or the reverse. The alternatives are TAT1, GAP1, AGP1, BAP2,
    TAT2 and BAP3. The rule repeats YCL025C (AGP1). This repetition does not indicate
    a second copy in a complex.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-bap2-gene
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
- evidence_id: tyr-bap2-protein
  kind: authority
  reference: UniProtKB:P38084
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/18,
    #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/3'
  snapshot_sha256: e328a1bd31ef335fa52c7a5d2d863582521524f2f4b945e3a1bda67db055de06
  support: supports
  summary: The S288C BAP2 entry links YBR068C to GeneID 852360, SGD S000000272 and
    RefSeq NP_009624.4 on NM_001178416.4. The reviewed protein has 609 residues.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-bap2-activity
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
- evidence_id: tyr-bap2-reporter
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
- evidence_id: tyr-bap3-gene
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
- evidence_id: tyr-bap3-protein
  kind: authority
  reference: UniProtKB:P41815
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/18,
    #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/4'
  snapshot_sha256: a414cd5bd55c787ecd7c60769f368dc141cb6c31bf5c7d734f8fe72503e3e074
  support: supports
  summary: The S288C BAP3 entry links YDR046C to GeneID 851616, SGD S000002453 and
    RefSeq NP_010331.3 on NM_001180354.3. The reviewed protein has 604 residues.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-bap3-activity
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
- evidence_id: tyr-bap3-reporter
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
- evidence_id: tyr-aro8-screen
  kind: primary_source
  reference: PMID:21982920
  locator: Europe PMC core record, resultList.result[0].abstractText, substrate screen
    and pH profiles.
  snapshot_sha256: 228feb07f3f4d5945315c02a093d1cba0ffe580dfabe6461e4eb4bd8cf4c2b16
  support: supports
  summary: The Aro8 substrate screen includes L-tyrosine. The authors report a decrease
    in the tyrosine specificity constant below a pKa of 7.0 ± 0.1. The abstract discusses
    2-oxoadipate separately and does not establish the acceptor used in the segregant
    assay.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-model-organelles
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/1503, #/reactions/1504, #/genes/146, #/genes/143, #/metabolites/34,
    #/metabolites/37, #/metabolites/1180, #/metabolites/1182, #/compartments/m, #/compartments/x'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: TYRTAim and TYRTAip place the biosynthetic reaction in mitochondria and
    peroxisomes and name AAT1 and AAT2, respectively. Neither allows the reverse direction
    or assigns a catabolic reaction to Aro8 or Aro9 in those compartments.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-strain5-comparison
  kind: primary_source
  reference: PMID:13546168
  locator: PMC1196540, p. 214, Table 3, concentration series for 2-oxoglutarate and
    adjacent text.
  snapshot_sha256: 1de8246d1f590aa5f6b8b8921333966bce1c047a5b096113f2812b1d48f7c8f0
  support: supports
  summary: With 1 µmol tyrosine, increasing 2-oxoglutarate from zero to 10 µmol raised
    the ether-extractable phenol reading from 0.05 to 0.45 µmol. The reading was 0.34
    µmol at both 12.5 and 25 µmol. The coupled extract measurement cannot establish
    the affinity of an individual enzyme.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-strain5-phenol
  kind: primary_source
  reference: PMID:13546168
  locator: PMC1196540, pp. 210 and 212–213, estimation of ether-extractable phenols
    and Table 1.
  snapshot_sha256: 1de8246d1f590aa5f6b8b8921333966bce1c047a5b096113f2812b1d48f7c8f0
  support: supports
  summary: Washed strain 5 cells with glucose and tyrosine gave 3.8 µmol as tyrosol
    equivalents. Omission of tyrosine, glucose or both gave 1.1, 0.5 and 0.3 µmol,
    respectively. The phenol method assumes the aldehyde has the same color response
    as the alcohol.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-strain5-tyramine
  kind: primary_source
  reference: PMID:13546168
  locator: PMC1196540, pp. 215–216, tyramine comparison and Table 5, washed cells
    and extracts.
  snapshot_sha256: 1de8246d1f590aa5f6b8b8921333966bce1c047a5b096113f2812b1d48f7c8f0
  support: supports
  summary: With glucose, washed cells retained 9.8 of 10 µmol tyramine. The extract
    with tyramine and 2-oxoglutarate gave 0.91 µmol phenol equivalents versus 0.78
    without tyramine and 4.16 with tyrosine. The authors found no evidence for a free
    tyramine intermediate in these tests.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-strain5-aldehyde
  kind: primary_source
  reference: PMID:13546168
  locator: Printed pp. 214–215, Table 4 and isolation of the 2,4-dinitrophenylhydrazone.
  snapshot_sha256: 1de8246d1f590aa5f6b8b8921333966bce1c047a5b096113f2812b1d48f7c8f0
  support: supports
  summary: After addition of tyrosine and 2-oxoglutarate to the cell-free preparation,
    the authors isolated the aromatic aldehyde as its recrystallized 2,4-dinitrophenylhydrazone.
    They reported a melting range of 179–180 °C and elemental analysis.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-aldehyde-crystalline
  kind: primary_source
  reference: PMID:13856344
  locator: Printed pp. 568–569, preparations; p. 572, Figure 3, filled triangles and
    Results; p. 575, Discussion.
  snapshot_sha256: 6b30151a540c5ef5a677125d45cf7764559bbc3877b2561bff79540df34c77c7
  support: supports
  summary: Commercial crystalline yeast alcohol dehydrogenase showed a fall in NADH
    absorbance at 340 nm after aromatic aldehyde addition. The text names 4-hydroxyphenylacetaldehyde.
    Tyrosol oxidation with NAD⁺ was undetectable in this crystalline preparation.
    Its isozyme composition was unspecified.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-aldehyde-co2
  kind: primary_source
  reference: PMID:13856344
  locator: Printed p. 571, Table 4, experiments 7 and 8 with footnote, and Results
    pp. 571–572.
  snapshot_sha256: 6b30151a540c5ef5a677125d45cf7764559bbc3877b2561bff79540df34c77c7
  support: supports
  summary: With 10 µmol 4-hydroxyphenylpyruvate, the strain 5 carboxylase preparation
    yielded zero measured CO₂ at 0.694 mg protein after 30 min and 4.8 µmol CO₂ at
    4 mg after 60 min. The aldehyde-recovery entries are blank. The preparation was
    not assigned to a PDC gene.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-vba2-gene
  kind: authority
  reference: Entrez:852596
  locator: Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag,
    Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version.
  snapshot_sha256: e0bdc7c61fb3b2c87a64b1a0ab1326a112364846a93a9ea12021c8e5eb8f8e56
  support: supports
  summary: NCBI Gene assigns VBA2 (YBR293W, SGD S000000497) to S. cerevisiae S288C,
    taxon 559292. It lists transcript NM_001178641.3 and protein NP_009852.3. Its
    Swiss-Prot cross-reference is P38358.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-vba2-protein
  kind: authority
  reference: UniProtKB:P38358
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/19,
    #/uniProtKBCrossReferences/22, #/uniProtKBCrossReferences/4'
  snapshot_sha256: f5c5d953d15f84351ced82aee8485a4255d6c0e67cff1a6922f1dd3c6ff59061
  support: supports
  summary: The S288C VBA2 entry links YBR293W to GeneID 852596, SGD S000000497 and
    RefSeq NP_009852.3 on NM_001178641.3. The reviewed protein has 474 residues.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-vba2-reporter
  kind: database
  reference: PMID:24150937
  locator: Sheet1, A2962 and B2962, then F, K, P, U, V and AA on row 2962. Headers
    in row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: YBR293W corresponds to VBA2. The calls for control, DTT, peroxide, starvation,
    Pup2-DAmP and MA3 are below threshold, cytosol, cytosol, cytosol, below threshold
    and below threshold, respectively.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-vba2-activity
  kind: authority
  reference: UniProtKB:P38358
  locator: '#/comments/1/subcellularLocations/0, #/uniProtKBCrossReferences/34, #/uniProtKBCrossReferences/35
    / #/comments/0/texts/0, #/uniProtKBCrossReferences/36'
  snapshot_sha256: f5c5d953d15f84351ced82aee8485a4255d6c0e67cff1a6922f1dd3c6ff59061
  support: supports
  summary: The location comment assigns Vba2 to the vacuolar membrane by similarity.
    SGD assigns the fungal vacuole membrane by direct assay and endoplasmic reticulum
    by high-throughput assay. These annotations allow more than one location. UniProtKB
    cites PMID 15572352 for a smaller contribution to vacuolar tyrosine uptake than
    to uptake of three basic amino acids. The GO activity term covers basic amino
    acids and cannot by itself establish tyrosine as a substrate.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-vba2-single
  kind: primary_source
  reference: PMID:15572352
  locator: p. 4854, Results on mutants and Fig. 4A–D legend. PDF page 4.
  snapshot_sha256: 6b15152e6deb0420821bf80ba0257c998b75bc08c6ad31f8249c7d861541b1c2
  support: supports
  summary: In the comparison with BY4741, vacuolar membrane vesicles from cells lacking
    VBA2 (YBR293W) showed a smaller decrease in tyrosine uptake (D) than in histidine,
    arginine and lysine uptake (A–C). The authors report no tyrosine impairment for
    loss of VBA3.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-vba2-pairs
  kind: primary_source
  reference: PMID:15572352
  locator: pp. 4854–4855, Results on combinations and Fig. 5D legend. PDF pages 4
    and 5.
  snapshot_sha256: 6b15152e6deb0420821bf80ba0257c998b75bc08c6ad31f8249c7d861541b1c2
  support: supports
  summary: The text reports a large decline in tyrosine uptake with loss of VBA1 and
    VBA2. Panel D compares ATP-dependent tyrosine uptake across the parent, single,
    pair and triple mutants. Initial rates within one minute were averaged across
    three independent experiments.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-vba2-limit
  kind: primary_source
  reference: PMID:15572352
  locator: p. 4855, Discussion of VBA substrate assignments. PDF page 5.
  snapshot_sha256: 6b15152e6deb0420821bf80ba0257c998b75bc08c6ad31f8249c7d861541b1c2
  support: supports
  summary: The authors assign Vba2p a role in tyrosine transport. The mutant vesicle
    comparisons leave open the activity of Vba2p in isolation and the proton stoichiometry
    of tyrosine uptake.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-avt1-gene
  kind: authority
  reference: Entrez:853457
  locator: Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag,
    Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version.
  snapshot_sha256: 7cc14676d0608c67656db59eb46e9cb864a17865bf975691ebf24d1f9903b682
  support: supports
  summary: NCBI Gene assigns AVT1 (YJR001W, SGD S000003761) to S. cerevisiae S288C,
    taxon 559292. It lists transcript NM_001181658.1 and protein NP_012534.1. Its
    Swiss-Prot cross-reference is P47082.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-avt1-protein
  kind: authority
  reference: UniProtKB:P47082
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/18,
    #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/4'
  snapshot_sha256: 0c3506a74a107ac58e26868f9c68b4c7f6914f56c4b893a723cf5f643ca61520
  support: supports
  summary: The S288C AVT1 entry links YJR001W to GeneID 853457, SGD S000003761 and
    RefSeq NP_012534.1 on NM_001181658.1. The reviewed protein has 602 residues.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-avt1-reporter
  kind: database
  reference: PMID:24150937
  locator: Sheet1, A2073 and B2073, then F, K, P, U, V and AA on row 2073. Headers
    in row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: YJR001W corresponds to AVT1. The calls for control, DTT, peroxide, starvation,
    Pup2-DAmP and MA3 are below threshold, cytosol, cytosol, cytosol, below threshold
    and below threshold, respectively.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-avt1-location
  kind: primary_source
  reference: DOI:10.1080/09168451.2014.998621
  locator: Fig. 1C and localization paragraph, pp. 783–784. Indexed lines 389–394
    continued at 328–329.
  snapshot_sha256: 4e3f6f0e9edb0f9b0e52ab02017535179da39d93f4b86f26a054e506f3e56dec
  support: supports
  summary: In cells lacking AVT1, AVT3 and AVT4, an N-terminal GFP fusion to Avt1
    under the ADH promoter overlapped FM4-64 at the vacuolar membrane.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-avt1-activity
  kind: authority
  reference: UniProtKB:P47082
  locator: '#/comments/3/subcellularLocations/0, #/uniProtKBCrossReferences/36, #/uniProtKBCrossReferences/37
    / #/comments/0/texts/0, #/uniProtKBCrossReferences/41'
  snapshot_sha256: 0c3506a74a107ac58e26868f9c68b4c7f6914f56c4b893a723cf5f643ca61520
  support: supports
  summary: The reviewed entry places Avt1 at the vacuolar membrane and cites PMIDs
    11274162 and 25747199. The cross-references include the fungal membrane term GO:0000329
    and GO:0005774. The entry describes proton exchange during vacuolar amino acid
    import. The specific L-tyrosine transporter assignment GO:0005302 carries SGD
    mutant phenotype evidence.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-avt3-gene
  kind: authority
  reference: Entrez:853710
  locator: Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag,
    Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version.
  snapshot_sha256: daa8bb0edbbbcf4a9c459918f5a0329f4734ac843f1f2e9c236cd48e4fca26bd
  support: supports
  summary: NCBI Gene assigns AVT3 (YKL146W, SGD S000001629) to S. cerevisiae S288C,
    taxon 559292. It lists transcript NM_001179712.1 and protein NP_012776.1. Its
    Swiss-Prot cross-reference is P36062.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-avt3-protein
  kind: authority
  reference: UniProtKB:P36062
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/17,
    #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/4'
  snapshot_sha256: aaf1dedbca7ab551561020c678e01eccee8c05a6b15239fdaba36fad362c0632
  support: supports
  summary: The S288C AVT3 entry links YKL146W to GeneID 853710, SGD S000001629 and
    RefSeq NP_012776.1 on NM_001179712.1. The reviewed protein has 692 residues.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-avt3-reporter
  kind: database
  reference: PMID:24150937
  locator: Sheet1, A3002 and B3002, then F, K, P, U, V and AA on row 3002. Headers
    in row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: YKL146W corresponds to AVT3. The calls for control, DTT, peroxide, starvation,
    Pup2-DAmP and MA3 are below threshold, cytosol, cytosol, cytosol, below threshold
    and below threshold, respectively.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-avt3-activity
  kind: authority
  reference: UniProtKB:P36062
  locator: '#/comments/2/subcellularLocations/0, #/uniProtKBCrossReferences/33, #/uniProtKBCrossReferences/34
    / #/comments/0/texts/0, #/uniProtKBCrossReferences/37, #/uniProtKBCrossReferences/38'
  snapshot_sha256: aaf1dedbca7ab551561020c678e01eccee8c05a6b15239fdaba36fad362c0632
  support: supports
  summary: The reviewed Avt3 entry cites PMID 11274162 for vacuolar membrane localization.
    The fungal vacuole membrane term uses mutant phenotype evidence. GO:0005774 uses
    phylogenetic inference. The Avt3 function comment includes tyrosine among large
    neutral amino acids exported from the vacuole to cytoplasm. Mutant phenotypes
    support the SGD annotations for L-tyrosine transport and vacuolar amino acid export.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-avt4-gene
  kind: authority
  reference: Entrez:855622
  locator: Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag,
    Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version.
  snapshot_sha256: 3b06c85d02693c203831f854e85884298f050dc720f250825994f0d9d73e7de1
  support: supports
  summary: NCBI Gene assigns AVT4 (YNL101W, SGD S000005045) to S. cerevisiae S288C,
    taxon 559292. It lists transcript NM_001182939.1 and protein NP_014298.1. Its
    Swiss-Prot cross-reference is P50944.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-avt4-protein
  kind: authority
  reference: UniProtKB:P50944
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/17,
    #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/4'
  snapshot_sha256: 5a4a5545dce9c0392906a460cb6b0d938940809221e5e75838f65c344f15b22b
  support: supports
  summary: The S288C AVT4 entry links YNL101W to GeneID 855622, SGD S000005045 and
    RefSeq NP_014298.1 on NM_001182939.1. The reviewed protein has 713 residues.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-avt4-reporter
  kind: database
  reference: PMID:24150937
  locator: Sheet1, A2687 and B2687, then F, K, P, U, V and AA on row 2687. Headers
    in row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: YNL101W corresponds to AVT4. The calls for control, DTT, peroxide, starvation,
    Pup2-DAmP and MA3 are below threshold, cytosol, cytosol, cytosol, below threshold
    and below threshold, respectively.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-avt4-activity
  kind: authority
  reference: UniProtKB:P50944
  locator: '#/comments/1/subcellularLocations/0, #/uniProtKBCrossReferences/33, #/uniProtKBCrossReferences/34
    / #/comments/0/texts/0, #/uniProtKBCrossReferences/38, #/uniProtKBCrossReferences/39'
  snapshot_sha256: 5a4a5545dce9c0392906a460cb6b0d938940809221e5e75838f65c344f15b22b
  support: supports
  summary: The reviewed Avt4 entry cites PMID 11274162 for vacuolar membrane localization.
    The fungal vacuole membrane term uses mutant phenotype evidence. GO:0005774 uses
    phylogenetic inference. The Avt4 function comment includes tyrosine among large
    neutral amino acids exported from the vacuole to cytoplasm. Mutant phenotypes
    support the SGD annotations for L-tyrosine transport and vacuolar amino acid export.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-avt4-contact
  kind: authority
  reference: UniProtKB:P50944
  locator: '#/uniProtKBCrossReferences/35'
  snapshot_sha256: 5a4a5545dce9c0392906a460cb6b0d938940809221e5e75838f65c344f15b22b
  support: supports
  summary: SGD also places Avt4 at a vacuole–mitochondrion contact site by direct
    assay. This observation does not identify a route into mitochondria.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-avt-fusions
  kind: primary_source
  reference: DOI:10.1080/09168451.2014.910095
  locator: Table 1, Materials and methods and Fig. 2 legend. Indexed lines 74–76,
    83, 101–105 and 267.
  snapshot_sha256: 04dc138562f1fbc574895bd84c9c6663275e0a1475b30bce1d5cbb3c872dc27e
  support: supports
  summary: STY3828 lacks AVT3 and AVT4. The authors compared this double mutant bearing
    vector with separate plasmids expressing N-terminal GFP fusions of Avt3 or Avt4
    from the GPD promoter.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-avt-localization
  kind: primary_source
  reference: DOI:10.1080/09168451.2014.910095
  locator: Fig. 1A–B and Results for the vacuolar fraction. Indexed lines 147–151.
  snapshot_sha256: 04dc138562f1fbc574895bd84c9c6663275e0a1475b30bce1d5cbb3c872dc27e
  support: supports
  summary: Both N-terminal GFP fusions localized to the vacuolar membrane. Either
    reduced neutral amino acid levels in the double mutant. The paper reports greater
    expression than from native promoters.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-avt-scope
  kind: primary_source
  reference: DOI:10.1080/09168451.2014.910095
  locator: Results on efflux, Figs. 2 and 3. Indexed lines 152–156 and 267.
  snapshot_sha256: 04dc138562f1fbc574895bd84c9c6663275e0a1475b30bce1d5cbb3c872dc27e
  support: supports
  summary: The release assay measured alanine, valine and proline. The inhibitor comparison
    used alanine. Neither comparison supplies a tyrosine-specific transport rate or
    proton ratio.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-storage-equation
  kind: database
  reference: BiGG:TYRt6
  locator: '#/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction'
  snapshot_sha256: c53f127ced7f0f1c5f54f983c6acd433dd20678aff929995b1a9e8bb7b65d167
  support: supports
  summary: TYRt6 exchanges one cytosolic L-tyrosine for one vacuolar proton. The universal
    reaction lists S288C iMM904 and uses a reversible arrow. The separate iMM904 bounds
    determine the direction selected here.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-model-storage
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/1516, #/genes/103, #/genes/133'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: TYRt6 assigns YBR293W (VBA2) or YJR001W (AVT1) to import of one cytosolic
    L-tyrosine into the vacuole with export of one proton. The lower bound is zero.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-avt-uptake
  kind: primary_source
  reference: PMID:11274162
  locator: Europe PMC MED JSON, resultList.result[0].abstractText, Avt1 and the list
    of neutral substrates.
  snapshot_sha256: dfdef28b46ae0368d7eec4509018486f849052adbebbb9f984ca5d26a5703d3b
  support: supports
  summary: The authors identify an Avt1 requirement for transport of large neutral
    amino acids into the yeast vacuole. Tyrosine is named in the uptake list.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-avt-atp
  kind: primary_source
  reference: PMID:11274162
  locator: Europe PMC MED JSON, resultList.result[0].abstractText, ATP dependence
    and nigericin.
  snapshot_sha256: dfdef28b46ae0368d7eec4509018486f849052adbebbb9f984ca5d26a5703d3b
  support: supports
  summary: The ATP requirement and loss of transport with nigericin concern Avt1 and
    Avt6. This comparison cannot establish proton coupling of Avt3 or Avt4.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-avt-antiport
  kind: primary_source
  reference: PMID:25747199
  locator: Europe PMC MED JSON, resultList.result[0].abstractText, vesicle uptake
    and acidification.
  snapshot_sha256: 77be480067f112cdfa0fe7952e74743de8f6e4d4a0362ae7cb6412ea77b8e7c7
  support: supports
  summary: Loss of AVT1 in an exporter mutant eliminated ATP-dependent uptake of isoleucine
    and histidine. Either substrate reduced vesicle acidification in an Avt1-dependent
    manner. This supports antiport without a tyrosine-specific coupling measurement.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-release-equation
  kind: database
  reference: BiGG:TYRt7
  locator: '#/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction'
  snapshot_sha256: dabb49aacf13abefb623f38b91adb32f66a49f78cb0ebf244319d5928fe4186d
  support: supports
  summary: TYRt7 places one L-tyrosine and one proton in the vacuole on the left and
    one of each in cytosol on the right. The model list includes iMM904.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-avt-efflux
  kind: primary_source
  reference: PMID:11274162
  locator: Europe PMC MED JSON, resultList.result[0].abstractText, efflux and comparison
    to system h.
  snapshot_sha256: dfdef28b46ae0368d7eec4509018486f849052adbebbb9f984ca5d26a5703d3b
  support: supports
  summary: The authors attribute tyrosine efflux from the vacuole to Avt3 and Avt4.
    They distinguish this pair from Avt6, which exports acidic amino acids. The abstract
    gives no separate tyrosine rates for the two carriers.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-agp1-gene
  kind: authority
  reference: Entrez:850333
  locator: Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag,
    Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version.
  snapshot_sha256: 68d1cfb8b3cf77ca9ea2e7efeacf51529dcbd1e862f893b0f0c17801d70ae3ad
  support: supports
  summary: NCBI Gene assigns AGP1 (YCL025C, SGD S000000530) to S. cerevisiae S288C,
    taxon 559292. It lists transcript NM_001178671.1 and protein NP_009905.3. Its
    Swiss-Prot cross-reference is P25376.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-agp1-protein
  kind: authority
  reference: UniProtKB:P25376
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/20,
    #/uniProtKBCrossReferences/23, #/uniProtKBCrossReferences/3'
  snapshot_sha256: 3339e018ca12c2e6e3b9fa000177ad0e92c6f96cf22e56f048b6402f93dbee83
  support: supports
  summary: The S288C AGP1 entry links YCL025C to GeneID 850333, SGD S000000530 and
    RefSeq NP_009905.3 on NM_001178671.1. The reviewed protein has 633 residues.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-agp1-reporter
  kind: database
  reference: PMID:24150937
  locator: Sheet1, row 1363, columns A, B, F, K, P, U, V and AA. Compare header row
    1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: YCL025C identifies AGP1. The control, DTT, peroxide, starvation, Pup2-DAmP
    and MA3 calls are punctate, punctate, punctate, punctate, punctate and punctate,
    respectively.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-agp1-activity
  kind: authority
  reference: UniProtKB:P25376
  locator: '#/comments/2/subcellularLocations/0, #/uniProtKBCrossReferences/36, #/uniProtKBCrossReferences/38
    / #/comments/0/texts/0, #/uniProtKBCrossReferences/39'
  snapshot_sha256: 3339e018ca12c2e6e3b9fa000177ad0e92c6f96cf22e56f048b6402f93dbee83
  support: supports
  summary: The plasma membrane annotation GO:0005886 has SGD direct assay support.
    The cell membrane comment is by similarity. The endoplasmic reticulum term derives
    from high-throughput evidence. The reviewed Agp1 substrate list includes tyrosine.
    The SGD direct assay term covers amino acid transmembrane transport in general.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-pdc1-crystal-source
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
- evidence_id: tyr-adh4-metal-assay
  kind: primary_source
  reference: PMID:3282541
  locator: resultList.result[0].abstractText, first two sentences and final sentence.
  snapshot_sha256: f343184bdada32aef4b019227f62210134871b15694c4c6e10d3b61c093746e2
  support: supports
  summary: The authors purified Adh4 after multicopy ADH4 expression in S. cerevisiae.
    Zinc activated the enzyme. Ferrous ions did not activate it in that experiment.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-model-version
  kind: database
  reference: https://bigg.ucsd.edu/api/v2/database_version
  locator: BiGG Models version response, bigg_models_version, api_version and last_updated.
  snapshot_sha256: 8c4e51728ae57c9727c2a00040f313d5e4a0d85948886cf7970e4ae03f7fff63
  support: supports
  summary: The database reports version 1.6.0, API v2, last updated 2019-10-31. The
    signed metabolite entries in three universal reactions agree with iMM904 for S288C.
    The individual model bounds determine which directions are available.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tyr-sekito-abstract
  kind: primary_source
  reference: PMID:25036121
  locator: Europe PMC MED, resultList.result[0].abstractText, final two sentences.
  snapshot_sha256: 677922da5118459501c1d126cc334376222339fcb08cfe4e67023f943f9c73c6
  support: supports
  summary: The abstract distinguishes effects on basic amino acid pools from vesicle
    release of neutral amino acids dependent on Avt3 or Avt4. The substrate list and
    construct details come from the indexed text of the same study.
  accessed_at: '2026-12-20T06:47:42.800012Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Yeast acquired tyrosine and recovered labeled carbon in tyrosol. The graph
    distinguishes uptake capacity, compartment assignments and substrate-specific
    turnover. The three Pdc candidates and five individual NADH reductase assignments
    remain open.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  evidence_ids:
  - native
  - tyr-aro8-construct
  - tyr-aro8-state
  - tyr-aro8-density
  - tyr-pdc1-d28a
  - tyr-pdc1-e477q
  - tyr-adh1-metal
  - tyr-adh4-metals
  - tyr-adh4-location
  - tyr-adh3-location
  - tyr-pdc6-reporter
  - tyr-pdc1-reporter
  - tyr-aro10-reporter
  - tyr-aro8-reporter
  - tyr-aro9-reporter
  - tyr-atlas-construct
  - tyr-atlas-score
  - tyr-aro9-pair
  - tyr-aro8-pair
  - tyr-model-transamination
  - tyr-model-keto-acid
  - tyr-model-substrate
  - tyr-model-proton
  - tyr-decarboxylase
  - tyr-aro10-activity
  - tyr-pdc-comparison
  - tyr-tracer
  - tyr-aldehyde-assay
  - tyr-tat1-gene
  - tyr-tat1-protein
  - tyr-tat2-gene
  - tyr-tat2-protein
  - tyr-tat1-membrane
  - tyr-tat2-membrane
  - tyr-tat1-reporter
  - tyr-tat2-reporter
  - tyr-tat-construct
  - tyr-tat-markers
  - tyr-tat-location
  - tyr-tat1-blot
  - tyr-tat2-blot
  - tyr-tat2-fusion
  - tyr-tat2-periphery
  - tyr-tat2-endosome
  - tyr-tat-disruptions
  - tyr-tat-uptake
  - tyr-tat-substrate
  - tyr-tat-gene-list
  - tyr-tat-ratios
  - tyr-expression-assay
  - tyr-expression-control
  - tyr-permease-ratios
  - tyr-permease-abstract
  - tyr-surface-equation
  - tyr-surface-alias
  - tyr-model-surface
  - tyr-bap2-gene
  - tyr-bap2-protein
  - tyr-bap2-activity
  - tyr-bap2-reporter
  - tyr-bap3-gene
  - tyr-bap3-protein
  - tyr-bap3-activity
  - tyr-bap3-reporter
  - tyr-aro8-screen
  - tyr-model-organelles
  - tyr-strain5-comparison
  - tyr-strain5-phenol
  - tyr-strain5-tyramine
  - tyr-strain5-aldehyde
  - tyr-aldehyde-crystalline
  - tyr-aldehyde-co2
  - tyr-vba2-gene
  - tyr-vba2-protein
  - tyr-vba2-reporter
  - tyr-vba2-activity
  - tyr-vba2-single
  - tyr-vba2-pairs
  - tyr-vba2-limit
  - tyr-avt1-gene
  - tyr-avt1-protein
  - tyr-avt1-reporter
  - tyr-avt1-location
  - tyr-avt1-activity
  - tyr-avt3-gene
  - tyr-avt3-protein
  - tyr-avt3-reporter
  - tyr-avt3-activity
  - tyr-avt4-gene
  - tyr-avt4-protein
  - tyr-avt4-reporter
  - tyr-avt4-activity
  - tyr-avt4-contact
  - tyr-avt-fusions
  - tyr-avt-localization
  - tyr-avt-scope
  - tyr-storage-equation
  - tyr-model-storage
  - tyr-avt-uptake
  - tyr-avt-atp
  - tyr-avt-antiport
  - tyr-release-equation
  - tyr-avt-efflux
  - tyr-agp1-gene
  - tyr-agp1-protein
  - tyr-agp1-reporter
  - tyr-agp1-activity
  - tyr-pdc1-crystal-source
  - tyr-adh4-metal-assay
  - tyr-model-version
  - tyr-sekito-abstract
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Tat1 loss eliminated detectable tyrosine uptake in MH338-2a. Extra Tat2,
    Bap2, Bap3 or Agp1 raised uptake in M4238. The vacuolar uptake and release evidence
    distinguishes the two directions. The substrate comparisons support Aro8, Aro9
    and Aro10. The uptake curves, matched vector controls and localization reporters
    have distinct scopes. Tat2 distribution changed with external tryptophan. The
    structure of Aro8 resolves an adduct in chain D and gives no uniform PLP count.
    The vacuolar equations and the biosynthetic aminotransferase bounds require separate
    interpretation.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  evidence_ids:
  - native
  - tyr-aro8-construct
  - tyr-aro8-state
  - tyr-aro8-density
  - tyr-pdc1-d28a
  - tyr-pdc1-e477q
  - tyr-adh1-metal
  - tyr-adh4-metals
  - tyr-adh4-location
  - tyr-adh3-location
  - tyr-pdc6-reporter
  - tyr-pdc1-reporter
  - tyr-aro10-reporter
  - tyr-aro8-reporter
  - tyr-aro9-reporter
  - tyr-atlas-construct
  - tyr-atlas-score
  - tyr-aro9-pair
  - tyr-aro8-pair
  - tyr-model-transamination
  - tyr-model-keto-acid
  - tyr-model-substrate
  - tyr-model-proton
  - tyr-decarboxylase
  - tyr-aro10-activity
  - tyr-pdc-comparison
  - tyr-tracer
  - tyr-aldehyde-assay
  - tyr-tat1-gene
  - tyr-tat1-protein
  - tyr-tat2-gene
  - tyr-tat2-protein
  - tyr-tat1-membrane
  - tyr-tat2-membrane
  - tyr-tat1-reporter
  - tyr-tat2-reporter
  - tyr-tat-construct
  - tyr-tat-markers
  - tyr-tat-location
  - tyr-tat1-blot
  - tyr-tat2-blot
  - tyr-tat2-fusion
  - tyr-tat2-periphery
  - tyr-tat2-endosome
  - tyr-tat-disruptions
  - tyr-tat-uptake
  - tyr-tat-substrate
  - tyr-tat-gene-list
  - tyr-tat-ratios
  - tyr-expression-assay
  - tyr-expression-control
  - tyr-permease-ratios
  - tyr-permease-abstract
  - tyr-surface-equation
  - tyr-surface-alias
  - tyr-model-surface
  - tyr-bap2-gene
  - tyr-bap2-protein
  - tyr-bap2-activity
  - tyr-bap2-reporter
  - tyr-bap3-gene
  - tyr-bap3-protein
  - tyr-bap3-activity
  - tyr-bap3-reporter
  - tyr-aro8-screen
  - tyr-model-organelles
  - tyr-strain5-comparison
  - tyr-strain5-phenol
  - tyr-strain5-tyramine
  - tyr-strain5-aldehyde
  - tyr-aldehyde-crystalline
  - tyr-aldehyde-co2
  - tyr-vba2-gene
  - tyr-vba2-protein
  - tyr-vba2-reporter
  - tyr-vba2-activity
  - tyr-vba2-single
  - tyr-vba2-pairs
  - tyr-vba2-limit
  - tyr-avt1-gene
  - tyr-avt1-protein
  - tyr-avt1-reporter
  - tyr-avt1-location
  - tyr-avt1-activity
  - tyr-avt3-gene
  - tyr-avt3-protein
  - tyr-avt3-reporter
  - tyr-avt3-activity
  - tyr-avt4-gene
  - tyr-avt4-protein
  - tyr-avt4-reporter
  - tyr-avt4-activity
  - tyr-avt4-contact
  - tyr-avt-fusions
  - tyr-avt-localization
  - tyr-avt-scope
  - tyr-storage-equation
  - tyr-model-storage
  - tyr-avt-uptake
  - tyr-avt-atp
  - tyr-avt-antiport
  - tyr-release-equation
  - tyr-avt-efflux
  - tyr-agp1-gene
  - tyr-agp1-protein
  - tyr-agp1-reporter
  - tyr-agp1-activity
  - tyr-pdc1-crystal-source
  - tyr-adh4-metal-assay
  - tyr-model-version
  - tyr-sekito-abstract
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: Retain the resolved aminotransferase finding. Keep both isozyme findings
    open. Neither the uptake comparisons, cofactor counts nor bulk labeling isolates
    an individual alternative decarboxylase or reductase in its native compartment.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  evidence_ids:
  - native
  - tyr-aro8-construct
  - tyr-aro8-state
  - tyr-aro8-density
  - tyr-pdc1-d28a
  - tyr-pdc1-e477q
  - tyr-adh1-metal
  - tyr-adh4-metals
  - tyr-adh4-location
  - tyr-adh3-location
  - tyr-pdc6-reporter
  - tyr-pdc1-reporter
  - tyr-aro10-reporter
  - tyr-aro8-reporter
  - tyr-aro9-reporter
  - tyr-atlas-construct
  - tyr-atlas-score
  - tyr-aro9-pair
  - tyr-aro8-pair
  - tyr-model-transamination
  - tyr-model-keto-acid
  - tyr-model-substrate
  - tyr-model-proton
  - tyr-decarboxylase
  - tyr-aro10-activity
  - tyr-pdc-comparison
  - tyr-tracer
  - tyr-aldehyde-assay
  - tyr-tat1-gene
  - tyr-tat1-protein
  - tyr-tat2-gene
  - tyr-tat2-protein
  - tyr-tat1-membrane
  - tyr-tat2-membrane
  - tyr-tat1-reporter
  - tyr-tat2-reporter
  - tyr-tat-construct
  - tyr-tat-markers
  - tyr-tat-location
  - tyr-tat1-blot
  - tyr-tat2-blot
  - tyr-tat2-fusion
  - tyr-tat2-periphery
  - tyr-tat2-endosome
  - tyr-tat-disruptions
  - tyr-tat-uptake
  - tyr-tat-substrate
  - tyr-tat-gene-list
  - tyr-tat-ratios
  - tyr-expression-assay
  - tyr-expression-control
  - tyr-permease-ratios
  - tyr-permease-abstract
  - tyr-surface-equation
  - tyr-surface-alias
  - tyr-model-surface
  - tyr-bap2-gene
  - tyr-bap2-protein
  - tyr-bap2-activity
  - tyr-bap2-reporter
  - tyr-bap3-gene
  - tyr-bap3-protein
  - tyr-bap3-activity
  - tyr-bap3-reporter
  - tyr-aro8-screen
  - tyr-model-organelles
  - tyr-strain5-comparison
  - tyr-strain5-phenol
  - tyr-strain5-tyramine
  - tyr-strain5-aldehyde
  - tyr-aldehyde-crystalline
  - tyr-aldehyde-co2
  - tyr-vba2-gene
  - tyr-vba2-protein
  - tyr-vba2-reporter
  - tyr-vba2-activity
  - tyr-vba2-single
  - tyr-vba2-pairs
  - tyr-vba2-limit
  - tyr-avt1-gene
  - tyr-avt1-protein
  - tyr-avt1-reporter
  - tyr-avt1-location
  - tyr-avt1-activity
  - tyr-avt3-gene
  - tyr-avt3-protein
  - tyr-avt3-reporter
  - tyr-avt3-activity
  - tyr-avt4-gene
  - tyr-avt4-protein
  - tyr-avt4-reporter
  - tyr-avt4-activity
  - tyr-avt4-contact
  - tyr-avt-fusions
  - tyr-avt-localization
  - tyr-avt-scope
  - tyr-storage-equation
  - tyr-model-storage
  - tyr-avt-uptake
  - tyr-avt-atp
  - tyr-avt-antiport
  - tyr-release-equation
  - tyr-avt-efflux
  - tyr-agp1-gene
  - tyr-agp1-protein
  - tyr-agp1-reporter
  - tyr-agp1-activity
  - tyr-pdc1-crystal-source
  - tyr-adh4-metal-assay
  - tyr-model-version
  - tyr-sekito-abstract
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  evidence_ids:
  - projection
findings:
- finding_id: aminotransferase
  issue_key: tyrosine-20261212-aminotransferase
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Verify exact aromatic aminotransferase substrate pairs
  description: The resolved substrate pairs are tyrosine with 2-oxoglutarate for Aro8
    and with pyruvate for Aro9. The assignments combine the enzyme and genetic comparisons.
    Carrier uptake, reporter localization and Aro8 cofactor binding address separate
    questions.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  field_paths:
  - mechanistic_edges[id=edge-003]
  - mechanistic_edges[id=edge-030]
  - mechanistic_edges[id=cofactor-46a0dec0bfb8]
  - mechanistic_edges[id=aro9-encodes-enzyme]
  - mechanistic_edges[id=tyr-uptake-to-aro8]
  - mechanistic_edges[id=tyr-uptake-to-aro9]
  evidence_ids:
  - native
  - tyrosine-kradolfer
  - tyrosine-urrestarazu
  - tyrosine-iraqui
  - predecessor
  - source-bindings
  - aro9-gene
  - aro9-reaction
  - aro80-loss-and-rescue
  - aro80-tags
  - tyr-aro8-pair
  - tyr-aro9-pair
  - tyr-aro8-state
  - tyr-aro8-construct
  - tyr-aro8-density
  - tyr-aro8-reporter
  - tyr-aro9-reporter
  - tyr-model-transamination
  - tyr-surface-equation
  - tyr-tat-substrate
  - tyr-aro8-screen
  - tyr-model-organelles
  normalization_reason: The exact pair-specific experiments, native preparations and
    molecular assignment were inspected and the positive edges are bounded to those
    measurements.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tyrosine-degradation-iii.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001035Z-tyrosine-degradation-yeast-causal-graph
    finding_id: aminotransferase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-tyrosine-aromatic-aminotransferase-genetics-evidence-followup
    finding_id: aminotransferase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-tyrosine-ehrlich-primary-aminotransferases
    finding_id: aminotransferase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-tyrosol-physiological-and-enzyme-evidence
    finding_id: aminotransferase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-l-tyrosine-degradation-iii-evidence-levels
    finding_id: aminotransferase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261218T172636Z-yeast-tyrosol-aro80-regulation
    finding_id: aminotransferase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261219T005553Z-yeast-tyrosine-cofactor-and-zinc-response
    finding_id: aminotransferase
  disposition_reason: Keep the pair-specific finding resolved. The model permits tyrosine
    synthesis only at the three transaminase steps examined. The additional Aro8 abstract
    supports tyrosine use. The inducible fraction data distinguish pyruvate from the
    generic 2-oxoglutarate assignment. The link from a specific transported pool to
    either enzyme remains a prediction.
- finding_id: pdc-decarboxylase
  issue_key: tyrosine-20261212-pdc-decarboxylase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Individual Pdc substrate assignments remain unresolved for 4-hydroxyphenylpyruvate
  description: Recombinant Aro10 used 4-hydroxyphenylpyruvate. Strain 5 preparations
    released carbon dioxide. The complemented culture produced tyrosol, but its separate
    extract assays used other substrates. The reconstruction includes an oxygen-dependent
    homogentisate reaction that cannot supply this aldehyde.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  field_paths:
  - mechanistic_edges[id=edge-060]
  - mechanistic_edges[id=edge-064]
  - mechanistic_edges[id=edge-087]
  - mechanistic_edges[id=cofactor-81ce8a7e7be7]
  - mechanistic_edges[id=cofactor-5cf6d8babbe2]
  - mechanistic_edges[id=pdc6-gfp-nucleus]
  - mechanistic_edges[id=pdc1-gfp-cytosol]
  - mechanistic_edges[id=aro10-encodes-enzyme]
  - mechanistic_edges[id=added-aro10-enables]
  evidence_ids:
  - native
  - strain5-ketoacid
  - purified-carboxylase
  - ime677-tyrosol
  - ime667-extract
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
  - tyr-model-keto-acid
  - tyr-decarboxylase
  - tyr-aro10-activity
  - tyr-pdc-comparison
  - tyr-pdc1-d28a
  - tyr-pdc1-e477q
  - tyr-pdc1-crystal-source
  - tyr-pdc1-reporter
  - tyr-pdc6-reporter
  - tyr-aro10-reporter
  - tyr-aldehyde-co2
  - tyr-strain5-aldehyde
  normalization_reason: Reconcile the direct preparation-specific reaction and whole-cell
    output while preserving the computational assignments at their stated scope.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tyrosine-degradation-iii.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001035Z-tyrosine-degradation-yeast-causal-graph
    finding_id: pdc-decarboxylase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-tyrosine-aromatic-aminotransferase-genetics-evidence-followup
    finding_id: pdc-decarboxylase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-tyrosine-ehrlich-primary-aminotransferases
    finding_id: pdc-decarboxylase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-tyrosol-physiological-and-enzyme-evidence
    finding_id: pdc-decarboxylase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-l-tyrosine-degradation-iii-evidence-levels
    finding_id: pdc-decarboxylase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261218T172636Z-yeast-tyrosol-aro80-regulation
    finding_id: pdc-decarboxylase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261219T005553Z-yeast-tyrosine-cofactor-and-zinc-response
    finding_id: pdc-decarboxylase
  disposition_reason: Keep Pdc1, Pdc5 and Pdc6 open. Neither the variant structures
    nor the reporter locations assign conversion of 4-hydroxyphenylpyruvate to an
    individual Pdc protein. The coefficients count modeled magnesium and thiamine
    diphosphate sites per chain.
- finding_id: aldehyde-reductase
  issue_key: tyrosine-20261212-aldehyde-reductase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: NADH-linked aldehyde reduction is demonstrated at preparation level and the
    contributions of the five ADH isozymes remain open
  description: The extract and crystalline preparation oxidized NADH with 4-hydroxyphenylacetaldehyde.
    Neither identifies the active isozyme. The mixed phenol readout can include aldehyde.
    Tyrosol recovered in tracer studies cannot establish the contributions of the
    five proteins or show mitochondrial access for Adh3 or Adh4.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  field_paths:
  - mechanistic_edges[id=edge-011]
  - mechanistic_edges[id=edge-016]
  - mechanistic_edges[id=edge-025]
  - mechanistic_edges[id=edge-055]
  - mechanistic_edges[id=edge-063]
  - mechanistic_edges[id=cofactor-d020d7cd99ba]
  - mechanistic_edges[id=cofactor-a5e2dcd48dc5]
  - mechanistic_edges[id=cofactor-ae583f346b28]
  - mechanistic_edges[id=adh3-gfp-mitochondria]
  - mechanistic_edges[id=yeast-tyrosol-output]
  evidence_ids:
  - native
  - strain5-aldehyde
  - strain5-nadh
  - crystalline-adh
  - ime677-tyrosol
  - predecessor
  - source-bindings
  - carbon-to-alcohol
  - aromatic-regulation
  - red-fruit-carbon
  - adh1-identity
  - adh3-identity
  - adh4-identity
  - zap1-identity
  - adh-zinc-response
  - adh1-zinc-sites
  - adh4-metal-comparison
  - adh4-annotation
  - tyr-aldehyde-assay
  - tyr-tracer
  - tyr-adh3-location
  - tyr-adh4-location
  - tyr-adh4-metal-assay
  - tyr-adh4-metals
  - tyr-adh1-metal
  - tyr-strain5-phenol
  - tyr-strain5-aldehyde
  - tyr-aldehyde-crystalline
  - tyr-strain5-tyramine
  normalization_reason: The 1958 paper is now directly accessible and the two historical
    assays establish the basis for the formal NADH-linked terminal chemistry. Neither
    identifies which individual ADH supplied the measured forward activity.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tyrosine-degradation-iii.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001035Z-tyrosine-degradation-yeast-causal-graph
    finding_id: aldehyde-reductase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-tyrosine-aromatic-aminotransferase-genetics-evidence-followup
    finding_id: aldehyde-reductase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-tyrosine-ehrlich-primary-aminotransferases
    finding_id: aldehyde-reductase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-tyrosol-physiological-and-enzyme-evidence
    finding_id: aldehyde-reductase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-l-tyrosine-degradation-iii-evidence-levels
    finding_id: aldehyde-reductase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261218T172636Z-yeast-tyrosol-aro80-regulation
    finding_id: aldehyde-reductase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261219T005553Z-yeast-tyrosine-cofactor-and-zinc-response
    finding_id: aldehyde-reductase
  disposition_reason: Keep all five individual reductase assignments open. The Adh1
    structure has two zinc sites per chain. Purified Adh4 responded to zinc and showed
    no activation by iron. Neither result identifies the aldehyde substrate in these
    cells. The precursor and product signals did not distinguish subcellular pools.
actions:
- action_id: resolve-aminotransferase
  description: Retain the resolved pair-specific Aro8 and Aro9 findings and their
    strain and acceptor qualifiers.
  finding_ids:
  - aminotransferase
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tyrosine-degradation-iii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Identify primary evidence for each exact enzyme and material pair.
  - Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
  - Verify direction, cofactor, construct and compartmental scope.
- action_id: resolve-pdc-decarboxylase
  description: Identify primary para-hydroxyphenylpyruvate assays with a sequence-identified
    Pdc1, Pdc5 or Pdc6, and check the reaction products and exact enzyme preparation.
  finding_ids:
  - pdc-decarboxylase
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tyrosine-degradation-iii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Identify primary evidence for each exact enzyme and material pair.
  - Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
  - Verify direction, cofactor, construct and compartmental scope.
- action_id: resolve-aldehyde-reductase
  description: Seek individually identified yeast ADH preparations measuring forward
    4-hydroxyphenylacetaldehyde reduction, tyrosol output and coenzyme use. Keep any
    native mitochondrial contribution contingent on substrate access.
  finding_ids:
  - aldehyde-reductase
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tyrosine-degradation-iii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Identify primary evidence for each exact enzyme and material pair.
  - Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
  - Verify direction, cofactor, construct and compartmental scope.
limitations:
- The 1958 strain 5 and the 2021 CEN.PK-derived strains have distinct provenance from
  the S288C reference entries.
- The 1958 phenol assay counts residual aldehyde. The 1960 crystalline preparation
  has unspecified isozyme composition and its absorbance assay follows NADH. The two
  reports distinguish reverse activity by preparation.
- The 2021 Pdc1-complemented culture supports whole-cell tyrosol production in an
  engineered glucose-grown system. Its separate extract assay tested pyruvate and
  unsubstituted phenylpyruvate.
- The historical carboxylase preparation did not identify a PDC gene or report an
  aldehyde recovery for its aromatic ketoacid assay. The native contributions of the
  modeled isozymes and the mitochondrial connections remain unresolved.
- The S288C database entries identify the reference genes and proteins. The transcription,
  localization and tracer studies used different strains and constructs. The assays
  reviewed here do not establish direct ligand binding to Aro80.
- Supplemental tyrosine could dilute the double-mutant tracer. The Red Fruit assignments
  follow the published tables and figures. The tabulated mass shift is inconsistent
  with a single carbon-13 substitution and the raw spectra were not independently
  reanalyzed.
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
- The Russnak abstract explicitly groups Avt3 with Avt4 for tyrosine efflux. It supplies
  no separate rates. The later tagged assays used other substrates. The Vba2 comparison
  uses vesicles from mutants. Combined losses cannot be attributed to Vba2 alone.
- The Tone, Sekito and Shimazu results include indexed text and legends. The publisher
  plots could not be read directly. The tyrosine screen of Aro8 was checked at abstract
  level. The historical phenol and tyramine controls were checked against the original
  scans.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261219T005553Z-yeast-tyrosine-cofactor-and-zinc-response
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- Loss of Tat1 and increased Tat2 expression were tested in different backgrounds.
  Tyrosine uptake and release at the vacuole do not establish a proton ratio or identify
  the source of carbon in tyrosol. Three Pdc and five reductase assignments remain
  open.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
