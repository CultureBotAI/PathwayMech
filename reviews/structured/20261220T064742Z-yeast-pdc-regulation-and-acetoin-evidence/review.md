# Scientific successor review of pyruvate fermentation to acetoin III

- Review: 20261220T064742Z-yeast-pdc-regulation-and-acetoin-evidence
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-20T06:47:38.145371Z
- Finished UTC: 2026-12-20T06:47:42.800012Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The yeast graph separates decarboxylation by three Pdc proteins from two routes to acetoin. Recombinant Pdc1 supports a reaction with pyruvate and acetaldehyde. Five other isozyme assignments remain predictions. The new evidence distinguishes control of expression and protein modification from formation of acetoin.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d43be58d4df23bb77e2734c4fa28136b65197f7e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-440 | data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml | maintained | pyruvate fermentation to acetoin III |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/kgx | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-440 | 8448 passed, 3 skipped, 22 warnings in 8875.89s (2:27:55) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-440 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-440.

The yeast graph separates decarboxylation by three Pdc proteins from two routes to acetoin. Recombinant Pdc1 supports a reaction with pyruvate and acetaldehyde. Five other isozyme assignments remain predictions. The new evidence distinguishes control of expression and protein modification from formation of acetoin.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-440.

The individual decarboxylase assays and reciprocal genetic comparisons support acetaldehyde supply. The lag during recombinant Pdc1 turnover links that supply to acetoin formation. The two routes have distinct immediate reactants despite identical overall balances when all acetaldehyde comes from pyruvate. PDC6 promoter occupancy, deletion and DNA binding data give different levels of support for five regulators. The effects of THI3 alleles on PDC1 RNA and carbon source on Ert1-dependent repression come from separate experiments. The three SGD mappings, current protein records, all 69 GO-CAM facts, nine activity instances and 33 coefficients agree with their stated sources. Two membership facts lack evidence individuals. The six UniProt acetoin annotations cite the same pair of papers. The Neuser comparison used longer aldehydes and the food samples do not identify a yeast enzyme. The brewery preparations establish chemistry without matching an S288C gene. The localization studies distinguish soluble activity in a fraction from fluorescence of individual tagged proteins.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: gomodel:YeastPathways_PWY3O-440.

Retain the isozyme finding. The acetaldehyde-only reactions lack gene-specific support. Only the Pdc1 comparison connects a defined protein to acetoin during pyruvate turnover. The remaining transfers, all nine activity locations, the glucose-specific effects and the proposed protein feedback on PDC1 retain explicit uncertainty.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-440.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### isozyme-carboligation: Resolve the five remaining isozyme-specific acetoin side reactions

major / open / confirmed; issue key: acetoin-20261212-isozyme-carboligation.

The six acetoin annotations share the Neuser and brewery citations. The first article compares crude preparations with longer aldehydes and identifies acetoin in foods. The brewery studies show formation of acetoin without a gene assignment. The recombinant Pdc1 experiment included pyruvate. No inspected gene-resolved forward assay establishes two-acetaldehyde condensation by Pdc1 or either acetoin reaction by Pdc5 or Pdc6. Decarboxylation assays, net balance and gene expression cannot distinguish those five pairs.

## Recommended Actions And Acceptance Checks

### resolve-carboligation

Check forward acetoin measurements for Pdc1 with acetaldehyde alone and for Pdc5 and Pdc6 with either substrate pair. Verify the protein identity, reactants present and product readout. Retain the brewery and mixed-substrate measurements under their own preparation identities.

- Separate PDC isozyme decarboxylation from acetoin carboligation evidence.
- Persist justified changes through native history and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 114 top-level edges and 59 references. The individual decarboxylase assays and reciprocal genetic comparisons support acetaldehyde supply. The lag during recombinant Pdc1 turnover links that supply to acetoin formation. The two routes have distinct immediate reactants despite identical overall balances when all acetaldehyde comes from pyruvate. PDC6 promoter occupancy, deletion and DNA binding data give different levels of support for five regulators. The effects of THI3 alleles on PDC1 RNA and carbon source on Ert1-dependent repression come from separate experiments. |
| predecessor | reviews/structured/20261219T005553Z-yeast-pdc-isozyme-expression-and-cofactors/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Retain the isozyme finding. The acetaldehyde-only reactions lack gene-specific support. Only the Pdc1 comparison connects a defined protein to acetoin during pyruvate turnover. The remaining transfers, all nine activity locations, the glucose-specific effects and the proposed protein feedback on PDC1 retain explicit uncertainty. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-440; .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-projection-reading.json and .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. The source mappings are unchanged. The primary and auxiliary source files are distinguished by their checksums. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-cohort-1220-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The individual decarboxylase assays and reciprocal genetic comparisons support acetaldehyde supply. The lag during recombinant Pdc1 turnover links that supply to acetoin formation. The two routes have distinct immediate reactants despite identical overall balances when all acetaldehyde comes from pyruvate. PDC6 promoter occupancy, deletion and DNA binding data give different levels of support for five regulators. The effects of THI3 alleles on PDC1 RNA and carbon source on Ert1-dependent repression come from separate experiments. |
| wt-carboligation | PMID:11412091 https://doi.org/10.1021/bi002856m; Original article pp. 7369–7372 and 7375–7376. Publicly indexed original PDF text read; local artifact is an attributed selection with printed-page and line locators, textual fragments and experimental observations. | supports | The yeast WT reference and E477Q were C-terminal His6 proteins expressed in E. coli BL21 and purified on Talon. A coupled 2,3-butanediol dehydrogenase/NADH assay monitored acetoin. A parallel acetolactate assay additionally used acetolactate decarboxylase. WT formed acetoin with pyruvate and added acetaldehyde. At 100 mM added acetaldehyde the WT acetoin rate increased by about 10%; the authors attribute the product to one pyruvate-derived intermediate and one acetaldehyde. The assay also generates free acetaldehyde from pyruvate. The wild-type preparation is distinct from E477Q, D28A and D28N. |
| wt-gene-lineage | PMID:17182735 https://doi.org/10.1073/pnas.0609973104; Original NIH PMC full article, Materials and Methods, Bacterial Strains and Plasmids, Overexpression and Purification of Proteins, reference 36 and independent Crossref bibliography. | supports | The same laboratory names its His6 enzyme construct pET22b(+)-pdcI and attributes both construction and purification to Liu et al. 2001, DOI 10.1021/bi002855u. The original carboligation study cites that preparation as reference 12. The PNAS paper supplies construct lineage and does not present the acetoin assay. |
| variant-provenance | PMID:19246454 https://doi.org/10.1074/jbc.M806228200; Original NIH PMC full article, Enzyme Purification, data collection, deposited variants and acknowledgments. | context_only | The authors identify the Jordan laboratory as the source of the D28A and E477Q variants and link the structures to deposits 2VK1 and 2VK8. A crystal does not establish turnover of the WT reagent. |
| d28a-coordinates | DOI:10.2210/pdb2vk1/pdb https://doi.org/10.2210/pdb2vk1/pdb; Original wwPDB coordinates, _entity_poly, _struct_ref, _struct_ref_seq and _struct_ref_seq_dif; complete 563-residue comparison. | context_only | The deposited D28A polymer is assigned to P06169 in four chains. Compared with S288C P06169 the polymer has D28A, A206V, V208D, T336A and I538V. The whole sequence supports the isozyme family while retaining strain-level differences. |
| e477q-coordinates | DOI:10.2210/pdb2vk8/pdb https://doi.org/10.2210/pdb2vk8/pdb; Original wwPDB coordinates, _entity_poly, _struct_ref, _struct_ref_seq and _struct_ref_seq_dif; complete 563-residue comparison. | context_only | The deposited E477Q polymer is assigned to P06169 in four chains and contains A206V, V208D, E477Q and I538V relative to S288C P06169. Both deposited variant sequences are substantially closer to P06169 than to P16467/P26263. Neither determines the WT assay vial sequence. |
| pdc1-allelic-fermentation | hdl:11388/250639 https://hdl.handle.net/11388/250639; Original Sassari doctoral thesis, chapter 4, Methods pp. 86–90 and results pp. 105–110, Fig. 11 and Fig. 12 A-C pixels. | context_only | CEN.PK111-61A lacked PDC1, PDC5 and PDC6. Wine K1 or flor 2D alleles were inserted separately at PDC1. The flor allele has a PDC5-derived central region. Gas chromatography measured supernatant acetoin during fermentation on modified synthetic must. The two genotypes showed transient, overlapping acetoin profiles across three independent experiments. Aerobic growth in flor medium produced concentrations below quantification. This whole-cell evidence does not distinguish carboligation routes or exclude acetolactate-derived acetoin. |
| brewing-aldehyde | PMID:6383467 https://doi.org/10.1021/bi00311a002; Original printed pp. 3577–3579, GLC controls, Figs. 3/4, Table I; p. 3581 yeast supplier. Selected attributed reading of the indexed print pages. | supports | An ion-exchange-purified brewer’s yeast PDC preparation produced acetoin with acetaldehyde as the sole carbon substrate. The product appeared in the enzyme-containing assay and was compared to authentic acetoin. A separate series measured acetoin with pyruvate and added acetaldehyde. |
| commercial-chiral | DOI:10.1039/p19930000309 https://doi.org/10.1039/P19930000309; Original p. 309, Table 1, acetaldehyde-only and mixed-substrate rows; Methods and footnotes. Selected attributed reading. | supports | After 21 hours the commercial yeast preparation gave 44 ± 4% R enantiomeric excess from acetaldehyde alone and 46 ± 1% from pyruvate plus acetaldehyde. |
| commercial-thesis | University of Warwick, Stephen Bornemann, deposit 110304. https://wrap.warwick.ac.uk/id/eprint/110304/; Original institutional PDF, printed p. 95 Table 2.9 and p. 139 preparation and analytical methods. | supports | The thesis identifies the as-supplied 12 U/mg commercial enzyme, distinct from the additionally gel-filtered stock. The triplicate measurements directly corroborate the later article’s table. |
| brewery-alpha4-tracer | PMID:8257682; Stivers and Washabaugh, pp. 13473–13475, Figure 1A–C, methods for the carbon tracer; p. 13477, isotope result preceding Table II. | supports | Initial-rate data identify acetoin formation from acetaldehyde by a separated brewery α4 fraction. In the separate experiment with labeled acetaldehyde, unlabeled pyruvate and pyruvamide, HPLC-isolated acetoin contained radioactivity and the competitive isotope discrimination was 1.10 ± 0.02 across four measurements. |
| brewery-fraction-identity | PMID:3512552; Kuo et al., JBC 261, 3316–3319. Table I and Figures 1–3 on p. 3317; Results on p. 3318. | supports | The ion-exchange separation cited by the later authors gave distinct single- and double-band fractions with retained elution and gel patterns after rechromatography. The activity readout here was pyruvate decarboxylation. The study did not assign the underlying S288C gene products. |
| pdc5-thdp-extracts | PMID:2185016; Printed pp. 617–620, Table 1b, Fig. 5 and p. 620 Discussion, “Pyruvate decarboxylase structure”. The discussion reports the ThDP comparison as data not shown. | supports | The authors compared the Pdc1 and Pdc5 activities in reciprocal-deletion yeast extracts and reported no detectable difference in apparent affinity for thiamin diphosphate. They did not give numerical ThDP values or determine bound cofactor stoichiometry. |
| pdc1-gene | Entrez:850733; S288C Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD and organism fields. | supports | PDC1 at YLR044C maps to SGD S000004034. The reviewed P06169 sequence entry links the same gene and SGD identifiers. These reference links do not identify the source of a brewery fraction. |
| pdc6-gene | Entrez:852978; S288C Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD and organism fields. | supports | PDC6 at YGR087C maps to SGD S000003319. The reviewed P26263 sequence entry links the same gene and SGD identifiers. These reference links do not identify the source of a brewery fraction. |
| pdc5-gene | Entrez:850825; S288C Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD and organism fields. | supports | PDC5 at YLR134W maps to SGD S000004124. The reviewed P16467 sequence entry links the same gene and SGD identifiers. These reference links do not identify the source of a brewery fraction. |
| pdc2-sequence | UniProtKB:P32896; Version 193, results[0], genes[0], organism, sequence and GeneID and SGD links. | supports | Pdc2 is the 925-residue transcriptional regulator at YDR081C, GeneID 851654 and SGD S000002488. The three catalytic isozymes have separate identities. |
| cofactor-source | UniProtKB:P06169; Version 247, comments[10] and [11], cofactor and stoichiometry evidence. | supports | Both Pdc1 cofactor annotations point to the preparation described in PMID:10651824. The strain behind that citation requires separate verification. |
| brewery-template | PMID:10651824; pp. 862–863, preparation, model refinement and structure quality. | supports | The authors lacked the gene sequence of the brewer’s yeast preparation. They fitted a PDC1 template to the density. The two modeled chains have two magnesium ions and two thiamine diphosphates in total. |
| brewery-sample | DOI:10.2210/pdb1qpb/pdb; Revision 1.3, _entity_src_nat, _struct_ref, _struct_ref_seq_dif and _pdbx_nonpoly_scheme. | supports | The sample is S. pastorianus Weihenstephan 34/70. Both chains map to P06169 but differ at positions 206, 208, 336 and 538. The alignment cannot establish an S288C isozyme assignment. |
| cofactor-2vk1 | DOI:10.2210/pdb2vk1/pdb; Revision 2.2, _entity_src_gen, _entity_poly, _struct_ref_seq, _atom_site and _struct_conn for A–D. | supports | D28A also differs from P06169 at A206V, V208D, T336A and I538V. Each chain models residues 2–563 with one Mg²⁺ and one TPP. The distances from Mg²⁺ to O1A and O3B span 2.057–2.240 Å. These are coordinate observations in recombinant variants. |
| cofactor-2vk8 | DOI:10.2210/pdb2vk8/pdb; Revision 1.4, _entity_src_gen, _entity_poly, _struct_ref_seq, _atom_site and _struct_conn for A–D. | supports | E477Q also differs from P06169 at A206V, V208D and I538V. Each chain models residues 2–563 with one Mg²⁺ and one TPP. The distances from Mg²⁺ to O1A and O3B span 2.045–2.111 Å. These are coordinate observations in recombinant variants. |
| pdc-segregants | PMID:2185016; pp. 616–620, Table 1b–d and Figs. 2, 4, 5 and 6. | supports | The full-length PDC RNA signals in reciprocal deletion strains are stronger on glucose. A separate S1 assay identifies PDC5 RNA in the PDC1 deletion. Table 1b prints 0.5 for the double deletion despite the textual non-detection. The pdc2-122 comparison measures total activity. |
| pdc6-deletions | PMID:1744053; pp. 7963–7967, Tables 1–2, Figs. 3–4 and probe discussion. | supports | The YSH strains retaining only PDC6 among the three PDC genes fell below the same activity limits as the triple deletion. Loss of PDC6 alone reduced total activity on ethanol. The authors flag possible RNA cross-hybridization. These results constrain the interpretation of forced expression in IMZ031. |
| pdc1-feedback | PMID:10231381; pp. 192–198, Figs. 1, 2, 4, 6 and 7 and Tables 1–5. | supports | The pdc1-8 and pdc1-14 strains produced protein and retained repression despite low activity. The full deletion in Table 3 differs from the partial deletion in Fig. 2. The wild-type recombinant preparation was assayed for pyruvate decarboxylation using coupled detection. |
| pdc5-thiamine | PMID:10338141; pp. 246–249, Figs. 1–4 and Tables 1 and 2, reporter normalization and mass identification of spot 1. | supports | Removing thiamine increased wild-type PDC5-lacZ from 1 to 34% of the supplemented PDC1-lacZ reference. Wild type without thiamine and the pdc1 deletion under both conditions showed a Pdc5 signal. Total specific activity did not increase with thiamine omission. |
| pdc-rna-array | PMID:16194233; pp. 468–471 and 476–477, Tables 1–2, expression results, strains and medium. | supports | The PDC5 signal saturated, giving a lower bound of 50.7-fold. The PDC6 ratio was 4.88. The text and methods differ on low thiamine. The displayed PDC1 intensities do not reproduce its stated ratio. |
| pdc5-promoter | PMID:22404710; pp. 141–146, Table 1 and Figs. 1–3, position B, full promoter and probe 5-1. | supports | ChIP detected C-terminally V5-tagged Pdc2 at the PDC5 promoter with similar recovery at both thiamine levels. The N-terminally His-tagged 1–581 fragment bound a shorter promoter segment in vitro. The integrated reporters showed thiamine responsiveness. |
| pdc-yfp-assay | PMID:37285346; pp. 3–4 and 6–7, methods, Fig. 2A, results and the S1 Fig legend. | supports | The paired yeast reporters show that Pdc2 supports both PDC1 and PDC5. The PDC5 response to thiamine deprivation persisted after THI2 or THI3 deletion. The PDC2 disruption was supported by ADH1-driven PDC1. |
| pdc-yfp-inventory | DOI:10.1371/journal.pone.0286744.s001; S1 Table, Sheet1 A5:B10, A60:B60 and A65:B66. | supports | DB397 and DB398 are the PDC1 and PDC5 promoter reporters. The inventory distinguishes DC235 and DC311 and identifies the bypass as DB411. It does not specify which strain supplied each bar. |
| pdc-yfp-feedback | DOI:10.1371/journal.pone.0286744.s003; S1 Fig, original EPS, embedded preview of the wild-type and pdc1 deletion groups. | supports | The PDC5 reporter signal increased after loss of PDC1 both with and without added thiamine. This comparison provides a second type of reporter for the feedback response. |
| pdc-tagged-kinetics | PMID:23423327; pp. 9440–9446, donor and expression host, purification, enzyme assays, Figs. 1–4 and Table 2. | supports | Separately purified C-terminally His-tagged Pdc1, Pdc5 and Pdc6 from BY4741 genes expressed in pdc-null yeast gave fitted maximum rates of 35.3, 50.1 and 15.8 µmol per minute per mg. The separate carboligation experiment used benzaldehyde and measured a different product. The printed Hill equation leaves the meaning of the affinity parameter uncertain. |
| pdc6-locus | UniProtKB:P26263; Version 211, genes[0], sequence and uniProtKBCrossReferences[20, 23]. / #/uniProtKBCrossReferences/41 | supports | The reviewed 563-residue Pdc6 entry links PDC6 at YGR087C to GeneID 852978 and SGD S000003319. PDC6 has a cytosol cross-reference to GO:0005829 with evidence IBA:GO_Central. The source uses ancestral inference. |
| pdc1-locus | UniProtKB:P06169; Version 247, genes[0], sequence and uniProtKBCrossReferences[30, 33]. / #/genes/0/orderedLocusNames/0, #/uniProtKBCrossReferences/9, #/sequence/length | supports | The reviewed 563-residue Pdc1 entry links PDC1 at YLR044C to GeneID 850733 and SGD S000004034. The reviewed YLR044C entry records a 563-residue product and pairs RefSeq protein NP_013145.1 with transcript NM_001181931.1. The ORF on the GFP page matches this locus. |
| pdc5-locus | UniProtKB:P16467; Version 218, genes[0], sequence and uniProtKBCrossReferences[21, 24]. / #/genes/0/orderedLocusNames/0, #/uniProtKBCrossReferences/6, #/sequence/length | supports | The reviewed 563-residue Pdc5 entry links PDC5 at YLR134W to GeneID 850825 and SGD S000004124. The reviewed YLR134W entry records a 563-residue product and pairs RefSeq protein NP_013235.1 with transcript NM_001182021.1. The ORF on the GFP page matches this locus. |
| decarboxylation-balance | RHEA:45484; Rhea RDF, 45485/rh:substrates → 45484_L/rh:contains1 → Participant_45484_compound_3719/rh:compound → Compound_3719. / Rhea RDF, 45485/rh:substrates → 45484_L/rh:contains1 → Participant_45484_compound_3249/rh:compound → Compound_3249. / Rhea RDF, 45485/rh:products → 45484_R/rh:contains1 → Participant_45484_compound_3952/rh:compound → Compound_3952. / Rhea RDF, 45485/rh:products → 45484_R/rh:contains1 → Participant_45484_compound_4391/rh:compound → Compound_4391. | supports | Rhea 45485 specifies pyruvate (CHEBI:15361) as a substrate with coefficient 1. Rhea 45485 specifies H(+) (CHEBI:15378) as a substrate with coefficient 1. Rhea 45485 specifies acetaldehyde (CHEBI:15343) as a product with coefficient 1. Rhea 45485 specifies CO2 (CHEBI:16526) as a product with coefficient 1. |
| aldehyde-condensation | RHEA:54364; Rhea RDF, 54365/rh:equation and 54365/rh:citation. / Rhea RDF, 54365/rh:substrates → 54364_L/rh:contains2 → Participant_54364_compound_3952/rh:compound → Compound_3952. / Rhea RDF, 54365/rh:products → 54364_R/rh:contains1 → Participant_54364_compound_1221/rh:compound → Compound_1221. | supports | The forward equation 2 acetaldehyde =&gt; acetoin cites PMID:6383467. The citation concerns brewer’s yeast pyruvate decarboxylase. Rhea 54365 specifies acetaldehyde (CHEBI:15343) as a substrate with coefficient 2. Rhea 54365 specifies acetoin (CHEBI:15688) as a product with coefficient 1. |
| mixed-reaction | RHEA:54368; Rhea RDF, 54369/rh:equation and 54369/rh:citation. / Rhea RDF, 54369/rh:substrates → 54368_L/rh:contains1 → Participant_54368_compound_3952/rh:compound → Compound_3952. / Rhea RDF, 54369/rh:substrates → 54368_L/rh:contains1 → Participant_54368_compound_3719/rh:compound → Compound_3719. / Rhea RDF, 54369/rh:substrates → 54368_L/rh:contains1 → Participant_54368_compound_3249/rh:compound → Compound_3249. / Rhea RDF, 54369/rh:products → 54368_R/rh:contains1 → Participant_54368_compound_1221/rh:compound → Compound_1221. / Rhea RDF, 54369/rh:products → 54368_R/rh:contains1 → Participant_54368_compound_4391/rh:compound → Compound_4391. | supports | The forward equation acetaldehyde + pyruvate + H(+) =&gt; acetoin + CO2 cites PMID:6383467. The citation concerns brewer’s yeast pyruvate decarboxylase. Rhea 54369 specifies acetaldehyde (CHEBI:15343) as a substrate with coefficient 1. Rhea 54369 specifies pyruvate (CHEBI:15361) as a substrate with coefficient 1. Rhea 54369 specifies H(+) (CHEBI:15378) as a substrate with coefficient 1. Rhea 54369 specifies acetoin (CHEBI:15688) as a product with coefficient 1. Rhea 54369 specifies CO2 (CHEBI:16526) as a product with coefficient 1. |
| pdc1-acetoin-annotations | UniProtKB:P06169; #/comments/8/reaction/evidences / #/comments/9/reaction/evidences | supports | For condensation of two acetaldehydes, the Pdc1 entry cites PMID:11141278 as experimental evidence (ECO:0000269) and PMID:6383467 as curator inference (ECO:0000305). The same pair occurs on the other acetoin reaction and on both other isozymes. For the reaction of pyruvate with acetaldehyde, the Pdc1 entry cites PMID:11141278 as experimental evidence (ECO:0000269) and PMID:6383467 as curator inference (ECO:0000305). The same pair occurs on the other acetoin reaction and on both other isozymes. |
| pdc5-acetoin-annotations | UniProtKB:P16467; #/comments/9/reaction/evidences / #/comments/8/reaction/evidences | supports | For the reaction of pyruvate with acetaldehyde, the Pdc5 entry cites PMID:11141278 as experimental evidence (ECO:0000269) and PMID:6383467 as curator inference (ECO:0000305). The same pair occurs on the other acetoin reaction and on both other isozymes. For condensation of two acetaldehydes, the Pdc5 entry cites PMID:11141278 as experimental evidence (ECO:0000269) and PMID:6383467 as curator inference (ECO:0000305). The same pair occurs on the other acetoin reaction and on both other isozymes. |
| pdc6-acetoin-annotations | UniProtKB:P26263; #/comments/9/reaction/evidences / #/comments/8/reaction/evidences | supports | For the reaction of pyruvate with acetaldehyde, the Pdc6 entry cites PMID:11141278 as experimental evidence (ECO:0000269) and PMID:6383467 as curator inference (ECO:0000305). The same pair occurs on the other acetoin reaction and on both other isozymes. For condensation of two acetaldehydes, the Pdc6 entry cites PMID:11141278 as experimental evidence (ECO:0000269) and PMID:6383467 as curator inference (ECO:0000305). The same pair occurs on the other acetoin reaction and on both other isozymes. |
| neuser-assay | PMID:11141278; p. 6191, preparation of crude extracts. pp. 6192–6193, crude extract comparison and Table 3 heading. | supports | The S. cerevisiae material came from retail baker’s yeast. The comparison used crude extracts, pyruvate and hexanal or (E)-2-hexenal. The reported products are eight-carbon acyloins. This experiment does not identify a yeast isozyme that makes acetoin. |
| neuser-samples | PMID:11141278; p. 6193, Natural Occurrence and Table 4, compound 1. Compare the substrates and products in Table 3. | supports | Table 4 identifies 3-hydroxy-2-butanone (acetoin) in sherry and soy sauce. The food samples do not identify the producing enzyme or distinguish the two substrate combinations. |
| chen-alone | PMID:6383467; Printed pp. 3577–3579, Fig. 4 and Table I. Reading, reaction and preparation. | supports | With acetaldehyde as the carbon substrate, the chromatogram was compared with an authentic acetoin standard. The pH 6 column reports 1.28 mM acetoin at 60 minutes and 1.54 mM at 120 minutes. The brewing preparation was not resolved by gene. |
| chen-mixed | PMID:6383467; Chen and Jordan, pp. 3577 and 3579. Purification of Brewers’ Yeast Pyruvate Decarboxylase and Kinetics of Acetoin Formation by Different Pathways. | supports | The authors measured initial acetoin formation by GLC with pyruvate and three concentrations of added acetaldehyde. The brewer’s yeast PDC preparation was purified by ion exchange and provided a predominant 58–60 kDa band. Its constituent gene products were unassigned. |
| brewery-fraction | PMID:8257682; Printed pp. 13473–13475, Experimental Procedures and Fig. 1. Reading, preparation. / Printed pp. 13473–13475, preparation, initial-rate experiments and Figure 1A–C; Results comparing the chromatographic and colorimetric readouts. | supports | The authors identify the starting mixture as S. carlsbergensis. The separated α₄ fraction is a biochemical preparation. This analysis does not assign the fraction to the reference PDC1, PDC5 or PDC6 gene. Stivers and Washabaugh compared acetoin formation from acetaldehyde by a brewery PDC mixture and its chromatographically separated α4 fraction. Figure 1 reports separate curves for the two preparations with and without the effector pyruvamide. |
| brewery-mixed-isotope | PMID:8257682; Printed p. 13475, determination of the carbon isotope effect; p. 13477, Results before Table II. | supports | The α4 fraction received [1,2-¹⁴C]acetaldehyde, unlabeled pyruvate and pyruvamide. After free acetaldehyde was removed, acetoin was isolated by reversed-phase HPLC. Product radioactivity and acetoin concentration gave a competitive isotope discrimination of 1.10 ± 0.02 (n = 4). |
| wt-lag | PMID:11412091; Printed pp. 7370–7372 and 7375–7376, wild-type assay and interpretation of the lag. Reading, observations 2–3. | supports | With pyruvate, the recombinant wild type formed acetoin after a lag. Added acetaldehyde eliminated the lag. The authors attribute this to the time needed to generate free acetaldehyde. They tested pyruvate turnover in both conditions. |
| recombinant-history | PMID:17182735; Materials and Methods, Bacterial Strains and Plasmids; Overexpression and Purification of Proteins; reference 36, DOI 10.1021/bi002855u. | supports | The same laboratory identifies pET22b(+)-pdcI as the source of the C-terminal His6-tagged yeast PDC. It attributes cloning and purification to Liu et al. 2001 (reference 36), the preparation paper cited by Sergienko and Jordan for WT and E477Q. |
| allele-pools | hdl:11388/250639; Coi doctoral thesis, chapter 4, pp. 86–90 and 105–110; strain table, allelic replacement, analytical methods, Figs. 9–12. Figure 12 legends and panels A–C. | supports | K1 wine and 2D flor PDC1 alleles were separately placed at the PDC1 locus of the CEN.PK111-61A pdc1Δ pdc5Δ pdc6Δ recipient. Figure 12A shows transient acetoin in both fermentations by supernatant GC. The two strains did not differ significantly. The aerobic cultures gave levels too low to quantify. |
| individual-extracts | PMID:22904058; p. 7542, 2-Oxo-acid decarboxylase assays, first paragraph and Results on single-gene expression. / pp. 7542–7543, Table 4, pyruvate rows for IMZ002 and IMZ025, footnote a. | supports | For pyruvate, the authors followed NADH loss in extracts containing an individual untagged yeast protein. The assay included alcohol dehydrogenase, MgCl₂ and thiamine pyrophosphate. It measured activity with both cofactors supplied, without a separate binding or omission test. The ARO10-only and THI3-only extracts gave pyruvate activity below the stated detection limit of 0.02 µmol per mg protein per minute. These are comparators for the individual PDC extracts. |
| individual-pyruvate-kinetics | PMID:22904058; p. 7543, Table 4, pyruvate, IMZ030 and footnote a. / p. 7543, Table 4, pyruvate, IMZ024 and footnote a. / p. 7543, Table 4, pyruvate, IMZ031 and footnote a. | supports | The Pdc1 extract gave a reported maximum rate of 1.5 ± 0.1 µmol per mg total protein per minute and a pyruvate Km of 2.8 ± 0.1 mM. The Hill coefficient was 1.9. The authors fitted the rate and Km separately from the Hill coefficient. The comparison used duplicate cultures. The Pdc5 extract gave a reported maximum rate of 1.3 ± 0.1 µmol per mg total protein per minute and a pyruvate Km of 5.1 ± 0.1 mM. The Hill coefficient was 2.3. The authors fitted the rate and Km separately from the Hill coefficient. The comparison used duplicate cultures. The Pdc6 extract gave a reported maximum rate of 1.5 ± 0.1 µmol per mg total protein per minute and a pyruvate Km of 2.9 ± 0.1 mM. The Hill coefficient was 2.2. The authors fitted the rate and Km separately from the Hill coefficient. The comparison used duplicate cultures. |
| purified-rate-comparison | PMID:23423327; pp. 9442–9443, pyruvate decarboxylase assay, kinetic methods and complementation results. / pp. 9442, 9444 and 9446, assay descriptions and Figs. 3–4. | supports | Each yeast isozyme restored growth on glucose in the pdc-null host. Purified preparations were tested across pyruvate concentrations with added thiamine diphosphate and MgCl₂. The assay measured NADH loss through alcohol dehydrogenase at 340 nm. The printed Hill equation leaves K₀.₅ unexponentiated, so the graph reports the fitted rate and Hill coefficient without inferring affinity. Extract decarboxylation activity ranked Pdc5 above Pdc1 above Pdc6. The separate carboligation assay used benzaldehyde and measured a different product. It cannot establish acetoin formation. |
| pdc1-reporter-and-tags | PMID:35304512; pp. 7–9, Tables 2–3 and methods for the recombinant protein. / pp. 3–4, Table 1, Results and Fig. 2, and p. 7, Table 2. | supports | The source of the cloned yeast PDC1 coding sequence was X2180-1A. The bacterial expression construct is described with N-terminal Strep and C-terminal His tags. The distinct chromosomal yeast reporter carried a C-terminal myc7His tag. The X2180-1A-derived chromosomal reporter showed an increased anti-nitrotyrosine signal after acidified nitrite exposure. The separate peptide analysis inferred nitration from aminotyrosine. The authors could not quantify individual site occupancy. |
| nitration-turnover | PMID:35304512; pp. 3–4, Fig. 3C–D and accompanying Results. / p. 8, PDC and ADH activity. Compare Fig. 1C on p. 3 with Fig. 3D on p. 4. | supports | The purified recombinant wild type had pyruvate decarboxylase activity. Proteins carrying nitrotyrosine at position 157 or 344 had lower activity than wild type. The position 38 comparison lacks the significance marker shown for the other two. The pyruvate assay measured NADH consumption coupled to alcohol dehydrogenase with thiamine diphosphate and magnesium present. The yeast extract readout combines enzymes, whereas the recombinant series tests Pdc1. Neither readout measures acetoin. |
| gfp-library | PMID:14562095; p. 690, Methods, Construction of GFP-tagged yeast strains and Microscopic imaging of GFP-tagged strains. | supports | Huh and colleagues attached GFP at the chromosomal C terminus of each tested ORF in the haploid ATCC 201388 parent. The localization measurements used fluorescence microscopy. |
| pdc1-gfp-calls | SGD:S000004034; ORF YLR044C page, gene heading and SGD link, localization icons o1392I0, o1392I1, o1392I2, o1392F0, o1392F1, o1392F2. | supports | The PDC1 page for YLR044C lists the same labels in both sets of icons, including ambiguous, cytoplasm, nucleus. Both sets point to the same clips. |
| pdc5-gfp-calls | SGD:S000004124; ORF YLR134W page, gene heading and SGD link, localization icons o1393I0, o1393I1, o1393F0, o1393F1. | supports | The PDC5 page for YLR134W lists the same labels in both sets of icons, including cytoplasm, nucleus. Both sets point to the same clips. |
| pdc6-gfp-calls | SGD:S000003319; ORF YGR087C page, gene heading and SGD link, localization icons o1391I0, o1391F0. | supports | The PDC6 page for YGR087C lists the same labels in both sets of icons, including cytoplasm. Both sets point to the same clips. |
| proteome-design | DOI:10.1093/nar/gkt933; Advance Access PDF p. 1, abstract and Introduction, right column. | supports | The atlas reports microscopy of yeast proteins with C-terminal GFP under their own promoters. The authors classified locations separately from intensity-based abundance. The study includes three environmental and two genetic perturbations. |
| pdc1-atlas-contrast | PMID:24150937; LoQAtE Proteome Summary, Sheet1, row 207, A–B and F, K, P, U, V and AA. Headers in row 1. / LoQAtE Proteome Summary, Sheet1, row 207, A–B and F, L–P. Headers in row 1. | supports | YLR044C, PDC1, is classified as cytosol in the control, DTT, starvation, Pup2-DAmP and MA3 columns. The peroxide column has a different localization call. The PDC1 localization call changes from cytosol in control to nucleus in the peroxide column. The peroxide median, standard deviation and fold change are NA. The row cannot quantify a change in protein abundance under peroxide. |
| pdc6-atlas-contrast | PMID:24150937; LoQAtE Proteome Summary, Sheet1, row 1041, A–B and F, K, P, U, V and AA. Headers in row 1. / LoQAtE Proteome Summary, Sheet1, row 1041, A–B and D, F and Q–U. Headers in row 1. | supports | YGR087C, PDC6, is classified as nucleus in all six localization columns, including the control. This differs from the cytoplasm label in the earlier GFP database. For PDC6, the median fluorescence in nitrogen starvation was 770.22 compared with 28.24 in control. The reported 27.27-fold ratio agrees with those medians. Both localization columns say nucleus. |
| pdc2-atlas-signal | PMID:24150937; LoQAtE Proteome Summary, Sheet1, row 2222, A–B and F, K, P, U, V and AA. Headers in row 1. | supports | YDR081C, PDC2, is classified as nucleus in control, DTT, peroxide, starvation and MA3. Pup2-DAmP has a vacuole call. This comparison leaves the localization of untagged Pdc2 under each condition unresolved. |
| pdc2-nuclear-annotation | UniProtKB:P32896; UniProtKB P32896 version 193, results[0], genes[0], organism, sequence and uniProtKBCrossReferences[19, 22]. / #/results/0/uniProtKBCrossReferences/34 | supports | The 925-residue S288C reference Pdc2 is encoded at YDR081C, GeneID 851654, SGD S000002488. Pdc2 regulates transcription and is separate from the three pyruvate decarboxylase isozymes. The reviewed Pdc2 entry links to GO:0005634 with IBA evidence from GO Central. This annotation uses ancestral inference. |
| reported-nuclear-enrichment | PMID:16850348; Europe PMC MED JSON, #/resultList/result/0/abstractText, Pdc1 and Pdc5 enrichment and metabolic coordination. | supports | The authors report enrichment of Pdc1 and Pdc5 in the nucleus. They discuss autoregulation and regulation by glucose and Pdc2. The abstract does not identify an assay of nuclear decarboxylation or acetoin synthesis. |
| soluble-decarboxylation | PMID:2665820; pp. 79–82, Cell fractionation, Enzyme assays, Results and Table I, S. cerevisiae rows and footnotes a–d. / pp. 79 and 81, description of P1 and correction of pyruvate dehydrogenase measurements. | supports | For S. cerevisiae CBS 8066, pyruvate decarboxylase total activity was 16.28 µmol/min before separation and 15.84 in soluble fraction S. Fractions P1 and P2 gave 0.38 and 0.005. The assay used pyruvate and coupled NADH oxidation. The preparation was not resolved by isozyme. The authors describe contamination of the mitochondrial fraction with cytosolic decarboxylase and correct a separate dehydrogenase assay for the contribution. The small particulate signal cannot assign mitochondrial decarboxylation by a particular Pdc protein. |
| thi3-allele-series | PMID:25494835; pp. 4–5 and 9, THI3 allele comparison, Yeast strains and Strain construction. / pp. 5–6 and 10, Fig. 5 caption and qPCR methods. | supports | The recipients were from 59A, a haploid descendant of EC1118. The authors compared its own THI3 allele, replacement with the S288C allele in 59A and a separate THI3 deletion in 59A. The authors measured RNA at 70% of fermentation, used three technical replicates for qPCR and normalized to UBC6. The plot shows relative expression on a log2 scale in two temperature series. |
| thi3-pdc1-contrast | PMID:25494835; pp. 5–6, Fig. 5, PDC1 and THI11 panels, both groups of three bars. / p. 8, Discussion of the Pdc2, Thi3 and Thi2 complex. | supports | PDC1 RNA was lowest with the 59A allele, about two log2 units higher with the S288C replacement and highest after THI3 deletion at both temperatures. THI11 showed the opposite order. The authors propose that assembly with Thi3 and Thi2 could reduce the amount of Pdc2 available for PDC1 activation. The transcript comparison did not measure free Pdc2 or promoter occupancy. |
| thi3-pdc5-contrast | PMID:25494835; pp. 5–6 and 8, Fig. 5, lower panel and interpretation of the deletion. | supports | In 59A the THI3 deletion increased PDC5 expression more than the allelic switch did. The authors suggest greater thiamine deficiency as an indirect explanation for the deletion phenotype. |
| vitamin-expression | PMID:16194233; p. 469, Table 1, YLR134W and saturation footnote. See p. 471 for the mutant comparison. / p. 470, Table 2, YGR087C, and p. 471, RT-PCR description. | supports | In X2180-1A the PDC5 RNA signal rose from 2960 to above 150000, a lower bound of 50.7-fold. The low-thiamine signal saturated. Induction persisted in the thi2 and thi3 mutants. In X2180-1A the PDC6 signal rose from 445 to 2170, a ratio of 4.88. The table flags a contribution of Thi2 and Thi3 to full induction. The underlying mutant RT-PCR data are not shown. |
| vitamin-alleles | PMID:16194233; pp. 470–471, Table 2, YGR087C and footnote b, plus text spanning the page break. / pp. 470–471, text accompanying Tables 1 and 2, first paragraph continued below Fig. 1. | supports | Both the THI2 and THI3 columns mark impaired full induction of PDC6 in mutants. The authors attribute this comparison to RT-PCR and give no individual mutant RNA values. The displayed high and low signals compare thiamine conditions, not two genotypes. The authors tested thi2-1 and thi3-1 for PDC6. They predict a Gly29Ala change for thi2-1 and premature termination at codon 236 for thi3-1. They distinguish this analysis from the separate promoter reporters with deletions. |
| thi2-reference | UniProtKB:P38141; #/results/0/genes/0, #/results/0/organism/taxonId, #/results/0/uniProtKBCrossReferences/14, #/results/0/uniProtKBCrossReferences/17, #/results/0/uniProtKBCrossReferences/4 | supports | The reviewed S288C THI2 entry maps YBR240C to GeneID 852542, SGD S000000444 and NP_009799.3. This identifies the reference protein. Alleles and strain backgrounds are specified by the experiments. |
| thi3-reference | UniProtKB:Q07471; #/results/0/genes/0, #/results/0/organism/taxonId, #/results/0/uniProtKBCrossReferences/16, #/results/0/uniProtKBCrossReferences/19, #/results/0/uniProtKBCrossReferences/4 | supports | The reviewed S288C THI3 entry maps YDL080C to GeneID 851479, SGD S000002238 and NP_010203.1. This identifies the reference protein. Alleles and strain backgrounds are specified by the experiments. |
| met4-reference | UniProtKB:P32389; #/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/6, #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/24 | supports | The reviewed S288C record identifies MET4 at YNL103W and links the 672-residue protein to NP_014296.4, GeneID 855620 and SGD S000005047. The reference sequence does not establish the experimental background. |
| cbf1-reference | UniProtKB:P17106; #/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/8, #/uniProtKBCrossReferences/30, #/uniProtKBCrossReferences/33 | supports | The reviewed S288C record identifies CBF1 at YJR060W and links the 351-residue protein to NP_012594.1, GeneID 853523 and SGD S000003821. The reference sequence does not establish the experimental background. |
| met28-reference | UniProtKB:P40573; #/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/4, #/uniProtKBCrossReferences/19, #/uniProtKBCrossReferences/22 | supports | The reviewed S288C record identifies MET28 at YIR017C and links the 187-residue protein to NP_012282.3, GeneID 854834 and SGD S000001456. The reference sequence does not establish the experimental background. |
| met31-reference | UniProtKB:Q03081; #/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/3, #/uniProtKBCrossReferences/16, #/uniProtKBCrossReferences/19 | supports | The reviewed S288C record identifies MET31 at YPL038W and links the 177-residue protein to NP_015287.1, GeneID 856069 and SGD S000005959. The reference sequence does not establish the experimental background. |
| met32-reference | UniProtKB:Q12041; #/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/5, #/uniProtKBCrossReferences/17, #/uniProtKBCrossReferences/20 | supports | The reviewed S288C record identifies MET32 at YDR253C and links the 191-residue protein to NP_010539.1, GeneID 851840 and SGD S000002661. The reference sequence does not establish the experimental background. |
| met4-rna | PMID:20392822; pp. 4999–5001, Strains, Table 1, Fig. 1A and caption. / p. 5001, Fig. 1A, WT and met4Δ columns, 180 min. / pp. 5000–5002, Table 1, CC932-8B and Fig. 2A–B. | supports | The yeast strains derive from W303. The authors compared mutant and wild-type PDC6 RNA during cadmium exposure by quantitative RT-PCR. Panel A shows means of two experiments normalized to 25S ribosomal RNA and expressed on a common relative scale. The PDC6 RNA value after cadmium exposure was 0.2 in met4Δ and 97.9 in wild type on the plotted scale. The signal in the met31Δ met32Δ double mutant was 0.4. PDC6 RNA increased during sulfur limitation in wild type. In a distinct experiment with GAL1-driven MET4 and MET30 disrupted, induction of MET4 in rich medium was followed by increased PDC6 RNA. |
| met4-occupancy | PMID:20392822; pp. 5000–5001, Table 1 and Fig. 1B, Met4 panel, 0 and 180 min. | supports | With Myc antibody in Y461 (Met4 with 18Myc), ChIP enrichment of the PDC6 promoter region (−455 to −306) relative to the IME2 control increased from 0.6 to 16.1 during cadmium exposure. This measures association with chromatin. |
| cbf1-response | PMID:20392822; p. 5001, Fig. 1A, WT and cbf1Δ columns, 180 min. / pp. 5000–5001, Table 1 and Fig. 1B, Cbf1 panel, 0 and 180 min. | supports | The PDC6 RNA value after cadmium exposure was 0.7 in cbf1Δ and 97.9 in wild type on the plotted scale. The signal in the met31Δ met32Δ double mutant was 0.4. With Myc antibody in Y465 (Cbf1 with 9Myc), ChIP enrichment of the PDC6 promoter region (−455 to −306) relative to the IME2 control increased from 0.8 to 19.0 during cadmium exposure. This measures association with chromatin. |
| cbf1-promoter-dissection | PMID:20392822; pp. 5003–5004, Cbf1 association and Fig. 5C, lanes 1–7. / pp. 5004–5005, Fig. 6, PDC6 and MET3 panels and legend. | supports | The recombinant His-tagged Cbf1 segment covering residues 210–351 shifted the wild-type 40-base PDC6 promoter fragment in vitro. The altered fragment showed no comparable shift. With PDC6 at URA3 in a pdc6 deletion strain, removal of the promoter motif reduced the PDC6 RNA response but substantial induction persisted. Removing this site had a smaller effect than loss of Cbf1 in Fig. 1A. |
| met28-response | PMID:20392822; p. 5001, Fig. 1A, WT and met28Δ columns, 180 min. / pp. 5000–5001, Table 1 and Fig. 1B, Met28 panel, 0 and 180 min. | supports | The PDC6 RNA value after cadmium exposure was 29.1 in met28Δ and 97.9 in wild type on the plotted scale. The signal in the met31Δ met32Δ double mutant was 0.4. With antibody to Met28, ChIP enrichment of the PDC6 promoter region (−455 to −306) relative to the IME2 control increased from 2.1 to 6.5 during cadmium exposure. This measures association with chromatin. |
| met31-response | PMID:20392822; p. 5001, Fig. 1A, WT and met31Δ columns, 180 min. / p. 5001, Results below Fig. 1, exception for Met31. / pp. 4999–5000 and 5002–5003, Gel shift assays and Fig. 4A–B. | supports | The PDC6 RNA value after cadmium exposure was 35.7 in met31Δ and 97.9 in wild type on the plotted scale. The signal in the met31Δ met32Δ double mutant was 0.4. The authors omitted Met31 from promoter ChIP. They lacked an antibody and the tagged proteins were functionally impaired in their test. Met31 occupancy in living cells cannot be read from the Met32 panel. Bacterial extracts containing His-tagged Met31 or Met32 shifted a yeast PDC6 promoter probe spanning −535 to −438. The shorter site 1 probe shifted more strongly with Met31 than with Met32. These shifts concern recombinant proteins in extracts. |
| met32-response | PMID:20392822; p. 5001, Fig. 1A, WT and met32Δ columns, 180 min. / pp. 5000–5001, Table 1 and Fig. 1B, Met32 panel, 0 and 180 min. | supports | The PDC6 RNA value after cadmium exposure was 0.5 in met32Δ and 97.9 in wild type on the plotted scale. The signal in the met31Δ met32Δ double mutant was 0.4. With Myc antibody in Y464 (Met32 with 9Myc), ChIP enrichment of the PDC6 promoter region (−455 to −306) relative to the IME2 control increased from 0.8 to 5.6 during cadmium exposure. This measures association with chromatin. |
| proximal-site | PMID:20392822; pp. 5002–5003, Fig. 3A–C, chromosomal PDC6 derivatives, anti-Met32 ChIP. | supports | Loss of the proximal site nearly abolished the RNA response. Loss of the distal site partly reduced it. After cadmium exposure, the reported Met32 occupancy values were 12.2, 1.8 and 4.7 for the reference, proximal deletion and distal deletion respectively. The MET3 control retained enrichment. |
| ethanol-fragments | PMID:8866484; Europe PMC MED JSON, #/resultList/result/0/abstractText, promoter response to loss of genomic PDC1. / Europe PMC MED JSON, #/resultList/result/0/abstractText, comparison of carbon sources and cis-acting element. | supports | Removing genomic PDC1 increased transcription from both PDC1 and PDC5 promoters. The authors connect the response to the PDC1 element involved in ethanol repression. The abstract does not demonstrate direct binding of Pdc1 to DNA. The authors tested yeast PDC1 promoter fragments in a basal CYC1 promoter context. They mapped a sequence mediating the response to ethanol and interpret the PDC1 response as ethanol repression. Binding activities in extracts persisted with either carbon source. |
| truncated-pdc1 | PMID:2185016; pp. 620–621, Fig. 6, lanes 9–12, S1 mapping results and Discussion on autoregulation. / pp. 618–620, Table 1b, Fig. 4, lanes 3–4, and expression analysis. | supports | The PDC1-specific signal was stronger in the disruption strain than in wild type. The retained portion produces a truncated transcript. The authors allow altered RNA stability. The signal does not measure intact Pdc1 protein in the deletion strain. The full-length PDC RNA band in the pdc5 deletion segregant was stronger on glucose than on glycerol plus ethanol. The coding probe recognizes both major transcripts. The segregant retains intact PDC1. Its corresponding extract activities were 1380 and 250 mU/mg. |
| pdc1-deletion-response | PMID:10231381; pp. 195–196, Fig. 4A, lanes 1–4 and caption. Compare p. 198, autoregulation discussion. / pp. 193–195, Table 2 and Fig. 2, low-copy YCp and high-copy pYX panels. | supports | A shorter PDC1 RNA was detectable after partial deletion. The complete coding deletion and the larger deletion removing the promoter lacked that band. All three strains showed higher PDC5 RNA. The authors distinguish increased output from a retained promoter from expression of functional Pdc1. In the partial deletion strain, expression of Pdc1 D291N or S455F reduced PDC5 RNA even from low-copy plasmids. E51A gave clear repression only with strong expression. The high-copy comparison used the TPI1 promoter. The activity data in Table 3 use a different deletion background. |
| pdc1-carbon-reporter | PMID:10338141; p. 246, methods 2.1–2.3 and Fig. 1A, circular symbols. | supports | In the separate wild-type PDC1-lacZ strain, reporter activity increased after the shift from ethanol to glucose both with and without thiamine. The lacZ construct was integrated at URA3. |
| ert1-reference | UniProtKB:P38140; #/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/3, #/uniProtKBCrossReferences/15, #/uniProtKBCrossReferences/18 | supports | The reviewed S288C record identifies ERT1 at YBR239C and links the 529-residue protein to NP_009798.3, GeneID 852541 and SGD S000000443. The reference sequence does not establish the experimental background. |
| ert1-occupancy | PMID:25123508; PMC4196612, Table 1, SC12, Chromatin immunoprecipitation, Table 2, YLR044C, and Fig. 1 legend. / PMC4196612, Results on direct binding, Figs. 6–7, and description of GST removal. | supports | The chromatin experiment used an N-terminal triple-HA Ert1 derivative of BY4741. PDC1 promoter enrichment was 4.8 on glucose and 26 on ethanol in the ChIP-chip table. The study also reports a separate qPCR confirmation with an untagged control. The purified Ert1 DNA-binding domain, residues 1–152 after removal of GST, shifted two nonoverlapping PDC1 promoter probes. Altering the respective binding sites disrupted the shifts. This assay used a fragment apart from the full-length yeast chromatin experiment. |
| ert1-rna | PMID:25123508; PMC4196612, Fig. 4A and Results on target gene expression. / PMC4196612, Table 1, SC105A and SC14, Fig. 4B–C and corresponding Results. | supports | Wild-type BY4741 had about 33-fold lower PDC1 RNA with ethanol than with glucose. The comparison changes both the presence of glucose and the presence of ethanol. With ethanol present, PDC1 RNA increased nearly threefold in the BY4741 ert1 deletion and 2.8-fold in the W303-1A deletion versus the respective controls. The text for panel B also mentions 0.2% glucose. The legend lists ethanol alone. |
| ert1-reporter | PMID:25123508; PMC4196612, Table 1 and reporter construction, Fig. 8 and accompanying Results. | supports | The PDC1-lacZ reporter was integrated at URA3 in YPH499. Selected clones had two copies. Either individual site change that disrupted binding increased expression with ethanol. The single-site reporters gave similar activities to the reference reporter with glucose. |
| sit4-reference | UniProtKB:P20604; #/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/5, #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/24 | supports | The reviewed S288C record identifies SIT4 at YDL047W and links the 311-residue protein to NP_010236.1, GeneID 851513 and SGD S000002205. The reference sequence does not establish the experimental background. |
| sit4-kinetic-comparisons | PMID:23692511; Europe PMC MED JSON, #/resultList/result/0/abstractText, phosphoserine signal and growth phase. / Europe PMC MED JSON, #/resultList/result/0/abstractText, kinetic comparisons in extracts and purified material. | supports | The authors found a phosphoserine signal on affinity-purified Pdc1 and report that the high phosphorylation in logarithmic growth depended on SIT4. Loss of SIT4 reduced total decarboxylase activity without reducing expression. This does not show direct modification by Sit4. Apparent thiamine diphosphate Km in total yeast extracts was 81 µM in wild type and 205 µM in the sit4 deletion. With a separate purified preparation, alkaline phosphatase treatment changed apparent Km from 20 to 84 µM. These assay values do not measure cofactor occupancy. |
| sit4-assay-scope | DOI:10.1111/1567-1364.12052; Attributed reading, #/observations/0. Results on fermentation and Pdc1 activity, opening paragraph, comparison for Fig. 1c. / Attributed reading, #/observations/1. Fig. 3 legend, panels a and b, with the indexed text for the Results on Pdc1 phosphorylation. / Attributed reading, #/observations/2. Methods for pyruvate decarboxylase activity and Fig. 3c legend. | supports | The text reports approximately 35% less total pyruvate decarboxylase activity in exponential-phase lysates after SIT4 deletion. The protein comparison did not show a reduction in Pdc1 abundance. The authors tested the phosphoserine signal on TAP-tagged Pdc1 after treatment of a pdc5 deletion lysate with alkaline phosphatase. They compared phosphate labeling on the immunoprecipitated TAP protein in pdc5 and pdc5 sit4 deletion backgrounds. The activity methods distinguish total protein lysate from a commercial baker’s yeast enzyme preparation. Panel c used purified decarboxylase. The purified activity comparison cannot be identified as the tagged-protein experiment on this basis. |
| model-activity-membership | gomodel:YeastPathways_PWY3O-440; Noctua model YeastPathways_PWY3O-440, facts array, in particular offsets 22 and 29 and referenced individuals. | supports | All 69 facts match the yeast activity graph. The two BFO:0000050 statements for the mixed reaction assigned to Pdc6 and Pdc5 lack evidence individuals. The remaining 67 facts use ECO:0000245 and GO_REF:0000123. The model alone cannot establish substrate specificity or local flux. |
| acetoin-direction-crosswalk | https://ftp.expasy.org/databases/rhea/tsv/rhea-directions.tsv; RHEA_ID_MASTER entries 45484, 54364 and 54368, RHEA_ID_LR column. | supports | The three forward equations are 45485 for pyruvate decarboxylation, 54365 for condensation of two acetaldehydes and 54369 for the reaction with pyruvate and acetaldehyde. Each decarboxylation produces one acetaldehyde. Two decarboxylations are needed to supply the condensation from pyruvate alone. |

## Limits And Additional Notes

- The 2001 original publisher-PDF bytes remained unavailable from the checked direct routes. The source artifact binds a selected and attributed reading of publicly indexed original pages. The independently authenticated PNAS original identifies the construct.
- The crystal sequences contain reported and observed changes relative to the current S288C issuer. Historical WT donor strain, full WT assay sequence, and in-vivo flux remain unmeasured.
- CEN.PK whole-cell fermentation includes metabolic alternatives and does not identify which two carbon donors formed the product. The K1 and flor-recombined 2D alleles retain their experimental scopes.
- The two historical brewer’s yeast preparations do not identify their PDC genes. The measured R enantiomeric excess is preparation-, substrate- and time-specific. Native S288C flux, compartmental activity and single-enantiomer formation remain unresolved.
- The Stivers and Washabaugh PDF could be read as indexed original text. The local artifact contains a curator-authored reading. Its carbon tracer experiment measured radioactivity in pooled HPLC-isolated acetoin with unlabeled pyruvate and the non-substrate effector pyruvamide present. The separate acetaldehyde-only kinetics and the historical molecular-weight fractions do not establish a reference-gene identity.
- The RNA, promoter, pulse-label and total activity comparisons concern different strains and readouts. The PDC6 probe may cross-hybridize. The two Pdc1 variants show cofactor geometry without establishing native occupancy. The WS34/70 preparation is from another species.
- The Neuser digest covers an attributed reading of indexed article text. The tabular layout is imperfect. Only the stated enzyme sources, substrates, product identities and sample types were used. The food measurements neither establish an enzyme assignment nor rule out any of the five reactions.
- The CBS 8066 fractionation measured total decarboxylation. The original GFP labels are database calls. The atlas records nuclear Pdc6 even in the control, whereas the earlier screen assigned cytoplasm. PDC1 lacks a peroxide median and PDC5 is absent from the workbook. The nuclear enrichment report is available here through the author abstract. Protein location cannot locate acetoin production.
- The Met31 shift used a bacterial extract. A functional yeast ChIP result was unavailable for Met31. Promoter site comparisons and the factor deletions are distinct. The Thi2 and Thi3 dependence of PDC6 appears in Table 2 without the underlying mutant RNA data. The 59A comparison does not identify direct binding of Thi3 to PDC1.
- The early ethanol repression study was assessed from the author abstract. In the Ert1 paper the Results for Figure 4B mention low glucose alongside ethanol while the legend lists ethanol. The article also uses BT4741 once where the strain table, figure legend and comparison name BY4741. The reporter and expression experiments used different strains.
- The Sit4 analysis combines the author abstract and an attributed reading of indexed Results and legends from the same study. The TAP assay, extract kinetics and purified preparation are distinct. The site-specific nitrotyrosine comparisons used recombinant tagged proteins. Neither phosphorylation nor nitration measurements establish activity on the acetoin branch.
- The same overall balance can result from two different routes to acetoin. The lag and added-acetaldehyde comparison concern recombinant Pdc1 with pyruvate. Protein location and promoter regulation cannot establish a reaction site or a contribution to cellular flux.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T064742Z-yeast-pdc-regulation-and-acetoin-evidence
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of pyruvate fermentation to acetoin III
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
summary: The yeast graph separates decarboxylation by three Pdc proteins from two
  routes to acetoin. Recombinant Pdc1 supports a reaction with pyruvate and acetaldehyde.
  Five other isozyme assignments remain predictions. The new evidence distinguishes
  control of expression and protein modification from formation of acetoin.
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
  - path: data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml
    sha256: aaa8f59279f53b57414c91df7fec60b5609d9f96a21bb88e6ca05352b7bca339
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-cohort-1220-application.json
    sha256: 8dd572bc34606a744d042302d941f459822e375b3062a409fd2669ac90398245
    role: context
  - path: reviews/structured/20261219T005553Z-yeast-pdc-isozyme-expression-and-cofactors/review.yaml
    sha256: 2ee814432a4bf94cb70a1e7c6053e9d1cff50d551b5f208bca93e4a2a6fbe811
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
- target_id: gomodel:YeastPathways_PWY3O-440
  path: data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml
  label: pyruvate fermentation to acetoin III
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-440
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
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 8875.89s (2:27:55)
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: supports
  snapshot_sha256: aaa8f59279f53b57414c91df7fec60b5609d9f96a21bb88e6ca05352b7bca339
  summary: The record has 114 top-level edges and 59 references. The individual decarboxylase
    assays and reciprocal genetic comparisons support acetaldehyde supply. The lag
    during recombinant Pdc1 turnover links that supply to acetoin formation. The two
    routes have distinct immediate reactants despite identical overall balances when
    all acetaldehyde comes from pyruvate. PDC6 promoter occupancy, deletion and DNA
    binding data give different levels of support for five regulators. The effects
    of THI3 alleles on PDC1 RNA and carbon source on Ert1-dependent repression come
    from separate experiments.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261219T005553Z-yeast-pdc-isozyme-expression-and-cofactors/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: context_only
  snapshot_sha256: 2ee814432a4bf94cb70a1e7c6053e9d1cff50d551b5f208bca93e4a2a6fbe811
  summary: Retain the isozyme finding. The acetaldehyde-only reactions lack gene-specific
    support. Only the Pdc1 comparison connects a defined protein to acetoin during
    pyruvate turnover. The remaining transfers, all nine activity locations, the glucose-specific
    effects and the proposed protein feedback on PDC1 retain explicit uncertainty.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-440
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
  summary: The individual decarboxylase assays and reciprocal genetic comparisons
    support acetaldehyde supply. The lag during recombinant Pdc1 turnover links that
    supply to acetoin formation. The two routes have distinct immediate reactants
    despite identical overall balances when all acetaldehyde comes from pyruvate.
    PDC6 promoter occupancy, deletion and DNA binding data give different levels of
    support for five regulators. The effects of THI3 alleles on PDC1 RNA and carbon
    source on Ert1-dependent repression come from separate experiments.
- evidence_id: wt-carboligation
  kind: primary_source
  reference: PMID:11412091 https://doi.org/10.1021/bi002856m
  locator: Original article pp. 7369–7372 and 7375–7376. Publicly indexed original
    PDF text read; local artifact is an attributed selection with printed-page and
    line locators, textual fragments and experimental observations.
  support: supports
  snapshot_sha256: 63f6bb9a1776eb33f944f7d66050c76dbbfa7a2068a249d28755e6014c939f31
  summary: The yeast WT reference and E477Q were C-terminal His6 proteins expressed
    in E. coli BL21 and purified on Talon. A coupled 2,3-butanediol dehydrogenase/NADH
    assay monitored acetoin. A parallel acetolactate assay additionally used acetolactate
    decarboxylase. WT formed acetoin with pyruvate and added acetaldehyde. At 100
    mM added acetaldehyde the WT acetoin rate increased by about 10%; the authors
    attribute the product to one pyruvate-derived intermediate and one acetaldehyde.
    The assay also generates free acetaldehyde from pyruvate. The wild-type preparation
    is distinct from E477Q, D28A and D28N.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: wt-gene-lineage
  kind: primary_source
  reference: PMID:17182735 https://doi.org/10.1073/pnas.0609973104
  locator: Original NIH PMC full article, Materials and Methods, Bacterial Strains
    and Plasmids, Overexpression and Purification of Proteins, reference 36 and independent
    Crossref bibliography.
  support: supports
  snapshot_sha256: 00923d610f76685f29842e20e9cb57ec96295e130ee2d48a56134c791daada85
  summary: The same laboratory names its His6 enzyme construct pET22b(+)-pdcI and
    attributes both construction and purification to Liu et al. 2001, DOI 10.1021/bi002855u.
    The original carboligation study cites that preparation as reference 12. The PNAS
    paper supplies construct lineage and does not present the acetoin assay.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: variant-provenance
  kind: primary_source
  reference: PMID:19246454 https://doi.org/10.1074/jbc.M806228200
  locator: Original NIH PMC full article, Enzyme Purification, data collection, deposited
    variants and acknowledgments.
  support: context_only
  snapshot_sha256: 06182d62588fcfae1d3c878b066c8b5772e5758b7152e157834af161e89f1586
  summary: The authors identify the Jordan laboratory as the source of the D28A and
    E477Q variants and link the structures to deposits 2VK1 and 2VK8. A crystal does
    not establish turnover of the WT reagent.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: d28a-coordinates
  kind: database
  reference: DOI:10.2210/pdb2vk1/pdb https://doi.org/10.2210/pdb2vk1/pdb
  locator: Original wwPDB coordinates, _entity_poly, _struct_ref, _struct_ref_seq
    and _struct_ref_seq_dif; complete 563-residue comparison.
  support: context_only
  snapshot_sha256: 04b95bc7c726cf5c075fc34a16e575f9e56770b22fb4d2114f044e8be7dcebe8
  summary: The deposited D28A polymer is assigned to P06169 in four chains. Compared
    with S288C P06169 the polymer has D28A, A206V, V208D, T336A and I538V. The whole
    sequence supports the isozyme family while retaining strain-level differences.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: e477q-coordinates
  kind: database
  reference: DOI:10.2210/pdb2vk8/pdb https://doi.org/10.2210/pdb2vk8/pdb
  locator: Original wwPDB coordinates, _entity_poly, _struct_ref, _struct_ref_seq
    and _struct_ref_seq_dif; complete 563-residue comparison.
  support: context_only
  snapshot_sha256: 36e3dbfc317e405d16e356e29af02011a54a0446b5f8429f313bf1e1b7672e8c
  summary: The deposited E477Q polymer is assigned to P06169 in four chains and contains
    A206V, V208D, E477Q and I538V relative to S288C P06169. Both deposited variant
    sequences are substantially closer to P06169 than to P16467/P26263. Neither determines
    the WT assay vial sequence.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pdc1-allelic-fermentation
  kind: primary_source
  reference: hdl:11388/250639 https://hdl.handle.net/11388/250639
  locator: Original Sassari doctoral thesis, chapter 4, Methods pp. 86–90 and results
    pp. 105–110, Fig. 11 and Fig. 12 A-C pixels.
  support: context_only
  snapshot_sha256: e595277c5f39928f0f691b4556a08a47697da00a2b082dd2e62223c38936c4dd
  summary: CEN.PK111-61A lacked PDC1, PDC5 and PDC6. Wine K1 or flor 2D alleles were
    inserted separately at PDC1. The flor allele has a PDC5-derived central region.
    Gas chromatography measured supernatant acetoin during fermentation on modified
    synthetic must. The two genotypes showed transient, overlapping acetoin profiles
    across three independent experiments. Aerobic growth in flor medium produced concentrations
    below quantification. This whole-cell evidence does not distinguish carboligation
    routes or exclude acetolactate-derived acetoin.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: brewing-aldehyde
  kind: primary_source
  reference: PMID:6383467 https://doi.org/10.1021/bi00311a002
  locator: Original printed pp. 3577–3579, GLC controls, Figs. 3/4, Table I; p. 3581
    yeast supplier. Selected attributed reading of the indexed print pages.
  support: supports
  snapshot_sha256: c67254965ee032bedcc3d36b1dee553ce1355136557e3aeea899287c5a66a99e
  summary: An ion-exchange-purified brewer’s yeast PDC preparation produced acetoin
    with acetaldehyde as the sole carbon substrate. The product appeared in the enzyme-containing
    assay and was compared to authentic acetoin. A separate series measured acetoin
    with pyruvate and added acetaldehyde.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: commercial-chiral
  kind: primary_source
  reference: DOI:10.1039/p19930000309 https://doi.org/10.1039/P19930000309
  locator: Original p. 309, Table 1, acetaldehyde-only and mixed-substrate rows; Methods
    and footnotes. Selected attributed reading.
  support: supports
  snapshot_sha256: 4065e5e03b457879a583cf6ce38344552f178d3cd9096f8bcfcd13ad8f841be8
  summary: After 21 hours the commercial yeast preparation gave 44 ± 4% R enantiomeric
    excess from acetaldehyde alone and 46 ± 1% from pyruvate plus acetaldehyde.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: commercial-thesis
  kind: primary_source
  reference: University of Warwick, Stephen Bornemann, deposit 110304. https://wrap.warwick.ac.uk/id/eprint/110304/
  locator: Original institutional PDF, printed p. 95 Table 2.9 and p. 139 preparation
    and analytical methods.
  support: supports
  snapshot_sha256: a11dd662302ea4d5e829b9707883de409306e400107ad98081181f8d28d0b5dd
  summary: The thesis identifies the as-supplied 12 U/mg commercial enzyme, distinct
    from the additionally gel-filtered stock. The triplicate measurements directly
    corroborate the later article’s table.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: brewery-alpha4-tracer
  kind: primary_source
  reference: PMID:8257682
  locator: Stivers and Washabaugh, pp. 13473–13475, Figure 1A–C, methods for the carbon
    tracer; p. 13477, isotope result preceding Table II.
  support: supports
  snapshot_sha256: 93b748a37dff257c3aa4851ac1d9f5cd848aa16de09d7ca1d68b0599244e7dad
  summary: Initial-rate data identify acetoin formation from acetaldehyde by a separated
    brewery α4 fraction. In the separate experiment with labeled acetaldehyde, unlabeled
    pyruvate and pyruvamide, HPLC-isolated acetoin contained radioactivity and the
    competitive isotope discrimination was 1.10 ± 0.02 across four measurements.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: brewery-fraction-identity
  kind: primary_source
  reference: PMID:3512552
  locator: Kuo et al., JBC 261, 3316–3319. Table I and Figures 1–3 on p. 3317; Results
    on p. 3318.
  support: supports
  snapshot_sha256: aa622d698b27d39785977984479107763cb0877dbaf68053f255ba818b66bc5c
  summary: The ion-exchange separation cited by the later authors gave distinct single-
    and double-band fractions with retained elution and gel patterns after rechromatography.
    The activity readout here was pyruvate decarboxylation. The study did not assign
    the underlying S288C gene products.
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
- evidence_id: pdc1-gene
  kind: database
  reference: Entrez:850733
  locator: S288C Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD and organism
    fields.
  snapshot_sha256: 12d42fcc4a9ccad87fd85abe73457704849a8513d58238ec519b1432b26c1416
  support: supports
  summary: PDC1 at YLR044C maps to SGD S000004034. The reviewed P06169 sequence entry
    links the same gene and SGD identifiers. These reference links do not identify
    the source of a brewery fraction.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc6-gene
  kind: database
  reference: Entrez:852978
  locator: S288C Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD and organism
    fields.
  snapshot_sha256: 70bab24af1c56007bf699e4cab8beea65e5c913c0dd31d1e4ecafa3cf2fd90c3
  support: supports
  summary: PDC6 at YGR087C maps to SGD S000003319. The reviewed P26263 sequence entry
    links the same gene and SGD identifiers. These reference links do not identify
    the source of a brewery fraction.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc5-gene
  kind: database
  reference: Entrez:850825
  locator: S288C Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD and organism
    fields.
  snapshot_sha256: 26ba0e9f04828c4d650df2c399f4ea9d9fc41685b1ff3a1339fb39db6f4cfcfb
  support: supports
  summary: PDC5 at YLR134W maps to SGD S000004124. The reviewed P16467 sequence entry
    links the same gene and SGD identifiers. These reference links do not identify
    the source of a brewery fraction.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc2-sequence
  kind: database
  reference: UniProtKB:P32896
  locator: Version 193, results[0], genes[0], organism, sequence and GeneID and SGD
    links.
  snapshot_sha256: 0cd4dcd4a72049fc020f64697999470f53577afa69d7037ea3fed9950f4e866e
  support: supports
  summary: Pdc2 is the 925-residue transcriptional regulator at YDR081C, GeneID 851654
    and SGD S000002488. The three catalytic isozymes have separate identities.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: cofactor-source
  kind: database
  reference: UniProtKB:P06169
  locator: Version 247, comments[10] and [11], cofactor and stoichiometry evidence.
  snapshot_sha256: 6a765792cf66f2a77144dc6b626f1288713e34130b08cc9f37ae44abfe03711e
  support: supports
  summary: Both Pdc1 cofactor annotations point to the preparation described in PMID:10651824.
    The strain behind that citation requires separate verification.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: brewery-template
  kind: primary_source
  reference: PMID:10651824
  locator: pp. 862–863, preparation, model refinement and structure quality.
  snapshot_sha256: 314207e7f508e3a27a00abb5922b9af2489adb786f5063b4cbcc94d0df8bba7f
  support: supports
  summary: The authors lacked the gene sequence of the brewer’s yeast preparation.
    They fitted a PDC1 template to the density. The two modeled chains have two magnesium
    ions and two thiamine diphosphates in total.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: brewery-sample
  kind: database
  reference: DOI:10.2210/pdb1qpb/pdb
  locator: Revision 1.3, _entity_src_nat, _struct_ref, _struct_ref_seq_dif and _pdbx_nonpoly_scheme.
  snapshot_sha256: a6039180bd0a7a3c60ad4b906b59bfa52454d58afc5d818792147368c0d8b101
  support: supports
  summary: The sample is S. pastorianus Weihenstephan 34/70. Both chains map to P06169
    but differ at positions 206, 208, 336 and 538. The alignment cannot establish
    an S288C isozyme assignment.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: cofactor-2vk1
  kind: database
  reference: DOI:10.2210/pdb2vk1/pdb
  locator: Revision 2.2, _entity_src_gen, _entity_poly, _struct_ref_seq, _atom_site
    and _struct_conn for A–D.
  snapshot_sha256: 04b95bc7c726cf5c075fc34a16e575f9e56770b22fb4d2114f044e8be7dcebe8
  support: supports
  summary: D28A also differs from P06169 at A206V, V208D, T336A and I538V. Each chain
    models residues 2–563 with one Mg²⁺ and one TPP. The distances from Mg²⁺ to O1A
    and O3B span 2.057–2.240 Å. These are coordinate observations in recombinant variants.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: cofactor-2vk8
  kind: database
  reference: DOI:10.2210/pdb2vk8/pdb
  locator: Revision 1.4, _entity_src_gen, _entity_poly, _struct_ref_seq, _atom_site
    and _struct_conn for A–D.
  snapshot_sha256: 36e3dbfc317e405d16e356e29af02011a54a0446b5f8429f313bf1e1b7672e8c
  support: supports
  summary: E477Q also differs from P06169 at A206V, V208D and I538V. Each chain models
    residues 2–563 with one Mg²⁺ and one TPP. The distances from Mg²⁺ to O1A and O3B
    span 2.045–2.111 Å. These are coordinate observations in recombinant variants.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc-segregants
  kind: primary_source
  reference: PMID:2185016
  locator: pp. 616–620, Table 1b–d and Figs. 2, 4, 5 and 6.
  snapshot_sha256: e437935c3360bcad4aa7dd012d4726fcfce3c61dc43f0c60e17531d966345428
  support: supports
  summary: The full-length PDC RNA signals in reciprocal deletion strains are stronger
    on glucose. A separate S1 assay identifies PDC5 RNA in the PDC1 deletion. Table
    1b prints 0.5 for the double deletion despite the textual non-detection. The pdc2-122
    comparison measures total activity.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc6-deletions
  kind: primary_source
  reference: PMID:1744053
  locator: pp. 7963–7967, Tables 1–2, Figs. 3–4 and probe discussion.
  snapshot_sha256: e884034460a73d610e3ba50c6a0d6bf08052bba02da5676d5e4ef1a3f91f3922
  support: supports
  summary: The YSH strains retaining only PDC6 among the three PDC genes fell below
    the same activity limits as the triple deletion. Loss of PDC6 alone reduced total
    activity on ethanol. The authors flag possible RNA cross-hybridization. These
    results constrain the interpretation of forced expression in IMZ031.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc1-feedback
  kind: primary_source
  reference: PMID:10231381
  locator: pp. 192–198, Figs. 1, 2, 4, 6 and 7 and Tables 1–5.
  snapshot_sha256: d5e158f18cd70950b365dc4665071ef2ab66b20bad194eb12f100e6add98d785
  support: supports
  summary: The pdc1-8 and pdc1-14 strains produced protein and retained repression
    despite low activity. The full deletion in Table 3 differs from the partial deletion
    in Fig. 2. The wild-type recombinant preparation was assayed for pyruvate decarboxylation
    using coupled detection.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc5-thiamine
  kind: primary_source
  reference: PMID:10338141
  locator: pp. 246–249, Figs. 1–4 and Tables 1 and 2, reporter normalization and mass
    identification of spot 1.
  snapshot_sha256: e89677b6b0d3f47d9cfaf9c0d6842bf9525dda653caacda71c1a737dc214f08e
  support: supports
  summary: Removing thiamine increased wild-type PDC5-lacZ from 1 to 34% of the supplemented
    PDC1-lacZ reference. Wild type without thiamine and the pdc1 deletion under both
    conditions showed a Pdc5 signal. Total specific activity did not increase with
    thiamine omission.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc-rna-array
  kind: primary_source
  reference: PMID:16194233
  locator: pp. 468–471 and 476–477, Tables 1–2, expression results, strains and medium.
  snapshot_sha256: 8fae51f9f0e970bef9cf72d505bcdcd74f0336848085f1f466aadb4c9eca2035
  support: supports
  summary: The PDC5 signal saturated, giving a lower bound of 50.7-fold. The PDC6
    ratio was 4.88. The text and methods differ on low thiamine. The displayed PDC1
    intensities do not reproduce its stated ratio.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc5-promoter
  kind: primary_source
  reference: PMID:22404710
  locator: pp. 141–146, Table 1 and Figs. 1–3, position B, full promoter and probe
    5-1.
  snapshot_sha256: 84c0fe453f4ad0b4033337afbb4f67744fe840c68b982d2856a21f6a67969903
  support: supports
  summary: ChIP detected C-terminally V5-tagged Pdc2 at the PDC5 promoter with similar
    recovery at both thiamine levels. The N-terminally His-tagged 1–581 fragment bound
    a shorter promoter segment in vitro. The integrated reporters showed thiamine
    responsiveness.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc-yfp-assay
  kind: primary_source
  reference: PMID:37285346
  locator: pp. 3–4 and 6–7, methods, Fig. 2A, results and the S1 Fig legend.
  snapshot_sha256: ff88e178d1b18fb26ff2db31423e4bcd63d21298967934bae2fe9d8e04aa0a06
  support: supports
  summary: The paired yeast reporters show that Pdc2 supports both PDC1 and PDC5.
    The PDC5 response to thiamine deprivation persisted after THI2 or THI3 deletion.
    The PDC2 disruption was supported by ADH1-driven PDC1.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc-yfp-inventory
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0286744.s001
  locator: S1 Table, Sheet1 A5:B10, A60:B60 and A65:B66.
  snapshot_sha256: 1c9ff5b155c1951b0c1dfaf304b68d1d546dff3b8b5d70fe1d06d8bd4e3b9a59
  support: supports
  summary: DB397 and DB398 are the PDC1 and PDC5 promoter reporters. The inventory
    distinguishes DC235 and DC311 and identifies the bypass as DB411. It does not
    specify which strain supplied each bar.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc-yfp-feedback
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0286744.s003
  locator: S1 Fig, original EPS, embedded preview of the wild-type and pdc1 deletion
    groups.
  snapshot_sha256: 87bc153a078be415208d5d9c322db82f4f80d31e1c8439173c358b9a528325f2
  support: supports
  summary: The PDC5 reporter signal increased after loss of PDC1 both with and without
    added thiamine. This comparison provides a second type of reporter for the feedback
    response.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc-tagged-kinetics
  kind: primary_source
  reference: PMID:23423327
  locator: pp. 9440–9446, donor and expression host, purification, enzyme assays,
    Figs. 1–4 and Table 2.
  snapshot_sha256: 2a92135b12348d6d19d5202bf2275c1e66b7c3e71ab53662fda76f0c053c9b47
  support: supports
  summary: Separately purified C-terminally His-tagged Pdc1, Pdc5 and Pdc6 from BY4741
    genes expressed in pdc-null yeast gave fitted maximum rates of 35.3, 50.1 and
    15.8 µmol per minute per mg. The separate carboligation experiment used benzaldehyde
    and measured a different product. The printed Hill equation leaves the meaning
    of the affinity parameter uncertain.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc6-locus
  kind: authority
  reference: UniProtKB:P26263
  locator: 'Version 211, genes[0], sequence and uniProtKBCrossReferences[20, 23].
    / #/uniProtKBCrossReferences/41'
  snapshot_sha256: 1fefd05cceb2443f3712bd642fb9b704f3197af28473b5dd6769724cd1886963
  support: supports
  summary: The reviewed 563-residue Pdc6 entry links PDC6 at YGR087C to GeneID 852978
    and SGD S000003319. PDC6 has a cytosol cross-reference to GO:0005829 with evidence
    IBA:GO_Central. The source uses ancestral inference.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: pdc1-locus
  kind: authority
  reference: UniProtKB:P06169
  locator: 'Version 247, genes[0], sequence and uniProtKBCrossReferences[30, 33].
    / #/genes/0/orderedLocusNames/0, #/uniProtKBCrossReferences/9, #/sequence/length'
  snapshot_sha256: 6a765792cf66f2a77144dc6b626f1288713e34130b08cc9f37ae44abfe03711e
  support: supports
  summary: The reviewed 563-residue Pdc1 entry links PDC1 at YLR044C to GeneID 850733
    and SGD S000004034. The reviewed YLR044C entry records a 563-residue product and
    pairs RefSeq protein NP_013145.1 with transcript NM_001181931.1. The ORF on the
    GFP page matches this locus.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: pdc5-locus
  kind: authority
  reference: UniProtKB:P16467
  locator: 'Version 218, genes[0], sequence and uniProtKBCrossReferences[21, 24].
    / #/genes/0/orderedLocusNames/0, #/uniProtKBCrossReferences/6, #/sequence/length'
  snapshot_sha256: a085fb4745c107746a7656f3bbf6bee06e39d581674714dc6fb591510c8304d7
  support: supports
  summary: The reviewed 563-residue Pdc5 entry links PDC5 at YLR134W to GeneID 850825
    and SGD S000004124. The reviewed YLR134W entry records a 563-residue product and
    pairs RefSeq protein NP_013235.1 with transcript NM_001182021.1. The ORF on the
    GFP page matches this locus.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: decarboxylation-balance
  kind: database
  reference: RHEA:45484
  locator: Rhea RDF, 45485/rh:substrates → 45484_L/rh:contains1 → Participant_45484_compound_3719/rh:compound
    → Compound_3719. / Rhea RDF, 45485/rh:substrates → 45484_L/rh:contains1 → Participant_45484_compound_3249/rh:compound
    → Compound_3249. / Rhea RDF, 45485/rh:products → 45484_R/rh:contains1 → Participant_45484_compound_3952/rh:compound
    → Compound_3952. / Rhea RDF, 45485/rh:products → 45484_R/rh:contains1 → Participant_45484_compound_4391/rh:compound
    → Compound_4391.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Rhea 45485 specifies pyruvate (CHEBI:15361) as a substrate with coefficient
    1. Rhea 45485 specifies H(+) (CHEBI:15378) as a substrate with coefficient 1.
    Rhea 45485 specifies acetaldehyde (CHEBI:15343) as a product with coefficient
    1. Rhea 45485 specifies CO2 (CHEBI:16526) as a product with coefficient 1.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: aldehyde-condensation
  kind: database
  reference: RHEA:54364
  locator: Rhea RDF, 54365/rh:equation and 54365/rh:citation. / Rhea RDF, 54365/rh:substrates
    → 54364_L/rh:contains2 → Participant_54364_compound_3952/rh:compound → Compound_3952.
    / Rhea RDF, 54365/rh:products → 54364_R/rh:contains1 → Participant_54364_compound_1221/rh:compound
    → Compound_1221.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The forward equation 2 acetaldehyde => acetoin cites PMID:6383467. The
    citation concerns brewer’s yeast pyruvate decarboxylase. Rhea 54365 specifies
    acetaldehyde (CHEBI:15343) as a substrate with coefficient 2. Rhea 54365 specifies
    acetoin (CHEBI:15688) as a product with coefficient 1.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mixed-reaction
  kind: database
  reference: RHEA:54368
  locator: Rhea RDF, 54369/rh:equation and 54369/rh:citation. / Rhea RDF, 54369/rh:substrates
    → 54368_L/rh:contains1 → Participant_54368_compound_3952/rh:compound → Compound_3952.
    / Rhea RDF, 54369/rh:substrates → 54368_L/rh:contains1 → Participant_54368_compound_3719/rh:compound
    → Compound_3719. / Rhea RDF, 54369/rh:substrates → 54368_L/rh:contains1 → Participant_54368_compound_3249/rh:compound
    → Compound_3249. / Rhea RDF, 54369/rh:products → 54368_R/rh:contains1 → Participant_54368_compound_1221/rh:compound
    → Compound_1221. / Rhea RDF, 54369/rh:products → 54368_R/rh:contains1 → Participant_54368_compound_4391/rh:compound
    → Compound_4391.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The forward equation acetaldehyde + pyruvate + H(+) => acetoin + CO2 cites
    PMID:6383467. The citation concerns brewer’s yeast pyruvate decarboxylase. Rhea
    54369 specifies acetaldehyde (CHEBI:15343) as a substrate with coefficient 1.
    Rhea 54369 specifies pyruvate (CHEBI:15361) as a substrate with coefficient 1.
    Rhea 54369 specifies H(+) (CHEBI:15378) as a substrate with coefficient 1. Rhea
    54369 specifies acetoin (CHEBI:15688) as a product with coefficient 1. Rhea 54369
    specifies CO2 (CHEBI:16526) as a product with coefficient 1.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: pdc1-acetoin-annotations
  kind: authority
  reference: UniProtKB:P06169
  locator: '#/comments/8/reaction/evidences / #/comments/9/reaction/evidences'
  snapshot_sha256: 6a765792cf66f2a77144dc6b626f1288713e34130b08cc9f37ae44abfe03711e
  support: supports
  summary: For condensation of two acetaldehydes, the Pdc1 entry cites PMID:11141278
    as experimental evidence (ECO:0000269) and PMID:6383467 as curator inference (ECO:0000305).
    The same pair occurs on the other acetoin reaction and on both other isozymes.
    For the reaction of pyruvate with acetaldehyde, the Pdc1 entry cites PMID:11141278
    as experimental evidence (ECO:0000269) and PMID:6383467 as curator inference (ECO:0000305).
    The same pair occurs on the other acetoin reaction and on both other isozymes.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: pdc5-acetoin-annotations
  kind: authority
  reference: UniProtKB:P16467
  locator: '#/comments/9/reaction/evidences / #/comments/8/reaction/evidences'
  snapshot_sha256: a085fb4745c107746a7656f3bbf6bee06e39d581674714dc6fb591510c8304d7
  support: supports
  summary: For the reaction of pyruvate with acetaldehyde, the Pdc5 entry cites PMID:11141278
    as experimental evidence (ECO:0000269) and PMID:6383467 as curator inference (ECO:0000305).
    The same pair occurs on the other acetoin reaction and on both other isozymes.
    For condensation of two acetaldehydes, the Pdc5 entry cites PMID:11141278 as experimental
    evidence (ECO:0000269) and PMID:6383467 as curator inference (ECO:0000305). The
    same pair occurs on the other acetoin reaction and on both other isozymes.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: pdc6-acetoin-annotations
  kind: authority
  reference: UniProtKB:P26263
  locator: '#/comments/9/reaction/evidences / #/comments/8/reaction/evidences'
  snapshot_sha256: 1fefd05cceb2443f3712bd642fb9b704f3197af28473b5dd6769724cd1886963
  support: supports
  summary: For the reaction of pyruvate with acetaldehyde, the Pdc6 entry cites PMID:11141278
    as experimental evidence (ECO:0000269) and PMID:6383467 as curator inference (ECO:0000305).
    The same pair occurs on the other acetoin reaction and on both other isozymes.
    For condensation of two acetaldehydes, the Pdc6 entry cites PMID:11141278 as experimental
    evidence (ECO:0000269) and PMID:6383467 as curator inference (ECO:0000305). The
    same pair occurs on the other acetoin reaction and on both other isozymes.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: neuser-assay
  kind: primary_source
  reference: PMID:11141278
  locator: p. 6191, preparation of crude extracts. pp. 6192–6193, crude extract comparison
    and Table 3 heading.
  snapshot_sha256: e97f039957e1880f86bf608eab7ef0a11b7230d14ded320a4c00aa5e4f3ef46d
  support: supports
  summary: The S. cerevisiae material came from retail baker’s yeast. The comparison
    used crude extracts, pyruvate and hexanal or (E)-2-hexenal. The reported products
    are eight-carbon acyloins. This experiment does not identify a yeast isozyme that
    makes acetoin.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: neuser-samples
  kind: primary_source
  reference: PMID:11141278
  locator: p. 6193, Natural Occurrence and Table 4, compound 1. Compare the substrates
    and products in Table 3.
  snapshot_sha256: e97f039957e1880f86bf608eab7ef0a11b7230d14ded320a4c00aa5e4f3ef46d
  support: supports
  summary: Table 4 identifies 3-hydroxy-2-butanone (acetoin) in sherry and soy sauce.
    The food samples do not identify the producing enzyme or distinguish the two substrate
    combinations.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: chen-alone
  kind: primary_source
  reference: PMID:6383467
  locator: Printed pp. 3577–3579, Fig. 4 and Table I. Reading, reaction and preparation.
  snapshot_sha256: c67254965ee032bedcc3d36b1dee553ce1355136557e3aeea899287c5a66a99e
  support: supports
  summary: With acetaldehyde as the carbon substrate, the chromatogram was compared
    with an authentic acetoin standard. The pH 6 column reports 1.28 mM acetoin at
    60 minutes and 1.54 mM at 120 minutes. The brewing preparation was not resolved
    by gene.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: chen-mixed
  kind: primary_source
  reference: PMID:6383467
  locator: Chen and Jordan, pp. 3577 and 3579. Purification of Brewers’ Yeast Pyruvate
    Decarboxylase and Kinetics of Acetoin Formation by Different Pathways.
  snapshot_sha256: c67254965ee032bedcc3d36b1dee553ce1355136557e3aeea899287c5a66a99e
  support: supports
  summary: The authors measured initial acetoin formation by GLC with pyruvate and
    three concentrations of added acetaldehyde. The brewer’s yeast PDC preparation
    was purified by ion exchange and provided a predominant 58–60 kDa band. Its constituent
    gene products were unassigned.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: brewery-fraction
  kind: primary_source
  reference: PMID:8257682
  locator: Printed pp. 13473–13475, Experimental Procedures and Fig. 1. Reading, preparation.
    / Printed pp. 13473–13475, preparation, initial-rate experiments and Figure 1A–C;
    Results comparing the chromatographic and colorimetric readouts.
  snapshot_sha256: 93b748a37dff257c3aa4851ac1d9f5cd848aa16de09d7ca1d68b0599244e7dad
  support: supports
  summary: The authors identify the starting mixture as S. carlsbergensis. The separated
    α₄ fraction is a biochemical preparation. This analysis does not assign the fraction
    to the reference PDC1, PDC5 or PDC6 gene. Stivers and Washabaugh compared acetoin
    formation from acetaldehyde by a brewery PDC mixture and its chromatographically
    separated α4 fraction. Figure 1 reports separate curves for the two preparations
    with and without the effector pyruvamide.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: brewery-mixed-isotope
  kind: primary_source
  reference: PMID:8257682
  locator: Printed p. 13475, determination of the carbon isotope effect; p. 13477,
    Results before Table II.
  snapshot_sha256: 93b748a37dff257c3aa4851ac1d9f5cd848aa16de09d7ca1d68b0599244e7dad
  support: supports
  summary: The α4 fraction received [1,2-¹⁴C]acetaldehyde, unlabeled pyruvate and
    pyruvamide. After free acetaldehyde was removed, acetoin was isolated by reversed-phase
    HPLC. Product radioactivity and acetoin concentration gave a competitive isotope
    discrimination of 1.10 ± 0.02 (n = 4).
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: wt-lag
  kind: primary_source
  reference: PMID:11412091
  locator: Printed pp. 7370–7372 and 7375–7376, wild-type assay and interpretation
    of the lag. Reading, observations 2–3.
  snapshot_sha256: 63f6bb9a1776eb33f944f7d66050c76dbbfa7a2068a249d28755e6014c939f31
  support: supports
  summary: With pyruvate, the recombinant wild type formed acetoin after a lag. Added
    acetaldehyde eliminated the lag. The authors attribute this to the time needed
    to generate free acetaldehyde. They tested pyruvate turnover in both conditions.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: recombinant-history
  kind: primary_source
  reference: PMID:17182735
  locator: Materials and Methods, Bacterial Strains and Plasmids; Overexpression and
    Purification of Proteins; reference 36, DOI 10.1021/bi002855u.
  snapshot_sha256: 00923d610f76685f29842e20e9cb57ec96295e130ee2d48a56134c791daada85
  support: supports
  summary: The same laboratory identifies pET22b(+)-pdcI as the source of the C-terminal
    His6-tagged yeast PDC. It attributes cloning and purification to Liu et al. 2001
    (reference 36), the preparation paper cited by Sergienko and Jordan for WT and
    E477Q.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: allele-pools
  kind: primary_source
  reference: hdl:11388/250639
  locator: Coi doctoral thesis, chapter 4, pp. 86–90 and 105–110; strain table, allelic
    replacement, analytical methods, Figs. 9–12. Figure 12 legends and panels A–C.
  snapshot_sha256: e595277c5f39928f0f691b4556a08a47697da00a2b082dd2e62223c38936c4dd
  support: supports
  summary: K1 wine and 2D flor PDC1 alleles were separately placed at the PDC1 locus
    of the CEN.PK111-61A pdc1Δ pdc5Δ pdc6Δ recipient. Figure 12A shows transient acetoin
    in both fermentations by supernatant GC. The two strains did not differ significantly.
    The aerobic cultures gave levels too low to quantify.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: individual-extracts
  kind: primary_source
  reference: PMID:22904058
  locator: p. 7542, 2-Oxo-acid decarboxylase assays, first paragraph and Results on
    single-gene expression. / pp. 7542–7543, Table 4, pyruvate rows for IMZ002 and
    IMZ025, footnote a.
  snapshot_sha256: 5f7829f14a79f652d43ec10a4fd6ad1f8cf5c5a1367232276bc31c80de8c2247
  support: supports
  summary: For pyruvate, the authors followed NADH loss in extracts containing an
    individual untagged yeast protein. The assay included alcohol dehydrogenase, MgCl₂
    and thiamine pyrophosphate. It measured activity with both cofactors supplied,
    without a separate binding or omission test. The ARO10-only and THI3-only extracts
    gave pyruvate activity below the stated detection limit of 0.02 µmol per mg protein
    per minute. These are comparators for the individual PDC extracts.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: individual-pyruvate-kinetics
  kind: primary_source
  reference: PMID:22904058
  locator: p. 7543, Table 4, pyruvate, IMZ030 and footnote a. / p. 7543, Table 4,
    pyruvate, IMZ024 and footnote a. / p. 7543, Table 4, pyruvate, IMZ031 and footnote
    a.
  snapshot_sha256: 5f7829f14a79f652d43ec10a4fd6ad1f8cf5c5a1367232276bc31c80de8c2247
  support: supports
  summary: The Pdc1 extract gave a reported maximum rate of 1.5 ± 0.1 µmol per mg
    total protein per minute and a pyruvate Km of 2.8 ± 0.1 mM. The Hill coefficient
    was 1.9. The authors fitted the rate and Km separately from the Hill coefficient.
    The comparison used duplicate cultures. The Pdc5 extract gave a reported maximum
    rate of 1.3 ± 0.1 µmol per mg total protein per minute and a pyruvate Km of 5.1
    ± 0.1 mM. The Hill coefficient was 2.3. The authors fitted the rate and Km separately
    from the Hill coefficient. The comparison used duplicate cultures. The Pdc6 extract
    gave a reported maximum rate of 1.5 ± 0.1 µmol per mg total protein per minute
    and a pyruvate Km of 2.9 ± 0.1 mM. The Hill coefficient was 2.2. The authors fitted
    the rate and Km separately from the Hill coefficient. The comparison used duplicate
    cultures.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: purified-rate-comparison
  kind: primary_source
  reference: PMID:23423327
  locator: pp. 9442–9443, pyruvate decarboxylase assay, kinetic methods and complementation
    results. / pp. 9442, 9444 and 9446, assay descriptions and Figs. 3–4.
  snapshot_sha256: 2a92135b12348d6d19d5202bf2275c1e66b7c3e71ab53662fda76f0c053c9b47
  support: supports
  summary: Each yeast isozyme restored growth on glucose in the pdc-null host. Purified
    preparations were tested across pyruvate concentrations with added thiamine diphosphate
    and MgCl₂. The assay measured NADH loss through alcohol dehydrogenase at 340 nm.
    The printed Hill equation leaves K₀.₅ unexponentiated, so the graph reports the
    fitted rate and Hill coefficient without inferring affinity. Extract decarboxylation
    activity ranked Pdc5 above Pdc1 above Pdc6. The separate carboligation assay used
    benzaldehyde and measured a different product. It cannot establish acetoin formation.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: pdc1-reporter-and-tags
  kind: primary_source
  reference: PMID:35304512
  locator: pp. 7–9, Tables 2–3 and methods for the recombinant protein. / pp. 3–4,
    Table 1, Results and Fig. 2, and p. 7, Table 2.
  snapshot_sha256: fe0150ee822fa80b7b523db41f73b35e23b1f1e6552eeaf6400759a9ed24d545
  support: supports
  summary: The source of the cloned yeast PDC1 coding sequence was X2180-1A. The bacterial
    expression construct is described with N-terminal Strep and C-terminal His tags.
    The distinct chromosomal yeast reporter carried a C-terminal myc7His tag. The
    X2180-1A-derived chromosomal reporter showed an increased anti-nitrotyrosine signal
    after acidified nitrite exposure. The separate peptide analysis inferred nitration
    from aminotyrosine. The authors could not quantify individual site occupancy.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: nitration-turnover
  kind: primary_source
  reference: PMID:35304512
  locator: pp. 3–4, Fig. 3C–D and accompanying Results. / p. 8, PDC and ADH activity.
    Compare Fig. 1C on p. 3 with Fig. 3D on p. 4.
  snapshot_sha256: fe0150ee822fa80b7b523db41f73b35e23b1f1e6552eeaf6400759a9ed24d545
  support: supports
  summary: The purified recombinant wild type had pyruvate decarboxylase activity.
    Proteins carrying nitrotyrosine at position 157 or 344 had lower activity than
    wild type. The position 38 comparison lacks the significance marker shown for
    the other two. The pyruvate assay measured NADH consumption coupled to alcohol
    dehydrogenase with thiamine diphosphate and magnesium present. The yeast extract
    readout combines enzymes, whereas the recombinant series tests Pdc1. Neither readout
    measures acetoin.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: gfp-library
  kind: primary_source
  reference: PMID:14562095
  locator: p. 690, Methods, Construction of GFP-tagged yeast strains and Microscopic
    imaging of GFP-tagged strains.
  snapshot_sha256: 664a4205db1726d46b115fa5a856b3683da811f2a0112ba26d4bada34d40f65c
  support: supports
  summary: Huh and colleagues attached GFP at the chromosomal C terminus of each tested
    ORF in the haploid ATCC 201388 parent. The localization measurements used fluorescence
    microscopy.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: pdc1-gfp-calls
  kind: database
  reference: SGD:S000004034
  locator: ORF YLR044C page, gene heading and SGD link, localization icons o1392I0,
    o1392I1, o1392I2, o1392F0, o1392F1, o1392F2.
  snapshot_sha256: d78fc0e36ca20b2a003553fb5bfddc0e630122f91176a91d40852b364363e5f9
  support: supports
  summary: The PDC1 page for YLR044C lists the same labels in both sets of icons,
    including ambiguous, cytoplasm, nucleus. Both sets point to the same clips.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: pdc5-gfp-calls
  kind: database
  reference: SGD:S000004124
  locator: ORF YLR134W page, gene heading and SGD link, localization icons o1393I0,
    o1393I1, o1393F0, o1393F1.
  snapshot_sha256: 8aecaf422345939b43102db23edbbdb4047b2104697f8d7d6334d02485d4f84f
  support: supports
  summary: The PDC5 page for YLR134W lists the same labels in both sets of icons,
    including cytoplasm, nucleus. Both sets point to the same clips.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: pdc6-gfp-calls
  kind: database
  reference: SGD:S000003319
  locator: ORF YGR087C page, gene heading and SGD link, localization icons o1391I0,
    o1391F0.
  snapshot_sha256: 8c9f62b8552aee0f4b39085d072ef254bbe3c3b9f489ab0e3fd35796420dc6c1
  support: supports
  summary: The PDC6 page for YGR087C lists the same labels in both sets of icons,
    including cytoplasm. Both sets point to the same clips.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: proteome-design
  kind: primary_source
  reference: DOI:10.1093/nar/gkt933
  locator: Advance Access PDF p. 1, abstract and Introduction, right column.
  snapshot_sha256: cd7208baef193038737d86f83a5c589d8fdda3ca52aceeccb7fb0471a4eb86ca
  support: supports
  summary: The atlas reports microscopy of yeast proteins with C-terminal GFP under
    their own promoters. The authors classified locations separately from intensity-based
    abundance. The study includes three environmental and two genetic perturbations.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: pdc1-atlas-contrast
  kind: database
  reference: PMID:24150937
  locator: LoQAtE Proteome Summary, Sheet1, row 207, A–B and F, K, P, U, V and AA.
    Headers in row 1. / LoQAtE Proteome Summary, Sheet1, row 207, A–B and F, L–P.
    Headers in row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: YLR044C, PDC1, is classified as cytosol in the control, DTT, starvation,
    Pup2-DAmP and MA3 columns. The peroxide column has a different localization call.
    The PDC1 localization call changes from cytosol in control to nucleus in the peroxide
    column. The peroxide median, standard deviation and fold change are NA. The row
    cannot quantify a change in protein abundance under peroxide.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: pdc6-atlas-contrast
  kind: database
  reference: PMID:24150937
  locator: LoQAtE Proteome Summary, Sheet1, row 1041, A–B and F, K, P, U, V and AA.
    Headers in row 1. / LoQAtE Proteome Summary, Sheet1, row 1041, A–B and D, F and
    Q–U. Headers in row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: YGR087C, PDC6, is classified as nucleus in all six localization columns,
    including the control. This differs from the cytoplasm label in the earlier GFP
    database. For PDC6, the median fluorescence in nitrogen starvation was 770.22
    compared with 28.24 in control. The reported 27.27-fold ratio agrees with those
    medians. Both localization columns say nucleus.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: pdc2-atlas-signal
  kind: database
  reference: PMID:24150937
  locator: LoQAtE Proteome Summary, Sheet1, row 2222, A–B and F, K, P, U, V and AA.
    Headers in row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: YDR081C, PDC2, is classified as nucleus in control, DTT, peroxide, starvation
    and MA3. Pup2-DAmP has a vacuole call. This comparison leaves the localization
    of untagged Pdc2 under each condition unresolved.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: pdc2-nuclear-annotation
  kind: authority
  reference: UniProtKB:P32896
  locator: 'UniProtKB P32896 version 193, results[0], genes[0], organism, sequence
    and uniProtKBCrossReferences[19, 22]. / #/results/0/uniProtKBCrossReferences/34'
  snapshot_sha256: 0cd4dcd4a72049fc020f64697999470f53577afa69d7037ea3fed9950f4e866e
  support: supports
  summary: The 925-residue S288C reference Pdc2 is encoded at YDR081C, GeneID 851654,
    SGD S000002488. Pdc2 regulates transcription and is separate from the three pyruvate
    decarboxylase isozymes. The reviewed Pdc2 entry links to GO:0005634 with IBA evidence
    from GO Central. This annotation uses ancestral inference.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: reported-nuclear-enrichment
  kind: primary_source
  reference: PMID:16850348
  locator: 'Europe PMC MED JSON, #/resultList/result/0/abstractText, Pdc1 and Pdc5
    enrichment and metabolic coordination.'
  snapshot_sha256: d4b69751eea20cfd1bf6c0396452044aaac4a3f056fc1635f4bc67e92fa6759c
  support: supports
  summary: The authors report enrichment of Pdc1 and Pdc5 in the nucleus. They discuss
    autoregulation and regulation by glucose and Pdc2. The abstract does not identify
    an assay of nuclear decarboxylation or acetoin synthesis.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: soluble-decarboxylation
  kind: primary_source
  reference: PMID:2665820
  locator: pp. 79–82, Cell fractionation, Enzyme assays, Results and Table I, S. cerevisiae
    rows and footnotes a–d. / pp. 79 and 81, description of P1 and correction of pyruvate
    dehydrogenase measurements.
  snapshot_sha256: d4351ee35d1d776233b6ddea27a65639f09091369114946fd171578262f3df1b
  support: supports
  summary: For S. cerevisiae CBS 8066, pyruvate decarboxylase total activity was 16.28
    µmol/min before separation and 15.84 in soluble fraction S. Fractions P1 and P2
    gave 0.38 and 0.005. The assay used pyruvate and coupled NADH oxidation. The preparation
    was not resolved by isozyme. The authors describe contamination of the mitochondrial
    fraction with cytosolic decarboxylase and correct a separate dehydrogenase assay
    for the contribution. The small particulate signal cannot assign mitochondrial
    decarboxylation by a particular Pdc protein.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thi3-allele-series
  kind: primary_source
  reference: PMID:25494835
  locator: pp. 4–5 and 9, THI3 allele comparison, Yeast strains and Strain construction.
    / pp. 5–6 and 10, Fig. 5 caption and qPCR methods.
  snapshot_sha256: 0677e5128f742cf9d8c2dc0c2a00427121e0e489b073f8d76485b53d505835af
  support: supports
  summary: The recipients were from 59A, a haploid descendant of EC1118. The authors
    compared its own THI3 allele, replacement with the S288C allele in 59A and a separate
    THI3 deletion in 59A. The authors measured RNA at 70% of fermentation, used three
    technical replicates for qPCR and normalized to UBC6. The plot shows relative
    expression on a log2 scale in two temperature series.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thi3-pdc1-contrast
  kind: primary_source
  reference: PMID:25494835
  locator: pp. 5–6, Fig. 5, PDC1 and THI11 panels, both groups of three bars. / p.
    8, Discussion of the Pdc2, Thi3 and Thi2 complex.
  snapshot_sha256: 0677e5128f742cf9d8c2dc0c2a00427121e0e489b073f8d76485b53d505835af
  support: supports
  summary: PDC1 RNA was lowest with the 59A allele, about two log2 units higher with
    the S288C replacement and highest after THI3 deletion at both temperatures. THI11
    showed the opposite order. The authors propose that assembly with Thi3 and Thi2
    could reduce the amount of Pdc2 available for PDC1 activation. The transcript
    comparison did not measure free Pdc2 or promoter occupancy.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thi3-pdc5-contrast
  kind: primary_source
  reference: PMID:25494835
  locator: pp. 5–6 and 8, Fig. 5, lower panel and interpretation of the deletion.
  snapshot_sha256: 0677e5128f742cf9d8c2dc0c2a00427121e0e489b073f8d76485b53d505835af
  support: supports
  summary: In 59A the THI3 deletion increased PDC5 expression more than the allelic
    switch did. The authors suggest greater thiamine deficiency as an indirect explanation
    for the deletion phenotype.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: vitamin-expression
  kind: primary_source
  reference: PMID:16194233
  locator: p. 469, Table 1, YLR134W and saturation footnote. See p. 471 for the mutant
    comparison. / p. 470, Table 2, YGR087C, and p. 471, RT-PCR description.
  snapshot_sha256: 8fae51f9f0e970bef9cf72d505bcdcd74f0336848085f1f466aadb4c9eca2035
  support: supports
  summary: In X2180-1A the PDC5 RNA signal rose from 2960 to above 150000, a lower
    bound of 50.7-fold. The low-thiamine signal saturated. Induction persisted in
    the thi2 and thi3 mutants. In X2180-1A the PDC6 signal rose from 445 to 2170,
    a ratio of 4.88. The table flags a contribution of Thi2 and Thi3 to full induction.
    The underlying mutant RT-PCR data are not shown.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: vitamin-alleles
  kind: primary_source
  reference: PMID:16194233
  locator: pp. 470–471, Table 2, YGR087C and footnote b, plus text spanning the page
    break. / pp. 470–471, text accompanying Tables 1 and 2, first paragraph continued
    below Fig. 1.
  snapshot_sha256: 8fae51f9f0e970bef9cf72d505bcdcd74f0336848085f1f466aadb4c9eca2035
  support: supports
  summary: Both the THI2 and THI3 columns mark impaired full induction of PDC6 in
    mutants. The authors attribute this comparison to RT-PCR and give no individual
    mutant RNA values. The displayed high and low signals compare thiamine conditions,
    not two genotypes. The authors tested thi2-1 and thi3-1 for PDC6. They predict
    a Gly29Ala change for thi2-1 and premature termination at codon 236 for thi3-1.
    They distinguish this analysis from the separate promoter reporters with deletions.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thi2-reference
  kind: authority
  reference: UniProtKB:P38141
  locator: '#/results/0/genes/0, #/results/0/organism/taxonId, #/results/0/uniProtKBCrossReferences/14,
    #/results/0/uniProtKBCrossReferences/17, #/results/0/uniProtKBCrossReferences/4'
  snapshot_sha256: 4795d42da3221bcbec107912f83c5bd864fa7a28bb54b662485dc316579528d9
  support: supports
  summary: The reviewed S288C THI2 entry maps YBR240C to GeneID 852542, SGD S000000444
    and NP_009799.3. This identifies the reference protein. Alleles and strain backgrounds
    are specified by the experiments.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thi3-reference
  kind: authority
  reference: UniProtKB:Q07471
  locator: '#/results/0/genes/0, #/results/0/organism/taxonId, #/results/0/uniProtKBCrossReferences/16,
    #/results/0/uniProtKBCrossReferences/19, #/results/0/uniProtKBCrossReferences/4'
  snapshot_sha256: 2f6b0763cfdd3497862c82ba11049beaca2ebec9d4e4261389a27e2cdb07a3c2
  support: supports
  summary: The reviewed S288C THI3 entry maps YDL080C to GeneID 851479, SGD S000002238
    and NP_010203.1. This identifies the reference protein. Alleles and strain backgrounds
    are specified by the experiments.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: met4-reference
  kind: authority
  reference: UniProtKB:P32389
  locator: '#/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/6, #/uniProtKBCrossReferences/21,
    #/uniProtKBCrossReferences/24'
  snapshot_sha256: 7138c0a6d2d1a688a232e3fc4d5c1fb18aa7c3ed064447fe2d42ead5873e7f06
  support: supports
  summary: The reviewed S288C record identifies MET4 at YNL103W and links the 672-residue
    protein to NP_014296.4, GeneID 855620 and SGD S000005047. The reference sequence
    does not establish the experimental background.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: cbf1-reference
  kind: authority
  reference: UniProtKB:P17106
  locator: '#/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/8, #/uniProtKBCrossReferences/30,
    #/uniProtKBCrossReferences/33'
  snapshot_sha256: 9e754ccce6ebbcb01ab2b597d99f24fc6660ba4ed67de8f9f78d038db6dbd77a
  support: supports
  summary: The reviewed S288C record identifies CBF1 at YJR060W and links the 351-residue
    protein to NP_012594.1, GeneID 853523 and SGD S000003821. The reference sequence
    does not establish the experimental background.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: met28-reference
  kind: authority
  reference: UniProtKB:P40573
  locator: '#/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/4, #/uniProtKBCrossReferences/19,
    #/uniProtKBCrossReferences/22'
  snapshot_sha256: c43f42dab665438aa992cd6daff4ccdc1cc4909058d98b3284b58dc2783f9c46
  support: supports
  summary: The reviewed S288C record identifies MET28 at YIR017C and links the 187-residue
    protein to NP_012282.3, GeneID 854834 and SGD S000001456. The reference sequence
    does not establish the experimental background.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: met31-reference
  kind: authority
  reference: UniProtKB:Q03081
  locator: '#/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/3, #/uniProtKBCrossReferences/16,
    #/uniProtKBCrossReferences/19'
  snapshot_sha256: 7c092f4471f4e138a4e081c40b85a81dfae77be5d552495035dbc8b3d493216b
  support: supports
  summary: The reviewed S288C record identifies MET31 at YPL038W and links the 177-residue
    protein to NP_015287.1, GeneID 856069 and SGD S000005959. The reference sequence
    does not establish the experimental background.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: met32-reference
  kind: authority
  reference: UniProtKB:Q12041
  locator: '#/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/5, #/uniProtKBCrossReferences/17,
    #/uniProtKBCrossReferences/20'
  snapshot_sha256: 596c3f10961225fce6d3ddb1dccc45cb327a09c15ad1b9acf03d7bf042cda773
  support: supports
  summary: The reviewed S288C record identifies MET32 at YDR253C and links the 191-residue
    protein to NP_010539.1, GeneID 851840 and SGD S000002661. The reference sequence
    does not establish the experimental background.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: met4-rna
  kind: primary_source
  reference: PMID:20392822
  locator: pp. 4999–5001, Strains, Table 1, Fig. 1A and caption. / p. 5001, Fig. 1A,
    WT and met4Δ columns, 180 min. / pp. 5000–5002, Table 1, CC932-8B and Fig. 2A–B.
  snapshot_sha256: fce221e4588099ddb2168bf5b2773d1f76fbe6685a5603dbc41a629668bce9ae
  support: supports
  summary: The yeast strains derive from W303. The authors compared mutant and wild-type
    PDC6 RNA during cadmium exposure by quantitative RT-PCR. Panel A shows means of
    two experiments normalized to 25S ribosomal RNA and expressed on a common relative
    scale. The PDC6 RNA value after cadmium exposure was 0.2 in met4Δ and 97.9 in
    wild type on the plotted scale. The signal in the met31Δ met32Δ double mutant
    was 0.4. PDC6 RNA increased during sulfur limitation in wild type. In a distinct
    experiment with GAL1-driven MET4 and MET30 disrupted, induction of MET4 in rich
    medium was followed by increased PDC6 RNA.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: met4-occupancy
  kind: primary_source
  reference: PMID:20392822
  locator: pp. 5000–5001, Table 1 and Fig. 1B, Met4 panel, 0 and 180 min.
  snapshot_sha256: fce221e4588099ddb2168bf5b2773d1f76fbe6685a5603dbc41a629668bce9ae
  support: supports
  summary: With Myc antibody in Y461 (Met4 with 18Myc), ChIP enrichment of the PDC6
    promoter region (−455 to −306) relative to the IME2 control increased from 0.6
    to 16.1 during cadmium exposure. This measures association with chromatin.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: cbf1-response
  kind: primary_source
  reference: PMID:20392822
  locator: p. 5001, Fig. 1A, WT and cbf1Δ columns, 180 min. / pp. 5000–5001, Table
    1 and Fig. 1B, Cbf1 panel, 0 and 180 min.
  snapshot_sha256: fce221e4588099ddb2168bf5b2773d1f76fbe6685a5603dbc41a629668bce9ae
  support: supports
  summary: The PDC6 RNA value after cadmium exposure was 0.7 in cbf1Δ and 97.9 in
    wild type on the plotted scale. The signal in the met31Δ met32Δ double mutant
    was 0.4. With Myc antibody in Y465 (Cbf1 with 9Myc), ChIP enrichment of the PDC6
    promoter region (−455 to −306) relative to the IME2 control increased from 0.8
    to 19.0 during cadmium exposure. This measures association with chromatin.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: cbf1-promoter-dissection
  kind: primary_source
  reference: PMID:20392822
  locator: pp. 5003–5004, Cbf1 association and Fig. 5C, lanes 1–7. / pp. 5004–5005,
    Fig. 6, PDC6 and MET3 panels and legend.
  snapshot_sha256: fce221e4588099ddb2168bf5b2773d1f76fbe6685a5603dbc41a629668bce9ae
  support: supports
  summary: The recombinant His-tagged Cbf1 segment covering residues 210–351 shifted
    the wild-type 40-base PDC6 promoter fragment in vitro. The altered fragment showed
    no comparable shift. With PDC6 at URA3 in a pdc6 deletion strain, removal of the
    promoter motif reduced the PDC6 RNA response but substantial induction persisted.
    Removing this site had a smaller effect than loss of Cbf1 in Fig. 1A.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: met28-response
  kind: primary_source
  reference: PMID:20392822
  locator: p. 5001, Fig. 1A, WT and met28Δ columns, 180 min. / pp. 5000–5001, Table
    1 and Fig. 1B, Met28 panel, 0 and 180 min.
  snapshot_sha256: fce221e4588099ddb2168bf5b2773d1f76fbe6685a5603dbc41a629668bce9ae
  support: supports
  summary: The PDC6 RNA value after cadmium exposure was 29.1 in met28Δ and 97.9 in
    wild type on the plotted scale. The signal in the met31Δ met32Δ double mutant
    was 0.4. With antibody to Met28, ChIP enrichment of the PDC6 promoter region (−455
    to −306) relative to the IME2 control increased from 2.1 to 6.5 during cadmium
    exposure. This measures association with chromatin.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: met31-response
  kind: primary_source
  reference: PMID:20392822
  locator: p. 5001, Fig. 1A, WT and met31Δ columns, 180 min. / p. 5001, Results below
    Fig. 1, exception for Met31. / pp. 4999–5000 and 5002–5003, Gel shift assays and
    Fig. 4A–B.
  snapshot_sha256: fce221e4588099ddb2168bf5b2773d1f76fbe6685a5603dbc41a629668bce9ae
  support: supports
  summary: The PDC6 RNA value after cadmium exposure was 35.7 in met31Δ and 97.9 in
    wild type on the plotted scale. The signal in the met31Δ met32Δ double mutant
    was 0.4. The authors omitted Met31 from promoter ChIP. They lacked an antibody
    and the tagged proteins were functionally impaired in their test. Met31 occupancy
    in living cells cannot be read from the Met32 panel. Bacterial extracts containing
    His-tagged Met31 or Met32 shifted a yeast PDC6 promoter probe spanning −535 to
    −438. The shorter site 1 probe shifted more strongly with Met31 than with Met32.
    These shifts concern recombinant proteins in extracts.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: met32-response
  kind: primary_source
  reference: PMID:20392822
  locator: p. 5001, Fig. 1A, WT and met32Δ columns, 180 min. / pp. 5000–5001, Table
    1 and Fig. 1B, Met32 panel, 0 and 180 min.
  snapshot_sha256: fce221e4588099ddb2168bf5b2773d1f76fbe6685a5603dbc41a629668bce9ae
  support: supports
  summary: The PDC6 RNA value after cadmium exposure was 0.5 in met32Δ and 97.9 in
    wild type on the plotted scale. The signal in the met31Δ met32Δ double mutant
    was 0.4. With Myc antibody in Y464 (Met32 with 9Myc), ChIP enrichment of the PDC6
    promoter region (−455 to −306) relative to the IME2 control increased from 0.8
    to 5.6 during cadmium exposure. This measures association with chromatin.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: proximal-site
  kind: primary_source
  reference: PMID:20392822
  locator: pp. 5002–5003, Fig. 3A–C, chromosomal PDC6 derivatives, anti-Met32 ChIP.
  snapshot_sha256: fce221e4588099ddb2168bf5b2773d1f76fbe6685a5603dbc41a629668bce9ae
  support: supports
  summary: Loss of the proximal site nearly abolished the RNA response. Loss of the
    distal site partly reduced it. After cadmium exposure, the reported Met32 occupancy
    values were 12.2, 1.8 and 4.7 for the reference, proximal deletion and distal
    deletion respectively. The MET3 control retained enrichment.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ethanol-fragments
  kind: primary_source
  reference: PMID:8866484
  locator: 'Europe PMC MED JSON, #/resultList/result/0/abstractText, promoter response
    to loss of genomic PDC1. / Europe PMC MED JSON, #/resultList/result/0/abstractText,
    comparison of carbon sources and cis-acting element.'
  snapshot_sha256: 341714e4b258430ee5a16b923392cab73cbac73afcabe548821b821d58d800a5
  support: supports
  summary: Removing genomic PDC1 increased transcription from both PDC1 and PDC5 promoters.
    The authors connect the response to the PDC1 element involved in ethanol repression.
    The abstract does not demonstrate direct binding of Pdc1 to DNA. The authors tested
    yeast PDC1 promoter fragments in a basal CYC1 promoter context. They mapped a
    sequence mediating the response to ethanol and interpret the PDC1 response as
    ethanol repression. Binding activities in extracts persisted with either carbon
    source.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: truncated-pdc1
  kind: primary_source
  reference: PMID:2185016
  locator: pp. 620–621, Fig. 6, lanes 9–12, S1 mapping results and Discussion on autoregulation.
    / pp. 618–620, Table 1b, Fig. 4, lanes 3–4, and expression analysis.
  snapshot_sha256: e437935c3360bcad4aa7dd012d4726fcfce3c61dc43f0c60e17531d966345428
  support: supports
  summary: The PDC1-specific signal was stronger in the disruption strain than in
    wild type. The retained portion produces a truncated transcript. The authors allow
    altered RNA stability. The signal does not measure intact Pdc1 protein in the
    deletion strain. The full-length PDC RNA band in the pdc5 deletion segregant was
    stronger on glucose than on glycerol plus ethanol. The coding probe recognizes
    both major transcripts. The segregant retains intact PDC1. Its corresponding extract
    activities were 1380 and 250 mU/mg.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: pdc1-deletion-response
  kind: primary_source
  reference: PMID:10231381
  locator: pp. 195–196, Fig. 4A, lanes 1–4 and caption. Compare p. 198, autoregulation
    discussion. / pp. 193–195, Table 2 and Fig. 2, low-copy YCp and high-copy pYX
    panels.
  snapshot_sha256: d5e158f18cd70950b365dc4665071ef2ab66b20bad194eb12f100e6add98d785
  support: supports
  summary: A shorter PDC1 RNA was detectable after partial deletion. The complete
    coding deletion and the larger deletion removing the promoter lacked that band.
    All three strains showed higher PDC5 RNA. The authors distinguish increased output
    from a retained promoter from expression of functional Pdc1. In the partial deletion
    strain, expression of Pdc1 D291N or S455F reduced PDC5 RNA even from low-copy
    plasmids. E51A gave clear repression only with strong expression. The high-copy
    comparison used the TPI1 promoter. The activity data in Table 3 use a different
    deletion background.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: pdc1-carbon-reporter
  kind: primary_source
  reference: PMID:10338141
  locator: p. 246, methods 2.1–2.3 and Fig. 1A, circular symbols.
  snapshot_sha256: e89677b6b0d3f47d9cfaf9c0d6842bf9525dda653caacda71c1a737dc214f08e
  support: supports
  summary: In the separate wild-type PDC1-lacZ strain, reporter activity increased
    after the shift from ethanol to glucose both with and without thiamine. The lacZ
    construct was integrated at URA3.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ert1-reference
  kind: authority
  reference: UniProtKB:P38140
  locator: '#/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/3, #/uniProtKBCrossReferences/15,
    #/uniProtKBCrossReferences/18'
  snapshot_sha256: b2e1fbf194e8ff093052a22485b305aa5ced6ffc69104128f95fe939e94bc3da
  support: supports
  summary: The reviewed S288C record identifies ERT1 at YBR239C and links the 529-residue
    protein to NP_009798.3, GeneID 852541 and SGD S000000443. The reference sequence
    does not establish the experimental background.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ert1-occupancy
  kind: primary_source
  reference: PMID:25123508
  locator: PMC4196612, Table 1, SC12, Chromatin immunoprecipitation, Table 2, YLR044C,
    and Fig. 1 legend. / PMC4196612, Results on direct binding, Figs. 6–7, and description
    of GST removal.
  snapshot_sha256: 1511a307065e110b170be70af09fe446d1d589937d7872a77603f7a4f8f872d4
  support: supports
  summary: The chromatin experiment used an N-terminal triple-HA Ert1 derivative of
    BY4741. PDC1 promoter enrichment was 4.8 on glucose and 26 on ethanol in the ChIP-chip
    table. The study also reports a separate qPCR confirmation with an untagged control.
    The purified Ert1 DNA-binding domain, residues 1–152 after removal of GST, shifted
    two nonoverlapping PDC1 promoter probes. Altering the respective binding sites
    disrupted the shifts. This assay used a fragment apart from the full-length yeast
    chromatin experiment.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ert1-rna
  kind: primary_source
  reference: PMID:25123508
  locator: PMC4196612, Fig. 4A and Results on target gene expression. / PMC4196612,
    Table 1, SC105A and SC14, Fig. 4B–C and corresponding Results.
  snapshot_sha256: 1511a307065e110b170be70af09fe446d1d589937d7872a77603f7a4f8f872d4
  support: supports
  summary: Wild-type BY4741 had about 33-fold lower PDC1 RNA with ethanol than with
    glucose. The comparison changes both the presence of glucose and the presence
    of ethanol. With ethanol present, PDC1 RNA increased nearly threefold in the BY4741
    ert1 deletion and 2.8-fold in the W303-1A deletion versus the respective controls.
    The text for panel B also mentions 0.2% glucose. The legend lists ethanol alone.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ert1-reporter
  kind: primary_source
  reference: PMID:25123508
  locator: PMC4196612, Table 1 and reporter construction, Fig. 8 and accompanying
    Results.
  snapshot_sha256: 1511a307065e110b170be70af09fe446d1d589937d7872a77603f7a4f8f872d4
  support: supports
  summary: The PDC1-lacZ reporter was integrated at URA3 in YPH499. Selected clones
    had two copies. Either individual site change that disrupted binding increased
    expression with ethanol. The single-site reporters gave similar activities to
    the reference reporter with glucose.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: sit4-reference
  kind: authority
  reference: UniProtKB:P20604
  locator: '#/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/5, #/uniProtKBCrossReferences/21,
    #/uniProtKBCrossReferences/24'
  snapshot_sha256: 15c816dfc9aa26746a494d15d26ddc1689c4643a79b853fea751f953fa83ebcf
  support: supports
  summary: The reviewed S288C record identifies SIT4 at YDL047W and links the 311-residue
    protein to NP_010236.1, GeneID 851513 and SGD S000002205. The reference sequence
    does not establish the experimental background.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: sit4-kinetic-comparisons
  kind: primary_source
  reference: PMID:23692511
  locator: 'Europe PMC MED JSON, #/resultList/result/0/abstractText, phosphoserine
    signal and growth phase. / Europe PMC MED JSON, #/resultList/result/0/abstractText,
    kinetic comparisons in extracts and purified material.'
  snapshot_sha256: 2a7b394704a7e074e14a7bdc155d8295055994736d1d01d30988aa3937386a25
  support: supports
  summary: The authors found a phosphoserine signal on affinity-purified Pdc1 and
    report that the high phosphorylation in logarithmic growth depended on SIT4. Loss
    of SIT4 reduced total decarboxylase activity without reducing expression. This
    does not show direct modification by Sit4. Apparent thiamine diphosphate Km in
    total yeast extracts was 81 µM in wild type and 205 µM in the sit4 deletion. With
    a separate purified preparation, alkaline phosphatase treatment changed apparent
    Km from 20 to 84 µM. These assay values do not measure cofactor occupancy.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: sit4-assay-scope
  kind: primary_source
  reference: DOI:10.1111/1567-1364.12052
  locator: 'Attributed reading, #/observations/0. Results on fermentation and Pdc1
    activity, opening paragraph, comparison for Fig. 1c. / Attributed reading, #/observations/1.
    Fig. 3 legend, panels a and b, with the indexed text for the Results on Pdc1 phosphorylation.
    / Attributed reading, #/observations/2. Methods for pyruvate decarboxylase activity
    and Fig. 3c legend.'
  snapshot_sha256: d235e4f1b96a90d317dfe3518d09f675f1d6a63564112bf345391fa4dd28629b
  support: supports
  summary: The text reports approximately 35% less total pyruvate decarboxylase activity
    in exponential-phase lysates after SIT4 deletion. The protein comparison did not
    show a reduction in Pdc1 abundance. The authors tested the phosphoserine signal
    on TAP-tagged Pdc1 after treatment of a pdc5 deletion lysate with alkaline phosphatase.
    They compared phosphate labeling on the immunoprecipitated TAP protein in pdc5
    and pdc5 sit4 deletion backgrounds. The activity methods distinguish total protein
    lysate from a commercial baker’s yeast enzyme preparation. Panel c used purified
    decarboxylase. The purified activity comparison cannot be identified as the tagged-protein
    experiment on this basis.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: model-activity-membership
  kind: database
  reference: gomodel:YeastPathways_PWY3O-440
  locator: Noctua model YeastPathways_PWY3O-440, facts array, in particular offsets
    22 and 29 and referenced individuals.
  snapshot_sha256: 7a6999245e9265f2167d6e47c7565adb17433ad26611f1a877dc79564279523b
  support: supports
  summary: All 69 facts match the yeast activity graph. The two BFO:0000050 statements
    for the mixed reaction assigned to Pdc6 and Pdc5 lack evidence individuals. The
    remaining 67 facts use ECO:0000245 and GO_REF:0000123. The model alone cannot
    establish substrate specificity or local flux.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: acetoin-direction-crosswalk
  kind: database
  reference: https://ftp.expasy.org/databases/rhea/tsv/rhea-directions.tsv
  locator: RHEA_ID_MASTER entries 45484, 54364 and 54368, RHEA_ID_LR column.
  snapshot_sha256: deae1911da372c70ee8fc97992809c7923e63b288a8702fc4396edcb2633fb04
  support: supports
  summary: The three forward equations are 45485 for pyruvate decarboxylation, 54365
    for condensation of two acetaldehydes and 54369 for the reaction with pyruvate
    and acetaldehyde. Each decarboxylation produces one acetaldehyde. Two decarboxylations
    are needed to supply the condensation from pyruvate alone.
  accessed_at: '2026-12-20T06:47:42.800012Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The yeast graph separates decarboxylation by three Pdc proteins from two
    routes to acetoin. Recombinant Pdc1 supports a reaction with pyruvate and acetaldehyde.
    Five other isozyme assignments remain predictions. The new evidence distinguishes
    control of expression and protein modification from formation of acetoin.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
  evidence_ids:
  - native
  - pdc6-locus
  - pdc1-locus
  - pdc5-locus
  - decarboxylation-balance
  - aldehyde-condensation
  - mixed-reaction
  - pdc1-acetoin-annotations
  - pdc5-acetoin-annotations
  - pdc6-acetoin-annotations
  - neuser-assay
  - neuser-samples
  - chen-alone
  - chen-mixed
  - brewery-fraction
  - brewery-mixed-isotope
  - wt-lag
  - recombinant-history
  - allele-pools
  - individual-extracts
  - individual-pyruvate-kinetics
  - purified-rate-comparison
  - pdc1-reporter-and-tags
  - nitration-turnover
  - gfp-library
  - pdc1-gfp-calls
  - pdc5-gfp-calls
  - pdc6-gfp-calls
  - proteome-design
  - pdc1-atlas-contrast
  - pdc6-atlas-contrast
  - pdc2-atlas-signal
  - pdc2-nuclear-annotation
  - reported-nuclear-enrichment
  - soluble-decarboxylation
  - thi3-allele-series
  - thi3-pdc1-contrast
  - thi3-pdc5-contrast
  - vitamin-expression
  - vitamin-alleles
  - thi2-reference
  - thi3-reference
  - met4-reference
  - cbf1-reference
  - met28-reference
  - met31-reference
  - met32-reference
  - met4-rna
  - met4-occupancy
  - cbf1-response
  - cbf1-promoter-dissection
  - met28-response
  - met31-response
  - met32-response
  - proximal-site
  - ethanol-fragments
  - truncated-pdc1
  - pdc1-deletion-response
  - pdc1-carbon-reporter
  - ert1-reference
  - ert1-occupancy
  - ert1-rna
  - ert1-reporter
  - sit4-reference
  - sit4-kinetic-comparisons
  - sit4-assay-scope
  - model-activity-membership
  - acetoin-direction-crosswalk
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The individual decarboxylase assays and reciprocal genetic comparisons
    support acetaldehyde supply. The lag during recombinant Pdc1 turnover links that
    supply to acetoin formation. The two routes have distinct immediate reactants
    despite identical overall balances when all acetaldehyde comes from pyruvate.
    PDC6 promoter occupancy, deletion and DNA binding data give different levels of
    support for five regulators. The effects of THI3 alleles on PDC1 RNA and carbon
    source on Ert1-dependent repression come from separate experiments. The three
    SGD mappings, current protein records, all 69 GO-CAM facts, nine activity instances
    and 33 coefficients agree with their stated sources. Two membership facts lack
    evidence individuals. The six UniProt acetoin annotations cite the same pair of
    papers. The Neuser comparison used longer aldehydes and the food samples do not
    identify a yeast enzyme. The brewery preparations establish chemistry without
    matching an S288C gene. The localization studies distinguish soluble activity
    in a fraction from fluorescence of individual tagged proteins.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
  evidence_ids:
  - native
  - pdc6-locus
  - pdc1-locus
  - pdc5-locus
  - decarboxylation-balance
  - aldehyde-condensation
  - mixed-reaction
  - pdc1-acetoin-annotations
  - pdc5-acetoin-annotations
  - pdc6-acetoin-annotations
  - neuser-assay
  - neuser-samples
  - chen-alone
  - chen-mixed
  - brewery-fraction
  - brewery-mixed-isotope
  - wt-lag
  - recombinant-history
  - allele-pools
  - individual-extracts
  - individual-pyruvate-kinetics
  - purified-rate-comparison
  - pdc1-reporter-and-tags
  - nitration-turnover
  - gfp-library
  - pdc1-gfp-calls
  - pdc5-gfp-calls
  - pdc6-gfp-calls
  - proteome-design
  - pdc1-atlas-contrast
  - pdc6-atlas-contrast
  - pdc2-atlas-signal
  - pdc2-nuclear-annotation
  - reported-nuclear-enrichment
  - soluble-decarboxylation
  - thi3-allele-series
  - thi3-pdc1-contrast
  - thi3-pdc5-contrast
  - vitamin-expression
  - vitamin-alleles
  - thi2-reference
  - thi3-reference
  - met4-reference
  - cbf1-reference
  - met28-reference
  - met31-reference
  - met32-reference
  - met4-rna
  - met4-occupancy
  - cbf1-response
  - cbf1-promoter-dissection
  - met28-response
  - met31-response
  - met32-response
  - proximal-site
  - ethanol-fragments
  - truncated-pdc1
  - pdc1-deletion-response
  - pdc1-carbon-reporter
  - ert1-reference
  - ert1-occupancy
  - ert1-rna
  - ert1-reporter
  - sit4-reference
  - sit4-kinetic-comparisons
  - sit4-assay-scope
  - model-activity-membership
  - acetoin-direction-crosswalk
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: Retain the isozyme finding. The acetaldehyde-only reactions lack gene-specific
    support. Only the Pdc1 comparison connects a defined protein to acetoin during
    pyruvate turnover. The remaining transfers, all nine activity locations, the glucose-specific
    effects and the proposed protein feedback on PDC1 retain explicit uncertainty.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
  evidence_ids:
  - native
  - pdc6-locus
  - pdc1-locus
  - pdc5-locus
  - decarboxylation-balance
  - aldehyde-condensation
  - mixed-reaction
  - pdc1-acetoin-annotations
  - pdc5-acetoin-annotations
  - pdc6-acetoin-annotations
  - neuser-assay
  - neuser-samples
  - chen-alone
  - chen-mixed
  - brewery-fraction
  - brewery-mixed-isotope
  - wt-lag
  - recombinant-history
  - allele-pools
  - individual-extracts
  - individual-pyruvate-kinetics
  - purified-rate-comparison
  - pdc1-reporter-and-tags
  - nitration-turnover
  - gfp-library
  - pdc1-gfp-calls
  - pdc5-gfp-calls
  - pdc6-gfp-calls
  - proteome-design
  - pdc1-atlas-contrast
  - pdc6-atlas-contrast
  - pdc2-atlas-signal
  - pdc2-nuclear-annotation
  - reported-nuclear-enrichment
  - soluble-decarboxylation
  - thi3-allele-series
  - thi3-pdc1-contrast
  - thi3-pdc5-contrast
  - vitamin-expression
  - vitamin-alleles
  - thi2-reference
  - thi3-reference
  - met4-reference
  - cbf1-reference
  - met28-reference
  - met31-reference
  - met32-reference
  - met4-rna
  - met4-occupancy
  - cbf1-response
  - cbf1-promoter-dissection
  - met28-response
  - met31-response
  - met32-response
  - proximal-site
  - ethanol-fragments
  - truncated-pdc1
  - pdc1-deletion-response
  - pdc1-carbon-reporter
  - ert1-reference
  - ert1-occupancy
  - ert1-rna
  - ert1-reporter
  - sit4-reference
  - sit4-kinetic-comparisons
  - sit4-assay-scope
  - model-activity-membership
  - acetoin-direction-crosswalk
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
  evidence_ids:
  - projection
findings:
- finding_id: isozyme-carboligation
  issue_key: acetoin-20261212-isozyme-carboligation
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Resolve the five remaining isozyme-specific acetoin side reactions
  description: The six acetoin annotations share the Neuser and brewery citations.
    The first article compares crude preparations with longer aldehydes and identifies
    acetoin in foods. The brewery studies show formation of acetoin without a gene
    assignment. The recombinant Pdc1 experiment included pyruvate. No inspected gene-resolved
    forward assay establishes two-acetaldehyde condensation by Pdc1 or either acetoin
    reaction by Pdc5 or Pdc6. Decarboxylation assays, net balance and gene expression
    cannot distinguish those five pairs.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
  field_paths:
  - mechanistic_edges[id=edge-014]
  - mechanistic_edges[id=edge-034]
  - mechanistic_edges[id=edge-045]
  - mechanistic_edges[id=edge-056]
  - mechanistic_edges[id=edge-062]
  - mechanistic_edges[id=edge-069]
  evidence_ids:
  - native
  - brewing-aldehyde
  - commercial-chiral
  - commercial-thesis
  - wt-carboligation
  - wt-gene-lineage
  - predecessor
  - brewery-alpha4-tracer
  - brewery-fraction-identity
  - source-bindings
  - pdc1-gene
  - pdc5-gene
  - pdc6-gene
  - brewery-template
  - brewery-sample
  - cofactor-2vk1
  - cofactor-2vk8
  - pdc-segregants
  - pdc6-deletions
  - pdc1-feedback
  - pdc5-thiamine
  - pdc-tagged-kinetics
  - model-activity-membership
  - aldehyde-condensation
  - mixed-reaction
  - pdc1-acetoin-annotations
  - pdc5-acetoin-annotations
  - pdc6-acetoin-annotations
  - neuser-assay
  - neuser-samples
  - chen-alone
  - chen-mixed
  - brewery-fraction
  - brewery-mixed-isotope
  - wt-lag
  - recombinant-history
  - allele-pools
  - individual-extracts
  - individual-pyruvate-kinetics
  - purified-rate-comparison
  - nitration-turnover
  - acetoin-direction-crosswalk
  normalization_reason: The product, controls and substrate regimes strengthen the
    chemical assignments. Yeast supplier, purification, apparent subunit mass and
    stereochemical measurements do not identify the S288C gene product.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T202638Z-pyruvate-acetoin-yeast-causal-graph
    finding_id: isozyme-carboligation
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-acetoin-pdc1-mixed-carboligation
    finding_id: isozyme-carboligation
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-acetoin-brewing-yeast-primary-assays
    finding_id: isozyme-carboligation
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-pyruvate-fermentation-to-acetoin-iii-evidence-levels
    finding_id: isozyme-carboligation
  - repository: CultureBotAI/PathwayMech
    review_id: 20261219T005553Z-yeast-pdc-isozyme-expression-and-cofactors
    finding_id: isozyme-carboligation
actions:
- action_id: resolve-carboligation
  description: Check forward acetoin measurements for Pdc1 with acetaldehyde alone
    and for Pdc5 and Pdc6 with either substrate pair. Verify the protein identity,
    reactants present and product readout. Retain the brewery and mixed-substrate
    measurements under their own preparation identities.
  finding_ids:
  - isozyme-carboligation
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Separate PDC isozyme decarboxylation from acetoin carboligation evidence.
  - Persist justified changes through native history and save a successor scientific
    review.
limitations:
- The 2001 original publisher-PDF bytes remained unavailable from the checked direct
  routes. The source artifact binds a selected and attributed reading of publicly
  indexed original pages. The independently authenticated PNAS original identifies
  the construct.
- The crystal sequences contain reported and observed changes relative to the current
  S288C issuer. Historical WT donor strain, full WT assay sequence, and in-vivo flux
  remain unmeasured.
- CEN.PK whole-cell fermentation includes metabolic alternatives and does not identify
  which two carbon donors formed the product. The K1 and flor-recombined 2D alleles
  retain their experimental scopes.
- The two historical brewer’s yeast preparations do not identify their PDC genes.
  The measured R enantiomeric excess is preparation-, substrate- and time-specific.
  Native S288C flux, compartmental activity and single-enantiomer formation remain
  unresolved.
- The Stivers and Washabaugh PDF could be read as indexed original text. The local
  artifact contains a curator-authored reading. Its carbon tracer experiment measured
  radioactivity in pooled HPLC-isolated acetoin with unlabeled pyruvate and the non-substrate
  effector pyruvamide present. The separate acetaldehyde-only kinetics and the historical
  molecular-weight fractions do not establish a reference-gene identity.
- The RNA, promoter, pulse-label and total activity comparisons concern different
  strains and readouts. The PDC6 probe may cross-hybridize. The two Pdc1 variants
  show cofactor geometry without establishing native occupancy. The WS34/70 preparation
  is from another species.
- The Neuser digest covers an attributed reading of indexed article text. The tabular
  layout is imperfect. Only the stated enzyme sources, substrates, product identities
  and sample types were used. The food measurements neither establish an enzyme assignment
  nor rule out any of the five reactions.
- The CBS 8066 fractionation measured total decarboxylation. The original GFP labels
  are database calls. The atlas records nuclear Pdc6 even in the control, whereas
  the earlier screen assigned cytoplasm. PDC1 lacks a peroxide median and PDC5 is
  absent from the workbook. The nuclear enrichment report is available here through
  the author abstract. Protein location cannot locate acetoin production.
- The Met31 shift used a bacterial extract. A functional yeast ChIP result was unavailable
  for Met31. Promoter site comparisons and the factor deletions are distinct. The
  Thi2 and Thi3 dependence of PDC6 appears in Table 2 without the underlying mutant
  RNA data. The 59A comparison does not identify direct binding of Thi3 to PDC1.
- The early ethanol repression study was assessed from the author abstract. In the
  Ert1 paper the Results for Figure 4B mention low glucose alongside ethanol while
  the legend lists ethanol. The article also uses BT4741 once where the strain table,
  figure legend and comparison name BY4741. The reporter and expression experiments
  used different strains.
- The Sit4 analysis combines the author abstract and an attributed reading of indexed
  Results and legends from the same study. The TAP assay, extract kinetics and purified
  preparation are distinct. The site-specific nitrotyrosine comparisons used recombinant
  tagged proteins. Neither phosphorylation nor nitration measurements establish activity
  on the acetoin branch.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261219T005553Z-yeast-pdc-isozyme-expression-and-cofactors
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The same overall balance can result from two different routes to acetoin. The lag
  and added-acetaldehyde comparison concern recombinant Pdc1 with pyruvate. Protein
  location and promoter regulation cannot establish a reaction site or a contribution
  to cellular flux.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
