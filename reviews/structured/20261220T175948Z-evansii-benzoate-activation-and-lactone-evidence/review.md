# Scientific successor review of benzoyl-CoA degradation I (aerobic)

- Review: 20261220T175948Z-evansii-benzoate-activation-and-lactone-evidence
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-20T17:59:42.671277Z
- Finished UTC: 2026-12-20T17:59:48.462827Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The KB740 aerobic ligase supplies benzoyl-CoA for the Box reactions. A tagged A. evansii ORF 1 protein hydrolyzed benzoyl-CoA. ORF 2 is a candidate for opening the tentative lactone. The seven-reaction route retains four unresolved lower enzyme assignments.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base cb0102213eacc450b70309da4a11f3105de9d87d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-1361 | data/pathways/benzoyl-coa-degradation-i-aerobic.yaml | maintained | benzoyl-CoA degradation I (aerobic) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/benzoate-activation-and-ligase-regulation-1220/kgx | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:PWY-1361 | 8448 passed, 3 skipped, 22 warnings in 8545.34s (2:22:25) |
| git diff --check | passed | True | MetaCyc:PWY-1361 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:PWY-1361.

The KB740 aerobic ligase supplies benzoyl-CoA for the Box reactions. A tagged A. evansii ORF 1 protein hydrolyzed benzoyl-CoA. ORF 2 is a candidate for opening the tentative lactone. The seven-reaction route retains four unresolved lower enzyme assignments.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:PWY-1361.

The aerobic ligase assignment agrees with the deposited ORF 7 and both N-terminal reports. The substrate comparison separates the purified enzyme from mixed fractions. The thioesterase reaction retains its construct qualifier. The formal partial reactions sum to the ligase equation. The tracer table separates benzoate from residual thioester. The NMR data distinguish the open chain and the possible lactone. Table II and Figure 8 agree on the product numbers despite a conflicting sentence on page 25004. The protein annotation and article propose different directions for ORF 2.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: MetaCyc:PWY-1361.

Keep the single major finding open. The lower product assignments and the ORF 2 proposal clarify a possible side reaction. They leave the four lower catalysts, the sequence of reactions and the absolute configuration of the observed hydroxy product unresolved.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:PWY-1361.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### box-lower-catalysts: KB740 tracer products and an ORF 14 candidate narrow the four unresolved lower Box enzyme assignments

major / open / confirmed; issue key: box-20261212-kb740-lower-catalysts.

The proposed lactone opening by ORF 2 (AAN39366.1) is distinct from the hydration in the seven-step route. NMR supports an open-chain product alongside a tentative lactone. Their recovery cannot establish the in vivo order or C3 configuration. The sequence record suggests lactonization while the article proposes hydrolysis. ORF 14 (AAN39378.1) remains a candidate for thiolysis. The KB740 isomerase, hydratase, dehydrogenase and thiolase still lack direct functional assignments.

## Recommended Actions And Acceptance Checks

### verify-box-lower-catalysts

Seek direct KB740 assignments for isomerization, hydration, oxidation and thiolysis. Distinguish formation of the lactone during isolation from a physiological branch. Resolve the proposal for ORF 2 separately from the reaction order, C3 stereochemistry and activity of ORF 14.

- Verify enzyme identity, strain, reaction substrates/products and primary assay or genetic evidence for each proposed lower activity.
- Keep KB740, EbN1, CIB and LB400 evidence separate and save any supported change through native history with a successor assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/benzoyl-coa-degradation-i-aerobic.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 99 top-level edges and 102 references. The aerobic ligase assignment agrees with the deposited ORF 7 and both N-terminal reports. The substrate comparison separates the purified enzyme from mixed fractions. The thioesterase reaction retains its construct qualifier. The formal partial reactions sum to the ligase equation. |
| predecessor | reviews/structured/20261219T041727Z-evansii-boxab-cofactors-and-ring-cleavage/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Keep the single major finding open. The lower product assignments and the ORF 2 proposal clarify a possible side reaction. They leave the four lower catalysts, the sequence of reactions and the absolute configuration of the observed hydroxy product unresolved. |
| projection | Final generated record page and KGX export for MetaCyc:PWY-1361; .temp/causal-graphs-2026-12-10/benzoate-activation-and-ligase-regulation-1220/final-projection-reading.json and .temp/causal-graphs-2026-12-10/benzoate-activation-and-ligase-regulation-1220/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients, endpoint qualifiers and two inferred steps of benzoate activation match the updated record. The source mappings are unchanged. The primary and auxiliary source files are distinguished by their checksums. |
| source-bindings | research/causal_graphs/2026-12-10/benzoate-activation-and-ligase-regulation-1220-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The aerobic ligase assignment agrees with the deposited ORF 7 and both N-terminal reports. The substrate comparison separates the purified enzyme from mixed fractions. The thioesterase reaction retains its construct qualifier. The formal partial reactions sum to the ligase equation. |
| kb740-trans-product | PMID:11306574; Zaar et al., JBC 276, p. 24997 bacterial cultures; p. 25000 Fig. 4A; p. 25001 Table II compound 20 H-2 and text; p. 25002 separate thermophile experiment. | supports | The 2001 paper names KB740 and prints DSM6869. KB740 extract product 2 had H-2 at 6.10 ppm and a 15 Hz coupling, supporting trans-2,3-dehydroadipyl-CoA. Under the separate thermophile conditions, product 4 had 7 Hz couplings supporting the cis-3,4 assignment. |
| kb740-hydroxy-product | PMID:11306574; Zaar et al., pp. 25000–25001, KB740 product fraction 1, Table II compounds 21 and 22 and Results; pp. 25003–25004 Fig. 8 and discussion. | supports | KB740 fraction 1 contained 3-hydroxyadipyl-CoA and a tentatively assigned 3,6-lactone in an estimated 1:2 open-chain-to-lactone ratio after isolation. The two possible routes and C3 absolute configuration were unresolved by the reported experiment. |
| kb740-orf14 | PMID:12399500; Gescher et al., J. Bacteriol. 184, Table 4, ORF 14 and following thiolase comparison row; Results on the predicted ORF 14 product. | supports | The authors identify ORF 14 as a candidate based on sequence similarity. Table 4 includes a 68% identity comparison to the Acinetobacter thiolase. The KB740 ORF was not assayed for catalytic activity in this study. |
| lb400-source-name | UniProtKB:Q13WK4; Original unreviewed entry 124, sequence 1. Source submission, Bxe_A1420 locus, organism and protein name. | supports | The deposited name assigns the LB400 chromosomal protein to semialdehyde oxidation at source-annotation scope. |
| lb400-primary | hdl:1828/3640 https://hdl.handle.net/1828/3640; Author dissertation, chapter 4 pp. 72–87, especially Methods pp. 73–74, Tables 5–6 p. 77 and the cofactor density description on pp. 83–85. | supports | The CoA semialdehyde was untested. With propionaldehyde the Km was 40.0 µM for NADP+ and 501 µM for NAD+. Heptaldehyde had the highest reported efficiency in the aldehyde panel. |
| lb400-structure | DOI:10.2210/pdb2vro/pdb https://www.rcsb.org/structure/2VRO; Original wwPDB mmCIF. _struct_ref, _struct_ref_seq, _refine.ls_d_res_high, _pdbx_entity_nonpoly and _atom_site. | supports | Both deposited chains align to Q13WK4. The 1.60 Å model contains NDP and ETE or P6G fragments. It does not model the native aldehyde. |
| lb400-paper | PMID:18462753 https://doi.org/10.1016/j.jmb.2008.04.031; Indexed original author abstract, compound preference and NADPH-bound structural model. | supports | The abstract reports a preference for linear aldehydes and NADP+. The author chapter specifies the individual substrates used. |
| evansii-cluster | https://www.ncbi.nlm.nih.gov/nuccore/AF548005.1; AF548005.1, taxon and reference fields, ORFs 9 and 11–14 and ORIGIN. Compare PMID 12399500, Tables 2 and 5. | supports | Independent translation matches each GenPept sequence. The single ambiguity at 18923 lies outside these CDSs. The published pairs for fragments 4, 7 and 8 span 903, 594 and 722 bp. Table 5 gives 862, 593 and 721. The fragment 4 interval includes part of ORF 9. |
| evansii-box-genes | PMID:12399500; Tables 2–5, Figs. 3–6, Results on organization and induction, the boxA mutant, and Discussion of lower pathway order. | supports | The protein data place BoxB at ORF 12 and BoxA at 13 despite the switched caption. A boxA insertion impaired growth on benzoate. Sequence similarity supports the proposed ORF 14 role. The order of the lower intermediates could not be assigned from their detection. |
| evansii-genpept-a | NCBIProtein:AAN39377.1; Nine-entry GenPept XML, GBSeq[3], taxon, CDS and sequence. | supports | The ORF 13 translation spans 414 residues and agrees throughout with Q9AIX6. Entry 1, the KB740 BoxA record AAK00600.1, has the same sequence. |
| evansii-genpept-b | NCBIProtein:AAN39376.1; Nine-entry GenPept XML, GBSeq[4], taxon, CDS and sequence. | supports | The ORF 12 translation spans 473 residues and agrees throughout with Q9AIX7. Entry 2, the KB740 BoxB record AAK00599.1, has the same sequence. |
| evansii-genpept-c | NCBIProtein:AAN39375.1; Nine-entry GenPept XML, GBSeq[5], taxon, CDS and sequence. | supports | The ORF 11 translation spans 555 residues and agrees throughout with Q84HH6. The original hydratase/isomerase name does not demonstrate lower-route hydration. |
| evansii-genpept-d | NCBIProtein:AAN39373.1; Nine-entry GenPept XML, GBSeq[6], taxon, CDS and sequence. | supports | The ORF 9 translation spans 515 residues and agrees throughout with Q84HH8. The coding sequence lies on the opposite strand from boxCBA. |
| evansii-orf14 | NCBIProtein:AAN39378.1; GenPept record updated 2005-04-11. Check definition, taxon 59406, coded_by and sequence. | supports | The protein named 3-ketoadipyl-CoA thiolase maps to AF548005.1 positions 16408–17616 and has 402 residues. Its name and sequence identify a candidate. Neither constitutes evidence of turnover. |
| evansii-reductase | UniProtKB:Q9AIX6; Version 108, cofactors, subunit, induction and AF548005 cross-reference. | supports | UniProt assigns one FAD and two cubanes per BoxA subunit, citing the earlier work. The KB740 sequence and induction annotations agree with the expression comparisons. |
| evansii-epoxidase | UniProtKB:Q9AIX7; Version 80, cofactor, subunit and induction fields and AF548005 cross-reference. | supports | The BoxB record links to the generic iron cation and describes a monomer. Assembly stoichiometry of active BoxAB remains open. |
| evansii-induction-c | UniProtKB:Q84HH6; Induction and subunit comments, protein sequence and nucleotide cross-references. | supports | The reviewed BoxC entry cites PMID 12399500 for benzoate induction. This expression response does not identify a directly bound effector. |
| evansii-induction-d | UniProtKB:Q84HH8; Induction and subunit comments, protein sequence and nucleotide cross-references. | supports | The reviewed BoxD entry cites PMID 12399500 for benzoate induction. This expression response does not identify a directly bound effector. |
| evansii-boxa-old | PMID:11222587; PMC95084, Results on iron, sulfur and FAD, sections 38 and 49 and Figs. 2 and 6. | supports | The original preparation yielded 0.72 FAD per nominal dimer by Lowry normalization. Iron and sulfur estimates varied with protein quantitation. The motif comparison is distinct from subunit stoichiometry measurements. |
| evansii-boxa-cofactors | PMID:21672639; Europe PMC Core resultList.result[0].abstractText, cofactor and oxygen sensitivity statements. Abstract only. | supports | The authors report one FAD and two [4Fe-4S] clusters per BoxA monomer. They distinguish oxygen-damaged centers. The indexed abstract does not provide a full preparation or occupancy analysis. |
| evansii-reconstitution | PMID:15458418; Original PDF, pp. 226 and 229–230, wild-type iron measurements, His6-BoxB, Figs. 8–9. | supports | Wild-type BoxB gave 1.6 and 1.3 irons per protein by two methods. In the later tagged series, adding BoxC accelerated consumption and allowed near-complete conversion. The rate effects survive the subsequent product correction. |
| evansii-ring-opening | PMID:15916608; Original PDF, pp. 1589–1594 and 1596. Table 2, Fig. 5, formate assay, semicarbazone and proposed explanations of stimulation. | supports | MBP-BoxC cleaved preformed substrate without oxygen. The coupled assay gave 0.8 NADH per substrate. NMR supported a 3,4-unsaturated semialdehyde and left geometry unresolved. The older dihydrodiol assignment has since changed. |
| evansii-aldh | PMID:16585753; PMC1446997, Figs. 1, 2 and 4, Table 1, sections 12–13 and 20–27. | supports | The dedicated MBP-BoxD assay shows NADP+ reduction. The acid and lactone share a mass, while five linked carbon signals support the acid. The drawing in Fig. 4 differs from Fig. 1A and the HPLC cis assignment. Fig. 1B and the introduction place boxC at ORF 11 despite the conflicting thiolase number in the Discussion. |
| evansii-oxygen | PMID:20452977; PMC2898338, Tables 1–2, Figs. 1 and 3–6. Experimental procedures 12–13, Results 22–26 and Discussion 32. | supports | The isolated BoxAB product gains one oxygen and reacts with an epoxide trap. The corrected limiting-substrate series supports equal consumption of substrate, oxygen and NADPH despite conflicting BoxC amounts. The semialdehyde exchanges oxygen with water. The lower sequence is drawn as unresolved. |
| evansii-diiron | PMID:21632537; PMC3190730, preparation, ICP-OES and Mössbauer measurements, Table 1, Fig. 2 and structural analysis. | supports | Tagged KB740 BoxB contained 2.1 ± 0.1 irons per monomer. The substrate-bound model does not discriminate mixed from fully reduced iron. Neither the modeled oxygen position nor the epoxide pose directly establishes product stereochemistry. |
| cib-control | PMID:22303008; PMC3322966, Table 1, Fig. 3, Figs. 5–6 and 8–9 and accompanying Results. | supports | The native CIB insertion comparisons and aerobic E. coli reporters distinguish BoxR and BzdR repression. The BoxR reporter plasmid carries His6-boxR. The binding assays use cell extracts. The anaerobic RNA comparisons do not measure epoxide production. |
| evansii-model-3per | DOI:10.2210/pdb3per/pdb; 3PER mmCIF, _entity_poly, _struct_ref_seq, _struct_ref_seq_dif and _atom_site. Author chains A, B, FE residues 1001 and 1002. | supports | The 2.1 Å model spans Q9AIX7 residues 1–473 plus an eight-residue C-terminal tag. Each chain has two modeled iron atoms and phosphate (PO4). The iron pairs are 3.485–3.569 Å apart across the 2 chains. |
| evansii-model-3pf7 | DOI:10.2210/pdb3pf7/pdb; 3PF7 mmCIF, _entity_poly, _struct_ref_seq, _struct_ref_seq_dif and _atom_site. Author chains A, B, FE residues 1001 and 1002. | supports | The 1.903 Å model spans Q9AIX7 residues 1–473 plus an eight-residue C-terminal tag. Each chain has two modeled iron atoms and malonate (MLA). The iron pairs are 3.425–3.459 Å apart across the 2 chains. |
| evansii-model-3q1g | DOI:10.2210/pdb3q1g/pdb; 3Q1G mmCIF, _entity_poly, _struct_ref_seq, _struct_ref_seq_dif and _atom_site. Author chains A, B, C, D, FE residues 1001 and 1002. | supports | The 2.5 Å model spans Q9AIX7 residues 1–473 plus an eight-residue C-terminal tag. Each chain has two modeled iron atoms and a hydroxo species (OH) in the PEG crystal form. The iron pairs are 3.389–3.491 Å apart across the 4 chains. |
| evansii-model-3pm5 | DOI:10.2210/pdb3pm5/pdb; 3PM5 mmCIF, _entity_poly, _struct_ref_seq, _struct_ref_seq_dif and _atom_site. Author chains A, B, C, D, FE residues 1001 and 1002. | supports | The 2.3 Å model spans Q9AIX7 residues 1–473 plus an eight-residue C-terminal tag. Each chain has two modeled iron atoms and benzoyl-CoA (BYC). The iron pairs are 3.335–3.735 Å apart across the 4 chains. |
| cluster-spots | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3b8f/151953/4f7dbf946f32/jb2220616003.jpg; PMC151953, Fig. 3A–B, soluble-protein comparison. | supports | The benzoate panel marks spots 1 and 3. The matching Table 3 rows assign the observed N termini to ORFs 12 and 11. |
| cluster-caption | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3b8f/151953/99edead50282/jb2220616004.jpg; PMC151953, Fig. 4, ORFs 9–14, junctions 4–9 and the caption. | supports | The arrow order and length differences support ORF 12 as the larger component. The names in the caption conflict with the peptide assignments and the actual translations. |
| cluster-junctions | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3b8f/151953/b669ede9b6a6/jb2220616005.jpg; PMC151953, Fig. 5, lanes 8–13. See Table 5, rows 7 and 8. | supports | Both benzoate lanes at 100-fold dilution show bands. The paired malate samples lack them. Both genomic controls show bands. |
| cluster-proposal | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3b8f/151953/a189de2ca0bf/jb2220616006.jpg; PMC151953, Fig. 6, bottom left. Compare Discussion of proposed functions. | supports | The drawing assigns ORF 14 to the final cleavage yielding succinyl-CoA and acetyl-CoA. The scheme also includes earlier product names that were later revised. |
| aldehyde-gene-map | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a4a8/1446997/7b47cd1b4ffe/zjb0080656710001.jpg; PMC1446997, Fig. 1A–B, compound 11 and ORFs 9–14. | supports | The drawing identifies thiolase as ORF 14 and BoxC as ORF 11. The proposed acid has the cis geometry. |
| aldehyde-transfer | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a4a8/1446997/8f846578c8e4/zjb0080656710002.jpg; PMC1446997, Fig. 2A–D, HPLC comparison. | supports | The aldehyde peak near 33 min in C disappears as an acid peak near 22 min appears in D. Early products in C are not resolved individually. |
| aldehyde-nmr | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a4a8/1446997/e8a6e6f3385a/zjb0080656710004.jpg; PMC1446997, Fig. 4, labeled positions and inset. | supports | The five linked resonances support the unsaturated acid. The drawing has C2 and C5 on opposite sides of the alkene. The Fig. 1A scheme and HPLC text give the cis assignment. |
| epoxide-ratios | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f14a/2898338/1f1cdc8f2e5f/zbc031102359t001.jpg; PMC2898338, Table 1, limits and NADPH loss. | supports | Oxygen limitation gives 0.235 mM NADPH consumption. With limiting benzoyl-CoA at 0.1 and 0.05 mM, the corresponding values are 0.102 and 0.052 mM. |
| epoxide-mass | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f14a/2898338/529a0487f4e5/zbc0311023590001.jpg; PMC2898338, Fig. 1A–B, 7 min product. | supports | The protonated peak at 888.144 and sodium adduct at 910.127 support uptake of a single oxygen atom. |
| epoxide-label | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f14a/2898338/279734971ac0/zbc0311023590003.jpg; PMC2898338, Fig. 3, mass envelope. See Table 2 footnote a. | supports | The mass pair near 888 and 890 appears with half-labeled oxygen. The calculated ratio corrects for carbon isotope overlap. |
| epoxide-exchange | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f14a/2898338/da092abb4d22/zbc0311023590004.jpg; PMC2898338, Fig. 4B, incorporation into isolated semialdehyde. | supports | The exchange half-time is marked at 47 min. The isolated aldehyde can lose label during workup. |
| epoxide-trapping | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f14a/2898338/0ff9b6f35607/zbc0311023590005.jpg; PMC2898338, Fig. 5B, D and E. | supports | DTC trapping allows conversion to proceed and gives a derivative at m/z 1037.177. The epoxide to oxepin interconversion remains proposed. |
| iron-ligands | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/2462/3190730/be8f68d6eaed/zbc0371172090002.jpg; PMC3190730, Fig. 2B–D, ligand overlay and density. | supports | Two iron atoms lie near bound benzoyl-CoA. The authors distinguish substrate density from the modeled oxygen and epoxide. |
| cib-reporter | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/cf6b/3322966/9fb6a22bf7c8/zbc0151202180003.jpg; PMC3322966, Fig. 3A–B, CIB RNA and aerobic reporters. | supports | A CIB boxR disruption relieves repression without benzoate. The separate plasmid comparison decreases both promoter readouts with BoxR. |
| cib-shift | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/cf6b/3322966/fd2e536c7eb3/zbc0151202180005.jpg; PMC3322966, Fig. 5A–C, binding and competition. | supports | In panel B lane 5, the free probe returns with benzoyl-CoA. Lanes 6 and 7 retain slower species with the two alternative compounds. |
| cib-protection | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/cf6b/3322966/2ff4fef84e19/zbc0151202180006.jpg; PMC3322966, Fig. 6A, lanes 9–12 and B, lanes 9–11. | supports | Benzoyl-CoA removes the protected pattern from each strand. Benzoate and phenylacetyl-CoA retain it. |
| cib-cross | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/cf6b/3322966/41a3f384d8d2/zbc0151202180008.jpg; PMC3322966, Fig. 8B, E and F, heterologous comparisons. | supports | The extract shifts the box probe. BzdR lowers PX and PD reporter readouts in separate assays. |
| cib-native | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/cf6b/3322966/d5727c3ca389/zbc0151202180009.jpg; PMC3322966, Fig. 9, filled bars for boxD. | supports | Both disruptions raise the anaerobic alanine readout. The double mutant shows the largest effect. The hatched series pertains to the other promoter. |
| box-cell-tracer | PMID:11306574; Zaar et al., printed p. 24999, intact A. evansii cells, paragraph spanning the HPLC comparison, and p. 25000, continuation. | supports | After 15 seconds, 5% of the initial label from benzoate coeluted with authentic benzoyl-CoA. That peak disappeared by 10 minutes. The authors report no labeled intermediate coeluting with 3-hydroxybenzoate, gentisate or 3-hydroxybenzoyl-CoA in the comparison. |
| box-extract-label | PMID:11306574; Zaar et al., p. 25000, Table I, first and last rows and footnote. See Fig. 3A and the A. evansii extract discussion on the same page. | supports | After five minutes with NADPH, 27.5% of input benzoyl-CoA label remained as substrate and 6.2% appeared as benzoate. Products 1, 2 and 3 accounted for 40.5%, 8.4% and 8%. The benzoate substitution row records 100% residual benzoate. |
| box-hydrolysis-control | PMID:11306574; Zaar et al., p. 25000, Table I, rows without cofactors and without extract. See Results below Table I, hydrolysis paragraph. | supports | The extract without added cofactors gave 94% residual benzoyl-CoA label and 6% benzoate. Without extract, all label remained as substrate. The authors interpret a minor fraction as hydrolysis to benzoate and CoA and tentatively invoke nonspecific thioesterases. |
| box-trans-coupling | PMID:11306574; Zaar et al., Table II, p. 25001, compound 20, and Fig. 7, p. 25003. Compare p. 25001, paragraph on product 3. | supports | Product 2 gave a 15 Hz coupling for H2, supporting the trans double bond. Product 3 yielded the same NMR pattern after isolation. The authors entertain decay or isomerization during isolation. The pattern cannot identify a specific isomerase. |
| box-lactone-order | PMID:11306574; Zaar et al., p. 25003, Fig. 8, products 1 and 2, and last paragraph. See p. 25004, opening paragraphs on the order of formation. | supports | The scheme shows interconversion of compounds 21 and 22. Its text considers direct hydration of 20 to 21 and also formation of 22 followed by opening to 21. The product kinetics do not establish the order or identify a catalyst. |
| box-cluster-gap | PMID:12399500; Results, #sec24, paragraph following the description of ORF 15. See Discussion, #sec26, proposed oxidation and thiolysis. | supports | The sequenced cluster lacked an assigned hydroxyacyl-CoA dehydrogenase. The authors also question whether another hydratase or isomerase would be needed. A possible contribution from primary metabolism leaves individual catalysts and the electron acceptor untested. |
| box-product-pair | PMID:11306574; Zaar et al., Table II, p. 25001, C3 rows for compounds 21 and 22, and Fig. 5 on p. 25002. See the accompanying assignment of product 1. | supports | Product 1 contained two labeled species. C3 resonated at 67.46 ppm in open-chain compound 21 and 78.14 ppm in compound 22. The authors tentatively assign 22 as the 3,6-lactone. The estimated 22 to 21 ratio of 2 to 1 applies to the NMR sample. |
| box-kinetics-number | PMID:11306574; Zaar et al., p. 25004, kinetics paragraph. Compare p. 25001, Table II, and p. 25003, Fig. 8, compounds 18 and 22. | supports | The kinetics paragraph associates product 4 with compound 22. Table II and Fig. 8 both assign product 4 to 18 and put lactone 22 in product 1 with 21. That sentence cannot establish early formation of the lactone. |
| box-recovery-shift | PMID:11306574; Zaar et al., p. 25000, Results, extract products, first paragraph after Table I. See pp. 25001–25002, Table II and Fig. 5. | supports | On rechromatography of product 1, about 70% of the radioactivity remained at 17 minutes and 30% appeared at 28 minutes. The authors infer partial conversion during isolation. These peak areas do not give a cellular lactone to acid ratio. |
| box-unspecified-hydroxy | CHEBI:71038; ChEBI 255, CHEBI:71038, IAO:0000115, chemrof:smiles_string, charge and formula. Compare CHEBI:49303, 70990 and 132183 in the same selection. | supports | The neutral C27H44N7O20P3S structure has a hydroxyl at C3 with unspecified configuration. CHEBI:49303 instead places it at C2. The (3S) pentaanion CHEBI:132183 is more specific than the tracer assignment. |
| box-orf2-hypothesis | PMID:12399500; Table 4, ORF 2, and Results, #sec24, paragraph on ORF 2. Compare Discussion, #sec26, paragraph on conversion of cis-3,4-dehydroadipyl-CoA. | supports | The table lists a predicted 28 kDa lactonase. The authors infer a possible hydrolytic role from hydrolase similarity and the lactone observation. They do not report an isolated ORF 2 reaction. |
| box-orf2-direction | NCBIProtein:AAN39366.1; GBSeq_feature-table, CDS note and Protein product. Compare AF548005.1, ORF 2, note and product. | supports | The record pairs the product label lactonase with a note describing a putative lactonizing enzyme for the 3,6-lactone. The article proposes hydrolysis. The assignment therefore depends on the paper rather than on the product label alone. |
| box-benzoate-reactant | RHEA:10133; Rhea RDF, 10133 / substrates / 10132_L / contains / Participant_10132_compound_1366 / compound / Compound_1366 / accession. | supports | The substrates side of RHEA:10133 lists CHEBI:16150 with coefficient 1. |
| box-activation-equation | PMID:11222587; Results, #sec36, reaction following the fraction activity and preceding the 3-hydroxybenzoate comparison in Table 1. | supports | The authors report conversion of benzoate, MgATP and free CoA into benzoyl-CoA, MgAMP and diphosphate. The written reaction distinguishes the magnesium-associated nucleotides from free CoA. |
| box-purified-ligase | PMID:11222587; Results, #sec37, activity of the purified aerobic enzyme. Compare Table 1, first data row, with the mixed fraction. | supports | The purified aerobic ligase showed 73 U per mg on benzoate and less than 1% activity on 3-hydroxybenzoate. The 94 nmol per minute per mg on 3-hydroxybenzoate in Table 1 belongs to a protein fraction containing more than one activity. |
| box-ligase-fractions | PMID:11222587; Table 1, benzoate column and benzoate-grown row, with Results #sec36 and assay #sec5. Units are nmol per min per mg of protein in the precipitated fraction. | supports | Benzoate activity was 196 after aerobic growth on benzoate, 8 on 3-hydroxybenzoate, 35 on phenylacetate and 56 on acetate. The prose describes the 8 as undetected. The benzoate-grown fraction also gave 94 on 3-hydroxybenzoate. These are mixed fractions. |
| box-early-enzyme | PMID:8335640; Printed p. 4854, Table 2, aerobic column, benzoate, ATP, CoA and mass rows. Compare Results, p. 4855, Kinetic and physicochemical properties. | supports | The KB 740 aerobic enzyme has separate entries for benzoate, ATP and CoA. Native and denaturing estimates are 130 and 56 kDa, respectively. The authors interpret the measurements as a homodimer. |
| box-historical-name | PMID:12399500; Materials and Methods, #sec2, organism paragraph. See Table 3, benzoate-CoA ligase row. | supports | The paper identifies A. evansii KB 740 as the organism previously called Pseudomonas sp. KB 740. The strain paragraph prints DSMZ6869. Table 3 associates the aerobic ligase with ORF 7. |
| box-atp-reactant | RHEA:10133; Rhea RDF, 10133 / substrates / 10132_L / contains / Participant_10132_compound_6372 / compound / Compound_6372 / accession. | supports | The substrates side of RHEA:10133 lists CHEBI:30616 with coefficient 1. |
| box-coa-reactant | RHEA:10133; Rhea RDF, 10133 / substrates / 10132_L / contains / Participant_10132_compound_1264 / compound / Compound_1264 / accession. | supports | The substrates side of RHEA:10133 lists CHEBI:57287 with coefficient 1. |
| box-ligase-product | RHEA:10133; Rhea RDF, 10133 / products / 10132_R / contains / Participant_10132_compound_1419 / compound / Compound_1419 / accession. | supports | The products side of RHEA:10133 lists CHEBI:57369 with coefficient 1. |
| box-amp-product | RHEA:10133; Rhea RDF, 10133 / products / 10132_R / contains / Participant_10132_compound_2590 / compound / Compound_2590 / accession. | supports | The products side of RHEA:10133 lists CHEBI:456215 with coefficient 1. |
| box-coupled-assay | PMID:11222587; Enzymatic assays, #sec5, discrimination of nucleotide products. Results, #sec36, assigned nucleotide and net reaction. | supports | The coupled assay distinguishes AMP from ADP by two versus one NADH oxidations per thioester. The authors assign AMP and write diphosphate in the net equation. NADH in the reporter system is outside that equation. |
| box-early-nucleotide | PMID:8335640; Printed p. 4855, Substrate specificity and products, continuation after Table 2. Compare PMID:11222587, #sec36. | supports | The paper identifies AMP as the product of ATP cleavage and treats the second coproduct as presumptive. Its symbol is distorted in the indexed text. The later KB740 paper explicitly writes diphosphate. |
| box-diphosphate-product | RHEA:10133; Rhea RDF, 10133 / products / 10132_R / contains / Participant_10132_compound_2106 / compound / Compound_2106 / accession. | supports | The products side of RHEA:10133 lists CHEBI:33019 with coefficient 1. |
| box-orf7-accession | NCBIProtein:AAN39371.1; GBSeq, accession-version, length, organism and source taxon. CDS coded_by and product qualifiers, compared with GenBank AF548005.1. | supports | AAN39371.1 is the 529-residue ORF 7 product in taxon 59406. The product is benzoate-CoA ligase. The translation matches the deposited ORF. GenPept identifies the protein independently of the historical activity measurements. |
| box-ligase-read | PMID:11222587; Results, #sec37, purified aerobic ligase, N-terminal read and lower-case convention. Compare the 26-position row in PMID:12399500, Table 3. | supports | The published 25-position read agrees with AAN39371.1 positions 2–26. Positions 16, 24 and 25 in the shorter read are uncertain. The anaerobic enzyme has a different N terminus. The comparison does not determine why the first residue differs. |
| box-ligase-comparison | PMID:12399500; Table 3, 56 kDa ligase row and footnotes a and b. Compare #sec24, ORF 7, and #sec23, paragraph following Table 5. | supports | The table compares prior purified-protein data with the sequence deduced for ORF 7. Its 26 positions agree with AAN39371.1, allowing the uncertain call at 17. The text mentions 20 residues. This row is separate from the numbered induced spots. |
| box-ligase-rhea | RHEA:10133; Rhea RDF, http://rdf.rhea-db.org/10133, rh:equation, rh:substrates, rh:products, rh:isChemicallyBalanced and rh:status. | supports | Rhea assigns the approved direction benzoate + ATP + CoA =&gt; benzoyl-CoA + AMP + diphosphate. The equation balances with the specified ionic forms. |
| box-metal-requirement | PMID:8335640; Printed p. 4854, Substrate specificity and products, opening sentence immediately preceding Table 2. See Table 2, aerobically induced ligase column. | supports | The authors list magnesium with ATP, CoA and the aromatic acid as requirements for the purified aerobic activity. The indexed text renders the charge imperfectly. Table 2 reports ATP and CoA as substrates. |
| box-mg-identity | CHEBI:18420; ChEBI 255, CHEBI:18420, rdfs:label and chemrof:charge in the retained ontology selection. | supports | The normalized magnesium ion has charge +2. This chemical identity does not set a protein binding stoichiometry. |
| box-carbon-comparison | PMID:12399500; Results, #sec21, first paragraph and #sec23, last paragraph. See Table 3, ligase row, and #sec24, ORF 7. | supports | The authors report about 20-fold higher ligase activity after growth on benzoate than on 3-hydroxybenzoate. They identify the purified benzoate-induced ligase with ORF 7. The reported low acetate activity differs from the nonzero earlier fraction measurement. |
| box-boxab-assay | PMID:20452977; Table 1, all three rows, caption and Methods, #sec12. | supports | NADPH oxidation after BoxA blank correction was 0.102 and 0.052 mM at 0.100 and 0.050 mM limiting benzoyl-CoA. With 0.400 mM substrate and oxygen limiting it was 0.235 mM. The assay included tagged BoxC. |
| box-boxab-input | RHEA:48313; http://rdf.rhea-db.org/48313; http://rdf.rhea-db.org/48312_L; http://rdf.rhea-db.org/contains1; http://rdf.rhea-db.org/Participant_48312_compound_1419 | supports | RHEA:48313 lists coefficient 1 for CHEBI:57369 on its substrates side. |
| box-thioester-class | RHEA:70424; Rhea RDF, 70424 / substrates / 70423_L / contains / Participant_70423_compound_4170 / compound / Compound_4170 / accession. | supports | The substrates side of RHEA:70424 lists CHEBI:58342 with coefficient 1. |
| box-acyl-path | CHEBI:58342; ChEBI 255, chebi_rows, CHEBI:57369 rdfs:subClassOf and CHEBI:58342 label and definition. | supports | ChEBI places benzoyl-CoA(4-) under acyl-CoA(4-). The measured thioester is an instance of the generic Rhea substrate. |
| box-thioester-scope | RHEA:70424; Rhea 142 RDF, 70424 substrates and products, ChEBI accessions 58342 and 29067. | supports | The equation covers an acyl-CoA and its carboxylate. The benzoyl instance follows the assay. The generic accession does not identify the substrate by itself. |
| box-hydrolase-scope | PMID:18542924; Europe PMC MED resultList.result[0].abstractText, enzymatic activity and substrate comparison. | supports | The recombinant protein hydrolyzed benzoyl-CoA. The highest activity occurred with 4-hydroxybenzoyl-CoA. The authors also describe a dihydrodiol substrate. That historical name does not establish hydrolysis of the epoxide. |
| box-water-substrate | RHEA:70424; Rhea RDF, 70424 / substrates / 70423_L / contains / Participant_70423_compound_1283 / compound / Compound_1283 / accession. | supports | The substrates side of RHEA:70424 lists CHEBI:15377 with coefficient 1. |
| box-hydrolysis-rhea | RHEA:70424; Rhea RDF, http://rdf.rhea-db.org/70424, rh:equation, rh:substrates, rh:products, rh:isChemicallyBalanced and rh:status. | supports | Rhea assigns the approved direction an acyl-CoA + H2O =&gt; a carboxylate + CoA + H(+). The equation balances with the specified ionic forms. |
| box-acid-class | RHEA:70424; Rhea RDF, 70424 / products / 70423_R / contains / Participant_70423_compound_6075 / compound / Compound_6075 / accession. | supports | The products side of RHEA:70424 lists CHEBI:29067 with coefficient 1. |
| box-benzoate-path | CHEBI:29067; ChEBI 255, chebi_rows, rdfs:subClassOf links from CHEBI:16150 to 22718, 35757 and 29067. | supports | ChEBI places benzoate under benzoates, then monocarboxylic acid anion and carboxylic acid anion. It is a specific instance of the generic Rhea product. |
| box-coa-release | RHEA:70424; Rhea RDF, 70424 / products / 70423_R / contains / Participant_70423_compound_1264 / compound / Compound_1264 / accession. | supports | The products side of RHEA:70424 lists CHEBI:57287 with coefficient 1. |
| box-early-orf1 | PMID:12399500; Table 4, ORF 1, and Results, #sec24, ORF 1. Discussion, #sec26, paragraph on possible release of CoA. | supports | The authors propose a thioesterase on the basis of sequence similarity. Cleavage of accumulated thioesters might free CoA. This proposal predates the ORF 1 activity study. |
| box-coa-protection | PMID:18542924; Europe PMC MED resultList.result[0].abstractText, interpretation following the substrate and inhibitor comparisons. | supports | The proposed protection against depletion of the CoA pool is an interpretation. The abstract gives no cellular CoA balance or measurement of pathway flux through this branch. |
| box-ionic-balance | RHEA:70424; Rhea RDF, 70424 / products / 70423_R / contains / Participant_70423_compound_3249 / compound / Compound_3249 / accession. | supports | The products side of RHEA:70424 lists CHEBI:15378 with coefficient 1. |
| box-orf1-accession | NCBIProtein:AAN39365.1; GBSeq, accession-version, length, organism and source taxon. CDS coded_by and product qualifiers, compared with GenBank AF548005.1. | supports | AAN39365.1 is the 140-residue ORF 1 product in taxon 59406. GenPept names the product thioesterase. The cluster paper places the candidate at ORF 1. The functional assignment also requires the later recombinant assay. |
| box-orf1-construct | PMID:18542924; Europe PMC MED resultList.result[0].abstractText, sentences identifying the cluster gene and the recombinant protein. | supports | The study identifies orf1 in the A. evansii box cluster. The authors expressed the product as a C-terminal His fusion in E. coli and describe a homotetramer of 16 kDa subunits. The abstract does not give a strain code for the cells. |
| box-orf1-activity | PMID:18542924; Europe PMC MED resultList.result[0].abstractText, comparison of specific activity across growth substrates. | supports | Aerobically benzoate-grown cells showed 20 nmol per minute per mg of protein of benzoyl-CoA thioesterase activity. The abstract reports no activity in the other growth comparisons. It does not attribute every unit in cells to one enzyme. |
| box-orf1-expression | PMID:12399500; Results, #sec23, paragraph before Fig. 5 and Table 5. Table 3, spot 7, and footnote c. | supports | The report on transcription during growth on benzoate versus malate singles out ORF 1 as an exception to induction. Spot 7 was assigned tentatively to ORF 1 or 8 and lacked a sequence call. These data do not demonstrate induction of ORF 1 protein. |
| box-lactone-structure | CHEBI:49304; ChEBI 255, CHEBI:49304, rdfs:label, rdfs:subClassOf CHEBI:37581, oio:hasRelatedSynonym, chemrof:smiles_string, charge and formula. | supports | The gamma-lactone has the CoA thioester at C1, ring oxygen at C3 and the lactone carbonyl at C6. The neutral structure has formula C27H42N7O19P3S. The configuration at the ring carbon is unspecified. |
| box-lactonase-go | GO:0050490; GO 2026-07-26, GO:0050490, rdfs:label, IAO:0000115, oio:hasRelatedSynonym and oio:hasDbXref EC:3.1.1.25. | supports | The function is hydrolysis of a 1,4-lactone with water to a 4-hydroxyacid. The entry includes the gamma-lactonase synonym. The definition supplies the reaction class. It makes no assignment to ORF 2. |
| box-predicted-opening | PMID:12399500; Discussion, #sec26, proposed steps from cis-3,4-dehydroadipyl-CoA, ORF 2 sentence. Compare Table 4, ORF 2. | supports | The authors nominate the predicted lactonase for opening the lactone of 3-hydroxyadipyl-CoA. They leave the relationship between the lactone and the trans intermediate unresolved. |
| box-workup-alternative | PMID:12399500; Discussion, #sec26, sentence preceding the ORF 2 proposal. Compare the formal lactonase annotation in Table 4. | supports | The authors also consider spontaneous formation or an artifact during preparation. The ORF 2 proposal does not require the lactone to have been an intracellular intermediate. |
| box-orf2-accession | NCBIProtein:AAN39366.1; GBSeq, accession-version, length, organism and source taxon. CDS coded_by and product qualifiers, compared with GenBank AF548005.1. | supports | AAN39366.1 is the 256-residue ORF 2 product in taxon 59406. GenPept labels it lactonase, but the CDS note proposes lactonization of 3-hydroxyadipyl-CoA. Neither field demonstrates activity or establishes direction. |
| box-early-abstract | https://europepmc.org/article/MED/8335640; Europe PMC core JSON, resultList.result[0].abstractText, substrate comparison and apparent masses. | context_only | The public abstract agrees with Table 2 on the aerobic ligase and the 130 and 56 kDa estimates. Its historical downstream interpretation is superseded. It is the same study as the indexed Results. |
| box-orf-cds | https://www.ncbi.nlm.nih.gov/nuccore/AF548005.1; AF548005.1, source taxon, linked PMID and CDS entries for ORFs 1, 2 and 7, including notes, translation and protein_id. | supports | Each accession agrees with its own GenPept coding interval, strand and complete deposited translation. ORF 2 is AAN39366.1. The product label and the lactonization note do not settle reaction direction. |
| box-ligase-partials | RHEA:10133; Rhea 142 RDF, comment on 10133 and master 10132. Compare comments on masters 69803 and 69807 and the directional mapping table. | supports | Rhea divides the ligase reaction into 69803 and 69807. Their forward reactions 69804 and 69808 sum to 10133. One benzoyl-AMP and one hydron cancel. The database division does not identify a KB740 intermediate experimentally. |
| box-adenylation | RHEA:69804; Rhea RDF, http://rdf.rhea-db.org/69804, rh:equation, rh:substrates, rh:products, rh:isChemicallyBalanced and rh:status. | supports | Rhea assigns the approved direction benzoate + ATP + H(+) =&gt; benzoyl-AMP + diphosphate. The equation balances with the specified ionic forms. This is a formal step inferred for KB740. |
| box-thioester-formation | RHEA:69808; Rhea RDF, http://rdf.rhea-db.org/69808, rh:equation, rh:substrates, rh:products, rh:isChemicallyBalanced and rh:status. | supports | Rhea assigns the approved direction benzoyl-AMP + CoA =&gt; benzoyl-CoA + AMP + H(+). The equation balances with the specified ionic forms. This is a formal step inferred for KB740. |
| box-adenylate | CHEBI:149705; ChEBI 255, CHEBI:149705, label, charge, formula and IAO:0000115 in the selected ontology rows. | supports | The benzoyl adenylate is benzoyl-AMP(1-), C17H17N5O8P. Both steps use the identical ionic form. |

## Limits And Additional Notes

- The native source equation retains the (3S) hydroxy product. The tracer experiment measured the carbon skeleton without assigning C3 absolute configuration. The final thiolysis was outside this product measurement.
- The 2001 authors print DSM6869 for KB740. The issuer identifier discrepancy, separate CIB regulatory evidence, EbN1 context and remaining historical-access gaps retain the predecessor boundaries.
- The 2008 LB400 aldehyde dehydrogenase study was inspected through an author-adapted dissertation chapter, the indexed article abstract and its original structure deposit. The deposited NADPH model includes weak density in the nicotinamide region.
- The LB400 study used non-CoA aldehydes in its kinetic assays. Direct native-substrate measurements on the A. evansii preparation remain organism-specific.
- The 2011 BoxA composition is available here at abstract level. Preparation-dependent recovery in 2001 cannot establish universal occupancy. The reduced substrate complex has unresolved iron valence. Product trapping does not identify the inactivated component.
- The BoxD product assignment is stronger for the constitution than the alkene geometry. Expression comparisons leave the directly sensed inducer unresolved in KB740. The PCR fragment lengths differ from spans in the deposited sequence. The CIB promoter evidence remains strain-specific.
- The 1993 ligase account was checked in indexed Results and Table 2 and in the public abstract. Some units and superscripts are distorted in the indexed text. The two discrete ligase steps come from Rhea. No direct KB740 adenylate observation was established.
- The 2008 A. evansii thioesterase study was available as an abstract. The reported activity of a tagged protein cannot allocate native extract activity or quantify CoA protection. Its historical dihydrodiol terminology gives no evidence for hydrolysis of the corrected epoxide.
- The neutral lactone and open acid show the proposed connectivity without assigning stereochemistry. The scheme does not establish their intracellular abundance, the direction of ORF 2 activity or a transfer to the stereospecific downstream reaction.
- The KB740 tracer experiment and ORF 7 protein evidence support the entry reaction. The ORF 1 assay concerns a tagged preparation. The tentative lactone and hydroxy acid have separate nodes. Four predicted edges cover their proposed interconversion and its possible relation to ORF 2. The graph leaves the stereospecific continuation open.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T175948Z-evansii-benzoate-activation-and-lactone-evidence
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of benzoyl-CoA degradation I (aerobic)
started_at: '2026-12-20T17:59:42.671277Z'
finished_at: '2026-12-20T17:59:48.462827Z'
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
summary: The KB740 aerobic ligase supplies benzoyl-CoA for the Box reactions. A tagged
  A. evansii ORF 1 protein hydrolyzed benzoyl-CoA. ORF 2 is a candidate for opening
  the tentative lactone. The seven-reaction route retains four unresolved lower enzyme
  assignments.
source:
  git_revision: cb0102213eacc450b70309da4a11f3105de9d87d
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 01e0deee97fe21f196e3ad7b93677c12da5733d4c698914206be2861a28c1641
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 6dd7ec19c96316e464aa26ae3a8423d89a6ad7b899591c2edf3116b09bb09e94
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 38a4dc7be4c04111aa48c68a54187427e65113db743bcf6bfa9aaba02141181e
    role: context
  - path: data/pathways/benzoyl-coa-degradation-i-aerobic.yaml
    sha256: a90ed8a6d69c79eaf2fde536648dbc4c89b346c18dcf5df1fe40f609bd308c5d
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/benzoate-activation-and-ligase-regulation-1220-application.json
    sha256: 93a62fe0e320f23b6e44e0da6919eca3d1e5254944a50e4f5f973ce5b1671e8c
    role: context
  - path: reviews/structured/20261219T041727Z-evansii-boxab-cofactors-and-ring-cleavage/review.yaml
    sha256: 95b42092dc44f8cc53e8d382a797b0121ea68f8b6595e6979de65668763fed07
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
- target_id: MetaCyc:PWY-1361
  path: data/pathways/benzoyl-coa-degradation-i-aerobic.yaml
  label: benzoyl-CoA degradation I (aerobic)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-i-aerobic.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-1361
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
  - MetaCyc:PWY-1361
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/benzoate-activation-and-ligase-regulation-1220/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/benzoate-activation-and-ligase-regulation-1220/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 8545.34s (2:22:25)
  target_ids:
  - MetaCyc:PWY-1361
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-1361
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/benzoyl-coa-degradation-i-aerobic.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-20T17:59:48.462827Z'
  support: supports
  snapshot_sha256: a90ed8a6d69c79eaf2fde536648dbc4c89b346c18dcf5df1fe40f609bd308c5d
  summary: The record has 99 top-level edges and 102 references. The aerobic ligase
    assignment agrees with the deposited ORF 7 and both N-terminal reports. The substrate
    comparison separates the purified enzyme from mixed fractions. The thioesterase
    reaction retains its construct qualifier. The formal partial reactions sum to
    the ligase equation.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261219T041727Z-evansii-boxab-cofactors-and-ring-cleavage/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-20T17:59:48.462827Z'
  support: context_only
  snapshot_sha256: 95b42092dc44f8cc53e8d382a797b0121ea68f8b6595e6979de65668763fed07
  summary: Keep the single major finding open. The lower product assignments and the
    ORF 2 proposal clarify a possible side reaction. They leave the four lower catalysts,
    the sequence of reactions and the absolute configuration of the observed hydroxy
    product unresolved.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:PWY-1361
  locator: .temp/causal-graphs-2026-12-10/benzoate-activation-and-ligase-regulation-1220/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/benzoate-activation-and-ligase-regulation-1220/final-output-checks.json
  accessed_at: '2026-12-20T17:59:48.462827Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients, endpoint qualifiers and two inferred steps
    of benzoate activation match the updated record. The source mappings are unchanged.
    The primary and auxiliary source files are distinguished by their checksums.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/benzoate-activation-and-ligase-regulation-1220-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-20T17:59:48.462827Z'
  support: supports
  snapshot_sha256: 93a62fe0e320f23b6e44e0da6919eca3d1e5254944a50e4f5f973ce5b1671e8c
  summary: The aerobic ligase assignment agrees with the deposited ORF 7 and both
    N-terminal reports. The substrate comparison separates the purified enzyme from
    mixed fractions. The thioesterase reaction retains its construct qualifier. The
    formal partial reactions sum to the ligase equation.
- evidence_id: kb740-trans-product
  kind: primary_source
  reference: PMID:11306574
  locator: Zaar et al., JBC 276, p. 24997 bacterial cultures; p. 25000 Fig. 4A; p.
    25001 Table II compound 20 H-2 and text; p. 25002 separate thermophile experiment.
  summary: The 2001 paper names KB740 and prints DSM6869. KB740 extract product 2
    had H-2 at 6.10 ppm and a 15 Hz coupling, supporting trans-2,3-dehydroadipyl-CoA.
    Under the separate thermophile conditions, product 4 had 7 Hz couplings supporting
    the cis-3,4 assignment.
  snapshot_sha256: 1c4ee55f3ad3767cf71cf02144ece5effb5110d3503dae3ce17b275134b8c5bb
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: kb740-hydroxy-product
  kind: primary_source
  reference: PMID:11306574
  locator: Zaar et al., pp. 25000–25001, KB740 product fraction 1, Table II compounds
    21 and 22 and Results; pp. 25003–25004 Fig. 8 and discussion.
  summary: KB740 fraction 1 contained 3-hydroxyadipyl-CoA and a tentatively assigned
    3,6-lactone in an estimated 1:2 open-chain-to-lactone ratio after isolation. The
    two possible routes and C3 absolute configuration were unresolved by the reported
    experiment.
  snapshot_sha256: 1c4ee55f3ad3767cf71cf02144ece5effb5110d3503dae3ce17b275134b8c5bb
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: kb740-orf14
  kind: primary_source
  reference: PMID:12399500
  locator: Gescher et al., J. Bacteriol. 184, Table 4, ORF 14 and following thiolase
    comparison row; Results on the predicted ORF 14 product.
  summary: The authors identify ORF 14 as a candidate based on sequence similarity.
    Table 4 includes a 68% identity comparison to the Acinetobacter thiolase. The
    KB740 ORF was not assayed for catalytic activity in this study.
  snapshot_sha256: ed2e8090407ef04071f6849ae83e8065e68d6981f0bc324cb8a0a7ff39144e99
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: lb400-source-name
  kind: database
  reference: UniProtKB:Q13WK4
  locator: Original unreviewed entry 124, sequence 1. Source submission, Bxe_A1420
    locus, organism and protein name.
  snapshot_sha256: 3c625f3a397b31eb9a518c5a82be18ebcfbde906f05eb746d82476c35e77d8b5
  support: supports
  summary: The deposited name assigns the LB400 chromosomal protein to semialdehyde
    oxidation at source-annotation scope.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: lb400-primary
  kind: primary_source
  reference: hdl:1828/3640 https://hdl.handle.net/1828/3640
  locator: Author dissertation, chapter 4 pp. 72–87, especially Methods pp. 73–74,
    Tables 5–6 p. 77 and the cofactor density description on pp. 83–85.
  snapshot_sha256: 5f4096ca467e59ded97744b79ccfbfd2d14a6457f09650f909ea260b33bb327c
  support: supports
  summary: The CoA semialdehyde was untested. With propionaldehyde the Km was 40.0
    µM for NADP+ and 501 µM for NAD+. Heptaldehyde had the highest reported efficiency
    in the aldehyde panel.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: lb400-structure
  kind: database
  reference: DOI:10.2210/pdb2vro/pdb https://www.rcsb.org/structure/2VRO
  locator: Original wwPDB mmCIF. _struct_ref, _struct_ref_seq, _refine.ls_d_res_high,
    _pdbx_entity_nonpoly and _atom_site.
  snapshot_sha256: c03d6821e62546babc9a9f42fbd901526dcef4680da5ec2e38e78a5af1dc7cb4
  support: supports
  summary: Both deposited chains align to Q13WK4. The 1.60 Å model contains NDP and
    ETE or P6G fragments. It does not model the native aldehyde.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: lb400-paper
  kind: primary_source
  reference: PMID:18462753 https://doi.org/10.1016/j.jmb.2008.04.031
  locator: Indexed original author abstract, compound preference and NADPH-bound structural
    model.
  snapshot_sha256: 1aa991447f4ee0ed0f2ade1dc33242bb9a525c1c916ebea712c301303dd91592
  support: supports
  summary: The abstract reports a preference for linear aldehydes and NADP+. The author
    chapter specifies the individual substrates used.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: evansii-cluster
  kind: database
  reference: https://www.ncbi.nlm.nih.gov/nuccore/AF548005.1
  locator: AF548005.1, taxon and reference fields, ORFs 9 and 11–14 and ORIGIN. Compare
    PMID 12399500, Tables 2 and 5.
  snapshot_sha256: b25a63147df42844780f3f53a00e13afa6a0d80116b73dab715995d937ad6e67
  support: supports
  summary: Independent translation matches each GenPept sequence. The single ambiguity
    at 18923 lies outside these CDSs. The published pairs for fragments 4, 7 and 8
    span 903, 594 and 722 bp. Table 5 gives 862, 593 and 721. The fragment 4 interval
    includes part of ORF 9.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: evansii-box-genes
  kind: primary_source
  reference: PMID:12399500
  locator: Tables 2–5, Figs. 3–6, Results on organization and induction, the boxA
    mutant, and Discussion of lower pathway order.
  snapshot_sha256: ed2e8090407ef04071f6849ae83e8065e68d6981f0bc324cb8a0a7ff39144e99
  support: supports
  summary: The protein data place BoxB at ORF 12 and BoxA at 13 despite the switched
    caption. A boxA insertion impaired growth on benzoate. Sequence similarity supports
    the proposed ORF 14 role. The order of the lower intermediates could not be assigned
    from their detection.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: evansii-genpept-a
  kind: database
  reference: NCBIProtein:AAN39377.1
  locator: Nine-entry GenPept XML, GBSeq[3], taxon, CDS and sequence.
  snapshot_sha256: 34d8919fcc81de89f5aede038137d867f8c0baf6630d4cd57b18e190c306c2eb
  support: supports
  summary: The ORF 13 translation spans 414 residues and agrees throughout with Q9AIX6.
    Entry 1, the KB740 BoxA record AAK00600.1, has the same sequence.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: evansii-genpept-b
  kind: database
  reference: NCBIProtein:AAN39376.1
  locator: Nine-entry GenPept XML, GBSeq[4], taxon, CDS and sequence.
  snapshot_sha256: 34d8919fcc81de89f5aede038137d867f8c0baf6630d4cd57b18e190c306c2eb
  support: supports
  summary: The ORF 12 translation spans 473 residues and agrees throughout with Q9AIX7.
    Entry 2, the KB740 BoxB record AAK00599.1, has the same sequence.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: evansii-genpept-c
  kind: database
  reference: NCBIProtein:AAN39375.1
  locator: Nine-entry GenPept XML, GBSeq[5], taxon, CDS and sequence.
  snapshot_sha256: 34d8919fcc81de89f5aede038137d867f8c0baf6630d4cd57b18e190c306c2eb
  support: supports
  summary: The ORF 11 translation spans 555 residues and agrees throughout with Q84HH6.
    The original hydratase/isomerase name does not demonstrate lower-route hydration.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: evansii-genpept-d
  kind: database
  reference: NCBIProtein:AAN39373.1
  locator: Nine-entry GenPept XML, GBSeq[6], taxon, CDS and sequence.
  snapshot_sha256: 34d8919fcc81de89f5aede038137d867f8c0baf6630d4cd57b18e190c306c2eb
  support: supports
  summary: The ORF 9 translation spans 515 residues and agrees throughout with Q84HH8.
    The coding sequence lies on the opposite strand from boxCBA.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: evansii-orf14
  kind: database
  reference: NCBIProtein:AAN39378.1
  locator: GenPept record updated 2005-04-11. Check definition, taxon 59406, coded_by
    and sequence.
  snapshot_sha256: 95a8271b1889ebdae3e1d4595d679a9419ac3b6a4d17fbe30176f32dd1f9ac39
  support: supports
  summary: The protein named 3-ketoadipyl-CoA thiolase maps to AF548005.1 positions
    16408–17616 and has 402 residues. Its name and sequence identify a candidate.
    Neither constitutes evidence of turnover.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: evansii-reductase
  kind: database
  reference: UniProtKB:Q9AIX6
  locator: Version 108, cofactors, subunit, induction and AF548005 cross-reference.
  snapshot_sha256: e7df564b50aae02c55a4d7142ec08dfa69494913fa19bf4f66bc5ce2ec139a61
  support: supports
  summary: UniProt assigns one FAD and two cubanes per BoxA subunit, citing the earlier
    work. The KB740 sequence and induction annotations agree with the expression comparisons.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: evansii-epoxidase
  kind: database
  reference: UniProtKB:Q9AIX7
  locator: Version 80, cofactor, subunit and induction fields and AF548005 cross-reference.
  snapshot_sha256: 0ff739302783d6ef5391e033929e28d04a6a6ce51aa762166fee91d0a8635b5b
  support: supports
  summary: The BoxB record links to the generic iron cation and describes a monomer.
    Assembly stoichiometry of active BoxAB remains open.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: evansii-induction-c
  kind: database
  reference: UniProtKB:Q84HH6
  locator: Induction and subunit comments, protein sequence and nucleotide cross-references.
  snapshot_sha256: 63e1b158938275af78eb7c409a403a18e9465537b2d01b86d11e40c03e8e6f4d
  support: supports
  summary: The reviewed BoxC entry cites PMID 12399500 for benzoate induction. This
    expression response does not identify a directly bound effector.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: evansii-induction-d
  kind: database
  reference: UniProtKB:Q84HH8
  locator: Induction and subunit comments, protein sequence and nucleotide cross-references.
  snapshot_sha256: ce56cbfd0bba0866da285d01968467c45797ff164a77a8f4dcbaf3edd53e19a0
  support: supports
  summary: The reviewed BoxD entry cites PMID 12399500 for benzoate induction. This
    expression response does not identify a directly bound effector.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: evansii-boxa-old
  kind: primary_source
  reference: PMID:11222587
  locator: PMC95084, Results on iron, sulfur and FAD, sections 38 and 49 and Figs.
    2 and 6.
  snapshot_sha256: 9a7439b8f67a5002d23da3121a9b7f6e6f3170e45a022687e7c167d6177d395f
  support: supports
  summary: The original preparation yielded 0.72 FAD per nominal dimer by Lowry normalization.
    Iron and sulfur estimates varied with protein quantitation. The motif comparison
    is distinct from subunit stoichiometry measurements.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: evansii-boxa-cofactors
  kind: primary_source
  reference: PMID:21672639
  locator: Europe PMC Core resultList.result[0].abstractText, cofactor and oxygen
    sensitivity statements. Abstract only.
  snapshot_sha256: 57718e16bc09adc655b2a00f24ac97c652554026f102bedd5d1b0b143a12bf45
  support: supports
  summary: The authors report one FAD and two [4Fe-4S] clusters per BoxA monomer.
    They distinguish oxygen-damaged centers. The indexed abstract does not provide
    a full preparation or occupancy analysis.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: evansii-reconstitution
  kind: primary_source
  reference: PMID:15458418
  locator: Original PDF, pp. 226 and 229–230, wild-type iron measurements, His6-BoxB,
    Figs. 8–9.
  snapshot_sha256: 2a1cb33130a318c886f43efdf837330ff6cf73a1516487774bb5b25676c59aa1
  support: supports
  summary: Wild-type BoxB gave 1.6 and 1.3 irons per protein by two methods. In the
    later tagged series, adding BoxC accelerated consumption and allowed near-complete
    conversion. The rate effects survive the subsequent product correction.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: evansii-ring-opening
  kind: primary_source
  reference: PMID:15916608
  locator: Original PDF, pp. 1589–1594 and 1596. Table 2, Fig. 5, formate assay, semicarbazone
    and proposed explanations of stimulation.
  snapshot_sha256: 30c4aa1f3a5e243e4e361fcf3a8bb5ff3828f420b40bc03072b0b541c2677c83
  support: supports
  summary: MBP-BoxC cleaved preformed substrate without oxygen. The coupled assay
    gave 0.8 NADH per substrate. NMR supported a 3,4-unsaturated semialdehyde and
    left geometry unresolved. The older dihydrodiol assignment has since changed.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: evansii-aldh
  kind: primary_source
  reference: PMID:16585753
  locator: PMC1446997, Figs. 1, 2 and 4, Table 1, sections 12–13 and 20–27.
  snapshot_sha256: 599747913d901b4820ca9e7f2312435aa25ce41d071bc5be6867bcee4be3a679
  support: supports
  summary: The dedicated MBP-BoxD assay shows NADP+ reduction. The acid and lactone
    share a mass, while five linked carbon signals support the acid. The drawing in
    Fig. 4 differs from Fig. 1A and the HPLC cis assignment. Fig. 1B and the introduction
    place boxC at ORF 11 despite the conflicting thiolase number in the Discussion.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: evansii-oxygen
  kind: primary_source
  reference: PMID:20452977
  locator: PMC2898338, Tables 1–2, Figs. 1 and 3–6. Experimental procedures 12–13,
    Results 22–26 and Discussion 32.
  snapshot_sha256: 9572d4e9ba5f47c11e942b427a3942443f502c1ab2e31022de292148759973f9
  support: supports
  summary: The isolated BoxAB product gains one oxygen and reacts with an epoxide
    trap. The corrected limiting-substrate series supports equal consumption of substrate,
    oxygen and NADPH despite conflicting BoxC amounts. The semialdehyde exchanges
    oxygen with water. The lower sequence is drawn as unresolved.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: evansii-diiron
  kind: primary_source
  reference: PMID:21632537
  locator: PMC3190730, preparation, ICP-OES and Mössbauer measurements, Table 1, Fig.
    2 and structural analysis.
  snapshot_sha256: e435b4bb2bc347481cb5fcb05b67acabe242ff98849d5ab9d664a4ed562f9549
  support: supports
  summary: Tagged KB740 BoxB contained 2.1 ± 0.1 irons per monomer. The substrate-bound
    model does not discriminate mixed from fully reduced iron. Neither the modeled
    oxygen position nor the epoxide pose directly establishes product stereochemistry.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: cib-control
  kind: primary_source
  reference: PMID:22303008
  locator: PMC3322966, Table 1, Fig. 3, Figs. 5–6 and 8–9 and accompanying Results.
  snapshot_sha256: 363e4fc477b47ed37e0064645a7d67a96b7f861bee1f040dda6b782f4a4d5292
  support: supports
  summary: The native CIB insertion comparisons and aerobic E. coli reporters distinguish
    BoxR and BzdR repression. The BoxR reporter plasmid carries His6-boxR. The binding
    assays use cell extracts. The anaerobic RNA comparisons do not measure epoxide
    production.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: evansii-model-3per
  kind: database
  reference: DOI:10.2210/pdb3per/pdb
  locator: 3PER mmCIF, _entity_poly, _struct_ref_seq, _struct_ref_seq_dif and _atom_site.
    Author chains A, B, FE residues 1001 and 1002.
  snapshot_sha256: 0e33e93101adee1bbfb9ff354a407f3afa9cfed6a94d200daa831e9e9b98cac1
  support: supports
  summary: The 2.1 Å model spans Q9AIX7 residues 1–473 plus an eight-residue C-terminal
    tag. Each chain has two modeled iron atoms and phosphate (PO4). The iron pairs
    are 3.485–3.569 Å apart across the 2 chains.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: evansii-model-3pf7
  kind: database
  reference: DOI:10.2210/pdb3pf7/pdb
  locator: 3PF7 mmCIF, _entity_poly, _struct_ref_seq, _struct_ref_seq_dif and _atom_site.
    Author chains A, B, FE residues 1001 and 1002.
  snapshot_sha256: c58b701b734ce83f07ba0f367baf3d925b56adeafdedd69c0f45b6665b2d0d9c
  support: supports
  summary: The 1.903 Å model spans Q9AIX7 residues 1–473 plus an eight-residue C-terminal
    tag. Each chain has two modeled iron atoms and malonate (MLA). The iron pairs
    are 3.425–3.459 Å apart across the 2 chains.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: evansii-model-3q1g
  kind: database
  reference: DOI:10.2210/pdb3q1g/pdb
  locator: 3Q1G mmCIF, _entity_poly, _struct_ref_seq, _struct_ref_seq_dif and _atom_site.
    Author chains A, B, C, D, FE residues 1001 and 1002.
  snapshot_sha256: 42ad0ad340363deb9cf883f2c7c9da1ff299587b97290916e9e6b259ce613a60
  support: supports
  summary: The 2.5 Å model spans Q9AIX7 residues 1–473 plus an eight-residue C-terminal
    tag. Each chain has two modeled iron atoms and a hydroxo species (OH) in the PEG
    crystal form. The iron pairs are 3.389–3.491 Å apart across the 4 chains.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: evansii-model-3pm5
  kind: database
  reference: DOI:10.2210/pdb3pm5/pdb
  locator: 3PM5 mmCIF, _entity_poly, _struct_ref_seq, _struct_ref_seq_dif and _atom_site.
    Author chains A, B, C, D, FE residues 1001 and 1002.
  snapshot_sha256: 8e3580fefe9b2e4a7574103bead83a0c124e61096ced22a2de7d949e82d0695f
  support: supports
  summary: The 2.3 Å model spans Q9AIX7 residues 1–473 plus an eight-residue C-terminal
    tag. Each chain has two modeled iron atoms and benzoyl-CoA (BYC). The iron pairs
    are 3.335–3.735 Å apart across the 4 chains.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: cluster-spots
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3b8f/151953/4f7dbf946f32/jb2220616003.jpg
  locator: PMC151953, Fig. 3A–B, soluble-protein comparison.
  snapshot_sha256: d3c4148526bfaca83bccff3b2165176f110143f1d011f8e6e526b1653d0cffa0
  support: supports
  summary: The benzoate panel marks spots 1 and 3. The matching Table 3 rows assign
    the observed N termini to ORFs 12 and 11.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: cluster-caption
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3b8f/151953/99edead50282/jb2220616004.jpg
  locator: PMC151953, Fig. 4, ORFs 9–14, junctions 4–9 and the caption.
  snapshot_sha256: 7addb1486e86a0db4b4785e1b9f8c63cdd2732a956f345afad3a4acac768b347
  support: supports
  summary: The arrow order and length differences support ORF 12 as the larger component.
    The names in the caption conflict with the peptide assignments and the actual
    translations.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: cluster-junctions
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3b8f/151953/b669ede9b6a6/jb2220616005.jpg
  locator: PMC151953, Fig. 5, lanes 8–13. See Table 5, rows 7 and 8.
  snapshot_sha256: 7378da0ce76a421f8e6edfd279d7dd6a882f90212ef8a4c9b411bac5bacc642f
  support: supports
  summary: Both benzoate lanes at 100-fold dilution show bands. The paired malate
    samples lack them. Both genomic controls show bands.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: cluster-proposal
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3b8f/151953/a189de2ca0bf/jb2220616006.jpg
  locator: PMC151953, Fig. 6, bottom left. Compare Discussion of proposed functions.
  snapshot_sha256: 04c4a83d753dc20f523509d35a9f6b30bb9f76b79a75b3612aeae5fd006d8862
  support: supports
  summary: The drawing assigns ORF 14 to the final cleavage yielding succinyl-CoA
    and acetyl-CoA. The scheme also includes earlier product names that were later
    revised.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: aldehyde-gene-map
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a4a8/1446997/7b47cd1b4ffe/zjb0080656710001.jpg
  locator: PMC1446997, Fig. 1A–B, compound 11 and ORFs 9–14.
  snapshot_sha256: f6c718699f1db29662d777fd03bc585f4b3674fc55ff088e6dcb725443733117
  support: supports
  summary: The drawing identifies thiolase as ORF 14 and BoxC as ORF 11. The proposed
    acid has the cis geometry.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: aldehyde-transfer
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a4a8/1446997/8f846578c8e4/zjb0080656710002.jpg
  locator: PMC1446997, Fig. 2A–D, HPLC comparison.
  snapshot_sha256: 9b98edadc8ca432d5bfd4eaff82f3fcc1f0595f3b43b7073dc1c013e00ab00df
  support: supports
  summary: The aldehyde peak near 33 min in C disappears as an acid peak near 22 min
    appears in D. Early products in C are not resolved individually.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: aldehyde-nmr
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a4a8/1446997/e8a6e6f3385a/zjb0080656710004.jpg
  locator: PMC1446997, Fig. 4, labeled positions and inset.
  snapshot_sha256: 2af503ac350675c776e2ec6fc41fac9e9ddb8167e91b75d5fddce14a29de3c5c
  support: supports
  summary: The five linked resonances support the unsaturated acid. The drawing has
    C2 and C5 on opposite sides of the alkene. The Fig. 1A scheme and HPLC text give
    the cis assignment.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: epoxide-ratios
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f14a/2898338/1f1cdc8f2e5f/zbc031102359t001.jpg
  locator: PMC2898338, Table 1, limits and NADPH loss.
  snapshot_sha256: d346951598978f16e84ef8e0e7ae83d1befaebfd01594b3fe0c2ff820912904a
  support: supports
  summary: Oxygen limitation gives 0.235 mM NADPH consumption. With limiting benzoyl-CoA
    at 0.1 and 0.05 mM, the corresponding values are 0.102 and 0.052 mM.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: epoxide-mass
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f14a/2898338/529a0487f4e5/zbc0311023590001.jpg
  locator: PMC2898338, Fig. 1A–B, 7 min product.
  snapshot_sha256: 7d03024003c7aa86de8f087ea116f38aeac81115513ea4d938c58cf6172cc927
  support: supports
  summary: The protonated peak at 888.144 and sodium adduct at 910.127 support uptake
    of a single oxygen atom.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: epoxide-label
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f14a/2898338/279734971ac0/zbc0311023590003.jpg
  locator: PMC2898338, Fig. 3, mass envelope. See Table 2 footnote a.
  snapshot_sha256: 8d88bae3cb46fbf72377660b80037810adbaa8288e295011c8f47b1d7189c935
  support: supports
  summary: The mass pair near 888 and 890 appears with half-labeled oxygen. The calculated
    ratio corrects for carbon isotope overlap.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: epoxide-exchange
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f14a/2898338/da092abb4d22/zbc0311023590004.jpg
  locator: PMC2898338, Fig. 4B, incorporation into isolated semialdehyde.
  snapshot_sha256: f33dca43e1d5cec4c8afd0e0abe6052590bd72ae6261921eb7914d52263a2fd3
  support: supports
  summary: The exchange half-time is marked at 47 min. The isolated aldehyde can lose
    label during workup.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: epoxide-trapping
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f14a/2898338/0ff9b6f35607/zbc0311023590005.jpg
  locator: PMC2898338, Fig. 5B, D and E.
  snapshot_sha256: 9eb7ef72d7cea1a061c122ec58ee555ae29fe0b231802435d6cd6d116e405d24
  support: supports
  summary: DTC trapping allows conversion to proceed and gives a derivative at m/z
    1037.177. The epoxide to oxepin interconversion remains proposed.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: iron-ligands
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/2462/3190730/be8f68d6eaed/zbc0371172090002.jpg
  locator: PMC3190730, Fig. 2B–D, ligand overlay and density.
  snapshot_sha256: b2f6b40df4e6409e20bd504ba0891a6c0df67f4c9beeef54be45ae4c35e3fa9f
  support: supports
  summary: Two iron atoms lie near bound benzoyl-CoA. The authors distinguish substrate
    density from the modeled oxygen and epoxide.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: cib-reporter
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/cf6b/3322966/9fb6a22bf7c8/zbc0151202180003.jpg
  locator: PMC3322966, Fig. 3A–B, CIB RNA and aerobic reporters.
  snapshot_sha256: 6a5efccee4164c878191d7db54a9a41177c245b0d97bb06bef5b25c75eb6b0bb
  support: supports
  summary: A CIB boxR disruption relieves repression without benzoate. The separate
    plasmid comparison decreases both promoter readouts with BoxR.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: cib-shift
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/cf6b/3322966/fd2e536c7eb3/zbc0151202180005.jpg
  locator: PMC3322966, Fig. 5A–C, binding and competition.
  snapshot_sha256: 613594a575608d36b293415d2d2a8a41fb4fa94e20f536a5ab604cb77904f3c4
  support: supports
  summary: In panel B lane 5, the free probe returns with benzoyl-CoA. Lanes 6 and
    7 retain slower species with the two alternative compounds.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: cib-protection
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/cf6b/3322966/2ff4fef84e19/zbc0151202180006.jpg
  locator: PMC3322966, Fig. 6A, lanes 9–12 and B, lanes 9–11.
  snapshot_sha256: c54662cbb1a3b3b3471803a9b363515e31bbaf7bf0572b9647fc81ab29ec839a
  support: supports
  summary: Benzoyl-CoA removes the protected pattern from each strand. Benzoate and
    phenylacetyl-CoA retain it.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: cib-cross
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/cf6b/3322966/41a3f384d8d2/zbc0151202180008.jpg
  locator: PMC3322966, Fig. 8B, E and F, heterologous comparisons.
  snapshot_sha256: 9ea55ecd1de75f88a23daa1aa2fc763db57df5f759a5e948c81cb3da55cb85db
  support: supports
  summary: The extract shifts the box probe. BzdR lowers PX and PD reporter readouts
    in separate assays.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: cib-native
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/cf6b/3322966/d5727c3ca389/zbc0151202180009.jpg
  locator: PMC3322966, Fig. 9, filled bars for boxD.
  snapshot_sha256: 0722139a3f1d92b2c642664f2a94aa35cbeccb53db28650a148e2b2fda9a83e3
  support: supports
  summary: Both disruptions raise the anaerobic alanine readout. The double mutant
    shows the largest effect. The hatched series pertains to the other promoter.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: box-cell-tracer
  kind: primary_source
  reference: PMID:11306574
  locator: Zaar et al., printed p. 24999, intact A. evansii cells, paragraph spanning
    the HPLC comparison, and p. 25000, continuation.
  snapshot_sha256: 1c4ee55f3ad3767cf71cf02144ece5effb5110d3503dae3ce17b275134b8c5bb
  support: supports
  summary: After 15 seconds, 5% of the initial label from benzoate coeluted with authentic
    benzoyl-CoA. That peak disappeared by 10 minutes. The authors report no labeled
    intermediate coeluting with 3-hydroxybenzoate, gentisate or 3-hydroxybenzoyl-CoA
    in the comparison.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-extract-label
  kind: primary_source
  reference: PMID:11306574
  locator: Zaar et al., p. 25000, Table I, first and last rows and footnote. See Fig.
    3A and the A. evansii extract discussion on the same page.
  snapshot_sha256: 1c4ee55f3ad3767cf71cf02144ece5effb5110d3503dae3ce17b275134b8c5bb
  support: supports
  summary: After five minutes with NADPH, 27.5% of input benzoyl-CoA label remained
    as substrate and 6.2% appeared as benzoate. Products 1, 2 and 3 accounted for
    40.5%, 8.4% and 8%. The benzoate substitution row records 100% residual benzoate.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-hydrolysis-control
  kind: primary_source
  reference: PMID:11306574
  locator: Zaar et al., p. 25000, Table I, rows without cofactors and without extract.
    See Results below Table I, hydrolysis paragraph.
  snapshot_sha256: 1c4ee55f3ad3767cf71cf02144ece5effb5110d3503dae3ce17b275134b8c5bb
  support: supports
  summary: The extract without added cofactors gave 94% residual benzoyl-CoA label
    and 6% benzoate. Without extract, all label remained as substrate. The authors
    interpret a minor fraction as hydrolysis to benzoate and CoA and tentatively invoke
    nonspecific thioesterases.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-trans-coupling
  kind: primary_source
  reference: PMID:11306574
  locator: Zaar et al., Table II, p. 25001, compound 20, and Fig. 7, p. 25003. Compare
    p. 25001, paragraph on product 3.
  snapshot_sha256: 1c4ee55f3ad3767cf71cf02144ece5effb5110d3503dae3ce17b275134b8c5bb
  support: supports
  summary: Product 2 gave a 15 Hz coupling for H2, supporting the trans double bond.
    Product 3 yielded the same NMR pattern after isolation. The authors entertain
    decay or isomerization during isolation. The pattern cannot identify a specific
    isomerase.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-lactone-order
  kind: primary_source
  reference: PMID:11306574
  locator: Zaar et al., p. 25003, Fig. 8, products 1 and 2, and last paragraph. See
    p. 25004, opening paragraphs on the order of formation.
  snapshot_sha256: 1c4ee55f3ad3767cf71cf02144ece5effb5110d3503dae3ce17b275134b8c5bb
  support: supports
  summary: The scheme shows interconversion of compounds 21 and 22. Its text considers
    direct hydration of 20 to 21 and also formation of 22 followed by opening to 21.
    The product kinetics do not establish the order or identify a catalyst.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-cluster-gap
  kind: primary_source
  reference: PMID:12399500
  locator: 'Results, #sec24, paragraph following the description of ORF 15. See Discussion,
    #sec26, proposed oxidation and thiolysis.'
  snapshot_sha256: ed2e8090407ef04071f6849ae83e8065e68d6981f0bc324cb8a0a7ff39144e99
  support: supports
  summary: The sequenced cluster lacked an assigned hydroxyacyl-CoA dehydrogenase.
    The authors also question whether another hydratase or isomerase would be needed.
    A possible contribution from primary metabolism leaves individual catalysts and
    the electron acceptor untested.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-product-pair
  kind: primary_source
  reference: PMID:11306574
  locator: Zaar et al., Table II, p. 25001, C3 rows for compounds 21 and 22, and Fig.
    5 on p. 25002. See the accompanying assignment of product 1.
  snapshot_sha256: 1c4ee55f3ad3767cf71cf02144ece5effb5110d3503dae3ce17b275134b8c5bb
  support: supports
  summary: Product 1 contained two labeled species. C3 resonated at 67.46 ppm in open-chain
    compound 21 and 78.14 ppm in compound 22. The authors tentatively assign 22 as
    the 3,6-lactone. The estimated 22 to 21 ratio of 2 to 1 applies to the NMR sample.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-kinetics-number
  kind: primary_source
  reference: PMID:11306574
  locator: Zaar et al., p. 25004, kinetics paragraph. Compare p. 25001, Table II,
    and p. 25003, Fig. 8, compounds 18 and 22.
  snapshot_sha256: 1c4ee55f3ad3767cf71cf02144ece5effb5110d3503dae3ce17b275134b8c5bb
  support: supports
  summary: The kinetics paragraph associates product 4 with compound 22. Table II
    and Fig. 8 both assign product 4 to 18 and put lactone 22 in product 1 with 21.
    That sentence cannot establish early formation of the lactone.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-recovery-shift
  kind: primary_source
  reference: PMID:11306574
  locator: Zaar et al., p. 25000, Results, extract products, first paragraph after
    Table I. See pp. 25001–25002, Table II and Fig. 5.
  snapshot_sha256: 1c4ee55f3ad3767cf71cf02144ece5effb5110d3503dae3ce17b275134b8c5bb
  support: supports
  summary: On rechromatography of product 1, about 70% of the radioactivity remained
    at 17 minutes and 30% appeared at 28 minutes. The authors infer partial conversion
    during isolation. These peak areas do not give a cellular lactone to acid ratio.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-unspecified-hydroxy
  kind: database
  reference: CHEBI:71038
  locator: ChEBI 255, CHEBI:71038, IAO:0000115, chemrof:smiles_string, charge and
    formula. Compare CHEBI:49303, 70990 and 132183 in the same selection.
  snapshot_sha256: 2f821f891fa0c28edf5ecb43b7bf27d2088e5cf76c8179475d42897e53c1f1a1
  support: supports
  summary: The neutral C27H44N7O20P3S structure has a hydroxyl at C3 with unspecified
    configuration. CHEBI:49303 instead places it at C2. The (3S) pentaanion CHEBI:132183
    is more specific than the tracer assignment.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-orf2-hypothesis
  kind: primary_source
  reference: PMID:12399500
  locator: 'Table 4, ORF 2, and Results, #sec24, paragraph on ORF 2. Compare Discussion,
    #sec26, paragraph on conversion of cis-3,4-dehydroadipyl-CoA.'
  snapshot_sha256: ed2e8090407ef04071f6849ae83e8065e68d6981f0bc324cb8a0a7ff39144e99
  support: supports
  summary: The table lists a predicted 28 kDa lactonase. The authors infer a possible
    hydrolytic role from hydrolase similarity and the lactone observation. They do
    not report an isolated ORF 2 reaction.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-orf2-direction
  kind: database
  reference: NCBIProtein:AAN39366.1
  locator: GBSeq_feature-table, CDS note and Protein product. Compare AF548005.1,
    ORF 2, note and product.
  snapshot_sha256: 97f25b94ee6c11562001db389239f7cdfee8bb771c4dfe35ff22fc564838bb7b
  support: supports
  summary: The record pairs the product label lactonase with a note describing a putative
    lactonizing enzyme for the 3,6-lactone. The article proposes hydrolysis. The assignment
    therefore depends on the paper rather than on the product label alone.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-benzoate-reactant
  kind: database
  reference: RHEA:10133
  locator: Rhea RDF, 10133 / substrates / 10132_L / contains / Participant_10132_compound_1366
    / compound / Compound_1366 / accession.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The substrates side of RHEA:10133 lists CHEBI:16150 with coefficient 1.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-activation-equation
  kind: primary_source
  reference: PMID:11222587
  locator: 'Results, #sec36, reaction following the fraction activity and preceding
    the 3-hydroxybenzoate comparison in Table 1.'
  snapshot_sha256: 9a7439b8f67a5002d23da3121a9b7f6e6f3170e45a022687e7c167d6177d395f
  support: supports
  summary: The authors report conversion of benzoate, MgATP and free CoA into benzoyl-CoA,
    MgAMP and diphosphate. The written reaction distinguishes the magnesium-associated
    nucleotides from free CoA.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-purified-ligase
  kind: primary_source
  reference: PMID:11222587
  locator: 'Results, #sec37, activity of the purified aerobic enzyme. Compare Table
    1, first data row, with the mixed fraction.'
  snapshot_sha256: 9a7439b8f67a5002d23da3121a9b7f6e6f3170e45a022687e7c167d6177d395f
  support: supports
  summary: The purified aerobic ligase showed 73 U per mg on benzoate and less than
    1% activity on 3-hydroxybenzoate. The 94 nmol per minute per mg on 3-hydroxybenzoate
    in Table 1 belongs to a protein fraction containing more than one activity.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-ligase-fractions
  kind: primary_source
  reference: PMID:11222587
  locator: 'Table 1, benzoate column and benzoate-grown row, with Results #sec36 and
    assay #sec5. Units are nmol per min per mg of protein in the precipitated fraction.'
  snapshot_sha256: 9a7439b8f67a5002d23da3121a9b7f6e6f3170e45a022687e7c167d6177d395f
  support: supports
  summary: Benzoate activity was 196 after aerobic growth on benzoate, 8 on 3-hydroxybenzoate,
    35 on phenylacetate and 56 on acetate. The prose describes the 8 as undetected.
    The benzoate-grown fraction also gave 94 on 3-hydroxybenzoate. These are mixed
    fractions.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-early-enzyme
  kind: primary_source
  reference: PMID:8335640
  locator: Printed p. 4854, Table 2, aerobic column, benzoate, ATP, CoA and mass rows.
    Compare Results, p. 4855, Kinetic and physicochemical properties.
  snapshot_sha256: f22e9db67051bdb30db2646fc335f09c78a029ca5dd1f51a8962157752fbbb43
  support: supports
  summary: The KB 740 aerobic enzyme has separate entries for benzoate, ATP and CoA.
    Native and denaturing estimates are 130 and 56 kDa, respectively. The authors
    interpret the measurements as a homodimer.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-historical-name
  kind: primary_source
  reference: PMID:12399500
  locator: 'Materials and Methods, #sec2, organism paragraph. See Table 3, benzoate-CoA
    ligase row.'
  snapshot_sha256: ed2e8090407ef04071f6849ae83e8065e68d6981f0bc324cb8a0a7ff39144e99
  support: supports
  summary: The paper identifies A. evansii KB 740 as the organism previously called
    Pseudomonas sp. KB 740. The strain paragraph prints DSMZ6869. Table 3 associates
    the aerobic ligase with ORF 7.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-atp-reactant
  kind: database
  reference: RHEA:10133
  locator: Rhea RDF, 10133 / substrates / 10132_L / contains / Participant_10132_compound_6372
    / compound / Compound_6372 / accession.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The substrates side of RHEA:10133 lists CHEBI:30616 with coefficient 1.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-coa-reactant
  kind: database
  reference: RHEA:10133
  locator: Rhea RDF, 10133 / substrates / 10132_L / contains / Participant_10132_compound_1264
    / compound / Compound_1264 / accession.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The substrates side of RHEA:10133 lists CHEBI:57287 with coefficient 1.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-ligase-product
  kind: database
  reference: RHEA:10133
  locator: Rhea RDF, 10133 / products / 10132_R / contains / Participant_10132_compound_1419
    / compound / Compound_1419 / accession.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The products side of RHEA:10133 lists CHEBI:57369 with coefficient 1.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-amp-product
  kind: database
  reference: RHEA:10133
  locator: Rhea RDF, 10133 / products / 10132_R / contains / Participant_10132_compound_2590
    / compound / Compound_2590 / accession.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The products side of RHEA:10133 lists CHEBI:456215 with coefficient 1.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-coupled-assay
  kind: primary_source
  reference: PMID:11222587
  locator: 'Enzymatic assays, #sec5, discrimination of nucleotide products. Results,
    #sec36, assigned nucleotide and net reaction.'
  snapshot_sha256: 9a7439b8f67a5002d23da3121a9b7f6e6f3170e45a022687e7c167d6177d395f
  support: supports
  summary: The coupled assay distinguishes AMP from ADP by two versus one NADH oxidations
    per thioester. The authors assign AMP and write diphosphate in the net equation.
    NADH in the reporter system is outside that equation.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-early-nucleotide
  kind: primary_source
  reference: PMID:8335640
  locator: 'Printed p. 4855, Substrate specificity and products, continuation after
    Table 2. Compare PMID:11222587, #sec36.'
  snapshot_sha256: f22e9db67051bdb30db2646fc335f09c78a029ca5dd1f51a8962157752fbbb43
  support: supports
  summary: The paper identifies AMP as the product of ATP cleavage and treats the
    second coproduct as presumptive. Its symbol is distorted in the indexed text.
    The later KB740 paper explicitly writes diphosphate.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-diphosphate-product
  kind: database
  reference: RHEA:10133
  locator: Rhea RDF, 10133 / products / 10132_R / contains / Participant_10132_compound_2106
    / compound / Compound_2106 / accession.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The products side of RHEA:10133 lists CHEBI:33019 with coefficient 1.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-orf7-accession
  kind: database
  reference: NCBIProtein:AAN39371.1
  locator: GBSeq, accession-version, length, organism and source taxon. CDS coded_by
    and product qualifiers, compared with GenBank AF548005.1.
  snapshot_sha256: c2af9b3b8cbcbdedcae0c955c27fc202aaaae4a6e2255162e6f6b374f0b7a231
  support: supports
  summary: AAN39371.1 is the 529-residue ORF 7 product in taxon 59406. The product
    is benzoate-CoA ligase. The translation matches the deposited ORF. GenPept identifies
    the protein independently of the historical activity measurements.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-ligase-read
  kind: primary_source
  reference: PMID:11222587
  locator: 'Results, #sec37, purified aerobic ligase, N-terminal read and lower-case
    convention. Compare the 26-position row in PMID:12399500, Table 3.'
  snapshot_sha256: 9a7439b8f67a5002d23da3121a9b7f6e6f3170e45a022687e7c167d6177d395f
  support: supports
  summary: The published 25-position read agrees with AAN39371.1 positions 2–26. Positions
    16, 24 and 25 in the shorter read are uncertain. The anaerobic enzyme has a different
    N terminus. The comparison does not determine why the first residue differs.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-ligase-comparison
  kind: primary_source
  reference: PMID:12399500
  locator: 'Table 3, 56 kDa ligase row and footnotes a and b. Compare #sec24, ORF
    7, and #sec23, paragraph following Table 5.'
  snapshot_sha256: ed2e8090407ef04071f6849ae83e8065e68d6981f0bc324cb8a0a7ff39144e99
  support: supports
  summary: The table compares prior purified-protein data with the sequence deduced
    for ORF 7. Its 26 positions agree with AAN39371.1, allowing the uncertain call
    at 17. The text mentions 20 residues. This row is separate from the numbered induced
    spots.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-ligase-rhea
  kind: database
  reference: RHEA:10133
  locator: Rhea RDF, http://rdf.rhea-db.org/10133, rh:equation, rh:substrates, rh:products,
    rh:isChemicallyBalanced and rh:status.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Rhea assigns the approved direction benzoate + ATP + CoA => benzoyl-CoA
    + AMP + diphosphate. The equation balances with the specified ionic forms.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-metal-requirement
  kind: primary_source
  reference: PMID:8335640
  locator: Printed p. 4854, Substrate specificity and products, opening sentence immediately
    preceding Table 2. See Table 2, aerobically induced ligase column.
  snapshot_sha256: f22e9db67051bdb30db2646fc335f09c78a029ca5dd1f51a8962157752fbbb43
  support: supports
  summary: The authors list magnesium with ATP, CoA and the aromatic acid as requirements
    for the purified aerobic activity. The indexed text renders the charge imperfectly.
    Table 2 reports ATP and CoA as substrates.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-mg-identity
  kind: database
  reference: CHEBI:18420
  locator: ChEBI 255, CHEBI:18420, rdfs:label and chemrof:charge in the retained ontology
    selection.
  snapshot_sha256: 2f821f891fa0c28edf5ecb43b7bf27d2088e5cf76c8179475d42897e53c1f1a1
  support: supports
  summary: The normalized magnesium ion has charge +2. This chemical identity does
    not set a protein binding stoichiometry.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-carbon-comparison
  kind: primary_source
  reference: PMID:12399500
  locator: 'Results, #sec21, first paragraph and #sec23, last paragraph. See Table
    3, ligase row, and #sec24, ORF 7.'
  snapshot_sha256: ed2e8090407ef04071f6849ae83e8065e68d6981f0bc324cb8a0a7ff39144e99
  support: supports
  summary: The authors report about 20-fold higher ligase activity after growth on
    benzoate than on 3-hydroxybenzoate. They identify the purified benzoate-induced
    ligase with ORF 7. The reported low acetate activity differs from the nonzero
    earlier fraction measurement.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-boxab-assay
  kind: primary_source
  reference: PMID:20452977
  locator: 'Table 1, all three rows, caption and Methods, #sec12.'
  snapshot_sha256: 9572d4e9ba5f47c11e942b427a3942443f502c1ab2e31022de292148759973f9
  support: supports
  summary: NADPH oxidation after BoxA blank correction was 0.102 and 0.052 mM at 0.100
    and 0.050 mM limiting benzoyl-CoA. With 0.400 mM substrate and oxygen limiting
    it was 0.235 mM. The assay included tagged BoxC.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-boxab-input
  kind: database
  reference: RHEA:48313
  locator: http://rdf.rhea-db.org/48313; http://rdf.rhea-db.org/48312_L; http://rdf.rhea-db.org/contains1;
    http://rdf.rhea-db.org/Participant_48312_compound_1419
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: RHEA:48313 lists coefficient 1 for CHEBI:57369 on its substrates side.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-thioester-class
  kind: database
  reference: RHEA:70424
  locator: Rhea RDF, 70424 / substrates / 70423_L / contains / Participant_70423_compound_4170
    / compound / Compound_4170 / accession.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The substrates side of RHEA:70424 lists CHEBI:58342 with coefficient 1.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-acyl-path
  kind: database
  reference: CHEBI:58342
  locator: ChEBI 255, chebi_rows, CHEBI:57369 rdfs:subClassOf and CHEBI:58342 label
    and definition.
  snapshot_sha256: 62a2c77f88dfc85db8a08d22b63648e3a47b0579e148ea8ea798b087ae114fbd
  support: supports
  summary: ChEBI places benzoyl-CoA(4-) under acyl-CoA(4-). The measured thioester
    is an instance of the generic Rhea substrate.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-thioester-scope
  kind: database
  reference: RHEA:70424
  locator: Rhea 142 RDF, 70424 substrates and products, ChEBI accessions 58342 and
    29067.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The equation covers an acyl-CoA and its carboxylate. The benzoyl instance
    follows the assay. The generic accession does not identify the substrate by itself.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-hydrolase-scope
  kind: primary_source
  reference: PMID:18542924
  locator: Europe PMC MED resultList.result[0].abstractText, enzymatic activity and
    substrate comparison.
  snapshot_sha256: 51e76e792508f59a1dab1e81c4f6389718f6fc9447668bc37b8fd381e0bc1948
  support: supports
  summary: The recombinant protein hydrolyzed benzoyl-CoA. The highest activity occurred
    with 4-hydroxybenzoyl-CoA. The authors also describe a dihydrodiol substrate.
    That historical name does not establish hydrolysis of the epoxide.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-water-substrate
  kind: database
  reference: RHEA:70424
  locator: Rhea RDF, 70424 / substrates / 70423_L / contains / Participant_70423_compound_1283
    / compound / Compound_1283 / accession.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The substrates side of RHEA:70424 lists CHEBI:15377 with coefficient 1.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-hydrolysis-rhea
  kind: database
  reference: RHEA:70424
  locator: Rhea RDF, http://rdf.rhea-db.org/70424, rh:equation, rh:substrates, rh:products,
    rh:isChemicallyBalanced and rh:status.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Rhea assigns the approved direction an acyl-CoA + H2O => a carboxylate
    + CoA + H(+). The equation balances with the specified ionic forms.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-acid-class
  kind: database
  reference: RHEA:70424
  locator: Rhea RDF, 70424 / products / 70423_R / contains / Participant_70423_compound_6075
    / compound / Compound_6075 / accession.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The products side of RHEA:70424 lists CHEBI:29067 with coefficient 1.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-benzoate-path
  kind: database
  reference: CHEBI:29067
  locator: ChEBI 255, chebi_rows, rdfs:subClassOf links from CHEBI:16150 to 22718,
    35757 and 29067.
  snapshot_sha256: 62a2c77f88dfc85db8a08d22b63648e3a47b0579e148ea8ea798b087ae114fbd
  support: supports
  summary: ChEBI places benzoate under benzoates, then monocarboxylic acid anion and
    carboxylic acid anion. It is a specific instance of the generic Rhea product.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-coa-release
  kind: database
  reference: RHEA:70424
  locator: Rhea RDF, 70424 / products / 70423_R / contains / Participant_70423_compound_1264
    / compound / Compound_1264 / accession.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The products side of RHEA:70424 lists CHEBI:57287 with coefficient 1.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-early-orf1
  kind: primary_source
  reference: PMID:12399500
  locator: 'Table 4, ORF 1, and Results, #sec24, ORF 1. Discussion, #sec26, paragraph
    on possible release of CoA.'
  snapshot_sha256: ed2e8090407ef04071f6849ae83e8065e68d6981f0bc324cb8a0a7ff39144e99
  support: supports
  summary: The authors propose a thioesterase on the basis of sequence similarity.
    Cleavage of accumulated thioesters might free CoA. This proposal predates the
    ORF 1 activity study.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-coa-protection
  kind: primary_source
  reference: PMID:18542924
  locator: Europe PMC MED resultList.result[0].abstractText, interpretation following
    the substrate and inhibitor comparisons.
  snapshot_sha256: 51e76e792508f59a1dab1e81c4f6389718f6fc9447668bc37b8fd381e0bc1948
  support: supports
  summary: The proposed protection against depletion of the CoA pool is an interpretation.
    The abstract gives no cellular CoA balance or measurement of pathway flux through
    this branch.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-ionic-balance
  kind: database
  reference: RHEA:70424
  locator: Rhea RDF, 70424 / products / 70423_R / contains / Participant_70423_compound_3249
    / compound / Compound_3249 / accession.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The products side of RHEA:70424 lists CHEBI:15378 with coefficient 1.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-orf1-accession
  kind: database
  reference: NCBIProtein:AAN39365.1
  locator: GBSeq, accession-version, length, organism and source taxon. CDS coded_by
    and product qualifiers, compared with GenBank AF548005.1.
  snapshot_sha256: 1eff8ab440ae58767d37f51f4634153bb5d34f1c93669d199c3c4f60003c8441
  support: supports
  summary: AAN39365.1 is the 140-residue ORF 1 product in taxon 59406. GenPept names
    the product thioesterase. The cluster paper places the candidate at ORF 1. The
    functional assignment also requires the later recombinant assay.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-orf1-construct
  kind: primary_source
  reference: PMID:18542924
  locator: Europe PMC MED resultList.result[0].abstractText, sentences identifying
    the cluster gene and the recombinant protein.
  snapshot_sha256: 51e76e792508f59a1dab1e81c4f6389718f6fc9447668bc37b8fd381e0bc1948
  support: supports
  summary: The study identifies orf1 in the A. evansii box cluster. The authors expressed
    the product as a C-terminal His fusion in E. coli and describe a homotetramer
    of 16 kDa subunits. The abstract does not give a strain code for the cells.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-orf1-activity
  kind: primary_source
  reference: PMID:18542924
  locator: Europe PMC MED resultList.result[0].abstractText, comparison of specific
    activity across growth substrates.
  snapshot_sha256: 51e76e792508f59a1dab1e81c4f6389718f6fc9447668bc37b8fd381e0bc1948
  support: supports
  summary: Aerobically benzoate-grown cells showed 20 nmol per minute per mg of protein
    of benzoyl-CoA thioesterase activity. The abstract reports no activity in the
    other growth comparisons. It does not attribute every unit in cells to one enzyme.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-orf1-expression
  kind: primary_source
  reference: PMID:12399500
  locator: 'Results, #sec23, paragraph before Fig. 5 and Table 5. Table 3, spot 7,
    and footnote c.'
  snapshot_sha256: ed2e8090407ef04071f6849ae83e8065e68d6981f0bc324cb8a0a7ff39144e99
  support: supports
  summary: The report on transcription during growth on benzoate versus malate singles
    out ORF 1 as an exception to induction. Spot 7 was assigned tentatively to ORF
    1 or 8 and lacked a sequence call. These data do not demonstrate induction of
    ORF 1 protein.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-lactone-structure
  kind: database
  reference: CHEBI:49304
  locator: ChEBI 255, CHEBI:49304, rdfs:label, rdfs:subClassOf CHEBI:37581, oio:hasRelatedSynonym,
    chemrof:smiles_string, charge and formula.
  snapshot_sha256: 2f821f891fa0c28edf5ecb43b7bf27d2088e5cf76c8179475d42897e53c1f1a1
  support: supports
  summary: The gamma-lactone has the CoA thioester at C1, ring oxygen at C3 and the
    lactone carbonyl at C6. The neutral structure has formula C27H42N7O19P3S. The
    configuration at the ring carbon is unspecified.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-lactonase-go
  kind: database
  reference: GO:0050490
  locator: GO 2026-07-26, GO:0050490, rdfs:label, IAO:0000115, oio:hasRelatedSynonym
    and oio:hasDbXref EC:3.1.1.25.
  snapshot_sha256: 2f821f891fa0c28edf5ecb43b7bf27d2088e5cf76c8179475d42897e53c1f1a1
  support: supports
  summary: The function is hydrolysis of a 1,4-lactone with water to a 4-hydroxyacid.
    The entry includes the gamma-lactonase synonym. The definition supplies the reaction
    class. It makes no assignment to ORF 2.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-predicted-opening
  kind: primary_source
  reference: PMID:12399500
  locator: 'Discussion, #sec26, proposed steps from cis-3,4-dehydroadipyl-CoA, ORF
    2 sentence. Compare Table 4, ORF 2.'
  snapshot_sha256: ed2e8090407ef04071f6849ae83e8065e68d6981f0bc324cb8a0a7ff39144e99
  support: supports
  summary: The authors nominate the predicted lactonase for opening the lactone of
    3-hydroxyadipyl-CoA. They leave the relationship between the lactone and the trans
    intermediate unresolved.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-workup-alternative
  kind: primary_source
  reference: PMID:12399500
  locator: 'Discussion, #sec26, sentence preceding the ORF 2 proposal. Compare the
    formal lactonase annotation in Table 4.'
  snapshot_sha256: ed2e8090407ef04071f6849ae83e8065e68d6981f0bc324cb8a0a7ff39144e99
  support: supports
  summary: The authors also consider spontaneous formation or an artifact during preparation.
    The ORF 2 proposal does not require the lactone to have been an intracellular
    intermediate.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-orf2-accession
  kind: database
  reference: NCBIProtein:AAN39366.1
  locator: GBSeq, accession-version, length, organism and source taxon. CDS coded_by
    and product qualifiers, compared with GenBank AF548005.1.
  snapshot_sha256: 97f25b94ee6c11562001db389239f7cdfee8bb771c4dfe35ff22fc564838bb7b
  support: supports
  summary: AAN39366.1 is the 256-residue ORF 2 product in taxon 59406. GenPept labels
    it lactonase, but the CDS note proposes lactonization of 3-hydroxyadipyl-CoA.
    Neither field demonstrates activity or establishes direction.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-early-abstract
  kind: primary_source
  reference: https://europepmc.org/article/MED/8335640
  locator: Europe PMC core JSON, resultList.result[0].abstractText, substrate comparison
    and apparent masses.
  snapshot_sha256: 284be4cce23b4a2088bb4866776dd8cb45676542200adb2d5cd569bde588e681
  support: context_only
  summary: The public abstract agrees with Table 2 on the aerobic ligase and the 130
    and 56 kDa estimates. Its historical downstream interpretation is superseded.
    It is the same study as the indexed Results.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-orf-cds
  kind: database
  reference: https://www.ncbi.nlm.nih.gov/nuccore/AF548005.1
  locator: AF548005.1, source taxon, linked PMID and CDS entries for ORFs 1, 2 and
    7, including notes, translation and protein_id.
  snapshot_sha256: b25a63147df42844780f3f53a00e13afa6a0d80116b73dab715995d937ad6e67
  support: supports
  summary: Each accession agrees with its own GenPept coding interval, strand and
    complete deposited translation. ORF 2 is AAN39366.1. The product label and the
    lactonization note do not settle reaction direction.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-ligase-partials
  kind: database
  reference: RHEA:10133
  locator: Rhea 142 RDF, comment on 10133 and master 10132. Compare comments on masters
    69803 and 69807 and the directional mapping table.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Rhea divides the ligase reaction into 69803 and 69807. Their forward reactions
    69804 and 69808 sum to 10133. One benzoyl-AMP and one hydron cancel. The database
    division does not identify a KB740 intermediate experimentally.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-adenylation
  kind: database
  reference: RHEA:69804
  locator: Rhea RDF, http://rdf.rhea-db.org/69804, rh:equation, rh:substrates, rh:products,
    rh:isChemicallyBalanced and rh:status.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Rhea assigns the approved direction benzoate + ATP + H(+) => benzoyl-AMP
    + diphosphate. The equation balances with the specified ionic forms. This is a
    formal step inferred for KB740.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-thioester-formation
  kind: database
  reference: RHEA:69808
  locator: Rhea RDF, http://rdf.rhea-db.org/69808, rh:equation, rh:substrates, rh:products,
    rh:isChemicallyBalanced and rh:status.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Rhea assigns the approved direction benzoyl-AMP + CoA => benzoyl-CoA +
    AMP + H(+). The equation balances with the specified ionic forms. This is a formal
    step inferred for KB740.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: box-adenylate
  kind: database
  reference: CHEBI:149705
  locator: ChEBI 255, CHEBI:149705, label, charge, formula and IAO:0000115 in the
    selected ontology rows.
  snapshot_sha256: 2f821f891fa0c28edf5ecb43b7bf27d2088e5cf76c8179475d42897e53c1f1a1
  support: supports
  summary: The benzoyl adenylate is benzoyl-AMP(1-), C17H17N5O8P. Both steps use the
    identical ionic form.
  accessed_at: '2026-12-20T17:59:48.462827Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The KB740 aerobic ligase supplies benzoyl-CoA for the Box reactions. A
    tagged A. evansii ORF 1 protein hydrolyzed benzoyl-CoA. ORF 2 is a candidate for
    opening the tentative lactone. The seven-reaction route retains four unresolved
    lower enzyme assignments.
  target_ids:
  - MetaCyc:PWY-1361
  evidence_ids:
  - native
  - box-cell-tracer
  - box-extract-label
  - box-hydrolysis-control
  - box-trans-coupling
  - box-lactone-order
  - box-cluster-gap
  - box-product-pair
  - box-kinetics-number
  - box-recovery-shift
  - box-unspecified-hydroxy
  - box-orf2-hypothesis
  - box-orf2-direction
  - box-benzoate-reactant
  - box-activation-equation
  - box-purified-ligase
  - box-ligase-fractions
  - box-early-enzyme
  - box-historical-name
  - box-atp-reactant
  - box-coa-reactant
  - box-ligase-product
  - box-amp-product
  - box-coupled-assay
  - box-early-nucleotide
  - box-diphosphate-product
  - box-orf7-accession
  - box-ligase-read
  - box-ligase-comparison
  - box-ligase-rhea
  - box-metal-requirement
  - box-mg-identity
  - box-carbon-comparison
  - box-boxab-assay
  - box-boxab-input
  - box-thioester-class
  - box-acyl-path
  - box-thioester-scope
  - box-hydrolase-scope
  - box-water-substrate
  - box-hydrolysis-rhea
  - box-acid-class
  - box-benzoate-path
  - box-coa-release
  - box-early-orf1
  - box-coa-protection
  - box-ionic-balance
  - box-orf1-accession
  - box-orf1-construct
  - box-orf1-activity
  - box-orf1-expression
  - box-lactone-structure
  - box-lactonase-go
  - box-predicted-opening
  - box-workup-alternative
  - box-orf2-accession
  - box-early-abstract
  - box-orf-cds
  - box-ligase-partials
  - box-adenylation
  - box-thioester-formation
  - box-adenylate
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The aerobic ligase assignment agrees with the deposited ORF 7 and both
    N-terminal reports. The substrate comparison separates the purified enzyme from
    mixed fractions. The thioesterase reaction retains its construct qualifier. The
    formal partial reactions sum to the ligase equation. The tracer table separates
    benzoate from residual thioester. The NMR data distinguish the open chain and
    the possible lactone. Table II and Figure 8 agree on the product numbers despite
    a conflicting sentence on page 25004. The protein annotation and article propose
    different directions for ORF 2.
  target_ids:
  - MetaCyc:PWY-1361
  evidence_ids:
  - native
  - box-cell-tracer
  - box-extract-label
  - box-hydrolysis-control
  - box-trans-coupling
  - box-lactone-order
  - box-cluster-gap
  - box-product-pair
  - box-kinetics-number
  - box-recovery-shift
  - box-unspecified-hydroxy
  - box-orf2-hypothesis
  - box-orf2-direction
  - box-benzoate-reactant
  - box-activation-equation
  - box-purified-ligase
  - box-ligase-fractions
  - box-early-enzyme
  - box-historical-name
  - box-atp-reactant
  - box-coa-reactant
  - box-ligase-product
  - box-amp-product
  - box-coupled-assay
  - box-early-nucleotide
  - box-diphosphate-product
  - box-orf7-accession
  - box-ligase-read
  - box-ligase-comparison
  - box-ligase-rhea
  - box-metal-requirement
  - box-mg-identity
  - box-carbon-comparison
  - box-boxab-assay
  - box-boxab-input
  - box-thioester-class
  - box-acyl-path
  - box-thioester-scope
  - box-hydrolase-scope
  - box-water-substrate
  - box-hydrolysis-rhea
  - box-acid-class
  - box-benzoate-path
  - box-coa-release
  - box-early-orf1
  - box-coa-protection
  - box-ionic-balance
  - box-orf1-accession
  - box-orf1-construct
  - box-orf1-activity
  - box-orf1-expression
  - box-lactone-structure
  - box-lactonase-go
  - box-predicted-opening
  - box-workup-alternative
  - box-orf2-accession
  - box-early-abstract
  - box-orf-cds
  - box-ligase-partials
  - box-adenylation
  - box-thioester-formation
  - box-adenylate
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: Keep the single major finding open. The lower product assignments and the
    ORF 2 proposal clarify a possible side reaction. They leave the four lower catalysts,
    the sequence of reactions and the absolute configuration of the observed hydroxy
    product unresolved.
  target_ids:
  - MetaCyc:PWY-1361
  evidence_ids:
  - native
  - box-cell-tracer
  - box-extract-label
  - box-hydrolysis-control
  - box-trans-coupling
  - box-lactone-order
  - box-cluster-gap
  - box-product-pair
  - box-kinetics-number
  - box-recovery-shift
  - box-unspecified-hydroxy
  - box-orf2-hypothesis
  - box-orf2-direction
  - box-benzoate-reactant
  - box-activation-equation
  - box-purified-ligase
  - box-ligase-fractions
  - box-early-enzyme
  - box-historical-name
  - box-atp-reactant
  - box-coa-reactant
  - box-ligase-product
  - box-amp-product
  - box-coupled-assay
  - box-early-nucleotide
  - box-diphosphate-product
  - box-orf7-accession
  - box-ligase-read
  - box-ligase-comparison
  - box-ligase-rhea
  - box-metal-requirement
  - box-mg-identity
  - box-carbon-comparison
  - box-boxab-assay
  - box-boxab-input
  - box-thioester-class
  - box-acyl-path
  - box-thioester-scope
  - box-hydrolase-scope
  - box-water-substrate
  - box-hydrolysis-rhea
  - box-acid-class
  - box-benzoate-path
  - box-coa-release
  - box-early-orf1
  - box-coa-protection
  - box-ionic-balance
  - box-orf1-accession
  - box-orf1-construct
  - box-orf1-activity
  - box-orf1-expression
  - box-lactone-structure
  - box-lactonase-go
  - box-predicted-opening
  - box-workup-alternative
  - box-orf2-accession
  - box-early-abstract
  - box-orf-cds
  - box-ligase-partials
  - box-adenylation
  - box-thioester-formation
  - box-adenylate
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - MetaCyc:PWY-1361
  evidence_ids:
  - projection
findings:
- finding_id: box-lower-catalysts
  issue_key: box-20261212-kb740-lower-catalysts
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: KB740 tracer products and an ORF 14 candidate narrow the four unresolved
    lower Box enzyme assignments
  description: The proposed lactone opening by ORF 2 (AAN39366.1) is distinct from
    the hydration in the seven-step route. NMR supports an open-chain product alongside
    a tentative lactone. Their recovery cannot establish the in vivo order or C3 configuration.
    The sequence record suggests lactonization while the article proposes hydrolysis.
    ORF 14 (AAN39378.1) remains a candidate for thiolysis. The KB740 isomerase, hydratase,
    dehydrogenase and thiolase still lack direct functional assignments.
  target_ids:
  - MetaCyc:PWY-1361
  field_paths:
  - reactions
  - mechanistic_edges[id=chem024]
  - mechanistic_edges[id=chem028]
  - mechanistic_edges[id=chem034]
  - mechanistic_edges[id=chem039]
  - mechanistic_edges[id=chem043]
  - mechanistic_edges[id=chem044]
  - mechanistic_edges[id=chem045]
  - mechanistic_edges[id=kb740-orf14-thiolase]
  - mechanistic_edges[id=kb740-proposed-lactone-input]
  - mechanistic_edges[id=kb740-proposed-lactone-water]
  - mechanistic_edges[id=kb740-proposed-hydroxyadipyl-product]
  - mechanistic_edges[id=kb740-orf2-lactone-opening]
  evidence_ids:
  - native
  - predecessor
  - kb740-trans-product
  - kb740-hydroxy-product
  - kb740-orf14
  - source-bindings
  - evansii-cluster
  - evansii-box-genes
  - evansii-orf14
  - cluster-proposal
  - aldehyde-gene-map
  - evansii-aldh
  - aldehyde-nmr
  - evansii-oxygen
  - epoxide-exchange
  - box-trans-coupling
  - box-lactone-order
  - box-cluster-gap
  - box-product-pair
  - box-kinetics-number
  - box-recovery-shift
  - box-unspecified-hydroxy
  - box-orf2-hypothesis
  - box-orf2-direction
  - box-lactone-structure
  - box-lactonase-go
  - box-predicted-opening
  - box-workup-alternative
  - box-orf2-accession
  - box-orf-cds
  normalization_reason: Retain the predecessor action for direct activity or genetic
    evidence on each lower enzyme. Preserve the observed KB740 intermediates, the
    possible interconversion during workup and the ORF 14 homology prediction as distinct
    observations.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-i-aerobic.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T193542Z-benzoyl-coa-aerobic-causal-graph
    finding_id: box-lower-catalysts
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-benzoyl-aerobic-kb740-isotope-products
    finding_id: box-lower-catalysts
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-benzoyl-lb400-chromosomal-aldh
    finding_id: box-lower-catalysts
  - repository: CultureBotAI/PathwayMech
    review_id: 20261219T041727Z-evansii-boxab-cofactors-and-ring-cleavage
    finding_id: box-lower-catalysts
actions:
- action_id: verify-box-lower-catalysts
  description: Seek direct KB740 assignments for isomerization, hydration, oxidation
    and thiolysis. Distinguish formation of the lactone during isolation from a physiological
    branch. Resolve the proposal for ORF 2 separately from the reaction order, C3
    stereochemistry and activity of ORF 14.
  finding_ids:
  - box-lower-catalysts
  target_ids:
  - MetaCyc:PWY-1361
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-i-aerobic.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify enzyme identity, strain, reaction substrates/products and primary assay
    or genetic evidence for each proposed lower activity.
  - Keep KB740, EbN1, CIB and LB400 evidence separate and save any supported change
    through native history with a successor assessment.
limitations:
- The native source equation retains the (3S) hydroxy product. The tracer experiment
  measured the carbon skeleton without assigning C3 absolute configuration. The final
  thiolysis was outside this product measurement.
- The 2001 authors print DSM6869 for KB740. The issuer identifier discrepancy, separate
  CIB regulatory evidence, EbN1 context and remaining historical-access gaps retain
  the predecessor boundaries.
- The 2008 LB400 aldehyde dehydrogenase study was inspected through an author-adapted
  dissertation chapter, the indexed article abstract and its original structure deposit.
  The deposited NADPH model includes weak density in the nicotinamide region.
- The LB400 study used non-CoA aldehydes in its kinetic assays. Direct native-substrate
  measurements on the A. evansii preparation remain organism-specific.
- The 2011 BoxA composition is available here at abstract level. Preparation-dependent
  recovery in 2001 cannot establish universal occupancy. The reduced substrate complex
  has unresolved iron valence. Product trapping does not identify the inactivated
  component.
- The BoxD product assignment is stronger for the constitution than the alkene geometry.
  Expression comparisons leave the directly sensed inducer unresolved in KB740. The
  PCR fragment lengths differ from spans in the deposited sequence. The CIB promoter
  evidence remains strain-specific.
- The 1993 ligase account was checked in indexed Results and Table 2 and in the public
  abstract. Some units and superscripts are distorted in the indexed text. The two
  discrete ligase steps come from Rhea. No direct KB740 adenylate observation was
  established.
- The 2008 A. evansii thioesterase study was available as an abstract. The reported
  activity of a tagged protein cannot allocate native extract activity or quantify
  CoA protection. Its historical dihydrodiol terminology gives no evidence for hydrolysis
  of the corrected epoxide.
- The neutral lactone and open acid show the proposed connectivity without assigning
  stereochemistry. The scheme does not establish their intracellular abundance, the
  direction of ORF 2 activity or a transfer to the stereospecific downstream reaction.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261219T041727Z-evansii-boxab-cofactors-and-ring-cleavage
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The KB740 tracer experiment and ORF 7 protein evidence support the entry reaction.
  The ORF 1 assay concerns a tagged preparation. The tentative lactone and hydroxy
  acid have separate nodes. Four predicted edges cover their proposed interconversion
  and its possible relation to ORF 2. The graph leaves the stereospecific continuation
  open.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
