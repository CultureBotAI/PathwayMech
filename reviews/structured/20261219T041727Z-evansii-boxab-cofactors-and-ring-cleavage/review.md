# Scientific successor review of benzoyl-CoA degradation I (aerobic)

- Review: 20261219T041727Z-evansii-boxab-cofactors-and-ring-cleavage
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-19T04:17:22.861141Z
- Finished UTC: 2026-12-19T04:17:27.053804Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The aerobic route now links KB740 gene products to expression, cofactors and the first two material transfers. Four BoxB structures support a diiron site. The corrected BoxAB product and separate BoxC and BoxD assays establish the upper sequence. The lower catalysts remain unresolved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d9ed5c4ba98ad58b13d6cece0005051e456b2347.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-1361 | data/pathways/benzoyl-coa-degradation-i-aerobic.yaml | maintained | benzoyl-CoA degradation I (aerobic) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-energy-release-1218/kgx | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:PWY-1361 | 8448 passed, 3 skipped, 22 warnings in 7551.48s (2:05:51) |
| git diff --check | passed | True | MetaCyc:PWY-1361 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:PWY-1361.

The aerobic route now links KB740 gene products to expression, cofactors and the first two material transfers. Four BoxB structures support a diiron site. The corrected BoxAB product and separate BoxC and BoxD assays establish the upper sequence. The lower catalysts remain unresolved.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:PWY-1361.

The gene assignments agree with independent translations and resolve two published numbering conflicts. BoxC stimulates turnover in vitro. Product-dependent inactivation and the ORF 14 thiolase assignment remain predictions. The CIB comparisons identify the relevant strain and constructs. The deposited cluster, GenPept, protein records, original article panels and PDB coordinates distinguish observed composition and products from proposed chemistry. The isotope exchange experiment explains why the aldehyde can lose oxygen label. The 2011 reductase study was checked at abstract level.

### Explicit predecessor finding reassessment

completeness: concern. Targets: MetaCyc:PWY-1361.

Retain the open lower-pathway finding. The terminal candidate now has an exact accession and a prediction edge. The evidence still does not assign all four lower reactions to KB740 enzymes.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:PWY-1361.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### box-lower-catalysts: KB740 tracer products and an ORF 14 candidate narrow the four unresolved lower Box enzyme assignments

major / open / confirmed; issue key: box-20261212-kb740-lower-catalysts.

The verified 402-residue product of AF548005.1 ORF 14 is AAN39378.1. Its terminal thiolysis assignment remains a prediction based on sequence similarity. The diagram and CDSs distinguish ORF 11, which encodes BoxC. KB740 tracer products do not fix the lower reaction order, the lactone relationship or the absolute configuration of the open-chain hydroxy product. The four lower KB740 catalysts still lack direct functional assignments.

## Recommended Actions And Acceptance Checks

### verify-box-lower-catalysts

Seek strain-matched evidence for the isomerization, hydration, oxidation and thiolysis steps. Check the geometry and order of the enoyl intermediates and the lactone relationship. Direct evidence for AAN39378.1 acting on 3-oxoadipyl-CoA would resolve the specific terminal candidate.

- Verify enzyme identity, strain, reaction substrates/products and primary assay or genetic evidence for each proposed lower activity.
- Keep KB740, EbN1, CIB and LB400 evidence separate and save any supported change through native history with a successor assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/benzoyl-coa-degradation-i-aerobic.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 78 top-level edges and 86 references. The gene assignments agree with independent translations and resolve two published numbering conflicts. BoxC stimulates turnover in vitro. Product-dependent inactivation and the ORF 14 thiolase assignment remain predictions. The CIB comparisons identify the relevant strain and constructs. |
| predecessor | reviews/structured/20261215T214147Z-benzoyl-lb400-chromosomal-aldh/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Retain the open lower-pathway finding. The terminal candidate now has an exact accession and a prediction edge. The evidence still does not assign all four lower reactions to KB740 enzymes. |
| projection | Final generated record page and KGX export for MetaCyc:PWY-1361; .temp/causal-graphs-2026-12-10/microbial-energy-release-1218/final-projection-reading.json and .temp/causal-graphs-2026-12-10/microbial-energy-release-1218/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-energy-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The gene assignments agree with independent translations and resolve two published numbering conflicts. BoxC stimulates turnover in vitro. Product-dependent inactivation and the ORF 14 thiolase assignment remain predictions. The CIB comparisons identify the relevant strain and constructs. |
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

## Limits And Additional Notes

- The native source equation retains the (3S) hydroxy product. The tracer experiment measured the carbon skeleton without assigning C3 absolute configuration. The final thiolysis was outside this product measurement.
- The 2001 authors print DSM6869 for KB740. The issuer identifier discrepancy, separate CIB regulatory evidence, EbN1 context and remaining historical-access gaps retain the predecessor boundaries.
- The 2008 study was inspected through an author-adapted dissertation chapter, the indexed article abstract and its original structure deposit. The deposited NADPH model includes weak density in the nicotinamide region.
- The LB400 study used non-CoA aldehydes in its kinetic assays. Direct native-substrate measurements on the A. evansii preparation remain organism-specific.
- The 2011 BoxA composition is available here at abstract level. Preparation-dependent recovery in 2001 cannot establish universal occupancy. The reduced substrate complex has unresolved iron valence. Product trapping does not identify the inactivated component.
- The BoxD product assignment is stronger for the constitution than the alkene geometry. Expression comparisons leave the directly sensed inducer unresolved in KB740. The PCR fragment lengths differ from spans in the deposited sequence. The CIB promoter evidence remains strain-specific.
- The CIB operator assays and KB740 enzyme measurements have different biological scopes. The candidate thiolase still lacks a direct assay on the proposed substrate.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T041727Z-evansii-boxab-cofactors-and-ring-cleavage
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of benzoyl-CoA degradation I (aerobic)
started_at: '2026-12-19T04:17:22.861141Z'
finished_at: '2026-12-19T04:17:27.053804Z'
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
summary: The aerobic route now links KB740 gene products to expression, cofactors
  and the first two material transfers. Four BoxB structures support a diiron site.
  The corrected BoxAB product and separate BoxC and BoxD assays establish the upper
  sequence. The lower catalysts remain unresolved.
source:
  git_revision: d9ed5c4ba98ad58b13d6cece0005051e456b2347
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: e240aeaf81066e51df2016fc9fde2bdb720c81aa75b3e3f714c71bf5394f276b
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 2579f83ff5e66735eeefd70018ef093db18f83285db92b66f01c99746a9aa36a
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 1bee30ff579ad25c1adce8f3c5ff58dd1484661e2a2ce2c43c50b1ffda87a8e4
    role: context
  - path: data/pathways/benzoyl-coa-degradation-i-aerobic.yaml
    sha256: 414a4ea08d761f1ec38c845be418827586e9dd1909d35c98d6a5229c8b570b58
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-energy-application.json
    sha256: a511f126d93ae2b6239a5cd969f6e8b97091ff3427e640d2d39e21927e8bd11c
    role: context
  - path: reviews/structured/20261215T214147Z-benzoyl-lb400-chromosomal-aldh/review.yaml
    sha256: 42d2dc3e35c41badd5be647c3cb308d54dfd60a19f5de4590e897360ea6e3604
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
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-energy-release-1218/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-energy-release-1218/kgx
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
  summary: 8448 passed, 3 skipped, 22 warnings in 7551.48s (2:05:51)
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
  accessed_at: '2026-12-19T04:17:27.053804Z'
  support: supports
  snapshot_sha256: 414a4ea08d761f1ec38c845be418827586e9dd1909d35c98d6a5229c8b570b58
  summary: The record has 78 top-level edges and 86 references. The gene assignments
    agree with independent translations and resolve two published numbering conflicts.
    BoxC stimulates turnover in vitro. Product-dependent inactivation and the ORF
    14 thiolase assignment remain predictions. The CIB comparisons identify the relevant
    strain and constructs.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T214147Z-benzoyl-lb400-chromosomal-aldh/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-19T04:17:27.053804Z'
  support: context_only
  snapshot_sha256: 42d2dc3e35c41badd5be647c3cb308d54dfd60a19f5de4590e897360ea6e3604
  summary: Retain the open lower-pathway finding. The terminal candidate now has an
    exact accession and a prediction edge. The evidence still does not assign all
    four lower reactions to KB740 enzymes.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:PWY-1361
  locator: .temp/causal-graphs-2026-12-10/microbial-energy-release-1218/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/microbial-energy-release-1218/final-output-checks.json
  accessed_at: '2026-12-19T04:17:27.053804Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. Other records and mappings are unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-energy-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-19T04:17:27.053804Z'
  support: supports
  snapshot_sha256: a511f126d93ae2b6239a5cd969f6e8b97091ff3427e640d2d39e21927e8bd11c
  summary: The gene assignments agree with independent translations and resolve two
    published numbering conflicts. BoxC stimulates turnover in vitro. Product-dependent
    inactivation and the ORF 14 thiolase assignment remain predictions. The CIB comparisons
    identify the relevant strain and constructs.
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
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The aerobic route now links KB740 gene products to expression, cofactors
    and the first two material transfers. Four BoxB structures support a diiron site.
    The corrected BoxAB product and separate BoxC and BoxD assays establish the upper
    sequence. The lower catalysts remain unresolved.
  target_ids:
  - MetaCyc:PWY-1361
  evidence_ids:
  - native
  - evansii-cluster
  - evansii-box-genes
  - evansii-genpept-a
  - evansii-genpept-b
  - evansii-genpept-c
  - evansii-genpept-d
  - evansii-orf14
  - evansii-reductase
  - evansii-epoxidase
  - evansii-induction-c
  - evansii-induction-d
  - evansii-boxa-old
  - evansii-boxa-cofactors
  - evansii-reconstitution
  - evansii-ring-opening
  - evansii-aldh
  - evansii-oxygen
  - evansii-diiron
  - cib-control
  - evansii-model-3per
  - evansii-model-3pf7
  - evansii-model-3q1g
  - evansii-model-3pm5
  - cluster-spots
  - cluster-caption
  - cluster-junctions
  - cluster-proposal
  - aldehyde-gene-map
  - aldehyde-transfer
  - aldehyde-nmr
  - epoxide-ratios
  - epoxide-mass
  - epoxide-label
  - epoxide-exchange
  - epoxide-trapping
  - iron-ligands
  - cib-reporter
  - cib-shift
  - cib-protection
  - cib-cross
  - cib-native
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The gene assignments agree with independent translations and resolve two
    published numbering conflicts. BoxC stimulates turnover in vitro. Product-dependent
    inactivation and the ORF 14 thiolase assignment remain predictions. The CIB comparisons
    identify the relevant strain and constructs. The deposited cluster, GenPept, protein
    records, original article panels and PDB coordinates distinguish observed composition
    and products from proposed chemistry. The isotope exchange experiment explains
    why the aldehyde can lose oxygen label. The 2011 reductase study was checked at
    abstract level.
  target_ids:
  - MetaCyc:PWY-1361
  evidence_ids:
  - native
  - evansii-cluster
  - evansii-box-genes
  - evansii-genpept-a
  - evansii-genpept-b
  - evansii-genpept-c
  - evansii-genpept-d
  - evansii-orf14
  - evansii-reductase
  - evansii-epoxidase
  - evansii-induction-c
  - evansii-induction-d
  - evansii-boxa-old
  - evansii-boxa-cofactors
  - evansii-reconstitution
  - evansii-ring-opening
  - evansii-aldh
  - evansii-oxygen
  - evansii-diiron
  - cib-control
  - evansii-model-3per
  - evansii-model-3pf7
  - evansii-model-3q1g
  - evansii-model-3pm5
  - cluster-spots
  - cluster-caption
  - cluster-junctions
  - cluster-proposal
  - aldehyde-gene-map
  - aldehyde-transfer
  - aldehyde-nmr
  - epoxide-ratios
  - epoxide-mass
  - epoxide-label
  - epoxide-exchange
  - epoxide-trapping
  - iron-ligands
  - cib-reporter
  - cib-shift
  - cib-protection
  - cib-cross
  - cib-native
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Retain the open lower-pathway finding. The terminal candidate now has an
    exact accession and a prediction edge. The evidence still does not assign all
    four lower reactions to KB740 enzymes.
  target_ids:
  - MetaCyc:PWY-1361
  evidence_ids:
  - native
  - evansii-cluster
  - evansii-box-genes
  - evansii-genpept-a
  - evansii-genpept-b
  - evansii-genpept-c
  - evansii-genpept-d
  - evansii-orf14
  - evansii-reductase
  - evansii-epoxidase
  - evansii-induction-c
  - evansii-induction-d
  - evansii-boxa-old
  - evansii-boxa-cofactors
  - evansii-reconstitution
  - evansii-ring-opening
  - evansii-aldh
  - evansii-oxygen
  - evansii-diiron
  - cib-control
  - evansii-model-3per
  - evansii-model-3pf7
  - evansii-model-3q1g
  - evansii-model-3pm5
  - cluster-spots
  - cluster-caption
  - cluster-junctions
  - cluster-proposal
  - aldehyde-gene-map
  - aldehyde-transfer
  - aldehyde-nmr
  - epoxide-ratios
  - epoxide-mass
  - epoxide-label
  - epoxide-exchange
  - epoxide-trapping
  - iron-ligands
  - cib-reporter
  - cib-shift
  - cib-protection
  - cib-cross
  - cib-native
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
  description: The verified 402-residue product of AF548005.1 ORF 14 is AAN39378.1.
    Its terminal thiolysis assignment remains a prediction based on sequence similarity.
    The diagram and CDSs distinguish ORF 11, which encodes BoxC. KB740 tracer products
    do not fix the lower reaction order, the lactone relationship or the absolute
    configuration of the open-chain hydroxy product. The four lower KB740 catalysts
    still lack direct functional assignments.
  target_ids:
  - MetaCyc:PWY-1361
  field_paths:
  - reactions
  - mechanistic_edges[chem024]
  - mechanistic_edges[chem028]
  - mechanistic_edges[chem034]
  - mechanistic_edges[chem039]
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
actions:
- action_id: verify-box-lower-catalysts
  description: Seek strain-matched evidence for the isomerization, hydration, oxidation
    and thiolysis steps. Check the geometry and order of the enoyl intermediates and
    the lactone relationship. Direct evidence for AAN39378.1 acting on 3-oxoadipyl-CoA
    would resolve the specific terminal candidate.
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
- The 2008 study was inspected through an author-adapted dissertation chapter, the
  indexed article abstract and its original structure deposit. The deposited NADPH
  model includes weak density in the nicotinamide region.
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
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T214147Z-benzoyl-lb400-chromosomal-aldh
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The CIB operator assays and KB740 enzyme measurements have different biological
  scopes. The candidate thiolase still lacks a direct assay on the proposed substrate.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
