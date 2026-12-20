# Scientific successor review of Isoleucine degradation

- Review: 20261220T142727Z-yeast-isoleucine-reduction-and-mitochondrial-pools
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-20T14:27:24.464482Z
- Finished UTC: 2026-12-20T14:27:27.728749Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The cytosolic route from isoleucine through Bat2 avoids the unverified export from the Bat1 reaction. Six NADH-dependent reductions of 2-methylbutanal lack individual forward confirmation. Adh3 has a soluble matrix pool. The inner membrane assignment remains a prediction.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 1c3acf1ff5986cb256ab0688b427ebef99a26d6b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| WikiPathways:WP178 | data/pathways/isoleucine-degradation.yaml | maintained | Isoleucine degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-expression-and-mitochondrial-localization-1220/kgx | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | WikiPathways:WP178 | 8448 passed, 3 skipped, 22 warnings in 8208.11s (2:16:48) |
| git diff --check | passed | True | WikiPathways:WP178 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: WikiPathways:WP178.

The cytosolic route from isoleucine through Bat2 avoids the unverified export from the Bat1 reaction. Six NADH-dependent reductions of 2-methylbutanal lack individual forward confirmation. Adh3 has a soluble matrix pool. The inner membrane assignment remains a prediction.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: WikiPathways:WP178.

Bap2 contributes to cellular uptake. Avt1 supports vacuolar uptake, and preloaded vesicles release isoleucine. Cytosolic Bat2 can supply decarboxylation. Three individual enzymes have forward NADPH assays. The model balances transport and both reduction reactions. The Adh2 reporter was cytosolic in all six atlas conditions. The mitochondrial map classified both Adh3 and Adh4 as soluble. Checked the original latency controls, the alkali fractions, the ADH3 import comparisons and the solubility and proximity tables. Compared the protein assignments with the yeast locus records and reporter calls. Checked the reversed GO equation against all five NADPH reaction roles and its Rhea cross-reference.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: WikiPathways:WP178.

Keep both findings open. The compartment model identifies the untested transfers. The direct cytosolic route requires neither one. The three NADPH assays and the unidentified commercial NADH preparation have different scopes.

### Native and generated graph agreement

representation: supported. Targets: WikiPathways:WP178.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### aminotransferase: Mitochondrial transfer from the Bat1 reaction remains unresolved

major / open / confirmed; issue key: isoleucine-degradation-20261212-aminotransferase.

Bat1 is a soluble matrix enzyme. The mitochondrial preparation was assayed toward isoleucine synthesis. A truncated purified Bat1 can also catalyze breakdown. The iMM904 reconstruction permits export of the resulting keto acid by reversing 3MOPtm. The transport reaction lacks a gene assignment. The low exchange signal in the Oac1 comparison used ketomethylvalerate of unspecified stereochemistry. It cannot establish export of the S isomer.

Disposition: Keep the matrix connection open. Transport of isoleucine at the plasma membrane and vacuole can explain access to cytosolic Bat2. Those experiments and the separate model reaction for mitochondrial isoleucine concern the amino acid. The model supplies a balanced route for its keto acid without showing flux across mitochondrial membranes.

### aldehyde-reductase: Individual NADH-dependent isozyme contributions remain unresolved

major / open / confirmed; issue key: isoleucine-degradation-20261212-aldehyde-reductase.

A commercial yeast preparation reduced 2-methylbutanal with NADH. The forward Adh1 comparison gives no donor and the NAD⁺ assay tested oxidation. The model places Adh3 in mitochondria and permits entry of aldehyde through 2MBALDtm. Its cytosolic ADH4 assignment conflicts with the protein localization. The six individual NADH reactions remain predictions. Ypr1, Adh6 and Adh7 have separate NADPH assays. The attribution of the Gre2 panel remains uncertain. Adh3 import and matrix activity were measured with other substrates or readouts. The proteome map places mitochondrial Adh4 in the matrix. Its use in the modeled cytosolic reaction remains uncertain.

Disposition: Keep the isozyme finding open. Recovery of labeled alcohol does not distinguish donors or localize reduction. Neither the metal counts nor the expression data identify the enzyme in the commercial preparation. The ALCD22yi rule lists YBR036C, distinct from the assayed Adh7 locus YCR105W. No Csg2 activity was inferred.

## Recommended Actions And Acceptance Checks

### resolve-aminotransferase

Retain the two enzyme assignments and their distinct localizations. Seek measured mitochondrial export of (S)-3-methyl-2-oxopentanoate in the relevant yeast background. Keep the Oac1 comparison separate from any positive transport assignment.

- Find primary evidence for each exact enzyme/material pair.
- Distinguish whole-cell genetics, extract activity and purified assays.
- Verify donor, expression host, tag, reaction direction and compartment scope.

### resolve-aldehyde-reductase

Retain the low Adh1 forward signal with its donor unspecified, the donor-specific but incompletely characterized Gre2 panel, and the independently purified NADPH preparations. Seek matched individual forward NADH assays and experimental evidence for physiological mitochondrial transfer.

- Find primary evidence for each exact enzyme/material pair.
- Distinguish whole-cell genetics, extract activity and purified assays.
- Verify donor, expression host, tag, reaction direction and compartment scope.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/isoleucine-degradation.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 148 top-level edges and 101 references. Bap2 contributes to cellular uptake. Avt1 supports vacuolar uptake, and preloaded vesicles release isoleucine. Cytosolic Bat2 can supply decarboxylation. Three individual enzymes have forward NADPH assays. The model balances transport and both reduction reactions. The Adh2 reporter was cytosolic in all six atlas conditions. The mitochondrial map classified both Adh3 and Adh4 as soluble. |
| predecessor | reviews/structured/20261220T064742Z-yeast-isoleucine-transport-and-aldehyde-compartments/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Keep both findings open. The compartment model identifies the untested transfers. The direct cytosolic route requires neither one. The three NADPH assays and the unidentified commercial NADH preparation have different scopes. |
| projection | Final generated record page and KGX export for WikiPathways:WP178; .temp/causal-graphs-2026-12-10/yeast-expression-and-mitochondrial-localization-1220/final-projection-reading.json and .temp/causal-graphs-2026-12-10/yeast-expression-and-mitochondrial-localization-1220/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. The source mappings are unchanged. The primary and auxiliary source files are distinguished by their checksums. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-expression-and-mitochondrial-localization-1220-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | Bap2 contributes to cellular uptake. Avt1 supports vacuolar uptake, and preloaded vesicles release isoleucine. Cytosolic Bat2 can supply decarboxylation. Three individual enzymes have forward NADPH assays. The model balances transport and both reduction reactions. The Adh2 reporter was cytosolic in all six atlas conditions. The mitochondrial map classified both Adh3 and Adh4 as soluble. |
| isoleucine-label | PMID:10753893; Dickinson et al. (2000), Fig. 1, p. 10938, wild-type Results and Fig. 2, p. 10939. | supports | Uniformly labeled isoleucine gave α-keto-β-methylvalerate, α-methylbutyrate and 2-methylbutanol labeled at every position. The authors identified a labeled leucine contaminant in the feed. The alternate routes share the keto acid. |
| isoleucine-genetics | PMID:10753893; Table I, p. 10938, and Table II, p. 10940, genotypes and paired GC-MS columns by carbon source. | supports | YSH5.127.-17C, JRD815–6.1 and 56.9.2 yielded 396, 145 and 0 µg/mL 2-methylbutanol on ethanol. The three PDC genes were disrupted in all three strains. The remaining two carry additional disruptions in YDL080c alone or YDL080c and YDR380w. |
| alcohol-panel | PMID:12499363; Dickinson et al. (2003), Table I, p. 8029, Table IV, p. 8033, and first paragraph on p. 8034. | context_only | The measured product in Table IV is isoamyl alcohol from leucine. Other single amino acid results were grouped in the text. The authors could not recover a haploid defective in all six genes. The table cannot resolve an individual isoleucine reductase or donor. |
| primary | PMID:12210903; Wiley ten-page version of record, printed pp. 1088–1093. Recombinant purification, Table 2 kinetics, Table 3 comparison and Table 4 cell extracts. | supports | S150-2B Ypr1p expressed as an N-terminal His-tagged protein in E. coli reduced the aldehyde. Deleting YPR1 reduced extract activity by 48.4% at 1 mM aldehyde and pH 6.6. |
| adh6-adh7 | PMID:11742541, PMID:12423374, hdl:10803/3550; Institutional thesis containing both published articles, PDF pp. 54 and 80, Table 2 of each. Chapter IV pp. 95–96 and Figure 10. | supports | Adh6 and Adh7 had relative NADPH-dependent reduction rates of 92% and 89% with 2-methylbutanal in the two assays. The native adh6 deletion comparison gave similar volatile profiles. |
| bat-kinetics | PMID:35699439; NCBI original JATS, Materials and Methods, recombinant BCAT purification and enzyme assay, Table 2 (Ile rows). | supports | The truncated Bat1 reference construct and full-length Bat2 each showed isoleucine turnover with apparent Km of 0.220 and 0.119 mM, respectively. |
| adh1-oxidation | PMID:8463307; Printed p. 7796, Table V, Sc I row, highest tested concentrations panel and footnote a. | supports | WT Adh1 had no measurable oxidation of (S)- or racemic 2-methyl-1-butanol up to 100 mM. The assay used NAD+. |
| source-definition | GO:0032018, RHEA:84375, RHEA:84377; Rhea release 142 original RDF, reaction direction table, five native chemical components. GO release 2026-07-26 cross-reference and separate ChEBI 255 replay. | supports | The approved family specifies the exact substrates, products and coefficients of the NADPH-dependent activity. The direction reverses the alcohol oxidation equation. |
| ypr1-identity | UniProtKB:Q12458; Reviewed UniProt release entry 186, full JSON, gene and organism, catalytic activity, evidence and phenotype. | supports | S288c YPR1 is linked to the Ford and Ellis activity assay. The physiological direction has separately graded evidence. |
| gre2-reference | UniProtKB:Q12068; Reviewed entry 178, taxon 559292, locus YOL151W, SGD:S000005511 and cross-references. EMBL Z48239 ProteinId CAA88277.1 is the counterpart of CAA88277 in grant Table 1. | supports | GRE2 maps to the S288C reference product with 342 amino acids. The source-specific substrate measurements are separate primary evidence. This gene-list join does not identify the preparation used in Figure 30. |
| patent-adh1-forward | google.patent:US9080188B2; Original issued PDF, sheet 28 of 78, Figure 27, three bars, Figure 27 description and Example 7. | supports | S. cerevisiae Adh1 showed 3 U/min/mg with 2-methylbutanal versus 15,800 with acetaldehyde and 3,800 with butyraldehyde, using the units printed on the figure. The donor, alcohol measurement and precise preparation are unspecified. |
| patent-gre2-nadph | google.patent:US9080188B2; Original issued PDF, sheet 31 of 78, Figure 30, NADPH oxidation axis and symbol labels, Table 1 protein accessions, Figure 30 description and Example 7. | supports | Figure 30 and its figure description identify Gre2. Approximately 295 mU/min was read from the 2-methylbutanal curve at 5 mM. The comparator for 3-methylbutanal was approximately 385 mU/min. The assay does not report alcohol recovery, a fitted Km or a panel-specific purification. Example 7 references Figures 30 and 31 while discussing Adh6. The figure label and the inconsistency are documented. |
| patent-adh6-kinetics | google.patent:US9080188B2; Example 7; original grant sheets 29–30, Figures 28–29. The upper Figure 28 graph is explicitly titled for the branched aldehyde, and the lower graph is titled for acetaldehyde. The brief description reverses their letter order. | supports | A yeast Adh6-overexpression extract had reported NADPH-dependent activity with 2-methylbutanal. A separate affinity-purified His-Adh6 preparation gave apparent Km values of 0.36 mM for the branched aldehyde and 0.58 mM for acetaldehyde. The purified comparison followed A340 with 0.5 mM NADPH. Figure 29B shows a higher Vmax for the branched aldehyde. |
| patent-adh7-extract | google.patent:US9080188B2; Example 7, screening of the two separate TEF-driven yeast overexpression extracts and subsequent affinity purification of Adh6. | supports | The authors specify 2-methylbutanal and NADPH for the Adh7-expressing yeast crude extract. They report no numerical rate or background subtraction for that Adh7 extract. This observation has a different preparation from the earlier purified Adh7 study. |
| pdc5-thdp-extracts | PMID:2185016; Printed pp. 617–620, Table 1b, Fig. 5 and p. 620 Discussion, “Pyruvate decarboxylase structure”. The discussion reports the ThDP comparison as data not shown. | supports | The authors compared the Pdc1 and Pdc5 activities in reciprocal-deletion yeast extracts and reported no detectable difference in apparent affinity for thiamin diphosphate. They did not give numerical ThDP values or determine bound cofactor stoichiometry. |
| bat1-identity | Entrez:856615; S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag and Gene-ref_db. Compare the reviewed protein record. | supports | BAT1 at YHR208W is the coding gene linked to SGD S000001251. The reviewed P38891 sequence entry identifies the same gene and protein. The experimental strain backgrounds differ. |
| bat2-identity | Entrez:853613; S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag and Gene-ref_db. Compare the reviewed protein record. | supports | BAT2 at YJR148W is the coding gene linked to SGD S000003909. The reviewed P47176 sequence entry identifies the same gene and protein. The experimental strain backgrounds differ. |
| adh1-identity | Entrez:854068; S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag and Gene-ref_db. Compare the reviewed protein record. | supports | ADH1 at YOL086C is the coding gene linked to SGD S000005446. The reviewed P00330 sequence entry identifies the same gene and protein. The experimental strain backgrounds differ. |
| adh3-identity | Entrez:855107; S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag and Gene-ref_db. Compare the reviewed protein record. | supports | ADH3 at YMR083W is the coding gene linked to SGD S000004688. The reviewed P07246 sequence entry identifies the same gene and protein. The experimental strain backgrounds differ. |
| adh4-identity | Entrez:852636; S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag and Gene-ref_db. Compare the reviewed protein record. | supports | ADH4 at YGL256W is the coding gene linked to SGD S000003225. The reviewed P10127 sequence entry identifies the same gene and protein. The experimental strain backgrounds differ. |
| leu3-identity | UniProtKB:P08638; Entry version 198, results[0], organism, genes[0] and uniProtKBCrossReferences at indices 20 and 23. | supports | Leu3 is the S288C protein at YLR451W, GeneID 851172 and SGD S000004443. The reference identity is independent of the constructs used in the laboratory measurements. |
| put3-identity | UniProtKB:P25502; Entry version 194, results[0], organism, genes[0] and uniProtKBCrossReferences at indices 19 and 22. | supports | Put3 is the S288C protein at YKL015W, GeneID 853854 and SGD S000001498. The reference identity is independent of the constructs used in the laboratory measurements. |
| gcn4-identity | UniProtKB:P03069; Entry version 246, results[0], organism, genes[0] and uniProtKBCrossReferences at indices 219 and 222. | supports | Gcn4 is the S288C protein at YEL009C, GeneID 856709 and SGD S000000735. The reference identity is independent of the constructs used in the laboratory measurements. |
| gln3-identity | UniProtKB:P18494; Entry version 200, results[0], organism, genes[0] and uniProtKBCrossReferences at indices 17 and 20. | supports | Gln3 is the S288C protein at YER040W, GeneID 856763 and SGD S000000842. The reference identity is independent of the constructs used in the laboratory measurements. |
| ure2-identity | UniProtKB:P23202; Entry version 221, results[0], organism, genes[0] and uniProtKBCrossReferences at indices 46 and 49. | supports | Ure2 is the S288C protein at YNL229C, GeneID 855492 and SGD S000005173. The reference identity is independent of the constructs used in the laboratory measurements. |
| zap1-identity | UniProtKB:P47043; Entry version 197, results[0], organism, genes[0] and uniProtKBCrossReferences at indices 17 and 20. | supports | Zap1 is the S288C protein at YJL056C, GeneID 853390 and SGD S000003592. The reference identity is independent of the constructs used in the laboratory measurements. |
| pdc1-d28a-sites | DOI:10.2210/pdb2vk1/pdb; 2VK1, _entity_poly, _entity_src_gen, _struct_ref_seq, _atom_site and _struct_conn. | supports | Each D28A Pdc1 chain has a magnesium ion beside thiamine diphosphate. Four further substitutions distinguish the polymer from S288C P06169. |
| pdc1-e477q-sites | DOI:10.2210/pdb2vk8/pdb; 2VK8, _entity_poly, _entity_src_gen, _struct_ref_seq, _atom_site and _struct_conn. | supports | The E477Q model also places magnesium next to thiamine diphosphate in all four chains. Three further differences from P06169 are present. |
| pdc1-preparations | PMID:19246454; Overall Structures, Table 1, variant provenance and coordinate deposit statement. | supports | The two recombinant variants support the cofactor contacts. The authors discuss possible thiazolium ring damage in the E477Q crystal. These structures cannot establish the wild-type response to isoleucine breakdown products. |
| pdc-template | PMID:10651824; pp. 862–863, purification and structure refinement. | supports | For the WS34/70 preparation the authors adjusted a Pdc1 template to the density without the sequence of the source gene. |
| pdc-sample | DOI:10.2210/pdb1qpb/pdb; 1QPB, _entity_src_nat, _struct_ref, _struct_ref_seq_dif and _pdbx_nonpoly_scheme. | supports | The two chains of the brewer’s yeast enzyme are from S. pastorianus. Alignment to P06169 cannot establish the preparation as S288C Pdc1. |
| adh1-zinc-sites | DOI:10.2210/pdb4w6z/pdb; 4W6Z, _entity_src_gen, _struct_ref_seq, _atom_site and _struct_conn, chains A–D. | supports | The YEP13 yeast construct matches residues 2–348 of P00330. Zinc 401 has a trifluoroethanol contact in two chains and a Glu67 contact in the other two. Zinc 402 has four cysteine ligands in each chain. These contacts do not establish aldehyde specificity. |
| adh4-annotation | UniProtKB:P10127; Version 194, comments[3].cofactors[0–1] and note.texts[0]. | supports | Both metal annotations cite the same article. The note limits the iron proposal to a possible alternative under zinc limitation. |
| adh4-metal-comparison | PMID:3282541; Europe PMC MED record, resultList.result[0].abstractText, sentences 1–3 and final sentence. | supports | Zinc activated the purified, overexpressed yeast Adh4 preparation. Ferrous ions did not activate it. The abstract leaves metal occupancy in zinc-limited cells unresolved. |
| adh-zinc-response | PMID:17139254; pp. 5727–5733, Figs. 1–7, strain comparisons and Discussion. | supports | In zinc-limited cells Zap1 supports repression of ADH1 and ADH3 and induction of ADH4. ADH1 promoter changes and the tagged Zap1 chromatin comparison support the ZRR1 mechanism. Disrupting ZAP1 relieved repression of ADH3 RNA while Adh3-HA remained low. The paper proposes iron binding by Adh4 as one possible explanation for induction. |
| bat-growth | PMID:21267457; Tables 2 and 4, CLA1-2 and CLA31–33, glucose and isoleucine as the nitrogen source. See also the RNA and fluorescence methods. | supports | Relative growth on isoleucine was 100, 88, 52 and 0 percent for wild type, bat1, bat2 and the double deletion. Growth phenotypes cannot assign a compartmental flux. |
| bat-fluorescence | DOI:10.1371/journal.pone.0016099; Original PDF of PMID 21267457, pp. 5 and 7, Figs. 2A–D and 3C. | supports | Bat1-yECitrine colocalized with mitochondrial staining. Bat2-yECitrine gave diffuse fluorescence. BAT2 RNA was stronger on isoleucine than with ammonium or glutamine. The label of 2 cannot be read as a fold change over the zero printed under ammonium. |
| bat-gfp | PMID:29850466; Table 1, Fig. 2B and microscopy methods, pp. 295 and 297–299. | supports | Full-length Bat1-yeGFP and Bat2-yeGFP in BY4741 gave mitochondrial and diffuse fluorescence, respectively. The altered targeting sequences were separate controls. |
| bat-lysine | PMID:26659116; Fig. 4A and C, p. 7. Plasmid construction, p. 16. | supports | The plasmid controls support separate BAT1 and BAT2 gene products. Substitutions at Lys219 or Lys202 impaired complementation. Some protein signals differed and the experiment did not measure PLP binding. |
| bat-fractions | PMID:8798704; pp. 24459–24463, Figs. 2–6 and Discussion. | supports | Protease protection, disruption and fractionation support soluble matrix Bat1 and a postmitochondrial Bat2 band. The cleavage position after residue 16 is inferred. The transaminase measurements concerned amino acid synthesis. The authors proposed metabolite exchange without measuring transport. |
| bat-purified | PMID:35699439; Table 2, Ile substrate, wild-type rows and footnote. See construct, purification and BCAT methods. | supports | In the catabolic direction the apparent Km for isoleucine was 0.220 mM with truncated Bat1 and 0.119 mM with full-length Bat2. PLP was supplied. The listed reagents and the supplement resolve conflicting statements about the optical signal. |
| bat-readout | DOI:10.1128/aem.00557-22.1; Supplement pp. 9, 12 and 13, Figs. S2, S5 and S6. | supports | The purified ΔN16 Bat1 and full-length Bat2 preparations are distinct from the variants. The GDH loop in Fig. S6 measures glutamate release through NADH formation. Fig. S2 illustrates a human BCAT. |
| bat-transcription | PMID:28912343; Table 1 and Figs. 2, 4–5 and 7–8, RNA, promoter substitutions and tagged regulators. The individual figures are bound in the source register. | supports | On mixed branched-chain amino acids BAT2 RNA fell from 1.0 to 0.15 in gln3Δ, despite a contrary statement in Results. Changing its GATA site lowered the signal to 0.25. Put3 also supported BAT2. Leu3 promoted BAT1, while Gcn4 contributed to BAT2 derepression on glutamine in cells lacking LEU3. Ure2 comparisons depend on strain context. |
| carrier-comparison | PMID:18682385; pp. 28445–28448 and 28452, Figs. 2, 4 and 9. Compare internal substrates with external inhibitors. | supports | The assay found little sulfate uptake with internal ketomethylvalerate. The stereochemistry of that material is unspecified. The result does not establish transfer of the specific isoleucine keto acid. |
| tagged-yeast-atlas | PMID:24150937; Sheet1, A, B, F, K, P, U, V and AA. Rows 15, 49, 182, 207, 524, 614, 1041, 3519 and 4526. | supports | Pdc6 scored nuclear in all six columns despite the independent cytoplasmic annotation. Bat1 and Bat2 were below threshold in the control and scored cytosolic in three stresses. These data do not localize catalysis. |
| tag-design | DOI:10.1093/nar/gkt933; Advance access p. 1, description of the yeast GFP library. | supports | The atlas uses C-terminal GFP tags with the proteins expressed from their own promoters. |
| atlas-threshold | DOI:10.1083/jcb.201301120; pp. 847–848, image analysis and autofluorescence. | supports | The study reports manual localization calls, a condition-specific fluorescence threshold and exceptions for localized signals. A call below threshold cannot establish absence from a compartment. |
| keto-acid-assay | DOI:10.1128/AEM.01675-12; pp. 7539–7545, Tables 1, 3 and 5, Fig. 4 and the coupled aldehyde assay. | supports | The three PDC extracts were unsaturated with the isoleucine keto acid. The ARO10 extract gave a fitted Km of 4.7 mM. Tables 1 and 5 identify IMZ030 with PDC1 and IMZ031 with PDC6. The plot caption interchanges the strains. |
| adh-genetics | PMID:12499363; Tables I and IV and p. 8034, discussion of the six-gene comparison. | supports | The table lists isoamyl alcohol from leucine. The growth limitation attributed to ADH2 repression concerns a strain with five other genes disrupted. The ADH2 single deletion is a different comparison. Neither identifies a forward activity of purified Adh2. |
| adh1-direction | PMID:8463307; Expression and Table V, pp. 7793 and 7796, Sc I and variant rows. | supports | The purified yeast Adh1 comparator measured oxidation of the alcohol with NAD⁺. The wild-type entry was below detection up to 100 mM. The W93A variant result cannot be assigned to wild-type Adh1. |
| adh6-reduction | PMID:11742541; Larroy et al., pp. 165 and 168, activity methods and Table 2. | supports | With 1 mM 2-methylbutanal and 0.5 mM NADPH, purified Adh6 gave 92% of the cinnamaldehyde rate. The separate oxidation assay used NADP⁺. |
| adh7-reduction | PMID:12423374; Larroy et al., pp. 5739 and 5743–5744, activity methods and Table 2. | supports | With 1 mM 2-methylbutanal and 0.2 mM NADPH, purified Adh7 gave 89% of the cinnamaldehyde rate. The separate oxidation assay used NADP⁺. |
| adh6-zinc-pair | DOI:10.2210/pdb1piw/pdb; 1PIW, _entity_poly, _entity_src_gen, _atom_site and _struct_conn, chains A and B. | supports | Both yeast Adh6 chains model the same two zinc sites. The NAP coordinate sets have different occupancies, with 0.20 at every modeled atom in H and 0.01 at nine atoms in E. |
| adh6-zinc-single | DOI:10.2210/pdb1ps0/pdb; 1PS0, _struct_ref_seq, _atom_site and _struct_conn, chain A, metalc1–metalc7. | supports | The second deposit from the same study matches all 360 residues of Q04894. It shows the same seven zinc contacts. The NAP in D is modeled at full occupancy. |
| ile-mixed-diet | PMID:28115380; Materials and Methods, Yeast strain, fermentation conditions, and sampling. Results, Fig. 4B, Fig. 6D and text on proteinogenic amino acids. | supports | In strain EC1118 supplied with several nitrogen sources, ¹³C₆-L-isoleucine tracked entry of the supplied carbon skeleton into protein. The labeled fraction of protein isoleucine fell from 34% to 19% over growth. This fraction has protein isoleucine as its denominator. |
| ile-direct-recovery | PMID:28115380; Results, Fates of aliphatic amino acids consumed during the growth phase, paragraphs on direct recovery and missing label. Fig. 6D,F. | supports | At the end of growth the authors recovered 51% of consumed isoleucine directly in protein. They propose that some of the remaining carbon could reach amyl alcohol or related products. The unrecovered share does not give an alcohol yield. |
| ile-amyl-alcohol-limit | PMID:28115380; Results, Fates of aliphatic amino acids consumed during the growth phase, opening paragraph. See also Fig. 6 legend. | supports | The authors report amyl alcohol below 1 µM in EC1118, with data not shown. They excluded it from the quantitative analysis. Their measured labeling of isoamyl alcohol is a different readout and cannot quantify this isoleucine branch. |
| ile-model-pools | BiGG:iMM904; #/metabolites/638, #/metabolites/642, #/metabolites/644, #/metabolites/649, #/compartments/c, #/compartments/e, #/compartments/m, #/compartments/v | supports | The cytosolic, extracellular, mitochondrial and vacuolar ile__L entries specify L-isoleucine, C6H13NO2 and charge zero. Their ChEBI lists include CHEBI:58045. This is the zwitterion used for the balanced material edges. |
| ile-model-bat2 | BiGG:iMM904; #/reactions/992, #/genes/632, #/metabolites/638, #/metabolites/232, #/metabolites/137, #/metabolites/624 | supports | ILETA assigns reversible cytosolic transamination to YJR148W (BAT2, S000003909). In the catabolic orientation one L-isoleucine and one 2-oxoglutarate yield one (S)-3-methyl-2-oxopentanoate and one L-glutamate. |
| ile-model-bat1 | BiGG:iMM904; #/reactions/993, #/genes/634, #/metabolites/644, #/metabolites/234, #/metabolites/142, #/metabolites/627 | supports | ILETAm assigns the same reversible chemistry in mitochondria to YHR208W (BAT1, S000001251). The positive orientation yields 3mop_m and glutamate from isoleucine and 2-oxoglutarate, one of each. The bounds also permit isoleucine synthesis. |
| ile-model-export | BiGG:iMM904; #/reactions/284, #/metabolites/137, #/metabolites/142 | supports | 3MOPtm is labeled mitochondrial diffusion. The stored equation takes one 3mop_c to one 3mop_m. Bounds of −999999 and 999999 permit the reverse leg, export to the cytosol. The gene rule is empty. The equation does not demonstrate diffusion or identify a carrier. |
| ile-model-keto-acid | BiGG:iMM904; #/metabolites/137, #/metabolites/142 | supports | Both 3mop_c and 3mop_m name (S)-3-methyl-2-oxopentanoate and specify C6H9O3 at charge −1. Each includes CHEBI:35146 and InChIKey JVQYSWDUAOAHFM-BYPYZUCNSA-M. The model distinguishes the two pools by compartment. |
| ile-model-amino-acid | BiGG:iMM904; #/reactions/892, #/metabolites/638, #/metabolites/644 | supports | ILEtmi allows mitochondrial L-isoleucine to enter the cytosol and has a zero lower bound. Its substrate is the amino acid. Only the separate reaction 3MOPtm moves the corresponding keto acid between these compartments. |
| ile-model-pdc | BiGG:iMM904; #/reactions/252, #/metabolites/137, #/metabolites/657, #/metabolites/13, #/metabolites/387 / #/reactions/252, #/genes/84, #/genes/95, #/genes/88, #/genes/79, #/genes/92 | supports | 3MOPDC consumes one cytosolic 3mop and one proton. It produces one cytosolic 2mbald and one CO₂. The model permits only this orientation and links the reaction to RHEA:21108 and its direction entries. The 3MOPDC rule lists PDC1, THI3, PDC5, PDC6 and ARO10 as alternatives. This gene rule makes no distinction between a positive enzyme assay and a candidate based on other evidence. |
| ile-model-aldehyde | BiGG:iMM904; #/metabolites/13, #/metabolites/15, #/metabolites/16, #/metabolites/18 | supports | 2mbald_c and 2mbald_m describe the same neutral aldehyde, C5H10O, with CHEBI:16182 among the cross-references. The two 2mbtoh entries for the alcohol have C5H12O and CHEBI:48945. The InChIKeys do not distinguish enantiomers. |
| ile-model-cytosolic-nadh | BiGG:iMM904; #/reactions/89, #/metabolites/13, #/metabolites/16, #/metabolites/657, #/metabolites/847, #/metabolites/860 / #/reactions/89, #/genes/18, #/genes/13, #/genes/8, #/genes/17, #/genes/3 | supports | ALCD22xi consumes cytosolic 2-methylbutanal, NADH and H⁺ and produces 2-methylbutanol and NAD⁺. All coefficients are one. Despite the dehydrogenase name the lower bound is zero and the allowed flux is reduction. The cytosolic ALCD22xi gene rule lists ADH5, ADH2, SFA1, ADH4 and ADH1 as alternatives. It assigns YGL256W (ADH4, S000003225) to the cytosolic equation. The model compartment is separate from an observation of protein localization. |
| ile-model-matrix-nadh | BiGG:iMM904; #/reactions/90, #/genes/25, #/metabolites/15, #/metabolites/18, #/metabolites/668, #/metabolites/848, #/metabolites/862 | supports | ALCD22xim assigns the mitochondrial reaction to YMR083W (ADH3, S000004688). One aldehyde, one NADH and one H⁺ yield one alcohol and one oxidized dinucleotide. The model does not establish aldehyde access to Adh3. |
| ile-model-ald-transfer | BiGG:iMM904; #/reactions/19, #/metabolites/13, #/metabolites/15 | supports | 2MBALDtm takes one cytosolic 2-methylbutanal to the mitochondrial pool. Both directions are permitted by the bounds. This transport reaction has an empty gene rule and supplies no permeability measurement. |
| ile-model-nadph | BiGG:iMM904; #/reactions/92, #/metabolites/13, #/metabolites/16, #/metabolites/657, #/metabolites/871, #/metabolites/883 / #/reactions/92, #/genes/1, #/genes/26, #/genes/27 | supports | ALCD22yi uses one cytosolic 2-methylbutanal, one NADPH and one H⁺ to produce one 2-methylbutanol and one NADP⁺. The reaction bounds permit the reductive orientation. The ALCD22yi alternatives are YDR368W (YPR1), YMR318C (ADH6) and YBR036C (CSG2). The third locus is distinct from YCR105W (ADH7). Model membership alone cannot establish Csg2 activity or exclude Adh7. |
| ile-model-protons | BiGG:iMM904; #/metabolites/657, #/metabolites/660, #/metabolites/668, #/metabolites/674 | supports | h_c, h_e, h_m and h_v all specify H with charge +1 and include CHEBI:15378 among the ChEBI cross-references. The suffixes identify four compartments. |
| ile-matrix-reverse | PMID:8798704; Transaminase results, p. 24462, and Fig. 6, p. 24463, upper row, 2-ketomethylvalerate and pyruvate columns. | supports | The coupled assay on mitochondria from galactose-grown yeast tested the opposite direction, formation of isoleucine from 2-ketomethylvalerate. The authors report a threefold reduction for bat1 deletion. Pyruvate served as a comparison. The experiment did not track passage across membranes. |
| ile-bat-comparison | PMID:8798704; Figs. 4–5, pp. 24461–24462, MITO and SUP panels. Compare bat1 and bat2 deletion lanes and the Fas1 and Tim44 controls. | supports | Bat1 was detected in the mitochondrial fraction of wild type and the bat2 mutant. A faster cross-reacting band persisted in the postmitochondrial supernatant of the bat1 mutant and disappeared upon BAT2 deletion. The authors report recovery in the high-speed supernatant. |
| ile-oac1-control | PMID:18682385; Fig. 2A, p. 28447, KMV and NaCl bars, and Results, p. 28448. See footnote 2, p. 28445. | supports | With KMV inside reconstituted Oac1 liposomes, sulfate uptake was low and comparable to the NaCl control. The article does not specify the stereochemistry of KMV. |
| ile-pdc1-magnesium-d28a | DOI:10.2210/pdb2vk1/pdb; 2VK1 PDBx/mmCIF, _atom_site model 1. MG 601 in author chains A–D, label_asym_id F, J, N and R. | supports | The D28A model contains one MG per Pdc1 chain. Each of the four metal atoms has modeled occupancy 1.00. |
| ile-pdc1-magnesium-e477q | DOI:10.2210/pdb2vk8/pdb; 2VK8 PDBx/mmCIF, _atom_site model 1. MG 1565 in author chains A–D, label_asym_id F, I, L and O. | supports | The E477Q model contains one MG per Pdc1 chain. Each of the four metal atoms has modeled occupancy 1.00. |
| ile-pdc1-thdp-d28a | DOI:10.2210/pdb2vk1/pdb; 2VK1 PDBx/mmCIF, _atom_site model 1. TPP 600 in author chains A–D, label_asym_id E, I, M and Q. | supports | Each chain has one 26-atom TPP model. All 104 TPP atom records have occupancy 1.00. |
| ile-pdc1-thdp-e477q | DOI:10.2210/pdb2vk8/pdb; 2VK8 PDBx/mmCIF, _atom_site model 1. TPP 1564, label_asym_id E, H, K and N. C2 atom IDs 17303, 17336, 17369 and 17402. | supports | One 26-atom TPP is modeled per chain. Occupancy of C2 is 0.06, 0.05, 0.03 and 0.09 in chains A–D, respectively. The other TPP atoms have occupancy 1.00. This local difference cannot be read as loss of the entire cofactor. |
| ile-adh1-zinc-count | DOI:10.2210/pdb4w6z/pdb; 4W6Z PDBx/mmCIF, _atom_site model 1. ZN 401 and ZN 402 in author chains A–D, label_asym_id E/F, I/J, L/M and P/Q. | supports | There are eight zinc atoms at modeled occupancy 1.00 across four Adh1 chains. The coefficient counts two sites per chain. |
| ile-adh6-zinc-count-a | DOI:10.2210/pdb1piw/pdb; 1PIW PDBx/mmCIF, _atom_site model 1. ZN 1501 and ZN 1502 in author chains A and B, label_asym_id C/D and F/G. | supports | The deposited dimer contains four zinc atoms, two per modeled chain with occupancy 1.00. The variable occupancies of the dinucleotide atoms do not apply to zinc. |
| ile-adh6-zinc-count-b | DOI:10.2210/pdb1ps0/pdb; 1PS0 PDBx/mmCIF, _atom_site model 1. ZN 1501 and ZN 1502 in author chain A, label_asym_id B and C. | supports | The asymmetric unit contains one modeled Adh6 chain and two zinc atoms. Both zinc atoms have occupancy 1.00. |
| ile-adh4-metal-source | PMID:3282541; resultList.result[0].abstractText, sentences 1–3. | supports | The authors describe a 2μ-based multicopy vector, elevated production of the yeast ADH4 product and purification of a dimeric enzyme. |
| ile-keto-transport | BiGG:3MOPtm; #/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction | supports | 3MOPtm assigns −1 to cytosolic 3mop and +1 to mitochondrial 3mop. Both metabolites are named (S)-3-methyl-2-oxopentanoate. Export uses the reverse of this displayed orientation. |
| ile-aldehyde-transport | BiGG:2MBALDtm; #/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction | supports | 2MBALDtm assigns −1 to cytosolic 2mbald and +1 to mitochondrial 2mbald. Both entries describe 2-methylbutyraldehyde with formula C5H10O. The model list includes S. cerevisiae S288C. |
| ile-permease-equation | BiGG:ILEt2r; #/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction / #/bigg_id, #/old_identifiers, #/metabolites | supports | ILEt2r puts one extracellular L-isoleucine and proton on one side and one of each in cytosol on the other. The S288C model is listed. This entry assigns the material balance and compartments. ILEt6 occurs in the historical identifier list for ILEt2r. The current ILEt2r object uses e and c. Joining solely on the old identifier would conflate plasma membrane symport with a separate vacuolar reaction. |
| ile-permease-rule | BiGG:iMM904; #/reactions/996, #/genes/24, #/genes/28, #/genes/29, #/genes/364, #/genes/366 | supports | ILEt2r permits either direction. Inward transport brings one external L-isoleucine and one proton into the cytosol. The rule lists TAT1, GAP1, AGP1, BAP2 and BAP3 as alternatives. It supplies no relative contributions. |
| ile-storage-equation | BiGG:ILEt6; #/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction | supports | The current ILEt6 object joins cytosolic L-isoleucine to vacuolar L-isoleucine. It assigns one proton in the opposite direction, from vacuole to cytosol. This reaction has its own bigg_id and includes iMM904. |
| ile-storage-rule | BiGG:iMM904; #/reactions/997, #/genes/133 | supports | ILEt6 assigns YJR001W (AVT1) to vacuolar uptake of cytosolic isoleucine coupled to proton release into cytosol. The lower bound is zero. The equation assumes one exchanged proton per molecule. |
| ile-release-equation | BiGG:ILEt7; #/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction | supports | ILEt7 places one L-isoleucine and one H⁺ in the vacuole on the left, with one of each in the cytosol on the right. The universal record includes iMM904. |
| ile-release-rule | BiGG:iMM904; #/reactions/998, #/genes/136, #/genes/134 | supports | ILEt7 assigns YKL146W (AVT3) or YNL101W (AVT4) to movement of isoleucine and a proton from vacuole to cytosol. The lower bound is zero. The rule proposes alternative proteins and a one-to-one ratio. |
| ile-bap2-deletion | PMID:7495881; Europe PMC MED, #/resultList/result/0/abstractText, opening screen and uptake assay design. / Europe PMC MED, #/resultList/result/0/abstractText, comparison after BAP2 deletion. | supports | The screen used an isoleucine-dependent ilv1 cha1 strain. Subsequent uptake comparisons used a background lacking the general amino acid permease. The authors describe a chromosome II open reading frame of 609 codons. Deleting BAP2 decreased uptake of leucine, isoleucine and valine by 25–50% across the three substrates. The abstract gives no separate percentage for isoleucine. Uptake of eight other amino acids was unchanged or slightly higher. |
| ile-bap2-dosage | PMID:7495881; Europe PMC MED, #/resultList/result/0/abstractText, last two sentences on gene dosage and the altered C terminus. | supports | The extra intact copy increased isoleucine uptake by less than the 50% reported for leucine. The larger response involved replacement of the last 29 codons of the plasmid copy. It is a distinct construct and cannot set the rate for the reference protein. |
| ile-bap2-response | PMID:8606179; Europe PMC MED, #/resultList/result/0/abstractText, BAP2 reporter and leucine response. / Europe PMC MED, #/resultList/result/0/abstractText, last three sentences on uptake and the double mutant. | supports | Leucine induced the BAP2 reporter in ammonium medium. The authors saw no induction with proline as nitrogen source. The proposed Gcn4 and Leu3 sites were dispensable for this reporter response. The increase in branched-chain amino acid uptake after leucine exposure persisted in a strain lacking both GAP1 and BAP2. The paper infers an additional inducible uptake route. This comparison does not specify its protein or the isoleucine rate. |
| ile-avt-assignments | PMID:11274162; Europe PMC MED, #/resultList/result/0/abstractText, Avt1 substrate list and transport dependencies. / Europe PMC MED, #/resultList/result/0/abstractText, efflux assignments for Avt3, Avt4 and Avt6. | supports | The authors include isoleucine among the large neutral amino acids requiring Avt1 for vacuolar uptake. They report ATP dependence and sensitivity to nigericin for Avt1 transport. The authors associate Avt3 and Avt4 with release of tyrosine and other large neutral amino acids. The abstract names isoleucine in the Avt1 uptake list. It assigns aspartate and glutamate efflux to Avt6. |
| ile-avt1-uptake | PMID:25747199; Europe PMC MED, #/resultList/result/0/abstractText, exporter mutant, uptake and inhibition. / Europe PMC MED, #/resultList/result/0/abstractText, vesicle acidification and concluding interpretation. | supports | The AVT exporter mutant lost ATP-dependent vacuolar isoleucine uptake when AVT1 was also deleted. The uptake was sensitive to concanamycin A and a protonophore. Isoleucine reduced vesicle acidification in an Avt1-dependent manner. The authors infer exchange of amino acid and proton from this response and the transport and compartment measurements. |
| ile-avt1-background | DOI:10.1080/09168451.2014.998621; Strain table and Fig. 2, pp. 783–785. Indexed lines 288–299, 352–366 and 535–540. | supports | STY3828 lacks AVT3 and AVT4. STY4109 also lacks AVT1. Both derive from STY3807, an X2180-1B derivative. The isoleucine uptake detected with STY3828 vacuolar vesicles disappeared in STY4109. |
| ile-avt1-localization | DOI:10.1080/09168451.2014.998621; Fig. 1C and localization paragraph, pp. 783–784. Indexed lines 389–394 continued at 328–329. | supports | In cells lacking AVT1, AVT3 and AVT4, a GFP fusion to the amino terminus of Avt1 under the ADH promoter overlapped FM4-64 at the vacuolar membrane. This fusion and the proteins assayed in vesicles are separate comparisons. |
| ile-avt1-capacity | DOI:10.1080/09168451.2014.998621; Fig. 3A–B, p. 785. Indexed lines 397–411 and 524–534. | supports | The authors compared vacuolar vesicles from the triple deletion with pGPD-AVT1, pADH-AVT1 or empty vector. The two AVT1 expression contexts gave different maximum velocities and similar apparent isoleucine Km values. |
| ile-avt1-apparent-constants | DOI:10.1080/09168451.2014.998621; Fig. 3B, p. 785. Indexed table entries at lines 499–509 and parameter key at 532–534. | supports | For pGPD-AVT1 and pADH-AVT1 respectively, the apparent Km values were 0.9 ± 0.2 and 0.8 ± 0.1 mM. The corresponding Vmax values were 193.7 ± 33.5 and 76.1 ± 18.4 nmol/min/mg protein. The denominator is vesicle protein. |
| ile-avt1-coupling | DOI:10.1080/09168451.2014.998621; Figs. 4 and 5A–B and accompanying results, pp. 785–786. Indexed lines 412–414, 550–556, 589–599 and 627–631. | supports | Concanamycin A, CCCP and nigericin inhibited uptake. Valinomycin had little effect. Isoleucine relieved quinacrine quenching in pGPD-AVT1 vesicles with little effect in vector controls. The authors infer proton exchange and explicitly leave its ratio to amino acid movement unresolved. |
| ile-avt1-competition | DOI:10.1080/09168451.2014.998621; Fig. 6 and nearby Results, pp. 786–787. Indexed lines 638–644 and 732–737. | supports | Histidine competed with isoleucine uptake. The authors report a Ki of 0.6 ± 0.1 mM for histidine. This comparison concerns inhibition of transport and supplies no rate for Bat2. |
| ile-avt1-partition | DOI:10.1080/09168451.2014.998621; Fig. 7A–B, pp. 786–787. Indexed lines 668–701, 817–822 and 862–885. | supports | The vacuolar fraction contained more isoleucine in avt3Δ avt4Δ cells and less on additional loss of AVT1. Increased AVT1 expression raised the vacuolar isoleucine content in both wild type and the double mutant. These pool measurements do not resolve individual export rates. |
| ile-avt34-precedent | DOI:10.1080/09168451.2014.998621; Results around Figs. 1 and 2, p. 784, citation 12. Indexed lines 329–344. | supports | The authors interpret the earlier increase in vesicle uptake after loss of AVT3 or AVT4 as evidence for an opposing efflux. They distinguish this earlier inference from the direct uptake comparison in Fig. 2. |
| ile-vacuole-proportion | PMID:22972345; Advance publication 120372-1 to 120372-2, Table 1, Ile row and notes a–e. | supports | In BY4741, the authors placed 33.3% of total free isoleucine in the vacuolar fraction. They estimated 2.01 mM in the vacuole and 0.78 mM in the cytosol using assumed volumes and subtraction. The ratio of 2.58 is a concentration ratio, separate from the amount fraction. |
| ile-vma-pool | PMID:22972345; Advance publication 120372-2, Table 2, Ile row, strain key and units. | supports | Vacuolar isoleucine was 7.3 ± 0.5 in BY4741 and 14.6 ± 0.3 in the vma1Δ strain, in nmol per 5 × 10⁸ cells. The reported pool increased despite loss of a V-ATPase subunit. The sizes of the pools alone cannot quantify uptake or export. |
| ile-release-setup | PMID:22972345; Advance publication 120372-3, Fig. 1, lower right Ile panel, legend and results. See assay description on 120372-2. | supports | The isoleucine test used vesicles from STY3827 lacking AVT1 to limit reuptake. The other panels used X2180-1B. The readout was retained ¹⁴C relative to preloaded vesicles at time zero. The authors report means and SD from three independent experiments. |
| ile-release-retention | PMID:22972345; Advance publication 120372-3, Fig. 1 Ile, points at 4 min. Compare open and closed circles and open triangles. | supports | The graph shows approximately 30% of the preloaded label remaining with ATP and about 90% without ATP. Adding CCCP with ATP largely suppressed the decrease. These are visual estimates. The experiment measures net loss from vesicles without distinguishing the export proteins. |
| ile-release-interpretation | PMID:22972345; Advance publication 120372-3, last paragraph before Acknowledgments, spanning both columns. | supports | The authors interpret release as likely driven by the proton gradient. They report inhibition by concanamycin A with data not shown. ATP dependence of net release does not establish direct ATP hydrolysis by the transporter or the number of accompanying protons. |
| ile-atlas-tag | DOI:10.1093/nar/gkt933; Advance access p. 1, Introduction, right column, GFP library paragraph. | supports | The atlas used a yeast collection expressing proteins under their natural promoters with GFP at the C terminus. |
| ile-atlas-threshold | DOI:10.1083/jcb.201301120; Image analysis, p. 847, and Detection of autofluorescence, p. 848. | supports | The authors manually classified localization. They used a condition-specific threshold based on the untagged mean plus 2.58 standard deviations and describe exceptions for localized signals other than cytosolic or ambiguous calls. |
| ile-bap2-gene | Entrez:852360; Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version. | supports | NCBI Gene assigns BAP2 (YBR068C, SGD S000000272) to S. cerevisiae S288C, taxon 559292. It lists transcript NM_001178416.4 and protein NP_009624.4. Its Swiss-Prot cross-reference is P38084. |
| ile-bap2-sequence | UniProtKB:P38084; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/18, #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/3 | supports | The S288C BAP2 entry links YBR068C to GeneID 852360, SGD S000000272 and RefSeq NP_009624.4 on NM_001178416.4. The reviewed protein has 609 residues. |
| ile-bap2-membrane | UniProtKB:P38084; #/comments/2/subcellularLocations/0, #/uniProtKBCrossReferences/35 | supports | UniProtKB assigns Bap2 to the cell membrane as a multipass protein and cites PMID 14562095. The SGD cross-reference assigns plasma membrane GO:0005886 by direct assay. |
| ile-bap2-reporter | PMID:24150937; Sheet1, row 5144, A, B, F, K, P, U, V and AA. Compare row 1. | supports | For YBR068C (BAP2), the control, Pup2-DAmP and MA3 entries are below threshold. DTT, peroxide and starvation each have a cytosol call for the C-terminal GFP reporter. These calls do not resolve a membrane or identify the active protein pool. |
| ile-bap2-scope | UniProtKB:P38084; #/comments/0/texts/0, #/uniProtKBCrossReferences/36, #/uniProtKBCrossReferences/40 | supports | The function comment names isoleucine, leucine and valine. The amino acid transport activity is broader. The separate plasma membrane import annotation is specific to leucine. |
| ile-avt1-gene | Entrez:853457; Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version. | supports | NCBI Gene assigns AVT1 (YJR001W, SGD S000003761) to S. cerevisiae S288C, taxon 559292. It lists transcript NM_001181658.1 and protein NP_012534.1. Its Swiss-Prot cross-reference is P47082. |
| ile-avt1-sequence | UniProtKB:P47082; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/18, #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/4 | supports | The S288C AVT1 entry links YJR001W to GeneID 853457, SGD S000003761 and RefSeq NP_012534.1 on NM_001181658.1. The reviewed protein has 602 residues. |
| ile-avt1-membrane | UniProtKB:P47082; #/comments/3/subcellularLocations/0, #/uniProtKBCrossReferences/36, #/uniProtKBCrossReferences/37 | supports | The entry assigns multipass Avt1 to the vacuolar membrane and cites PMIDs 11274162 and 25747199. Its location terms include GO:0000329 and GO:0005774. |
| ile-avt1-reporter | PMID:24150937; Sheet1, row 2073, A, B, F, K, P, U, V and AA. Compare row 1. | supports | For YJR001W (AVT1), the control, Pup2-DAmP and MA3 entries are below threshold. DTT, peroxide and starvation each have a cytosol call for the C-terminal GFP reporter. These calls do not resolve a membrane or identify the active protein pool. |
| ile-avt1-scope | UniProtKB:P47082; #/comments/0/texts/0, #/comments/1/reaction, #/comments/2/kineticParameters/michaelisConstants/1, #/uniProtKBCrossReferences/40 | supports | Avt1 is annotated for amino acid import into the vacuole by proton exchange. The isoleucine Km entry gives 0.8 mM and cites PMID 25747199. The RHEA:71135 cross-reference concerns histidine and sodium. It does not specify the isoleucine equation. |
| ile-avt3-gene | Entrez:853710; Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version. | supports | NCBI Gene assigns AVT3 (YKL146W, SGD S000001629) to S. cerevisiae S288C, taxon 559292. It lists transcript NM_001179712.1 and protein NP_012776.1. Its Swiss-Prot cross-reference is P36062. |
| ile-avt3-sequence | UniProtKB:P36062; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/17, #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/4 | supports | The S288C AVT3 entry links YKL146W to GeneID 853710, SGD S000001629 and RefSeq NP_012776.1 on NM_001179712.1. The reviewed protein has 692 residues. |
| ile-avt3-membrane | UniProtKB:P36062; #/comments/2/subcellularLocations/0, #/uniProtKBCrossReferences/33, #/uniProtKBCrossReferences/34 | supports | The reviewed Avt3 entry cites PMID 11274162 for the vacuolar membrane assignment. SGD assigns the fungal vacuole membrane by mutant phenotype. GO:0005774 uses a phylogenetic inference. |
| ile-avt3-reporter | PMID:24150937; Sheet1, row 3002, A, B, F, K, P, U, V and AA. Compare row 1. | supports | For YKL146W (AVT3), the control, Pup2-DAmP and MA3 entries are below threshold. DTT, peroxide and starvation each have a cytosol call for the C-terminal GFP reporter. These calls do not resolve a membrane or identify the active protein pool. |
| ile-avt3-scope | UniProtKB:P36062; #/comments/0/texts/0, #/uniProtKBCrossReferences/36, #/uniProtKBCrossReferences/38 | supports | The Avt3 function comment lists isoleucine among large neutral amino acids leaving the vacuole and cites PMID 11274162. The SGD annotations for L-isoleucine transport and vacuolar amino acid export both use mutant phenotypes. |
| ile-avt4-gene | Entrez:855622; Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version. | supports | NCBI Gene assigns AVT4 (YNL101W, SGD S000005045) to S. cerevisiae S288C, taxon 559292. It lists transcript NM_001182939.1 and protein NP_014298.1. Its Swiss-Prot cross-reference is P50944. |
| ile-avt4-sequence | UniProtKB:P50944; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/17, #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/4 | supports | The S288C AVT4 entry links YNL101W to GeneID 855622, SGD S000005045 and RefSeq NP_014298.1 on NM_001182939.1. The reviewed protein has 713 residues. |
| ile-avt4-membrane | UniProtKB:P50944; #/comments/1/subcellularLocations/0, #/uniProtKBCrossReferences/33, #/uniProtKBCrossReferences/34 | supports | The reviewed Avt4 entry cites PMID 11274162 for the vacuolar membrane assignment. SGD assigns the fungal vacuole membrane by mutant phenotype. GO:0005774 uses a phylogenetic inference. |
| ile-avt4-reporter | PMID:24150937; Sheet1, row 2687, A, B, F, K, P, U, V and AA. Compare row 1. | supports | For YNL101W (AVT4), the control, Pup2-DAmP and MA3 entries are below threshold. DTT, peroxide and starvation each have a cytosol call for the C-terminal GFP reporter. These calls do not resolve a membrane or identify the active protein pool. |
| ile-avt4-scope | UniProtKB:P50944; #/comments/0/texts/0, #/uniProtKBCrossReferences/37, #/uniProtKBCrossReferences/39 | supports | The Avt4 function comment lists isoleucine among large neutral amino acids leaving the vacuole and cites PMID 11274162. The SGD annotations for L-isoleucine transport and vacuolar amino acid export both use mutant phenotypes. |
| ile-pdc1-crystal-source | PMID:19246454; Results, Overall Structures, Table 1, acknowledgments and coordinate deposit statement. | supports | The D28A and E477Q Pdc1 models each have one thiamine diphosphate and one Mg²⁺ per modeled subunit. The authors discuss possible damage to the E477Q thiazolium ring. The crystal models do not measure cofactor occupancy in wild-type cells. |
| ile-adh4-metal-assay | PMID:3282541; resultList.result[0].abstractText, first two sentences and final sentence. | supports | The authors purified Adh4 after multicopy ADH4 expression in S. cerevisiae. Zinc activated the enzyme. Ferrous ions did not activate it in that experiment. |
| ile-adh4-iron-proposal | PMID:17139254; Discussion, p. 5733, left column, paragraph discussing Adh4 and iron. | supports | The authors distinguish the earlier purified zinc-containing enzyme from a proposed alternative in cells grown with limited zinc. They describe iron binding in the latter condition as one of several explanations for ADH4 induction. |
| ile-model-release | https://bigg.ucsd.edu/api/v2/database_version; BiGG Models database version endpoint, bigg_models_version, api_version and last_updated. | supports | The source reports BiGG Models 1.6.0, API v2, last updated 2019-10-31. The five reaction identifiers were reconciled using the signed metabolite entries and iMM904 membership. |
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
| local-adh4-entry | UniProtKB:P10127; #/genes/0, #/uniProtKBCrossReferences/19 and #/comments/7/subcellularLocations/0/location. | supports | P10127 is the ADH4 product at YGL256W, SGD S000003225. The location annotation SL-0173 gives the organelle. It does not distinguish matrix from other mitochondrial compartments. |
| local-adh3-orf | UniProtKB:P07246; #/genes/0/geneName, #/genes/0/orderedLocusNames/0 | supports | The reviewed S288C protein entry links ADH3 to YMR083W, the open reading frame scored in the localization atlas. |
| local-adh2-atlas | PMID:24150937; Sheet1, A2305 and B2305, then F, K, P, U, V and AA on row 2305. Headers in row 1. | supports | YMR303C corresponds to ADH2. The calls for control, DTT, peroxide, starvation, Pup2-DAmP and MA3 are cytosol, cytosol, cytosol, cytosol, cytosol and cytosol, respectively. |
| local-adh2-orf | UniProtKB:P00331; #/genes/0/geneName, #/genes/0/orderedLocusNames/0 | supports | The reviewed S288C protein entry links ADH2 to YMR303C, the open reading frame scored in the localization atlas. |
| local-nadph-direction | GO:0032018; GO 2026-07-26 Semantic SQL, statements with subject GO:0032018, IAO:0000115 and oio:hasDbXref RHEA:84375. | supports | The GO definition gives oxidation and an exact Rhea link. In reverse, the aldehyde, NADPH and a proton are consumed. The alcohol and NADP⁺ are formed. This equation cannot establish an NADH-dependent catalyst assignment. |
| local-solubility-repeats | https://pmc-oa-opendata.s3.amazonaws.com/PMC5561175.1/41467_2017_359_MOESM4_ESM.xlsx; Supplementary Data 2, rows 7, 679 and 998. See row 3 for ratios in S, AF, AS, BF, BS, CF, CS and DF and unique peptide counts in L, Y, AL, AY, BL, BY, CL and CY. | supports | Adh3 had 15 to 33 unique peptides in each of the eight measurements. Direction-corrected means reproduce 22.8749 after sonication and 24.6079 after carbonate. Adh4 has two defined carbonate ratios and Tat1 has one. Undefined values were omitted from the corresponding checks. |
| local-med-2937632 | https://europepmc.org/article/MED/2937632; Europe PMC MED JSON, #/resultList/result/0. See title, pmid, doi and abstractText. | supports | The abstract describes a location inside the inner membrane. The full text clarifies that the authors mean the matrix side and leave attachment open. The abstract and article report the same study. |
| local-med-10940011 | https://europepmc.org/article/MED/10940011; Europe PMC MED JSON, #/resultList/result/0. See title, pmid, doi and abstractText. | supports | The authors report residual alcohol dehydrogenase activity without ADH3 and NDI1. The substrate-specific values are in Table 6. The abstract and article report the same study. |
| local-med-2188098 | https://europepmc.org/article/MED/2188098; Europe PMC MED JSON, #/resultList/result/0. See title, pmid, doi and abstractText. | supports | The authors identify Gln25 as the start of mature wild-type Adh3. The full paper limits the direct determination to material processed in vitro. The abstract and article report the same study. |
| local-med-2943982 | https://europepmc.org/article/MED/2943982; Europe PMC MED JSON, #/resultList/result/0. See title, pmid, doi and abstractText. | supports | The authors identify the structural gene by integration and distinguish a sequence extension from the rest of the protein. The abstract and article report the same study. |
| local-med-3550419 | https://europepmc.org/article/MED/3550419; Europe PMC MED JSON, #/resultList/result/0. See title, pmid, doi and abstractText. | supports | The authors report a larger Adh3 precursor and its conversion to a smaller form in yeast. Matrix assignment in the paper uses latency and fractionation together. The abstract and article report the same study. |

## Limits And Additional Notes

- The named enantiomer of the 2-methylbutanal tested in the reductase assays was unspecified.
- The S150 extract comparison measured reductase activity. It provides no fractional estimate of the integrated flux in growing cells.
- Adh3 latency, retention, import and fractionation support a soluble matrix pool. Alkali released 95% of the antigen. Loose association with the inner membrane is possible. Neither membrane integration nor the fraction bound in vivo is established.
- The ADH3 deletion in an ndi1 background left about 28% of the latent ethanol oxidation signal in the tabulated preparation. The two strains do not identify the source of the remaining activity. The tagged reporters, modified precursors and native protein have different evidential scopes.
- The solubility and proximity scores classify relative enrichment. Missing intensities limit the comparisons. The article, supplementary tables, figures and indexed abstract of each study count as one study.
- The Adh4 classification applies to the mitochondrial preparation. A high whole-cell to mitochondrial ratio and incomplete probe controls limit its interpretation. A cytosolic pool remains possible. Neither location by itself verifies an aldehyde transfer or a reductase assignment.
- Mitochondrial keto acid export remains a model prediction. The comparator transport measurement lacks a specified stereoisomer.
- The NADPH equation establishes the roles of the aldehyde, donor, proton, alcohol and oxidized cofactor. It cannot identify an NADH-dependent enzyme.
- Bat2 supports a cytosolic route. Using a mitochondrial Bat1 product in that route would require an additional transfer. The direct NADPH measurements and a commercial NADH preparation leave the six proposed NADH-dependent enzyme assignments unresolved.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T142727Z-yeast-isoleucine-reduction-and-mitochondrial-pools
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of Isoleucine degradation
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
summary: The cytosolic route from isoleucine through Bat2 avoids the unverified export
  from the Bat1 reaction. Six NADH-dependent reductions of 2-methylbutanal lack individual
  forward confirmation. Adh3 has a soluble matrix pool. The inner membrane assignment
  remains a prediction.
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
  - path: data/pathways/isoleucine-degradation.yaml
    sha256: 29fd169f9c9c79d56e6914f71a6f13af9b5d5303cee7cb90cef13bc94de33a78
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-expression-and-mitochondrial-localization-1220-application.json
    sha256: 3457769b95c8f7dad3140e877bae65b77ea980857ff9d762d7d716183a4f306c
    role: context
  - path: reviews/structured/20261220T064742Z-yeast-isoleucine-transport-and-aldehyde-compartments/review.yaml
    sha256: ddfb49489529365c93ad111acb5bae5fdb239cab3dc0d615e3b9be05e5d818f8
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
- target_id: WikiPathways:WP178
  path: data/pathways/isoleucine-degradation.yaml
  label: Isoleucine degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoleucine-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - WikiPathways:WP178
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
  - WikiPathways:WP178
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-expression-and-mitochondrial-localization-1220/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-expression-and-mitochondrial-localization-1220/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 8208.11s (2:16:48)
  target_ids:
  - WikiPathways:WP178
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - WikiPathways:WP178
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/isoleucine-degradation.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-20T14:27:27.728749Z'
  support: supports
  snapshot_sha256: 29fd169f9c9c79d56e6914f71a6f13af9b5d5303cee7cb90cef13bc94de33a78
  summary: The record has 148 top-level edges and 101 references. Bap2 contributes
    to cellular uptake. Avt1 supports vacuolar uptake, and preloaded vesicles release
    isoleucine. Cytosolic Bat2 can supply decarboxylation. Three individual enzymes
    have forward NADPH assays. The model balances transport and both reduction reactions.
    The Adh2 reporter was cytosolic in all six atlas conditions. The mitochondrial
    map classified both Adh3 and Adh4 as soluble.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261220T064742Z-yeast-isoleucine-transport-and-aldehyde-compartments/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-20T14:27:27.728749Z'
  support: context_only
  snapshot_sha256: ddfb49489529365c93ad111acb5bae5fdb239cab3dc0d615e3b9be05e5d818f8
  summary: Keep both findings open. The compartment model identifies the untested
    transfers. The direct cytosolic route requires neither one. The three NADPH assays
    and the unidentified commercial NADH preparation have different scopes.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for WikiPathways:WP178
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
  summary: Bap2 contributes to cellular uptake. Avt1 supports vacuolar uptake, and
    preloaded vesicles release isoleucine. Cytosolic Bat2 can supply decarboxylation.
    Three individual enzymes have forward NADPH assays. The model balances transport
    and both reduction reactions. The Adh2 reporter was cytosolic in all six atlas
    conditions. The mitochondrial map classified both Adh3 and Adh4 as soluble.
- evidence_id: isoleucine-label
  kind: primary_source
  reference: PMID:10753893
  locator: Dickinson et al. (2000), Fig. 1, p. 10938, wild-type Results and Fig. 2,
    p. 10939.
  snapshot_sha256: 18fea32084ff63f7ed1d919aabc05c5155d2626e662b17a89636bb1e54051378
  summary: Uniformly labeled isoleucine gave α-keto-β-methylvalerate, α-methylbutyrate
    and 2-methylbutanol labeled at every position. The authors identified a labeled
    leucine contaminant in the feed. The alternate routes share the keto acid.
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: supports
- evidence_id: isoleucine-genetics
  kind: primary_source
  reference: PMID:10753893
  locator: Table I, p. 10938, and Table II, p. 10940, genotypes and paired GC-MS columns
    by carbon source.
  snapshot_sha256: 18fea32084ff63f7ed1d919aabc05c5155d2626e662b17a89636bb1e54051378
  summary: YSH5.127.-17C, JRD815–6.1 and 56.9.2 yielded 396, 145 and 0 µg/mL 2-methylbutanol
    on ethanol. The three PDC genes were disrupted in all three strains. The remaining
    two carry additional disruptions in YDL080c alone or YDL080c and YDR380w.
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
    a haploid defective in all six genes. The table cannot resolve an individual isoleucine
    reductase or donor.
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: context_only
- evidence_id: primary
  kind: primary_source
  reference: PMID:12210903
  locator: Wiley ten-page version of record, printed pp. 1088–1093. Recombinant purification,
    Table 2 kinetics, Table 3 comparison and Table 4 cell extracts.
  support: supports
  snapshot_sha256: c12add99baf101b2c8851fbae5dc4e5d6c2e177496608c72f30d8b220ce605e5
  summary: S150-2B Ypr1p expressed as an N-terminal His-tagged protein in E. coli
    reduced the aldehyde. Deleting YPR1 reduced extract activity by 48.4% at 1 mM
    aldehyde and pH 6.6.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: adh6-adh7
  kind: primary_source
  reference: PMID:11742541, PMID:12423374, hdl:10803/3550
  locator: Institutional thesis containing both published articles, PDF pp. 54 and
    80, Table 2 of each. Chapter IV pp. 95–96 and Figure 10.
  support: supports
  snapshot_sha256: 4a31cce3a2cf89eaa20666e01b71be7a909479837236b49a1ab0f0f9876a35c2
  summary: Adh6 and Adh7 had relative NADPH-dependent reduction rates of 92% and 89%
    with 2-methylbutanal in the two assays. The native adh6 deletion comparison gave
    similar volatile profiles.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: bat-kinetics
  kind: primary_source
  reference: PMID:35699439
  locator: NCBI original JATS, Materials and Methods, recombinant BCAT purification
    and enzyme assay, Table 2 (Ile rows).
  support: supports
  snapshot_sha256: 6dceeda8084a8af854ba294f894bedb578a35ed52702f1c947b4d4f7e51bd042
  summary: The truncated Bat1 reference construct and full-length Bat2 each showed
    isoleucine turnover with apparent Km of 0.220 and 0.119 mM, respectively.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: adh1-oxidation
  kind: primary_source
  reference: PMID:8463307
  locator: Printed p. 7796, Table V, Sc I row, highest tested concentrations panel
    and footnote a.
  support: supports
  snapshot_sha256: ccd1e391c8accaf925680a14b3d872b3b3487ce0c6e0f1abec66221e19bf27a2
  summary: WT Adh1 had no measurable oxidation of (S)- or racemic 2-methyl-1-butanol
    up to 100 mM. The assay used NAD+.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: source-definition
  kind: database
  reference: GO:0032018, RHEA:84375, RHEA:84377
  locator: Rhea release 142 original RDF, reaction direction table, five native chemical
    components. GO release 2026-07-26 cross-reference and separate ChEBI 255 replay.
  support: supports
  snapshot_sha256: 7b0718ee37ebb0f4e0d5f36e10cbe02a9b50c69b2774675b34355b0836310d87
  summary: The approved family specifies the exact substrates, products and coefficients
    of the NADPH-dependent activity. The direction reverses the alcohol oxidation
    equation.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ypr1-identity
  kind: database
  reference: UniProtKB:Q12458
  locator: Reviewed UniProt release entry 186, full JSON, gene and organism, catalytic
    activity, evidence and phenotype.
  support: supports
  snapshot_sha256: 09264ba29cf70f69ef0566f4a7b5fc05a7b5fa3e56f1b57482efc805aae4b20c
  summary: S288c YPR1 is linked to the Ford and Ellis activity assay. The physiological
    direction has separately graded evidence.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: gre2-reference
  kind: database
  reference: UniProtKB:Q12068
  locator: Reviewed entry 178, taxon 559292, locus YOL151W, SGD:S000005511 and cross-references.
    EMBL Z48239 ProteinId CAA88277.1 is the counterpart of CAA88277 in grant Table
    1.
  support: supports
  snapshot_sha256: 6fd4b20e980363ab0645ff8d83a9fa9d5c529312ffc0dd3e666c17c504f57d88
  summary: GRE2 maps to the S288C reference product with 342 amino acids. The source-specific
    substrate measurements are separate primary evidence. This gene-list join does
    not identify the preparation used in Figure 30.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: patent-adh1-forward
  kind: primary_source
  reference: google.patent:US9080188B2
  locator: Original issued PDF, sheet 28 of 78, Figure 27, three bars, Figure 27 description
    and Example 7.
  support: supports
  snapshot_sha256: ef0f9b33dea67b57db68cacd710ed8a6f33a875d5882f3c67e8719af7e75a818
  summary: S. cerevisiae Adh1 showed 3 U/min/mg with 2-methylbutanal versus 15,800
    with acetaldehyde and 3,800 with butyraldehyde, using the units printed on the
    figure. The donor, alcohol measurement and precise preparation are unspecified.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: patent-gre2-nadph
  kind: primary_source
  reference: google.patent:US9080188B2
  locator: Original issued PDF, sheet 31 of 78, Figure 30, NADPH oxidation axis and
    symbol labels, Table 1 protein accessions, Figure 30 description and Example 7.
  support: supports
  snapshot_sha256: ef0f9b33dea67b57db68cacd710ed8a6f33a875d5882f3c67e8719af7e75a818
  summary: Figure 30 and its figure description identify Gre2. Approximately 295 mU/min
    was read from the 2-methylbutanal curve at 5 mM. The comparator for 3-methylbutanal
    was approximately 385 mU/min. The assay does not report alcohol recovery, a fitted
    Km or a panel-specific purification. Example 7 references Figures 30 and 31 while
    discussing Adh6. The figure label and the inconsistency are documented.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: patent-adh6-kinetics
  kind: primary_source
  reference: google.patent:US9080188B2
  locator: Example 7; original grant sheets 29–30, Figures 28–29. The upper Figure
    28 graph is explicitly titled for the branched aldehyde, and the lower graph is
    titled for acetaldehyde. The brief description reverses their letter order.
  support: supports
  snapshot_sha256: ef0f9b33dea67b57db68cacd710ed8a6f33a875d5882f3c67e8719af7e75a818
  summary: A yeast Adh6-overexpression extract had reported NADPH-dependent activity
    with 2-methylbutanal. A separate affinity-purified His-Adh6 preparation gave apparent
    Km values of 0.36 mM for the branched aldehyde and 0.58 mM for acetaldehyde. The
    purified comparison followed A340 with 0.5 mM NADPH. Figure 29B shows a higher
    Vmax for the branched aldehyde.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: patent-adh7-extract
  kind: primary_source
  reference: google.patent:US9080188B2
  locator: Example 7, screening of the two separate TEF-driven yeast overexpression
    extracts and subsequent affinity purification of Adh6.
  support: supports
  snapshot_sha256: ef0f9b33dea67b57db68cacd710ed8a6f33a875d5882f3c67e8719af7e75a818
  summary: The authors specify 2-methylbutanal and NADPH for the Adh7-expressing yeast
    crude extract. They report no numerical rate or background subtraction for that
    Adh7 extract. This observation has a different preparation from the earlier purified
    Adh7 study.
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
- evidence_id: bat1-identity
  kind: database
  reference: Entrez:856615
  locator: S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag
    and Gene-ref_db. Compare the reviewed protein record.
  snapshot_sha256: b75363fb087dc5b28c1090ada0a2449c31d3af42a9abfdd2ae89ab681ffeeb23
  support: supports
  summary: BAT1 at YHR208W is the coding gene linked to SGD S000001251. The reviewed
    P38891 sequence entry identifies the same gene and protein. The experimental strain
    backgrounds differ.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: bat2-identity
  kind: database
  reference: Entrez:853613
  locator: S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag
    and Gene-ref_db. Compare the reviewed protein record.
  snapshot_sha256: c8e596d207271195beb0a34c6642a8389bbee0dca2293c0fd84bbfc474b688a0
  support: supports
  summary: BAT2 at YJR148W is the coding gene linked to SGD S000003909. The reviewed
    P47176 sequence entry identifies the same gene and protein. The experimental strain
    backgrounds differ.
  accessed_at: '2026-12-19T00:55:53.546063Z'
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
- evidence_id: leu3-identity
  kind: database
  reference: UniProtKB:P08638
  locator: Entry version 198, results[0], organism, genes[0] and uniProtKBCrossReferences
    at indices 20 and 23.
  snapshot_sha256: 4f0af6a58fa713deb572100097b551ee1c4640885dfc9816b0a01fd23deb280c
  support: supports
  summary: Leu3 is the S288C protein at YLR451W, GeneID 851172 and SGD S000004443.
    The reference identity is independent of the constructs used in the laboratory
    measurements.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: put3-identity
  kind: database
  reference: UniProtKB:P25502
  locator: Entry version 194, results[0], organism, genes[0] and uniProtKBCrossReferences
    at indices 19 and 22.
  snapshot_sha256: a7570522bdc51f1a8e6e5dd997d55c75ba27fe21b8795c7c1f7115f425353fec
  support: supports
  summary: Put3 is the S288C protein at YKL015W, GeneID 853854 and SGD S000001498.
    The reference identity is independent of the constructs used in the laboratory
    measurements.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: gcn4-identity
  kind: database
  reference: UniProtKB:P03069
  locator: Entry version 246, results[0], organism, genes[0] and uniProtKBCrossReferences
    at indices 219 and 222.
  snapshot_sha256: 89bde6dbcd6f7352be47f79d2ff6fa3974ecd9af6474bd784067c44ab6e5baa0
  support: supports
  summary: Gcn4 is the S288C protein at YEL009C, GeneID 856709 and SGD S000000735.
    The reference identity is independent of the constructs used in the laboratory
    measurements.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: gln3-identity
  kind: database
  reference: UniProtKB:P18494
  locator: Entry version 200, results[0], organism, genes[0] and uniProtKBCrossReferences
    at indices 17 and 20.
  snapshot_sha256: bfd5b82234ddef5424983154aa82e37e0bd65628d6c08ef5ae05b7ae1dcdd695
  support: supports
  summary: Gln3 is the S288C protein at YER040W, GeneID 856763 and SGD S000000842.
    The reference identity is independent of the constructs used in the laboratory
    measurements.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: ure2-identity
  kind: database
  reference: UniProtKB:P23202
  locator: Entry version 221, results[0], organism, genes[0] and uniProtKBCrossReferences
    at indices 46 and 49.
  snapshot_sha256: f6f4ac877820819ff77ec4885b3cb59dbcca4fc61125d1ef6469fbd3297734b0
  support: supports
  summary: Ure2 is the S288C protein at YNL229C, GeneID 855492 and SGD S000005173.
    The reference identity is independent of the constructs used in the laboratory
    measurements.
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
    cannot establish the wild-type response to isoleucine breakdown products.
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
- evidence_id: bat-growth
  kind: primary_source
  reference: PMID:21267457
  locator: Tables 2 and 4, CLA1-2 and CLA31–33, glucose and isoleucine as the nitrogen
    source. See also the RNA and fluorescence methods.
  snapshot_sha256: 01104168689f310bc7f6d2e419f9da61a292cd91989f73eff257519670ed38f9
  support: supports
  summary: Relative growth on isoleucine was 100, 88, 52 and 0 percent for wild type,
    bat1, bat2 and the double deletion. Growth phenotypes cannot assign a compartmental
    flux.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: bat-fluorescence
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0016099
  locator: Original PDF of PMID 21267457, pp. 5 and 7, Figs. 2A–D and 3C.
  snapshot_sha256: 10263fbb5c22fb9c2300c969e6f2f70c010a4a00611e4fd7e99eac703460e40f
  support: supports
  summary: Bat1-yECitrine colocalized with mitochondrial staining. Bat2-yECitrine
    gave diffuse fluorescence. BAT2 RNA was stronger on isoleucine than with ammonium
    or glutamine. The label of 2 cannot be read as a fold change over the zero printed
    under ammonium.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: bat-gfp
  kind: primary_source
  reference: PMID:29850466
  locator: Table 1, Fig. 2B and microscopy methods, pp. 295 and 297–299.
  snapshot_sha256: 87d23624f09b6c1f7897185997195ed499e64ebb0f9423146234a048b75955d6
  support: supports
  summary: Full-length Bat1-yeGFP and Bat2-yeGFP in BY4741 gave mitochondrial and
    diffuse fluorescence, respectively. The altered targeting sequences were separate
    controls.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: bat-lysine
  kind: primary_source
  reference: PMID:26659116
  locator: Fig. 4A and C, p. 7. Plasmid construction, p. 16.
  snapshot_sha256: 3957e70e8b53992cf942b3848d076418127fec069cfbf0d346b8250d4863fb04
  support: supports
  summary: The plasmid controls support separate BAT1 and BAT2 gene products. Substitutions
    at Lys219 or Lys202 impaired complementation. Some protein signals differed and
    the experiment did not measure PLP binding.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: bat-fractions
  kind: primary_source
  reference: PMID:8798704
  locator: pp. 24459–24463, Figs. 2–6 and Discussion.
  snapshot_sha256: 3bdae67086d8051688b8b311fafeca796b4e8a6df6c69fe78b236bd49fc47617
  support: supports
  summary: Protease protection, disruption and fractionation support soluble matrix
    Bat1 and a postmitochondrial Bat2 band. The cleavage position after residue 16
    is inferred. The transaminase measurements concerned amino acid synthesis. The
    authors proposed metabolite exchange without measuring transport.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: bat-purified
  kind: primary_source
  reference: PMID:35699439
  locator: Table 2, Ile substrate, wild-type rows and footnote. See construct, purification
    and BCAT methods.
  snapshot_sha256: 6dceeda8084a8af854ba294f894bedb578a35ed52702f1c947b4d4f7e51bd042
  support: supports
  summary: In the catabolic direction the apparent Km for isoleucine was 0.220 mM
    with truncated Bat1 and 0.119 mM with full-length Bat2. PLP was supplied. The
    listed reagents and the supplement resolve conflicting statements about the optical
    signal.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: bat-readout
  kind: primary_source
  reference: DOI:10.1128/aem.00557-22.1
  locator: Supplement pp. 9, 12 and 13, Figs. S2, S5 and S6.
  snapshot_sha256: 10bdc1c00607cff3f765ccf5903df3172dbac97899b2023d5690b88723314ad8
  support: supports
  summary: The purified ΔN16 Bat1 and full-length Bat2 preparations are distinct from
    the variants. The GDH loop in Fig. S6 measures glutamate release through NADH
    formation. Fig. S2 illustrates a human BCAT.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: bat-transcription
  kind: primary_source
  reference: PMID:28912343
  locator: Table 1 and Figs. 2, 4–5 and 7–8, RNA, promoter substitutions and tagged
    regulators. The individual figures are bound in the source register.
  snapshot_sha256: 519a230db4da8226cfab21856509639c7c6fbd9fdde33ea36881493397de985d
  support: supports
  summary: On mixed branched-chain amino acids BAT2 RNA fell from 1.0 to 0.15 in gln3Δ,
    despite a contrary statement in Results. Changing its GATA site lowered the signal
    to 0.25. Put3 also supported BAT2. Leu3 promoted BAT1, while Gcn4 contributed
    to BAT2 derepression on glutamine in cells lacking LEU3. Ure2 comparisons depend
    on strain context.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: carrier-comparison
  kind: primary_source
  reference: PMID:18682385
  locator: pp. 28445–28448 and 28452, Figs. 2, 4 and 9. Compare internal substrates
    with external inhibitors.
  snapshot_sha256: b3d0cb76eb44c28dc38b8dd4234725f556888b29b2a1e09bde2dc6b4688ce515
  support: supports
  summary: The assay found little sulfate uptake with internal ketomethylvalerate.
    The stereochemistry of that material is unspecified. The result does not establish
    transfer of the specific isoleucine keto acid.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: tagged-yeast-atlas
  kind: database
  reference: PMID:24150937
  locator: Sheet1, A, B, F, K, P, U, V and AA. Rows 15, 49, 182, 207, 524, 614, 1041,
    3519 and 4526.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: Pdc6 scored nuclear in all six columns despite the independent cytoplasmic
    annotation. Bat1 and Bat2 were below threshold in the control and scored cytosolic
    in three stresses. These data do not localize catalysis.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: tag-design
  kind: primary_source
  reference: DOI:10.1093/nar/gkt933
  locator: Advance access p. 1, description of the yeast GFP library.
  snapshot_sha256: cd7208baef193038737d86f83a5c589d8fdda3ca52aceeccb7fb0471a4eb86ca
  support: supports
  summary: The atlas uses C-terminal GFP tags with the proteins expressed from their
    own promoters.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: atlas-threshold
  kind: primary_source
  reference: DOI:10.1083/jcb.201301120
  locator: pp. 847–848, image analysis and autofluorescence.
  snapshot_sha256: 8474d94c7a20cbd3a05ebaaa753dd867c61c2d24bf764e9a37e2438155876f3c
  support: supports
  summary: The study reports manual localization calls, a condition-specific fluorescence
    threshold and exceptions for localized signals. A call below threshold cannot
    establish absence from a compartment.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: keto-acid-assay
  kind: primary_source
  reference: DOI:10.1128/AEM.01675-12
  locator: pp. 7539–7545, Tables 1, 3 and 5, Fig. 4 and the coupled aldehyde assay.
  snapshot_sha256: 5f7829f14a79f652d43ec10a4fd6ad1f8cf5c5a1367232276bc31c80de8c2247
  support: supports
  summary: The three PDC extracts were unsaturated with the isoleucine keto acid.
    The ARO10 extract gave a fitted Km of 4.7 mM. Tables 1 and 5 identify IMZ030 with
    PDC1 and IMZ031 with PDC6. The plot caption interchanges the strains.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh-genetics
  kind: primary_source
  reference: PMID:12499363
  locator: Tables I and IV and p. 8034, discussion of the six-gene comparison.
  snapshot_sha256: b6eec732ccb9d79d674fd56319e2afbee91888ffcd84e9693c422a747f304148
  support: supports
  summary: The table lists isoamyl alcohol from leucine. The growth limitation attributed
    to ADH2 repression concerns a strain with five other genes disrupted. The ADH2
    single deletion is a different comparison. Neither identifies a forward activity
    of purified Adh2.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh1-direction
  kind: primary_source
  reference: PMID:8463307
  locator: Expression and Table V, pp. 7793 and 7796, Sc I and variant rows.
  snapshot_sha256: ccd1e391c8accaf925680a14b3d872b3b3487ce0c6e0f1abec66221e19bf27a2
  support: supports
  summary: The purified yeast Adh1 comparator measured oxidation of the alcohol with
    NAD⁺. The wild-type entry was below detection up to 100 mM. The W93A variant result
    cannot be assigned to wild-type Adh1.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh6-reduction
  kind: primary_source
  reference: PMID:11742541
  locator: Larroy et al., pp. 165 and 168, activity methods and Table 2.
  snapshot_sha256: 4a31cce3a2cf89eaa20666e01b71be7a909479837236b49a1ab0f0f9876a35c2
  support: supports
  summary: With 1 mM 2-methylbutanal and 0.5 mM NADPH, purified Adh6 gave 92% of the
    cinnamaldehyde rate. The separate oxidation assay used NADP⁺.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh7-reduction
  kind: primary_source
  reference: PMID:12423374
  locator: Larroy et al., pp. 5739 and 5743–5744, activity methods and Table 2.
  snapshot_sha256: 4a31cce3a2cf89eaa20666e01b71be7a909479837236b49a1ab0f0f9876a35c2
  support: supports
  summary: With 1 mM 2-methylbutanal and 0.2 mM NADPH, purified Adh7 gave 89% of the
    cinnamaldehyde rate. The separate oxidation assay used NADP⁺.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh6-zinc-pair
  kind: database
  reference: DOI:10.2210/pdb1piw/pdb
  locator: 1PIW, _entity_poly, _entity_src_gen, _atom_site and _struct_conn, chains
    A and B.
  snapshot_sha256: e621ee4d0a134684355b565702a1d0baa9aae0e1e84fd96986034f5717a6e660
  support: supports
  summary: Both yeast Adh6 chains model the same two zinc sites. The NAP coordinate
    sets have different occupancies, with 0.20 at every modeled atom in H and 0.01
    at nine atoms in E.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh6-zinc-single
  kind: database
  reference: DOI:10.2210/pdb1ps0/pdb
  locator: 1PS0, _struct_ref_seq, _atom_site and _struct_conn, chain A, metalc1–metalc7.
  snapshot_sha256: ad3143ba1178a7b2ad2a4f1a02ce40817406925f99caa161cb88260998ebbbd4
  support: supports
  summary: The second deposit from the same study matches all 360 residues of Q04894.
    It shows the same seven zinc contacts. The NAP in D is modeled at full occupancy.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: ile-mixed-diet
  kind: primary_source
  reference: PMID:28115380
  locator: Materials and Methods, Yeast strain, fermentation conditions, and sampling.
    Results, Fig. 4B, Fig. 6D and text on proteinogenic amino acids.
  snapshot_sha256: 6ca97592afe8985c618346232b3841b56a2dd8d454936f6c38fc01989671c741
  support: supports
  summary: In strain EC1118 supplied with several nitrogen sources, ¹³C₆-L-isoleucine
    tracked entry of the supplied carbon skeleton into protein. The labeled fraction
    of protein isoleucine fell from 34% to 19% over growth. This fraction has protein
    isoleucine as its denominator.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-direct-recovery
  kind: primary_source
  reference: PMID:28115380
  locator: Results, Fates of aliphatic amino acids consumed during the growth phase,
    paragraphs on direct recovery and missing label. Fig. 6D,F.
  snapshot_sha256: 6ca97592afe8985c618346232b3841b56a2dd8d454936f6c38fc01989671c741
  support: supports
  summary: At the end of growth the authors recovered 51% of consumed isoleucine directly
    in protein. They propose that some of the remaining carbon could reach amyl alcohol
    or related products. The unrecovered share does not give an alcohol yield.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-amyl-alcohol-limit
  kind: primary_source
  reference: PMID:28115380
  locator: Results, Fates of aliphatic amino acids consumed during the growth phase,
    opening paragraph. See also Fig. 6 legend.
  snapshot_sha256: 6ca97592afe8985c618346232b3841b56a2dd8d454936f6c38fc01989671c741
  support: supports
  summary: The authors report amyl alcohol below 1 µM in EC1118, with data not shown.
    They excluded it from the quantitative analysis. Their measured labeling of isoamyl
    alcohol is a different readout and cannot quantify this isoleucine branch.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-model-pools
  kind: database
  reference: BiGG:iMM904
  locator: '#/metabolites/638, #/metabolites/642, #/metabolites/644, #/metabolites/649,
    #/compartments/c, #/compartments/e, #/compartments/m, #/compartments/v'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: The cytosolic, extracellular, mitochondrial and vacuolar ile__L entries
    specify L-isoleucine, C6H13NO2 and charge zero. Their ChEBI lists include CHEBI:58045.
    This is the zwitterion used for the balanced material edges.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-model-bat2
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/992, #/genes/632, #/metabolites/638, #/metabolites/232, #/metabolites/137,
    #/metabolites/624'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: ILETA assigns reversible cytosolic transamination to YJR148W (BAT2, S000003909).
    In the catabolic orientation one L-isoleucine and one 2-oxoglutarate yield one
    (S)-3-methyl-2-oxopentanoate and one L-glutamate.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-model-bat1
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/993, #/genes/634, #/metabolites/644, #/metabolites/234, #/metabolites/142,
    #/metabolites/627'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: ILETAm assigns the same reversible chemistry in mitochondria to YHR208W
    (BAT1, S000001251). The positive orientation yields 3mop_m and glutamate from
    isoleucine and 2-oxoglutarate, one of each. The bounds also permit isoleucine
    synthesis.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-model-export
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/284, #/metabolites/137, #/metabolites/142'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: 3MOPtm is labeled mitochondrial diffusion. The stored equation takes one
    3mop_c to one 3mop_m. Bounds of −999999 and 999999 permit the reverse leg, export
    to the cytosol. The gene rule is empty. The equation does not demonstrate diffusion
    or identify a carrier.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-model-keto-acid
  kind: database
  reference: BiGG:iMM904
  locator: '#/metabolites/137, #/metabolites/142'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: Both 3mop_c and 3mop_m name (S)-3-methyl-2-oxopentanoate and specify C6H9O3
    at charge −1. Each includes CHEBI:35146 and InChIKey JVQYSWDUAOAHFM-BYPYZUCNSA-M.
    The model distinguishes the two pools by compartment.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-model-amino-acid
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/892, #/metabolites/638, #/metabolites/644'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: ILEtmi allows mitochondrial L-isoleucine to enter the cytosol and has a
    zero lower bound. Its substrate is the amino acid. Only the separate reaction
    3MOPtm moves the corresponding keto acid between these compartments.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-model-pdc
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/252, #/metabolites/137, #/metabolites/657, #/metabolites/13,
    #/metabolites/387 / #/reactions/252, #/genes/84, #/genes/95, #/genes/88, #/genes/79,
    #/genes/92'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: 3MOPDC consumes one cytosolic 3mop and one proton. It produces one cytosolic
    2mbald and one CO₂. The model permits only this orientation and links the reaction
    to RHEA:21108 and its direction entries. The 3MOPDC rule lists PDC1, THI3, PDC5,
    PDC6 and ARO10 as alternatives. This gene rule makes no distinction between a
    positive enzyme assay and a candidate based on other evidence.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-model-aldehyde
  kind: database
  reference: BiGG:iMM904
  locator: '#/metabolites/13, #/metabolites/15, #/metabolites/16, #/metabolites/18'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: 2mbald_c and 2mbald_m describe the same neutral aldehyde, C5H10O, with
    CHEBI:16182 among the cross-references. The two 2mbtoh entries for the alcohol
    have C5H12O and CHEBI:48945. The InChIKeys do not distinguish enantiomers.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-model-cytosolic-nadh
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/89, #/metabolites/13, #/metabolites/16, #/metabolites/657,
    #/metabolites/847, #/metabolites/860 / #/reactions/89, #/genes/18, #/genes/13,
    #/genes/8, #/genes/17, #/genes/3'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: ALCD22xi consumes cytosolic 2-methylbutanal, NADH and H⁺ and produces 2-methylbutanol
    and NAD⁺. All coefficients are one. Despite the dehydrogenase name the lower bound
    is zero and the allowed flux is reduction. The cytosolic ALCD22xi gene rule lists
    ADH5, ADH2, SFA1, ADH4 and ADH1 as alternatives. It assigns YGL256W (ADH4, S000003225)
    to the cytosolic equation. The model compartment is separate from an observation
    of protein localization.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-model-matrix-nadh
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/90, #/genes/25, #/metabolites/15, #/metabolites/18, #/metabolites/668,
    #/metabolites/848, #/metabolites/862'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: ALCD22xim assigns the mitochondrial reaction to YMR083W (ADH3, S000004688).
    One aldehyde, one NADH and one H⁺ yield one alcohol and one oxidized dinucleotide.
    The model does not establish aldehyde access to Adh3.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-model-ald-transfer
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/19, #/metabolites/13, #/metabolites/15'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: 2MBALDtm takes one cytosolic 2-methylbutanal to the mitochondrial pool.
    Both directions are permitted by the bounds. This transport reaction has an empty
    gene rule and supplies no permeability measurement.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-model-nadph
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/92, #/metabolites/13, #/metabolites/16, #/metabolites/657,
    #/metabolites/871, #/metabolites/883 / #/reactions/92, #/genes/1, #/genes/26,
    #/genes/27'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: ALCD22yi uses one cytosolic 2-methylbutanal, one NADPH and one H⁺ to produce
    one 2-methylbutanol and one NADP⁺. The reaction bounds permit the reductive orientation.
    The ALCD22yi alternatives are YDR368W (YPR1), YMR318C (ADH6) and YBR036C (CSG2).
    The third locus is distinct from YCR105W (ADH7). Model membership alone cannot
    establish Csg2 activity or exclude Adh7.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-model-protons
  kind: database
  reference: BiGG:iMM904
  locator: '#/metabolites/657, #/metabolites/660, #/metabolites/668, #/metabolites/674'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: h_c, h_e, h_m and h_v all specify H with charge +1 and include CHEBI:15378
    among the ChEBI cross-references. The suffixes identify four compartments.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-matrix-reverse
  kind: primary_source
  reference: PMID:8798704
  locator: Transaminase results, p. 24462, and Fig. 6, p. 24463, upper row, 2-ketomethylvalerate
    and pyruvate columns.
  snapshot_sha256: 3bdae67086d8051688b8b311fafeca796b4e8a6df6c69fe78b236bd49fc47617
  support: supports
  summary: The coupled assay on mitochondria from galactose-grown yeast tested the
    opposite direction, formation of isoleucine from 2-ketomethylvalerate. The authors
    report a threefold reduction for bat1 deletion. Pyruvate served as a comparison.
    The experiment did not track passage across membranes.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-bat-comparison
  kind: primary_source
  reference: PMID:8798704
  locator: Figs. 4–5, pp. 24461–24462, MITO and SUP panels. Compare bat1 and bat2
    deletion lanes and the Fas1 and Tim44 controls.
  snapshot_sha256: 3bdae67086d8051688b8b311fafeca796b4e8a6df6c69fe78b236bd49fc47617
  support: supports
  summary: Bat1 was detected in the mitochondrial fraction of wild type and the bat2
    mutant. A faster cross-reacting band persisted in the postmitochondrial supernatant
    of the bat1 mutant and disappeared upon BAT2 deletion. The authors report recovery
    in the high-speed supernatant.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-oac1-control
  kind: primary_source
  reference: PMID:18682385
  locator: Fig. 2A, p. 28447, KMV and NaCl bars, and Results, p. 28448. See footnote
    2, p. 28445.
  snapshot_sha256: b3d0cb76eb44c28dc38b8dd4234725f556888b29b2a1e09bde2dc6b4688ce515
  support: supports
  summary: With KMV inside reconstituted Oac1 liposomes, sulfate uptake was low and
    comparable to the NaCl control. The article does not specify the stereochemistry
    of KMV.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-pdc1-magnesium-d28a
  kind: primary_source
  reference: DOI:10.2210/pdb2vk1/pdb
  locator: 2VK1 PDBx/mmCIF, _atom_site model 1. MG 601 in author chains A–D, label_asym_id
    F, J, N and R.
  snapshot_sha256: 04b95bc7c726cf5c075fc34a16e575f9e56770b22fb4d2114f044e8be7dcebe8
  support: supports
  summary: The D28A model contains one MG per Pdc1 chain. Each of the four metal atoms
    has modeled occupancy 1.00.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-pdc1-magnesium-e477q
  kind: primary_source
  reference: DOI:10.2210/pdb2vk8/pdb
  locator: 2VK8 PDBx/mmCIF, _atom_site model 1. MG 1565 in author chains A–D, label_asym_id
    F, I, L and O.
  snapshot_sha256: 36e3dbfc317e405d16e356e29af02011a54a0446b5f8429f313bf1e1b7672e8c
  support: supports
  summary: The E477Q model contains one MG per Pdc1 chain. Each of the four metal
    atoms has modeled occupancy 1.00.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-pdc1-thdp-d28a
  kind: primary_source
  reference: DOI:10.2210/pdb2vk1/pdb
  locator: 2VK1 PDBx/mmCIF, _atom_site model 1. TPP 600 in author chains A–D, label_asym_id
    E, I, M and Q.
  snapshot_sha256: 04b95bc7c726cf5c075fc34a16e575f9e56770b22fb4d2114f044e8be7dcebe8
  support: supports
  summary: Each chain has one 26-atom TPP model. All 104 TPP atom records have occupancy
    1.00.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-pdc1-thdp-e477q
  kind: primary_source
  reference: DOI:10.2210/pdb2vk8/pdb
  locator: 2VK8 PDBx/mmCIF, _atom_site model 1. TPP 1564, label_asym_id E, H, K and
    N. C2 atom IDs 17303, 17336, 17369 and 17402.
  snapshot_sha256: 36e3dbfc317e405d16e356e29af02011a54a0446b5f8429f313bf1e1b7672e8c
  support: supports
  summary: One 26-atom TPP is modeled per chain. Occupancy of C2 is 0.06, 0.05, 0.03
    and 0.09 in chains A–D, respectively. The other TPP atoms have occupancy 1.00.
    This local difference cannot be read as loss of the entire cofactor.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-adh1-zinc-count
  kind: primary_source
  reference: DOI:10.2210/pdb4w6z/pdb
  locator: 4W6Z PDBx/mmCIF, _atom_site model 1. ZN 401 and ZN 402 in author chains
    A–D, label_asym_id E/F, I/J, L/M and P/Q.
  snapshot_sha256: 9fc8fa837e5f640361b44e60c155540a5e538f807eb3a966cc243a58b7385fd9
  support: supports
  summary: There are eight zinc atoms at modeled occupancy 1.00 across four Adh1 chains.
    The coefficient counts two sites per chain.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-adh6-zinc-count-a
  kind: primary_source
  reference: DOI:10.2210/pdb1piw/pdb
  locator: 1PIW PDBx/mmCIF, _atom_site model 1. ZN 1501 and ZN 1502 in author chains
    A and B, label_asym_id C/D and F/G.
  snapshot_sha256: e621ee4d0a134684355b565702a1d0baa9aae0e1e84fd96986034f5717a6e660
  support: supports
  summary: The deposited dimer contains four zinc atoms, two per modeled chain with
    occupancy 1.00. The variable occupancies of the dinucleotide atoms do not apply
    to zinc.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-adh6-zinc-count-b
  kind: primary_source
  reference: DOI:10.2210/pdb1ps0/pdb
  locator: 1PS0 PDBx/mmCIF, _atom_site model 1. ZN 1501 and ZN 1502 in author chain
    A, label_asym_id B and C.
  snapshot_sha256: ad3143ba1178a7b2ad2a4f1a02ce40817406925f99caa161cb88260998ebbbd4
  support: supports
  summary: The asymmetric unit contains one modeled Adh6 chain and two zinc atoms.
    Both zinc atoms have occupancy 1.00.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-adh4-metal-source
  kind: primary_source
  reference: PMID:3282541
  locator: resultList.result[0].abstractText, sentences 1–3.
  snapshot_sha256: f343184bdada32aef4b019227f62210134871b15694c4c6e10d3b61c093746e2
  support: supports
  summary: The authors describe a 2μ-based multicopy vector, elevated production of
    the yeast ADH4 product and purification of a dimeric enzyme.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-keto-transport
  kind: database
  reference: BiGG:3MOPtm
  locator: '#/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction'
  snapshot_sha256: 5c7cef0e8d738173b591cd8e3c858cf99deaaf1493ab0cd65823a58409ffca8f
  support: supports
  summary: 3MOPtm assigns −1 to cytosolic 3mop and +1 to mitochondrial 3mop. Both
    metabolites are named (S)-3-methyl-2-oxopentanoate. Export uses the reverse of
    this displayed orientation.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-aldehyde-transport
  kind: database
  reference: BiGG:2MBALDtm
  locator: '#/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction'
  snapshot_sha256: abfdca414ec44db70acabe435944ca81549fa4b0863650731ec270b1972f7d07
  support: supports
  summary: 2MBALDtm assigns −1 to cytosolic 2mbald and +1 to mitochondrial 2mbald.
    Both entries describe 2-methylbutyraldehyde with formula C5H10O. The model list
    includes S. cerevisiae S288C.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-permease-equation
  kind: database
  reference: BiGG:ILEt2r
  locator: '#/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction
    / #/bigg_id, #/old_identifiers, #/metabolites'
  snapshot_sha256: 501f7dabcb5e3dd0c2eb64298951f8781ea65cd8effa6d11961b4d0329a63c4b
  support: supports
  summary: ILEt2r puts one extracellular L-isoleucine and proton on one side and one
    of each in cytosol on the other. The S288C model is listed. This entry assigns
    the material balance and compartments. ILEt6 occurs in the historical identifier
    list for ILEt2r. The current ILEt2r object uses e and c. Joining solely on the
    old identifier would conflate plasma membrane symport with a separate vacuolar
    reaction.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-permease-rule
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/996, #/genes/24, #/genes/28, #/genes/29, #/genes/364, #/genes/366'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: ILEt2r permits either direction. Inward transport brings one external L-isoleucine
    and one proton into the cytosol. The rule lists TAT1, GAP1, AGP1, BAP2 and BAP3
    as alternatives. It supplies no relative contributions.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-storage-equation
  kind: database
  reference: BiGG:ILEt6
  locator: '#/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction'
  snapshot_sha256: bb7c08d53668d1ad0eb7e725abe1e5cf87e1fb6d6c708d48381133fc7e38381b
  support: supports
  summary: The current ILEt6 object joins cytosolic L-isoleucine to vacuolar L-isoleucine.
    It assigns one proton in the opposite direction, from vacuole to cytosol. This
    reaction has its own bigg_id and includes iMM904.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-storage-rule
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/997, #/genes/133'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: ILEt6 assigns YJR001W (AVT1) to vacuolar uptake of cytosolic isoleucine
    coupled to proton release into cytosol. The lower bound is zero. The equation
    assumes one exchanged proton per molecule.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-release-equation
  kind: database
  reference: BiGG:ILEt7
  locator: '#/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction'
  snapshot_sha256: 5c60970aa956d85ce913f92d28012b325e57daa88f0b4afecc96f6c77a6068b8
  support: supports
  summary: ILEt7 places one L-isoleucine and one H⁺ in the vacuole on the left, with
    one of each in the cytosol on the right. The universal record includes iMM904.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-release-rule
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/998, #/genes/136, #/genes/134'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: ILEt7 assigns YKL146W (AVT3) or YNL101W (AVT4) to movement of isoleucine
    and a proton from vacuole to cytosol. The lower bound is zero. The rule proposes
    alternative proteins and a one-to-one ratio.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-bap2-deletion
  kind: primary_source
  reference: PMID:7495881
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, opening screen and
    uptake assay design. / Europe PMC MED, #/resultList/result/0/abstractText, comparison
    after BAP2 deletion.'
  snapshot_sha256: 95f939472f952d35cf90e3ca6fe03035b19711e0d2885f13f11fc8a4f7d2519b
  support: supports
  summary: The screen used an isoleucine-dependent ilv1 cha1 strain. Subsequent uptake
    comparisons used a background lacking the general amino acid permease. The authors
    describe a chromosome II open reading frame of 609 codons. Deleting BAP2 decreased
    uptake of leucine, isoleucine and valine by 25–50% across the three substrates.
    The abstract gives no separate percentage for isoleucine. Uptake of eight other
    amino acids was unchanged or slightly higher.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-bap2-dosage
  kind: primary_source
  reference: PMID:7495881
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, last two sentences
    on gene dosage and the altered C terminus.'
  snapshot_sha256: 95f939472f952d35cf90e3ca6fe03035b19711e0d2885f13f11fc8a4f7d2519b
  support: supports
  summary: The extra intact copy increased isoleucine uptake by less than the 50%
    reported for leucine. The larger response involved replacement of the last 29
    codons of the plasmid copy. It is a distinct construct and cannot set the rate
    for the reference protein.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-bap2-response
  kind: primary_source
  reference: PMID:8606179
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, BAP2 reporter and
    leucine response. / Europe PMC MED, #/resultList/result/0/abstractText, last three
    sentences on uptake and the double mutant.'
  snapshot_sha256: f58f21a9d5f41070213f7b4fb1a53a7d93d496b357a0b1de2c99177667f4b4ed
  support: supports
  summary: Leucine induced the BAP2 reporter in ammonium medium. The authors saw no
    induction with proline as nitrogen source. The proposed Gcn4 and Leu3 sites were
    dispensable for this reporter response. The increase in branched-chain amino acid
    uptake after leucine exposure persisted in a strain lacking both GAP1 and BAP2.
    The paper infers an additional inducible uptake route. This comparison does not
    specify its protein or the isoleucine rate.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-avt-assignments
  kind: primary_source
  reference: PMID:11274162
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, Avt1 substrate list
    and transport dependencies. / Europe PMC MED, #/resultList/result/0/abstractText,
    efflux assignments for Avt3, Avt4 and Avt6.'
  snapshot_sha256: dfdef28b46ae0368d7eec4509018486f849052adbebbb9f984ca5d26a5703d3b
  support: supports
  summary: The authors include isoleucine among the large neutral amino acids requiring
    Avt1 for vacuolar uptake. They report ATP dependence and sensitivity to nigericin
    for Avt1 transport. The authors associate Avt3 and Avt4 with release of tyrosine
    and other large neutral amino acids. The abstract names isoleucine in the Avt1
    uptake list. It assigns aspartate and glutamate efflux to Avt6.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-avt1-uptake
  kind: primary_source
  reference: PMID:25747199
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, exporter mutant, uptake
    and inhibition. / Europe PMC MED, #/resultList/result/0/abstractText, vesicle
    acidification and concluding interpretation.'
  snapshot_sha256: 77be480067f112cdfa0fe7952e74743de8f6e4d4a0362ae7cb6412ea77b8e7c7
  support: supports
  summary: The AVT exporter mutant lost ATP-dependent vacuolar isoleucine uptake when
    AVT1 was also deleted. The uptake was sensitive to concanamycin A and a protonophore.
    Isoleucine reduced vesicle acidification in an Avt1-dependent manner. The authors
    infer exchange of amino acid and proton from this response and the transport and
    compartment measurements.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-avt1-background
  kind: primary_source
  reference: DOI:10.1080/09168451.2014.998621
  locator: Strain table and Fig. 2, pp. 783–785. Indexed lines 288–299, 352–366 and
    535–540.
  snapshot_sha256: 6bfab97459b863ee62f2bfbf738e8a37b5d5e17ed1a638ec798af83a68e53199
  support: supports
  summary: STY3828 lacks AVT3 and AVT4. STY4109 also lacks AVT1. Both derive from
    STY3807, an X2180-1B derivative. The isoleucine uptake detected with STY3828 vacuolar
    vesicles disappeared in STY4109.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-avt1-localization
  kind: primary_source
  reference: DOI:10.1080/09168451.2014.998621
  locator: Fig. 1C and localization paragraph, pp. 783–784. Indexed lines 389–394
    continued at 328–329.
  snapshot_sha256: 6bfab97459b863ee62f2bfbf738e8a37b5d5e17ed1a638ec798af83a68e53199
  support: supports
  summary: In cells lacking AVT1, AVT3 and AVT4, a GFP fusion to the amino terminus
    of Avt1 under the ADH promoter overlapped FM4-64 at the vacuolar membrane. This
    fusion and the proteins assayed in vesicles are separate comparisons.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-avt1-capacity
  kind: primary_source
  reference: DOI:10.1080/09168451.2014.998621
  locator: Fig. 3A–B, p. 785. Indexed lines 397–411 and 524–534.
  snapshot_sha256: 6bfab97459b863ee62f2bfbf738e8a37b5d5e17ed1a638ec798af83a68e53199
  support: supports
  summary: The authors compared vacuolar vesicles from the triple deletion with pGPD-AVT1,
    pADH-AVT1 or empty vector. The two AVT1 expression contexts gave different maximum
    velocities and similar apparent isoleucine Km values.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-avt1-apparent-constants
  kind: primary_source
  reference: DOI:10.1080/09168451.2014.998621
  locator: Fig. 3B, p. 785. Indexed table entries at lines 499–509 and parameter key
    at 532–534.
  snapshot_sha256: 6bfab97459b863ee62f2bfbf738e8a37b5d5e17ed1a638ec798af83a68e53199
  support: supports
  summary: For pGPD-AVT1 and pADH-AVT1 respectively, the apparent Km values were 0.9
    ± 0.2 and 0.8 ± 0.1 mM. The corresponding Vmax values were 193.7 ± 33.5 and 76.1
    ± 18.4 nmol/min/mg protein. The denominator is vesicle protein.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-avt1-coupling
  kind: primary_source
  reference: DOI:10.1080/09168451.2014.998621
  locator: Figs. 4 and 5A–B and accompanying results, pp. 785–786. Indexed lines 412–414,
    550–556, 589–599 and 627–631.
  snapshot_sha256: 6bfab97459b863ee62f2bfbf738e8a37b5d5e17ed1a638ec798af83a68e53199
  support: supports
  summary: Concanamycin A, CCCP and nigericin inhibited uptake. Valinomycin had little
    effect. Isoleucine relieved quinacrine quenching in pGPD-AVT1 vesicles with little
    effect in vector controls. The authors infer proton exchange and explicitly leave
    its ratio to amino acid movement unresolved.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-avt1-competition
  kind: primary_source
  reference: DOI:10.1080/09168451.2014.998621
  locator: Fig. 6 and nearby Results, pp. 786–787. Indexed lines 638–644 and 732–737.
  snapshot_sha256: 6bfab97459b863ee62f2bfbf738e8a37b5d5e17ed1a638ec798af83a68e53199
  support: supports
  summary: Histidine competed with isoleucine uptake. The authors report a Ki of 0.6
    ± 0.1 mM for histidine. This comparison concerns inhibition of transport and supplies
    no rate for Bat2.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-avt1-partition
  kind: primary_source
  reference: DOI:10.1080/09168451.2014.998621
  locator: Fig. 7A–B, pp. 786–787. Indexed lines 668–701, 817–822 and 862–885.
  snapshot_sha256: 6bfab97459b863ee62f2bfbf738e8a37b5d5e17ed1a638ec798af83a68e53199
  support: supports
  summary: The vacuolar fraction contained more isoleucine in avt3Δ avt4Δ cells and
    less on additional loss of AVT1. Increased AVT1 expression raised the vacuolar
    isoleucine content in both wild type and the double mutant. These pool measurements
    do not resolve individual export rates.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-avt34-precedent
  kind: primary_source
  reference: DOI:10.1080/09168451.2014.998621
  locator: Results around Figs. 1 and 2, p. 784, citation 12. Indexed lines 329–344.
  snapshot_sha256: 6bfab97459b863ee62f2bfbf738e8a37b5d5e17ed1a638ec798af83a68e53199
  support: supports
  summary: The authors interpret the earlier increase in vesicle uptake after loss
    of AVT3 or AVT4 as evidence for an opposing efflux. They distinguish this earlier
    inference from the direct uptake comparison in Fig. 2.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-vacuole-proportion
  kind: primary_source
  reference: PMID:22972345
  locator: Advance publication 120372-1 to 120372-2, Table 1, Ile row and notes a–e.
  snapshot_sha256: 7b47c4bf4fd6ef2a7dc01d1ccb45b10de39fa680096c1f5eee5853e95062dbf7
  support: supports
  summary: In BY4741, the authors placed 33.3% of total free isoleucine in the vacuolar
    fraction. They estimated 2.01 mM in the vacuole and 0.78 mM in the cytosol using
    assumed volumes and subtraction. The ratio of 2.58 is a concentration ratio, separate
    from the amount fraction.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-vma-pool
  kind: primary_source
  reference: PMID:22972345
  locator: Advance publication 120372-2, Table 2, Ile row, strain key and units.
  snapshot_sha256: 7b47c4bf4fd6ef2a7dc01d1ccb45b10de39fa680096c1f5eee5853e95062dbf7
  support: supports
  summary: Vacuolar isoleucine was 7.3 ± 0.5 in BY4741 and 14.6 ± 0.3 in the vma1Δ
    strain, in nmol per 5 × 10⁸ cells. The reported pool increased despite loss of
    a V-ATPase subunit. The sizes of the pools alone cannot quantify uptake or export.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-release-setup
  kind: primary_source
  reference: PMID:22972345
  locator: Advance publication 120372-3, Fig. 1, lower right Ile panel, legend and
    results. See assay description on 120372-2.
  snapshot_sha256: 7b47c4bf4fd6ef2a7dc01d1ccb45b10de39fa680096c1f5eee5853e95062dbf7
  support: supports
  summary: The isoleucine test used vesicles from STY3827 lacking AVT1 to limit reuptake.
    The other panels used X2180-1B. The readout was retained ¹⁴C relative to preloaded
    vesicles at time zero. The authors report means and SD from three independent
    experiments.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-release-retention
  kind: primary_source
  reference: PMID:22972345
  locator: Advance publication 120372-3, Fig. 1 Ile, points at 4 min. Compare open
    and closed circles and open triangles.
  snapshot_sha256: 7b47c4bf4fd6ef2a7dc01d1ccb45b10de39fa680096c1f5eee5853e95062dbf7
  support: supports
  summary: The graph shows approximately 30% of the preloaded label remaining with
    ATP and about 90% without ATP. Adding CCCP with ATP largely suppressed the decrease.
    These are visual estimates. The experiment measures net loss from vesicles without
    distinguishing the export proteins.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-release-interpretation
  kind: primary_source
  reference: PMID:22972345
  locator: Advance publication 120372-3, last paragraph before Acknowledgments, spanning
    both columns.
  snapshot_sha256: 7b47c4bf4fd6ef2a7dc01d1ccb45b10de39fa680096c1f5eee5853e95062dbf7
  support: supports
  summary: The authors interpret release as likely driven by the proton gradient.
    They report inhibition by concanamycin A with data not shown. ATP dependence of
    net release does not establish direct ATP hydrolysis by the transporter or the
    number of accompanying protons.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-atlas-tag
  kind: primary_source
  reference: DOI:10.1093/nar/gkt933
  locator: Advance access p. 1, Introduction, right column, GFP library paragraph.
  snapshot_sha256: cd7208baef193038737d86f83a5c589d8fdda3ca52aceeccb7fb0471a4eb86ca
  support: supports
  summary: The atlas used a yeast collection expressing proteins under their natural
    promoters with GFP at the C terminus.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-atlas-threshold
  kind: primary_source
  reference: DOI:10.1083/jcb.201301120
  locator: Image analysis, p. 847, and Detection of autofluorescence, p. 848.
  snapshot_sha256: 8474d94c7a20cbd3a05ebaaa753dd867c61c2d24bf764e9a37e2438155876f3c
  support: supports
  summary: The authors manually classified localization. They used a condition-specific
    threshold based on the untagged mean plus 2.58 standard deviations and describe
    exceptions for localized signals other than cytosolic or ambiguous calls.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-bap2-gene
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
- evidence_id: ile-bap2-sequence
  kind: authority
  reference: UniProtKB:P38084
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/18,
    #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/3'
  snapshot_sha256: e328a1bd31ef335fa52c7a5d2d863582521524f2f4b945e3a1bda67db055de06
  support: supports
  summary: The S288C BAP2 entry links YBR068C to GeneID 852360, SGD S000000272 and
    RefSeq NP_009624.4 on NM_001178416.4. The reviewed protein has 609 residues.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-bap2-membrane
  kind: authority
  reference: UniProtKB:P38084
  locator: '#/comments/2/subcellularLocations/0, #/uniProtKBCrossReferences/35'
  snapshot_sha256: e328a1bd31ef335fa52c7a5d2d863582521524f2f4b945e3a1bda67db055de06
  support: supports
  summary: UniProtKB assigns Bap2 to the cell membrane as a multipass protein and
    cites PMID 14562095. The SGD cross-reference assigns plasma membrane GO:0005886
    by direct assay.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-bap2-reporter
  kind: database
  reference: PMID:24150937
  locator: Sheet1, row 5144, A, B, F, K, P, U, V and AA. Compare row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: For YBR068C (BAP2), the control, Pup2-DAmP and MA3 entries are below threshold.
    DTT, peroxide and starvation each have a cytosol call for the C-terminal GFP reporter.
    These calls do not resolve a membrane or identify the active protein pool.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-bap2-scope
  kind: authority
  reference: UniProtKB:P38084
  locator: '#/comments/0/texts/0, #/uniProtKBCrossReferences/36, #/uniProtKBCrossReferences/40'
  snapshot_sha256: e328a1bd31ef335fa52c7a5d2d863582521524f2f4b945e3a1bda67db055de06
  support: supports
  summary: The function comment names isoleucine, leucine and valine. The amino acid
    transport activity is broader. The separate plasma membrane import annotation
    is specific to leucine.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-avt1-gene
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
- evidence_id: ile-avt1-sequence
  kind: authority
  reference: UniProtKB:P47082
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/18,
    #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/4'
  snapshot_sha256: 0c3506a74a107ac58e26868f9c68b4c7f6914f56c4b893a723cf5f643ca61520
  support: supports
  summary: The S288C AVT1 entry links YJR001W to GeneID 853457, SGD S000003761 and
    RefSeq NP_012534.1 on NM_001181658.1. The reviewed protein has 602 residues.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-avt1-membrane
  kind: authority
  reference: UniProtKB:P47082
  locator: '#/comments/3/subcellularLocations/0, #/uniProtKBCrossReferences/36, #/uniProtKBCrossReferences/37'
  snapshot_sha256: 0c3506a74a107ac58e26868f9c68b4c7f6914f56c4b893a723cf5f643ca61520
  support: supports
  summary: The entry assigns multipass Avt1 to the vacuolar membrane and cites PMIDs
    11274162 and 25747199. Its location terms include GO:0000329 and GO:0005774.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-avt1-reporter
  kind: database
  reference: PMID:24150937
  locator: Sheet1, row 2073, A, B, F, K, P, U, V and AA. Compare row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: For YJR001W (AVT1), the control, Pup2-DAmP and MA3 entries are below threshold.
    DTT, peroxide and starvation each have a cytosol call for the C-terminal GFP reporter.
    These calls do not resolve a membrane or identify the active protein pool.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-avt1-scope
  kind: authority
  reference: UniProtKB:P47082
  locator: '#/comments/0/texts/0, #/comments/1/reaction, #/comments/2/kineticParameters/michaelisConstants/1,
    #/uniProtKBCrossReferences/40'
  snapshot_sha256: 0c3506a74a107ac58e26868f9c68b4c7f6914f56c4b893a723cf5f643ca61520
  support: supports
  summary: Avt1 is annotated for amino acid import into the vacuole by proton exchange.
    The isoleucine Km entry gives 0.8 mM and cites PMID 25747199. The RHEA:71135 cross-reference
    concerns histidine and sodium. It does not specify the isoleucine equation.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-avt3-gene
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
- evidence_id: ile-avt3-sequence
  kind: authority
  reference: UniProtKB:P36062
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/17,
    #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/4'
  snapshot_sha256: aaf1dedbca7ab551561020c678e01eccee8c05a6b15239fdaba36fad362c0632
  support: supports
  summary: The S288C AVT3 entry links YKL146W to GeneID 853710, SGD S000001629 and
    RefSeq NP_012776.1 on NM_001179712.1. The reviewed protein has 692 residues.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-avt3-membrane
  kind: authority
  reference: UniProtKB:P36062
  locator: '#/comments/2/subcellularLocations/0, #/uniProtKBCrossReferences/33, #/uniProtKBCrossReferences/34'
  snapshot_sha256: aaf1dedbca7ab551561020c678e01eccee8c05a6b15239fdaba36fad362c0632
  support: supports
  summary: The reviewed Avt3 entry cites PMID 11274162 for the vacuolar membrane assignment.
    SGD assigns the fungal vacuole membrane by mutant phenotype. GO:0005774 uses a
    phylogenetic inference.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-avt3-reporter
  kind: database
  reference: PMID:24150937
  locator: Sheet1, row 3002, A, B, F, K, P, U, V and AA. Compare row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: For YKL146W (AVT3), the control, Pup2-DAmP and MA3 entries are below threshold.
    DTT, peroxide and starvation each have a cytosol call for the C-terminal GFP reporter.
    These calls do not resolve a membrane or identify the active protein pool.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-avt3-scope
  kind: authority
  reference: UniProtKB:P36062
  locator: '#/comments/0/texts/0, #/uniProtKBCrossReferences/36, #/uniProtKBCrossReferences/38'
  snapshot_sha256: aaf1dedbca7ab551561020c678e01eccee8c05a6b15239fdaba36fad362c0632
  support: supports
  summary: The Avt3 function comment lists isoleucine among large neutral amino acids
    leaving the vacuole and cites PMID 11274162. The SGD annotations for L-isoleucine
    transport and vacuolar amino acid export both use mutant phenotypes.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-avt4-gene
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
- evidence_id: ile-avt4-sequence
  kind: authority
  reference: UniProtKB:P50944
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/17,
    #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/4'
  snapshot_sha256: 5a4a5545dce9c0392906a460cb6b0d938940809221e5e75838f65c344f15b22b
  support: supports
  summary: The S288C AVT4 entry links YNL101W to GeneID 855622, SGD S000005045 and
    RefSeq NP_014298.1 on NM_001182939.1. The reviewed protein has 713 residues.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-avt4-membrane
  kind: authority
  reference: UniProtKB:P50944
  locator: '#/comments/1/subcellularLocations/0, #/uniProtKBCrossReferences/33, #/uniProtKBCrossReferences/34'
  snapshot_sha256: 5a4a5545dce9c0392906a460cb6b0d938940809221e5e75838f65c344f15b22b
  support: supports
  summary: The reviewed Avt4 entry cites PMID 11274162 for the vacuolar membrane assignment.
    SGD assigns the fungal vacuole membrane by mutant phenotype. GO:0005774 uses a
    phylogenetic inference.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-avt4-reporter
  kind: database
  reference: PMID:24150937
  locator: Sheet1, row 2687, A, B, F, K, P, U, V and AA. Compare row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: For YNL101W (AVT4), the control, Pup2-DAmP and MA3 entries are below threshold.
    DTT, peroxide and starvation each have a cytosol call for the C-terminal GFP reporter.
    These calls do not resolve a membrane or identify the active protein pool.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-avt4-scope
  kind: authority
  reference: UniProtKB:P50944
  locator: '#/comments/0/texts/0, #/uniProtKBCrossReferences/37, #/uniProtKBCrossReferences/39'
  snapshot_sha256: 5a4a5545dce9c0392906a460cb6b0d938940809221e5e75838f65c344f15b22b
  support: supports
  summary: The Avt4 function comment lists isoleucine among large neutral amino acids
    leaving the vacuole and cites PMID 11274162. The SGD annotations for L-isoleucine
    transport and vacuolar amino acid export both use mutant phenotypes.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-pdc1-crystal-source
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
- evidence_id: ile-adh4-metal-assay
  kind: primary_source
  reference: PMID:3282541
  locator: resultList.result[0].abstractText, first two sentences and final sentence.
  snapshot_sha256: f343184bdada32aef4b019227f62210134871b15694c4c6e10d3b61c093746e2
  support: supports
  summary: The authors purified Adh4 after multicopy ADH4 expression in S. cerevisiae.
    Zinc activated the enzyme. Ferrous ions did not activate it in that experiment.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-adh4-iron-proposal
  kind: primary_source
  reference: PMID:17139254
  locator: Discussion, p. 5733, left column, paragraph discussing Adh4 and iron.
  snapshot_sha256: ae512eab8a40af958b3340f4c53851334dec17f1df263deab6634db08a856355
  support: supports
  summary: The authors distinguish the earlier purified zinc-containing enzyme from
    a proposed alternative in cells grown with limited zinc. They describe iron binding
    in the latter condition as one of several explanations for ADH4 induction.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ile-model-release
  kind: database
  reference: https://bigg.ucsd.edu/api/v2/database_version
  locator: BiGG Models database version endpoint, bigg_models_version, api_version
    and last_updated.
  snapshot_sha256: 8c4e51728ae57c9727c2a00040f313d5e4a0d85948886cf7970e4ae03f7fff63
  support: supports
  summary: The source reports BiGG Models 1.6.0, API v2, last updated 2019-10-31.
    The five reaction identifiers were reconciled using the signed metabolite entries
    and iMM904 membership.
  accessed_at: '2026-12-20T06:47:42.800012Z'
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
- evidence_id: local-adh3-orf
  kind: database
  reference: UniProtKB:P07246
  locator: '#/genes/0/geneName, #/genes/0/orderedLocusNames/0'
  snapshot_sha256: b5b0b572319caff70d91d2eb95aa313a57a626868dd9c416ab818ba6bba6ef35
  support: supports
  summary: The reviewed S288C protein entry links ADH3 to YMR083W, the open reading
    frame scored in the localization atlas.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh2-atlas
  kind: primary_source
  reference: PMID:24150937
  locator: Sheet1, A2305 and B2305, then F, K, P, U, V and AA on row 2305. Headers
    in row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: YMR303C corresponds to ADH2. The calls for control, DTT, peroxide, starvation,
    Pup2-DAmP and MA3 are cytosol, cytosol, cytosol, cytosol, cytosol and cytosol,
    respectively.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-adh2-orf
  kind: database
  reference: UniProtKB:P00331
  locator: '#/genes/0/geneName, #/genes/0/orderedLocusNames/0'
  snapshot_sha256: bd965e7606ec92960bffdbde8cfaece0d4e9f63eb4cdbc778ebd1b0ee07dff0a
  support: supports
  summary: The reviewed S288C protein entry links ADH2 to YMR303C, the open reading
    frame scored in the localization atlas.
  accessed_at: '2026-12-20T14:27:27.728749Z'
- evidence_id: local-nadph-direction
  kind: database
  reference: GO:0032018
  locator: GO 2026-07-26 Semantic SQL, statements with subject GO:0032018, IAO:0000115
    and oio:hasDbXref RHEA:84375.
  snapshot_sha256: 018a7ef0a5bd1c0767abc3d71b413264a25be7579533daf5349f739cd9a122cd
  support: supports
  summary: The GO definition gives oxidation and an exact Rhea link. In reverse, the
    aldehyde, NADPH and a proton are consumed. The alcohol and NADP⁺ are formed. This
    equation cannot establish an NADH-dependent catalyst assignment.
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
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The cytosolic route from isoleucine through Bat2 avoids the unverified
    export from the Bat1 reaction. Six NADH-dependent reductions of 2-methylbutanal
    lack individual forward confirmation. Adh3 has a soluble matrix pool. The inner
    membrane assignment remains a prediction.
  target_ids:
  - WikiPathways:WP178
  evidence_ids:
  - native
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
  - local-adh4-entry
  - local-adh3-orf
  - local-adh2-atlas
  - local-adh2-orf
  - local-nadph-direction
  - local-solubility-repeats
  - local-med-2937632
  - local-med-10940011
  - local-med-2188098
  - local-med-2943982
  - local-med-3550419
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Bap2 contributes to cellular uptake. Avt1 supports vacuolar uptake, and
    preloaded vesicles release isoleucine. Cytosolic Bat2 can supply decarboxylation.
    Three individual enzymes have forward NADPH assays. The model balances transport
    and both reduction reactions. The Adh2 reporter was cytosolic in all six atlas
    conditions. The mitochondrial map classified both Adh3 and Adh4 as soluble. Checked
    the original latency controls, the alkali fractions, the ADH3 import comparisons
    and the solubility and proximity tables. Compared the protein assignments with
    the yeast locus records and reporter calls. Checked the reversed GO equation against
    all five NADPH reaction roles and its Rhea cross-reference.
  target_ids:
  - WikiPathways:WP178
  evidence_ids:
  - native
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
  - local-adh4-entry
  - local-adh3-orf
  - local-adh2-atlas
  - local-adh2-orf
  - local-nadph-direction
  - local-solubility-repeats
  - local-med-2937632
  - local-med-10940011
  - local-med-2188098
  - local-med-2943982
  - local-med-3550419
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: Keep both findings open. The compartment model identifies the untested
    transfers. The direct cytosolic route requires neither one. The three NADPH assays
    and the unidentified commercial NADH preparation have different scopes.
  target_ids:
  - WikiPathways:WP178
  evidence_ids:
  - native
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
  - local-adh4-entry
  - local-adh3-orf
  - local-adh2-atlas
  - local-adh2-orf
  - local-nadph-direction
  - local-solubility-repeats
  - local-med-2937632
  - local-med-10940011
  - local-med-2188098
  - local-med-2943982
  - local-med-3550419
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - WikiPathways:WP178
  evidence_ids:
  - projection
findings:
- finding_id: aminotransferase
  issue_key: isoleucine-degradation-20261212-aminotransferase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Mitochondrial transfer from the Bat1 reaction remains unresolved
  description: Bat1 is a soluble matrix enzyme. The mitochondrial preparation was
    assayed toward isoleucine synthesis. A truncated purified Bat1 can also catalyze
    breakdown. The iMM904 reconstruction permits export of the resulting keto acid
    by reversing 3MOPtm. The transport reaction lacks a gene assignment. The low exchange
    signal in the Oac1 comparison used ketomethylvalerate of unspecified stereochemistry.
    It cannot establish export of the S isomer.
  target_ids:
  - WikiPathways:WP178
  field_paths:
  - mechanistic_edges[id=causal-review-11]
  - mechanistic_edges[id=causal-review-12]
  - mechanistic_edges[id=isoleucine-transamination-handoff]
  - mechanistic_edges[id=causal-review-1]
  - mechanistic_edges[id=causal-review-2]
  - mechanistic_edges[id=causal-review-5]
  - mechanistic_edges[id=matrix-keto-acid-input]
  - mechanistic_edges[id=matrix-keto-acid-output]
  - mechanistic_edges[id=bat1-to-mitochondrial-keto-acid-export]
  - mechanistic_edges[id=exported-keto-acid-to-decarboxylation]
  - mechanistic_edges[id=ile-uptake-to-bat2]
  - mechanistic_edges[id=ile-release-to-bat2]
  evidence_ids:
  - native
  - isoleucine-label
  - primary
  - adh6-adh7
  - bat-kinetics
  - adh1-oxidation
  - source-definition
  - ypr1-identity
  - gre2-reference
  - patent-adh1-forward
  - patent-gre2-nadph
  - patent-adh6-kinetics
  - patent-adh7-extract
  - pdc5-thdp-extracts
  - predecessor
  - source-bindings
  - bat1-identity
  - bat2-identity
  - bat-growth
  - bat-purified
  - bat-readout
  - bat-fractions
  - bat-fluorescence
  - bat-gfp
  - tagged-yeast-atlas
  - carrier-comparison
  - ile-model-bat2
  - ile-model-bat1
  - ile-model-keto-acid
  - ile-model-amino-acid
  - ile-model-export
  - ile-keto-transport
  - ile-matrix-reverse
  - ile-bat-comparison
  - ile-oac1-control
  - ile-model-pdc
  - ile-direct-recovery
  - ile-release-setup
  normalization_reason: The isotope study identifies the keto acid in supernatant
    without resolving the compartment, stereochemical state or a route from Bat1.
    The existing cytosolic handoff retains its Bat2 restriction.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoleucine-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001049Z-isoleucine-degradation-yeast-causal-graph
    finding_id: aminotransferase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-isoleucine-bat-ypr1-assays
    finding_id: aminotransferase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-isoleucine-degradation-evidence-levels
    finding_id: aminotransferase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261217T093311Z-isoleucine-yeast-isotope-evidence
    finding_id: aminotransferase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261219T005553Z-yeast-isoleucine-bat-activity-and-zinc-response
    finding_id: aminotransferase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261220T064742Z-yeast-isoleucine-transport-and-aldehyde-compartments
    finding_id: aminotransferase
  disposition_reason: Keep the matrix connection open. Transport of isoleucine at
    the plasma membrane and vacuole can explain access to cytosolic Bat2. Those experiments
    and the separate model reaction for mitochondrial isoleucine concern the amino
    acid. The model supplies a balanced route for its keto acid without showing flux
    across mitochondrial membranes.
- finding_id: aldehyde-reductase
  issue_key: isoleucine-degradation-20261212-aldehyde-reductase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Individual NADH-dependent isozyme contributions remain unresolved
  description: A commercial yeast preparation reduced 2-methylbutanal with NADH. The
    forward Adh1 comparison gives no donor and the NAD⁺ assay tested oxidation. The
    model places Adh3 in mitochondria and permits entry of aldehyde through 2MBALDtm.
    Its cytosolic ADH4 assignment conflicts with the protein localization. The six
    individual NADH reactions remain predictions. Ypr1, Adh6 and Adh7 have separate
    NADPH assays. The attribution of the Gre2 panel remains uncertain. Adh3 import
    and matrix activity were measured with other substrates or readouts. The proteome
    map places mitochondrial Adh4 in the matrix. Its use in the modeled cytosolic
    reaction remains uncertain.
  target_ids:
  - WikiPathways:WP178
  field_paths:
  - mechanistic_edges[id=causal-review-8]
  - mechanistic_edges[id=causal-review-9]
  - mechanistic_edges[id=causal-review-10]
  - mechanistic_edges[id=added-P00330-catalysis]
  - mechanistic_edges[id=added-P00331-catalysis]
  - mechanistic_edges[id=added-P07246-catalysis]
  - mechanistic_edges[id=causal-review-4]
  - mechanistic_edges[id=nadph-reduction-material-4]
  - mechanistic_edges[id=isoleucine-decarboxylation-handoff]
  - mechanistic_edges[id=location-P10127-0005739]
  - mechanistic_edges[id=mitochondrial-aldehyde-input]
  - mechanistic_edges[id=mitochondrial-aldehyde-output]
  - mechanistic_edges[id=decarboxylation-to-mitochondrial-aldehyde-transfer]
  - mechanistic_edges[id=mitochondrial-aldehyde-to-nadh-reduction]
  - mechanistic_edges[id=cofactor-ae583f346b28]
  - mechanistic_edges[id=gre2-nadph-reduction]
  - mechanistic_edges[id=isoleucine-aldehyde-to-nadph-1]
  - mechanistic_edges[id=location-P00330-0005737]
  - mechanistic_edges[id=location-P00331-0005737]
  - mechanistic_edges[id=location-P07246-0005759]
  - mechanistic_edges[id=location-P07246-0005743]
  - mechanistic_edges[id=nadph-reduction-material-1]
  - mechanistic_edges[id=nadph-reduction-material-2]
  - mechanistic_edges[id=nadph-reduction-material-3]
  - mechanistic_edges[id=nadph-reduction-material-5]
  - mechanistic_edges[id=adh3-gfp-mitochondria]
  - mechanistic_edges[id=adh2-gfp-cytosol]
  - mechanistic_edges[id=adh4-matrix-candidate]
  evidence_ids:
  - native
  - isoleucine-label
  - isoleucine-genetics
  - alcohol-panel
  - primary
  - adh1-oxidation
  - ypr1-identity
  - adh6-adh7
  - gre2-reference
  - patent-adh1-forward
  - patent-gre2-nadph
  - predecessor
  - source-bindings
  - adh-genetics
  - adh1-direction
  - adh6-reduction
  - adh7-reduction
  - adh6-zinc-pair
  - adh6-zinc-single
  - tagged-yeast-atlas
  - adh1-identity
  - adh3-identity
  - adh4-identity
  - zap1-identity
  - adh-zinc-response
  - adh1-zinc-sites
  - adh4-metal-comparison
  - adh4-annotation
  - ile-amyl-alcohol-limit
  - ile-model-aldehyde
  - ile-aldehyde-transport
  - ile-model-ald-transfer
  - ile-model-matrix-nadh
  - ile-model-cytosolic-nadh
  - ile-model-nadph
  - ile-adh4-metal-assay
  - ile-adh4-iron-proposal
  - ile-adh1-zinc-count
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
  - local-nadph-direction
  - local-adh2-atlas
  - local-adh2-orf
  - local-adh3-orf
  normalization_reason: Whole-cell product labeling and GC-MS cannot select among
    the possible donors or identify individual ADH proteins. The independent NADPH
    measurements and the conflicting attribution of the Gre2 panel retain their earlier
    scopes.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoleucine-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001049Z-isoleucine-degradation-yeast-causal-graph
    finding_id: aldehyde-reductase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-isoleucine-bat-ypr1-assays
    finding_id: aldehyde-reductase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-isoleucine-degradation-evidence-levels
    finding_id: aldehyde-reductase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261217T093311Z-isoleucine-yeast-isotope-evidence
    finding_id: aldehyde-reductase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261219T005553Z-yeast-isoleucine-bat-activity-and-zinc-response
    finding_id: aldehyde-reductase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261220T064742Z-yeast-isoleucine-transport-and-aldehyde-compartments
    finding_id: aldehyde-reductase
  disposition_reason: Keep the isozyme finding open. Recovery of labeled alcohol does
    not distinguish donors or localize reduction. Neither the metal counts nor the
    expression data identify the enzyme in the commercial preparation. The ALCD22yi
    rule lists YBR036C, distinct from the assayed Adh7 locus YCR105W. No Csg2 activity
    was inferred.
actions:
- action_id: resolve-aminotransferase
  description: Retain the two enzyme assignments and their distinct localizations.
    Seek measured mitochondrial export of (S)-3-methyl-2-oxopentanoate in the relevant
    yeast background. Keep the Oac1 comparison separate from any positive transport
    assignment.
  finding_ids:
  - aminotransferase
  target_ids:
  - WikiPathways:WP178
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoleucine-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Find primary evidence for each exact enzyme/material pair.
  - Distinguish whole-cell genetics, extract activity and purified assays.
  - Verify donor, expression host, tag, reaction direction and compartment scope.
- action_id: resolve-aldehyde-reductase
  description: Retain the low Adh1 forward signal with its donor unspecified, the
    donor-specific but incompletely characterized Gre2 panel, and the independently
    purified NADPH preparations. Seek matched individual forward NADH assays and experimental
    evidence for physiological mitochondrial transfer.
  finding_ids:
  - aldehyde-reductase
  target_ids:
  - WikiPathways:WP178
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoleucine-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Find primary evidence for each exact enzyme/material pair.
  - Distinguish whole-cell genetics, extract activity and purified assays.
  - Verify donor, expression host, tag, reaction direction and compartment scope.
limitations:
- The named enantiomer of the 2-methylbutanal tested in the reductase assays was unspecified.
- The S150 extract comparison measured reductase activity. It provides no fractional
  estimate of the integrated flux in growing cells.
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
- Mitochondrial keto acid export remains a model prediction. The comparator transport
  measurement lacks a specified stereoisomer.
- The NADPH equation establishes the roles of the aldehyde, donor, proton, alcohol
  and oxidized cofactor. It cannot identify an NADH-dependent enzyme.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261220T064742Z-yeast-isoleucine-transport-and-aldehyde-compartments
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- Bat2 supports a cytosolic route. Using a mitochondrial Bat1 product in that route
  would require an additional transfer. The direct NADPH measurements and a commercial
  NADH preparation leave the six proposed NADH-dependent enzyme assignments unresolved.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
